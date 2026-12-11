# Sport & médias : où est la rente, qui la capte, par où entrer (11/12/2026)

Note d'analyse de la base `data/sport_medias.json` (98 lignes, 81 sources, construite par `tools/sport_medias.py`).
Montants en devise d'origine puis en euros (R1) aux parités Banque de France du 07/12/2026 (1 € = 1,0865 $ = 0,8367 £ = 0,9259 CHF ; 151,3 DA, chiffre de notre tableau PIB, à confirmer).

## 1. Le sport et la télévision sont une seule chaîne de valeur
Le club produit le spectacle ; l'argent qui fait les valorisations vient surtout des droits de diffusion.
- Droits médias sportifs mondiaux : 65,82 Md$ en 2026, +15 % (SportBusiness) ; 67,34 Md$ selon S&P. Les États-Unis en pèsent 53,9 %.
- NBA : 6,9 Md$ par an contre 2,6 au cycle précédent ; NFL : ≈ 10 Md$ par an jusqu'en 2033.
- Les fonds suivent les droits : plus de 55 Md$ placés dans le sport de 2019 à 2024 ; 15,51 Md$ dans les services sportifs de janvier à septembre 2026 (7,11 Md$ sur 2025).

## 2. Classement R2 (définitions du radar des rentes)
| Maillon | Ce qu'il capte | R2 | Accès pour nous |
|---|---|---|---|
| Propriétaire de la compétition (ligue fermée, F1, UEFA) | droits, sponsoring, licences | rente indirecte : licence rare | compétence (travailler pour eux) |
| Club ou franchise | billetterie, sponsoring, part des droits | rente indirecte partagée aux États-Unis ; faible en Europe | phase investisseur, actifs cotés ou fonds |
| Diffuseur payant (Canal+, beIN, Sky, DAZN) | abonnements, publicité | pas de rente : il la paie | analyse |
| Plateforme (Apple, Amazon, YouTube) | écosystème | rente indirecte | outil de production |
| Fonds (CVC, Arctos, TPG) | part des flux futurs | rente indirecte achetée | métier d'analyste |
| Créateur, chaîne numérique | 55 % des revenus publicitaires (YouTube) | compétence qui devient actif (audience) | **produire dès maintenant** |
| État algérien (TDA, EPTV, entreprises publiques) | monopole de diffusion, financement des clubs | rente indirecte financée par la rente directe des hydrocarbures | aucun aujourd'hui |

## 3. Ce que disent les contrôles R3 (registre `controle_chiffres.json`, lot du 11/12/2026)
- **Une valorisation n'est qu'un prix divisé par une part.** CVC / LaLiga : 1 994 M€ ÷ 8,2 % = 24 317 M€ (annoncé 24,25 Md€) ; CVC / LFP Media : 1 500 M€ ÷ 13 % = 11 538 M€.
- **Le prix ne garantit pas les flux.** Avec les recettes de 2025-26 (Ligue 1+ nette 142 M€, beIN 78,5 M€, international ≈ 130 M€), les 13 % de CVC rapportent ≈ 3,0 % par an : verdict « trompeur ».
- **Une rente de droits peut fondre.** Ligue 1 : Mediapro devait payer 1,2 Md€ par an (2020) ; beIN paiera ≈ 300 M€ par an de 2027 à 2032 (−75 %). Le champion de France touche 4,67 M€ de droits nationaux en 2025-26.
- **Une estimation n'est pas un prix.** Cowboys : 15,4 à 17 Md$ selon quatre évaluateurs (moyenne 16,0), 13,3 fois le CA, rendement d'exploitation 4,0 %. Real Madrid : 7,5 fois le CA (Forbes) contre 6,1 (Sportico).
- **La rareté paie.** Lakers : 10 Md$ (2025) puis 12,5 Md$ (août 2026), ≈ 21 % par an.
- **Distribution.** Ligue 1+ : 154 € par abonné et par an ; les télécoms prennent ≈ 10 %.

## 4. Algérie
- Les grands clubs appartiennent à des groupes publics (Sonatrach, Sonelgaz, Mobilis, Madar, Serport) ; charges 2025-26 d'un grand club : 1,1 à 1,6 Md DA (≈ 7,3 à 10,6 M€), plus que les droits nationaux du champion de France, sans marché des droits pour les financer (EPTV seul diffuseur, montants non publiés).
- Loi 23-20 (JO de décembre 2023) : diffusion réservée à TDA ; selon le ministre, les services audiovisuels en ligne sont soumis à autorisation. Texte absent de la base : à lire avant toute chaîne destinée au public algérien.
- Deux rentes ajoutées au radar : `football_entreprises_publiques`, `diffusion_audiovisuelle_tda`.

## 5. Les quatre questions de l'objectif
- **Apprendre** : valorisation (multiples, flux), économie des droits, contrats ; c'est le métier des fonds qui achètent le sport.
- **Produire** : la seule entrée sans capital est l'audience (chaîne numérique spécialisée) ; en Europe d'abord.
- **Croissance** : droits mondiaux de 65,8 Md$ (2026) à 78 Md$ prévus en 2030 (Ampere), ≈ 4 à 5 % par an ; les transactions de franchises montent plus vite (Lakers ≈ 21 % par an).
- **Palier** : posséder une part d'équipe ou de droits relève de la phase investisseur ; avant, la compétence et l'audience.

## À vérifier
Voir `a_verifier` dans la base : montant EPTV / LFP, champ de l'autorisation des services en ligne (loi 23-20), date de l'ordre de fermeture des 55 chaînes, acheteurs Bundesliga, début du contrat NBA, parité DZD/EUR.
