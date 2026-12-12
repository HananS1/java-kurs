# Erzeugt leise Objekt-Sounds selbst (keine KI, keine Credits).
import numpy as np, wave, sys
SR=44100; OUT=sys.argv[1]; rng=np.random.default_rng(7)
def save(n,x):
    x=x/np.max(np.abs(x))*0.9; x=np.concatenate([x,np.zeros(int(.05*SR))])
    w=wave.open(f'{OUT}/{n}.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype(np.int16).tobytes());w.close()
t=lambda d:np.arange(int(d*SR))/SR
def lp(x,a):
    y=np.zeros_like(x);s=0
    for i,v in enumerate(x): s+=a*(v-s);y[i]=s
    return y
def env(d,a,r): tt=t(d);return np.minimum(1,tt/a)*np.exp(-np.maximum(0,tt-a)/r)
# Uhr: 4 Ticks (tick/tack)
x=np.zeros(int(1.6*SR))
for k in range(4):
    o=int(k*.4*SR);d=t(.03);f=3200 if k%2==0 else 2500
    x[o:o+len(d)]+=np.sin(2*np.pi*f*d)*np.exp(-d/.006)+rng.normal(0,.3,len(d))*np.exp(-d/.003)
save('tick',x)
# Spray: Rauschen, hochpass-artig
d=.75;n=rng.normal(0,1,int(d*SR));n=n-lp(n,.25);save('spray',n*env(d,.04,.35))
# Strom-Zap
d=.35;tt=t(d);x=np.sign(np.sin(2*np.pi*110*tt))*.5+rng.normal(0,.6,len(tt))*(rng.random(len(tt))>.7);x=lp(x,.35)*env(d,.005,.12);save('zap',x)
# Aufsteigen / Abfallen (sanfter Sinus-Sweep)
d=.45;tt=t(d);f=300+900*(tt/d)**1.5;x=np.sin(2*np.pi*np.cumsum(f)/SR)*env(d,.03,.25);save('rise',x)
f=900-650*(tt/d)**.7;x=np.sin(2*np.pi*np.cumsum(f)/SR)*env(d,.01,.3);save('fall',x)
# Brutzeln/Hitze: knisterndes Rauschen
d=.9;n=rng.normal(0,1,int(d*SR))*(rng.random(int(d*SR))>.93)*2+rng.normal(0,.15,int(d*SR));n=n-lp(n,.2);save('sizzle',n*env(d,.08,.5))
# Tropfen/Blubb klein
d=.18;tt=t(d);f=1400-1000*(tt/d)**.4;x=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt/.05);save('drip',x)
# Schieben/Schalter-Slide
d=.3;n=rng.normal(0,1,int(d*SR));n=lp(n,.08);save('slide',n*np.sin(np.pi*t(d)/d)**2)
# Ding (weiche Glocke)
d=1.0;tt=t(d);x=(np.sin(2*np.pi*1320*tt)+.5*np.sin(2*np.pi*2640*tt)+.3*np.sin(2*np.pi*3960*tt*1.01))*np.exp(-tt/.3)*np.minimum(1,tt/.003);save('ding',x)
# Pop (für CTA)
d=.14;tt=t(d);f=500+700*np.exp(-tt/.02);x=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt/.035)*np.minimum(1,tt/.002);save('pop',x)
# Wind/Lüfter
d=1.0;n=lp(rng.normal(0,1,int(d*SR)),.04);save('wind',n*np.sin(np.pi*t(d)/d))
print('ok')
