const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/'+(process.env.SCENE||'scene.html'));await p.evaluate(async()=>{await document.fonts.load('100px AN');await document.fonts.load('100px CAP');await document.fonts.load('100px LG');await document.fonts.load('100px GH');await document.fonts.ready;await Promise.all([...document.querySelectorAll('image')].map(i=>new Promise(r=>{const im=new Image();im.onload=im.onerror=r;im.src=i.getAttribute('href');})));});
await p.waitForTimeout(500);
const ts=process.argv.slice(2).map(Number);const out=process.env.OUT||__dirname+'/test';fs.mkdirSync(out,{recursive:true});
if(ts.length){for(const t of ts){await p.evaluate(t=>render(t),t);await p.screenshot({path:`${out}/t_${t}.png`});}}
else{const n=Math.round(parseFloat(process.env.DUR)*30);for(let i=0;i<n;i++){await p.evaluate(t=>render(t),i/30);await p.screenshot({path:`${out}/f_${String(i).padStart(4,'0')}.png`});}}
await b.close();})();
