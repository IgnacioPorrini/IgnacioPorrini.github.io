const {chromium}=require('/opt/node22/lib/node_modules/playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox','--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:1200,height:630}});
for(const f of fs.readdirSync('h').filter(f=>f.includes(process.argv[2]||''))){await p.goto('file:///home/claude/og/h/'+f);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(60);
const o=await p.evaluate(()=>{const t=document.querySelector('.t'),r=document.createRange();r.selectNodeContents(t);const b=r.getBoundingClientRect();return [b.height>540?'ALTO '+b.height:'',t.scrollWidth>t.clientWidth+1?'ANCHO '+t.scrollWidth:'',b.top<40?'arriba '+b.top:''].join('')});if(o)console.log(f,o);
await p.screenshot({path:'o/'+f.replace('.html','.png')})}await b.close()})()
