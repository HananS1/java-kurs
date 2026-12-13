// KI-Abo-Video: App-Icons (nah am Original nachgezeichnet) und Zubehör. Unten mittig verankert.
const OL = 'stroke="#111" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"';
const icon = (bg, inner, extra = '') => `<rect x="-170" y="-372" width="352" height="352" rx="78" fill="#000" opacity=".22"/>
 <rect x="-180" y="-380" width="360" height="360" rx="80" fill="${bg}" ${OL}/>${extra}<g transform="translate(0 -200)">${inner}</g>`;
// OpenAI-Knoten: 6 abgerundete Bänder, je 60° gedreht
const knot = (col, s = 1) => `<g transform="scale(${s})" fill="none" stroke="${col}" stroke-width="15" stroke-linejoin="round">${[0, 60, 120, 180, 240, 300].map(a =>
  `<path transform="rotate(${a})" d="M-22 -86 Q-10 -104 14 -100 Q44 -94 50 -62 L56 -10 Q58 6 46 16"/>`).join('')}<circle r="22" stroke-width="13"/></g>`;
const gptInner = s => knot('#fff', s);
// Gemini-Funkeln: 4-zackiger Stern mit nach innen gebogenen Kanten, Verlauf blau-lila-rosa
const sparkle = (id, s = 1) => `<defs><linearGradient id="gg_${id}" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#1c7cf4"/><stop offset=".55" stop-color="#9168c0"/><stop offset="1" stop-color="#e06f7b"/></linearGradient></defs>
 <path transform="scale(${s})" d="M0 -120 C8 -45 45 -8 120 0 C45 8 8 45 0 120 C-8 45 -45 8 -120 0 C-45 -8 -8 -45 0 -120 Z" fill="url(#gg_${id})"/>`;
// Claude-Strahlenkranz: unregelmäßige, spitz zulaufende Strahlen in Terrakotta
const burst = (col = '#d97757', s = 1) => `<g transform="scale(${s})">${[0, 31, 62, 95, 127, 156, 190, 222, 251, 283, 318, 340].map((a, i) => {
  const L = [118, 96, 124, 104, 116, 92, 122, 100, 114, 126, 98, 110][i], w = 13;
  return `<path transform="rotate(${a})" d="M${-w} -6 L-4 ${-L} Q0 ${-L - 8} 4 ${-L} L${w} -6 Z" fill="${col}"/>`; }).join('')}<circle r="22" fill="${col}"/></g>`;
// Perplexity: Linien-Symbol (Buch/Stern) in Türkis
const pplx = (col = '#20b8cd', s = 1) => `<g transform="scale(${s})" fill="none" stroke="${col}" stroke-width="12" stroke-linejoin="round" stroke-linecap="round">
 <path d="M0 -120 L0 120"/><path d="M-80 -110 L0 -35 L80 -110 L80 -35"/><path d="M-80 -110 L-80 -35"/><path d="M-100 -35 L100 -35 L100 55 L-100 55 Z"/>
 <path d="M0 -35 L-80 45 L-80 115 L0 40"/><path d="M0 -35 L80 45 L80 115 L0 40"/></g>`;
// Grok: Ring mit Lücke + diagonaler Strich
const grokS = (col = '#fff', s = 1) => `<g transform="scale(${s})" fill="none" stroke="${col}" stroke-width="20" stroke-linecap="round">
 <path d="M58 -66 A88 88 0 1 0 82 30"/><path d="M-12 22 L92 -82"/><path d="M110 -112 L118 -122 M70 72 L128 -110" stroke-width="18"/></g>`;
const badge = (txt, bg, fg = '#fff', y = -60) => { const w = txt.length * 34 + 60;
  return `<g transform="translate(110 ${y}) rotate(-8)"><rect x="${-w / 2}" y="-44" width="${w}" height="84" rx="18" fill="${bg}" ${OL}/><text text-anchor="middle" y="22" font-family="AN" font-size="64" fill="${fg}">${txt}</text></g>`; };
const gpt = p => icon('#0d0d0d', gptInner(1.15));
const gptgo = p => gpt(p) + badge('GO', '#2fb34a');
const gptplus = p => gpt(p) + badge('PLUS', '#2f7bff');
const gptpro = p => gpt(p) + badge('PRO', '#e5312f');
const gemini = p => icon('#fff', sparkle(p, 1.15));
const gpro = p => gemini(p) + badge('AI PRO', '#1c7cf4');
const gultra = p => gemini(p) + badge('ULTRA', '#9168c0');
const claude = p => icon('#f5f0e8', burst('#d97757', 1.2));
const cpro = p => claude(p) + badge('PRO', '#d97757');
const perp = p => icon('#0f2a2e', pplx('#20b8cd', 1.05)) + badge('PRO', '#20b8cd');
const grok = p => icon('#0d0d0d', grokS('#fff', 1.15)) + badge('SUPER', '#555');
// Startbild: alle Icons im Raster (wie ein Bewertungsbogen)
const mini = (fn, x, y, s, k) => `<g transform="translate(${x} ${y}) scale(${s})">${fn(k)}</g>`;
const grid = p => [[gpt, -300, -560], [gemini, -100, -560], [claude, 100, -560], [perp, 300, -560], [gptplus, -200, -300], [gpro, 0, -300], [grok, 200, -300], [gultra, 0, -40]]
  .map(([f, x, y], i) => mini(f, x, y + 40, .46, p + i)).join('');
// Gratis: drei Icons + 0 €
const free = p => mini(gpt, -230, -120, .55, p + 'a') + mini(gemini, 0, -120, .55, p + 'b') + mini(claude, 230, -120, .55, p + 'c') +
  `<g transform="translate(0 -470) rotate(-6)"><g id="${p}_z"><circle r="95" fill="#2fb34a" ${OL}/><text text-anchor="middle" y="34" font-family="AN" font-size="100" fill="#fff" stroke="#111" stroke-width="6" paint-order="stroke">0 €</text></g></g>`;
// Schule: Heft mit 1+ und Stift
const school = p => `<g transform="translate(-170 -440)"><rect x="0" y="0" width="300" height="400" rx="14" fill="#fff" ${OL}/>${[80, 140, 200, 260, 320].map(y => `<path d="M40 ${y} L260 ${y}" stroke="#8fb3d6" stroke-width="5"/>`).join('')}
 <rect x="0" y="0" width="40" height="400" fill="#e5312f" ${OL}/><text x="190" y="170" text-anchor="middle" font-family="GH" font-size="150" fill="#e5312f">1+</text></g>
 <g transform="translate(170 -150)"><g id="${p}_pen"><g transform="rotate(35)"><rect x="-20" y="-220" width="40" height="200" rx="6" fill="#ffd60a" ${OL}/><path d="M-20 -20 L0 30 L20 -20 Z" fill="#f2d0a0" ${OL}/></g></g></g>`;
// Chat-Blasen (mehr Nachrichten)
const chat = p => [[-60, -420, '#fff', 260], [60, -270, '#2f7bff', 220], [-50, -130, '#fff', 300]].map(([x, y, c, w], i) =>
  `<g id="${p}_b${i}"><rect x="${x - w / 2}" y="${y}" width="${w}" height="100" rx="40" fill="${c}" ${OL}/>${[0, 1, 2].map(k => `<circle cx="${x - 40 + k * 40}" cy="${y + 50}" r="11" fill="${c === '#fff' ? '#111' : '#fff'}"/>`).join('')}</g>`).join('');
// Allround: Schweizer-Messer-artiger Werkzeugfächer
const allround = p => `<g transform="translate(0 -60)">${[[-50, '#2f7bff', 'T'], [-18, '#2fb34a', '✎'], [18, '#ff8a00', '▣'], [50, '#a98ad8', '♪']].map(([a, c, s], i) =>
  `<g id="${p}_t${i}"><g transform="rotate(${a})"><rect x="-38" y="-400" width="76" height="380" rx="38" fill="${c}" ${OL}/><text x="0" y="-330" text-anchor="middle" font-family="AN" font-size="52" fill="#fff">${s}</text></g></g>`).join('')}
 <rect x="-110" y="-70" width="220" height="90" rx="40" fill="#e5312f" ${OL}/></g>`;
// Cloud mit 2 TB
const cloud = p => `<g transform="translate(0 -250)"><path d="M-190 90 Q-260 90 -250 20 Q-240 -40 -170 -40 Q-160 -140 -50 -140 Q40 -140 70 -70 Q110 -100 160 -80 Q220 -60 210 0 Q270 10 260 60 Q250 95 200 95 Z" fill="#fff" ${OL}/>
 <text x="0" y="40" text-anchor="middle" font-family="AN" font-size="110" fill="#1c7cf4" stroke="#111" stroke-width="5" paint-order="stroke">2 TB</text></g>
 <g transform="translate(0 -70)"><g id="${p}_ar"><path d="M0 -40 L0 50 M-36 14 L0 50 L36 14" stroke="#111" stroke-width="16" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g></g>`;
// Code + Text
const code = p => `<g transform="translate(-260 -430)"><rect x="0" y="0" width="300" height="380" rx="14" fill="#fff" ${OL}/>${[60, 110, 160, 210, 260, 310].map((y, i) => `<path d="M40 ${y} L${220 - (i % 3) * 40} ${y}" stroke="#999" stroke-width="12" stroke-linecap="round"/>`).join('')}</g>
 <g transform="translate(110 -330)"><rect x="-150" y="-110" width="300" height="230" rx="18" fill="#1e1e2e" ${OL}/><text x="0" y="40" text-anchor="middle" font-family="AN" font-size="120" fill="#7ee0a0">&lt;/&gt;</text></g>`;
// Limit erreicht
const limit = p => `<g transform="translate(0 -230)"><rect x="-230" y="-60" width="460" height="120" rx="60" fill="#fff" ${OL}/><g id="${p}_bar"><rect x="-216" y="-46" width="432" height="92" rx="46" fill="#e5312f"/></g>
 <text x="0" y="-100" text-anchor="middle" font-family="AN" font-size="90" fill="#e5312f" stroke="#111" stroke-width="6" paint-order="stroke">LIMIT!</text></g>`;
// Suche mit Quellen
const search = p => `<g transform="translate(-40 -450)"><rect x="-200" y="0" width="400" height="400" rx="18" fill="#fff" ${OL}/><rect x="-200" y="0" width="400" height="60" rx="18" fill="#ddd" ${OL}/>
 ${[110, 170, 230].map((y, i) => `<path d="M-160 ${y} L80 ${y}" stroke="#999" stroke-width="12" stroke-linecap="round"/><g id="${p}_q${i}"><rect x="100" y="${y - 22}" width="64" height="44" rx="10" fill="#20b8cd" stroke="#111" stroke-width="5"/><text x="132" y="${y + 13}" text-anchor="middle" font-family="AN" font-size="34" fill="#fff">${i + 1}</text></g>`).join('')}</g>
 <g transform="translate(150 -180)"><g id="${p}_m"><circle r="80" fill="#cdeffd" fill-opacity=".6" stroke="#111" stroke-width="14"/><path d="M58 58 L130 130" stroke="#111" stroke-width="26" stroke-linecap="round"/></g></g>`;
// Geldbündel 200 €+
const money2 = p => [0, 1, 2, 3, 4].map(i => `<g id="${p}_m${i}"><g transform="translate(${(i % 2 ? 18 : -12)} ${-60 - i * 62})"><rect x="-190" y="-40" width="380" height="80" rx="10" fill="#7cc576" ${OL}/><circle r="26" fill="#5aa555" stroke="#111" stroke-width="5"/><rect x="-36" y="-44" width="72" height="88" fill="#e9e2c8" stroke="#111" stroke-width="5"/></g></g>`).join('') +
 `<g transform="translate(0 -440) rotate(-6)"><rect x="-150" y="-60" width="300" height="110" rx="20" fill="#e5312f" ${OL}/><text text-anchor="middle" y="32" font-family="AN" font-size="90" fill="#fff">200 €+</text></g>`;
const profi = p => mini(gptpro, -175, -20, .7, p + 'a') + mini(gultra, 175, -20, .7, p + 'b');
// Fazit: Pfeil von gratis zu Pro/Plus
const fazit = p => mini(gpt, -150, -330, .38, p + 'a') + mini(gemini, 0, -330, .38, p + 'b') + mini(claude, 150, -330, .38, p + 'c') + `<path d="M0 -320 L0 -260" stroke="#111" stroke-width="12" stroke-linecap="round"/><path d="M-26 -284 L0 -250 L26 -284" stroke="#111" stroke-width="12" fill="none" stroke-linecap="round"/>` +
 mini(gpro, -150, 0, .55, p + 'g') + mini(gptplus, 150, 0, .55, p + 'h');
const ART = { kgrid: grid, kfree: free, kgo: gptgo, kplus: gptplus, kgpro: gpro, kcpro: cpro, kperp: perp, kgrok: grok, kprofi: profi, kschool: school, kchat: chat,
  kall: allround, kcloud: cloud, kcode: code, klimit: limit, ksearch: search, kmoney: money2, kfazit: fazit };
const DIM = { kgrid: [420, 760], kfree: [330, 470], kgo: [200, 400], kplus: [200, 400], kgpro: [200, 400], kcpro: [200, 400], kperp: [200, 400], kgrok: [200, 400],
  kprofi: [320, 300], kschool: [240, 450], kchat: [230, 430], kall: [230, 470], kcloud: [270, 400], kcode: [270, 440], klimit: [240, 340], ksearch: [260, 460], kmoney: [200, 520], kfazit: [260, 520] };
const COL = { kgrid: '#f2c94c', kfree: '#6cc070', kgo: '#6cc070', kplus: '#7ec8ff', kgpro: '#a98ad8', kcpro: '#f2a65a', kperp: '#7ec8ff', kgrok: '#9aa0a6',
  kprofi: '#e88a8a', kschool: '#f2c94c', kchat: '#7ec8ff', kall: '#f2a65a', kcloud: '#7ec8ff', kcode: '#6cc070', klimit: '#e88a8a', ksearch: '#7ec8ff', kmoney: '#6cc070', kfazit: '#f2c94c' };
module.exports = { ART, DIM, COL };
