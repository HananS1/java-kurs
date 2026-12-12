// Figur v5: saubere Silhouette + deutliche Hände (eingerollte Finger, Daumen, Fingernägel-freie Cartoon-Hände)
// + Sprech-Münder (mund0 = Pose-Mund, 1..3 = offen klein/mittel/groß).
const { head, MOUTH } = require('./figur2.js');
const K = '#111', OW = 16;
MOUTH.t1 = `<path d="M495 392 Q540 375 585 392 Q570 425 540 428 Q510 425 495 392 Z" fill="${K}" stroke="${K}" stroke-width="10" stroke-linejoin="round"/>`;
MOUTH.t2 = `<path d="M478 380 Q540 362 602 380 Q592 450 540 456 Q488 450 478 380 Z" fill="${K}" stroke="${K}" stroke-width="10" stroke-linejoin="round"/><path d="M505 440 Q540 418 575 440 Q560 452 540 453 Q520 452 505 440 Z" fill="#e8576b"/>`;
MOUTH.t3 = `<path d="M465 372 Q540 350 615 372 Q610 478 540 486 Q470 478 465 372 Z" fill="${K}" stroke="${K}" stroke-width="10" stroke-linejoin="round"/><path d="M478 378 Q540 362 602 378 L598 395 Q540 384 482 395 Z" fill="#fff"/><path d="M500 466 Q540 438 580 466 Q562 482 540 483 Q518 482 500 466 Z" fill="#e8576b"/>`;


// Sprech-Mundformen nach Lauten (Viseme)
const VIS = {
  A: `<path d="M468 374 Q540 358 612 374 Q606 478 540 486 Q474 478 468 374 Z" fill="${K}" stroke="${K}" stroke-width="10" stroke-linejoin="round"/><path d="M500 468 Q540 440 580 468 Q562 482 540 483 Q518 482 500 468 Z" fill="#e8576b"/>`,
  E: `<path d="M458 380 Q540 366 622 380 Q604 446 540 450 Q476 446 458 380 Z" fill="${K}" stroke="${K}" stroke-width="10" stroke-linejoin="round"/><path d="M505 438 Q540 420 575 438 Q558 448 540 448 Q522 448 505 438 Z" fill="#e8576b"/>`,
  I: `<path d="M466 386 Q540 376 614 386 Q598 422 540 424 Q482 422 466 386 Z" fill="${K}" stroke="${K}" stroke-width="10" stroke-linejoin="round"/>`,
  O: `<ellipse cx="540" cy="414" rx="38" ry="46" fill="${K}" stroke="${K}" stroke-width="10"/><path d="M516 444 Q540 428 564 444 Q552 456 540 456 Q528 456 516 444 Z" fill="#e8576b"/>`,
  U: `<ellipse cx="540" cy="414" rx="26" ry="30" fill="${K}" stroke="${K}" stroke-width="10"/><path d="M526 432 Q540 424 554 432 Q547 440 540 440 Q533 440 526 432 Z" fill="#e8576b"/>`,
  F: `<path d="M478 392 Q540 378 602 392 Q586 416 540 418 Q494 416 478 392 Z" fill="${K}" stroke="${K}" stroke-width="10" stroke-linejoin="round"/><path d="M490 414 Q540 400 590 414" fill="none" stroke="${K}" stroke-width="11" stroke-linecap="round"/>`,
  M: `<path d="M478 400 Q540 410 602 400" fill="none" stroke="${K}" stroke-width="15" stroke-linecap="round"/><path d="M515 420 Q540 426 565 420" fill="none" stroke="${K}" stroke-width="6" stroke-linecap="round"/>`,
};
VIS.C = `<path d="M490 392 Q540 380 590 392 Q578 422 540 425 Q502 422 490 392 Z" fill="${K}" stroke="${K}" stroke-width="10" stroke-linejoin="round"/>`;
for (const k in VIS) MOUTH['v' + k] = VIS[k];
const cap = (x1, y1, x2, y2, w) => ({
  o: `<path d="M${x1} ${y1} L${x2} ${y2}" stroke="${K}" stroke-width="${w + OW}" stroke-linecap="round"/>`,
  f: `<path d="M${x1} ${y1} L${x2} ${y2}" stroke="#fff" stroke-width="${w}" stroke-linecap="round"/>`,
});
const T = (d, w = 62) => ({ o: `<path d="${d}" fill="none" stroke="${K}" stroke-width="${w + OW}" stroke-linecap="round" stroke-linejoin="round"/>`, f: `<path d="${d}" fill="none" stroke="#fff" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>` });
const SH = (el) => ({ o: el.replace('/>', ` fill="${K}" stroke="${K}" stroke-width="${OW}" stroke-linejoin="round"/>`), f: el.replace('/>', ` fill="#fff" stroke="none"/>`) });
// einzeln umrandetes Teil (liegt sichtbar vorne, z. B. eingerollter Finger)
const solo = (x1, y1, x2, y2, w) => `<path d="M${x1} ${y1} L${x2} ${y2}" stroke="${K}" stroke-width="${w + 12}" stroke-linecap="round"/><path d="M${x1} ${y1} L${x2} ${y2}" stroke="#fff" stroke-width="${w}" stroke-linecap="round"/>`;
// Figur v7 "Ballon": runder, weicher Körper, Arme als glatte Schläuche, Hände als runde Fäustlinge – keine Finger- oder Gelenkstriche.
const torso = SH(`<path d="M470 560 Q392 580 378 650 Q362 730 372 830 Q382 930 398 1010 L682 1010 Q698 930 708 830 Q718 730 702 650 Q688 580 610 560 Z"/>`);
// Comic-Hände (Micky-Maus-Stil): runde Handfläche, dicke runde Finger, Daumen. Nur zwischen den Fingern Linien, sonst glatt.
const fg = (x1, y1, x2, y2, w = 34) => solo(x1, y1, x2, y2, w);
const pal = (rx = 50, ry = 48, cy = 0) => SH(`<ellipse cx="0" cy="${cy}" rx="${rx}" ry="${ry}"/>`);
// back = hinter Arm/Hand, parts = verschmilzt mit dem Arm, top = vorne
const hand = (x, y, r, s, parts, back = '', top = '', mir = false) => ({ tf: `translate(${x} ${y}) rotate(${r}) scale(${(mir ? -1 : 1) * s * 1.4} ${s * 1.4})`, parts, back, top });
// Faust von vorne: Knöchel oben, Daumen quer davor
const ball = (x, y, r = 0, s = 1) => hand(x, y, r, s, [pal(52, 50)], '',
  fg(-31, -34, -31, -12, 26) + fg(-10, -38, -10, -14, 26) + fg(11, -38, 11, -14, 26) + fg(31, -34, 31, -12, 26) + fg(-34, 16, 10, 8, 28));
// Zeigefinger nach oben, Daumen hält die anderen Finger
const pointH = (x, y, r = 0, s = 1) => hand(x, y, r, s, [pal(48, 46)], fg(-6, -20, -6, -96, 34),
  fg(10, -28, 34, -24, 24) + fg(10, -8, 36, -4, 24) + fg(-40, 4, 4, -6, 26), x < 540);
// Daumen hoch: Faust seitlich, eingerollte Finger als Röllchen, Daumen nach oben
const thumbH = (x, y, r = 0, s = 1) => hand(x, y, r, s, [pal(48, 50, 6)], fg(-16, -22, -20, -90, 36),
  fg(-6, -22, 38, -22, 26) + fg(-6, 2, 40, 2, 26) + fg(-6, 26, 36, 26, 26), x < 540);
// offene Hand: vier Finger gespreizt, Daumen innen
const palmH = (x, y, r = 0, s = 1) => {
  const m = x < 540;
  return hand(x, y, r, s, [pal(52, 50)], fg(-34, -24, -50, -82) + fg(-12, -32, -16, -100) + fg(12, -32, 16, -100) + fg(34, -24, 50, -84),
    fg(34, 6, 66, -26, 36), m);
};
const fistH = ball, youH = (x, y) => ball(x, y, 0, 1.15);
function pose(arms, hands, face, front = []) {
  const all = [torso, ...arms];
  const sil = (k) => all.map(p => p[k]).join('') + hands.map(h => `<g transform="${h.tf}">${h.parts.map(p => p[k]).join('')}</g>`).join('');
  const bk = hands.map(h => h.back ? `<g transform="${h.tf}">${h.back}</g>` : '').join('');
  const tp = hands.map(h => h.top ? `<g transform="${h.tf}">${h.top}</g>` : '').join('');
  const fr = front.map(h => h.tf !== undefined ? `${h.back ? `<g transform="${h.tf}">${h.back}</g>` : ''}<g transform="${h.tf}">${h.parts.map(p => p.o).join('')}${h.parts.map(p => p.f).join('')}${h.top || ''}</g>` : h.o + h.f).join('');
  return bk + sil('o') + sil('f') + face + tp + fr;
}
const L0 = 'M405 670', R0 = 'M675 670';
const armDown = T(L0 + ' Q352 840 358 1010', 84);
const armDownR = T(R0 + ' Q728 840 722 1010', 84);
const hipL = T(L0 + ' Q322 760 338 830 Q350 882 410 872', 84);
const sunglasses = `<path d="M400 230 L680 230 L665 300 L585 300 L560 255 L520 255 L495 300 L415 300 Z" fill="${K}" stroke="${K}" stroke-width="10" stroke-linejoin="round"/>`;
const sweat = (x, y) => `<path d="M${x} ${y} q-18 30 0 40 q18 -10 0 -40 Z" fill="#7fd1ff" stroke="${K}" stroke-width="6"/>`;
const H = (e, m, b = [], x = '', tilt = 0) => `<g transform="translate(0 80)">${head(e, m, b, x, tilt)}</g>`;
const P = {
  // wie im Vorbild: Arme verschränkt, Blick nach oben, offenes Lächeln
  arme: m => pose([], [], H(['up', 'up'], m || 'grin', [], '', 2), [T(L0 + ' Q345 770 455 795 L665 790', 84), T(R0 + ' Q740 790 640 828 L425 838', 84)]),
  duda: m => pose([hipL, T(R0 + ' Q790 700 790 630', 84)], [], H(['', ''], m || 'smirk', ['M420 195 L515 215', 'M560 210 L660 190']), [youH(790, 600)]),
  daumen: m => pose([armDown, T(R0 + ' Q820 690 832 560', 84)], [thumbH(836, 512, 6)], H(['big', 'big'], m || 'grin')),
  denken: m => pose([], [], H(['upleft', 'upleft'], m || 'flat', ['M425 195 L515 185', 'M565 180 L655 200'], '', -4),
    [T(L0 + ' Q365 860 450 900 L690 905', 84), T(R0 + ' Q735 820 690 870 L600 660', 84), ball(596, 630, 0, 1)]),
  oben: m => pose([armDown, T(R0 + ' Q800 590 812 340', 84)], [pointH(815, 300, 4)], H(['up', 'up'], m || 'flat', [], '', 3)),
  runter: m => pose([armDown, T(R0 + ' Q820 760 818 720', 84)], [thumbH(822, 750, 180)], H(['half', 'half'], m || 'frown', ['M420 215 L515 230', 'M565 230 L660 215'])),
  schock: m => pose([T(L0 + ' Q300 630 310 460', 84), T(R0 + ' Q780 630 770 460', 84)], [palmH(310, 420, -20), palmH(770, 420, 20, 1)], H(['big', 'big'], m || 'o', ['M420 175 L510 160', 'M570 160 L660 175'])),
  panik: m => pose([T(L0 + ' Q270 580 340 290', 84), T(R0 + ' Q810 580 740 290', 84)], [palmH(340, 250, -15), palmH(740, 250, 15)], H(['big', 'big'], 'scream', ['M420 165 L510 185', 'M570 185 L660 165'], sweat(720, 220) + sweat(360, 250))),
  zucken: m => pose([T(L0 + ' Q290 800 270 650', 84), T(R0 + ' Q790 800 810 650', 84)], [palmH(268, 610, -25), palmH(812, 610, 25)], H(['side', 'side'], m || 'wavy', ['M425 205 L515 190', 'M565 190 L655 205'], '', -3)),
  lachen: m => pose([armDown], [], H(['closed', 'closed'], m || 'grin', [], '', 4), [T(R0 + ' Q760 820 630 840', 84), ball(620, 840)]),
  geld: m => pose([hipL, T(R0 + ' Q820 690 832 560', 84)], [thumbH(836, 512, 6)], H(['dollar', 'dollar'], m || 'grin')),
  cool: m => pose([], [], H(['none', 'none'], m || 'smirk', [], sunglasses), [T(L0 + ' Q345 770 455 795 L665 790', 84), T(R0 + ' Q740 790 640 828 L425 838', 84)]),
};
const FIXED = new Set(['panik']);
const POSES = Object.fromEntries(Object.keys(P).map(k => [k, () => P[k](null)]));
module.exports = { POSES, P, FIXED };
