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
