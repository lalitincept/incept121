const {chromium}=require(process.env.PW);
(async()=>{const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium',proxy:{server:process.env.HTTPS_PROXY}});
const ctx=await b.newContext({viewport:{width:1280,height:720},recordVideo:{dir:'vid2',size:{width:1280,height:720}}});
const p=await ctx.newPage();await p.goto('file://'+process.cwd()+'/prev4.html');await p.waitForTimeout(9000);
await p.screenshot({path:'map_end.png'});await ctx.close();await b.close()})();
