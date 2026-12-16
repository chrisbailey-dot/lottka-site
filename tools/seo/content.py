"""Page content for the SEO pages. Prices for other products were checked against
their own pricing pages (or, where they publish none, noted as such) in December 2026.
Re-check before changing any figure."""

CHECKED = "December 2026"

LOTTKA_PRICE = "£49 a seat a month on a 12-month contract, or £59 a seat month by month, for the CRM and ATS. Business development, outreach and temp are added separately."

PAGES = []


def page(**kw):
    PAGES.append(kw)


# ---------------------------------------------------------------- compare hub
page(
    path="/compare/",
    title="Compare recruitment CRMs: Lottka vs Bullhorn, Crelate and more",
    description="How Lottka compares with the recruitment CRMs agencies use most: price, contract and what each one does.",
    crumb="Compare",
    h1="Compare Lottka with other recruitment software",
    body=f"""
<p class="sub">Prices checked {CHECKED}, from each company's own pricing page where it publishes one.</p>
<p>Most agencies choosing a CRM have two or three names on the list already. These pages put Lottka next to each of them: what it costs, how the contract works, what it does that the other doesn't, and when the other one may suit you better.</p>
<ul class="cards">
<li><a href="/compare/bullhorn/"><strong>Lottka vs Bullhorn</strong><span>The best-known agency ATS against a CRM that also finds the work.</span></a></li>
<li><a href="/compare/recruit-crm/"><strong>Lottka vs Recruit CRM</strong><span>Two CRM and ATS products with published prices.</span></a></li>
<li><a href="/compare/crelate/"><strong>Lottka vs Crelate</strong><span>Recruiting CRM with annual plans against month-by-month seats.</span></a></li>
<li><a href="/compare/atlas/"><strong>Lottka vs Atlas</strong><span>Two newer recruitment platforms, priced very differently.</span></a></li>
</ul>
<p>Want the whole market on one page? Read <a href="/guides/recruitment-crm-pricing/">what recruitment CRMs cost in 2026</a>.</p>
""",
)

# ---------------------------------------------------------------- Bullhorn
page(
    path="/compare/bullhorn/",
    title="Bullhorn alternative for small agencies · Lottka vs Bullhorn",
    description="Lottka vs Bullhorn for small recruitment agencies: price per seat, contract, and what each does. Lottka is from £49 a seat, month by month.",
    crumbs=[("Compare", "/compare/")],
    crumb="Bullhorn",
    h1="Lottka vs Bullhorn: a Bullhorn alternative for small agencies",
    body=f"""
<p class="sub">Prices checked {CHECKED} on bullhorn.com.</p>
<p>Bullhorn is the system most recruiters have used at some point. It is a solid ATS with a large partner marketplace. Lottka is a CRM and ATS built for smaller agencies, with business development built in: it shows you which employers in your market are hiring and who to call, then writes the float in your own words.</p>
<h2>Price and contract</h2>
<div class="table"><table>
<tr><th></th><th>Lottka</th><th>Bullhorn (UK)</th></tr>
<tr><td>Entry price</td><td>£49 a seat a month, CRM and ATS</td><td>£80 a user a month on Starter, for agencies of one or two users only</td></tr>
<tr><td>Next tier</td><td>Add-ons as you need them</td><td>£120 a user a month on Core</td></tr>
<tr><td>Higher tiers</td><td>Not applicable</td><td>Pro and Max priced on quote</td></tr>
<tr><td>Contract</td><td>Month by month, or twelve months</td><td>Quote and contract terms agreed with sales</td></tr>
</table></div>
<p class="note">Bullhorn's US prices are $99 (Starter) and $165 (Core) a user a month. Figures from Bullhorn's small-agency pricing pages.</p>
<h2>What Lottka does that you would otherwise add on</h2>
<ul>
<li>Shows each morning which employers in your market are hiring, how long each role has been open, and the hiring manager's work email.</li>
<li>Writes candidate floats and client emails in your own writing style, sends them from your own mailbox, and attaches the CV formatted in your branding.</li>
<li>Saves people from LinkedIn or any web page with its Chrome extension.</li>
<li>Meeting notes, reference checking, job advertising and temp timesheets in the same system.</li>
</ul>
<h2>When Bullhorn may suit you better</h2>
<p>If your agency depends on a long list of third-party integrations, Bullhorn's marketplace (350+ partners from Core upwards) is hard to beat. Large teams with their own admin and reporting staff also tend to stay on it.</p>
<h2>Moving from Bullhorn</h2>
<p>We bring across your candidates with their CVs, your clients, contacts, jobs, notes and placements, and check them with you before you switch. See <a href="/guides/switching-recruitment-crm/">how to switch recruitment CRM without losing data</a>.</p>
""",
    faq=[
        ("How much does Bullhorn cost for a small agency?", "Bullhorn publishes Starter at £80 a user a month (one or two users only) and Core at £120 a user a month in the UK. Pro and Max are priced on quote."),
        ("Is Lottka cheaper than Bullhorn?", "Lottka's CRM and ATS starts at £49 a seat a month, month by month or on twelve months. Business development, outreach and temp are added separately, so the right comparison depends on which of those you use."),
        ("Can we move our data from Bullhorn to Lottka?", "Yes. Candidates with CVs, clients, contacts, jobs, notes and placements come across, and we check them with you before you switch."),
    ],
)

# ---------------------------------------------------------------- Recruit CRM
page(
    path="/compare/recruit-crm/",
    title="Recruit CRM alternative · Lottka vs Recruit CRM",
    description="Lottka vs Recruit CRM: published prices, contract terms and features compared. Lottka's CRM and ATS is from £49 a seat a month.",
    crumbs=[("Compare", "/compare/")],
    crumb="Recruit CRM",
    h1="Lottka vs Recruit CRM",
    body=f"""
<p class="sub">Prices checked {CHECKED} on recruitcrm.io.</p>
<p>Recruit CRM and Lottka are both a CRM and an ATS on one record, and both publish their prices. The difference is what happens before a job comes in: Lottka watches your market and tells you who is hiring and who to call, so the CRM finds work as well as tracking it.</p>
<h2>Price and contract</h2>
<div class="table"><table>
<tr><th></th><th>Lottka</th><th>Recruit CRM</th></tr>
<tr><td>Entry price</td><td>£49 a seat a month</td><td>$95 a user a month (Pro), billed monthly</td></tr>
<tr><td>Other tiers</td><td>Add-ons as you need them</td><td>$135 (Business) and $215 (Enterprise) a user a month, billed monthly</td></tr>
<tr><td>Annual billing</td><td>Twelve months, or month by month</td><td>Saves up to 17%, per Recruit CRM</td></tr>
<tr><td>Enrichment</td><td>In the business development add-on</td><td>Credits, with add-ons</td></tr>
</table></div>
<h2>Where Lottka is different</h2>
<ul>
<li>Business development: employers hiring in your market, how long each role has been open, and the hiring manager to call.</li>
<li>Floats and outreach written in your own style, with your branded CV attached, sent from your own mailbox.</li>
<li>Temp and contract timesheets and pay files in the same system.</li>
<li>Run several markets as separate desks under one agency account.</li>
</ul>
<h2>When Recruit CRM may suit you better</h2>
<p>If you want to sign up and try the software on your own without talking to anyone first, Recruit CRM offers a free trial. Lottka sets your market up for you on a demo call instead.</p>
""",
    faq=[
        ("How much does Recruit CRM cost?", "Recruit CRM lists Pro at $95, Business at $135 and Enterprise at $215 a user a month on monthly billing, with up to 17% off for annual billing."),
        ("Is Lottka a CRM or an ATS?", "Both, on one record: candidates and jobs on the ATS side, clients and contacts on the CRM side."),
    ],
)

# ---------------------------------------------------------------- Crelate
page(
    path="/compare/crelate/",
    title="Crelate alternative · Lottka vs Crelate",
    description="Lottka vs Crelate for recruitment agencies: per-user prices, annual vs monthly contracts and features. Lottka is from £49 a seat a month.",
    crumbs=[("Compare", "/compare/")],
    crumb="Crelate",
    h1="Lottka vs Crelate",
    body=f"""
<p class="sub">Prices checked {CHECKED} on crelate.com.</p>
<p>Crelate is a recruiting CRM and ATS popular with US agencies. Lottka covers the same ground and adds business development: who is hiring in your market each morning, and a float to send in your own words.</p>
<h2>Price and contract</h2>
<div class="table"><table>
<tr><th></th><th>Lottka</th><th>Crelate</th></tr>
<tr><td>Entry price</td><td>£49 a seat a month</td><td>$85 a user a month on Essentials, paid annually, up to 2 users and 20,000 contacts</td></tr>
<tr><td>Main plan</td><td>CRM and ATS, add-ons as needed</td><td>$119 a user a month on Business</td></tr>
<tr><td>Higher tiers</td><td>Not applicable</td><td>Business Plus and platform pricing on quote</td></tr>
<tr><td>Contract</td><td>Month by month, or twelve months</td><td>Annual or monthly, depending on plan</td></tr>
</table></div>
<h2>Where Lottka is different</h2>
<ul>
<li>Finds the work: employers hiring in your market, how long roles have been open, and the hiring manager's work email.</li>
<li>Writes floats in your own style with the CV formatted in your branding.</li>
<li>Meeting notes, reference checking and temp timesheets in the same system.</li>
</ul>
<h2>When Crelate may suit you better</h2>
<p>Crelate has been in the US market for years and has client portals on its plans. If those portals are central to how you work with clients, look at it closely.</p>
""",
    faq=[
        ("How much does Crelate cost?", "Crelate lists Essentials at $85 a user a month paid annually (up to 2 users) and Business at $119 a user a month. Business Plus is priced on quote."),
    ],
)

# ---------------------------------------------------------------- Atlas
page(
    path="/compare/atlas/",
    title="Atlas alternative for recruitment agencies · Lottka vs Atlas",
    description="Lottka vs Atlas recruitment platform: published pricing, contract length and features. Lottka is from £49 a seat, month by month.",
    crumbs=[("Compare", "/compare/")],
    crumb="Atlas",
    h1="Lottka vs Atlas",
    body=f"""
<p class="sub">Checked {CHECKED}.</p>
<p>Atlas and Lottka are both newer recruitment platforms that use AI to take admin off recruiters. The big practical differences are price and commitment: Atlas does not publish a price and sells per-user licences on yearly contracts; Lottka publishes its price and lets you go month by month.</p>
<h2>Price and contract</h2>
<div class="table"><table>
<tr><th></th><th>Lottka</th><th>Atlas</th></tr>
<tr><td>Published price</td><td>From £49 a seat a month for the CRM and ATS</td><td>Not published; contact sales</td></tr>
<tr><td>Contract</td><td>Month by month, or twelve months</td><td>Per-user licences on yearly contracts</td></tr>
</table></div>
<h2>Where Lottka is different</h2>
<ul>
<li>Looks like the ATS you already know: candidates, clients and contacts kept apart, lists sorted by who you last spoke to. AI works in the background rather than being the interface.</li>
<li>Shows each morning which employers in your market are hiring and who to call.</li>
<li>Temp and contract timesheets and pay files in the same system.</li>
<li>Seats go up and down month by month as your team does.</li>
</ul>
<h2>When Atlas may suit you better</h2>
<p>If you want a platform built around AI search and are happy to commit for a year, Atlas is worth a demo.</p>
""",
)

# ---------------------------------------------------------------- temp
page(
    path="/temp-agency-software/",
    title="Temp and contract recruitment software with timesheets · Lottka",
    description="Temp agency software in the same system as your CRM and ATS: shifts, bookings, timesheets and pay files. Add it to any Lottka seat.",
    crumb="Temp and contract",
    h1="Temp and contract recruitment software, inside your CRM",
    body="""
<p>Most agencies running temps keep them in a second system, or a spreadsheet, next to the CRM. Lottka puts temp and contract work in the same place as your candidates and clients, so a temp is one record from the first call to the last timesheet.</p>
<h2>What it covers</h2>
<ul>
<li>Shifts and bookings against your clients and sites.</li>
<li>Timesheets that line up with the bookings.</li>
<li>Pay files for payroll.</li>
<li>Your temps on the same candidate records as your permanent candidates, so a good temp is never lost when they want a permanent job.</li>
</ul>
<h2>How it is priced</h2>
<p>Temp and contract is an add-on to a Lottka seat, priced per seat with an allowance of active temps and contractors. The CRM and ATS start from £49 a seat a month. We quote the add-on on the demo once we know how many temps you run.</p>
""",
    faq=[
        ("Can I run temp and permanent recruitment in one system?", "Yes. Temps sit on the same candidate records as permanent candidates, with shifts, timesheets and pay files on top."),
    ],
)

# ---------------------------------------------------------------- Australia
page(
    path="/recruitment-crm-australia/",
    htmllang="en-AU",
    title="Recruitment CRM and ATS for Australian agencies · Lottka",
    description="Lottka is a recruitment CRM and ATS for Australian agencies. A$95 a seat a month on 12 months, or A$115 month by month. Perm, temp and contract.",
    crumb="Australia",
    h1="Recruitment CRM and ATS for Australian agencies",
    modified="2026-12-16",
    body="""
<p>Lottka is a recruitment CRM and ATS for agencies placing permanent, temp and contract staff in Australia. It costs A$95 a seat a month on a 12-month contract, or A$115 a seat month by month.</p>
<p>It also helps you find the work. Each morning it shows you which employers in your market are hiring, who to call and which of your candidates to send.</p>
<h2>Many tools in one, one payment a month</h2>
<p>A typical agency pays separately for a CRM, a CV formatter, contact finding, outreach, meeting notes and reference checking. Lottka does all of those jobs in one system. You start with the CRM and ATS, add the parts you need, and make one payment a month for what you use.</p>
<h2>What it costs in Australian dollars</h2>
<div class="table"><table>
<tr><th></th><th>12-month contract</th><th>Month by month</th></tr>
<tr><td>CRM and ATS, per seat</td><td>A$95 a month</td><td>A$115 a month</td></tr>
<tr><td>Adding and removing seats</td><td colspan="2">Up and down with your team</td></tr>
<tr><td>When the contract ends</td><td>Rolls on month by month</td><td>No fixed term</td></tr>
</table></div>
<p>Business development, outreach, and temp and contract are add-ons. You switch them on and off when you want them, and we quote them on the demo.</p>
<h2>What comes with every seat</h2>
<ul>
<li>Candidates, clients, contacts, jobs and placements on one record.</li>
<li>CVs and resumes formatted in your agency's branding.</li>
<li>A Chrome extension that saves people from LinkedIn or any web page.</li>
<li>Calling from your browser, on the phone system and Australian number you already have.</li>
<li>A connection to your own Claude or ChatGPT.</li>
</ul>
<h2>Desks that keep Australian hours</h2>
<p>Each desk has its own market and time zone. Run Sydney and Perth as separate desks, or Australia next to New Zealand and the UK, all from one login.</p>
<h2>Moving in</h2>
<p>We bring across your candidates with their CVs, your clients, contacts, jobs, notes and placements, and check them with you before you switch. See <a href="/guides/switching-recruitment-crm/">how to switch recruitment CRM without losing data</a>.</p>
<p>Australian customers have their own <a href="/au/terms/">terms</a> and <a href="/au/privacy/">privacy notice</a>.</p>
""",
    faq=[
        ("How much does a recruitment CRM cost in Australia?", "Prices vary by product and many are only given on quote. Lottka's CRM and ATS is A$95 a seat a month on a 12-month contract, or A$115 a seat month by month. Add-ons are priced separately."),
        ("Can Lottka replace the separate tools we pay for?", "Yes, for most agencies. The CRM and ATS, CV formatting, calling and the Chrome extension come with the seat. Business development, outreach, call notes, and temp and contract are added if you want them. It is one system and one payment a month for what you use."),
        ("Do I have to sign a long contract?", "No. Pay month by month, or take 12 months for the lower price. There are no two-year lock-ins."),
        ("Does Lottka handle temp and contract recruitment?", "Yes, as an add-on. Shifts, bookings, timesheets and pay files sit on the same candidate and client records."),
        ("Can we keep our Australian phone number?", "Yes. Lottka joins the phone system you already use as one more phone on your line. Any hosted phone system that lets you add a SIP device will work."),
    ],
)

# ---------------------------------------------------------------- Polish
page(
    path="/pl/",
    lang="pl",
    htmllang="pl-PL",
    alternates=[("en", "/"), ("pl", "/pl/"), ("x-default", "/")],
    title="CRM i ATS dla agencji rekrutacyjnych po polsku · Lottka",
    description="Lottka to CRM i ATS dla agencji rekrutacyjnych, w pełni po polsku. Pokazuje, kto zatrudnia na Twoim rynku i do kogo dzwonić. Od 49 £ za stanowisko miesięcznie.",
    crumb="Polski",
    h1="CRM i ATS dla agencji rekrutacyjnych, w całości po polsku",
    body="""
<p class="sub">Stworzony przez ludzi, którzy prowadzili dużą agencję rekrutacyjną.</p>
<p>Lottka to system CRM i ATS dla agencji rekrutacyjnych. Kandydaci, klienci, kontakty i korespondencja są w jednym miejscu, a do tego Lottka sama szuka pracy dla Twojej agencji: każdego ranka pokazuje, którzy pracodawcy na Twoim rynku rekrutują i do kogo zadzwonić.</p>
<h2>Cały system po polsku</h2>
<p>Interfejs, wiadomości i szablony są po polsku. Jeśli pracujesz też z rynkami zagranicznymi, Lottka działa również po angielsku.</p>
<h2>Kto dziś rekrutuje</h2>
<p>Lottka śledzi strony kariery pracodawców i portale z ogłoszeniami. Pokazuje, kto szuka ludzi, jak długo ogłoszenie jest otwarte i kto jest osobą decyzyjną, więc każdy telefon ma konkretny powód.</p>
<h2>CRM i ATS na jednej karcie</h2>
<p>Kandydaci, klienci i kontakty są rozdzieleni tak, jak myśli rekruter. Listy sortują się według ostatniego kontaktu. Każdy, kto pracował w systemie ATS, poradzi sobie od pierwszego dnia.</p>
<h2>Oferty kandydatów w Twoim stylu</h2>
<p>Lottka pisze wiadomości do klientów Twoim stylem i wysyła je z Twojej skrzynki, z CV sformatowanym w barwach Twojej agencji, imiennym lub anonimowym.</p>
<h2>Wszystko w jednym miejscu</h2>
<p>Notatki ze spotkań, referencje, formatowanie CV, publikowanie ogłoszeń oraz praca tymczasowa z grafikami i ewidencją godzin.</p>
<h2>Przeniesienie danych</h2>
<p>Przenosimy kandydatów razem z CV, klientów, kontakty, notatki i zatrudnienia, i sprawdzamy je z Tobą przed przejściem.</p>
""",
    faq=[
        ("Czy Lottka działa po polsku?", "Tak. Cały system jest dostępny po polsku, a także po angielsku."),
        ("Ile kosztuje Lottka?", "Od 49 £ za stanowisko miesięcznie za CRM i ATS, miesięcznie lub na dwanaście miesięcy. Pozyskiwanie klientów, kampanie mailowe i praca tymczasowa są dodatkowo płatne."),
        ("Czy możemy przenieść dane z obecnego systemu?", "Tak. Pomagamy przenieść kandydatów z CV, klientów, kontakty, notatki i zatrudnienia."),
    ],
)

# ---------------------------------------------------------------- guides hub
page(
    path="/guides/",
    title="Guides for recruitment agency owners · Lottka",
    description="Practical guides for recruitment agency owners: what recruitment CRMs cost, ATS vs CRM, switching systems, and writing candidate floats that get replies.",
    crumb="Guides",
    h1="Guides for recruitment agencies",
    body="""
<p>Written by a recruiter, for agency owners and recruiters choosing and using their software.</p>
<ul class="cards">
<li><a href="/guides/recruitment-crm-pricing/"><strong>What recruitment CRMs cost in 2026</strong><span>Published per-user prices for the main agency CRMs, side by side.</span></a></li>
<li><a href="/guides/ats-vs-crm/"><strong>ATS vs recruitment CRM</strong><span>What each does for an agency, and why you need both on one record.</span></a></li>
<li><a href="/guides/switching-recruitment-crm/"><strong>Switching recruitment CRM without losing data</strong><span>What to export, what usually gets lost, and how to check it.</span></a></li>
<li><a href="/guides/how-to-float-a-candidate/"><strong>How to float a candidate to a client</strong><span>Writing a speculative float that gets a reply.</span></a></li>
</ul>
""",
    no_cta=True,
)

# ---------------------------------------------------------------- pricing guide
page(
    path="/guides/recruitment-crm-pricing/",
    kind="article",
    crumbs=[("Guides", "/guides/")],
    crumb="Recruitment CRM pricing",
    title="Recruitment CRM pricing in 2026: what agencies pay per user",
    description="Recruitment CRM and ATS prices for 2026, per user per month: Bullhorn, Recruit CRM, Crelate, Loxo, Lottka, plus which vendors don't publish prices.",
    h1="Recruitment CRM pricing in 2026: what agencies pay per user",
    body=f"""
<p class="sub">Prices checked {CHECKED} on each company's own pricing page. Prices change: check before you sign.</p>
<p>Recruitment CRMs are almost all priced per user per month. The headline seat price is only part of the bill: check what is in the entry tier, whether you are tied in for a year, and what you will pay for outreach, contact enrichment and job boards on top.</p>
<h2>Published prices</h2>
<div class="table"><table>
<tr><th>Product</th><th>Entry price per user a month</th><th>Other tiers</th><th>Notes</th></tr>
<tr><td>Lottka</td><td>£49</td><td>Add-ons for business development, outreach and temp</td><td>Month by month or twelve months</td></tr>
<tr><td>Bullhorn</td><td>£80 / $99 (Starter)</td><td>£120 / $165 (Core); Pro and Max on quote</td><td>Starter is for one or two users only</td></tr>
<tr><td>Crelate</td><td>$85 (Essentials, paid annually)</td><td>$119 (Business); Business Plus on quote</td><td>Essentials is up to two users</td></tr>
<tr><td>Recruit CRM</td><td>$95 (Pro, monthly billing)</td><td>$135 (Business), $215 (Enterprise)</td><td>Up to 17% off on annual billing</td></tr>
<tr><td>Loxo</td><td>$149 (Core, billed annually)</td><td>Professional and Enterprise on quote</td><td>Sourcing credits sold separately</td></tr>
</table></div>
<h2>Vendors that don't publish prices</h2>
<p>Atlas quotes after a demo and sells per-user licences on yearly contracts. Standalone outreach tools that sit on top of an ATS are usually quoted after a demo too, and their price comes on top of your CRM's.</p>
<h2>What to ask before you sign</h2>
<ol>
<li>What is the minimum term, and what happens at the end of it? Does it roll month to month or renew for another year?</li>
<li>Can we remove seats when someone leaves, or only add them?</li>
<li>Is email outreach included, or a separate tool?</li>
<li>How is contact enrichment charged: credits, a cap, or per lookup?</li>
<li>Is data migration included, and who checks it?</li>
<li>Can we export all our data, CVs included, if we leave?</li>
</ol>
<h2>The cost that isn't on the pricing page</h2>
<p>A small agency often pays for a CRM, an outreach tool, a contact finder, a CV formatter and a reference checker separately. Add them up before comparing seat prices: one system at a higher seat price can cost less than five at lower ones. Our <a href="/roi/">time and money calculator</a> shows what the hours are worth.</p>
""",
    faq=[
        ("How much does a recruitment CRM cost per user?", "Published entry prices in 2026 run from about £49 to $149 a user a month, with higher tiers up to around $215. Several vendors only quote after a demo."),
        ("Which recruitment CRMs don't publish their prices?", "Among the better-known names, Atlas quotes after a demo, as do most standalone outreach tools."),
    ],
)

# ---------------------------------------------------------------- ATS vs CRM
page(
    path="/guides/ats-vs-crm/",
    kind="article",
    crumbs=[("Guides", "/guides/")],
    crumb="ATS vs CRM",
    title="ATS vs recruitment CRM: what's the difference for an agency?",
    description="What an ATS does, what a recruitment CRM does, and why a recruitment agency needs both on one record rather than two systems.",
    h1="ATS vs recruitment CRM: what's the difference for an agency?",
    body="""
<p>The two names get used for the same products, which is why the question comes up so often. For an agency, the difference is simple.</p>
<h2>An ATS tracks candidates through jobs</h2>
<p>Applicant tracking is the candidate side: CVs, applications, shortlists, interviews, offers and placements. It answers "who have we got, and where are they up to?"</p>
<h2>A recruitment CRM tracks clients and the work you win</h2>
<p>The CRM is the client side: companies, sites, contacts, terms, calls, and the jobs you win. It answers "who should we be calling, and what have we said to them?"</p>
<h2>Why in-house teams and agencies use the words differently</h2>
<p>For an in-house talent team, "CRM" usually means a candidate relationship tool: keeping in touch with people who might apply later. For an agency, the CRM is about clients, because clients pay the fee.</p>
<h2>An agency needs both, on one record</h2>
<p>A placement is a candidate and a client at the same time. If the two live in separate systems, someone ends up copying notes between them, and the moment a candidate fits a client you spoke to last month is missed. That is why most agency software, Lottka included, is a CRM and ATS in one.</p>
<h2>What to look for</h2>
<ul>
<li>Candidates, clients and contacts kept as separate records, linked to each other.</li>
<li>Floating a candidate to a client from either record.</li>
<li>Calls, emails and notes logged once, visible on both sides.</li>
<li>Lists you can sort by last contact, so you know who is being worked on.</li>
</ul>
""",
    faq=[
        ("Is an ATS the same as a recruitment CRM?", "No. An ATS tracks candidates through jobs; a recruitment CRM tracks clients and the work you win from them. Agencies need both, ideally on one record."),
    ],
)

# ---------------------------------------------------------------- switching
page(
    path="/guides/switching-recruitment-crm/",
    kind="article",
    crumbs=[("Guides", "/guides/")],
    crumb="Switching CRM",
    title="How to switch recruitment CRM without losing your data",
    description="A practical checklist for moving recruitment agency data between CRMs: what to export, what usually gets lost, and how to check it before you switch.",
    h1="How to switch recruitment CRM without losing your data",
    body="""
<p>Most agencies stay on software they've outgrown because moving feels risky. It is less risky with a plan. This is the checklist we use when we move an agency into Lottka.</p>
<h2>1. List what you actually have</h2>
<p>Candidates, CVs and other documents, clients and their sites, contacts, jobs, notes, emails, placements, ratings and any custom fields. Count each one in the old system so you can check the numbers afterwards.</p>
<h2>2. Export everything, not just the main records</h2>
<p>A CSV of candidates without their CVs is not a migration. Ask your current provider for a full export including documents and notes. Check your contract for how long they keep your data after you leave.</p>
<h2>3. Keep inactive candidates</h2>
<p>It's tempting to clean the database on the way across. Don't throw out old candidates: reactivating people you already know is the cheapest placement there is.</p>
<h2>4. Map fields before importing</h2>
<p>Decide where each field goes: status values, ratings, right to work, registration numbers, sources. Anything without a home ends up in a notes field and is never searched again.</p>
<h2>5. Check samples, then the counts</h2>
<p>Open twenty records you know well and compare them side by side, CVs included. Then compare the totals from step 1. Only switch once both match.</p>
<h2>6. Run both for a short overlap</h2>
<p>Keep read access to the old system for a few weeks, so nobody is stuck if something was missed.</p>
<h2>7. Reconnect email and calendars on day one</h2>
<p>A CRM that isn't logging email is out of date by the end of the first week.</p>
""",
)

# ---------------------------------------------------------------- floats
page(
    path="/guides/how-to-float-a-candidate/",
    kind="article",
    crumbs=[("Guides", "/guides/")],
    crumb="Floating a candidate",
    title="How to float a candidate to a client: speculative CV emails that get replies",
    description="How recruiters float a candidate to a client without a vacancy: who to send it to, what to write, blind or named CV, and when to follow up.",
    h1="How to float a candidate to a client",
    body="""
<p>A float is a candidate sent to a client who hasn't asked for one. Done well, it is the fastest way to win new jobs, because it gives the client a reason to talk to you. Done badly, it is spam. Here is how to do it well.</p>
<h2>Float people worth floating</h2>
<p>Float candidates who are actually placeable: available, with the right to work, and willing to work where the client is. A brilliant candidate who won't travel to the site wastes the client's time and yours.</p>
<h2>Send it to the person who hires</h2>
<p>The hiring manager or the head of the department, not a general inbox. A role open for weeks, or advertised several times, is the best reason to float someone.</p>
<h2>Keep the email short</h2>
<ul>
<li>One line on who the candidate is: role, years, speciality.</li>
<li>Two or three facts from their CV that matter to this client.</li>
<li>Availability and where they want to work.</li>
<li>One simple ask: would they like to speak to them?</li>
</ul>
<h2>Blind or named CV</h2>
<p>Send a blind CV when you haven't worked with the client before, and make sure nothing on it gives the person away: no registration numbers, no current employer's name. Send a named CV to clients you trust.</p>
<h2>Never float someone to where they already work</h2>
<p>Check the candidate's current employer before every float. It happens more often than anyone admits.</p>
<h2>Follow up once, by phone</h2>
<p>A call two or three days later turns more floats into conversations than a second email.</p>
<h2>Doing it faster</h2>
<p>A good float used to take twenty minutes or more, mostly spent finding who to send it to. Lottka suggests the jobs and contacts that fit a candidate, writes the float in your own style and attaches the CV formatted in your branding.</p>
""",
)


# ---------------------------------------------------------------- phone
page(
    path="/phone/",
    title="Recruitment CRM with built-in calling | Lottka phone",
    description="Call candidates and clients from your recruitment CRM. Keep your own number, log every call on the right record and never lose a missed call.",
    crumb="Phone",
    h1="Your phone, inside your CRM",
    body=f"""
<p class="sub">Click a number in Lottka and it rings. No dialling from a desk phone, no typing the call up afterwards and no hunting for who rang while you were out.</p>
<h2>Every number is a button</h2>
<p>Candidates, contacts and clients all have their numbers one click away. The call goes from your browser on a headset, so you stay on the record while you talk.</p>
<h2>Incoming calls know who is ringing</h2>
<p>When someone rings your line, a card pops up on whichever Lottka page you have open, with their name taken from their record. Answer it there, or let your desk phone or mobile pick up as normal.</p>
<h2>Nothing slips</h2>
<p>Every call is logged once, on the right person. A missed call becomes a call-back task on your list, with their record attached.</p>
<h2>Keep your number</h2>
<p>Lottka joins the phone system you already have as one more phone on your line. Your number stays put, nothing is ported and your desk phones carry on ringing. Each desk can have its own line, so your UK desk calls from a UK number and your Australian desk from an Australian one.</p>
<h2>What it costs</h2>
<p>Calling from Lottka comes with every seat. {LOTTKA_PRICE}</p>
""",
    faq=[
        ("Can we keep our phone number?", "Yes. Lottka joins the phone system you already use as one more phone on your line. Any hosted phone system that lets you add a SIP device will work, and we set it up with you."),
        ("Do we pay for the phone?", "Calling from Lottka comes with the seat."),
    ],
)

# ---------------------------------------------------------------- mobile
page(
    path="/mobile/",
    title="Recruitment CRM on your phone | Lottka mobile",
    description="Float candidates, call clients and scan CVs from your phone. The whole recruitment desk, not a login screen. iPhone and Android apps coming soon.",
    crumb="On your phone",
    h1="Float a candidate from the train",
    body="""
<p class="sub">Most recruitment software gives you a phone app that logs you in and then does very little. Lottka on your phone is the system itself.</p>
<h2>What you can do</h2>
<ul>
<li>Find any candidate, client or contact as you type.</li>
<li>Call, float, email, add a note or open the CV from one row of buttons on the candidate.</li>
<li>Float with the formatted CV attached, written in your style.</li>
<li>Photograph a paper CV, page by page, and it becomes one candidate with one tidy PDF.</li>
<li>See replies the moment they land, with a notification on your phone.</li>
</ul>
<h2>Talk to Lottka</h2>
<p>Ask it out loud. "What's on today?" "Where could I float my newest candidate?" It answers straight away. Anything that sends an email or changes a record is read back to you and only happens when you tap.</p>
<h2>Use it today</h2>
<p>On an iPhone, open app.lottka.com in Safari, tap Share, then Add to Home Screen. Lottka opens full screen with its own icon.</p>
<h2>Coming soon</h2>
<p>The Lottka apps for iPhone and Android, with Face ID and fingerprint sign-in and sharing CVs straight into Lottka from your phone.</p>
""",
)

# ---------------------------------------------------------------- job posting
page(
    path="/job-posting/",
    title="Recruitment job posting software and careers page | Lottka",
    description="Put your jobs on your own website with a page per job Google can list. Applications land on the job in your ATS, with your own screening questions.",
    crumb="Job posting",
    h1="Your jobs, on your website, from your ATS",
    body="""
<p class="sub">Open a job in Lottka and it is on your website. Close it and it comes down. Nothing to copy and paste.</p>
<h2>A jobs page that looks like yours</h2>
<p>Your name and logo, with search and filters for location, role and job type. Run several brands? Each desk can carry its own.</p>
<h2>Built for Google</h2>
<p>Every job gets its own page carrying the details Google's job search reads, plus a page for each location. Your website is named as the home of the job, so the traffic comes to you.</p>
<h2>Applications straight onto the job</h2>
<p>The candidate applies on the job's own form. They land on that job's shortlist in Lottka with their CV, their consent recorded and where they came from. No inbox to sort through.</p>
<h2>Your own screening questions</h2>
<p>Up to twelve questions per desk, answered in a few words or by picking from a list. Make the ones that matter compulsory. The answers arrive with the application.</p>
<h2>Feeds for the job boards</h2>
<p>One feed per board, picked up by the board a few times a day. Each board approves feeds itself, and some charge agencies, so we tell you which are free where you recruit.</p>
<h2>Works with your website</h2>
<p>On WordPress, install the Lottka Jobs plugin and you are live. On any other site, paste in a few lines of code.</p>
""",
)

# ---------------------------------------------------------------- sales agent
page(
    path="/sales-agent/",
    title="Recruitment automation that works your desk | Lottka Sales agent",
    description="An agent inside your recruitment CRM that asks candidates what they want, answers their replies in your style, floats them and chases quiet floats.",
    crumb="Sales agent",
    h1="A desk that keeps working when you don't",
    body="""
<p class="sub">Switch the Sales agent on for a desk and it works every weekday, in that desk's own time zone.</p>
<h2>What it does</h2>
<ul>
<li>Asks your candidates what they are looking for, including how far they will travel.</li>
<li>Answers their replies in your writing style, as a normal email conversation.</li>
<li>Finds the jobs that fit and drafts floats with the formatted CV attached.</li>
<li>Follows up floats that go quiet, up to three times.</li>
<li>Thanks candidates who say no and leaves the door open.</li>
<li>Sends you an email every morning of what it did on each desk.</li>
</ul>
<h2>What it looks like on a busy desk</h2>
<p>On a desk with years of candidates on file, it works through the whole database, not a sample. It writes to the people nobody has spoken to in months, in your style, and answers the ones who come back interested straight away, ahead of everything else in the queue.</p>
<h2>You stay in charge</h2>
<p>Everything it writes waits for your approval until you are happy with it. When you trust it, let it send on its own. Switch it off for a desk at any time.</p>
""",
)
