// Figur v3: Körper mit Volumen (weißer Rumpf, dicke Arme, Hände mit Fingern) – eigene Figur mit Locke.
// Raum 1080 x 1000. Kopf aus figur2 (um 80 nach unten verschoben).
const { head } = require('./figur2.js');
const K = '#111';
const tube = (d, w = 62) => `<path d="${d}" fill="none" stroke="${K}" stroke-width="${w + 16}" stroke-linecap="round" stroke-linejoin="round"/><path d="${d}" fill="none" stroke="#fff" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`;
const O = `stroke="${K}" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"`;
const torso = `<path d="M432 560 Q360 780 330 1010 L750 1010 Q720 780 648 560 Z" fill="#fff" ${O}/>
 <path d="M455 760 Q440 880 445 1010" fill="none" stroke="${K}" stroke-width="7" stroke-linecap="round"/>`;
const H = (e, m, b = [], x = '', tilt = 0) => `<g transform="translate(0 80)">${head(e, m, b, x, tilt)}</g>`;
const armL = tube('M455 640 Q410 760 395 1010');
const armR = tube('M625 640 Q670 760 685 1010');
const armCross = tube('M455 650 Q410 820 520 830 L640 800') + `<rect x="600" y="760" width="96" height="80" rx="30" fill="#fff" stroke="#111" stroke-width="8"/>`;
const armHip = tube('M455 650 Q330 760 420 860');

// Hände (Mitte x,y). rot dreht die ganze Hand.
const finger = (x1, y1, x2, y2, w = 34) => tube(`M${x1} ${y1} L${x2} ${y2}`, w);
function pointUp(x, y, rot = 0) {
  return `<g transform="rotate(${rot} ${x} ${y})">${finger(x - 8, y - 10, x - 8, y - 125)}
  <ellipse cx="${x + 4}" cy="${y + 22}" rx="52" ry="46" fill="#fff" ${O}/>
  <path d="M${x + 22} ${y - 14} q30 6 24 30 M${x + 26} ${y + 14} q28 6 20 30 M${x + 18} ${y + 42} q22 6 12 26" fill="none" ${O}/>
  ${finger(x - 40, y + 20, x - 62, y - 18, 30)}<path d="M${x - 46} ${y + 30} q10 -14 6 -30" fill="#fff" stroke="none"/></g>`;
}
function thumbUp(x, y, rot = 0) {
  return `<g transform="rotate(${rot} ${x} ${y})">${finger(x - 26, y - 6, x - 30, y - 92, 36)}
  <rect x="${x - 58}" y="${y - 22}" width="116" height="96" rx="34" fill="#fff" ${O}/>
  <path d="M${x - 20} ${y + 6} l52 0 M${x - 20} ${y + 30} l52 0 M${x - 20} ${y + 54} l46 0" stroke="${K}" stroke-width="7" stroke-linecap="round"/></g>`;
}
function palm(x, y, rot = 0) {
  const f = [-58, -22, 8, 36].map((a, i) => { const r = a * Math.PI / 180, L = [62, 78, 76, 64][i]; return finger(x + Math.sin(r) * 20, y - Math.cos(r) * 20, x + Math.sin(r) * L, y - Math.cos(r) * L, 28); }).join('');
  return `<g transform="rotate(${rot} ${x} ${y})">${f}${finger(x - 30, y + 18, x - 70, y - 4, 28)}<ellipse cx="${x}" cy="${y + 12}" rx="48" ry="44" fill="#fff" ${O}/></g>`;
}
function fist(x, y, rot = 0) {
  return `<g transform="rotate(${rot} ${x} ${y})"><rect x="${x - 52}" y="${y - 44}" width="104" height="88" rx="32" fill="#fff" ${O}/>
  <path d="M${x - 22} ${y - 18} l48 0 M${x - 22} ${y + 6} l48 0 M${x - 22} ${y + 30} l42 0" stroke="${K}" stroke-width="7" stroke-linecap="round"/></g>`;
}
function pointYou(x, y) {
  return `<ellipse cx="${x}" cy="${y}" rx="56" ry="50" fill="#fff" ${O}/><path d="M${x + 20} ${y - 30} q26 8 20 32 M${x + 22} ${y + 4} q24 8 14 30" fill="none" ${O}/>
  <circle cx="${x - 16}" cy="${y - 4}" r="30" fill="#fff" ${O}/><path d="M${x - 30} ${y - 14} q12 -10 26 0" fill="none" stroke="${K}" stroke-width="5"/>`;
}
const sunglasses = `<path d="M400 230 L680 230 L665 300 L585 300 L560 255 L520 255 L495 300 L415 300 Z" fill="${K}" stroke="${K}" stroke-width="10" stroke-linejoin="round"/>`;
const sweat = (x, y) => `<path d="M${x} ${y} q-18 30 0 40 q18 -10 0 -40 Z" fill="#7fd1ff" stroke="${K}" stroke-width="6"/>`;

const POSES = {
  duda: () => torso + armHip + tube('M625 640 Q760 680 790 590') + H(['', ''], 'smirk', ['M420 195 L515 215', 'M560 210 L660 190']) + pointYou(800, 570),
  daumen: () => torso + armL + tube('M625 640 Q800 680 830 520') + H(['big', 'big'], 'grin') + thumbUp(835, 470, 8),
  denken: () => torso + armCross + tube('M640 790 Q760 740 660 650') + H(['upleft', 'upleft'], 'flat', ['M425 195 L515 185', 'M565 180 L655 200'], '', -4) + fist(640, 610, -10),
  oben: () => torso + armL + tube('M625 640 Q790 560 820 260') + H(['up', 'up'], 'flat', [], '', 3) + pointUp(825, 210, 6),
  runter: () => torso + armL + tube('M625 650 Q800 700 820 660') + H(['half', 'half'], 'frown', ['M420 215 L515 230', 'M565 230 L660 215']) + thumbUp(840, 700, 180),
  schock: () => torso + tube('M455 640 Q300 600 300 440') + tube('M625 640 Q780 600 780 440') + H(['big', 'big'], 'o', ['M420 175 L510 160', 'M570 160 L660 175']) + palm(300, 400, -20) + palm(780, 400, 20),
  panik: () => torso + tube('M455 640 Q260 560 320 260') + tube('M625 640 Q820 560 760 260') + H(['big', 'big'], 'scream', ['M420 165 L510 185', 'M570 185 L660 165'], sweat(720, 220) + sweat(360, 250)) + palm(330, 230, -15) + palm(750, 230, 15),
  zucken: () => torso + tube('M455 640 Q300 740 270 610') + tube('M625 640 Q780 740 810 610') + H(['side', 'side'], 'wavy', ['M425 205 L515 190', 'M565 190 L655 205'], '', -3) + palm(265, 570, -25) + palm(815, 570, 25),
  lachen: () => torso + armL + tube('M625 640 Q720 760 640 820') + H(['closed', 'closed'], 'grin', [], '', 4) + fist(630, 820),
  geld: () => torso + armHip + tube('M625 640 Q800 680 830 520') + H(['dollar', 'dollar'], 'grin') + thumbUp(835, 470, 8),
  cool: () => torso + armHip + tube('M625 640 Q800 680 830 520') + H(['none', 'none'], 'smirk', [], sunglasses) + thumbUp(835, 470, 8),
};
module.exports = { POSES };
