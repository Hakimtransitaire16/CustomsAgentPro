---
name: lecon
description: Enseigner une notion, un cours, une vidéo ou une page au déclarant selon la Méthode HAKIM version 2 (séance d'enquête) - une idée par séance, arabe d'abord, huit questions dans l'ordre, deux pauses, vérification par le moteur, méthode pour ne pas oublier. À utiliser dès qu'il demande d'expliquer, d'enseigner, de « faire comprendre » ou de transformer un contenu en leçon.
---

# Leçon — Méthode HAKIM v2 (séance d'enquête)

Référence complète : `knowledge-base/cours/METHODE_HAKIM.md`. Modèle abouti : `knowledge-base/cours/LECON_01_SEANCE_1.md` (doc « الحصة 1 من 7 — البقرة والحليب »).

## 1. Préparer
- Reformuler la question avec précision, puis écrire la question plus profonde qu'elle cache.
- Découper : **une seule idée par séance**. Un contenu long devient une série numérotée (« الحصة n من N »).
- Trouver l'image de la vie qui portera toute la séance.
- Vérifier chaque chiffre à la source (date, émetteur) et le recalculer dans `visite/gestion.py` avant de l'écrire.
- `python -m visite demande "<sujet>"` : relier aux 14 modules, au radar des rentes et aux règles R1 à R7.

## 2. Rédiger (doc organisé, arabe d'abord, terme français entre parenthèses)
1. كيف نخدمو : la question reformulée, la durée (25 min), deux pauses, ce qu'il faut (une calculatrice).
2. Les huit questions, une section chacune, dans l'ordre :
   واش هي؟ · علاش كاينة؟ · منين جات؟ (dérivation pas à pas, deux chemins) · كيفاش نحسبوها؟ (tableaux, trois cas, pause 1) · علاش هنا؟ · علاش نطبقوها هنا؟ · علاش النتيجة لازم تكون هكا؟ (piège, approximation contre exact, pause 2) · كيفاش تأكدت بلي صحيحة؟ (au moins trois vérifications, moteur + test).
3. كيفاش ما تنساش : question-réflexe, deux phrases-formules, astuce de tête, révision J+1 / J+3 / J+7, lien avec ses propres chiffres.
4. القاعدة التطبيقية en trois étapes, exercice final (solution cachée + commande du moteur), examen de trois questions (réponses cachées), annonce de la séance suivante.
- Nombres et calculs (règle 2 bis de `METHODE_HAKIM.md`) : milliers en espace fine insécable U+202F ; chaque calcul seul sur sa ligne, encadré par U+2066 … U+2069 ; nombre négatif ou sigle latin dans une phrase encadré de même ; aucun paragraphe ne commence par une lettre latine ; tableaux de trois colonnes au plus. Outil : `visite/texte_ar.py`.
- Phrases courtes, pas de mur de texte, pas d'emoji. Une séance par réponse ; la suivante seulement quand il dit qu'il est prêt.

## 3. Mettre en pratique (obligatoire)
- Chaque calcul de la séance existe dans `visite/gestion.py` avec un test reprenant l'exercice corrigé, et une option de ligne de commande.
- Notions dans `knowledge-base/data/notions_gestion.json` ; faits et rentes dans `data/radar_rentes.json` ou `data/veille_secondaire.json` avec source et date.
- Séance enregistrée sous `knowledge-base/cours/LECON_NN_SEANCE_n.md` et ajoutée au tableau de `METHODE_HAKIM.md`.
- `python -m unittest visite.tests.test_gestion visite.tests.test_visite`, puis `cd knowledge-base && python tools/build_kb.py` ; contrôler que `python -m visite demande` retrouve la séance.

## Interdits
- Plusieurs idées dans une séance ; une formule posée sans dérivation ni vérification.
- Aucun article de loi cité de mémoire ; aucun chiffre sans source ; aucune donnée client dans `knowledge-base/`.
