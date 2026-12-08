const {chromium}=require(process.env.PW);
const fs=require('fs');
const paths=fs.readFileSync(process.argv[2],'utf8').trim().split('\n');
(async()=>{const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium',proxy:{server:process.env.HTTPS_PROXY}});
const out=[];
for(const path of paths){
 const p=await b.newPage({viewport:{width:1440,height:900},ignoreHTTPSErrors:true});
 try{
 await p.goto('https://www.inceptds.com'+path+'?a='+Date.now(),{waitUntil:'networkidle',timeout:60000});
 const r=await p.evaluate(()=>{
  const t=document.body.innerText;
  const vis=[...document.querySelectorAll('section,.section')].filter(s=>s.offsetHeight>0);
  return {
   title:document.title, h1:(document.querySelector('h1')||{}).innerText||'',
   words:t.split(/\s+/).length, height:document.body.scrollHeight,
   sections:vis.length,
   placeholders:(t.match(/\[[A-Z][A-Z \-]{3,}\]|lorem ipsum|This is some text|Heading|TBD|placeholder/gi)||[]).slice(0,5),
   emdash:(t.match(/—/g)||[]).length,
   nums:[...new Set((t.match(/\b(1[79]5\+?|179\+|70\+|510\+|over 190|190\+|30\+|175\+)\s?[A-Za-z]*/g)||[]))].slice(0,8),
   templateBits:['Testimonial','Parallax','Lifecycle','medium-rare'].filter(k=>document.body.innerHTML.includes(k)),
   brokenImgs:[...document.images].filter(i=>i.complete&&i.naturalWidth===0&&i.offsetWidth>0).length,
   noAlt:[...document.images].filter(i=>i.offsetWidth>40&&!i.alt).length,
   hasDgCustom:!!document.querySelector('.dg'),
   desc:(document.querySelector('meta[name=description]')||{}).content||''
  }});
 await p.screenshot({path:'shots/'+(path.replace(/\//g,'_')||'_home')+'.jpg',type:'jpeg',quality:45,clip:{x:0,y:0,width:1440,height:900}});
 out.push({path,...r});
 }catch(e){out.push({path,error:String(e).slice(0,100)})}
 await p.close();
}
fs.writeFileSync('audit.json',JSON.stringify(out,null,1));
await b.close()})();
