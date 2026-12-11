# Veille du 11/12/2026 — 20 captures : contrôle, flux, chaînes logistiques, marchés

ABDEL HAKIM HADJALLAH, déclarant · analyse de 20 captures envoyées le 11/12/2026.
Calculs : `visite/gestion.py` (nouveaux outils : `interet_chaine`, `interet_integre`, `variabilite`, `stock_securite`,
`erreur_prevision`, `mape`, `rendement_benefices`, `prime_risque_implicite`, `resistance_conducteur`, `pertes_joule`,
ratios COUV-1 et DET-1). Contrôles R3 : lot `2026-12-11-captures` de `data/controle_chiffres.json`.
Parités : 1 € = 1,0865 $ (Banque de France, 07/12/2026).

## L'essentiel en cinq points
1. **Contrôler n'est pas posséder.** La famille Bolloré tient 78,8 % des voix de Bolloré SE avec un intérêt économique
   estimé à 13,5 % (cascade de holdings + autocontrôle). Sur Vivendi, 29,9 % du capital au groupe = environ 4 % de
   la valeur pour la famille. Le levier se loge dans la structure, pas dans le capital.
2. **Les champions européens se financent à New York.** Wise a déplacé sa cotation principale au Nasdaq (11/05/2026),
   Klarna est cotée à New York et vaut 64,5 % de moins qu'à son introduction. Le profond marché américain est une rente
   de place : il paie plus cher la même croissance.
3. **Logistique : la variabilité coûte plus que la moyenne.** Même demande moyenne (100), écart-type 0 ou 80 :
   le second produit exige 187 unités de stock de sécurité sur deux semaines (95 %). Chez nous, la visite douanière
   et les délais portuaires sont le goulot et la source de variabilité ; c'est là que se créent les surestaries.
4. **Marchés : 1/PER = rendement.** PER américain ≈ 20,5 → rendement des bénéfices 4,9 %, à peine au-dessus d'un taux
   sans risque proche de 5 %. « Bon marché » vaut pour l'Asie émergente (≈ 9,5 %), pas pour les États-Unis.
5. **Les infographies se contrôlent aussi.** Deux erreurs chez Slegers (signe du résultat avant impôt, ordre du 10-K),
   des chiffres non datés dans « Go European », un paragraphe dupliqué dans la capture HSBC : on remonte à la source.

## 1. Bolloré : la cascade et l'autocontrôle (capture 1)
Organigramme du document de référence Bolloré, situation au 31/12/2023 (capital, et voix entre parenthèses).
Chaîne principale : Bolloré Participations → Omnium Bolloré 50,2 % → Financière V 50,3 % → Sofibol 51,1 %
→ Compagnie de l'Odet 55,9 % (92,6 % des voix) → Bolloré SE 66,9 % (78,8 % des voix) → Vivendi 29,9 %.

Ce que montre le « (0,0) » : les parts que des sociétés contrôlées par Bolloré SE détiennent dans les holdings du haut
(27,9 % d'Omnium par la Financière du Champ de Mars, 35,9 % de Sofibol par Bolloré SE, etc.) n'ont **aucune voix**.
C'est la règle française de l'autocontrôle (code de commerce, art. L. 233-31 : les actions détenues par une société
contrôlée ne votent pas). D'où 50,2 % du capital mais 100 % des voix d'Omnium.

| Mesure (calcul du moteur) | Bolloré SE | Vivendi (2023) |
|---|---|---|
| Produit des parts le long de la chaîne | 4,83 % | 1,44 % |
| Intérêt intégré, participations croisées comprises | 13,5 % | 4,0 % |
| Même calcul si les sociétés contrôlées ne sont détenues qu'à 90 % | 11,8 % | 3,5 % |
| Voix exercées au dernier étage | 78,8 % | 29,9 % |

Hypothèses : sociétés marquées ** assimilées à Bolloré SE ; participation de la Compagnie de l'Étoile des Mers lue
comme 51 % famille, 49 % Sofibol (lecture incertaine, effet < 0,1 point). Contrôle de cohérence : famille 13,5 % +
flottant d'Odet 12,4 % + flottant de Bolloré SE 74,1 % = 100 %.
Lecture : le flottant de Bolloré SE porte les trois quarts de la valeur et un cinquième des voix. Écart voix /
intérêt ≈ × 5,8. C'est le cas d'école des mécanismes qui renforcent le contrôle (pyramides, participations croisées,
droits de vote double).

Depuis l'organigramme (il est **ancien**) :
- Bolloré Logistics vendue à CMA CGM le 29/02/2024 pour 4,85 Md€ (CA 2022 : 7,1 Md€, soit 0,68 fois le CA) ;
  Bolloré Africa Logistics (16 concessions portuaires) vendue à MSC en 2022, offre de 5,7 Md€.
- Vivendi scindée le 16/12/2024 : Canal+ (Londres), Havas (Amsterdam), Louis Hachette Group (Euronext Growth).
- Canal+ a pris MultiChoice (DStv, 125 rands par action, ≈ 3 Md$), lien avec notre base Sport & médias.
- La cour d'appel de Paris a jugé le 08/07/2026 que Bolloré SE ne contrôle pas Vivendi au sens de l'art. L. 233-3.
  Enjeu : le seuil de 30 % qui oblige à une offre publique ; 29,9 % est juste en dessous.

Pour nous : un commissionnaire, une logistique de fret, se vendent à moins d'une fois le chiffre d'affaires (le CA
comprend le fret refacturé) ; une concession portuaire est une rente. Le groupe a vendu la logistique, gardé le contenu.

## 2. « Go European ! » paiements et courtage (captures 9 à 12)
| Société | Capture | Dernier chiffre trouvé | Date | Lecture |
|---|---|---|---|---|
| PayPal | 42 Md€ | ≈ 43,7 Md€ (47,5 Md$) | 09/10/2026 | cohérent |
| Adyen | 28 Md€ | ≈ 27,0 Md€ | oct. 2026 | cohérent |
| Western Union | 1,9 Md€ | ≈ 2,1 Md€ (2,3 Md$) | 31/07/2026 | cohérent ; 2006 = scission de First Data, pas une IPO |
| Wise | 9,4 Md€ | ≈ 9,5 Md€ (10,3 Md$) | 30/10/2026 | correct ; Nasdaq le 11/05/2026, Londres en secondaire |
| Affirm | 15,7 Md€ | ≈ 22,2 Md€ (24,1 Md$) | 25/09/2026 | ancien (niveau du printemps 2026) |
| Klarna | 4,5 Md€ | ≈ 4,9 Md€ (5,36 Md$) | 04/12/2026 | cohérent ; −64,5 % depuis l'IPO (15,1 Md$) |
| Robinhood | 52 Md€ | ≈ 56,2 Md€ (61,1 Md$) | 20/11/2026 | cohérent |
| Trade Republic | 12,5 Md€ | 12,5 Md€ | 17/12/2025 | correct (cession secondaire, pas d'argent neuf) |

Ce que la capture ne dit pas : deux des « alternatives européennes » sont cotées à New York ; la capitalisation d'une
cotée et la valorisation d'une non cotée (Trade Republic) ne se comparent pas ; aucune date de cours.
Pour l'Algérie : Wise verse des dinars au taux du marché interbancaire (officiel). L'écart avec le marché parallèle
(radar des rentes, `ecart_change`) détourne une part des envois de la diaspora vers l'informel.

## 3. Chaîne logistique (captures 4 à 8, Supply Chain Gals)
| Leçon | Chiffre contrôlé | Traduction chez nous |
|---|---|---|
| Une prévision n'est pas la demande | 1 000 prévus, 1 400 réels : biais +40 % de la prévision, erreur 28,6 % du réel | Programme d'importation : quantité visée contre consommation réelle ; revoir à chaque arrivage |
| Une petite perturbation grossit en aval | 5 jours de retard fournisseur → production, expédition, client | 5 jours de plus au port = surestaries + magasinage + rupture chez le client |
| Le goulot fixe la cadence | La ligne va au rythme du poste le plus lent | La visite (circuit rouge) est le goulot du dédouanement : préparer la visite raccourcit tout le flux |
| La moyenne trompe | A : 100 chaque semaine ; B : 20 puis 180 ; même moyenne, écart-type 0 contre 80 | Stock de sécurité de B sur 2 semaines à 95 % : 1,65 × 80 × √2 ≈ 187 ; avec un délai incertain (σ = 0,5 sem.) ≈ 204 |

Origines : effet coup de fouet (Forrester, 1961 ; Lee, Padmanabhan et Whang, 1997) ; théorie des contraintes
(Goldratt, « The Goal », 1984). Formule : SS = z · √(L·σ_d² + d̄²·σ_L²).
Modèle d'affaires de la page : une communauté payante (ateliers, soirées, modèles, groupe Slack, offres d'emploi)
avec une identité forte (bleu marine, quatre personnages en casque). C'est un format « produire » transposable :
communauté de déclarants et logisticiens, Algérie puis Europe (R6, la transparence comme produit).

## 4. Marchés (captures 13 et 14)
**HSBC Private Bank, perspectives 2027** (dc_economics) : position « risk-on », actifs de qualité, IA comme moteur,
préférence pour les actions américaines et nord-asiatiques, obligations de qualité à maturité moyenne, fonds
alternatifs et infrastructures. Le paradoxe de Jevons (William Stanley Jevons, « The Coal Question », 1865) : quand
un usage devient moins cher, la consommation totale peut augmenter ; appliqué aux jetons d'IA.
Contrôle (lecture du graphique, ±0,5) : PER États-Unis ≈ 20,5 → 4,9 % ; monde ≈ 16 → 6,25 % ; Asie émergente ≈ 10,5
→ 9,5 %. Avec un taux sans risque de 5 % et 4 % de croissance nominale, prime implicite ≈ 3,9 % (États-Unis) contre
≈ 8,5 % (Asie émergente). La capture répète deux fois le paragraphe sur la Chine : capture retouchée, lire l'original.
Repère croisé : rendement d'exploitation des Cowboys 4,0 % (base Sport & médias), même ordre que le marché américain.

**Baisses d'impôts pour les plus riches** (editionspoints) : la source citée existe (Hope et Limberg, Socio-Economic
Review, 2022) : 18 pays de l'OCDE sur cinquante ans, pas d'effet significatif sur la croissance ni le chômage,
+0,8 point de part du revenu du 1 % le plus riche après chaque grande réforme. Portée : effet moyen de réformes passées
dans des pays riches ; ne dit rien d'une réforme donnée ni d'une économie de rente. Les défenseurs de ces baisses
mettent en avant la mobilité des capitaux et des entrepreneurs, la création d'entreprises et l'investissement à long
terme ; en France, un comité de France Stratégie a évalué la réforme de 2018 (ISF → IFI, prélèvement forfaitaire
unique) en quatre rapports de 2019 à 2023. Sujet politique débattu : ici on contrôle la source, on ne tranche pas.

## 5. États financiers (captures 15 à 20, Pieter Slegers)
Base connue (bilan, compte de résultat, tableau des flux). Ce qui sert :
- **Erreur** (compte de résultat) : « résultat avant impôt = résultat d'exploitation − produits et charges hors
  exploitation ». Exact : résultat d'exploitation + produits hors exploitation − charges hors exploitation.
- **Inexact** (10-K) : la structure n'est pas « 1 activité, 2 risques, 3 états financiers, 4 MD&A ». Le 10-K a
  quatre parties et des « Items » ; le commentaire de la direction (Item 7) vient **avant** les états financiers (Item 8).
- **Ajouté au moteur** : couverture des intérêts (COUV-1, alerte sous 3) et dette nette / flux de trésorerie disponible
  (DET-1, alerte au-delà de 5 ans), dans `ratios_alerte` (fiche de risque client).
- La légende du post voisin (blanchiment) rejoint notre R3 : le prix unitaire implicite (valeur ÷ quantité ou poids)
  est l'outil de base contre la fraude commerciale par sur- ou sous-facturation (blanchiment commercial).
- Le SCF algérien prévoit les mêmes états ; son texte n'est pas dans notre base.

## 6. Physique utile à la visite (capture 3) : R = ρL/A
- **R** : résistance (ohm, Ω), opposition au courant ; **ρ** (rho) : résistivité du métal (Ω·m), propre à la matière ;
  **L** : longueur (m) ; **A** : section (m²) ; **α** : coefficient de température (1/°C) ; **T0** : température de
  référence (20 °C). Origine : Georg Ohm (1827) relie tension et courant ; Claude Pouillet (1837) établit le rôle de
  la longueur et de la section.
- Contrôle : aluminium (ρ = 2,82·10⁻⁸ Ω·m), 1 km : 120 mm² → 0,235 Ω ; 240 mm² → 0,1175 Ω (moitié). À 75 °C et 300 A,
  pertes 25,8 kW contre 12,9 kW. Cuivre 240 mm² : 7,8 kW.
- Classement : conducteur nu en aluminium → **76.14** (7614.10 avec âme en acier, DD 15 %) ; conducteur isolé → **85.44**
  (DD 15 %). À la visite : section, nombre de brins, âme acier (aimant), isolant présent ou non.
- Le titre « Scarcity Wins » de la vignette voisine (concurrence, oligopole, monopole) : la rareté gagne, c'est R2.

## 7. Chant de placage (capture 2, image du bas)
Rouleau de bande de chant aspect bois. La matière décide :

| Matière | Position (tarif 2016, moteur) | DD | À noter |
|---|---|---|---|
| Placage de bois véritable (même sur non-tissé) | 44.08 (feuilles pour placage, ≤ 6 mm) | 15 % | aucune décision de classement en base |
| PVC ou ABS non adhésif | 39.20 | 15 % | « sans support » ; sinon examen |
| Plastique auto-adhésif | 39.19 | 15 % | lignes sur la liste DAPS 2019 (60 %), à vérifier |
| Papier mélaminé | 48.23 | 15 à 30 % | selon la ligne |

À la visite : coupe et fibres (bois) contre matière homogène (plastique), comportement à la flamme, présence de colle
thermofusible. Lien avec le dossier COOLWRAP (enrobage de profilés) : même filière menuiserie.

## À vérifier
- Lecture exacte des participations de la Compagnie de l'Étoile des Mers et des Deux Cœurs (organigramme peu lisible).
- Taux sans risque américain du jour pour la prime implicite (5 % retenu comme ordre de grandeur de 2026).
- Statut DAPS actuel des lignes 39.19 (liste initiale de 2019).

Sources : Bolloré, communiqué AMF du 29/02/2024 ; Vivendi, communiqué du 09/12/2024 ; Bulletin Joly Bourse,
24/09/2026 ; Wise, communiqué Nasdaq du 11/05/2026 ; Trade Republic, communiqué du 17/12/2025 ; cours de bourse :
Yahoo Finance, Google Finance, Trefis, PitchBook, StockAnalysis (dates dans le tableau) ; LSE, Hope et Limberg ;
France Stratégie (vie-publique.fr) ; HSBC Private Bank, perspectives Q1 2027 ; Wise, page Algérie.
