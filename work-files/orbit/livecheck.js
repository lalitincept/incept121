const {chromium}=require(process.env.PW);
(async()=>{const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium',proxy:{server:process.env.HTTPS_PROXY}});
const p=await b.newPage({viewport:{width:1440,height:820},ignoreHTTPSErrors:true});
await p.goto('https://www.inceptds.com/?z='+Date.now(),{waitUntil:'networkidle',timeout:60000});
await p.waitForTimeout(8000);
const f=p.frames().find(x=>x.url().includes('incept-orbit-hero'));
console.log(f?await f.evaluate(()=>getComputedStyle(document.getElementById('orbit')).filter):'no frame');
await p.screenshot({path:'live_home.jpg',type:'jpeg',quality:75});
await b.close()})();
