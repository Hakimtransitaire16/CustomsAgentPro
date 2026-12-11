# Veille finance du 07/12/2026 : 55 captures (Toto Wolff, Devidasan, Slegers, Damodaran)

Analyse complète (document partagé) : https://claude.ai/artifact/45k64pS3wXy6a4zfcsw8Yb
Registre des chiffres contrôlés (R3) : `knowledge-base/data/controle_chiffres.json`.
Calculs : `visite/gestion.py` (tcac, valeur_future_versements, cout_moyen_periodique, cout_fonds_propres, rendement_en_devise, decomposition_valeur, ratios_alerte), testés dans `visite/tests/test_gestion.py` (classe TestVeilleFinance).

## Sources lues (9 sources, 55 pages)

1. John J. Murphy, Technical Analysis of the Financial Markets (couverture) : culture, priorité basse.
2. adelevalmont, « the art of being politically educated » (9 diapositives, étiquette « Contenu IA ») : méthode de veille géopolitique générique, PDF contre contact.
3. realryanblair, « Don't build a company, build systems » : principe juste, autorité « $2B in Revenue » non démontrée.
4. M K Devidasan, How to Multiply Money (10 pages) : épargne, fonds indiciels, SIP, business angels, ETF, change, trading, rendement réel.
5. Pieter Slegers (Compounding Quality), « Red Flags in the Financial Statements » (5 diapositives).
6. skyboxhq, « The Business of Toto Wolff » (8 diapositives sur 9).
7. racheltongng, reel sur les diplômes de gestion (biais du survivant).
8. chase_enloe, compléments Excel : Macabacus, S&P Capital IQ Pro Office, Arixcel Explorer, Solveur, @RISK (le 6e n'est pas capturé).
9. chase_enloe, chaînes YouTube : Aswath Damodaran, Breaking Into Wall Street, Patrick Boyle, The Plain Bagel, Wall Street Millennial.

## Ce qui pèse le plus

- Toto Wolff : sa part « ~2,6 Md$ » est une estimation Forbes (9,2 Md$ × 28,33 %). La seule transaction (George Kurtz, novembre 2025, 300 M$ pour 15 % de son tiers) fixe l'équipe à 6,0 Md$ et sa part à 1,70 Md$. Mise estimée de 50 M$ en 2013 : 52 fois en 13 ans, 35,5 % par an.
- Mécanisme : valeur = chiffre d'affaires × multiple. Multiple moyen des équipes de F1 : 2,3 fois le CA en 2019, 8,3 fois en 2025 (Forbes), soit 3,6 fois la valeur à activité égale. Cause : ligue fermée, droit d'entrée anti-dilution de 450 M$ payé par Cadillac (200 M$ dans l'accord de 2021). Lecture R2 : la compétence a créé le résultat, la rente de rareté l'essentiel de la valeur.
- Coût du capital en Algérie (Damodaran, janvier 2026) : prime de risque actions 10,06 % dont prime pays 5,83 % ; taux américain à 10 ans 4,18 %. Coût des fonds propres en dollars ≈ 14,2 % (bêta 1). La vache se mesure à 3 % réel : produire en Algérie, garder le capital en monnaie forte (R1, R4).
- Bourse d'Alger : 743,64 Md DA au 30/06/2026 (≈ 5,7 Md$), 89,6 % pour le CPA et la BDL, dix sociétés. L'objectif de 100 Md$ vaut environ 17 fois tout ce marché : il passe par une entreprise productrice, pas par le marché financier local.
- Même à 35,5 % par an, 1 M$ devient 100 Md$ en 37,9 ans : il faut un actif dont le multiple monte, donc une position rare.

## Règles retenues

- Gestion passive : correcte (SPIVA fin 2025 : 79 % des fonds actifs américains de grandes capitalisations sous l'indice ; 28,9 % seulement des meilleurs le restent deux ans plus tard). Accès depuis l'Algérie limité par le contrôle des changes ; le règlement de la Banque d'Algérie n'est pas dans la base.
- Rendement réel exact (Fisher) : 1,10 ÷ 1,06 − 1 = 3,77 %, pas 4 %.
- Versement programmé (SIP) : coût moyen = moyenne harmonique des prix (100 par période aux prix 10, 5, 8 : 7,06 contre 7,67). Discipline, pas rendement.
- Valeur acquise de versements : dire la convention (50 000 par an à 12 % sur 10 ans : 877 437 en fin d'année, 982 729 en début).
- Signaux d'alerte des comptes (Slegers) : endettement > 2, liquidité < 1, incorporels dominants, créances ou fournisseurs plus rapides que le CA, CA en baisse, résultat négatif, flux d'exploitation négatif ou inférieur au résultat. Seuils à comparer à la médiane du secteur. Usage : fiche de risque d'un client importateur avant toute avance de frais.
- Biais du survivant : un exemple gagnant choisi après coup ne prouve rien. À 1 % de chances par pari, 69 paris pour une chance sur deux (R4).

## Où est notre « licence de F1 » (R2)

- Agrément de commissionnaire en douane : rente indirecte tant qu'il reste rare (à suivre dans le radar des rentes).
- Registre des dossiers : compétence qui produit des données ; à 30 dossiers, premier modèle ; publié en indicateurs fiables, une référence (R6).
- Méthode de contrôle (taux implicite, classement motivé, moteur testé) : compétence exportable.

## Plan d'étude (R7)

1. Aswath Damodaran (NYU Stern) : évaluation, coût du capital, risque pays.
2. Pieter Slegers : signaux d'alerte, appliqués aux bilans de clients.
3. The Plain Bagel et Patrick Boyle : culture des marchés.
4. Excel : Solveur (intégré, gratuit) ; la simulation de Monte-Carlo de @RISK se fait en Python dans le moteur.
5. Murphy et l'analyse technique : en dernier.
