const {chromium}=require(process.env.PW);
(async()=>{const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium',proxy:{server:process.env.HTTPS_PROXY}});
for(const [n,w,h] of [['d',1440,900],['m',390,844]]){const p=await b.newPage({viewport:{width:w,height:h},ignoreHTTPSErrors:true});
await p.goto('https://www.inceptds.com/data-governance?x='+Date.now(),{waitUntil:'networkidle',timeout:60000});await p.waitForTimeout(2500);
const info=await p.evaluate(()=>({h1:document.querySelector('h1')?.innerText,agents:!!document.querySelector('#agents')&&document.querySelector('#agents').offsetHeight,dg:document.querySelectorAll('.dg').length,H:document.body.scrollHeight,sw:document.documentElement.scrollWidth}));console.log(n,JSON.stringify(info));
const H=Math.min(info.H,16000);for(let y=0,i=0;y<H;y+=2400,i++)await p.screenshot({path:`live_${n}${i}.png`,clip:{x:0,y,width:w,height:Math.min(2400,H-y)},fullPage:true});}
await b.close()})();
