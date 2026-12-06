"""v3 composite: hook (frames_full) + world A + story + aerial remap + end -> job/frames_v3"""
import sys, os, math, shutil
import numpy as np
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__)); JOB=os.path.join(HERE,'..','job'); OUT=os.path.join(JOB,'frames_v3')
os.makedirs(OUT,exist_ok=True)
TARGET=21; SP_PX=1080*1.95/3.77
def clamp(x,a,b): return max(a,min(b,x))
def ease3(u): u=clamp(u,0,1); return 1-(1-u)**3
def pos_end(t):
    s=clamp((t-56.0)/4.0,0,1); return TARGET+ease3(s)*s*10
def src_of(f):
    if f<226: return None
    if f<405: return os.path.join(HERE,'world','b_%04d.png'%f),None
    if 1056<=f<1130: return os.path.join(HERE,'world','b_%04d.png'%(f-1056+1260)),None
    if f<1625: return os.path.join(HERE,'story','b_%04d.png'%f),None
    return os.path.join(HERE,'end','b_%04d.png'%f),pos_end
a,b=int(sys.argv[1]),int(sys.argv[2])
rng=np.random.default_rng(a); miss=0
for f in range(a,b):
    o=os.path.join(OUT,'f_%04d.png'%f)
    if os.path.exists(o): continue
    if f<226: shutil.copy(os.path.join(JOB,'frames_full','f_%04d.png'%f),o); continue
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
    x=x+rng.normal(0,3.2,x.shape[:2])[...,None]
    base=Image.fromarray(np.clip(x,0,255).astype(np.uint8)).convert('RGBA')
    ov=os.path.join(JOB,'ov_cap','f_%04d.png'%f)
    if os.path.exists(ov): base=Image.alpha_composite(base,Image.open(ov).convert('RGBA'))
    base.convert('RGB').save(o)
print('done',a,b,'missing',miss)
