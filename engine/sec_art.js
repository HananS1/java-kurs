// Passwort-/Datenleck-Video. Unten mittig verankert.
const OL = 'stroke="#111" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"';
const T = (x, y, s, txt, c = '#111', f = 'AN') => `<text x="${x}" y="${y}" text-anchor="middle" font-family="${f}" font-size="${s}" fill="${c}">${txt}</text>`;
// Obi-Schild (orange, weiße Schrift) + Hacker mit Kapuze
const obisign = (w = 300) => `<rect x="${-w / 2}" y="-130" width="${w}" height="130" rx="14" fill="#ff7a00" ${OL}/>${T(0, -32, 100, 'OBI', '#fff')}`;
const hacker = (id) => `<g id="${id}"><path d="M-110 0 Q-120 -150 -70 -200 Q0 -280 70 -200 Q120 -150 110 0 Z" fill="#2b2b33" ${OL}/><ellipse cx="0" cy="-150" rx="52" ry="58" fill="#111"/>
 <circle cx="-20" cy="-155" r="8" fill="#3aff6a"/><circle cx="20" cy="-155" r="8" fill="#3aff6a"/></g>`;
const obihack = p => `<g transform="translate(-120 -300)">${obisign(320)}</g><g transform="translate(-120 -300)"><g id="${p}_cr"><path d="M-60 -130 L-30 -80 L-55 -50 L-20 0" stroke="#111" stroke-width="9" fill="none"/></g></g>
 <g transform="translate(190 0)">${hacker(p + '_h')}<rect x="-90" y="-80" width="180" height="70" rx="8" fill="#9aa0a6" ${OL}/></g>
 <g transform="translate(-120 -120)"><g id="${p}_lk"><rect x="-55" y="-10" width="110" height="90" rx="12" fill="#ffd60a" ${OL}/><path d="M-32 -10 L-32 -45 Q-32 -80 0 -80 Q32 -80 32 -45 L32 -30" stroke="#111" stroke-width="14" fill="none" stroke-linecap="round"/></g></g>`;
// Ein Schlüssel öffnet alles
const tile = (x, y, bg, inner) => `<g transform="translate(${x} ${y})"><rect x="-80" y="-80" width="160" height="160" rx="34" fill="${bg}" ${OL}/>${inner}</g>`;
const samepw = p => tile(-220, -380, '#2f7bff', `<rect x="-50" y="-32" width="100" height="66" rx="6" fill="#fff" stroke="#111" stroke-width="5"/><path d="M-50 -32 L0 8 L50 -32" stroke="#111" stroke-width="5" fill="none"/>`) +
 tile(0, -400, '#232f3e', `${T(0, 10, 44, 'amazon', '#fff', 'AN')}<path d="M-40 26 Q0 48 40 26 M30 18 L42 26 L32 36" stroke="#ff9900" stroke-width="7" fill="none" stroke-linecap="round"/>`) +
 tile(220, -380, '#fff', `${T(-8, 38, 120, 'P', '#003087')}${T(8, 30, 120, 'P', '#009cde')}`) +
 `<g id="${p}_k"><g transform="translate(0 -110)"><circle cx="-110" cy="0" r="52" fill="#f2c94c" ${OL}/><circle cx="-110" cy="0" r="18" fill="#fff" stroke="#111" stroke-width="6"/>
 <rect x="-62" y="-16" width="200" height="32" rx="8" fill="#f2c94c" ${OL}/><path d="M100 16 L100 46 M130 16 L130 38" stroke="#111" stroke-width="12" stroke-linecap="round"/></g></g>
 ${[-220, 0, 220].map((x, i) => `<path id="${p}_l${i}" d="M0 -150 L${x} ${i === 1 ? -310 : -290}" stroke="#e5312f" stroke-width="8" stroke-dasharray="16 12" opacity="0"/>`).join('')}`;
// Passwortfeld
const field = (txt, col = '#111') => `<rect x="-260" y="-70" width="520" height="140" rx="22" fill="#fff" ${OL}/>${T(-200, -88, 40, 'PASSWORT', '#666')}${T(0, 30, 96, txt, col)}`;
const pw123 = p => `<g transform="translate(0 -330)">${field('123456')}</g><g transform="translate(0 -330)"><g id="${p}_x"><path d="M-230 -60 L230 60 M230 -60 L-230 60" stroke="#e5312f" stroke-width="18" stroke-linecap="round"/></g></g>
 <g transform="translate(0 -110)"><g id="${p}_sw"><circle r="80" fill="#fff" ${OL}/><rect x="-14" y="-112" width="28" height="30" fill="#111"/>${T(0, 24, 60, '<1 s', '#e5312f')}</g></g>`;
const pwname = p => `<g transform="translate(0 -300)">${field('Daniel1990!', '#111')}</g><g transform="translate(0 -110)">${T(0, -20, 64, 'NAME +', '#2f7bff')}${T(0, 60, 64, 'GEBURTSJAHR', '#ff8a00')}</g>`;
// Zwei-Faktor: Handy mit Code + Schild
const twofa = p => `<g transform="translate(-120 0)"><rect x="-110" y="-470" width="220" height="440" rx="34" fill="#222" ${OL}/><rect x="-92" y="-448" width="184" height="396" rx="20" fill="#e9f4ff"/>
 ${T(0, -330, 30, 'DEIN CODE', '#555')}<g id="${p}_c">${T(0, -260, 64, '482 913', '#111')}</g><rect x="-60" y="-190" width="120" height="44" rx="22" fill="#2fb34a"/>${T(0, -158, 28, 'OK', '#fff')}</g>
 <g transform="translate(170 -200)"><g id="${p}_s"><path d="M0 -130 L110 -90 Q110 40 0 110 Q-110 40 -110 -90 Z" fill="#2fb34a" ${OL}/><path d="M-45 -5 L-10 30 L55 -45" stroke="#fff" stroke-width="20" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g></g>`;
// Datenleck: Ordner, aus dem Karten fliegen
const card = (x, y, r, txt, c) => `<g transform="translate(${x} ${y}) rotate(${r})"><rect x="${-Math.max(110, txt.length*15+20)}" y="-40" width="${2*Math.max(110, txt.length*15+20)}" height="80" rx="12" fill="${c}" stroke="#111" stroke-width="6"/>${T(0, 16, 42, txt, '#fff')}</g>`;
const leak = p => `<g transform="translate(0 -40)"><path d="M-220 0 L-220 -240 L-80 -240 L-50 -200 L220 -200 L220 0 Z" fill="#f2c94c" ${OL}/></g>
 ${[[-150, -450, -10, 'NAME', '#2f7bff'], [120, -540, 6, 'ADRESSE', '#ff8a00'], [120, -420, 8, 'BESTELLUNG', '#a98ad8'], [-140, -330, -4, 'E-MAIL', '#e5312f']].map(([x, y, r, t, c], i) => `<g id="${p}_c${i}">${card(x, y, r, t, c)}</g>`).join('')}`;
// Phishing-Mail mit Angelhaken
const phish = p => `<g transform="translate(0 -60)"><rect x="-250" y="-340" width="500" height="320" rx="16" fill="#fff" ${OL}/><rect x="-250" y="-340" width="500" height="64" rx="16" fill="#e5312f" ${OL}/>
 ${T(0, -294, 36, 'DEINE BESTELLUNG', '#fff')}${T(0, -210, 40, 'Hallo Max Muster,', '#111', 'GH')}${T(0, -160, 36, 'Akkuschrauber – Zahlung fehlt!', '#111', 'GH')}
 <rect x="-120" y="-120" width="240" height="64" rx="14" fill="#2f7bff" stroke="#111" stroke-width="6"/>${T(0, -76, 34, 'JETZT ZAHLEN', '#fff')}</g>
 <g id="${p}_h"><path d="M300 -620 L300 -360 Q300 -300 250 -300 Q200 -300 200 -350 L220 -360" stroke="#555" stroke-width="10" fill="none" stroke-linecap="round"/></g>`;
const obinever = p => `<g transform="translate(-150 -60)">${obisign(260)}</g><g transform="translate(130 -260)"><g id="${p}_b"><path d="M-170 -110 L170 -110 Q190 -110 190 -90 L190 40 Q190 60 170 60 L-60 60 L-120 120 L-110 60 L-170 60 Q-190 60 -190 40 L-190 -90 Q-190 -110 -170 -110 Z" fill="#fff" ${OL}/>
 ${T(0, -30, 54, 'PASSWORT?', '#111')}${T(0, 40, 64, 'NIEMALS!', '#e5312f')}</g></g>`;
// Updates: Fenster mit Balken + Pflaster
const update = p => `<rect x="-280" y="-430" width="560" height="380" rx="18" fill="#fff" ${OL}/><rect x="-280" y="-430" width="560" height="60" rx="18" fill="#2f7bff" ${OL}/>${T(0, -387, 38, 'UPDATE', '#fff')}
 <rect x="-220" y="-250" width="440" height="56" rx="28" fill="#eee" stroke="#111" stroke-width="6"/><g id="${p}_bar"><rect x="-214" y="-244" width="428" height="44" rx="22" fill="#2fb34a"/></g>
 ${T(0, -110, 64, '121 LÜCKEN ZU', '#2fb34a')}<g id="${p}_x"><g transform="translate(200 -310) rotate(-30)"><rect x="-70" y="-26" width="140" height="52" rx="22" fill="#f2c9a0" ${OL}/><circle r="6" fill="#b07a4a"/></g></g>`;
// Passwort-Manager: Tresor
const vault = p => `<rect x="-220" y="-460" width="440" height="430" rx="24" fill="#6f7782" ${OL}/><rect x="-190" y="-430" width="380" height="370" rx="16" fill="#8a929d" stroke="#111" stroke-width="6"/>
 <g transform="translate(0 -245)"><g id="${p}_d"><circle r="90" fill="#cfd5dc" ${OL}/>${[0, 60, 120, 180, 240, 300].map(a => `<path transform="rotate(${a})" d="M0 -60 L0 -88" stroke="#111" stroke-width="8"/>`).join('')}<circle r="20" fill="#111"/></g></g>
 ${T(0, -90, 36, 'PASSWORT-MANAGER', '#fff')}`;
const fazit = p => `<g transform="translate(-220 0) scale(.55)">${vault(p + 'v')}</g><g transform="translate(40 -40) scale(.6)"><path d="M0 -130 L110 -90 Q110 40 0 110 Q-110 40 -110 -90 Z" transform="translate(0 -100)" fill="#2fb34a" ${OL}/>${T(0, -80, 80, '2FA', '#fff')}</g>
 <g transform="translate(250 -120)"><circle r="95" fill="#fff" stroke="#e5312f" stroke-width="16"/><path d="M-30 -30 L30 30" stroke="#111" stroke-width="0"/>${T(0, 18, 46, 'LINK', '#111')}<path d="M-67 -67 L67 67" stroke="#e5312f" stroke-width="16"/></g>`;
const ART = { obihack, samepw, pw123, pwname, twofa, leak, phish, obinever, update, vault, sfazit: fazit };
const DIM = { obihack: [330, 440], samepw: [320, 480], pw123: [270, 420], pwname: [300, 420], twofa: [300, 480], leak: [300, 560], phish: [260, 580], obinever: [320, 380], update: [290, 440], vault: [230, 470], sfazit: [350, 300] };
const COL = { obihack: '#f2a65a', samepw: '#e88a8a', pw123: '#e88a8a', pwname: '#f2c94c', twofa: '#6cc070', leak: '#f2c94c', phish: '#e88a8a', obinever: '#f2a65a', update: '#7ec8ff', vault: '#9aa0a6', sfazit: '#6cc070' };
module.exports = { ART, DIM, COL };
