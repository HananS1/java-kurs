// Vorschau v2: wenige Farben (Weiß/Gelb/Rot), große Figur mit Posenwechsel pro Satz, schwebende Produkte.
const fs = require('fs');
const { POSES } = require('./figur2.js');
const D = '/tmp/claude-0/s/523204879055/scratchpad/';
const OL = 'stroke="#111" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"';

// Zeitplan aus den Wort-Zeiten der Stimme
const POSE_TL = [[0, 'duda'], [2.5, 'oben'], [5.3, 'denken'], [6.98, 'schock'], [7.38, 'daumen']];

const seriesS = `<g><path d="M20 70 L55 35 L265 35 L230 70 Z" fill="#f4f4f4" ${OL}/>
 <path d="M230 70 L265 35 L265 420 L230 455 Z" fill="#d9d9d9" ${OL}/>
 <rect x="20" y="70" width="210" height="385" fill="#fafafa" ${OL}/>
 <circle cx="125" cy="200" r="78" fill="#1c1c1c" ${OL}/>
 ${Array.from({ length: 6 }, (_, i) => `<circle cx="125" cy="200" r="${14 + i * 11}" fill="none" stroke="#333" stroke-width="3"/>`).join('')}
 <circle cx="45" cy="95" r="9" fill="none" stroke="#999" stroke-width="3"/><path d="M45 380 L45 425" stroke="#aaa" stroke-width="6" stroke-linecap="round"/></g>`;
const seriesX = `<g><path d="M20 60 L60 20 L250 20 L210 60 Z" fill="#2b2b2b" ${OL}/>
 <path d="M210 60 L250 20 L250 470 L210 510 Z" fill="#151515" ${OL}/>
 <rect x="20" y="60" width="190" height="450" fill="#232323" ${OL}/>
 <ellipse cx="135" cy="40" rx="62" ry="15" fill="#3aff6a" opacity=".85"/>
 ${Array.from({ length: 40 }, (_, i) => { const c = i % 10, r = Math.floor(i / 10); return `<circle cx="${68 + c * 15 + r * 9}" cy="${28 + r * 6}" r="3" fill="#0b0b0b"/>`; }).join('')}
 <circle cx="40" cy="82" r="8" fill="none" stroke="#bbb" stroke-width="3"/><path d="M40 370 L40 440" stroke="#555" stroke-width="6" stroke-linecap="round"/></g>`;

const word = (id, txt, c, fs) => `<g id="${id}"><g class="s">
 <text text-anchor="middle" font-family="AN" font-size="${fs}" fill="#000" x="5" y="9" opacity=".3">${txt}</text>
 <text text-anchor="middle" font-family="AN" font-size="${fs}" fill="${c}" stroke="#111" stroke-width="14" paint-order="stroke">${txt}</text></g></g>`;
const badge = id => `<g id="${id}"><g class="s"><g transform="rotate(-6)"><rect x="-95" y="-48" width="190" height="96" rx="12" fill="#e5312f" stroke="#111" stroke-width="7"/>
 <text text-anchor="middle" y="30" font-family="AN" font-size="76" fill="#fff">?/10</text></g></g></g>`;

const poseSvgs = Object.keys(POSES).map(k => `<g id="pose_${k}" style="display:none">${POSES[k]()}</g>`).join('');

const html = `<!doctype html><html><head><style>@font-face{font-family:AN;src:url(file://${D}fonts/anton.woff2)}body{margin:0}</style></head><body>
<svg width="1080" height="1920" viewBox="0 0 1080 1920"><defs>
<filter id="paper" x="0" y="0" width="100%" height="100%">
 <feTurbulence type="fractalNoise" baseFrequency="0.0032 0.0042" numOctaves="5" seed="21" result="n"/>
 <feDiffuseLighting in="n" lighting-color="#ececec" surfaceScale="20" result="l"><feDistantLight azimuth="235" elevation="46"/></feDiffuseLighting>
 <feComponentTransfer in="l"><feFuncR type="linear" slope="1.4" intercept="-.02"/><feFuncG type="linear" slope="1.4" intercept="-.02"/><feFuncB type="linear" slope="1.4" intercept="-.02"/></feComponentTransfer>
</filter>
<pattern id="karo" width="54" height="54" patternUnits="userSpaceOnUse"><path d="M54 0 L0 0 0 54" fill="none" stroke="#8fb3d6" stroke-width="2.2"/></pattern>
<filter id="crease" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.0032 0.0042" numOctaves="5" seed="21" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="34" xChannelSelector="R" yChannelSelector="G"/></filter>
<filter id="sh"><feDropShadow dx="6" dy="14" stdDeviation="8" flood-opacity=".28"/></filter></defs>
<rect width="1080" height="1920" filter="url(#paper)"/>
<g filter="url(#crease)" opacity=".55" style="mix-blend-mode:multiply"><rect width="1080" height="1920" fill="url(#karo)"/><path d="M118 0 L118 1920" stroke="#e8798a" stroke-width="3"/></g>
${word('w1', 'AUF WELCHER KONSOLE', '#fff', 118)}${word('w2', 'GTA 6 ZOCKEN?', '#ffd60a', 175)}
<polygon id="spot" points="520,470 560,470 780,1060 300,1060" fill="#fff6b0" opacity="0"/>
<g id="p1" filter="url(#sh)"><g transform="translate(-142 -455) scale(1)">${seriesS}</g></g>
<g id="p2" filter="url(#sh)"><g transform="translate(-135 -510)">${seriesX}</g></g>
<g id="p3" filter="url(#sh)"><image href="file://${D}toon/ps5.png" x="-230" y="-640" width="460" height="640" preserveAspectRatio="xMidYMax meet"/></g>
${word('l1', 'SERIES S', '#fff', 64)}${word('l2', 'SERIES X', '#fff', 64)}${word('l3', 'PS5', '#fff', 64)}
${badge('b1')}${badge('b2')}${badge('b3')}

<g id="fig">${poseSvgs}</g>
</svg>
<script>
const $=id=>document.getElementById(id);const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const back=x=>{x=cl(x);const c=1.9;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2);};
const TL=${JSON.stringify(POSE_TL)};
function place(id,t0,t,x,y,extra=''){const s=t<t0?0:back((t-t0)/0.25);$(id).setAttribute('transform',\`translate(\${x} \${y}) \${extra}\`);$(id).firstElementChild.setAttribute('transform',\`scale(\${s})\`);}
function render(t){
 place('w1',0.12,t,540,200);place('w2',1.46,t,540,380);
 // Produkte: Pop-in + Schweben (Auf/Ab + leichtes Kippen)
 [['p1',2.54,200,0],['p2',3.58,540,1.7],['p3',4.65,875,3.1]].forEach(([id,t0,x,ph])=>{
   const by=Math.sin(t*2.1+ph)*11, r=Math.sin(t*1.6+ph)*1.6;
   const s=t<t0?0:back((t-t0)/0.3);
   $(id).setAttribute('transform',\`translate(\${x} \${1030+by}) rotate(\${r}) scale(\${s*0.85})\`);});
 place('l1',2.62,t,200,1110);place('l2',3.66,t,540,1110);place('l3',4.73,t,875,1110);
 // Spotlight sucht bei "Bei einer davon..."
 let so=0,sx=0;if(t>5.3&&t<7.0){so=.55;sx=Math.sin((t-5.3)*3.4)*330;}
 $('spot').setAttribute('opacity',so);$('spot').setAttribute('transform',\`translate(\${sx} 0)\`);
 // Bewertungs-Badges bei "alle drei"
 place('b1',7.62,t,200,820,'');place('b2',8.04,t,540,820,'');place('b3',8.26,t,875,820,'');
 // Figur: harter Posenwechsel + kleiner Pop, leichtes Wippen
 let cur=TL[0],ti=0;TL.forEach((p,i)=>{if(t>=p[0]){cur=p;ti=i;}});
 document.querySelectorAll('[id^=pose_]').forEach(g=>g.style.display='none');$('pose_'+cur[1]).style.display='';
 const since=t-cur[0];const pop=since<0.12?1.06-0.06*(since/0.12):1;
 const bob=Math.sin(t*2.4)*13, sway=Math.sin(t*1.8)*1.8;
 $('fig').setAttribute('transform',\`translate(540 \${1175+bob}) rotate(\${sway} 0 600) scale(\${0.78*pop}) translate(-540 0)\`);
}
render(0);
</script></body></html>`;
fs.writeFileSync(__dirname + '/scene3.html', html);
