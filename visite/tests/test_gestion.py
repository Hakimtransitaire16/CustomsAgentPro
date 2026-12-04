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


if __name__ == "__main__":
    unittest.main()
