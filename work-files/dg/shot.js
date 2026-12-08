const { chromium } = require('/opt/node22/lib/node_modules/playwright');
(async()=>{const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium',proxy:{server:process.env.HTTPS_PROXY,bypass:'<-loopback>'}});
for(const w of [1440,390]){const c=await b.newContext({viewport:{width:w,height:900},deviceScaleFactor:0.5,ignoreHTTPSErrors:true});const pg=await c.newPage();
await pg.goto('file://'+process.cwd()+'/prev.html');await pg.waitForTimeout(2500);
const H=await pg.evaluate(()=>document.body.scrollHeight);let n=0;
for(let y=0;y<H;y+=2400){await pg.screenshot({path:'p'+w+'_'+(n++)+'.png',fullPage:true,clip:{x:0,y,width:w,height:Math.min(2400,H-y)}});}
console.log(w,H,n);await c.close();}
await b.close();})();
