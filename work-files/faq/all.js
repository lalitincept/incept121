const {chromium}=require('playwright');const fs=require('fs');
const pages=JSON.parse(fs.readFileSync('pages.json'));
(async()=>{const b=await chromium.launch({proxy:{server:process.env.HTTPS_PROXY}});
const p=await b.newPage({viewport:{width:1440,height:900},ignoreHTTPSErrors:true});
for(const [slug,qs] of Object.entries(pages)){
 await p.goto('https://incepts-dapper-site-5ba81249d1268cc9a32.webflow.io'+slug+'?z='+Date.now(),{waitUntil:'networkidle',timeout:60000});
 for(const [q] of qs){
  if(slug=='/data-governance'){const n=await p.locator('summary',{hasText:q}).count();console.log(slug,n?'OK':'MISSING',q);continue}
  const t=p.locator('.accordion-title',{hasText:q});
  if(!await t.count()){console.log(slug,'MISSING',q);continue}
  await t.first().scrollIntoViewIfNeeded();await p.waitForTimeout(400);await t.first().click();await p.waitForTimeout(900);
  const h=await t.first().locator('xpath=following-sibling::div[1]').evaluate(e=>e.offsetHeight);
  console.log(slug,h>40?'OK':'NOOPEN '+h,q);
 }
 await p.screenshot({path:slug.replace(/\//g,'_')+'.png'});
}
await b.close()})();
