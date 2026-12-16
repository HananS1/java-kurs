// Pflege & Beauty: Winterhaut-Fehler. Unten mittig verankert.
const OL = 'stroke="#111" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"';
const T = (x, y, s, txt, c = '#111') => `<text x="${x}" y="${y}" text-anchor="middle" font-family="AN" font-size="${s}" fill="${c}">${txt}</text>`;
const TS = (x, y, s, txt, c = '#fff') => `<text x="${x}" y="${y}" text-anchor="middle" font-family="AN" font-size="${s}" fill="${c}" stroke="#111" stroke-width="7" paint-order="stroke">${txt}</text>`;
const flake = (x, y, s = 1) => `<g transform="translate(${x} ${y}) scale(${s})" stroke="#2f7bff" stroke-width="9" stroke-linecap="round">${[0, 60, 120].map(a => `<path transform="rotate(${a})" d="M0 -44 L0 44 M-14 -30 L0 -44 L14 -30 M-14 30 L0 44 L14 30"/>`).join('')}</g>`;
// Hook: trockene, rissige Hand + Schneeflocken
const hand = `<path d="M-120 0 L-120 -170 Q-150 -260 -120 -300 Q-95 -310 -85 -270 L-80 -230 L-80 -380 Q-78 -420 -45 -420 Q-15 -420 -15 -380 L-15 -250 L-10 -420 Q-8 -460 25 -460 Q58 -460 58 -420 L55 -250 L65 -400 Q68 -435 98 -432 Q128 -428 125 -390 L118 -240 L130 -340 Q135 -370 160 -366 Q186 -360 182 -330 L170 -150 Q160 -40 110 0 Z" fill="#f5d0b0" ${OL}/>`;
const cracks = `<path d="M-60 -160 l20 -25 l-10 -20 l18 -22 M40 -120 l-15 -22 l14 -18 M90 -200 l14 -20 l-8 -18" stroke="#c0392b" stroke-width="6" fill="none"/>`;
const wdry = p => `<g transform="translate(-40 0)">${hand}<g id="${p}_c">${cracks}</g></g>${flake(-280, -380, 1.1)}${flake(260, -440, .9)}${flake(250, -170, .7)}`;
// Dusche: Brause, Wasser, Thermometer
const shower = `<path d="M-200 -520 L-200 -420 Q-200 -380 -160 -380 L-40 -380" stroke="#888" stroke-width="18" fill="none" stroke-linecap="round"/><path d="M-80 -410 L60 -410 L40 -360 L-60 -360 Z" fill="#cfd5dc" ${OL}/>
 ${[-50, -25, 0, 25, 50].map((x, i) => `<path d="M${x - 5} -340 L${x * 1.6 - 5} ${-170 + (i % 2) * 30}" stroke="#7ec8ff" stroke-width="10" stroke-linecap="round" stroke-dasharray="22 18"/>`).join('')}`;
const thermo = (id, col, txt) => `<g transform="translate(220 -300)"><rect x="-26" y="-170" width="52" height="250" rx="26" fill="#fff" ${OL}/><g id="${id}"><rect x="-12" y="-120" width="24" height="190" rx="10" fill="${col}"/></g><circle cy="90" r="44" fill="${col}" ${OL}/>${TS(0, 190, 50, txt, col)}</g>`;
const whot = p => shower + thermo(p + '_t', '#e5312f', 'ZU HEISS') +
 `<g transform="translate(-180 -120)"><g id="${p}_s">${[0, 1, 2].map(i => `<path d="M${-40 + i * 40} 40 q-20 -30 0 -60 q20 -30 0 -60" stroke="#bbb" stroke-width="10" fill="none" stroke-linecap="round"/>`).join('')}</g></g>`;
// Haut mit Fett-Tropfen, die weggespült werden
const skin = (w = 520) => `<rect x="${-w / 2}" y="-140" width="${w}" height="120" rx="20" fill="#f5d0b0" ${OL}/><path d="M${-w / 2} -100 L${w / 2} -100" stroke="#e2b08c" stroke-width="6"/>`;
const wfat = p => skin() + `<g id="${p}_f">${[-180, -60, 60, 180].map(x => `<path d="M${x} -150 q-24 -30 0 -60 q24 30 0 60 Z" fill="#ffd60a" ${OL}/>`).join('')}</g>
 ${[-200, -100, 0, 100, 200].map(x => `<path d="M${x} -440 L${x + 30} -250" stroke="#7ec8ff" stroke-width="12" stroke-linecap="round" stroke-dasharray="26 18"/>`).join('')}`;
const wluke = p => shower + thermo(p + '_t', '#2fb34a', '32–37 °C') + `<g transform="translate(-200 -110)"><g id="${p}_c"><circle r="70" fill="#fff" ${OL}/><path d="M0 -40 L0 0 L30 20" stroke="#111" stroke-width="10" fill="none" stroke-linecap="round"/></g></g>`;
// Tube / Tiegel
const tube = (col, lbl) => `<path d="M-60 -380 L60 -380 L70 -60 L-70 -60 Z" fill="${col}" ${OL}/><rect x="-30" y="-60" width="60" height="50" rx="8" fill="#fff" ${OL}/>${T(0, -210, 34, lbl, '#fff')}`;
const jar = (col, lbl) => `<rect x="-130" y="-230" width="260" height="60" rx="14" fill="#111" ${OL}/><rect x="-140" y="-180" width="280" height="160" rx="24" fill="${col}" ${OL}/>${T(0, -82, 36, lbl, '#fff')}`;
// Fehler 2: feucht eincremen: Haut mit Tropfen + Tube
const wwet = p => `<g transform="translate(-130 0)">${skin(380)}${[-120, -30, 60, 130].map((x, i) => `<path d="M${x} ${-170 - (i % 2) * 20} q-16 -24 0 -46 q16 22 0 46 Z" fill="#7ec8ff" stroke="#111" stroke-width="5"/>`).join('')}</g>
 <g transform="translate(220 0) scale(.85)"><g id="${p}_t">${tube('#2f7bff', 'CREME')}</g></g>
 <g transform="translate(-130 -330)"><g id="${p}_x">${TS(0, 0, 64, 'NOCH FEUCHT', '#2f7bff')}</g></g>`;
// Fehler 3: leicht vs reichhaltig
const wrich = p => `<g transform="translate(-180 0)"><g opacity=".55">${tube('#7ec8ff', 'LEICHT')}</g>${T(0, -400, 40, 'SOMMER', '#111')}</g>
 <g transform="translate(160 0)"><g id="${p}_j">${jar('#ff8a00', 'REICHHALTIG')}${flake(110, -300, .8)}</g>${T(0, -270, 40, 'WINTER', '#111')}</g>`;
// Fehler 4: Lippen + Zunge + Tropfen
const wlips = p => `<g transform="translate(0 -230)"><path d="M-200 0 Q-100 -90 0 -40 Q100 -90 200 0 Q100 110 0 100 Q-100 110 -200 0 Z" fill="#e05a6d" ${OL}/><path d="M-200 0 Q0 30 200 0" stroke="#111" stroke-width="8" fill="none"/>
 <g id="${p}_z"><path d="M-40 20 Q-50 120 0 130 Q50 120 40 20 Z" fill="#ff8fa8" ${OL}/></g>
 <path d="M-120 -50 l10 30 M60 -55 l-8 28 M140 20 l-20 16" stroke="#7a1f2b" stroke-width="6"/></g>
 <g transform="translate(250 -420)"><g id="${p}_d"><path d="M0 -50 q-36 50 0 80 q36 -30 0 -80 Z" fill="#7ec8ff" ${OL}/>${TS(0, 100, 46, 'TROCKNET', '#e5312f')}</g></g>`;
// Fehler 5: Sonne + Schnee + UV-Pfeile
const wsun = p => `<g transform="translate(-170 -400)"><circle r="80" fill="#ffd60a" ${OL}/>${[0, 45, 90, 135, 180, 225, 270, 315].map(a => `<path transform="rotate(${a})" d="M0 -100 L0 -135" stroke="#111" stroke-width="10" stroke-linecap="round"/>`).join('')}</g>
 <path d="M-320 -40 Q-160 -120 0 -60 Q160 -120 320 -40 L320 0 L-320 0 Z" fill="#fff" ${OL}/>
 <g id="${p}_uv"><path d="M-110 -320 L20 -110" stroke="#9168c0" stroke-width="12" stroke-dasharray="24 14" stroke-linecap="round"/><path d="M20 -110 L180 -330" stroke="#9168c0" stroke-width="12" stroke-dasharray="24 14" stroke-linecap="round"/>
 <path d="M150 -330 L190 -345 L185 -300" stroke="#9168c0" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/>${TS(230, -370, 64, 'UV', '#9168c0')}</g>`;
// Fazit: vier Haken
const wfazit = p => `<g transform="translate(0 -40)"><rect x="-300" y="-430" width="600" height="420" rx="26" fill="#fff" ${OL}/>
 ${['LAUWARM DUSCHEN', 'FEUCHT EINCREMEN', 'FETTREICHE CREME', 'LIPPENPFLEGE'].map((t, i) => `<g id="${p}_${i}"><path d="M-250 ${-360 + i * 95} l22 24 l40 -48" stroke="#2fb34a" stroke-width="14" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="-165" y="${-335 + i * 95}" font-family="AN" font-size="46" fill="#111">${t}</text></g>`).join('')}</g>`;
const ART = { wdry, whot, wfat, wluke, wwet, wrich, wlips, wsun, wfazit };
const DIM = { wdry: [320, 470], whot: [300, 540], wfat: [280, 480], wluke: [300, 540], wwet: [330, 400], wrich: [330, 440], wlips: [300, 480], wsun: [330, 540], wfazit: [310, 480] };
const COL = { wdry: '#7ec8ff', whot: '#e88a8a', wfat: '#f2c94c', wluke: '#6cc070', wwet: '#7ec8ff', wrich: '#f2a65a', wlips: '#e88a8a', wsun: '#a98ad8', wfazit: '#6cc070' };
module.exports = { ART, DIM, COL };
