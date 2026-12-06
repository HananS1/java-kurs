import sys,os,math,json
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
OUT=sys.argv[1]
exec(open(os.path.join(HERE,'render4.py')).read().split('# ============ TIMELINE ============')[0])
T_END=38.0; N=int(T_END*FPS)
EVS.clear()
AREAS=[('out',0,3.0),('mouth',3.0,7.2),('mem',7.2,10.0),('brain',10.0,12.2),('out',12.2,16.6),('gut',16.6,33.0),('out',33.0,38.0)]
R3=np.random.default_rng(5)
def speed(img,s):
    if s: text(img,6,44,s,col=(255,255,255),ol=None)
# ---- mouth section: faster drops ----
DROPS=[]
for i,(bx,tips) in enumerate(NERVES):
    for j,(tx,ty) in enumerate(tips):
        DROPS.append(dict(n=i,tx=tx,ty=ty,x0=tx+R3.uniform(-25,25),t0=3.1+R3.uniform(0,0.8)+j*0.08))
FALL,SEEP=0.6,1.2
for d in DROPS: E_(d['t0'],'fall'); E_(d['t0']+FALL,'land'); E_(d['t0']+FALL+SEEP,'dock')
def section_mouth(t):
    img=SEC.copy(); vessel(img,t,min(max((t-5.8)/0.6,0),1)*0.6)
    glow=[]
    for i in range(3):
        b=sum(1 for d in DROPS if d['n']==i and t>=d['t0']+FALL+SEEP)
        glow.append(min(1,b/2)*(0.8+0.2*(int(t*10)%2)))
    nerves(img,glow)
    a=0.35 if 3.1<t<4.4 else max(0,0.35-(t-4.4)*0.4) if t>=4.4 else 0
    if a>0: beams(img,t,a)
    for d in DROPS:
        p=drop_pos(d,t)
        if p: capsaicin(img,p[0],p[1],glow=(p[2]=='bound'))
    for i in range(3):
        if glow[i]>0.3: pulses(img,t,5.2,99,i)
    for d in DROPS:
        a=t-(d['t0']+FALL+SEEP)
        if 0<=a<0.3:
            r=int(3+a*20); x,y=int(d['tx']),int(d['ty'])-4
            for dx,dy in((1,0),(-1,0),(0,1),(0,-1)):
                for q in range(r-3,r):
                    X,Y=x+dx*q,y+dy*q
                    if 0<=X<W and 0<=Y<H: img[Y,X]=(255,250,200)
            for dx,dy in((1,1),(-1,1),(1,-1),(-1,-1)):
                q=r//2; X,Y=x+dx*q,y+dy*q
                if 0<=X<W and 0<=Y<H: img[Y,X]=(255,230,120)
    return img
# ---- body map (gut journey) ----
def resample(pts,step=1.0):
    out=[pts[0]]
    for a,b in zip(pts,pts[1:]):
        L=math.hypot(b[0]-a[0],b[1]-a[1]); k=max(1,int(L/step))
        for i in range(1,k+1): out.append((a[0]+(b[0]-a[0])*i/k,a[1]+(b[1]-a[1])*i/k))
    return out
def along(P,u): u=min(max(u,0),1); return P[int(u*(len(P)-1))]
ESO=[(135,-10),(135,60),(138,120),(150,170)]
SI=[(128,252),(118,282),(70,296)]
for r,y in enumerate((296,326,356,386)):
    xs=(70,200) if r%2==0 else (200,70)
    SI+=[(xs[0],y),(xs[1],y)]
    if r<3: SI+=[(xs[1]+(12 if r%2==0 else -12),y+15),(xs[1],y+30)]
SI+=[(150,400),(214,412)]
COLON=[(222,420),(236,380),(236,276),(200,268),(80,268),(36,280),(34,400),(60,440),(120,456),(135,470),(135,492)]
VEIN=[(150,346),(112,300),(78,250),(60,220)]
P_ESO=resample(ESO); P_SI=resample(SI); P_COL=resample(COLON); P_VEIN=resample(VEIN)
def make_body():
    img=np.zeros((H,W,3)); img[:]=C('#4A1424'); dither(img,rect((0,0,W,H)),'#561A2C',3)
    for k in range(16):
        y0=R3.uniform(0,H); xs=np.arange(W); ys=(y0+6*np.sin(xs*0.05+k)).astype(int)%H
        img[ys,xs]=C('#5E2034')
    for x0,x1 in((0,8),(262,W)): img[:,x0:x1]=C('#E9B08C'); img[:,x0 if x0 else x1-1]=C('#B9785A')
    vm=line(VEIN,6); blob(img,vm,'#B8283A',shade=0); img[line(VEIN,2)]=C('#E05A6A')
    # liver
    lv=ell((-40,128,142,252)); blob(img,lv,'#8E2E2E',shade=4)
    for k in range(5):
        xs=np.arange(0,140); ys=(150+k*18+4*np.sin(xs*0.08+k)).astype(int); m=np.zeros((H,W),bool); m[ys,xs]=True; m&=lv; img[m]=C('#7A2424')
    blob(img,ell((100,232,120,252)),'#5E8A3A',shade=1)
    # colon
    cm=line(COLON,20); blob(img,cm,'#C9727E',shade=3)
    for i in range(0,len(P_COL),12):
        x,y=P_COL[i]; img[ell((x-3,y-3,x+3,y+3))&cm]=C('#B05E6A')
    # small intestine
    sm=line(SI,13); blob(img,sm,'#F0A6AE',shade=2)
    img[line(SI,3)]=C('#D98892')
    # stomach
    st=ell((140,150,238,252))|ell((118,200,204,264)); blob(img,st,'#E98A9A',shade=4)
    for k in range(5):
        xs=np.arange(130,236); ys=(180+k*14+5*np.sin(xs*0.15+k*2)).astype(int); m=np.zeros((H,W),bool); m[ys,xs]=True; m&=st&sh(st,0,4)&sh(st,0,-4); img[m]=C('#D6707F')
    # esophagus
    es=line(ESO,16); blob(img,es,'#E7909E',shade=2); img[line(ESO,3)]=C('#C96C7C')
    # vein
    return img,st
BODY,STOM=make_body()
ACID=STOM&(YY>232)
def bolus(img,x,y,s=1.0,col='#D8251F'):
    r=int(6*s); m=ell((x-r-2,y-r,x+r+2,y+r)); blob(img,m,col,shade=1)
    if s>0.6: img[int(y)-1:int(y)+1,int(x)-2:int(x)+2]=C('#3E8A2A')
PIECES=[(R3.uniform(-14,14),R3.uniform(-10,10)) for _ in range(6)]
ABS=[dict(i=int(R3.uniform(0.25,0.75)*len(P_SI)),t0=22.6+k*0.26) for k in range(9)]
for a in ABS: E_(a['t0'],'fly'); E_(a['t0']+1.4,'catch')
for k in range(10): E_(18.8+k*0.28,'bubble')
for k in range(6): E_(21.8+k*0.35,'fall')
E_(31.1,'alarm')
def body(t):
    img=BODY.copy()
    churn=18.4<=t<21.8
    if churn: dither(img,ACID,(200,224,106),2,int(t*8))
    else: dither(img,ACID,(170,200,90),3)
    # liver glow
    if 25.0<=t<27.6: blend(img,ell((-40,128,142,252))&~line(VEIN,6),(255,220,90),0.25*(0.6+0.4*math.sin(t*12)))
    # exit glow
    if t>=31.0:
        g=ell((105,430,165,500)); blend(img,g,(255,90,40),0.35*(0.6+0.4*(int(t*8)%2)))
        for k in range(5):
            ph=(t*1.5+k/5)%1; x=int(122+k*6); y=int(478-ph*30); s=3 if ph<0.5 else 2
            img[y:y+s,x:x+s]=C('#FFD23A') if ph<0.4 else C('#FF6A2A')
    if churn:
        for k in range(10):
            st=18.8+k*0.28; u=(t-st)/0.7
            if 0<=u<=1:
                x=150+(k*23)%70; y=248-u*40; img[ell((x-2,y-2,x+2,y+2))]=C('#E9F7A0')
    # bolus / pieces
    if t<18.4:
        u=(t-16.6)/1.8; x,y=along(P_ESO,u); bolus(img,x,y)
    elif t<21.8:
        cx=172+6*math.sin(t*6); cy=214+4*math.cos(t*5)
        if t<21.0: bolus(img,cx,cy,1.0-0.3*(t-18.4)/2.6)
        else:
            for (dx,dy) in PIECES: bolus(img,cx+dx*(t-21.0)/0.8,cy+dy*(t-21.0)/0.8,0.6,'#C7322A')
    elif t<27.4:
        for k,(dx,dy) in enumerate(PIECES):
            u=(t-21.8-k*0.35)/3.0
            if u<0: x,y=172+dx,214+dy
            else: x,y=along(P_SI,u)
            if u<=1.05: bolus(img,x,y,0.6,'#C7322A')
            else: x,y=along(P_COL,0.0); bolus(img,x+k*2,y-k*3,0.6,'#A8362E')
    elif t<31.0:
        for k in range(3):
            u=(t-27.4-k*0.25)/3.4; x,y=along(P_COL,u); bolus(img,x,y,0.6,'#A8362E')
    # absorbed capsaicin to liver
    for a in ABS:
        u=(t-a['t0'])/1.4
        if 0<=u<=1:
            sx,sy=P_SI[a['i']]
            if u<0.3: v=u/0.3; x,y=sx+(150-sx)*v,sy+(346-sy)*v
            else: x,y=along(P_VEIN,(u-0.3)/0.7)
            capsaicin(img,x,y)
        elif 1<u<1+(27.4-a['t0']-1.4)/1.4 and t<27.4:
            capsaicin(img,40+(a['i']%7)*12,170+(a['i']%5)*12)
    return img

def once(t,t0,k):
    if t0<=t<t0+1/FPS: E_(t0,k)
VIG=np.clip(1.15-0.45*(((XX-W/2)/(W/2))**2+((YY-H/2)/(H/2))**2),0.72,1.0)
SHAKES=[(1.6,1.9,3),(7.2+2.2*0.7,7.2+2.2*0.7+0.35,3),(11.1,11.6,4),(12.2,12.5,2),(31.1,31.6,3)]
for a_,b_,_ in SHAKES: E_(a_,'impact')
os.makedirs(OUT,exist_ok=True)
NECK=(135,int(212*1.5+92))
for f in range(N):
    t=f/FPS; spd=''
    if t<3.0:
        crumbs=None; mouth='closed'; chili=(84+int(max(0,1.1-t)*30),184,0)
        if 1.1<=t<1.6: mouth='open'; chili=(84-int((t-1.1)*14),184,0)
        if 1.6<=t<2.1:
            chili=(77,184,96+int((t-1.6)*120)) if t<1.8 else None
            mouth='half' if int((t-1.6)*14)%2 else 'closed'
            crumbs=[(96+v*(t-1.6)*60*math.cos(a),184+(t-1.6)*80*v*math.sin(a)+(t-1.6)**2*300) for a,v in zip(np.linspace(-2.6,0.4,7),np.linspace(0.6,1.4,7))]
            once(t,1.6,'bite')
            for j in range(6): once(t,1.65+j*0.05,'crumb')
        if t>=2.1: chili=None; mouth='half' if int(t*8)%2 else 'closed'
        img=person(t,mouth=mouth,chili=chili,crumbs=crumbs)
        if chili and t<1.6: label(img,t,0.3,1.6,'CHILI',int((chili[0]+40)*1.5),int((chili[1]-4)*1.5+92),ly=150,col=(255,170,150))
        if t>=1.4: spd='SLOW'
        if 2.1<=t:
            if int(t*12)%2==0 or t>2.4: reticle(img,int(MOUTH[0]-26),int(MOUTH[1]-22),int(MOUTH[0]+26),int(MOUTH[1]+22))
            once(t,2.1,'reticle')
        label(img,t,2.1,2.6,'ZUNGE',int(MOUTH[0]),int(MOUTH[1]-22),ly=200)
        if t>=2.6: img=zoom(img,1+((t-2.6)/0.4)**2*14,MOUTH[0],MOUTH[1]); once(t,2.6,'zoom')
    elif t<7.2:
        img=section_mouth(t); spd='SLOW'
        d=DROPS[2]; p=drop_pos(d,t)
        if p: label(img,t,3.2,4.1,'CAPSAICIN = DAS SCHARFE',p[0],p[1],ly=58,col=(255,190,120))
        d=DROPS[5]; p=drop_pos(d,t)
        if p: label(img,t,4.1,5.0,'KRIECHT IN DIE ZUNGE',p[0],p[1],ly=58)
        tx,ty=NERVES[1][1][1]
        label(img,t,5.0,6.3,'HITZE-SENSOR',tx+4,ty,ly=58,col=(200,180,255))
        if t>=6.3:
            if int(t*12)%2==0 or t>6.6: reticle(img,int(tx-18),int(ty-18),int(tx+18),int(ty+18))
            once(t,6.3,'reticle')
        if t>=6.8: img=zoom(img,1+((t-6.8)/0.4)**2*14,tx,ty); once(t,6.8,'zoom')
        if t<3.12: img=glitch(img,f); once(t,3.0,'glitch')
    elif t<10.0:
        C0v=12.0; tv=C0v+(t-7.2)/0.7; tl=tv-C0v
        o=0 if tl<2.2 else min((tl-2.2)/0.3,1)*8
        if tl<1.0: u=tl; cap=(40+30*u,-20+160*u**1.2)
        elif tl<1.8: u=(tl-1.0)/0.8; cap=(70+4*u,140+60*u)
        else: u=min((tl-1.8)/0.2,1); cap=(74+(60-o-74)*u,200)
        if tl>=2.0: cap=(int(60-o),200)
        img=membrane2(tv,int(o),cap=cap,ions=ions_at(tv,C0v+2.6,C0v+3.9) if tl>=2.6 else (),fire=1.0 if tl>=3.6 else 0,glowc=min(1,max(0,(tl-2.2)/0.3))*(0.7+0.3*(int(t*10)%2)))
        spd='SLOW'
        text(img,5,176,'AUSSEN',ol=None); text(img,5,242,'NERV (INNEN)',col=(150,110,40),ol=None)
        label(img,tv,C0v+0.1,C0v+1.0,'DAS SCHARFE',cap[0]+8,cap[1],ly=58,col=(255,190,120))
        label(img,tv,C0v+1.0,C0v+2.1,'RUTSCHT ZUM SENSOR',cap[0]+8,cap[1]+6,ly=58)
        label(img,tv,C0v+2.1,C0v+2.8,'TOR AUF!',135,200,ly=58,col=(255,150,90))
        if tl>=2.8:
            s='TEILCHEN STRÖMEN REIN'; text(img,W//2-tw(s)//2,58,s,ol=None,n=typed(tv,C0v+2.8,s))
        label(img,tv,C0v+3.6,C0v+4.2,'NERV SCHLÄGT ALARM!',135,330,ly=372,col=(255,236,120))
        once(t,7.2+2.0*0.7,'dock'); once(t,7.2+2.2*0.7,'gate')
        for k in range(0,30,3):
            once(t,7.2+(2.6+k*0.05+0.65)*0.7,'ion')
        once(t,7.2+3.6*0.7,'fire')
        if t<7.32: img=glitch(img,f); once(t,7.2,'glitch')
    elif t<12.2:
        tv=20.5+(t-10.0)
        hot=0 if tv<21.6 else min((tv-21.6)/0.3,1)*(0.7+0.3*(int(t*8)%2))
        img=brain2(tv,hot,min(max((tv-21.7)/0.6,0),1)); spd='SLOW'
        label(img,t,10.1,12.2,'NERV ZUM GEHIRN',200,410,ly=372,col=(255,220,140))
        if tv>=21.7: text(img,50,320,'GEHIRN DENKT:',ol=None,n=typed(tv,21.7,'GEHIRN DENKT:'))
        if tv>=21.95: text(img,50,334,'ÜBER 43 °C!',col=(255,90,60),sc=2,ol=(30,10,20),n=typed(tv,21.95,'ÜBER 43 °C!',18))
        for k in range(0,10,2): once(t,10.1+k*0.1,'tick')
        once(t,11.1,'alarm'); once(t,11.2,'therm')
        if t<10.12: img=glitch(img,f); once(t,10.0,'glitch')
    elif t<16.6:
        red=min((t-12.2)/0.6,1)*0.55*(1 if t<15.0 else max(0.3,1-(t-15.0)))
        g=None
        if 13.9<=t<15.6:
            u=min((t-13.9)/0.4,1); g=(130-50*u,210-40*u,1.0 if t<14.4 else max(0.2,1-(t-14.4)/0.9))
            once(t,13.9,'appear')
        mouth='wide' if t<14.2 else 'closed'
        img=person(t,red=red,mouth=mouth,sweat=1.0 if t<15.6 else 0.0,tears=min((t-12.4)/0.5,1) if 12.4<t<15.6 else 0,glass=g,pupil=t>=15.6)
        if t<14.2:
            for k in range(26):
                ph=((t-12.2)*2.4+k/26)%1; x=int(MOUTH[0]+18+ph*120); y=int(MOUTH[1]+math.sin(k*2.3+t*11)*(3+ph*26))
                s_=int(4+ph*7)
                col=(255,240,120) if ph<0.3 else ((255,150,40) if ph<0.6 else (230,60,40))
                if 0<=y<H-s_ and 0<=x<W-s_: img[y:y+s_,x:x+s_]=col
            once(t,12.2,'fire')
        for k in range(8):
            if t>=15.4: break
            ph=((t-12.2)*1.3+k/8)%1; side=-1 if k%2 else 1
            x=int(135+side*(84+ph*24)); y=int(292-ph*70); r=int(3+ph*7)
            pm=ell((x-r,y-r,x+r,y+r)); img[pm]=img[pm]*0.35+255*0.65
        spd='SLOW'
        label(img,t,12.3,13.0,'SCHWITZEN',int(56*1.5),int(118*1.5+92),ly=58,col=(160,225,255))
        label(img,t,13.0,13.9,'TRÄNEN',int(106*1.5),int(160*1.5+92),ly=58,col=(160,225,255))
        if 12.4<=t<13.9:
            s='IN WAHRHEIT: 0 °C WÄRMER'; text(img,W//2-tw(s)//2,140,s,col=(160,225,255),ol=(20,20,40),n=typed(t,12.5,s))
        label(img,t,14.0,15.4,'MILCH FÄNGT DAS SCHARFE',int((g[0]+11)*1.5) if g else 150,int(g[1]*1.5+92) if g else 300,ly=58)
        if 14.4<=t<15.3 and f%6==0: E_(t,'gulp')
        if t>=15.6:
            if int(t*12)%2==0 or t>15.9: reticle(img,NECK[0]-22,NECK[1]-18,NECK[0]+22,NECK[1]+18)
            once(t,15.6,'reticle'); label(img,t,15.6,16.2,'SCHLUCK',NECK[0],NECK[1]-18,ly=300)
        if t>=16.2: img=zoom(img,1+((t-16.2)/0.4)**2*14,NECK[0],NECK[1]); once(t,16.2,'zoom'); once(t,16.25,'gulp')
        if t<12.32: img=glitch(img,f); once(t,12.2,'glitch')
    elif t<33.0:
        img=body(t)
        spd='SLOW' if t<18.4 else ('}} 2 STD' if t<21.8 else ('}} 4 STD' if t<27.4 else '}} 24 STD'))
        x,y=along(P_ESO,(t-16.6)/1.8) if t<18.4 else (0,0)
        label(img,t,16.8,18.4,'SPEISERÖHRE',140,100,ly=58)
        label(img,t,18.5,19.4,'MAGEN',200,170,ly=58)
        label(img,t,19.4,21.8,'SÄURE ZERLEGT DIE CHILI',180,245,ly=58,col=(220,240,140))
        label(img,t,21.9,22.8,'DÜNNDARM',70,296,ly=58)
        label(img,t,22.8,25.0,'DAS SCHARFE GEHT INS BLUT',112,300,ly=58,col=(255,190,120))
        label(img,t,25.0,27.4,'LEBER BAUT ES AB',60,180,ly=58,col=(255,220,120))
        label(img,t,27.6,31.0,'DICKDARM: DIE SCHALE BLEIBT',236,330,ly=58)
        label(img,t,31.1,33.0,'VIEL CHILI? BRENNT AM ENDE NOCHMAL',135,470,ly=58,col=(255,120,80))
        if t<16.72: img=glitch(img,f); once(t,16.6,'glitch')
    else:
        u=min((t-33.0)/2.8,1)
        chili=(117+int(max(0,38.0-t)*60),184,0) if t>=36.6 else None
        img=person(t*6 if t<35.8 else t,chili=chili)
        if t<35.8:
            k=(t-33.0)/2.8; band=poly([(W*(1.4-k*1.8),0),(W*(1.4-k*1.8)+90,0),(W*(1.0-k*1.8)+90,H),(W*(1.0-k*1.8),H)])
            blend(img,~band,(20,30,60),0.25*math.sin(k*math.pi)); spd='}} 24 STD'
        if 33.3<=t<36.6:
            for i_,(ln,cl) in enumerate((('MERKE:',(255,236,120)),('SCHARF IST KEIN',(255,255,255)),('GESCHMACK, SONDERN',(255,255,255)),('EIN SCHMERZ-SIGNAL',(255,150,120)))):
                text(img,W//2-tw(ln,2)//2,78+i_*20,ln,col=cl,sc=2,ol=(30,12,20),n=typed(t,33.3+i_*0.35,ln,30))
        once(t,36.6,'appear')
        if t<33.12: img=glitch(img,f); once(t,33.0,'glitch')
    if t<1.7:
        for i_,ln in enumerate(('WAS CHILI','IN DIR MACHT')):
            text(img,W//2-tw(ln,2)//2,70+i_*20,ln,col=(255,255,255),sc=2,ol=(30,12,20),n=typed(t,0.0+i_*0.25,ln,40))
    if not (t<3.0 or 12.2<=t<16.6 or t>=33.0): img=img*VIG[...,None]
    sh_=0
    for (a,b,amp) in SHAKES:
        if a<=t<b: sh_=amp*(1-(t-a)/(b-a))
    if sh_>0:
        rr=np.random.default_rng(f); img=np.roll(img,(int(rr.integers(-1,2)*sh_),int(rr.integers(-1,2)*sh_)),axis=(0,1))
    speed(img,SPEED_ICON.get(spd,spd))
    Image.fromarray(np.clip(img,0,255).astype(np.uint8)).save(f'{OUT}/f{f:04d}.png')
json.dump(dict(events=sorted(EVS),areas=AREAS,dur=T_END),open(os.path.join(OUT,'events.json'),'w'))
print('done',len(EVS))
