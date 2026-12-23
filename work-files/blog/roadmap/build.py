import html
A = '#c9966a'; INK = '#f1efe6'; MUT = '#b9b2a1'; LINE = 'rgba(241,239,230,.14)'; CARD = '#201f19'

def E(s):  # Webflow rich text embed block
    return '<div data-rt-embed-type="true">' + s + '</div>'

STYLE = ('<style>.dmr-t{width:100%;border-collapse:collapse;margin:8px 0 32px;font-size:17px;line-height:1.45}'
 '.dmr-t th{text-align:left;font-family:"Geist Mono",monospace;font-size:12px;letter-spacing:.05em;text-transform:uppercase;color:#15150f;background:#c9966a;padding:12px 14px}'
 '.dmr-t td{padding:13px 14px;border-bottom:1px solid rgba(241,239,230,.14);vertical-align:top;color:#e2ddcf}'
 '.dmr-t tr:nth-child(even) td{background:rgba(241,239,230,.03)}'
 '.dmr-t td:first-child{color:#f1efe6;font-weight:500;white-space:nowrap}'
 '.dmr-t td.n{text-align:center;font-family:"Geist Mono",monospace}'
 '.dmr-t td.hi{color:#c9966a;font-weight:600}'
 '.w-richtext figure.dmr-fig,.dmr-fig{margin:12px 0 36px!important;max-width:none!important;width:100%!important;display:block!important}.dmr-fig svg{width:100%!important;max-width:none!important;height:auto;display:block}'
 '.dmr-cap{font-size:14px;color:#b9b2a1;margin-top:10px;text-align:left!important}'
 '.dmr-wrap{overflow-x:auto}'
 '@media(max-width:640px){.dmr-t{font-size:15px}.dmr-t td:first-child{white-space:normal}}</style>')

def table(head, rows, cls=None):
    h = ''.join(f'<th>{x}</th>' for x in head)
    b = ''
    for r in rows:
        b += '<tr>' + ''.join(f'<td{(" class=" + chr(34) + c + chr(34)) if c else ""}>{v}</td>' for v, c in r) + '</tr>'
    return E(f'<div class="dmr-wrap"><table class="dmr-t"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>')

def fig(svg, cap):
    return E(f'<figure class="dmr-fig">{svg}<figcaption class="dmr-cap">{cap}</figcaption></figure>')

F = 'font-family="Funnel Sans,Arial,sans-serif"'
M = 'font-family="Geist Mono,monospace"'

# Diagram 1: two views of the same project
def d_split():
    s = f'<svg viewBox="0 0 900 300" role="img" aria-label="Catalog project metrics show success while the business problem remains open">'
    for x, title, col, items, mark in [(0, 'IMPLEMENTATION VIEW', A, ['Assets discovered', 'Technical metadata available', 'Lineage generated'], '&#10003;'),
                                       (470, 'BUSINESS VIEW', '#e07a5f', ['No agreed revenue definition', 'No one with authority to decide', 'Month-end reconciliation continues'], '&#10007;')]:
        s += f'<rect x="{x}" y="0" width="430" height="300" rx="12" fill="{CARD}" stroke="{LINE}"/>'
        s += f'<text x="{x+28}" y="44" {M} font-size="14" letter-spacing="1.5" fill="{col}">{title}</text>'
        for i, t in enumerate(items):
            y = 100 + i * 62
            s += f'<circle cx="{x+44}" cy="{y-6}" r="15" fill="none" stroke="{col}" stroke-width="2"/><text x="{x+44}" y="{y}" text-anchor="middle" font-size="16" fill="{col}" {F}>{mark}</text>'
            s += f'<text x="{x+74}" y="{y}" {F} font-size="19" fill="{INK}">{t}</text>'
    return s + '</svg>'

# Diagram 2: maturity staircase with "right target" marker
def d_stairs():
    lv = ['Ad hoc', 'Emerging', 'Defined', 'Managed', 'Optimized']
    s = '<svg viewBox="0 0 900 340" role="img" aria-label="Five maturity levels as steps, with the target set by business need">'
    for i, l in enumerate(lv):
        x = 20 + i * 172; h = 60 + i * 50; y = 300 - h
        fill = A if i == 2 else CARD
        tc = '#15150f' if i == 2 else INK
        s += f'<rect x="{x}" y="{y}" width="160" height="{h}" rx="8" fill="{fill}" stroke="{LINE}"/>'
        s += f'<text x="{x+16}" y="{y+34}" {M} font-size="22" fill="{tc}">{i+1}</text>'
        s += f'<text x="{x+16}" y="{y+60}" {F} font-size="18" fill="{tc}">{l}</text>'
    s += f'<text x="364" y="{300-160-14}" {M} font-size="13" letter-spacing="1" fill="{A}">&#9660; TARGET</text>'
    s += f'<text x="20" y="330" {F} font-size="15" fill="{MUT}">Higher is not automatically better. Each step costs people, process and money.</text>'
    return s + '</svg>'

# Diagram 3: gap bars + dependency arrow
def d_gaps():
    rows = [('Data governance', 2, 3), ('Metadata management', 2, 4), ('Data quality', 2, 4), ('Analytics and AI', 1, 5)]
    s = '<svg viewBox="0 0 900 380" role="img" aria-label="Current and target maturity per capability; governance is small but blocks AI">'
    x0 = 250; u = 110
    for k in range(6):
        x = x0 + k * u
        s += f'<line x1="{x}" y1="20" x2="{x}" y2="300" stroke="{LINE}"/><text x="{x}" y="322" text-anchor="middle" {M} font-size="13" fill="{MUT}">{k}</text>'
    for i, (n, c, t) in enumerate(rows):
        y = 40 + i * 66
        s += f'<text x="{x0-16}" y="{y+22}" text-anchor="end" {F} font-size="17" fill="{INK}">{n}</text>'
        s += f'<rect x="{x0}" y="{y}" width="{t*u}" height="32" rx="5" fill="none" stroke="{A}" stroke-dasharray="5 4"/>'
        s += f'<rect x="{x0}" y="{y}" width="{c*u}" height="32" rx="5" fill="{A}"/>'
        s += f'<text x="{x0+t*u+12}" y="{y+22}" {M} font-size="14" fill="{MUT}">gap {t-c}</text>'
    # dependency arrow governance -> AI
    s += f'<path d="M{x0+3*u+70} 56 C 820 120, 820 200, {x0+5*u+70} 236" fill="none" stroke="#e07a5f" stroke-width="2.5" marker-end="url(#ah)"/>'
    s += '<defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#e07a5f"/></marker></defs>'
    s += f'<text x="{x0}" y="360" {F} font-size="15" fill="{MUT}"><tspan fill="{A}">&#9632;</tspan> current   <tspan fill="{A}">&#9633;</tspan> target   <tspan fill="#e07a5f">&#10230;</tspan> the small governance gap holds back the large AI gap</text>'
    return s + '</svg>'

# Diagram 4: dependency chain
def d_chain():
    steps = ['Ownership', 'Shared definitions', 'Quality standards', 'Trusted data', 'Analytics and AI']
    s = '<svg viewBox="0 0 900 150" role="img" aria-label="Dependency chain from ownership to analytics and AI">'
    w = 158; g = 27
    for i, t in enumerate(steps):
        x = 10 + i * (w + g)
        last = i == len(steps) - 1
        s += f'<rect x="{x}" y="30" width="{w}" height="76" rx="10" fill="{A if last else CARD}" stroke="{A}"/>'
        words = t.split(' ')
        lines = [t] if len(t) < 14 else [' '.join(words[:-1]), words[-1]] if len(words) > 1 else [t]
        for j, ln in enumerate(lines):
            yy = 74 + (j - (len(lines) - 1) / 2) * 22
            s += f'<text x="{x+w/2}" y="{yy}" text-anchor="middle" {F} font-size="17" fill="{"#15150f" if last else INK}">{ln}</text>'
        if not last:
            ax = x + w + 4
            s += f'<path d="M{ax} 68 L{ax+g-8} 68" stroke="{A}" stroke-width="2.5" marker-end="url(#ah2)"/>'
    s += '<defs><marker id="ah2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10z" fill="#c9966a"/></marker></defs>'
    s += f'<text x="10" y="140" {F} font-size="15" fill="{MUT}">Each step depends on the one before it. Skipping ahead pushes the problem downstream.</text>'
    return s + '</svg>'

# Diagram 5: year-one Gantt
def d_gantt():
    rows = [('Domains and ownership', 0, 1), ('Governance decision-making', 0, 2), ('Critical business definitions', 1, 2),
            ('Data quality standards', 1, 3), ('Pilot DQ monitoring', 2, 3), ('Expand monitoring and remediation', 3, 4)]
    s = '<svg viewBox="0 0 900 380" role="img" aria-label="Illustrative year-one roadmap by quarter">'
    x0 = 330; u = 140
    for q in range(4):
        x = x0 + q * u
        s += f'<rect x="{x}" y="10" width="{u-4}" height="34" rx="6" fill="{CARD}"/><text x="{x+u/2-2}" y="33" text-anchor="middle" {M} font-size="14" fill="{A}">Q{q+1}</text>'
        s += f'<line x1="{x}" y1="52" x2="{x}" y2="350" stroke="{LINE}"/>'
    for i, (n, a, b) in enumerate(rows):
        y = 64 + i * 48
        s += f'<text x="{x0-16}" y="{y+22}" text-anchor="end" {F} font-size="16" fill="{INK}">{n}</text>'
        s += f'<rect x="{x0+a*u+4}" y="{y+4}" width="{(b-a)*u-12}" height="28" rx="14" fill="{A}" opacity="{1 - i*0.09:.2f}"/>'
    s += f'<text x="{x0}" y="372" {F} font-size="15" fill="{MUT}">Illustrative only. Plan the first two quarters in detail; keep later quarters flexible.</text>'
    return s + '</svg>'

# Diagram 6: reassessment cycle
def d_cycle():
    import math
    st = ['Assess', 'Prioritize', 'Deliver', 'Measure', 'Reassess']
    cx, cy, R = 450, 190, 130
    s = '<svg viewBox="0 0 900 400" role="img" aria-label="Roadmap cycle: assess, prioritize, deliver, measure, reassess every 6 to 12 months">'
    s += f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{A}" stroke-width="2" stroke-dasharray="6 6"/>'
    s += f'<text x="{cx}" y="{cy-6}" text-anchor="middle" {M} font-size="14" letter-spacing="1" fill="{A}">EVERY</text><text x="{cx}" y="{cy+20}" text-anchor="middle" {F} font-size="22" fill="{INK}">6 to 12 months</text>'
    for i, t in enumerate(st):
        ang = -math.pi / 2 + i * 2 * math.pi / 5
        x = cx + R * math.cos(ang); y = cy + R * math.sin(ang)
        s += f'<rect x="{x-70}" y="{y-22}" width="140" height="44" rx="22" fill="{CARD}" stroke="{A}"/><text x="{x}" y="{y+6}" text-anchor="middle" {F} font-size="18" fill="{INK}">{t}</text>'
    s += f'<text x="{cx}" y="388" text-anchor="middle" {F} font-size="15" fill="{MUT}">Report outcomes, not completed projects.</text>'
    return s + '</svg>'

P = lambda t: f'<p>{t}</p>'
H = lambda t: f'<h2>{t}</h2>'

body = [E(STYLE)]
body += [P(x) for x in [
 "A company invests in a data catalog. Six months later, its finance and commercial teams are still arguing over how to calculate net revenue.",
 "The catalog is working as intended. Thousands of assets have been discovered, technical metadata is available, and lineage has been generated. By most implementation metrics, the project is a success.",
 "Yet the original business problem remains unresolved. Nobody has the authority to establish a common definition of revenue, and neither department is particularly interested in adopting the other's."]]
body.append(fig(d_split(), 'The same project, two scorecards.'))
body += [P(x) for x in [
 "This is a familiar situation in enterprise data management. Technology addresses one part of the problem, only to expose another that the organization wasn't prepared to deal with.",
 "According to Informatica's CDO Insights 2026 survey, 86% of companies planned to increase their investment in data management. Meanwhile, a survey of 565 data and analytics leaders by Precisely and Drexel University's LeBow College of Business found that 67% did not fully trust the data their organizations used for decision-making.",
 "There is clearly an appetite for investment. The harder question is whether organizations know where that investment will make the greatest difference.",
 "That's where building a data management roadmap gets interesting."]]
body.append(H("Before deciding where to go, figure out where you are"))
body += [P(x) for x in [
 "Ask a room full of department heads how mature their organization's data management practice is, and you'll probably receive a different answer from each of them.",
 "The technology team might point to a modern cloud architecture, automated data pipelines and a recently implemented catalog. The finance team might bring up the three days it spends reconciling numbers at the end of every month. The commercial team might complain that it cannot identify the same customer across two systems.",
 "All three perspectives are valid. They simply experience different parts of the organization's data landscape.",
 "A capability assessment brings those perspectives together. It requires looking beyond individual platforms and examining how the organization manages data across its lifecycle.",
 "At Incept, we approach this through twelve areas:"]]
caps = [('Data strategy', 'What does the business need its data to accomplish over the next few years?'),
 ('Data governance', 'Who has the authority to make decisions about data?'),
 ('Data quality', 'How do we identify poor-quality data, and who is responsible for fixing it?'),
 ('Documents and content', 'Can employees find and use information contained in documents, contracts and other unstructured sources?'),
 ('Metadata management', 'Do people understand what their data means and where it comes from?'),
 ('Security and privacy', 'Do we know where sensitive information resides and how it is protected?'),
 ('Master and reference data', 'Can we consistently identify a customer, product or supplier across systems?'),
 ('Data integration', 'How reliably does data move between applications and platforms?'),
 ('Data architecture', "Will our existing architecture support the organization's future needs?"),
 ('Data operations', 'How consistently do we manage data throughout its lifecycle?'),
 ('Reporting and business intelligence', 'Can different departments produce consistent answers to the same business question?'),
 ('Analytics and AI', 'Can we trust, govern and demonstrate the value of our analytical models?')]
body.append(table(['Capability', 'The question worth asking'], [[(a, None), (b, None)] for a, b in caps]))
body += [P(x) for x in [
 "These questions become more useful when they are broken down into specific, observable practices.",
 "Giving an organization a score of two out of five for data governance tells us surprisingly little. Establishing that seven of its ten critical data domains have no formally assigned owner tells us quite a lot.",
 "The second observation also gives us something we can act on."]]
body.append(H("How mature do you actually need to be?"))
body += [P(x) for x in [
 "Maturity assessments have an unfortunate tendency to turn into competitions.",
 "Once an organization sees a scale of one to five, there is an almost instinctive desire to reach five across every category. Anything less feels like settling for mediocrity.",
 "But maturity comes at a cost. It requires people, technology, processes and ongoing investment, and there is little reason to pursue it beyond what the business needs.",
 "A straightforward assessment scale might look something like this:"]]
lv = [('1. Ad hoc', 'Work is largely reactive and depends on individuals.'), ('2. Emerging', 'Some teams have established practices, but their adoption is inconsistent.'),
 ('3. Defined', 'Common processes and responsibilities have been established.'), ('4. Managed', 'Performance is monitored and accountability is clear.'),
 ('5. Optimized', 'The practice is continuously refined using feedback and measurable outcomes.')]
body.append(table(['Level', 'What it means in practice'], [[(a, None), (b, None)] for a, b in lv]))
body.append(fig(d_stairs(), 'Pick the level the business needs for each practice, not the top step.'))
body += [P(x) for x in [
 "The value of this exercise lies in deciding what the appropriate target should be for each practice.",
 "Consider a regional manufacturer and a bank developing AI models for lending decisions.",
 "The manufacturer may derive immediate value from improving product master data, inventory accuracy and supplier information. Advanced document management might be a relatively low priority.",
 "The bank, on the other hand, has considerably more reason to invest in model oversight, data lineage, security and the ability to explain how lending decisions are made.",
 "Both organizations could receive identical scores in their initial capability assessments and arrive at entirely different roadmaps.",
 "That would be a perfectly reasonable outcome.",
 "A good maturity target should have a business objective behind it. If nobody can explain what the organization gains by moving a capability from level three to level four, it is worth questioning whether that improvement belongs on the roadmap."]]
body.append(H("The biggest gap isn't necessarily the first one to fix"))
body.append(P("Suppose your capability assessment produces the following results:"))
g = [('Data governance', 2, 3), ('Metadata management', 2, 4), ('Data quality', 2, 4), ('Analytics and AI', 1, 5)]
body.append(table(['Capability', 'Current', 'Target', 'Gap'], [[(n, None), (str(c), 'n'), (str(t), 'n'), (str(t - c), 'n hi')] for n, c, t in g]))
body += [P(x) for x in [
 "Looking at the numbers alone, analytics and AI appears to be the obvious priority.",
 "But imagine trying to build a reliable customer intelligence platform when your organization has no agreed definition of an active customer, no clear ownership of customer data and inconsistent records across its source systems.",
 "The AI initiative will eventually encounter problems that cannot be resolved by the AI team.",
 "Someone will have to establish the definitions, resolve the inconsistencies and decide who is accountable for maintaining the underlying information.",
 "The relatively small gap in governance may therefore be holding back the considerably larger gap in analytics."]]
body.append(fig(d_gaps(), 'Gap size tells you how much work there is. Dependencies tell you when to do it.'))
body += [P(x) for x in [
 "This is why a capability assessment needs to be accompanied by a dependency analysis. The size of a gap tells you how much work might be required. Understanding its relationship with other capabilities helps you decide when that work should happen.",
 "In practice, there are usually foundational initiatives that enable other projects, relatively small improvements that can demonstrate immediate business value, and larger investments that become viable once certain prerequisites are in place."]]
body.append(fig(d_chain(), 'A typical dependency chain.'))
body.append(P("Agreeing on a common revenue definition, for example, might take far less time and investment than implementing an enterprise-wide data quality platform. Yet for a finance team that spends every month reconciling conflicting reports, it could be one of the most valuable initiatives on the entire roadmap."))
body.append(H("What a roadmap should actually contain"))
body += [P(x) for x in [
 "There is a considerable difference between writing <em>improve data quality</em> on a roadmap and committing to implement automated validation rules for the organization's five most critical data domains by the end of September.",
 "The latter raises questions that the former conveniently avoids.",
 "Which domains? Who determines the rules? Who investigates failures? What happens when a source system repeatedly produces incorrect data?",
 "Answering those questions is part of building the roadmap, rather than something to leave until implementation begins.",
 "A typical first year might look like this:"]]
rm = [('Q1', 'Establish data domains and assign ownership', 'Priority domains have formally appointed owners.'),
 ('Q1 to Q2', 'Establish governance decision-making', 'Governance council is operating with defined responsibilities.'),
 ('Q2', 'Standardize critical business definitions', 'Priority business terms are approved and published.'),
 ('Q2 to Q3', 'Establish data quality standards', 'Rules and thresholds are agreed with domain owners.'),
 ('Q3', 'Pilot automated data quality monitoring', 'Rules are operational in one priority domain.'),
 ('Q4', 'Expand monitoring and remediation', 'Additional domains are covered, with established issue resolution processes.')]
body.append(table(['Period', 'Initiative', 'Evidence of progress'], [[(a, None), (b, None), (c, None)] for a, b, c in rm]))
body.append(fig(d_gantt(), 'The same plan on a timeline.'))
body += [P(x) for x in [
 "This is an illustrative example, of course. Some organizations will already have several of these capabilities in place, while others will need more time to establish them.",
 "Every initiative should have an accountable owner, contributing teams, a realistic start and completion date, and a measurable outcome.",
 "For longer programs, an 18- to 36-month planning horizon can be useful. It gives leadership visibility into where the organization is heading without requiring every detail to be decided several years in advance.",
 "The first two quarters, however, deserve considerably more attention than the final two."]]
body.append(H("Don't leave the business out of the assessment"))
body += [P(x) for x in [
 "One of the more revealing exercises during a capability assessment is to ask IT and business stakeholders to evaluate the same practice independently.",
 "IT might consider data quality management to be relatively mature because validation rules are operational and dashboards are available.",
 "A business stakeholder might give it a much lower score because nobody investigates recurring issues, and employees continue correcting unreliable information manually.",
 "The disagreement is useful.",
 "It exposes the difference between having a technical capability and having that capability deliver a meaningful business outcome.",
 "Bringing business stakeholders into the assessment also changes the conversation around ownership. When a commercial leader participates in defining customer data standards, there is a much stronger basis for making that department accountable for maintaining them.",
 "Otherwise, data management gradually becomes an IT responsibility, even when many of the decisions involved are fundamentally business decisions."]]
body.append(H("Six months later"))
body += [P(x) for x in [
 "Perhaps the most overlooked part of a data management roadmap is deciding when to revisit it.",
 "Business priorities change. Acquisitions introduce new systems. Regulatory requirements evolve. An AI initiative that seemed distant eighteen months ago may suddenly become a leadership priority.",
 "The assumptions behind the original roadmap will inevitably change, too.",
 "Reassessing the organization's capabilities every six to twelve months provides an opportunity to determine whether the initiatives are delivering the intended improvements."]]
body.append(fig(d_cycle(), 'A roadmap is a cycle, not a one-time document.'))
body += [P(x) for x in [
 "More importantly, it gives leadership a better conversation to have about progress.",
 "Instead of reporting that a governance platform has been implemented, the team can demonstrate that critical data domains now have accountable owners, business definitions are consistently applied, and recurring quality issues are being identified and resolved.",
 "Those outcomes are considerably more meaningful than a list of completed technology projects.",
 "The roadmap itself may look different after each reassessment. That is healthy. A plan created eighteen months ago shouldn't take precedence over what the organization has learned since."]]
body.append(H("A roadmap worth following"))
body += [P(x) for x in [
 "When we work with organizations at Incept Data Solutions, the capability assessment is an opportunity to understand where their data practice is creating friction for the business and what can realistically be done about it.",
 'Sometimes that leads to an investment in <a href="/metadata-management">metadata management</a>, <a href="/data-quality">data quality</a> or <a href="/master-data-management-mdm">master data management</a>. Sometimes the more pressing requirement is to establish ownership, clarify responsibilities or make better use of technology the organization already has.',
 "The assessment helps determine which of those conversations needs to happen first.",
 "Ultimately, the quality of a data management roadmap is better judged by the problems it helps resolve than by the number of initiatives it contains.",
 "A year from now, your finance and commercial teams should be able to agree on what revenue means.",
 "That would be a good place to start.",
 "<em>Incept Data Solutions helps organizations assess their data management capabilities and develop actionable roadmaps spanning data governance, data quality, metadata management and AI readiness. </em><a href=\"/contact-us\"><strong>Connect with our team</strong></a><em> to discuss your organization's priorities.</em>"]]
open('body.html', 'w').write(''.join(body))
print(len(''.join(body)))
