const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+process.cwd()+'/'+(process.env.SCENE||'scene.html')+'');await p.evaluate(async()=>{for(const f of ['900 84px Mont','800 38px Mont','118px Anton','900 40px Cinzel','700 40px Cinzel']) await document.fonts.load(f);await document.fonts.ready;await Promise.all([...document.images].map(i=>i.decode().catch(()=>{})));});
await p.waitForFunction(()=>document.getElementById('img').complete);
const tm=JSON.parse(fs.readFileSync(process.env.TIMING||'timing.json'));await p.evaluate(t=>setup(t),tm);
const ts=process.argv.slice(2).map(Number);const out=process.env.OUT||'frames';fs.mkdirSync(out,{recursive:true});
if(ts.length){for(const t of ts){await p.evaluate(t=>render(t),t);await (await p.$('canvas')).screenshot({path:`${out}/t_${t.toFixed(2)}.png`});}}
else{const n=Math.round(parseFloat(process.env.DUR)*30);const i0=parseInt(process.env.FROM||'0'),i1=Math.min(n,parseInt(process.env.TO||String(n)));for(let i=i0;i<i1;i++){await p.evaluate(t=>render(t),i/30);await (await p.$('canvas')).screenshot({omitBackground:!!process.env.OMITBG,path:`${out}/f_${String(i).padStart(4,'0')}.png`});}}
await b.close();})();
