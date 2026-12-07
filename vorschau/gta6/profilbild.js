const fs=require('fs');const {P}=require('../figur/figur6.js');
const S=fs.readFileSync(__dirname+'/../prev2/scene11.html','utf8');
const defs=S.slice(S.indexOf('<filter id="paper"'),S.indexOf('<filter id="sh">'));
const blob=`<g filter="url(#brush)" opacity=".8">${[0,1,2,3,4,5,6,7].map(i=>`<path d="M${250-i*6} ${170+i*78} L${830+i*5} ${180+i*78}" stroke="#f2c94c" stroke-width="110" stroke-linecap="round"/>`).join('')}</g>`;
const html=`<!doctype html><html><body style="margin:0"><svg width="1080" height="1080" viewBox="0 0 1080 1080"><defs>${defs}<filter id="sh"><feDropShadow dx="0" dy="10" stdDeviation="10" flood-opacity=".25"/></filter></defs>
<rect width="1080" height="1080" filter="url(#paper)"/>
<g filter="url(#crease)" opacity=".55" style="mix-blend-mode:multiply"><rect width="1080" height="1080" fill="url(#karo)"/></g>
${blob}<g filter="url(#sh)" transform="translate(60 120) scale(.9)">${P.daumen(null)}</g></svg></body></html>`;
fs.writeFileSync(__dirname+'/pp.html',html);
