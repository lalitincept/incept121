const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({proxy:{server:process.env.HTTPS_PROXY}});const p=await b.newPage({ignoreHTTPSErrors:true});
for(const u of ['/blog','/blog-posts/human-in-the-loop-ai-agent-data-catalog']){
await p.goto('https://www.inceptds.com'+u,{waitUntil:'networkidle',timeout:60000});
const t=await p.evaluate(()=>document.body.innerText.match(/\b\d{2}[./]\d{2}[./]\d{4}\b/g));console.log(u,t);}
await b.close()})();
