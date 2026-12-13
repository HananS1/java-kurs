// GTA 5 vs GTA 6: Spielhüllen, Karten, FPS, Preise, PC, Online, Punktestand. Unten mittig verankert.
const OL = 'stroke="#111" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"';
// Spielhülle: Grundfarbe, Himmelverlauf, römische Zahl
const gcase = (p, num, top, bot, side) => `<defs><linearGradient id="cg_${p}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${top}"/><stop offset="1" stop-color="${bot}"/></linearGradient></defs>
 <rect x="-142" y="-422" width="284" height="400" rx="12" fill="#000" opacity=".2"/><rect x="-150" y="-430" width="300" height="410" rx="12" fill="url(#cg_${p})" ${OL}/>
 <rect x="-150" y="-430" width="300" height="52" rx="12" fill="${side}" ${OL}/><text x="0" y="-392" text-anchor="middle" font-family="AN" font-size="34" fill="#fff">GRAND THEFT AUTO</text>
 <path d="M-120 -40 q18 -130 46 -140 q-12 -32 12 -44 M-82 -40 q-6 -96 34 -118" stroke="#1b3d22" stroke-width="11" fill="none" stroke-linecap="round"/>
 <text x="20" y="-170" text-anchor="middle" font-family="AN" font-size="${num.length > 1 ? 170 : 200}" fill="#fff" stroke="#111" stroke-width="10" paint-order="stroke">${num}</text>`;
const g5 = p => gcase(p, 'V', '#7cc9ff', '#2f7a3a', '#111');
const g6 = p => gcase(p, 'VI', '#ff7a9c', '#6a3fd4', '#1452d6');
const mini = (fn, x, y, s, k) => `<g transform="translate(${x} ${y}) scale(${s})">${fn(k)}</g>`;
const vsBadge = id => `<g transform="translate(0 -230)"><g id="${id}"><circle r="78" fill="#e5312f" ${OL}/><text text-anchor="middle" y="30" font-family="AN" font-size="86" fill="#fff" stroke="#111" stroke-width="6" paint-order="stroke">VS</text></g></g>`;
const gvs = p => mini(g5, -200, 0, .95, p + 'a') + mini(g6, 200, 0, .95, p + 'b') + vsBadge(p + '_v');
// Karte: Insel-Umriss, klein (5) und doppelt so groß (6)
const island = (s, c, id) => `<g transform="scale(${s})"><path d="M-60 0 Q-120 -40 -100 -120 Q-130 -200 -60 -240 Q-20 -300 40 -260 Q110 -250 100 -170 Q140 -110 90 -50 Q60 10 -60 0 Z" fill="${c}" ${OL}/>
 <path d="M-40 -60 L30 -200 M-70 -150 L70 -110" stroke="#fff" stroke-width="7" stroke-dasharray="14 12" opacity=".8"/></g>`;
const gmap = p => `<g transform="translate(-230 -70)">${island(.62, '#8fd18f')}</g><g transform="translate(140 -40)"><g id="${p}_big">${island(1.25, '#ffd27a')}</g></g>
 <text x="-230" y="-10" text-anchor="middle" font-family="AN" font-size="60" fill="#111">GTA 5</text><text x="140" y="0" text-anchor="middle" font-family="AN" font-size="60" fill="#111">GTA 6</text>
 <g transform="translate(150 -470) rotate(-6)"><rect x="-80" y="-50" width="160" height="96" rx="16" fill="#e5312f" ${OL}/><text text-anchor="middle" y="28" font-family="AN" font-size="76" fill="#fff">×2</text></g>`;
// FPS: zwei Schilder
const fpsBox = (n, c, id) => `<g id="${id}"><rect x="-150" y="-110" width="300" height="220" rx="24" fill="${c}" ${OL}/><text text-anchor="middle" y="30" font-family="AN" font-size="130" fill="#fff" stroke="#111" stroke-width="8" paint-order="stroke">${n}</text>
 <text text-anchor="middle" y="92" font-family="AN" font-size="44" fill="#fff">FPS</text>${[-120, -60, 0, 60, 120].map(x => `<rect x="${x - 14}" y="-100" width="28" height="18" rx="4" fill="#111" opacity=".5"/>`).join('')}</g>`;
const gfps = p => `<g transform="translate(-180 -200)">${fpsBox('30', '#e5312f', p + '_a')}</g><g transform="translate(180 -200)">${fpsBox('60', '#2fb34a', p + '_b')}</g>
 <text x="-180" y="-10" text-anchor="middle" font-family="AN" font-size="56" fill="#111">GTA 6</text><text x="180" y="-10" text-anchor="middle" font-family="AN" font-size="56" fill="#111">GTA 5 (PS5)</text>`;
// Preis: zwei Preisschilder
const ptag = (txt, col) => `<g transform="rotate(-8)"><path d="M-150 -60 L110 -60 L170 0 L110 60 L-150 60 Z" fill="${col}" ${OL}/><circle cx="100" cy="0" r="14" fill="#fff" stroke="#111" stroke-width="5"/>
 <text x="-25" y="28" text-anchor="middle" font-family="AN" font-size="84" fill="#fff" stroke="#111" stroke-width="6" paint-order="stroke">${txt}</text></g>`;
const gprice = p => mini(g6, -180, -150, .55, p + 'a') + mini(g5, 180, -150, .55, p + 'b') +
 `<g transform="translate(-180 -70) scale(.85)"><g id="${p}_a">${ptag('80 €', '#e5312f')}</g></g><g transform="translate(180 -70) scale(.85)"><g id="${p}_b">${ptag('<20 €', '#2fb34a')}</g></g>`;
// PC mit Fragezeichen (GTA 6) 
const gpc = p => `<rect x="-300" y="-450" width="400" height="280" rx="18" fill="#222" ${OL}/><rect x="-280" y="-430" width="360" height="240" rx="8" fill="#7ec8ff"/>
 <path d="M-100 -170 L-100 -90 M-190 -80 L-10 -80" stroke="#111" stroke-width="18" stroke-linecap="round"/><rect x="150" y="-420" width="150" height="400" rx="14" fill="#2a2a2a" ${OL}/><circle cx="225" cy="-370" r="12" fill="#3aff6a"/>
 <g transform="translate(-100 -310)"><g id="${p}_q"><text text-anchor="middle" y="60" font-family="AN" font-size="190" fill="#e5312f" stroke="#111" stroke-width="10" paint-order="stroke">?</text></g></g>`;
// Online: Globus mit Spielern
const player = (x, y, c) => `<g transform="translate(${x} ${y})"><circle r="34" fill="${c}" ${OL}/><path d="M-50 70 Q-50 30 0 30 Q50 30 50 70" fill="${c}" ${OL}/></g>`;
const gonline = p => `<g transform="translate(0 -250)"><circle r="180" fill="#7ec8ff" ${OL}/><path d="M-120 -90 Q-60 -120 -20 -80 Q20 -40 -40 0 Q-90 40 -60 100 M60 -150 Q100 -90 150 -60 M40 60 Q90 40 120 100" stroke="#2f7a3a" stroke-width="30" fill="none" stroke-linecap="round"/>
 <ellipse rx="180" ry="60" fill="none" stroke="#111" stroke-width="5" opacity=".4"/></g>
 <g id="${p}_pl">${player(-210, -420, '#ffd60a')}${player(220, -400, '#ff8a00')}${player(-230, -150, '#a98ad8')}${player(230, -130, '#2fb34a')}</g>`;
// Punktestand-Tafel
const gscore = p => `<rect x="-330" y="-330" width="660" height="300" rx="30" fill="#1e2a22" ${OL}/><rect x="-310" y="-310" width="620" height="260" rx="20" fill="none" stroke="#fff" stroke-width="4" opacity=".4"/>
 <text x="-170" y="-250" text-anchor="middle" font-family="AN" font-size="60" fill="#fff">GTA 5</text><text x="170" y="-250" text-anchor="middle" font-family="AN" font-size="60" fill="#fff">GTA 6</text>
 <text x="-170" y="-80" text-anchor="middle" font-family="AN" font-size="170" fill="#3aff6a">4</text><text x="0" y="-95" text-anchor="middle" font-family="AN" font-size="120" fill="#fff">:</text>
 <text x="170" y="-80" text-anchor="middle" font-family="AN" font-size="170" fill="#ff7a7a">2</text>`;
// Story/Grafik-Krone für GTA 6
const gstory = p => mini(g6, 0, 0, 1, p + 'a') + `<g transform="translate(0 -470)"><g id="${p}_c"><path d="M-90 40 L-100 -50 L-50 -5 L0 -70 L50 -5 L100 -50 L90 40 Z" fill="#ffd60a" ${OL}/><rect x="-92" y="40" width="184" height="30" rx="8" fill="#ffb300" ${OL}/></g></g>`;
const gfriends = p => mini(gpc, -150, 0, .6, p + 'a') + `<g transform="translate(200 0) scale(.85)">${gonline(p + 'b')}</g>`;
const ART = { g5, g6, gvs, gmap, gfps, gprice, gpc, gonline, gscore, gstory, gfriends };
const DIM = { g5: [150, 430], g6: [150, 430], gvs: [340, 430], gmap: [320, 520], gfps: [330, 330], gprice: [330, 380], gpc: [300, 450], gonline: [270, 470], gscore: [330, 330], gstory: [150, 540], gfriends: [330, 420] };
const COL = { g5: '#6cc070', g6: '#a98ad8', gvs: '#f2c94c', gmap: '#f2c94c', gfps: '#e88a8a', gprice: '#6cc070', gpc: '#7ec8ff', gonline: '#7ec8ff', gscore: '#6cc070', gstory: '#a98ad8', gfriends: '#7ec8ff' };
module.exports = { ART, DIM, COL };
