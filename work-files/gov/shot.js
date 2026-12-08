const {chromium}=require(process.env.PW);
(async()=>{const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium',proxy:{server:process.env.HTTPS_PROXY}});
for(const u of ['government','government/government-staffing']){
const p=await b.newPage({viewport:{width:1440,height:900},ignoreHTTPSErrors:true});
await p.goto('https://www.inceptds.com/'+u+'?s='+Date.now(),{waitUntil:'networkidle',timeout:60000});
for(let y=0;y<30000;y+=800){await p.evaluate(y=>window.scrollTo(0,y),y);await p.waitForTimeout(120);}
await p.waitForTimeout(1500);
const imgs=await p.evaluate(()=>[...document.images].filter(i=>i.offsetWidth>0&&/logo|Frame|Document|dfd|Virginia-Beach_idx|ncdit|OMES|dss|50b96/i.test(i.src)).map(i=>{const r=i.getBoundingClientRect();return [i.src.split('/').pop(),Math.round(r.top+scrollY),Math.round(r.width)]}));
console.log('==',u);imgs.forEach(x=>console.log(x.join('  ')));
await p.screenshot({path:u.replace('/','_')+'.png',fullPage:true});await p.close();}
await b.close()})();
