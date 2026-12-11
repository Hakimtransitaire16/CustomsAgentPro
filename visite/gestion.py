"""Outils de gestion et de finance tirés du cours (knowledge-base/cours/COURS_ECONOMIE_COMPTA_ALGEBRE.md).

Chaque fonction applique une notion du cours à une décision réelle : prix, seuil, point mort,
trésorerie, valeur d'un placement. Les notions et leurs formules sont dans
knowledge-base/data/notions_gestion.json.

Usage en ligne de commande :
  python -m visite gestion point-mort  CF PRIX_UNITAIRE COUT_VARIABLE_UNITAIRE
  python -m visite gestion elasticite  P0 P1 Q0 Q1
  python -m visite gestion seuils      CF A B [PRIX]        # CT = CF + A·y + B·y²
  python -m visite gestion gordon      DIVIDENDE TAUX CROISSANCE
  Leçon 1 (rente) :
  python -m visite gestion retrait     VALEUR TAUX_REEL           # 10000000 0.03 → 300 000 par an
  python -m visite gestion capital     REVENU_ANNUEL TAUX_REEL
  python -m visite gestion epuisement  STOCK RETRAIT [RENDEMENT]
  python -m visite gestion reel        NOMINAL INFLATION          # 0.03 0.096
  python -m visite gestion coherence   MONTANT BASE REF_MIN [REF_MAX]   # 6000 12000 2.5 4
  python -m visite gestion succes      P N                        # 0.01 100
  python -m visite gestion rente       PRIX COUT MARGE [QUANTITE]
  python -m visite gestion tcr         E PRIX_ETRANGERS PRIX_INTERIEURS
  Objectif (knowledge-base/OBJECTIF.md) :
  python -m visite gestion objectif    DEPART CIBLE CROISSANCE    # 1e6 1e11 0.4 → 34,2 ans
  python -m visite gestion valeur      BENEFICE_ANNUEL MULTIPLE   # 5e9 20 → 100 Md
  Veille finance du 07/12/2026 (knowledge-base/cours/VEILLE_FINANCE_2026-12-07.md) :
  python -m visite gestion tcac        DEPART ARRIVEE ANNEES      # 50e6 2.6e9 13 → 35,5 %
  python -m visite gestion versements  VERSEMENT TAUX N [1=début] # 50000 0.12 10 → 877 437
  python -m visite gestion dca         MONTANT PRIX1 PRIX2 …      # 100 10 5 8 → coût moyen 7,06
  python -m visite gestion coe         SANS_RISQUE BETA PRIME_MATURE [PRIME_PAYS]   # 0.0418 1 0.0423 0.0583
  python -m visite gestion devise      RENDEMENT_LOCAL DEPRECIATION
  python -m visite gestion decomposition CA0 MULTIPLE0 CA1 MULTIPLE1
  python -m visite gestion ratios      cle=valeur …               # dette=3 fonds_propres=1 ca=90 ca_n1=100
  Captures du 11/12/2026 (knowledge-base/cours/VEILLE_CAPTURES_2026-12-11.md) :
  python -m visite gestion cascade     P1 P2 P3 …                 # 0.502 0.503 0.511 → part au bout de la chaîne
  python -m visite gestion stock-securite Z ECART_TYPE DELAI [ECART_TYPE_DELAI DEMANDE_MOY]   # 1.65 80 2
  python -m visite gestion prevision   PREVU REEL                 # 1000 1400
  python -m visite gestion per         PER [SANS_RISQUE CROISSANCE]   # 20.5 0.045 0.04
  python -m visite gestion resistance  RESISTIVITE LONGUEUR SECTION [ALPHA TEMPERATURE]   # 2.82e-8 1000 120e-6
  Leçon 1, séance 2 (cours/LECON_01_SEANCE_2.md) :
  python -m visite gestion partage     RENTE TAUX_IMPOT [PART_ETAT_CAPITAL]   # 100 0.78 0.67
  python -m visite gestion redevance-or SHILLINGS PRIX_ONCE [PRIX_BARIL]      # 4 35 0.97
  Livre, partie 1, séance 1 (cours/LIVRE_P1_SEANCE_1.md) :
  python -m visite gestion niveaux     CODE                       # 8415.90.19.00 → 84 | 84.15 | 8415.90 | .19.00
  python -m visite gestion ecart-classement VALEUR DD_A DD_B [TVA] # 60000000 0.15 0.05 → 7 140 000
  Livre, partie 1, séance 2 (cours/LIVRE_P1_SEANCE_2.md) :
  python -m visite gestion pression    DD TVA [DAPS] [VALEUR]     # 0.30 0.19 0 1000000 → 54,7 %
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


# ------------------------------------------------------------------ rente (Leçon 1 — knowledge-base/cours/LECON_01_RENTE_NORVEGE_ALGERIE.md)
def rente_economique(prix: float, cout_complet: float, marge_normale: float, quantite: float = 1) -> float:
    """Notion 1 : rente = (prix − coût complet − marge normale) × quantité. Ce qui reste ne paie aucun effort."""
    return (prix - cout_complet - marge_normale) * quantite


def rendement_reel(nominal: float, inflation: float) -> float:
    """Notion 2 : rendement réel exact (Fisher) = (1 + nominal) / (1 + inflation) − 1 ; ≈ nominal − inflation."""
    return (1 + nominal) / (1 + inflation) - 1


def retrait_soutenable(valeur: float, taux_reel: float) -> float:
    """Notion 2 : retrait annuel qui laisse le capital intact pour toujours (règle norvégienne : 3 %)."""
    if taux_reel <= 0:
        raise ValueError("rendement réel ≤ 0 : aucun retrait n'est soutenable, il faut changer d'actif")
    return valeur * taux_reel


def capital_necessaire(revenu_annuel: float, taux_reel: float) -> float:
    """Notion 2 : capital qui verse un revenu donné pour toujours, V = C / r."""
    return rente_perpetuelle(revenu_annuel, taux_reel)


def duree_epuisement(stock: float, retrait_annuel: float, rendement: float = 0.0) -> float:
    """Notion 2 : années avant épuisement d'un fonds dont on retire plus que le rendement.
    n = −ln(1 − r·V / C) / ln(1 + r) ; sans rendement n = V / C ; infini si C ≤ r·V."""
    if retrait_annuel <= 0:
        raise ValueError("retrait annuel positif exigé")
    if retrait_annuel <= rendement * stock:
        return math.inf
    if rendement == 0:
        return stock / retrait_annuel
    return -math.log(1 - rendement * stock / retrait_annuel) / math.log(1 + rendement)


def taux_change_reel(e: float, prix_etrangers: float, prix_interieurs: float) -> float:
    """Notion 3 : TCR = e × P* / P. S'il baisse, le pays perd en compétitivité (maladie hollandaise)."""
    return e * prix_etrangers / prix_interieurs


def esperance(issues: list[tuple[float, float]]) -> float:
    """Notion 4 : espérance d'un choix, issues = [(probabilité, gain), …] ; le coût d'opportunité se lit par différence."""
    if not math.isclose(sum(p for p, _ in issues), 1, abs_tol=1e-9):
        raise ValueError("les probabilités doivent faire 1")
    return sum(p * x for p, x in issues)


def proba_au_moins_un(p: float, n: int) -> float:
    """Notion 5 (loi de puissance) : chance d'au moins un succès sur n tentatives = 1 − (1 − p)^n."""
    return 1 - (1 - p) ** n


def tentatives_pour(p: float, cible: float = 0.5) -> int:
    """Notion 5 : nombre de tentatives pour atteindre une chance donnée d'au moins un succès."""
    if not 0 < p < 1 or not 0 < cible < 1:
        raise ValueError("probabilités strictement entre 0 et 1 exigées")
    return math.ceil(math.log(1 - cible) / math.log(1 - p) - 1e-12)


def taux_implicite(montant: float, base: float) -> float:
    """Notion 6 : rapport entre un chiffre annoncé et la base dont il est censé venir."""
    if base == 0:
        raise ValueError("base non nulle exigée")
    return montant / base


def controle_coherence(montant: float, base: float, ref_min: float, ref_max: float | None = None) -> dict:
    """Notion 6 : compare le taux implicite (ou le prix unitaire) à une fourchette de référence.
    Exemple douane : valeur ÷ poids comparé au prix de marché au kg. Verdict + écart (taux ÷ borne franchie)."""
    t = taux_implicite(montant, base)
    hi = ref_min if ref_max is None else ref_max
    if t < ref_min:
        return dict(taux=t, verdict="anormalement bas", ecart=t / ref_min)
    if t > hi:
        return dict(taux=t, verdict="anormalement élevé", ecart=t / hi)
    return dict(taux=t, verdict="cohérent", ecart=1.0)


# ------------------------------------------------------------------ objectif (knowledge-base/OBJECTIF.md)
def annees_pour(depart: float, cible: float, croissance: float) -> float:
    """Années pour passer de « depart » à « cible » à croissance annuelle constante : ln(cible/depart) / ln(1+g).
    Exemple : 1 M$ → 100 Md$ (× 100 000) à 20 % par an = 63,1 ans ; à 40 % = 34,2 ans."""
    if depart <= 0 or cible <= depart or croissance <= 0:
        raise ValueError("départ > 0, cible > départ et croissance > 0 exigés")
    return math.log(cible / depart) / math.log(1 + croissance)


def valeur_entreprise(benefice_annuel: float, multiple: float = 20.0) -> float:
    """Valeur d'une entreprise ≈ bénéfice net annuel × multiple (PER). 5 Md$ × 20 = 100 Md$."""
    return benefice_annuel * multiple


def benefice_necessaire(valeur: float, multiple: float = 20.0) -> float:
    """Bénéfice net annuel qu'une entreprise doit dégager pour valoir « valeur » à ce multiple."""
    return valeur / multiple


# ------------------------------------------------------------------ veille finance du 07/12/2026
# Analyse de 55 captures (Devidasan, Slegers, Toto Wolff, Damodaran) :
# knowledge-base/cours/VEILLE_FINANCE_2026-12-07.md ; registre R3 : knowledge-base/data/controle_chiffres.json.
def tcac(depart: float, arrivee: float, annees: float) -> float:
    """Taux de croissance annuel composé : (arrivée / départ)^(1/n) − 1.
    Exemple : mise estimée de 50 M$ (2013) devenue 2,6 Md$ (2026) → 35,5 % par an."""
    if depart <= 0 or arrivee <= 0 or annees <= 0:
        raise ValueError("départ, arrivée et durée strictement positifs exigés")
    return (arrivee / depart) ** (1 / annees) - 1


def valeur_future_versements(versement: float, taux: float, n: int, debut: bool = False) -> float:
    """Valeur acquise par n versements égaux capitalisés : V × ((1 + r)^n − 1) / r, × (1 + r) s'ils ont lieu
    en début de période. 50 000 par an à 12 % pendant 10 ans : 877 437 (fin) ou 982 729 (début)."""
    if taux == 0:
        v = versement * n
    else:
        v = versement * ((1 + taux) ** n - 1) / taux
    return v * (1 + taux) if debut else v


def cout_moyen_periodique(montant: float, prix: list[float]) -> dict:
    """Versement d'un montant fixe à chaque période (SIP, « dollar-cost averaging ») : on achète plus d'unités
    quand le prix baisse. Coût moyen = moyenne harmonique des prix, toujours ≤ prix moyen (arithmétique).
    Cela lisse le risque de calendrier ; cela n'augmente pas le rendement attendu."""
    if montant <= 0 or not prix or any(p <= 0 for p in prix):
        raise ValueError("montant et prix strictement positifs exigés")
    unites = sum(montant / p for p in prix)
    return dict(unites=unites, investi=montant * len(prix), cout_moyen=montant * len(prix) / unites,
                prix_moyen=sum(prix) / len(prix))


def cout_fonds_propres(sans_risque: float, beta: float, prime_mature: float, prime_pays: float = 0.0) -> float:
    """Rendement exigé par un actionnaire (MEDAF élargi au risque pays, méthode Damodaran) :
    k = taux sans risque + β × (prime d'un marché mature + prime pays).
    Algérie, janvier 2026 : 4,18 % + 1 × (4,23 % + 5,83 %) = 14,24 % en dollars."""
    return sans_risque + beta * (prime_mature + prime_pays)


def rendement_en_devise(rendement_local: float, depreciation: float) -> float:
    """Rendement mesuré en monnaie forte d'un placement en monnaie locale (R1) :
    (1 + rendement local) / (1 + dépréciation de la monnaie locale) − 1."""
    return (1 + rendement_local) / (1 + depreciation) - 1


def decomposition_valeur(ca0: float, multiple0: float, ca1: float, multiple1: float) -> dict:
    """Valeur = chiffre d'affaires × multiple. Sépare ce que la hausse doit à l'activité (CA) et à la
    réévaluation (multiple) ; la part se lit en logarithmes, qui s'additionnent."""
    if min(ca0, multiple0, ca1, multiple1) <= 0:
        raise ValueError("valeurs strictement positives exigées")
    f_ca, f_m = ca1 / ca0, multiple1 / multiple0
    total = f_ca * f_m
    part_m = math.log(f_m) / math.log(total) if total != 1 else 0.0
    return dict(valeur0=ca0 * multiple0, valeur1=ca1 * multiple1, facteur_total=total,
                facteur_ca=f_ca, facteur_multiple=f_m, part_multiple=part_m)


SEUILS_ALERTE = dict(endettement=2.0, liquidite=1.0, incorporels=0.5, couverture_interets=3.0, dette_nette_fcf=5.0)


def _croissance(x1: float | None, x0: float | None) -> float | None:
    return None if x1 is None or not x0 else x1 / x0 - 1


def ratios_alerte(c: dict, seuils: dict | None = None) -> list[dict]:
    """Signaux d'alerte des états financiers (Pieter Slegers, « Red Flags », novembre 2026), appliqués à un
    client avant de lui faire crédit. `c` contient ce qu'on a, exercice n et n−1 (suffixe _n1) :
    dette, fonds_propres, actif_courant, passif_courant, incorporels, total_actif, ca, creances,
    fournisseurs, charges_exploitation, resultat_net, flux_exploitation.
    Seuils d'usage, à comparer à la médiane du secteur : une banque ou une grande surface les franchit normalement."""
    s = {**SEUILS_ALERTE, **(seuils or {})}
    g = c.get
    alertes: list[dict] = []

    def alerte(code, valeur, seuil, message):
        alertes.append(dict(code=code, valeur=valeur, seuil=seuil, message=message))

    if g("dette") is not None and g("fonds_propres"):
        r = g("dette") / g("fonds_propres")
        if g("fonds_propres") < 0 or r > s["endettement"]:
            alerte("BIL-1", r, s["endettement"], "Endettement excessif (dette / fonds propres)")
    if g("actif_courant") is not None and g("passif_courant"):
        r = g("actif_courant") / g("passif_courant")
        if r < s["liquidite"]:
            alerte("BIL-2", r, s["liquidite"], "Liquidité générale faible : dettes à court terme mal couvertes")
    if g("incorporels") is not None and g("total_actif"):
        r = g("incorporels") / g("total_actif")
        if r > s["incorporels"]:
            alerte("BIL-3", r, s["incorporels"], "Actif dominé par les incorporels (écarts d'acquisition)")
    g_ca = _croissance(g("ca"), g("ca_n1"))
    for code, cle, message in (("BIL-4", "creances", "Créances clients plus rapides que le chiffre d'affaires : encaissement en question"),
                               ("TFT-4", "fournisseurs", "Dettes fournisseurs plus rapides que le chiffre d'affaires : paiements retardés"),
                               ("RES-5", "charges_exploitation", "Charges d'exploitation plus rapides que le chiffre d'affaires")):
        gx = _croissance(g(cle), g(cle + "_n1"))
        if gx is not None and g_ca is not None and gx > g_ca:
            alerte(code, gx, g_ca, message)
    if g_ca is not None and g_ca < 0:
        alerte("RES-1", g_ca, 0.0, "Chiffre d'affaires en baisse")
    if g("resultat_net") is not None and g("resultat_net") < 0:
        alerte("RES-2", g("resultat_net"), 0.0, "Résultat net négatif")
    if g("flux_exploitation") is not None:
        if g("flux_exploitation") < 0:
            alerte("TFT-1", g("flux_exploitation"), 0.0, "Flux de trésorerie d'exploitation négatif")
        elif g("resultat_net") is not None and g("resultat_net") > 0 and g("flux_exploitation") < g("resultat_net"):
            alerte("TFT-2", g("flux_exploitation") / g("resultat_net"), 1.0,
                   "Bénéfice non converti en trésorerie (flux d'exploitation < résultat net)")
    # Slegers, « How to analyze a balance sheet » (captures du 11/12/2026) : couverture des intérêts, dette nette / FCF
    if g("resultat_exploitation") is not None and g("charges_interets"):
        r = g("resultat_exploitation") / g("charges_interets")
        if r < s["couverture_interets"]:
            alerte("COUV-1", r, s["couverture_interets"], "Intérêts mal couverts par le résultat d'exploitation")
    if g("dette_nette") is not None and g("dette_nette") > 0 and g("flux_tresorerie_disponible") is not None:
        fcf = g("flux_tresorerie_disponible")
        r = math.inf if fcf <= 0 else g("dette_nette") / fcf
        if r > s["dette_nette_fcf"]:
            alerte("DET-1", r, s["dette_nette_fcf"], "Dette nette longue à rembourser avec le flux de trésorerie disponible (années)")
    return alertes


# ------------------------------------------------------------------ captures du 11/12/2026
def interet_chaine(parts: list[float]) -> float:
    """Part économique au bout d'une cascade de holdings : produit des parts de capital (sans participations croisées)."""
    return math.prod(parts)


def interet_integre(detentions: dict[str, dict[str, float]], ultime: str) -> dict[str, float]:
    """Part économique ultime de `ultime` dans chaque société, participations croisées et autodétention comprises.

    detentions[societe][detenteur] = part du capital (0 à 1). Un détenteur qui n'est ni `ultime` ni une société
    de `detentions` est un porteur extérieur (flottant). On résout v = b + A·v (v : part de `ultime` dans chaque
    société) par élimination de Gauss-Jordan. Méthode des participations intégrées (Brioschi, Buzzacchi et
    Colombo, 1989)."""
    soc = list(detentions)
    idx = {s: i for i, s in enumerate(soc)}
    n = len(soc)
    m = [[0.0] * (n + 1) for _ in range(n)]
    for i, s in enumerate(soc):
        m[i][i] += 1.0
        for h, p in detentions[s].items():
            if h == ultime:
                m[i][n] += p
            elif h in idx:
                m[i][idx[h]] -= p
    for c in range(n):
        piv = max(range(c, n), key=lambda r: abs(m[r][c]))
        if abs(m[piv][c]) < 1e-12:
            raise ValueError("système singulier : cercle de participations sans porteur extérieur")
        m[c], m[piv] = m[piv], m[c]
        for r in range(n):
            if r != c and m[r][c]:
                f = m[r][c] / m[c][c]
                for k in range(c, n + 1):
                    m[r][k] -= f * m[c][k]
    return {s: m[i][n] / m[i][i] for i, s in enumerate(soc)}


def variabilite(serie: list[float]) -> dict:
    """Moyenne, écart-type (population) et coefficient de variation d'une série de demande."""
    moy = sum(serie) / len(serie)
    et = math.sqrt(sum((x - moy) ** 2 for x in serie) / len(serie))
    return dict(moyenne=moy, ecart_type=et, cv=et / moy if moy else math.inf)


def stock_securite(z: float, ecart_type: float, delai: float, ecart_type_delai: float = 0.0,
                   demande_moyenne: float = 0.0) -> float:
    """Stock de sécurité : z · √(L·σ_d² + d̄²·σ_L²). Avec un délai fixe : z · σ_d · √L.
    z = 1,65 pour 95 % de service (loi normale) ; σ_d et d̄ par période ; L et σ_L en périodes."""
    return z * math.sqrt(delai * ecart_type ** 2 + demande_moyenne ** 2 * ecart_type_delai ** 2)


def erreur_prevision(prevu: float, reel: float) -> dict:
    """Écart, biais (rapporté à la prévision) et erreur absolue en % du réel (base de la MAPE)."""
    ecart = reel - prevu
    return dict(ecart=ecart, biais=ecart / prevu if prevu else math.inf, erreur_relative=abs(ecart) / reel if reel else math.inf)


def mape(prevus: list[float], reels: list[float]) -> float:
    """Erreur absolue moyenne en pourcentage (périodes à demande nulle exclues)."""
    e = [abs(r - p) / r for p, r in zip(prevus, reels) if r]
    return sum(e) / len(e)


def rendement_benefices(per: float) -> float:
    """Rendement des bénéfices (earnings yield) : 1 / PER."""
    return 1 / per


def prime_risque_implicite(per: float, sans_risque: float, croissance: float = 0.0) -> float:
    """Prime de risque actions implicite ≈ 1/PER + g − taux sans risque (Gordon, bénéfice entièrement distribuable)."""
    return 1 / per + croissance - sans_risque


def resistance_conducteur(resistivite: float, longueur: float, section: float, alpha: float = 0.0,
                          temperature: float = 20.0, reference: float = 20.0) -> float:
    """R = ρ·L/A · [1 + α(T − T0)] (Pouillet). ρ en Ω·m, L en m, A en m², α en 1/°C."""
    return resistivite * longueur / section * (1 + alpha * (temperature - reference))


def pertes_joule(courant: float, resistance: float) -> float:
    """Puissance perdue en chaleur : P = R·I² (watts)."""
    return resistance * courant ** 2


# ------------------------------------------------------------------ Leçon 1, séance 2 : la rente revient à celui qui sait
OR_FIN_LIVRE_G = 7.32238      # or fin d'un souverain (livre-or), en grammes
GRAMMES_PAR_ONCE = 31.1035    # once troy
BARILS_PAR_TONNE = 7.33       # brut moyen (facteur de conversion usuel)


def redevance_or_usd(shillings_or: float, prix_once_usd: float) -> float:
    """Valeur en dollars d'une redevance fixée en shillings-or (20 shillings = 1 livre-or = 7,32238 g d'or fin)."""
    return shillings_or / 20 * OR_FIN_LIVRE_G / GRAMMES_PAR_ONCE * prix_once_usd


def part_valeur_brute(redevance_par_tonne: float, prix_baril: float, barils_par_tonne: float = BARILS_PAR_TONNE) -> float:
    """Part de la valeur brute d'une tonne de brut payée au propriétaire du sol (redevance ÷ valeur de la tonne)."""
    return redevance_par_tonne / (prix_baril * barils_par_tonne)


def partage_rente(rente: float, taux_impot: float, part_etat_capital: float = 0.0) -> dict:
    """Partage d'une rente (bénéfice après tous les coûts) entre l'État et l'exploitant.
    L'État prend l'impôt, puis sa part du capital de l'exploitant sur ce qui reste."""
    impot = rente * taux_impot
    dividende_etat = (rente - impot) * part_etat_capital
    etat = impot + dividende_etat
    return dict(rente=rente, impot=impot, dividende_etat=dividende_etat, etat=etat,
                exploitant=rente - etat, part_etat=etat / rente if rente else 0.0)



# ------------------------------------------------------------------ Livre, partie 1 : le Système harmonisé
def niveaux_sh(code: str) -> dict:
    """Découpe un code tarifaire en ses niveaux : chapitre (2 chiffres), position (4),
    sous-position SH (6, identique dans tous les pays du SH) et partie nationale (au-delà de 6).
    Un code de moins de 6 chiffres n'est pas une sous-position complète : il ne se déclare pas."""
    c = "".join(ch for ch in str(code) if ch.isdigit())
    if len(c) < 2:
        raise ValueError("Un code SH compte au moins 2 chiffres (le chapitre).")
    return {
        "chapitre": c[:2],
        "position": f"{c[:2]}.{c[2:4]}" if len(c) >= 4 else None,
        "sous_position_sh": f"{c[:4]}.{c[4:6]}" if len(c) >= 6 else None,
        "nationale": c[6:] or None,
        "chiffres_mondiaux": min(len(c), 6),
        "chiffres_nationaux": max(len(c) - 6, 0),
        "declarable": len(c) >= 6,
    }


def ecart_classement(valeur: float, dd_a: float, dd_b: float, tva: float = 0.19) -> dict:
    """Coût d'un classement dans la position A plutôt que B, à valeur en douane égale.
    La TVA se calcule sur (valeur + droit de douane) : l'écart de droit est donc aussi taxé à la TVA.
    Approximation (droit seul) : V × (A − B). Exact (droit + TVA induite) : V × (A − B) × (1 + TVA)."""
    ecart_dd = valeur * (dd_a - dd_b)
    ecart_tva = ecart_dd * tva
    return {"ecart_dd": ecart_dd, "ecart_tva": ecart_tva, "total": ecart_dd + ecart_tva,
            "approximation": ecart_dd}


def pression_ligne(dd: float, tva: float, daps: float = 0.0) -> dict:
    """Charge à l'importation lue sur une ligne du tarif, en % de la valeur en douane.
    La TVA porte sur (valeur + DD + DAPS) : exact = (1 + DD + DAPS) × (1 + TVA) − 1.
    L'approximation courante additionne les taux (DD + DAPS + TVA) et oublie la TVA sur le droit."""
    exact = (1 + dd + daps) * (1 + tva) - 1
    approx = dd + daps + tva
    return {"exact": exact, "approximation": approx, "ecart": exact - approx}

# ------------------------------------------------------------------ ligne de commande
def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__)
        return 1
    op, *v = argv
    if op == "niveaux":
        r = niveaux_sh(v[0])
        print(f"Chapitre {r['chapitre']} | position {r['position'] or '—'} | sous-position SH {r['sous_position_sh'] or '—'}"
              f" | partie nationale {r['nationale'] or '—'} ({r['chiffres_mondiaux']} chiffres mondiaux,"
              f" {r['chiffres_nationaux']} nationaux{'' if r['declarable'] else ' ; incomplet, non déclarable'})")
        return 0
    if op == "ratios":
        comptes = {k: float(x) for k, x in (a.split("=", 1) for a in v)}
        res = ratios_alerte(comptes)
        if not res:
            print("Aucun signal d'alerte sur les comptes fournis.")
        for a in res:
            print(f"{a['code']} : {a['message']} (mesure {a['valeur']:,.3f} ; repère {a['seuil']:,.3f})")
        return 0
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
    elif op == "retrait":
        print(f"Retrait soutenable : {retrait_soutenable(n[0], n[1]):,.2f} par an, pour toujours")
    elif op == "capital":
        print(f"Capital nécessaire : {capital_necessaire(n[0], n[1]):,.2f}")
    elif op == "ecart-classement":
        r = ecart_classement(*n)
        print(f"Écart de droit : {r['ecart_dd']:,.0f} ; TVA induite : {r['ecart_tva']:,.0f} ; "
              f"total : {r['total']:,.0f} (approximation droit seul : {r['approximation']:,.0f})")
    elif op == "pression":
        dd, tva, *reste = n
        daps = reste[0] if reste else 0.0
        r = pression_ligne(dd, tva, daps)
        msg = f"Charge exacte : {r['exact']:.2%} de la valeur (addition des taux : {r['approximation']:.2%}, écart {r['ecart']:.2%})"
        if len(reste) > 1:
            msg += f" ; sur {reste[1]:,.0f} : {reste[1] * r['exact']:,.0f}"
        print(msg)
    elif op == "epuisement":
        d = duree_epuisement(*n)
        print("Le fonds ne s'épuise jamais (retrait ≤ rendement)" if math.isinf(d) else f"Épuisement en {d:,.1f} ans")
    elif op == "reel":
        print(f"Rendement réel : {rendement_reel(n[0], n[1]):.2%}")
    elif op == "coherence":
        r = controle_coherence(*n)
        print(f"Taux implicite : {r['taux']:,.4f} — {r['verdict']} (écart × {r['ecart']:,.2f})")
    elif op == "succes":
        print(f"Au moins un succès : {proba_au_moins_un(n[0], int(n[1])):.1%} ; "
              f"tentatives pour 50 % : {tentatives_pour(n[0])}")
    elif op == "rente":
        print(f"Rente : {rente_economique(*n):,.2f}")
    elif op == "tcr":
        print(f"Taux de change réel : {taux_change_reel(*n):.4f}")
    elif op == "objectif":
        print(f"Années nécessaires : {annees_pour(*n):,.1f} (× {n[1] / n[0]:,.0f} à {n[2]:.0%} par an)")
    elif op == "valeur":
        print(f"Valeur de l'entreprise : {valeur_entreprise(*n):,.0f}")
    elif op == "tcac":
        print(f"Croissance annuelle composée : {tcac(*n):.2%} (× {n[1] / n[0]:,.1f} en {n[2]:g} ans)")
    elif op == "versements":
        debut = len(n) > 3 and n[3] == 1
        print(f"Valeur acquise : {valeur_future_versements(n[0], n[1], int(n[2]), debut):,.2f} "
              f"(versements en {'début' if debut else 'fin'} de période)")
    elif op == "dca":
        r = cout_moyen_periodique(n[0], n[1:])
        print(f"Unités : {r['unites']:,.3f} ; coût moyen : {r['cout_moyen']:,.4f} ; prix moyen : {r['prix_moyen']:,.4f}")
    elif op == "coe":
        print(f"Coût des fonds propres : {cout_fonds_propres(*n):.2%}")
    elif op == "devise":
        print(f"Rendement en monnaie forte : {rendement_en_devise(*n):.2%}")
    elif op == "decomposition":
        r = decomposition_valeur(*n)
        print(f"Valeur × {r['facteur_total']:,.2f} : activité × {r['facteur_ca']:,.2f}, multiple × {r['facteur_multiple']:,.2f} "
              f"(part du multiple : {r['part_multiple']:.0%})")
    elif op == "cascade":
        p = interet_chaine(n)
        print(f"Part économique au bout de la chaîne : {p:.2%} ; levier de contrôle : × {1 / p:,.1f}")
    elif op == "stock-securite":
        print(f"Stock de sécurité : {stock_securite(*n):,.1f} unités")
    elif op == "prevision":
        r = erreur_prevision(*n)
        print(f"Écart : {r['ecart']:+,.0f} ; biais : {r['biais']:+.1%} de la prévision ; erreur : {r['erreur_relative']:.1%} du réel")
    elif op == "per":
        msg = f"Rendement des bénéfices : {rendement_benefices(n[0]):.2%}"
        if len(n) > 1:
            msg += f" ; prime de risque implicite : {prime_risque_implicite(n[0], n[1], n[2] if len(n) > 2 else 0.0):+.2%}"
        print(msg)
    elif op == "resistance":
        r = resistance_conducteur(n[0], n[1], n[2], *(n[3:5]))
        print(f"Résistance : {r:.4f} Ω")
    elif op == "partage":
        r = partage_rente(n[0], n[1], n[2] if len(n) > 2 else 0.0)
        print(f"Rente {r['rente']:,.2f} : État {r['etat']:,.2f} ({r['part_etat']:.1%}), exploitant {r['exploitant']:,.2f}")
    elif op == "redevance-or":
        usd = redevance_or_usd(n[0], n[1])
        msg = f"Redevance : {usd:.3f} $ par tonne"
        if len(n) > 2:
            msg += f" ; part de la valeur brute : {part_valeur_brute(usd, n[2]):.1%}"
        print(msg)
    else:
        print(__doc__)
        return 1
    return 0
