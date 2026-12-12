// Kopf v3 – "Bruder" im Stil großer Meme-Köpfe: dicke Linie, ausdrucksstarke Augen mit Lidern, viele Münder.
const K = '#111', W = 14;
const S = `stroke="${K}" stroke-width="${W}" stroke-linecap="round" stroke-linejoin="round"`;
const CX = 540, CY = 300, R = 205;
let cid = 0;
// Auge mit optionalem Lid: lid = [y links, y rechts] relativ zur Augenmitte; darüber wird weiß abgedeckt
function lidEye(x, y, rx, ry, px, py, pr, lid, star = false) {
  const id = 'ec' + (cid++);
  const pup = star
    ? `<circle cx="${x + px}" cy="${y + py}" r="${pr}" fill="${K}"/>` + [[-12, -14, 11], [14, 10, 7]].map(([a, b, r]) => `<path d="M${x + px + a} ${y + py + b - r} Q${x + px + a} ${y + py + b} ${x + px + a + r} ${y + py + b} Q${x + px + a} ${y + py + b} ${x + px + a} ${y + py + b + r} Q${x + px + a} ${y + py + b} ${x + px + a - r} ${y + py + b} Q${x + px + a} ${y + py + b} ${x + px + a} ${y + py + b - r} Z" fill="#fff"/>`).join('')
    : `<circle cx="${x + px}" cy="${y + py}" r="${pr}" fill="${K}"/>`;
  let cover = '', line = '';
  if (lid) {
    const [a, b] = lid;
    cover = `<path d="M${x - rx - 10} ${y + a} L${x + rx + 10} ${y + b} L${x + rx + 10} ${y - ry - 20} L${x - rx - 10} ${y - ry - 20} Z" fill="#fff"/>`;
    line = `<path d="M${x - rx - 6} ${y + a - (b - a) * 0.06} L${x + rx + 6} ${y + b + (b - a) * 0.06}" ${S}/>`;
  }
  return `<clipPath id="${id}"><ellipse cx="${x}" cy="${y}" rx="${rx}" ry="${ry}"/></clipPath><ellipse cx="${x}" cy="${y}" rx="${rx}" ry="${ry}" fill="#fff"/>` +
    `<g clip-path="url(#${id})">${pup}${cover}</g><ellipse cx="${x}" cy="${y}" rx="${rx}" ry="${ry}" fill="none" ${S}/>${line}`;
}
// s = -1 linkes Auge, +1 rechtes Auge (für schräge Lider)
function eye(x, y, mode, s) {
  switch (mode) {
    case 'up': return lidEye(x, y, 50, 58, -4, -26, 20);
    case 'upleft': return lidEye(x, y, 50, 58, -20, -24, 20);
    case 'side': return lidEye(x, y, 50, 58, 24, 6, 20);
    case 'big': return lidEye(x, y, 52, 64, 0, 0, 16);
    case 'tiny': return lidEye(x, y, 56, 68, 0, 0, 9);
    case 'star': return lidEye(x, y, 56, 64, 0, 4, 38, null, true);
    case 'half': return lidEye(x, y, 50, 58, 0, 16, 20, [-4, -4]);
    case 'angry': return lidEye(x, y, 50, 58, -s * 6, 14, 18, s < 0 ? [-30, -2] : [-2, -30]);
    case 'sad': return lidEye(x, y, 50, 58, 0, 18, 18, s < 0 ? [-2, -30] : [-30, -2]);
    case 'sideeye': return lidEye(x, y, 50, 58, 22, 12, 18, [-8, -8]);
    case 'closed': return `<path d="M${x - 40} ${y + 6} Q${x} ${y - 34} ${x + 40} ${y + 6}" fill="none" ${S}/>`;
    case 'dollar': return lidEye(x, y, 50, 58, 0, 0, 0) + `<text x="${x}" y="${y + 26}" text-anchor="middle" font-family="AN" font-size="76" fill="#2fb34a" stroke="${K}" stroke-width="4">€</text>`;
    case 'none': return '';
    default: return lidEye(x, y, 50, 58, 0, 4, 20);
  }
}
const brow = (pts) => pts.map(p => `<path d="${p}" stroke="${K}" stroke-width="${W + 2}" stroke-linecap="round" fill="none"/>`).join('');
const MOUTH = {
  grin: `<path d="M440 370 Q540 470 640 370 Z" fill="#fff" ${S}/><path d="M452 380 L628 380" stroke="${K}" stroke-width="6"/>`,
  smirk: `<path d="M470 395 Q560 420 625 365" fill="none" ${S}/>`,
  smile: `<path d="M465 380 Q540 440 615 380" fill="none" ${S}/>`,
  flat: `<path d="M490 400 L590 400" ${S}/>`,
  frown: `<path d="M475 420 Q540 365 605 420" fill="none" ${S}/>`,
  sadw: `<path d="M470 425 Q490 400 515 404 Q540 396 565 404 Q590 400 610 425" fill="none" ${S}/>`,
  o: `<ellipse cx="540" cy="410" rx="38" ry="50" fill="${K}"/>`,
  scream: `<path d="M470 370 Q540 350 610 370 Q620 470 540 480 Q460 470 470 370 Z" fill="${K}" ${S}/><path d="M500 455 Q540 430 580 455" fill="#e84a5f" stroke="none"/>`,
  wavy: `<path d="M470 410 q17 -18 35 0 t35 0 t35 0 t35 0" fill="none" ${S}/>`,
  // Zähne zusammengebissen
  teeth: `<path d="M452 388 Q470 356 540 362 Q612 356 630 384 Q640 440 600 446 Q540 456 478 446 Q440 438 452 388 Z" fill="#fff" ${S}/><path d="M454 408 Q540 396 632 406 M492 364 L488 448 M540 362 L540 452 M588 362 L592 448" fill="none" stroke="${K}" stroke-width="8" stroke-linecap="round"/>`,
  // "Hä?!" – schiefer offener Mund mit Zähnen oben
  yell: `<path d="M452 392 Q540 352 632 378 Q624 462 548 458 Q470 454 452 392 Z" fill="${K}" ${S}/><path d="M462 392 Q540 362 622 384 L618 400 Q540 380 466 408 Z" fill="#fff"/><path d="M510 448 Q548 428 590 446" fill="#e84a5f"/>`,
  // großes Lachen
  happy: `<path d="M438 362 Q540 358 642 362 Q630 470 540 476 Q450 470 438 362 Z" fill="${K}" ${S}/><path d="M446 366 Q540 364 634 366 L630 388 Q540 384 450 388 Z" fill="#fff"/><path d="M490 458 Q540 420 590 458 Q566 472 540 472 Q514 472 490 458 Z" fill="#e84a5f"/>`,
};
const scribble = (x, y) => `<path d="M${x} ${y} q30 -60 52 -30 q-40 0 -30 40 q26 -70 50 -40 q-30 4 -18 40 q24 -50 46 -28" fill="none" stroke="${K}" stroke-width="9" stroke-linecap="round"/>`
  + `<path d="M${x - 30} ${y + 40} q-14 -20 -6 -42 M${x - 52} ${y + 52} q-18 -18 -14 -38" fill="none" stroke="${K}" stroke-width="8" stroke-linecap="round"/>`;
const vein = (x, y) => `<path d="M${x - 22} ${y - 6} q12 4 14 -14 M${x + 6} ${y - 22} q-4 12 14 14 M${x + 22} ${y + 6} q-12 -4 -14 14 M${x - 6} ${y + 22} q4 -12 -14 -14" fill="none" stroke="#e5312f" stroke-width="9" stroke-linecap="round"/>`;
const sparkle = (x, y, r = 22) => `<path d="M${x} ${y - r} Q${x} ${y} ${x + r} ${y} Q${x} ${y} ${x} ${y + r} Q${x} ${y} ${x - r} ${y} Q${x} ${y} ${x} ${y - r} Z" fill="#ffd60a" stroke="${K}" stroke-width="5" stroke-linejoin="round"/>`;
function head(eyes, mouth, brows = [], extra = '', tilt = 0) {
  return `<g transform="rotate(${tilt} ${CX} 600)">
  <path d="M528 98 q12 -52 58 -48" fill="none" ${S}/>
  <circle cx="${CX}" cy="${CY}" r="${R}" fill="#fff" ${S}/>
  ${eye(470, 270, eyes[0], -1)}${eye(610, 270, eyes[1] || eyes[0], 1)}${brow(brows)}${MOUTH[mouth]}${extra}</g>`;
}
module.exports = { head, MOUTH, scribble, vein, sparkle };
