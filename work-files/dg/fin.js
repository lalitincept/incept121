const {chromium}=require(process.env.PW);
(async()=>{const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium',proxy:{server:process.env.HTTPS_PROXY}});
const p=await b.newPage({viewport:{width:1440,height:900},ignoreHTTPSErrors:true});
await p.goto('https://www.inceptds.com/data-governance?f='+Date.now(),{waitUntil:'networkidle',timeout:60000});
console.log(await p.evaluate(()=>[document.querySelectorAll('.dg-hero .dg-proof').length,document.querySelectorAll('.dg-proof').length,document.body.innerText.includes('Teradyne')]));
const plat=await p.$('text=Governance on the platform you already own.');const sec=await plat.evaluateHandle(e=>e.closest('section'));await sec.screenshot({path:'fin_plat.png'});
const d=await p.$$('.pb-pyr div');await d[2].hover();await p.waitForTimeout(400);await (await p.$('.pb-pyr')).screenshot({path:'fin_pyr.png'});
await b.close()})();
