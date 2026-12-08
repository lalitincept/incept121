const {chromium}=require(process.env.PW);
(async()=>{const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium',proxy:{server:process.env.HTTPS_PROXY,bypass:'localhost,127.0.0.1'}});
const ctx=await b.newContext({viewport:{width:1280,height:720},ignoreHTTPSErrors:true,recordVideo:{dir:'vid',size:{width:1280,height:720}}});
const p=await ctx.newPage();
await p.goto('http://127.0.0.1:8766/incept-orbit-hero/?theme=dark',{waitUntil:'networkidle',timeout:60000});
await p.waitForTimeout(12000);
await p.screenshot({path:'new_still.jpg',type:'jpeg',quality:80});
console.log(await p.evaluate(()=>[document.getElementById('count').textContent,getComputedStyle(document.getElementById('orbit')).filter]));
await ctx.close();await b.close()})();
