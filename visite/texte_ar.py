"""Écriture des nombres et des calculs dans un texte arabe (droite à gauche).

Problème constaté le 05/12/2026 : dans un paragraphe arabe, « 21 268 » écrit avec une
espace normale s'affiche « 268 21 » (lu 26 821), et « 3% − 9,6% = −6,6% » s'affiche à
l'envers. Cause : l'algorithme bidirectionnel Unicode coupe le nombre à l'espace (classe
WS) et range les morceaux de droite à gauche.

Règles appliquées ici :
- séparateur de milliers = espace fine insécable U+202F (classe CS : le nombre reste
  un seul bloc, de gauche à droite, et ne se coupe pas en fin de ligne) ;
- un calcul, un nombre négatif ou un sigle latin est encadré par LRI U+2066 et PDI U+2069 :
  il se lit de gauche à droite, quelle que soit la phrase arabe autour.
"""
from __future__ import annotations

import re

ESPACE_FINE = " "
LRI, PDI = "⁦", "⁩"

_GROUPES = re.compile(r"(?<=\d) (?=\d{3}(?!\d))")


def nombre(x: float, decimales: int = 0) -> str:
    """Nombre à la française (virgule décimale) avec milliers en espace fine insécable."""
    signe = "−" if x < 0 else ""
    entier, _, frac = f"{abs(x):,.{decimales}f}".partition(".")
    texte = signe + entier.replace(",", ESPACE_FINE) + ("," + frac if frac else "")
    return isoler(texte) if signe else texte


def isoler(texte: str) -> str:
    """Encadre un calcul ou un fragment latin pour qu'il se lise de gauche à droite."""
    return f"{LRI}{texte}{PDI}"


def calcul(texte: str) -> str:
    """Ligne de calcul prête à poser seule sous une phrase arabe."""
    return isoler(corriger_milliers(texte).replace("-", "−"))


def corriger_milliers(texte: str) -> str:
    """Remplace l'espace normale entre groupes de trois chiffres par l'espace fine insécable."""
    return _GROUPES.sub(ESPACE_FINE, texte)
