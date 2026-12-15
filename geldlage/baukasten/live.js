// ===== LIVE-KARTEN: kleiner Film im Kästchen, Wechsel bei jedem Satz =====
const BW=960,BH=593;
function bg(a,b){const s=g.createLinearGradient(0,0,0,BH);s.addColorStop(0,a);s.addColorStop(1,b);g.fillStyle=s;g.fillRect(-20,-20,BW+40,BH+40)}
function lbl(txt,col='#fff'){g.save();g.font='800 34px MXE';const w=g.measureText(txt).width+30;g.fillStyle='rgba(0,0,0,0.55)';rrp(24,22,w,52,10);g.fillStyle=col;g.textAlign='left';g.fillText(txt,39,60);g.restore()}
function full(fn,off){return lt=>{g.save();g.translate(-60,-410);fn(lt+off);g.restore()}}
function stamp(lt,t0,txt,col,x,y,rot=-0.18){if(lt<t0)return;const k=lt-t0,s=k<0.18?lerp(2.4,1,eo(k/0.18)):1;g.save();g.translate(x,y);g.rotate(rot);g.scale(s,s);g.globalAlpha=cl(k/0.1);
  g.font='900 92px MXB';const w=g.measureText(txt).width+50;g.strokeStyle=col;g.lineWidth=9;rr(-w/2,-62,w,110,14);g.stroke();g.fillStyle=col;g.textAlign='center';g.fillText(txt,0,26);g.restore()}
function coin(x,y,r,rot){g.save();g.translate(x,y);g.scale(Math.cos(rot),1);g.fillStyle='#f2b632';g.beginPath();g.arc(0,0,r,0,7);g.fill();g.strokeStyle='#c88a12';g.lineWidth=r*0.15;g.stroke();g.restore()}
function arrowUD(x,y,s,up,col){g.save();g.translate(x,y);g.scale(s,up?-s:s);g.fillStyle=col;g.beginPath();g.moveTo(-18,-40);g.lineTo(18,-40);g.lineTo(18,0);g.lineTo(40,0);g.lineTo(0,44);g.lineTo(-40,0);g.lineTo(-18,0);g.fill();g.restore()}
function person(x,y,s,c){g.save();g.translate(x,y);g.scale(s,s);g.fillStyle=c;g.beginPath();g.arc(0,-70,34,0,7);g.fill();rr(-48,-30,96,110,40);g.fill();g.restore()}
function bird(x,y,s,t){const f=Math.sin(t*10)*0.6;g.save();g.translate(x,y);g.scale(s,s);g.strokeStyle='#fff';g.lineWidth=5;g.lineCap='round';g.beginPath();g.moveTo(-30,-18*f);g.quadraticCurveTo(-12,-6,0,4);g.quadraticCurveTo(12,-6,30,-18*f);g.stroke();g.restore()}
function chipIcon(x,y,s,glow){g.save();g.translate(x,y);g.scale(s,s);if(glow>0){const r=g.createRadialGradient(0,0,20,0,0,220);r.addColorStop(0,`rgba(46,229,157,${0.5*glow})`);r.addColorStop(1,'rgba(46,229,157,0)');g.fillStyle=r;g.fillRect(-230,-230,460,460)}
  g.fillStyle='#b9bec8';for(let i=0;i<6;i++){const o=-75+i*30;g.fillRect(o-5,-122,10,22);g.fillRect(o-5,100,10,22);g.fillRect(-122,o-5,22,10);g.fillRect(100,o-5,22,10)}
  g.fillStyle='#1a1d24';rrp(-100,-100,200,200,14);g.fillStyle='#2a2f3a';rrp(-80,-80,160,160,8);g.font='900 64px MXB';g.fillStyle='#9aa3b5';g.textAlign='center';g.fillText('KI',0,22);g.restore()}
function server(x,y,t,k,lit){g.fillStyle='#151b29';g.fillRect(x,y,120,230);for(let r=0;r<6;r++){const on=lit&&Math.sin(t*8+k*2+r*1.3)>-0.3;g.fillStyle=on?'#2EE59D':'#1f3a33';g.fillRect(x+12,y+16+r*36,12,10);g.fillStyle='#39445e';g.fillRect(x+34,y+16+r*36,72,10)}}
function doc(x,y,s,txt,col='#fff'){g.save();g.translate(x,y);g.scale(s,s);g.fillStyle=col;g.shadowColor='rgba(0,0,0,0.4)';g.shadowBlur=14;rrp(-70,-90,140,180,8);g.shadowBlur=0;g.fillStyle='#c9ced8';for(let i=0;i<5;i++)g.fillRect(-48,-40+i*22,96,8);g.fillStyle='#223';g.font='900 26px MXB';g.textAlign='center';g.fillText(txt,0,-56);g.restore()}
// ---- EURO ----
function e_river(lt){bg('#16324f','#0d1f33');g.fillStyle='#2f6e3c';g.fillRect(0,0,BW,BH);
  g.fillStyle='#3f8fd9';g.beginPath();for(let x=0;x<=BW;x+=20)g.lineTo(x,330+60*Math.sin(x/160));for(let x=BW;x>=0;x-=20)g.lineTo(x,430+60*Math.sin(x/160));g.fill();
  g.strokeStyle='rgba(255,255,255,0.45)';g.lineWidth=4;for(let k=0;k<3;k++){g.beginPath();for(let x=0;x<=BW;x+=16){const y=360+k*28+60*Math.sin(x/160)+5*Math.sin(x/30-lt*6+k);x?g.lineTo(x,y):g.moveTo(x,y)}g.stroke()}
  for(let i=0;i<5;i++){const x=((lt*230+i*230)%1200)-120,y=120+i*28+Math.sin(lt*2+i)*14;bird(x,y,1.1-i*0.08,lt+i)}
  lbl('Flüsse & Vögel')}
function e_design(lt){bg('#3a2e22','#1f1812');g.fillStyle='#f1ead8';rrp(200,110,560,330,10);
  const p=cl(lt/1.3),per=2*(480+250);g.save();g.strokeStyle='#d9741f';g.lineWidth=7;g.setLineDash([per*p,per]);rr(240,150,480,250,16);g.stroke();g.restore();
  if(lt>0.8){g.save();g.globalAlpha=cl((lt-0.8)/0.4);g.translate(500,290);g.scale(0.7,0.7);g.globalAlpha*=0.9;stork(0,0,0.9,lt);g.restore()}
  const a=p*per;let px,py;if(a<480){px=240+a;py=150}else if(a<730){px=720;py=150+(a-480)}else if(a<1210){px=720-(a-730);py=400}else{px=240;py=400-(a-1210)}
  if(p>=1){px=520+Math.sin(lt*9)*30;py=300+Math.cos(lt*7)*20}
  g.save();g.translate(px,py);g.rotate(-0.7);g.fillStyle='#f2c230';g.fillRect(-6,-110,12,100);g.fillStyle='#333';g.beginPath();g.moveTo(-6,-10);g.lineTo(6,-10);g.lineTo(0,6);g.fill();g.restore();
  lbl('Atelier · Regensburg')}
function e_stork(lt){bg('#15203a','#2b3d5e');const s=1+0.06*cl(lt/2);g.save();g.translate(480,300);g.scale(s,s);note(0,0,620,330,-0.03,'#d9741f','#f2a34a','50',true,lt);g.restore();
  for(let i=0;i<6;i++){const a=lt*2+i;g.fillStyle=`rgba(255,240,180,${0.5+0.5*Math.sin(a*3)})`;g.beginPath();g.arc(480+Math.cos(i*1.1)*360,300+Math.sin(i*1.7)*190,5,0,7);g.fill()}lbl('Neuer 50er','#f2a34a')}
function e_why(lt){bg('#15203a','#2b3d5e');note(480,330,480,255,0,'#7f8c8d','#b3c0b9','50',false,lt);g.save();g.translate(480,230+Math.sin(lt*5)*12);g.rotate(Math.sin(lt*3)*0.12);const s=back(lt/0.35);g.scale(s,s);
  g.font='900 300px MXB';g.textAlign='center';g.fillStyle='#f2a34a';g.lineWidth=12;g.strokeStyle='rgba(0,0,0,0.5)';g.strokeText('?',0,100);g.fillText('?',0,100);g.restore()}
function e_years(lt){bg('#13233a','#0b1626');const y0=380,xs=[160,480,800],Y=['2002','2013','2030er'],p=cl(lt/1.3)*2;
  g.strokeStyle='#5c6f8a';g.lineWidth=8;g.beginPath();g.moveTo(100,y0);g.lineTo(860,y0);g.stroke();g.strokeStyle=ACC;g.beginPath();g.moveTo(100,y0);g.lineTo(lerp(160,800,p/2),y0);g.stroke();
  for(let i=0;i<3;i++){const a=cl((p-i)*3+1);if(a<=0)continue;g.save();g.globalAlpha=a;g.fillStyle=i==2?ACC:'#fff';g.beginPath();g.arc(xs[i],y0,16,0,7);g.fill();
    g.font='900 58px MXB';g.textAlign='center';g.fillText(Y[i],xs[i],y0+90);note(xs[i],y0-130+(1-back(a))*40,230,122,0,['#6b7b8c','#2f5ea8','#d9741f'][i],['#a7b3bd','#5c8fd6','#f2a34a'][i],'50',i==2,lt);g.restore()}
  lbl('Neue Scheine alle 10–15 Jahre')}
function e_renew(lt){bg('#15203a','#2b3d5e');const p=eio(cl(lt/0.9));note(480-p*700,300,560,300,-0.1*p,'#2f5ea8','#5c8fd6','50',false,lt);note(480+(1-p)*700,300,560,300,0,'#d9741f','#f2a34a','50',true,lt);
  if(p>0.9)for(let i=0;i<8;i++){const a=i/8*6.28,r=300+40*Math.sin(lt*4+i);g.fillStyle='rgba(255,230,150,0.8)';g.beginPath();g.arc(480+Math.cos(a)*r,300+Math.sin(a)*r*0.55,6,0,7);g.fill()}lbl('ALT → NEU')}
function e_fake(lt){bg('#2a1416','#140909');g.fillStyle='#3b4252';rrp(300,360,360,170,16);g.fillStyle='#22262f';g.fillRect(330,350,300,20);g.fillStyle='#ff5a4a';g.beginPath();g.arc(620,400,8,0,7);g.fill();
  for(let i=0;i<3;i++){const k=((lt*1.1+i/3)%1);g.save();g.globalAlpha=1-cl((k-0.8)/0.2);note(480+k*40-i*10,350-k*200,300,160,-0.05+i*0.04,'#8a6a40','#b89a6a','50',false,lt);g.restore()}
  const mx=480+Math.sin(lt*2.2)*120,my=220+Math.cos(lt*1.6)*40;g.strokeStyle='#ddd';g.lineWidth=12;g.beginPath();g.arc(mx,my,70,0,7);g.stroke();g.beginPath();g.moveTo(mx+50,my+50);g.lineTo(mx+110,my+110);g.stroke();
  stamp(lt,0.9,'FALSCH',RED,480,250);lbl('Fälscher','#ff8a80')}
function e_valid(lt){bg('#15203a','#2b3d5e');note(480,300,560,300,0,'#2f5ea8','#5c8fd6','50',false,lt);stamp(lt,0.25,'GÜLTIG',ACC,480,300,-0.12);lbl('Alte Scheine')}
// ---- PUMA ----
function p_warn(lt){full(scenePuma,3.42+1.2)(lt);const a=0.6+0.4*Math.sin(lt*10);g.save();g.translate(480,280);g.scale(1+0.05*Math.sin(lt*10),1+0.05*Math.sin(lt*10));g.globalAlpha=a;
  g.fillStyle='#ffcc00';g.beginPath();g.moveTo(0,-150);g.lineTo(160,120);g.lineTo(-160,120);g.closePath();g.fill();g.fillStyle='#111';g.font='900 190px MXB';g.textAlign='center';g.fillText('!',0,100);g.restore();lbl('Gewinnwarnung','#ffcc00')}
function p_price(lt){bg('#1a0d12','#0d0609');const sx=80,sy=150,sw=800,sh=330;g.fillStyle='#2a0b10';g.fillRect(sx,sy,sw,sh);downChart(sx,sy,sw,sh,lt,0,1.6);
  if(lt>1.2){const s=back((lt-1.2)/0.3);g.save();g.translate(650,250);g.scale(s,s);g.font='900 110px MXB';g.textAlign='center';g.fillStyle=RED;g.lineWidth=8;g.strokeStyle='rgba(0,0,0,0.6)';g.strokeText('18,64 €',0,0);g.fillText('18,64 €',0,0);g.restore()}lbl('Puma-Aktie',RED)}
function p_ship(lt){bg('#0c2540','#0a1a2e');g.fillStyle='#2f6e3c';g.beginPath();g.ellipse(120,300,200,230,0,0,7);g.fill();g.beginPath();g.ellipse(880,280,150,170,0,0,7);g.fill();
  g.font='800 34px MXE';g.fillStyle='#fff';g.textAlign='center';g.fillText('NORDAMERIKA',170,140);g.fillText('PUMA',830,140);
  g.strokeStyle='rgba(255,255,255,0.6)';g.lineWidth=5;g.setLineDash([16,12]);g.lineDashOffset=-lt*60;g.beginPath();g.moveTo(240,300);g.quadraticCurveTo(480,140,760,300);g.stroke();g.setLineDash([]);
  const k=(lt*0.6)%1,x=lerp(760,240,k),y=300-160*4*k*(1-k)*0.85;doc(x,y,0.6,'LIZENZ');lbl('Lizenzpartner')}
function p_unpaid(lt){bg('#1a0d12','#0d0609');doc(330,310,1.6,'RECHNUNG');
  g.fillStyle='#3b4252';rrp(560,260,300,200,16);g.fillStyle='#22262f';rrp(590,200,240,70,8);g.fillStyle='#7cf';g.font='900 44px MXB';g.textAlign='center';g.fillText('0,00',710,250);
  for(let i=0;i<3;i++){const y=((lt*0.9+i/3)%1)*300+100;g.globalAlpha=0.6;coin(710+i*30-30,y,18,lt*4+i);g.globalAlpha=1}
  stamp(lt,0.5,'UNBEZAHLT',RED,330,300);lbl('Partner zahlt nicht','#ff8a80')}
// ---- ASIEN ----
function a_doubt(lt){bg('#141c2c','#0b111d');for(let i=0;i<3;i++){person(250+i*230,420,1.2,['#5c6f8a','#7a8aa3','#4d5d76'][i]);const a=cl((lt-0.2-i*0.3)/0.2);if(a>0){g.save();g.translate(250+i*230,230+Math.sin(lt*4+i)*10);g.scale(back(a/1),back(a/1));
  g.font='900 120px MXB';g.textAlign='center';g.fillStyle='#f2a34a';g.fillText('?',0,0);g.restore()}}lbl('Anleger zweifeln')}
function a_money(lt){bg('#0d1424','#1b2436');chipIcon(700,300,1.2,0.4+0.3*Math.sin(lt*5));
  for(let i=0;i<7;i++){const k=((lt*0.8+i/7)%1);const x=lerp(80,640,k),y=300+Math.sin(k*3.14)*-120+i*6;g.save();g.translate(x,y);g.rotate(k*2);g.fillStyle='#3c9a5f';rrp(-45,-24,90,48,6);g.fillStyle='#fff';g.font='900 28px MXB';g.textAlign='center';g.fillText('$',0,10);g.restore()}
  if(lt>0.8){g.font='900 150px MXB';g.fillStyle='#f2a34a';g.textAlign='center';g.fillText('?',860,200+Math.sin(lt*5)*10)}lbl('Milliarden für KI')}
function a_sell(lt){bg('#2a0d10','#120506');for(let i=0;i<3;i++){const x=200+i*280,press=(Math.sin(lt*7+i*2)>0.6)?6:0;g.fillStyle='#7a0f14';rrp(x-110,330,220,110,20);g.fillStyle=RED;rrp(x-110,320+press,220,100,20);
  g.fillStyle='#fff';g.font='900 38px MXB';g.textAlign='center';g.fillText('VERKAUF',x,385+press)}
  for(let i=0;i<5;i++){const k=((lt*0.9+i/5)%1);g.save();g.globalAlpha=1-k;chipIcon(150+i*170,lerp(60,300,k),0.35,0);g.restore()}lbl('Chip-Aktien raus',RED)}
function a_nvd(lt){full(sceneNvd,0)(lt);arrowUD(820,200+Math.sin(lt*6)*10,1.2,false,RED);lbl('Nvidia: Jahrestief',RED)}
function a_kospi(lt){bg('#1b1620','#0b0a10');g.fillStyle='#262a38';for(let i=0;i<9;i++){const h=120+((i*67)%5)*40;g.fillRect(60+i*100,BH-h-40,80,h)}
  const sx=180,sy=90,sw=600,sh=230;g.fillStyle='#0b1020';rrp(sx-10,sy-10,sw+20,sh+20,10);g.fillStyle='#2a0b10';g.fillRect(sx,sy,sw,sh);downChart(sx,sy,sw,sh,lt,0,1.4);
  g.font='900 46px MXB';g.fillStyle='#fff';g.textAlign='left';g.fillText('KOSPI',sx+16,sy+52);lbl('Börse Seoul',RED)}
function a_pie(lt){bg('#141c2c','#0b111d');const p=cl(lt/1.0),drop=eio(cl((lt-1.6)/0.6));g.save();g.translate(480,300+drop*40);g.rotate(drop*0.3);
  g.fillStyle='#3a4a63';g.beginPath();g.arc(0,0,200,0,7);g.fill();g.fillStyle=RED;g.beginPath();g.moveTo(0,0);g.arc(0,0,200,-Math.PI/2,-Math.PI/2+Math.PI*p);g.closePath();g.fill();
  g.font='900 60px MXB';g.fillStyle='#fff';g.textAlign='center';g.fillText('½',95,15);g.restore();
  g.font='800 32px MXE';g.fillStyle='#fff';g.textAlign='left';g.fillText('Samsung',715,250);g.fillText('+ SK Hynix',715,290);if(drop>0)arrowUD(160,300,1,false,RED);lbl('Halber Leitindex')}
// ---- ORACLE ----
function o_bars(lt){bg('#0e1426','#1d2a3f');const H=[150,170,190,262];for(let i=0;i<4;i++){const h=H[i]*(i<3?1:cl(lt/0.9));g.fillStyle=i<3?'#3a4a63':ACC;g.fillRect(190+i*160,480-h,110,h)}
  const n=Math.round(38*eo(cl(lt/1.0)));g.font='900 110px MXB';g.fillStyle=ACC;g.textAlign='center';g.fillText('+'+n+' %',480,170);lbl('Umsatz Oracle',ACC)}
function o_ai(lt){bg('#081a14','#0b111d');for(let i=0;i<12;i++){const a=i/12*6.28+lt*0.6;g.strokeStyle=`rgba(46,229,157,${0.25+0.2*Math.sin(lt*4+i)})`;g.lineWidth=10;g.beginPath();g.moveTo(480+Math.cos(a)*170,300+Math.sin(a)*170);g.lineTo(480+Math.cos(a)*(330+30*Math.sin(lt*3+i)),300+Math.sin(a)*(330+30*Math.sin(lt*3+i)));g.stroke()}
  chipIcon(480,300,1.25,0.8+0.2*Math.sin(lt*6));for(let i=0;i<3;i++)arrowUD(150+i*330,470-((lt*120+i*60)%120),0.6,true,ACC);lbl('KI-Boom',ACC)}
function o_contracts(lt){bg('#0e1426','#1d2a3f');for(let k=0;k<5;k++)server(130+k*150,300,lt,k,lt>0.5+k*0.25);
  const N=['Google','Meta','…'];for(let i=0;i<3;i++){const k=cl((lt-i*0.45)/0.9);if(k<=0||k>=1)continue;doc(lerp(-60,520,eio(k))+i*40,lerp(120,330,eio(k)),0.75*(1-0.4*k),N[i])}lbl('Neue Cloud-Verträge',ACC)}
function o_count(lt){bg('#0e1426','#1d2a3f');for(let i=0;i<14;i++){const k=((lt*0.7+i/14)%1);coin(60+(i*137)%860,lerp(-30,BH+30,k),24,lt*5+i)}
  const n=Math.round(42*eo(cl(lt/1.3)));g.save();g.translate(480,330);g.font='900 150px MXB';g.textAlign='center';g.fillStyle=ACC;g.lineWidth=10;g.strokeStyle='rgba(0,0,0,0.6)';g.strokeText(n+' Mrd. $',0,0);g.fillText(n+' Mrd. $',0,0);g.restore();lbl('Neue Verträge',ACC)}
// ---- Ablauf ----
let BEATS=null;
function initBeats(){BEATS={
 eurL:[[C.E0,full(sceneEur,0)],[C.THEMA,e_river],[C.RGB,e_design],[C.FZ,e_stork],[C.WAR,e_why],[C.ALLE,e_years],[C.ERN,e_renew],[C.FAL,e_fake],[C.ALT,e_valid]],
 pumL:[[C.P0,full(scenePuma,3.42)],[C.NACH,p_warn],[C.UNTER,p_price],[C.GRUNDP,p_ship],[C.ZAHLT,p_unpaid]],
 asiL:[[C.A0,full(sceneNvd,0)],[C.ANL,a_doubt],[C.KIF,a_money],[C.SELL,a_sell],[C.NVD,a_nvd],[C.SKOR,a_kospi],[C.DENN,a_pie]],
 orcL:[[C.B0,full(sceneOrc,0)],[C.ACHT,o_bars],[C.KI,o_ai],[C.GOOG,o_contracts],[C.CLOUD,o_count]]}}
function live(id){return (t)=>{if(!BEATS)initBeats();const L=BEATS[id];let i=0;while(i+1<L.length&&t>=L[i+1][0])i++;
  const lt=t-L[i][0],TR=0.22;g.save();g.translate(60,410);g.beginPath();g.rect(0,0,BW,BH);g.clip();
  if(i>0&&lt<TR){const e=eio(lt/TR);g.save();g.translate(-BW*e,0);L[i-1][1](t-L[i-1][0]);g.restore();g.save();g.translate(BW*(1-e),0);L[i][1](lt);g.restore()}
  else L[i][1](Math.max(0,lt));g.restore()}}
SCENES.eurL=live('eurL');SCENES.pumL=live('pumL');SCENES.asiL=live('asiL');SCENES.orcL=live('orcL');
