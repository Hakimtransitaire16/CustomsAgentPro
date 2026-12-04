---
name: lecon
description: Enseigner une notion, un cours, une vidéo ou une page au déclarant selon la Méthode HAKIM (Histoire, Apprendre, Konkret, Intelligence, Maîtrise), FR puis AR, avec exercice corrigé, mise en pratique dans le moteur et enregistrement dans knowledge-base/cours/. À utiliser dès qu'il demande d'expliquer, d'enseigner, de « faire comprendre » ou de transformer un contenu en leçon.
---

# Leçon — Méthode HAKIM

Référence complète : `knowledge-base/cours/METHODE_HAKIM.md`. Exemple abouti : `knowledge-base/cours/LECON_01_RENTE_NORVEGE_ALGERIE.md`.

## 1. Préparer
- Reformuler la question avec précision, puis écrire la question plus profonde qu'elle cache.
- Vérifier chaque chiffre à la source (date, émetteur) ; calculer le taux implicite de chaque chiffre important (`python -m visite gestion coherence`). Signaler ce qui n'est pas vérifié.
- Consulter `python -m visite demande "<sujet>"` : relier la leçon aux 14 modules, au radar des rentes (`data/radar_rentes.json`) et aux règles R1 à R7.

## 2. Rédiger (doc organisé, jamais un mur de texte)
- Carte d'identité : modules, prérequis, durée, niveau.
- Une section par notion, cinq temps dans l'ordre : **H** Histoire · **A** Apprendre (définition + formule) · **K** Konkret (exemple de sa vie + calcul) · **I** Intelligence (piège, limite, lien douane) · **M** Maîtrise (exercice, corrigé caché, usage métier, outil).
- Français d'abord, arabe juste en dessous (H, A, I au minimum).
- Synthèse (tableau, schéma si causes ou flux), règles permanentes tirées, trois actions concrètes, fiche-mémoire de trois lignes, examen corrigé.

## 3. Mettre en pratique (obligatoire)
- Chaque calcul de la leçon devient une fonction de `visite/gestion.py` (ou d'un module adapté) avec un test reprenant l'exercice corrigé ; option de ligne de commande.
- Notions ajoutées à `knowledge-base/data/notions_gestion.json` ; faits et rentes à `data/radar_rentes.json` ou `data/veille_secondaire.json` avec source et date.
- Leçon enregistrée sous `knowledge-base/cours/LECON_NN_SUJET.md` et ajoutée au tableau de `METHODE_HAKIM.md` ; règle durable ajoutée à `CLAUDE.md`.
- `python -m unittest visite.tests.test_gestion visite.tests.test_visite` puis reconstruction de l'index (`cd knowledge-base && python tools/build_kb.py`) ; contrôler que `python -m visite demande` retrouve la leçon.

## Interdits
- Aucun article de loi cité de mémoire ; aucun chiffre sans source ; aucune donnée client dans `knowledge-base/`.
