"""Position tarifaire : lecture du tarif douanier et des sources officielles de knowledge-base/.

Pour un code SH, renvoie la fiche complète tirée des documents fournis :
section (titre, notes), chapitre (titre, notes), position (libellé), sous-position et ligne nationale
(libellé hiérarchique, unité, droit de douane), mesures de la loi de finances 2026, décisions de
classement 2020 et 2025 sur la même position, notes de section ou de chapitre qui citent la position.

    python -m visite tarif 3506.99.90.00
    python -m visite tarif 3824999999 --notes      # avec le texte intégral des notes

Le tarif de référence est l'édition DGD 2016 (nomenclature SH 2012). Un code créé depuis
(SH 2017 / SH 2022) n'y figure pas : on cherche la ligne 2016 correspondante et on le signale.
"""
from __future__ import annotations

import json
import re
from functools import lru_cache
from pathlib import Path

KB = Path(__file__).resolve().parent.parent / "knowledge-base" / "data"

# Sous-positions SH 2017 / SH 2022 absentes de l'édition 2016 → sous-position SH 2012 d'origine
# (tables de corrélation OMD). Compléter au besoin ; à défaut, recherche par position + suffixe national.
CORRESPONDANCES = {
    "382491": "382490", "382492": "382490", "382499": "382490",
    "382481": "382490", "382482": "382490", "382483": "382490", "382484": "382490",
    "382485": "382490", "382486": "382490", "382487": "382490", "382488": "382490",
    "382489": "382490",
    "293214": "293219", "381225": "381230", "381226": "381230",
    "850760": "850780", "852352": "852390",
}


def chiffres(code: str) -> str:
    return re.sub(r"\D", "", str(code or ""))


def fmt(code: str) -> str:
    c = chiffres(code)
    parts = [c[0:4], c[4:6], c[6:8], c[8:10]]
    return ".".join(p for p in parts if p)


def pos(code: str) -> str:
    c = chiffres(code)
    return f"{c[:2]}.{c[2:4]}" if len(c) >= 4 else c


def disponible() -> bool:
    return (KB / "tarif_2016.json").exists()


@lru_cache(maxsize=1)
def _kb():
    def load(name, key=None):
        f = KB / name
        if not f.exists():
            return [] if key else {}
        o = json.loads(f.read_text(encoding="utf-8"))
        return o.get(key, []) if key else o

    lines = load("tarif_2016.json", "lines")
    notes = load("tarif_2016_notes.json")
    secs = load("tarif_2016_sections.json")
    decisions = []
    for f in sorted(KB.glob("decisions_classement_*.json")):
        an = f.stem.removeprefix("decisions_classement_")
        for r in load(f.name, "decisions"):
            decisions.append(dict(r, recueil=an))
    return {
        "lignes": {chiffres(l["code"]): l for l in lines},
        "par_position": _grouper(lines),
        "titres_positions": notes.get("headings", {}),
        "notes_chapitres": notes.get("chapter_notes", {}),
        "sections": secs.get("sections", []),
        "rgi": secs.get("rgi", ""),
        "decisions": decisions,
        "mesures": load("mesures_tarifaires_lf2026.json", "measures"),
        "maj2020": {chiffres(c): v for c, v in load("tarif_maj_2020.json").get("lignes", {}).items()},
        "sh2022": {chiffres(c): v for c, v in load("correlation_sh2022.json").get("nouvelles", {}).items()},
        "sh2021": {chiffres(c): v for c, v in load("correlation_sh2022.json").get("anciennes", {}).items()},
        "vers2022": {chiffres(c): v for c, v in load("correlation_sh2022.json").get("ancien_vers_nouveau", {}).items()},
        "daps": load("daps_2019.json", "lignes"),
    }


def _grouper(lines):
    g = {}
    for l in lines:
        g.setdefault(chiffres(l["code"])[:4], []).append(l)
    return g


def _section(chap: int):
    return next((s for s in _kb()["sections"] if chap in s["chapitres"]), None)


def _cite(texte: str, position: str) -> list[str]:
    """Paragraphes numérotés d'une note qui citent la position (ex. « 35.06 »)."""
    if not texte:
        return []
    paras = re.split(r"\n(?=\s*\d{1,2}\s*[.\-]\s*[-–]?\s)", texte)
    return [re.sub(r"\s+", " ", p).strip() for p in paras if re.search(rf"(?<![\d.]){re.escape(position)}(?![\d])", p)]


def chercher(code: str):
    """Trouve la ligne du tarif 2016 : (statut, ligne, remarque).

    statut : exact | correspondance | position | absent
    """
    k = _kb()
    c = chiffres(code)
    if len(c) < 4:
        return "absent", None, "code trop court"
    if c in k["lignes"]:
        return "exact", k["lignes"][c], ""
    if c in k["maj2020"]:  # ligne créée ou modifiée par la mise à jour 2020
        m = k["maj2020"][c]
        return "exact", _synthese(c, m["libelle"], m["dd"], m.get("unite", "")), "ligne de la mise à jour du tarif 2020"
    n = k["sh2022"].get(c)
    if n and n.get("libelle"):  # ligne de la structure SH 2022 (en vigueur depuis le 01/01/2022)
        anc = ", ".join(("ex " if a["partiel"] else "") + a["code"] for a in n.get("anciens", [])) or "nouvelle"
        return "exact", _synthese(c, n["libelle"], n["dd"]), f"ligne SH 2022 (table de corrélation DGD) ← {anc}"
    if c in k["vers2022"]:
        cibles = ", ".join(x["nouveau"] for x in k["vers2022"][c])
        transfert = f" ; transferts partiels en 2022 vers {cibles}" if all(x["partiel"] for x in k["vers2022"][c]) \
            else f" ; remplacée en 2022 par {cibles}"
    else:
        transfert = ""
    if len(c) < 10 and not any(d.startswith(c) for d in k["lignes"]):  # position créée après 2016
        n2 = next((v for d, v in sorted(k["sh2022"].items()) if d.startswith(c) and v.get("libelle")), None)
        if n2:
            nb = sum(1 for d, v in k["sh2022"].items() if d.startswith(c) and v.get("libelle"))
            return "position", _synthese(chiffres(n2["code"]), n2["libelle"], n2["dd"]), (
                f"position {fmt(c)} créée par les amendements SH 2022 : {nb} ligne(s) dans la table de corrélation DGD")
    if len(c) < 10:  # code partiel : première ligne qui commence par ces chiffres
        l = next((x for d, x in k["lignes"].items() if d.startswith(c)), None)
        if l:
            return "position", l, f"code partiel {fmt(c)} : {sum(1 for d in k['lignes'] if d.startswith(c))} ligne(s) nationale(s)"
    hs6 = c[:6]
    anc = CORRESPONDANCES.get(hs6)
    if anc:
        cand = anc + c[6:]
        if cand in k["lignes"]:
            return "correspondance", k["lignes"][cand], (
                f"sous-position {hs6[:4]}.{hs6[4:]} créée après 2016 (SH 2017/2022) ; "
                f"ligne correspondante de l'édition 2016 : {fmt(cand)}{transfert}")
    meme_pos = k["par_position"].get(c[:4], [])
    meme_sh6 = [l for l in meme_pos if chiffres(l["code"]).startswith(hs6)]
    if len(c) < 10 and meme_sh6:
        return "position", meme_sh6[0], f"{fmt(c)} absent de l'édition 2016 ; la sous-position {hs6[:4]}.{hs6[4:]} existe ({len(meme_sh6)} ligne(s))"
    meme8 = [l for l in meme_pos if chiffres(l["code"])[:8] == c[:8]]
    if meme8:   # ligne de 2016 subdivisée depuis (ex. 3926.90.99.00 → 3926.90.99.90)
        l = meme8[0]
        return "correspondance", l, (
            f"{fmt(c)} absent de l'édition 2016 ; ligne de 2016 dont il est issu (mêmes 8 premiers chiffres) : "
            f"{l['code']} — quotité à confirmer dans le tarif en vigueur")
    if meme_sh6:   # sous-position SH6 de 2016 subdivisée depuis au niveau national (ex. 7318.29.00.00 → 7318.29.10.00)
        l = meme_sh6[0]
        return "correspondance", l, (
            f"{fmt(c)} absent de l'édition 2016 ; ligne de 2016 de la même sous-position {hs6[:4]}.{hs6[4:]} : "
            f"{l['code']} — subdivision nationale postérieure, quotité à confirmer dans le tarif en vigueur")
    suffixe = [l for l in meme_pos if chiffres(l["code"])[6:] == c[6:]]
    if suffixe:
        l = suffixe[-1]
        return "correspondance", l, (
            f"{fmt(c)} absent de l'édition 2016 ; ligne la plus proche (même position, même suffixe national) : "
            f"{l['code']} — à confirmer dans le tarif en vigueur")
    if meme_pos:
        return "position", meme_pos[0], f"{fmt(c)} absent de l'édition 2016 ; la position {pos(c)} existe ({len(meme_pos)} lignes)"
    return "absent", None, f"position {pos(c)} absente du tarif 2016"


def _synthese(c: str, libelle: str, dd: int, unite: str = "") -> dict:
    """Ligne reconstituée à partir d'une source postérieure à 2016, avec la hiérarchie de la position 2016."""
    k = _kb()
    parent = next((l for d, l in k["lignes"].items() if d.startswith(c[:6])), None) or \
        next((l for d, l in k["lignes"].items() if d.startswith(c[:4])), None)
    lib = re.sub(r"^[-\s]+", "", libelle).strip()
    return {"code": fmt(c), "unit": unite or (parent or {}).get("unit", ""), "label": lib, "context": [],
            "heading_label": (parent or {}).get("heading_label", ""), "dd_rate": dd / 100, "dd_exempt": dd == 0,
            "full_label": f"{(parent or {}).get('heading_label', '')} > {lib}"}


def daps(code: str) -> dict | None:
    """Ligne de la liste DAPS (arrêté du 26/01/2019) qui vise ce code."""
    c = chiffres(code)
    for l in _kb()["daps"]:
        d = chiffres(l["code"])
        if c == d or (len(d) < 10 and c.startswith(d)):
            return l
    return None


def daps_lignes(code: str) -> list[dict]:
    """Toutes les lignes DAPS 2019 sous un code partiel (position, sous-position)."""
    c = chiffres(code)
    return [l for l in _kb()["daps"] if chiffres(l["code"]).startswith(c)]


def taux_en_vigueur(code: str, ligne=None) -> dict:
    """DD, TVA, autres taxes, FAP et DAPS de la source la plus récente disponible, chacun avec sa source."""
    k, c = _kb(), chiffres(code)
    out = {"dd": None, "dd_source": "", "tva": 19, "tva_source": "taux normal présumé (code des TCA, art. 21)",
           "autres_taxes": "", "fap": "", "daps": daps(c)}
    for m in mesures_lf2026(c):
        if m["applicable"] and m["taux"] is not None and not m["ex"]:
            out["dd"], out["dd_source"] = round(m["taux"] * 100, 2), f"LF 2026 art. {m['article']}"
            break
    for src, lab in ((k["sh2022"].get(c), "table de corrélation SH 2022 (DGD)"),
                     (k["maj2020"].get(c), "mise à jour du tarif 2020 (DGD)"),
                     (k["sh2021"].get(c), "structure tarif 2021 (table de corrélation DGD)")):
        if src and src.get("dd") is not None:
            if out["dd"] is None:
                out["dd"], out["dd_source"] = src["dd"], lab
            if out["tva_source"].startswith("taux normal"):
                out["tva"], out["tva_source"] = src["tva"], lab
            if src.get("autres_taxes") or src.get("fap"):
                out["autres_taxes"], out["fap"] = src.get("autres_taxes", ""), src.get("fap", "")
    if out["dd"] is None and ligne:
        out["dd"] = 0.0 if ligne["dd_exempt"] else round(ligne["dd_rate"] * 100, 2)
        out["dd_source"] = "tarif 2016"
    return out


def mesures_lf2026(code: str):
    c = chiffres(code)
    out = []
    for m in _kb()["mesures"]:
        for x in m.get("codes", []):
            d = chiffres(x["code"])
            if c.startswith(d) or (len(c) < 10 and d.startswith(c)):
                out.append({"article": m["article"], "mesure": m["measure"], "portee": m.get("scope", ""),
                            "condition": m.get("condition"), "taux": m.get("dd_rate"), "applicable": m.get("apply", False),
                            "ex": x.get("ex", False), "code": x["code"]})
                break
    return out


def decisions(code: str):
    c = chiffres(code)
    out = []
    for r in _kb()["decisions"]:
        codes = [chiffres(x) for x in (r.get("hs_codes") or [r.get("hs_code")]) if x]
        if any(x[:4] == c[:4] for x in codes):
            out.append({"reference": r["reference"], "recueil": r["recueil"], "code": r.get("hs_code"),
                        "designation": r.get("designation", ""), "valide_jusqu_au": r.get("valid_to"),
                        "meme_sous_position": any(x[:6] == c[:6] for x in codes),
                        "meme_ligne": any(x == c for x in codes)})
    out.sort(key=lambda r: (not r["meme_ligne"], not r["meme_sous_position"], r["recueil"]))
    return out


_VIDES = set("""autre autres pour avec sans dans leur leurs dont etre etat type sorte forme sous non plus
presente presentes presentee isolement article articles produit produits matiere matieres usage usages utilise
destine destines destinee general partie parties ensemble element elements emballe palette palettes carton cartons
piece pieces unite unites solution sterile base prepare preparation liquide poudre melange compose composee
chimique verre metal acier plastique couleur blanc blanche noir taille grand grande petit petite standard medical
medicale industriel industrielle emploi simple double contenant contenu forme""".split())


def _mots(texte: str) -> set[str]:
    """Mots significatifs d'une désignation : minuscules, sans accents, pluriel simple retiré."""
    import re
    import unicodedata
    s = unicodedata.normalize("NFKD", str(texte).lower())
    s = "".join(ch for ch in s if not unicodedata.combining(ch))
    out = set()
    for m in re.findall(r"[a-z]{4,}", s):
        m = m[:-1] if m.endswith(("s", "x")) and len(m) > 4 else m
        if m not in _VIDES:
            out.add(m)
    return out


def decisions_proches(texte: str, code: str, seuil: int = 2):
    """Décisions de classement qui visent une marchandise de même désignation mais une AUTRE position.

    Le contrôle de position (decisions) ne voit que les décisions de la position déclarée ; un précédent
    rendu dans un autre chapitre pour la même marchandise (ex. RTC 062/DGD 2025 : stylo doseur en 90.18
    alors que le D10 déclare 39.26) ne sort que par la désignation. Rapprochement : au moins `seuil`
    mots significatifs communs avec la désignation de la décision.
    """
    c, mots = chiffres(code), _mots(texte)
    out = []
    for r in _kb()["decisions"]:
        codes = [chiffres(x) for x in (r.get("hs_codes") or [r.get("hs_code")]) if x]
        if not codes or any(x[:4] == c[:4] for x in codes):
            continue
        communs = mots & _mots(r.get("designation", ""))
        if len(communs) >= seuil:
            out.append({"reference": r["reference"], "recueil": r["recueil"], "code": r.get("hs_code"),
                        "designation": r.get("designation", ""), "valide_jusqu_au": r.get("valid_to"),
                        "mots": sorted(communs), "autre_chapitre": codes[0][:2] != c[:2]})
    out.sort(key=lambda r: (-len(r["mots"]), not r["autre_chapitre"], r["recueil"]), reverse=False)
    return out


def taux_dd(ligne, code=None):
    """Droit de douane de la ligne, après les mesures inconditionnelles de la LF 2026."""
    if not ligne:
        return None, ""
    for m in mesures_lf2026(code or ligne["code"]):
        if m["applicable"] and m["taux"] is not None and not m["ex"]:
            return round(m["taux"] * 100, 2), f"LF 2026 art. {m['article']}"
    return (0.0 if ligne["dd_exempt"] else round(ligne["dd_rate"] * 100, 2)), "tarif 2016"


def fiche(code: str) -> dict:
    """Fiche complète d'une position tarifaire, tirée des sources officielles."""
    k = _kb()
    c = chiffres(code)
    statut, ligne, remarque = chercher(c)
    chap = int(c[:2]) if len(c) >= 2 else None
    sec = _section(chap) if chap else None
    p = pos(c)
    notes_chap = k["notes_chapitres"].get(str(chap), "")
    tx = taux_en_vigueur(c, ligne if statut in ("exact", "correspondance") else None)
    if statut not in ("exact", "correspondance"):
        tx["dd"], tx["dd_source"] = None, ""
    dd, dd_src = tx["dd"], tx["dd_source"]
    return {
        "code": fmt(c), "statut": statut, "remarque": remarque,
        "section": {"numero": sec["section"], "titre": sec["titre"], "chapitres": sec["chapitres"],
                    "notes": sec["notes"], "notes_citant_position": _cite(sec["notes"], p)} if sec else None,
        "chapitre": {"numero": chap, "titre": notes_chap.split("\n", 1)[0].strip(), "notes": notes_chap,
                     "notes_citant_position": _cite(notes_chap, p)} if chap else None,
        "position": {"code": p, "libelle": k["titres_positions"].get(p, (ligne or {}).get("heading_label", ""))
                     or "position absente de l'édition 2016 (créée par les amendements du SH ; voir la table de corrélation)"},
        "sous_position": f"{c[:4]}.{c[4:6]}" if len(c) >= 6 else None,
        "ligne": {"code": ligne["code"], "unite": ligne["unit"], "libelle": ligne["label"],
                  "hierarchie": ligne.get("context", []), "libelle_complet": ligne["full_label"]} if ligne else None,
        "droit_douane": dd, "droit_douane_source": dd_src,
        "tva": tx["tva"], "tva_source": tx["tva_source"], "autres_taxes": tx["autres_taxes"], "fap": tx["fap"],
        "daps": tx["daps"], "daps_sous_code": daps_lignes(c) if len(c) < 10 else [],
        "lignes_position": [{"code": l["code"], "libelle": " > ".join(l.get("context", [])[1:] + [l["label"]]),
                             "dd": 0 if l["dd_exempt"] else round(l["dd_rate"] * 100)}
                            for l in k["par_position"].get(c[:4], [])],
        "mesures_lf2026": mesures_lf2026(c),
        "decisions": decisions(c),
        "avertissement": ("Sources : tarif DGD 2016 (SH 2012), mise à jour 2020, table de corrélation SH 2022, "
                          "LF 2026, liste DAPS 2019. Vérifier la ligne et les taux dans le tarif en vigueur."),
    }


def famille(declare: str, autre: str) -> dict:
    """Compare deux codes : même chapitre, même position, même sous-position SH6 (SH 2012 ou correspondance)."""
    a, b = chiffres(declare), chiffres(autre)
    n6 = lambda x: CORRESPONDANCES.get(x[:6], x[:6])
    return {"chapitre": a[:2] == b[:2], "position": a[:4] == b[:4],
            "sous_position": a[:6] == b[:6] or n6(a) == n6(b), "a": fmt(a), "b": fmt(b)}


def libelle_sh6(code: str) -> str:
    c = chiffres(code)
    c6 = CORRESPONDANCES.get(c[:6], c[:6])
    l = next((x for d, x in _kb()["lignes"].items() if d.startswith(c6)), None)
    if not l:
        return ""
    ctx = (l.get("context") or []) + [l["label"]]
    # 1 tiret = 5e chiffre ; 2 tirets = 6e chiffre non nul
    return ctx[1] if c6[5] != "0" and len(ctx) > 1 else ctx[0]


def classement(a: dict) -> str:
    """Ligne courte pour la fiche : « Section VI · Chapitre 35 · Position 35.06 »."""
    if not disponible():
        return ""
    f = fiche(a["code_sh"])
    if not f["section"]:
        return ""
    return f"Section {f['section']['numero']} · Ch. {f['chapitre']['numero']} · Pos. {f['position']['code']}"


def texte(f: dict, notes=False) -> str:
    """Rendu texte d'une fiche (ligne de commande)."""
    L = []
    s, ch, p, l = f["section"], f["chapitre"], f["position"], f["ligne"]
    L.append(f"POSITION TARIFAIRE {f['code']}   [{f['statut']}]")
    if f["remarque"]:
        L.append(f"  ⚠ {f['remarque']}")
    if s:
        L.append(f"\nSECTION {s['numero']} — {s['titre']} (chapitres {s['chapitres'][0]} à {s['chapitres'][-1]})")
        for x in s["notes_citant_position"]:
            L.append(f"  Note de section citant {p['code']} : {x}")
    if ch:
        L.append(f"CHAPITRE {ch['numero']} — {ch['titre']}")
        for x in ch["notes_citant_position"]:
            L.append(f"  Note de chapitre citant {p['code']} : {x}")
    L.append(f"POSITION {p['code']} — {p['libelle']}")
    if l:
        L.append(f"LIGNE {l['code']} ({l['unite']}) — {' > '.join(l['hierarchie'] + [l['libelle']])}")
    if f["droit_douane"] is not None:
        L.append(f"DROIT DE DOUANE : {f['droit_douane']:g} %  ({f['droit_douane_source']})")
        L.append(f"TVA : {f['tva']:g} %  ({f['tva_source']})")
        if f["autres_taxes"] or f["fap"]:
            L.append(f"AUTRES TAXES : {f['autres_taxes'] or '—'} · FORMALITÉS (FAP) : {f['fap'] or '—'}")
    if f.get("daps"):
        d = f["daps"]
        L.append(f"DAPS : {d['taux']} % — liste de l'arrêté du 26/01/2019, n° {d['ordre']}"
                 + (" (EX : partie de la ligne seulement)" if d["ex"] else "") + " — vérifier la liste en vigueur")
    L.append(f"\nLignes nationales de la position {p['code']} ({len(f['lignes_position'])}) :")
    for x in f["lignes_position"][:30]:
        mark = "→" if l and x["code"] == l["code"] else " "
        L.append(f" {mark} {x['code']}  {x['dd']:>3} %  {x['libelle'][:100]}")
    for m in f["mesures_lf2026"]:
        L.append(f"\nLoi de finances 2026, art. {m['article']} : {m['mesure']} — {m['portee'][:160]}"
                 + (f" — condition : {m['condition']}" if m.get("condition") else ""))
    L.append(f"\nDécisions de classement sur la position {p['code']} : {len(f['decisions'])}")
    for r in f["decisions"][:12]:
        tag = "même ligne" if r["meme_ligne"] else "même SH6" if r["meme_sous_position"] else ""
        L.append(f"  {r['code']}  {r['reference']} (recueil {r['recueil']}) — {r['designation'][:70]} {('· ' + tag) if tag else ''}")
    if notes:
        if s and s["notes"]:
            L.append(f"\n— Notes de la section {s['numero']} —\n{s['notes']}")
        if ch and ch["notes"]:
            L.append(f"\n— Notes du chapitre {ch['numero']} —\n{ch['notes']}")
    L.append(f"\n{f['avertissement']}")
    return "\n".join(L)
