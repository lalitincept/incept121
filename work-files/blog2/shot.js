const {chromium}=require(process.env.PW);
(async()=>{const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium',proxy:{server:process.env.HTTPS_PROXY}});
const p=await b.newPage({viewport:{width:1920,height:1080}});await p.goto('file://'+process.cwd()+'/'+(process.argv[2]||'cover.html')+'',{waitUntil:'networkidle'});await p.waitForTimeout(800);
await p.screenshot({path:'cover.png'});await b.close()})();
