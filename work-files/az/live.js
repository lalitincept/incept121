const {chromium}=require(process.env.PW);
(async()=>{const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium',proxy:{server:process.env.HTTPS_PROXY}});
for(const [n,w] of [['d',1440],['m',390]]){const p=await b.newPage({viewport:{width:w,height:900},ignoreHTTPSErrors:true});
await p.goto(process.argv[2]+'?z='+Date.now(),{waitUntil:'networkidle',timeout:60000});await p.waitForTimeout(6000);
console.log(n,JSON.stringify(await p.evaluate(()=>({h:document.body.scrollHeight,sw:document.documentElement.scrollWidth,opts:[...document.querySelectorAll('#az-sector option')].map(o=>o.text),nav:!!document.querySelector('.navbar,.w-nav'),broken:[...document.images].filter(i=>i.complete&&!i.naturalWidth).length,fields:[...document.querySelectorAll('#az-formbox input,#az-formbox select,#az-formbox textarea')].map(e=>e.name||e.type)}))));
await p.screenshot({path:'L_'+n+'.png',fullPage:true});
const f=await p.$('#talk-wrap');await f.screenshot({path:'L_form_'+n+'.png'});}
await b.close()})();
