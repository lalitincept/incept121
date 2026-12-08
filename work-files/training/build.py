import json
def vid(title,tags,lvl,dur="0:00"):
    t=''.join(f'<span class="tv-tag">{x}</span>' for x in tags)
    return f'<div class="tv"><div class="tv-th"><span class="tv-soon">Video coming soon</span><span class="tv-play"></span></div><div class="tv-b"><b>{title}</b><div class="tv-tags">{t}<span class="tv-tag lv">{lvl}</span></div></div></div>'

hero='''<div class="dg"><section class="dg-hero"><div class="dg-wrap dg-hero-in"><div>
<p class="dg-eb">Training &amp; Adoption</p>
<h1>Training that turns governance into daily practice.</h1>
<p class="lede">Your catalog, quality rules and policies only pay back when people use them. We train every role at every stage, from first-time data users to stewards and platform experts, on your own framework and tools.</p>
<div class="dg-btns"><a class="dg-btn" href="/contact-us">Build your adoption plan</a><a class="dg-btn ghost" href="#role-map">Find your role's path</a></div>
</div><div class="hero-vid"><div class="tv-th"><span class="tv-soon">Intro video coming soon</span><span class="tv-play"></span></div></div></div></section></div>'''

gap='''<div class="dg"><section class="dg-sec alt"><div class="dg-wrap"><div class="dg-grid dg-g2" style="gap:56px;align-items:start">
<div><p class="dg-eb">Why it pays back</p><h2>The platform is bought. Adoption is where the return is.</h2></div>
<div style="display:grid;gap:18px"><p class="lede">A framework can be well designed and still fail at the point of use: a steward who cannot resolve a quality issue, an owner who sits on an access request, an analyst who rebuilds a report because they cannot find the trusted one.</p>
<p>Every one of those moments costs time, trust and the money already spent on governance. Training closes the gap, but only if it is built for each role and continues after go-live. That is what we do, and because our governance consultants and trainers are one team, the content is right about governance and built for how adults learn.</p></div>
</div>
<p class="dg-eb" style="margin-top:64px">What each stage gives you</p>
<div class="dg-grid dg-g4">
<div class="dg-card"><span class="dg-num">1 / Aware</span><h3>Buy-in</h3><p>People understand why governance exists, so they stop working around it.</p></div>
<div class="dg-card"><span class="dg-num">2 / Foundational</span><h3>One shared language</h3><p>The same definitions across teams, and fewer meetings about which number is right.</p></div>
<div class="dg-card"><span class="dg-num">3 / Practitioner</span><h3>Decisions without a bottleneck</h3><p>Owners and stewards act on their own instead of waiting for a central team.</p></div>
<div class="dg-card"><span class="dg-num">4 / Tool expert</span><h3>Return on the platform</h3><p>The catalog, quality and MDM tools you paid for are used every day, not just at launch.</p></div>
</div></div></section></div>'''

roles=[
 ("everyone","Everyone","Data literacy for every employee, so people can find, read and trust data before any governance role is involved.",
  [("What data is and why trust matters","Where data comes from and why the same number can differ."),("Reading data with confidence","Charts, definitions and asking the right questions."),("Finding trusted data","Using the catalog and certified assets in daily work."),None]),
 ("leader","Data leaders","For CDOs, governance leads and executive sponsors who set direction and make decisions.",
  [("Why governance, and what it costs to skip it","The business case in your terms."),("Your operating model","Roles, decision rights, councils and escalation."),("Running the program","KPIs, maturity goals and council decisions."),None]),
 ("owner","Data owners","For business leaders accountable for a data domain.",
  [("What ownership means","Accountability without doing the data work yourself."),("Policies and approvals","Access requests, classification and sign-off."),("Quality and access decisions","Setting quality targets and resolving disputes."),("Owner workflows in the platform","Approvals and reviews inside Informatica CDGC.")]),
 ("steward","Data stewards","For business and technical stewards who keep data defined, clean and documented.",
  [("What a steward does","Where stewardship sits in your operating model."),("Glossary and quality rules","Writing definitions and data quality rules that hold up."),("Day-to-day stewardship","Issue triage, root cause and working with owners."),("Steward tasks in the platform","CDGC curation, CDQ rules and MDM match and merge.")]),
 ("custodian","Custodians and developers","For engineers and IT teams who run the systems and pipelines.",
  [("Your part in governance","What custodians own and what they hand off."),("Lineage and metadata standards","Naming, tagging and documenting what you build."),("Building governed pipelines","Quality checks and lineage by design."),("Technical platform setup","CDGC scanners, CDQ rules and MDM configuration.")]),
 ("analyst","Analysts and data users","For analysts, report builders and business users who consume data.",
  [("Finding the trusted version","Certified data versus everything else."),("Glossary and certified assets","Reading definitions and lineage before you build."),("Requesting and sharing data","Access requests and data products through the marketplace."),("Search and request in the platform","Informatica Marketplace and catalog search.")]),
]
WHYS={'everyone': 'People stop rebuilding reports and arguing over numbers, and start using the data you already govern.', 'leader': 'Your governance budget turns into decisions made, not documents written, with measures you can report upward.', 'owner': 'Access and quality decisions get made in days instead of stalling in email, with a clear audit trail.', 'steward': 'Stewards fix root causes instead of firefighting, and the catalog stays trusted.', 'custodian': 'Pipelines arrive documented and governed by design, so there is less rework later.', 'analyst': 'Analysts find the certified version the first time, so fewer conflicting numbers reach leadership.'}
lv=["Aware","Foundational","Practitioner","Tool expert"]
tabs=''.join(f'<button class="rm-tab" role="tab" aria-selected="{"true" if i==0 else "false"}" data-r="{r[0]}">{r[1]}</button>' for i,r in enumerate(roles))
panels=''
for i,(k,name,intro,st) in enumerate(roles):
    cells=''
    for j,s in enumerate(st):
        if s: cells+=f'<div class="rm-st"><div class="lvl"><i>{j+1}</i>{lv[j]}</div><b>{s[0]}</b><span>{s[1]}</span></div>'
        else: cells+=f'<div class="rm-st na"><div class="lvl"><i>{j+1}</i>{lv[j]}</div><span>Not part of this track. Covered by the platform tracks for stewards, owners and custodians.</span></div>'
    vids=''.join(vid(f'{name}: {st[j][0]}' if st[j] else name,[name],lv[j]) for j in range(3) if st[j])
    panels+=f'<div class="rm-panel{" on" if i==0 else ""}" data-p="{k}"><p class="rm-intro">{intro}</p><p class="rm-why"><b>Why it pays off:</b> {WHYS[k]}</p><div class="rm-stages">{cells}</div><div class="rm-vids">{vids}</div></div>'
rolemap=f'''<div class="dg"><section class="dg-sec light" id="role-map"><div class="dg-wrap">
<div class="dg-head"><div><p class="dg-eb">Find your path</p><h2>One program, a clear path for every role.</h2></div><p>Pick a role to see what each stage covers, from first awareness to hands-on platform work. Terminology stays the same across every track.</p></div>
<div class="rm-tabs" role="tablist">{tabs}</div>{panels}
<div class="dg-btns" style="margin-top:28px"><a class="dg-btn ghost" href="/video-library">See all training videos</a></div>
</div></section>
<script>(function(){{var s=document.currentScript.parentNode;s.querySelectorAll('.rm-tab').forEach(function(b){{b.addEventListener('click',function(){{s.querySelectorAll('.rm-tab').forEach(function(x){{x.setAttribute('aria-selected',x===b?'true':'false')}});s.querySelectorAll('.rm-panel').forEach(function(p){{p.classList.toggle('on',p.getAttribute('data-p')===b.getAttribute('data-r'))}})}})}})}})();</script></div>'''


wins=[("Fortune 500 technology integrator","&ldquo;The new, next-generation data strategy has helped to accelerate adoption and increase ROI.&rdquo;","Dr. Justin S. Magruder, PhD","/customers/fortune-500-technology-integrator"),
("Leading biotech","Enterprise-wide adoption of a data quality service, with 100% data quality visibility across the business.","Data quality as a service","/customers/leading-biotech"),
("Leading insurance company","Stewards, owners and custodians defined with clear accountability. Decisions made 40% faster.","Governed data access","/customers/leading-insurance-company"),
("Biotech corporation","One platform and a central glossary, with improved onboarding for business users.","Platform consolidation","/customers/biotech-corporation"),
("Global biopharmaceutical leader","A self-service data marketplace launched to build a culture of data literacy.","Data marketplace","/customers/global-biopharmaceutical-leader"),
("Opella, BeOne Medicines, Dominion Energy","Complete persona-based training and adoption programs delivered for Opella and BeOne Medicines. Dominion Energy is in progress now.","Training and adoption programs","/contact-us")]
wc=''.join(f'<a class="dg-card win" href="{u}"><span class="dg-num">{t}</span><p class="win-q">{q}</p><span class="win-by">{b}</span><span class="more">{"Read the story" if u!="/contact-us" else "Ask us about these programs"} &rarr;</span></a>' for t,q,b,u in wins)
proofwins=f'''<div class="dg"><section class="dg-sec alt"><div class="dg-wrap"><div class="dg-head"><div><p class="dg-eb">Proof</p><h2>Adoption that shows up in the results.</h2></div><p>Training is part of every program we deliver. These are client results where people taking up governance made the difference.</p></div><div class="dg-grid dg-g3">{wc}</div><div class="dg-btns"><a class="dg-btn" href="/contact-us">Build your adoption plan</a><a class="dg-btn ghost" href="/customers">See all case studies</a></div></div></section></div>'''

deliver=[("Framework and operating model training","Your roles, decision rights, councils, policies and maturity goals, aligned with DAMA-DMBOK knowledge areas."),
("Role-based learning tracks","Tracks for leaders, owners, stewards, custodians and data users, each from aware to tool expert."),
("Platform enablement","Hands-on training on Informatica CDGC, CDQ, Marketplace and MDM: how governance runs inside the tool, not just where to click."),
("E-learning for your LMS","Self-paced SCORM courses with lessons, videos, quizzes and real use cases, tested in your LMS and handed over editable."),
("Guides and video libraries","Client-branded guides and short videos built on your environment, for help at the moment of need."),
("Knowledge hub and hypercare","A governance hub on SharePoint, plus office hours, Q&amp;A and adoption campaigns after go-live.")]
cards=''.join(f'<div class="dg-card"><span class="dg-num">0{i+1}</span><h3>{a}</h3><p>{b}</p></div>' for i,(a,b) in enumerate(deliver))
deliver_html=f'''<div class="dg"><section class="dg-sec"><div class="dg-wrap"><div class="dg-head"><div><p class="dg-eb">What we deliver</p><h2>Everything a role needs to adopt governance.</h2></div><p>Pick what fits your program. Most clients combine live sessions, e-learning and on-demand videos across a phased rollout.</p></div><div class="dg-grid dg-g3">{cards}</div></div></section></div>'''

watch_v=[("What is data governance, in five minutes",["Everyone"],"Aware"),("A day in the life of a data steward",["Data stewards"],"Foundational"),("Writing a data quality rule that holds up",["Data stewards"],"Practitioner"),("Finding certified data in the catalog",["Analysts"],"Foundational"),("Approving an access request as a data owner",["Data owners"],"Practitioner"),("Informatica CDGC: curating a glossary term",["Data stewards"],"Tool expert")]
wv=''.join(vid(a,b,c) for a,b,c in watch_v)
watch=f'''<div class="dg"><section class="dg-sec light"><div class="dg-wrap"><div class="dg-head"><div><p class="dg-eb">Watch</p><h2>Short videos, one topic at a time.</h2></div><p>A sample from our training library. Each video is tagged by role, topic and level, so learners go straight to what they need.</p></div><div class="dg-grid dg-g3">{wv}</div><div class="dg-btns"><a class="dg-btn" href="/video-library">Browse the full video library</a></div></div></section></div>'''

steps=[("Discovery","We assess your governance structure, roles, platforms, existing training and adoption maturity."),("Training framework","We define personas, levels, learning objectives and goals for every track."),("Stakeholder sign-off","Your stakeholders approve the framework before content is built."),("Curriculum build","Lessons, videos, quizzes and use cases, each reviewed for accuracy and consistency."),("Guides, demos and LMS","User guides and demo videos, plus SCORM packages published to your LMS after testing."),("Hub and improvement","We launch your knowledge hub and review content on a set schedule as things change.")]
st=''.join(f'<div class="dg-card"><span class="dg-num">Step {i+1}</span><h3>{a}</h3><p>{b}</p></div>' for i,(a,b) in enumerate(steps))
qa=["Governance accuracy review","Traceability to your framework and terminology","Instructional design review","Accessibility review of e-learning","SCORM and LMS testing","Pilot with a small user group before rollout"]
how=f'''<div class="dg"><section class="dg-sec alt"><div class="dg-wrap"><div class="dg-head"><div><p class="dg-eb">How we build it</p><h2>From discovery to a program that lasts.</h2></div><p>Six steps, with your stakeholders approving the framework before any content is built.</p></div><div class="dg-steps">{st}</div>
<div class="dg-card" style="margin-top:18px;flex-direction:row;flex-wrap:wrap;gap:24px;align-items:flex-start"><div style="flex:1 1 260px"><p class="dg-eb" style="margin-bottom:10px">Quality checks</p><h3>Checked before anything reaches learners.</h3></div><ul class="dg-list" style="flex:2 1 420px;grid-template-columns:repeat(2,1fr);color:#e2ddcf">{''.join(f'<li>{q}</li>' for q in qa)}</ul></div>
</div></section></div>'''

fm=[("Live instructor-led sessions","Scenario-based learning for each role, recorded for onboarding"),("Train-the-trainer","Building your own team's capacity to run the program"),("Self-paced e-learning","Broad audiences, new joiners and refreshers through your LMS"),("On-demand guides and videos","Help at the moment of need"),("Blended programs","Live, self-paced and on-demand across a phased rollout")]
rows=''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a,b in fm)
kp=[("Reaction","Feedback after every session and module."),("Learning","Pre and post knowledge checks in live sessions and e-learning."),("Behavior","A short follow-up 60 to 90 days later to confirm practices are applied."),("Adoption","Measures agreed up front, such as stewardship participation and catalog usage.")]
kph=''.join(f'<div><b>{a}</b><span>{b}</span></div>' for a,b in kp)
formats=f'''<div class="dg"><section class="dg-sec light"><div class="dg-wrap"><div class="dg-grid dg-g2" style="gap:48px;align-items:start">
<div><p class="dg-eb">Delivery formats</p><h2 style="font-size:clamp(28px,3vw,40px)">Live, self-paced or both.</h2><table class="fm-table"><tr><th>Format</th><th>Best for</th></tr>{rows}</table></div>
<div><p class="dg-eb">Measurement</p><h2 style="font-size:clamp(28px,3vw,40px)">We measure adoption, not attendance.</h2><p style="margin-bottom:20px">Every program is measured with the Kirkpatrick model, scaled to what can be tracked credibly.</p><div class="kp">{kph}</div></div>
</div></div></section></div>'''

oc=["Faster onboarding across governance roles","Higher platform adoption","More stewardship participation","Stronger glossary and catalog use","Less reliance on support teams","Adoption that lasts past go-live"]
proof=f'''<div class="dg"><section class="dg-sec"><div class="dg-wrap"><p class="dg-eb">What changes</p>
<p class="big-quote">Data owners stop guessing. Stewards stop firefighting. Developers stop reinventing. Business users stop asking where to find things.</p>
<div class="oc">{''.join(f'<div>{o}</div>' for o in oc)}</div>
</div></section></div>'''

faqs=[("What should a data governance training program include?","Four things: training on your own governance framework and roles; role-based tracks for owners, stewards, custodians and data users; hands-on enablement on the platforms people use daily; and adoption support after go-live. We build all four, from foundational to advanced, measured through knowledge checks and follow-up."),
("Is this only for governance roles, or for everyone?","Both. The everyone track builds data literacy across the organization, so people can find, read and trust data. Governance roles then build on that with their own tracks."),
("How do you train data stewards?","Through a track built around the work stewards actually do: managing data assets, applying quality rules, maintaining glossary and metadata standards, and working with owners and custodians. It combines live sessions, exercises on your own data scenarios, e-learning, job aids and office hours after go-live."),
("Is the training aligned with DAMA-DMBOK?","Yes. Curricula align with DAMA-DMBOK knowledge areas including governance, quality, metadata, architecture, and master and reference data. Our team includes CDMP-certified practitioners."),
("Can you train our teams on our own framework rather than a generic one?","Yes, and we recommend it. We build training around your operating model, roles, decision rights, policies and terminology. Where the framework is still changing, we schedule content checkpoints."),
("Do you build SCORM e-learning for our LMS?","Yes. We confirm the SCORM version your LMS needs, test a prototype and complete acceptance testing before rollout. Courses are handed over in an editable format."),
("Which platforms do you provide enablement for?","Informatica CDGC, CDQ, Marketplace and MDM, with training focused on how governance processes run inside each platform."),
("How do you measure whether training worked?","With the Kirkpatrick model: feedback after each session, pre and post knowledge checks, a follow-up 60 to 90 days later, and adoption measures agreed at the start."),
("Which certifications should our data and AI governance team consider?","Start with role-based learning: data literacy works best when data management ideas are broken down by persona, with clear outcomes for owners, stewards and consumers. For formal credentials, DAMA International's Certified Data Management Professional (CDMP) is widely recognized for data management, and the IAPP's Artificial Intelligence Governance Professional (AIGP) covers AI governance. Hands-on program work is what builds the real skill."),
("Do you support teams after go-live?","Yes. Office hours, Q&amp;A sessions, knowledge transfer and adoption campaigns such as newsletters and success stories, so governance becomes a habit rather than a one-time event.")]
fq=''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in faqs)
faq=f'''<div class="dg"><section class="dg-sec light"><div class="dg-wrap"><p class="dg-eb">FAQ</p><h2>Training questions we hear most.</h2><div class="dg-faq" style="margin-top:40px">{fq}</div></div></section>
<section class="dg-cta"><div class="dg-wrap"><p class="dg-eb">Get started</p><h2>Give every role the confidence to make governance daily work.</h2><p class="lede">Tell us your roles, platforms and timeline. We will come back with a first adoption plan.</p><div class="dg-btns"><a class="dg-btn" href="/contact-us">Build your adoption plan</a><a class="dg-btn ghost" href="/lp/free-5-day-discovery">Free 5-Day Discovery</a></div></div></section></div>'''

out={"hero":hero,"gap_rolemap":gap+rolemap,"proofwins":proofwins,"deliver_watch":deliver_html+watch,"how_formats":how+formats,"proof_faq":proof+faq}
for k,v in out.items(): print(k,len(v))
json.dump(out,open('embeds.json','w'))
schema={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a.replace('&amp;','&')}} for q,a in faqs]}
json.dump(schema,open('schema.json','w'))
