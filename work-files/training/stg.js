const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({proxy:{server:process.env.HTTPS_PROXY}});
for(const [u,n] of [['training-and-enablement','stg_tr'],['video-library','stg_lib']]){
 for(const [w,s] of [[1440,'d'],[390,'m']]){
 const p=await b.newPage({viewport:{width:w,height:900},ignoreHTTPSErrors:true});
 await p.goto('https://incepts-dapper-site-5ba81249d1268cc9a32.webflow.io/'+u+'?z='+Date.now(),{waitUntil:'networkidle',timeout:60000});
 await p.waitForTimeout(2000);
 if(u.startsWith('training')&&s=='d'){await p.click('button[data-r=steward]');console.log('steward panel visible:',await p.isVisible('.rm-panel[data-p=steward]'));}
 if(u=='video-library'&&s=='d'){await p.selectOption('select[data-f=level]','Tool expert');console.log('lib count:',await p.textContent('.vl-count'));}
 const ow=await p.evaluate(()=>document.documentElement.scrollWidth);console.log(n,s,'scrollWidth',ow);
 await p.screenshot({path:`${n}_${s}.png`,fullPage:true});await p.close();}}
await b.close()})();
