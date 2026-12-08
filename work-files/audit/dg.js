const { chromium } = require('/opt/node22/lib/node_modules/playwright'); const fs=require('fs');
(async()=>{const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium',proxy:{server:process.env.HTTPS_PROXY},ignoreHTTPSErrors:true});
for(const w of [1440,390]){const ctx=await b.newContext({viewport:{width:w,height:900},ignoreHTTPSErrors:true});const pg=await ctx.newPage();
await pg.goto('https://www.inceptds.com/data-governance?v='+Date.now(),{waitUntil:'load'});await pg.waitForTimeout(1500);
for(let i=0;i<60;i++){await pg.mouse.wheel(0,700);await pg.waitForTimeout(60);}await pg.waitForTimeout(1500);
await pg.screenshot({path:'dg'+w+'.png',fullPage:true});
if(w==1440){fs.writeFileSync('dg.txt',await pg.evaluate(()=>document.title+'\n'+(document.querySelector('meta[name=description]')||{}).content+'\n=====\n'+document.body.innerText));
console.log(await pg.evaluate(()=>JSON.stringify({h:document.body.scrollHeight,imgs:[...document.querySelectorAll('img')].filter(i=>i.offsetWidth>60).map(i=>i.src.split('/').pop().slice(0,45)+' '+i.offsetWidth+'x'+i.offsetHeight)})));}
else console.log('mobile',await pg.evaluate(()=>document.documentElement.scrollWidth+' '+document.body.scrollHeight));
await ctx.close();}
await b.close();})();
