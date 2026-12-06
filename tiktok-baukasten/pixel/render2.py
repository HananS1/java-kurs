import sys,os,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pixlib import *
OUT=sys.argv[1]; os.makedirs(OUT,exist_ok=True)
N=630
def lab(img,x,y,s,t,t0,col=(255,255,255),sc=1,cps=28):
    if t>=t0: text(img,x,y,s,col=col,sc=sc,n=typed(t,t0,s,cps))
def capsprite(img,x,y,col='#FF6A1E'):
    x,y=int(x),int(y)
    if 0<=x<W-7 and 0<=y<H-5:
        m=np.zeros((H,W),bool); m[y:y+4,x:x+7]=True; m[y,x]=m[y,x+6]=m[y+3,x]=m[y+3,x+6]=False
        blob(img,m,col,shade=0); img[y+1,x+2:x+5]=C('#FFD08A')
def flash(img,a): return img*(1-a)+255*a
YELLOW=(255,236,120); GREEN=(120,255,140); REDT=(255,90,60); CYAN=(140,230,255)

# ---------- scene 1: tongue section with nerve endings ----------
ENDS=[(56,138),(92,130),(126,140)]
def tongue_sec(t):
    img=np.zeros((H,W,3)); img[:]=C('#3E1222')
    pts=[(0,H)]+[(x,112+int(6*math.sin(x*0.09+0.5))) for x in range(0,W+1,4)]+[(W,H)]
    tm=poly(pts)
    for x in range(8,W,26): tm|=ell((x-9,98+int(6*math.sin(x*0.09+0.5))),x+9,124) if False else tm
    for x in range(8,W,26): tm|=ell((x-9,98+int(6*math.sin(x*0.09+0.5)),x+9,124))
    blob(img,tm,'#E58A98',shade=4)
    lay=tm&~sh(tm,0,22); img[tm&~lay]=C('#F0A3AE')
    img[tm&~sh(tm,0,22)&sh(tm,0,24)]=C('#C8707F')
    for (x,y) in TEX:
        yy=150+y%160
        if tm[yy,x]: img[yy:yy+2,x:x+2]=C('#E28C99')
    trunk=[(-10,300),(40,280),(80,250),(92,215)]
    blob(img,line(trunk,8),'#F2D266',shade=0); img[line(trunk,3)]=C('#F8E79C')
    for (ex,ey) in ENDS:
        br=[(92,215),((92+ex)//2,(215+ey)//2+12),(ex,ey)]
        blob(img,line(br,4),'#F2D266',shade=0)
        blob(img,ell((ex-3,ey-3,ex+3,ey+3)),'#FFE88A',shade=0)
    return img
RAIN=[(rnd.uniform(5,170),rnd.uniform(-80,0),rnd.uniform(0,6)) for _ in range(16)]
def rain(img,t,t0):
    for (x0,y0,ph) in RAIN:
        tt=t-t0; x=x0+4*math.sin(tt*3+ph); yl=104+int(6*math.sin(x*0.09+0.5))
        y=y0+tt*70
        if y>yl: y=yl+min((y-yl)*0.15,22)
        capsprite(img,x,y)

# ---------- scene 2: membrane + TRPV1 ----------
def membrane(t,o,bound=None,ions=(),fire=0.0,extra=None):
    o=int(round(o))
    img=np.zeros((H,W,3)); img[:]=C('#F4C2CC'); dither(img,rect((0,0,W,140)),'#EFB2BF',3)
    img[180:]=C('#FBE9B0'); dither(img,rect((0,180,W,H)),'#F3DB96',3)
    img[140:180]=C('#F6E7C8')
    gap=(84-o,96+o)
    for x in range(2,W-6,7):
        if gap[0]-14<x<gap[1]+12: continue
        for yh,(ya,yb) in ((150,(154,163)),(174,(163,171))):
            img[ya:yb,x+1]=C('#D9C394'); img[ya:yb,x+4]=C('#D9C394')
            blob(img,ell((x,yh-4,x+6,yh+2)) if yh==150 else ell((x,yh-2,x+6,yh+4)),'#7FC4E2',shade=0)
    col='#7B5CC9' if o<1 else ('#E2392B' if int(t*10)%2==0 else '#FF8A3A')
    blob(img,rect((70-o,132,84-o,190)),col,shade=2); blob(img,rect((96+o,132,110+o,190)),col,shade=2)
    for yy in range(138,188,8): img[yy,72-o:82-o]=dk(C(col),0.75); img[yy,98+o:108+o]=dk(C(col),0.75)
    if o<1: blob(img,rect((84,158,96,164)),'#4B3196',shade=0)
    if o>=1:
        g=ell((60-o,120,120+o,200))&~rect((70-o,132,110+o,190))&~rect((0,140,W,180))
        dither(img,g,'#FFB04A',2)
    for (x,y,c) in ions:
        x,y=int(x),int(y)
        if 0<=x<W-5 and 0<=y<H-5:
            blob(img,ell((x,y,x+5,y+5)),c,shade=0); img[y+1,x+1]=C('#FFFFFF')
    if fire>0:
        for k in range(5):
            xs=np.arange(10,170); ys=(250+k*12+np.sign(np.sin(xs*0.5+t*40+k))*3).astype(int)
            if (int(t*12)+k)%2==0: img[ys,xs]=C('#FFE14A')
    if bound:
        x,y=int(bound[0]),int(bound[1])
        if 0<=x<W-14 and 0<=y<H-8:
            m=np.zeros((H,W),bool); m[y:y+8,x:x+14]=True
            for (a,b) in((0,0),(0,13),(7,0),(7,13),(0,1),(1,0),(0,12),(1,13),(7,1),(6,0),(7,12),(6,13)): m[y+a,x+b]=False
            blob(img,m,'#FF6A1E',shade=1); img[y+2:y+4,x+4:x+10]=C('#FFD08A')
    return img
def ion_list(t,t0,t1=99):
    out=[]
    for k in range(40):
        st=t0+k*0.07
        if t<st or st>t1: continue
        u=(t-st)/1.4
        if u>1: continue
        x0=30+(k*37)%120; y0=20+(k*53)%100
        c='#4FC3F7' if k%2 else '#B28DFF'
        if u<0.5: v=u/0.5; x=x0+(88-x0)*v; y=y0+(140-y0)*v
        else: v=(u-0.5)/0.5; x=88+((k*29)%100-50)*v; y=140+v*(130+(k*17)%40)
        out.append((x,y,c))
    return out

# ---------- scene 3: nerve to brain ----------
BPATH=[(170,330),(150,280),(120,240),(104,200),(96,170),(92,150)]
def bpt(u):
    seg=len(BPATH)-1; s_=min(int(u*seg),seg-1); f=u*seg-s_
    a,b=BPATH[s_],BPATH[s_+1]; return a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f
def brain(t,hot):
    img=np.zeros((H,W,3)); img[:]=C('#2A1630'); dither(img,rect((0,0,W,H)),'#331C3A',4)
    blob(img,line(BPATH,8),'#F2D266',shade=0); img[line(BPATH,3)]=C('#F8E79C')
    bm=ell((26,40,154,140)); blob(img,bm,'#F3A6B8',shade=4)
    for k in range(7):
        xs=np.arange(34,148); ys=(55+k*12+3*np.sin(xs*0.25+k*1.7)).astype(int)
        mm=np.zeros((H,W),bool); mm[ys,xs]=True; mm&=bm&sh(bm,0,4)&sh(bm,0,-4)
        img[mm]=C('#D9788F')
    img[bm&rect((88,40,90,140))]=C('#C2637C')
    if hot>0:
        hz=ell((50,60,130,124))&bm
        img[hz]=img[hz]*(1-hot*0.6)+np.array([255,70,40])*hot*0.6
    for k in range(8):
        u=(t-9.4-k*0.12)/0.8
        if 0<=u<=1:
            x,y=bpt(u); x,y=int(x),int(y)
            if 0<=x<W-3 and 3<=y<H-3: img[y-2:y+3,x-2:x+3]=C('#FFFFFF'); img[y-1:y+2,x-1:x+2]=C('#FFF27A')
    return img
def thermo(img,lvl):
    x0,y0=150,170
    blob(img,rect((x0,y0,x0+8,y0+70)),'#EDEDF5',shade=0); blob(img,ell((x0-4,y0+64,x0+12,y0+80)),'#E2392B',shade=0)
    h=int(10+lvl*56); img[y0+68-h:y0+70,x0+2:x0+6]=C('#E2392B')
    for k in range(5): img[y0+8+k*12,x0+8:x0+11]=C('#FFFFFF')

for f in range(N):
    t=f/FPS
    if t<1.9:   # bite
        crumbs=None; mouth='closed'; chili=None
        if t<0.7:
            u=min(t/0.65,1); cx=int(200-(200-84)*(1-(1-u)**3)); chili=(cx,184,0); mouth='open' if t>0.4 else 'closed'
        elif t<1.1:
            chili=(84,184,96+int((t-0.7)*120)) if t<0.85 else None
            mouth='half' if int((t-0.7)*15)%2 else 'closed'
            crumbs=[(96+v*(t-0.7)*60*math.cos(a),184+(t-0.7)*80*v*math.sin(a)+(t-0.7)**2*300) for a,v in zip(np.linspace(-2.6,0.4,7),np.linspace(0.6,1.4,7))]
        else: mouth='half' if int(t*8)%2 else 'closed'
        img=face(t,mouth=mouth,chili=chili,crumbs=crumbs)
        if 1.05<=t<1.5:
            if int(t*12)%2==0 or t>1.3: reticle(img,62,152,118,204)
            lab(img,90-tw('ZUNGE')//2,140,'ZUNGE',t,1.08)
        if t>=1.5: img=zoom(img,1+((t-1.5)/0.4)**2*11,90,177)
        if t>=1.82: img=flash(img,0.7)
    elif t<4.1:   # tongue section
        img=tongue_sec(t); rain(img,t,1.9)
        hud(img,'} SCHRITT 1')
        lab(img,W-tw('SCHLEIMHAUT')-6,70,'SCHLEIMHAUT',t,2.1)
        if t>=2.1: leader(img,W-tw('SCHLEIMHAUT')//2-6,79,150,118)
        lab(img,6,200,'NERVENENDEN',t,2.6,YELLOW)
        if t>=2.6: leader(img,40,198,56,142)
        lab(img,6,24,'CAPSAICIN',t,3.0,(255,160,90))
        if 3.4<=t:
            if int(t*12)%2==0 or t>3.6: reticle(img,80,118,104,142)
        if t>=3.8: img=zoom(img,1+((t-3.8)/0.3)**2*10,92,130)
        if t<2.05: img=flash(img,(2.05-t)/0.15*0.7)
    elif t<9.1:   # membrane
        o=0 if t<6.0 else min((t-6.0)/0.3,1)*5
        if t<5.0: u=(t-4.1)/0.9; cp=(36+24*u+3*math.sin(t*9), 10+128*u**1.2)
        elif t<5.8: u=(t-5.0)/0.8; cp=(60+2*u, 138+22*u)
        else: u=min((t-5.8)/0.2,1); cp=(62+(70-o-14-62+7)*u,158)
        if t>=6.0: cp=(int(70-o-14+7),158)
        img=membrane(t,o,bound=cp,ions=ion_list(t,6.3) if t>=6.3 else (),fire=1.0 if t>=7.8 else 0)
        hud(img,'} SCHRITT 2')
        text(img,6,124,'AUSSEN',col=(255,255,255)); text(img,6,190,'NERV (INNEN)',col=(150,110,40),ol=(255,250,220))
        lab(img,6,24,'CAPSAICIN',t,4.2,(255,160,90))
        lab(img,6,36,'FETTLÖSLICH:',t,5.0); lab(img,6,46,'RUTSCHT IN DIE MEMBRAN',t,5.2)
        lab(img,W-tw('TRPV1')-6,96,'TRPV1',t,5.6,(200,170,255),sc=1)
        lab(img,W-tw('HITZE-SENSOR')-6,106,'HITZE-SENSOR',t,5.7)
        if 6.0<=t: lab(img,90-tw('TOR AUF!',2)//2,64,'TOR AUF!',t,6.05,REDT,sc=2,cps=20)
        if t>=6.6: text(img,6,214,'CA2+',col=(79,195,247),n=typed(t,6.6,'CA2+')); text(img,40,214,'NA+',col=(178,141,255),n=typed(t,6.8,'NA+')); lab(img,66,214,'STRÖMEN REIN',t,7.0)
        lab(img,90-tw('NERV FEUERT!',2)//2,290,'NERV FEUERT!',t,7.9,YELLOW,sc=2,cps=20)
        if 6.0<=t<6.15: img=img*0.6+np.array([255,120,60])*0.4
        if t<4.25: img=flash(img,(4.25-t)/0.15*0.7)
        if t>=8.95: img=flash(img,(t-8.95)/0.15)
    elif t<12.0:   # brain
        hot=0 if t<10.3 else min((t-10.3)/0.3,1)*(0.7+0.3*(int(t*8)%2))
        img=brain(t,hot)
        hud(img,'} SCHRITT 3')
        lab(img,6,280,'TRIGEMINUS-NERV',t,9.4,YELLOW)
        if t>=10.3: thermo(img,min((t-10.3)/0.8,1))
        lab(img,6,170,'GEHIRN DENKT:',t,10.5)
        lab(img,6,182,'ÜBER 43 °C!',t,10.8,REDT,sc=2,cps=18)
        if t<9.25: img=flash(img,(9.25-t)/0.15)
    elif t<15.0:   # body reaction
        red=min((t-12.0)/0.8,1)*0.55
        img=face(t,red=red,mouth='wide',sweat=1.0,pupil=0,tears=min((t-12.6)/0.8,1) if t>12.6 else 0)
        for k in range(8):
            ph=((t-12)*1.3+k/8)%1; side=-1 if k%2 else 1
            x=int(90+side*(54+ph*20)); y=int(128-ph*60); r=int(3+ph*6)
            pm=ell((x-r,y-r,x+r,y+r)); img[pm]=img[pm]*0.35+255*0.65
        hud(img,'} SCHRITT 4')
        lab(img,6,40,'SCHWEISS',t,12.4,CYAN)
        if t>=12.4: leader(img,30,49,37,84)
        lab(img,W-tw('TRÄNEN')-6,40,'TRÄNEN',t,12.9,CYAN)
        if t>=12.9: leader(img,W-24,49,114,140)
        lab(img,6,232,'ROT: GEFÄSSE WEIT',t,13.4,REDT)
        if t>=13.4: leader(img,40,230,58,156)
        lab(img,90-tw('IN WAHRHEIT:')//2,262,'IN WAHRHEIT:',t,14.0)
        lab(img,90-tw('0 °C WÄRMER',2)//2,276,'0 °C WÄRMER',t,14.3,CYAN,sc=2,cps=20)
        if t<12.15: img=flash(img,(12.15-t)/0.15)
    elif t<19.0:   # extinguish
        o=5 if t<18.0 else max(0,5-(t-18.0)/0.4*5)
        cp=(int(70-o-7),158)
        if t>=17.6: u=min((t-17.6)/1.0,1); cp=(int(70-o-7+10*u),158-150*u**1.3)
        ions=ion_list(t,14.0,17.9) if t<18.6 else ()
        img=membrane(t,o,bound=cp,ions=ions,fire=1.0 if t<18.0 else 0)
        hud(img,'} LÖSCHEN')
        if 15.0<=t<16.6:
            for k in range(7):
                u=(t-15.2-k*0.08)/0.9
                if 0<=u<=1:
                    x=40+k*15; y=10+130*min(u*1.6,1) - (max(0,u*1.6-1)*200)
                    d=ell((x,int(y),x+5,int(y)+7)); blob(img,d,'#6EC6FF',shade=0)
            lab(img,6,24,'WASSER?',t,15.0,CYAN,sc=2,cps=20)
            lab(img,6,44,'PERLT AB - HILFT KAUM',t,15.8,REDT)
        if t>=16.6:
            lab(img,6,24,'MILCH!',t,16.6,(255,255,255),sc=2,cps=20)
            lab(img,6,44,'CASEIN ZIEHT',t,17.2,GREEN); lab(img,6,54,'CAPSAICIN RAUS ~',t,17.5,GREEN)
            for k in range(5):
                u=min(max((t-16.8-k*0.1)/0.8,0),1)
                tx=cp[0]-4+(k-2)*6 if k!=2 else cp[0]-2; ty=cp[1]-8 if k==2 else cp[1]-10-abs(k-2)*4
                x=int(30+k*30+(tx-30-k*30)*u); y=int(-10+(ty+10)*u)
                if t>=17.6 and k!=2: y=int(ty)-int((t-17.6)*30)
                blob(img,ell((x,y,x+12,y+12)),'#FFFFFF',ol='#B8B8CC',shade=2)
        if t<15.15: img=flash(img,(15.15-t)/0.15)
    else:   # healed + loop
        img=face(t)
        lab(img,90-tw('GELÖSCHT!',2)//2,24,'GELÖSCHT!',t,19.2,GREEN,sc=2,cps=20)
        if t>20.5: img=img  # labels vanish by end via fade below
        if t>=20.4:
            base=face(t); a=min((t-20.4)/0.5,1); img=img*(1-a)+base*a
        if t<19.15: img=flash(img,(19.15-t)/0.15)
    Image.fromarray(np.clip(img,0,255).astype(np.uint8)).save(f'{OUT}/f{f:04d}.png')
print('done')
