"""Classeur Excel de la base Sport & médias (formules vivantes, sources cliquables).

Usage : python knowledge-base/tools/sport_medias_xlsx.py knowledge-base/data/sport_medias.json <sortie.xlsx>
Puis recalculer les formules (LibreOffice) avant de lire les valeurs.
"""
import json, sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.comments import Comment
from openpyxl.worksheet.table import Table, TableStyleInfo

base = json.load(open(sys.argv[1], encoding="utf-8"))
out = sys.argv[2]
src = {s["id"]: s for s in base["sources"]}

NAVY, INK, MUTED = "1F2A44", "1A1A1A", "5B6472"
F = "Arial"
H = Font(name=F, bold=True, color="FFFFFF", size=10)
HF = PatternFill("solid", fgColor=NAVY)
BODY = Font(name=F, size=10, color=INK)
BLUE = Font(name=F, size=10, color="0000FF")
GREEN = Font(name=F, size=10, color="008000")
LINK = Font(name=F, size=10, color="1F4E9E", underline="single")
TITLE = Font(name=F, bold=True, size=14, color=NAVY)
SUB = Font(name=F, size=10, color=MUTED, italic=True)
WRAP = Alignment(wrap_text=True, vertical="top")
thin = Side(style="thin", color="D5D9E0")
BOX = Border(bottom=thin)

wb = Workbook()

def sheet(name, title, note):
    ws = wb.create_sheet(name)
    ws["A1"] = title; ws["A1"].font = TITLE
    ws["A2"] = note; ws["A2"].font = SUB
    ws.sheet_view.showGridLines = False
    return ws

def header(ws, row, cols):
    for j, (label, width) in enumerate(cols, 1):
        c = ws.cell(row=row, column=j, value=label)
        c.font, c.fill, c.alignment = H, HF, Alignment(wrap_text=True, vertical="center")
        ws.column_dimensions[c.column_letter].width = width
    ws.row_dimensions[row].height = 30
    ws.freeze_panes = ws.cell(row=row + 1, column=2)

def put(ws, r, c, v, font=BODY, fmt=None):
    cell = ws.cell(row=r, column=c, value=v)
    cell.font, cell.alignment, cell.border = font, WRAP, BOX
    if fmt: cell.number_format = fmt
    return cell

def srcs(ws, r, c, ids):
    first = src[ids[0]]
    cell = put(ws, r, c, "; ".join(src[i]["titre"].split(" — ")[0] for i in ids), LINK)
    cell.hyperlink = first["url"]
    if len(ids) > 1:
        cell.comment = Comment("\n".join(f"{src[i]['titre']}\n{src[i]['url']}" for i in ids), "Base")
    return cell

RATE = "INDEX(Change!$B$5:$B$9,MATCH({d},Change!$A$5:$A$9,0))"
M0 = '#,##0;-#,##0;"-"'
M1 = '#,##0.0;-#,##0.0;"-"'
PCT = '0.0%;-0.0%;"-"'
X = '0.0"x"'

# ---------------------------------------------------------------- Lisez-moi
ws = wb.active; ws.title = "Lisez-moi"; ws.sheet_view.showGridLines = False
ws.column_dimensions["A"].width = 26; ws.column_dimensions["B"].width = 90
ws["A1"] = "Base Sport & médias"; ws["A1"].font = TITLE
ws["A2"] = f"ABDEL HAKIM HADJALLAH, déclarant · version {base['version']}"; ws["A2"].font = SUB
rows = [
    ("Objet", "Investissement dans le sport et chaînes TV / droits de diffusion : qui capte la rente, à quel prix, avec quels risques."),
    ("Contenu", f"{len(base['droits'])} contrats de droits · {len(base['valorisations'])} valorisations · {len(base['operations'])} opérations de capital · {len(base['marche'])} indicateurs de marché · {len(base['algerie'])} faits sur l'Algérie · {len(base['chaine_valeur'])} maillons classés R2 · {len(base['controles_r3'])} contrôles R3 · {len(base['sources'])} sources."),
    ("Unités", "Droits et opérations en millions (M) ; valorisations en milliards (Md) ; Algérie en millions de dinars (1 milliard de centimes = 10 M DA). Chaque montant reste dans sa devise d'origine, puis il est converti en euros (R1)."),
    ("Couleurs", "Bleu : donnée saisie (modifiable). Noir : formule. Vert : lien vers la feuille Change. Changer un taux dans Change recalcule toute la base."),
    ("Sources", "Chaque ligne cite ses sources ; le lien ouvre la première, le commentaire de la cellule liste les autres. Feuille Sources : liste complète avec date et qualité."),
    ("Règles", "R1 : tout en euros. R2 : chaque maillon classé rente directe, rente indirecte ou compétence (feuille Chaine_valeur_R2). R3 : chaque chiffre important contrôlé par son taux implicite (feuille Controles_R3)."),
    ("Prudence", "Presse et analystes : une valorisation Forbes ou Sportico est une estimation, pas un prix. Les points non confirmés sont dans A_verifier. Ce classeur est une base d'étude, pas un conseil en investissement."),
    ("Version machine", "knowledge-base/data/sport_medias.json et les CSV de knowledge-base/data/sport_medias/ (dépôt CustomsAgentPro), générés par tools/sport_medias.py."),
]
for i, (a, b) in enumerate(rows, 4):
    ws.cell(row=i, column=1, value=a).font = Font(name=F, bold=True, size=10, color=NAVY)
    c = ws.cell(row=i, column=2, value=b); c.font, c.alignment = BODY, WRAP

# ---------------------------------------------------------------- Change
ws = sheet("Change", "Parités utilisées (unités pour 1 euro)", "Saisies en bleu : modifiez-les, toute la base suit.")
header(ws, 4, [("Devise", 12), ("Unités pour 1 €", 16), ("Date", 13), ("Source", 60)])
for i, (d, v) in enumerate(base["change"]["unites_pour_1_EUR"].items(), 5):
    put(ws, i, 1, d); put(ws, i, 2, v, BLUE, "0.0000"); put(ws, i, 3, base["change"]["date"])
    if d == "DZD":
        put(ws, i, 4, "Tableau PIB du 07/12/2026 (à confirmer par la Banque d'Algérie)")
    elif d == "EUR":
        put(ws, i, 4, "Monnaie de référence")
    else:
        srcs(ws, i, 4, ["bdf_change"])
ws.freeze_panes = None

# ---------------------------------------------------------------- Droits TV
ws = sheet("Droits_TV", "Droits de diffusion", "Valeur annuelle = saisie, sinon total ÷ saisons. Variation = valeur annuelle ÷ cycle précédent − 1.")
cols = [("Compétition", 24), ("Marché", 18), ("Acheteurs", 30), ("Début", 10), ("Fin", 12), ("Saisons", 8),
        ("Total (M)", 11), ("Annuel saisi (M)", 11), ("Devise", 8), ("Annuel (M)", 11), ("Annuel (M€)", 11),
        ("Cycle précédent (M/an)", 12), ("Variation", 10), ("Statut", 16), ("Note", 44), ("Sources", 34)]
header(ws, 4, cols)
for i, d in enumerate(base["droits"], 5):
    put(ws, i, 1, d["competition"]); put(ws, i, 2, d["marche"]); put(ws, i, 3, d["acheteurs"])
    put(ws, i, 4, d["debut"]); put(ws, i, 5, d["fin"]); put(ws, i, 6, d["saisons"], BLUE)
    put(ws, i, 7, d["total_M"], BLUE, M0); put(ws, i, 8, d["annuel_M"], BLUE, M1); put(ws, i, 9, d["devise"], BLUE)
    put(ws, i, 10, f'=IF(H{i}<>"",H{i},IF(AND(G{i}<>"",F{i}<>""),G{i}/F{i},""))', fmt=M1)
    put(ws, i, 11, f'=IF(J{i}="","",J{i}/{RATE.format(d=f"I{i}")})', GREEN, M1)
    put(ws, i, 12, d["precedent_annuel_M"], BLUE, M1)
    put(ws, i, 13, f'=IF(OR(J{i}="",L{i}=""),"",J{i}/L{i}-1)', fmt=PCT)
    put(ws, i, 14, d["statut"]); put(ws, i, 15, d["note"]); srcs(ws, i, 16, d["sources"])
last_droits = 4 + len(base["droits"])

# ---------------------------------------------------------------- Valorisations
ws = sheet("Valorisations", "Valorisations de clubs et de ligues", "Multiple = valeur ÷ CA. Rendement d'exploitation = résultat ÷ valeur (R3). Lignes « implicite » : valeur calculée dans Operations.")
cols = [("Entité", 24), ("Ligue", 14), ("Pays", 12), ("Valeur (Md)", 11), ("Devise", 8), ("Valeur (Md€)", 11), ("Type", 12),
        ("Évaluateur", 16), ("Date", 10), ("CA (Md)", 9), ("Résultat d'exploitation (Md)", 12), ("Multiple du CA", 10),
        ("Rendement d'exploitation", 11), ("Variation annoncée", 10), ("Propriétaire", 22), ("Note", 40), ("Sources", 34)]
header(ws, 4, cols)
op_row = {o["id"]: 5 + k for k, o in enumerate(base["operations"])}
for i, v in enumerate(base["valorisations"], 5):
    put(ws, i, 1, v["entite"]); put(ws, i, 2, v["ligue"]); put(ws, i, 3, v["pays"])
    if v["id"] == "laliga_cvc_implicite":
        put(ws, i, 4, f"=Operations!H{op_row['cvc_laliga']}/1000", GREEN, "0.00")
    elif v["id"] == "lfpmedia_cvc_implicite":
        put(ws, i, 4, f"=Operations!H{op_row['cvc_lfp']}/1000", GREEN, "0.00")
    else:
        put(ws, i, 4, v["valeur_Md"], BLUE, "0.00")
    put(ws, i, 5, v["devise"], BLUE)
    put(ws, i, 6, f'=IF(D{i}="","",D{i}/{RATE.format(d=f"E{i}")})', GREEN, "0.00")
    put(ws, i, 7, v["type"]); put(ws, i, 8, v["evaluateur"]); put(ws, i, 9, v["date"])
    put(ws, i, 10, v["revenu_Md"], BLUE, "0.000"); put(ws, i, 11, v["resultat_op_Md"], BLUE, "0.000")
    put(ws, i, 12, f'=IF(OR(D{i}="",J{i}=""),"",D{i}/J{i})', fmt=X)
    put(ws, i, 13, f'=IF(OR(D{i}="",K{i}=""),"",K{i}/D{i})', fmt=PCT)
    put(ws, i, 14, v["variation_pct"] / 100 if v["variation_pct"] is not None else None, BLUE, PCT)
    put(ws, i, 15, v["proprietaire"]); put(ws, i, 16, v["note"]); srcs(ws, i, 17, v["sources"])

# ---------------------------------------------------------------- Operations
ws = sheet("Operations", "Opérations de capital et grands contrats", "Valorisation implicite = montant ÷ part acquise (R3).")
cols = [("Date", 10), ("Acheteur", 22), ("Cible", 32), ("Montant (M)", 11), ("Devise", 8), ("Montant (M€)", 11),
        ("Part acquise", 10), ("Valorisation implicite (M)", 13), ("Valorisation implicite (M€)", 13), ("Objet", 34), ("Note", 36), ("Sources", 34)]
header(ws, 4, cols)
for i, o in enumerate(base["operations"], 5):
    put(ws, i, 1, o["date"]); put(ws, i, 2, o["acheteur"]); put(ws, i, 3, o["cible"])
    put(ws, i, 4, o["montant_M"], BLUE, M0); put(ws, i, 5, o["devise"], BLUE)
    put(ws, i, 6, f'=IF(D{i}="","",D{i}/{RATE.format(d=f"E{i}")})', GREEN, M0)
    put(ws, i, 7, o["part_pct"] / 100 if o["part_pct"] is not None else None, BLUE, PCT)
    put(ws, i, 8, f'=IF(OR(D{i}="",G{i}=""),"",D{i}/G{i})', fmt=M0)
    put(ws, i, 9, f'=IF(H{i}="","",H{i}/{RATE.format(d=f"E{i}")})', GREEN, M0)
    put(ws, i, 10, o["objet"]); put(ws, i, 11, o["note"]); srcs(ws, i, 12, o["sources"])

# ---------------------------------------------------------------- Marche
ws = sheet("Marche", "Marché et tendances", "Indicateurs datés ; deux mesures d'un même agrégat (SportBusiness, S&P) sont gardées côte à côte.")
header(ws, 4, [("Indicateur", 40), ("Valeur", 11), ("Unité", 18), ("Période", 14), ("Note", 50), ("Sources", 36)])
for i, m in enumerate(base["marche"], 5):
    put(ws, i, 1, m["indicateur"]); put(ws, i, 2, m["valeur"], BLUE, "#,##0.00"); put(ws, i, 3, m["unite"])
    put(ws, i, 4, m["periode"]); put(ws, i, 5, m["note"]); srcs(ws, i, 6, m["sources"])

# ---------------------------------------------------------------- Algerie
ws = sheet("Algerie", "Algérie : clubs, diffusion, cadre légal", "1 milliard de centimes = 10 M DA. Conversion en euros par la feuille Change.")
header(ws, 4, [("Thème", 14), ("Fait", 60), ("Montant (M DA)", 12), ("Montant (M€)", 11), ("Date", 12), ("Statut", 22), ("Sources", 34)])
for i, a in enumerate(base["algerie"], 5):
    put(ws, i, 1, a["theme"]); put(ws, i, 2, a["fait"]); put(ws, i, 3, a["valeur_DZD_M"], BLUE, M0)
    put(ws, i, 4, f'=IF(C{i}="","",C{i}/{RATE.format(d=chr(34)+"DZD"+chr(34))})', GREEN, M1)
    put(ws, i, 5, a["date"]); put(ws, i, 6, a["statut"]); srcs(ws, i, 7, a["sources"])

# ---------------------------------------------------------------- Chaine de valeur R2
ws = sheet("Chaine_valeur_R2", "Chaîne de valeur et classement R2", "Directe = ressource naturelle ; indirecte = rareté créée par une règle, une licence ou un monopole ; compétence = ce qu'on sait faire.")
header(ws, 4, [("Maillon", 26), ("Exemples", 24), ("Ce qu'il capte", 28), ("Classement R2", 28), ("Barrière", 34), ("Preuve chiffrée", 36), ("Accès pour nous", 32), ("Sources", 30)])
for i, c in enumerate(base["chaine_valeur"], 5):
    for j, k in enumerate(("maillon", "exemples", "qui_capte", "famille_R2", "barriere", "preuve", "acces"), 1):
        put(ws, i, j, c[k], Font(name=F, size=10, bold=(j == 4), color=NAVY if j == 4 else INK))
    srcs(ws, i, 8, c["sources"])

# ---------------------------------------------------------------- Controles R3 (formules vivantes)
ws = sheet("Controles_R3", "Contrôle des chiffres (R3)", "Chaque contrôle est recalculé ici par formule à partir des autres feuilles ; verdict selon le registre controle_chiffres.json.")
cols = [("Chiffre annoncé", 34), ("Calcul", 30), ("Résultat 1", 12), ("Résultat 2", 12), ("Lecture", 40), ("Verdict", 12), ("Note", 46), ("Sources", 30)]
header(ws, 4, cols)
dr = {d["id"]: 5 + k for k, d in enumerate(base["droits"])}
vr = {v["id"]: 5 + k for k, v in enumerate(base["valorisations"])}
orr = op_row
ar = {a["id"]: 5 + k for k, a in enumerate(base["algerie"])}
f_ctrl = {
    "r3_laliga_cvc": (f"=Operations!H{orr['cvc_laliga']}", M0, "=C{r}/24250-1", PCT, "Valorisation implicite (M€) ; écart avec les 24 250 M€ annoncés"),
    "r3_lfp_cvc": (f"=Operations!H{orr['cvc_lfp']}", M0,
                   f"=0.13*(Droits_TV!J{dr['ligue1plus_2025']}*142/158+Droits_TV!J{dr['ligue1_bein_2024']}+Droits_TV!J{dr['ligue1_intl_2025']})/Operations!D{orr['cvc_lfp']}", PCT,
                   "Valorisation implicite (M€) ; rendement de la part CVC sur les flux 2025-26 (estimation)"),
    "r3_cowboys": (f"=AVERAGE(Valorisations!D{vr['cowboys_forbes']},Valorisations!D{vr['cowboys_cnbc']},Valorisations!D{vr['cowboys_sportico']},Valorisations!D{vr['cowboys_kagan']})", "0.0",
                   f"=Valorisations!M{vr['cowboys_forbes']}", PCT, "Moyenne des quatre évaluateurs (Md$) ; rendement d'exploitation (Forbes)"),
    "r3_realmadrid": (f"=Valorisations!L{vr['realmadrid_forbes']}", X, f"=Valorisations!L{vr['realmadrid_sportico']}", X, "Multiple du CA : Forbes ; Sportico"),
    "r3_lakers": (f"=Valorisations!D{vr['lakers_2026']}/Valorisations!D{vr['lakers_2025']}-1", PCT,
                  f"=(Valorisations!D{vr['lakers_2026']}/Valorisations!D{vr['lakers_2025']})^(12/14)-1", PCT, "Hausse sur 14 mois ; taux annuel composé"),
    "r3_ligue1plus": (f"=Droits_TV!J{dr['ligue1plus_2025']}/1.026", "0", "=1-142/158", PCT, "Recette par abonné et par an (€) ; commission de distribution"),
    "r3_ligue1_droits": (f"=Droits_TV!J{dr['ligue1_bein_2027']}/(Droits_TV!J{dr['ligue1_dazn_2024']}+Droits_TV!J{dr['ligue1_bein_2024']})-1", PCT,
                         f"=Droits_TV!J{dr['ligue1_bein_2027']}/Droits_TV!J{dr['ligue1_mediapro_2020']}-1", PCT, "beIN 2027 contre 2024-25 ; contre Mediapro"),
    "r3_epl": (f"=Droits_TV!M{dr['epl_dom_2025']}", PCT, None, None, "Hausse nominale par saison"),
    "r3_f1": (f"=Droits_TV!M{dr['f1_us_2026']}", PCT, f"=Droits_TV!J{dr['f1_us_2026']}/80-1", PCT, "Hausse avec ESPN à 85 M$ ; avec ESPN à 80 M$"),
    "r3_algerie_club": (f"=Algerie!D{ar['dz_budget_bas']}", M1, f"=Algerie!D{ar['dz_budget_haut']}", M1, "Charges d'un grand club en M€ : borne basse ; borne haute"),
}
for i, c in enumerate(base["controles_r3"], 5):
    a, fa, b, fb, lecture = f_ctrl[c["id"]]
    put(ws, i, 1, c["annonce"]); put(ws, i, 2, c["calcul"]); put(ws, i, 3, a, fmt=fa)
    put(ws, i, 4, b.format(r=i) if b else None, fmt=fb); put(ws, i, 5, lecture)
    put(ws, i, 6, c["verdict"], Font(name=F, size=10, bold=True, color={"trompeur": "B00020", "incomplet": "A15C00"}.get(c["verdict"], "1B6E3A")))
    put(ws, i, 7, c["note"]); srcs(ws, i, 8, c["sources"])

# ---------------------------------------------------------------- Sources
ws = sheet("Sources", "Sources", "Lien cliquable dans la colonne Titre.")
header(ws, 4, [("Id", 20), ("Titre", 70), ("Date", 14), ("Qualité", 20)])
for i, s in enumerate(base["sources"], 5):
    put(ws, i, 1, s["id"]); c = put(ws, i, 2, s["titre"], LINK); c.hyperlink = s["url"]
    put(ws, i, 3, s["date"]); put(ws, i, 4, s["qualite"])

# ---------------------------------------------------------------- A verifier
ws = sheet("A_verifier", "Points à vérifier", "Rien ici n'est utilisé comme acquis.")
header(ws, 4, [("N°", 6), ("Point", 100)])
for i, p in enumerate(base["a_verifier"], 5):
    put(ws, i, 1, i - 4); put(ws, i, 2, p)

# ---------------------------------------------------------------- ملخص (arabe)
ws = wb.create_sheet("ملخص"); ws.sheet_view.rightToLeft = True; ws.sheet_view.showGridLines = False
ws.column_dimensions["A"].width = 95
lines = [
    ("ملخص القاعدة: الرياضة والقنوات وحقوق البث", TITLE),
    ("وين كاين الريع؟ عند صاحب الحقوق النادرة (البطولة المغلقة، الاتحاد، الرابطة)، ماشي عند القناة اللي تشري.", BODY),
    ("القيمة = الثمن ÷ النسبة: ‏CVC‏ دفعت ‏1 500‏ مليون أورو مقابل ‏13 %‏ من شركة الرابطة الفرنسية، يعني ‏11 538‏ مليون أورو. لكن بالمداخيل الحالية، النسبة هذي تجيب تقريبا ‏3 %‏ في العام فقط: الثمن ما يضمنش التدفقات.", BODY),
    ("الريع يقدر يذوب: حقوق الدوري الفرنسي كانت ‏1 200‏ مليون أورو في العام (‏Mediapro‏، ‏2020‏) وراح تولي ‏300‏ مليون مع ‏beIN‏ من ‏2027‏ (‏-75 %‏).", BODY),
    ("الندرة تخلص: ‏Lakers‏ من ‏10‏ إلى ‏12,5‏ مليار دولار في ‏14‏ شهر، تقريبا ‏21 %‏ في العام.", BODY),
    ("في الجزائر: الأندية الكبيرة تملكها شركات عمومية، والميزانية ‏1,1‏ إلى ‏1,6‏ مليار دينار في الموسم، والتلفزة العمومية وحدها تبث. هذا ريع غير مباشر ممول من ريع المحروقات.", BODY),
    ("المدخل تاعنا: نتعلمو التقييم واقتصاد الحقوق (‏R7‏)، وننتجو جمهور (قناة رقمية متخصصة، من أوروبا أولا)، والاستثمار في الأندية يجي في مرحلة المستثمر.", BODY),
    ("الأرقام كامل بالمصدر في الأوراق الأخرى (بالفرنسية). هذي قاعدة دراسة، ماشي نصيحة استثمار.", SUB),
]
for i, (t, f) in enumerate(lines, 1):
    c = ws.cell(row=2 * i - 1, column=1, value=t); c.font = f
    c.alignment = Alignment(wrap_text=True, vertical="top", horizontal="right")

wb.save(out)
print("ok", out)
