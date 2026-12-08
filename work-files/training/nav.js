const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({proxy:{server:process.env.HTTPS_PROXY}});const p=await b.newPage({viewport:{width:1440,height:900},ignoreHTTPSErrors:true});
await p.goto('https://incepts-dapper-site-5ba81249d1268cc9a32.webflow.io/training-and-enablement?z='+Date.now(),{waitUntil:'networkidle',timeout:60000});
const t=p.locator('.w-dropdown-toggle',{hasText:'Resources'}).first();await t.hover();await t.click();await p.waitForTimeout(800);
await p.screenshot({path:'nav.png',clip:{x:0,y:0,width:1440,height:500}});
console.log(await p.locator('a',{hasText:'Video Library'}).first().getAttribute('href'));
console.log('proof cards',await p.locator('.win').count());
await b.close()})();
