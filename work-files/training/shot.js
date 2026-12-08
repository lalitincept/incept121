const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();for(const [w,n] of [[1440,'d'],[390,'m']]){const p=await b.newPage({viewport:{width:w,height:900}});await p.goto('file://'+process.cwd()+'/'+(process.argv[2]||'preview.html')+'');await p.screenshot({path:`pv_${n}.png`,fullPage:true});}await b.close()})();
