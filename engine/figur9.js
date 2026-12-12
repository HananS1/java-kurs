// Figur v5: saubere Silhouette + deutliche Hände (eingerollte Finger, Daumen, Fingernägel-freie Cartoon-Hände)
// + Sprech-Münder (mund0 = Pose-Mund, 1..3 = offen klein/mittel/groß).
const { head, MOUTH } = require('./figur2b.js');
const K = '#111', OW = 26;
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
// Figur v9: ganzer Körper wie Vorlage – nur Außenlinie, keine Striche innen, dünne Arme, kleine Hände, Beine + Füße.
const LW = 9, AW = 34, HS = .82;
const SC = .8, HY = 210; // Kopf verkleinert, Mitte bei y=210
const tube = (d) => ({ o: `<path d="${d}" fill="none" stroke="${K}" stroke-width="${AW + 2 * LW}" stroke-linecap="round" stroke-linejoin="round"/>`, f: `<path d="${d}" fill="none" stroke="#fff" stroke-width="${AW}" stroke-linecap="round" stroke-linejoin="round"/>` });
const shape = (el) => ({ o: el.replace('/>', ` fill="${K}" stroke="${K}" stroke-width="${2 * LW}" stroke-linejoin="round"/>`), f: el.replace('/>', ` fill="#fff"/>`) });
const BODY = [
  shape(`<path d="M478 360 Q446 366 444 410 L434 690 Q430 800 442 890 L526 890 L532 745 Q540 732 548 745 L554 890 L638 890 Q650 800 646 690 L636 410 Q634 366 602 360 Z"/>`),
  shape(`<ellipse cx="470" cy="892" rx="50" ry="22"/>`), shape(`<ellipse cx="610" cy="892" rx="50" ry="22"/>`),
];
const LS = [452, 420], RS = [628, 420];
const E = (cx, cy, rx, ry) => ({ t: 'e', cx, cy, rx, ry });
const C = (x1, y1, x2, y2, w) => ({ t: 'c', x1, y1, x2, y2, w });
function layer(parts, col, extra) {
  return parts.map(p => p.t === 'e'
    ? `<ellipse cx="${p.cx}" cy="${p.cy}" rx="${p.rx + extra / 2}" ry="${p.ry + extra / 2}" fill="${col}"/>`
    : `<path d="M${p.x1} ${p.y1} L${p.x2} ${p.y2}" stroke="${col}" stroke-width="${p.w + extra}" stroke-linecap="round"/>`).join('');
}
const GL = {
  open: [E(0, 0, 46, 44), C(-34, -14, -62, -80, 26), C(-12, -26, -22, -104, 28), C(12, -26, 16, -106, 28), C(34, -14, 58, -82, 26), C(36, 14, 84, -12, 28)],
  fist: [E(0, 0, 50, 48)],
  thumb: [E(4, 6, 48, 46), C(-18, -26, -18, -96, 34)],
  point: [E(4, 6, 46, 44), C(-10, -26, -10, -112, 32), C(-36, 0, -60, -34, 26)],
};
const hand = ([k, x, y, r = 0, mir = false, s = 1]) => { const sc = s * HS, tf = `translate(${x} ${y}) rotate(${r}) scale(${mir ? -sc : sc} ${sc})`;
  return { o: `<g transform="${tf}">${layer(GL[k], K, 2 * LW / sc)}</g>`, f: `<g transform="${tf}">${layer(GL[k], '#fff', 0)}</g>` }; };
const wrist = (x, y, r = 0, s = 1) => { const a = r * Math.PI / 180, d = 40 * s * HS; return [x - Math.sin(a) * d, y + Math.cos(a) * d]; };
const armTo = (S, c, h) => { const [wx, wy] = wrist(h[1], h[2], h[3] || 0, h[5] || 1); return tube(`M${S[0]} ${S[1]} Q${c[0]} ${c[1]} ${wx.toFixed(1)} ${wy.toFixed(1)}`); };
const sil = (items) => items.map(i => i.o).join('') + items.map(i => i.f).join('');
const front = (items) => items.map(i => i.o + i.f).join('');
const HD = (e, m, b = [], x = '', tilt = 0) => `<g transform="translate(540 ${HY}) scale(${SC}) translate(-540 -300)">${head(e, m, b, x, tilt)}</g>`;
// Körper+Arme+Hände als eine Form (nur Außenlinie), dann Kopf, dann was vor dem Körper liegt
const pose = (parts, face, fr = []) => sil([...BODY, ...parts]) + face + front(fr);
const sunglasses = `<path d="M400 230 L680 230 L665 300 L585 300 L560 255 L520 255 L495 300 L415 300 Z" fill="${K}" stroke="${K}" stroke-width="10" stroke-linejoin="round"/>`;
const sweat = (x, y) => `<path d="M${x} ${y} q-18 30 0 40 q18 -10 0 -40 Z" fill="#7fd1ff" stroke="${K}" stroke-width="6"/>`;
const hang = ['open', 318, 600, 150, true];
const hangL = [armTo(LS, [372, 470], hang), hand(hang)];
const withHand = (S, c, h) => [armTo(S, c, h), hand(h)];
const hT = ['thumb', 760, 330, 10], hP = ['point', 786, 245, 8], hD = ['thumb', 760, 610, 180, true], hY = ['point', 768, 330, 32];
const crossed = [tube('M452 430 Q404 540 480 552 L622 546'), tube('M628 430 Q676 552 600 570 L458 574')];
const P = {
  arme: m => pose([], HD(['up', 'up'], m || 'grin', [], '', 2), crossed),
  duda: m => pose([...hangL, ...withHand(RS, [730, 440], hY)], HD(['', ''], m || 'smirk', ['M420 195 L515 215', 'M560 210 L660 190'])),
  daumen: m => pose([...hangL, ...withHand(RS, [735, 450], hT)], HD(['big', 'big'], m || 'grin')),
  denken: m => pose(hangL, HD(['upleft', 'upleft'], m || 'flat', ['M425 195 L515 185', 'M565 180 L655 200'], '', -4), [tube('M628 430 Q700 580 590 418'), hand(['fist', 584, 392, 0])]),
  oben: m => pose([...hangL, ...withHand(RS, [745, 400], hP)], HD(['up', 'up'], m || 'flat', [], '', 3)),
  runter: m => pose([...hangL, ...withHand(RS, [740, 430], hD)], HD(['half', 'half'], m || 'frown', ['M420 215 L515 230', 'M565 230 L660 215'])),
  schock: m => pose([...withHand(LS, [350, 480], ['open', 318, 315, -15, true]), ...withHand(RS, [730, 480], ['open', 762, 315, 15])], HD(['big', 'big'], m || 'o', ['M420 175 L510 160', 'M570 160 L660 175'])),
  panik: m => pose([...withHand(LS, [320, 400], ['open', 340, 225, -10, true]), ...withHand(RS, [760, 400], ['open', 740, 225, 10])], HD(['big', 'big'], 'scream', ['M420 165 L510 185', 'M570 185 L660 165'], sweat(720, 220) + sweat(360, 250))),
  zucken: m => pose([...withHand(LS, [380, 520], ['open', 300, 470, -72, true]), ...withHand(RS, [700, 520], ['open', 780, 470, 72])], HD(['side', 'side'], m || 'wavy', ['M425 205 L515 190', 'M565 190 L655 205'], '', -3)),
  lachen: m => pose(hangL, HD(['closed', 'closed'], m || 'grin', [], '', 4), [tube('M628 430 Q700 580 600 585'), hand(['fist', 586, 586, -80])]),
  geld: m => pose([...hangL, ...withHand(RS, [735, 450], hT)], HD(['dollar', 'dollar'], m || 'grin')),
  cool: m => pose([], HD(['none', 'none'], m || 'smirk', [], sunglasses), crossed),
};
const FIXED = new Set(['panik']);
const FULL = true; // ganzer Körper: im Video nicht unten ausblenden
const POSES = Object.fromEntries(Object.keys(P).map(k => [k, () => P[k](null)]));
module.exports = { POSES, P, FIXED, FULL };
