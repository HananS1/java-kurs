// Eigene Strichmännchen-Figur als SVG – keine KI. Jede Pose = Funktion.
const S = 'stroke="#111" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"';

function eyes(type) {
  const L = [205, 215], R = [295, 215];
  const eye = ([x, y], dx = 0, dy = 0, ry = 34) =>
    `<ellipse cx="${x}" cy="${y}" rx="30" ry="${ry}" fill="#fff" ${S}/>` +
    `<circle cx="${x + dx}" cy="${y + dy}" r="13" fill="#111"/>` +
    `<circle cx="${x + dx + 5}" cy="${y + dy - 5}" r="4" fill="#fff"/>`;
  switch (type) {
    case 'up': return eye(L, 4, -14) + eye(R, 4, -14);
    case 'big': return eye(L, 0, 0, 40) + eye(R, 0, 0, 40);
    case 'side': return eye(L, 12, 2) + eye(R, 12, 2);
    case 'angry': return eye(L, 0, 6) + eye(R, 0, 6) +
      `<path d="M172 172 L235 192" ${S}/><path d="M328 172 L265 192" ${S}/>`;
    case 'sad': return eye(L, 0, 8) + eye(R, 0, 8) +
      `<path d="M178 190 L232 172" ${S}/><path d="M322 190 L268 172" ${S}/>`;
    case 'none': return '';
    default: return eye(L) + eye(R);
  }
}
function mouth(type) {
  switch (type) {
    case 'grin': return `<path d="M195 270 Q250 335 305 270 Z" fill="#111" ${S}/><path d="M218 300 Q250 318 282 300" fill="#e84a5f" stroke="none"/>`;
    case 'o': return `<ellipse cx="250" cy="295" rx="26" ry="34" fill="#111" ${S}/>`;
    case 'flat': return `<path d="M215 290 L285 290" ${S}/>`;
    case 'frown': return `<path d="M210 305 Q250 270 290 305" fill="none" ${S}/>`;
    case 'smirk': return `<path d="M215 290 Q260 310 290 278" fill="none" ${S}/>`;
    default: return `<path d="M205 280 Q250 320 295 280" fill="none" ${S}/>`;
  }
}
function head(e, m, tilt = 0) {
  return `<g transform="rotate(${tilt} 250 400)">
    <path d="M240 112 q10 -40 40 -38" fill="none" ${S}/>
    <circle cx="250" cy="230" r="125" fill="#fff" ${S}/>
    ${eyes(e)}${mouth(m)}</g>`;
}
const body = `<path d="M250 355 L250 720" ${S}/>`;
const arm = (d) => `<path d="${d}" fill="none" ${S}/>`;
const fist = (x, y) => `<circle cx="${x}" cy="${y}" r="24" fill="#fff" ${S}/>`;
function thumb(x, y, dir = 'up') {
  const r = dir === 'up' ? 0 : 180;
  return `<g transform="rotate(${r} ${x} ${y})">
    <path d="M${x - 24} ${y - 8} q-8 -46 10 -52 q16 -4 16 20 l0 28" fill="#fff" ${S}/>
    <rect x="${x - 30}" y="${y - 12}" width="60" height="52" rx="18" fill="#fff" ${S}/>
    <path d="M${x - 8} ${y + 4} l28 0 M${x - 8} ${y + 22} l28 0" stroke="#111" stroke-width="7" stroke-linecap="round"/></g>`;
}
function pointHand(x, y, ang) {
  return `<g transform="rotate(${ang} ${x} ${y})"><circle cx="${x}" cy="${y}" r="22" fill="#fff" ${S}/>
    <path d="M${x + 14} ${y - 6} L${x + 58} ${y - 6}" ${S}/></g>`;
}
function openHand(x, y) {
  return `<circle cx="${x}" cy="${y}" r="24" fill="#fff" ${S}/>` +
    [-50, -20, 10, 40].map(a => `<path d="M${x} ${y} l${Math.sin(a * Math.PI / 180) * 44} ${-Math.cos(a * Math.PI / 180) * 44}" ${S}/>`).join('');
}

const POSES = {
  daumen: () => body + head('', 'grin') + arm('M250 450 L160 560') + fist(160, 560) +
    arm('M250 450 Q350 520 380 460') + thumb(390, 430),
  zeigen: () => body + head('up', 'smile', -4) + arm('M250 450 L170 570') + fist(170, 570) +
    arm('M250 450 L370 330') + pointHand(372, 328, -55),
  schock: () => body + head('big', 'o') + arm('M250 450 Q120 420 140 280') + openHand(140, 270) +
    arm('M250 450 Q380 420 360 280') + openHand(360, 270),
  denken: () => body + head('side', 'flat', 3) + arm('M250 450 L165 570') + fist(165, 570) +
    arm('M250 450 Q340 470 300 360') + fist(300, 355),
  daumenRunter: () => body + head('angry', 'frown') + arm('M250 450 L160 560') + fist(160, 560) +
    arm('M250 450 Q350 470 380 540') + thumb(385, 565, 'down'),
  schulter: () => body + head('sad', 'flat', -3) + arm('M250 450 L150 450 L120 380') + openHand(118, 370) +
    arm('M250 450 L350 450 L380 380') + openHand(382, 370),
  erklaeren: () => body + head('', 'smile', 2) + arm('M250 450 L160 570') + fist(160, 570) +
    arm('M250 450 Q360 470 400 400') + openHand(405, 392),
  cool: () => body + head('none', 'smirk', 5) +
    `<path d="M170 205 L330 205 L320 245 L270 245 L255 215 L245 215 L230 245 L180 245 Z" fill="#111" ${S}/>` +
    arm('M250 450 Q150 480 200 520 L300 520') + arm('M250 450 Q350 480 300 520') + fist(300, 520),
};

module.exports = { POSES, S };
