// Figur v5: saubere Silhouette + deutliche Hände (eingerollte Finger, Daumen, Fingernägel-freie Cartoon-Hände)
// + Sprech-Münder (mund0 = Pose-Mund, 1..3 = offen klein/mittel/groß).
const { head, MOUTH } = require('./figur2.js');
const K = '#111', OW = 16;
MOUTH.t1 = `<path d="M495 392 Q540 375 585 392 Q570 425 540 428 Q510 425 495 392 Z" fill="${K}" stroke="${K}" stroke-width="10" stroke-linejoin="round"/>`;
MOUTH.t2 = `<path d="M478 380 Q540 362 602 380 Q592 450 540 456 Q488 450 478 380 Z" fill="${K}" stroke="${K}" stroke-width="10" stroke-linejoin="round"/><path d="M505 440 Q540 418 575 440 Q560 452 540 453 Q520 452 505 440 Z" fill="#e8576b"/>`;
MOUTH.t3 = `<path d="M465 372 Q540 350 615 372 Q610 478 540 486 Q470 478 465 372 Z" fill="${K}" stroke="${K}" stroke-width="10" stroke-linejoin="round"/><path d="M478 378 Q540 362 602 378 L598 395 Q540 384 482 395 Z" fill="#fff"/><path d="M500 466 Q540 438 580 466 Q562 482 540 483 Q518 482 500 466 Z" fill="#e8576b"/>`;

const cap = (x1, y1, x2, y2, w) => ({
  o: `<path d="M${x1} ${y1} L${x2} ${y2}" stroke="${K}" stroke-width="${w + OW}" stroke-linecap="round"/>`,
  f: `<path d="M${x1} ${y1} L${x2} ${y2}" stroke="#fff" stroke-width="${w}" stroke-linecap="round"/>`,
});
const T = (d, w = 62) => ({ o: `<path d="${d}" fill="none" stroke="${K}" stroke-width="${w + OW}" stroke-linecap="round" stroke-linejoin="round"/>`, f: `<path d="${d}" fill="none" stroke="#fff" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>` });
const SH = (el) => ({ o: el.replace('/>', ` fill="${K}" stroke="${K}" stroke-width="${OW}" stroke-linejoin="round"/>`), f: el.replace('/>', ` fill="#fff" stroke="none"/>`) });
// einzeln umrandetes Teil (liegt sichtbar vorne, z. B. eingerollter Finger)
const solo = (x1, y1, x2, y2, w) => `<path d="M${x1} ${y1} L${x2} ${y2}" stroke="${K}" stroke-width="${w + 12}" stroke-linecap="round"/><path d="M${x1} ${y1} L${x2} ${y2}" stroke="#fff" stroke-width="${w}" stroke-linecap="round"/>`;
const torso = SH(`<path d="M432 560 Q360 780 330 1010 L750 1010 Q720 780 648 560 Z"/>`);

// Hände in lokalen Koordinaten (Handmitte = 0,0; Finger zeigen nach oben). tf = Platzierung.
const hand = (x, y, r, s, parts, det) => ({ tf: `translate(${x} ${y}) rotate(${r}) scale(${s})`, parts, det });
// Zeigefinger ausgestreckt, Rest eingerollt, Daumen drüber
const pointH = (x, y, r = 0, s = 1.15) => hand(x, y, r, s,
  [cap(-22, -30, -22, -150, 32), SH(`<rect x="-46" y="-44" width="92" height="96" rx="34"/>`)],
  solo(-4, -22, 40, -22, 26) + solo(-4, 6, 40, 6, 26) + solo(-4, 33, 36, 33, 24) + solo(-44, 34, -10, 4, 26));
// Daumen hoch: Faust mit 4 eingerollten Fingern, Daumen nach oben
const thumbH = (x, y, r = 0, s = 1.15) => hand(x, y, r, s,
  [cap(-26, -30, -26, -128, 36), SH(`<rect x="-48" y="-46" width="96" height="104" rx="34"/>`)],
  solo(-6, -30, 44, -30, 24) + solo(-6, -4, 44, -4, 24) + solo(-6, 22, 44, 22, 24) + solo(-6, 46, 38, 46, 22));
// offene Hand: 4 Finger + Daumen gespreizt
const palmH = (x, y, r = 0, s = 1.1) => hand(x, y, r, s,
  [cap(-30, -30, -44, -112, 26), cap(-8, -36, -10, -128, 26), cap(14, -34, 22, -122, 26), cap(34, -24, 52, -96, 24), cap(-40, 10, -92, -24, 26), SH(`<ellipse cx="0" cy="6" rx="48" ry="50"/>`)],
  `<path d="M-20 -40 L-20 -24 M2 -44 L3 -28 M24 -38 L22 -24" stroke="${K}" stroke-width="6" stroke-linecap="round"/>`);
// Faust
const fistH = (x, y, r = 0, s = 1.1) => hand(x, y, r, s,
  [SH(`<rect x="-48" y="-44" width="96" height="92" rx="34"/>`)],
  solo(-30, -24, 32, -24, 24) + solo(-30, 2, 32, 2, 24) + solo(-30, 28, 28, 28, 22) + solo(-46, 20, -14, -6, 24));
// zeigt auf DICH: Zeigefinger kommt schräg nach vorne-unten auf den Zuschauer zu
const youH = (x, y) => hand(x, y, -140, 1.3,
  [cap(-22, -30, -22, -118, 40), SH(`<rect x="-46" y="-44" width="92" height="96" rx="34"/>`)],
  solo(-4, -22, 40, -22, 26) + solo(-4, 6, 40, 6, 26) + solo(-4, 33, 36, 33, 24) + solo(-44, 34, -10, 4, 26) + `<ellipse cx="-22" cy="-122" rx="14" ry="10" fill="none" stroke="${K}" stroke-width="5"/>`);

function pose(arms, hands, face, front = []) {
  const all = [torso, ...arms];
  const sil = (k) => all.map(p => p[k]).join('') + hands.map(h => `<g transform="${h.tf}">${h.parts.map(p => p[k]).join('')}</g>`).join('');
  const det = hands.map(h => `<g transform="${h.tf}">${h.det}</g>`).join('');
  const fr = front.map(h => h.tf !== undefined ? `<g transform="${h.tf}">${h.parts.map(p => p.o).join('')}${h.parts.map(p => p.f).join('')}${h.det}</g>` : h.o + h.f).join('');
  return sil('o') + sil('f') + det + face + fr;
}
const armDown = T('M455 640 Q410 760 395 1010');
const hipL = T('M452 650 L318 770 L405 880');
const sunglasses = `<path d="M400 230 L680 230 L665 300 L585 300 L560 255 L520 255 L495 300 L415 300 Z" fill="${K}" stroke="${K}" stroke-width="10" stroke-linejoin="round"/>`;
const sweat = (x, y) => `<path d="M${x} ${y} q-18 30 0 40 q18 -10 0 -40 Z" fill="#7fd1ff" stroke="${K}" stroke-width="6"/>`;
const H = (e, m, b = [], x = '', tilt = 0) => `<g transform="translate(0 80)">${head(e, m, b, x, tilt)}</g>`;

// Jede Pose: f(m) mit m = Mundform (null = Pose-Mund)
const P = {
  duda: m => pose([hipL, T('M625 640 Q770 700 790 630')], [], H(['', ''], m || 'smirk', ['M420 195 L515 215', 'M560 210 L660 190']), [youH(800, 600)]),
  daumen: m => pose([armDown, T('M625 640 Q800 690 830 540')], [thumbH(835, 500, 6)], H(['big', 'big'], m || 'grin')),
  denken: m => pose([T('M625 650 Q770 770 668 660')], [fistH(650, 615, -12)], H(['upleft', 'upleft'], m || 'flat', ['M425 195 L515 185', 'M565 180 L655 200'], '', -4),
    [T('M455 650 Q400 830 520 840 L630 815'), fistH(648, 812, 90, 1.0)]),
  oben: m => pose([armDown, T('M625 640 Q790 580 815 330')], [pointH(818, 290, 4)], H(['up', 'up'], m || 'flat', [], '', 3)),
  runter: m => pose([armDown, T('M625 650 Q790 700 815 690')], [thumbH(830, 720, 180)], H(['half', 'half'], m || 'frown', ['M420 215 L515 230', 'M565 230 L660 215'])),
  schock: m => pose([T('M455 640 Q300 600 300 450'), T('M625 640 Q780 600 780 450')], [], H(['big', 'big'], 'o', ['M420 175 L510 160', 'M570 160 L660 175']), [palmH(300, 410, -20), palmH(780, 410, 20)]),
  panik: m => pose([T('M455 640 Q260 560 320 280'), T('M625 640 Q820 560 760 280')], [], H(['big', 'big'], 'scream', ['M420 165 L510 185', 'M570 185 L660 165'], sweat(720, 220) + sweat(360, 250)), [palmH(330, 240, -15), palmH(750, 240, 15)]),
  zucken: m => pose([T('M455 640 Q300 740 275 625'), T('M625 640 Q780 740 805 625')], [palmH(268, 585, -25), palmH(812, 585, 25)], H(['side', 'side'], m || 'wavy', ['M425 205 L515 190', 'M565 190 L655 205'], '', -3)),
  lachen: m => pose([armDown], [], H(['closed', 'closed'], m || 'grin', [], '', 4), [T('M625 640 Q720 760 640 820'), fistH(630, 820)]),
  geld: m => pose([hipL, T('M625 640 Q800 690 830 540')], [thumbH(835, 500, 6)], H(['dollar', 'dollar'], m || 'grin')),
  cool: m => pose([hipL, T('M625 640 Q800 690 830 540')], [thumbH(835, 500, 6)], H(['none', 'none'], m || 'smirk', [], sunglasses)),
};
// Posen, bei denen der Mund beim Sprechen NICHT wechselt (Ausdruck ist der Mund)
const FIXED = new Set(['schock', 'panik']);
const POSES = Object.fromEntries(Object.keys(P).map(k => [k, () => P[k](null)]));
module.exports = { POSES, P, FIXED };
