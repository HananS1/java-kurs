import numpy as np, wave, json, subprocess, sys
from itertools import accumulate
SR=44100
EL=sys.argv[1]; J=json.load(open(sys.argv[2])); OUT=sys.argv[3]
D=J['dur']; n=int(SR*D); T=np.arange(n)/SR; EV=J['events']; AREAS=J['areas']
def f(m): return 440*2**((m-69)/12)
def lp(x,fc):
    a=np.exp(-2*np.pi*fc/SR)
    for _ in range(2): x=np.fromiter(accumulate(x*(1-a),lambda p,v:p*a+v),float,len(x))
    return x
def put(buf,sig,t0):
    i=int(t0*SR)
    if i>=n or i+len(sig)<=0: return
    s0=max(0,-i); i=max(i,0); j=min(n,i+len(sig)-s0); buf[i:j]+=sig[s0:s0+j-i]
def noise(d,seed=0): return np.random.default_rng(seed).uniform(-1,1,int(d*SR))
def tone(fr,d,v=0.2,w='sine',dec=8,glide=0.0,att=0.005):
    t=np.arange(int(d*SR))/SR; ph=np.cumsum(fr*(1+glide*t/d))/SR
    x=np.sin(2*np.pi*ph) if w=='sine' else (4*np.abs(ph%1-0.5)-1)
    return x*v*np.minimum(1,t/att)*np.exp(-t*dec)
def sq(fr,d,duty=0.5,v=0.2,dec=12,sl=0.0):
    t=np.arange(int(d*SR))/SR; ph=np.cumsum(fr*(1+sl*t/d))/SR
    return np.where(ph%1<duty,1,-1)*v*np.minimum(1,t/0.002)*np.exp(-t*dec)
def amask(kinds,fade=0.15):
    m=np.zeros(n)
    for k,a,b in AREAS:
        if k in kinds: m=np.maximum(m,np.clip(np.minimum((T-a)/fade+1,(b-T)/fade+1),0,1))
    return m
OUTM=amask(['out']); MOUTH=amask(['mouth','surf']); MEM=amask(['mem']); BRAIN=amask(['brain']); GUT=amask(['gut'])
INS=np.clip(MOUTH+MEM+BRAIN+GUT,0,1)
# ---- base music: Chili-8bit-Clean track ----
def _sq(fr,d,duty=0.25,v=0.2,dec=6):
    t=np.arange(int(d*SR))/SR; return np.where((t*fr)%1<duty,1,-1)*v*np.exp(-t*dec)
def _tri(fr,d,v=0.3):
    t=np.arange(int(d*SR))/SR; p=(t*fr)%1; e=np.minimum(1,(d-t)*30); return (4*np.abs(p-0.5)-1)*v*e
def _kick(v=0.6):
    t=np.arange(int(0.18*SR))/SR; fr=50+120*np.exp(-t*35); return np.sin(2*np.pi*np.cumsum(fr)/SR)*v*np.exp(-t*14)
def _nz(d,v=0.05,dec=60,seed=1):
    k=int(d*SR); return np.random.default_rng(seed).uniform(-1,1,k)*v*np.exp(-np.arange(k)/SR*dec)
mus=np.zeros(n); bass=[33,33,36,31]; arp=[[69,72,76,79],[69,72,76,81],[72,76,79,84],[67,71,74,79]]
st=60/150/4; k=0; t=0.0
while t<D:
    bar=(k//16)%4
    if k%4==0: put(mus,_kick(),t)
    if k%2==0: put(mus,_tri(f(bass[bar]),st*1.8,0.32),t)
    if k%2==1: put(mus,_nz(0.04,0.04),t)
    if k%8==4: put(mus,_nz(0.10,0.10,25,2),t)
    put(mus,_sq(f(arp[bar][k%4]),st*0.9,0.125,0.06,10),t)
    k+=1; t+=st
# ---- area layers ----
heart=np.zeros(n)
for tb in np.arange(0,D,0.8): put(heart,tone(52,0.16,0.55,'sine',18,-0.3),tb); put(heart,tone(48,0.18,0.42,'sine',16,-0.3),tb+0.22)
ph=np.cumsum(np.full(n,110.0))/SR
drone=(np.sin(2*np.pi*ph)+0.5*np.sin(2*np.pi*ph*1.5))*0.08
mouth_l=heart+drone+lp(noise(D,6),180)*0.25
shim=(np.sin(2*np.pi*660*T)+0.6*np.sin(2*np.pi*990*T))*0.035*(0.6+0.4*np.sin(T*6))
mem_l=lp(shim,1800)+drone*0.6+heart*0.4
hum=lp(np.sign(np.sin(2*np.pi*55*T))*0.08,400)
crk=np.zeros(n)
rr=np.random.default_rng(3)
for tb in rr.uniform(0,D,int(D*6)): put(crk,noise(0.01,int(tb*100))*0.1,tb)
brain_l=hum+lp(crk,3000)+heart*0.5
gurg=np.zeros(n)
for tb in rr.uniform(0,D,int(D*5)): put(gurg,tone(rr.uniform(90,220),rr.uniform(0.1,0.25),0.22,'sine',10,rr.uniform(-0.5,0.6)),tb)
gut_l=lp(gurg,900)+heart*0.6+lp(noise(D,8),150)*0.3
# ---- SFX (8-bit, tuned A-minor pentatonic) ----
SC=[57,60,62,64,67,69,72,74,76,79,81,84,86,88,91,93]
def nt(i): return f(SC[max(0,min(len(SC)-1,i))])
sfx_o=np.zeros(n); sfx_i=np.zeros(n)
def inside(t0): return any(k!='out' and a<=t0<b for k,a,b in AREAS)
def P(sig,t0): put(sfx_i if inside(t0) else sfx_o,sig,t0)
c={'fall':0,'land':0,'dock':0,'fly':0,'catch':0,'ion':0,'bubble':0,'crumb':0}
def el(name,ss,d,gain,rate=1.0,fc=None):
    af=f'aformat=channel_layouts=mono,asetrate={int(44100*rate)},aresample={SR},volume={gain}dB,afade=t=out:st={max(0,d-0.08)}:d=0.08'
    if fc: af+=f',lowpass=f={fc}'
    raw=subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-t',str(d),'-i',f'{EL}/{name}.mp3','-af',af,'-ac','1','-ar',str(SR),'-f','s16le','-'],capture_output=True).stdout
    return np.frombuffer(raw,np.int16)/32768
for t0,kd in EV:
    i=c.get(kd,0); c[kd]=i+1
    if kd=='fall':   P(sq(nt(13-i%4),0.16,0.25,0.07,8,-0.45),t0)
    elif kd=='land': P(sq(nt(6+i%3),0.06,0.5,0.14,30),t0)
    elif kd=='dock': P(np.concatenate([sq(nt(10),0.05,0.5,0.2,20),sq(nt(12),0.07,0.5,0.2,20)]),t0)
    elif kd=='fly':  P(sq(nt(5+i%3),0.3,0.25,0.06,5,0.9),t0)
    elif kd=='catch':P(np.concatenate([sq(nt(6+i//2),0.04,0.5,0.18,20),sq(nt(8+i//2),0.08,0.5,0.18,15)]),t0)
    elif kd=='crumb':P(sq(nt(12-i),0.05,0.5,0.08,25),t0)
    elif kd=='tick': P(sq(nt(9+i%3),0.035,0.5,0.08,40),t0)
    elif kd=='ion':  P(sq(nt(10+(i*3)%5),0.03,0.5,0.07,45),t0)
    elif kd=='bubble':P(sq(nt(3+i%4),0.07,0.5,0.08,20,0.6),t0)
    elif kd=='vessel':P(sq(nt(2),0.6,0.5,0.06,3,0.5),t0)
    elif kd=='gate': P(sq(nt(3),0.35,0.25,0.14,5,1.0),t0)
    elif kd=='fire': P(np.concatenate([sq(nt(7+j),0.035,0.5,0.15,15) for j in range(6)]),t0)
    elif kd=='alarm':P(np.concatenate([sq(nt(11 if j%2 else 9),0.08,0.5,0.13,6) for j in range(6)]),t0)
    elif kd=='therm':P(sq(nt(4),0.6,0.5,0.07,2,1.2),t0)
    elif kd=='appear':P(np.concatenate([sq(nt(10),0.05,0.5,0.2,20),sq(nt(12),0.07,0.5,0.2,20)]),t0)
    elif kd=='reticle':P(np.concatenate([sq(1200,0.035,0.5,0.18,10),np.zeros(int(0.03*SR)),sq(1200,0.035,0.5,0.18,10)]),t0)
    elif kd=='glitch':
        w=lp(noise(0.3,9),1200)*np.sin(np.linspace(0,np.pi,int(0.3*SR)))*0.5; put(sfx_o,w,t0-0.15)
    elif kd=='bite': put(sfx_o,el('crack',1.5,0.6,2,fc=6000),t0); [put(sfx_o,el('clack',0,0.5,6,fc=3000),t0+d) for d in (0.15,0.3,0.45)]
    elif kd=='zoom': put(sfx_o,el('whoosh',0.1,0.5,-3,fc=5000),t0)
    elif kd=='gulp': put(sfx_o,el('clack',0,0.4,8,0.55,fc=1500),t0)
    elif kd=='impact': put(sfx_o,el('boom',1.3,1.2,0,fc=900),t0); put(sfx_o,tone(70,0.5,0.5,'sine',6,-0.6),t0)
sfx=sfx_o+lp(sfx_i,2600)*1.5
duck=OUTM*1.0+INS*0.32
mix=mus*duck*0.5+mouth_l*MOUTH*0.7+mem_l*MEM*0.8+brain_l*BRAIN*0.8+gut_l*GUT*0.8+sfx
mix/=max(1e-6,np.abs(mix).max())/0.9
w=wave.open(OUT,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((mix*32767).astype(np.int16).tobytes()); w.close()
