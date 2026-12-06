"""v3 composite: hook (frames_full) + world A + story + aerial remap + end -> job/frames_v3"""
import sys, os, math, shutil
import numpy as np
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__)); JOB=os.path.join(HERE,'..','job'); OUT=os.path.join(JOB,'frames_tg')
os.makedirs(OUT,exist_ok=True)
TARGET=21; SP_PX=1080*1.95/3.77
def clamp(x,a,b): return max(a,min(b,x))
def ease3(u): u=clamp(u,0,1); return 1-(1-u)**3
def pos_end(t):
    s=clamp((t-50.89)/2.14,0,1); return TARGET+(1-(1-s)**4)*10
T0,T1=0.10,5.25
def pos(t):
    if t<T0: return 0.0
    u=clamp((t-T0)/(T1-T0),0,1)
    p=TARGET*ease3(u)+0.42*math.sin(clamp((u-0.80)/0.20,0,1)*math.pi)
    if t>T1:
        d=t-T1; p=TARGET+math.sin(d*22)*math.exp(-d*9)*0.05
    return p
GAM=float(os.environ.get('GAM','1.0'))
def src_of(f):
    if f<226: return os.path.join(HERE,'hook_tg','b_%04d.png'%f),pos
    if f<1527: return os.path.join(HERE,'story_tg','b_%04d.png'%f),None
    return os.path.join(HERE,'end_tg','b_%04d.png'%f),pos_end
a,b=int(sys.argv[1]),int(sys.argv[2])
rng=np.random.default_rng(a); miss=0
for f in range(a,b):
    o=os.path.join(OUT,'f_%04d.png'%f)
    if os.path.exists(o): continue
    src,pf=src_of(f)
    if not os.path.exists(src): print('missing',src); miss+=1; continue
    t=f/30
    im=Image.open(src).convert('RGB')
    if im.size!=(1080,1920): im=im.resize((1080,1920),Image.LANCZOS)
    x=np.asarray(im,dtype=np.float32)
    if pf:
        n=int(min(60,abs(pf(t+1/60)-pf(t-1/60))*SP_PX*0.5))
        if n>=2:
            acc=np.zeros_like(x)
            for k in range(n): acc+=np.roll(x,k-n//2,axis=1)
            x=acc/n
    if 226<=f<1527:
        m=float(x[::8,::8].mean()); g=0.70+0.30*clamp((m-35)/65,0,1)
        x=255*(x/255)**g
    x=x+rng.normal(0,3.2,x.shape[:2])[...,None]
    base=Image.fromarray(np.clip(x,0,255).astype(np.uint8)).convert('RGBA')
    ov=os.path.join(JOB,'ov_hook_tg' if f<226 else 'ov_cap_tg','f_%04d.png'%f)
    if os.path.exists(ov): base=Image.alpha_composite(base,Image.open(ov).convert('RGBA'))
    base.convert('RGB').save(o)
print('done',a,b,'missing',miss)
