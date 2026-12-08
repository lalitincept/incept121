import json
V=[("What is data governance, in five minutes","everyone","Everyone","Governance basics","Aware"),
("Why the same number can differ","everyone","Everyone","Data literacy","Aware"),
("Reading data with confidence","everyone","Everyone","Data literacy","Foundational"),
("Finding certified data in the catalog","analyst","Analysts and data users","Metadata and catalog","Foundational"),
("Your governance operating model","leader","Data leaders","Governance basics","Foundational"),
("What a data owner signs off","owner","Data owners","Governance basics","Foundational"),
("Approving an access request","owner","Data owners","Informatica CDGC","Tool expert"),
("A day in the life of a data steward","steward","Data stewards","Stewardship","Foundational"),
("Writing a data quality rule that holds up","steward","Data stewards","Data quality","Practitioner"),
("Curating a glossary term in CDGC","steward","Data stewards","Informatica CDGC","Tool expert"),
("Building a CDQ rule","custodian","Custodians and developers","Informatica CDQ","Tool expert"),
("Match and merge in Informatica MDM","steward","Data stewards","Informatica MDM","Tool expert"),
("Lineage and metadata standards for engineers","custodian","Custodians and developers","Metadata and catalog","Foundational"),
("Requesting data in the Marketplace","analyst","Analysts and data users","Informatica Marketplace","Tool expert"),
("Governing AI use cases","leader","Data leaders","AI governance","Practitioner")]
cards=''.join(f'<div class="tv" data-role="{r}" data-topic="{t}" data-level="{l}"><div class="tv-th"><span class="tv-soon">Video coming soon</span><span class="tv-play"></span></div><div class="tv-b"><b>{n}</b><span class="tv-topic">{t}</span><div class="tv-tags"><span class="tv-tag">{rn}</span><span class="tv-tag lv">{l}</span></div></div></div>' for n,r,rn,t,l in V)
roles=[("","All roles"),("everyone","Everyone"),("leader","Data leaders"),("owner","Data owners"),("steward","Data stewards"),("custodian","Custodians and developers"),("analyst","Analysts and data users")]
topics=["Data literacy","Governance basics","Stewardship","Data quality","Metadata and catalog","Master data","AI governance","Informatica CDGC","Informatica CDQ","Informatica MDM","Informatica Marketplace"]
levels=["Aware","Foundational","Practitioner","Tool expert"]
opt=lambda vals:''.join(f'<option value="{v}">{v}</option>' for v in vals)
hero='''<div class="dg"><section class="dg-hero" style="padding-bottom:64px"><div class="dg-wrap"><p class="dg-eb">Resources</p><h1>Training video library.</h1><p class="lede">Short videos on data literacy, governance roles and Informatica tools. Filter by your role, the topic you need and your level.</p><div class="dg-btns"><a class="dg-btn ghost" href="/training-and-enablement">About our training programs</a></div></div></section></div>'''
lib=f'''<div class="dg"><section class="dg-sec light" style="padding-top:64px"><div class="dg-wrap">
<div class="vl-bar"><label>Role<select data-f="role">{''.join(f'<option value="{k}">{n}</option>' for k,n in roles)}</select></label><label>Topic<select data-f="topic"><option value="">All topics</option>{opt(topics)}</select></label><label>Level<select data-f="level"><option value="">All levels</option>{opt(levels)}</select></label><span class="vl-count"></span></div>
<div class="dg-grid dg-g3 vl-grid">{cards}</div>
<p class="vl-empty" style="display:none">No videos match these filters yet. Try another role or level.</p>
</div></section>
<section class="dg-cta"><div class="dg-wrap"><p class="dg-eb">Training for your teams</p><h2>Want these built on your own framework and tools?</h2><p class="lede">We create role-based videos, guides and e-learning on your environment and terminology.</p><div class="dg-btns"><a class="dg-btn" href="/contact-us">Talk to our training team</a><a class="dg-btn ghost" href="/training-and-enablement">See how our programs work</a></div></div></section>
<script>(function(){{var r=document.currentScript.parentNode,s=r.querySelectorAll('select'),c=r.querySelectorAll('.vl-grid .tv'),n=r.querySelector('.vl-count'),e=r.querySelector('.vl-empty');function f(){{var v={{}};s.forEach(function(x){{v[x.getAttribute('data-f')]=x.value}});var k=0;c.forEach(function(d){{var ok=(!v.role||d.dataset.role===v.role||d.dataset.role==='everyone'&&v.role==='')&&(!v.topic||d.dataset.topic===v.topic)&&(!v.level||d.dataset.level===v.level);d.style.display=ok?'':'none';if(ok)k++}});n.textContent=k+(k===1?' video':' videos');e.style.display=k?'none':'block'}}s.forEach(function(x){{x.addEventListener('change',f)}});var q=new URLSearchParams(location.search);s.forEach(function(x){{var p=q.get(x.getAttribute('data-f'));if(p)x.value=p}});f()}})();</script></div>'''
css='''.vl-bar{display:flex;flex-wrap:wrap;gap:16px;align-items:flex-end;margin-bottom:32px;padding:20px;background:#fff;border:1px solid #15150f;border-radius:10px}
.vl-bar label{display:flex;flex-direction:column;gap:6px;font-family:'Geist Mono',monospace;font-size:12px;text-transform:uppercase;letter-spacing:.05em;color:#15150f}
.vl-bar select{font-family:'Funnel Sans',Arial,sans-serif;font-size:16px;text-transform:none;letter-spacing:0;padding:10px 36px 10px 12px;border:1px solid #15150f;border-radius:6px;background:#fff;color:#15150f;min-width:200px}
.vl-count{margin-left:auto;font-family:'Geist Mono',monospace;font-size:13px;color:#3d3a31}
.tv-topic{font-size:14px;color:#6b6556}
.dg-sec.light .vl-empty{font-size:18px;color:#15150f}
@media (max-width:640px){.vl-bar select{min-width:0;width:100%}.vl-bar label{flex:1 1 100%}.vl-count{margin-left:0}}'''
json.dump({"hero":hero,"lib":lib,"css":css},open('lib.json','w'))
c=open('head.css').read()+css
open('lib_preview.html','w').write('<html><head><meta name=viewport content="width=device-width"><style>body{margin:0}'+c+'</style></head><body>'+hero+lib+'</body></html>')
