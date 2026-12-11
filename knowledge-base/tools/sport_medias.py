"""Base « Sport & médias » : droits de diffusion, valorisations, opérations de capital, Algérie.

Source de vérité : les listes ci-dessous (chaque ligne porte ses sources). Le script calcule les
champs dérivés (valeur annuelle, conversion en euros selon R1, multiples, rendements implicites
selon R3) avec visite/gestion.py, puis écrit :
    data/sport_medias.json          (base complète, avec les sources)
    data/sport_medias/<table>.csv   (une table par fichier, pour Excel, Power BI ou pandas)

Usage (depuis la racine du dépôt) :  python knowledge-base/tools/sport_medias.py
Montants : droits en millions (M), valorisations en milliards (Md), dans la devise d'origine,
puis convertis en euros aux parités Banque de France du 07/12/2026 (DZD : base PIB du 07/12/2026).
"""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from visite.gestion import taux_implicite, tcac  # noqa: E402

KB = ROOT / "knowledge-base"
DATA = KB / "data"
VERSION = "2026-12-11"

# Unités de devise pour 1 euro
CHANGE = {
    "date": "2026-12-07",
    "source": "bdf_change",
    "unites_pour_1_EUR": {"EUR": 1.0, "USD": 1.0865, "GBP": 0.8367, "CHF": 0.9259, "DZD": 151.3},
    "note": "USD, GBP, CHF : Banque de France, parités du 07/12/2026. DZD : 151,3 DZD pour 1 EUR, "
            "chiffre de notre tableau PIB du 07/12/2026 (à confirmer par la Banque d'Algérie).",
}

SOURCES = {
    "sb_epl": ("SportBusiness — Premier League, droits domestiques 2025-29", "https://media.sportbusiness.com/2023/12/sky-drives-premier-leagues-marginal-gains-as-competition-fades-away", "2023-12", "presse spécialisée"),
    "bein_epl": ("beIN Sports — accord Premier League de 6,7 Md£", "https://www.beinsports.com/en-asia/football/articles/premier-league-rights-deal-worth-record-67billion-agreed-from-2025-26-2023-12-04", "2023-12-04", "presse"),
    "espn_epl_real": ("ESPN — le « record » de la Premier League recule en termes réels", "https://global.espn.com/football/story/_/id/39229682/why-premier-league-new-tv-deal-warning-not-record", "2024-01", "presse"),
    "score_bl": ("theScore — Bundesliga 1,121 Md€ par saison", "https://www.thescore.com/deu_fed/news/3150714", "2024", "presse"),
    "laliga": ("LaLiga — 6,135 Md€ de droits domestiques 2027-28 à 2031-32", "https://www.laliga.com/en-NG/news/laliga-secures-over-euro6135-billion-in-domestic-audiovisual-revenue-for-2027-28-2031-32-up-9percent-over-previous-cycle", "2025-11", "officiel"),
    "ibc_laliga": ("IBC — LaLiga : 5,25 Md€ avec Telefónica et DAZN", "https://ibc.org/monetisation/news/spains-laliga-agrees-5-25bn-football-rights-with-telefonica-and-dazn/22865", "2025-11", "presse spécialisée"),
    "sportcal_seriea": ("Sportcal — Serie A 2024-29, 900 M€ par saison", "https://www.sportcal.com/?p=88857", "2023-10", "presse spécialisée"),
    "score_seriea": ("theScore — DAZN 700 M€ + Sky 200 M€ ; partage au-delà de 750 M€", "https://thescore.com/seri/news/2743914", "2023-10", "presse"),
    "ozap_dazn": ("Ozap — fin du litige LFP / DAZN (≈ 375 M€ par an)", "https://www.ozap.com/actu/droits-de-diffusion-de-la-ligue-1-la-ligue-de-football-professionnel-et-dazn-mettent-fin-a-leur-differend-judiciaire/649769", "2025-05-02", "presse"),
    "goal_dazn": ("Goal — DAZN sort, indemnité d'environ 85 M€", "https://www.goal.com/fr/listes/droits-tv-ligue-1-les-nouvelles-precisions-cruciales-sur-canal/blt27743e2ec255df0b", "2025", "presse"),
    "medialeader_bein": ("The Media Leader — beIN : 78,5 M€ par an + 20 M€ de sponsoring", "https://fr.themedialeader.com/?p=208207", "2026", "presse"),
    "maxifoot_l1plus": ("Maxifoot — Ligue 1+ : 1,026 M d'abonnés, 158 M€ de recettes", "https://m.maxifoot.fr/football/article-62580.htm", "2025-10-01", "presse"),
    "maxifoot_champion": ("Maxifoot — le champion de L1 touche 4,67 M€ de droits nationaux", "https://m.maxifoot.fr/football/article-62177.htm", "2025-08-20", "presse"),
    "ozap_prix": ("Ozap — abonnement Ligue 1+ à 14,99 € par mois", "https://www.ozap.com/actu/droits-tv-bein-sports-sommee-de-payer-14-millions-deuros-a-la-ligue-de-football-professionnel-lfp/653439", "2026", "presse"),
    "sportcal_l1plus_distrib": ("Sportcal — Ligue 1+ distribuée par Bouygues, Free, Orange, SFR et DAZN", "https://www.sportcal.com/?p=143812", "2025", "presse spécialisée"),
    "sudradio_bein2027": ("Sud Radio / AFP — beIN : droits L1 2027-2032 à ≈ 300 M€ par saison", "https://www.sudradio.fr/sport-rugby/sport/ligue-1-les-droits-tv-2027-2032-attribues-a-bein-sports-pour-300-millions-deuros-par-saison-en-moyenne", "2026-12-08", "presse"),
    "maxifoot_bein2027": ("Maxifoot — beIN acquiert l'intégralité des droits L1 2027-2032 (officiel)", "https://www.maxifoot.fr/football/article-66801.htm", "2026-12-08", "presse"),
    "peinsights_cvc_l1": ("PE Insights — CVC 13 % pour 1,5 Md€ ; Mediapro devait payer 1,2 Md€ par an", "https://pe-insights.com/?p=278391", "2022-04", "presse spécialisée"),
    "cvc_lfp": ("CVC — création de la filiale commerciale de la LFP (1,5 Md€)", "https://www.cvc.com/media/news/2022/2022-04-04-creation-of-the-commercial-subsidiary-of-the-ligue-de-football-professionnel/", "2022-04-04", "officiel"),
    "paperjam_cvc": ("Paperjam — 13 % cédés sans limitation de durée", "https://paperjam.lu/article/financement-foot-francais-audi", "2024-07", "presse"),
    "cbnews_intl": ("CB News — droits L1 à l'étranger ≈ 130 M€ par saison", "https://www.cbnews.fr/node/94793", "2025-08", "presse"),
    "goal_part_budget": ("Goal — droits TV = 17 à 25 % du budget des clubs de L1", "https://www.goal.com/fr/listes/ligue-1-comment-le-retrait-de-canal-met-en-peril-le-plan-a-500-millions-d-euros/bltb17cfb61065e4a57", "2025", "presse"),
    "sportcal_uefa": ("Sportcal — cycle UEFA actuel ≈ 2,9 Md£ par an", "https://www.sportcal.com/news/uefa-begins-next-ucl-media-rights-tender-cycle-with-key-european-markets/", "2025-10-14", "presse spécialisée"),
    "gleaner_uefa": ("AP — objectif UEFA / UC3 : plus de 5 Md€ par saison dès 2027-28", "https://jamaica-gleaner.com/article/sports/20251014/champions-league-streaming-deal-feature-opening-game-title-holders", "2025-10-13", "presse"),
    "bloomberg_uefa": ("Bloomberg — UEFA : plus de 20 % sur ses cinq grands marchés", "https://www.bloomberg.com/news/articles/2025-11-20/paramount-wins-surprise-bid-for-uefa-champions-league-rights", "2025-11-20", "presse"),
    "sportcal_uefa10": ("Sportcal — dix marchés UEFA, hausse moyenne d'environ 150 %", "https://www.sportcal.com/news/uefa-awards-media-rights-to-club-competitions-in-10-markets/", "2026", "presse spécialisée"),
    "sportcal_relevent": ("Sportcal — Relevent ; Paramount US 1,5 Md$ (2024-25 à 2029-30)", "https://www.sportcal.com/?p=140391", "2025", "presse spécialisée"),
    "spg_nfl": ("S&P Global — droits NFL ≈ 110 Md$ jusqu'en 2033", "https://www.spglobal.com/market-intelligence/en/news-insights/research/2026/09/nfl-shared-revenue-tops-14b-as-media-opt-out-rumors-global-ambitions-persist", "2026-09-11", "analyste"),
    "spg_teams": ("S&P Global — NBA 6,9 Md$ par an contre 2,6 ; PE plafonné à 30 % (MLB)", "https://www.spglobal.com/market-intelligence/en/news-insights/articles/2025/9/sports-team-deals-break-records-amid-soaring-valuations-private-equity-interest-92524899", "2025-09", "analyste"),
    "fos_nba77": ("Front Office Sports — contrat médias NBA de 77 Md$", "https://frontofficesports.com/?p=216958", "2026-12-02", "presse spécialisée"),
    "sportcal_f1": ("Sportcal — F1 États-Unis : Apple 700 M$ / 5 ans ; ESPN 255 M$ / 3 ans", "https://www.sportcal.com/?p=147078", "2025", "presse spécialisée"),
    "cityam_f1": ("City AM — Apple / F1 : +75 % par rapport à ESPN", "https://www.cityam.com/?p=2387869", "2026", "presse"),
    "fos_mls": ("Front Office Sports — Apple / MLS : 2,5 Md$ sur 10 ans", "https://frontofficesports.com/?p=206188", "2025-10", "presse spécialisée"),
    "spg_rights2026": ("S&P Global — droits sportifs mondiaux 67,34 Md$ en 2026 ; UFC 7,7 Md$", "https://www.spglobal.com/market-intelligence/en/news-insights/research/2026/04/global-sports-rights-climb-to-ove-67-billion-in-2026", "2026-04-09", "analyste"),
    "insider_rights": ("Insider Sport — États-Unis : 32,8 Md$ en 2026", "https://insidersport.com/2026/04/10/sports-rights-surge-masks-media-power/", "2026-04-10", "presse spécialisée"),
    "reuters_sb2026": ("Reuters / SportBusiness — 65,82 Md$ en 2026", "https://www.thestar.com.my/sport/others/2026/10/15/global-sports-media-rights-value-reaches-record-658-billion-in-2026", "2026-10-14", "presse"),
    "ampere": ("Streaming Media — Ampere : 78 Md$ en 2030", "https://www.streamingmedia.com/Articles/Editorial/Featured-Articles/The-State-of-Live-Sports-2026-173832.aspx", "2026", "presse spécialisée"),
    "kkr_arctos": ("KKR / Arctos — 5 enchérisseurs actifs en 2015, 11 en 2026", "https://www.kkr.com/insights/arctos-sports-media-update-2026", "2026", "analyste"),
    "yt_impact": ("YouTube — plus de 100 Md$ versés aux créateurs, artistes et médias (2022-2025)", "https://www.youtube.com/howyoutubeworks/youtubes-impact/", "2026", "officiel"),
    "yt_report": ("YouTube — 55 % des revenus publicité et abonnement reversés (YPP)", "https://www.youtube.com/howyoutubeworks/progress-impact/impact/report/", "2026", "officiel"),
    "yt_uk": ("YouTube — 70 Md$ versés de janvier 2021 à décembre 2023", "https://services.google.com/fh/files/misc/executive-summary-uk.pdf", "2024", "officiel"),
    "forbes_nfl": ("Forbes — NFL 2026 : Cowboys 17 Md$", "https://www.forbes.com.au/?p=205992", "2026-09", "analyste"),
    "insider_nfl": ("Insider Sport — Forbes NFL 2026 (CA 1,28 Md$, résultat d'exploitation 677 M$)", "https://insidersport.com/2026/09/10/top-ten-nfl-most-valuable-teams-reveal/", "2026-09-10", "presse"),
    "br_nfl": ("Bleacher Report — Forbes NFL 2026, quatre premiers", "https://bleacherreport.com/articles/25497830-cowboys-valued-record-17b-forbes-reveals-most-valuable-nfl-teams-2026-list", "2026-09-09", "presse"),
    "cbs_sportico": ("CBS Sports — Sportico NFL 2026", "https://www.cbssports.com/nfl/news/nfl-team-valuations-for-2026-cowboys/", "2026", "presse"),
    "spg_kagan": ("S&P Kagan — Cowboys 15,4 Md$", "https://www.spglobal.com/market-intelligence/en/news-insights/research/2026/09/dallas-cowboys-top-inaugural-kagan-nfl-valuations-at-dollar154b", "2026-09-15", "analyste"),
    "cnbc_nfl": ("NBC — classement CNBC NFL 2026 : Cowboys 16 Md$", "https://www.nbcsportsbayarea.com/nfl/cnbc-nfl-franchise-valuations-2026/1960384/", "2026", "presse"),
    "forbes_soccer": ("Forbes — clubs de football les plus valorisés 2026", "https://www.forbes.com.au/news/sport/ranking-worlds-most-valuable-soccer-teams-2026/", "2026-05", "analyste"),
    "forbes_soccer_co": ("Forbes Colombia — Real Madrid 9,5 Md$, CA 1,265 Md$", "https://forbes.co/2026/05/29/deportes-2/los-equipos-de-futbol-mas-valiosos-del-mundo-en-2026/", "2026-05-29", "analyste"),
    "bein_forbes": ("beIN — les cinq premiers du classement Forbes 2026", "https://www.beinsports.com/en-us/soccer/la-liga/articles/forbes-names-real-madrid-the-most-valuable-soccer-team-in-history-2026-05-29", "2026-05-29", "presse"),
    "forbes_soccer_total": ("Forbes — les 30 clubs valent 87 Md$", "https://www.forbes.com.au/?p=191432", "2026-05", "analyste"),
    "br_sportico_soccer": ("Bleacher Report — Sportico football 2026", "https://bleacherreport.com/articles/25421067-real-madrid-barcelona-headline-sporticos-list-2026-most-valuable-soccer-teams-top-10-revealed", "2026-04-22", "presse"),
    "espn_lakers": ("ESPN — Lakers vendus 12,5 Md$", "https://abc7.com/post/sources-josh-kushner-bob-iger-buy-lakers-12b/19668024/", "2026-08-12", "presse"),
    "espn_lakers2025": ("ESPN — Lakers valorisés 10 Md$ (2025)", "https://abc7.com/post/buss-family-agrees-sell-lakers-mark-walter-sources-say/16783698/", "2025-06-19", "presse"),
    "br_seahawks": ("Bleacher Report — Seahawks rachetés 9,6 Md$", "https://bleacherreport.com/articles/25470438-lakers-reportedly-sold-record-breaking-125b-valuation-josh-kushner-bob-iger", "2026-08-12", "presse"),
    "fos_celtics": ("Front Office Sports — Celtics 6,1 Md$", "https://frontofficesports.com/article/lakers-buss-walter-sale-record/", "2025", "presse spécialisée"),
    "spg_multiple": ("S&P Global — grands clubs européens ≈ 6 fois le CA", "https://www.spglobal.com/market-intelligence/en/news-insights/articles/2026/8/lakers-record-breaking-sale-pushes-2026-sports-m-a-to-all-time-high-104979357", "2026-08", "analyste"),
    "timeslive_cvc": ("Reuters — CVC / LaLiga : 1,994 Md€ pour 8,2 %", "https://www.timeslive.co.za/sport/soccer/2021-12-11-spains-laliga-clubs-approve-19bn-capital-injection/", "2021-12-11", "presse"),
    "dtve_laliga": ("DTVE — valorisation de LaLiga : 24,25 Md€", "https://digitaltveurope.com/2021/12/13/laliga-clubs-endorse-cvc-deal", "2021-12-13", "presse spécialisée"),
    "cfa_pe": ("CFA Institute — fonds de capital-investissement et sport", "https://www.cfainstitute.org/insights/articles/sports-investment-private-equity", "2025", "analyste"),
    "benzinga_pe": ("Benzinga / S&P — PE dans les services sportifs : 15,51 Md$ (janv.-sept. 2026)", "https://www.benzinga.com/node/63403542", "2026", "presse"),
    "spg_amateur": ("S&P Global — TPG / Learfield 2 Md$", "https://www.spglobal.com/market-intelligence/en/news-insights/articles/2026/6/amateur-sports-sector-sees-more-private-equity-inflows-in-2026-102829216", "2026-06", "analyste"),
    "mofo": ("Morrison Foerster — ligues fermées d'environ 30 équipes, big 5 d'environ 20 clubs", "https://www.mofo.com/resources/insights/261009-private-equity-in-global-sports", "2026", "analyste"),
    "deseret_forbes": ("Deseret / Forbes — 37 équipes sur 185 sous l'équilibre (2025)", "https://www.deseret.com/sports/2026/01/26/dallas-cowboys-most-profitable-sports-team-world-super-bowl-patriots-seahawks", "2026-01-26", "presse"),
    "deloitte": ("Deloitte — Annual Review of Football Finance 2026", "https://www.deloitte.com/uk/en/services/consulting/research/annual-review-of-football-finance-europe-premier-league..html", "2026", "analyste"),
    "deloitte_bl": ("Deloitte — Bundesliga 2024/25", "https://www.deloitte.com/global/en/industries/telecom-media-entertainment/perspectives/annual-review-of-football-finance-europe-premier-league.html", "2026", "analyste"),
    "tsa_clubs": ("TSA — clubs détenus par des groupes publics", "https://www.tsa-algerie.com/football-algerien-des-clubs-qui-avalent-des-milliards-sans-contrepartie/", "2025-08", "presse"),
    "me_10ep": ("Maghreb Emergent — l'État mobilise dix entreprises publiques", "https://maghrebemergent.news/fr/letat-mobilise-une-dizaine-dentreprises-publiques-pour-financer-les-clubs-sportifs-4/", "date à vérifier", "presse"),
    "me_budgets": ("Maghreb Emergent — charges 2025-2026 des grands clubs : 110 à 160 milliards de centimes", "https://maghrebemergent.news/fr/a-setif-et-tizi-ouzou-les-supporters-ne-veulent-plus-de-sonelgaz-et-mobilis-mais/", "2025-2026", "presse"),
    "me_1000": ("Maghreb Emergent — Sonatrach : 250 milliards de centimes au MCA (2024-2025)", "https://maghrebemergent.news/fr/les-entreprises-publiques-vont-injecter-plus-de-1-000-milliards-de-centimes-dans-le-football-4/", "2024", "presse"),
    "tsa_madar": ("TSA — Madar : 600 milliards de centimes au CRB en quatre ans ; professionnalisme lancé en 2010", "https://www.tsa-algerie.com/?p=237130", "date à vérifier", "presse"),
    "tsa_plafond": ("TSA — injonction de plafonnement des dépenses des clubs", "https://www.tsa-algerie.com/football-algerien-les-patrons-de-sonatrach-madar-mobilis-sous-pression/", "2025", "presse"),
    "radioalg_tda": ("Radio Algérie — loi audiovisuelle : exclusivité de TDA ; services en ligne soumis à autorisation", "https://news.radioalgerie.dz/fr/node/36012", "2023-11-24", "officiel (radio publique)"),
    "radioalg_jo": ("Radio Algérie — lois sur la presse et l'audiovisuel publiées au JO", "https://news.radioalgerie.dz/fr/node/36542", "2023-12-03", "officiel (radio publique)"),
    "a360_loi2320": ("Algérie 360 — mise en conformité avec la loi 23-20", "https://www.algerie360.com/anira-echorouk-tv-sanctionnee-financierement-pour-cette-raison/", "2026", "presse"),
    "aps_anira": ("APS — ANIRA : mise en demeure pour dépassement publicitaire", "https://www.aps.dz/fr/algerie/actualite-nationale/mm7yg3lu-mise-en-demeure-adressee-a-la-chaine-echourouk-pour-depassement-de-la-duree-autorisee-des-spots-publicitaires-televisuels", "2026-03-01", "officiel"),
    "ouargla_droit": ("Université de Ouargla — chaînes privées relevant du droit étranger", "https://dspace.univ-ouargla.dz/jspui/bitstream/123456789/10166/1/D1424F.pdf", "s. d.", "académique"),
    "infomediaire_55": ("Infomédiaire — ordre de fermer 55 chaînes non agréées (5 légales)", "https://www.infomediaire.net/?p=49583", "date à vérifier", "presse"),
    "sb_eptv": ("SportBusiness — EPTV : accord exclusif de trois saisons avec la LFP algérienne", "https://www.sportbusiness.com/news/state-broadcaster-agrees-new-three-year-algerian-league-rights-deal/", "date à vérifier", "presse spécialisée"),
    "aps_eptv_cdm": ("APS — EPTV achète les droits des matchs de l'Algérie (Coupe du monde 2026)", "https://www.aps.dz/en/sports/team-sports/mq138wus-eptv-purchases-broadcasting-rights-for-algeria-s-2026-world-cup-matches", "2026-06-05", "officiel"),
    "bdf_change": ("Banque de France — parités quotidiennes du 07/12/2026", "https://www.banque-france.fr/fr/statistiques/taux-et-cours/taux-de-change-parites-quotidiennes-2026-12-07", "2026-12-07", "officiel"),
}

# --------------------------------------------------------------------------- 1. droits de diffusion
# total_M / annuel_M en millions de la devise ; precedent_annuel_M = cycle précédent, même périmètre.
DROITS = [
    dict(id="epl_dom_2025", competition="Premier League", sport="football", marche="Royaume-Uni (domestique)",
         acheteurs="Sky (≥ 215 matchs/saison), TNT Sports (52), BBC (résumés)", debut="2025-26", fin="2028-29", saisons=4,
         total_M=6700, annuel_M=1670, devise="GBP", precedent_annuel_M=1622, statut="officiel",
         note="Record nominal ; Amazon n'a pas enchéri ; plus de matchs, donc moins cher par match.", sources=["sb_epl", "bein_epl", "espn_epl_real"]),
    dict(id="bundesliga_dom_2025", competition="Bundesliga", sport="football", marche="Allemagne (domestique)",
         acheteurs="non précisé dans la source", debut="2025-26", fin="2028-29", saisons=4,
         total_M=None, annuel_M=1121, devise="EUR", precedent_annuel_M=1100, statut="officiel",
         note="+21 M€ par saison (≈ +2 %) ; deuxième contrat domestique d'Europe.", sources=["score_bl"]),
    dict(id="laliga_dom_2027", competition="LaLiga", sport="football", marche="Espagne (domestique, résidentiel)",
         acheteurs="Telefónica (Movistar Plus+) et DAZN, 5 matchs chacun par journée", debut="2027-28", fin="2031-32", saisons=5,
         total_M=5250, annuel_M=None, devise="EUR", precedent_annuel_M=990, statut="officiel",
         note="Lot résidentiel comparé au lot résidentiel 2022-2027 (4 950 M€, soit 990 M€/an). Total domestique toutes lignes : 6 135 M€ (+9 %).", sources=["laliga", "ibc_laliga"]),
    dict(id="seriea_dom_2024", competition="Serie A", sport="football", marche="Italie (domestique)",
         acheteurs="DAZN (700 M€/an, 7 matchs exclusifs) + Sky Italia (200 M€/an, 3 matchs)", debut="2024-25", fin="2028-29", saisons=5,
         total_M=4500, annuel_M=900, devise="EUR", precedent_annuel_M=930, statut="officiel",
         note="Baisse nominale ; DAZN partage la moitié des recettes italiennes au-delà de 750 M€ par saison.", sources=["sportcal_seriea", "score_seriea"]),
    dict(id="ligue1_mediapro_2020", competition="Ligue 1", sport="football", marche="France (domestique)",
         acheteurs="Mediapro", debut="2020-21", fin="2023-24", saisons=None,
         total_M=None, annuel_M=1200, devise="EUR", precedent_annuel_M=None, statut="effondré",
         note="Mediapro devait payer ≈ 1,2 Md€ par an et a cessé de payer en 2020.", sources=["peinsights_cvc_l1"]),
    dict(id="ligue1_dazn_2024", competition="Ligue 1", sport="football", marche="France (domestique)",
         acheteurs="DAZN (8 matchs par journée)", debut="2024-25", fin="2028-29 (prévu)", saisons=1,
         total_M=None, annuel_M=375, devise="EUR", precedent_annuel_M=None, statut="rompu après une saison",
         note="Sortie négociée, indemnité d'environ 85 M€ pour solde de tout compte.", sources=["ozap_dazn", "goal_dazn"]),
    dict(id="ligue1_bein_2024", competition="Ligue 1", sport="football", marche="France (domestique)",
         acheteurs="beIN Sports (1 match par journée)", debut="2024-25", fin="2025-26", saisons=2,
         total_M=None, annuel_M=78.5, devise="EUR", precedent_annuel_M=None, statut="terminé",
         note="Plus 20 M€ de sponsoring prévus, volet jamais réellement exécuté.", sources=["medialeader_bein"]),
    dict(id="ligue1plus_2025", competition="Ligue 1 (chaîne Ligue 1+ de la LFP)", sport="football", marche="France (vente directe)",
         acheteurs="abonnés directs ; distribution Bouygues, Free, Orange, SFR, DAZN", debut="2025-26", fin="2025-26", saisons=1,
         total_M=None, annuel_M=158, devise="EUR", precedent_annuel_M=None, statut="recettes estimées",
         note="1,026 M d'abonnés ; 142 M€ nets après commissions de distribution (commission financière).", sources=["maxifoot_l1plus", "sportcal_l1plus_distrib"]),
    dict(id="ligue1_bein_2027", competition="Ligue 1", sport="football", marche="France (domestique)",
         acheteurs="beIN Sports (exclusivité intégrale)", debut="2027-28", fin="2031-32", saisons=5,
         total_M=None, annuel_M=300, devise="EUR", precedent_annuel_M=None, statut="attribué le 08/12/2026",
         note="Offre progressive, moyenne ≈ 300 M€ par saison ; concurrent battu : Disney+.", sources=["sudradio_bein2027", "maxifoot_bein2027"]),
    dict(id="ligue1_intl_2025", competition="Ligue 1", sport="football", marche="International",
         acheteurs="≈ 50 partenaires", debut="2025-26", fin="", saisons=None,
         total_M=None, annuel_M=130, devise="EUR", precedent_annuel_M=None, statut="rapporté",
         note="Montant rapporté par la presse, non publié par la LFP.", sources=["cbnews_intl"]),
    dict(id="uefa_clubs_2024", competition="Compétitions de clubs UEFA (C1, C3, C4)", sport="football", marche="Monde",
         acheteurs="multiples (TNT, Amazon, Canal+, Paramount…)", debut="2024-25", fin="2026-27", saisons=3,
         total_M=None, annuel_M=2900, devise="GBP", precedent_annuel_M=None, statut="rapporté",
         note="≈ 3,8 Md$ par an ; les clubs de C1 reçoivent près de 75 % des recettes.", sources=["sportcal_uefa"]),
    dict(id="uefa_clubs_2027", competition="Compétitions de clubs UEFA (vente par Relevent)", sport="football", marche="Monde",
         acheteurs="Canal+ (France), Paramount (R.-U.), Telefónica (Espagne)…", debut="2027-28", fin="2032-33", saisons=6,
         total_M=None, annuel_M=5000, devise="EUR", precedent_annuel_M=None, statut="objectif (médias + sponsoring + licences)",
         note="Cinq grands marchés : plus de 20 % ; dix autres marchés : ≈ +150 % en moyenne.", sources=["gleaner_uefa", "bloomberg_uefa", "sportcal_uefa10"]),
    dict(id="ucl_paramount_us", competition="Compétitions de clubs UEFA", sport="football", marche="États-Unis",
         acheteurs="Paramount (CBS)", debut="2024-25", fin="2029-30", saisons=6,
         total_M=1500, annuel_M=None, devise="USD", precedent_annuel_M=None, statut="rapporté",
         note="Contrat conclu par Relevent.", sources=["sportcal_relevent"]),
    dict(id="nfl_2023", competition="NFL", sport="football américain", marche="États-Unis",
         acheteurs="Disney/ESPN (≈ 2,7 Md$/an), CBS, Fox, NBC (> 2 Md$/an chacun), Amazon (> 1 Md$/an)", debut="2023", fin="2033", saisons=11,
         total_M=110000, annuel_M=None, devise="USD", precedent_annuel_M=None, statut="rapporté",
         note="Plus du double des contrats précédents ; clauses de sortie en 2029.", sources=["spg_nfl"]),
    dict(id="nba_2025", competition="NBA", sport="basket", marche="États-Unis",
         acheteurs="non détaillé dans la source", debut="2025-26 (rapporté)", fin="2035-36 (rapporté)", saisons=11,
         total_M=77000, annuel_M=6900, devise="USD", precedent_annuel_M=2600, statut="rapporté",
         note="La valeur des droits des quatre grandes ligues américaines a triplé en dix ans.", sources=["spg_teams", "fos_nba77"]),
    dict(id="f1_us_2026", competition="Formule 1", sport="automobile", marche="États-Unis",
         acheteurs="Apple TV (exclusif)", debut="2026", fin="2030", saisons=5,
         total_M=700, annuel_M=140, devise="USD", precedent_annuel_M=85, statut="rapporté",
         note="ESPN 2023-2025 : 255 M$ sur 3 ans. Selon les sources, ESPN payait 80 à 90 M$ par an.", sources=["sportcal_f1", "cityam_f1"]),
    dict(id="mls_apple_2023", competition="MLS", sport="football", marche="Monde",
         acheteurs="Apple", debut="2023", fin="2028-29 (révisé)", saisons=None,
         total_M=2500, annuel_M=250, devise="USD", precedent_annuel_M=None, statut="contrat de 10 ans écourté",
         note="Prévu sur 10 ans ; révisé, droits quasi exclusifs jusqu'à la fin de 2028-29.", sources=["fos_mls", "sportcal_f1"]),
    dict(id="ufc_paramount", competition="UFC", sport="arts martiaux mixtes", marche="États-Unis",
         acheteurs="Paramount Skydance", debut="2026 (rapporté)", fin="", saisons=7,
         total_M=7700, annuel_M=None, devise="USD", precedent_annuel_M=None, statut="rapporté",
         note="Un des grands contrats de l'année selon S&P.", sources=["spg_rights2026"]),
    dict(id="algerie_eptv_lfp", competition="Ligue 1 Mobilis (Algérie)", sport="football", marche="Algérie",
         acheteurs="EPTV (télévision publique), exclusif", debut="date à vérifier", fin="", saisons=3,
         total_M=None, annuel_M=None, devise="DZD", precedent_annuel_M=None, statut="montant non publié",
         note="Diffuseur public unique : pas de marché concurrentiel des droits.", sources=["sb_eptv"]),
    dict(id="algerie_eptv_cdm2026", competition="Coupe du monde 2026 (matchs de l'Algérie)", sport="football", marche="Algérie",
         acheteurs="EPTV", debut="2026", fin="2026", saisons=1,
         total_M=None, annuel_M=None, devise="DZD", precedent_annuel_M=None, statut="montant non publié",
         note="", sources=["aps_eptv_cdm"]),
]

# --------------------------------------------------------------------------- 2. valorisations
VALORISATIONS = [
    dict(id="cowboys_forbes", entite="Dallas Cowboys", ligue="NFL", pays="États-Unis", valeur_Md=17.0, devise="USD", type="estimation",
         evaluateur="Forbes", date="2026-09", revenu_Md=1.28, resultat_op_Md=0.677, variation_pct=31, proprietaire="Jerry Jones (acheté 150 M$ en 1989)",
         note="Équipe la plus rentable du monde.", sources=["forbes_nfl", "insider_nfl"]),
    dict(id="cowboys_cnbc", entite="Dallas Cowboys", ligue="NFL", pays="États-Unis", valeur_Md=16.0, devise="USD", type="estimation",
         evaluateur="CNBC", date="2026", revenu_Md=1.3, resultat_op_Md=None, variation_pct=None, proprietaire="Jerry Jones", note="", sources=["cnbc_nfl"]),
    dict(id="cowboys_sportico", entite="Dallas Cowboys", ligue="NFL", pays="États-Unis", valeur_Md=15.5, devise="USD", type="estimation",
         evaluateur="Sportico", date="2026", revenu_Md=None, resultat_op_Md=None, variation_pct=21, proprietaire="Jerry Jones", note="", sources=["cbs_sportico"]),
    dict(id="cowboys_kagan", entite="Dallas Cowboys", ligue="NFL", pays="États-Unis", valeur_Md=15.4, devise="USD", type="estimation",
         evaluateur="S&P Kagan", date="2026-09", revenu_Md=None, resultat_op_Md=None, variation_pct=None, proprietaire="Jerry Jones", note="", sources=["spg_kagan"]),
    dict(id="rams_forbes", entite="Los Angeles Rams", ligue="NFL", pays="États-Unis", valeur_Md=13.5, devise="USD", type="estimation",
         evaluateur="Forbes", date="2026-09", revenu_Md=None, resultat_op_Md=None, variation_pct=None, proprietaire="", note="", sources=["br_nfl"]),
    dict(id="giants_forbes", entite="New York Giants", ligue="NFL", pays="États-Unis", valeur_Md=12.0, devise="USD", type="estimation",
         evaluateur="Forbes", date="2026-09", revenu_Md=None, resultat_op_Md=None, variation_pct=None, proprietaire="", note="", sources=["br_nfl"]),
    dict(id="seahawks_vente", entite="Seattle Seahawks", ligue="NFL", pays="États-Unis", valeur_Md=9.6, devise="USD", type="transaction",
         evaluateur="prix de vente", date="2026", revenu_Md=None, resultat_op_Md=None, variation_pct=None, proprietaire="famille Khosla",
         note="Plus gros prix jamais payé pour une équipe NFL.", sources=["br_seahawks"]),
    dict(id="lakers_2025", entite="Los Angeles Lakers", ligue="NBA", pays="États-Unis", valeur_Md=10.0, devise="USD", type="transaction",
         evaluateur="prix de vente", date="2025-06", revenu_Md=None, resultat_op_Md=None, variation_pct=None, proprietaire="Mark Walter",
         note="Famille Buss propriétaire depuis 1979 (achat à 67,5 M$ avec les Kings et le Forum).", sources=["espn_lakers2025"]),
    dict(id="lakers_2026", entite="Los Angeles Lakers", ligue="NBA", pays="États-Unis", valeur_Md=12.5, devise="USD", type="transaction",
         evaluateur="prix de vente", date="2026-08", revenu_Md=None, resultat_op_Md=None, variation_pct=None, proprietaire="Josh Kushner et Bob Iger",
         note="Record mondial pour une équipe.", sources=["espn_lakers"]),
    dict(id="celtics_vente", entite="Boston Celtics", ligue="NBA", pays="États-Unis", valeur_Md=6.1, devise="USD", type="transaction",
         evaluateur="prix de vente", date="2025", revenu_Md=None, resultat_op_Md=None, variation_pct=None, proprietaire="consortium",
         note="Montage en plusieurs étapes.", sources=["fos_celtics"]),
    dict(id="realmadrid_forbes", entite="Real Madrid", ligue="LaLiga", pays="Espagne", valeur_Md=9.5, devise="USD", type="estimation",
         evaluateur="Forbes", date="2026-05", revenu_Md=1.265, resultat_op_Md=None, variation_pct=41, proprietaire="socios (membres du club)",
         note="Premier club de football pour la cinquième année.", sources=["forbes_soccer_co", "forbes_soccer"]),
    dict(id="realmadrid_sportico", entite="Real Madrid", ligue="LaLiga", pays="Espagne", valeur_Md=7.7, devise="USD", type="estimation",
         evaluateur="Sportico", date="2026-04", revenu_Md=1.265, resultat_op_Md=None, variation_pct=None, proprietaire="socios",
         note="CA repris de Forbes (même saison 2024-25).", sources=["br_sportico_soccer", "forbes_soccer_co"]),
    dict(id="barca_forbes", entite="FC Barcelone", ligue="LaLiga", pays="Espagne", valeur_Md=7.5, devise="USD", type="estimation",
         evaluateur="Forbes", date="2026-05", revenu_Md=None, resultat_op_Md=None, variation_pct=None, proprietaire="socios", note="Sportico : 6,65 Md$.", sources=["bein_forbes", "br_sportico_soccer"]),
    dict(id="manutd_forbes", entite="Manchester United", ligue="Premier League", pays="Royaume-Uni", valeur_Md=7.2, devise="USD", type="estimation",
         evaluateur="Forbes", date="2026-05", revenu_Md=None, resultat_op_Md=None, variation_pct=None, proprietaire="", note="", sources=["bein_forbes"]),
    dict(id="liverpool_forbes", entite="Liverpool", ligue="Premier League", pays="Royaume-Uni", valeur_Md=6.2, devise="USD", type="estimation",
         evaluateur="Forbes", date="2026-05", revenu_Md=None, resultat_op_Md=None, variation_pct=None, proprietaire="", note="", sources=["bein_forbes"]),
    dict(id="psg_forbes", entite="Paris Saint-Germain", ligue="Ligue 1", pays="France", valeur_Md=5.8, devise="USD", type="estimation",
         evaluateur="Forbes", date="2026-05", revenu_Md=None, resultat_op_Md=None, variation_pct=None, proprietaire="", note="", sources=["bein_forbes"]),
    dict(id="forbes30_moyenne", entite="Moyenne des 30 clubs Forbes", ligue="football (7 ligues)", pays="Monde", valeur_Md=2.9, devise="USD", type="estimation",
         evaluateur="Forbes", date="2026-05", revenu_Md=None, resultat_op_Md=None, variation_pct=21, proprietaire="",
         note="Total 87 Md$ ; en Premier League, cinq clubs entre 6,0 et 8,3 fois le CA, la plupart sous 4 fois.", sources=["forbes_soccer", "forbes_soccer_total"]),
    dict(id="laliga_cvc_implicite", entite="LaLiga (société commerciale Impulso)", ligue="LaLiga", pays="Espagne", valeur_Md=None, devise="EUR", type="implicite",
         evaluateur="calcul R3 : montant ÷ part (voir operations)", date="2021-12", revenu_Md=None, resultat_op_Md=None, variation_pct=None, proprietaire="LaLiga + CVC (8,2 %)",
         note="LaLiga annonçait 24,25 Md€ (Rothschild, Duff & Phelps).", sources=["timeslive_cvc", "dtve_laliga"]),
    dict(id="lfpmedia_cvc_implicite", entite="LFP Media (filiale commerciale de la LFP)", ligue="Ligue 1", pays="France", valeur_Md=None, devise="EUR", type="implicite",
         evaluateur="calcul R3 : montant ÷ part (voir operations)", date="2022-04", revenu_Md=None, resultat_op_Md=None, variation_pct=None, proprietaire="LFP + CVC (13 %)",
         note="Part cédée sans limitation de durée.", sources=["cvc_lfp", "paperjam_cvc"]),
]

# --------------------------------------------------------------------------- 3. opérations de capital
OPERATIONS = [
    dict(id="cvc_laliga", date="2021-12", acheteur="CVC (fonds VIII)", cible="LaLiga Impulso (droits médias et sponsoring)", montant_M=1994, devise="EUR", part_pct=8.2,
         objet="Part d'une nouvelle société qui perçoit les revenus de droits et de sponsoring", note="Real Madrid, Barcelone et deux autres clubs ont refusé ; versements sur trois ans.", sources=["timeslive_cvc", "dtve_laliga"]),
    dict(id="cvc_lfp", date="2022-04", acheteur="CVC", cible="LFP Media", montant_M=1500, devise="EUR", part_pct=13.0,
         objet="Part de la filiale qui commercialise les droits de la Ligue 1", note="Sans limitation de durée ; deux ans après la défaillance de Mediapro.", sources=["cvc_lfp", "peinsights_cvc_l1", "paperjam_cvc"]),
    dict(id="walter_lakers", date="2025-06", acheteur="Mark Walter", cible="Los Angeles Lakers (contrôle)", montant_M=None, devise="USD", part_pct=None,
         objet="Achat du contrôle sur la base de 10 Md$", note="", sources=["espn_lakers2025"]),
    dict(id="kushner_iger_lakers", date="2026-08", acheteur="Josh Kushner et Bob Iger", cible="Los Angeles Lakers", montant_M=12500, devise="USD", part_pct=100.0,
         objet="Rachat 14 mois après l'achat de Walter", note="", sources=["espn_lakers"]),
    dict(id="khosla_seahawks", date="2026", acheteur="famille Khosla", cible="Seattle Seahawks", montant_M=9600, devise="USD", part_pct=100.0,
         objet="Rachat", note="", sources=["br_seahawks"]),
    dict(id="paramount_ufc", date="2025-2026", acheteur="Paramount Skydance", cible="UFC (droits médias, 7 ans)", montant_M=7700, devise="USD", part_pct=None,
         objet="Droits, pas une prise de capital", note="", sources=["spg_rights2026"]),
    dict(id="tpg_learfield", date="2026", acheteur="TPG", cible="Learfield (services au sport universitaire américain)", montant_M=2000, devise="USD", part_pct=None,
         objet="Acquisition", note="", sources=["spg_amateur"]),
]

# --------------------------------------------------------------------------- 4. marché et tendances
MARCHE = [
    dict(id="droits_monde_2026_sb", indicateur="Droits médias sportifs mondiaux", valeur=65.82, unite="Md USD", periode="2026",
         note="+15 % sur 2025 ; prévision 2027 : 62,2 Md$ ; 2024 : 62,4 Md$.", sources=["reuters_sb2026"]),
    dict(id="droits_monde_2026_spg", indicateur="Droits médias sportifs mondiaux (S&P)", valeur=67.34, unite="Md USD", periode="2026",
         note="+9,6 % sur 2025 ; Coupe du monde, JO d'hiver, renouvellements nord-américains.", sources=["spg_rights2026"]),
    dict(id="part_usa", indicateur="Part des États-Unis dans les droits mondiaux", valeur=53.9, unite="%", periode="2026",
         note="46 % en 2022 ; les cinq grands marchés européens réunis valent un tiers des États-Unis.", sources=["reuters_sb2026"]),
    dict(id="droits_usa_2026", indicateur="Dépenses de droits sportifs aux États-Unis", valeur=32.8, unite="Md USD", periode="2026", note="", sources=["insider_rights"]),
    dict(id="droits_monde_2030", indicateur="Droits sportifs mondiaux (prévision Ampere)", valeur=78.0, unite="Md USD", periode="2030",
         note="+20 % par rapport à 2025.", sources=["ampere"]),
    dict(id="encherisseurs", indicateur="Enchérisseurs actifs sur les droits premium", valeur=11, unite="acheteurs", periode="2026",
         note="5 en 2015 ; arrivée des plateformes et des groupes technologiques.", sources=["kkr_arctos"]),
    dict(id="pe_sport_2019_2024", indicateur="Capital-investissement placé dans des actifs sportifs", valeur=55.0, unite="Md USD (minimum)", periode="2019-2024",
         note="Plus de 74 équipes nord-américaines ont un fonds au capital ; un tiers des équipes MLB.", sources=["cfa_pe"]),
    dict(id="pe_services_2026", indicateur="PE dans les services sportifs", valeur=15.51, unite="Md USD", periode="janv.-sept. 2026",
         note="7,11 Md$ sur toute l'année 2025.", sources=["benzinga_pe"]),
    dict(id="plafond_pe_mlb", indicateur="Plafond de détention d'un fonds dans une équipe (règle MLB, suivie par d'autres ligues)", valeur=30, unite="%", periode="depuis 2019",
         note="La MLB a été la première ligue américaine à ouvrir son capital aux fonds.", sources=["spg_teams"]),
    dict(id="taille_ligues", indicateur="Nombre d'équipes d'une grande ligue nord-américaine", valeur=30, unite="équipes (environ)", periode="2026",
         note="Ligues européennes du big 5 : environ 20 clubs ; toute expansion exige un vote de la ligue.", sources=["mofo"]),
    dict(id="equipes_deficit", indicateur="Équipes masculines sous le seuil de rentabilité (Forbes)", valeur=37, unite="sur 185", periode="2025", note="", sources=["deseret_forbes"]),
    dict(id="laliga_ca_clubs", indicateur="Chiffre d'affaires des clubs de LaLiga", valeur=4.1, unite="Md EUR", periode="2024-25", note="+9 %.", sources=["deloitte"]),
    dict(id="bundesliga_resultat", indicateur="Résultat d'exploitation des clubs de Bundesliga", valeur=0.4, unite="Md EUR", periode="2024-25",
         note="Record ; CA au-dessus de 4 Md€ pour la première fois.", sources=["deloitte_bl"]),
    dict(id="l1_champion_droits", indicateur="Droits nationaux versés au champion de Ligue 1", valeur=4.67, unite="M EUR", periode="2025-26",
         note="Moins que le dernier de la saison précédente ; 27 fois moins que le dernier de Premier League.", sources=["maxifoot_champion"]),
    dict(id="l1_part_budget", indicateur="Poids des droits TV dans le budget d'un club de L1", valeur="17 à 25", unite="%", periode="2025", note="", sources=["goal_part_budget"]),
    dict(id="yt_versements", indicateur="Versements de YouTube aux créateurs, artistes et médias", valeur=100.0, unite="Md USD (minimum)", periode="2022-2025",
         note="70 Md$ de 2021 à 2023.", sources=["yt_impact", "yt_uk"]),
    dict(id="yt_partage", indicateur="Part des revenus publicité et abonnement reversée (programme partenaire)", valeur=55, unite="%", periode="2026", note="", sources=["yt_report"]),
    dict(id="l1plus_prix", indicateur="Prix de l'abonnement Ligue 1+", valeur=14.99, unite="EUR par mois", periode="2025-26", note="Hausse annoncée avec l'exclusivité.", sources=["ozap_prix"]),
]

# --------------------------------------------------------------------------- 5. Algérie
# valeur_DZD_M : millions de dinars (1 milliard de centimes = 10 millions de DZD)
ALGERIE = [
    dict(id="dz_clubs_publics", theme="Propriété des clubs", fait="La plupart des clubs de l'élite appartiennent à des groupes publics : Sonatrach (MC Alger), Sonelgaz (ES Sétif), Mobilis (JS Kabylie), Madar (CR Belouizdad), Serport (USM Alger).",
         valeur_DZD_M=None, date="2025-08", statut="presse", sources=["tsa_clubs"]),
    dict(id="dz_10_entreprises", theme="Propriété des clubs", fait="Dix entreprises publiques mobilisées (Sonatrach, Sonelgaz, Mobilis, Madar, Saidal, Gica, Cosider, Serport, Hyproc, Port de Djendjen) pour plus de 20 clubs.",
         valeur_DZD_M=None, date="à vérifier", statut="presse", sources=["me_10ep"]),
    dict(id="dz_budget_bas", theme="Budgets", fait="Charges 2025-2026 d'un grand club (MCA, USMA, CRB, JSK) : borne basse, 110 milliards de centimes.",
         valeur_DZD_M=1100, date="2025-26", statut="presse", sources=["me_budgets"]),
    dict(id="dz_budget_haut", theme="Budgets", fait="Charges 2025-2026 d'un grand club : borne haute, 160 milliards de centimes.",
         valeur_DZD_M=1600, date="2025-26", statut="presse", sources=["me_budgets"]),
    dict(id="dz_sonatrach_mca", theme="Budgets", fait="Sonatrach annonçait au moins 250 milliards de centimes pour le MC Alger en 2024-2025, avant l'injonction de plafonnement.",
         valeur_DZD_M=2500, date="2024-25", statut="presse", sources=["me_1000", "tsa_plafond"]),
    dict(id="dz_madar_crb", theme="Budgets", fait="Madar a dépensé 600 milliards de centimes au CR Belouizdad en quatre ans (moyenne annuelle calculée).",
         valeur_DZD_M=1500, date="à vérifier", statut="presse (El Khabar via TSA)", sources=["tsa_madar"]),
    dict(id="dz_crb_resultats", theme="Performance", fait="Exception sportive : CR Belouizdad (Madar) quatre titres de champion consécutifs, une Coupe d'Algérie, deux quarts de finale de Ligue des champions africaine.",
         valeur_DZD_M=None, date="2025-26", statut="presse", sources=["me_budgets"]),
    dict(id="dz_pro_2010", theme="Cadre", fait="Professionnalisme du football lancé en 2010 (FAF de Mohamed Raouraoua).", valeur_DZD_M=None, date="2010", statut="presse", sources=["tsa_madar"]),
    dict(id="dz_plafond", theme="Cadre", fait="Les entreprises propriétaires appliquent une injonction de plafonnement des dépenses, sous la pression des supporters.",
         valeur_DZD_M=None, date="2025", statut="presse", sources=["tsa_plafond"]),
    dict(id="dz_loi_2320", theme="Audiovisuel", fait="Loi 23-20 relative à l'activité audiovisuelle, adoptée en novembre 2023 et publiée au Journal officiel en décembre 2023 ; régulateur : ANIRA.",
         valeur_DZD_M=None, date="2023-12", statut="officiel", sources=["radioalg_jo", "a360_loi2320"]),
    dict(id="dz_tda", theme="Audiovisuel", fait="La loi réserve à TDA (Télédiffusion d'Algérie) l'exclusivité de la diffusion des services de communication audiovisuelle.",
         valeur_DZD_M=None, date="2023-11", statut="officiel (déclaration du ministre)", sources=["radioalg_tda"]),
    dict(id="dz_en_ligne", theme="Audiovisuel", fait="La création de services de communication audiovisuelle en ligne est soumise à l'autorisation du ministre.",
         valeur_DZD_M=None, date="2023-11", statut="officiel (déclaration du ministre) ; champ exact à vérifier dans la loi", sources=["radioalg_tda"]),
    dict(id="dz_anira", theme="Audiovisuel", fait="L'ANIRA contrôle et sanctionne (mise en demeure à Echorouk pour dépassement publicitaire, mars 2026).",
         valeur_DZD_M=None, date="2026-03", statut="officiel", sources=["aps_anira"]),
    dict(id="dz_droit_etranger", theme="Audiovisuel", fait="Les chaînes privées algériennes ont longtemps émis depuis l'étranger, sous droit étranger.",
         valeur_DZD_M=None, date="avant 2023", statut="académique", sources=["ouargla_droit"]),
    dict(id="dz_55_chaines", theme="Audiovisuel", fait="Le Premier ministre Sellal avait ordonné la fermeture des chaînes non agréées : 55 contre 5 en situation légale.",
         valeur_DZD_M=None, date="à vérifier (2012-2017)", statut="presse", sources=["infomediaire_55"]),
    dict(id="dz_eptv_droits", theme="Droits sportifs", fait="EPTV détient en exclusivité les droits de la Ligue 1 Mobilis (accord de trois saisons) et a acheté les matchs de l'Algérie à la Coupe du monde 2026.",
         valeur_DZD_M=None, date="2026", statut="montants non publiés", sources=["sb_eptv", "aps_eptv_cdm"]),
]

# --------------------------------------------------------------------------- 6. chaîne de valeur et R2
CHAINE = [
    dict(id="proprietaire_competition", maillon="Propriétaire de la compétition (ligue fermée, fédération, F1, UEFA)", exemples="NFL, NBA, F1, UEFA, Premier League",
         qui_capte="droits médias, sponsoring, licences", famille_R2="rente indirecte (licence rare : ligue fermée, comme la F1 du radar)",
         barriere="Rareté institutionnelle : environ 30 franchises par ligue américaine, environ 20 clubs par ligue du big 5, expansion soumise au vote.",
         preuve="NBA : 2,6 → 6,9 Md$ par an ; NFL ≈ 10 Md$ par an jusqu'en 2033.", acces="Investir : très tard et indirectement. Compétence : travailler pour eux (droits, données, finance).",
         sources=["mofo", "spg_teams", "spg_nfl"]),
    dict(id="club", maillon="Club ou franchise", exemples="Cowboys, Lakers, Real Madrid, MC Alger",
         qui_capte="billetterie, sponsoring, part des droits", famille_R2="rente indirecte partagée (ligues fermées américaines) ; faible en Europe (relégation, salaires)",
         barriere="Prix d'entrée de plusieurs milliards ; plafond de 30 % pour un fonds.",
         preuve="37 équipes sur 185 sous l'équilibre ; Cowboys 677 M$ de résultat pour 1,28 Md$ de CA.", acces="Investir : seulement par des actifs cotés ou des fonds, en phase investisseur.",
         sources=["deseret_forbes", "insider_nfl", "spg_teams"]),
    dict(id="diffuseur_payant", maillon="Diffuseur payant", exemples="Canal+, beIN, Sky, DAZN",
         qui_capte="abonnements, publicité", famille_R2="pas de rente : il paie la rente au propriétaire",
         barriere="Capital et réseau de distribution.",
         preuve="DAZN quitte la Ligue 1 après une saison et paie environ 85 M€ pour sortir.", acces="Aucun intérêt d'investir ; intérêt d'analyser.",
         sources=["goal_dazn", "ozap_dazn"]),
    dict(id="plateforme_tech", maillon="Plateforme technologique", exemples="Apple, Amazon, Netflix, YouTube",
         qui_capte="abonnements de l'écosystème ; le sport sert de produit d'appel", famille_R2="rente indirecte (écosystème)",
         barriere="Taille mondiale.", preuve="Apple paie 140 M$ par an la F1 aux États-Unis contre 85 M$ pour ESPN ; enchérisseurs de 5 à 11.",
         acces="Utiliser leurs outils pour produire.", sources=["sportcal_f1", "kkr_arctos"]),
    dict(id="distributeur_telecom", maillon="Distributeur télécom", exemples="Orange, Free, SFR, Bouygues",
         qui_capte="commission sur les abonnements distribués", famille_R2="rente indirecte (péage d'infrastructure)",
         barriere="Réseau et base d'abonnés.", preuve="Ligue 1+ : 158 M€ bruts, 142 M€ nets, soit environ 10 % pour la distribution.",
         acces="Analyse.", sources=["maxifoot_l1plus", "sportcal_l1plus_distrib"]),
    dict(id="fonds", maillon="Fonds de capital-investissement", exemples="CVC, Arctos, TPG",
         qui_capte="une part des flux futurs de droits", famille_R2="rente indirecte achetée",
         barriere="Taille des tickets ; règles des ligues.",
         preuve="CVC : 1,5 Md€ pour 13 % de LFP Media en 2022, avant l'effondrement des droits de la Ligue 1.",
         acces="Compétence : métier d'analyste (valorisation, droits) visé par le parcours d'études.", sources=["cvc_lfp", "cfa_pe"]),
    dict(id="createur", maillon="Créateur ou chaîne numérique", exemples="chaînes YouTube spécialisées",
         qui_capte="part des revenus publicitaires (55 %), sponsors, produits", famille_R2="compétence qui peut devenir rente indirecte (audience = actif)",
         barriere="Temps, régularité, qualité ; en Algérie, autorisation possible pour un service audiovisuel en ligne (à vérifier).",
         preuve="YouTube a versé plus de 100 Md$ de 2022 à 2025.", acces="Produire : dès maintenant, coût proche de zéro.",
         sources=["yt_impact", "yt_report", "radioalg_tda"]),
    dict(id="etat_algerie", maillon="État algérien (diffusion, clubs)", exemples="TDA, EPTV, ANIRA, Sonatrach, Madar, Mobilis",
         qui_capte="monopole de diffusion ; redistribution de la rente des hydrocarbures vers les clubs", famille_R2="rente indirecte (monopole légal, autorisation) financée par la rente directe des hydrocarbures",
         barriere="Loi 23-20 ; propriété publique des clubs.", preuve="Grand club : 1,1 à 1,6 Md DA de charges par saison.",
         acces="Aucun aujourd'hui ; à suivre au radar des rentes.", sources=["radioalg_tda", "me_budgets"]),
]

A_VERIFIER = [
    "Montant du contrat EPTV / LFP algérienne et date exacte de l'accord de trois saisons.",
    "Champ de l'autorisation des « services audiovisuels en ligne » (loi 23-20) : une chaîne YouTube personnelle est-elle concernée ?",
    "Date exacte de l'ordre de fermeture de 55 chaînes non agréées (période Sellal).",
    "Dates des articles Maghreb Emergent (dix entreprises publiques) et TSA (dépenses de Madar).",
    "Acheteurs du contrat Bundesliga 2025-2029 (non nommés dans la source).",
    "Date de début exacte du contrat NBA (2025-26 rapporté) et répartition par diffuseur.",
    "Parité DZD/EUR à confirmer par la Banque d'Algérie (151,3 repris de notre tableau PIB).",
]


# --------------------------------------------------------------------------- calculs
def eur(montant, devise):
    if montant is None or devise not in CHANGE["unites_pour_1_EUR"]:
        return None
    return round(montant / CHANGE["unites_pour_1_EUR"][devise], 3)


def deriver():
    for d in DROITS:
        annuel = d["annuel_M"]
        if annuel is None and d["total_M"] and d["saisons"]:
            annuel = d["total_M"] / d["saisons"]
        d["annuel_calcule_M"] = round(annuel, 1) if annuel is not None else None
        d["annuel_EUR_M"] = eur(d["annuel_calcule_M"], d["devise"])
        p = d["precedent_annuel_M"]
        d["variation_vs_precedent_pct"] = round((taux_implicite(d["annuel_calcule_M"], p) - 1) * 100, 1) if (p and d["annuel_calcule_M"]) else None
    ops = {o["id"]: o for o in OPERATIONS}
    for o in OPERATIONS:
        o["valorisation_implicite_M"] = round(o["montant_M"] / (o["part_pct"] / 100)) if (o["montant_M"] and o["part_pct"]) else None
        o["valorisation_implicite_EUR_M"] = eur(o["valorisation_implicite_M"], o["devise"])
    for v in VALORISATIONS:
        if v["id"] == "laliga_cvc_implicite":
            v["valeur_Md"] = round(ops["cvc_laliga"]["valorisation_implicite_M"] / 1000, 2)
        if v["id"] == "lfpmedia_cvc_implicite":
            v["valeur_Md"] = round(ops["cvc_lfp"]["valorisation_implicite_M"] / 1000, 2)
        v["valeur_EUR_Md"] = eur(v["valeur_Md"], v["devise"])
        v["multiple_CA"] = round(taux_implicite(v["valeur_Md"], v["revenu_Md"]), 1) if v["revenu_Md"] else None
        v["rendement_exploitation_pct"] = round(taux_implicite(v["resultat_op_Md"], v["valeur_Md"]) * 100, 1) if v["resultat_op_Md"] else None
    for a in ALGERIE:
        a["valeur_EUR_M"] = eur(a["valeur_DZD_M"], "DZD")
        if a["id"] == "dz_madar_crb":   # 6 000 M DZD sur quatre ans → moyenne annuelle
            a["note_calcul"] = "6 000 M DZD ÷ 4 ans = 1 500 M DZD par an"


def fr(x: float, d: int = 1) -> str:
    """Nombre à la française : espace pour les milliers, virgule décimale."""
    return f"{x:,.{d}f}".replace(",", " ").replace(".", ",")


def controles():
    """Contrôles R3 calculés (taux implicites et taux de croissance)."""
    d = {x["id"]: x for x in DROITS}
    v = {x["id"]: x for x in VALORISATIONS}
    o = {x["id"]: x for x in OPERATIONS}
    a = {x["id"]: x for x in ALGERIE}
    cow = [v[k]["valeur_Md"] for k in ("cowboys_forbes", "cowboys_cnbc", "cowboys_sportico", "cowboys_kagan")]
    moy = sum(cow) / len(cow)
    l1_2024 = d["ligue1_dazn_2024"]["annuel_calcule_M"] + d["ligue1_bein_2024"]["annuel_calcule_M"]
    l1_2027 = d["ligue1_bein_2027"]["annuel_calcule_M"]
    arpu = taux_implicite(d["ligue1plus_2025"]["annuel_calcule_M"] * 1e6, 1.026e6)
    lakers = tcac(10.0, 12.5, 14 / 12)
    lfp_flux_estime = 142 + 78.5 + 130          # Ligue 1+ net + beIN + international, saison 2025-26 (estimation)
    rdt_cvc_lfp = taux_implicite(0.13 * lfp_flux_estime, o["cvc_lfp"]["montant_M"])
    grand_club = (a["dz_budget_bas"]["valeur_EUR_M"], a["dz_budget_haut"]["valeur_EUR_M"])
    return [
        dict(id="r3_laliga_cvc", annonce="LaLiga vaut 24,25 Md€ (accord CVC)", calcul="1 994 M€ ÷ 8,2 %",
             resultat=f"{fr(o['cvc_laliga']['valorisation_implicite_M'], 0)} M€", verdict="cohérent",
             note="Écart de 0,3 % avec le chiffre annoncé : la valorisation n'est que le prix payé divisé par la part.", outil="taux_implicite", sources=["timeslive_cvc", "dtve_laliga"]),
        dict(id="r3_lfp_cvc", annonce="LFP Media vaut ≈ 11,5 Md€ (CVC, 2022)", calcul="1 500 M€ ÷ 13 % ; puis 13 % × flux estimés 2025-26 (142 + 78,5 + 130 M€) ÷ 1 500 M€",
             resultat=f"{fr(o['cvc_lfp']['valorisation_implicite_M'], 0)} M€ ; rendement implicite ≈ {fr(rdt_cvc_lfp*100, 1)} % par an", verdict="trompeur",
             note="Prix cohérent avec la part, mais non soutenu par les flux réalisés après l'effondrement des droits : rendement bien inférieur au coût du capital. Flux = estimation à partir de trois sources.", outil="taux_implicite",
             sources=["cvc_lfp", "maxifoot_l1plus", "medialeader_bein", "cbnews_intl"]),
        dict(id="r3_cowboys", annonce="Les Cowboys valent 17 Md$ (Forbes)", calcul="Moyenne de quatre évaluateurs ; 17 ÷ 1,28 ; 0,677 ÷ 17",
             resultat=f"moyenne {fr(moy, 1)} Md$ (fourchette 15,4 à 17) ; {fr(17/1.28, 1)} fois le CA ; rendement d'exploitation {fr(0.677/17*100, 1)} %", verdict="cohérent",
             note="Estimation, pas un prix : l'écart entre évaluateurs dépasse 10 %.", outil="taux_implicite", sources=["forbes_nfl", "insider_nfl", "cnbc_nfl", "cbs_sportico", "spg_kagan"]),
        dict(id="r3_realmadrid", annonce="Le Real Madrid vaut 9,5 Md$ (Forbes)", calcul="9,5 ÷ 1,265 ; 7,7 ÷ 1,265 (Sportico)",
             resultat=f"{fr(9.5/1.265, 1)} fois le CA chez Forbes, {fr(7.7/1.265, 1)} chez Sportico", verdict="cohérent",
             note="Deux méthodes, 23 % d'écart ; repère de marché : grands clubs européens ≈ 6 fois le CA.", outil="taux_implicite", sources=["forbes_soccer_co", "br_sportico_soccer", "spg_multiple"]),
        dict(id="r3_lakers", annonce="Lakers : 10 Md$ puis 12,5 Md$ en 14 mois", calcul="tcac(10 ; 12,5 ; 14/12)",
             resultat=f"+25 % sur la période, soit ≈ {fr(lakers*100, 1)} % par an", verdict="correct",
             note="Prix de transactions réelles ; la rareté (30 équipes) soutient la hausse.", outil="tcac", sources=["espn_lakers2025", "espn_lakers"]),
        dict(id="r3_ligue1plus", annonce="Ligue 1+ : 1,026 M d'abonnés et 158 M€ de recettes", calcul="158 M€ ÷ 1,026 M ; 142 ÷ 158",
             resultat=f"{fr(arpu, 0)} € par abonné et par an (≈ {fr(arpu/12, 2)} € par mois) ; commission de distribution ≈ {fr((1-142/158)*100, 0)} %", verdict="cohérent",
             note="Inférieur au prix public de 14,99 € : promotions et abonnements via distributeurs.", outil="taux_implicite", sources=["maxifoot_l1plus", "ozap_prix"]),
        dict(id="r3_ligue1_droits", annonce="beIN : ≈ 300 M€ par saison pour 2027-2032", calcul="300 ÷ (375 + 78,5) ; 300 ÷ 1 200 (Mediapro)",
             resultat=f"{fr((l1_2027/l1_2024-1)*100, 0)} % par rapport à 2024-25 ; {fr((l1_2027/1200-1)*100, 0)} % par rapport au contrat Mediapro", verdict="correct",
             note="La rente d'un propriétaire de droits peut fondre quand les acheteurs se retirent.", outil="taux_implicite", sources=["sudradio_bein2027", "ozap_dazn", "medialeader_bein", "peinsights_cvc_l1"]),
        dict(id="r3_epl", annonce="Premier League : « record » de 6,7 Md£", calcul="1 670 ÷ 1 622",
             resultat=f"+{fr((1670/1622-1)*100, 1)} % nominal par saison", verdict="incomplet",
             note="Record nominal, mais baisse en termes réels et par match (plus de matchs diffusés).", outil="taux_implicite", sources=["sb_epl", "espn_epl_real"]),
        dict(id="r3_f1", annonce="Apple paie la F1 +75 % plus cher qu'ESPN", calcul="140 ÷ 85",
             resultat=f"+{fr((140/85-1)*100, 0)} % avec 85 M$ pour ESPN (75 % avec 80 M$)", verdict="cohérent",
             note="Le pourcentage dépend du montant retenu pour ESPN (80 à 90 M$ selon les sources).", outil="taux_implicite", sources=["sportcal_f1", "cityam_f1"]),
        dict(id="r3_algerie_club", annonce="Un grand club algérien coûte 110 à 160 milliards de centimes par saison", calcul="1 100 à 1 600 M DZD ÷ 151,3",
             resultat=f"{fr(grand_club[0], 1)} à {fr(grand_club[1], 1)} M€ par saison, financés par des entreprises publiques", verdict="cohérent",
             note="À comparer aux 4,67 M€ de droits nationaux du champion de France 2025-26 : un grand club algérien dépense plus que ce que touche le champion de France en droits TV, sans marché des droits pour le financer.",
             outil="taux_implicite", sources=["me_budgets", "maxifoot_champion"]),
    ]


TABLES = ["droits", "valorisations", "operations", "marche", "algerie", "chaine_valeur", "controles_r3", "sources"]


def main() -> int:
    deriver()
    ctrl = controles()
    sources = [dict(id=k, titre=t, url=u, date=d, qualite=q) for k, (t, u, d, q) in SOURCES.items()]
    utilisees = {s for table in (DROITS, VALORISATIONS, OPERATIONS, MARCHE, ALGERIE, CHAINE, ctrl) for r in table for s in r["sources"]}
    manquantes = utilisees - set(SOURCES) | ({CHANGE["source"]} - set(SOURCES))
    if manquantes:
        raise SystemExit(f"sources inconnues : {sorted(manquantes)}")
    base = {
        "_notice": "Base Sport & médias (investissement dans le sport, droits de diffusion, chaînes). Chaque ligne cite ses sources (table sources). "
                   "Montants dans la devise d'origine puis convertis en euros (R1). Contrôles des chiffres : table controles_r3 (R3). "
                   "Classement des maillons selon R2 (définitions du radar des rentes : directe = ressource naturelle ; indirecte = rareté créée par une règle, une licence ou un monopole ; compétence) : table chaine_valeur.",
        "version": VERSION,
        "change": CHANGE,
        "droits": DROITS, "valorisations": VALORISATIONS, "operations": OPERATIONS, "marche": MARCHE,
        "algerie": ALGERIE, "chaine_valeur": CHAINE, "controles_r3": ctrl, "a_verifier": A_VERIFIER, "sources": sources,
    }
    (DATA / "sport_medias.json").write_text(json.dumps(base, ensure_ascii=False, indent=1), encoding="utf-8")
    out = DATA / "sport_medias"
    out.mkdir(exist_ok=True)
    for name in TABLES:
        rows = base[name]
        cols = list(dict.fromkeys(k for r in rows for k in r))
        with (out / f"{name}.csv").open("w", newline="", encoding="utf-8-sig") as f:
            w = csv.DictWriter(f, fieldnames=cols)
            w.writeheader()
            for r in rows:
                w.writerow({k: ("; ".join(v) if isinstance(v, list) else v) for k, v in r.items()})
    n = sum(len(base[t]) for t in TABLES if t != "sources")
    print(f"sport_medias.json : {n} lignes, {len(sources)} sources, {len(A_VERIFIER)} points à vérifier")
    for c in ctrl:
        print(f"  R3 {c['id']}: {c['resultat']} → {c['verdict']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
