// Figur v2 – großer Kopf, ab Brust abgeschnitten, unten mittig (Stil wie Vorlage, eigene Figur mit Locke).
// Koordinatenraum 1080 x 700. Jede Pose ist ein Satz-Gefühl; Wechsel per hartem Schnitt.
const K = '#111', W = 11;
const S = `stroke="${K}" stroke-width="${W}" stroke-linecap="round" stroke-linejoin="round"`;
const CX = 540, CY = 300, R = 205;

function eye(x, y, mode) {
  // Stil wie Vorlage: volle schwarze Augen, leicht abgewandelt mit kleinem Glanzpunkt
  const dot = (dx = 0, dy = 0, rx = 25, ry = 33) => `<ellipse cx="${x + dx}" cy="${y + dy}" rx="${rx}" ry="${ry}" fill="${K}"/><circle cx="${x + dx + rx * .35}" cy="${y + dy - ry * .4}" r="${rx * .28}" fill="#fff"/>`;
  switch (mode) {
    case 'up': return dot(0, -14, 24, 31);
    case 'upleft': return dot(-12, -12, 24, 31);
    case 'big': return dot(0, 0, 30, 40);
    case 'side': return dot(14, 4);
    case 'half': return `<path d="M${x - 26} ${y} L${x + 26} ${y} Q${x + 26} ${y + 34} ${x} ${y + 34} Q${x - 26} ${y + 34} ${x - 26} ${y} Z" fill="${K}"/><path d="M${x - 34} ${y - 2} L${x + 34} ${y - 2}" ${S}/>`;
    case 'closed': return `<path d="M${x - 32} ${y + 6} Q${x} ${y - 28} ${x + 32} ${y + 6}" fill="none" ${S}/>`;
    case 'dollar': return `<text x="${x}" y="${y + 26}" text-anchor="middle" font-family="AN" font-size="84" fill="#2fb34a" stroke="${K}" stroke-width="5" paint-order="stroke">€</text>`;
    case 'none': return '';
    default: return dot(0, 4);
  }
}
const brow = (pts) => pts.map(p => `<path d="${p}" ${S}/>`).join('');
const MOUTH = {
  grin: `<path d="M440 370 Q540 470 640 370 Z" fill="#fff" ${S}/><path d="M452 380 L628 380" stroke="${K}" stroke-width="6"/>`,
  smirk: `<path d="M470 395 Q560 420 625 365" fill="none" ${S}/>`,
  smile: `<path d="M465 380 Q540 440 615 380" fill="none" ${S}/>`,
  flat: `<path d="M490 400 L590 400" ${S}/>`,
  frown: `<path d="M475 420 Q540 365 605 420" fill="none" ${S}/>`,
  o: `<ellipse cx="540" cy="410" rx="38" ry="50" fill="${K}"/>`,
  scream: `<path d="M470 370 Q540 350 610 370 Q620 470 540 480 Q460 470 470 370 Z" fill="${K}" ${S}/><path d="M500 455 Q540 430 580 455" fill="#e84a5f" stroke="none"/>`,
  wavy: `<path d="M470 410 q17 -18 35 0 t35 0 t35 0 t35 0" fill="none" ${S}/>`,
};
function head(eyes, mouth, brows = [], extra = '', tilt = 0) {
  return `<g transform="rotate(${tilt} ${CX} 600)">
  <path d="M528 98 q12 -52 58 -48" fill="none" ${S}/>
  <circle cx="${CX}" cy="${CY}" r="${R}" fill="#fff" ${S}/>
  ${eye(478, 272, eyes[0])}${eye(602, 272, eyes[1] || eyes[0])}${brow(brows)}${MOUTH[mouth]}${extra}</g>`;
}
const neck = `<path d="M540 505 L540 1000" ${S}/>`;
const arm = d => `<path d="${d}" fill="none" ${S}/>`;
// Hände
const fist = (x, y, r = 40) => `<circle cx="${x}" cy="${y}" r="${r}" fill="#fff" ${S}/>`;
function thumbUp(x, y, rot = 0) {
  return `<g transform="rotate(${rot} ${x} ${y})"><path d="M${x - 40} ${y - 14} q-12 -70 16 -80 q26 -6 26 32 l0 44" fill="#fff" ${S}/>
  <rect x="${x - 50}" y="${y - 20}" width="100" height="86" rx="30" fill="#fff" ${S}/>
  <path d="M${x - 14} ${y + 6} l46 0 M${x - 14} ${y + 36} l46 0" stroke="${K}" stroke-width="9" stroke-linecap="round"/></g>`;
}
function pointUp(x, y, rot = 0) {
  return `<g transform="rotate(${rot} ${x} ${y})"><rect x="${x - 15}" y="${y - 105}" width="30" height="90" rx="15" fill="#fff" ${S}/>${fist(x, y, 42)}</g>`;
}
function pointYou(x, y) { // Finger zeigt auf den Zuschauer (Verkürzung)
  return `${fist(x, y, 46)}<circle cx="${x - 8}" cy="${y - 8}" r="20" fill="#fff" ${S}/>`;
}
function palm(x, y, rot = 0) {
  return `<g transform="rotate(${rot} ${x} ${y})"><circle cx="${x}" cy="${y}" r="40" fill="#fff" ${S}/>` +
    [-56, -22, 10, 42].map(a => `<path d="M${x + Math.sin(a * Math.PI / 180) * 34} ${y - Math.cos(a * Math.PI / 180) * 34} l${Math.sin(a * Math.PI / 180) * 36} ${-Math.cos(a * Math.PI / 180) * 36}" ${S}/>`).join('') + `</g>`;
}
const sweat = (x, y) => `<path d="M${x} ${y} q-18 30 0 40 q18 -10 0 -40 Z" fill="#7fd1ff" stroke="${K}" stroke-width="6"/>`;

const POSES = {
  // zeigt auf dich, frech grinsen
  duda: () => neck + arm('M540 640 Q760 640 790 560') + pointYou(800, 545) +
    head(['', ''], 'smirk', ['M420 195 L515 215', 'M560 210 L660 190']),
  // Daumen hoch, breites Grinsen
  daumen: () => neck + arm('M540 640 Q780 650 820 540') + thumbUp(830, 520, 8) +
    head(['big', 'big'], 'grin'),
  // nachdenken, Hand am Kinn, Blick oben links
  denken: () => neck + arm('M540 650 Q700 640 650 520') + fist(640, 505, 40) +
    head(['upleft', 'upleft'], 'flat', ['M425 195 L515 185', 'M565 180 L655 200'], '', -4),
  // schaut hoch, Zeigefinger hoch
  oben: () => neck + arm('M540 650 Q800 620 830 430') + pointUp(835, 420, 6) +
    head(['up', 'up'], 'smile', [], '', 3),
  // genervt, Daumen runter
  runter: () => neck + arm('M540 640 Q790 640 820 600') + thumbUp(830, 610, 180) +
    head(['half', 'half'], 'frown', ['M420 215 L515 230', 'M565 230 L660 215']),
  // Schock, Hände am Kopf
  schock: () => neck + arm('M540 650 Q260 600 300 330') + palm(300, 300, -25) + arm('M540 650 Q820 600 780 330') + palm(780, 300, 25) +
    head(['big', 'big'], 'o', ['M420 175 L510 160', 'M570 160 L660 175']),
  // Panik mit Schweißtropfen
  panik: () => neck + arm('M540 650 Q250 560 330 200') + palm(335, 180, -15) + arm('M540 650 Q830 560 750 200') + palm(745, 180, 15) +
    head(['big', 'big'], 'scream', ['M420 165 L510 185', 'M570 185 L660 165'], sweat(720, 220) + sweat(360, 250)),
  // Schulterzucken, weiß nicht
  zucken: () => neck + arm('M540 650 L300 640 L250 560') + palm(245, 540, -20) + arm('M540 650 L780 640 L830 560') + palm(835, 540, 20) +
    head(['side', 'side'], 'wavy', ['M425 205 L515 190', 'M565 190 L655 205'], '', -3),
  // lacht
  lachen: () => neck + arm('M540 650 Q800 650 820 560') + fist(820, 545) +
    head(['closed', 'closed'], 'grin', [], '', 4),
  // Geld-Augen
  geld: () => neck + arm('M540 650 Q790 640 810 540') + thumbUp(820, 520, 8) +
    head(['dollar', 'dollar'], 'grin'),
  // cool mit Sonnenbrille
  cool: () => neck + arm('M540 650 Q790 650 810 560') + thumbUp(820, 540, 8) +
    head(['none', 'none'], 'smirk', [], `<path d="M400 230 L680 230 L665 300 L585 300 L560 255 L520 255 L495 300 L415 300 Z" fill="${K}" ${S}/>`),
};
// 'none' Augen
const _eye = eye;
module.exports = { POSES, head, MOUTH };
