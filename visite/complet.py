"""Dossier complet en un seul PDF : couverture et synthèse, fiche de visite, fiche de terrain, note interne.

La fiche de visite (partie A) et la fiche de terrain (partie B) peuvent être remises au service.
La note interne (partie C) est réservée au déclarant : elle est marquée comme telle sur chaque page.
"""
from __future__ import annotations

import datetime as dt
import json
import re
from pathlib import Path

from jinja2 import Environment, FileSystemLoader
from pypdf import PdfReader, PdfWriter

from . import calc, moteur, render
from .data import n, sh
from .mobile import SLOTS

TPL = Path(__file__).parent / "templates"


def _date(s: str) -> dt.date | None:
    m = re.search(r"(\d{2})/(\d{2})/(\d{4})", s or "") or None
    if m:
        return dt.date(int(m[3]), int(m[2]), int(m[1]))
    m = re.search(r"(\d{4})-(\d{2})-(\d{2})", s or "")
    return dt.date(int(m[1]), int(m[2]), int(m[3])) if m else None


def _fr(x: dt.date | None) -> str:
    return x.strftime("%d/%m/%Y") if x else ""


def chronologie(d: dict) -> list[tuple[str, str, str]]:
    """Événements datés du dossier, triés (date, événement, pièce)."""
    ev = []
    for doc in d.get("documents", []):
        if doc.get("code") in ("D10", "DOM"):
            continue  # D10 daté plus bas à l'heure près ; domiciliation datée depuis la déclaration
        x = _date(doc.get("date", ""))
        if x:
            ev.append((x, f"{doc['titre']} n° {doc.get('numero', '')}", doc.get("emetteur", "")))
    dom = d["declaration"].get("domiciliation", {})
    if _date(dom.get("date", "")):
        ev.append((_date(dom["date"]), f"Domiciliation bancaire {dom.get('numero', '')}", dom.get("banque", "")))
    arr = d.get("arrivee", {})
    if _date(arr.get("accostage", "")):
        if (d.get("transport") or {}).get("_aerien"):
            ev.append((_date(arr["accostage"]), "Arrivée à l'aéroport", "LTA, cachets d'arrivée"))
        else:
            ev.append((_date(arr["accostage"]), f"Accostage — {arr['accostage'][10:].strip(' à')}", "Avis d'arrivée"))
    if _date(d["declaration"].get("ligne_sommier", "")):
        ev.append((_date(d["declaration"]["ligne_sommier"]), "Inscription au sommier (case 30)", "D10"))
    if _date(d["declaration"].get("date_heure", "")):
        ev.append((_date(d["declaration"]["date_heure"]), f"Dépôt du D10 n° {d['declaration']['numero']}", "D10"))
    if _date(d["meta"].get("date_fiche", "")):
        ev.append((_date(d["meta"]["date_fiche"]), "Établissement de la fiche de visite", d["meta"]["declarant"]["nom"]))
    vu = set()
    out = []
    for x, e, p in sorted(ev, key=lambda t: t[0]):
        if (x, e) not in vu:
            vu.add((x, e))
            out.append((_fr(x), e, p))
    return out


def delais(d: dict) -> list[tuple[str, str, str, str]]:
    """Délais légaux calculés depuis l'accostage (art. 71, 74, 209 du code des douanes)."""
    from .data import date_premiere_declaration
    acc = _date(d.get("arrivee", {}).get("accostage", ""))
    d10 = _date(date_premiere_declaration(d))
    if not (acc and d10):
        return []
    fin71 = acc + dt.timedelta(days=21)
    m = fin71.month + 2
    try:
        fin209 = fin71.replace(year=fin71.year + (m - 1) // 12, month=(m - 1) % 12 + 1)
    except ValueError:
        fin209 = fin71 + dt.timedelta(days=61)
    etat = lambda lim: "dépassé" if d10 > lim else "respecté"
    if entrepot(d):
        fin132 = d10.replace(year=d10.year + 1) if not (d10.month == 2 and d10.day == 29) else d10 + dt.timedelta(days=365)
        sortie = _date(d["declaration"].get("date_heure", ""))
        return [
            ("Séjour en dépôt temporaire : 21 jours", "Art. 71", _fr(fin71), etat(fin71)),
            ("Séjour en entrepôt de douane : un an, prorogeable une fois", "Art. 132", _fr(fin132),
             "respecté" if sortie and sortie <= fin132 else "à surveiller"),
            ("Avant l'échéance : assigner un autre régime, sinon mise en demeure de 45 jours", "Art. 133", _fr(fin132), "sans objet" if sortie and sortie <= fin132 else "risque"),
        ], (d10 - acc).days
    return [
        ("Séjour en dépôt temporaire : 21 jours", "Art. 71", _fr(fin71), etat(fin71)),
        ("Puis constitution d'office en dépôt de douane", "Art. 74 (rédigé par l'art. 123 LF 2026)", _fr(fin71), "à vérifier"),
        ("Séjour en dépôt de douane : 2 mois", "Art. 209", f"≈ {_fr(fin209)}", etat(fin209)),
        ("Marchandises non enlevées : vente aux enchères", "Art. 210", f"après le {_fr(fin209)}", "risque"),
    ], (d10 - acc).days


def entrepot(d: dict) -> bool:
    """Marchandise passée par un entrepôt de douane (7083 ou régime « suite à entrepôt »)."""
    dec = d["declaration"]
    return "entrepôt" in (dec.get("regime") or "").lower() or str((dec.get("premiere_declaration") or {}).get("regime", "")).startswith("7")


def enjeux(d: dict) -> list[tuple[str, float, str]]:
    """Montants en jeu : payé, exonéré, et coût si l'exonération était refusée (estimation)."""
    v = d["declaration"]["valeur_da"]
    out = [("Droits et taxes payés (D10)", d["liquidation"]["total"], "récapitulatif du D10")]
    ex = sum(t["montant"] for a in d["articles"] for t in a.get("taxes", []) if t.get("exonere"))
    if ex:
        out.append(("Droits et taxes exonérés (DD + TVA)", ex, f"régime fiscal {d['declaration']['regime_fiscal']}"))
        cs = sum(t["montant"] for a in d["articles"] for t in a.get("taxes", []) if t["code"] == "CS")
        for a in d["articles"]:
            dd = next((t for t in a["taxes"] if t["code"] == "DD"), None)
            if dd:
                tva = round((v + dd["montant"] + cs) * 0.19, 2)
                out.append((f"Si l'exonération était refusée : DD {n(dd['quotite'])} % + TVA 19 % sur (valeur + DD + CS)",
                            dd["montant"] + tva, "estimation du moteur"))
                dd15 = round(v * 0.15, 2)
                out.append(("Si reclassement en ligne à 15 % sans exonération : DD 15 % + TVA",
                            dd15 + round((v + dd15 + cs) * 0.19, 2), "estimation du moteur"))
    from . import expertise
    sur = expertise.surestaries(d)
    if sur and sur["total_da"]:
        out.insert(min(2, len(out)), (f"Surestaries du conteneur, jours {sur['franchise'] + 1} à {min(sur['jours'], sur['dernier'])} (estimation)",
                                      sur["total_da"] + (sur["gestion_da"] or 0), f"{sur['source']} · frais de gestion inclus"))
    return out


def veille_dossier(d: dict) -> list[dict]:
    """Faits de veille qui touchent tous les dossiers ; pour le SH 2028, dit si les chapitres du dossier sont cités."""
    f = Path(__file__).resolve().parent.parent / "knowledge-base" / "data" / "veille_secondaire.json"
    if not f.exists():
        return []
    import json
    chap = {str(a.get("code_sh", ""))[:2] for a in d.get("articles", [])}
    out = []
    for x in json.loads(f.read_text(encoding="utf-8"))["faits"]:
        if x.get("portee") != "tous":
            continue
        y = dict(x)
        if x.get("chapitres") is not None:
            touches = sorted(chap & set(x["chapitres"]))
            y["effet"] = (f"chapitre(s) {', '.join(touches)} du dossier cité(s) : vérifier la table de corrélation"
                          if touches else f"chapitre(s) {', '.join(sorted(chap))} du dossier non cité(s) dans l'annonce")
        out.append(y)
    return out


def construire(d: dict, fiche_pdf: Path, sortie: Path) -> Path:
    env = Environment(loader=FileSystemLoader(TPL), autoescape=False)
    env.filters.update(n=n, sh=sh)
    ctrls = calc.controles(d)
    dl = delais(d)
    textes = []
    cd = "Code des douanes — loi n° 79-07"
    refs = [(cd, "71"), (cd, "132"), (cd, "133")] if entrepot(d) else [(cd, "71"), ("Loi 25-17", "123"), (cd, "209"), (cd, "210")]
    for instr, num in refs:
        a = next(iter(moteur.article(num, instr)), None)
        if a:
            t = re.sub(r"^\([^)]*\)\s*", "", a["texte"]).strip()
            t = re.split(r"\s(?:CHAPITRE|Section \d)\s", t)[0]
            textes.append((f"{'LF 2026' if instr.startswith('Loi') else 'Code des douanes'}, art. {a['article']}", t[:220] + ("…" if len(t) > 220 else "")))
    nb_fiche = len(PdfReader(str(fiche_pdf)).pages)
    from . import exigences, expertise
    mq = TPL.parent / "marque.json"
    marque = json.loads(mq.read_text(encoding="utf-8")) if mq.exists() else {}
    ctx = dict(d=d, marque=marque, manquants=exigences.manquants(d), veille=veille_dossier(d), ctrls=ctrls, resume=calc.resume(ctrls), chrono=chronologie(d), delais=dl[0] if dl else [],
               jours=dl[1] if dl else None, enjeux=enjeux(d), textes=textes, checklist=render.checklist(d), slots=(["Colis fermé et étiquette de la LTA", "Colis ouvert", "Marquages des pièces"] if (d.get("transport") or {}).get("_aerien") else SLOTS) + (d.get("terrain") or {}).get("photos", []), a360=expertise.analyse(d),
               css=(TPL / "style.css").read_text(encoding="utf-8"), initiales="".join(w[0] for w in d["meta"]["declarant"]["nom"].split()[:2]),
               nb_fiche=nb_fiche, date_fiche=render._date_fr(d["meta"].get("date_fiche", "")),
               bureau=render.bureau(d), css_bureau=(TPL / "style_bureau.css").read_text(encoding="utf-8") if (TPL / "style_bureau.css").exists() else "")
    parties = {}
    for part in ("couverture", "terrain", "note"):
        html = env.get_template("complet.html.j2").render(partie=part, **ctx)
        if render.bureau(d):
            html = render.sobre(html)
        f = sortie / f"_complet_{part}.pdf"
        deb = render.pdf(html, f)
        if deb:
            print(f"  ! débordement dans la partie « {part} » : {deb}")
        parties[part] = f
    w = PdfWriter()
    for f in (parties["couverture"], fiche_pdf, parties["terrain"], parties["note"]):
        for p in PdfReader(str(f)).pages:
            w.add_page(p)
    w.add_metadata({"/Title": f"Dossier de visite — {d['meta'].get('produit_titre', '')} — D10 {d['declaration']['numero']}",
                    "/Author": d["meta"]["declarant"]["nom"]})
    out = sortie / f"Dossier_complet_{d['meta']['id']}.pdf"
    with open(out, "wb") as fh:
        w.write(fh)
    for f in parties.values():
        f.unlink(missing_ok=True)
        f.with_suffix(".html").unlink(missing_ok=True)
    return out
