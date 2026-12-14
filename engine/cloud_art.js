// GTA 6 ohne Konsole (Cloud): Samsung-TV, Xbox-App, Preis, Xbox One, WLAN. Unten mittig verankert.
const OL = 'stroke="#111" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"';
const T = (x, y, s, txt, c = '#111') => `<text x="${x}" y="${y}" text-anchor="middle" font-family="AN" font-size="${s}" fill="${c}">${txt}</text>`;
const TS = (x, y, s, txt, c = '#fff') => `<text x="${x}" y="${y}" text-anchor="middle" font-family="AN" font-size="${s}" fill="${c}" stroke="#111" stroke-width="7" paint-order="stroke">${txt}</text>`;
// kleine GTA-VI-Hülle (selbst gezeichnet)
const case6 = `<defs><linearGradient id="c6g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff7a9c"/><stop offset="1" stop-color="#6a3fd4"/></linearGradient></defs>
 <rect x="-150" y="-430" width="300" height="410" rx="12" fill="url(#c6g)" ${OL}/><rect x="-150" y="-430" width="300" height="52" rx="12" fill="#1452d6" ${OL}/>${T(0, -392, 34, 'GRAND THEFT AUTO', '#fff')}
 <path d="M-120 -40 q18 -130 46 -140 q-12 -32 12 -44 M-82 -40 q-6 -96 34 -118" stroke="#3a1d66" stroke-width="11" fill="none" stroke-linecap="round"/>
 <text x="20" y="-170" text-anchor="middle" font-family="AN" font-size="170" fill="#fff" stroke="#111" stroke-width="10" paint-order="stroke">VI</text>`;
const mini = (svg, x, y, s) => `<g transform="translate(${x} ${y}) scale(${s})">${svg}</g>`;
// Konsole (weißer Turm mit schwarzer Mitte, generisch)
const console_ = `<path d="M-70 -360 Q-40 -380 -20 -370 L-20 -10 L-80 -10 Q-90 -200 -70 -360 Z" fill="#fff" ${OL}/><rect x="-20" y="-370" width="40" height="360" fill="#222" ${OL}/>
 <path d="M70 -360 Q40 -380 20 -370 L20 -10 L80 -10 Q90 -200 70 -360 Z" fill="#fff" ${OL}/>`;
// Xbox-Logo (grüne Kugel mit X-Bögen)
const xlogo = (r = 60) => `<circle r="${r}" fill="#107c10" ${OL}/><path d="M${-r * .55} ${-r * .6} Q0 ${-r * .05} ${r * .55} ${r * .75} M${r * .55} ${-r * .6} Q0 ${-r * .05} ${-r * .55} ${r * .75}" stroke="#fff" stroke-width="${r * .22}" fill="none" stroke-linecap="round"/>`;
const cloud = (c = '#fff') => `<path d="M-110 30 Q-160 30 -150 -20 Q-140 -70 -85 -55 Q-70 -120 0 -115 Q70 -115 85 -50 Q150 -60 150 0 Q150 30 110 30 Z" fill="${c}" ${OL}/>`;
// Fernseher mit Bild
const tv = (w = 520, h = 300, inner = '') => `<rect x="${-w / 2}" y="${-h - 70}" width="${w}" height="${h}" rx="14" fill="#111" ${OL}/>
 <rect x="${-w / 2 + 16}" y="${-h - 54}" width="${w - 32}" height="${h - 32}" rx="6" fill="#ff8fa8"/><rect x="${-w / 2 + 16}" y="${-h * .55 - 54}" width="${w - 32}" height="${h * .55 - 32 + h * .45 - h * .45}" fill="#7a4fd8" opacity=".55"/>
 <path d="M-40 -70 L-70 -10 L70 -10 L40 -70" fill="#333" ${OL}/>${inner}`;
// 1) Hook: GTA VI + Konsole mit ?
const cvs = p => mini(case6, -170, 0, .9) + `<g transform="translate(200 0)">${console_}</g>
 <g transform="translate(200 -230)"><g id="${p}_q"><circle r="80" fill="#e5312f" ${OL}/>${TS(0, 38, 120, '?')}</g></g>`;
// 2) Konsole durchgestrichen
const cnocon = p => `<g transform="translate(0 -10)">${console_}</g><g transform="translate(0 -200)"><g id="${p}_x"><circle r="190" fill="none" stroke="#e5312f" stroke-width="26"/><path d="M-134 -134 L134 134" stroke="#e5312f" stroke-width="26" stroke-linecap="round"/></g></g>`;
// 3) Samsung-TV mit Xbox-App, Wolke
const ctv = p => tv(560, 330, `<g transform="translate(0 -235)">${xlogo(62)}</g>${T(0, -122, 40, 'SAMSUNG', '#fff')}`) +
 `<g transform="translate(170 -470) scale(.8)"><g id="${p}_cl">${cloud()}${T(0, 10, 50, 'CLOUD', '#2f7bff')}</g></g>
 <g transform="translate(-210 -470) rotate(-8)"><rect x="-95" y="-44" width="190" height="88" rx="16" fill="#2f7bff" ${OL}/>${TS(0, 22, 58, 'AB 2021')}</g>`;
// 4) Zahlen: Spiel + Preis + Cloud-Stunden
const ptag = (txt, col) => `<g transform="rotate(-8)"><path d="M-150 -60 L110 -60 L170 0 L110 60 L-150 60 Z" fill="${col}" ${OL}/><circle cx="100" cy="0" r="14" fill="#fff" stroke="#111" stroke-width="5"/>${TS(-25, 28, 80, txt)}</g>`;
const cpay = p => mini(case6, -190, -60, .7) + `<g transform="translate(170 -330) scale(.9)"><g id="${p}_a">${ptag('80 €', '#e5312f')}</g></g>
 <g transform="translate(170 -130)"><g id="${p}_b"><g transform="scale(.8)">${cloud()}</g>${TS(0, -10, 40, '10 h', '#2f7bff')}${TS(0, 100, 64, '3,49 €', '#2fb34a')}</g></g>`;
// 5) Alte Xbox One (lange schwarze Box) + Wolke + Stoppuhr
const cxone = p => `<g transform="translate(-60 0)"><rect x="-260" y="-150" width="520" height="130" rx="14" fill="#2a2a2a" ${OL}/><rect x="-260" y="-150" width="200" height="130" rx="14" fill="#3a3a3a" ${OL}/>
 <g transform="translate(180 -85)">${xlogo(26)}</g>${T(-160, -70, 30, 'XBOX ONE', '#ccc')}</g>
 <g transform="translate(-140 -380) scale(.9)">${cloud()}</g><path d="M-140 -300 L-140 -180" stroke="#2f7bff" stroke-width="12" stroke-dasharray="20 14"/>
 <g transform="translate(200 -360)"><g id="${p}_sw"><circle r="100" fill="#fff" ${OL}/><rect x="-16" y="-136" width="32" height="34" fill="#111"/>${T(0, 22, 60, '0,01 s', '#2fb34a')}</g></g>`;
// 6) Schwaches WLAN + Pixel-Bild, Kabel
const wifi = (n) => [0, 1, 2].map(i => `<path d="M${-40 - i * 45} ${-i * 40} Q0 ${-50 - i * 55} ${40 + i * 45} ${-i * 40}" stroke="${i < n ? '#e5312f' : '#bbb'}" stroke-width="20" fill="none" stroke-linecap="round"/>`).join('') + `<circle cx="0" cy="25" r="16" fill="${n ? '#e5312f' : '#bbb'}"/>`;
const cwifi = p => tv(460, 280, `<g id="${p}_px">${[0, 1, 2, 3, 4, 5, 6, 7].map(i => [0, 1, 2, 3].map(j => `<rect x="${-200 + i * 50}" y="${-334 + j * 56}" width="50" height="56" fill="${['#ff8fa8', '#b36ad8', '#7a4fd8', '#ff6f8a'][(i * 3 + j * 5) % 4]}"/>`).join('')).join('')}</g>`) +
 `<g transform="translate(-230 -470) scale(.8)">${wifi(1)}</g>
 <g transform="translate(210 -470)"><g id="${p}_cb"><rect x="-70" y="-40" width="140" height="80" rx="12" fill="#2fb34a" ${OL}/><rect x="-40" y="-70" width="80" height="34" fill="#ddd" ${OL}/>${TS(0, 22, 44, 'KABEL')}</g></g>`;
// 7) Fazit: TV + "10 h testen"
const cfazit = p => `<g transform="translate(-130 0) scale(.75)">${tv(520, 300, `<g transform="translate(0 -220)">${xlogo(56)}</g>`)}</g>
 <g transform="translate(200 -260)"><g id="${p}_t"><rect x="-130" y="-120" width="260" height="240" rx="26" fill="#fff" ${OL}/>${T(0, -50, 46, 'ERST', '#111')}${TS(0, 30, 80, '10 h', '#2f7bff')}${T(0, 92, 44, 'TESTEN', '#111')}</g></g>`;
const ART = { cvs, cnocon, ctv, cpay, cxone, cwifi, cfazit };
const DIM = { cvs: [320, 430], cnocon: [200, 400], ctv: [320, 520], cpay: [330, 430], cxone: [330, 480], cwifi: [330, 520], cfazit: [340, 380] };
const COL = { cvs: '#a98ad8', cnocon: '#e88a8a', ctv: '#7ec8ff', cpay: '#6cc070', cxone: '#6cc070', cwifi: '#e88a8a', cfazit: '#6cc070' };
module.exports = { ART, DIM, COL };
