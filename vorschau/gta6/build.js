// Baut scene.html: animierte 8-s-Vorschau im Pixl-Stil. render(t) setzt jeden Frame.
const fs = require('fs');
const { POSES } = require('../figur/figur.js');
const D = '/tmp/claude-0/s/523204879055/scratchpad/';
const OL = 'stroke="#161616" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"';

// Xbox Series X – selbst gezeichnet
const xbox = `<g>
 <path d="M20 60 L60 20 L250 20 L210 60 Z" fill="#2b2b2b" ${OL}/>
 <path d="M210 60 L250 20 L250 470 L210 510 Z" fill="#151515" ${OL}/>
 <rect x="20" y="60" width="190" height="450" fill="#232323" ${OL}/>
 <ellipse cx="135" cy="40" rx="62" ry="15" fill="#3aff6a" opacity=".9"/>
 ${Array.from({ length: 40 }, (_, i) => { const c = i % 10, r = Math.floor(i / 10); return `<circle cx="${68 + c * 15 + r * 9}" cy="${28 + r * 6}" r="3" fill="#0b0b0b"/>`; }).join('')}
 <circle cx="40" cy="82" r="8" fill="none" stroke="#bbb" stroke-width="3"/>
 <path d="M40 370 L40 440" stroke="#555" stroke-width="6" stroke-linecap="round"/>
 <path d="M28 470 L52 470" stroke="#777" stroke-width="5"/>
</g>`;
// Gaming-PC – selbst gezeichnet
const fan = (x, y, c) => `<circle cx="${x}" cy="${y}" r="44" fill="#1b1b22" stroke="${c}" stroke-width="9"/>
 ${[0, 72, 144, 216, 288].map(a => `<path d="M${x} ${y} q18 -10 ${Math.cos(a * Math.PI / 180) * 34} ${Math.sin(a * Math.PI / 180) * 34}" stroke="#555" stroke-width="7" fill="none" transform="rotate(${a} ${x} ${y})" class="blade"/>`).join('')}
 <circle cx="${x}" cy="${y}" r="10" fill="#333" ${OL}/>`;
const pc = `<g>
 <path d="M20 50 L60 15 L270 15 L230 50 Z" fill="#3a3a44" ${OL}/>
 <path d="M230 50 L270 15 L270 475 L230 510 Z" fill="#202028" ${OL}/>
 <rect x="20" y="50" width="210" height="460" rx="6" fill="#2a2a33" ${OL}/>
 <rect x="38" y="68" width="174" height="424" rx="4" fill="#7fd3ff" opacity=".18" ${OL}/>
 <g id="fans">${fan(125, 150, '#ff3df2')}${fan(125, 270, '#3dc8ff')}${fan(125, 390, '#7dff3d')}</g>
 <path d="M50 80 L95 80" stroke="#fff" stroke-width="6" opacity=".6" stroke-linecap="round"/>
</g>`;
// GTA-VI-Schachtel als Schrift-Grafik (kein Original-Cover)
const gta = `<g>
 <defs><linearGradient id="sun" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff5fa2"/><stop offset=".55" stop-color="#ffb347"/><stop offset="1" stop-color="#7b3fe4"/></linearGradient></defs>
 <rect x="0" y="0" width="270" height="350" rx="10" fill="url(#sun)" ${OL}/>
 <rect x="0" y="0" width="270" height="44" rx="10" fill="#1452d6" ${OL}/>
 <text x="135" y="32" text-anchor="middle" font-family="AN" font-size="28" fill="#fff">KONSOLE / PC</text>
 <path d="M30 300 q15 -120 40 -130 q-10 -30 10 -40 M60 300 q-5 -90 30 -110" stroke="#1b5e20" stroke-width="10" fill="none" stroke-linecap="round"/>
 <text x="135" y="230" text-anchor="middle" font-family="AN" font-size="150" fill="#fff" stroke="#161616" stroke-width="9" paint-order="stroke">VI</text>
 <text x="135" y="290" text-anchor="middle" font-family="AN" font-size="44" fill="#ffe14d" stroke="#161616" stroke-width="7" paint-order="stroke">GTA</text>
</g>`;

const word = (id, txt, x, y, c, fs) => `<g id="${id}" transform="translate(${x} ${y})"><g class="s">
 <text text-anchor="middle" font-family="AN" font-size="${fs}" fill="#161616" x="6" y="8" opacity=".35">${txt}</text>
 <text text-anchor="middle" font-family="AN" font-size="${fs}" fill="${c}" stroke="#161616" stroke-width="12" paint-order="stroke">${txt}</text></g></g>`;
const lbl = (id, txt, x, y, c) => `<g id="${id}" transform="translate(${x} ${y})"><g class="s"><text text-anchor="middle" font-family="AN" font-size="74" fill="${c}" stroke="#161616" stroke-width="10" paint-order="stroke">${txt}</text></g></g>`;

const html = `<!doctype html><html><head><style>
@font-face{font-family:AN;src:url(file://${D}fonts/anton.woff2)}body{margin:0;background:#000}
</style></head><body><svg id="c" width="1080" height="1920" viewBox="0 0 1080 1920">
<defs>
<filter id="paper" x="0" y="0" width="100%" height="100%">
 <feTurbulence type="fractalNoise" baseFrequency="0.0035 0.0045" numOctaves="5" seed="21" result="n"/>
 <feDiffuseLighting in="n" lighting-color="#e9e7e3" surfaceScale="18" result="l"><feDistantLight azimuth="235" elevation="48"/></feDiffuseLighting>
 <feTurbulence type="fractalNoise" baseFrequency="0.6" numOctaves="2" seed="9" result="g"/>
 <feColorMatrix in="g" type="saturate" values="0" result="g1"/><feComponentTransfer in="g1" result="g2"><feFuncR type="linear" slope=".18" intercept=".82"/><feFuncG type="linear" slope=".18" intercept=".82"/><feFuncB type="linear" slope=".18" intercept=".82"/></feComponentTransfer>
 <feBlend in="l" in2="g2" mode="multiply" result="b"/>
 <feComponentTransfer in="b"><feFuncR type="linear" slope="1.35" intercept="0.02"/><feFuncG type="linear" slope="1.35" intercept="0.01"/><feFuncB type="linear" slope="1.33" intercept="0"/></feComponentTransfer>
</filter>
<filter id="brush"><feTurbulence type="fractalNoise" baseFrequency="0.04" numOctaves="3" seed="4"/><feDisplacementMap in="SourceGraphic" scale="38"/></filter>
<filter id="sh"><feDropShadow dx="8" dy="12" stdDeviation="6" flood-opacity=".3"/></filter>
<clipPath id="wipe"><rect id="wiperect" x="60" y="590" width="0" height="760"/></clipPath>
</defs>
<rect width="1080" height="1920" filter="url(#paper)"/>
<g id="cam">
${word('w1', 'AUF WELCHER', 540, 230, '#2f7bff', 130)}${word('w2', '', 540, 230, '#2f7bff', 10)}
${word('w3', 'KONSOLE', 540, 375, '#5bd23a', 140)}
${word('w4', 'GTA 6', 300, 520, '#ff4fa3', 130)}${word('w5', 'ZOCKEN?', 730, 520, '#ff3b30', 130)}
<g clip-path="url(#wipe)"><g filter="url(#brush)" opacity=".75">
 <path d="M110 740 C300 680 800 690 980 740 L990 800 C700 760 350 770 100 820 Z M100 860 C400 810 750 820 990 870 L985 940 C700 900 380 910 105 960 Z M110 1000 C420 950 760 960 990 1010 L990 1080 C700 1040 380 1050 110 1100 Z M120 1140 C420 1090 760 1100 980 1150 L975 1220 C700 1180 400 1190 120 1240 Z" fill="#ff8fb3"/>
</g></g>
<g id="shelf" filter="url(#sh)"><rect x="60" y="1295" width="960" height="70" fill="#c98a4b" ${OL}/><rect x="60" y="1365" width="960" height="34" fill="#9c6533" ${OL}/>
 ${Array.from({ length: 18 }, (_, i) => `<path d="M${100 + i * 52} 1368 L${100 + i * 52} 1396" stroke="#161616" stroke-width="4"/>`).join('')}
 <path d="M90 1320 L300 1320 M420 1335 L700 1335 M780 1318 L990 1318" stroke="#8a5528" stroke-width="5" stroke-linecap="round"/></g>
<g id="p1" filter="url(#sh)"><image href="file://${D}toon/ps5.png" x="-210" y="-660" width="420" height="660" preserveAspectRatio="xMidYMax meet"/></g>
<g id="p2" filter="url(#sh)"><g transform="translate(-135 -515)">${xbox}</g></g>
<g id="p3" filter="url(#sh)"><g transform="translate(-145 -515)">${pc}</g></g>
${lbl('l1', 'PS5', 230, 1490, '#3d8bff')}${lbl('l2', 'XBOX', 540, 1490, '#5bd23a')}${lbl('l3', 'PC', 850, 1490, '#ff4fa3')}
<polygon id="spot" points="510,600 570,600 800,1310 280,1310" fill="#fff3a0" opacity="0" style="mix-blend-mode:screen"/>
<g id="gta" filter="url(#sh)">${gta}</g>
<g id="stamp" opacity="0"><g transform="rotate(-12)"><rect x="-230" y="-95" width="460" height="190" rx="16" fill="none" stroke="#e0262b" stroke-width="18"/>
 <text text-anchor="middle" y="52" font-family="AN" font-size="150" fill="#e0262b" letter-spacing="8">???</text></g></g>
<g id="fig"><svg id="figA" x="0" y="0" width="560" height="784" viewBox="0 70 500 700">${POSES.zeigen()}</svg>
<svg id="figB" x="0" y="0" width="560" height="784" viewBox="0 70 500 700" style="display:none">${POSES.schock()}</svg></g>
</g></svg>
<script>
const $=id=>document.getElementById(id);
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const back=x=>{x=cl(x);const c=1.9;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2);};
const out=x=>1-Math.pow(1-cl(x),3);
function pop(id,t0,t,x,y){const k=cl((t-t0)/0.28);const s=t<t0?0:back(k);$(id).setAttribute('transform',\`translate(\${x} \${y})\`);$(id).firstElementChild.setAttribute('transform',\`scale(\${s})\`);$(id).style.opacity=t<t0?0:1;}
function render(t){
 // Titel
 pop('w1',0.05,t,540,230);pop('w3',0.45,t,540,375);pop('w4',0.85,t,300,520);pop('w5',1.05,t,730,520);
 // Pinselfläche
 $('wiperect').setAttribute('width',960*out((t-1.3)/0.6));
 // Produkte fallen von unten rein
 [['p1',1.7,230],['p2',2.15,540],['p3',2.6,850]].forEach(([id,t0,x])=>{const k=(t-t0)/0.45;const y=1305+(1-back(k))*900;$(id).setAttribute('transform',\`translate(\${x} \${t<t0?3000:y}) scale(.8)\`);});
 pop('l1',2.0,t,230,1490);pop('l2',2.45,t,540,1490);pop('l3',2.9,t,850,1490);
 // GTA-Box fliegt oben rein und schwebt
 const gk=(t-3.3)/0.5;const gy=t<3.3?-500:595+(1-back(gk))*-700+Math.sin(t*3)*8;$('gta').setAttribute('transform',\`translate(465 \${gy}) rotate(\${-6+Math.sin(t*2)*2} 135 175) scale(.55)\`);
 // Spotlight wandert
 let so=0,sx=0;if(t>4.2&&t<6.2){so=0.55;const u=(t-4.2)/2;sx=Math.sin(u*Math.PI*2.2)*310;}
 $('spot').setAttribute('opacity',so);$('spot').setAttribute('transform',\`translate(\${sx} 0)\`);
 // Stempel knallt drauf
 const st=6.3;if(t>=st){const k=cl((t-st)/0.14);const s=2.4-1.4*k;$('stamp').setAttribute('opacity',k);$('stamp').setAttribute('transform',\`translate(540 1060) scale(\${s})\`);}else $('stamp').setAttribute('opacity',0);
 // Kamera-Wackler beim Stempel
 let sh=0;if(t>st+0.14&&t<st+0.5){const d=(t-st-0.14)/0.36;sh=Math.sin(d*40)*14*(1-d);}
 $('cam').setAttribute('transform',\`translate(\${sh} \${sh*0.6})\`);
 // Figur kommt hoch, wippt, Schock beim Stempel
 const fk=(t-3.6)/0.5;const fy=t<3.6?2300:1560+(1-back(fk))*700+Math.sin(t*4)*6;
 $('fig').setAttribute('transform',\`translate(260 \${fy}) rotate(\${Math.sin(t*2.5)*2} 280 400)\`);
 const shock=t>=st+0.1;$('figA').style.display=shock?'none':'';$('figB').style.display=shock?'':'none';
 // Lüfter drehen
 document.querySelectorAll('.blade').forEach((b,i)=>{});
 $('fans').querySelectorAll('g,path.blade').forEach(()=>{});
}
render(0);
</script></body></html>`;
fs.writeFileSync(__dirname + '/scene.html', html);
