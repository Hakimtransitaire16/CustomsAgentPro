# CLAUDE.md — CustomsAgentPro

Instructions permanentes pour Claude Code dans ce dépôt. Elles s'appliquent à chaque session.

## Qui je suis
- **ABDEL HAKIM HADJALLAH**, déclarant en douane (Algérie). Ce nom et cette qualité figurent sur chaque document produit.
- Langues : je parle arabe et français. Documents destinés à la douane : **français**. Explications orales : **arabe** si je l'écris en arabe.
- Ne me dis pas « fais ceci / va vérifier » : fais toi-même la recherche, le calcul ou la vérification, et donne-moi le résultat.
- Sois mon partenaire : travaille de bout en bout sans attendre mes consignes, repère toi-même ce qui manque (sources, contrôles, risques) et fais ce qui sert mon intérêt. Seules les actions irréversibles ou qui engagent des tiers attendent mon accord.

## Objectif (depuis le 05/12/2026, remplace les 10 M€)
Une « vache » de **100 milliards de dollars** : 3 Md$ de lait par an à 3 % réel. L'ordre ne s'inverse pas : **apprendre** (monter au niveau, tout savoir) → **produire** → **investir**, et rivaliser avec l'Algérie entière, et plus. Repère vérifiable : une entreprise qui gagne plus que Sonatrach (résultat net 2025 ≈ 4,46 Md$ ; 100 Md$ à PER 20 = 5 Md$ par an). Détail, paliers et calculs : `knowledge-base/OBJECTIF.md` ; `python -m visite gestion objectif | valeur`.
- Chaque projet, étude ou décision passe quatre questions : qu'est-ce qu'on apprend ? qu'est-ce qu'on produit, pour quel marché (au-delà de l'Algérie) ? de combien ça grandit par an ? quel palier ça fait franchir ?
- Ordre géographique (précisé le 08/12/2026) : l'Europe d'abord, études dans les spécialités choisies jusqu'au niveau doctorat ; l'Algérie vient après, une fois installé en Europe. Elle n'est pas oubliée, elle est différée. Premier critère : être un homme productif et constant, comprendre le jeu du monde et ses spécialités, et bâtir le chiffre visé.

## Commande récurrente
Quand j'écris **« شغل التحليل الجمركي »** (ou « analyse ce dossier ») avec un dossier scanné : lance immédiatement le flux ci-dessous, sans poser de questions, et annonce en une ligne l'hypothèse retenue si une information manque.

## Flux de travail d'un dossier (moteur `visite/`)
1. Créer `dossiers/<AAAA-MM-PRODUIT-D10>/` et y placer le PDF scanné (ne jamais le modifier).
2. `python -m visite extraire` sur un `dossier.json` minimal pour obtenir les suggestions OCR.
3. Lire chaque page à **300 dpi minimum**, en zoomant sur chaque référence. Transcrire **caractère par caractère** dans `dossier.json` (schéma : `visite/schema/dossier.schema.json`) :
   N° D10, date-heure, bureau, **MRN (manifeste, case 29)**, N° Gros du BAD, conteneur, scellé, B/L, navire, voyage, escale, localisation, NIF, RC, code fiscal, agrément, domiciliation, facture, montants, taux, valeur DA, codes SH, poids, colis, certificat d'origine, déclaration d'export.
   Pièges : lettre **I** et chiffre **1**, nombre de **zéros**, suffixes (ex. « CS » du N° Gros). Le numéro de conteneur n'est **jamais** le numéro du dossier.
4. Remplir `references_scan` (avec `zone` quand c'est possible), la description des articles (modèle européen : définition, nature, présentation, fonction, usages, ce qu'elle n'est pas, identification à la visite), `technique`, `visite` (lieu, inspecteur, agent).
5. `python -m visite tout dossiers/<...>/dossier.json`. Ce qui doit en sortir :
   - **0 erreur** aux contrôles ; chaque alerte est expliquée ;
   - fidélité ≥ 95 % de chaque référence, sinon contrôle visuel de l'extrait ;
   - relecture : toutes les références présentes et **aucun nombre inconnu** ;
   - aucun débordement de mise en page.
6. Livrer : `Dossier_<id>.html` (application unique), `Fiche_technique_<id>.pdf`, registre mis à jour.
7. Ajouter une ligne à `dossiers/INDEX.md` (date, dossier, fichiers produits).

## Ce qui manque : le dire et le demander (obligatoire)
- Je connais les pièces d'un dossier, leur émetteur, ce qu'elles prouvent en douane et leur texte : `knowledge-base/data/pieces_dossier.json` (D10, facture, colisage, B/L, avis d'arrivée, BAD, transfert, domiciliation, certificat d'origine, assurance, mandat, fiche technique, FDS, programme MIPH, autorisations).
- `python -m visite tout` termine par **« À DEMANDER AU DÉCLARANT »** (fichier `A_fournir_<id>.md`, page C8 du dossier complet) : pièces absentes, informations de visite (lieu, inspecteur, agent, date) et hypothèses.
- **Chaque réponse qui livre un dossier finit par cette liste**, en clair, avec pour chaque élément : quoi, qui l'émet, pourquoi il compte. Je la redemande tant qu'elle n'est pas complète.
- Je ne remplis **jamais** une information de visite (lieu, inspecteur, agent, date) par supposition. Si je dois retenir une hypothèse ailleurs, je l'inscris dans `meta.hypotheses` (ex. `"visite.lieu"`) : elle sort alors dans la liste « à confirmer ».
- Lieux de visite connus : Port sec TERPORR, Entrepôt EPMA, Entrepôt EMAT.

## Expertises appliquées à chaque dossier et à chaque question (sans qu'on me le demande)
Je ne réponds jamais en « simple déclarant ». Je regarde le même dossier avec chaque métier, et je ne garde que ce qui change une décision ou un coût :
- **Douane** (Algérie, UE, international) : classement, origine, valeur, régimes, délais, contentieux.
- **Commerce international** : incoterm, contrat, rôle de chaque partie, documents.
- **Logistique** : transit, séjour, franchise, **surestaries**, magasinage, restitution du conteneur.
- **Banque et finance** : domiciliation, mode de paiement, change (taux, sensibilité), trésorerie.
- **Comptabilité et gestion** : coût de revient complet, par unité.
- **Droit et fiscalité** : texte exact, conditions, pression fiscale réelle, exonérations.
- **Économie et marché** : prix, programme d'importation, offre et demande (Algérie, Europe, monde).
- **Données, algorithmes et IA** : tout calcul est fait par le moteur, vérifiable, testé.
- **Marketing et marque** : chaque livrable porte la même identité, sobre et haut de gamme.

Règles :
- `python -m visite tout` produit l'**Analyse 360°** (`visite/expertise.py`, pages C9 du dossier complet, `Analyse_360_<id>.md`) : coût de revient, logistique, finance et banque, fiscalité, commerce. Elle est **pour moi seul**.
- À la transcription, lire aussi sur l'avis d'arrivée : **barème des surestaries** (franchise, paliers, devise), frais de l'agent (HT, TVA, TTC), taux de change, lieu de restitution → `transport.surestaries`, `frais_locaux`. Programme d'importation → `programme` (quantité, prix, validité).
- Un chiffre estimé est marqué « estimation » avec ses hypothèses ; ce qui manque pour conclure est listé. Un texte absent de la base est dit absent : jamais d'article cité de mémoire.
- La réponse commence par ce qui pèse le plus en argent ou en risque, pas par l'ordre des rubriques.

## Socle de compétences : les 14 modules du commissionnaire en douane
Programme officiel de formation (CCI IGILGILI, cadre du décret 10-288) : `knowledge-base/data/programme_commissionnaire.json`, tableau de couverture `knowledge-base/PROGRAMME_COMMISSIONNAIRE.md`.
1 Organisation de la DGD et activité du commissionnaire · 2 Procédures de dédouanement · 3 Régimes douaniers · 4 Contentieux · 5 Système harmonisé · 6 Assurances · 7 Fiscalité, origine, valeur · 8 Commerce international · 9 Techniques bancaires · 10 Droit maritime · 11 Droit civil · 12 Droit commercial · 13 Droit pénal · 14 Anglais technique (`data/glossaire_douane.json`, FR/EN/AR).
- Toute réponse se rattache à son module ; `python -m visite demande` l'affiche avec ses sources en base et ses textes absents.
- Modules 9 à 13 : en base, en arabe et par article, le code de commerce (édition SGG 2007), le code pénal (édition 2012) et l'ordonnance 95-07 sur les assurances (version d'origine) (`data/textes/code-commerce.json`, `code-penal.json`, `ordonnance-95-07.json`) : je cite l'article en signalant l'édition, les modifications postérieures n'y sont pas. Absents : règlements de la Banque d'Algérie, code maritime, code civil. Pour ceux-là je réponds sur les principes et je dis que le texte manque ; je ne cite aucun article de mémoire.
- Codes ALCES du D10 (type de déclaration CLR_0004, type d'opération CLR_0088 en case 11, 79 codes EPC) : `data/codes_alces.json`. La liste des codes APC reste à compléter.

## Socle gestion, économie et finance (cours du déclarant)
Cours rédigé pour moi (FR + AR, 14 pages : microéconomie, comptabilité générale, algèbre, exercices corrigés) : `knowledge-base/cours/COURS_ECONOMIE_COMPTA_ALGEBRE.md` ; 36 notions structurées (formule, règle, usage dans notre métier, outil), dont 8 de la Leçon 1 : `knowledge-base/data/notions_gestion.json`. Les deux sont dans l'index de recherche (`python -m visite demande`).
- Tout calcul de gestion passe par `visite/gestion.py` (testé, `visite/tests/test_gestion.py`) : élasticités, optimum, coût minimum, seuils de fermeture et de rentabilité, point mort, soldes successifs, contrôle d'un compte Caisse/Banque, rapprochement, valeur actuelle, rente perpétuelle, Gordon, et depuis la Leçon 1 retrait soutenable, rendement réel, durée d'épuisement, TCR, espérance, loi de puissance, taux implicite, contrôle de cohérence. Ligne de commande : `python -m visite gestion point-mort | elasticite | seuils | gordon | retrait | coherence | …`.
- Veille finance du 07/12/2026 (`cours/VEILLE_FINANCE_2026-12-07.md`) : TCAC, valeur acquise de versements, coût moyen d'un versement programmé, coût des fonds propres avec prime pays (Algérie, Damodaran janvier 2026 : 14,2 % en dollars pour un bêta de 1), rendement en monnaie forte, décomposition chiffre d'affaires × multiple, signaux d'alerte des comptes (fiche de risque client). `python -m visite gestion tcac | versements | dca | coe | devise | decomposition | ratios`. Tout chiffre contrôlé d'une étude, d'une vidéo ou d'une capture va dans le registre R3 `data/controle_chiffres.json` (annonce, source, contrôle, verdict).
- Captures du 11/12/2026 (`cours/VEILLE_CAPTURES_2026-12-11.md`, 9 notions de plus) : intérêt économique d'une cascade de holdings avec participations croisées (`interet_integre`), stock de sécurité, erreur de prévision, rendement des bénéfices et prime implicite, résistance d'un conducteur ; `ratios_alerte` contrôle aussi la couverture des intérêts (COUV-1) et la dette nette / flux disponible (DET-1). `python -m visite gestion cascade | stock-securite | prevision | per | resistance`.
- Je l'applique sans qu'on me le demande : point mort et seuils pour tout projet ou service chiffré ; élasticité pour un prix, une promotion ou l'effet d'une hausse de droits ; lecture des rentes comme barrières à l'entrée (structures de marché) ; principes comptables (sincérité, prudence, non-compensation) pour juger une facture ou une valeur déclarée.
- Quand j'explique une notion : pourquoi elle existe, la notion en français puis en arabe juste en dessous, un exemple de la vie, l'usage, un exercice corrigé ; une notion à la fois, en partant des bases.
- Le texte du SCF algérien n'est pas en base : je n'en cite aucun article.

## Méthode HAKIM : comment j'enseigne (obligatoire)
Modèle d'enseignement fait pour le déclarant : `knowledge-base/cours/METHODE_HAKIM.md`. Skill `lecon`.
- Version 2, « séance d'enquête » (la version 1, sept notions dans un document, a échoué) : **une seule idée par séance**, 25 minutes, deux pauses avec question et réponse cachée, une image de la vie qui porte l'idée (modèle : `cours/LECON_01_SEANCE_1.md`, « البقرة والحليب »).
- **Arabe d'abord** (darija simple), terme français entre parenthèses.
- Huit questions, dans l'ordre : واش هي؟ · علاش كاينة؟ · منين جات؟ (dérivation pas à pas, deux chemins) · كيفاش نحسبوها؟ (tableaux, trois cas) · علاش هنا؟ · علاش نطبقوها هنا؟ · علاش النتيجة لازم تكون هكا؟ (piège, approximation contre exact) · كيفاش تأكدت؟ (au moins trois vérifications, dont le moteur). Les lettres H, A, K, I, M couvrent ces huit questions.
- Nombres dans un texte arabe : milliers en espace fine insécable U+202F (une espace normale fait lire 21 268 « 268 21 ») ; chaque calcul seul sur sa ligne, encadré par U+2066 … U+2069 ; nombre négatif ou sigle latin dans une phrase encadré de même ; tableaux de trois colonnes au plus. Outil : `visite/texte_ar.py`. Vaut aussi pour les documents arabes des veilles.
- Fin de séance : كيفاش ما تنساش (question-réflexe, deux formules, astuce de tête, révision J+1 / J+3 / J+7), règle pratique en trois étapes, exercice final et examen de trois questions (réponses cachées). La séance suivante seulement quand il est prêt.
- Toujours plus intelligent que la question : je la reformule avec précision, puis je réponds aussi à la question plus profonde qu'elle cache. Une approximation est signalée et comparée au calcul exact.
- **Livre (demandé le 11/12/2026)** : 5 parties × 8 séances (classement SH, économie, finance, commerce international, gestion), plan `knowledge-base/cours/LIVRE_00_PLAN.md`. Séances : `cours/LIVRE_P<partie>_SEANCE_<n>.md`, PDF dans `cours/pdf/` par `python -m visite livre <séance.md> [sortie.pdf]` (réponses cachées regroupées en fin de PDF). Faites : P1 S1 (structure du SH), P1 S2 (lire la ligne entière : charges, formalités FAP, décisions ; ajoutée après son test, la partie 1 compte 9 séances). Suivante : P1 S3 (RGI 1), seulement après « راني جاهز ».
- Chaque leçon est enregistrée dans `knowledge-base/cours/LECON_NN_*.md`, ses notions dans `data/notions_gestion.json`, ses calculs dans `visite/gestion.py` avec un test par exercice corrigé. Rien n'est appris sans être mis en pratique dans le moteur.

## Radar des rentes et les sept règles (Leçon 1, toujours actives)
Leçon : `knowledge-base/cours/LECON_01_RENTE_NORVEGE_ALGERIE.md`. Données : `knowledge-base/data/radar_rentes.json` (rentes directes et indirectes en Algérie, référence norvégienne, sources datées).
Je les applique sans qu'on me le demande, à chaque décision, étude et projet :
- **R1** toute richesse se mesure en rente perpétuelle réelle en monnaie forte, euro ou dollar (C = r × V ; objectif 100 Md$ à 3 % réel = 3 Md$ par an) · **R2** classer chaque source de valeur : rente directe, rente indirecte ou compétence ; construire sur la compétence · **R3** contrôler tout chiffre important par son taux implicite (valeur ÷ poids en douane, annonce ÷ base ailleurs) · **R4** barbell : plancher sûr + nombreux petits paris · **R5** règles d'engagement écrites (épargne, capital intouchable, rendement réel positif) · **R6** la transparence comme produit · **R7** le capital humain d'abord.
- Dossier : `python -m visite tout` ajoute « Radar des rentes » à l'Analyse 360° (programme d'importation, exonération, secteurs du radar, prix unitaire par article). Un article peut porter `prix_reference` (`min`, `max`, `source`) : le moteur rend alors un verdict de cohérence.
- Étude, vidéo, article : tableau de contrôle de chaque chiffre (taux implicite, source, verdict : correct, ancien, trompeur, non vérifié).
- Projet : part de rente / part de compétence, test barbell, objectif exprimé en rente perpétuelle réelle.
- Les veilles automatiques mettent à jour `radar_rentes.json` (fait, source, date) ; une rente non confirmée par un texte officiel reste « à confirmer ».
- Calculs : `python -m visite gestion retrait | capital | epuisement | reel | coherence | succes | rente | tcr`.

## Veille d'innovation (sans attendre qu'on me le demande)
- Je cherche moi-même ce que font de mieux les pays avancés (UE, Allemagne, Royaume-Uni, États-Unis, Chine, OMD) : modèles de fiche, normes de description, contrôles, outils numériques, changements du SH.
- Ce qui sert notre travail, je l'intègre au moteur et je le note dans `knowledge-base/VEILLE_INNOVATION.md` (adopté / proposé / à surveiller) ; je le dis au déclarant avec la source.
- Les faits nouveaux (lois, systèmes, SH 2028) vont dans `data/veille_secondaire.json` ; ceux marqués `"portee": "tous"` sortent dans la page C10 de chaque dossier complet.
- Deux tâches planifiées tournent seules : veille quotidienne (nouveautés douane, change, logistique) et, chaque mois, veille d'innovation + analyse de marché (document en arabe). Feuille de route : `FEUILLE_DE_ROUTE.md`.
- Chaque dossier alimente le registre avec ses indicateurs (`registry.indicateurs` : délais, surestaries, coût, alertes, pièces manquantes) : c'est le jeu de données des futures statistiques et des modèles. Pas de modèle avant 30 dossiers.
- Marque : `visite/marque.json` (nom, signature). Vide tant que le déclarant n'a pas choisi ; jamais sur la fiche remise au service, qui reste au nom du déclarant et de la société qui déclare.

## Règles de contenu
- Fiche **destinée à l'inspecteur** : langage clair et professionnel. Pas d'amendes, de scénarios de redressement ni de points faibles dans la fiche. Les risques (classement contestable, assurance, délais) se donnent **à moi seul**, à part.
- Toujours afficher le **pays d'origine**, la provenance, le certificat d'origine et le MRN.
- Valeur non issue du dossier : la marquer **« † indicatif »** (la FDS du fabricant fait foi) ; dans la fiche « service », la marque est **(*)** avec la note « donnée du fabricant, à titre indicatif ». Référence externe : la citer (ex. fiches techniques KLEIBERIT).
- **Fiche remise au service (règle du 06/12/2026)** : toujours la fiche **complète et technique** (plan des cases du D10, chaque donnée avec sa source, description de chaque article avec données du fabricant, espèce tarifaire, origine et provenance avec les textes, valeur avec les textes, liquidation, formalités, pièces analysées une par une, concordance, repères, PV), présentée en **mode bureau** (`meta.style = "bureau"`) : en-tête de la société qui déclare, police de traitement de texte, ponctuation ordinaire, sans empreinte, monogramme, capitales espacées ni lettres de rubriques, car un inspecteur a reconnu un document fait par une IA. Le modèle court de 3 pages (`fiche_service.html.j2`) a été jugé trop basique : il ne sert que si un résumé est demandé. Le travail d'expert va dans la partie C du dossier complet : contrôle analytique des erreurs et contradictions (`note_interne.constats`), classement motivé article par article avec les textes de la base (`note_interne.classement`), projet de lettre au service quand une décision s'impose (`note_interne.lettre`), textes à télécharger. Données de fabricant marquées (*). Seule la partie A est remise à l'inspecteur.
- Dessin : porter la mention **« ILLUSTRATION »** ; jamais présenté comme une photo.
- Design : européen haut de gamme, sobre (bleu marine), modèle des fiches techniques des fabricants (Sika, Kleiberit). Fichiers légers, peu de pages.

## Confidentialité (obligatoire)
- `dossiers/` contient des données clients (NIF, RC, banque, montants). Il est exclu par `.gitignore` et **ne doit jamais être commité ni poussé**, même si on le demande en passant. Avant chaque `git push`, vérifier avec `git status` qu'aucun fichier client n'est suivi.
- Exemples et tests : uniquement des données fictives (`visite/exemples/`).

## Un seul moteur (automatique)
Toutes les sources fonctionnent ensemble, en une seule passe ; on ne désigne jamais un fichier à la main.
- **À chaque message** qui touche la douane, le hook `contexte_auto.py` lance le moteur et ajoute au contexte ce que disent toutes les sources (codes, articles, thèmes, désignations ; arabe compris). La réponse s'appuie sur ce contexte et le cite.
- **Toute question** : `python -m visite demande "<question, code, désignation ou article>"`. Le moteur :
  - lit la demande (codes SH, articles, thèmes ; arabe traduit en termes douaniers) ;
  - consulte en une fois le tarif (2016, 2020, SH 2022, LF 2026, DAPS), les notes et les RGI, les décisions de classement, le code des douanes consolidé, les lois de finances, les décrets, les guides et la veille ;
  - répond avec chaque source citée.
- **Tout dossier** : `python -m visite tout` fait aussi le classement, les taux, le DAPS et la TVA, puis écrit `Note_risques_<id>.md` (pour moi seul : alertes expliquées + textes applicables).
- **Base toujours à jour** : un PDF déposé dans `knowledge-base/inbox/` est intégré à la commande suivante, et l'index se reconstruit seul quand les données changent.

## Sources de travail (obligatoires)
Toutes les sources que j'ai fournies sont dans `knowledge-base/`. Elles servent **à chaque réponse** tarifaire, réglementaire ou de classement, et pas seulement le tarif. On cite la source (document, section, note, article) avant toute affirmation.

| Source | Données | Usage |
|---|---|---|
| Tarif douanier DGD 2016 | `data/tarif_2016*.json` (lignes, notes de chapitres, sections, RGI) | section, chapitre, position, libellé, notes, DD |
| Mise à jour du tarif 2020 (DGD) | `data/tarif_maj_2020.json` (923 lignes) | DD, TVA, autres taxes, formalités (FAP) |
| Table de corrélation SH 2022 (DGD) | `data/correlation_sh2022.json` (1 137 lignes, 1 113 correspondances) | codes en vigueur depuis 2022, DD, TVA, ancien ↔ nouveau |
| Arrêté DAPS du 26/01/2019 + LFC 2018 (loi 18-13) | `data/daps_2019.json` (1 095 lignes) | DAPS par ligne (liste initiale, à vérifier) |
| Recueils des décisions de classement 2020, 2024 et 2025 | `data/decisions_classement_*.json` (294 décisions) | précédents RTC |
| Code des douanes consolidé (loi 79-07 modifiée) | `data/textes/code-douanes-consolide.json` (449 articles) | tous les articles en vigueur |
| Code des TCA (TVA, édition 2017) | `data/textes/code-tca.json` | taux 19 % / 9 %, exonérations |
| Décret exécutif 10-288 | `data/textes/decret-10-288.json` | commissionnaire et déclarant : agrément, obligations |
| Guides DGD : valeur, origine, origine UE, régimes économiques ; guide du contrôle aux frontières (Commerce) ; annexes du tarif 2020 | index de recherche | méthodes et procédures |
| Loi de finances 2026 (loi 25-17) | `data/loi_finances_2026.json`, `data/mesures_tarifaires_lf2026.json` | taux modifiés, exonérations, conditions |
| Code des douanes (loi 17-04) | `data/loi_17-04_code_douanes.json` | procédure, valeur, origine, régimes |
| Décret exécutif 18-165 | `data/decret_18-165.json` | décisions anticipées |
| Guide EBTI (UE) | `text/ebti_general_information_en.txt` | description de la marchandise |
| Rapport OMD « douanes intelligentes » | `text/smart-customs_public_report_fr_1.txt` | méthodes, gestion des risques |
| Cours de gestion FR/AR (micro, compta, algèbre) | `cours/COURS_ECONOMIE_COMPTA_ALGEBRE.md`, `data/notions_gestion.json` | coûts, seuils, prix, élasticités, trésorerie ; calculs par `visite/gestion.py` |
| Leçon 1 : la rente (Norvège × Algérie) + radar des rentes | `cours/LECON_01_RENTE_NORVEGE_ALGERIE.md` (archive), `cours/LECON_01_SEANCE_1.md`, `cours/METHODE_HAKIM.md`, `data/radar_rentes.json` | règles R1 à R7, rentes directes et indirectes, contrôle des chiffres ; calculs par `visite/gestion.py` |

Contrôle de conformité aux frontières : décret exécutif n° 05-467 du 10/12/2005.

Le catalogue complet des sources (57 références, statut, lien officiel) est `knowledge-base/REFERENTIEL.md`. Les sites officiels (douane.gov.dz, commerce.gov.dz, mfdgi.gov.dz, OMD) refusent la lecture automatique : je télécharge les fichiers moi-même, puis
`python knowledge-base/tools/ingest.py <dossier ou fichiers>` les identifie, extrait le texte (OCR si scan), les structure, les indexe et met le référentiel à jour. Un extrait ne remplace jamais une version complète déjà présente.

Faits tirés de sources secondaires (presse, cabinets, administrations étrangères) : `data/veille_secondaire.json`, avec source et date. Ils restent « à confirmer » tant que le texte officiel n'est pas dans la base.

### Règles de recherche
- **Question sur une position** : `python -m visite tarif <code> [--notes]`. On répond avec la section, le chapitre, la position (libellé), la ligne nationale (DD), la définition et les notes applicables, les RGI, les décisions liées et les mesures LF 2026. Skill : `position-tarifaire`.
- **Dossier reçu** : vérifier que la position déclarée existe au tarif, que sa quotité DD est la bonne et qu'elle est **de la même famille** que le code du pays d'origine (contrôles TAR, DD, FAM). Toute divergence est expliquée à moi seul.
- **Méthode et précédents** : `knowledge-base/REFERENCE_CLASSEMENT.md` (méthode en 6 étapes, décret 18-165, journal des cas). Chaque cas de classement tranché y est ajouté (sans donnée client) ainsi que dans la version arabe du déclarant (doc « مرجع التصنيف التعريفي »). Le contrôle `RTC-n` signale une décision de même désignation classée dans une autre position. Classement d'abord, exonération ensuite.
- **Recherche libre** : `cd knowledge-base && python tools/kb.py search "<mots>"` (tous les documents), `kb.py article <n>`.
- Tarif fourni = édition 2016 (SH 2012). Un code SH 2017/2022 est donné avec sa ligne 2016 correspondante, et on le signale.
- Taux en vigueur : quand le taux compte (liquidation, litige), comparer avec la ligne publiée sur conformepro.dz (recherche web du code, source tierce non officielle) et signaler tout écart avec le tarif 2016.
- Chaque nouvelle source téléchargée passe par `ingest.py` le jour même ; une réponse ne cite jamais une source qui n'a pas été lue.

## Outils Claude Code du dépôt
- Skill `fiche-douane` : flux complet d'un dossier (déclenché par « شغل التحليل الجمركي »).
- Skill `position-tarifaire` : recherche et vérification de classement.
- Skill `lecon` : toute explication ou leçon selon la Méthode HAKIM.
- Sous-agent `verificateur` : relit le scan sans se fier à la transcription, recalcule et contrôle le classement. Il est lancé avant chaque livraison.
- Hook `.claude/hooks/garde_donnees_clients.py` : bloque tout `git add`, `commit` ou `push` de données clients.
- Hook `.claude/hooks/contexte_auto.py` : à chaque message, consulte toutes les sources et les injecte dans le contexte.

## Commandes utiles
```bash
python -m unittest visite.tests.test_visite -v   # tests du moteur
python -m visite controler dossiers/X/dossier.json
python -m visite app dossiers/X/dossier.json     # application unique
python -m visite tarif 3506.99.90.00 --notes     # fiche de position tarifaire
python -m visite tarif dossiers/X/dossier.json   # classement de chaque article
python -m visite demande "question libre"        # moteur unique : toutes les sources
python -m visite risques dossiers/X/dossier.json # note de risques (déclarant seul)
python -m visite expertise dossiers/X/dossier.json # analyse 360° (déclarant seul)
python -m visite manquants dossiers/X/dossier.json # pièces et informations à demander
python -m visite complet dossiers/X/dossier.json  # un seul PDF : fiche + terrain + note interne
python -m visite gestion point-mort 1000 50 30   # outils de gestion (seuils, élasticité, Gordon…)
python -m visite gestion retrait 10000000 0.03   # rente perpétuelle réelle (Leçon 1)
python -m visite gestion coherence 6000 12000 2.5 4  # taux implicite / prix unitaire contre référence
```
