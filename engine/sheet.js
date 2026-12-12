const {P}=require('../figur/figur9.js');const fs=require('fs');
const ks=Object.keys(P);const cells=ks.map((k,i)=>`<g transform="translate(${(i%4)*540} ${Math.floor(i/4)*600}) scale(.55)">${P[k](null)}<text x="540" y="1100" font-size="70" text-anchor="middle">${k}</text></g>`).join('');
fs.writeFileSync(__dirname+'/f7.html',`<html><body style="margin:0;background:#eee"><svg width="2160" height="1800">${cells}</svg></body></html>`);
