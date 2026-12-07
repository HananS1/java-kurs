// Figur v4 "clean": Körper, Arme und Hände verschmelzen zu EINER Silhouette (nur Außenumriss, keine Linien innen).
// Technik: erst alles schwarz und dick (Umriss), dann alles weiß darüber (Füllung). Kopf separat obenauf.
const { head } = require('./figur2.js');
const K = '#111', OW = 16;
// Teile: {o: Umriss-SVG, f: Füllungs-SVG}
const T = (d, w = 62) => ({ o: `<path d="${d}" fill="none" stroke="${K}" stroke-width="${w + OW}" stroke-linecap="round" stroke-linejoin="round"/>`, f: `<path d="${d}" fill="none" stroke="#fff" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>` });
const SH = (el) => ({ o: el.replace('/>', ` fill="${K}" stroke="${K}" stroke-width="${OW}" stroke-linejoin="round"/>`), f: el.replace('/>', ` fill="#fff" stroke="none"/>`) });
const torso = SH(`<path d="M432 560 Q360 780 330 1010 L750 1010 Q720 780 648 560 Z"/>`);
const ln = (d, w = 6) => `<path d="${d}" fill="none" stroke="${K}" stroke-width="${w}" stroke-linecap="round"/>`;

// Hände → {parts:[...], det:'Detail-Linien'}
const fing = (x1, y1, x2, y2, w = 34) => T(`M${x1} ${y1} L${x2} ${y2}`, w);
function pointUp(x, y, r = 0) {
  const R = (s) => `<g transform="rotate(${r} ${x} ${y})">${s}</g>`;
  return { parts: [fing(x - 8, y - 10, x - 8, y - 125), SH(`<ellipse cx="${x + 4}" cy="${y + 22}" rx="52" ry="46"/>`), fing(x - 40, y + 22, x - 60, y - 14, 30)], rot: [r, x, y],
    det: R(ln(`M${x + 20} ${y - 12} q28 6 22 28 M${x + 24} ${y + 16} q26 6 18 28`)) };
}
function thumbUp(x, y, r = 0) {
  return { parts: [fing(x - 26, y - 6, x - 30, y - 92, 36), SH(`<rect x="${x - 58}" y="${y - 22}" width="116" height="96" rx="34"/>`)], rot: [r, x, y],
    det: `<g transform="rotate(${r} ${x} ${y})">${ln(`M${x - 18} ${y + 8} l46 0 M${x - 18} ${y + 32} l46 0 M${x - 18} ${y + 56} l40 0`)}</g>` };
}
function palm(x, y, r = 0) {
  const fs = [-58, -22, 8, 36].map((a, i) => { const q = a * Math.PI / 180, L = [62, 78, 76, 64][i]; return fing(x + Math.sin(q) * 20, y - Math.cos(q) * 20, x + Math.sin(q) * L, y - Math.cos(q) * L, 28); });
  return { parts: [...fs, fing(x - 30, y + 18, x - 70, y - 4, 28), SH(`<ellipse cx="${x}" cy="${y + 12}" rx="48" ry="44"/>`)], rot: [r, x, y], det: '' };
}
function fist(x, y, r = 0) {
  return { parts: [SH(`<rect x="${x - 52}" y="${y - 44}" width="104" height="88" rx="32"/>`)], rot: [r, x, y],
    det: `<g transform="rotate(${r} ${x} ${y})">${ln(`M${x - 20} ${y - 16} l44 0 M${x - 20} ${y + 8} l44 0`)}</g>` };
}
function pointYou(x, y) {
  return { parts: [SH(`<ellipse cx="${x}" cy="${y}" rx="56" ry="50"/>`)], rot: [0, x, y],
    det: `<circle cx="${x - 16}" cy="${y - 4}" r="28" fill="#fff" stroke="${K}" stroke-width="7"/>` + ln(`M${x + 22} ${y - 28} q24 8 18 30 M${x + 24} ${y + 6} q22 8 12 28`) };
}
// Baut die Pose: Silhouette (Körper+Arme+Hände) → Kopf → Hände-vorne (die vor dem Kopf liegen sollen)
function pose(arms, hands, face, front = []) {
  const all = [torso, ...arms];
  const hp = hands.map(h => ({ ...h, g: (s) => `<g transform="rotate(${h.rot[0]} ${h.rot[1]} ${h.rot[2]})">${s}</g>` }));
  const sil = (k) => all.map(p => p[k]).join('') + hp.map(h => h.g(h.parts.map(p => p[k]).join(''))).join('');
  const fr = front.map(h => ({ ...h, g: (s) => `<g transform="rotate(${h.rot[0]} ${h.rot[1]} ${h.rot[2]})">${s}</g>` }));
  const frontSvg = fr.map(h => h.g(h.parts.map(p => p.o).join('') + h.parts.map(p => p.f).join(''))).join('') + fr.map(h => h.det).join('');
  return sil('o') + sil('f') + hp.map(h => h.det).join('') + face + frontSvg;
}
const H = (e, m, b = [], x = '', tilt = 0) => `<g transform="translate(0 80)">${head(e, m, b, x, tilt)}</g>`;
const armDown = T('M455 640 Q410 760 395 1010');
const sunglasses = `<path d="M400 230 L680 230 L665 300 L585 300 L560 255 L520 255 L495 300 L415 300 Z" fill="${K}" stroke="${K}" stroke-width="10" stroke-linejoin="round"/>`;
const sweat = (x, y) => `<path d="M${x} ${y} q-18 30 0 40 q18 -10 0 -40 Z" fill="#7fd1ff" stroke="${K}" stroke-width="6"/>`;
const hipL = T('M452 650 L318 770 L405 880');

const POSES = {
  duda: () => pose([hipL, T('M625 640 Q760 680 790 590')], [pointYou(800, 570)], H(['', ''], 'smirk', ['M420 195 L515 215', 'M560 210 L660 190'])),
  daumen: () => pose([armDown, T('M625 640 Q800 680 830 520')], [thumbUp(835, 470, 8)], H(['big', 'big'], 'grin')),
  // Denken: rechter Arm hoch zum Kinn, linker Arm quer davor (eigener Umriss, liegt vorne)
  denken: () => pose([T('M625 650 Q760 760 660 650')], [], H(['upleft', 'upleft'], 'flat', ['M425 195 L515 185', 'M565 180 L655 200'], '', -4),
    [{ parts: [T('M455 650 Q400 830 520 840 L630 815')], rot: [0, 0, 0], det: '' }, fist(640, 610, -10), { parts: [SH(`<rect x="600" y="770" width="96" height="80" rx="30"/>`)], rot: [0, 0, 0], det: '' }]),
  oben: () => pose([armDown, T('M625 640 Q790 560 820 260')], [pointUp(825, 210, 6)], H(['up', 'up'], 'flat', [], '', 3)),
  runter: () => pose([armDown, T('M625 650 Q800 700 820 660')], [thumbUp(840, 700, 180)], H(['half', 'half'], 'frown', ['M420 215 L515 230', 'M565 230 L660 215'])),
  schock: () => pose([T('M455 640 Q300 600 300 440'), T('M625 640 Q780 600 780 440')], [], H(['big', 'big'], 'o', ['M420 175 L510 160', 'M570 160 L660 175']), [palm(300, 400, -20), palm(780, 400, 20)]),
  panik: () => pose([T('M455 640 Q260 560 320 260'), T('M625 640 Q820 560 760 260')], [], H(['big', 'big'], 'scream', ['M420 165 L510 185', 'M570 185 L660 165'], sweat(720, 220) + sweat(360, 250)), [palm(330, 230, -15), palm(750, 230, 15)]),
  zucken: () => pose([T('M455 640 Q300 740 270 610'), T('M625 640 Q780 740 810 610')], [palm(265, 570, -25), palm(815, 570, 25)], H(['side', 'side'], 'wavy', ['M425 205 L515 190', 'M565 190 L655 205'], '', -3)),
  lachen: () => pose([armDown], [], H(['closed', 'closed'], 'grin', [], '', 4), [{ parts: [T('M625 640 Q720 760 640 820')], rot: [0, 0, 0], det: '' }, fist(630, 820)]),
  geld: () => pose([hipL, T('M625 640 Q800 680 830 520')], [thumbUp(835, 470, 8)], H(['dollar', 'dollar'], 'grin')),
  cool: () => pose([hipL, T('M625 640 Q800 680 830 520')], [thumbUp(835, 470, 8)], H(['none', 'none'], 'smirk', [], sunglasses)),
};
module.exports = { POSES };
