import numpy as np, wave, json, subprocess, sys, os
SR=44100; D=22.0; n=int(SR*D)
EL=sys.argv[1]; EV=json.load(open(sys.argv[2])); OUT=sys.argv[3]
def f(m): return 440*2**((m-69)/12)
def sq(fr,d,duty=0.25,v=0.2,dec=6,sl=0.0):
    t=np.arange(int(d*SR))/SR; fr_t=fr*(1+sl*t/d); ph=np.cumsum(fr_t)/SR
    return np.where(ph%1<duty,1,-1)*v*np.exp(-t*dec)
def tri(fr,d,v=0.3):
    t=np.arange(int(d*SR))/SR; p=(t*fr)%1; e=np.minimum(1,(d-t)*30); return (4*np.abs(p-0.5)-1)*v*e
def kick(v=0.6):
    t=np.arange(int(0.18*SR))/SR; fr=50+120*np.exp(-t*35); return np.sin(2*np.pi*np.cumsum(fr)/SR)*v*np.exp(-t*14)
def noise(d,v=0.05,dec=60,seed=1):
    k=int(d*SR); return np.random.default_rng(seed).uniform(-1,1,k)*v*np.exp(-np.arange(k)/SR*dec)
mus=np.zeros(n); sfx=np.zeros(n)
def put(buf,sig,t0):
    i=int(t0*SR); 
    if i>=n: return
    j=min(n,i+len(sig)); buf[i:j]+=sig[:j-i]
st=60/150/4
bass=[33,33,36,31]          # A1 A1 C2 G1 roots
arp=[[69,72,76,79],[69,72,76,81],[72,76,79,84],[67,71,74,79]]
step=0;t=0.0
while t<D:
    bar=(step//16)%4
    if step%4==0: put(mus,kick(),t)
    if step%2==0: put(mus,tri(f(bass[bar]),st*1.8,0.32),t)
    if step%2==1: put(mus,noise(0.04,0.04),t)
    if step%8==4: put(mus,noise(0.10,0.10,25,2),t)
    put(mus,sq(f(arp[bar][step%4]),st*0.9,0.125,0.06,10),t)
    step+=1;t+=st
# code-made pixel blips (8-bit)
def blip(kind):
    if kind=='blip_hi': return np.concatenate([sq(1320,0.05,0.5,0.22,20),sq(1760,0.07,0.5,0.22,20)])
    if kind=='blip_lo': return sq(660,0.06,0.5,0.14,30)
    if kind=='blip_cap': return np.concatenate([sq(988,0.04,0.5,0.2,20),sq(1480,0.08,0.5,0.2,15)])
    if kind=='reticle': return np.concatenate([sq(1200,0.035,0.5,0.18,10),np.zeros(int(0.03*SR)),sq(1200,0.035,0.5,0.18,10)])
    if kind=='pulse': return np.concatenate([sq(880*(1+k*0.12),0.035,0.5,0.15,15) for k in range(6)])
    if kind=='glitch': return noise(0.14,0.25,18,5)*np.sign(np.sin(np.arange(int(0.14*SR))*0.3))
    return None
for (t0,k) in EV:
    b=blip(k)
    if b is not None: put(sfx,b,t0)
# ElevenLabs files, 8-bit filtered
def el(name,ss,d,gain,rate=1.0):
    af=f'aformat=channel_layouts=mono,asetrate={int(44100*rate)},aresample=11025,acrusher=bits=8:mix=0.6:samples=2,aresample={SR},volume={gain}dB,afade=t=out:st={max(0,d-0.08)}:d=0.08'
    raw=subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-t',str(d),'-i',f'{EL}/{name}.mp3','-af',af,'-ac','1','-ar',str(SR),'-f','s16le','-'],capture_output=True).stdout
    return np.frombuffer(raw,np.int16)/32768
for (t0,k) in EV:
    if k=='bite': put(sfx,el('crack',1.5,0.6,4),t0); [put(sfx,el('clack',0,0.5,10),t0+d) for d in (0.15,0.3,0.45)]
    if k=='zoom': put(sfx,el('whoosh',0.1,0.5,0),t0)
    if k=='zap': put(sfx,el('hit',0,1.0,-2),t0)
    if k=='gulp': put(sfx,el('clack',0,0.4,12,0.6),t0)
out=mus*0.5+sfx
out/=max(1e-6,np.abs(out).max())/0.9
w=wave.open(OUT,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((out*32767).astype(np.int16).tobytes()); w.close()
