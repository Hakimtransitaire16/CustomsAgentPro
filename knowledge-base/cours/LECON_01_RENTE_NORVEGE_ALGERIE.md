# Leçon 1 — La rente qui endort : Norvège × Algérie

Cours rédigé pour ABDEL HAKIM HADJALLAH, déclarant en douane · 05/12/2026 · Méthode HAKIM (voir `METHODE_HAKIM.md`) · Doc en ligne : https://claude.ai/artifact/FeCHMfLZLie3J5iUeAbSrX

Source : vidéo Finary « Le pays trop riche pour son propre bien ? » (39 captures), analyse vérifiée (https://claude.ai/artifact/2keto3MPk1TH2PkyNm6rC7). Données structurées : `knowledge-base/data/radar_rentes.json`. Calculs : `visite/gestion.py` (tests `TestLecon1Rente`).

## Carte d'identité de la leçon

| Rubrique | Contenu |
| --- | --- |
| Modules | 7 Fiscalité, origine, valeur · 8 Commerce international · 9 Techniques bancaires |
| Prérequis | Pourcentages, division, notion de taux d'intérêt |
| Durée | 2 séances d'environ 1 h 30 |
| Niveau | Licence 2 en économie et finance |

## Notion 1 — La rente économique

**H — Histoire.** En 1817, l'économiste David Ricardo remarque qu'une terre fertile rapporte plus qu'une terre pauvre, sans que son propriétaire travaille davantage. Ce surplus ne vient pas d'un effort : il vient de la rareté de la bonne terre.
سنة 1817 لاحظ الاقتصادي ديفيد ريكاردو أن الأرض الخصبة تُدرّ أكثر من الأرض الفقيرة دون أن يعمل مالكها أكثر. هذا الفائض لا يأتي من الجهد بل من ندرة الأرض الجيدة.

**A — Apprendre.** La rente est le revenu obtenu grâce à la possession d'une ressource rare ou protégée, au-delà de ce qui suffit à rémunérer le travail et le capital engagés.
الريع هو الدخل الذي تحصل عليه بفضل امتلاك مورد نادر أو محمي، زيادةً على ما يكفي لمكافأة العمل ورأس المال المستثمر.

Formule : Rente unitaire = Prix − Coût complet − Marge normale.

**K — Konkret.** Un importateur dispose d'un quota de 1 000 unités. Coût rendu 100 DA, prix de marché 160 DA (offre limitée), marge normale 15 DA.
- Rente par unité : 160 − 100 − 15 = **45 DA** ; rente totale : 45 × 1 000 = **45 000 DA**, captée par le seul fait de détenir le quota.

**I — Intelligence.** Deux familles de rentes, deux risques.
عائلتان من الريع، ولا تحملان نفس الخطر.

| Famille | Origine | Exemples | Risque principal |
| --- | --- | --- | --- |
| Directe (naturelle) | La nature | Pétrole, gaz, phosphate | Le prix mondial et l'épuisement |
| Indirecte (réglementaire) | Une règle de l'État | Quota, programme d'importation, agrément, écart de change | Un décret peut la supprimer du jour au lendemain |

Le piège : une rente ressemble à un profit, mais elle ne récompense aucune compétence. Celui qui vit d'une rente indirecte ne construit rien qui lui survive si la règle change.
الفخ: الريع يشبه الربح، لكنه لا يكافئ أي كفاءة.

**M — Maîtrise.** Exercice : un agrément permet de traiter 400 dossiers par an à 30 000 DA ; coût complet 18 000 DA, marge normale 4 000 DA. Rente annuelle ?

<details><summary>Corrigé</summary>

Rente par dossier : 30 000 − 18 000 − 4 000 = 8 000 DA. Rente annuelle : 8 000 × 400 = 3 200 000 DA, indépendamment de la qualité du travail.
</details>

Usage : classer la valeur de chaque dossier ou projet en rente directe, rente indirecte ou valeur créée par la compétence. Seule la troisième est à toi pour toujours. Outil : `gestion.rente_economique`.

## Notion 2 — La rente perpétuelle et la règle de retrait soutenable

**H — Histoire.** En 2001, la Norvège décide de ne dépenser chaque année que le rendement réel attendu de son fonds pétrolier : 4 % au départ, 3 % depuis 2017.
سنة 2001 قررت النرويج ألا تصرف كل سنة إلا العائد الحقيقي المتوقع لصندوقها: 4% في البداية، ثم 3% منذ 2017.

**A — Apprendre.** Une rente perpétuelle est un flux constant versé sans fin. Si tu ne retires que le rendement réel de ton capital, le capital reste intact pour toujours.
الريع الدائم تدفق ثابت يُدفع إلى الأبد. إذا لم تسحب إلا العائد الحقيقي لرأس مالك، يبقى رأس المال سليماً إلى الأبد.

Formules : V = C ÷ r · C = r × V · r réel = (1 + r nominal) ÷ (1 + inflation) − 1 ≈ r nominal − inflation.

**K — Konkret.**
- Norvège, budget 2026 : 579,4 ÷ 21 268 = **2,72 %** du fonds, sous le plafond de 3 % (638 milliards NOK).
- Objectif (depuis le 05/12/2026) : 100 Md$ × 3 % = **3 Md$ par an**, soit 250 M$ par mois, pour toujours (`../OBJECTIF.md`). L'ancien objectif de 10 M€ (300 000 € par an) n'est plus qu'un palier.

**I — Intelligence.** Le mot clé est *réel*. Dépôt en dinars à 3 % avec une inflation de 9,6 % (ONS, septembre 2026) : 3 − 9,6 = −6,6 % en approximation, **−6,0 % en calcul exact** : le capital fond d'environ 6 % par an. C'est la raison économique de passer du dinar à l'euro.
الكلمة المفتاح هي «حقيقي»: إيداع بالدينار بفائدة 3% مع تضخم 9,6% يعطي عائداً حقيقياً سالباً بنحو 6%.

Second piège, la volatilité : 72 % du fonds norvégien est en actions ; un krach de 30 % retire 21,6 % de la valeur et fait tomber le plafond de 3 % de 638 à 500 milliards NOK. La règle protège le capital, pas le budget.

**M — Maîtrise.** Exercice : 4 000 € par mois pour toujours à 3 % réel. Capital ? Et si l'on retire 5 % par an, combien d'années ?

<details><summary>Corrigé</summary>

C = 48 000 € ; V = 48 000 ÷ 0,03 = **1 600 000 €**. Retrait 80 000 € : n = −ln(1 − r·V ÷ C) ÷ ln(1 + r) = −ln(0,4) ÷ 0,02956 = **31 ans**.
</details>

Usage : tout plan de richesse se mesure en rente perpétuelle réelle en euros. Outils : `retrait_soutenable`, `capital_necessaire`, `rendement_reel`, `duree_epuisement`.

## Notion 3 — La maladie hollandaise

**H — Histoire.** Après le gisement de gaz de Groningue (1959), l'industrie néerlandaise recule ; en 1977, The Economist nomme le phénomène « maladie hollandaise ».
بعد اكتشاف حقل غاز خرونينغن (1959) تراجعت الصناعة في هولندا، وسمّت مجلة The Economist الظاهرة سنة 1977 «المرض الهولندي».

**A — Apprendre.** L'afflux de devises d'une ressource fait monter prix et salaires intérieurs plus vite qu'à l'étranger ; produire localement coûte plus qu'importer et l'industrie hors ressource meurt.
تدفّق العملة الصعبة من مورد طبيعي يرفع الأسعار والأجور المحلية بسرعة أكبر من الخارج، فتموت الصناعة خارج المورد.

Formule : TCR = e × P* ÷ P (e : prix de la devise en monnaie nationale ; P* prix étrangers ; P prix intérieurs). Si le TCR baisse, le pays perd en compétitivité.

**K — Konkret.** e = 1, P* = 100, P passe de 100 à 120 : TCR de 1,00 à **0,83**, soit 17 % de compétitivité perdue sans changement dans l'usine.

**I — Intelligence.** La maladie ne passe pas forcément par le change nominal : une monnaie peut se déprécier officiellement tandis que la rente (salaires publics, subventions, importations financées par les hydrocarbures) étouffe la production locale. La Norvège l'a évitée en gardant l'argent hors du pays. La douane est l'endroit exact où la rente se transforme en marchandises : le déclarant voit la maladie dans la part des produits finis face aux intrants et équipements.
المرض لا يمرّ بالضرورة عبر سعر الصرف الاسمي؛ والجمارك هي المكان الذي يتحوّل فيه الريع إلى سلع.

**M — Maîtrise.** Exercice : prix intérieurs +10 %, prix étrangers +2 %, e passe de 1 à 1,05. Le TCR ?

<details><summary>Corrigé</summary>

1,05 × 1,02 ÷ 1,10 = 0,974 : baisse de 2,6 %, malgré la dépréciation du dinar.
</details>

Usage : dans l'Analyse 360°, distinguer l'import qui remplace une production locale de l'import qui la nourrit. Outil : `taux_change_reel`.

## Notion 4 — La maladie des incitations : recherche de rente et coût d'opportunité

**H — Histoire.** En 1974, Anne Krueger étudie les licences d'importation en Inde et en Turquie : les entreprises dépensent de vraies ressources pour les obtenir au lieu de produire. Elle nomme ce comportement *rent-seeking*. La notion est née de la douane.
سنة 1974 درست آن كروغر رخص الاستيراد في الهند وتركيا وسمّت السلوك «البحث عن الريع». المفهوم وُلد من الجمارك.

**A — Apprendre.**
- *Recherche de rente* : consacrer son énergie à capter une richesse existante au lieu d'en créer. / البحث عن الريع: الاستحواذ على ثروة موجودة بدل خلق ثروة جديدة.
- *Coût d'opportunité* : valeur de la meilleure option abandonnée. / تكلفة الفرصة البديلة: قيمة أفضل خيار تتخلى عنه.

**K — Konkret.** Dix sociétés dépensent chacune 300 000 DA pour un agrément qui rapporte 3 200 000 DA par an : 3 000 000 DA dépensés, soit 94 % de la rente brûlés en efforts improductifs.

**I — Intelligence.** La Norvège montre la forme douce : pas de corruption, du confort. Un emploi public sûr et bien payé, financé par la rente, rend le risque relativement cher ; d'où 1,5 % de startups dans le PIB contre 4,5 % chez les voisins (vidéo Finary).
النرويج تُظهر الشكل الناعم من المرض: لا فساد، بل راحة.

**M — Maîtrise.** Exercice : A = salaire sûr 1 200 000 DA/an ; B = 30 % × 5 000 000 + 70 % × 400 000. Espérance de B et coût d'opportunité de A ?

<details><summary>Corrigé</summary>

E(B) = 1 780 000 DA/an ; coût d'opportunité de A = 580 000 DA/an en espérance. A reste rationnel pour qui ne peut supporter 70 % de chances de mauvaise année.
</details>

Usage : chaque décision de carrière ou de projet se pose en espérance et en coût d'opportunité, avec un plan pour réduire la part de risque insupportable. Outil : `esperance`.

## Notion 5 — La loi de puissance

**H — Histoire.** Pareto (1896) : une petite minorité détient la plupart des terres italiennes. Le capital-risque constate la même concentration des gains.
باريتو (1896): أقلية صغيرة تملك أغلب الأراضي؛ ورأس المال المخاطر يلاحظ نفس تركّز الأرباح.

**A — Apprendre.** Dans un monde à loi de puissance, le nombre de tentatives décide de la chance d'avoir le grand gagnant : P(au moins un succès) = 1 − (1 − p)^n.
في عالم يحكمه قانون القوة، عدد المحاولات هو الذي يحدد فرصة الفائز الكبير.

**K — Konkret.** p = 1 % : 100 startups → **63 %** ; 33 startups → **28 %**. Dans la vidéo, les trois premières entreprises prennent 73 % des 6,2 Md$ levés depuis 2025.

**I — Intelligence.** Dossiers et conseil suivent une loi linéaire (plancher sûr) ; plateforme, logiciel et marque suivent une loi de puissance (paris nombreux et petits). Stratégie *barbell* : rien au milieu.

**M — Maîtrise.** Exercice : p = 2 %, combien de projets pour 50 % ? Et avec p = 5 % ?

<details><summary>Corrigé</summary>

n ≥ ln(0,5) ÷ ln(1 − p) : **35 projets** à 2 %, **14 projets** à 5 %.
</details>

Usage : tester petit, vite et en nombre ; ne miser gros que sur ce qui montre une traction. Outils : `proba_au_moins_un`, `tentatives_pour`.

## Notion 6 — Contrôler un chiffre : ressource, réserve et taux implicite

**H — Histoire.** Après des bulles nées d'annonces minières exagérées, l'Australie (code JORC, 1989) puis le Canada ont imposé des catégories qui séparent le supposé du prouvé. L'annonce de « 70 milliards de tonnes » de phosphate en Norvège (2023) montre que le problème demeure.

**A — Apprendre.**
- *Ressource / réserve* : ce qui est dans le sol / la part dont l'extraction rentable est démontrée. / المورد والاحتياطي.
- *Taux implicite* : montant annoncé ÷ base dont il vient, comparé à une référence. / النسبة الضمنية.

**K — Konkret.** Phosphate : 1,55 Md t prouvées par forage ÷ 70 Md t annoncées = **2,2 %**. Exode des riches : 500 M€ ÷ 4 000 M€ = **12,5 %** par an contre un impôt sur la fortune de 1,1 % (44 M€).

**I — Intelligence.** C'est le réflexe du contrôle de la valeur en douane : valeur ÷ poids, comparée au prix de marché. Le même test démasque un communiqué, une vidéo et une sous-évaluation.
هذا بالضبط منعكس مراقبة القيمة في الجمارك.

**M — Maîtrise.** Exercice : 12 000 kg de colle déclarés 6 000 € ; marché 2,50 à 4,00 €/kg.

<details><summary>Corrigé</summary>

0,50 €/kg, soit 20 % du bas de fourchette : alerte de valeur à expliquer avant la visite.
</details>

Usage : `taux_implicite`, `controle_coherence` ; l'Analyse 360° calcule le prix unitaire de chaque article et le compare à `prix_reference` quand il est renseigné.

## Notion 7 — Les institutions : règle d'engagement et transparence

**H — Histoire.** Ulysse se fait attacher au mât pour résister aux sirènes ; un gouvernement riche se lie les mains à l'avance. La Norvège l'a fait en 2001.
أوليس ربط نفسه إلى الصاري؛ والحكومة الغنية تقيّد يديها مسبقاً.

**A — Apprendre.**
- *Règle d'engagement* : règle imposée aujourd'hui contre les tentations de demain. / قاعدة الالتزام المسبق.
- *Transparence* : information publique et vérifiable ; elle réduit l'asymétrie d'information, terrain naturel de la rente. / الشفافية.

**K — Konkret.** Norvège : règle écrite, consensus, publication des placements et des listes d'impôts ; retrait de 2,7 %. Algérie : plancher légal du FRR de 740 Mds DA franchi grâce à la loi de finances 2017 ; retrait de 59,5 % du solde en 2016 ; fonds épuisé en février 2017.

**I — Intelligence.** Une règle ne vaut que ce que coûte sa violation. La transparence est le mât ; la règle n'est que la corde.
القاعدة لا تساوي إلا ثمن خرقها. الشفافية هي الصاري، والقاعدة مجرد حبل.

**M — Maîtrise.** Exercice : gain de 2 000 000 DA ; 70 % investis, retrait de 3 % réel. Et en dinars à 3 % nominal avec 9,6 % d'inflation ?

<details><summary>Corrigé</summary>

1 400 000 × 3 % = **42 000 DA par an**. En dinars, rendement réel ≈ −6 % : perte d'environ 84 000 DA de pouvoir d'achat la première année ; aucun retrait soutenable.
</details>

## Synthèse — Norvège × Algérie

La même rente a donné deux résultats opposés parce que les institutions étaient opposées. Même protégée, la rente endort ceux qui en vivent.

Schéma (doc en ligne) : Rente des hydrocarbures → Norvège : fonds placé à l'étranger → retrait plafonné à 3 % → capital préservé (22 683 Mds NOK) → risque : le confort (startups 1,5 % du PIB, PISA en baisse) · Algérie : FRR en dinars au Trésor → retraits pour le déficit (59,5 % en 2016) → fonds épuisé en février 2017 → risque : la dépendance (~95 % des exportations) · Leçon : une rente ne dure que protégée par une règle et la transparence.

| Notion | Norvège | Algérie |
| --- | --- | --- |
| Rente perpétuelle (2) | Retrait 2,7 % du fonds | Retrait 59,5 % du solde en 2016 |
| Maladie hollandaise (3) | Évitée : argent placé à l'étranger | Présente : importations financées par la rente |
| Incitations (4) | Confort, peu de startups | Recherche de rente réglementaire (quotas, agréments, change) |
| Loi de puissance (5) | Trop peu de tentatives | Très peu de tentatives financées |
| Institutions (7) | Règle écrite + transparence totale | Plancher légal franchi en 2017 |

## Sept règles permanentes

| N° | Règle | Notion | Application |
| --- | --- | --- | --- |
| R1 | Mesurer toute richesse en rente perpétuelle réelle, en euros | 2 | 100 Md$ = 3 Md$ par an à 3 % réel |
| R2 | Classer chaque source de valeur : rente directe, indirecte ou compétence | 1, 4 | Construire sur la compétence |
| R3 | Contrôler tout chiffre important par son taux implicite | 6 | Valeur ÷ poids ; annonce ÷ base |
| R4 | Stratégie barbell | 5 | Plancher sûr + nombreux petits paris |
| R5 | Règles d'engagement écrites | 7 | Épargne automatique, capital intouchable, actif à rendement réel positif |
| R6 | La transparence comme produit | 7 | Rendre l'information vérifiable |
| R7 | Le capital humain d'abord | 4 | Études (bac 2028, finance en Europe) |

## Fiche-mémoire

1. Une rente ne dure que si on n'en dépense que le rendement réel : C = r × V. / الريع لا يدوم إلا إذا لم نصرف منه إلا عائده الحقيقي.
2. Même protégée, la rente endort : elle rend le risque et l'effort moins rentables que le confort. / حتى حين يُحمى، الريع يُنيم.
3. Un chiffre ne se croit qu'après son taux implicite. / لا يُصدَّق رقم إلا بعد حساب نسبته الضمنية.

## Examen final

1. Fonds de 500 M€ à 3 % réel : retrait perpétuel ? → 15 000 000 € par an.
2. 4 % nominal, 6 % d'inflation ? → ≈ −2 % réel ; aucun retrait soutenable.
3. 300 clients × 50 M DA d'imports, « 2 Mds DA économisés » ? → 13,3 % de la valeur : annonce à vérifier.
4. p = 10 %, 7 projets ? → 1 − 0,9^7 = 52 %.
5. Agrément / gisement / maîtrise du classement / écart de change ? → indirecte / directe / compétence / indirecte.
6. Pourquoi la Norvège évite la maladie hollandaise mais pas celle des incitations ? → le fonds hors du pays empêche l'afflux ; mais 27 % du budget payés par le fonds rendent la sécurité bon marché et le risque relativement cher.

## Sources

NBIM (rapport semestriel 2026 et annuel 2025) ; ministère norvégien des Finances (livre blanc 2026, politique budgétaire 2026, cadre de la règle de 3 %) ; NGU (ressources en phosphate) ; Courthouse News et Agrimarketing (estimation Norge Mining révisée de 100 à 50 ans) ; Algérie Eco, Capmad, Zawya, TSA (Bled El Hadba) ; NHH (Bech Holte ; exode et exit tax) ; FEE ; Swissinfo ; Le360, Maghreb Emergent, Algérie360 (FRR et hydrocarbures) ; ONS (inflation septembre 2026). Liens complets dans le doc d'analyse des 39 captures.
