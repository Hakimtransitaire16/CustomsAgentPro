"""Tests des outils de gestion : chaque cas reprend un exercice corrigé du cours."""
import unittest

from visite import gestion as g


class TestGestion(unittest.TestCase):
    def test_elasticite_page2(self):
        self.assertAlmostEqual(g.elasticite(200, 220, 100, 90), -1)
        self.assertAlmostEqual(g.elasticite(30000, 36000, 10, 9), -0.5)
        self.assertEqual(g.nature_bien(-0.5), "bien inférieur")
        self.assertIn("unitaire", g.lire_elasticite_prix(-1))

    def test_elasticite_ponctuelle_page6(self):
        # x = R/(2Px), R = 100, Px = 5 : dx/dPx = -2, E = -1
        self.assertAlmostEqual(g.elasticite_ponctuelle(-2, 5, 10), -1)

    def test_optimum_page5(self):
        self.assertEqual(g.optimum_cobb_douglas(100, 5, 10), (10, 5))
        self.assertEqual(g.optimum_cobb_douglas(120, 3, 6), (20, 10))

    def test_cout_minimum_page10(self):
        r = g.cout_minimum(20, 4, 1)
        self.assertAlmostEqual(r["L"], 10)
        self.assertAlmostEqual(r["K"], 40)
        self.assertAlmostEqual(r["cout"], 80)

    def test_seuils_page10(self):
        r = g.seuils_quadratiques(100, 2, 1, prix=30)
        self.assertAlmostEqual(r["seuil_fermeture"], 2)
        self.assertAlmostEqual(r["seuil_rentabilite"], 22)
        self.assertAlmostEqual(r["quantite"], 14)
        self.assertAlmostEqual(r["profit"], 96)
        perte = g.seuils_quadratiques(100, 2, 1, prix=20)
        self.assertAlmostEqual(perte["profit"], -19)
        exo = g.seuils_quadratiques(50, 4, 0.5, prix=14)
        self.assertAlmostEqual(exo["quantite"], 10)
        self.assertAlmostEqual(exo["profit"], 0)
        self.assertAlmostEqual(exo["seuil_rentabilite"], 14)

    def test_point_mort(self):
        r = g.point_mort(1000, 50, 30)
        self.assertAlmostEqual(r["quantite"], 50)
        self.assertAlmostEqual(r["chiffre_affaires"], 2500)

    def test_caisse_volubilis_page12(self):
        mouv = [("vente", 1600, 0), ("retrait banque", 4000, 0), ("eau", 0, 680), ("versement", 0, 3000),
                ("Omari", 930, 0), ("achat", 0, 4100), ("loyer", 1300, 0), ("vidange", 0, 600)]
        self.assertEqual(g.soldes_successifs(3500, mouv)[-1]["solde"], 2950)
        banque = [("retrait", 0, 4000), ("SODBI", 0, 750), ("tel", 0, 1000), ("versement", 3000, 0),
                  ("transport", 0, 120), ("SODBI", 0, 250), ("camionnette", 0, 50000)]
        fin = g.soldes_successifs(31000, banque)[-1]
        self.assertEqual(fin["solde"], -22120)
        self.assertEqual(fin["sens"], "créditeur")

    def test_rapprochement_page13(self):
        ecr = [{"libelle": "téléphone", "montant": 5478, "colonne": "debit", "flux": "sortie"},
               {"libelle": "ventes", "montant": 4790, "colonne": "debit", "flux": "entree"},
               {"libelle": "intérêts reçus", "montant": 224, "colonne": "credit", "flux": "entree"}]
        erreurs = g.controler_compte_tresorerie(ecr)
        self.assertEqual([e["libelle"] for e in erreurs], ["téléphone", "intérêts reçus"])
        self.assertEqual(g.solde_initial_depuis_releve(-1200, [-3400, 4790, -5478, 12850, -17962]), 8000)

    def test_finance(self):
        self.assertAlmostEqual(g.rente_perpetuelle(100, 0.05), 2000)
        self.assertAlmostEqual(g.gordon(5, 0.10, 0.05), 100)
        with self.assertRaises(ValueError):
            g.gordon(5, 0.05, 0.06)
        self.assertAlmostEqual(g.valeur_actuelle([110], 0.10), 100)


class TestLecon1Rente(unittest.TestCase):
    """Leçon 1 — la rente (Norvège × Algérie) : chaque cas reprend un exercice corrigé de la leçon."""

    def test_rente_economique_notion1(self):
        self.assertAlmostEqual(g.rente_economique(160, 100, 15, 1000), 45000)
        self.assertAlmostEqual(g.rente_economique(30000, 18000, 4000, 400), 3_200_000)

    def test_retrait_soutenable_notion2(self):
        self.assertAlmostEqual(g.retrait_soutenable(10_000_000, 0.03), 300_000)
        self.assertAlmostEqual(g.capital_necessaire(48_000, 0.03), 1_600_000)
        self.assertAlmostEqual(579.4 / 21268, 0.0272, places=4)  # Norvège, budget 2026
        with self.assertRaises(ValueError):
            g.retrait_soutenable(1_000_000, g.rendement_reel(0.03, 0.096))

    def test_rendement_reel_notion2(self):
        self.assertAlmostEqual(g.rendement_reel(0.03, 0.096), -0.0602, places=4)  # exact ; ≈ −6,6 % en approché
        self.assertAlmostEqual(g.rendement_reel(0.04, 0.06), -0.0189, places=4)

    def test_duree_epuisement_notion2(self):
        self.assertAlmostEqual(g.duree_epuisement(1_600_000, 80_000, 0.03), 31.0, places=1)
        self.assertAlmostEqual(g.duree_epuisement(4408.5, 1232.5), 3.58, places=2)  # FRR
        self.assertTrue(g.duree_epuisement(1000, 30, 0.03) == float("inf"))

    def test_taux_change_reel_notion3(self):
        self.assertAlmostEqual(g.taux_change_reel(1, 100, 120), 0.8333, places=4)
        self.assertAlmostEqual(g.taux_change_reel(1.05, 1.02, 1.10), 0.9736, places=4)

    def test_esperance_notion4(self):
        self.assertAlmostEqual(g.esperance([(0.3, 5_000_000), (0.7, 400_000)]), 1_780_000)

    def test_loi_de_puissance_notion5(self):
        self.assertAlmostEqual(g.proba_au_moins_un(0.01, 100), 0.634, places=3)
        self.assertAlmostEqual(g.proba_au_moins_un(0.01, 33), 0.282, places=3)
        self.assertAlmostEqual(g.proba_au_moins_un(0.10, 7), 0.522, places=3)
        self.assertEqual(g.tentatives_pour(0.02), 35)
        self.assertEqual(g.tentatives_pour(0.05), 14)

    def test_controle_coherence_notion6(self):
        self.assertAlmostEqual(g.taux_implicite(1.55, 70), 0.0221, places=4)       # phosphate
        r = g.controle_coherence(500, 4000, 0.011)                                   # exode : 12,5 % contre 1,1 %
        self.assertEqual(r["verdict"], "anormalement élevé")
        v = g.controle_coherence(6000, 12000, 2.5, 4.0)                              # colle à 0,50 €/kg
        self.assertEqual(v["verdict"], "anormalement bas")
        self.assertAlmostEqual(v["ecart"], 0.2)
        self.assertEqual(g.controle_coherence(3, 1, 2.5, 4)["verdict"], "cohérent")


if __name__ == "__main__":
    unittest.main()


class TestTexteArabe(unittest.TestCase):
    """Cas réel du 05/12/2026 : 21 268 lu « 268 21 » dans la Séance 1."""

    def test_nombre(self):
        from visite import texte_ar as t
        self.assertEqual(t.nombre(21268), "21 268")
        self.assertEqual(t.nombre(1000000), "1 000 000")
        self.assertEqual(t.nombre(579.4, 1), "579,4")
        self.assertEqual(t.nombre(-0.0602 * 100, 2), "⁦−6,02⁩")

    def test_calcul(self):
        from visite import texte_ar as t
        ligne = t.calcul("579,4 ÷ 21 268 = 2,72%")
        self.assertEqual(ligne, "⁦579,4 ÷ 21 268 = 2,72%⁩")
        self.assertNotIn("21 268", ligne)
        self.assertEqual(t.corriger_milliers("1 030 000 - 30 000"), "1 030 000 - 30 000")


class TestObjectif(unittest.TestCase):
    """Objectif du 05/12/2026 : une vache de 100 milliards de dollars (knowledge-base/OBJECTIF.md)."""

    def test_lait_de_la_vache(self):
        self.assertAlmostEqual(g.retrait_soutenable(100e9, 0.03), 3e9)

    def test_annees(self):
        self.assertAlmostEqual(g.annees_pour(1e6, 1e11, 0.20), 63.1, places=1)
        self.assertAlmostEqual(g.annees_pour(1e6, 1e11, 0.40), 34.2, places=1)
        with self.assertRaises(ValueError):
            g.annees_pour(1e6, 1e5, 0.2)

    def test_valeur(self):
        self.assertEqual(g.valeur_entreprise(5e9, 20), 100e9)
        self.assertEqual(g.benefice_necessaire(100e9, 20), 5e9)


class TestVeilleFinance(unittest.TestCase):
    """Veille finance du 07/12/2026 : chaque test reprend un chiffre contrôlé des 55 captures
    (knowledge-base/data/controle_chiffres.json)."""

    def test_tcac_wolff(self):
        self.assertAlmostEqual(g.tcac(50e6, 2.6e9, 13), 0.3552, places=4)          # mise 2013 → part 2026
        self.assertAlmostEqual(g.tcac(50e6, 2.6e9 + 0.3e9 + 0.199e9, 13), 0.3736, places=4)
        with self.assertRaises(ValueError):
            g.tcac(0, 1, 1)

    def test_prix_implicite_kurtz(self):
        self.assertAlmostEqual(g.taux_implicite(300e6, 0.15 / 3) / 1e9, 6.0)        # équipe à 6 Md$
        self.assertAlmostEqual(6e9 * 0.85 / 3 / 1e9, 1.7)                           # part de Wolff au prix payé

    def test_versements_devidasan(self):
        self.assertAlmostEqual(g.valeur_future_versements(50_000, 0.12, 10), 877_436.75, places=2)
        self.assertAlmostEqual(g.valeur_future_versements(50_000, 0.12, 10, debut=True), 982_729.16, places=2)
        self.assertEqual(g.valeur_future_versements(100, 0, 5), 500)

    def test_cout_moyen_sip(self):
        r = g.cout_moyen_periodique(100, [10, 5, 8])
        self.assertAlmostEqual(r["cout_moyen"], 7.0588, places=4)                  # moyenne harmonique
        self.assertAlmostEqual(r["prix_moyen"], 7.6667, places=4)
        self.assertLess(r["cout_moyen"], r["prix_moyen"])

    def test_rendement_reel_devidasan(self):
        self.assertAlmostEqual(g.rendement_reel(0.10, 0.06), 0.0377, places=4)     # et non 4 %

    def test_cout_fonds_propres_algerie(self):
        self.assertAlmostEqual(g.cout_fonds_propres(0.0418, 1, 0.0423, 0.0583), 0.1424, places=4)
        self.assertAlmostEqual(g.cout_fonds_propres(0.0418, 1, 0.0423), 0.0841, places=4)

    def test_rendement_en_devise(self):
        self.assertAlmostEqual(g.rendement_en_devise(0.10, 0.10), 0.0)
        self.assertAlmostEqual(g.rendement_en_devise(0.20, 0.05), 0.142857, places=6)

    def test_decomposition_multiple_f1(self):
        r = g.decomposition_valeur(100, 2.3, 100, 8.3)                              # multiple Forbes 2,3 → 8,3
        self.assertAlmostEqual(r["facteur_total"], 3.6087, places=4)
        self.assertAlmostEqual(r["part_multiple"], 1.0)
        r = g.decomposition_valeur(100, 2, 200, 4)
        self.assertAlmostEqual(r["part_multiple"], 0.5)

    def test_loi_de_puissance_business_angels(self):
        self.assertEqual(g.tentatives_pour(0.01), 69)

    def test_ratios_alerte_slegers(self):
        codes = {a["code"] for a in g.ratios_alerte(dict(
            dette=300, fonds_propres=100, actif_courant=80, passif_courant=100, incorporels=60, total_actif=100,
            ca=90, ca_n1=100, creances=50, creances_n1=40, fournisseurs=30, fournisseurs_n1=20,
            charges_exploitation=95, charges_exploitation_n1=90, resultat_net=5, flux_exploitation=-2))}
        self.assertEqual(codes, {"BIL-1", "BIL-2", "BIL-3", "BIL-4", "TFT-4", "RES-5", "RES-1", "TFT-1"})
        self.assertEqual(g.ratios_alerte(dict(dette=100, fonds_propres=100, actif_courant=150, passif_courant=100,
                                              ca=110, ca_n1=100, resultat_net=10, flux_exploitation=12)), [])
        tft2 = g.ratios_alerte(dict(resultat_net=10, flux_exploitation=4))
        self.assertEqual([a["code"] for a in tft2], ["TFT-2"])
        self.assertEqual(len(g.ratios_alerte(dict(dette=3, fonds_propres=1), seuils=dict(endettement=4))), 0)

    # ---------------------------------------------------------------- captures du 11/12/2026
    def test_interet_chaine_et_integre(self):
        self.assertAlmostEqual(g.interet_chaine([0.5, 0.5]), 0.25)
        # F détient 50 % de H, G détient 50 % de H, H détient 60 % de G (40 % flottant)
        v = g.interet_integre({"H": {"F": 0.5, "G": 0.5}, "G": {"H": 0.6}}, "F")
        self.assertAlmostEqual(v["H"], 0.5 / 0.7)
        self.assertAlmostEqual(v["G"], 0.6 * 0.5 / 0.7)
        # autodétention : 10 % de ses propres titres, 45 % au porteur F, 45 % flottant → F a 50 %
        self.assertAlmostEqual(g.interet_integre({"S": {"S": 0.1, "F": 0.45}}, "F")["S"], 0.5)
        with self.assertRaises(ValueError):
            g.interet_integre({"A": {"B": 1.0}, "B": {"A": 1.0}}, "F")

    def test_bollore_somme_des_porteurs(self):
        d = {"O": {"BP": .502, "BSE": .498}, "BSE": {"O": .669, "BSE": .039, "FLOT": .292}}
        tot = sum(g.interet_integre(d, u)["BSE"] for u in ("BP", "FLOT"))
        self.assertAlmostEqual(tot, 1.0)

    def test_supply_chain(self):
        b = g.variabilite([20, 180, 20, 180])
        self.assertAlmostEqual(b["moyenne"], 100)
        self.assertAlmostEqual(b["ecart_type"], 80)
        self.assertAlmostEqual(g.variabilite([100, 100])["ecart_type"], 0)
        self.assertAlmostEqual(g.stock_securite(1.65, 80, 2), 1.65 * 80 * 2 ** 0.5)
        self.assertAlmostEqual(g.stock_securite(1.65, 0, 2, 0.5, 100), 1.65 * 50)
        e = g.erreur_prevision(1000, 1400)
        self.assertAlmostEqual(e["biais"], 0.4)
        self.assertAlmostEqual(e["erreur_relative"], 400 / 1400)
        self.assertAlmostEqual(g.mape([100, 100], [80, 0]), 0.25)

    def test_per_et_prime(self):
        self.assertAlmostEqual(g.rendement_benefices(20), 0.05)
        self.assertAlmostEqual(g.prime_risque_implicite(20, 0.05, 0.04), 0.04)

    def test_resistance_conducteur(self):
        r120 = g.resistance_conducteur(2.82e-8, 1000, 120e-6)
        self.assertAlmostEqual(r120, 0.235, places=4)
        self.assertAlmostEqual(g.resistance_conducteur(2.82e-8, 1000, 240e-6), r120 / 2)
        self.assertAlmostEqual(g.resistance_conducteur(1, 1, 1, 0.004, 70), 1.2)
        self.assertAlmostEqual(g.pertes_joule(300, 0.1), 9000)

    def test_ratios_couverture_dette_nette(self):
        codes = [a["code"] for a in g.ratios_alerte(dict(resultat_exploitation=20, charges_interets=10,
                                                          dette_nette=600, flux_tresorerie_disponible=100))]
        self.assertEqual(codes, ["COUV-1", "DET-1"])
        self.assertEqual(g.ratios_alerte(dict(resultat_exploitation=50, charges_interets=10,
                                              dette_nette=200, flux_tresorerie_disponible=100)), [])
        self.assertEqual([a["code"] for a in g.ratios_alerte(dict(dette_nette=10, flux_tresorerie_disponible=-1))], ["DET-1"])


class TestLecon1Seance2(unittest.TestCase):
    """Leçon 1, séance 2 : la rente revient à celui qui sait (cours/LECON_01_SEANCE_2.md)."""

    def test_redevance_irak_1935(self):
        # 4 shillings-or par tonne, or à 35 $ l'once (1934), brut à 0,97 $ le baril (1935)
        usd = g.redevance_or_usd(4, 35)
        self.assertAlmostEqual(usd, 1.648, places=3)
        self.assertAlmostEqual(g.part_valeur_brute(usd, 0.97), 0.232, places=3)

    def test_redevance_irak_1931_avant_devaluation(self):
        # livre-or à 4,8665 $ (avant septembre 1931) ↔ once à 20,67 $ ; brut à 0,65 $
        usd = g.redevance_or_usd(4, 20.67)
        self.assertAlmostEqual(usd, 0.973, places=3)
        self.assertAlmostEqual(g.part_valeur_brute(usd, 0.65), 0.204, places=3)

    def test_partage_norvege_et_irak_1952(self):
        n = g.partage_rente(100, 0.78)
        self.assertAlmostEqual(n["etat"], 78)
        self.assertAlmostEqual(g.partage_rente(100, 0.78, 0.67)["etat"], 92.74)
        self.assertAlmostEqual(g.partage_rente(100, 0.5)["part_etat"], 0.5)
        # exercice final : rente 1 000, impôt 78 %, compagnie d'État à 30 %
        e = g.partage_rente(1000, 0.78, 0.30)
        self.assertAlmostEqual(e["etat"], 846)
        self.assertAlmostEqual(e["exploitant"], 154)

    def test_taux_special_norvege(self):
        # 22 % + (1 − 22 %) × 71,8 % = 78 % (norskpetroleum.no)
        self.assertAlmostEqual(0.22 + (1 - 0.22) * 0.718, 0.78, places=3)


class TestLivreP1Seance1(unittest.TestCase):
    """Livre, partie 1, séance 1 : le code SH, adresse mondiale de la marchandise (cours/LIVRE_P1_SEANCE_1.md)."""

    def test_niveaux_climatiseur_rtc_001(self):
        r = g.niveaux_sh("8415.90.19.00")
        self.assertEqual((r["chapitre"], r["position"], r["sous_position_sh"], r["nationale"]),
                         ("84", "84.15", "8415.90", "1900"))
        self.assertEqual((r["chiffres_mondiaux"], r["chiffres_nationaux"]), (6, 4))
        self.assertTrue(r["declarable"])

    def test_code_incomplet_non_declarable(self):
        r = g.niveaux_sh("84.15")
        self.assertFalse(r["declarable"])
        self.assertIsNone(r["sous_position_sh"])

    def test_ecart_classement_stylo_doseur(self):
        # 3926.90.99 (15 %, tarif 2016) contre 9018.39.99 (5 %, RTC 062/2025), valeur fictive 60 000 000 DA
        r = g.ecart_classement(60_000_000, 0.15, 0.05)
        self.assertAlmostEqual(r["ecart_dd"], 6_000_000)
        self.assertAlmostEqual(r["ecart_tva"], 1_140_000)
        self.assertAlmostEqual(r["total"], 7_140_000)

    def test_exercice_final_corps_de_seringue(self):
        # RTC 62/2020 : 9018.31.10.00 (30 %) contre 3926.90.99.00 (15 %), valeur fictive 2 500 000 DA
        r = g.ecart_classement(2_500_000, 0.30, 0.15)
        self.assertAlmostEqual(r["ecart_dd"], 375_000)
        self.assertAlmostEqual(r["ecart_tva"], 71_250)
        self.assertAlmostEqual(r["total"], 446_250)

    def test_pause_2(self):
        r = g.ecart_classement(10_000_000, 0.15, 0.05)
        self.assertAlmostEqual(r["approximation"], 1_000_000)
        self.assertAlmostEqual(r["total"], 1_190_000)

    def test_lignes_nationales_par_sous_position(self):
        # tarif 2016 : 15 946 lignes nationales pour 5 205 sous-positions SH
        self.assertAlmostEqual(15_946 / 5_205, 3.06, places=2)


class TestLivreP1Seance2(unittest.TestCase):
    """Livre, partie 1, séance 2 : lire la ligne entière (cours/LIVRE_P1_SEANCE_2.md)."""

    def test_tablette_30_pour_cent(self):
        # 8471.30.91.10 : DD 30 %, TVA 19 % (mise à jour du tarif 2020)
        r = g.pression_ligne(0.30, 0.19)
        self.assertAlmostEqual(r["exact"], 0.547)
        self.assertAlmostEqual(r["approximation"], 0.49)
        self.assertAlmostEqual(1_000_000 * r["exact"], 547_000)

    def test_trois_cas(self):
        self.assertAlmostEqual(g.pression_ligne(0.0, 0.19)["exact"], 0.19)
        self.assertAlmostEqual(g.pression_ligne(0.05, 0.19)["exact"], 0.2495)
        self.assertAlmostEqual(g.pression_ligne(0.30, 0.19)["exact"], 0.547)

    def test_exercice_final_avec_daps(self):
        # exercice : DD 30 %, DAPS 60 %, TVA 19 % sur 2 000 000 DA (cas fictif)
        r = g.pression_ligne(0.30, 0.19, 0.60)
        self.assertAlmostEqual(r["exact"], 1.261)
        self.assertAlmostEqual(2_000_000 * r["exact"], 2_522_000)

