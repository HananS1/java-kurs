// Monitor-Hz bewertet: Monitore mit Bewegungsspur, Preise, Konsole, Fazit. Unten mittig verankert.
const OL = 'stroke="#111" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"';
const T = (x, y, s, txt, c = '#111') => `<text x="${x}" y="${y}" text-anchor="middle" font-family="AN" font-size="${s}" fill="${c}">${txt}</text>`;
const TS = (x, y, s, txt, c = '#fff') => `<text x="${x}" y="${y}" text-anchor="middle" font-family="AN" font-size="${s}" fill="${c}" stroke="#111" stroke-width="7" paint-order="stroke">${txt}</text>`;
// Monitor mit Ball und Spur: k = Anzahl Zwischenbilder (mehr = flüssiger)
const screen = (w, h, k, id) => {
  const x0 = -w / 2 + 70, x1 = w / 2 - 70, y = -h / 2 - 70;
  const balls = Array.from({ length: k }, (_, i) => { const x = x0 + (x1 - x0) * (k === 1 ? 1 : i / (k - 1)); const o = i === k - 1 ? 1 : .15 + .55 * i / k; return `<circle cx="${x}" cy="${y}" r="34" fill="#ffd60a" stroke="#111" stroke-width="6" opacity="${o.toFixed(2)}"/>`; }).join('');
  return `<rect x="${-w / 2}" y="${-h - 70}" width="${w}" height="${h}" rx="16" fill="#111" ${OL}/><rect x="${-w / 2 + 16}" y="${-h - 54}" width="${w - 32}" height="${h - 32}" rx="6" fill="#7ec8ff"/>
 <g id="${id}">${balls}</g><path d="M-50 -70 L-80 -10 L80 -10 L50 -70" fill="#333" ${OL}/>`;
};
const ptag = (txt, col) => `<g transform="rotate(-8)"><path d="M-150 -60 L110 -60 L170 0 L110 60 L-150 60 Z" fill="${col}" ${OL}/><circle cx="100" cy="0" r="14" fill="#fff" stroke="#111" stroke-width="5"/>${TS(-25, 28, 78, txt)}</g>`;
const hzBadge = (n, col) => `<g transform="translate(-200 -440) rotate(-6)"><rect x="-110" y="-50" width="220" height="100" rx="20" fill="${col}" ${OL}/>${TS(0, 30, 74, n + ' Hz')}</g>`;
const mon = (n, k, col, price, pcol) => p => screen(560, 340, k, p + '_s') + hzBadge(n, col) +
  (price ? `<g transform="translate(200 -440) scale(.8)"><g id="${p}_p">${ptag(price, pcol)}</g></g>` : '');
const hz60 = p => screen(560, 340, 3, p + '_s') + hzBadge(60, '#e5312f') + `<g transform="translate(190 -445)"><g id="${p}_p">${TS(0, 20, 64, 'RUCKEL!', '#e5312f')}</g></g>`;
const hz144 = mon(144, 8, '#2fb34a', 'ab 80 €', '#2fb34a');
const hz240 = mon(240, 12, '#2f7bff', 'ab 105 €', '#2f7bff');
const hz360 = mon(360, 16, '#ff8a00', '~600 €', '#e5312f');
// 500 Hz: Monitor + kleiner PC mit Schweißtropfen
const hz500 = p => `<g transform="translate(-90 0)">${screen(440, 300, 20, p + '_s')}</g>` + hzBadge(500, '#9168c0') +
 `<g transform="translate(250 -150)"><g id="${p}_p"><rect x="-70" y="-140" width="140" height="200" rx="14" fill="#444" ${OL}/><circle cx="0" cy="-60" r="34" fill="#666" ${OL}/>
 <path d="M80 -150 q16 26 0 36 q-16 -10 0 -36 Z" fill="#7ec8ff" stroke="#111" stroke-width="5"/>${TS(0, 120, 46, '500 FPS?', '#e5312f')}</g></g>`;
// Hook: fünf kleine Monitore + Geldschein
const minimon = (n, col, x) => `<g transform="translate(${x} 0)"><rect x="-90" y="-190" width="180" height="120" rx="10" fill="#111" ${OL}/><rect x="-78" y="-178" width="156" height="96" rx="4" fill="${col}"/>
 <path d="M-20 -70 L-34 -30 L34 -30 L20 -70" fill="#333" ${OL}/>${TS(0, -112, 44, n)}</g>`;
const hzall = p => [['60', '#e88a8a', -400], ['144', '#6cc070', -200], ['240', '#7ec8ff', 0], ['360', '#f2a65a', 200], ['500', '#a98ad8', 400]].map(([n, c, x]) => minimon(n, c, x)).join('') +
 `<g transform="translate(0 -360)"><g id="${p}_m"><rect x="-120" y="-60" width="240" height="120" rx="12" fill="#8fd18f" ${OL}/><circle r="34" fill="#cfeacf" stroke="#111" stroke-width="6"/>${TS(0, 16, 50, '€', '#2fb34a')}</g></g>`;
// Konsole: Turm + Box, Schild MAX 120 Hz
const hzcon = p => `<g transform="translate(-170 0)"><path d="M-60 -330 Q-34 -350 -16 -340 L-16 -10 L-70 -10 Q-80 -180 -60 -330 Z" fill="#fff" ${OL}/><rect x="-16" y="-340" width="32" height="330" fill="#222" ${OL}/>
 <path d="M60 -330 Q34 -350 16 -340 L16 -10 L70 -10 Q80 -180 60 -330 Z" fill="#fff" ${OL}/></g>
 <g transform="translate(130 0)"><rect x="-90" y="-300" width="180" height="290" rx="16" fill="#1d1d1d" ${OL}/><circle cx="0" cy="-260" r="26" fill="#111" stroke="#2fb34a" stroke-width="6"/></g>
 <g transform="translate(0 -440)"><g id="${p}_s"><rect x="-220" y="-64" width="440" height="128" rx="24" fill="#e5312f" ${OL}/>${TS(0, 30, 80, 'MAX 120 Hz')}</g></g>`;
// Fazit: Konsole -> 120 Hz, PC -> 144/240 Hz
const hzfazit = p => `<g transform="translate(-180 -60)"><rect x="-130" y="-170" width="260" height="170" rx="18" fill="#fff" ${OL}/>${T(0, -110, 44, 'KONSOLE', '#111')}${TS(0, -30, 70, '120 Hz', '#2fb34a')}</g>
 <g transform="translate(180 -60)"><g id="${p}_b"><rect x="-150" y="-170" width="300" height="170" rx="18" fill="#fff" ${OL}/>${T(0, -110, 44, 'PC', '#111')}${TS(0, -30, 64, '144 / 240', '#2f7bff')}</g></g>
 <g transform="translate(0 -360)">${TS(0, 0, 90, '✓', '#2fb34a')}</g>`;
const ART = { hzall, hz60, hz144, hz240, hzcon, hz360, hz500, hzfazit };
const DIM = { hzall: [480, 400], hz60: [320, 520], hz144: [340, 520], hz240: [340, 520], hzcon: [270, 520], hz360: [340, 520], hz500: [330, 520], hzfazit: [340, 420] };
const COL = { hzall: '#f2c94c', hz60: '#e88a8a', hz144: '#6cc070', hz240: '#7ec8ff', hzcon: '#e88a8a', hz360: '#f2a65a', hz500: '#a98ad8', hzfazit: '#6cc070' };
module.exports = { ART, DIM, COL };
