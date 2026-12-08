const {chromium}=require(process.env.PW);
(async()=>{const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium',proxy:{server:process.env.HTTPS_PROXY}});
for(const [n,w] of [['d',1440],['m',390]]){const p=await b.newPage({viewport:{width:w,height:900},ignoreHTTPSErrors:true});
await p.goto('https://www.inceptds.com/data-governance?y='+Date.now(),{waitUntil:'networkidle',timeout:60000});await p.waitForTimeout(2000);
const el=await p.$('#playbook');console.log(n,!!el,await p.evaluate(()=>document.documentElement.scrollWidth));await el.screenshot({path:'lpb_'+n+'.png'});}
await b.close()})();
