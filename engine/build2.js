// Video-Engine: liest ORDNER/plan.json + visemes.json und schreibt ORDNER/scene.html (render(t) pro Bild).
const fs = require('fs');
const DIR = process.argv[2];
const D = '/tmp/claude-0/s/523204879055/scratchpad/';
const { P, FIXED, FULL } = require(D + 'figur/figur11.js');
const PL = JSON.parse(fs.readFileSync(DIR + '/plan.json', 'utf8'));
const MOUTH = JSON.parse(fs.readFileSync(DIR + '/visemes.json', 'utf8'));
const VL = ['rest', 'A', 'E', 'I', 'O', 'U', 'F', 'M', 'C'];
const OL = 'stroke="#111" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"';

const LIB = require('./art.js');
const ITEMS = PL.ITEMS; // id -> Art
const ART = {}, BLOB = {}, DIM = {};
for (const id in ITEMS) { const k = ITEMS[id]; ART[id] = LIB.ART[k](id); BLOB[id] = LIB.COL[k]; DIM[id] = LIB.DIM[k]; }
const IDS = Object.keys(ITEMS);
// ---------- Spuren aus den Zuständen ----------
const F = 0.2, TR = {}, ARR = {}, BL = [];
for (const id of IDS) {
  const st = []; let vis = false, cur = null, seen = false, blobStart = null;
  PL.STATES.forEach(([t, S], n) => {
    const p = S[id];
    if (p && !vis) {
      if (seen) st.push({ t, dur: 0, x: 1700, y: p[1], s: p[2], e: 'io' });
      st.push({ t, dur: F, x: p[0], y: p[1], s: p[2], e: 'out' }, { t: t + F + .02, dur: .8, x: p[0], y: p[1], s: p[2] * 1.05, e: 'out' });
      (ARR[id] = ARR[id] || []).push(t); vis = true; seen = true;
    } else if (p && vis && (p[0] !== cur[0] || p[1] !== cur[1] || p[2] !== cur[2])) {
      st.push({ t, dur: .28, x: p[0], y: p[1], s: p[2], e: 'io' });
    } else if (!p && vis) { st.push({ t: t - .02, dur: .2, x: -700, y: cur[1], s: cur[2], e: 'in' }); vis = false; }
    if (p && (!cur || !vis || p !== cur)) {}
    // Pinselfleck pro ruhiger Position
    const changed = !p || !cur || p[0] !== cur[0] || p[1] !== cur[1] || p[2] !== cur[2];
    if (blobStart && changed) { BL.push([id, ...blobStart.p, blobStart.t, t]); blobStart = null; }
    if (p && changed) blobStart = { p, t: t + .18 };
    cur = p || cur;
  });
  if (blobStart) BL.push([id, ...blobStart.p, blobStart.t, 999]);
  TR[id] = st;
}
const trJs = '{' + IDS.map(id => `${id}:[${TR[id].map(k => `{t:${k.t},dur:${k.dur},x:${k.x},y:${k.y},s:${k.s},ease:${k.e}}`).join(',')}]`).join(',') + '}';

// ---------- Bausteine ----------
const speed = (id, w, h) => `<g>${[0, 1, 2, 3].map(i => `<path id="sp_${id}_${i}" d="" stroke="${BLOB[id]}" stroke-width="9" stroke-linecap="round" filter="brightness(.7)"/>`).join('')}</g>`;
const item = id => `<g id="${id}" style="display:none"><g filter="url(#mb_${id})"><g filter="url(#sh)">${ART[id]}</g></g>${speed(id, DIM[id][0], DIM[id][1])}</g>`;
const mb = id => `<filter id="mb_${id}" x="-50%" y="-20%" width="200%" height="140%"><feGaussianBlur id="mbb_${id}" stdDeviation="0 0"/></filter>`;
const blobLayer = BL.map(([id, x, y, s, t0, t1], n) => { const w = DIM[id][0], h = DIM[id][1] + 40, N = Math.ceil(h / 58);
  return `<g id="bl${n}" transform="translate(${x} ${y}) scale(${s})" style="display:none"><g filter="url(#brush)" opacity=".75">` +
  Array.from({ length: N }, (_, i) => `<path class="st" data-i="${i}" pathLength="100" stroke-dasharray="100" stroke-dashoffset="100" d="M${-w * 0.8 + ((i * 37) % 5) * 9 - 10} ${-h + 18 + i * 58} C${-w * 0.3} ${-h + 2 + i * 58} ${w * 0.3} ${-h + 34 + i * 58} ${w * 0.82 - ((i * 53) % 7) * 7 + 12} ${-h + 14 + i * 58}" stroke="${BLOB[id]}" stroke-width="72" stroke-linecap="round" fill="none"/>`).join('') + `</g></g>`; }).join('');
const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');
const tagSvg = ([id, text, bg, fg, x, y, rot]) => { const fsz = 66, w = Math.round(text.length * fsz * 0.47 + 64);
  return `<g id="${id}" style="display:none"><g><g transform="rotate(${rot})"><rect x="${-w / 2 + 6}" y="-40" width="${w}" height="92" rx="16" fill="#000" opacity=".25"/><rect x="${-w / 2}" y="-48" width="${w}" height="92" rx="16" fill="${bg}" stroke="#111" stroke-width="7"/>
  <text text-anchor="middle" y="22" font-family="AN" font-size="${fsz}" fill="${fg}">${esc(text)}</text></g></g></g>`; };
const rateSvg = ([id, text, bg]) => { const fs = text.length <= 4 ? 160 : 110, w = Math.max(380, text.length * fs * .6 + 60); return `<g id="${id}" style="display:none"><g><g transform="rotate(-6)"><rect x="${-w / 2}" y="-95" width="${w}" height="190" rx="26" fill="${bg}" stroke="#111" stroke-width="10"/>
  <text text-anchor="middle" y="${fs === 160 ? 56 : 40}" font-family="AN" font-size="${fs}" fill="#fff" stroke="#111" stroke-width="8" paint-order="stroke">${text}</text></g></g></g>`; };
const ICON = {
  mute: `<g transform="scale(1.3)"><path d="M-70 -28 L-35 -28 L5 -65 L5 65 L-35 28 L-70 28 Z" fill="#fff" ${OL}/><path d="M28 -30 L80 30 M80 -30 L28 30" stroke="#e5312f" stroke-width="16" stroke-linecap="round"/></g>`,
  boom: `<g><polygon points="${Array.from({ length: 24 }, (_, i) => { const a = i * Math.PI / 12, r = i % 2 ? 80 : 150; return `${Math.cos(a) * r * 1.2},${Math.sin(a) * r}`; }).join(' ')}" fill="#ffb300" ${OL}/><text text-anchor="middle" y="24" font-family="AN" font-size="72" fill="#e5312f" stroke="#111" stroke-width="6" paint-order="stroke">BOOM</text></g>`,
  crown: `<g transform="scale(1.4)"><path d="M-90 40 L-100 -50 L-50 -5 L0 -70 L50 -5 L100 -50 L90 40 Z" fill="#ffd60a" ${OL}/><rect x="-92" y="40" width="184" height="30" rx="8" fill="#ffb300" ${OL}/>${[-50, 0, 50].map(x => `<circle cx="${x}" cy="10" r="11" fill="#e5312f" stroke="#111" stroke-width="5"/>`).join('')}</g>`,
};
const iconSvg = ([id, kind]) => `<g id="${id}" style="display:none"><g>${ICON[kind]}</g></g>`;
const headSvg = ([id, s, c]) => `<g id="${id}" style="display:none"><g><text text-anchor="middle" font-family="AN" font-size="130" fill="#000" x="5" y="9" opacity=".3">${s}</text>
 <text text-anchor="middle" font-family="AN" font-size="130" fill="${c}" stroke="#111" stroke-width="13" paint-order="stroke">${s}</text></g></g>`;
const qbSvg = (n) => `<g id="qb${n}" style="display:none"><g><g transform="rotate(-6)"><rect x="-95" y="-48" width="190" height="96" rx="12" fill="#e5312f" stroke="#111" stroke-width="7"/><text text-anchor="middle" y="30" font-family="AN" font-size="76" fill="#fff">?/10</text></g></g></g>`;
const poseSvgs = Object.keys(P).map(k => VL.map((m, i) => `<g id="pose_${k}_${i}" class="pz" style="display:none">${P[k](FIXED.has(k) || m === 'rest' ? null : 'v' + m)}</g>`).join('')).join('');

const ctaSvg = `<g id="cta" style="display:none">
 <g id="cta_f"><g transform="translate(40 70) scale(.5)"><g mask="url(#ctamask)">${P.arme(null)}</g></g>
  <g stroke="#111" stroke-width="7" stroke-linecap="round" fill="none"><path d="M118 150 l-38 -30"/><path d="M100 215 l-50 -4"/><path d="M420 150 l38 -30"/><path d="M440 215 l50 -4"/></g></g>
 <g id="cta_t" transform="translate(735 300)"><g><text text-anchor="middle" font-family="LG" font-size="168" fill="#000" opacity=".28" x="8" y="12">FOLGEN</text>
  <text text-anchor="middle" font-family="LG" font-size="168" fill="#fff" stroke="#111" stroke-width="20" stroke-linejoin="round" paint-order="stroke">FOLGEN</text></g></g>
 <g id="cta_s" transform="translate(735 420)"><g><text text-anchor="middle" font-family="GH" font-size="92" fill="#111" transform="rotate(-3)">für mehr ${PL.CTA_TXT || "Tech"}!</text>
  <path id="cta_u" d="M-230 40 Q-60 18 120 30 Q200 36 245 24" stroke="#e5312f" stroke-width="11" stroke-linecap="round" fill="none" pathLength="100" stroke-dasharray="100" stroke-dashoffset="100"/></g></g>
 <g id="cta_l" transform="translate(905 545)"><g transform="rotate(-8)"><rect x="-70" y="-52" width="140" height="88" rx="10" fill="#fff" ${OL}/><rect x="-54" y="-38" width="108" height="60" rx="4" fill="#8fd3ff" stroke="#111" stroke-width="5"/>
  <path d="M-92 36 L92 36 L80 58 L-80 58 Z" fill="#ddd" ${OL}/><path d="M-30 -18 l14 12 -14 12 M0 6 l26 0" stroke="#111" stroke-width="6" fill="none" stroke-linecap="round"/></g></g>
</g>`;
const html = `<!doctype html><html><head><meta charset="utf-8"><style>@font-face{font-family:AN;src:url(file://${D}fonts/anton.woff2)}@font-face{font-family:CAP;src:url(file://${D}fonts/PermanentMarker.woff2)}@font-face{font-family:LG;src:url(file://${D}fonts/LuckiestGuy.woff2)}@font-face{font-family:GH;src:url(file://${D}fonts/GochiHand.woff2)}body{margin:0}</style></head><body>
<svg width="1080" height="1920" viewBox="0 0 1080 1920"><defs>
<linearGradient id="fgr" gradientUnits="userSpaceOnUse" x1="0" y1="740" x2="0" y2="880"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient>
<mask id="fmask" maskUnits="userSpaceOnUse" x="-500" y="-500" width="2100" height="1600"><rect x="-500" y="-500" width="2100" height="1600" fill="url(#fgr)"/></mask>
<filter id="fshb" x="-50%" y="-200%" width="200%" height="500%"><feGaussianBlur stdDeviation="12"/></filter>
<filter id="paper" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.0032 0.0042" numOctaves="5" seed="21" result="n"/>
 <feDiffuseLighting in="n" lighting-color="#ececec" surfaceScale="20" result="l"><feDistantLight azimuth="235" elevation="46"/></feDiffuseLighting>
 <feComponentTransfer in="l"><feFuncR type="linear" slope="1.4" intercept="-.02"/><feFuncG type="linear" slope="1.4" intercept="-.02"/><feFuncB type="linear" slope="1.4" intercept="-.02"/></feComponentTransfer></filter>
<pattern id="karo" width="54" height="54" patternUnits="userSpaceOnUse"><path d="M54 0 L0 0 0 54" fill="none" stroke="#8fb3d6" stroke-width="2.2"/></pattern>
<filter id="crease" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.0032 0.0042" numOctaves="5" seed="21" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="34" xChannelSelector="R" yChannelSelector="G"/></filter>
<filter id="brush" x="-20%" y="-20%" width="140%" height="140%"><feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="3" seed="5"/><feDisplacementMap in="SourceGraphic" scale="48"/></filter>
<linearGradient id="cgr" gradientUnits="userSpaceOnUse" x1="0" y1="820" x2="0" y2="1010"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient><mask id="ctamask" maskUnits="userSpaceOnUse" x="-500" y="-500" width="2100" height="1600"><rect x="-500" y="-500" width="2100" height="1600" fill="url(#cgr)"/></mask>
<filter id="sh"><feDropShadow dx="6" dy="14" stdDeviation="8" flood-opacity=".28"/></filter>
${IDS.map(mb).join('')}
</defs>
<rect width="1080" height="1920" filter="url(#paper)"/>
<g filter="url(#crease)" opacity=".55" style="mix-blend-mode:multiply"><rect width="1080" height="1920" fill="url(#karo)"/><path d="M118 0 L118 1920" stroke="#e8798a" stroke-width="3"/></g>
<g id="cam">
<g id="blobs">${blobLayer}</g>
<g>${IDS.map(item).join('')}</g>
${PL.HEADS.map(headSvg).join('')}${PL.QB.map((_, n) => qbSvg(n)).join('')}
${PL.TAGS.map(tagSvg).join('')}${PL.ICONS.map(iconSvg).join('')}${PL.RATE.map(rateSvg).join('')}
</g>
<ellipse id="fsh" cx="540" cy="${FULL ? 1902 : 1880}" rx="210" ry="24" fill="#000" opacity=".16" filter="url(#fshb)"/><g id="fig"><g ${FULL ? '' : 'mask="url(#fmask)"'}>${poseSvgs}</g></g>
${ctaSvg}<g id="cap"></g>
</svg>
<script>
const $=id=>document.getElementById(id);const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const back=x=>{x=cl(x);const c=1.7;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2);};
const io=x=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;};
const out=x=>1-Math.pow(1-cl(x),3);const inn=x=>cl(x)*cl(x);
function track(steps,t){let st={x:1700,y:steps[0].y,s:steps[0].s};for(let j=0;j<steps.length;j++){const k=steps[j];if(t<k.t)break;const u=k.dur?cl((t-k.t)/k.dur):1;const e=(k.ease==='in'?inn:k.ease)(u);
 st={x:st.x+(k.x-st.x)*e,y:st.y+(k.y-st.y)*e,s:st.s+(k.s-st.s)*e};if(u<1&&!(steps[j+1]&&t>=steps[j+1].t))break;}return st;}
const PL=${JSON.stringify(PL)};const DIM=${JSON.stringify(DIM)};const F=${F};
const TR=${trJs.replace(/ease:in\b/g, "ease:'in'")};const ARR=${JSON.stringify(ARR)};const BL=${JSON.stringify(BL)};const MLV=${JSON.stringify(MOUTH.map(v => VL.indexOf(v)))};
const LEAN={duda:-5,geld:4,oben:6,denken:-3,schock:0,daumen:-4,cool:-3,lachen:3,runter:-2,zucken:0};
const WORDS=PL.words,KEY=new Set(PL.KEY),DISP=PL.DISP;
function show(id,t0,t1,x,y,t,sc=1){const el=$(id);const on=t>=t0&&t<t1;el.style.display=on?'':'none';if(!on)return;const a=t-t0;const s=back(a/.22)*sc;
 const by=Math.sin(t*2.6+x*.01)*7,r=Math.sin(t*1.9+y*.01)*2;el.setAttribute('transform',\`translate(\${x} \${y+by}) rotate(\${r})\`);el.firstElementChild.setAttribute('transform',\`scale(\${s})\`);}
function caption(t){const el=$('cap');let i=-1;for(let k=0;k<WORDS.length;k++)if(t>=WORDS[k][1]-0.03)i=k;
 while(i>=0&&DISP[i]==='')i--;if(i<0){el.innerHTML='';return;}
 let nx=i+1;while(nx<WORDS.length&&DISP[nx]==='')nx++;
 if(t>=(nx<WORDS.length?WORDS[nx][1]-0.03:99)||t>WORDS[Math.max(i,nx-1)][2]+0.35){el.innerHTML='';return;}
 const s0=(DISP[i]!==undefined?DISP[i]:WORDS[i][0]).toUpperCase().replace(/[.,!:?](?!\\d)/g,'');const C=document.createElement('canvas').getContext('2d');let fs=118;C.font=fs+'px CAP';const w=C.measureText(s0).width;if(w>900)fs=fs*900/w;
 const age=t-WORDS[i][1];const s=age<0.1?0.6+0.4*back(age/0.1):1;
 el.innerHTML=\`<g transform="translate(540 \${1072+Math.sin(t*3.4)*7}) rotate(\${(Math.sin(t*2.3+i*1.7)*3).toFixed(2)}) scale(\${s})"><text text-anchor="middle" font-family="CAP" font-size="\${fs}" fill="\${KEY.has(i)?'#ffd60a':'#fff'}" stroke="#111" stroke-width="16" paint-order="stroke">\${s0}</text></g>\`;}
function lerpK(keys,t){if(t<=keys[0][0])return keys[0][1];for(let i=1;i<keys.length;i++){if(t<keys[i][0]){const a=keys[i-1],b=keys[i];const u=(t-a[0])/(b[0]-a[0]);const e=u<.5?4*u*u*u:1-Math.pow(-2*u+2,3)/2;return a[1]+(b[1]-a[1])*e;}}return keys[keys.length-1][1];}
function ANIMATE(t){(PL.ANIM||[]).forEach(([id,ty,keys,ex])=>{const el=$(id);if(!el)return;const v=lerpK(keys,t);
 if(ty==='rot')el.setAttribute('transform',\`rotate(\${v} \${ex[0]} \${ex[1]})\`);
 else if(ty==='dash')el.setAttribute('stroke-dashoffset',100-v);
 else if(ty==='op')el.setAttribute('opacity',v);
 else if(ty==='tx')el.setAttribute('transform',\`translate(\${v} 0)\`);
 else if(ty==='ty')el.setAttribute('transform',\`translate(\${ex?ex[0]*v:0} \${v})\`);
 else if(ty==='sc')el.setAttribute('transform',\`translate(\${ex[0]} \${ex[1]}) scale(\${v})\`);});}
function CTA(t){const c=PL.CTA,el=$('cta');const on=c&&t>=c[0]-.05&&t<c[1]+.25;el.style.display=on?'':'none';
 const cam=$('cam');if(!c){cam.style.opacity=1;return;}const vis=t<c[0]-.15||t>c[1]+.25?1:t<c[0]?1-(t-c[0]+.15)/.15:t<c[1]?0:(t-c[1])/.25;cam.style.opacity=cl(vis);if(!on)return;
 const a=t-c[0],fo=t>c[1]?1-cl((t-c[1])/.2):1;el.style.opacity=fo;
 const pop=(id,d,bx,by)=>{const s=back((a-d)/.24);const b=Math.sin(t*3.1+d*9)*6;$(id).firstElementChild.setAttribute('transform','translate(0 '+b+') scale('+cl(s,0,2)+')');};
 const f=$('cta_f');const fs=back(a/.26);f.setAttribute('transform','translate(270 '+(330+Math.sin(t*2.6)*8)+') scale('+fs+') translate(-270 -330)');
 pop('cta_t',.08);pop('cta_s',.22);pop('cta_l',.36);$('cta_u').setAttribute('stroke-dashoffset',100*(1-io((a-.4)/.35)));}
function render(t){
 for(const id in TR){const a=track(TR[id],t),b=track(TR[id],t-1/30);const el=$(id);
  const vis=!(a.x>1500||a.x<-650);el.style.display=vis?'':'none';if(!vis)continue;
  const v=Math.abs(a.x-b.x);const ph=(id.charCodeAt(0)*7+id.length*3)%6;
  const by=Math.sin(t*2.1+ph)*10,r=Math.sin(t*1.6+ph)*1.5;
  let pu=1;PL.PUL.forEach(([pid,pt])=>{if(pid===id&&t>=pt)pu+=0.12*Math.exp(-(t-pt)*9)*Math.sin(Math.min(1,(t-pt)/0.06)*1.57);});
  let jx=0;PL.JIT.forEach(([jid,j0,j1])=>{if(jid===id&&t>=j0&&t<j1)jx=Math.sin(t*70)*9*(1-(t-j0)/(j1-j0));});
  el.setAttribute('transform',\`translate(\${a.x+jx} \${a.y+by}) rotate(\${r}) scale(\${a.s*pu})\`);
  $('mbb_'+id).setAttribute('stdDeviation',\`\${Math.min(60,v*0.35)/Math.max(a.s,.5)} 0\`);
  let la=-9;(ARR[id]||[]).forEach(x=>{if(t>=x)la=x;});const sa=t-la;const L=sa<F?60:Math.max(0,60*(1-(sa-F)/0.45));
  for(let k=0;k<4;k++){const p=$('sp_'+id+'_'+k);p.setAttribute('d',\`M\${DIM[id][0]*0.62+(1-cl((sa-F)/0.45))*20} \${-DIM[id][1]*0.82+k*DIM[id][1]*0.2} l\${L} 0\`);p.style.display=L>1?'':'none';}}
 BL.forEach((B,n)=>{const g=$('bl'+n);const t0=B[4]-0.06,t1=B[5];const on=t>=t0&&t<t1+0.15;g.style.display=on?'':'none';if(!on)return;
  g.style.opacity=t>t1?1-(t-t1)/0.15:1;g.querySelectorAll('.st').forEach(p=>{const i=+p.dataset.i;const u=cl((t-t0-i*0.035)/0.09);p.setAttribute('stroke-dashoffset',100*(1-u));});});
 PL.HEADS.forEach(([id,s,c,t0,t1])=>show(id,t0,t1,540,250,t));
 PL.QB.forEach(([t0,x],n)=>show('qb'+n,t0,PL.QB_END,x,520,t));
 PL.TAGS.forEach(([id,,,,x,y,,t0,t1])=>show(id,t0,t1,x,y,t));
 PL.ICONS.forEach(([id,,x,y,t0,t1,sc])=>show(id,t0,t1,x,y,t,sc||1));
 PL.RATE.forEach(([id,,,t0,t1])=>show(id,t0,t1,540,215,t,.85));
 let z=1;PL.PUNCH.forEach(p=>{if(t>=p)z+=0.035*Math.exp(-(t-p)*5);});
 PL.SLOWZ.forEach(([a,b])=>{if(t>a&&t<=b)z+=0.07*out((t-a)/1.6);else if(t>b&&t<b+.3)z+=0.07*(1-out((t-b)/.3));});
 let sh=0;PL.SHAKE.forEach(s=>{if(t>s&&t<s+.32){const d=(t-s)/.32;sh+=Math.sin(d*38)*16*(1-d);}});
 $('cam').setAttribute('transform',\`translate(\${540+sh} 650) scale(\${z}) translate(-540 -650)\`);
 ANIMATE(t);CTA(t);caption(t);
 let cur=PL.POSE[0];PL.POSE.forEach(p=>{if(t>=p[0])cur=p;});
 document.querySelectorAll('.pz').forEach(g=>g.style.display='none');const lv=MLV[Math.round(t*30)]||0;$('pose_'+cur[1]+'_'+lv).style.display='';
 const since=t-cur[0];const pp=since<0.12?1.07-0.07*(since/0.12):1;
 const FULL=${FULL ? 1 : 0};const bob=Math.sin(t*2.4)*(FULL?4:20),sway=Math.sin(t*1.8)*2.2,dx=Math.sin(t*1.3)*10;const fsh=$('fsh');fsh.setAttribute('cx',540+dx);fsh.setAttribute('rx',(FULL?150:210)-bob*2.2);fsh.setAttribute('opacity',(.16-bob*.003).toFixed(3));
 $('fig').setAttribute('transform',\`translate(\${540+dx} \${(FULL?1128:985)+bob}) rotate(\${(sway+(LEAN[cur[1]]||0))*(FULL?.5:1)} 0 900) scale(\${pp*(FULL?.84:1)}) translate(-540 0)\`);
}
render(0);
</script></body></html>`;
fs.writeFileSync(DIR + '/scene.html', html);
console.log('Szene ok, Blobs', BL.length);
