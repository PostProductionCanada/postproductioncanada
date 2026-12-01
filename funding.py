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
TELEFILM_FB = "https://www.facebook.com/telefilmcanada"
CMF_SITE = "https://cmf-fmc.ca/"
TELEFILM_SITE = "https://telefilm.ca/en"
CCC_RELEASE = ("https://www.canada.ca/en/canadian-heritage/news/2026/11/government-of-canada-launches-consultations-on-the-canada-creative-credit-"
               "to-support-artists-and-creators-foster-artistic-production-and-encourage-.html")
CCC_GUIDE = "https://www.canada.ca/en/canadian-heritage/corporate/public-consultations/creative-credit/discussion-guide.html"
CCC_PAGE = "https://www.canada.ca/en/canadian-heritage/corporate/public-consultations/creative-credit.html"
BUDGET_CH4 = "https://budget.canada.ca/2026/report-rapport/chap4-en.html"
PMD_FIN = "https://www.canada.ca/en/department-finance/news/2026/09/government-of-canada-introduces-new-productivity-mega-deduction-to-boost-canadas-advantage-as-the-most-competitive-g7-country-for-new-business-inve.html"
PMD_PM = "https://www.pm.gc.ca/en/news/news-releases/2026/09/15/prime-minister-carney-introduces-new-productivity-mega-deduction"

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
    ("Nov 27, 2026.", "Canadian Heritage launched consultations on the Canada Creative Credit, a proposed tax credit for artists on up to $45,000 of qualifying income. The online questionnaire is open until January 15, 2027.", "Canadian Heritage news release", CCC_RELEASE),
    ("Nov 24, 2026.", "Policy Options published an analysis of the $600 million. It reports the minister's position that investment will be adjusted once the new CRTC rules are final, and its author says the full amount may not last.", "Policy Options", POLICY_OPTIONS),
    ("Nov 8, 2026.", "Canadian Heritage published how the $600 million is divided: seven recipients, led by $213.4M for the Canada Media Fund.", "Canadian Heritage backgrounder", BACKGROUNDER),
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
        '<li><b>What it means for post.</b> The backgrounder does not name post-production. Most of the money goes to funds that pay for production and promotion, so the effect on post work will depend on how each fund writes its new programs. We have not seen those details yet.</li>'
        '<li><b>Telefilm.</b> Telefilm said on Nov 12 that its teams are mobilized to put the additional $68.5 million to work. (' + lk("Telefilm Canada on Facebook", TELEFILM_FB) + ') We will add details here once Telefilm publishes them.</li>'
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
        + changes_box() + money_section() + creative_credit_section() + mega_deduction_section() +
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
        '<li>' + lk("Ottawa outlines details of $600M for CanCon (Canadian Press, via Yahoo)", CP_YAHOO) + '</li>'
        '<li>' + lk("Weighing Ottawa\'s $600-million alternative to the Netflix tax (Policy Options)", POLICY_OPTIONS) + '</li>'
        '<li>' + lk("Telefilm Canada on Facebook", TELEFILM_FB) + '</li>'
        '<li>' + lk("Tax credits and incentives across Canada (CMPA)", sp.CMPA_HUB) + '</li>'
        '<li>' + lk("Incentives by province (filmincanada.com, an independent guide)", "https://filmincanada.com/incentives/manitoba") + '</li>'
        '<li>' + lk("Producing in Canada (Dentons)", "https://www.dentons.com/-/media/pdfs/guides-reports-and-whitepapers/producing-in-canada-guide.pdf") + '</li>'
        '</ul></main>'
        '<footer><div class="wrap">Page built ' + e(updated) + '. Post Production Canada links to original publishers and official sources.</div></footer></body></html>'
    )
    return (head + body).replace("{{LEAF}}", leaf).replace("{{FAVICON}}", favicon)
