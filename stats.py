"""By the Numbers: charts built only from figures printed on the publisher's own page.

Source check (our rule): every number below was read on the page it links to, on AS_OF.
A figure we worked out ourselves (a remainder, for example) is labelled "our arithmetic".
Nothing is estimated, projected or rounded by us. Edit the constants, then rebuild.
"""
import html
import topics
import canada_map

e = html.escape
AS_OF = "December 12, 2026"

STATCAN = "https://www150.statcan.gc.ca/n1/daily-quotidien/261009/dq261009d-eng.htm"
STATCAN_TABLE = "https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=2110006601"
BD = "https://broadcastdialogue.com/canadian-production-hits-10-17b-driven-by-foreign-services-telefilm-report/"

QC, BC, REST, INK2 = "#2f6fd0", "#0a8a6a", "#9aa1ad", "#d52b1e"

CSS = """<style>
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px;margin:16px 0}
.kpi{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:14px 16px}
.kpi b{display:block;font-size:30px;line-height:1.1;letter-spacing:-.02em}.kpi span{color:var(--mute);font-size:13px}
.kpi.dn b{color:var(--red)}.kpi.up b{color:#0a8a6a}
.fig{margin:0}.fig figcaption{color:var(--mute);font-size:13.5px;margin-top:8px}
.pies{display:flex;gap:22px;flex-wrap:wrap;justify-content:center;margin:8px 0}.pie{text-align:center;font-size:14px}
.pie svg{width:170px;height:170px;display:block;margin:0 auto 4px}.pie .yr{font-weight:800;font-size:17px}
.donut-bg{stroke:var(--line)}.dtxt{fill:var(--ink);font:800 6.4px ui-sans-serif,sans-serif;text-anchor:middle}.dsub{fill:var(--mute);font:4px ui-sans-serif,sans-serif;text-anchor:middle}
.leg{display:flex;gap:14px;flex-wrap:wrap;justify-content:center;font-size:13.5px;margin:6px 0}.leg i{display:inline-block;width:12px;height:12px;border-radius:3px;margin-right:6px;vertical-align:-1px}
.bar{margin:10px 0}.bar .lb{display:flex;justify-content:space-between;font-size:14px;margin-bottom:3px}.bar .lb b{font-variant-numeric:tabular-nums}
.track{height:18px;background:var(--chip);border-radius:9px;overflow:hidden;display:flex}.track>span{display:block;height:100%}
.dv{display:grid;grid-template-columns:1fr 1fr;gap:0;align-items:center;margin:8px 0}.dv .neg,.dv .pos{height:22px;display:flex;align-items:center;font-size:13.5px;font-weight:700}
.dv .neg{justify-content:flex-end}.dv .neg span{display:block;height:22px;background:#d52b1e;border-radius:6px 0 0 6px}.dv .pos span{display:block;height:22px;background:#0a8a6a;border-radius:0 6px 6px 0}
.dv .t{grid-column:1 / -1;font-size:14px;margin:8px 0 2px}.dv .v{padding:0 8px}
.src li{margin:4px 0}table.dt{border-collapse:collapse;width:100%;font-size:14px;margin-top:8px}table.dt td,table.dt th{border-bottom:1px solid var(--line);padding:6px 8px;text-align:left}
details.raw summary{cursor:pointer;color:var(--mute);font-size:13.5px}
.chk{border-left:4px solid #0a8a6a}
</style>"""


def donut(parts, centre, sub, label):
    """parts: [(value, color)] summing to 100. Circumference is 100 so a value is its own dash length."""
    r = 15.915
    off, segs = 25.0, ""
    for v, c in parts:
        segs += (f'<circle cx="21" cy="21" r="{r}" fill="none" stroke="{c}" stroke-width="7" '
                 f'stroke-dasharray="{v:.2f} {100 - v:.2f}" stroke-dashoffset="{off:.2f}"/>')
        off -= v
    return (f'<svg viewBox="0 0 42 42" role="img" aria-label="{e(label)}"><circle class="donut-bg" cx="21" cy="21" r="{r}" fill="none" stroke-width="7"/>{segs}'
            f'<text class="dtxt" x="21" y="22.4">{e(centre)}</text><text class="dsub" x="21" y="27.4">{e(sub)}</text></svg>')


def legend(items):
    return '<div class="leg">' + "".join(f'<span><i style="background:{c}"></i>{e(t)}</span>' for t, c in items) + '</div>'


def bar(label, value_txt, parts):
    segs = "".join(f'<span style="width:{w:.1f}%;background:{c}" title="{e(t)}"></span>' for w, c, t in parts)
    return f'<div class="bar"><div class="lb"><span>{e(label)}</span><b>{e(value_txt)}</b></div><div class="track">{segs}</div></div>'


def src(txt, url, extra=""):
    return f'<p class="note">Source: <a href="{e(url)}" target="_blank" rel="noopener">{e(txt)}</a>{extra}</p>'


def section_post():
    two = (f'<div class="pies"><div class="pie"><div class="yr">2023</div>'
           + donut([(49.0, QC), (28.7, BC), (22.3, REST)], "Record", "year, 2023", "2023 share of national post revenue: Quebec 49.0, British Columbia 28.7, all others 22.3")
           + '</div><div class="pie"><div class="yr">2025</div>'
           + donut([(40.7, QC), (36.8, BC), (22.5, REST)], "$2.4B", "StatCan", "2025 share of national post revenue: Quebec 40.7, British Columbia 36.8, all others 22.5")
           + '</div></div>'
           + legend([("Quebec 49.0% → 40.7%", QC), ("British Columbia 28.7% → 36.8%", BC), ("All other provinces and territories 22.3% → 22.5%", REST)]))
    return (
        '<h2>🍁 Who does Canada\'s post work</h2>'
        '<div class="box"><figure class="fig"><h3>🥧 Share of national post-production revenue</h3>' + two +
        '<figcaption>Quebec still leads, but its share is its lowest since 2017. British Columbia gained most. '
        'The grey slice is what remains after Quebec and B.C. (our arithmetic: 100 minus the two); StatCan\'s page does not break it out.</figcaption></figure>'
        + src("Statistics Canada, The Daily, Oct. 9, 2026", STATCAN) + '</div>'
        '<div class="box"><figure class="fig"><h3>📉 Change in revenue, 2023 to 2025</h3>'
        '<div class="dv"><div class="t">Quebec: down 29.0%, <b>−$401.1 million</b></div><div class="neg"><span style="width:100%"></span></div><div class="pos"></div>'
        '<div class="t">British Columbia: now $884.4 million, <b>+$76.7 million</b></div><div class="neg"></div><div class="pos"><span style="width:19.1%"></span></div></div>'
        '<figcaption>Bars are drawn to the same scale. The national total fell 14.7%, so the decline was concentrated in Quebec.</figcaption></figure>'
        + src("Statistics Canada, The Daily, Oct. 9, 2026", STATCAN) + '</div>')


def section_vfx():
    return (
        '<h2>✨ Visual Effects and animation</h2>'
        '<div class="box"><figure class="fig"><h3>Visual Effects and animation: share of national sales, 2025</h3>'
        + bar("British Columbia", "41.7%", [(41.7, BC, "British Columbia 41.7%"), (58.3, "transparent", "")])
        + bar("Quebec", "40.4% (was 51.0% in 2023)", [(40.4, QC, "Quebec 40.4%"), (59.6, "transparent", "")])
        + '<figcaption>British Columbia overtook Quebec as the leading province in this category. Its sales in the category grew 11.3% from 2023 to 2025. '
          'StatCan does not give B.C.\'s 2023 share on its page, so we do not show one.</figcaption></figure>'
        + src("Statistics Canada, The Daily, Oct. 9, 2026", STATCAN) + '</div>'
        '<div class="box"><figure class="fig"><h3>🛒 What the industry sells</h3>'
        + bar("Visual Effects and animation services", "77.5% of industry sales (75.9% in 2023)", [(77.5, INK2, "VFX and animation 77.5%")])
        + '<figcaption>It is still the largest sales category. Total industry sales fell 16.8% from 2023 to 2025; '
          'Visual Effects and animation services fell 15.0% and 3D Visual Effects and animation services fell 26.0%, together 81.7% of the decrease.</figcaption></figure>'
        + src("Statistics Canada, The Daily, Oct. 9, 2026", STATCAN) + '</div>')


def section_money():
    return (
        '<h2>💰 Where the money goes</h2>'
        '<div class="box"><figure class="fig"><h3>🧾 Operating expenses, 2025: $2.2 billion</h3>'
        + bar("Salaries, wages and benefits", "55.5%  ($1.2 billion, down 14.4% since 2023)", [(55.5, QC, "Salaries 55.5%")])
        + bar("Subcontracts", "11.2%", [(11.2, BC, "Subcontracts 11.2%")])
        + '<figcaption>The rest of the spending is not broken out on the page. Expenses fell 15.2% (−$403.5 million) from 2023, faster than revenue, so the operating profit margin rose from 6.0% to 6.7%.</figcaption></figure>'
        + src("Statistics Canada, The Daily, Oct. 9, 2026", STATCAN) + '</div>')


def section_production():
    return (
        '<h2>🎬 The production side, which feeds post</h2>'
        '<p>Post work follows shooting by months, so production figures show what may reach post rooms next. '
        'StatCan makes the same point: its production survey for 2025 is due in early 2027. '
        'These numbers were reported by Broadcast Dialogue from Telefilm Canada\'s 2025–26 annual report. The same figures are in the CMPA\'s Profile 2025, which covers the fiscal year April 2024 to March 2025. They are about production, not post.</p>'
        '<div class="box"><figure class="fig"><h3>Canadian production volume: $10.17 billion, up 4.6%</h3><div class="pies"><div class="pie">'
        + donut([(52, BC), (48, REST)], "52%", "foreign", "Foreign production and production services are 52 percent of total production volume")
        + '</div></div>'
        + legend([("Foreign production and production services 52% (up 9.5%)", BC), ("Everything else 48% (our arithmetic)", REST)])
        + '<figcaption>The rise came mainly from foreign production and services, following the resolution of U.S. labour strikes, with domestic broadcasters\' in-house spending up 5.4%.</figcaption></figure>'
        + src("Broadcast Dialogue, on Telefilm Canada's 2025–26 annual report", BD) + '</div>'
        '<div class="box"><figure class="fig"><h3>👷 Jobs, 2024/25</h3>'
        '<div class="dv"><div class="t">All film and TV jobs: 181,360, <b>−0.3%</b></div><div class="neg"><span style="width:3.6%"></span></div><div class="pos"></div>'
        '<div class="t">Canadian television production, <b>−6.6%</b></div><div class="neg"><span style="width:78.6%"></span></div><div class="pos"></div>'
        '<div class="t">Canadian feature film, <b>−8.4%</b></div><div class="neg"><span style="width:100%"></span></div><div class="pos"></div></div>'
        '<figcaption>Canadian feature films: 132 made, down from 147 (−10%), with volume down 3.2% to $460 million and the average English and French fiction feature budget up 9% to $3.5 million.</figcaption></figure>'
        + src("Broadcast Dialogue, on Telefilm Canada's 2025–26 annual report", BD) + '</div>'
        '<div class="box"><figure class="fig"><h3>🎬 Ontario, 2025: $2.7 billion and 35,268 jobs</h3>'
        '<div class="kpis"><div class="kpi"><b>$2.7B</b><span>💵 contribution to Ontario\'s economy</span></div>'
        '<div class="kpi"><b>35,268</b><span>👷 full-time-equivalent direct and spin-off jobs</span></div>'
        '<div class="kpi"><b>363</b><span>🎞️ productions (383 in 2024, 404 in 2023)</span></div></div>'
        + bar("Domestic production, $809 million", "30%", [(30, BC, "Domestic 30%"), (70, "transparent", "")])
        + bar("Foreign production, $1.89 billion", "up 15%", [(70, QC, "Foreign 70% (our arithmetic)"), (30, "transparent", "")])
        + '<figcaption>Ontario Creates says the industry grew 5.7% in 2025 but has not returned to pre-pandemic levels. Of the 363 projects, 272 were domestic and 91 foreign. '
          'Domestic work is 30% of spending in Ontario. Foreign projects fell in number while their spending rose 15%. The 70% bar is our arithmetic. These figures are Ontario Creates\' own and cover productions using its incentives and services.</figcaption></figure>'
        + src("Ontario Creates, Film and TV industry profile, September 2026", OC_PROFILE) + '</div>'
        '<div class="box"><figure class="fig"><h3>🏛️ CMPA Profile 2025: the same year, in its own words</h3>'
        '<div class="kpis"><div class="kpi"><b>$12B</b><span>💵 nearly, contribution to Canada\'s GDP</span></div>'
        '<div class="kpi dn"><b>−2.2%</b><span>🇨🇦 Canadian film and TV production, a second year of decline</span></div>'
        '<div class="kpi up"><b>+9.5%</b><span>🌎 foreign production in Canada</span></div></div>'
        '<figcaption>The CMPA covers the fiscal year April 2024 to March 2025. It calls foreign growth a partial rebound from the two Hollywood strikes of 2023.</figcaption></figure>'
        + src("CMPA, Profile 2025 news release, April 20, 2026", CMPA_PR) + '</div>'
        '<div class="box"><figure class="fig"><h3>🎞️ Canada Media Fund, 2025–26: record $1.93 billion in activity</h3>'
        '<div class="kpis"><div class="kpi"><b>$338.8M</b><span>💵 invested in 1,248 projects</span></div>'
        '<div class="kpi up"><b>$1.93B</b><span>🎬 in industry activity, a record</span></div>'
        '<div class="kpi"><b>~17,000</b><span>👷 full-time-equivalent jobs, the CMF says nearly</span></div></div>'
        '<figcaption>The CMF also put $6.7 million into 103 industry initiatives. These are the CMF\'s own figures for its fiscal year 2025–26 and cover television and interactive digital media.</figcaption></figure>'
        + src("Canada Media Fund, Ripple Effect annual report release, Sept. 28, 2026", CMF_PR) + '</div>'
        '<div class="box"><h3 style="margin-top:0">🎭 Canada\'s culture sector, first quarter of 2026</h3>'
        '<p>Statistics Canada reports that real GDP of the culture sector rose 0.6% in the first quarter of 2026, while employment fell 0.3% to 687,824 jobs. This covers all of culture, not only screen or post.</p>'
        + src("Statistics Canada, The Daily, July 7, 2026", STATCAN_NCI) + '</div>')


OC_PROFILE = "https://www.ontariocreates.ca/research/industry-profile/ip-filmtv"
STATCAN_NCI = "https://www150.statcan.gc.ca/n1/daily-quotidien/260707/dq260707d-eng.htm"
ESAC_PR = "https://finance.yahoo.com/news/canadas-video-game-industry-contributed-083000266.html"
ESAC_SITE = "https://videogamescanada.ca"
THR_GTA = "https://www.hollywoodreporter.com/business/business-news/gta-vi-day-one-sales-1236760139/"
CMPA_PR = "https://cmpa.ca/pressreleases/television-and-film-production-sector-creates-181000-jobs-for-canadians-in-2025"
CMF_PR = "https://cmf-fmc.ca/news/cmf-investments-spur-record-1-93b-in-activity-for-canadian-screen-sector-in-2025-2026-annual-report"
NUMERIS = "https://www.numeris.ca/resources/numeris-insights/the-year-in-canadian-media-what-audiences-watched-heard-and-streamed"


def section_audience():
    return (
        '<h2>📺 Where Canadians watch</h2>'
        '<p>This is audience data, not an industry statistic. It shows where finished work is seen, which matters for formats, delivery and deliverables.</p>'
        '<div class="box"><figure class="fig"><h3>▶️ Share of streaming viewing, 2025–26 broadcast year</h3>'
        + bar("YouTube, nationally", "35%", [(35, QC, "YouTube 35%")])
        + bar("Prime Video, fall", "15%", [(15, BC, "Prime Video fall 15%")])
        + bar("Prime Video, summer", "19%", [(19, BC, "Prime Video summer 19%")])
        + bar("Netflix, winter (its strongest season)", "11%", [(11, INK2, "Netflix winter 11%")])
        + '<figcaption>Social video (TikTok, Instagram Reels, Facebook Video and Snapchat) is nearly one-third of streaming in Quebec. '
          'YouTube is strongest in Ontario and Atlantic Canada, at around 37%. Numeris links the Netflix winter peak to the final season of Stranger Things.</figcaption></figure>'
        + src("Numeris, The Year in Canadian Media, Oct. 19, 2026", NUMERIS) + '</div>')


def section_games():
    tot = 34010
    prov = [("Quebec", 15220, QC), ("British Columbia", 10930, BC), ("Ontario", 6090, INK2)]
    bars = "".join(bar(n, f"{v:,}", [(v / tot * 100, c, f"{n} {v:,}"), (100 - v / tot * 100, "transparent", "")]) for n, v, c in prov)
    return (
        '<h2>🎮 Gaming: big money next door to post</h2>'
        '<p>Gaming uses the same skills as screen work: cinematics, VFX, animation, sound and Editors. These figures are from the gaming industry\'s own association, so read them as the industry\'s numbers.</p>'
        '<div class="kpis"><div class="kpi"><b>$5.1B</b><span>🏦 contribution to Canada\'s GDP, 2024</span></div>'
        '<div class="kpi"><b>34,010</b><span>👷 full-time-equivalent jobs</span></div>'
        '<div class="kpi"><b>821</b><span>🕹️ active video game studios</span></div>'
        '<div class="kpi"><b>$102,000</b><span>💼 average salary</span></div></div>'
        '<div class="box"><figure class="fig"><h3>🕹️ Gaming jobs by province (full-time equivalents)</h3>' + bars +
        '<figcaption>Bar length is each province\'s share of the 34,010 total (our arithmetic). The release does not break out the remaining jobs. '
        'The study, by Nordicity for the Entertainment Software Association of Canada (ESAC), also reports 86% of employees working full-time and an average age of 34.</figcaption></figure>'
        + src("ESAC economic impact study, released Jan. 28, 2025 (CNW)", ESAC_PR, ' · <a href="' + e(ESAC_SITE) + '" target="_blank" rel="noopener">Video Games Canada (ESAC)</a>') + '</div>'
        '<div class="box"><h3 style="margin-top:0">🎮 Rockstar says: GTA VI sold $3.79 billion on day one</h3>'
        '<p>Rockstar Games reported $3.79 billion in "day one retail sales" for <i>Grand Theft Auto VI</i> through Nov. 19, 2026, and 32.5 million units sold before release. '
        'It calls this the biggest entertainment launch in history. This is Rockstar\'s own internal estimate, it includes pre-sales, and it is one game\'s retail sales, so it is not comparable to the GDP figure above. '
        'We have not confirmed where any of the work was done.</p>'
        + src("The Hollywood Reporter, on Rockstar's announcement", THR_GTA) + '</div>')


def map_svg():
    P = canada_map.PATHS
    fills = {"BC": BC, "QC": QC, "ON": "#f1c4bf"}
    paths = "".join(f'<path d="{P[k]}" fill="{fills.get(k, REST)}" stroke="#fff" stroke-width="2" stroke-linejoin="round"/>'
                    for k, t in [("TERR", "Yukon, Northwest Territories and Nunavut: not broken out"), ("BC", "British Columbia: 36.8% of national post revenue, 2025"),
                                 ("AB", "Alberta: not broken out"), ("SK", "Saskatchewan: not broken out"), ("MB", "Manitoba: not broken out"),
                                 ("ON", "Ontario: $2.7 billion film and TV contribution, 2025 (not a post figure)"), ("QC", "Quebec: 40.7% of national post revenue, 2025"),
                                 ("ATL", "Atlantic Canada: not broken out")])
    t = lambda x, y, txt, size, wt=800, fill="#fff", anchor="middle": (
        f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{wt}" fill="{fill}" font-family="ui-sans-serif,system-ui,sans-serif" paint-order="stroke" stroke="rgba(0,0,0,.35)" stroke-width="3">{e(txt)}</text>')
    lab = (t(97, 500, "B.C.", 30) + t(97, 536, "36.8%", 30)
           + t(690, 545, "Quebec", 34) + t(690, 590, "40.7%", 44)
           + t(530, 640, "Ontario", 32, 800, "#6b1710") + t(530, 674, "$2.7B film & TV", 22, 700, "#6b1710")
           + t(197, 560, "AB", 24, 700) + t(305, 590, "SK", 24, 700) + t(402, 590, "MB", 24, 700)
           + t(275, 330, "Yukon, N.W.T., Nunavut", 26, 700) + t(905, 700, "Atlantic", 22, 800))
    hatch = '<defs><pattern id="onhatch" width="14" height="14" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="14" height="14" fill="#f4d6d3"/><rect width="6" height="14" fill="#d52b1e"/></pattern></defs>'
    return (f'<svg class="cmap" viewBox="0 0 {canada_map.VIEW[2]} {canada_map.VIEW[3]}" role="img" '
            'aria-label="Map of Canada. Quebec has 40.7 percent of national post-production revenue, British Columbia 36.8 percent. All other provinces and territories share 22.5 percent. Ontario is shown with its 2.7 billion dollar film and television figure, which is not a post figure.">'
            + hatch + paths + lab + '</svg>')


def section_map():
    return (
        '<style>.cmap{width:100%;height:auto;display:block;max-width:820px;margin:6px auto}</style>'
        '<h2>🇨🇦 Canadian numbers, for Canadian post</h2>'
        '<div class="box"><figure class="fig"><h3>🗺️ Where Canada\'s Post Production revenue sits, 2025</h3>' + map_svg()
        + legend([("Quebec 40.7%", QC), ("British Columbia 36.8%", BC), ("All other provinces and territories 22.5% together", REST), ("Ontario: a film and TV figure, not post", "#f1c4bf")])
        + '<figcaption>Statistics Canada names only Quebec and British Columbia on its page, so the other provinces and the territories are grey. '
          'Together they hold 22.5% (our arithmetic: 100 minus the two). Ontario is shaded pink because its $2.7 billion and 35,268 jobs come from Ontario Creates and measure all film and TV in the province, not post alone.</figcaption></figure>'
        + src("Statistics Canada, The Daily, Oct. 9, 2026", STATCAN, ' · <a href="' + e(OC_PROFILE) + '" target="_blank" rel="noopener">Ontario Creates, September 2026</a>') + '</div>')



def kpis():
    return ('<div class="kpis">'
            '<div class="kpi"><b>$2.4B</b><span>💵 Post Production revenue, 2025</span></div>'
            '<div class="kpi dn"><b>−14.7%</b><span>📉 vs the 2023 record</span></div>'
            '<div class="kpi up"><b>+18.7%</b><span>📈 vs 2019, before the pandemic</span></div>'
            '<div class="kpi"><b>6.7%</b><span>🧮 operating profit margin (6.0% in 2023)</span></div></div>')


def section_where():
    rows = [
        ("CMPA Profile (annual report)", "https://cmpa.ca/profile", "The yearly economic report on the screen production industry across Canada: production volume, GDP and jobs."),
        ("Statistics Canada, Table 21-10-0066-01", STATCAN_TABLE, "Summary statistics for the post industry, published every two years. This is the table behind our charts on Post Production revenue."),
        ("Statistics Canada, Table 21-10-0077-01", "https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=2110007701", "Post industry sales by type of revenue, every two years. Last released Oct. 9, 2026."),
        ("Canada Media Fund, annual reports", "https://cmf-fmc.ca/about-us/annual-reports/", "Every annual report back to 2010-11, including the 2025-26 Ripple Effect."),
        ("Telefilm Canada, annual reports", "https://telefilm.ca/en/corporate/annual-reports", "Annual reports back to 1998-99, including 2025-26."),
        ("Creative BC, Research + Reports", "https://creativebc.com/research-reports/", "British Columbia: annual impact reports, economic results (CIERA), motion picture tax credit reports and industry research."),
        ("Ontario Creates, industry profile of film and TV", OC_PROFILE, "Ontario: spending, projects, domestic and foreign split. Current as of Sept. 9, 2026."),
        ("OCCQ, Profil de l\'industrie audiovisuelle au Québec", "https://statistique.quebec.ca/en/fichier/profil-industrie-audiovisuelle-quebec-edition-2025.pdf", "Quebec, in French. The 2025 edition is linked; the 2026 edition came out June 10, 2026, according to the AQPM."),
    ]
    schools = [
        ("Statistics Canada, graduate labour market outcome indicators", "https://www150.statcan.gc.ca/n1/pub/37-20-0001/372000012026001-eng.htm", "Median employment income of college and university graduates two, five and ten years after graduation, by field of study. Updated June 24, 2026."),
        ("Ontario, career college key performance indicators", "https://data.ontario.ca/en/dataset/private-career-colleges-pcc-key-performance-indicators", "Ontario private career colleges report graduation rate, graduate employment rate and employment rate in the field of study, plus satisfaction and loan default rates."),
        ("Ontario Universities, Graduate Survey", "https://ontariosuniversities.ca/wp-content/uploads/2024/08/Graduate-Survey-2024.pdf", "Employment rates, average salaries, and how well work matches the program, six months and two years after graduation."),
        ("BC Student Outcomes, data viewer notes", "https://catalogue.data.gov.bc.ca/dataset/90ceae93-f796-4198-8867-bc5e599babde/resource/844884a3-9c87-4ef0-885b-c0d49c4bccba/download/bc-student-outcomes-program-data-viewer-file-notes.pdf", "British Columbia: the data viewer shows results by institution, program area and program, including employment rate and median wage."),
        ("MPHEC, Graduate Outcomes Survey", "https://www.mphec.ca/research/graduatefollowupsurveys.aspx", "Maritime university bachelor graduates, surveyed two years after graduation, with one cohort surveyed again at six years, on earnings, work and further study."),
    ]
    lis2 = "".join('<li><a href="' + e(u) + '" target="_blank" rel="noopener">' + e(t) + '</a> · <span>' + e(d) + '</span></li>' for t, u, d in schools)
    lis = "".join('<li><a href="' + e(u) + '" target="_blank" rel="noopener">' + e(t) + '</a> · <span>' + e(d) + '</span></li>' for t, u, d in rows)
    return ('<h2>🧭 Where the numbers live</h2><div class="box"><p style="margin-top:0">If you want to check our figures or go deeper, these are the primary sources. Each link was opened and read on ' + e(AS_OF) + '. '
            'The CMPA Profile groups the smaller provinces and territories into regional totals, so the provincial agencies give sharper local numbers.</p><ul class="src">' + lis + '</ul><h3>🎓 Schools and where graduates end up</h3><p>No single database follows every film school graduate to an employer. These surveys cover graduates by province and field of study, not by school name, except where the college or program is listed.</p><ul class="src">' + lis2 + '</ul></div>')


def method():
    return ('<h2>✅ How we check these</h2><div class="box chk"><p style="margin:0 0 8px">We publish a figure only if we read it on the publisher\'s own page, and the page is linked beside it. '
            'We do not estimate, project or round. When we work something out ourselves, such as a remainder, the chart says "our arithmetic". '
            'When a page leaves something out, we leave it out too. ' 'Figures were read on ' + e(AS_OF) + '.</p>'
            '<p class="note" style="margin:0">The post-production numbers are Statistics Canada\'s biennial survey, with 2021 and 2023 data revised. The next post release is scheduled for fall 2028. '
            'Spot an error? Email <a href="mailto:postproductioncanada@gmail.com?subject=Stats">postproductioncanada@gmail.com</a> with the page that shows it.</p></div>'
            '<p class="note" style="margin:10px 0 0">Funding and tax credit changes are logged in the <a href="funding.html">What changed box on our Funding page</a>.</p>'
            '<h2>📚 Sources</h2><ul class="src">'
            '<li><a href="' + e(STATCAN) + '" target="_blank" rel="noopener">Film, television and video post-production, 2025</a> · Statistics Canada, The Daily, released Oct. 9, 2026</li>'
            '<li><a href="' + e(STATCAN_TABLE) + '" target="_blank" rel="noopener">Table 21-10-0066-01</a> · Statistics Canada (the full data behind the release)</li>'
            '<li><a href="' + e(OC_PROFILE) + '" target="_blank" rel="noopener">Film &amp; TV industry profile</a> · Ontario Creates, September 2026</li>'
            '<li><a href="' + e(STATCAN_NCI) + '" target="_blank" rel="noopener">National culture indicators, fourth quarter 2025 and first quarter 2026</a> · Statistics Canada, The Daily, July 7, 2026</li>'
            '<li><a href="' + e(CMPA_PR) + '" target="_blank" rel="noopener">Television and film production sector creates 181,000 jobs for Canadians in 2025</a> · CMPA, April 20, 2026</li>'
            '<li><a href="' + e(CMF_PR) + '" target="_blank" rel="noopener">CMF investments spur record $1.93B in activity</a> · Canada Media Fund, Sept. 28, 2026</li>'
            '<li><a href="' + e(NUMERIS) + '" target="_blank" rel="noopener">The Year in Canadian Media: What Audiences Watched, Heard and Streamed</a> · Numeris, Oct. 19, 2026</li>'
            '<li><a href="' + e(ESAC_PR) + '" target="_blank" rel="noopener">Canada\'s Video Game Industry contributed $5.1 billion to GDP in 2024</a> · ESAC, via CNW, Jan. 28, 2025</li>'
            '<li><a href="' + e(THR_GTA) + '" target="_blank" rel="noopener">\'GTA VI\' Generates $3.79 Billion in "Day One" Sales</a> · The Hollywood Reporter</li>'
            '<li><a href="' + e(BD) + '" target="_blank" rel="noopener">Canadian production hits $10.17B driven by foreign services: Telefilm report</a> · Broadcast Dialogue, by Connie Thiessen</li></ul>')


def render(leaf, favicon, updated):
    body = (CSS + kpis()
            + '<p>Canada\'s post-production industry earned $2.4 billion in 2025. That is down from a record 2023 but still well above 2019. '
              'The change was uneven: British Columbia gained while Quebec fell. Every chart below comes from Statistics Canada or Telefilm Canada\'s own reporting.</p>'
            + section_map() + section_post() + section_vfx() + section_money() + section_production() + section_audience() + section_games() + section_where() + method())
    return topics._page(leaf, favicon, updated, "By the Numbers",
                        "Charts of Canadian post-production revenue, provinces, Visual Effects and production, from Statistics Canada and Telefilm Canada.",
                        "📊 By the Numbers", "Canada's post industry in charts, from Statistics Canada and Telefilm Canada.", body,
                        "Charts are drawn by us from the figures on the linked pages.")


def teaser():
    """Strip for the home page: big headline numbers, a chart, and a big link to all of them."""
    pies = ('<div class="pies big"><div class="pie"><div class="yr">2023</div>'
            + donut([(49.0, QC), (28.7, BC), (22.3, REST)], "Record", "year, 2023", "2023 share of national post revenue: Quebec 49.0, British Columbia 28.7, all others 22.3")
            + '</div><div class="pie"><div class="yr">2025</div>'
            + donut([(40.7, QC), (36.8, BC), (22.5, REST)], "$2.4B", "StatCan", "2025 share of national post revenue: Quebec 40.7, British Columbia 36.8, all others 22.5")
            + '</div></div>'
            + legend([("Quebec 49.0% → 40.7%", QC), ("British Columbia 28.7% → 36.8%", BC), ("All other provinces and territories 22.3% → 22.5%", REST)]))
    return (CSS + '<style>.bigbtn{display:block;text-align:center;font-size:18px;font-weight:800;padding:16px 20px;border-radius:14px;background:var(--ink);color:var(--bg);text-decoration:none;margin:6px 0 4px}.bigbtn:hover{opacity:.88}'
            '.kpis.xl{grid-template-columns:repeat(2,1fr)}.kpis.xl .kpi b{font-size:34px}.kpis.xl .kpi span{font-size:13px}@media (min-width:760px){.kpis.xl{grid-template-columns:repeat(5,1fr)}}'
            '.pies.big .pie svg{width:230px;height:230px}.pies.big .yr{font-size:20px}.hs3{margin:18px 0 4px;font-size:15px}</style>'
            '<section class="picks"><h2>📊 By the numbers</h2>'
            '<div class="kpis xl" style="margin:8px 0">'
            '<div class="kpi"><b>$2.4B</b><span>💵 Post Production revenue in 2025, Statistics Canada</span></div>'
            '<div class="kpi dn"><b>−14.7%</b><span>📉 since the 2023 record</span></div>'
            '<div class="kpi up"><b>+18.7%</b><span>📈 vs 2019, before the pandemic</span></div>'
            '<div class="kpi"><b>6.7%</b><span>🧮 operating profit margin (6.0% in 2023)</span></div>'
            '<div class="kpi"><b>41.7%</b><span>of Visual Effects and animation sales now in B.C., ahead of Quebec at 40.4%</span></div>'
            '<div class="kpi"><b>$10.17B</b><span>🎬 Canadian film and TV production volume, up 4.6%</span></div>'
            '<div class="kpi dn"><b>181,360</b><span>👷 film and TV jobs in 2024/25, down 0.3%</span></div>'
            '<div class="kpi"><b>35,268</b><span>🍁 Ontario film and TV jobs in 2025, with $2.7B for its economy</span></div>'
            '<div class="kpi"><b>363</b><span>🎞️ Ontario productions in 2025 (383 in 2024)</span></div>'
            '<div class="kpi"><b>$5.1B</b><span>🎮 video games contribution to Canada\'s GDP in 2024, industry association study</span></div></div>'
            '<style>.cmap{width:100%;height:auto;display:block;max-width:640px;margin:6px auto}</style>'
            '<h3 class="hs3">🇨🇦 Canadian numbers, for Canadian post: where the revenue sits, 2025</h3>' + map_svg()
            + legend([("Quebec 40.7%", QC), ("British Columbia 36.8%", BC), ("All other provinces and territories 22.5% together", REST), ("Ontario: a film and TV figure, not post", "#f1c4bf")]) +
            '<h3 class="hs3">🥧 Who does Canada\'s post work: share of national revenue</h3>' + pies +
            '<a class="bigbtn" href="stats.html">📊 See all the numbers and charts →</a>'
            '<p class="note" style="margin:6px 0 0">Every figure is read from the publisher\'s own page and linked there.</p></section>')