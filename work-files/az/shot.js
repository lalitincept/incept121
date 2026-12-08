const {chromium}=require(process.env.PW);
(async()=>{const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium',proxy:{server:process.env.HTTPS_PROXY}});
for(const [n,w] of [['d',1440],['m',390]]){const p=await b.newPage({viewport:{width:w,height:900},ignoreHTTPSErrors:true});
await p.goto('file://'+process.cwd()+'/'+process.argv[2],{waitUntil:'networkidle'});await p.waitForTimeout(5000);
console.log(n,await p.evaluate(()=>[document.body.scrollHeight,document.documentElement.scrollWidth,[...document.images].filter(i=>!i.naturalWidth).length]));
await p.screenshot({path:'p_'+n+'.png',fullPage:true});}
await b.close()})();
