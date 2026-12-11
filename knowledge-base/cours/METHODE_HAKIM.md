# Méthode HAKIM — le modèle d'enseignement du déclarant (version 2, séance d'enquête)

Modèle créé le 05/12/2026 pour ABDEL HAKIM HADJALLAH, refait le même jour après son verdict sur la version 1 : « عمل فاشل… لا استراحة ولا قاعدة تطبيقية ولا نظام ». La version 1 (un document, sept notions, français d'abord, formules posées sans dérivation) est abandonnée. Elle reste en archive : `LECON_01_RENTE_NORVEGE_ALGERIE.md`.

Ce qu'il a demandé, mot pour mot : « فهمني بالتحقيق المفصل… هاذي علاش، هاذي واش تكون، منين جات، كفاش جات، علاش هنا، علاش نطبقوها هنا، علاش لازم النتيجة هكا، كفاش تأكدت بلي صحيحة، طريقة باش نشفى ومننساش، كونك عملي، متعبنيش ».

## 1. L'unité : la séance (الحصة)

| Règle | Contenu |
| --- | --- |
| Une idée | Une seule idée par séance. Une leçon longue devient une série de séances (Leçon 1 = 7 séances). |
| Durée | 25 minutes de lecture, deux pauses (استراحة) avec une question à faire de tête, réponse cachée. |
| Langue | **Arabe d'abord** (titres en darija simple), terme français entre parenthèses ; un calcul s'écrit avec des chiffres. |
| Image | Une image de la vie qui porte toute l'idée (ex. « البقرة والحليب » pour la rente perpétuelle), réutilisée jusqu'à la fin. |
| Rythme | La suite seulement quand il dit « راني جاهز ». |

## 2. Les huit questions d'enquête (toujours dans cet ordre)

| # | Question (ce qu'il a écrit) | Ce que la section doit contenir | Lettre HAKIM |
| --- | --- | --- | --- |
| 1 | واش هي؟ | Définition en une phrase + l'image + tableau image → terme technique (FR) | A |
| 2 | علاش كاينة؟ | Le problème réel qu'elle résout, avec un chiffre ; qui rencontre ce problème | H |
| 3 | منين جات؟ | Son origine : bon sens, puis dérivation pas à pas (au moins deux chemins qui donnent la même formule), puis le cas historique | H |
| 4 | كيفاش نحسبوها؟ | Calcul pas à pas, tableaux année par année, les cas limites (moins / égal / plus) ; pause 1 | K |
| 5 | علاش هنا؟ | Les endroits où elle s'applique, chacun avec son calcul (pays, entreprise, lui) | K |
| 6 | علاش نطبقوها هنا؟ | Pourquoi dans sa vie, son métier, son objectif (la vache de 100 Md$, `OBJECTIF.md`) | K |
| 7 | علاش النتيجة لازم تكون هكا؟ | Le « pourquoi ce chiffre et pas un autre », le piège, l'approximation comparée au calcul exact ; pause 2 | I |
| 8 | كيفاش تأكدت بلي صحيحة؟ | Au moins trois vérifications indépendantes (tableau, calcul inverse, fait officiel, moteur + test) et l'erreur qu'elles ont attrapée s'il y en a eu une | M |

Les questions 5 et 6 peuvent partager une section quand la réponse est la même.

## 2 bis. Écrire les nombres dans un texte arabe (règle du 05/12/2026)

Constat du déclarant sur la Séance 1 : « 21 268 » s'affichait « 268 21 » (lu 26 821) et les calculs s'affichaient à l'envers. Cause : l'espace normale coupe le nombre, et le texte de droite à gauche range les morceaux à l'envers. Vérifié dans un navigateur : l'espace normale reproduit l'erreur, la règle ci-dessous la supprime.

| Règle | Comment |
| --- | --- |
| Milliers | Espace fine insécable U+202F, jamais l'espace normale : le nombre reste un bloc, le 1 à gauche, jamais coupé en fin de ligne |
| Calcul | Seul sur sa ligne, sous la phrase arabe, encadré par LRI U+2066 et PDI U+2069 : il se lit de gauche à droite |
| Nombre négatif, sigle ou mot latin dans une phrase | Encadré de même (ex. −6,02 %, NBIM, R1) |
| Paragraphe | Ne commence jamais par une lettre latine ou un chiffre isolé |
| Ligne de calcul | Courte (une ligne de téléphone) ; un long calcul se coupe en étapes |
| Tableau | Trois colonnes au plus sur téléphone |

Outil : `visite/texte_ar.py` (`nombre`, `calcul`, `corriger_milliers`), testé dans `visite/tests/test_gestion.py`.

## 3. Ce qui ferme chaque séance

1. **كيفاش ما تنساش** : la question-réflexe (ex. « هذا حليب ولا بقرة؟ »), deux phrases-formules au maximum, une astuce de calcul de tête (ex. ×33), le plan de révision espacée (J+1, J+3, J+7, cinq minutes chacune), un lien avec sa vie à calculer lui-même.
2. **القاعدة التطبيقية** : la règle en trois étapes, applicable à n'importe quel montant.
3. **التمرين النهائي** : un exercice à plusieurs questions, solution détaillée cachée, vérifiée par la commande du moteur.
4. **امتحان سريع** : trois questions, réponses cachées.
5. **الحصة الجاية** : une ligne qui annonce la séance suivante et le lien avec celle-ci.

## 4. Les engagements (inchangés)

1. **Plus intelligent que la question** : reformuler la question avec précision en tête de séance, puis répondre aussi à la question plus profonde.
2. **Pas d'évidences, pas de remplissage** : seulement ce qui change une décision, un calcul ou une compréhension.
3. **Chaque chiffre contrôlé** : source et date ; tout calcul refait par `visite/gestion.py`, avec un test par exercice corrigé ; une approximation est toujours comparée au calcul exact.
4. **Pratique** : chaque séance finit par une action qu'il peut faire avec ses propres chiffres.

## 5. Ce que chaque séance relie

- Au métier de déclarant (classement, valeur, origine, régimes, délais, risques).
- Aux rentes directes et indirectes (`data/radar_rentes.json`, règles R1 à R7).
- À l'objectif : la vache de 100 Md$ (apprendre → produire → investir), mesurée en rente perpétuelle réelle en monnaie forte (R1, `../OBJECTIF.md`).
- Aux études en Europe (finance) et aux projets.

## 6. Leçons et séances

| N° | Contenu | Fichier | État |
| --- | --- | --- | --- |
| 0 | Cours de microéconomie, comptabilité et algèbre (14 pages) | `COURS_ECONOMIE_COMPTA_ALGEBRE.md` | archive |
| 1 | La rente : Norvège × Algérie (version 1, un seul document) | `LECON_01_RENTE_NORVEGE_ALGERIE.md` | archive, remplacée par les séances |
| 1.1 | Séance 1 — البقرة والحليب : la rente perpétuelle (C = V × r, V = C ÷ r) | `LECON_01_SEANCE_1.md` | livrée |
| 1.2 | Séance 2 — البير والدلو : la rente revient à celui qui sait (ressource, droit, compétence, capital ; Irak 1935, Irak 1952, Norvège) | `LECON_01_SEANCE_2.md` | livrée (PDF, 11/12/2026) |
| L.1.1 | Livre P1 S1 — العنوان : la structure du SH (2 | 2 | 2 | 4) | `LIVRE_P1_SEANCE_1.md` | livrée (PDF, 11/12/2026) |
| L.1.2 | Livre P1 S2 — باب الدار : lire la ligne entière (charges, formalités FAP, décisions) | `LIVRE_P1_SEANCE_2.md` | livrée (PDF, 11/12/2026) |
| 1.3 | Séance 3 — les règles d'engagement écrites (R5) : pourquoi la Norvège n'a pas tué la vache ; la clause or du contrat irakien | à écrire | quand il est prêt |
| 1.3–1.7 | Rendement réel et change, maladie hollandaise et TCR, recherche de rente, barbell et loi de puissance, taux implicite | à écrire | à venir |
