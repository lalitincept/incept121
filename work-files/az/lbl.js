const {chromium}=require(process.env.PW);
(async()=>{const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium',proxy:{server:process.env.HTTPS_PROXY}});
const p=await b.newPage({viewport:{width:1440,height:900},ignoreHTTPSErrors:true});
await p.goto(process.argv[2]+'?z='+Date.now(),{waitUntil:'networkidle'});await p.waitForTimeout(6000);
console.log('label visible:',await p.evaluate(()=>{const l=document.querySelector('.az-label');return !!l&&getComputedStyle(l).display!=='none'}));
await (await p.$('.az-map')).screenshot({path:'nolabel.png'});await b.close()})();
