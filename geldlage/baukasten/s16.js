// ================= 16.12.: Dax · Tanken · VW =================
const BER=[13.40,52.52],WOB=[10.79,52.42],EMD=[7.21,53.37],HAN=[9.73,52.37],ZWI=[12.50,50.72];
let C6=null,SUBS16=null;const S0=3.37;
// ---------- Vollbild-Szenen ----------
function sceneDax(t){sky(t,'#151a30','#2a2540');g.fillStyle='#232a3c';g.fillRect(60,300,960,520);
  const sx=120,sy=340,sw=840,sh=280;g.fillStyle='#0b1020';rrp(sx-12,sy-12,sw+24,sh+24,12);g.fillStyle='#2a0b10';g.fillRect(sx,sy,sw,sh);downChart(sx,sy,sw,sh,t,0,2.6);
  g.font='900 64px MXB';g.fillStyle='#fff';g.textAlign='left';g.fillText('DAX',sx+24,sy+74);g.fillStyle=RED;g.textAlign='right';g.fillText('▼',sx+sw-24,sy+74);
  g.fillStyle='#11151f';g.fillRect(60,660,960,90);g.save();g.beginPath();g.rect(60,660,960,90);g.clip();g.font='800 44px MXE';g.textAlign='left';
  const items=[['RHEINMETALL ▼',RED],['BMW ▼',RED],['VW ▼',RED],['SAP ▼',RED],['INFINEON ▲',ACC],['SIEMENS ▼',RED]];let x=1020-((t*220)%1500);
  for(let r=0;r<2;r++)for(const [s,c] of items){g.fillStyle=c;g.fillText(s,x,722);x+=g.measureText(s).width+60}g.restore();ground(t)}
function sceneTank(t){sky(t,'#121a33','#2c3860');g.fillStyle='#e8e8ee';g.fillRect(120,330,840,70);g.fillStyle=RED;g.fillRect(120,392,840,16);
  g.fillStyle='#3a4256';g.fillRect(190,408,28,400);g.fillRect(862,408,28,400);
  for(let k=0;k<2;k++){const x=360+k*300;g.fillStyle='#d0d4dc';rrp(x,520,140,260,14);g.fillStyle='#14202e';rrp(x+18,545,104,70,6);
    const v=(1.70+0.17*eo(cl((t-0.4)/1.6))).toFixed(2).replace('.',',');g.fillStyle='#ffd34d';g.font='900 40px MXB';g.textAlign='center';g.fillText(v,x+70,595);
    g.fillStyle='#222';g.fillRect(x+128,600,16,120);g.fillStyle='#111';rrp(x+110,700,40,40,8)}
  arrowUD(930,520+Math.sin(t*5)*10,1.3,true,RED);ground(t)}
function sceneVW(t){sky(t,'#151a2e','#2b2a44');g.fillStyle='#3a4152';g.fillRect(90,470,900,330);g.fillStyle='#4b5366';
  for(let i=0;i<6;i++){g.beginPath();g.moveTo(90+i*150,470);g.lineTo(240+i*150,400);g.lineTo(240+i*150,470);g.fill()}
  g.fillStyle='#596276';g.fillRect(820,300,60,170);const sm=(t*0.6)%1;g.fillStyle=`rgba(200,200,210,${0.4*(1-sm)})`;g.beginPath();g.arc(850,290-sm*120,30+sm*40,0,7);g.fill();
  g.fillStyle='#ffd34d';for(let r=0;r<2;r++)for(let i=0;i<7;i++)g.fillRect(130+i*120,520+r*90,70,40);
  for(let i=0;i<5;i++){const x=230+i*150,y=760,b=Math.sin(t*6+i)*8;person(x,y,0.8,'#20242e');g.save();g.translate(x+30,y-120+b);g.fillStyle='#8a5a2b';g.fillRect(-4,0,8,90);g.fillStyle=RED;rrp(-60,-60,120,64,6);g.fillStyle='#fff';g.font='900 26px MXB';g.textAlign='center';g.fillText('STREIK?',0,-18);g.restore()}
  ground(t)}
SCENES.dax=sceneDax;SCENES.tnk=sceneTank;SCENES.vwk=sceneVW;
// ---------- Kästchen-Szenen ----------
function q_mark(base){return lt=>{base(lt);g.save();g.translate(780,200+Math.sin(lt*5)*12);g.rotate(Math.sin(lt*3)*0.12);const s=back(lt/0.35);g.scale(s,s);g.font='900 260px MXB';g.textAlign='center';g.fillStyle='#f2a34a';g.lineWidth=12;g.strokeStyle='rgba(0,0,0,0.5)';g.strokeText('?',0,90);g.fillText('?',0,90);g.restore()}}
function d_zins(lt){bg('#1a0d12','#0d0609');const s=0.9+0.1*Math.sin(lt*6);g.save();g.translate(330,300);g.scale(s,s);g.font='900 260px MXB';g.textAlign='center';g.fillStyle=RED;g.fillText('%',0,90);g.restore();
  for(let i=0;i<3;i++)arrowUD(620+i*110,380-((lt*140+i*50)%160),0.9,true,RED);lbl('Angst vor höheren Zinsen',RED)}
function d_ezb(lt){bg('#13233a','#0b1626');g.fillStyle='#8fa3bf';g.fillRect(300,170,260,330);g.fillStyle='#6d82a0';for(let r=0;r<8;r++)for(let c=0;c<4;c++)g.fillRect(320+c*62,190+r*38,40,24);
  g.fillStyle='#fff';rrp(640,170,220,240,16);g.fillStyle=RED;rrp(640,170,220,70,16);g.fillRect(640,220,220,20);g.fillStyle='#fff';g.font='900 40px MXB';g.textAlign='center';g.fillText('MORGEN',750,222);
  g.fillStyle='#223';g.font='900 110px MXB';g.fillText('17',750,355);if(lt>0.3){g.globalAlpha=cl((lt-0.3)/0.2);g.font='900 40px MXB';g.fillStyle='#fff';g.fillText('EZB',430,560)}g.globalAlpha=1;lbl('EZB-Entscheid')}
function d_steps(lt){bg('#13233a','#0b1626');for(let i=0;i<3;i++){const a=cl((lt-i*0.35)/0.25);if(a<=0)continue;g.save();g.globalAlpha=a;const x=200+i*200,h=90+i*90;g.fillStyle=i==2?RED:'#5c6f8a';g.fillRect(x,480-h,170,h);
  g.fillStyle='#fff';g.font='900 48px MXB';g.textAlign='center';g.fillText((i+1)+'.',x+85,470-h);g.restore()}if(lt>1)g.globalAlpha=1;
  if(lt>1.05){g.font='900 70px MXB';g.fillStyle=RED;g.textAlign='center';g.fillText('?',800,200+Math.sin(lt*5)*10)}lbl('Dritte Zinserhöhung?')}
function d_losers(lt){bg('#1a0d12','#0d0609');const N=['RHEINMETALL','BMW','VW'];for(let i=0;i<3;i++){const a=cl((lt-i*0.3)/0.25);if(a<=0)continue;g.save();g.globalAlpha=a;const y=150+i*140;
  g.fillStyle='rgba(255,59,48,0.18)';rrp(120,y,720,110,14);g.fillStyle='#fff';g.font='900 56px MXB';g.textAlign='left';g.fillText(N[i],160,y+75);arrowUD(780,y+55+Math.sin(lt*6+i)*6,0.8,false,RED);g.restore()}lbl('Größte Verlierer',RED)}
function t_pump(lt){bg('#121a33','#0b1020');g.fillStyle='#d0d4dc';rrp(160,120,280,420,20);g.fillStyle='#14202e';rrp(190,160,220,120,8);
  g.fillStyle='#ffd34d';g.font='900 64px MXB';g.textAlign='center';g.fillText('+'+Math.round(17*eo(cl(lt/1.2)))+' ct',300,240);g.fillStyle='#222';g.fillRect(450,280,20,180);
  g.fillStyle='#fff';rrp(580,160,260,260,16);g.fillStyle=RED;rrp(580,160,260,70,16);g.fillRect(580,210,260,20);g.fillStyle='#fff';g.font='900 40px MXB';g.fillText('JANUAR',710,212);g.fillStyle='#223';g.font='900 110px MXB';g.fillText('1',710,360);lbl('Pro Liter',RED)}
function t_rabatt(lt){bg('#121a33','#0b1020');g.fillStyle='#fff';rrp(120,140,260,260,16);g.fillStyle=RED;rrp(120,140,260,70,16);g.fillRect(120,190,260,20);g.fillStyle='#fff';g.font='900 40px MXB';g.textAlign='center';g.fillText('DEZEMBER',250,192);g.fillStyle='#223';g.font='900 110px MXB';g.fillText('31',250,340);
  const k=eio(cl((lt-0.5)/0.6));g.save();g.translate(640+k*120,270+k*260);g.rotate(-0.1+k*0.9);g.fillStyle='#2EE59D';rrp(-170,-60,340,120,14);g.fillStyle='#08301e';g.font='900 40px MXB';g.fillText('TANKRABATT',0,14);g.restore();
  stamp(lt,0.3,'ENDE',RED,640,250);lbl('Rabatt läuft aus',RED)}
function t_bt(lt){bg('#13233a','#0b1626');g.fillStyle='#c9ced8';g.fillRect(220,220,520,240);for(let i=0;i<6;i++){g.fillStyle='#aeb5c2';g.fillRect(250+i*82,250,40,210)}
  g.fillStyle='#dfe3ea';g.beginPath();g.moveTo(200,220);g.lineTo(760,220);g.lineTo(480,140);g.fill();g.strokeStyle='#89b';g.lineWidth=6;g.beginPath();g.arc(480,150,70,Math.PI,0);g.stroke();
  stamp(lt,0.35,'BESCHLOSSEN',ACC,480,330,-0.1);lbl('Bundestag: Preisdeckel')}
function t_br(lt){bg('#13233a','#0b1626');g.fillStyle='#c9ced8';g.fillRect(160,230,420,230);for(let i=0;i<5;i++){g.fillStyle='#aeb5c2';g.fillRect(190+i*80,260,36,200)}
  g.fillStyle='#fff';rrp(640,160,220,240,16);g.fillStyle='#f2a34a';rrp(640,160,220,70,16);g.fillRect(640,210,220,20);g.fillStyle='#fff';g.font='900 36px MXB';g.textAlign='center';g.fillText('FREITAG',750,212);g.fillStyle='#223';g.font='900 110px MXB';g.fillText('18',750,345);
  g.save();g.translate(370,150+Math.sin(lt*5)*10);const s=back(cl(lt/0.35));g.scale(s,s);g.font='900 170px MXB';g.fillStyle='#f2a34a';g.fillText('?',0,60);g.restore();lbl('Bundesrat entscheidet')}
function v_null(lt){bg('#141c2c','#0b111d');g.fillStyle='#f1ead8';rrp(240,80,480,440,12);g.fillStyle='#223';g.font='900 40px MXB';g.textAlign='left';g.fillText('LOHN 2027 + 2028',280,150);
  g.fillStyle='#c9ced8';for(let i=0;i<4;i++)g.fillRect(280,190+i*44,400,14);g.fillStyle='#223';g.font='900 56px MXB';g.fillText('Erhöhung: 0 €',280,440);stamp(lt,0.5,'NULLRUNDE',RED,480,300);lbl('VW-Angebot',RED)}
function v_igm(lt){bg('#2a0d10','#140608');for(let i=0;i<6;i++){const x=110+i*150,b=Math.sin(lt*6+i)*10;person(x,520,0.9,'#2a2f3a');g.save();g.translate(x+30,330+b);g.fillStyle='#8a5a2b';g.fillRect(-4,0,8,110);g.fillStyle=RED;g.beginPath();g.moveTo(4,0);g.quadraticCurveTo(60,20+Math.sin(lt*8+i)*12,110,0);g.lineTo(110,60);g.quadraticCurveTo(60,80+Math.sin(lt*8+i)*12,4,60);g.fill();g.restore()}
  g.save();g.translate(480,170);const s=back(cl((lt-0.9)/0.35));g.scale(s,s);g.font='900 130px MXB';g.textAlign='center';g.fillStyle=ACC;g.lineWidth=10;g.strokeStyle='rgba(0,0,0,0.6)';g.strokeText('+5 %',0,40);g.fillText('+5 %',0,40);g.restore();lbl('IG Metall fordert',ACC)}
function v_strike(lt){bg('#1a1424','#0b0a10');g.fillStyle='#3a4152';g.fillRect(0,160,BW,300);g.fillStyle='#596276';g.fillRect(380,250,200,210);g.strokeStyle='#8a93a5';g.lineWidth=8;for(let i=0;i<6;i++){g.beginPath();g.moveTo(390+i*36,250);g.lineTo(390+i*36,460);g.stroke()}
  for(let i=0;i<7;i++){const x=90+i*130+(i>2?120:0)-(i>2?0:0),b=Math.sin(lt*7+i)*8;if(x>330&&x<630)continue;person(x,560,0.8,'#20242e');g.save();g.translate(x+25,380+b);g.fillStyle='#8a5a2b';g.fillRect(-4,0,8,90);g.fillStyle=RED;rrp(-75,-60,150,64,6);g.fillStyle='#fff';g.font='900 24px MXB';g.textAlign='center';g.fillText('WARNSTREIK',0,-18);g.restore()}
  lbl('Ab Januar',RED)}
function v_cost(lt){bg('#141c2c','#0b111d');const k=cl(lt/1.2);g.fillStyle='#3c9a5f';g.fillRect(140,240,680*(1-0.4*k),110);g.fillStyle='rgba(60,154,95,0.35)';g.fillRect(140+680*(1-0.4*k),240,680*0.4*k,110);
  g.fillStyle='#fff';g.font='900 54px MXB';g.textAlign='left';g.fillText('KOSTEN',170,315);const x=140+680*(1-0.4*k);g.save();g.translate(x,295);g.rotate(Math.sin(lt*14)*0.25);
  g.strokeStyle='#ddd';g.lineWidth=10;g.beginPath();g.arc(-30,-60,26,0,7);g.stroke();g.beginPath();g.arc(-30,60,26,0,7);g.stroke();g.beginPath();g.moveTo(-10,-45);g.lineTo(60,30);g.moveTo(-10,45);g.lineTo(60,-30);g.stroke();g.restore();lbl('VW will sparen')}
function v_plants(lt){bg('#141c2c','#0b111d');const N=['EMDEN','HANNOVER','ZWICKAU'];for(let i=0;i<3;i++){const a=cl((lt-i*0.3)/0.25);if(a<=0)continue;const x=180+i*300;g.save();g.globalAlpha=a;
  g.fillStyle='#4b5366';g.fillRect(x-100,250,200,150);for(let j=0;j<3;j++){g.beginPath();g.moveTo(x-100+j*67,250);g.lineTo(x-33+j*67,205);g.lineTo(x-33+j*67,250);g.fill()}
  g.fillStyle='#fff';g.font='900 38px MXB';g.textAlign='center';g.fillText(N[i],x,460);g.globalAlpha=a*(0.6+0.4*Math.sin(lt*8));g.fillStyle=RED;g.beginPath();g.arc(x,170,22,0,7);g.fill();g.restore()}lbl('3 Werke in Gefahr',RED)}
function initBeats16(){const C=C6;Object.assign(BEATS||(BEATS={}),{
 daxL:[[S0,full(sceneDax,0)],[C.WAR,q_mark(full(sceneDax,3))],[C.ANL,a_doubt],[C.MRD,a_money],[C.ZINS,d_zins],[C.MORG,d_ezb],[C.ERW,d_steps],[C.VERL,d_losers]],
 tnkL:[[C.P1,full(sceneTank,0)],[C.AB,t_pump],[C.GRUND1,t_rabatt],[C.BT,t_bt],[C.ABER,t_br]],
 vwL:[[C.P2,full(sceneVW,0)],[C.VWW,v_null],[C.IGM,v_igm],[C.DROHT,v_strike],[C.GRUND2,v_cost],[C.DREI,v_plants]]})}
function live16(id){const f=live(id);return t=>{if(!BEATS||!BEATS[id])initBeats16();f(t)}}
SCENES.daxL=live16('daxL');SCENES.tnkL=live16('tnkL');SCENES.vwL=live16('vwL');
// ---------- Ablauf ----------
function story(t,o){g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,W,H);const T3=o.T3,T4=T3+0.4;
  if(t<T3){const k=(t-o.S)/(T3-o.S),z=1+0.08*k;g.save();g.translate(540,900);g.scale(z,z);g.translate(-540,-900+150);o.full(t-o.S);g.restore();bigTitle(t,o.tt,o.small,o.big,o.col);header(t,o.h);return}
  const k=cl((t-T4)/8);CAM={lon:o.lon,lat:o.lat,z:o.z+0.2*eio(k)+punch(t,o.punch)*0.12,cx:540,cy:o.cy||1150};
  drawMap();outline(GEO.de,eio((t-T3)/(T4-T3)),o.ocol);vignette(0.6);const p=cardFromFull(o.key,t,T3,T4);
  for(const q of o.pins){if(t<q.t)continue;const a=cl((t-q.t)/0.25);const [px,py]=scr(...q.ll);if(q.link&&p>=1)link(px,py,540,CY+CW/3.24,a);pin(px,py,t,q.col||RED,a);pinLabel(px,py,q.label,a)}
  o.extra(t);header(t,o.h)}
function draw(t){
  if(t<S0){HOFF=0;SUBS=SUBS_OLD;hook16(t)}
  else{HOFF=0;SUBS=SUBS16;const C=C6;
    if(t<C.P1)story(t,{S:S0,T3:C.WAR-0.07,full:sceneDax,tt:S0+0.05,small:'Börse Frankfurt · heute',big:'< 25.000',col:RED,h:0,key:'daxL',lon:10.6,lat:52.6,z:6.75,ocol:'rgba(255,80,80,0.45)',punch:[C.WAR+0.4],
      pins:[{ll:FRA,label:'Börse',t:C.WAR+0.3,link:1}],extra:t=>{bigNum(t,C.WAR+0.35,'−1,27 %','DAX · 24.823 PUNKTE',540,1010,RED,C.MORG-0.1);
        if(t<C.MORG){band(t,C.ANL,'Zweifel: Lohnt sich KI?',540,1165,'#1f4fb8');band(t,C.ZINS,'Angst vor höheren Zinsen',560,1240,'#b3261e')}
        else{band(t,C.MORG,'Morgen: EZB-Entscheid',540,1165,'#1f4fb8');band(t,C.VERL,'Verlierer: Rheinmetall, BMW, VW',560,1240,'#b3261e')}}});
    else if(t<C.P2)story(t,{S:C.P1,T3:C.AB-0.07,full:sceneTank,tt:C.P1+0.05,small:'Tankstelle · ab Januar',big:'TEURER',col:RED,h:1,key:'tnkL',lon:10.6,lat:52.6,z:6.75,ocol:'rgba(255,140,40,0.5)',punch:[C.N17],
      pins:[{ll:BER,label:'Berlin',t:C.BT,link:1}],extra:t=>{bigNum(t,C.N17,'+17 ct','PRO LITER',540,1010,RED);
        if(t<C.ABER){band(t,C.TR,'Tankrabatt endet an Silvester',540,1165,'#b3261e');band(t,C.BT,'Bundestag: Preisdeckel beschlossen',560,1240,'#159a5e')}
        else band(t,C.BR,'Freitag: Bundesrat entscheidet',540,1165,'#1f4fb8')}});
    else story(t,{S:C.P2,T3:C.VWW-0.07,full:sceneVW,tt:C.P2+0.05,small:'Volkswagen · Wolfsburg',big:'STREIK?',col:RED,h:2,key:'vwL',lon:10.6,lat:52.6,z:6.75,ocol:'rgba(46,140,229,0.45)',punch:[C.KEINE,C.FUENF],
      pins:[{ll:WOB,label:'Wolfsburg',t:C.VWW+0.3,link:1},{ll:EMD,label:'Emden',t:C.DREI},{ll:HAN,label:'Hannover',t:C.DREI+0.25},{ll:ZWI,label:'Zwickau',t:C.DREI+0.5}],
      extra:t=>{bigNum(t,C.KEINE,'0 %','VW-ANGEBOT 2027 + 2028',540,1010,RED,C.FUENF-0.1);bigNum(t,C.FUENF,'+5 %','IG METALL FORDERT',540,1010,ACC);
        if(t<C.GRUND2)band(t,C.DROHT,'Warnstreiks ab Januar',540,1165,'#b3261e');else{band(t,C.KOST,'Grund: VW will Kosten senken',540,1165,'#1f4fb8');band(t,C.DREI,'3 Werke in Gefahr',560,1240,'#b3261e')}}});
    subtitle(t)}
  g.setTransform(1,0,0,1,0,0);followPop(t);
  for(const tt of [S0,C6.P1,C6.P2]){const d=t-tt;if(d>=0&&d<0.08){g.fillStyle=`rgba(255,255,255,${0.25*(1-d/0.08)})`;g.fillRect(0,0,W,H)}}
}
function hook16(t){g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,W,H);const T1=3.0,zin=eio((t-2.3)/0.95);
  CAM={lon:lerp(10.4,FRA[0],zin),lat:lerp(51.3,FRA[1]-0.35,zin),z:lerp(5.95+0.15*cl(t/2.3),7.2,zin),cx:540,cy:1010};drawMap();outline(GEO.de,1-zin*0.6);vignette();
  const fade=1-cl((t-2.3)/0.4);const [fx,fy]=scr(...FRA),[bx,by]=scr(...BER),[wx,wy]=scr(...WOB);
  if(t>0.8){const a=cl((t-0.8)/0.2)*fade;link(bx,by,800,850+100,a);pin(bx,by,t,RED,a);card('tnk',t,800,850,(t<1.55?lerp(250,400,back((t-0.8)/0.35)):340),'SPRIT ↑',RED,a)}
  if(t>1.55){const a=cl((t-1.55)/0.2)*fade;link(wx,wy,280,1230-100,a);pin(wx,wy,t,RED,a);card('vwk',t,280,1230,(t<2.3?lerp(250,400,back((t-1.55)/0.35)):340),'STREIK?',RED,a)}
  let w=(t<0.8?lerp(250,430,back((t-0.02)/0.35)):lerp(340,430,eo((t-2.3)/0.4)));const ccx=540,ccy=lerp(560,640,zin);
  link(fx,fy,ccx,ccy+80,1);pin(fx,fy,t);
  if(t>=T1){const p=eio((t-T1)/(S0-T1)),h0=w/1.62;const src0=[BAND[0]+60,BAND[1]-60,BAND[2]-120,(BAND[2]-120)/1.62];
    const src=[lerp(src0[0],0,p),lerp(src0[1],-150,p),lerp(src0[2],1080,p),lerp(src0[3],1920,p)];const dst=[lerp(ccx-w/2,0,p),lerp(ccy-h0/2,0,p),lerp(w,1080,p),lerp(h0,1920,p)];drawScene('dax',t,src,dst,lerp(w*0.06,0,p),lerp(6,0,p),0)}
  else card('dax',t,ccx,ccy,w,'DAX ↓',RED,cl(t/0.2));header(t,-1);subtitle(t)}
