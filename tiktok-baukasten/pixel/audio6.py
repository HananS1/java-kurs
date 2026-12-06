import numpy as np, wave, json, subprocess, sys
SR=44100; D=22.0; n=int(SR*D); T=np.arange(n)/SR
EL=sys.argv[1]; EV=json.load(open(sys.argv[2])); OUT=sys.argv[3]
def f(m): return 440*2**((m-69)/12)
def lp(x,fc):           # one-pole lowpass, applied 2x
    a=np.exp(-2*np.pi*fc/SR)
    for _ in range(2):
        y=np.empty_like(x); s=0.0
        # vectorised via lfilter-like cumulative approach
        from itertools import accumulate
        y=np.fromiter(accumulate(x*(1-a),lambda p,v:p*a+v),float,len(x)); x=y
    return x
def env_ad(d,att=0.005,dec=8):
    t=np.arange(int(d*SR))/SR; return np.minimum(1,t/att)*np.exp(-t*dec)
def tone(fr,d,v=0.2,wave_='sine',dec=8,glide=0.0,att=0.005):
    t=np.arange(int(d*SR))/SR; fr_t=fr*(1+glide*t/d); ph=np.cumsum(fr_t)/SR
    if wave_=='sine': w=np.sin(2*np.pi*ph)
    elif wave_=='tri': p=ph%1; w=4*np.abs(p-0.5)-1
    else: w=np.where(ph%1<0.5,1,-1)*0.6
    return w*v*env_ad(d,att,dec)
def echo(x,delay=0.11,fb=0.35,taps=4):
    y=x.copy(); k=int(delay*SR)
    for i in range(1,taps+1):
        if k*i<len(x): y[k*i:]+=x[:-k*i]*fb**i
    return y
def noise(d,seed=0): return np.random.default_rng(seed).uniform(-1,1,int(d*SR))
def put(buf,sig,t0):
    i=int(t0*SR)
    if i>=n or i+len(sig)<=0: return
    s0=max(0,-i); i=max(i,0); j=min(n,i+len(sig)-s0); buf[i:j]+=sig[s0:s0+j-i]
# ---- scene masks (crossfaded) ----
def mask(a,b,fade=0.15):
    return np.clip(np.minimum((T-a)/fade+1,(b-T)/fade+1),0,1)
OUTSIDE=np.maximum.reduce([mask(0,3.0),mask(10.4,13.0),mask(18.2,22.2)])
SURF=mask(3.0,3.9)
INSIDE=np.maximum(mask(3.9,10.4),mask(13.0,18.2))
st=60/150/4
# ---- OUTSIDE: bright soft chiptune + wind + birds ----
out=np.zeros(n)
mel=[76,79,81,79,76,74,72,74, 76,79,84,83,81,79,76,79]
chords=[45,41,43,40]
t=0.0;k=0
while t<D:
    if k%2==0: put(out,tone(f(mel[(k//2)%16]),st*1.8,0.10,'tri',5),t)
    if k%4==0: put(out,tone(f(chords[(k//16)%4]),st*3.6,0.18,'tri',2),t)
    if k%8==0: put(out,tone(55,0.2,0.35,'sine',14,glide=-0.5),t)
    k+=1;t+=st
out=lp(echo(out,0.2,0.25,3),3500)
wind=lp(noise(D,3),400)*0.6*(0.6+0.4*np.sin(T*0.7))
out+=wind*0.35
for tb in (0.6,1.9,11.0,19.0,20.4,21.3):
    for j in range(3): put(out,tone(3200+j*300,0.06,0.05,'sine',30,glide=0.3),tb+j*0.09)
# ---- BASE MUSIC: exactly the Chili-8bit-Clean (audio3) track ----
def _sq(fr,d,duty=0.25,v=0.2,dec=6):
    t=np.arange(int(d*SR))/SR; return np.where((t*fr)%1<duty,1,-1)*v*np.exp(-t*dec)
def _tri(fr,d,v=0.3):
    t=np.arange(int(d*SR))/SR; p=(t*fr)%1; e=np.minimum(1,(d-t)*30); return (4*np.abs(p-0.5)-1)*v*e
def _kick(v=0.6):
    t=np.arange(int(0.18*SR))/SR; fr=50+120*np.exp(-t*35); return np.sin(2*np.pi*np.cumsum(fr)/SR)*v*np.exp(-t*14)
def _noise(d,v=0.05,dec=60,seed=1):
    k=int(d*SR); return np.random.default_rng(seed).uniform(-1,1,k)*v*np.exp(-np.arange(k)/SR*dec)
mus3=np.zeros(n)
_bass=[33,33,36,31]; _arp=[[69,72,76,79],[69,72,76,81],[72,76,79,84],[67,71,74,79]]
_st=60/150/4; _k=0; _t=0.0
while _t<D:
    _bar=(_k//16)%4
    if _k%4==0: put(mus3,_kick(),_t)
    if _k%2==0: put(mus3,_tri(f(_bass[_bar]),_st*1.8,0.32),_t)
    if _k%2==1: put(mus3,_noise(0.04,0.04),_t)
    if _k%8==4: put(mus3,_noise(0.10,0.10,25,2),_t)
    put(mus3,_sq(f(_arp[_bar][_k%4]),_st*0.9,0.125,0.06,10),_t)
    _k+=1; _t+=_st
# ---- SURFACE: wet squishy ----
surf=lp(noise(D,4),300)*0.8
for tb in np.arange(3.0,3.9,0.13): put(surf,tone(300,0.12,0.18,'sine',25,glide=-0.6),tb)
# ---- INSIDE: muffled heartbeat + deep drone + lowpassed music ----
ins=np.zeros(n)
for tb in np.arange(0,D,0.8):
    put(ins,tone(52,0.16,0.55,'sine',18,glide=-0.3),tb); put(ins,tone(48,0.18,0.42,'sine',16,glide=-0.3),tb+0.22)
burn=np.clip((T-6.6)/0.6,0,1)*np.clip((10.4-T)/0.3,0,1)+np.clip((15.2-T)/1.5,0,1)*(T>=13.0)
drone_f=110*(1+0.12*burn)
ph=np.cumsum(drone_f)/SR
drone=(np.sin(2*np.pi*ph)+0.5*np.sin(2*np.pi*ph*1.5)+0.3*np.sin(2*np.pi*ph*2.01))*0.09*(1+0.6*burn)
ins+=drone*(0.8+0.2*np.sin(T*2.5))
im=np.zeros(n); t=0.0;k=0
while t<D:
    if k%4==0: put(im,tone(f(mel[(k//4)%16]-12),st*3.5,0.12,'tri',3),t)
    k+=1;t+=st
ins+=lp(im,700)
ins+=lp(noise(D,6),180)*0.25
calm=np.clip((T-16.2)/1.5,0,1)*(T>=13)
# ---- SFX: 8-bit pixel sounds (square), tuned to A-minor pentatonic, filtered per area ----
def sq(fr,d,duty=0.5,v=0.2,dec=12,sl=0.0):
    t=np.arange(int(d*SR))/SR; fr_t=fr*(1+sl*t/d); ph=np.cumsum(fr_t)/SR
    return np.where(ph%1<duty,1,-1)*v*np.minimum(1,t/0.002)*np.exp(-t*dec)
SC=[57,60,62,64,67,69,72,74,76,79,81,84,86,88,91,93]   # A minor pentatonic
def nt(i): return f(SC[max(0,min(len(SC)-1,i))])
sfx_out=np.zeros(n); sfx_in=np.zeros(n)
def area(t0): return sfx_in if (3.9<=t0<10.4 or 13.0<=t0<18.2) else sfx_out
def P(sig,t0): put(area(t0),sig,t0)
lo=[e[0] for e in EV if e[1]=='blip_lo']; hi=[e[0] for e in EV if e[1]=='blip_hi' and 4<e[0]<10.4]
cap=[e[0] for e in EV if e[1]=='blip_cap']
for i,t0 in enumerate(sorted(lo)):          # drop falls in: pixel "pew" down, then lands
    P(sq(nt(13-i%4),0.16,0.25,0.07,8,-0.45),t0-0.8)
    P(sq(nt(6+i%3),0.06,0.5,0.14,30),t0)
for i,t0 in enumerate(sorted(hi)):          # docks at nerve: classic 2-note blip (from v3)
    P(np.concatenate([sq(nt(10),0.05,0.5,0.2,20),sq(nt(12),0.07,0.5,0.2,20)]),t0)
for k in range(9):                          # casein falls in
    t0=13.3+k*0.06; P(sq(nt(12-k%5),0.18,0.25,0.06,7,-0.35),t0); P(sq(nt(4+k%3),0.05,0.5,0.1,30),t0+0.7)
for i,t0 in enumerate(sorted(cap)):         # capsaicin flies out (rising slide) + caught (rising scale)
    P(sq(nt(5+i%3),0.3,0.25,0.06,5,0.9),t0-0.8)
    P(np.concatenate([sq(nt(6+i//2),0.04,0.5,0.18,20),sq(nt(8+i//2),0.08,0.5,0.18,15)]),t0)
# bite crumbs fly out
for j in range(6): P(sq(nt(12-j),0.05,0.5,0.08,25),1.45+j*0.05)
# nerve pulses: pixel ticks while burning / calming
for tb in np.arange(6.7,10.3,0.28): P(sq(nt(9+int(tb*4)%3),0.035,0.5,0.08,40),tb)
for tb in np.arange(13.1,15.0,0.4): P(sq(nt(8),0.035,0.5,0.05,40),tb)
# vessel widens
P(sq(nt(2),0.6,0.5,0.06,3,0.5),8.6)
for (t0,kind) in sorted(EV):
    if kind=='reticle': P(np.concatenate([sq(1200,0.035,0.5,0.18,10),np.zeros(int(0.03*SR)),sq(1200,0.035,0.5,0.18,10)]),t0)
    elif kind=='blip_hi' and not (4<t0<10.4): P(np.concatenate([sq(nt(10),0.05,0.5,0.22,20),sq(nt(12),0.07,0.5,0.22,20)]),t0)
    elif kind=='pulse': P(np.concatenate([sq(nt(7+j),0.035,0.5,0.15,15) for j in range(6)]),t0)
    elif kind=='zap': P(sq(nt(3),0.4,0.25,0.18,4,1.2),t0)
    elif kind=='glitch':
        w=lp(noise(0.3,9),1200)*np.sin(np.linspace(0,np.pi,int(0.3*SR)))*0.5; put(sfx_out,w,t0-0.15)
sfx=sfx_out+lp(sfx_in,2600)*1.5
def el(name,ss,d,gain,rate=1.0,fc=None):
    af=f'aformat=channel_layouts=mono,asetrate={int(44100*rate)},aresample={SR},volume={gain}dB,afade=t=out:st={max(0,d-0.08)}:d=0.08'
    if fc: af+=f',lowpass=f={fc}'
    raw=subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-t',str(d),'-i',f'{EL}/{name}.mp3','-af',af,'-ac','1','-ar',str(SR),'-f','s16le','-'],capture_output=True).stdout
    return np.frombuffer(raw,np.int16)/32768
for (t0,kind) in EV:
    if kind=='bite': put(sfx,el('crack',1.5,0.6,2,fc=6000),t0); [put(sfx,el('clack',0,0.5,6,fc=3000),t0+d) for d in (0.15,0.3,0.45)]
    if kind=='zoom': put(sfx,el('whoosh',0.1,0.5,-3,fc=5000),t0)
    if kind=='gulp': put(sfx,el('clack',0,0.4,8,0.55,fc=1500),t0)
duck=OUTSIDE*1.0+SURF*0.6+INSIDE*0.32
mix=mus3*duck*0.5+surf*SURF*0.3+ins*INSIDE*(1-0.4*calm)*0.75+sfx
mix/=max(1e-6,np.abs(mix).max())/0.9
w=wave.open(OUT,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((mix*32767).astype(np.int16).tobytes()); w.close()
