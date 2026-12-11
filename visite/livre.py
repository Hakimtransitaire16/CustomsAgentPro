"""Séance de cours (Markdown, arabe d'abord) → PDF de lecture, de droite à gauche.

  python -m visite livre knowledge-base/cours/LIVRE_P1_SEANCE_1.md [sortie.pdf]

- Les réponses cachées (<details>) sont retirées du fil et regroupées en fin de document,
  sous « الأجوبة » : on lit, on répond de tête, puis on vérifie.
- Les lignes de calcul (encadrées LRI … PDI) restent de gauche à droite (texte_ar.py).
- Le PDF est imprimé par le Chromium préinstallé (Playwright côté Node) : aucune dépendance Python lourde.
"""
from __future__ import annotations

import html as _html
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import markdown

CSS = """
@page { size: A4; margin: 16mm 15mm 18mm; }
:root { --navy: #14284b; --ink: #1b1f24; --muted: #5d6670; --rule: #d5dae1; --soft: #eef2f7; }
* { box-sizing: border-box; }
body { font-family: "Noto Naskh Arabic", "Noto Sans Arabic", "DejaVu Sans", serif; color: var(--ink);
       font-size: 12.4pt; line-height: 1.75; direction: rtl; margin: 0; }
h1 { color: var(--navy); font-size: 21pt; line-height: 1.35; margin: 0 0 6pt; padding-bottom: 8pt; border-bottom: 2.5pt solid var(--navy); }
h2 { color: var(--navy); font-size: 15pt; margin: 18pt 0 6pt; padding-top: 6pt; border-top: 0.6pt solid var(--rule); break-after: avoid; }
p { margin: 5pt 0; }
h1 + p { color: var(--muted); font-size: 9.5pt; line-height: 1.5; direction: ltr; text-align: left; font-family: "Noto Sans", "DejaVu Sans", sans-serif; }
h1 + p + p { color: var(--muted); font-size: 9.5pt; line-height: 1.5; direction: ltr; text-align: left; font-family: "Noto Sans", "DejaVu Sans", sans-serif; }
code { font-family: "DejaVu Sans Mono", monospace; font-size: 9.5pt; direction: ltr; unicode-bidi: isolate; background: var(--soft); padding: 0 3pt; border-radius: 2pt; }
table { width: 100%; border-collapse: collapse; margin: 8pt 0; font-size: 11pt; break-inside: avoid; }
th { background: var(--navy); color: #fff; font-weight: 600; padding: 5pt 6pt; text-align: right; }
td { padding: 4pt 6pt; border-bottom: 0.6pt solid var(--rule); vertical-align: top; }
tr:nth-child(even) td { background: #f7f9fb; }
ul, ol { margin: 4pt 0; padding-right: 18pt; padding-left: 0; }
li { margin: 2pt 0; }
p.calc { text-align: center; font-size: 13pt; background: var(--soft); border-right: 3pt solid var(--navy); padding: 4pt 8pt; margin: 6pt 0; }
.reponses { break-before: page; }
.reponses h2 { border-top: none; }
.rep { border: 0.6pt solid var(--rule); border-radius: 3pt; padding: 6pt 10pt; margin: 8pt 0; break-inside: avoid; }
.rep b.lbl { color: var(--navy); }
footer { color: var(--muted); font-size: 8.5pt; }
"""

_DETAILS = re.compile(r"<details><summary>(.*?)</summary>(.*?)</details>", re.S)


def _titre_section(md: str, pos: int) -> str:
    titres = [m for m in re.finditer(r"^## (.+)$", md, re.M) if m.start() < pos]
    return titres[-1].group(1).strip() if titres else ""


def construire_html(md_text: str) -> str:
    reponses = []

    def retirer(m):
        n = len(reponses) + 1
        reponses.append((_titre_section(md_text, m.start()), m.group(1).strip(), m.group(2).strip()))
        return f"\n*({m.group(1).strip()} ← في آخر الكتيّب، رقم {n})*\n"

    corps = _DETAILS.sub(retirer, md_text)
    rendu = markdown.markdown(corps, extensions=["tables", "sane_lists"])
    # une ligne qui n'est qu'un calcul (LRI … PDI) devient un encadré de calcul
    rendu = re.sub(r"<p>(⁦[^<]*⁩)</p>", r'<p class="calc">\1</p>', rendu)
    bloc = ""
    if reponses:
        items = "".join(
            f'<div class="rep"><b class="lbl">{n}. {_html.escape(sec)} — {_html.escape(lbl)}</b>'
            f'{markdown.markdown(txt, extensions=["tables", "sane_lists"])}</div>'
            for n, (sec, lbl, txt) in enumerate(reponses, 1))
        bloc = f'<section class="reponses"><h2>الأجوبة — اقراها غير بعد ما تجاوب</h2>{items}</section>'
    bloc = re.sub(r"<p>(⁦[^<]*⁩)</p>", r'<p class="calc">\1</p>', bloc)
    titre = re.search(r"^# (.+)$", md_text, re.M)
    return (f'<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">'
            f'<title>{_html.escape(titre.group(1) if titre else "Séance")}</title><style>{CSS}</style></head>'
            f'<body>{rendu}{bloc}</body></html>')


_NODE = r"""
const { chromium } = require('playwright');
(async () => {
  const [src, out] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto('file://' + src);
  await p.evaluate(() => document.fonts.ready);
  await p.pdf({ path: out, format: 'A4', printBackground: true,
    displayHeaderFooter: true, headerTemplate: '<span></span>',
    footerTemplate: '<div style="font-size:8px;color:#5d6670;width:100%;text-align:center;font-family:DejaVu Sans">ABDEL HAKIM HADJALLAH · déclarant en douane · <span class="pageNumber"></span>/<span class="totalPages"></span></div>',
    margin: { top: '16mm', bottom: '18mm', left: '15mm', right: '15mm' } });
  await b.close();
})();
"""


def pdf(md_path: str, out: str | None = None) -> Path:
    src = Path(md_path)
    out_p = Path(out) if out else src.with_suffix(".pdf")
    with tempfile.TemporaryDirectory() as t:
        h = Path(t) / "seance.html"
        h.write_text(construire_html(src.read_text(encoding="utf-8")), encoding="utf-8")
        js = Path(t) / "print.js"
        js.write_text(_NODE, encoding="utf-8")
        subprocess.run(["node", str(js), str(h), str(out_p.resolve())], check=True,
                       env={**__import__("os").environ, "NODE_PATH": subprocess.run(
                           ["npm", "root", "-g"], capture_output=True, text=True).stdout.strip()})
    return out_p


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__)
        return 1
    print(pdf(argv[0], argv[1] if len(argv) > 1 else None))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
