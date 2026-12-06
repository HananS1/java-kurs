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
# ---- SFX: soft, satisfying ----
sfx=np.zeros(n)
penta=[72,74,76,79,81,84,86,88,91,93,96]
cap_i=0; lo_i=0
for (t0,kind) in sorted(EV):
    if kind=='blip_lo':      # capsaicin lands: soft water drop "plip"
        put(sfx,echo(tone(1400-lo_i*40,0.09,0.12,'sine',35,glide=-0.55),0.09,0.3,2),t0); lo_i+=1
    elif kind=='blip_hi':    # docks / appears: round "bloop" up
        put(sfx,echo(tone(520,0.14,0.18,'sine',18,glide=0.8),0.12,0.3,3),t0)
    elif kind=='blip_cap':   # casein catches: rising pentatonic "pling" (satisfying)
        m=penta[min(cap_i,len(penta)-1)]; cap_i+=1
        put(sfx,echo(tone(f(m),0.22,0.16,'tri',10)+tone(f(m+12),0.22,0.05,'sine',14),0.13,0.35,3),t0)
    elif kind=='reticle':
        for j in range(2): put(sfx,tone(1046,0.05,0.12,'sine',40),t0+j*0.07)
    elif kind=='pulse':
        for j in range(5): put(sfx,tone(330*(1+j*0.15),0.07,0.12,'tri',25),t0+j*0.06)
    elif kind=='glitch':     # soft tape whoosh instead of harsh noise
        w=lp(noise(0.3,9),1200)*np.sin(np.linspace(0,np.pi,int(0.3*SR)))*0.5
        put(sfx,w,t0-0.15)
    elif kind=='zap':        # nerve fires: warm rising swell
        put(sfx,echo(tone(180,0.5,0.3,'tri',4,glide=1.5,att=0.05),0.15,0.3,3),t0)
# nerve pulses while burning: soft ticks
for tb in np.arange(6.7,10.3,0.28): put(sfx,tone(660,0.04,0.06,'sine',50),tb)
def el(name,ss,d,gain,rate=1.0,fc=None):
    af=f'aformat=channel_layouts=mono,asetrate={int(44100*rate)},aresample={SR},volume={gain}dB,afade=t=out:st={max(0,d-0.08)}:d=0.08'
    if fc: af+=f',lowpass=f={fc}'
    raw=subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-t',str(d),'-i',f'{EL}/{name}.mp3','-af',af,'-ac','1','-ar',str(SR),'-f','s16le','-'],capture_output=True).stdout
    return np.frombuffer(raw,np.int16)/32768
for (t0,kind) in EV:
    if kind=='bite': put(sfx,el('crack',1.5,0.6,2,fc=6000),t0); [put(sfx,el('clack',0,0.5,6,fc=3000),t0+d) for d in (0.15,0.3,0.45)]
    if kind=='zoom': put(sfx,el('whoosh',0.1,0.5,-3,fc=5000),t0)
    if kind=='gulp': put(sfx,el('clack',0,0.4,8,0.55,fc=1500),t0)
mix=out*OUTSIDE*0.55+surf*SURF*0.5+ins*INSIDE*(1-0.4*calm)*0.9+sfx
mix/=max(1e-6,np.abs(mix).max())/0.9
w=wave.open(OUT,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((mix*32767).astype(np.int16).tobytes()); w.close()
