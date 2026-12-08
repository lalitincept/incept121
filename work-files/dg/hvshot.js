const {chromium}=require(process.env.PW);
(async()=>{const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium',proxy:{server:process.env.HTTPS_PROXY}});
for(const [n,w] of [['d',1440],['m',390]]){const p=await b.newPage({viewport:{width:w,height:900},ignoreHTTPSErrors:true});
await p.goto(process.argv[2]);await p.waitForTimeout(7000);console.log(n,await p.evaluate(()=>{const v=document.querySelector('video');return v&&[v.readyState,v.currentSrc.slice(-5),v.paused]}));await p.screenshot({path:'hv_'+n+'.png',clip:{x:0,y:0,width:w,height:w>500?1300:1500}});}
await b.close()})();
