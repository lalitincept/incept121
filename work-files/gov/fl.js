const {chromium}=require(process.env.PW);
(async()=>{const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium',proxy:{server:process.env.HTTPS_PROXY}});
for(const [n,w] of [['d',1440],['m',390]]){
const p=await b.newPage({viewport:{width:w,height:900},ignoreHTTPSErrors:true});
for(let i=0;i<12;i++){await p.goto('https://www.inceptds.com/government/government-staffing?f='+Date.now(),{waitUntil:'networkidle',timeout:60000});
if(await p.$('text=Florida Dept. of Management Services'))break;await p.waitForTimeout(15000);}
const h=await p.$('text=Florida Dept. of Management Services');console.log(n,!!h);
const nc=await p.$('text=North Carolina Dept. of Information Technology');
await nc.scrollIntoViewIfNeeded();await p.waitForTimeout(2500);
const grid=await nc.evaluateHandle(e=>e.closest('.div-block-118'));
const bb=await grid.boundingBox();const y=await p.evaluate(()=>scrollY);
await p.screenshot({path:'fl_'+n+'.png',fullPage:true,clip:{x:0,y:bb.y+y+bb.height-(w>500?800:1700),width:w,height:w>500?820:1720}});}
await b.close()})();
