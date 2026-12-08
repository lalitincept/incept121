const {chromium}=require(process.env.PW);
(async()=>{const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium'});
for(const [n,w] of [['d',1440],['m',390]]){const p=await b.newPage({viewport:{width:w,height:900}});
await p.goto('file://'+process.cwd()+'/pbprev.html');await p.waitForTimeout(500);await p.screenshot({path:'pb_'+n+'.png',fullPage:true});}
await b.close()})();
