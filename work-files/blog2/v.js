const {chromium}=require(process.env.PW);
(async()=>{const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium',proxy:{server:process.env.HTTPS_PROXY}});
const p=await b.newPage({viewport:{width:1440,height:900},ignoreHTTPSErrors:true});
await p.goto(process.argv[2],{waitUntil:'networkidle'});await p.waitForTimeout(2500);
await p.screenshot({path:'live_top.png'});await b.close()})();
