import numpy as np,wave,math,json
SR=44100;DUR=60.0;N=int(SR*DUR)
def ld(f):
    w=wave.open(f);return np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,w.getnchannels()).mean(1)/32768.
def place(buf,x,t,g=1.0,fin=0.0,fout=0.0,maxlen=None):
    if maxlen: x=x[:int(maxlen*SR)]
    x=x.copy()*g
    if fin>0: n=min(len(x),int(fin*SR));x[:n]*=np.linspace(0,1,n)
    if fout>0: n=min(len(x),int(fout*SR));x[-n:]*=np.linspace(1,0,n)
    s=int(t*SR);e=min(N,s+len(x))
    if s<N: buf[s:e]+=x[:e-s]
def ease3(u): u=min(max(u,0),1);return 1-(1-u)**3
TARGET,T0,T1=21,0.10,5.25;LAND=5.35;FLASH=5.97;SHATTER=FLASH+0.42;RE=7.52
W=json.load(open('../timing_full.json'))['words'];DER=[w for w in W if w['w']=='Der'][0]['s'];PEND=[w for w in W if w['w']=='Pestarzt!'][0]['e']
def pos(t):
    u=min(max((t-T0)/(T1-T0),0),1);p=TARGET*ease3(u)+0.42*math.sin(min(max((u-0.8)/0.2,0),1)*math.pi)
    if t>T1:d=t-T1;p=TARGET+math.sin(d*22)*math.exp(-d*9)*0.05
    return p
voice=np.zeros(N);sfx=np.zeros(N);bed=np.zeros(N)
v=ld('voicefull.wav');v=v[:int(13.52*SR)];v[-int(0.04*SR):]*=np.linspace(1,0,int(0.04*SR));a,b=int(DER*SR),int((PEND+0.05)*SR)
seg=v[a:b].copy();v[a:b]*=1.35
tail=np.zeros(len(seg)+int(0.9*SR))
for d,g in [(0.11,0.32),(0.23,0.2),(0.38,0.12),(0.55,0.06)]:
    k=int(d*SR);tail[k:k+len(seg)]+=seg*g
tail=np.convolve(tail,np.ones(9)/9,'same')
place(voice,v,0,1.1);place(voice,tail,DER,1.0)
clack=ld('clack.wav')
def clacks(posf,t0,t1,gain=0.9):
    last=-1;prev=posf(t0)
    for i in range(int(t0*1000)+1,int(t1*1000)):
        t=i/1000;p=posf(t);step=2 if (posf(t+0.01)-p)/0.01<6 else 1
        if math.floor((prev+0.5)*step)!=math.floor((p+0.5)*step) and t-last>0.045:
            sp=abs(posf(t+0.01)-p)/0.01;g=0.55 if sp>8 else 0.8 if sp>3 else 1.0
            place(sfx,clack,t,g*gain);last=t
        prev=p
clacks(pos,0,T1+0.03)
place(bed,ld('rail.wav'),0.05,0.30,0.1,0.4,maxlen=T1-0.1)
place(sfx,ld('hit.wav'),T1,0.55,0,0.6,maxlen=1.2)
place(sfx,ld('crack.wav')[int(1.5*SR):int(2.1*SR)],SHATTER-0.58,0.85,0.02,0.05)
place(sfx,ld('shatter.wav'),SHATTER-0.293,1.0,0,1.0,maxlen=2.4)
place(sfx,ld('boom.wav'),SHATTER-0.792,0.6,0,0.8,maxlen=2.0)
place(sfx,ld('hit.wav'),DER-0.02,0.35,0,0.5,maxlen=1.0)
place(bed,ld('alarm.wav'),0,0.13,0.1,0.5,maxlen=5.8)
place(bed,ld('hum.wav'),0,0.12,0.2,0.6,maxlen=RE)
# ===== new story (v3) =====
S0=13.62
st=ld('story_final.wav');place(voice,st,S0,1.1)
SW=[(w,s0+S0,e0+S0) for w,s0,e0 in json.load(open('story2_words.json'))]
wh=ld('whoosh.wav')
CUTS=[15.08,17.56,21.66,23.98,24.86,26.63,29.12,31.58,33.24,35.20,37.66,40.70,42.96,44.75,46.48,48.61,51.32,54.15]
for t in CUTS: place(sfx,wh,t-0.1,0.22)
cn=ld('coins.wav')[int(0.33*SR):int(0.95*SR)]
for k,t in enumerate([13.98,14.28,14.58]): place(sfx,cn,t-0.02,0.9-0.1*k,0,0.15)
kn=ld('knock.wav')[int(3.76*SR):int(4.02*SR)]
for t in [21.66+.95,21.66+1.45,21.66+1.95]: place(sfx,kn,t-0.01,1.3,0,0.08)
place(sfx,ld('hiss.wav'),23.98,0.2,0.05,0.4,maxlen=1.0)
place(sfx,ld('quill.wav'),31.6,0.7,0.05,0.3,maxlen=1.7)
place(sfx,ld('cart.wav'),33.0,0.9,0.1,0.4)
place(bed,ld('bell.wav'),35.2,0.8,0,2.0,maxlen=5)
place(bed,ld('city.wav'),33.2,0.25,0.5,1.0,maxlen=6)
kt=[w for w in SW if w[0]=='kratzt.'][0][1]
place(sfx,ld('scratch.wav'),kt-0.3,1.0,0.02,0.3)
place(sfx,ld('rats.wav'),40.8,0.6,0.05,0.5,maxlen=2.4)
place(sfx,ld('scratch.wav'),41.3,0.5,0.02,0.3)
place(sfx,ld('hit.wav'),51.32+1.0,0.35,0,0.4,maxlen=0.8)
place(sfx,ld('boom.wav'),53.0-0.792,0.5,0,0.8,maxlen=1.6)
place(bed,ld('drone.wav'),FLASH-0.1,0.22,0.3,1.0,maxlen=12)
dr=ld('drone.wav')
for t0 in range(12,56,10): place(bed,dr,FLASH-0.1+t0-0.5,0.18,0.5,0.5,maxlen=10.5)
place(bed,ld('bell.wav'),RE,0.9,0,2.0,maxlen=6)
place(bed,ld('city.wav'),7.6,0.25,0.8,1.0,maxlen=6.0)
# end spin loop
def pos2(t):
    s=min(max((t-56.0)/4.0,0),1);return TARGET+ease3(s)*s*10
clacks(pos2,56.0,DUR,0.8)
place(bed,ld('rail.wav'),56.0,0.3,0.2,0.3,maxlen=4.0)
place(bed,ld('alarm.wav'),54.2,0.12,0.3,0.5,maxlen=5.8)
env=np.abs(voice);k=int(0.05*SR);env=np.convolve(env,np.ones(k)/k,'same')
duck=np.where(env>0.02,0.5,1.0);k2=int(0.12*SR);duck=np.convolve(duck,np.ones(k2)/k2,'same')
sfx*=0.72
mix=voice+sfx+bed*duck
for name,x in [('stem_voice3',voice),('mix_v3',mix)]:
    y=np.clip(x,-1,1);w=wave.open(name+'.wav','w');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((y*32767).astype(np.int16).tobytes());w.close()
print('ok',DER,PEND)
