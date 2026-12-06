import sys,os,math,json
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from font import text, tw
W,H,FPS=270,480,30
T_END=22.0; N=int(T_END*FPS)
OUT=sys.argv[1]; os.makedirs(OUT,exist_ok=True)
R=np.random.default_rng(11)
YY,XX=np.mgrid[0:H,0:W]
def C(h): h=h.lstrip('#'); return np.array([int(h[i:i+2],16) for i in(0,2,4)],float)
def dk(c,f=0.7): return c*f
def lt(c,f=0.35): return c+(255-c)*f
def M(): return Image.new('L',(W,H),0)
def ell(b): m=M(); ImageDraw.Draw(m).ellipse([int(v) for v in b],fill=1); return np.array(m,bool)
def poly(p): m=M(); ImageDraw.Draw(m).polygon([(int(a),int(b)) for a,b in p],fill=1); return np.array(m,bool)
def rect(b): m=M(); ImageDraw.Draw(m).rectangle([int(v) for v in b],fill=1); return np.array(m,bool)
def line(p,w): m=M(); ImageDraw.Draw(m).line([(int(a),int(b)) for a,b in p],fill=1,width=w); return np.array(m,bool)
def sh(m,dx,dy):
    r=np.zeros_like(m); ys=slice(max(dy,0),H+min(dy,0)); xs=slice(max(dx,0),W+min(dx,0))
    ys2=slice(max(-dy,0),H+min(-dy,0)); xs2=slice(max(-dx,0),W+min(-dx,0)); r[ys,xs]=m[ys2,xs2]; return r
def edge(m): return m&~(sh(m,1,0)&sh(m,-1,0)&sh(m,0,1)&sh(m,0,-1))
def blob(img,m,col,ol=None,shade=3,hl=True):
    col=C(col) if isinstance(col,str) else col
    img[m]=col
    if shade:
        img[m&~sh(m,-shade,-shade)]=dk(col,0.82)
        if hl: img[m&~sh(m,2,2)]=lt(col,0.3)
    img[edge(m)]=dk(col,0.55) if ol is None else (C(ol) if isinstance(ol,str) else ol)
def dither(img,m,col,step=2,ph=0): img[m&((XX+YY+ph)%step==0)]=C(col) if isinstance(col,str) else col
def blend(img,m,col,a): img[m]=img[m]*(1-a)+np.array(col,float)*a
def zoom(img,z,cx,cy):
    cw,ch=W/z,H/z; x0=min(max(cx-cw/2,0),W-cw); y0=min(max(cy-ch/2,0),H-ch)
    xs=(x0+np.arange(W)*cw/W).astype(int); ys=(y0+np.arange(H)*ch/H).astype(int)
    return img[ys][:,xs]
def glitch(img,k):
    out=img.copy(); rr=np.random.default_rng(k)
    for _ in range(10):
        y=rr.integers(0,H-6); h=rr.integers(1,6); s=rr.integers(-12,12)
        out[y:y+h]=np.roll(img[y:y+h],s,axis=1)
    out[::2]*=0.9
    return out
def flash(img,a): return img*(1-a)+255*a
def reticle(img,x0,y0,x1,y1,col=(255,255,255),L=8):
    for (x,y,dx,dy) in((x0,y0,1,1),(x1,y0,-1,1),(x0,y1,1,-1),(x1,y1,-1,-1)):
        for i in range(L):
            img[y,x+i*dx]=col; img[y+i*dy,x]=col
def typed(t,t0,s,cps=30): return max(0,min(len(s),int((t-t0)*cps)))
def label(img,t,t0,t1,s,tx,ty,lx=None,ly=None,col=(255,255,255)):
    """small label at (lx,ly) with thin leader to target (tx,ty)"""
    if not (t0<=t<t1): return
    if lx is None: lx=int(tx-tw(s)/2)
    if ly is None: ly=12
    lx=max(3,min(W-tw(s)-3,lx))
    n=typed(t,t0,s)
    text(img,lx,ly,s,col=col,ol=None,n=n)
    u=min((t-t0)/0.25,1); sx=lx+tw(s)//2; sy=ly+9
    ex=sx+(tx-sx)*u; ey=sy+(ty-sy)*u; L=int(max(abs(ex-sx),abs(ey-sy)))+1
    for i in range(L):
        x=int(sx+(ex-sx)*i/max(L-1,1)); y=int(sy+(ey-sy)*i/max(L-1,1))
        if 0<=x<W and 0<=y<H: img[y,x]=img[y,x]*0.2+np.array([255,255,255])*0.8
    if u>=1 and 0<=ty<H-1 and 0<=tx<W-1: img[int(ty):int(ty)+2,int(tx):int(tx)+2]=255
def speed(img,s):
    if s: text(img,5,5,s,col=(255,255,255),ol=None)
SPEED_ICON={'SLOW':'} SLOW','SEK':'}} SEK','MIN':'}} MIN'}

# =============== ENVIRONMENT (meadow) ===============
def make_meadow():
    img=np.zeros((H,W,3))
    sky=[C('#7FC8E0'),C('#92D3E6'),C('#A8DDEA'),C('#BFE7EE'),C('#D4EFF0')]
    for i,c in enumerate(sky): img[i*30:(i+1)*30]=c
    for i in range(4): dither(img,rect((0,(i+1)*30-3,W,(i+1)*30+2)),sky[i+1])
    for (cx,cy,s) in((40,30,1.0),(200,55,1.3),(120,18,0.8)):
        cm=np.zeros((H,W),bool)
        for dx,dy,r in((0,0,10),(12,-4,12),(26,0,9),(13,4,10)):
            cm|=ell((cx+dx*s-r*s,cy+dy*s-r*0.6*s,cx+dx*s+r*s,cy+dy*s+r*0.6*s))
        img[cm]=C('#FFFFFF'); img[cm&~sh(cm,0,-3)]=C('#DCEEF4')
    hills=[('#9CC9B3',120,0.020,10),('#78B096',135,0.031,12),('#5B9A7D',150,0.045,9)]
    for col,base,fq,amp in hills:
        top=(base+amp*np.sin(XX[0]*fq+base)).astype(int)
        m=YY>=top[None,:]; img[m]=C(col); img[m&~sh(m,0,3)]=lt(C(col),0.15)
    g=YY>=165; img[g]=C('#5DAA47')
    for y0,c in((165,'#79BE55'),(200,'#6BB34D'),(260,'#5DAA47'),(330,'#529E40'),(400,'#4A923A')):
        dither(img,g&(YY>=y0)&(YY<y0+40),c,3,y0)
    for k in range(260):
        x=R.integers(0,W); y=int(170+R.random()**1.4*300)
        img[y:y+2,x]=C('#3F8233')
    for k in range(70):
        x=R.integers(2,W-3); y=int(172+R.random()**1.2*300); col=['#F6D04D','#E9603E','#FFFFFF','#F29BB4'][k%4]
        s=1 if y<260 else 2
        img[y-s*2:y,x]=C('#3F8233'); img[y-s*3:y-s*2+s-1+1,x-s//2:x+s//2+1]=C(col)
    return img
MEADOW=make_meadow()
def rays(img,t,a=0.18):
    for k in range(3):
        x0=30+k*80+((t*6)%40)
        m=poly([(x0,0),(x0+14,0),(x0-120,H),(x0-134,H)])
        blend(img,m,(255,250,220),a)
SKIN=C('#EDB792')
def person(t,red=0.0,mouth='closed',sweat=0.0,tears=0.0,chili=None,glass=None,crumbs=None,pupil=True):
    img=MEADOW.copy(); rays(img,t)
    S=1.5; ox=0; oy=92
    def E(b): return ell((b[0]*S+ox,b[1]*S+oy,b[2]*S+ox,b[3]*S+oy))
    def Rr(b): return rect((b[0]*S+ox,b[1]*S+oy,b[2]*S+ox,b[3]*S+oy))
    sk=SKIN*(1-red)+C('#E25A4C')*red
    blob(img,E((14,228,166,420)),'#E07A3C',shade=4)          # orange shirt
    blob(img,E((70,224,110,244)),dk(C('#E07A3C'),0.72),shade=0)
    blob(img,Rr((76,190,104,234)),dk(sk,0.88),shade=2,hl=False)
    for b in((47,140,61,170),(119,140,133,170)): blob(img,E(b),sk)
    hm=E((52,98,128,206)); blob(img,hm,sk,shade=4)
    hair=(E((48,84,132,150))&~E((60,118,120,190)))|E((56,86,124,124))
    hair&=~Rr((0,140,180,400))|((E((44,92,58,160))|E((122,92,136,160)))&Rr((0,0,180,160)))
    blob(img,hair,'#3B2418',shade=3)
    for x in(66,98):
        img[int(136*S+oy):int(138*S+oy),int(x*S):int((x+16)*S)]=C('#2E1A10')
        e=E((x+2,142,x+14,152)); img[e]=C('#FFFFFF'); img[edge(e)]=C('#6B3B2B')
        cx=int((x+8)*S); cy=int(146.5*S+oy)
        if pupil: img[cy-2:cy+3,cx-2:cx+2]=C('#2A1A14'); img[cy-2,cx-1]=C('#FFFFFF')
        else: img[cy-1:cy+1,cx-1:cx+1]=C('#2A1A14')
    img[int(150*S+oy):int(166*S+oy),int(89*S):int(91*S)]=dk(sk,0.8)
    img[int(166*S+oy):int(167*S+oy)+1,int(85*S):int(95*S)]=dk(sk,0.72)
    for x in(61,107):
        b=E((x,159,x+13,169)); dither(img,b,'#E8907E' if red<0.25 else '#C9372B')
    if mouth=='closed':
        img[int(180*S+oy):int(180*S+oy)+2,int(80*S):int(100*S)]=C('#8A3A34')
    else:
        o={'open':(74,172,106,196),'half':(79,176,101,190),'wide':(71,170,109,200)}[mouth]
        mm=E(o); img[mm]=C('#4A1622')
        img[mm&Rr((0,o[1],180,o[1]+3))]=C('#F6F1E6')
        img[mm&E((o[0]+6,(o[1]+o[3])/2,o[2]-6,o[3]+10))]=C('#E2707F'); img[edge(mm)]=C('#7E2E30')
    if tears>0:
        for x in(74,106):
            L=int((6+tears*16)*S); xx=int(x*S); y0=int(153*S+oy)
            img[y0:y0+L,xx-1:xx+2]=C('#8FD3F4'); img[y0:y0+L,xx]=C('#D4F1FF')
    if sweat>0:
        for i,(x,y0) in enumerate(((56,118),(122,122),(58,150))):
            y=y0+((t*30+i*9)%30)*sweat
            d=E((x-2,y,x+3,y+7)); blob(img,d,'#9FD8F2',shade=0)
    if chili is not None:
        cx,cy,cut=chili
        p=[((cx+60-dx)*S,(cy+dy)*S+oy) for dx,dy in [(0,-6),(16,-8),(40,-4),(56,6),(60,12),(44,8),(18,6),(0,6)]]
        cm=poly(p)&~rect((0,0,cut*S,H)); blob(img,cm,'#D8251F',shade=3)
        blob(img,poly([((cx+60)*S,(cy-6)*S+oy),((cx+70)*S,(cy-14)*S+oy),((cx+74)*S,(cy-12)*S+oy),((cx+64)*S,(cy+2)*S+oy)])&~rect((0,0,cut*S,H)),'#3E8A2A',shade=1)
        if cut>cx: blob(img,ell(((cut-2)*S,(cy-5)*S+oy,(cut+3)*S,(cy+5)*S+oy))&poly(p),'#F2A13A',shade=0)
    if glass is not None:
        gx,gy,lvl=glass
        g=rect((gx*S,gy*S+oy,(gx+22)*S,(gy+38)*S+oy))
        img[g]=img[g]*0.55+np.array([225,240,250])*0.45
        mk=g&(YY>=(gy+38-34*lvl)*S+oy)&~edge(g); img[mk]=C('#FBFBF6'); img[mk&~sh(mk,-3,0)]=C('#E4E6EE')
        img[edge(g)]=C('#9FB8C8'); img[g&(XX==int(gx*S)+3)]=C('#FFFFFF')
        rim=ell((gx*S-1,gy*S+oy-3,(gx+22)*S+1,gy*S+oy+4)); img[edge(rim)]=C('#C9DCE8')
    if crumbs:
        for (x,y) in crumbs:
            x,y=int(x*S),int(y*S+oy)
            if 0<=x<W-3 and 0<=y<H-3: img[y:y+3,x:x+3]=C('#E23A2A')
    return img
MOUTH=(90*1.5,182*1.5+92)

# =============== TONGUE SURFACE (top view) ===============
def make_surface():
    img=np.zeros((H,W,3)); img[:]=C('#E58A98')
    pts=R.uniform(0,1,(260,2))*[W,H]
    d=((XX[...,None]-pts[:,0])**2+(YY[...,None]-pts[:,1])**2); lab=d.argmin(-1); dm=np.sqrt(d.min(-1))
    img[dm<5]=C('#F2A6B3'); img[dm<3]=C('#F7C0C8'); img[(dm>=5)&(dm<6.2)]=C('#C96A7B')
    dither(img,dm>=6.2,'#D97B8B',3)
    return img
SURF=make_surface()

# =============== CROSS-SECTION ===============
def wav(x,base,a=6,f=0.045,p=0.0): return base+a*np.sin(x*f+p)
def make_section():
    img=np.zeros((H,W,3)); img[:]=C('#2B0F1E')
    for k in range(120):
        x=R.integers(0,W); y=R.integers(0,110); img[y,x]=C('#5A2A40') if k%3 else C('#7A4A60')
    x=XX[0]
    top=wav(x,122,4,0.07).astype(int)
    tis=YY>=top[None,:]
    # surface layer: flattened bricks
    surf=tis&(YY<top[None,:]+16)
    img[surf]=C('#F0C9A0')
    for row in range(2):
        yb=top+row*8
        for xx in range(W):
            img[yb[xx],xx]=C('#C99A6A')
        for k in range(0,W,14):
            xs=k+(7 if row else 0)
            if xs<W:
                for yy in range(yb[xs],yb[xs]+8): img[yy,xs]=C('#C99A6A')
    img[surf&~sh(surf,0,-2)]=C('#FBE3C4')
    # epithelium voronoi
    ep_top=top+16; bas=wav(x,318,7,0.05,1.0).astype(int)
    epi=(YY>=ep_top[None,:])&(YY<bas[None,:])
    pts=np.c_[R.uniform(0,W,240),R.uniform(130,330,240)]
    sub=(slice(110,340),)
    yy,xx=np.mgrid[110:340,0:W]
    d=(xx[...,None]-pts[:,0])**2+(yy[...,None]-pts[:,1])**2
    o=np.argsort(d,axis=-1)[...,:2]; d1=np.take_along_axis(d,o[...,:1],-1)[...,0]; d2=np.take_along_axis(d,o[...,1:2],-1)[...,0]
    border=(np.sqrt(d2)-np.sqrt(d1))<1.6
    lab=o[...,0]
    cellcol=[C('#F4B9C6'),C('#F7C6D1'),C('#EFAFBE')]
    E=np.zeros((H,W,3)); 
    for i in range(len(pts)): E[110:340][lab==i]=cellcol[i%3]
    # inner shading
    inner=np.sqrt(d1); shade=(inner>5)
    img[epi]=E[epi]
    sh_m=np.zeros((H,W),bool); sh_m[110:340]=(np.sqrt(d2)-np.sqrt(d1))<4
    blend(img,epi&sh_m,C('#D98EA2'),0.5)
    bm=np.zeros((H,W),bool); bm[110:340]=border; img[epi&bm]=C('#B85A78')
    for (px,py) in pts:
        if 0<=py<H:
            n=ell((px-3,py-2,px+2,py+2))&epi
            img[n]=C('#A63A5E'); img[n&~sh(n,1,1)]=C('#C9557A')
    # basal columns
    bl=(YY>=bas[None,:])&(YY<bas[None,:]+20)
    img[bl]=C('#D66A8A')
    for k in range(0,W,7):
        img[bas[k]:bas[k]+20,k]=C('#A8456A')
    for k in range(3,W,7): 
        y=bas[k]+12; img[y-3:y+2,k-1:k+2]=C('#8E2E55')
    img[bl&~sh(bl,0,-2)]=C('#E888A4')
    mem=(YY>=bas[None,:]+20)&(YY<bas[None,:]+25); img[mem]=C('#F7E6C4'); img[mem&(YY==bas[None,:]+24)]=C('#D7BE96')
    # dermis
    der=(YY>=bas[None,:]+25)&(YY<420); img[der]=C('#E8A2AE')
    for k in range(14):
        ph=R.uniform(0,6); y0=R.uniform(345,410); fq=R.uniform(0.03,0.08)
        xs=np.arange(W); ys=(y0+8*np.sin(xs*fq+ph)).astype(int)
        ok=(ys>=0)&(ys<H); m=np.zeros((H,W),bool); m[ys[ok],xs[ok]]=True; m&=der; img[m]=C('#D4848F')
    dither(img,der,'#E297A5',4)
    # vessel
    img[420:480]=C('#7E1224')
    return img,top,bas
SEC,TOP,BAS=make_section()
VTOP=424
def vessel(img,t,dil=0.0):
    vt=int(VTOP-dil*14)
    v=YY>=vt
    img[v]=C('#8E1A2C')*(1-dil*0.2)+C('#B02438')*dil*0.2
    img[v&(YY<vt+3)]=C('#E06E80'); img[v&(YY>=vt+3)&(YY<vt+5)]=C('#5E0E1C')
    for k in range(16):
        x=((k*37+t*(30+dil*25))%(W+30))-15; y=vt+12+(k*13)%(480-vt-18)
        r=ell((x-6,y-4,x+6,y+4)); blob(img,r,'#D2283F',shade=1); img[ell((x-2,y-1,x+2,y+1))]=C('#A81A2E')
NERVES=[]
for bx in(52,138,222):
    tips=[]
    for k in range(3):
        tips.append((bx+(k-1)*30+R.uniform(-5,5), R.uniform(168,205)))
    NERVES.append((bx,tips))
def nerve_paths(bx,tips):
    stem=[(bx+6,470),(bx+2,430),(bx-3,380),(bx,BAS[int(bx)]+6)]
    branches=[]
    for (tx,ty) in tips:
        y0=BAS[int(bx)]+6
        m1=(bx+(tx-bx)*0.15,y0-30); m2=(bx+(tx-bx)*0.75,ty+40)
        branches.append([(bx,y0),m1,m2,(tx,ty)])
    return stem,branches
NP=[nerve_paths(*n) for n in NERVES]
NMASK=[]; 
for stem,br in NP:
    m=line(stem,5)
    for b in br: m|=line(b,3)
    NMASK.append(m)
def nerves(img,glow):
    for i,(stem,br) in enumerate(NP):
        g=glow[i]
        col=C('#D9A55B')*(1-g)+C('#FFE45A')*g
        m=NMASK[i]
        if g>0.05:
            halo=(sh(m,2,0)|sh(m,-2,0)|sh(m,0,2)|sh(m,0,-2)|sh(m,3,3)|sh(m,-3,-3))&~m
            dither(img,halo,(255,230,120),2)
        img[m]=col; img[edge(m)]=dk(C('#8A5A2B'),1.0)*(1-g)+C('#E0A020')*g
        core=line(stem,1)
        for b in br: core|=line(b,1)
        img[core]=lt(col,0.35)
        for (tx,ty) in NERVES[i][1]:
            k=ell((tx-3,ty-3,tx+3,ty+3)); blob(img,k,col,ol=dk(C('#8A5A2B')) if g<0.5 else C('#E0A020'),shade=1)
            img[int(ty)-1:int(ty)+1,int(tx)-4:int(tx)-2]=C('#7B5CC9')   # TRPV1 dots
            img[int(ty)-1:int(ty)+1,int(tx)+3:int(tx)+5]=C('#7B5CC9')
def pathpt(pts,u):
    seg=len(pts)-1; s_=min(int(u*seg),seg-1); f=u*seg-s_
    a,b=pts[s_],pts[s_+1]; return a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f
def pulses(img,t,t0,t1,i):
    stem,br=NP[i]
    for k in range(10):
        st=t0+k*0.28+i*0.09
        u=(t-st)/0.9
        if st>t1 or not(0<=u<=1): continue
        b=br[k%3]; full=list(reversed(b))+list(reversed(stem))[1:]
        x,y=pathpt(full,u); x,y=int(x),int(y)
        if 2<=x<W-3 and 2<=y<H-3: img[y-2:y+3,x-1:x+2]=255; img[y-1:y+2,x-2:x+3]=255; img[y,x]=C('#FFF27A')
# capsaicin droplets: each targets a nerve tip
DROPS=[]
for i,(bx,tips) in enumerate(NERVES):
    for j,(tx,ty) in enumerate(tips):
        DROPS.append(dict(n=i,tx=tx,ty=ty,x0=tx+R.uniform(-25,25),t0=3.9+R.uniform(0,0.9)+j*0.08))
def drop_pos(d,t):
    # fall through cavity to surface, then seep down between cells to tip
    sy=TOP[int(np.clip(d['x0'],0,W-1))]-2
    if t<d['t0']: return None
    u=(t-d['t0'])
    if u<0.8: return d['x0'], -10+(sy+10)*(u/0.8)**1.5, 'fall'
    v=min((u-0.8)/1.3,1)
    x=d['x0']+(d['tx']-d['x0'])*v+2*math.sin(u*7); y=sy+(d['ty']-4-sy)*v
    return x,y,('seep' if v<1 else 'bound')
def capsaicin(img,x,y,glow=False):
    x,y=int(x),int(y)
    if 0<=x<W-6 and 0<=y<H-6:
        m=ell((x-3,y-3,x+3,y+3)); blob(img,m,'#FF7A2A',ol='#B8401A',shade=0)
        img[y-1,x-1]=C('#FFE0B0')
        if glow: dither(img,ell((x-6,y-6,x+6,y+6))&~m,(255,170,80),2)
def beams(img,t,a):
    for k in range(4):
        x0=40+k*62+math.sin(t*2+k)*4
        m=poly([(x0,0),(x0+8,0),(x0+4,118),(x0-4,118)])
        blend(img,m,(255,200,120),a)
CASEIN=[(R.uniform(15,255),R.uniform(10,100),R.uniform(0,6)) for _ in range(9)]

events=[]   # (time, kind) for sound sync
def ev(t,k):
    if not any(abs(e[0]-t)<1e-6 and e[1]==k for e in events): events.append((round(t,3),k))

def section_frame(t,phase):
    img=SEC.copy()
    if phase=='burn':
        dil=min(max((t-8.6)/0.8,0),1)
    elif phase=='milk':
        dil=max(0,1-max(0,(t-16.4)/1.0))
    else: dil=0
    vessel(img,t,dil)
    glow=[0,0,0]
    bound_cnt=[0,0,0]
    if phase=='burn':
        for d in DROPS:
            p=drop_pos(d,t)
            if p and p[2]=='bound': bound_cnt[d['n']]+=1
        glow=[min(1,c/2)*(0.75+0.25*(int(t*10)%2)) for c in bound_cnt]
    elif phase=='milk':
        rel=[]
        for i in range(3):
            g=1.0-min(max((t-15.2-i*0.4)/1.2,0),1)
            glow[i]=g*(0.75+0.25*(int(t*10)%2))
    nerves(img,glow)
    if phase=='burn':
        a=0.35 if 3.9<t<6.2 else max(0,0.35-(t-6.2)*0.3) if t>=6.2 else 0
        if a>0: beams(img,t,a)
        for d in DROPS:
            p=drop_pos(d,t)
            if p: capsaicin(img,p[0],p[1],glow=(p[2]=='bound'))
        for i in range(3):
            if glow[i]>0.3: pulses(img,t,6.6,99,i)
    if phase=='milk':
        # casein blobs fall, capsaicin attracted out of tissue
        for k,(cx,cy,ph) in enumerate(CASEIN):
            u=min(max((t-13.3-k*0.06)/0.7,0),1)
            x=cx+3*math.sin(t*2+ph); y=-14+(cy+14)*u
            m=ell((x-6,y-5,x+6,y+5)); blob(img,m,'#FFFFFF',ol='#B9BCCB',shade=2)
            img[int(y),int(x)-1:int(x)+1]=C('#D8DAE6')
        for j,d in enumerate(DROPS):
            k=j%len(CASEIN); cx,cy,ph=CASEIN[k]
            st=14.0+j*0.18; u=min(max((t-st)/0.8,0),1)
            if u>=1: 
                tx=cx+3*math.sin(t*2+ph)+(j%3-1)*5; ty=cy+5; capsaicin(img,tx,ty); continue
            x=d['tx']+(cx-d['tx'])*u**1.6; y=d['ty']-4+(cy+5-(d['ty']-4))*u**1.6
            capsaicin(img,x,y,glow=(u==0))
        for i in range(3):
            if glow[i]>0.3: pulses(img,t,12.0,15.0,i)
    return img

def section_labels(img,t,phase):
    if phase=='burn':
        d=DROPS[2]; p=drop_pos(d,t)
        if p: label(img,t,4.1,5.4,'CAPSAICIN',p[0],p[1],ly=14,col=(255,190,120))
        d=DROPS[5]; p=drop_pos(d,t)
        if p: label(img,t,5.4,6.6,'FETTLÖSLICH: DRINGT EIN',p[0],p[1],ly=14)
        tx,ty=NERVES[1][1][1]; label(img,t,6.6,7.9,'TRPV1 = HITZE-SENSOR',tx+4,ty,ly=14,col=(200,180,255))
        label(img,t,7.9,9.0,'SIGNAL AN GEHIRN: FEUER!',138,440,ly=14,col=(255,236,120))
        label(img,t,9.0,10.4,'GEFÄSSE WEIT = ROT',200,VTOP-12,ly=14,col=(255,150,150))
    if phase=='milk':
        x,y,ph=CASEIN[4]; label(img,t,13.4,14.6,'MILCH: CASEIN',x,y-5,ly=150 if False else 14)
        label(img,t,14.6,16.2,'CASEIN LOCKT CAPSAICIN AN',CASEIN[2][0],CASEIN[2][1]+5,ly=14,col=(170,255,170))
        tx,ty=NERVES[0][1][2]; label(img,t,16.2,17.8,'SENSOR BERUHIGT',tx,ty,ly=14,col=(200,180,255))

# =============== TIMELINE ===============
for f in range(N):
    t=f/FPS
    spd=''
    if t<3.0:     # env: bite
        crumbs=None; mouth='closed'; chili=(84,184,0)
        if t<0.9: chili=(84+int(max(0,0.6-t)*40),184,0)
        if 0.9<=t<1.4: mouth='open'; chili=(84-int((t-0.9)*14),184,0)
        if 1.4<=t<1.9:
            chili=(77,184,96+int((t-1.4)*120)) if t<1.6 else None
            mouth='half' if int((t-1.4)*14)%2 else 'closed'
            crumbs=[(96+v*(t-1.4)*60*math.cos(a),184+(t-1.4)*80*v*math.sin(a)+(t-1.4)**2*300) for a,v in zip(np.linspace(-2.6,0.4,7),np.linspace(0.6,1.4,7))]
            if t<1.4+1/FPS: ev(1.4,'bite')
        if t>=1.9: chili=None; mouth='half' if int(t*8)%2 else 'closed'
        img=person(t,mouth=mouth,chili=chili,crumbs=crumbs)
        if 1.2<=t: spd='SLOW'
        if 2.0<=t<2.6:
            if int(t*12)%2==0 or t>2.3: reticle(img,int(MOUTH[0]-26),int(MOUTH[1]-22),int(MOUTH[0]+26),int(MOUTH[1]+22))
            if t<2.0+1/FPS: ev(2.0,'reticle')
        if t>=2.6:
            img=zoom(img,1+((t-2.6)/0.4)**2*14,MOUTH[0],MOUTH[1])
            if t<2.6+1/FPS: ev(2.6,'zoom')
    elif t<3.9:   # tongue surface
        img=SURF.copy(); spd='SLOW'
        if t<3.2: img=zoom(img,4-3*((t-3.0)/0.2),W/2,H/2)
        label(img,t,3.15,3.9,'ZUNGE',W//2,H//2,ly=150)
        if 3.35<=t: 
            if int(t*12)%2==0 or t>3.55: reticle(img,W//2-20,H//2-20,W//2+20,H//2+20)
            if t<3.35+1/FPS: ev(3.35,'reticle')
        if t>=3.65:
            img=zoom(img,1+((t-3.65)/0.25)**2*12,W/2,H/2)
            if t<3.65+1/FPS: ev(3.65,'zoom')
    elif t<10.4:  # section: burn
        img=section_frame(t,'burn'); section_labels(img,t,'burn'); spd='SLOW'
        if t<4.0: img=glitch(img,f)
    elif t<13.0:  # env: red, sweat, milk
        red=min((t-10.4)/0.6,1)*0.55*(1 if t<12.4 else max(0.3,1-(t-12.4)))
        g=None
        if t>=11.3:
            u=min((t-11.3)/0.5,1); gx=130-(130-80)*u; gy=210-(210-170)*u
            lvl=1.0 if t<11.9 else max(0.2,1-(t-11.9)/0.8)
            g=(gx,gy,lvl)
        mouth='wide' if t<11.6 else 'closed'
        img=person(t,red=red,mouth=mouth,sweat=1.0,tears=min((t-10.6)/0.5,1) if t>10.6 else 0,glass=g,pupil=False)
        spd='SLOW'
        if t<10.55: img=glitch(img,f)
        label(img,t,10.6,11.3,'SCHWITZEN + TRÄNEN',int(56*1.5),int(118*1.5+92),ly=14,col=(160,225,255))
        label(img,t,11.4,12.6,'MILCH',int((g[0]+11)*1.5) if g else 150,int(g[1]*1.5+92) if g else 300,ly=14)
        if 11.3<=t<11.3+1/FPS: ev(11.3,'blip_hi')
        if 11.9<=t<12.9 and (f%6==0): ev(round(t,3),'gulp')
        if t>=12.55:
            img=zoom(img,1+((t-12.55)/0.45)**2*14,MOUTH[0],MOUTH[1])
            if t<12.55+1/FPS: ev(12.55,'zoom')
    elif t<18.2:  # section: milk
        img=section_frame(t,'milk'); section_labels(img,t,'milk')
        spd='SLOW' if t<16.0 else 'MIN'
        if t<13.12: img=glitch(img,f)
    else:         # env: fade, timelapse, loop
        u=min((t-18.2)/2.4,1)
        red=0.2*(1-u)
        img=person(t*6 if t<20.6 else t,red=red,mouth='closed',sweat=0.0,pupil=True,
                   chili=(84+int(max(0,21.6-t)*40),184,0) if t>=21.0 else None)
        # day-light sweep (timelapse)
        if t<20.6:
            k=(t-18.2)/2.4; band=poly([(W*(1.4-k*1.8),0),(W*(1.4-k*1.8)+90,0),(W*(1.0-k*1.8)+90,H),(W*(1.0-k*1.8),H)])
            blend(img,~band,(20,30,60),0.25*math.sin(k*math.pi))
            spd='MIN'
        label(img,t,18.6,20.4,'BRENNEN LÄSST NACH',int(70*1.5),int(165*1.5+92),ly=14,col=(170,255,170))
        if t<18.35: img=glitch(img,f)
        if 21.0<=t<21.0+1/FPS: ev(21.0,'blip_hi')
    speed(img,SPEED_ICON.get(spd,''))
    Image.fromarray(np.clip(img,0,255).astype(np.uint8)).save(f'{OUT}/f{f:04d}.png')
# sound events from drops / captures
for d in DROPS: events.append((round(d['t0']+0.8,3),'blip_lo'))
for d in DROPS: events.append((round(d['t0']+2.1,3),'blip_hi'))
for j in range(len(DROPS)): events.append((round(14.0+j*0.18+0.8,3),'blip_cap'))
for x in (4.0,10.4,13.0,18.2): events.append((x,'glitch'))
events.append((6.6,'zap')); events.append((7.9,'pulse')); events.append((9.0,'pulse'))
json.dump(sorted(events),open(os.path.join(OUT,'events.json'),'w'))
print('done',len(events))
