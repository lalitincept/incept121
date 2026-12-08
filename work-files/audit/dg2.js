const { chromium } = require('/opt/node22/lib/node_modules/playwright');
(async()=>{const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium',proxy:{server:process.env.HTTPS_PROXY}});
const ctx=await b.newContext({viewport:{width:1440,height:900},ignoreHTTPSErrors:true,deviceScaleFactor:0.5});const pg=await ctx.newPage();
await pg.goto('https://www.inceptds.com/data-governance?v='+Date.now(),{waitUntil:'load'});await pg.waitForTimeout(1500);
for(let i=0;i<60;i++){await pg.mouse.wheel(0,700);await pg.waitForTimeout(60);}await pg.waitForTimeout(1500);
const H=await pg.evaluate(()=>document.body.scrollHeight);let n=0;
for(let y=0;y<H;y+=1800){await pg.screenshot({path:'s'+(n++)+'.png',fullPage:true,clip:{x:0,y,width:1440,height:Math.min(1800,H-y)}});}
console.log(n);await b.close();})();
