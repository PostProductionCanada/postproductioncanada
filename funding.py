"""Builds the 'Funding and Tax Credits' page.

Federal funding figures come from Canadian Heritage's Nov 8, 2026 backgrounder and a Canadian Press
story on Yahoo. Tax credit tables are shared with statuspage.py so there is one place to update them.
"""
import html
import statuspage as sp
import agencies

e = html.escape

BACKGROUNDER = ("https://www.canada.ca/en/canadian-heritage/news/2026/11/budget-2026-masters-of-our-destiny--backgrounder-"
                "administration-and-implementation-of-600-million-targeted-support-for-canadas-audio-and-audiovisua.html")
CP_YAHOO = "https://ca.finance.yahoo.com/news/ottawa-outlines-details-600m-cancon-184040035.html"
POLICY_OPTIONS = "https://policyoptions.irpp.org/2026/11/canadian-content-funding"
PLAYBACK_OCT = "https://playbackonline.ca/2026/10/05/cmpa-expands-board-ahead-of-advocacy-push-in-ottawa"
GEIST_NOV = ("https://www.michaelgeist.ca/2026/11/back-of-the-napkin-cultural-policy-the-governments-600-million-streaming-plan-"
             "copies-the-crtc-decision-it-killed-at-more-than-double-the-cost")
WIDC_PR = "https://gat.ca/portfolio/vancouver-filmmaker-yuqi-kang-wins-2026-widc-feature-film-award"
FILMONTARIO_FES = "https://www.filmontario.ca/filmontario-statement-on-the-fall-economic-statement"
CMF_SITE = "https://cmf-fmc.ca/"
TELEFILM_SITE = "https://telefilm.ca/en"
CCC_RELEASE = ("https://www.canada.ca/en/canadian-heritage/news/2026/11/government-of-canada-launches-consultations-on-the-canada-creative-credit-"
               "to-support-artists-and-creators-foster-artistic-production-and-encourage-.html")
CCC_GUIDE = "https://www.canada.ca/en/canadian-heritage/corporate/public-consultations/creative-credit/discussion-guide.html"
MEDIAPOLICY_CCC = "https://mediapolicy.ca/2026/11/30/new-kid-on-the-block-the-canada-creative-credit/"
US_DEADLINE = "https://deadline.com/2026/11/trump-says-working-on-legislation-bring-back-film-tv-us-1237235220/"
CCC_PAGE = "https://www.canada.ca/en/canadian-heritage/corporate/public-consultations/creative-credit.html"
BUDGET_CH4 = "https://budget.canada.ca/2026/report-rapport/chap4-en.html"
PMD_FIN = "https://www.canada.ca/en/department-finance/news/2026/09/government-of-canada-introduces-new-productivity-mega-deduction-to-boost-canadas-advantage-as-the-most-competitive-g7-country-for-new-business-inve.html"
PMD_PM = "https://www.pm.gc.ca/en/news/news-releases/2026/09/15/prime-minister-carney-introduces-new-productivity-mega-deduction"
US_BILL = "https://www.congress.gov/bill/119th-congress/house-bill/10582/text"
US_THR = "https://www.hollywoodreporter.com/business/business-news/congress-race-to-pass-a-massive-film-and-tv-tax-incentive-1236765612/"
US_TPC = "https://taxpolicycenter.org/taxvox/should-federal-taxpayers-subsidize-hollywood-lessons-state-film-tax-credits"

# (recipient, what the backgrounder says it will do, amount as printed)
ALLOC = [
    ("Canada Media Fund", "Will rapidly deploy the new money through enhancements to existing programs and new initiatives across the industry's value chain, from training to creation, production, promotion and business development. Priority areas include francophone programming, children and youth content, interactive digital media, and distribution and export.", "$213.4M"),
    ("Independent production, news and radio funds", "Certified independent production funds ($44M), the Independent Local News Fund ($80M), the Commercial Radio News Fund ($11.5M), the Community Radio Fund ($7.5M) and services of exceptional importance such as CPAC, APTN and TV5 Québec Canada ($42.1M).", "$185.1M"),
    ("Telefilm Canada", "Supports the sustainability and growth of the audiovisual industry and the international reach of Canadian and Indigenous feature films, with an audience-driven approach.", "$68.5M"),
    ("Canada Music Fund", "Production and promotion of Canadian and Indigenous music, through FACTOR, Musicaction and three new recipients.", "$67M"),
    ("Indigenous Screen Office", "Supports the Indigenous audiovisual sector and the production, promotion and discoverability of Indigenous audiovisual content.", "$51M"),
    ("Northern Aboriginal Broadcasting", "Culturally relevant Indigenous radio and television content.", "$10M"),
    ("Canada History Fund", "Audiovisual programming and related costs.", "Up to $5M"),
]

# What changed: newest first. Add a line only after reading the page it links to, and only if it bears on post, Visual Effects or animation.
# (date as shown, what happened, link label, url)
CHANGES = [
    ("Dec 3, 2026.", "Women In the Director's Chair announced the 2026 WIDC Feature Film Award, valued at $250,000 in in-kind production and post services, for a Vancouver filmmaker's feature. Supporters of the award named in the release include Company3 Vancouver, Noodle Factory Post, Elemental Post, Safe & Sound Post, Distillery VFX, Tryptic VFX and Rocket Science VFX.", "WIDC press release (GAT PR)", WIDC_PR),
    ("Dec 2, 2026.", "The Hollywood Reporter says a U.S. federal film and TV tax credit bill still needs a legislative vehicle before Congress wraps up on Dec. 17 and 18. It is a U.S. proposal, not law, and its Visual Effects and post rules count only work done in the U.S.", "The Hollywood Reporter", US_THR),
    ("Nov 27, 2026.", "Canadian Heritage launched consultations on the Canada Creative Credit, a proposed tax credit for artists on up to $45,000 of qualifying income. The online questionnaire is open until January 15, 2027.", "Canadian Heritage news release", CCC_RELEASE),
    ("Nov 24, 2026.", "Policy Options published an analysis of the $600 million. It reports the minister's position that investment will be adjusted once the new CRTC rules are final, and its author says the full amount may not last.", "Policy Options", POLICY_OPTIONS),
    ("Nov 8, 2026.", "Canadian Heritage published how the $600 million is divided: seven recipients, led by $213.4M for the Canada Media Fund.", "Canadian Heritage backgrounder", BACKGROUNDER),
    ("Oct 29, 2026.", "Ontario's Fall Economic Statement proposed moving eligibility for the OCASE tax credit, the 18% credit for computer animation and special effects, solely to film and television producers. FilmOntario says the final wording and details will not be available until the 2027 Budget. If you work at an Ontario Visual Effects, animation or post house, watch that Budget.", "FilmOntario statement", FILMONTARIO_FES),
    ("Sep 15, 2026.", "The federal government proposed the Productivity Mega Deduction: an immediate write-off of the full cost of most depreciable equipment, including computers and software, bought on or after Sept 15, 2026. It is a proposal, not law.", "Department of Finance backgrounder", PMD_FIN),
]


def changes_box():
    rows = "".join(f'<li><b>{e(d)}</b> {e(t)} (' + lk(l, u) + ')</li>' for d, t, l, u in CHANGES)
    return ('<div class="box" id="changes"><h2 style="margin-top:0">🔔 What changed</h2>'
            '<p class="note">Funding and tax credit changes that matter to post, Visual Effects and animation, newest first. Each line links to the page we read.</p>'
            '<ul>' + rows + '</ul></div>')


def alloc_rows():
    return "".join(f'<tr><th scope="row">{e(r)}</th><td>{e(d)}</td><td style="white-space:nowrap"><b>{e(a)}</b></td></tr>' for r, d, a in ALLOC)


def lk(t, u):
    return f'<a href="{e(u)}" target="_blank" rel="noopener">{e(t)}</a>'


def money_section():
    return (
        '<h2>The $600 million: who gets what</h2>'
        '<p>On November 8, 2026, after Budget 2026, Culture Minister Marc Miller announced how the $600 million for Canada\'s audio and audiovisual sectors will be handed out. '
        'The government says the money is meant to provide stability while longer-term policy, regulatory and market conditions evolve. '
        'The list below is Canadian Heritage\'s own, in the order of the size of each share.</p>'
        '<div class="tw"><table><thead><tr><th>Recipient</th><th>What the government says it is for</th><th>Amount</th></tr></thead><tbody>'
        + alloc_rows() + '</tbody></table></div>'
        '<p class="note" style="margin-top:10px">Source: ' + lk("Canadian Heritage backgrounder, Nov 8, 2026", BACKGROUNDER) + '. The seven amounts add up to the $600 million total it prints for 2026-2027.</p>'
        '<div class="box warn"><h3>What is not settled</h3>'
        '<ul>'
        '<li><b>How long it lasts.</b> In June the government said it would provide $600 million in annual funding to replace payments from big streamers that the CRTC ordered under the Online Streaming Act. '
        'The Canadian Press reports the federal budget included only one year of the enhanced funding, and a government spokesperson said future amounts could vary once the new CRTC rules are final. (' + lk("Canadian Press, via Yahoo", CP_YAHOO) + ')</li>'
        '<li><b>What an analyst says.</b> Policy Options (Nov 24) reports the minister\'s position that, "once the new CRTC rules are finalized, the level of government investment will be adjusted as appropriate." '
        'Its author writes that the whole $600 million will not last, because it could be reduced by the amount streamers are required to reinvest in Canadian programming. (' + lk("Policy Options", POLICY_OPTIONS) + ')</li>'
        '<li><b>Where the streamer payments stand.</b> Playback reported in October that the CRTC\'s 5% base contribution decision was still before the Federal Court of Appeal, and that in July reports surfaced that the government intends to replace those payments with public funding. (' + lk("Playback", PLAYBACK_OCT) + ') '
        'Michael Geist wrote in November that the policy direction the Department of Justice told the court in July would be published in the Canada Gazette "in the coming weeks" had still not appeared. (' + lk("Michael Geist", GEIST_NOV) + ') '
        'As of December 4 we have not found a court decision or a published direction.</li>'
        '<li><b>What it means for post.</b> The backgrounder does not name post-production. Most of the money goes to funds that pay for production and promotion, so the effect on post work will depend on how each fund writes its new programs. We have not seen those details yet.</li>'
        '<li><b>Telefilm.</b> We have not found a Telefilm page that explains how it will use its share of the new money. We will add details here once Telefilm publishes them.</li>'
        '</ul></div>'
        '<h3>Where to watch for the programs</h3>'
        '<ul><li>' + lk("Canada Media Fund", CMF_SITE) + '</li><li>' + lk("Telefilm Canada", TELEFILM_SITE) + '</li></ul>'
    )


def creative_credit_section():
    return (
        '<h2 id="creative-credit">The Canada Creative Credit: proposed tax relief for self-employed artists</h2>'
        '<p>Most of the credits on this page go to production companies. This one is different: it is a proposed tax credit for individual artists, and the government is asking for input now.</p>'
        '<ul>'
        '<li><b>What is proposed.</b> Budget 2026 says the credit is expected to be a non-refundable personal income tax credit that, combined with the Basic Personal Amount, '
        'would provide tax recognition on up to $45,000 of annual qualifying net business income derived from original and creative artistic works. (' + lk("Budget 2026, chapter 4", BUDGET_CH4) + ')</li>'
        '<li><b>When we will know more.</b> The budget announces the government\'s intention to consult, and says details will be announced in the Spring Economic Update 2027.</li>'
        '<li><b>Have your say.</b> Canadian Heritage launched consultations on November 27, 2026. They run until January 2027, with in-person and virtual roundtables and an online questionnaire that is open until January 15, 2027. '
        'Artists, organizations representing artists and the Canadian public are invited to take part. (' + lk("Canadian Heritage news release", CCC_RELEASE) + ') '
        + lk("Consultation page", CCC_PAGE) + '</li>'
        '<li><b>Employed artists.</b> The same news release lists removing the $1,000 cap on deductible work expenses for employed artists among Budget 2026\'s measures.</li>'
        '<li><b>How it compares.</b> Howard Law, a retired Unifor media-sector director, writes that Québec has had an artist tax deduction for copyright income for fifty years, and that its law names the making of films, sound recording and dubbing among the covered fields. Ireland exempts artist earnings up to €50,000 but limits it to writers, composers and fine-arts creators judged on artistic merit; the Canadian proposal has no merit test so far. He also says the tax savings would max out at about $4,000 per artist. This is commentary, not a government estimate. (' + lk("MediaPolicy.ca, Nov 30", MEDIAPOLICY_CCC) + ')</li>'
        '</ul>'
        '<div class="box warn"><h3>What is not settled for post</h3>'
        '<p>The government has not said which kinds of work will count. The budget wording is "net business income", which is self-employed income, and how "original and creative artistic works" will be defined is open: '
        'the first question in the discussion guide asks who should be eligible and how they should be identified. Nothing we have read says whether Editors, colourists, sound editors or Visual Effects artists will be covered. ('
        + lk("Discussion guide", CCC_GUIDE) + ')</p></div>'
    )


def mega_deduction_section():
    return (
        '<h2 id="mega-deduction">The Productivity Mega Deduction: writing off gear in the year you buy it</h2>'
        '<p>This is a proposed change to business tax, not a screen program, but it bears on anyone who buys their own workstation, storage or software.</p>'
        '<ul>'
        '<li><b>What is proposed.</b> Normally the cost of equipment is deducted a slice at a time over several years. The Department of Finance proposes that most depreciable property be fully deducted in the year it becomes available for use, permanently, '
        'if it was acquired on or after September 15, 2026. (' + lk("Department of Finance backgrounder", PMD_FIN) + ')</li>'
        '<li><b>What the government says is covered.</b> The Prime Minister\'s release lists software and computer equipment among the assets. Finance says all capital property under the capital cost allowance rules is eligible, except listed items such as certain buildings, licences and goodwill, and certain vehicles. (' + lk("Prime Minister's release", PMD_PM) + ')</li>'
        '<li><b>Used gear.</b> Used property qualifies only if neither you nor anyone you are not at arm\'s length with owned it before, and it was not transferred to you on a tax-deferred rollover.</li>'
        '<li><b>Status.</b> It is draft legislation. Finance has published draft proposals, but Parliament has not passed it.</li>'
        '</ul>'
        '<div class="box warn"><h3>What is not settled for freelancers</h3>'
        '<p>Nothing we have read names editing workstations, colour monitors or other post gear. Finance also says rules would limit the ability of individuals, and partnerships with individual members, to create or increase a loss with the deduction. '
        'It does not spell out what that means for a self-employed Editor. Talk to an accountant before you plan a purchase around it.</p></div>'
    )


def us_credit_section():
    return (
        '<h2 id="us-credit">A U.S. federal film and TV tax credit is before Congress</h2>'
        '<p>Canadian post, Visual Effects and animation people often work on U.S. shows. A bill in Washington would pay producers to keep work in the United States. We read the bill text. It is a proposal, not law.</p>'
        '<ul>'
        '<li><b>What it is.</b> H.R. 10582, the Motion Picture, Television, and Entertainment Revitalization Act, introduced September 24, 2026 by Rep. Nathaniel Moran (R-TX). (' + lk("Bill text, Congress.gov", US_BILL) + ')</li>'
        '<li><b>The credit.</b> 20% of pay for services performed in the United States, rising to as much as 30% with add-ons. The production must cost more than US$1 million, and 75% of its principal photography days must be in the U.S. It would apply to productions whose principal photography starts in a tax year beginning after December 31, 2026.</li>'
        '<li><b>Visual Effects and post.</b> Productions that do not shoot 75% of their principal photography days in the U.S. get their own rules. Only pay for work performed in the U.S. counts, and at least 75% of the production\'s Visual Effects cost (or of its post cost) must be spent in the U.S. '
        'The bill defines post as editing, Foley, ADR, sound editing, scoring and music editing, credits, soundtrack production and dubbing. Visual Effects have their own rule.</li>'
        '<li><b>Where it stands.</b> The Hollywood Reporter says the bill had 86 House and 14 Senate co-sponsors when its Dec. 2 issue went to press, and still needs a legislative vehicle before Congress wraps up on Dec. 17 and 18. One advocate it quotes puts the odds of passing this year at 50%. (' + lk("The Hollywood Reporter", US_THR) + ')</li>'
        '<li><b>What the President has said.</b> Deadline reports that President Trump posted that he is working on legislation to bring production back to the United States. It says the bill has bipartisan support but unclear prospects in the last weeks of this Congress, and that it would have to be reintroduced in the next one if it does not pass. Deadline also quotes him saying in January that he would put tariffs on movies made outside the country, "if they\'re made in Canada". We have not found a tariff in force. (' + lk("Deadline", US_DEADLINE) + ')</li>'
        '</ul>'
        '<div class="box warn"><h3>What is not settled for Canada</h3>'
        '<p>No source we read measures what this would mean for Canada. The Tax Policy Center says big productions are moving overseas, with places like Budapest, Prague and Vancouver standing in for American cities, and that the bill aims to bring them back. (' + lk("Tax Policy Center", US_TPC) + ') '
        'Our own reading of the bill text is that work performed in Canada would not count toward the credit. That is our reading, not legal advice, and no Canadian source has confirmed it.</p></div>'
    )


def render(leaf, favicon, updated):
    head = sp.PAGE.split('<main class="wrap">')[0]
    head = head.replace("Status of the Artist and production by region — Post Production Canada", "Funding and Tax Credits — Post Production Canada")
    head = head.replace("What Status of the Artist laws mean for Canadian editors, and where production happens.",
                        "Federal screen funding after Budget 2026, plus film and TV tax credits by province and the credits aimed at VFX and post-production.")
    body = (
        '<main class="wrap">'
        '<h1>💰 Funding and Tax Credits</h1>'
        '<p class="lede">Where Canadian screen money comes from and where it lands. Researched from public sources, listed at the bottom. This is information, not legal or tax advice.</p>'
        '<p><a href="#agencies">Jump to the funding agencies directory ↓</a></p>'
        + changes_box() + money_section() + creative_credit_section() + mega_deduction_section() + us_credit_section() +
        agencies.section() +
        '<h2>Production tax credits, federal and by province</h2>'
        '<p>These credits go to production companies, not to individual Editors. They matter because they decide where work lands, and some target post directly: BC\'s DAVE credit covers post-production and VFX labour, and Saskatchewan adds a bonus for post done in-province.</p>'
        '<div class="tw"><table><thead><tr><th>Where</th><th>Program and headline rates, as reported</th><th>Official links</th></tr></thead><tbody>'
        + sp.credits_rows() +
        '</tbody></table></div>'
        '<p class="note" style="margin-top:10px">Rates come from CMPA, law-firm and consultant summaries, and change often. Confirm with the agency before you plan around any figure. Northwest Territories was not covered in our research.</p>'
        + sp.vfx_section() +
        '<p>For what a production gets back after credits are stacked, province by province, and where shoots are happening, see our <a href="status-of-the-artist.html">Status of the Artist page</a>.</p>'
        '<h2>Sources</h2><ul>'
        '<li>' + lk("Budget 2026 backgrounder on the $600 million (Canadian Heritage)", BACKGROUNDER) + '</li>'
        '<li>' + lk("Government of Canada launches consultations on the Canada Creative Credit (Canadian Heritage)", CCC_RELEASE) + '</li>'
        '<li>' + lk("Discussion guide for the Canada Creative Credit roundtables (Canadian Heritage)", CCC_GUIDE) + '</li>'
        '<li>' + lk("Budget 2026, chapter 4: A strong and united Canada", BUDGET_CH4) + '</li>'
        '<li>' + lk("Government of Canada introduces new Productivity Mega Deduction (Department of Finance backgrounder)", PMD_FIN) + '</li>'
        '<li>' + lk("Prime Minister Carney introduces new Productivity Mega Deduction (Prime Minister of Canada)", PMD_PM) + '</li>'
        '<li>' + lk("H.R. 10582, Motion Picture, Television, and Entertainment Revitalization Act, text (Congress.gov)", US_BILL) + '</li>'
        '<li>' + lk("Congress Federal Film and TV Tax Credit: The Race to Pass Bill (The Hollywood Reporter)", US_THR) + '</li>'
        '<li>' + lk("Should federal taxpayers subsidize Hollywood? (Tax Policy Center)", US_TPC) + '</li>'
        '<li>' + lk("Ottawa outlines details of $600M for CanCon (Canadian Press, via Yahoo)", CP_YAHOO) + '</li>'
        '<li>' + lk("Weighing Ottawa\'s $600-million alternative to the Netflix tax (Policy Options)", POLICY_OPTIONS) + '</li>'
        '<li>' + lk("Tax credits and incentives across Canada (CMPA)", sp.CMPA_HUB) + '</li>'
        '<li>' + lk("Incentives by province (filmincanada.com, an independent guide)", "https://filmincanada.com/incentives/manitoba") + '</li>'
        '<li>' + lk("Producing in Canada (Dentons)", "https://www.dentons.com/-/media/pdfs/guides-reports-and-whitepapers/producing-in-canada-guide.pdf") + '</li>'
        '</ul></main>'
        '<footer><div class="wrap">Page built ' + e(updated) + '. Post Production Canada links to original publishers and official sources.</div></footer></body></html>'
    )
    return (head + body).replace("{{LEAF}}", leaf).replace("{{FAVICON}}", favicon)
