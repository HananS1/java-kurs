const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:1080,height:1920}});
p.on('console',m=>console.log('C:',m.text()));p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file://'+__dirname+'/'+(process.env.SCENE||'scene.html'));await p.waitForFunction('window.READY',null,{timeout:60000});
const list=process.env.TS?process.env.TS.split(',').map(Number):null;const N=+process.env.N||300;fs.mkdirSync(__dirname+'/'+(process.env.OUT||'f'),{recursive:true});
const ts=list||Array.from({length:N},(_,i)=>i/30);
for(let i=0;i<ts.length;i++){const d=await p.evaluate(t=>{draw(t);return document.getElementById('c').toDataURL('image/jpeg',0.94)},ts[i]);
fs.writeFileSync(`${__dirname}/${process.env.OUT||'f'}/f_${String(i).padStart(4,'0')}.jpg`,Buffer.from(d.split(',')[1],'base64'))}
await b.close()})();
