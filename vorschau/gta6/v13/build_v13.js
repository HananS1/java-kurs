// Vorschau v4: kein fester Titel. Bilder fliegen nacheinander von rechts rein (Bewegungsunschärfe),
// landen mit Überschwinger, werden langsam größer. Karopapier, schwebende Figur mit Posen pro Satz.
const fs = require('fs');
const { POSES, P, FIXED } = require('../figur6.js');
const MOUTHLV = require('./visemes.json');const VL=['rest','A','E','I','O','U','F','M','C'];
const D = '/tmp/claude-0/s/523204879055/scratchpad/';
const OL = 'stroke="#111" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"';
const POSE_TL = [[0, "oben"], [2.73, "denken"], [4.73, "duda"], [6.4, "schock"], [6.97, "daumen"]];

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
const gta = `<g transform="translate(-135 -350)"><defs><linearGradient id="sun" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff7a9c"/><stop offset=".6" stop-color="#ffb347"/><stop offset="1" stop-color="#6a3fd4"/></linearGradient></defs>
 <rect x="0" y="0" width="270" height="350" rx="10" fill="url(#sun)" ${OL}/><rect x="0" y="0" width="270" height="44" rx="10" fill="#1452d6" ${OL}/>
 <path d="M30 330 q15 -120 40 -130 q-10 -30 10 -40 M62 330 q-5 -90 30 -110" stroke="#1b3d22" stroke-width="10" fill="none" stroke-linecap="round"/>
 <text x="135" y="235" text-anchor="middle" font-family="AN" font-size="150" fill="#fff" stroke="#111" stroke-width="9" paint-order="stroke">VI</text>
 <text x="135" y="295" text-anchor="middle" font-family="AN" font-size="44" fill="#ffd60a" stroke="#111" stroke-width="7" paint-order="stroke">GTA</text></g>`;

const BLOB = { gta: '#f2c94c', xs: '#6f9fe0', xx: '#6cc070', ps: '#a98ad8' };
const blob = (id, w, h) => `<clipPath id="cp_${id}"><rect id="cpr_${id}" x="${-w}" y="${-h - 40}" width="${2 * w}" height="0"/></clipPath>
 <g clip-path="url(#cp_${id})"><g filter="url(#brush)" opacity=".72">${Array.from({ length: Math.ceil((h + 40) / 62) }, (_, i) => `<path d="M${-w * 0.78 + ((i * 37) % 5) * 9 - 18} ${-h - 10 + i * 62} C${-w * 0.3} ${-h - 26 + i * 62} ${w * 0.3} ${-h + 6 + i * 62} ${w * 0.8 - ((i * 53) % 7) * 8 + 20} ${-h - 12 + i * 62}" stroke="${BLOB[id]}" stroke-width="74" stroke-linecap="round" fill="none"/>`).join('')}</g></g>`;
const speed = (id, w, h) => `<g id="sp_${id}">${[0, 1, 2, 3].map(i => `<path id="sp_${id}_${i}" d="M${w * 0.62} ${-h * 0.82 + i * h * 0.2} l60 0" stroke="${BLOB[id]}" stroke-width="9" stroke-linecap="round" filter="brightness(.7)"/>`).join('')}</g>`;
const DIM = { gta: [190, 370], xs: [175, 470], xx: [170, 520], ps: [175, 640] };
const item = (id, inner) => `<g id="${id}"><g id="${id}_i" filter="url(#mb_${id})">${inner}</g>${speed(id, DIM[id][0], DIM[id][1])}</g>`;
const mb = id => `<filter id="mb_${id}" x="-50%" y="-20%" width="200%" height="140%"><feGaussianBlur id="mbb_${id}" stdDeviation="0 0"/></filter>`;
const txt = (id, s, c, fs) => `<g id="${id}"><g><text text-anchor="middle" font-family="AN" font-size="${fs}" fill="#000" x="5" y="9" opacity=".3">${s}</text>
 <text text-anchor="middle" font-family="AN" font-size="${fs}" fill="${c}" stroke="#111" stroke-width="13" paint-order="stroke">${s}</text></g></g>`;
const badge = id => `<g id="${id}"><g><g transform="rotate(-6)"><rect x="-95" y="-48" width="190" height="96" rx="12" fill="#e5312f" stroke="#111" stroke-width="7"/>
 <text text-anchor="middle" y="30" font-family="AN" font-size="76" fill="#fff">?/10</text></g></g></g>`;

const BL = [["xs", 540, 820, 1.05, 0, 1.17], ["xs", 300, 820, 0.95, 1.17, 2.19], ["xs", 195, 820, 0.8, 2.19, 2.78], ["xx", 780, 820, 0.95, 1.17, 2.19], ["xx", 540, 820, 0.8, 2.19, 2.78], ["ps", 885, 820, 0.8, 2.19, 2.78], ["xs", 230, 900, 0.62, 2.78, 4.78], ["xx", 540, 900, 0.62, 2.78, 4.78], ["ps", 850, 900, 0.62, 2.78, 4.78], ["gta", 540, 470, 0.75, 3.61, 4.78], ["xs", 195, 820, 0.8, 4.78, 99], ["xx", 540, 820, 0.8, 4.78, 99], ["ps", 885, 820, 0.8, 4.78, 99]];
const blobLayer = BL.map(([id, x, y, s, t0, t1], n) => { const w = DIM[id][0], h = DIM[id][1] + 40, N = Math.ceil(h / 58);
 return `<g id="bl${n}" transform="translate(${x} ${y}) scale(${s})" style="display:none"><g filter="url(#brush)" opacity=".75">` +
 Array.from({ length: N }, (_, i) => `<path class="st" data-i="${i}" pathLength="100" stroke-dasharray="100" stroke-dashoffset="100" d="M${-w * 0.8 + ((i * 37) % 5) * 9 - 10} ${-h + 18 + i * 58} C${-w * 0.3} ${-h + 2 + i * 58} ${w * 0.3} ${-h + 34 + i * 58} ${w * 0.82 - ((i * 53) % 7) * 7 + 12} ${-h + 14 + i * 58}" stroke="${BLOB[id]}" stroke-width="72" stroke-linecap="round" fill="none"/>`).join('') + `</g></g>`; }).join('');
const poseSvgs = Object.keys(P).map(k => VL.map((m, i) => `<g id="pose_${k}_${i}" class="pz" style="display:none">${P[k](FIXED.has(k) || m === 'rest' ? null : 'v' + m)}</g>`).join('')).join('');

const html = `<!doctype html><html><head><meta charset="utf-8"><style>@font-face{font-family:AN;src:url(file://${D}fonts/anton.woff2)}@font-face{font-family:CAP;src:url(file://${D}fonts/${process.env.CAPF||'LuckiestGuy.woff2'})}body{margin:0}</style></head><body>
<svg width="1080" height="1920" viewBox="0 0 1080 1920"><defs><linearGradient id="fgr" gradientUnits="userSpaceOnUse" x1="0" y1="740" x2="0" y2="880"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient><mask id="fmask" maskUnits="userSpaceOnUse" x="-500" y="-500" width="2100" height="1600"><rect x="-500" y="-500" width="2100" height="1600" fill="url(#fgr)"/></mask><filter id="fshb" x="-50%" y="-200%" width="200%" height="500%"><feGaussianBlur stdDeviation="12"/></filter>
<filter id="paper" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.0032 0.0042" numOctaves="5" seed="21" result="n"/>
 <feDiffuseLighting in="n" lighting-color="#ececec" surfaceScale="20" result="l"><feDistantLight azimuth="235" elevation="46"/></feDiffuseLighting>
 <feComponentTransfer in="l"><feFuncR type="linear" slope="1.4" intercept="-.02"/><feFuncG type="linear" slope="1.4" intercept="-.02"/><feFuncB type="linear" slope="1.4" intercept="-.02"/></feComponentTransfer></filter>
<pattern id="karo" width="54" height="54" patternUnits="userSpaceOnUse"><path d="M54 0 L0 0 0 54" fill="none" stroke="#8fb3d6" stroke-width="2.2"/></pattern>
<filter id="crease" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.0032 0.0042" numOctaves="5" seed="21" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="34" xChannelSelector="R" yChannelSelector="G"/></filter>
<filter id="brush" x="-20%" y="-20%" width="140%" height="140%"><feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="3" seed="5"/><feDisplacementMap in="SourceGraphic" scale="48"/></filter>
<filter id="sh"><feDropShadow dx="6" dy="14" stdDeviation="8" flood-opacity=".28"/></filter>
${['gta', 'xs', 'xx', 'ps'].map(mb).join('')}
</defs>
<rect width="1080" height="1920" filter="url(#paper)"/>
<g filter="url(#crease)" opacity=".55" style="mix-blend-mode:multiply"><rect width="1080" height="1920" fill="url(#karo)"/><path d="M118 0 L118 1920" stroke="#e8798a" stroke-width="3"/></g>
<g id="cam">
<g id="blobs">${blobLayer}</g>
<polygon id="spot" points="520,300 560,300 780,930 300,930" fill="#fff6b0" opacity="0"/>
<g>${item('gta', `<g filter="url(#sh)">${gta}</g>`)}${item('xs', `<g filter="url(#sh)">${seriesS}</g>`)}${item('xx', `<g filter="url(#sh)">${seriesX}</g>`)}${item('ps', `<g filter="url(#sh)">${ps5}</g>`)}</g>

${txt('hd', 'WELCHE?', '#2f7bff', 120)}${txt('hd2', 'FALLE?', '#e5312f', 120)}
${badge('b1')}${badge('b2')}${badge('b3')}
<g id="warn"><g><text text-anchor="middle" font-family="AN" font-size="260" fill="#e5312f" stroke="#111" stroke-width="14" paint-order="stroke">!</text></g></g>
</g>
<ellipse id="fsh" cx="540" cy="1880" rx="210" ry="24" fill="#000" opacity=".16" filter="url(#fshb)"/><g id="fig"><g mask="url(#fmask)">${poseSvgs}</g></g>
<g id="cap"></g>
</svg>
<script>
const $=id=>document.getElementById(id);const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const back=x=>{x=cl(x);const c=1.7;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2);};
const io=x=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;};
const out=x=>1-Math.pow(1-cl(x),3);
// Spur: Liste von Schritten {t,dur,x,y,s,ease}. Startet rechts außerhalb.
function track(steps,t){let st={x:1700,y:steps[0].y,s:steps[0].s};for(const k of steps){if(t<k.t)break;const u=k.dur?cl((t-k.t)/k.dur):1;const e=(k.ease||io)(u);
 st={x:st.x+(k.x-st.x)*e,y:st.y+(k.y-st.y)*e,s:st.s+(k.s-st.s)*e};if(u<1)break;}return st;}
const DIM=${JSON.stringify(DIM)};const F=.2;const TR={
 xs:[{t:-0.04,dur:0.2,x:540,y:820,s:1.05,ease:out},{t:0.22,dur:0.7,x:540,y:820,s:1.12,ease:out},{t:1.15,dur:0.25,x:300,y:820,s:0.95,ease:io},{t:2.17,dur:0.25,x:195,y:820,s:0.8,ease:io},{t:2.78,dur:0.3,x:230,y:900,s:0.62,ease:io},{t:4.78,dur:0.3,x:195,y:820,s:0.8,ease:io}],
 xx:[{t:1.21,dur:0.2,x:780,y:820,s:0.95,ease:out},{t:2.17,dur:0.25,x:540,y:820,s:0.8,ease:io},{t:2.78,dur:0.3,x:540,y:900,s:0.62,ease:io},{t:4.78,dur:0.3,x:540,y:820,s:0.8,ease:io}],
 ps:[{t:2.23,dur:0.2,x:885,y:820,s:0.8,ease:out},{t:2.78,dur:0.3,x:850,y:900,s:0.62,ease:io},{t:4.78,dur:0.3,x:885,y:820,s:0.8,ease:io}],
 gta:[{t:3.55,dur:0.2,x:540,y:470,s:0.75,ease:out},{t:3.81,dur:0.5,x:540,y:470,s:0.82,ease:out},{t:4.76,dur:0.18,x:-700,y:470,s:0.82,ease:x=>x*x}],
};
const ARR={gta:3.55,xs:-0.04,xx:1.21,ps:2.23};
const prev={};
function render(t){
 for(const id in TR){const a=track(TR[id],t),b=track(TR[id],t-1/30);
  const v=Math.abs(a.x-b.x);const ph={gta:0,xs:0,xx:1.7,ps:3.1}[id];
  const by=Math.sin(t*2.1+ph)*10,r=Math.sin(t*1.6+ph)*1.5;
  $(id).setAttribute('transform',\`translate(\${a.x} \${a.y+by}) rotate(\${r}) scale(\${a.s})\`);
  $('mbb_'+id).setAttribute('stdDeviation',\`\${Math.min(60,v*0.35)/Math.max(a.s,.5)} 0\`);
  $(id).style.display=a.x>1500||a.x<-650?'none':'';
  
  const sa=t-ARR[id];const L=sa<0?0:sa<F?60:Math.max(0,60*(1-(sa-F)/0.45));
  for(let k=0;k<4;k++){const p=$('sp_'+id+'_'+k);p.setAttribute('d',\`M\${DIM[id][0]*0.62+(1-Math.min(1,Math.max(0,(sa-F)/0.45)))*20} \${-DIM[id][1]*0.82+k*DIM[id][1]*0.2} l\${L} 0\`);p.style.display=L>1?'':'none';}}
 // Texte
 const pop=(id,t0,t1,x,y)=>{const on=t>=t0&&t<t1;$(id).style.display=on?'':'none';const s=back((t-t0)/.22);$(id).setAttribute('transform',\`translate(\${x} \${y})\`);$(id).firstElementChild.setAttribute('transform',\`scale(\${s})\`);};
 
 
 pop('b1',8.17,99,195,520);pop('b2',8.3,99,540,520);pop('b3',8.43,99,885,520);
 pop('hd',99,99,540,250);pop('hd2',6.45,7.02,540,250);$('warn').style.display='none';
 // Spotlight + Kamera-Zoom bei "Bei einer davon..."
 let so=0,sx=0;if(false){so=.55;sx=Math.sin((t-5.3)*3.4)*330;}
 $('spot').setAttribute('opacity',so);$('spot').setAttribute('transform',\`translate(\${sx} 0)\`);
 let z=1;if(t>4.78)z=1+0.07*out((t-4.78)/1.6);if(t>7.02)z=1+0.07*(1-out((t-7.02)/.3));
 let sh=0;if(t>6.45&&t<6.77){const d=(t-6.45)/.32;sh=Math.sin(d*38)*16*(1-d);}
 $('cam').setAttribute('transform',\`translate(\${540+sh} 650) scale(\${z}) translate(-540 -650)\`);
 caption(t);
 BL.forEach((B,n)=>{const g=$('bl'+n);const t0=B[4]-0.06,t1=B[5];const on=t>=t0&&t<t1+0.15;g.style.display=on?'':'none';if(!on)return;
  g.style.opacity=t>t1?1-(t-t1)/0.15:1;g.querySelectorAll('.st').forEach(p=>{const i=+p.dataset.i;const u=cl((t-t0-i*0.035)/0.09);p.setAttribute('stroke-dashoffset',100*(1-u));});});
 // Figur
 let cur=TL[0];TL.forEach(p=>{if(t>=p[0])cur=p;});
 document.querySelectorAll('.pz').forEach(g=>g.style.display='none');const fr=Math.round(t*30);const lv=MLV[fr]||0;$('pose_'+cur[1]+'_'+lv).style.display='';
 const since=t-cur[0];const pp=since<0.12?1.07-0.07*(since/0.12):1;
 const bob=Math.sin(t*2.4)*20,sway=Math.sin(t*1.8)*2.2,dx=Math.sin(t*1.3)*10;const fsh=$('fsh');fsh.setAttribute('cx',540+dx);fsh.setAttribute('rx',210-bob*2.2);fsh.setAttribute('opacity',(.16-bob*.003).toFixed(3));
 $('fig').setAttribute('transform',\`translate(\${540+dx} \${985+bob}) rotate(\${sway+(LEAN[cur[1]]||0)} 0 900) scale(\${1.0*pp}) translate(-540 0)\`);
}
const TL=${JSON.stringify(POSE_TL)};const MLV=${JSON.stringify(MOUTHLV.map(v => VL.indexOf(v)))};const BL=${JSON.stringify(BL)};const LEAN={duda:-5,geld:4,oben:6,denken:-3,schock:0,daumen:-4};
const WORDS=[["Xbox", 0.02, 0.39], ["Series", 0.39, 0.78], ["S,", 0.83, 1.13], ["Series", 1.17, 1.54], ["X", 1.59, 1.87], ["oder", 1.88, 2.19], ["PS5.", 2.19, 2.74], ["Auf", 2.78, 2.85], ["welcher", 2.85, 3.24], ["solltest", 3.24, 3.51], ["du", 3.51, 3.61], ["GTA", 3.61, 3.96], ["6", 3.97, 4.22], ["zocken?", 4.27, 4.78], ["Bei", 4.78, 4.89], ["einer", 4.89, 5.22], ["davon", 5.22, 5.48], ["wirst", 5.48, 5.67], ["du", 5.67, 5.72], ["dich", 5.72, 5.91], ["richtig", 5.92, 6.45], ["ärgern.", 6.45, 6.99], ["Und", 7.02, 7.19], ["welche", 7.19, 7.38], ["ich", 7.38, 7.51], ["nehmen", 7.51, 7.89], ["würde,", 7.89, 8.17], ["kommt", 8.17, 8.4], ["am", 8.4, 8.5], ["Ende!", 8.5, 8.72]];const GROUPS=[[0,2],[3,4],[5,6],[7,8],[9,10],[11,13],[14,16],[17,19],[20,21],[22,24],[25,26],[27,29]];const KEY=new Set([2,4,6,11,12,21,29]);
function caption(t){let g=GROUPS.find(([a,b])=>t>=WORDS[a][1]-0.03&&(t<(WORDS[b+1]?WORDS[b+1][1]-0.03:99)));const el=$('cap');if(!g){el.innerHTML='';return;}
 const ws=[];for(let i=g[0];i<=g[1];i++)if(t>=WORDS[i][1]-0.03)ws.push(i);
 const words=[];for(let i=g[0];i<=g[1];i++)words.push(i);
 // feste Positionen: ganze Zeile messen über Zeichen-Schätzung
 let fs=80;let html='';const txt=words.map(i=>WORDS[i][0].toUpperCase());const C=document.createElement('canvas').getContext('2d');const mw=f=>{C.font=f+'px CAP';return txt.map(s=>C.measureText(s).width+f*0.28);};let w=mw(fs);let tot=w.reduce((a,b)=>a+b,0);if(tot>960){fs=fs*960/tot;w=mw(fs);tot=w.reduce((a,b)=>a+b,0);}let x=540-tot/2;
 words.forEach((i,k)=>{const cx=x+w[k]/2;x+=w[k];if(!ws.includes(i))return;const age=t-WORDS[i][1];const s=age<0.12?0.7+0.3*back(age/0.12):1;
  html+=\`<g transform="translate(\${cx} \${990+Math.sin(t*3.4+k*.9)*9}) rotate(\${(Math.sin(t*2.3+k*1.7)*3).toFixed(2)}) scale(\${s})"><text text-anchor="middle" font-family="CAP" font-size="\${fs}" fill="\${KEY.has(i)?'#ffd60a':'#fff'}" stroke="#111" stroke-width="14" paint-order="stroke">\${txt[k]}</text></g>\`;});
 el.innerHTML=html;}

render(0);
</script></body></html>`;
fs.writeFileSync(__dirname + '/'+(process.env.SC||'scene8.html'), html);
