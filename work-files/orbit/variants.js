const {chromium}=require(process.env.PW);
const V={
 a_current:'',
 b_dimmed:`#orbit{filter:brightness(.5) saturate(.55)}
  .pulse{animation:none;background:#8a8170;box-shadow:none}.live-line{opacity:.6!important}`,
 c_dim_fade:`#orbit{filter:brightness(.55) saturate(.5)}
  .hero::after{content:"";position:absolute;inset:0;z-index:1;pointer-events:none;
   background:linear-gradient(90deg,#15150f 0%,#15150f 30%,rgba(21,21,15,.75) 50%,rgba(21,21,15,.25) 75%,rgba(21,21,15,.1) 100%)}
  .content{position:relative;z-index:2}
  .pulse{animation:none;background:#8a8170;box-shadow:none}.live-line{opacity:.55!important;z-index:2}`,
 d_pushed_right:`#orbit{filter:brightness(.6) saturate(.55);transform:translateX(16%) scale(.9);transform-origin:right center}
  .hero::after{content:"";position:absolute;inset:0;z-index:1;pointer-events:none;
   background:linear-gradient(90deg,#15150f 0%,#15150f 35%,rgba(21,21,15,.5) 60%,rgba(21,21,15,0) 85%)}
  .content{position:relative;z-index:2}
  .pulse{animation:none;background:#8a8170;box-shadow:none}.live-line{display:none}`
};
(async()=>{const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium',proxy:{server:process.env.HTTPS_PROXY}});
for(const [k,css] of Object.entries(V)){
 const p=await b.newPage({viewport:{width:1440,height:820},ignoreHTTPSErrors:true});
 await p.goto('https://lalitincept.github.io/incept121/incept-orbit-hero/?theme=dark&v='+Date.now(),{waitUntil:'networkidle',timeout:60000});
 if(css) await p.addStyleTag({content:css});
 await p.waitForTimeout(5000);
 await p.screenshot({path:k+'.jpg',type:'jpeg',quality:80});
 await p.close();}
await b.close()})();
