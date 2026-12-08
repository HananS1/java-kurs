// Video-Engine: liest ORDNER/plan.json + visemes.json und schreibt ORDNER/scene.html (render(t) pro Bild).
const fs = require('fs');
const DIR = process.argv[2];
const D = '/tmp/claude-0/s/523204879055/scratchpad/';
const { P, FIXED } = require(D + 'figur/figur6.js');
const PL = JSON.parse(fs.readFileSync(DIR + '/plan.json', 'utf8'));
const MOUTH = JSON.parse(fs.readFileSync(DIR + '/visemes.json', 'utf8'));
const VL = ['rest', 'A', 'E', 'I', 'O', 'U', 'F', 'M', 'C'];
const OL = 'stroke="#111" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"';

// ---------- Produkt-Zeichnungen ----------
const seriesS = `<g transform="translate(-142 -455)"><path d="M20 70 L55 35 L265 35 L230 70 Z" fill="#f4f4f4" ${OL}/>
 <path d="M230 70 L265 35 L265 420 L230 455 Z" fill="#d9d9d9" ${OL}/><rect x="20" y="70" width="210" height="385" fill="#fafafa" ${OL}/>
 <circle cx="125" cy="200" r="78" fill="#1c1c1c" ${OL}/>${Array.from({ length: 6 }, (_, i) => `<circle cx="125" cy="200" r="${14 + i * 11}" fill="none" stroke="#333" stroke-width="3"/>`).join('')}
 <circle cx="45" cy="95" r="9" fill="none" stroke="#999" stroke-width="3"/><path d="M45 380 L45 425" stroke="#aaa" stroke-width="6" stroke-linecap="round"/></g>`;
const seriesX = `<g transform="translate(-135 -510)"><path d="M20 60 L60 20 L250 20 L210 60 Z" fill="#2b2b2b" ${OL}/>
 <path d="M210 60 L250 20 L250 470 L210 510 Z" fill="#151515" ${OL}/><rect x="20" y="60" width="190" height="450" fill="#232323" ${OL}/>
 <ellipse cx="135" cy="40" rx="62" ry="15" fill="#3aff6a" opacity=".85"/>
 ${Array.from({ length: 40 }, (_, i) => { const c = i % 10, r = Math.floor(i / 10); return `<circle cx="${68 + c * 15 + r * 9}" cy="${28 + r * 6}" r="3" fill="#0b0b0b"/>`; }).join('')}
 <circle cx="40" cy="82" r="8" fill="none" stroke="#bbb" stroke-width="3"/><path d="M40 370 L40 440" stroke="#555" stroke-width="6" stroke-linecap="round"/></g>`;
const ps5 = `<image href="file://${D}toon/ps5.png" x="-230" y="-640" width="460" height="640" preserveAspectRatio="xMidYMax meet"/>`;
const ps5pro = ps5 + `<g transform="translate(0 -300) rotate(-8)"><rect x="-95" y="-52" width="190" height="96" rx="14" fill="#111" stroke="#fff" stroke-width="6"/><text text-anchor="middle" y="28" font-family="AN" font-size="78" fill="#fff">PRO</text></g>`;
const gta = `<g transform="translate(-135 -350)"><defs><linearGradient id="sun" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff7a9c"/><stop offset=".6" stop-color="#ffb347"/><stop offset="1" stop-color="#6a3fd4"/></linearGradient></defs>
 <rect x="0" y="0" width="270" height="350" rx="10" fill="url(#sun)" ${OL}/><rect x="0" y="0" width="270" height="44" rx="10" fill="#1452d6" ${OL}/>
 <path d="M30 330 q15 -120 40 -130 q-10 -30 10 -40 M62 330 q-5 -90 30 -110" stroke="#1b3d22" stroke-width="10" fill="none" stroke-linecap="round"/>
 <text x="135" y="235" text-anchor="middle" font-family="AN" font-size="150" fill="#fff" stroke="#111" stroke-width="9" paint-order="stroke">VI</text>
 <text x="135" y="295" text-anchor="middle" font-family="AN" font-size="44" fill="#ffd60a" stroke="#111" stroke-width="7" paint-order="stroke">GTA</text></g>`;
const ART = { gta, xs: seriesS, xx: seriesX, ps: ps5, pp: ps5pro };
const BLOB = { gta: '#f2c94c', xs: '#6f9fe0', xx: '#6cc070', ps: '#a98ad8', pp: '#f2a65a' };
const DIM = { gta: [190, 370], xs: [175, 470], xx: [170, 520], ps: [175, 640], pp: [175, 640] };
const IDS = Object.keys(ART);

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
    if (p && changed) blobStart = { p, t };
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
const rateSvg = ([id, text, bg]) => `<g id="${id}" style="display:none"><g><g transform="rotate(-6)"><rect x="-190" y="-95" width="380" height="190" rx="26" fill="${bg}" stroke="#111" stroke-width="10"/>
  <text text-anchor="middle" y="56" font-family="AN" font-size="160" fill="#fff" stroke="#111" stroke-width="8" paint-order="stroke">${text}</text></g></g></g>`;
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

const html = `<!doctype html><html><head><meta charset="utf-8"><style>@font-face{font-family:AN;src:url(file://${D}fonts/anton.woff2)}@font-face{font-family:CAP;src:url(file://${D}fonts/PermanentMarker.woff2)}body{margin:0}</style></head><body>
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
<ellipse id="fsh" cx="540" cy="1880" rx="210" ry="24" fill="#000" opacity=".16" filter="url(#fshb)"/><g id="fig"><g mask="url(#fmask)">${poseSvgs}</g></g>
<g id="cap"></g>
</svg>
<script>
const $=id=>document.getElementById(id);const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const back=x=>{x=cl(x);const c=1.7;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2);};
const io=x=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;};
const out=x=>1-Math.pow(1-cl(x),3);const inn=x=>cl(x)*cl(x);
function track(steps,t){let st={x:1700,y:steps[0].y,s:steps[0].s};for(const k of steps){if(t<k.t)break;const u=k.dur?cl((t-k.t)/k.dur):1;const e=(k.ease==='in'?inn:k.ease)(u);
 st={x:st.x+(k.x-st.x)*e,y:st.y+(k.y-st.y)*e,s:st.s+(k.s-st.s)*e};if(u<1)break;}return st;}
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
 const s0=(DISP[i]!==undefined?DISP[i]:WORDS[i][0]).toUpperCase().replace(/[.,!:?]/g,'');const C=document.createElement('canvas').getContext('2d');let fs=118;C.font=fs+'px CAP';const w=C.measureText(s0).width;if(w>900)fs=fs*900/w;
 const age=t-WORDS[i][1];const s=age<0.1?0.6+0.4*back(age/0.1):1;
 el.innerHTML=\`<g transform="translate(540 \${1000+Math.sin(t*3.4)*9}) rotate(\${(Math.sin(t*2.3+i*1.7)*3).toFixed(2)}) scale(\${s})"><text text-anchor="middle" font-family="CAP" font-size="\${fs}" fill="\${KEY.has(i)?'#ffd60a':'#fff'}" stroke="#111" stroke-width="16" paint-order="stroke">\${s0}</text></g>\`;}
function render(t){
 for(const id in TR){const a=track(TR[id],t),b=track(TR[id],t-1/30);const el=$(id);
  const vis=!(a.x>1500||a.x<-650);el.style.display=vis?'':'none';if(!vis)continue;
  const v=Math.abs(a.x-b.x);const ph={gta:0,xs:0,xx:1.7,ps:3.1,pp:4.2}[id];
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
 PL.ICONS.forEach(([id,,x,y,t0,t1])=>show(id,t0,t1,x,y,t));
 PL.RATE.forEach(([id,,,t0,t1])=>show(id,t0,t1,540,215,t,.85));
 let z=1;PL.PUNCH.forEach(p=>{if(t>=p)z+=0.035*Math.exp(-(t-p)*5);});
 PL.SLOWZ.forEach(([a,b])=>{if(t>a&&t<=b)z+=0.07*out((t-a)/1.6);else if(t>b&&t<b+.3)z+=0.07*(1-out((t-b)/.3));});
 let sh=0;PL.SHAKE.forEach(s=>{if(t>s&&t<s+.32){const d=(t-s)/.32;sh+=Math.sin(d*38)*16*(1-d);}});
 $('cam').setAttribute('transform',\`translate(\${540+sh} 650) scale(\${z}) translate(-540 -650)\`);
 caption(t);
 let cur=PL.POSE[0];PL.POSE.forEach(p=>{if(t>=p[0])cur=p;});
 document.querySelectorAll('.pz').forEach(g=>g.style.display='none');const lv=MLV[Math.round(t*30)]||0;$('pose_'+cur[1]+'_'+lv).style.display='';
 const since=t-cur[0];const pp=since<0.12?1.07-0.07*(since/0.12):1;
 const bob=Math.sin(t*2.4)*20,sway=Math.sin(t*1.8)*2.2,dx=Math.sin(t*1.3)*10;const fsh=$('fsh');fsh.setAttribute('cx',540+dx);fsh.setAttribute('rx',210-bob*2.2);fsh.setAttribute('opacity',(.16-bob*.003).toFixed(3));
 $('fig').setAttribute('transform',\`translate(\${540+dx} \${985+bob}) rotate(\${sway+(LEAN[cur[1]]||0)} 0 900) scale(\${pp}) translate(-540 0)\`);
}
render(0);
</script></body></html>`;
fs.writeFileSync(DIR + '/scene.html', html);
console.log('Szene ok, Blobs', BL.length);
