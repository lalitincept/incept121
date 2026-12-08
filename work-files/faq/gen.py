import json,sys,re
md=open('/home/user/incept121/faq/faq-preview.md').read()
pages={}
cur=None
for blk in md.split('\n## ')[1:]:
    head,rest=blk.split('\n',1)
    slug=head.split()[0]
    qs=re.findall(r'\*\*(.+?)\*\*\n(.+)',rest)
    pages[slug]=qs
def item(q,a):
    return {"type":"DivBlock","set_style":{"style_names":["Accordion Item"]},"children":[
      {"type":"DivBlock","set_style":{"style_names":["Accordion Title"]},"children":[
        {"type":"TextBlock","set_text":{"text":q}},
        {"type":"Image","set_style":{"style_names":["Accordion Arrow"]},"set_image_asset":{"image_asset_id":"6a95954e6e1fdd0ca43e85df","alt_text":"arrow up"}}]},
      {"type":"DivBlock","set_style":{"style_names":["Accordion Content Wrap"]},"children":[
        {"type":"DivBlock","set_style":{"style_names":["Accordion Content"]},"children":[
          {"type":"TextBlock","set_style":{"style_names":["Accordion Text"]},"set_text":{"text":a}}]}]}]}
def section(qs):
    return {"type":"Section","set_style":{"style_names":["Section"]},"children":[
     {"type":"DivBlock","set_style":{"style_names":["Container"]},"children":[
      {"type":"DivBlock","set_style":{"style_names":["FAQ Grid"]},"children":[
       {"type":"DivBlock","set_style":{"style_names":["Content","FAQ Title"]},"children":[
         {"type":"DivBlock","set_style":{"style_names":["Title"]},"children":[
           {"type":"TextBlock","set_style":{"style_names":["badge text"]},"set_text":{"text":"[Help & Support]"}},
           {"type":"Heading","set_heading_level":{"heading_level":2},"set_style":{"style_names":["H2"]},"set_text":{"text":"Frequently Asked Questions"}}]},
         {"type":"TextBlock","set_style":{"style_names":["Lead Text"]},"set_text":{"text":"If you don't see your question here, we're always available to help. Get in touch to discuss your needs or clarify how we work."}}]},
       {"type":"DivBlock","set_style":{"style_names":["Accordion"]},"children":[item(q,a) for q,a in qs]}]}]}]}
json.dump({k:v for k,v in pages.items()},open('pages.json','w'),indent=1)
mode,slug=sys.argv[1],sys.argv[2]
qs=pages[slug]
if mode=='items': print(json.dumps([item(q,a) for q,a in qs]))
else: print(json.dumps(section(qs)))
