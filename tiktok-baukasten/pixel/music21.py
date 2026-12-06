import numpy as np, wave
SR=44100; T=21.0; n=int(SR*T); out=np.zeros(n)
bpm=150; st=60/bpm/4
def f(m): return 440*2**((m-69)/12)
def sq(m,d,duty=0.25,v=0.18):
    t=np.arange(int(d*SR))/SR; w=np.where((t*f(m))%1<duty,1,-1)*v
    env=np.minimum(1,np.exp(-t*6)+0.35); return w*env
def tri(m,d,v=0.28):
    t=np.arange(int(d*SR))/SR; p=(t*f(m))%1; return (4*np.abs(p-0.5)-1)*v
def noise(d,v=0.06):
    k=int(d*SR); return np.random.default_rng(1).uniform(-1,1,k)*v*np.exp(-np.arange(k)/SR*60)
lead=[72,76,79,76, 74,77,81,77, 72,76,79,84, 83,79,76,74]
chords=[48,53,48,55]
def put(sig,t0):
    i=int(t0*SR); j=min(n,i+len(sig)); 
    if i<n: out[i:j]+=sig[:j-i]
step=0; t=0.0
while t<T:
    bar=(step//16)%4
    put(sq(lead[(step//2)%16]+(12 if (step//32)%2 and bar>1 else 0),st*1.9),t) if step%2==0 else None
    if step%4==0: put(tri(chords[bar]+[0,7,12,7][(step//4)%4],st*3.8),t)
    if step%2==1: put(noise(0.05),t)
    if step%8==4: put(noise(0.12,0.12),t)
    step+=1; t+=st
fade=np.minimum(1,np.minimum(np.arange(n)/(0.05*SR),(n-np.arange(n))/(0.3*SR)))
out*=fade
w=wave.open('music21.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((np.clip(out,-1,1)*32767).astype(np.int16).tobytes()); w.close()
