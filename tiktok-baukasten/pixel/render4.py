import sys,os,math,json
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
OUT=sys.argv[1]
_src=open(os.path.join(HERE,'render3.py')).read().split('# =============== TIMELINE')[0]
exec(_src)
T_END=38.0; N=int(T_END*FPS)
R2=np.random.default_rng(23)
EVS=[]
def E_(t,k,once_key=None): EVS.append((round(t,3),k))
AREAS=[('out',0,4.0),('surf',4.0,5.6),('in',5.6,23.5),('out',23.5,28.0),('in',28.0,33.5),('out',33.5,38.0)]

# ---------- drops (section A/B) ----------
DROPS=[]
for i,(bx,tips) in enumerate(NERVES):
    for j,(tx,ty) in enumerate(tips):
        DROPS.append(dict(n=i,tx=tx,ty=ty,x0=tx+R2.uniform(-25,25),t0=6.0+R2.uniform(0,1.4)+j*0.1))
FALL,SEEP=1.0,2.0
def drop_pos(d,t):
    sy=TOP[int(np.clip(d['x0'],0,W-1))]-2
    if t<d['t0']: return None
    u=t-d['t0']
    if u<FALL: return d['x0'],-10+(sy+10)*(u/FALL)**1.5,'fall'
    v=min((u-FALL)/SEEP,1)
    x=d['x0']+(d['tx']-d['x0'])*v+2*math.sin(u*7); y=sy+(d['ty']-4-sy)*v
    return x,y,('seep' if v<1 else 'bound')
for d in DROPS:
    E_(d['t0'],'fall'); E_(d['t0']+FALL,'land'); E_(d['t0']+FALL+SEEP,'dock')
CASEIN=[(R2.uniform(15,255),R2.uniform(10,100),R2.uniform(0,6)) for _ in range(9)]
M0=28.0   # milk section start
for k in range(9): E_(M0+0.4+k*0.08,'fall'); E_(M0+0.4+k*0.08+0.8,'land')
for j in range(len(DROPS)): st=M0+1.6+j*0.3; E_(st,'fly'); E_(st+0.9,'catch')

def section(t,mode):
    img=SEC.copy()
    dil=0
    if mode=='B': dil=min(max((t-18.6)/0.8,0),1)
    if mode=='MILK': dil=max(0,1-max(0,(t-(M0+4.2))/1.0))
    vessel(img,t,dil)
    glow=[0,0,0]
    if mode=='B': glow=[0.8+0.2*(int(t*10)%2)]*3
    if mode=='MILK':
        glow=[(1.0-min(max((t-(M0+3.2)-i*0.4)/1.2,0),1))*(0.8+0.2*(int(t*10)%2)) for i in range(3)]
    nerves(img,glow)
    if mode=='A':
        a=0.35 if 6.0<t<8.4 else max(0,0.35-(t-8.4)*0.3) if t>=8.4 else 0
        if a>0: beams(img,t,a)
        for d in DROPS:
            p=drop_pos(d,t)
            if p: capsaicin(img,p[0],p[1])
    if mode=='B':
        for d in DROPS: capsaicin(img,d['tx'],d['ty']-4,glow=True)
        for i in range(3): pulses(img,t,17.3,99,i)
    if mode=='MILK':
        for k,(cx,cy,ph) in enumerate(CASEIN):
            u=min(max((t-(M0+0.4)-k*0.08)/0.8,0),1)
            x=cx+3*math.sin(t*2+ph); y=-14+(cy+14)*u
            m=ell((x-6,y-5,x+6,y+5)); blob(img,m,'#FFFFFF',ol='#B9BCCB',shade=2)
        for j,d in enumerate(DROPS):
            k=j%len(CASEIN); cx,cy,ph=CASEIN[k]
            st=M0+1.6+j*0.3; u=min(max((t-st)/0.9,0),1)
            if u>=1:
                capsaicin(img,cx+3*math.sin(t*2+ph)+(j%3-1)*5,cy+5); continue
            x=d['tx']+(cx-d['tx'])*u**1.6; y=d['ty']-4+(cy+5-(d['ty']-4))*u**1.6
            capsaicin(img,x,y,glow=(u==0))
        for i in range(3):
            if glow[i]>0.3: pulses(img,t,M0,M0+3.0,i)
    return img

# ---------- membrane close-up (TRPV1) ----------
def make_mem_bg():
    img=np.zeros((H,W,3)); img[:]=C('#F3C2CD')
    pts=np.c_[R2.uniform(0,W,40),R2.uniform(-40,190,40)]
    yy,xx=np.mgrid[0:190,0:W]
    d=(xx[...,None]-pts[:,0])**2+(yy[...,None]-pts[:,1])**2
    o=np.sort(d,axis=-1); b=(np.sqrt(o[...,1])-np.sqrt(o[...,0]))<2.5
    img[:190][b]=C('#E7A7B7')
    dither(img,rect((0,0,W,186)),'#EEB6C3',4)
    img[236:]=C('#FBE7B0'); dither(img,rect((0,236,W,H)),'#F4DB98',3)
    for k in range(10):
        y0=R2.uniform(300,470); xs=np.arange(W); ys=(y0+5*np.sin(xs*0.04+k)).astype(int)
        ok=(ys<H); img[ys[ok],xs[ok]]=C('#EBCF88')
    return img
MEMBG=make_mem_bg()
MY0,MY1=192,232
def membrane2(t,o,cap=None,ions=(),fire=0.0,glowc=0.0):
    img=MEMBG.copy()
    img[MY0:MY1]=C('#F5E6C6')
    gl,gr=118-o,152+o
    for x in range(3,W-8,9):
        if gl-24<x<gr+14: continue
        for k in(2,6): img[MY0+5:MY1-5,x+k]=C('#DCC79C')
        for yh in (MY0,MY1-8):
            h=ell((x,yh,x+8,yh+8)); blob(img,h,'#8FCFE8',ol='#4F8FB0',shade=0); img[yh+2,x+2]=C('#D6F0FA')
    # back subunits
    blob(img,rect((gl+6,174,gr-6,250)),dk(C('#7B5CC9'),0.65),shade=0)
    col=C('#7B5CC9')*(1-glowc)+C('#FF8A3A')*glowc
    for x0,x1 in((gl-22,gl),(gr,gr+22)):
        m=rect((x0,172,x1,252)); blob(img,m,col,shade=3)
        for yy in range(180,250,10): img[yy,x0+3:x1-3]=dk(col,0.78)
    if o<2: blob(img,rect((gl,206,gr,214)),'#4B3196',shade=0)
    else:
        g=ell((gl-40,150,gr+40,274))&~rect((gl-22,172,gr+22,252))&~rect((0,MY0,W,MY1))
        dither(img,g,(255,200,90),2)
    for (x,y,c) in ions:
        x,y=int(x),int(y)
        if 0<=x<W-8 and 0<=y<H-8:
            blob(img,ell((x,y,x+7,y+7)),c,shade=1); img[y+3,x+2:x+5]=255; img[y+2:y+5,x+3]=255
    if fire>0:
        for k in range(4):
            xs=np.arange(10,W-10); ys=(300+k*30+np.sign(np.sin(xs*0.35+t*30+k))*4).astype(int)
            if (int(t*12)+k)%2==0: img[ys,xs]=C('#FFD23A')
    if cap is not None: capmol(img,*cap)
    return img
def capmol(img,x,y):
    x,y=int(x),int(y)
    ring=poly([(x+4,y),(x+12,y),(x+16,y+6),(x+12,y+12),(x+4,y+12),(x,y+6)])
    blob(img,ring,'#FF7A2A',ol='#A8401A',shade=1)
    img[y+4:y+8,x+6:x+10]=C('#FFD0A0')
    tail=line([(x+16,y+6),(x+22,y+3),(x+28,y+8),(x+34,y+4)],3)
    blob(img,tail,'#FF9A4A',ol='#A8401A',shade=0)
def ions_at(t,t0,t1):
    out=[]
    for k in range(46):
        st=t0+k*0.05
        if t<st or st>t1: continue
        u=(t-st)/1.3
        if u>1: continue
        x0=20+(k*53)%230; y0=20+(k*37)%150
        c='#4FC3F7' if k%2 else '#B28DFF'
        if u<0.5: v=u/0.5; x=x0+(132-x0)*v; y=y0+(190-y0)*v
        else: v=(u-0.5)/0.5; x=132+((k*29)%160-80)*v; y=190+v*(150+(k*17)%90)
        out.append((x,y,c))
    return out
C0=12.0
for k in range(0,46,3): E_(C0+2.6+k*0.05+0.65,'ion')
E_(C0+2.0,'dock'); E_(C0+2.2,'gate'); E_(C0+3.9,'fire')

# ---------- brain ----------
BP=[(250,490),(225,430),(190,380),(160,330),(146,290),(140,262)]
def brain2(t,hot,lvl):
    img=np.zeros((H,W,3)); img[:]=C('#1E1028')
    for k in range(140):
        x=(k*97)%W; y=(k*61)%H; img[y,x]=C('#3A2448')
    blob(img,line(BP,9),'#D9A55B',shade=0); img[line(BP,3)]=C('#F2D58A')
    bm=ell((40,90,230,250)); blob(img,bm,'#F3A6B8',shade=5)
    cb=ell((150,200,215,262)); blob(img,cb,'#E58FA6',shade=3)
    for k in range(9):
        xs=np.arange(48,224); ys=(108+k*15+4*np.sin(xs*0.18+k*1.9)).astype(int)
        m=np.zeros((H,W),bool); m[np.clip(ys,0,H-1),xs]=True; m&=bm&sh(bm,0,5)&sh(bm,0,-5)
        img[m]=C('#D27088')
    blob(img,rect((128,240,152,272)),'#E79AAE',shade=2)
    if hot>0:
        hz=ell((70,120,200,215))&bm; blend(img,hz,(255,80,40),0.55*hot)
    for k in range(10):
        u=(t-20.6-k*0.1)/0.9
        if 0<=u<=1:
            seg=len(BP)-1; s_=min(int(u*seg),seg-1); fr=u*seg-s_
            x=BP[s_][0]+(BP[s_+1][0]-BP[s_][0])*fr; y=BP[s_][1]+(BP[s_+1][1]-BP[s_][1])*fr
            x,y=int(x),int(y)
            if 3<=x<W-3 and 3<=y<H-3: img[y-2:y+3,x-2:x+3]=255; img[y,x]=C('#FFF27A')
    if lvl>0:
        x0,y0=26,300
        blob(img,rect((x0,y0,x0+10,y0+100)),'#EDEDF5',shade=0); blob(img,ell((x0-5,y0+94,x0+15,y0+114)),'#E2392B',shade=0)
        h=int(10+lvl*84); img[y0+98-h:y0+100,x0+3:x0+7]=C('#E2392B')
        for k in range(6): img[y0+8+k*15,x0+10:x0+14]=255
    return img
for k in range(0,10,2): E_(20.6+k*0.1,'tick')
E_(21.6,'alarm'); E_(21.7,'therm')

# ============ TIMELINE ============
os.makedirs(OUT,exist_ok=True)
def once(t,t0,k):
    if t0<=t<t0+1/FPS: E_(t0,k)
for f in range(N):
    t=f/FPS; spd=''
    if t<4.0:          # 1 env bite
        crumbs=None; mouth='closed'; chili=(84+int(max(0,1.6-t)*30),184,0)
        if 1.6<=t<2.2: mouth='open'; chili=(84-int((t-1.6)*14),184,0)
        if 2.2<=t<2.8:
            chili=(76,184,96+int((t-2.2)*120)) if t<2.4 else None
            mouth='half' if int((t-2.2)*14)%2 else 'closed'
            crumbs=[(96+v*(t-2.2)*60*math.cos(a),184+(t-2.2)*80*v*math.sin(a)+(t-2.2)**2*300) for a,v in zip(np.linspace(-2.6,0.4,7),np.linspace(0.6,1.4,7))]
            once(t,2.2,'bite'); 
            for j in range(6): once(t,2.25+j*0.05,'crumb')
        if t>=2.8: chili=None; mouth='half' if int(t*8)%2 else 'closed'
        img=person(t,mouth=mouth,chili=chili,crumbs=crumbs)
        if chili and t<2.2: label(img,t,0.5,2.2,'CHILI',int((chili[0]+40)*1.5),int((chili[1]-4)*1.5+92),ly=150,col=(255,170,150))
        if t>=2.0: spd='SLOW'
        if 3.0<=t<3.6:
            if int(t*12)%2==0 or t>3.3: reticle(img,int(MOUTH[0]-26),int(MOUTH[1]-22),int(MOUTH[0]+26),int(MOUTH[1]+22))
            once(t,3.0,'reticle')
        label(img,t,3.0,3.6,'ZUNGE',int(MOUTH[0]),int(MOUTH[1]-22),ly=200)
        if t>=3.6: img=zoom(img,1+((t-3.6)/0.4)**2*14,MOUTH[0],MOUTH[1]); once(t,3.6,'zoom')
    elif t<5.6:        # 2 tongue surface
        img=SURF.copy(); spd='SLOW'
        if t<4.2: img=zoom(img,4-3*((t-4.0)/0.2),W/2,H/2)
        for k in range(8):
            st=4.3+k*0.12; u=min(max((t-st)/0.4,0),1)
            if t>=st:
                x=30+k*30; y=60+((k*71)%300)
                capsaicin(img,x,-10+(y+10)*u)
                if u>=1: once(t,st+0.4,'land')
                if u==0: pass
            if abs(t-st)<0.5/FPS: E_(st,'fall')
        label(img,t,4.3,5.0,'PAPILLEN',W//2+40,H//2+30,ly=14)
        label(img,t,4.7,5.3,'CAPSAICIN-ÖL',30+3*30,60+((3*71)%300),ly=40,col=(255,190,120))
        if 5.0<=t:
            if int(t*12)%2==0 or t>5.2: reticle(img,W//2-20,H//2-20,W//2+20,H//2+20)
            once(t,5.0,'reticle')
        if t>=5.3: img=zoom(img,1+((t-5.3)/0.3)**2*12,W/2,H/2); once(t,5.3,'zoom')
    elif t<12.0:       # 3 section A: penetration
        img=section(t,'A'); spd='SLOW'
        label(img,t,5.9,7.0,'SCHLEIMHAUT',200,200,ly=14)
        label(img,t,7.0,8.2,'NERVENENDEN',NERVES[0][1][1][0],NERVES[0][1][1][1]+40,ly=14,col=(255,220,140))
        d=DROPS[2]; p=drop_pos(d,t)
        if p: label(img,t,8.2,9.2,'CAPSAICIN',p[0],p[1],ly=14,col=(255,190,120))
        d=DROPS[5]; p=drop_pos(d,t)
        if p: label(img,t,9.2,10.6,'FETTLÖSLICH: DRINGT EIN',p[0],p[1],ly=14)
        tx,ty=NERVES[1][1][1]
        label(img,t,10.6,11.6,'NERVENENDE',tx,ty,ly=14,col=(255,220,140))
        if t>=11.0:
            if int(t*12)%2==0 or t>11.3: reticle(img,int(tx-18),int(ty-18),int(tx+18),int(ty+18))
            once(t,11.0,'reticle')
        if t>=11.6: img=zoom(img,1+((t-11.6)/0.4)**2*14,tx,ty); once(t,11.6,'zoom')
        if t<5.72: img=glitch(img,f); once(t,5.6,'glitch')
    elif t<17.0:       # 4 membrane close-up
        tl=t-C0
        o=0 if tl<2.2 else min((tl-2.2)/0.3,1)*8
        if tl<1.0: u=tl/1.0; cap=(40+30*u, -20+(160)*u**1.2)
        elif tl<1.8: u=(tl-1.0)/0.8; cap=(70+4*u,140+60*u)
        else: u=min((tl-1.8)/0.2,1); cap=(74+(118-o-22-36-74)*u+0,200)
        if tl>=2.0: cap=(int(118-o-22-36),200)
        img=membrane2(t,int(o),cap=cap,ions=ions_at(t,C0+2.6,C0+4.6) if tl>=2.6 else (),fire=1.0 if tl>=3.9 else 0,glowc=min(1,max(0,(tl-2.2)/0.3))*(0.7+0.3*(int(t*10)%2)))
        spd='SLOW'
        text(img,5,176,'AUSSEN',ol=None); text(img,5,242,'NERV (INNEN)',col=(150,110,40),ol=None)
        label(img,t,C0+0.2,C0+1.0,'CAPSAICIN',cap[0]+8,cap[1],ly=14,col=(255,190,120))
        label(img,t,C0+1.0,C0+2.0,'RUTSCHT IN DIE MEMBRAN',cap[0]+8,cap[1]+6,ly=14)
        label(img,t,C0+1.6,C0+2.4,'TRPV1 = HITZE-SENSOR',160,172,ly=40,col=(200,180,255))
        label(img,t,C0+2.2,C0+3.0,'DOCKT AN: TOR AUF!',135,200,ly=14,col=(255,150,90))
        if tl>=2.8:
            text(img,5,14,'CA2+',col=(79,195,247),ol=None,n=typed(t,C0+2.8,'CA2+'))
            text(img,35,14,'UND',ol=None,n=typed(t,C0+2.9,'UND'))
            text(img,59,14,'NA+',col=(178,141,255),ol=None,n=typed(t,C0+3.0,'NA+'))
            text(img,83,14,'STRÖMEN REIN',ol=None,n=typed(t,C0+3.1,'STRÖMEN REIN'))
        label(img,t,C0+3.9,C0+5.0,'NERV FEUERT!',135,330,ly=420,col=(255,236,120))
        if t<C0+0.12: img=glitch(img,f); once(t,C0,'glitch')
        if tl>=4.7: img=glitch(img,f) if tl>4.9 else img
    elif t<20.5:       # 5 section B: signal + vessel
        img=section(t,'B'); spd='SLOW'
        tx,ty=NERVES[1][1][1]
        if t<17.4: img=zoom(img,1+((17.4-t)/0.4)**2*14,tx,ty); once(t,17.0,'zoom')
        if 17.3<=t<20.4 and (f%8==0): E_(t,'tick')
        label(img,t,17.4,18.6,'SIGNAL ZUM GEHIRN',138,440,ly=14,col=(255,236,120))
        label(img,t,18.6,20.4,'GEFÄSSE WEIT = ROTE HAUT',200,VTOP-12,ly=14,col=(255,150,150))
        once(t,18.6,'vessel')
        if t>=20.35: img=glitch(img,f)
    elif t<23.5:       # 6 brain
        hot=0 if t<21.6 else min((t-21.6)/0.3,1)*(0.7+0.3*(int(t*8)%2))
        img=brain2(t,hot,min(max((t-21.7)/0.8,0),1)); spd='SLOW'
        label(img,t,20.7,23.4,'TRIGEMINUS-NERV',200,410,ly=440,col=(255,220,140))
        if t>=21.8: text(img,50,320,'GEHIRN DENKT:',ol=None,n=typed(t,21.8,'GEHIRN DENKT:'))
        if t>=22.1: text(img,50,334,'ÜBER 43 °C!',col=(255,90,60),sc=2,ol=(30,10,20),n=typed(t,22.1,'ÜBER 43 °C!',18))
        if t<20.62: img=glitch(img,f); once(t,20.5,'glitch')
        if t>=23.35: img=glitch(img,f)
    elif t<28.0:       # 7 env: reaction + milk
        red=min((t-23.5)/0.6,1)*0.55*(1 if t<26.8 else max(0.3,1-(t-26.8)))
        g=None
        if t>=25.4:
            u=min((t-25.4)/0.5,1); g=(130-50*u,210-40*u,1.0 if t<26.0 else max(0.2,1-(t-26.0)/0.9))
            once(t,25.4,'appear')
        mouth='wide' if t<25.7 else 'closed'
        img=person(t,red=red,mouth=mouth,sweat=1.0,tears=min((t-23.8)/0.5,1) if t>23.8 else 0,glass=g,pupil=False)
        spd='SLOW'
        label(img,t,23.7,24.5,'SCHWITZEN',int(56*1.5),int(118*1.5+92),ly=14,col=(160,225,255))
        label(img,t,24.5,25.3,'TRÄNEN',int(106*1.5),int(160*1.5+92),ly=14,col=(160,225,255))
        if 23.7<=t<25.4:
            text(img,W//2-tw('IN WAHRHEIT: 0 °C WÄRMER')//2,452,'IN WAHRHEIT: 0 °C WÄRMER',col=(160,225,255),ol=(20,20,40),n=typed(t,24.0,'IN WAHRHEIT: 0 °C WÄRMER'))
        label(img,t,25.5,27.2,'MILCH',int((g[0]+11)*1.5) if g else 150,int(g[1]*1.5+92) if g else 300,ly=14)
        if 26.0<=t<27.0 and f%6==0: E_(t,'gulp')
        if t<23.62: img=glitch(img,f); once(t,23.5,'glitch')
        if t>=27.6: img=zoom(img,1+((t-27.6)/0.4)**2*14,MOUTH[0],MOUTH[1]); once(t,27.6,'zoom')
    elif t<33.5:       # 8 section milk
        img=section(t,'MILK'); spd='SLOW' if t<M0+3.2 else 'MIN'
        x,y,ph=CASEIN[4]; label(img,t,M0+0.5,M0+1.6,'MILCH: CASEIN',x,y-5,ly=14)
        label(img,t,M0+1.6,M0+3.2,'CASEIN LOCKT CAPSAICIN AN',CASEIN[2][0],CASEIN[2][1]+5,ly=14,col=(170,255,170))
        tx,ty=NERVES[0][1][2]; label(img,t,M0+3.2,M0+4.4,'SENSOR BERUHIGT SICH',tx,ty,ly=14,col=(200,180,255))
        label(img,t,M0+4.4,M0+5.4,'GEFÄSSE NORMAL',200,VTOP-12,ly=14,col=(255,170,170))
        if t<M0+0.12: img=glitch(img,f); once(t,M0,'glitch')
    else:              # 9 env timelapse + loop
        u=min((t-33.5)/2.6,1); red=0.2*(1-u)
        chili=(84+int(max(0,37.6-t)*40),184,0) if t>=37.0 else None
        img=person(t*6 if t<36.1 else t,red=red,chili=chili)
        if t<36.1:
            k=(t-33.5)/2.6; band=poly([(W*(1.4-k*1.8),0),(W*(1.4-k*1.8)+90,0),(W*(1.0-k*1.8)+90,H),(W*(1.0-k*1.8),H)])
            blend(img,~band,(20,30,60),0.25*math.sin(k*math.pi)); spd='MIN'
        label(img,t,33.8,36.2,'BRENNEN LÄSST NACH',int(70*1.5),int(165*1.5+92),ly=14,col=(170,255,170))
        once(t,37.0,'appear')
        if t<33.62: img=glitch(img,f); once(t,33.5,'glitch')
    speed(img,SPEED_ICON.get(spd,''))
    Image.fromarray(np.clip(img,0,255).astype(np.uint8)).save(f'{OUT}/f{f:04d}.png')
json.dump(dict(events=sorted(EVS),areas=AREAS,dur=T_END),open(os.path.join(OUT,'events.json'),'w'))
print('done',len(EVS))
