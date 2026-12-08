const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1440,height:900}});await p.goto('file://'+process.cwd()+'/lib_preview.html');await p.selectOption('select[data-f=role]','steward');await p.screenshot({path:'lib_d.png',fullPage:true});console.log(await p.textContent('.vl-count'));await b.close()})();
