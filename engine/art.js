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
module.exports = { ART, DIM, COL };
