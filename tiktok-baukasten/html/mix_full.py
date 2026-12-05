import numpy as np,wave,math,json
SR=44100;DUR=59.4;N=int(SR*DUR)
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
v=ld('voicefull.wav');a,b=int(DER*SR),int((PEND+0.05)*SR)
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
# story
wh=ld('whoosh.wav')
for t in [RE,13.5,20.9,24.25,26.58,33.7,40.72,45.84,55.58]: place(sfx,wh,t-0.12,0.55)
st=ld('stamp.wav');ht=ld('hit.wav')
for t in [RE+0.38,32.43,39.95,53.7]: place(sfx,st,t,1.6,0,0.3,maxlen=0.8);place(sfx,ht,t-0.02,0.3,0,0.4,maxlen=0.8)
place(sfx,ld('quill.wav'),29.6,0.7,0.05,0.3,maxlen=2.4)
place(sfx,ld('rats.wav'),36.9,0.55,0.05,0.5)
place(sfx,ld('hiss.wav'),21.0,0.25,0.3,0.8,maxlen=2.5)
# rome counter ticks
for k in range(18):
    u=k/18;t=40.9+1.6*(1-(1-u)**(1/3)) ;place(sfx,clack,t,0.35)
place(sfx,ld('boom.wav'),43.1-0.792,0.4,0,0.8,maxlen=1.8)
place(bed,ld('city.wav'),13.4,0.30,0.8,1.5,maxlen=32.4)
place(bed,ld('drone.wav'),FLASH-0.1,0.22,0.3,1.0,maxlen=12)
dr=ld('drone.wav')
for t0 in range(12,60,10): place(bed,dr,FLASH-0.1+t0-0.5,0.18,0.5,0.5,maxlen=10.5)
place(bed,ld('bell.wav'),RE,0.9,0,2.0,maxlen=6)
place(bed,ld('bell.wav'),45.84,0.7,0,2.0,maxlen=6)
# end spin loop
def pos2(t):
    s=min(max((t-57.6)/1.8,0),1);return TARGET+ease3(s)*s*6
clacks(pos2,57.6,DUR,0.8)
place(bed,ld('rail.wav'),57.6,0.3,0.2,0.3,maxlen=1.8)
env=np.abs(voice);k=int(0.05*SR);env=np.convolve(env,np.ones(k)/k,'same')
duck=np.where(env>0.02,0.5,1.0);k2=int(0.12*SR);duck=np.convolve(duck,np.ones(k2)/k2,'same')
sfx*=0.72
mix=voice+sfx+bed*duck
for name,x in [('stem_voice',voice),('mix_full',mix)]:
    y=np.clip(x,-1,1);w=wave.open(name+'.wav','w');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((y*32767).astype(np.int16).tobytes());w.close()
print('ok',DER,PEND)
