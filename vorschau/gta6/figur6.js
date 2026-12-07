// Figur v5: saubere Silhouette + deutliche Hände (eingerollte Finger, Daumen, Fingernägel-freie Cartoon-Hände)
// + Sprech-Münder (mund0 = Pose-Mund, 1..3 = offen klein/mittel/groß).
const { head, MOUTH } = require('./figur2.js');
const K = '#111', OW = 16;
MOUTH.t1 = `<path d="M495 392 Q540 375 585 392 Q570 425 540 428 Q510 425 495 392 Z" fill="${K}" stroke="${K}" stroke-width="10" stroke-linejoin="round"/>`;
MOUTH.t2 = `<path d="M478 380 Q540 362 602 380 Q592 450 540 456 Q488 450 478 380 Z" fill="${K}" stroke="${K}" stroke-width="10" stroke-linejoin="round"/><path d="M505 440 Q540 418 575 440 Q560 452 540 453 Q520 452 505 440 Z" fill="#e8576b"/>`;
MOUTH.t3 = `<path d="M465 372 Q540 350 615 372 Q610 478 540 486 Q470 478 465 372 Z" fill="${K}" stroke="${K}" stroke-width="10" stroke-linejoin="round"/><path d="M478 378 Q540 362 602 378 L598 395 Q540 384 482 395 Z" fill="#fff"/><path d="M500 466 Q540 438 580 466 Q562 482 540 483 Q518 482 500 466 Z" fill="#e8576b"/>`;


// Sprech-Mundformen nach Lauten (Viseme)
const VIS = {
  A: `<path d="M468 374 Q540 358 612 374 Q606 478 540 486 Q474 478 468 374 Z" fill="${K}" stroke="${K}" stroke-width="10" stroke-linejoin="round"/><path d="M480 378 Q540 365 600 378 L597 394 Q540 384 483 394 Z" fill="#fff"/><path d="M500 468 Q540 440 580 468 Q562 482 540 483 Q518 482 500 468 Z" fill="#e8576b"/>`,
  E: `<path d="M458 380 Q540 366 622 380 Q604 446 540 450 Q476 446 458 380 Z" fill="${K}" stroke="${K}" stroke-width="10" stroke-linejoin="round"/><path d="M472 383 Q540 372 608 383 L604 398 Q540 389 476 398 Z" fill="#fff"/><path d="M505 438 Q540 420 575 438 Q558 448 540 448 Q522 448 505 438 Z" fill="#e8576b"/>`,
  I: `<path d="M466 386 Q540 376 614 386 Q598 422 540 424 Q482 422 466 386 Z" fill="${K}" stroke="${K}" stroke-width="10" stroke-linejoin="round"/><path d="M476 388 Q540 380 604 388 L600 403 Q540 396 480 403 Z" fill="#fff"/><path d="M484 418 Q540 410 596 418 L592 406 Q540 401 488 406 Z" fill="#fff"/>`,
  O: `<ellipse cx="540" cy="414" rx="38" ry="46" fill="${K}" stroke="${K}" stroke-width="10"/><path d="M516 444 Q540 428 564 444 Q552 456 540 456 Q528 456 516 444 Z" fill="#e8576b"/>`,
  U: `<ellipse cx="540" cy="414" rx="26" ry="30" fill="${K}" stroke="${K}" stroke-width="10"/><path d="M526 432 Q540 424 554 432 Q547 440 540 440 Q533 440 526 432 Z" fill="#e8576b"/>`,
  F: `<path d="M478 392 Q540 378 602 392 Q586 416 540 418 Q494 416 478 392 Z" fill="${K}" stroke="${K}" stroke-width="10" stroke-linejoin="round"/><path d="M486 393 Q540 383 594 393 L590 408 Q540 400 490 408 Z" fill="#fff"/><path d="M490 414 Q540 400 590 414" fill="none" stroke="${K}" stroke-width="11" stroke-linecap="round"/>`,
  M: `<path d="M478 400 Q540 410 602 400" fill="none" stroke="${K}" stroke-width="15" stroke-linecap="round"/><path d="M515 420 Q540 426 565 420" fill="none" stroke="${K}" stroke-width="6" stroke-linecap="round"/>`,
};
VIS.C = `<path d="M490 392 Q540 380 590 392 Q578 422 540 425 Q502 422 490 392 Z" fill="${K}" stroke="${K}" stroke-width="10" stroke-linejoin="round"/><path d="M498 394 Q540 386 582 394 L579 404 Q540 398 501 404 Z" fill="#fff"/>`;
for (const k in VIS) MOUTH['v' + k] = VIS[k];
const cap = (x1, y1, x2, y2, w) => ({
  o: `<path d="M${x1} ${y1} L${x2} ${y2}" stroke="${K}" stroke-width="${w + OW}" stroke-linecap="round"/>`,
  f: `<path d="M${x1} ${y1} L${x2} ${y2}" stroke="#fff" stroke-width="${w}" stroke-linecap="round"/>`,
});
const T = (d, w = 62) => ({ o: `<path d="${d}" fill="none" stroke="${K}" stroke-width="${w + OW}" stroke-linecap="round" stroke-linejoin="round"/>`, f: `<path d="${d}" fill="none" stroke="#fff" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>` });
const SH = (el) => ({ o: el.replace('/>', ` fill="${K}" stroke="${K}" stroke-width="${OW}" stroke-linejoin="round"/>`), f: el.replace('/>', ` fill="#fff" stroke="none"/>`) });
// einzeln umrandetes Teil (liegt sichtbar vorne, z. B. eingerollter Finger)
const solo = (x1, y1, x2, y2, w) => `<path d="M${x1} ${y1} L${x2} ${y2}" stroke="${K}" stroke-width="${w + 12}" stroke-linecap="round"/><path d="M${x1} ${y1} L${x2} ${y2}" stroke="#fff" stroke-width="${w}" stroke-linecap="round"/>`;
// männlicher Oberkörper: breite runde Schultern, kurzer Hals, V-Form zur Taille
const torso = SH(`<path d="M478 560 L478 598 Q430 612 385 622 Q318 640 312 720 Q314 790 345 850 Q380 930 392 1010 L688 1010 Q700 930 735 850 Q766 790 768 720 Q762 640 695 622 Q650 612 602 598 L602 560 Z"/>`);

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
// zeigt auf DICH: Finger kommt frontal auf den Zuschauer zu (Faust + runde Fingerkuppe mit Nagel)
const youH = (x, y) => hand(x, y, -8, 1.2,
  [SH(`<rect x="-52" y="-46" width="104" height="98" rx="38"/>`)],
  solo(-2, 4, 40, 4, 24) + solo(-2, 30, 36, 30, 22) + `<circle cx="-14" cy="-14" r="36" fill="#fff" stroke="${K}" stroke-width="8"/><path d="M-30 -30 Q-14 -40 2 -30 Q2 -14 -14 -12 Q-30 -14 -30 -30 Z" fill="none" stroke="${K}" stroke-width="5"/>`);

function pose(arms, hands, face, front = []) {
  const all = [torso, ...arms];
  const sil = (k) => all.map(p => p[k]).join('') + hands.map(h => `<g transform="${h.tf}">${h.parts.map(p => p[k]).join('')}</g>`).join('');
  const det = hands.map(h => `<g transform="${h.tf}">${h.det}</g>`).join('');
  const fr = front.map(h => h.tf !== undefined ? `<g transform="${h.tf}">${h.parts.map(p => p.o).join('')}${h.parts.map(p => p.f).join('')}${h.det}</g>` : h.o + h.f).join('');
  return sil('o') + sil('f') + det + face + fr;
}
const armDown = T('M352 700 Q316 850 322 1010');
const hipL = T('M350 700 L248 820 L372 905');
const R0 = 'M725 700';
const sunglasses = `<path d="M400 230 L680 230 L665 300 L585 300 L560 255 L520 255 L495 300 L415 300 Z" fill="${K}" stroke="${K}" stroke-width="10" stroke-linejoin="round"/>`;
const sweat = (x, y) => `<path d="M${x} ${y} q-18 30 0 40 q18 -10 0 -40 Z" fill="#7fd1ff" stroke="${K}" stroke-width="6"/>`;
const H = (e, m, b = [], x = '', tilt = 0) => `<g transform="translate(0 80)">${head(e, m, b, x, tilt)}</g>`;

// Jede Pose: f(m) mit m = Mundform (null = Pose-Mund)
const P = {
  duda: m => pose([hipL, T('M725 700 Q810 720 800 640')], [], H(['', ''], m || 'smirk', ['M420 195 L515 215', 'M560 210 L660 190']), [youH(800, 600)]),
  daumen: m => pose([armDown, T('M725 700 Q850 700 852 545')], [thumbH(855, 500, 6)], H(['big', 'big'], m || 'grin')),
  // Denker: rechte Hand (Faust) am Kinn, Ellbogen ruht auf dem linken Arm, der quer vor dem Bauch liegt
  denken: m => pose([], [], H(['upleft', 'upleft'], m || 'flat', ['M425 195 L515 185', 'M565 180 L655 200'], '', -4),
    [T('M352 700 Q318 860 420 905 L700 915'), fistH(712, 912, 90, 1.0), T('M728 700 Q772 820 712 880 L612 668'), fistH(600, 628, 160, 1.05)]),
  oben: m => pose([armDown, T('M725 700 Q830 600 832 335')], [pointH(835, 290, 4)], H(['up', 'up'], m || 'flat', [], '', 3)),
  runter: m => pose([armDown, T('M725 700 Q850 760 838 700')], [thumbH(845, 735, 180)], H(['half', 'half'], m || 'frown', ['M420 215 L515 230', 'M565 230 L660 215'])),
  schock: m => pose([T('M355 700 Q260 640 290 455'), T('M725 700 Q820 640 790 455')], [], H(['big', 'big'], m || 'o', ['M420 175 L510 160', 'M570 160 L660 175']), [palmH(290, 410, -20), palmH(790, 410, 20)]),
  panik: m => pose([T('M355 700 Q230 580 320 285'), T('M725 700 Q850 580 760 285')], [], H(['big', 'big'], 'scream', ['M420 165 L510 185', 'M570 185 L660 165'], sweat(720, 220) + sweat(360, 250)), [palmH(330, 240, -15), palmH(750, 240, 15)]),
  zucken: m => pose([T('M355 700 Q250 800 250 640'), T('M725 700 Q830 800 830 640')], [palmH(245, 600, -25), palmH(835, 600, 25)], H(['side', 'side'], m || 'wavy', ['M425 205 L515 190', 'M565 190 L655 205'], '', -3)),
  lachen: m => pose([armDown], [], H(['closed', 'closed'], m || 'grin', [], '', 4), [T('M725 700 Q790 820 640 845'), fistH(630, 845)]),
  geld: m => pose([hipL, T('M725 700 Q850 700 852 545')], [thumbH(855, 500, 6)], H(['dollar', 'dollar'], m || 'grin')),
  cool: m => pose([hipL, T('M725 700 Q850 700 852 545')], [thumbH(855, 500, 6)], H(['none', 'none'], m || 'smirk', [], sunglasses)),
};
// Posen, bei denen der Mund beim Sprechen NICHT wechselt (Ausdruck ist der Mund)
const FIXED = new Set(['panik']);
const POSES = Object.fromEntries(Object.keys(P).map(k => [k, () => P[k](null)]));
module.exports = { POSES, P, FIXED };
