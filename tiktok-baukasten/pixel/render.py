import numpy as np, math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__)); from font import text, tw
W,H,FPS,N=180,320,30,300
OUT=sys.argv[1]; os.makedirs(OUT,exist_ok=True)
rnd=np.random.default_rng(7)
def C(h): h=h.lstrip('#'); return np.array([int(h[i:i+2],16) for i in(0,2,4)],float)
def dk(c,f=0.7): return c*f
def lt(c,f=0.35): return c+(255-c)*f
def M(): return Image.new('L',(W,H),0)
def ell(b): m=M(); ImageDraw.Draw(m).ellipse(b,fill=1); return np.array(m,bool)
def poly(p): m=M(); ImageDraw.Draw(m).polygon(p,fill=1); return np.array(m,bool)
def rect(b): m=M(); ImageDraw.Draw(m).rectangle(b,fill=1); return np.array(m,bool)
def line(p,w): m=M(); ImageDraw.Draw(m).line(p,fill=1,width=w); return np.array(m,bool)
def sh(m,dx,dy):
    r=np.zeros_like(m); ys=slice(max(dy,0),H+min(dy,0)); xs=slice(max(dx,0),W+min(dx,0))
    ys2=slice(max(-dy,0),H+min(-dy,0)); xs2=slice(max(-dx,0),W+min(-dx,0)); r[ys,xs]=m[ys2,xs2]; return r
def blob(img,m,col,ol=None,shade=3,hl=True):
    col=C(col) if isinstance(col,str) else col
    img[m]=col
    if shade:
        img[m & ~sh(m,-shade,-shade)]=dk(col,0.8)
        if hl: img[m & ~sh(m,2,2)]=lt(col,0.3)
    er=m & sh(m,1,0)&sh(m,-1,0)&sh(m,0,1)&sh(m,0,-1)
    img[m&~er]=dk(col,0.55) if ol is None else C(ol)
def dither(img,m,col,step=2):
    yy,xx=np.mgrid[0:H,0:W]; img[m&((xx+yy)%step==0)]=C(col)

# ---------- face scene ----------
SKIN=C('#EBB48E')
def face(t, red=0.0, mouth='closed', chili=None, sweat=0.0, crumbs=None, pupil=2):
    img=np.zeros((H,W,3))
    # kitchen: wall, tiles, cabinet
    img[:]=C('#D8CBB4'); 
    for i,y in enumerate(range(0,120,20)): img[y:y+20]=C('#D8CBB4')*(1-0.025*i)
    img[118:122]=C('#9C8466'); img[122:200]=C('#C9B596')
    for y in range(122,200,13): img[y]=C('#A99272')
    for x in range(0,W,22): img[122:200,x]=C('#A99272')
    img[200:206]=C('#7D6A55'); img[206:]=C('#B9A487')
    # shirt
    blob(img,ell((10,228,170,400)),'#5F7F4F',shade=4)
    blob(img,ell((70,224,110,246)),dk(C('#5F7F4F'),0.75),shade=0)
    # neck
    sk=SKIN*(1-red)+C('#E0574A')*red
    blob(img,rect((74,190,106,236)),dk(sk,0.88),shade=2,hl=False)
    # ears
    for b in((46,140,60,170),(120,140,134,170)): blob(img,ell(b),sk)
    # head
    hm=ell((52,98,128,206)); blob(img,hm,sk,shade=4)
    # hair
    hair=ell((48,82,132,150)) & ~ell((60,118,120,190)) | ell((56,86,124,126))
    hair&= ~rect((0,140,W,H)) | (ell((44,90,58,160))|ell((122,90,136,160)))&rect((0,0,W,160))
    blob(img,hair,'#4A2C1E',shade=3)
    # brows eyes
    for x in(66,98):
        img[136:138,x:x+16]=C('#3A2216')
        e=ell((x+2,142,x+14,152)); img[e]=C('#FFFFFF'); 
        er=e&sh(e,1,0)&sh(e,-1,0)&sh(e,0,1)&sh(e,0,-1); img[e&~er]=C('#6B3B2B')
        cx=x+8; img[145:145+pupil+1,cx-pupil//2-1:cx+pupil//2+1]=C('#2A1A14')
    # nose
    img[150:166,90:92]=dk(sk,0.8); img[166:168,85:95]=dk(sk,0.7)
    # cheeks blush
    for x in(62,108): dither(img,ell((x,160,x+12,170)),'#E58C7A' if red<0.3 else '#C93A2E')
    # mouth
    if mouth=='closed':
        img[180:182,80:100]=C('#8A3A34'); img[182,82:98]=lt(sk,0.2)
    else:
        o={'open':(74,172,106,196),'half':(78,176,102,190),'wide':(70,170,110,200)}[mouth]
        mm=ell(o); img[mm]=C('#4A1622')
        img[mm&rect((0,o[1],W,o[1]+3))]=C('#F6F1E6')
        img[mm&ell((o[0]+6,(o[1]+o[3])//2,o[2]-6,o[3]+10))]=C('#E2707F')
        er=mm&sh(mm,1,0)&sh(mm,-1,0)&sh(mm,0,1)&sh(mm,0,-1); img[mm&~er]=C('#7E2E30')
    if chili is not None:
        cx,cy,cut=chili
        p=[(cx+60-dx,cy+dy) for dx,dy in [(0,-6),(16,-8),(40,-4),(56,6),(60,12),(44,8),(18,6),(0,6)]]
        cm=poly(p)&~rect((0,0,cut,H)); blob(img,cm,'#D8251F',shade=3)
        blob(img,poly([(cx+60,cy-6),(cx+70,cy-14),(cx+74,cy-12),(cx+64,cy+2)])&~rect((0,0,cut,H)),'#3E8A2A',shade=1)
        if cut>cx: blob(img,ell((cut-2,cy-5,cut+3,cy+5))&poly(p),'#F2A13A',shade=0)
    if crumbs:
        for (x,y) in crumbs:
            if 0<=x<W-2 and 0<=y<H-2: img[int(y):int(y)+2,int(x):int(x)+2]=C('#E23A2A')
    if sweat>0:
        for i,(x,y0) in enumerate(((54,118),(124,124),(60,150))):
            y=y0+((t*30+i*9)%30)*sweat
            d=ell((x-2,y,x+3,y+7)); blob(img,d,'#9FD8F2',shade=0)
    return zoom(img,1.45,90,170)

def zoom(img,z,cx,cy):
    cw,ch=W/z,H/z; x0=min(max(cx-cw/2,0),W-cw); y0=min(max(cy-ch/2,0),H-ch)
    xs=(x0+np.arange(W)*cw/W).astype(int); ys=(y0+np.arange(H)*ch/H).astype(int)
    return img[ys][:,xs]

# ---------- tongue cross-section ----------
NERVE=[(90,206),(84,236),(66,262),(40,280),(10,292),(-10,298)]
def pathpt(u):
    seg=len(NERVE)-1; s=min(int(u*seg),seg-1); f=u*seg-s
    a,b=NERVE[s],NERVE[s+1]; return a[0]+(b[0]-a[0])*f, a[1]+(b[1]-a[1])*f
TEX=rnd.integers(0,W,(140,2))*[1,1]
def tongue(t, active, pulses, labels):
    img=np.zeros((H,W,3)); img[:]=C('#3E1222')
    for i,(x,y) in enumerate(TEX[:40]): img[(y%100)+4:(y%100)+6, x:x+2]=C('#4C1A2C')
    # surface with papillae
    pts=[(0,H)]+[(x, 112+int(6*math.sin(x*0.09+0.5))) for x in range(0,W+1,4)]+[(W,H)]
    tm=poly(pts)
    for x in range(8,W,26): tm|=ell((x-9,98+int(6*math.sin(x*0.09+0.5)),x+9,124))
    blob(img,tm,'#E58A98',shade=4)
    inner=tm&sh(tm,0,-10)&sh(tm,0,-10)
    img[inner]=C('#F0A3AE')
    for (x,y) in TEX: 
        yy=130+y%180
        if inner[yy,x]: img[yy:yy+2,x:x+2]=C('#E28C99')
    # nerve
    nm=line(NERVE,7); blob(img,nm,'#F2D266',shade=0)
    nm2=line(NERVE,3); img[nm2]=C('#F8E79C')
    # sensor cell
    blob(img,ell((58,150,122,210)),'#F9CDD5',ol='#B65C6C',shade=4)
    blob(img,ell((80,166,100,186)),'#C97A8C',shade=2)
    # channel
    ch='#E2392B' if active and int(t*10)%2==0 else ('#FF8A3A' if active else '#7A6FC4')
    for x0 in(80,94): blob(img,rect((x0,136,x0+6,158)),ch,shade=1)
    if active:
        g=ell((70,124,110,168))&~rect((80,136,100,158))&~ell((58,150,122,210))
        dither(img,g,'#FFB04A',2)
    for p in pulses:
        if 0<=p<=1:
            x,y=pathpt(p); x,y=int(x),int(y)
            if 0<=x<W-4: img[y-2:y+3,max(x-2,0):x+3]=C('#FFFFFF'); img[y-1:y+2,max(x-1,0):x+2]=C('#FFF27A')
    return img
MOL=[(rnd.uniform(10,170),rnd.uniform(-60,40),rnd.uniform(0,6)) for _ in range(12)]
def molecules(img,t):
    pos=[]
    for i,(x0,y0,ph) in enumerate(MOL):
        tt=t-2.2
        if i==0:   # target molecule docks at 3.8s
            u=min(max((t-2.2)/1.6,0),1); x=50+(90-50)*u+3*math.sin(t*9)*(1-u); y=20+(146-20)*u**1.3
        else:
            x=x0+4*math.sin(tt*3+ph); y=min(y0+tt*38, 100+int(6*math.sin(x*0.09+0.5)) -4)
        pos.append((x,y))
        x,y=int(x),int(y)
        if 0<=x<W-6 and 0<=y<H-4:
            m=np.zeros((H,W),bool); m[y:y+4,x:x+6]=True; m[y,x]=m[y,x+5]=m[y+3,x]=m[y+3,x+5]=False
            blob(img,m,'#FF6A1E',shade=0)
            img[y+1,x+2:x+4]=C('#FFD08A')
    return pos
def leader(img,x0,y0,x1,y1,col=(255,255,255)):
    n=int(max(abs(x1-x0),abs(y1-y0)))+1
    for i in range(n):
        x=int(x0+(x1-x0)*i/max(n-1,1)); y=int(y0+(y1-y0)*i/max(n-1,1))
        if 0<=x<W and 0<=y<H: img[y,x]=col
def typed(t,t0,s,cps=28): return max(0,min(len(s),int((t-t0)*cps)))
def reticle(img,x0,y0,x1,y1,col=(255,255,255)):
    L=7
    for (x,y,dx,dy) in((x0,y0,1,1),(x1,y0,-1,1),(x0,y1,1,-1),(x1,y1,-1,-1)):
        for i in range(L):
            for o in(0,1):
                img[y+o*dy, x+i*dx]=col; img[y+i*dy, x+o*dx]=col

def hud(img,s,n=None):
    text(img,6,6,s,col=(255,236,120),n=n)

for f in range(N):
    t=f/FPS
    if t<2.2:
        # chili approach + bite + chew
        crumbs=None; mouth='closed'; chili=None
        if t<0.8:
            u=min(t/0.75,1); cx=int(200-(200-84)*(1-(1-u)**3)); chili=(cx,184,0); mouth='open' if t>0.45 else 'closed'
        elif t<1.2:
            chili=(84,184,96+int((t-0.8)*120)) if t<0.95 else None
            k=int((t-0.8)*15)%2; mouth='half' if k else 'closed'
            crumbs=[(96+v*(t-0.8)*60*math.cos(a), 184+(t-0.8)*80*v*math.sin(a)+ (t-0.8)**2*300) for a,v in zip(np.linspace(-2.6,0.4,7),np.linspace(0.6,1.4,7))]
        else:
            mouth='half' if int(t*8)%2 else 'closed'
        img=face(t,mouth=mouth,chili=chili,crumbs=crumbs)
        if 1.2<=t<1.6:
            if int(t*12)%2==0 or t>1.45: reticle(img,62,152,118,204)
            text(img,90-tw('ZUNGE')//2,140,'ZUNGE',n=typed(t,1.25,'ZUNGE'))
        if t>=1.6:
            z=1+((t-1.6)/0.6)**2*11; img=zoom(img,z,90,177)
        
        if 2.12<=t: img=img*0.3+255*0.7
    elif t<6.0:
        active=t>=3.8
        pulses=[(t-4.0-k*0.35)/0.9 for k in range(8)] if t>=4.0 else []
        img=tongue(t,active,pulses,None)
        pos=molecules(img,t)
        if t>=2.7:
            s='CAPSAICIN'; x,y=pos[0]; n=typed(t,2.7,s)
            tx=8 if t<3.8 else 8; ty=26
            if t<3.8: leader(img,tx+tw(s)//2,ty+9,int(x)+3,int(y))
            text(img,tx,ty,s,col=(255,160,90),n=n)
        if t>=3.2:
            s='HITZE-SENSOR'; n=typed(t,3.2,s); text(img,W-tw(s)-6,226,s,n=n); leader(img,W-tw(s)//2-6,224,100,150)
        if t>=4.1:
            s='SIGNAL: HEISS!'; n=typed(t,4.1,s); text(img,W-tw(s)-6,276,s,col=(255,236,120),n=n)
        if 3.8<=t<4.0: img=img*0.6+np.array([255,120,60])*0.4
        hud(img,'} %s SEK'%('%.1f'%max(0,(t-2.2)*0.1)).replace('.',','))
        if t<2.35: img=img*((t-2.2)/0.15)+255*(1-(t-2.2)/0.15)
    else:
        red=min(max((t-6.3)/1.0,0),1)*0.55
        if t>9.2: red*=max(0,(9.8-t)/0.6)
        mouth='wide' if 6.3<t<9.4 else 'closed'
        sw=1.0 if 6.6<t<9.4 else 0.0
        img=face(t,red=red,mouth=mouth,sweat=sw,pupil=0 if 6.3<t<9.4 else 2)
        if 6.5<t<9.4:
            for k in range(8):
                ph=((t-6.5)*1.3+k/8)%1; side=-1 if k%2 else 1
                x=int(90+side*(54+ph*20)); y=int(128-ph*60); r=int(3+ph*6)
                pm=ell((x-r,y-r,x+r,y+r)); img[pm]=img[pm]*0.35+255*0.65
        if t<6.4:
            z=1+((6.4-t)/0.4)**2*11; img=zoom(img,z,90,177)
        if 6.6<=t<9.4:
            s='GEHIRN:'; text(img,90-tw(s)//2,6,s,n=typed(t,6.6,s))
            s='FEUER!'; text(img,90-tw(s,2)//2,17,s,col=(255,90,60),sc=2,n=typed(t,6.8,s,20))
        if 8.2<=t<9.4:
            s='IN WAHRHEIT:'; text(img,90-tw(s)//2,268,s,n=typed(t,8.2,s))
            s='0 °C WÄRMER'; text(img,90-tw(s,2)//2,282,s,sc=2,col=(140,230,255),n=typed(t,8.5,s))
        
    Image.fromarray(np.clip(img,0,255).astype(np.uint8)).save(f'{OUT}/f{f:04d}.png')
print('done')
