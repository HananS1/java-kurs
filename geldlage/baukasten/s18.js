// ================= 18.12.: Spritpreisdeckel · Öl · EZB =================
const IRQ=[48.75,29.65];
let C8=null,SUBS18=null;
// ---------- Vollbild-Szenen ----------
function sceneSprit(t){sky(t,'#121a33','#2c3860');g.fillStyle='#e8e8ee';g.fillRect(120,330,620,70);g.fillStyle=ACC;g.fillRect(120,392,620,16);
  g.fillStyle='#3a4256';g.fillRect(170,408,26,400);g.fillRect(660,408,26,400);
  for(let k=0;k<2;k++){const x=250+k*220;g.fillStyle='#d0d4dc';rrp(x,520,140,260,14);g.fillStyle='#14202e';rrp(x+18,545,104,70,6);
    g.fillStyle='#ffd34d';g.font='900 40px MXB';g.textAlign='center';g.fillText('€/L',x+70,595);g.fillStyle='#222';g.fillRect(x+128,600,16,120);g.fillStyle='#111';rrp(x+110,700,40,40,8)}
  // Höchstpreis-Schild
  g.fillStyle='#596276';g.fillRect(842,430,18,380);const s=back(cl((t-0.3)/0.4));g.save();g.translate(851,420);g.scale(s,s);
  g.fillStyle='#fff';rrp(-120,-110,240,150,14);g.fillStyle=RED;rrp(-120,-110,240,56,14);g.fillRect(-120,-70,240,16);g.fillStyle='#fff';g.font='900 34px MXB';g.textAlign='center';g.fillText('HÖCHST',0,-68);
  g.fillStyle='#223';g.font='900 50px MXB';g.fillText('PREIS',0,10);g.restore();
  // Deckel-Linie, Pfeil prallt ab
  const ly=470;g.save();g.setLineDash([22,14]);g.strokeStyle=RED;g.lineWidth=8;g.beginPath();g.moveTo(90,ly);g.lineTo(760,ly);g.stroke();g.restore();
  const ph=(t*1.3)%1;arrowUD(560,ly+80+(1-Math.sin(ph*Math.PI))*40,0.9,true,'#ffd34d');
  ground(t)}
function sceneOil(t){const s=g.createLinearGradient(0,150,0,900);s.addColorStop(0,'#1b2440');s.addColorStop(0.45,'#3a3550');s.addColorStop(0.46,'#123a55');s.addColorStop(1,'#071a2a');g.fillStyle=s;g.fillRect(-20,-20,1120,1960);
  g.strokeStyle='rgba(255,255,255,0.12)';g.lineWidth=3;for(let r=0;r<6;r++){const y=520+r*55;g.beginPath();for(let x=0;x<=1080;x+=20){const yy=y+Math.sin(x/60+t*3+r)*5;x?g.lineTo(x,yy):g.moveTo(x,yy)}g.stroke()}
  tanker(380+Math.sin(t*0.8)*10,560,1,t);
  const k=cl(t/1.1);const dx=lerp(1000,520,eio(k)),dy=lerp(220,470,eio(k));if(t<1.15)drone(dx,dy,1,t);
  if(t>1.1){const e=t-1.1;boom(520,490,e)}
  g.save();g.translate(900,700);barrel(0,0,1);g.restore();arrowUD(1000,640-((t*120)%60),0.9,true,RED)}
function sceneEZB(t){sky(t,'#13233a','#2a3a5c');g.fillStyle='#8fa3bf';g.save();g.beginPath();g.moveTo(330,820);g.lineTo(330,250);g.lineTo(450,215);g.lineTo(450,820);g.fill();
  g.fillStyle='#6d82a0';g.beginPath();g.moveTo(470,820);g.lineTo(470,230);g.lineTo(590,265);g.lineTo(590,820);g.fill();g.restore();
  g.fillStyle='rgba(255,255,255,0.18)';for(let r=0;r<16;r++)for(let c=0;c<3;c++){g.fillRect(345+c*35,280+r*32,22,16);g.fillRect(485+c*35,295+r*32,22,16)}
  g.save();g.translate(800,430);g.scale(Math.cos(t*2),1);g.fillStyle='#1f4fb8';g.beginPath();g.arc(0,0,110,0,7);g.fill();g.strokeStyle='#ffd34d';g.lineWidth=8;g.stroke();
  g.fillStyle='#ffd34d';g.font='900 140px MXB';g.textAlign='center';g.fillText('€',0,50);g.restore();
  for(let i=0;i<3;i++)arrowUD(760+i*80,700-((t*140+i*50)%160),0.7,true,'#ffd34d');ground(t)}
SCENES.spr=sceneSprit;SCENES.oel=sceneOil;SCENES.ezb=sceneEZB;
// ---------- Zeichen-Helfer ----------
function tanker(x,y,s,t){g.save();g.translate(x,y);g.scale(s,s);g.fillStyle='#7a2a22';g.beginPath();g.moveTo(-260,0);g.lineTo(260,0);g.lineTo(220,70);g.lineTo(-240,70);g.closePath();g.fill();
  g.fillStyle='#2b2f3a';g.fillRect(-260,-14,520,16);g.fillStyle='#e8e8ee';g.fillRect(150,-90,80,78);g.fillStyle='#2b2f3a';for(let i=0;i<3;i++)g.fillRect(160+i*24,-76,14,12);g.fillRect(200,-130,14,40);
  g.fillStyle='#596276';for(let i=0;i<4;i++){g.beginPath();g.arc(-190+i*85,-14,30,Math.PI,0);g.fill()}g.restore()}
function drone(x,y,s,t){g.save();g.translate(x,y);g.scale(s,s);g.rotate(0.35);g.fillStyle='#20242e';g.beginPath();g.moveTo(-60,0);g.lineTo(50,-8);g.lineTo(70,0);g.lineTo(50,8);g.closePath();g.fill();
  g.beginPath();g.moveTo(-10,0);g.lineTo(-40,-45);g.lineTo(-25,-45);g.lineTo(20,0);g.lineTo(-25,45);g.lineTo(-40,45);g.closePath();g.fill();g.fillStyle=RED;g.beginPath();g.arc(66,0,5+2*Math.sin(t*20),0,7);g.fill();g.restore()}
function boom(x,y,e){if(e<0)return;const f=cl(1-e/0.25);if(f>0){g.fillStyle=`rgba(255,220,120,${f})`;g.beginPath();g.arc(x,y,40+e*500,0,7);g.fill()}
  for(let i=0;i<5;i++){const p=((e*0.5+i*0.2)%1);g.fillStyle=`rgba(60,60,70,${0.55*(1-p)})`;g.beginPath();g.arc(x-20+i*12+Math.sin(i)*10,y-20-p*200,30+p*50,0,7);g.fill()}
  const fl=0.8+0.2*Math.sin(e*30);g.fillStyle='#ff7a1a';g.beginPath();g.moveTo(x-40,y+10);g.quadraticCurveTo(x,y-70*fl,x+40,y+10);g.fill();g.fillStyle='#ffd34d';g.beginPath();g.moveTo(x-20,y+10);g.quadraticCurveTo(x,y-35*fl,x+20,y+10);g.fill()}
function barrel(x,y,s){g.save();g.translate(x,y);g.scale(s,s);g.fillStyle='#1d1f26';rrp(-55,-80,110,160,14);g.strokeStyle='#3a3f4c';g.lineWidth=6;for(const yy of [-45,45]){g.beginPath();g.moveTo(-55,yy);g.lineTo(55,yy);g.stroke()}
  g.fillStyle='#ffd34d';g.font='900 30px MXB';g.textAlign='center';g.fillText('ÖL',0,12);g.restore()}
function cal(x,y,m,d,col){g.fillStyle='#fff';rrp(x,y,240,240,16);g.fillStyle=col;rrp(x,y,240,70,16);g.fillRect(x,y+50,240,20);g.fillStyle='#fff';g.font='900 38px MXB';g.textAlign='center';g.fillText(m,x+120,y+50);
  g.fillStyle='#223';g.font='900 110px MXB';g.fillText(d,x+120,y+190)}
function piggy(x,y,s){g.save();g.translate(x,y);g.scale(s,s);g.fillStyle='#f4a7b9';g.beginPath();g.ellipse(0,0,130,95,0,0,7);g.fill();g.beginPath();g.arc(-120,-10,38,0,7);g.fill();
  g.fillStyle='#e08aa0';g.beginPath();g.ellipse(-150,-10,16,22,0,0,7);g.fill();g.fillStyle='#f4a7b9';for(const xx of [-70,60])g.fillRect(xx,70,30,50);g.beginPath();g.moveTo(-60,-80);g.lineTo(-30,-130);g.lineTo(-10,-80);g.fill();
  g.fillStyle='#223';g.beginPath();g.arc(-95,-35,8,0,7);g.fill();g.fillStyle='#8a4a5a';g.fillRect(-30,-96,70,12);g.restore()}
function house(x,y,s){g.save();g.translate(x,y);g.scale(s,s);g.fillStyle='#d9dde6';g.fillRect(-110,-60,220,160);g.fillStyle=RED;g.beginPath();g.moveTo(-140,-60);g.lineTo(0,-170);g.lineTo(140,-60);g.fill();
  g.fillStyle='#596276';g.fillRect(-25,20,50,80);g.fillStyle='#7fb3ff';g.fillRect(-90,-30,50,40);g.fillRect(40,-30,50,40);g.restore()}
// ---------- Kästchen-Szenen ----------
function s_br(lt){bg('#13233a','#0b1626');g.fillStyle='#c9ced8';g.fillRect(200,230,560,230);for(let i=0;i<7;i++){g.fillStyle='#aeb5c2';g.fillRect(228+i*76,260,34,200)}
  g.fillStyle='#dfe3ea';g.beginPath();g.moveTo(180,230);g.lineTo(780,230);g.lineTo(480,150);g.fill();
  for(let i=0;i<5;i++){const a=cl((lt-0.1-i*0.08)/0.15);if(a<=0)continue;g.save();g.globalAlpha=a;g.translate(300+i*90,520);g.fillStyle='#2a2f3a';g.fillRect(-6,-60,12,60);g.fillStyle=ACC;rrp(-18,-95,36,40,8);g.restore()}
  stamp(lt,0.45,'ZUGESTIMMT',ACC,480,320,-0.1);lbl('Bundesrat heute',ACC)}
function s_jan(lt){bg('#121a33','#0b1020');cal(120,150,'JANUAR','6',RED);
  g.fillStyle='#d0d4dc';rrp(560,150,200,330,18);g.fillStyle='#14202e';rrp(585,180,150,90,8);g.fillStyle='#ffd34d';g.font='900 44px MXB';g.textAlign='center';g.fillText('MAX',660,240);
  g.fillStyle='#222';g.fillRect(770,270,18,160);const ly=120;g.save();g.setLineDash([20,12]);g.strokeStyle=RED;g.lineWidth=8;g.beginPath();g.moveTo(520,ly);g.lineTo(900,ly);g.stroke();g.restore();
  const k=eo(cl((lt-0.2)/0.5));arrowUD(850,ly+150-k*80+(lt>0.7?Math.sin(lt*10)*6:0),0.9,true,'#ffd34d');lbl('Staatlicher Höchstpreis',ACC)}
function s_spikes(lt){bg('#121a33','#0b1020');const x0=80,x1=880,yb=500,cap=230,N=40;const pr=cl(lt/1.4);
  const f=i=>{const u=i/N;return 380-90*u-150*Math.max(0,Math.sin(u*Math.PI*5))**6-60*Math.sin(u*31)*0.3};
  g.save();g.setLineDash([22,12]);g.strokeStyle=RED;g.lineWidth=7;g.beginPath();g.moveTo(x0,cap);g.lineTo(x1,cap);g.stroke();g.restore();
  g.fillStyle=RED;g.font='900 34px MXB';g.textAlign='right';g.fillText('DECKEL',x1,cap-18);
  g.lineWidth=8;g.lineJoin='round';const n=Math.floor(N*pr);
  g.strokeStyle='rgba(255,255,255,0.25)';g.beginPath();for(let i=0;i<=n;i++){const x=x0+(x1-x0)*i/N;i?g.lineTo(x,f(i)):g.moveTo(x,f(i))}g.stroke();
  g.strokeStyle='#ffd34d';g.beginPath();for(let i=0;i<=n;i++){const x=x0+(x1-x0)*i/N,y=Math.max(cap,f(i));i?g.lineTo(x,y):g.moveTo(x,y)}g.stroke();
  for(let i=1;i<=n;i++)if(f(i)<cap-30&&f(i)<=f(i-1)&&f(i)<=f(i+1)){const x=x0+(x1-x0)*i/N;g.fillStyle=RED;g.beginPath();g.arc(x,cap,12,0,7);g.fill()}
  g.fillStyle='rgba(255,255,255,0.5)';g.fillRect(x0,yb,x1-x0,4);lbl('Bremst nur Preisspitzen')}
function s_compare(lt){bg('#121a33','#0b1020');const yb=500;const a=eo(cl(lt/0.6)),b=eo(cl((lt-0.4)/0.6));
  g.fillStyle=ACC;g.fillRect(220,yb-330*a,200,330*a);g.fillStyle='#f2a34a';g.fillRect(540,yb-110*b,200,110*b);
  g.fillStyle='#fff';g.font='900 38px MXB';g.textAlign='center';g.fillText('TANKRABATT',320,yb+50);g.fillText('DECKEL',640,yb+50);
  g.fillStyle='rgba(255,255,255,0.5)';g.fillRect(150,yb,660,4);if(lt>1.0){g.save();g.translate(640,yb-180);const s=back(cl((lt-1)/0.35));g.scale(s,s);g.font='900 120px MXB';g.fillStyle=RED;g.fillText('<',0,40);g.restore()}
  lbl('Spart weniger',RED)}
function o_drone(lt){bg('#123a55','#071a2a');g.strokeStyle='rgba(255,255,255,0.12)';g.lineWidth=3;for(let r=0;r<5;r++){const y=380+r*45;g.beginPath();for(let x=0;x<=960;x+=20){const yy=y+Math.sin(x/60+lt*3+r)*5;x?g.lineTo(x,yy):g.moveTo(x,yy)}g.stroke()}
  tanker(420,380,1.1,lt);const k=cl(lt/0.6);if(lt<0.62){drone(lerp(980,470,eio(k)),lerp(40,340,eio(k)),1.1,lt);drone(lerp(1100,300,eio(cl((lt-0.15)/0.6))),lerp(-30,330,eio(cl((lt-0.15)/0.6))),0.9,lt)}
  boom(470,360,lt-0.6);lbl('Angriff vor dem Irak',RED)}
function o_chart(lt){bg('#0c1f17','#08130e');const sx=90,sy=100,sw=780,sh=380;g.fillStyle='#0b1020';rrp(sx-12,sy-12,sw+24,sh+24,12);g.fillStyle='#10261c';g.fillRect(sx,sy,sw,sh);upChart(sx,sy,sw,sh,lt,0,1.4,ACC);
  barrel(150,380,0.8);g.fillStyle='#fff';g.font='900 52px MXB';g.textAlign='right';g.fillText('BRENT',sx+sw-24,sy+70);lbl('Ölpreis steigt',ACC)}
function o_fear(lt){bg('#123a55','#071a2a');tanker(330,330,0.75,lt);
  for(let i=0;i<4;i++){const a=1-cl((lt-0.3-i*0.25)/0.25);g.save();g.globalAlpha=Math.max(0.15,a);barrel(620+i*80,300,0.6);g.restore()}
  g.save();g.setLineDash([18,12]);g.strokeStyle='#fff';g.lineWidth=5;g.beginPath();g.moveTo(560,420);g.lineTo(900,420);g.stroke();g.restore();
  g.save();g.translate(760,150+Math.sin(lt*5)*10);const s=back(cl((lt-0.9)/0.35));g.scale(s,s);g.font='900 150px MXB';g.textAlign='center';g.fillStyle='#f2a34a';g.fillText('?',0,50);g.restore();
  lbl('Angst: weniger Öl',RED)}
function o_tanks(lt){bg('#141c2c','#0b111d');for(let i=0;i<3;i++){const x=150+i*250,lev=0.8-0.35*eo(cl((lt-0.2-i*0.1)/0.9));g.fillStyle='#596276';rrp(x,180,180,300,12);
  g.fillStyle='#1d1f26';g.fillRect(x+12,192+276*(1-lev),156,276*lev);g.strokeStyle='#c9ced8';g.lineWidth=6;g.strokeRect(x,180,180,300);
  g.fillStyle='#c9ced8';g.beginPath();g.ellipse(x+90,180,90,22,0,0,7);g.fill()}
  arrowUD(870,300+Math.sin(lt*5)*10,1.1,false,RED);g.fillStyle='#fff';g.font='900 44px MXB';g.textAlign='center';g.fillText('USA',870,180);lbl('US-Vorräte gesunken',RED)}
function e_rate(lt){bg('#13233a','#0b1626');g.fillStyle='#0b1020';rrp(170,130,620,300,20);g.fillStyle='#14202e';rrp(195,155,570,250,12);
  const k=cl((lt-0.35)/0.25);g.save();g.beginPath();g.rect(195,155,570,250);g.clip();g.font='900 150px MXB';g.textAlign='center';g.fillStyle='rgba(255,255,255,0.5)';g.fillText('2,50 %',480,340-k*250);
  g.fillStyle='#ffd34d';g.fillText('2,75 %',480,340+(1-k)*250);g.restore();if(lt>0.6)arrowUD(860,280+Math.sin(lt*6)*8,1,true,'#ffd34d');
  g.fillStyle='#fff';g.font='800 34px MXE';g.textAlign='center';g.fillText('EINLAGENZINS',480,490);lbl('EZB erhöht',ACC)}
function e_steps(lt){bg('#13233a','#0b1626');const M=['JUNI','SEPT','DEZ'];for(let i=0;i<3;i++){const a=cl((lt-i*0.3)/0.25);if(a<=0)continue;g.save();g.globalAlpha=a;const x=200+i*200,h=90+i*90;
  g.fillStyle=i==2?'#ffd34d':'#5c6f8a';g.fillRect(x,480-h,170,h);g.fillStyle='#fff';g.font='900 48px MXB';g.textAlign='center';g.fillText((i+1)+'.',x+85,470-h);g.font='800 32px MXE';g.fillText(M[i],x+85,525);g.restore()}
  if(lt>1)arrowUD(860,250+Math.sin(lt*5)*10,1,true,'#ffd34d');lbl('3. Erhöhung 2026')}
function e_kredit(lt){bg('#1a0d12','#0d0609');house(300,330,1.2);doc(640,300,1.3,'KREDIT');
  arrowUD(820,320-((lt*140)%120),1,true,RED);lbl('Kredite werden teurer',RED)}
function e_spar(lt){bg('#0c1f17','#08130e');piggy(420,330,1.4);for(let i=0;i<4;i++){const p=((lt*1.1+i*0.25)%1);coin(430+Math.sin(i*2)*20,lerp(-40,200,p),36,lt*6+i)}
  lbl('Sparer: etwas mehr Zinsen',ACC)}
function initBeats18(){const C=C8;Object.assign(BEATS||(BEATS={}),{
 sprL:[[C.P0,full(sceneSprit,0)],[C.BR,s_br],[C.AB,s_jan],[C.WAR,q_mark(full(sceneSprit,3))],[C.SILV,t_rabatt],[C.STEU,t_pump],[C.ABER,s_spikes],[C.SOVIEL,s_compare]],
 oelL:[[C.P1,full(sceneOil,0)],[C.DROH,o_drone],[C.STG,o_chart],[C.GR,o_fear],[C.USA,o_tanks]],
 ezbL:[[C.P2,full(sceneEZB,0)],[C.LZ,e_rate],[C.DRIT,e_steps],[C.KRED,e_kredit],[C.SPAR,e_spar]]})}
function live18(id){const f=live(id);return t=>{if(!BEATS||!BEATS[id])initBeats18();f(t)}}
SCENES.sprL=live18('sprL');SCENES.oelL=live18('oelL');SCENES.ezbL=live18('ezbL');
// ---------- Ablauf ----------
function story18(t,o){g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,W,H);const T3=o.T3,T4=T3+0.4;
  if(t<T3){const k=(t-o.S)/(T3-o.S),z=1+0.08*k;g.save();g.translate(540,900);g.scale(z,z);g.translate(-540,-900+150);o.full(t-o.S);g.restore();bigTitle(t,o.tt,o.small,o.big,o.col);header(t,o.h);return}
  const k=cl((t-T4)/8);CAM={lon:o.lon,lat:o.lat,z:o.z+0.2*eio(k)+punch(t,o.punch)*0.12,cx:540,cy:o.cy||1150};
  drawMap();if(o.geo)outline(o.geo,eio((t-T3)/(T4-T3)),o.ocol);vignette(0.6);const p=cardFromFull(o.key,t,T3,T4);
  for(const q of o.pins){if(t<q.t)continue;const a=cl((t-q.t)/0.25);const [px,py]=scr(...q.ll);if(q.link&&p>=1)link(px,py,540,CY+CW/3.24,a);pin(px,py,t,q.col||RED,a);pinLabel(px,py,q.label,a)}
  o.extra(t);header(t,o.h)}
function draw(t){
  if(t<S0){HOFF=0;SUBS=SUBS_OLD;hook18(t)}
  else{HOFF=0;SUBS=SUBS18;const C=C8;
    if(t<C.P1)story18(t,{S:S0,T3:C.BR-0.07,full:sceneSprit,tt:S0+0.05,small:'Bundesrat · heute',big:'PREISDECKEL',col:ACC,h:0,key:'sprL',lon:10.6,lat:52.6,z:6.75,geo:GEO.de,ocol:'rgba(46,229,157,0.45)',punch:[C.AB,C.N17],
      pins:[{ll:BER,label:'Bundesrat',t:C.BR+0.3,link:1}],extra:t=>{bigNum(t,C.AB,'6. JANUAR','HÖCHSTPREIS STARTET',540,1010,ACC,C.N17-0.1);bigNum(t,C.N17,'+17 ct','STEUER PRO LITER · KNAPP',540,1010,RED);
        if(t<C.ABER){band(t,C.BR+0.2,'Bundesrat stimmt zu',540,1165,'#159a5e');band(t,C.SILV,'Tankrabatt endet an Silvester',560,1240,'#b3261e')}
        else{band(t,C.ABER,'Deckel bremst nur Preisspitzen',540,1165,'#1f4fb8');band(t,C.SOVIEL,'Spart weniger als der Rabatt',560,1240,'#b3261e')}}});
    else if(t<C.P2)story18(t,{S:C.P1,T3:C.DROH-0.07,full:sceneOil,tt:C.P1+0.05,small:'Ölpreis · Brent',big:'STEIGT',col:RED,h:1,key:'oelL',lon:50.2,lat:28.6,z:6.45,punch:[C.DREI],
      pins:[{ll:IRQ,label:'Irak',t:C.DROH+0.3,link:1}],extra:t=>{bigNum(t,C.DREI,'+2,8 %','ÖLPREIS BRENT · 88,60 $',540,1010,RED);
        if(t<C.GR)band(t,C.DROH+0.2,'Drohnen greifen Tanker an',540,1165,'#b3261e');
        else{band(t,C.GR,'Angst: weniger Öl kommt an',540,1165,'#1f4fb8');band(t,C.USA,'US-Vorräte überraschend gesunken',560,1240,'#b3261e')}}});
    else story18(t,{S:C.P2,T3:C.N275-0.07,full:sceneEZB,tt:C.P2+0.05,small:'EZB · Frankfurt',big:'ZINS ↑',col:'#ffd34d',h:2,key:'ezbL',lon:8.68,lat:50.4,z:7.3,geo:GEO.de,ocol:'rgba(46,140,229,0.45)',punch:[C.N275+0.35],
      pins:[{ll:FRA,label:'EZB',t:C.N275+0.2,link:1}],extra:t=>{bigNum(t,C.N275+0.35,'2,75 %','EINLAGENZINS · AB 23.12.',540,1010,'#ffd34d');
        if(t<C.KRED)band(t,C.DRIT,'Dritte Erhöhung in 2026',540,1165,'#1f4fb8');
        else{band(t,C.KRED,'Kredite werden teurer',540,1165,'#b3261e');band(t,C.SPAR,'Sparer: etwas mehr Zinsen',560,1240,'#159a5e')}}});
    subtitle(t)}
  g.setTransform(1,0,0,1,0,0);followPop(t);
  for(const tt of [S0,C8.P1,C8.P2]){const d=t-tt;if(d>=0&&d<0.08){g.fillStyle=`rgba(255,255,255,${0.25*(1-d/0.08)})`;g.fillRect(0,0,W,H)}}
}
function hook18(t){g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,W,H);const T1=3.0,zin=eio((t-2.3)/0.95);
  CAM={lon:lerp(10.4,BER[0],zin),lat:lerp(51.3,BER[1]-0.35,zin),z:lerp(5.95+0.15*cl(t/2.3),7.2,zin),cx:540,cy:1010};drawMap();outline(GEO.de,1-zin*0.6);vignette();
  const fade=1-cl((t-2.3)/0.4);const [fx,fy]=scr(...FRA),[bx,by]=scr(...BER);
  if(t>0.8){const a=cl((t-0.8)/0.2)*fade;card('oel',t,800,850,(t<1.55?lerp(250,400,back((t-0.8)/0.35)):340),'ÖL ↑',RED,a)}
  if(t>1.55){const a=cl((t-1.55)/0.2)*fade;link(fx,fy,280,1230-100,a);pin(fx,fy,t,RED,a);card('ezb',t,280,1230,(t<2.3?lerp(250,400,back((t-1.55)/0.35)):340),'ZINS ↑',RED,a)}
  let w=(t<0.8?lerp(250,430,back((t-0.02)/0.35)):lerp(340,430,eo((t-2.3)/0.4)));const ccx=540,ccy=lerp(560,640,zin);
  link(bx,by,ccx,ccy+80,1);pin(bx,by,t);
  if(t>=T1){const p=eio((t-T1)/(S0-T1)),h0=w/1.62;const src0=[BAND[0]+60,BAND[1]-60,BAND[2]-120,(BAND[2]-120)/1.62];
    const src=[lerp(src0[0],0,p),lerp(src0[1],-150,p),lerp(src0[2],1080,p),lerp(src0[3],1920,p)];const dst=[lerp(ccx-w/2,0,p),lerp(ccy-h0/2,0,p),lerp(w,1080,p),lerp(h0,1920,p)];drawScene('spr',t,src,dst,lerp(w*0.06,0,p),lerp(6,0,p),0)}
  else card('spr',t,ccx,ccy,w,'SPRIT-DECKEL',ACC,cl(t/0.2));header(t,-1);subtitle(t)}
