# Objectif — la vache de 100 milliards de dollars

Fixé par ABDEL HAKIM HADJALLAH le 05/12/2026. **Il remplace l'objectif de 10 M€**, qui n'est plus l'objectif.

Ses mots : « الهدف ولا بقرة تع 100 مليار دولار. الهدف نكونو منتجين وبعدها مستثمرين. نقراو، نطلعو المستوى ونعرفو كلش، بعدها نولو منتجين وبعدها مستثمرين، وننافسو الجزائر كاملة كما راهي وأكثر. »

## 1. L'ordre (il ne s'inverse pas)

1. **Apprendre** : monter au niveau, tout savoir (R7, le capital humain d'abord). Précisé le 05/12/2026 : études en Europe dans les spécialités fortes (finance, comptabilité, comptabilité financière, économie, économie financière), jusqu'à maîtriser l'argent, l'investissement, les règles du jeu, les entreprises et le comportement du consommateur ; devenir « شيكور » de ces matières et être indispensable en Algérie, dans le monde ou dans le monde de la finance. Ses mots : « خبرتي في الديوانة محدودة وما تفيدش » : la douane n'est plus la base (voir § 1 bis).
2. **Produire** : créer de la valeur que des clients paient, sur un marché qui dépasse l'Algérie (R2 : compétence, pas rente).
3. **Investir** : placer le capital produit, en monnaie forte, au rendement réel positif (R1, R5).

## 1 bis. Apprendre : les sept matières, dans l'ordre

| # | Matière | Pourquoi elle vient à cette place |
| --- | --- | --- |
| 1 | Comptabilité financière (IFRS) | la langue des entreprises : sans elle, aucune entreprise ne se lit |
| 2 | Économie (micro, macro) | les règles des marchés et des pays |
| 3 | Finance d'entreprise et évaluation | la vache de 100 Md$ est une valeur d'entreprise : savoir la calculer |
| 4 | Marchés et investissement | où l'on place le capital produit (étape 3 de l'ordre) |
| 5 | Économie financière et monétaire | taux, banques centrales, change (dinar, euro, dollar) |
| 6 | Théorie des jeux, économie comportementale, marketing | « عالم الألعاب » : les règles du jeu entre concurrents et la façon dont le consommateur décide ; gagner en comprenant avant les autres |
| 7 | Mathématiques, statistiques, Python | l'outil commun des six autres |

Cadre européen : licence BWL ou VWL (gestion ou économie) avec majeure finance et comptabilité, puis master en finance ou en économie ; la certification CFA en parallèle. Le 05/12/2026, le déclarant a retiré du parcours les titres réglementés (Steuerberater) : la finance et l'économie sont le centre.

**Pays d'études (analyse du 05/12/2026, doc « وين نقراو المالية والاقتصاد؟ » https://claude.ai/artifact/USjE94x6xDpz4cbnLqKBj7)** : Allemagne en voie principale (79/100 : enseignement, économie productive, chômage des jeunes 7,5 %, 18 mois de recherche d'emploi, naturalisation à 5 ans), France en plan B en parallèle via Campus France (77/100 : accès direct au bac, français acquis, mais chômage des jeunes 21,9 %). Suisse (64) pour l'étape « investir », plus tard. Point à confirmer d'abord : l'évaluation du bac algérien dans anabin et la filière du bac.

Les séances de la Méthode HAKIM suivent cet ordre ; chaque matière apprise devient un outil du moteur (`visite/gestion.py`).

**La douane : une carte, plus un métier.** L'expérience du déclarant ne sert plus de carrière, mais elle reste une carte du marché : ce que l'Algérie importe, de qui, à quel prix et en quelle quantité. C'est l'information dont un producteur a besoin pour choisir quoi produire (étape 2).

## 2. La mesure (R1)

| Grandeur | Calcul | Résultat |
| --- | --- | --- |
| Lait de la vache, par an | 100 Md$ × 3 % réel | 3 Md$ |
| Par mois | 3 Md$ ÷ 12 | 250 M$ |
| Bénéfice net d'une entreprise qui vaut 100 Md$ (PER 20) | 100 Md$ ÷ 20 | 5 Md$ par an |

Commandes : `python -m visite gestion retrait 100000000000 0.03` · `python -m visite gestion valeur 5000000000 20`.

## 3. La taille, contrôlée par taux implicite (R3)

| Référence (source, date) | Valeur | Rapport avec la vache |
| --- | --- | --- |
| PIB de l'Algérie 2025 (FMI, mai 2026) | 285,7 Md$ | 100 ÷ 285,7 = 35 % |
| PIB de l'Algérie 2026, prévision (FMI) | 317,2 Md$ | 32 % |
| Réserves de change fin 2025 (BAD) | 47,1 Md$ | 2,1 fois les réserves |
| Sonatrach 2025, chiffre d'affaires (rapport annuel) | 5 748 Md DA ≈ 42,5 Md$ | — |
| Sonatrach 2025, résultat net | 603 Md DA ≈ 4,46 Md$ (à 135,1 DA/$ implicite) | lait = 67 % de ce résultat ; bénéfice exigé (5 Md$) > Sonatrach |
| Personnes à 100 Md$ ou plus (Forbes, mars 2026) | 20 dans le monde | — |

Lecture : « rivaliser avec l'Algérie » se traduit en un chiffre vérifiable : **une entreprise qui gagne plus que Sonatrach**, ou un capital égal au tiers du PIB et au double des réserves de change.

## 4. Pourquoi produire d'abord : le calcul

De 1 M$ à 100 Md$, il faut multiplier par 100 000. Années nécessaires, `python -m visite gestion objectif 1000000 100000000000 <g>` :

| Croissance annuelle | Années |
| --- | --- |
| 10 % (bon placement) | 120,8 |
| 20 % (niveau des meilleurs investisseurs) | 63,1 |
| 30 % | 43,9 |
| 40 % (entreprise qui grandit vite) | 34,2 |
| 50 % | 28,4 |

L'investissement seul ne suffit pas sur une vie. Seule une production qui grandit de 30 à 50 % par an pendant des décennies entre dans le temps disponible ; l'investissement vient ensuite, quand le capital est déjà grand. L'ordre « apprendre → produire → investir » est donc le bon, mathématiquement.

## 5. Les paliers (chacun × 10, chacun d'une autre nature)

| Palier | Nature | Ce qui fait passer au suivant |
| --- | --- | --- |
| 1 M$ | Compétence vendue (finance, comptabilité, économie, données ; la douane comme carte du marché) | un produit qui se vend sans sa présence |
| 10 M$ | Premier produit | des clients hors d'Algérie, en devises |
| 100 M$ | Entreprise qui grandit | une équipe et un système qui grandit sans lui |
| 1 Md$ | Plateforme ou plusieurs entreprises | capital et allocation |
| 10 Md$ | Groupe | investissement à grande échelle |
| 100 Md$ | Producteur et investisseur | — |

L'ancien objectif de 10 M€ correspond au palier 2 : un passage, plus un but.

## 6. Ce qui change dans chaque décision, étude et projet

Chaque projet passe quatre questions, en plus de R1 à R7 :
1. **Qu'est-ce qu'on apprend ?** (palier de compétence)
2. **Qu'est-ce qu'on produit, et pour quel marché ?** (l'Algérie seule est trop petite : le marché doit pouvoir dépasser le pays)
3. **De combien ça grandit par an ?** (sous 30 %, ce n'est pas le chemin vers l'objectif, c'est un plancher R4)
4. **Quel palier ça fait franchir ?**

Une rente (programme d'importation, agrément, exonération) peut financer le plancher (R4), jamais servir de moteur (R2).

## 7. Réalisme (R3 appliquée à nous)

Vingt personnes sur Terre ont 100 Md$ ou plus ; la plupart ont fondé ou hérité une entreprise qui produit. Le chiffre ne se promet pas : il fixe la taille des décisions et l'ordre du travail. Il se suit par paliers, chacun mesurable.

Sources : FMI (Radio Algérie, 05/05/2026 : PIB 2025 et 2026) ; Banque africaine de développement (réserves fin 2025) ; Sonatrach, rapport annuel 2025 (Observ'Algérie, 02/11/2026) ; Forbes World's Billionaires 2026.
