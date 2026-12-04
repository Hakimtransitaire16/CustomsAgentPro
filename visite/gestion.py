"""Outils de gestion et de finance tirés du cours (knowledge-base/cours/COURS_ECONOMIE_COMPTA_ALGEBRE.md).

Chaque fonction applique une notion du cours à une décision réelle : prix, seuil, point mort,
trésorerie, valeur d'un placement. Les notions et leurs formules sont dans
knowledge-base/data/notions_gestion.json.

Usage en ligne de commande :
  python -m visite gestion point-mort  CF PRIX_UNITAIRE COUT_VARIABLE_UNITAIRE
  python -m visite gestion elasticite  P0 P1 Q0 Q1
  python -m visite gestion seuils      CF A B [PRIX]        # CT = CF + A·y + B·y²
  python -m visite gestion gordon      DIVIDENDE TAUX CROISSANCE
"""
from __future__ import annotations

import math


# ------------------------------------------------------------------ demande et élasticités (pages 2, 6, 9)
def elasticite(p0: float, p1: float, q0: float, q1: float) -> float:
    """Élasticité = variation en % de la quantité ÷ variation en % de la cause (prix ou revenu)."""
    if p0 == 0 or q0 == 0 or p1 == p0:
        raise ValueError("valeurs de départ non nulles et cause qui varie exigées")
    return ((q1 - q0) / q0) / ((p1 - p0) / p0)


def elasticite_ponctuelle(derivee: float, cause: float, quantite: float) -> float:
    """E = (dQ/dP) × (P/Q) : formule exacte quand on connaît la fonction de demande."""
    return derivee * cause / quantite


def lire_elasticite_prix(e: float) -> str:
    a = abs(e)
    if a == 0:
        return "rigide : aucune réaction au prix"
    if math.isclose(a, 1, abs_tol=1e-9):
        return "unitaire : la recette totale ne change pas quand le prix change"
    if a > 1:
        return "élastique : une baisse de prix augmente la recette totale"
    return "inélastique : une baisse de prix diminue la recette totale"


def nature_bien(e_revenu: float) -> str:
    """Classement par l'élasticité-revenu (pages 2, 6, 7)."""
    if e_revenu < 0:
        return "bien inférieur"
    if e_revenu <= 1:
        return "bien de première nécessité" if e_revenu < 1 else "bien normal (élasticité unitaire)"
    return "bien de luxe"


def nature_lien(e_croisee: float) -> str:
    if e_croisee > 0:
        return "substituts"
    if e_croisee < 0:
        return "compléments"
    return "indépendants"


# ------------------------------------------------------------------ choix optimal (pages 5, 8)
def optimum_cobb_douglas(revenu: float, px: float, py: float, a: float = 0.5) -> tuple[float, float]:
    """U = x^a·y^(1−a) : on dépense la part a du revenu en x. Donne (x*, y*)."""
    if not 0 < a < 1 or min(revenu, px, py) <= 0:
        raise ValueError("0 < a < 1 et revenu, prix positifs")
    return a * revenu / px, (1 - a) * revenu / py


# ------------------------------------------------------------------ producteur (pages 3, 9, 10)
def cout_minimum(q: float, w: float, r: float) -> dict:
    """Q = L^0,5·K^0,5 : combinaison la moins chère pour produire q (condition TMST = w/r)."""
    if min(q, w, r) <= 0:
        raise ValueError("valeurs positives exigées")
    l = q * math.sqrt(r / w)
    k = q * math.sqrt(w / r)
    return {"L": l, "K": k, "cout": w * l + r * k}


def seuils_quadratiques(cf: float, a: float, b: float, prix: float | None = None) -> dict:
    """CT = CF + a·y + b·y² (b > 0). Seuils de fermeture et de rentabilité, offre, décision au prix donné."""
    if b <= 0 or cf < 0:
        raise ValueError("b > 0 et CF ≥ 0 exigés")
    res = {
        "seuil_fermeture": a,                                   # min du CVM = a + b·y, atteint pour y → 0
        "seuil_rentabilite": a + 2 * math.sqrt(cf * b),         # min du CM, atteint pour y = √(CF/b)
        "quantite_rentabilite": math.sqrt(cf / b),
    }
    if prix is not None:
        if prix <= a:
            res.update(quantite=0.0, profit=-cf, decision="arrêter : le prix ne couvre pas le coût variable")
        else:
            y = (prix - a) / (2 * b)                            # P = Cm = a + 2b·y
            profit = prix * y - (cf + a * y + b * y * y)
            res.update(quantite=y, profit=profit,
                       decision="produire avec profit" if profit >= 0 else
                       "produire à perte : on perd moins qu'en arrêtant (perte = CF)")
    return res


def point_mort(charges_fixes: float, prix_unitaire: float, cout_variable_unitaire: float) -> dict:
    """Quantité et chiffre d'affaires à partir desquels l'activité ne perd plus d'argent."""
    marge = prix_unitaire - cout_variable_unitaire
    if marge <= 0:
        raise ValueError("le prix doit dépasser le coût variable unitaire, sinon aucun point mort")
    q = charges_fixes / marge
    return {"quantite": q, "chiffre_affaires": q * prix_unitaire,
            "marge_unitaire": marge, "taux_marge": marge / prix_unitaire}


# ------------------------------------------------------------------ comptabilité (pages 11 à 13)
def soldes_successifs(solde_initial: float, mouvements: list[tuple[str, float, float]]) -> list[dict]:
    """Compte en colonnes mariées. mouvements = (libellé, débit, crédit). Solde positif = débiteur."""
    s, lignes = solde_initial, []
    for libelle, debit, credit in mouvements:
        s += debit - credit
        lignes.append({"libelle": libelle, "debit": debit, "credit": credit, "solde": s,
                       "sens": "débiteur" if s > 0 else "créditeur" if s < 0 else "soldé"})
    return lignes


def controler_compte_tresorerie(ecritures: list[dict]) -> list[dict]:
    """Repère les écritures mal placées d'un compte Caisse ou Banque.
    Chaque écriture : {"libelle", "montant", "colonne": "debit"|"credit", "flux": "entree"|"sortie"}.
    Règle : l'argent qui entre va au débit, l'argent qui sort va au crédit."""
    attendu = {"entree": "debit", "sortie": "credit"}
    return [e | {"colonne_correcte": attendu[e["flux"]]} for e in ecritures if e["colonne"] != attendu[e["flux"]]]


def solde_initial_depuis_releve(solde_final: float, mouvements_nets: list[float]) -> float:
    """Retrouve le solde de départ à partir d'un solde connu plus tard et des mouvements corrigés."""
    return solde_final - sum(mouvements_nets)


# ------------------------------------------------------------------ finance (séries géométriques, sujet ESCF)
def valeur_actuelle(flux: list[float], taux: float) -> float:
    """Somme des flux futurs ramenés à aujourd'hui (flux[0] reçu dans 1 an)."""
    return sum(f / (1 + taux) ** (t + 1) for t, f in enumerate(flux))


def rente_perpetuelle(flux_annuel: float, taux: float) -> float:
    if taux <= 0:
        raise ValueError("taux positif exigé")
    return flux_annuel / taux


def gordon(dividende: float, taux: float, croissance: float) -> float:
    """Valeur d'une action P = D/(r − g). Sans sens si g ≥ r : la série diverge (bulle)."""
    if croissance >= taux:
        raise ValueError("croissance ≥ taux exigé : la série diverge, le modèle ne donne pas de prix")
    return dividende / (taux - croissance)


# ------------------------------------------------------------------ ligne de commande
def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__)
        return 1
    op, *v = argv
    n = [float(x) for x in v]
    if op == "point-mort":
        r = point_mort(*n)
        print(f"Point mort : {r['quantite']:,.2f} unités, CA {r['chiffre_affaires']:,.2f} "
              f"(marge unitaire {r['marge_unitaire']:,.2f}, taux {r['taux_marge']:.1%})")
    elif op == "elasticite":
        e = elasticite(*n)
        print(f"Élasticité : {e:.3f} — {lire_elasticite_prix(e)}")
    elif op == "seuils":
        r = seuils_quadratiques(*n)
        for k, x in r.items():
            print(f"{k} : {x:,.2f}" if isinstance(x, float) else f"{k} : {x}")
    elif op == "gordon":
        print(f"Valeur de l'action : {gordon(*n):,.2f}")
    else:
        print(__doc__)
        return 1
    return 0
