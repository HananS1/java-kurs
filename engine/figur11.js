// Figur v5: saubere Silhouette + deutliche Hände (eingerollte Finger, Daumen, Fingernägel-freie Cartoon-Hände)
// + Sprech-Münder (mund0 = Pose-Mund, 1..3 = offen klein/mittel/groß).
const { head, MOUTH, scribble, vein, sparkle } = require('./figur3.js');
const K = '#111', OW = 28;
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
// Figur v11 "Bruder" (schmaler Körper, dünne Arme): großer Kopf, Oberkörper, ausdrucksstarke Gesichter.
// Figur v8: Ballon-Körper, sichtbare Arme mit eigener Umrandung, Comic-Handschuhe (Micky-Stil) mit Bündchen.
// Alle Umrandungen so dick wie beim Kopf (11 px). Augen/Stil nach Vorlage (figur2b).
const LW = 14, GR = '#dbe3ea';
const TD = 'M488 556 Q452 600 438 660 Q420 760 420 1010 L660 1010 Q660 760 642 660 Q628 600 592 556 Z';
const torso = { o: `<path d="${TD}" fill="${K}" stroke="${K}" stroke-width="${2 * LW}" stroke-linejoin="round"/>`, f: `<path d="${TD}" fill="#fff"/>` };
const AW = 46;
const tube = (d) => ({ o: `<path d="${d}" fill="none" stroke="${K}" stroke-width="${AW + 2 * LW}" stroke-linecap="round" stroke-linejoin="round"/>`, f: `<path d="${d}" fill="none" stroke="#fff" stroke-width="${AW}" stroke-linecap="round" stroke-linejoin="round"/>` });
const SHM = `<defs><radialGradient id="shg"><stop offset=".72" stop-color="#000"/><stop offset="1" stop-color="#fff"/></radialGradient><mask id="shm" maskUnits="userSpaceOnUse" x="-200" y="-200" width="1500" height="1500"><rect x="-200" y="-200" width="1500" height="1500" fill="#fff"/><circle cx="446" cy="640" r="90" fill="url(#shg)"/><circle cx="634" cy="640" r="90" fill="url(#shg)"/></mask></defs>`;
const LS = [446, 640], RS = [634, 640], GS = 1.15;
// Handschuh: Teile verschmelzen zu einer Form (Umriss, grauer Schatten, weiß), dann Falten-Linien, dann Bündchen
const E = (cx, cy, rx, ry) => ({ t: 'e', cx, cy, rx, ry });
const C = (x1, y1, x2, y2, w) => ({ t: 'c', x1, y1, x2, y2, w });
function layer(parts, col, extra) {
  return parts.map(p => p.t === 'e'
    ? `<ellipse cx="${p.cx}" cy="${p.cy}" rx="${p.rx + extra / 2}" ry="${p.ry + extra / 2}" fill="${col}"/>`
    : `<path d="M${p.x1} ${p.y1} L${p.x2} ${p.y2}" stroke="${col}" stroke-width="${p.w + extra}" stroke-linecap="round"/>`).join('');
}
const crease = (d) => `<path d="${d}" fill="none" stroke="${K}" stroke-width="6" stroke-linecap="round"/>`;
const GL = {
  open: { fingers: true, parts: [E(0, 0, 52, 50), C(-38, -14, -68, -84, 28), C(-14, -26, -26, -114, 30), C(12, -28, 18, -118, 30), C(36, -16, 64, -90, 28), C(38, 16, 90, -12, 30)],
    lines: crease('M-20 8 Q2 18 8 34') },
  fist: { parts: [E(0, 0, 56, 52), E(-30, -36, 18, 18), E(-10, -42, 18, 18), E(12, -42, 18, 18), E(32, -36, 18, 18)],
    lines: crease('M-20 -40 Q-18 -26 -21 -16') + crease('M1 -44 Q3 -30 0 -18') + crease('M22 -40 Q24 -28 21 -16') + crease('M-46 8 Q-8 -6 30 6') },
  thumb: { parts: [E(4, 6, 52, 50), C(-20, -28, -20, -104, 38)],
    lines: crease('M-2 -18 Q26 -26 50 -16') + crease('M-2 6 Q28 0 54 8') + crease('M-2 30 Q24 26 46 34') },
  point: { parts: [E(4, 6, 50, 48), C(-12, -28, -12, -124, 36)],
    lines: crease('M8 -22 Q32 -28 52 -16') + crease('M8 2 Q34 -2 54 8') + crease('M-44 12 Q-12 -6 18 4') },
};
const cuff = (s) => `<rect x="-42" y="44" width="84" height="34" rx="15" fill="#fff" stroke="${K}" stroke-width="${LW / s}"/><path d="M-30 70 L30 70" stroke="${GR}" stroke-width="8" stroke-linecap="round"/>`;
function glove(kind, x, y, r = 0, s = 1, mir = false) {
  const g = GL[kind], p = g.parts;
  let shape = layer(p, K, 2 * LW / s) + layer(p, '#fff', 0);
  if (g.fingers) shape += p.filter(q => q.t === 'c').map(q => layer([q], K, 1.4 * LW / s) + layer([q], '#fff', 0)).join('') + layer([{ ...p[0], rx: p[0].rx - 3, ry: p[0].ry - 3 }], '#fff', 0);
  return `<g transform="translate(${x} ${y}) rotate(${r}) scale(${mir ? -s : s} ${s})">${shape}${g.lines}</g>`;
}
// Handgelenk-Punkt (wo der Arm endet) zu einer Hand
const wrist = (x, y, r = 0, s = 1) => { const a = r * Math.PI / 180, d = 62 * s * GS; return [x - Math.sin(a) * d, y + Math.cos(a) * d]; };
// Arm von der Schulter über einen Kontrollpunkt zum Handgelenk (Hand = [art, x, y, rot, mir])
const armTo = (S, c, h) => { const [wx, wy] = wrist(h[1], h[2], h[3] || 0, h[5] || 1); return tube(`M${S[0]} ${S[1]} Q${c[0]} ${c[1]} ${wx.toFixed(1)} ${wy.toFixed(1)}`); };
const armDownL = tube('M446 640 Q380 800 392 990'), armDownR = tube('M634 640 Q700 800 688 990');
const crossL = tube('M446 650 Q360 780 480 800 L660 795'), crossR = tube('M634 650 Q730 800 610 830 L420 838');
const sunglasses = `<path d="M400 230 L680 230 L665 300 L585 300 L560 255 L520 255 L495 300 L415 300 Z" fill="${K}" stroke="${K}" stroke-width="10" stroke-linejoin="round"/>`;
const sweat = (x, y) => `<path d="M${x} ${y} q-18 30 0 40 q18 -10 0 -40 Z" fill="#7fd1ff" stroke="${K}" stroke-width="6"/>`;
const H = (e, m, b = [], x = '', tilt = 0) => `<g transform="translate(0 80)">${head(e, m, b, x, tilt)}</g>`;
const G = (h) => glove(h[0], h[1], h[2], h[3] || 0, (h[5] || 1) * GS, h[4]);
// Reihenfolge: Körper, Arme, Kopf, Hände
const pose = (arms, face, hands = []) => SHM + torso.o + arms.map(a => a.o).join('') + torso.f + arms.map(a => a.f).join('')
  + `<g mask="url(#shm)">${arms.map(a => a.o + a.f).join('')}</g>` + face + hands.map(G).join('');
// Hände: [art, x, y, rot, spiegeln, größe]
const hT = ['thumb', 850, 470, 8, false], hP = ['point', 850, 370, 6, false], hD = ['thumb', 800, 700, 180, true];
const hS1 = ['open', 245, 420, -18, true], hS2 = ['open', 835, 420, 18, false];
const hP1 = ['open', 265, 320, -14, true], hP2 = ['open', 815, 320, 14, false];
const hZ1 = ['open', 205, 640, -62, true], hZ2 = ['open', 875, 640, 62, false];
const hC = ['fist', 610, 650, 0, false, .85], hY = ['point', 850, 520, 24, false];
const hL = ['fist', 620, 860, -70, false, .85], hHip = ['fist', 330, 880, 30, true, .8];
const hipArm = armTo(LS, [320, 770], hHip);
// neue krasse Posen
const hScr = ['open', 690, 205, -38, false, .8];            // kratzt sich oben am Kopf
const hH1 = ['open', 372, 235, 38, true, .8], hH2 = ['open', 708, 235, -38, false, .8]; // beide Hände auf dem Kopf
const hFh = ['open', 600, 196, 268, false, .8];              // Hand auf der Stirn
const hWa = ['open', 850, 650, 88, false];                   // "Hä?" Handfläche nach oben
const hG1 = ['fist', 392, 808, -150, true, .7], hG2 = ['fist', 688, 808, 150, false, .7]; // zocken
const hW1 = ['fist', 235, 430, -12, true], hW2 = ['fist', 845, 430, 12, false];           // Wut-Fäuste
const pad = `<g transform="translate(540 742)"><path d="M-150 -40 Q-150 -62 -120 -62 L120 -62 Q150 -62 150 -40 L168 40 Q178 92 130 92 Q100 92 88 60 L-88 60 Q-100 92 -130 92 Q-178 92 -168 40 Z" fill="#fff" stroke="${K}" stroke-width="${LW}" stroke-linejoin="round"/>
 <path d="M-112 -28 L-112 8 M-130 -10 L-94 -10" stroke="${K}" stroke-width="12" stroke-linecap="round"/>
 ${[[100, -30], [124, -8], [100, 14], [76, -8]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="10" fill="${K}"/>`).join('')}
 <circle cx="-44" cy="28" r="22" fill="#555" stroke="${K}" stroke-width="7"/><circle cx="44" cy="28" r="22" fill="#555" stroke="${K}" stroke-width="7"/>
 <rect x="-34" y="-44" width="68" height="34" rx="8" fill="#e8eef3" stroke="${K}" stroke-width="6"/></g>`;
const angryB = ['M410 190 L515 232', 'M565 232 L670 190'];
const P = {
  arme: m => pose([crossL, crossR], H(['up', 'up'], m || 'grin', [], '', 2)),
  duda: m => pose([hipArm, armTo(RS, [840, 690], hY)], H(['', ''], m || 'smirk', ['M420 195 L515 215', 'M560 210 L660 190']), [hHip, hY]),
  daumen: m => pose([armDownL, armTo(RS, [850, 690], hT)], H(['big', 'big'], m || 'grin'), [hT]),
  denken: m => pose([tube('M446 650 Q370 870 490 885 L690 875'), armTo(RS, [780, 920], hC)], H(['upleft', 'upleft'], m || 'flat', ['M425 195 L515 185', 'M565 180 L655 200'], '', -4), [hC]),
  oben: m => pose([armDownL, armTo(RS, [850, 600], hP)], H(['up', 'up'], m || 'flat', [], '', 3), [hP]),
  runter: m => pose([armDownL, armTo(RS, [820, 640], hD)], H(['sad', 'sad'], m || 'sadw', ['M420 200 L505 175', 'M575 175 L660 200']), [hD]),
  schock: m => pose([armTo(LS, [250, 650], hS1), armTo(RS, [830, 650], hS2)], H(['tiny', 'tiny'], m || 'o', ['M420 165 L510 150', 'M570 150 L660 165']), [hS1, hS2]),
  panik: m => pose([armTo(LS, [230, 560], hP1), armTo(RS, [850, 560], hP2)], H(['tiny', 'tiny'], 'scream', ['M420 165 L510 185', 'M570 185 L660 165'], sweat(720, 220) + sweat(360, 250)), [hP1, hP2]),
  zucken: m => pose([armTo(LS, [270, 770], hZ1), armTo(RS, [810, 770], hZ2)], H(['side', 'side'], m || 'wavy', ['M425 205 L515 190', 'M565 190 L655 205'], '', -3), [hZ1, hZ2]),
  lachen: m => pose([armDownL, armTo(RS, [800, 820], hL)], H(['closed', 'closed'], m || 'happy', [], '', 4), [hL]),
  geld: m => pose([hipArm, armTo(RS, [850, 690], hT)], H(['dollar', 'dollar'], m || 'grin')),
  cool: m => pose([crossL, crossR], H(['none', 'none'], m || 'smirk', [], sunglasses)),
  // kratzt sich am Kopf, verwirrt ("Warum?")
  kratzen: m => pose([armDownL, armTo(RS, [870, 470], hScr)], H(['angry', ''], m || 'yell', ['M410 196 L515 228', 'M570 200 L668 196'], scribble(790, 60), -3), [hScr]),
  // beide Hände auf dem Kopf, Glitzeraugen ("Wow!")
  wow: m => pose([armTo(LS, [220, 470], hH1), armTo(RS, [860, 470], hH2)], H(['star', 'star'], m || 'happy', [], sparkle(270, 150) + sparkle(820, 140, 16)), [hH1, hH2]),
  // Hand auf der Stirn, skeptischer Seitenblick
  skeptisch: m => pose([armDownL, armTo(RS, [880, 380], hFh)], H(['sideeye', 'sideeye'], m || 'flat', ['M415 205 L515 222', 'M565 222 L665 205'], '', 3), [hFh]),
  // "Hä?!" – eine Hand offen nach oben
  was: m => pose([armDownL, armTo(RS, [760, 780], hWa)], H(['angry', ''], m || 'yell', ['M410 196 L515 228', 'M570 200 L668 196'], scribble(720, 60)), [hWa]),
  // zockt mit zusammengebissenen Zähnen
  zocken: m => pose([armTo(LS, [380, 760], hG1), armTo(RS, [700, 760], hG2)], H(['angry', 'angry'], 'teeth', angryB, '', 0) + pad, [hG1, hG2]),
  // Wut: Fäuste hoch, Ader
  wut: m => pose([armTo(LS, [230, 640], hW1), armTo(RS, [850, 640], hW2)], H(['angry', 'angry'], 'teeth', angryB, vein(660, 130)), [hW1, hW2]),
};
const FIXED = new Set(['panik', 'zocken', 'wut']);
const POSES = Object.fromEntries(Object.keys(P).map(k => [k, () => P[k](null)]));
module.exports = { POSES, P, FIXED };
