// Zeichnungs-Bibliothek: jede Funktion (p = eindeutiger Präfix) liefert SVG, unten mittig verankert (y negativ = oben).
const D = '/tmp/claude-0/s/523204879055/scratchpad/';
const K = '#111', OL = 'stroke="#111" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"';
const seriesS = () => `<g transform="translate(-142 -455)"><path d="M20 70 L55 35 L265 35 L230 70 Z" fill="#f4f4f4" ${OL}/>
 <path d="M230 70 L265 35 L265 420 L230 455 Z" fill="#d9d9d9" ${OL}/><rect x="20" y="70" width="210" height="385" fill="#fafafa" ${OL}/>
 <circle cx="125" cy="200" r="78" fill="#1c1c1c" ${OL}/>${Array.from({ length: 6 }, (_, i) => `<circle cx="125" cy="200" r="${14 + i * 11}" fill="none" stroke="#333" stroke-width="3"/>`).join('')}
 <circle cx="45" cy="95" r="9" fill="none" stroke="#999" stroke-width="3"/><path d="M45 380 L45 425" stroke="#aaa" stroke-width="6" stroke-linecap="round"/></g>`;
const seriesX = () => `<g transform="translate(-135 -510)"><path d="M20 60 L60 20 L250 20 L210 60 Z" fill="#2b2b2b" ${OL}/>
 <path d="M210 60 L250 20 L250 470 L210 510 Z" fill="#151515" ${OL}/><rect x="20" y="60" width="190" height="450" fill="#232323" ${OL}/>
 <ellipse cx="135" cy="40" rx="62" ry="15" fill="#3aff6a" opacity=".85"/>
 ${Array.from({ length: 40 }, (_, i) => { const c = i % 10, r = Math.floor(i / 10); return `<circle cx="${68 + c * 15 + r * 9}" cy="${28 + r * 6}" r="3" fill="#0b0b0b"/>`; }).join('')}
 <circle cx="40" cy="82" r="8" fill="none" stroke="#bbb" stroke-width="3"/><path d="M40 370 L40 440" stroke="#555" stroke-width="6" stroke-linecap="round"/></g>`;
const ps5 = () => `<image href="file://${D}toon/ps5.png" x="-230" y="-640" width="460" height="640" preserveAspectRatio="xMidYMax meet"/>`;
const ps5pro = () => ps5() + `<g transform="translate(0 -300) rotate(-8)"><rect x="-95" y="-52" width="190" height="96" rx="14" fill="#111" stroke="#fff" stroke-width="6"/><text text-anchor="middle" y="28" font-family="AN" font-size="78" fill="#fff">PRO</text></g>`;
const gta = () => `<g transform="translate(-135 -350)"><defs><linearGradient id="sun" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff7a9c"/><stop offset=".6" stop-color="#ffb347"/><stop offset="1" stop-color="#6a3fd4"/></linearGradient></defs>
 <rect x="0" y="0" width="270" height="350" rx="10" fill="url(#sun)" ${OL}/><rect x="0" y="0" width="270" height="44" rx="10" fill="#1452d6" ${OL}/>
 <path d="M30 330 q15 -120 40 -130 q-10 -30 10 -40 M62 330 q-5 -90 30 -110" stroke="#1b3d22" stroke-width="10" fill="none" stroke-linecap="round"/>
 <text x="135" y="235" text-anchor="middle" font-family="AN" font-size="150" fill="#fff" stroke="#111" stroke-width="9" paint-order="stroke">VI</text>
 <text x="135" y="295" text-anchor="middle" font-family="AN" font-size="44" fill="#ffd60a" stroke="#111" stroke-width="7" paint-order="stroke">GTA</text></g>`;
// --- Fernseher mit Spielszene (Vice-City-Stimmung): scharf oder verpixelt ---
function scene(x0, y0, w, h) { // scharfe Szene im Rechteck
  const sun = `<circle cx="${x0 + w * .7}" cy="${y0 + h * .42}" r="${h * .16}" fill="#ffe27a"/>`;
  const city = Array.from({ length: 9 }, (_, i) => { const bw = w / 14, bh = h * (.12 + ((i * 37) % 7) / 30); return `<rect x="${x0 + w * .05 + i * bw * 1.15}" y="${y0 + h * .62 - bh}" width="${bw}" height="${bh}" fill="#6a4c9c" opacity=".85"/>`; }).join('');
  const palm = (px, s) => `<g transform="translate(${px} ${y0 + h * .8}) scale(${s})"><path d="M0 0 Q6 -60 -4 -120" stroke="#3b2a1a" stroke-width="9" fill="none"/>${[-60, -20, 20, 60, 100].map(a => `<path d="M-4 -120 q${Math.cos(a * Math.PI / 180) * 40} ${-20 + Math.sin(a * Math.PI / 180) * 10} ${Math.cos(a * Math.PI / 180) * 70} ${Math.sin(a * Math.PI / 180) * 40 + 10}" stroke="#1f6b3a" stroke-width="12" fill="none" stroke-linecap="round"/>`).join('')}</g>`;
  return `<rect x="${x0}" y="${y0}" width="${w}" height="${h * .62}" fill="url(#skyg)"/>${sun}${city}<rect x="${x0}" y="${y0 + h * .62}" width="${w}" height="${h * .12}" fill="#2aa7c9"/>
   <rect x="${x0}" y="${y0 + h * .74}" width="${w}" height="${h * .26}" fill="#3c3c46"/><path d="M${x0} ${y0 + h * .87} L${x0 + w} ${y0 + h * .87}" stroke="#ffd60a" stroke-width="5" stroke-dasharray="26 20"/>
   <g transform="translate(${x0 + w * .38} ${y0 + h * .86})"><rect x="-46" y="-26" width="92" height="26" rx="8" fill="#e5312f"/><rect x="-28" y="-44" width="52" height="22" rx="6" fill="#e5312f"/><rect x="-20" y="-40" width="36" height="14" fill="#9ad8ff"/><circle cx="-26" cy="2" r="11" fill="#111"/><circle cx="26" cy="2" r="11" fill="#111"/></g>
   ${palm(x0 + w * .12, .9)}${palm(x0 + w * .9, 1.05)}`;
}
function pixScene(x0, y0, w, h, n = 22) { // verpixelt: Raster aus Farbblöcken
  const m = Math.round(n * h / w), cw = w / n, ch = h / m; let s = '';
  for (let j = 0; j < m; j++) for (let i = 0; i < n; i++) {
    const u = (i + .5) / n, v = (j + .5) / m; let c;
    if (v < .62) { const k = v / .62; c = `rgb(${Math.round(120 + 135 * k)},${Math.round(190 - 40 * k)},${Math.round(255 - 120 * k)})`;
      if (Math.hypot((u - .7) * w, (v - .42) * h) < h * .16) c = '#ffe27a';
      if (u > .05 && u < .75 && v > .62 - (.12 + ((Math.floor((u - .05) / (1 / 12.2)) * 37) % 7) / 30) && v < .62) c = '#6a4c9c'; }
    else if (v < .74) c = '#2aa7c9'; else c = v > .85 && v < .89 ? '#c9a92a' : '#3c3c46';
    if ((Math.abs(u - .12) < .02 || Math.abs(u - .9) < .025) && v > .45 && v < .8) c = '#3b2a1a';
    if ((Math.hypot(u - .12, (v - .45) * .6) < .08 || Math.hypot(u - .9, (v - .43) * .6) < .09) && v < .55) c = '#1f6b3a';
    if (u > .3 && u < .46 && v > .78 && v < .88) c = '#e5312f';
    s += `<rect x="${(x0 + i * cw).toFixed(1)}" y="${(y0 + j * ch).toFixed(1)}" width="${(cw + .6).toFixed(1)}" height="${(ch + .6).toFixed(1)}" fill="${c}"/>`;
  }
  return s;
}
const tvFrame = (p, inner, extra = '') => `<defs><linearGradient id="skyg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7ec8ff"/><stop offset="1" stop-color="#ffb08a"/></linearGradient><clipPath id="${p}_c"><rect x="-240" y="-385" width="480" height="280" rx="6"/></clipPath></defs>
 <path d="M-18 -92 L-24 -40 L24 -40 L18 -92 Z" fill="#333" ${OL}/><ellipse cx="0" cy="-34" rx="120" ry="16" fill="#333" ${OL}/>
 <rect x="-262" y="-405" width="524" height="318" rx="20" fill="#1d1d1d" ${OL}/><g clip-path="url(#${p}_c)">${inner}</g><rect x="-240" y="-385" width="480" height="280" rx="6" fill="none" stroke="#000" stroke-width="4"/>${extra}`;
const tvhd = p => tvFrame(p, scene(-240, -385, 480, 280), `<g id="${p}_sp" opacity="0">${[[-230, -420, 1.2], [250, -390, 1], [200, -80, .8], [-260, -120, .9]].map(([x, y, s]) => `<path transform="translate(${x} ${y}) scale(${s})" d="M0 -36 Q6 -6 36 0 Q6 6 0 36 Q-6 6 -36 0 Q-6 -6 0 -36 Z" fill="#ffd60a" stroke="#111" stroke-width="5"/>`).join('')}</g>`);
const tvpix = p => tvFrame(p, pixScene(-240, -385, 480, 280));
const tv120 = p => tvFrame(p, scene(-240, -385, 480, 280), `<g transform="translate(170 -350) rotate(6)"><rect x="-70" y="-30" width="140" height="58" rx="10" fill="#2f7bff" stroke="#111" stroke-width="6"/><text text-anchor="middle" y="16" font-family="AN" font-size="42" fill="#fff">120 HZ</text></g>`);
// --- Tacho (FPS) ---
const gauge = p => { const R = 200, cy = -70, arc = (a0, a1, c) => { const P = a => [Math.sin(a * Math.PI / 180) * R, cy - Math.cos(a * Math.PI / 180) * R]; const [x0, y0] = P(a0), [x1, y1] = P(a1); return `<path d="M${x0} ${y0} A${R} ${R} 0 0 1 ${x1} ${y1}" stroke="${c}" stroke-width="44" fill="none"/>`; };
  return `<path d="M${-R - 40} ${cy} A${R + 40} ${R + 40} 0 0 1 ${R + 40} ${cy} Z" fill="#fff" ${OL}/>${arc(-88, -30, '#e5312f')}${arc(-30, 0, '#ffb300')}${arc(0, 88, '#2fb34a')}
  ${[-90, -45, 0, 45, 90].map(a => `<path transform="rotate(${a} 0 ${cy})" d="M0 ${cy - R + 30} L0 ${cy - R + 60}" stroke="#111" stroke-width="7" stroke-linecap="round"/>`).join('')}
  <text x="${-R + 30}" y="${cy - 10}" font-family="AN" font-size="40" fill="#111">0</text><text x="0" y="${cy - R + 105}" text-anchor="middle" font-family="AN" font-size="44" fill="#111">30</text><text x="${R - 30}" y="${cy - 10}" text-anchor="end" font-family="AN" font-size="40" fill="#111">60</text>
  <g id="${p}_n" transform="rotate(-90 0 ${cy})"><path d="M-12 ${cy} L0 ${cy - R + 40} L12 ${cy} Z" fill="#e5312f" stroke="#111" stroke-width="6" stroke-linejoin="round"/></g><circle cx="0" cy="${cy}" r="22" fill="#111"/>
  <text x="0" y="${cy + 70}" text-anchor="middle" font-family="AN" font-size="56" fill="#111">FPS</text>`; };
// --- Kurve (FPS-Verlauf) ---
const chart = (vals, col) => p => { const X0 = -240, X1 = 240, Y = v => -40 - (v - 15) / 17 * 280; const pts = vals.map((v, i) => `${(X0 + 20 + i * (X1 - X0 - 40) / (vals.length - 1)).toFixed(1)},${Y(v).toFixed(1)}`).join(' ');
  return `<rect x="${X0 - 20}" y="-350" width="${X1 - X0 + 40}" height="330" rx="18" fill="#fff" ${OL}/>${[30, 25, 20].map(v => `<path d="M${X0} ${Y(v)} L${X1} ${Y(v)}" stroke="#bbb" stroke-width="3" stroke-dasharray="10 8"/><text x="${X0 - 8}" y="${Y(v) + 12}" text-anchor="end" font-family="AN" font-size="34" fill="#111">${v}</text>`).join('')}
  <polyline id="${p}_p" points="${pts}" pathLength="100" stroke-dasharray="100" stroke-dashoffset="100" fill="none" stroke="${col}" stroke-width="12" stroke-linejoin="round" stroke-linecap="round"/>
  <text x="${X1}" y="-12" text-anchor="end" font-family="AN" font-size="34" fill="#666">ZEIT →</text>`; };
// --- Preis-Balken ---
const bars = p => [['SERIES S', 120, '#2fb34a'], ['SERIES X', 300, '#9aa0a6'], ['PS5', 280, '#9aa0a6']].map(([l, w, c], i) => `<text x="-90" y="${-250 + i * 95}" text-anchor="end" font-family="AN" font-size="50" fill="#111" stroke="#fff" stroke-width="8" paint-order="stroke">${l}</text>
  <path id="${p}_b${i}" d="M-70 ${-268 + i * 95} L${-70 + w} ${-268 + i * 95}" pathLength="100" stroke-dasharray="100" stroke-dashoffset="100" stroke="${c}" stroke-width="58" fill="none"/><rect x="-70" y="${-297 + i * 95}" width="${w}" height="58" fill="none" stroke="#111" stroke-width="6" id="${p}_o${i}" opacity="0"/>`).join('') + `<text x="0" y="-10" text-anchor="middle" font-family="AN" font-size="44" fill="#111" opacity=".55">PREIS</text>`;
const warn = p => `<path d="M0 -270 L150 -20 L-150 -20 Z" fill="#ffd60a" ${OL} stroke-width="12"/><text text-anchor="middle" y="-50" font-family="AN" font-size="170" fill="#111">!</text>`;
const speaker = p => `<path d="M-150 -170 L-90 -170 L-20 -240 L-20 -20 L-90 -90 L-150 -90 Z" fill="#fff" ${OL}/>${[0, 1, 2].map(i => `<path id="${p}_w${i}" d="M${20 + i * 40} ${-190 + i * -15} Q${70 + i * 55} -130 ${20 + i * 40} ${-70 + i * 15}" stroke="#111" stroke-width="12" fill="none" stroke-linecap="round"/>`).join('')}
 <g id="${p}_x" transform="translate(90 -130) scale(0)"><path d="M-60 -60 L60 60 M60 -60 L-60 60" stroke="#e5312f" stroke-width="26" stroke-linecap="round"/></g>`;
const car = p => `<path d="M-250 -60 L-240 -120 Q-150 -130 -110 -135 L-50 -200 L120 -200 L190 -130 Q250 -120 255 -80 L255 -60 Z" fill="#e5312f" ${OL}/><path d="M-30 -185 L40 -185 L40 -138 L-90 -138 Z M60 -185 L110 -185 L160 -138 L60 -138 Z" fill="#9ad8ff" ${OL} stroke-width="6"/>
 ${[-150, 150].map(x => `<g transform="translate(${x} -55)"><circle r="52" fill="#222" ${OL}/><circle r="22" fill="#bbb" stroke="#111" stroke-width="6"/></g>`).join('')}
 ${[0, 1, 2].map(i => `<path d="M${280 + i * 10} ${-170 + i * 45} l${90 - i * 20} 0" stroke="#111" stroke-width="10" stroke-linecap="round" opacity=".5"/>`).join('')}`;
const money = p => `${[0, 1, 2, 3, 4].map(i => `<g transform="translate(${-10 + (i % 2) * 14} ${-40 - i * 34}) rotate(${(i % 3 - 1) * 4})"><rect x="-170" y="-34" width="340" height="68" rx="8" fill="#6cc070" ${OL} stroke-width="6"/><circle r="22" fill="#4a9c50" stroke="#111" stroke-width="4"/><text text-anchor="middle" y="11" font-family="AN" font-size="32" fill="#fff">€</text></g>`).join('')}
 ${[0, 1, 2].map(i => `<g transform="translate(${190} ${-30 - i * 24})"><ellipse rx="56" ry="20" fill="#ffd60a" ${OL} stroke-width="6"/></g>`).join('')}`;
const eq = p => `<g transform="translate(0 -110)"><rect x="-80" y="-60" width="160" height="38" rx="12" fill="#ffd60a" ${OL}/><rect x="-80" y="22" width="160" height="38" rx="12" fill="#ffd60a" ${OL}/></g>`;
const follow = p => `<g id="${p}_btn"><circle cx="0" cy="-160" r="120" fill="#fe2c55" ${OL} stroke-width="10"/><path d="M0 -220 L0 -100 M-60 -160 L60 -160" stroke="#fff" stroke-width="30" stroke-linecap="round"/></g>
 <g id="${p}_h" transform="translate(120 20)"><path d="M-30 -120 Q-30 -150 -10 -150 Q10 -150 10 -120 L10 -60 Q40 -70 60 -50 Q85 -60 95 -35 Q120 -40 125 -10 L120 60 Q100 110 40 110 L-20 110 Q-60 80 -80 20 L-90 -20 Q-90 -40 -70 -40 Q-50 -40 -30 -10 Z" fill="#fff" ${OL}/></g>`;
const ART = { xs: seriesS, xx: seriesX, ps: ps5, pp: ps5pro, gta, tvhd, tvpix, tv120, gauge, bars, warn, speaker, car, money, eq, follow,
  chartdrop: chart([30, 30, 29, 30, 27, 25, 26, 24, 25, 22, 20, 21, 20], '#e5312f'), chartflat: chart([30, 30, 29.6, 30, 30, 29.8, 30, 30, 29.7, 30, 30, 30, 30], '#2fb34a'),
  chartps: chart([30, 30, 28, 30, 26, 30, 29, 24, 30, 30, 27, 30, 30], '#ff8a00') };
const DIM = { xs: [175, 470], xx: [170, 520], ps: [175, 640], pp: [175, 640], gta: [190, 370], tvhd: [270, 420], tvpix: [270, 420], tv120: [270, 420], gauge: [250, 300],
  bars: [270, 330], warn: [160, 280], speaker: [220, 260], car: [270, 210], money: [230, 220], eq: [90, 190], follow: [210, 300], chartdrop: [270, 360], chartflat: [270, 360], chartps: [270, 360] };
const COL = { xs: '#6f9fe0', xx: '#6cc070', ps: '#a98ad8', pp: '#f2a65a', gta: '#f2c94c', tvhd: '#7ec8ff', tvpix: '#e88a8a', tv120: '#7ec8ff', gauge: '#f2c94c', bars: '#6cc070', warn: '#e88a8a',
  speaker: '#a98ad8', car: '#f2c94c', money: '#6cc070', eq: '#f2c94c', follow: '#e88a8a', chartdrop: '#e88a8a', chartflat: '#6cc070', chartps: '#f2a65a' };
// --- Küche / Heißluftfritteusen (Crispi-Video) ---
const wings = (n, x0, y0, w, h) => Array.from({ length: n }, (_, i) => { const x = x0 + ((i * 53) % 100) / 100 * w, y = y0 + ((i * 37) % 100) / 100 * h, r = (i * 29) % 40 - 20;
  return `<g transform="translate(${x.toFixed(0)} ${y.toFixed(0)}) rotate(${r})"><ellipse rx="44" ry="24" fill="#b5612a" stroke="#5a2a10" stroke-width="5"/><ellipse rx="26" ry="10" cx="-6" cy="-6" fill="#d98a45" opacity=".8"/></g>`; }).join('');
const glassBox = (p, food = true) => `<path d="M-250 -30 L-215 -40 L215 -40 L250 -30 L250 -10 L-250 -10 Z" fill="#2a2d31" ${OL}/>
 <rect x="-205" y="-250" width="410" height="215" rx="26" fill="#d8eef8" ${OL}/>${food ? `<g clip-path="url(#${p}_gc)">${wings(9, -170, -170, 330, 100)}</g>` : ''}
 <defs><clipPath id="${p}_gc"><rect x="-195" y="-240" width="390" height="195" rx="20"/></clipPath></defs>
 <rect x="-205" y="-250" width="410" height="215" rx="26" fill="#bfe6f7" opacity=".35" stroke="#111" stroke-width="8"/>
 <path d="M-170 -225 L-120 -225 M-175 -205 L-175 -120" stroke="#fff" stroke-width="12" stroke-linecap="round" opacity=".9"/>`;
const crispiHead = p => `<g id="${p}_head"><rect x="-225" y="-300" width="450" height="56" rx="16" fill="#4b5158" ${OL}/>
 <path d="M-165 -300 Q-160 -390 -90 -400 L90 -400 Q160 -390 165 -300 Z" fill="#5a6169" ${OL}/>
 <rect x="-78" y="-480" width="156" height="86" rx="22" fill="#3d4248" ${OL}/><ellipse cx="0" cy="-480" rx="78" ry="16" fill="#e9ecef" ${OL} stroke-width="6"/>
 <text x="0" y="-422" text-anchor="middle" font-family="AN" font-size="38" fill="#fff">NINJA</text><text x="0" y="-335" text-anchor="middle" font-family="AN" font-size="34" fill="#cfd4da">CRISPI</text></g>`;
const crispi = p => glassBox(p) + crispiHead(p);
const basket = p => `<g transform="translate(0 0)"><rect x="-170" y="-470" width="340" height="450" rx="60" fill="#262626" ${OL}/>
 <rect x="-110" y="-430" width="220" height="90" rx="14" fill="#111" stroke="#444" stroke-width="5"/><text x="0" y="-370" text-anchor="middle" font-family="AN" font-size="52" fill="#ff5a3c">200°</text>
 <rect x="-150" y="-300" width="300" height="250" rx="34" fill="#333" ${OL}/><rect x="-60" y="-205" width="120" height="44" rx="18" fill="#1a1a1a" ${OL} stroke-width="6"/>
 <path d="M-150 -30 L150 -30" stroke="#111" stroke-width="8"/></g>`;
const scratch = p => `<circle cx="0" cy="-200" r="190" fill="#3a3a3a" ${OL} stroke-width="10"/><circle cx="0" cy="-200" r="150" fill="#2c2c2c"/>
 ${[[-110, -270, 60, -150], [-40, -320, 90, -110], [-130, -170, -10, -60], [20, -260, 120, -210]].map(([a, b, c, d], i) => `<path id="${p}_s${i}" d="M${a} ${b} L${c} ${d}" pathLength="100" stroke-dasharray="100" stroke-dashoffset="100" stroke="#c9c9c9" stroke-width="9" stroke-linecap="round"/>`).join('')}
 ${[[60, -140], [-60, -250], [100, -280]].map(([x, y]) => `<path d="M${x} ${y} l14 -8 l8 12 l-12 6 Z" fill="#999"/>`).join('')}`;
const eye = p => `<ellipse cx="0" cy="-170" rx="200" ry="125" fill="#fff" ${OL} stroke-width="10"/><g id="${p}_pu"><circle cx="0" cy="-170" r="72" fill="#3b82c4" stroke="#111" stroke-width="7"/><circle cx="0" cy="-170" r="34" fill="#111"/><circle cx="22" cy="-192" r="13" fill="#fff"/></g>
 ${[-140, -70, 0, 70, 140].map(x => `<path d="M${x} ${-170 - Math.sqrt(1 - (x / 200) ** 2) * 125} l${x * .15} -36" stroke="#111" stroke-width="9" stroke-linecap="round"/>`).join('')}`;
const table = p => `<rect x="-290" y="-70" width="580" height="40" rx="10" fill="#b07a4a" ${OL}/><path d="M-240 -30 L-240 0 M240 -30 L240 0" stroke="#111" stroke-width="14"/>
 <g transform="translate(0 -40) scale(.85)">${glassBox(p)}</g><g id="${p}_lid" opacity="0"><rect x="-185" y="-275" width="370" height="34" rx="12" fill="#4b5158" ${OL}/><rect x="-40" y="-298" width="80" height="26" rx="10" fill="#3d4248" ${OL} stroke-width="6"/></g>
 <g transform="translate(250 -70)"><path d="M0 0 L0 -150 M-14 -150 L-14 -110 M14 -150 L14 -110 M-14 -110 Q0 -95 14 -110" stroke="#777" stroke-width="9" fill="none" stroke-linecap="round"/></g>`;
const fridge = p => `<rect x="-200" y="-560" width="400" height="540" rx="30" fill="#f2f6f9" ${OL}/><path d="M-200 -390 L200 -390" stroke="#111" stroke-width="8"/>
 <path d="M150 -520 L150 -430 M150 -350 L150 -250" stroke="#999" stroke-width="16" stroke-linecap="round"/>
 <g transform="translate(-20 -170) scale(.45)">${glassBox(p)}<rect x="-205" y="-290" width="410" height="44" rx="14" fill="#4b5158" ${OL}/></g>
 <text x="-120" y="-460" font-family="AN" font-size="56" fill="#7ec8ff">❄</text>`;
const dish = p => `<rect x="-220" y="-470" width="440" height="450" rx="22" fill="#d7dbe0" ${OL}/><rect x="-200" y="-450" width="400" height="60" rx="10" fill="#9aa3ad" ${OL} stroke-width="6"/>
 <rect x="-190" y="-370" width="380" height="320" rx="14" fill="#5f6b78" ${OL} stroke-width="6"/><g transform="translate(0 -150) scale(.55)">${glassBox(p, false)}</g>
 ${[[-120, -320, 26], [-60, -260, 18], [110, -300, 30], [60, -230, 16], [140, -210, 20], [-140, -230, 14]].map(([x, y, r], i) => `<circle id="${p}_b${i}" cx="${x}" cy="${y}" r="${r}" fill="#e6f6ff" opacity=".85" stroke="#fff" stroke-width="4"/>`).join('')}`;
const jug = p => `<path d="M-170 -420 L170 -420 L150 -30 L-150 -30 Z" fill="#d8eef8" ${OL}/><path d="M170 -360 Q260 -340 240 -230 Q230 -170 160 -160" stroke="#111" stroke-width="22" fill="none"/>
 <path id="${p}_f" d="M-158 -200 L158 -200 L150 -38 L-150 -38 Z" fill="#7ec8ff" opacity=".7"/>${[-340, -280, -220, -160, -100].map(y => `<path d="M-140 ${y} L-90 ${y}" stroke="#111" stroke-width="6"/>`).join('')}
 <text x="20" y="-250" text-anchor="middle" font-family="AN" font-size="96" fill="#111" stroke="#fff" stroke-width="10" paint-order="stroke">3,8 L</text>`;
const plate = (x, y) => `<g transform="translate(${x} ${y})"><ellipse rx="150" ry="60" fill="#fff" ${OL}/><ellipse rx="100" ry="38" fill="#f1ede4" stroke="#ccc" stroke-width="4"/>${wings(3, -60, -20, 100, 25)}</g>`;
const plates = p => `${plate(-165, -90)}${plate(165, -90)}<g transform="translate(-165 -260)"><circle r="45" fill="#fff" ${OL}/></g><g transform="translate(165 -260)"><circle r="45" fill="#fff" ${OL}/></g>
 <path d="M-165 -215 L-165 -160 M165 -215 L165 -160" stroke="#111" stroke-width="10" stroke-linecap="round"/>`;
const tag = (txt, col) => `<g transform="rotate(-8)"><path d="M-150 -60 L110 -60 L170 0 L110 60 L-150 60 Z" fill="${col}" ${OL}/><circle cx="100" cy="0" r="14" fill="#fff" stroke="#111" stroke-width="5"/>
 <text x="-25" y="28" text-anchor="middle" font-family="AN" font-size="84" fill="#fff" stroke="#111" stroke-width="6" paint-order="stroke">${txt}</text></g>`;
const pricecmp = p => `<g transform="translate(-230 0) scale(.62)">${crispi(p + 'a')}</g><g transform="translate(230 0) scale(.62)">${basket(p)}</g>
 <g transform="translate(-230 -380) scale(.8)">${tag('€€€', '#e5312f')}</g><g transform="translate(230 -380) scale(.8)">${tag('€', '#2fb34a')}</g>`;
const flame = p => `<g id="${p}_fl"><path d="M0 -20 Q-170 -40 -150 -200 Q-140 -280 -70 -330 Q-80 -260 -30 -240 Q-60 -360 40 -460 Q30 -350 100 -300 Q170 -250 150 -150 Q140 -40 0 -20 Z" fill="#ff7a1a" ${OL}/>
 <path d="M0 -40 Q-80 -60 -70 -150 Q-60 -200 -20 -230 Q-20 -170 20 -160 Q20 -230 60 -260 Q60 -200 90 -170 Q110 -90 0 -40 Z" fill="#ffd60a"/></g>`;
const person = (x, s) => `<g transform="translate(${x} 0) scale(${s})"><circle cx="0" cy="-330" r="58" fill="#fff" ${OL}/><path d="M0 -272 L0 -120 M0 -120 L-50 -10 M0 -120 L50 -10 M-70 -220 L70 -220" stroke="#111" stroke-width="12" stroke-linecap="round" fill="none"/></g>`;
const family = p => person(-210, 1) + person(-60, .62) + person(70, .5) + person(210, 1);
const dual = p => `<rect x="-280" y="-420" width="560" height="400" rx="48" fill="#262626" ${OL}/><rect x="-150" y="-395" width="300" height="70" rx="12" fill="#111" stroke="#444" stroke-width="5"/>
 <text x="-70" y="-345" text-anchor="middle" font-family="AN" font-size="44" fill="#ff5a3c">1</text><text x="70" y="-345" text-anchor="middle" font-family="AN" font-size="44" fill="#ff5a3c">2</text>
 ${[-135, 135].map(x => `<rect x="${x - 120}" y="-300" width="240" height="250" rx="30" fill="#333" ${OL}/><rect x="${x - 50}" y="-200" width="100" height="40" rx="16" fill="#1a1a1a" ${OL} stroke-width="6"/>`).join('')}`;
Object.assign(ART, { crispi, basket, scratch, eye, table, fridge, dish, jug, plates, pricecmp, flame, family, dual });
Object.assign(DIM, { crispi: [250, 480], basket: [190, 470], scratch: [200, 390], eye: [210, 300], table: [300, 320], fridge: [210, 560], dish: [230, 470], jug: [250, 420], plates: [320, 320],
  pricecmp: [380, 470], flame: [180, 460], family: [280, 400], dual: [290, 420] });
Object.assign(COL, { crispi: '#7ec8ff', basket: '#e88a8a', scratch: '#e88a8a', eye: '#f2c94c', table: '#f2a65a', fridge: '#7ec8ff', dish: '#a98ad8', jug: '#7ec8ff', plates: '#f2c94c',
  pricecmp: '#f2c94c', flame: '#e88a8a', family: '#a98ad8', dual: '#6cc070' });
// --- Handy laden ---
const phone = (inner = '', dx = 0, dy = 0, s = 1) => `<g transform="translate(${dx} ${dy}) scale(${s})"><rect x="-95" y="-400" width="190" height="380" rx="30" fill="#222" ${OL}/><rect x="-80" y="-380" width="160" height="340" rx="18" fill="#7ec8ff"/>
 <rect x="-28" y="-392" width="56" height="10" rx="5" fill="#111"/>${inner}</g>`;
const batIcon = (lvl, col) => `<g transform="translate(0 -215)"><rect x="-36" y="-60" width="72" height="120" rx="10" fill="#fff" stroke="#111" stroke-width="6"/><rect x="-14" y="-72" width="28" height="12" rx="4" fill="#111"/>
 <rect x="-28" y="${52 - lvl * 1.04}" width="56" height="${lvl * 1.04}" rx="5" fill="${col}"/><path d="M6 -30 L-14 4 L2 4 L-6 34 L16 -4 L0 -4 Z" fill="#ffd60a" stroke="#111" stroke-width="4"/></g>`;
const cable = p => phone(batIcon(60, '#2fb34a')) + `<path id="${p}_c" d="M0 -20 Q0 60 120 60 Q230 60 230 -40" stroke="#111" stroke-width="14" fill="none" stroke-linecap="round"/>
 <rect x="200" y="-110" width="60" height="80" rx="12" fill="#fff" ${OL}/>${[0, 1, 2].map(i => `<circle id="${p}_d${i}" cx="${[60, 150, 225][i]}" cy="${[52, 58, 10][i]}" r="10" fill="#ffd60a" stroke="#111" stroke-width="4"/>`).join('')}`;
const fast = p => phone(batIcon(80, '#2fb34a'), -100) + `<path d="M-100 -20 Q-100 50 20 50 Q120 50 120 -30" stroke="#111" stroke-width="16" fill="none" stroke-linecap="round"/>
 <rect x="50" y="-230" width="150" height="200" rx="26" fill="#fff" ${OL}/><g id="${p}_z"><path d="M140 -400 L60 -280 L115 -280 L80 -170 L190 -320 L130 -320 L170 -400 Z" fill="#ffd60a" ${OL}/></g>
 <text x="125" y="-110" text-anchor="middle" font-family="AN" font-size="56" fill="#111">W+</text>`;
const pad = p => `<ellipse cx="0" cy="-45" rx="230" ry="50" fill="#333" ${OL}/><ellipse cx="0" cy="-60" rx="200" ry="38" fill="#444"/><circle cx="160" cy="-30" r="9" fill="#3aff6a"/>
 <g id="${p}_ph" transform="rotate(0 0 -80)"><rect x="-185" y="-125" width="370" height="105" rx="26" fill="#222" ${OL}/><rect x="-168" y="-112" width="336" height="80" rx="16" fill="#7ec8ff"/><circle cx="-150" cy="-72" r="7" fill="#111"/></g>
 <g id="${p}_hw" opacity="0">${[-120, 0, 120].map(x => `<path d="M${x} -170 q-25 -40 0 -80 q25 -40 0 -80" stroke="#e5312f" stroke-width="12" fill="none" stroke-linecap="round"/>`).join('')}</g>`;
const therm = p => `<rect x="-45" y="-500" width="90" height="420" rx="45" fill="#fff" ${OL}/><circle cx="0" cy="-90" r="80" fill="#e5312f" ${OL}/>
 <path id="${p}_m" d="M0 -110 L0 -460" pathLength="100" stroke-dasharray="100" stroke-dashoffset="100" stroke="#e5312f" stroke-width="44" stroke-linecap="round"/>
 ${[0, 1, 2, 3, 4].map(i => `<path d="M45 ${-170 - i * 65} l35 0" stroke="#111" stroke-width="7" stroke-linecap="round"/>`).join('')}`;
const bat = p => `<rect x="-230" y="-300" width="420" height="230" rx="34" fill="#fff" ${OL} stroke-width="12"/><rect x="190" y="-225" width="40" height="80" rx="10" fill="#111"/>
 <path id="${p}_f" d="M-195 -185 L155 -185" pathLength="100" stroke-dasharray="100" stroke-dashoffset="0" stroke="#2fb34a" stroke-width="170"/>
 <text x="-20" y="-160" text-anchor="middle" font-family="AN" font-size="70" fill="#fff" stroke="#111" stroke-width="8" paint-order="stroke">AKKU</text>`;
const clock = p => `<circle cx="0" cy="-210" r="180" fill="#fff" ${OL} stroke-width="12"/>${Array.from({ length: 12 }, (_, i) => `<path transform="rotate(${i * 30} 0 -210)" d="M0 -375 L0 -350" stroke="#111" stroke-width="8"/>`).join('')}
 <g id="${p}_h"><path d="M0 -210 L0 -330" stroke="#e5312f" stroke-width="12" stroke-linecap="round"/></g><path d="M0 -210 L70 -210" stroke="#111" stroke-width="14" stroke-linecap="round"/><circle cx="0" cy="-210" r="16" fill="#111"/>`;
const toggle = p => `<rect x="-300" y="-330" width="600" height="300" rx="36" fill="#fff" ${OL}/><text x="-260" y="-240" font-family="AN" font-size="54" fill="#111">LADELIMIT</text>
 <text x="-260" y="-90" font-family="AN" font-size="120" fill="#2fb34a" stroke="#111" stroke-width="6" paint-order="stroke">80 %</text>
 <rect x="80" y="-170" width="180" height="96" rx="48" fill="#bbb" ${OL}/><rect id="${p}_g" x="80" y="-170" width="180" height="96" rx="48" fill="#2fb34a" opacity="0" ${OL}/>
 <g id="${p}_k"><circle cx="128" cy="-122" r="40" fill="#fff" ${OL} stroke-width="6"/></g>`;
const brands = p => phone(`<text x="0" y="-200" text-anchor="middle" font-family="AN" font-size="40" fill="#111"></text>`, -170, 0, .95) + phone('', 170, 0, .95) +
 `<g transform="translate(-170 -460)"><rect x="-110" y="-38" width="220" height="70" rx="12" fill="#111" ${OL} stroke-width="6"/><text text-anchor="middle" y="20" font-family="AN" font-size="50" fill="#fff">iPHONE</text></g>
 <g transform="translate(170 -460)"><rect x="-120" y="-38" width="240" height="70" rx="12" fill="#1428a0" ${OL} stroke-width="6"/><text text-anchor="middle" y="20" font-family="AN" font-size="50" fill="#fff">SAMSUNG</text></g>
 ${[-170, 170].map(x => `<g transform="translate(${x} -215)"><text text-anchor="middle" y="20" font-family="AN" font-size="70" fill="#2fb34a" stroke="#111" stroke-width="6" paint-order="stroke">80%</text></g>`).join('')}`;
const bat100 = p => bat(p) + `<text x="-20" y="-330" text-anchor="middle" font-family="AN" font-size="90" fill="#e5312f" stroke="#111" stroke-width="7" paint-order="stroke">100%</text>
 ${[[-230, -320], [230, -290], [215, -90]].map(([x, y], i) => `<path id="${p}_s${i}" d="M${x} ${y} q-18 30 0 44 q18 -14 0 -44 Z" fill="#7ec8ff" ${OL} stroke-width="5"/>`).join('')}`;
const redX = p => `<g id="${p}_x" transform="translate(0 -200) scale(0)"><path d="M-110 -110 L110 110 M110 -110 L-110 110" stroke="#e5312f" stroke-width="34" stroke-linecap="round"/></g>`;
const pillow = p => `<path d="M-230 -60 Q-260 -200 -200 -300 Q0 -270 200 -300 Q260 -200 230 -60 Q0 -30 -230 -60 Z" fill="#f4f4f4" ${OL}/><g transform="translate(40 -150) rotate(80) scale(.45)"><rect x="-95" y="-200" width="190" height="380" rx="30" fill="#222" ${OL}/></g>` + redX(p);
const sun = p => `<circle cx="0" cy="-200" r="110" fill="#ffd60a" ${OL}/>${Array.from({ length: 10 }, (_, i) => `<path transform="rotate(${i * 36} 0 -200)" d="M0 -340 L0 -380" stroke="#ff9f1a" stroke-width="18" stroke-linecap="round"/>`).join('')}` + redX(p);
Object.assign(ART, { cable, fast, pad, therm, bat, clock, toggle, brands, bat100, pillow, sun });
Object.assign(DIM, { cable: [270, 420], fast: [210, 420], pad: [240, 300], therm: [130, 500], bat: [240, 300], clock: [190, 400], toggle: [310, 330], brands: [290, 500], bat100: [250, 380],
  pillow: [260, 320], sun: [200, 400] });
Object.assign(COL, { cable: '#6cc070', fast: '#f2c94c', pad: '#a98ad8', therm: '#e88a8a', bat: '#6cc070', clock: '#7ec8ff', toggle: '#6cc070', brands: '#7ec8ff', bat100: '#e88a8a',
  pillow: '#a98ad8', sun: '#f2a65a' });

// --- RAM-Video ---
const ramStick = (p, badge = '') => `<g transform="translate(0 -60)"><rect x="-270" y="-170" width="540" height="150" rx="10" fill="#2f8f4e" ${OL}/>
 ${Array.from({ length: 6 }, (_, i) => `<rect x="${-240 + i * 82}" y="-150" width="64" height="84" rx="6" fill="#1c1c1c" stroke="#111" stroke-width="5"/>`).join('')}
 ${Array.from({ length: 26 }, (_, i) => `<rect x="${-258 + i * 20}" y="-44" width="11" height="24" fill="#f2c94c" stroke="#8a6d1a" stroke-width="2"/>`).join('')}
 <rect x="-14" y="-46" width="28" height="30" fill="#f6f1e6"/><path d="M-270 -170 L270 -170" stroke="#111" stroke-width="8"/>
 <text x="-252" y="-62" font-family="AN" font-size="26" fill="#d7f5df">DDR5 · 32 GB</text></g>${badge}`;
const ram = p => ramStick(p, `<g transform="translate(205 -290)"><g id="${p}_b" transform="scale(0)"><circle r="78" fill="#e5312f" ${OL}/><text text-anchor="middle" y="28" font-family="AN" font-size="80" fill="#fff">×5</text></g></g>`);
const ramx = p => ramStick(p) + redX(p);
const ptag = (txt, col) => p => `<g transform="translate(0 -170)">${tag(txt, col)}</g>`;
const chartup = p => { const pts = [[-220, -105], [-160, -112], [-100, -108], [-40, -140], [20, -175], [80, -225], [140, -270], [200, -320]].map(a => a.join(',')).join(' ');
 return `<rect x="-260" y="-370" width="520" height="350" rx="18" fill="#fff" ${OL}/><path d="M-230 -50 L235 -50" stroke="#bbb" stroke-width="4"/>
 <polyline id="${p}_p" points="${pts}" pathLength="100" stroke-dasharray="100" stroke-dashoffset="100" fill="none" stroke="#e5312f" stroke-width="14" stroke-linejoin="round" stroke-linecap="round"/>
 <text x="-225" y="-330" font-family="AN" font-size="40" fill="#111">RAM-PREIS</text><text x="-225" y="-62" font-family="AN" font-size="30" fill="#666">2025</text><text x="230" y="-62" text-anchor="end" font-family="AN" font-size="30" fill="#666">HEUTE</text>`; };
const chartfc = p => { const pts = [[-220, -300], [-150, -300], [-80, -310], [-10, -330], [60, -340], [100, -342], [150, -250], [210, -150]].map(a => a.join(',')).join(' ');
 return `<rect x="-260" y="-390" width="520" height="370" rx="18" fill="#fff" ${OL}/><path d="M-50 -360 L-50 -55 M110 -360 L110 -55" stroke="#ccc" stroke-width="4" stroke-dasharray="10 8"/>
 <polyline id="${p}_p" points="${pts}" pathLength="100" stroke-dasharray="100" stroke-dashoffset="100" fill="none" stroke="#2f7bff" stroke-width="14" stroke-linejoin="round" stroke-linecap="round"/>
 ${[['2026', -150], ['2027', 30], ['2028', 185]].map(([y, x]) => `<text x="${x}" y="-60" text-anchor="middle" font-family="AN" font-size="38" fill="#111">${y}</text>`).join('')}`; };
const server = p => [-150, 150].map((x, k) => `<g transform="translate(${x} 0)"><rect x="-120" y="-520" width="240" height="500" rx="16" fill="#2b2f36" ${OL}/>
 ${Array.from({ length: 6 }, (_, i) => `<rect x="-95" y="${-495 + i * 78}" width="190" height="58" rx="8" fill="#3c424b" stroke="#111" stroke-width="5"/><circle id="${p}_l${k * 6 + i}" cx="${60}" cy="${-466 + i * 78}" r="10" fill="#3aff6a"/><path d="M-75 ${-466 + i * 78} L20 ${-466 + i * 78}" stroke="#222" stroke-width="8" stroke-linecap="round"/>`).join('')}</g>`).join('')
 + `<g transform="translate(0 -560) rotate(-5)"><rect x="-80" y="-56" width="160" height="96" rx="16" fill="#a98ad8" ${OL}/><text text-anchor="middle" y="24" font-family="AN" font-size="74" fill="#fff" stroke="#111" stroke-width="6" paint-order="stroke">KI</text></g>`;
const factory = p => `<path d="M-250 -20 L-250 -260 L-150 -200 L-150 -260 L-50 -200 L-50 -260 L50 -200 L50 -380 L130 -380 L130 -200 L250 -200 L250 -20 Z" fill="#d9d9d9" ${OL}/>
 <g id="${p}_s"><circle cx="90" cy="-430" r="26" fill="#eee" stroke="#111" stroke-width="5"/><circle cx="120" cy="-480" r="34" fill="#eee" stroke="#111" stroke-width="5"/></g>
 ${[-200, -100, 0].map(x => `<rect x="${x}" y="-150" width="60" height="50" fill="#9ad8ff" stroke="#111" stroke-width="5"/>`).join('')}<rect x="150" y="-120" width="70" height="100" fill="#8a5a3a" stroke="#111" stroke-width="6"/>
 <text x="-110" y="-40" text-anchor="middle" font-family="AN" font-size="40" fill="#111">HERSTELLER</text>`;
const us = p => person(-130, 1) + person(130, 1) + `<g transform="translate(0 -40) scale(.32)">${ramStick(p)}</g>`;
const gpu = p => `<rect x="-280" y="-300" width="560" height="230" rx="26" fill="#2b2b2b" ${OL}/><rect x="-280" y="-70" width="380" height="30" fill="#2f8f4e" stroke="#111" stroke-width="6"/>
 ${Array.from({ length: 16 }, (_, i) => `<rect x="${-260 + i * 20}" y="-44" width="11" height="18" fill="#f2c94c"/>`).join('')}
 ${[-130, 130].map((x, k) => `<circle cx="${x}" cy="-185" r="98" fill="#444" stroke="#111" stroke-width="7"/><g id="${p}_f${k}">${Array.from({ length: 7 }, (_, i) => `<path transform="rotate(${i * 51.4} ${x} -185)" d="M${x} -185 Q${x + 20} -240 ${x + 5} -275 Q${x - 25} -240 ${x} -185 Z" fill="#9aa0a6" stroke="#111" stroke-width="3"/>`).join('')}<circle cx="${x}" cy="-185" r="24" fill="#222" stroke="#111" stroke-width="4"/></g>`).join('')}`;
const pc = p => `<rect x="-300" y="-450" width="400" height="280" rx="18" fill="#222" ${OL}/><rect x="-280" y="-430" width="360" height="240" rx="8" fill="#7ec8ff"/>
 <path d="M-100 -170 L-100 -80 M-180 -60 L-20 -60" stroke="#111" stroke-width="18" stroke-linecap="round"/>
 <rect x="140" y="-420" width="160" height="400" rx="16" fill="#2b2b2b" ${OL}/><circle cx="220" cy="-370" r="12" fill="#3aff6a"/><path d="M170 -310 L270 -310 M170 -280 L270 -280" stroke="#555" stroke-width="6"/>`;
const pcok = p => pc(p) + `<g transform="translate(-100 -320)"><g id="${p}_k" transform="scale(0)"><circle r="80" fill="#2fb34a" ${OL}/><path d="M-36 0 L-8 28 L40 -28" stroke="#fff" stroke-width="20" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g></g>`;
const cart = p => `<path d="M-260 -360 L-190 -360 L-130 -110 L170 -110 L220 -300 L-170 -300" stroke="#111" stroke-width="16" fill="#fff" stroke-linejoin="round" stroke-linecap="round"/>
 <path d="M-120 -230 L190 -230" stroke="#111" stroke-width="8"/><circle cx="-100" cy="-60" r="34" fill="#444" ${OL}/><circle cx="140" cy="-60" r="34" fill="#444" ${OL}/>
 <g transform="translate(40 -270) scale(.3) rotate(-10)">${ramStick(p)}</g>`;
Object.assign(ART, { ram, ramx, tag100: ptag('100€', '#2fb34a'), tag500: ptag('500€', '#e5312f'), chartup, chartfc, server, factory, us, gpu, pc, pcok, cart });
Object.assign(DIM, { ram: [280, 360], ramx: [280, 330], tag100: [170, 240], tag500: [170, 240], chartup: [270, 380], chartfc: [270, 400], server: [280, 620], factory: [260, 520], us: [200, 400], gpu: [290, 300], pc: [310, 460], pcok: [310, 460], cart: [270, 400] });
Object.assign(COL, { ram: '#6cc070', ramx: '#e88a8a', tag100: '#6cc070', tag500: '#e88a8a', chartup: '#e88a8a', chartfc: '#7ec8ff', server: '#a98ad8', factory: '#f2c94c', us: '#7ec8ff', gpu: '#f2a65a', pc: '#7ec8ff', pcok: '#6cc070', cart: '#f2c94c' });

// --- Geschenke-Video ---
const gift = p => `<g id="${p}_lid"><rect x="-200" y="-400" width="400" height="80" rx="12" fill="#e5312f" ${OL}/><rect x="-30" y="-400" width="60" height="80" fill="#ffd60a" stroke="#111" stroke-width="6"/>
 <path d="M0 -400 Q-120 -520 -110 -440 Q-100 -400 0 -400 Q100 -400 110 -440 Q120 -520 0 -400 Z" fill="#ffd60a" ${OL}/></g>
 <rect x="-175" y="-320" width="350" height="300" rx="10" fill="#e5312f" ${OL}/><rect x="-30" y="-320" width="60" height="300" fill="#ffd60a" stroke="#111" stroke-width="6"/>
 <g transform="translate(0 -440)"><g id="${p}_tag" transform="scale(0)"><circle r="95" fill="#2fb34a" ${OL}/><text text-anchor="middle" y="-8" font-family="AN" font-size="44" fill="#fff">UNTER</text><text text-anchor="middle" y="42" font-family="AN" font-size="56" fill="#fff">50€</text></g></g>`;
const powerbank = p => `<rect x="-140" y="-460" width="280" height="440" rx="40" fill="#2b2f36" ${OL}/><rect x="-90" y="-400" width="180" height="300" rx="20" fill="#14171c" stroke="#111" stroke-width="6"/>
 ${[0, 1, 2, 3].map(i => `<rect id="${p}_b${i}" x="-70" y="${-150 - i * 66}" width="140" height="50" rx="10" fill="#3aff6a" opacity=".15"/>`).join('')}
 <rect x="-40" y="-60" width="80" height="16" rx="8" fill="#111"/><text x="0" y="-430" text-anchor="middle" font-family="AN" font-size="30" fill="#ccc">10.000 mAh</text>`;
const tracker = p => `${[0, 1, 2].map(i => `<circle id="${p}_r${i}" cx="0" cy="-230" r="${170 + i * 55}" fill="none" stroke="#2f7bff" stroke-width="10" opacity="0"/>`).join('')}
 <circle cx="0" cy="-230" r="140" fill="#f4f4f4" ${OL} stroke-width="10"/><circle cx="0" cy="-230" r="105" fill="#fff" stroke="#ccc" stroke-width="5"/>
 <path d="M-40 -380 Q0 -460 40 -380" stroke="#111" stroke-width="12" fill="none"/><circle cx="0" cy="-230" r="16" fill="#bbb"/>`;
const speaker2 = p => `${[0, 1].map(k => `<g id="${p}_w${k}">${[0, 1].map(i => `<path d="M${(k ? 1 : -1) * (250 + i * 45)} -320 Q${(k ? 1 : -1) * (290 + i * 55)} -230 ${(k ? 1 : -1) * (250 + i * 45)} -140" stroke="#111" stroke-width="11" fill="none" stroke-linecap="round"/>`).join('')}</g>`).join('')}
 <g transform="translate(0 -240)"><g id="${p}_body"><g transform="translate(0 240)"><rect x="-210" y="-370" width="420" height="260" rx="90" fill="#e5312f" ${OL}/><rect x="-170" y="-340" width="340" height="200" rx="70" fill="#c42322" stroke="#111" stroke-width="5"/>
 ${Array.from({ length: 40 }, (_, i) => `<circle cx="${-130 + (i % 10) * 29}" cy="${-310 + Math.floor(i / 10) * 45}" r="6" fill="#8e1616"/>`).join('')}
 <rect x="-60" y="-112" width="120" height="30" rx="10" fill="#111"/><text x="0" y="-210" text-anchor="middle" font-family="AN" font-size="40" fill="#fff">GO</text></g></g></g>`;
const led = p => `<rect x="-280" y="-420" width="560" height="380" rx="20" fill="#f6efe3" ${OL}/><path d="M-280 -150 L280 -150" stroke="#d8cdb8" stroke-width="5"/>
 <rect x="-240" y="-140" width="300" height="70" rx="8" fill="#9a6a44" stroke="#111" stroke-width="6"/>
 ${[['#ff3ea5', 0], ['#2f7bff', 1], ['#3aff6a', 2]].map(([c, i]) => `<g id="${p}_s${i}" opacity="${i ? 0 : 1}"><path d="M-250 -380 L250 -380" stroke="${c}" stroke-width="44" stroke-linecap="round" opacity=".35"/><path d="M-250 -380 L250 -380" stroke="${c}" stroke-width="16" stroke-linecap="round"/></g>`).join('')}
 ${Array.from({ length: 13 }, (_, i) => `<circle cx="${-240 + i * 40}" cy="-380" r="5" fill="#fff"/>`).join('')}
 <g transform="translate(170 -240)"><rect x="-55" y="-90" width="110" height="180" rx="18" fill="#222" ${OL} stroke-width="6"/><circle cx="0" cy="-10" r="34" fill="url(#${p}_rb)"/></g>
 <defs><linearGradient id="${p}_rb"><stop offset="0" stop-color="#ff3ea5"/><stop offset=".5" stop-color="#2f7bff"/><stop offset="1" stop-color="#3aff6a"/></linearGradient></defs>`;
const phones = p => `<g id="${p}_n">${[0, 1, 2, 3, 4, 5].map(i => { const a = (i * 60) * Math.PI / 180, x = Math.cos(a) * 260, y = -230 + Math.sin(a) * 170; return `<path transform="translate(${x} ${y}) rotate(${i * 60})" d="M-26 0 l12 -16 l12 16 l12 -16 l12 16" stroke="#9aa0a6" stroke-width="8" fill="none" stroke-linecap="round"/>`; }).join('')}</g>
 <path d="M-170 -230 Q-170 -430 0 -430 Q170 -430 170 -230" stroke="#111" stroke-width="30" fill="none" stroke-linecap="round"/><path d="M-170 -230 Q-170 -430 0 -430 Q170 -430 170 -230" stroke="#3c4048" stroke-width="18" fill="none" stroke-linecap="round"/>
 ${[-1, 1].map(k => `<rect x="${k * 170 - 55}" y="-320" width="110" height="180" rx="50" fill="#2b2f36" ${OL}/><rect x="${k * 170 - 30}" y="-290" width="60" height="120" rx="28" fill="#4a4f58"/>`).join('')}
 <g transform="translate(0 -110)"><g id="${p}_m" transform="scale(0)"><rect x="-80" y="-34" width="160" height="68" rx="16" fill="#2fb34a" ${OL} stroke-width="6"/><text text-anchor="middle" y="18" font-family="AN" font-size="48" fill="#fff">ANC</text></g></g>`;
const cheap = p => `<g transform="translate(-20 0)"><rect x="-130" y="-380" width="220" height="330" rx="28" fill="#cfcfcf" ${OL}/><text x="-20" y="-200" text-anchor="middle" font-family="AN" font-size="42" fill="#777">NO NAME</text>
 <text x="-20" y="-150" text-anchor="middle" font-family="AN" font-size="34" fill="#e5312f">99.999 mAh?!</text></g>
 <g transform="translate(140 -330) scale(.38)">${flame(p)}</g>`;
Object.assign(ART, { gift, powerbank, tracker, speaker2, led, phones, cheap });
Object.assign(DIM, { gift: [210, 520], powerbank: [150, 470], tracker: [290, 520], speaker2: [300, 380], led: [290, 430], phones: [300, 450], cheap: [230, 400] });
Object.assign(COL, { gift: '#f2c94c', powerbank: '#6cc070', tracker: '#7ec8ff', speaker2: '#e88a8a', led: '#a98ad8', phones: '#6cc070', cheap: '#e88a8a' });

// --- Geschenke-Video: Zusatzbilder ---
const pbcharge = p => `<g transform="translate(-170 0) scale(.62)">${powerbank(p + 'x')}</g><path d="M-170 -20 Q-170 50 0 50 Q170 50 170 -20" stroke="#111" stroke-width="14" fill="none" stroke-linecap="round"/>
 ${phone(`<g transform="translate(0 -215)"><rect x="-40" y="-66" width="80" height="132" rx="12" fill="#fff" stroke="#111" stroke-width="6"/><rect x="-16" y="-78" width="32" height="12" rx="4" fill="#111"/>
 <g transform="translate(0 58)"><g id="${p}_lv" transform="scale(1 .15)"><rect x="-30" y="-112" width="60" height="112" rx="6" fill="#2fb34a"/></g></g>
 <path d="M6 -30 L-14 4 L2 4 L-6 34 L16 -4 L0 -4 Z" fill="#ffd60a" stroke="#111" stroke-width="4"/></g>`, 170, 0, .9)}`;
const backpack = p => `<path d="M-90 -470 Q0 -560 90 -470" stroke="#111" stroke-width="22" fill="none"/><path d="M-170 -40 L-170 -360 Q-170 -470 0 -470 Q170 -470 170 -360 L170 -40 Q170 -20 150 -20 L-150 -20 Q-170 -20 -170 -40 Z" fill="#2f7bff" ${OL}/>
 <rect x="-120" y="-230" width="240" height="160" rx="30" fill="#1e5fd0" ${OL}/><path id="${p}_z" d="M-100 -200 L100 -200" stroke="#ffd60a" stroke-width="10" stroke-dasharray="14 8"/>
 <path d="M-120 -330 Q0 -300 120 -330" stroke="#111" stroke-width="6" fill="none"/><g transform="translate(130 -200) scale(.28)"><circle cx="0" cy="-230" r="140" fill="#f4f4f4" ${OL} stroke-width="20"/></g>`;
const keys = p => `<g id="${p}_k"><circle cx="0" cy="-400" r="60" fill="none" stroke="#9aa0a6" stroke-width="16"/>
 ${[[-40, 200, '#f2c94c'], [10, 170, '#c0c4c8'], [55, 150, '#f2a65a']].map(([r, l, c]) => `<g transform="translate(0 -345) rotate(${r})"><rect x="-26" y="0" width="52" height="60" rx="16" fill="${c}" ${OL} stroke-width="6"/><path d="M0 60 L0 ${60 + l} M0 ${30 + l} l24 0 M0 ${50 + l} l18 0" stroke="#111" stroke-width="14" stroke-linecap="round"/><path d="M0 60 L0 ${60 + l}" stroke="${c}" stroke-width="7" stroke-linecap="round"/></g>`).join('')}
 <g transform="translate(-150 -260)"><circle r="85" fill="#f4f4f4" ${OL}/><circle r="60" fill="#fff" stroke="#ccc" stroke-width="4"/></g></g>`;
const mapphone = p => phone(`<g><rect x="-80" y="-380" width="160" height="340" rx="18" fill="#dff2d8"/>
 <path d="M-80 -300 L80 -260 M-80 -150 L80 -200 M-30 -380 L10 -40 M40 -380 L60 -40" stroke="#fff" stroke-width="14"/>
 <g transform="translate(10 -230)"><g id="${p}_pin"><path d="M0 0 Q-40 -50 -40 -80 A40 40 0 1 1 40 -80 Q40 -50 0 0 Z" fill="#e5312f" stroke="#111" stroke-width="6"/><circle cx="0" cy="-80" r="14" fill="#fff"/></g></g></g>`, 0, 0, 1.15);
const android = p => phone(`<text x="0" y="-250" text-anchor="middle" font-family="AN" font-size="34" fill="#111">ANDROID</text><g transform="translate(0 -170)"><circle r="44" fill="#f4f4f4" stroke="#111" stroke-width="6"/><circle r="30" fill="#fff" stroke="#ccc" stroke-width="3"/></g>`, 0, 0, 1.15);
const drops = p => `<g transform="scale(.8)">${speaker2(p + 'x')}</g>${[[-160, 0], [-40, .3], [90, .15], [190, .45]].map(([x, d], i) => `<g id="${p}_d${i}"><path transform="translate(${x} -480)" d="M0 -40 Q30 0 30 20 A30 30 0 1 1 -30 20 Q-30 0 0 -40 Z" fill="#7ec8ff" stroke="#111" stroke-width="6"/></g>`).join('')}`;
const bag = p => `<path d="M-120 -420 Q-120 -520 0 -520 Q120 -520 120 -420" stroke="#111" stroke-width="18" fill="none"/>
 <g transform="translate(0 -400) scale(.55)"><g transform="translate(0 240)">${speaker2(p + "x")}</g></g>
 <path d="M-200 -380 L200 -380 L170 -20 L-170 -20 Z" fill="#e9d3b0" ${OL}/><path d="M-200 -380 L200 -380" stroke="#111" stroke-width="10"/>`;
const appphone = p => phone(`<g transform="translate(0 -230)"><g id="${p}_w">${['#ff3ea5', '#ff8a00', '#ffd60a', '#3aff6a', '#2f7bff', '#a98ad8'].map((c, i) => `<path d="M0 0 L${Math.cos(i * Math.PI / 3) * 70} ${Math.sin(i * Math.PI / 3) * 70} A70 70 0 0 1 ${Math.cos((i + 1) * Math.PI / 3) * 70} ${Math.sin((i + 1) * Math.PI / 3) * 70} Z" fill="${c}"/>`).join('')}</g><circle r="70" fill="none" stroke="#111" stroke-width="6"/><circle r="16" fill="#fff" stroke="#111" stroke-width="5"/></g>
 <rect x="-60" y="-110" width="120" height="40" rx="20" fill="#fff" stroke="#111" stroke-width="5"/><text x="0" y="-80" text-anchor="middle" font-family="AN" font-size="26" fill="#111">LED</text>`, 0, 0, 1.15);
const cmp = p => `<g transform="translate(-140 -200) scale(.8)">${tag('300€', '#9aa0a6')}</g><g transform="translate(150 -230) scale(.85)">${tag('30€', '#2fb34a')}</g>
 <g transform="translate(-140 -200)"><g id="${p}_x" transform="scale(0)"><path d="M-110 -60 L110 60 M110 -60 L-110 60" stroke="#e5312f" stroke-width="20" stroke-linecap="round"/></g></g>`;
const fire = p => `<g transform="scale(.9)">${flame(p)}</g>`;
Object.assign(ART, { pbcharge, backpack, keys, mapphone, android, drops, bag, appphone, cmp, fire });
Object.assign(DIM, { pbcharge: [300, 420], backpack: [190, 560], keys: [240, 560], mapphone: [120, 470], android: [120, 470], drops: [260, 540], bag: [210, 540], appphone: [120, 470], cmp: [300, 300], fire: [160, 430] });
Object.assign(COL, { pbcharge: '#6cc070', backpack: '#7ec8ff', keys: '#f2c94c', mapphone: '#6cc070', android: '#6cc070', drops: '#7ec8ff', bag: '#f2a65a', appphone: '#a98ad8', cmp: '#6cc070', fire: '#e88a8a' });
{ const KI = require("./ki_art.js"); Object.assign(ART, KI.ART); Object.assign(DIM, KI.DIM); Object.assign(COL, KI.COL); }
{ const GA = require("./gta_art.js"); Object.assign(ART, GA.ART); Object.assign(DIM, GA.DIM); Object.assign(COL, GA.COL); }
{ const SA = require("./sec_art.js"); Object.assign(ART, SA.ART); Object.assign(DIM, SA.DIM); Object.assign(COL, SA.COL); }
{ const CA = require("./cloud_art.js"); Object.assign(ART, CA.ART); Object.assign(DIM, CA.DIM); Object.assign(COL, CA.COL); }
{ const HZ = require("./hz_art.js"); Object.assign(ART, HZ.ART); Object.assign(DIM, HZ.DIM); Object.assign(COL, HZ.COL); }
{ const CR = require("./care_art.js"); Object.assign(ART, CR.ART); Object.assign(DIM, CR.DIM); Object.assign(COL, CR.COL); }
module.exports = { ART, DIM, COL };
