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
    if k%4==0: put(mus,_kick(0.18),t)
    if k%2==0: put(mus,_tri(f(bass[bar]+12),st*1.8,0.20),t)
    if k%2==1: put(mus,_nz(0.04,0.04),t)
    if k%8==4: put(mus,_nz(0.10,0.10,25,2),t)
    put(mus,_sq(f(arp[bar][k%4]),st*0.9,0.125,0.06,10),t)
    k+=1; t+=st
# ---- area layers ----
heart=np.zeros(n)
for tb in np.arange(0,D,0.8): put(heart,tone(75,0.14,0.10,'sine',20,-0.2),tb); put(heart,tone(70,0.15,0.07,'sine',18,-0.2),tb+0.22)
ph=np.cumsum(np.full(n,110.0))/SR
drone=(np.sin(2*np.pi*ph*2)*0.6+0.5*np.sin(2*np.pi*ph*1.5))*0.04
mouth_l=heart+drone+lp(noise(D,6),600)*0.06
shim=(np.sin(2*np.pi*660*T)+0.6*np.sin(2*np.pi*880*T))*0.035*(0.6+0.4*np.sin(T*6))
mem_l=lp(shim,1800)+drone*0.6+heart*0.4
hum=lp(np.sign(np.sin(2*np.pi*220*T))*0.025,900)
crk=np.zeros(n)
rr=np.random.default_rng(3)
for tb in rr.uniform(0,D,int(D*6)): put(crk,noise(0.01,int(tb*100))*0.1,tb)
brain_l=hum+lp(crk,3000)+heart*0.5
gurg=np.zeros(n)
for tb in rr.uniform(0,D,int(D*5)): put(gurg,tone(rr.uniform(90,220),rr.uniform(0.1,0.25),0.22,'sine',10,rr.uniform(-0.5,0.6)),tb)
gut_l=lp(gurg,900)+heart*0.4+lp(noise(D,8),500)*0.06
# ---- ASMR SFX: soft 8-bit (triangle), panned, quiet ----
SC=[57,60,62,64,67,69,72,74,76,79,81,84,86,88,91,93]
def nt(i): return f(SC[max(0,min(len(SC)-1,i))])
GRID=60/150/4
CH=[[69,72,76],[69,72,76],[72,76,79],[67,71,74]]   # Am Am C G (wie die Musik)
CUR=[0.0]
def chord_note(i,t0):
    bar=int(t0/(GRID*16))%4; ch=CH[bar]; o=(i//3)%3
    return f(ch[i%3]+12*(o-1))
def q(t0): return round(t0/GRID)*GRID
def tri8(fr,d,v=0.08,dec=14,sl=0.0,att=0.008):
    t=np.arange(int(d*SR))/SR; ph=np.cumsum(fr*(1+sl*t/d))/SR
    x=4*np.abs(ph%1-0.5)-1; x=np.round(x*8)/8          # 4-bit stepped triangle = soft 8-bit
    return x*v*np.minimum(1,t/att)*np.exp(-t*dec)
def echo(x,dl=0.12,fb=0.3,taps=3):
    y=np.concatenate([x,np.zeros(int(dl*SR*taps))])
    for i in range(1,taps+1): k=int(dl*SR*i); y[k:k+len(x)]+=x*fb**i
    return y
def crackle(d,v=0.12,seed=0):
    r=np.random.default_rng(seed); y=np.zeros(int(d*SR))
    for tb in r.uniform(0,d,int(d*40)):
        i=int(tb*SR); k=min(len(y)-i,int(0.004*SR)); y[i:i+k]+=r.uniform(-1,1,k)*v*r.uniform(0.3,1)
    return lp(y,3500)
L=np.zeros(n); Rr=np.zeros(n)
def P(sig,t0,pan=0.0,inside=None):
    if inside is None: inside=any(k!='out' and a<=t0<b for k,a,b in AREAS)
    if inside: sig=lp(sig,3000)
    gl=np.sqrt((1-pan)/2); gr=np.sqrt((1+pan)/2)
    put(L,sig*gl,t0); put(Rr,sig*gr,t0)
def pan_i(i): return [-0.6,0.5,-0.2,0.7,-0.5,0.2,0.6,-0.7,0.0][i%9]
c={}
def el(name,ss,d,gain,rate=1.0,fc=None):
    af=f'aformat=channel_layouts=mono,asetrate={int(44100*rate)},aresample={SR},volume={gain}dB,afade=t=out:st={max(0,d-0.08)}:d=0.08'
    if fc: af+=f',lowpass=f={fc}'
    raw=subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-t',str(d),'-i',f'{EL}/{name}.mp3','-af',af,'-ac','1','-ar',str(SR),'-f','s16le','-'],capture_output=True).stdout
    return np.frombuffer(raw,np.int16)/32768
for t0,kd in EV:
    i=c.get(kd,0); c[kd]=i+1; p=pan_i(i)
    if kd not in ('bite','zoom','gulp','glitch','impact','fire'): t0=q(t0)
    cn=lambda k,_t=t0: chord_note(int(k),_t)
    if kd=='fall':   P(tri8(cn(12-i%4),0.18,0.035,9,-0.35),t0,p)
    elif kd=='land': P(echo(tri8(cn(7+i%3),0.05,0.05,40)),t0,p)
    elif kd=='dock': P(echo(tri8(cn(5+i%3),0.09,0.06,22,0.15),0.1,0.25,2),t0,p)       # soft "plop"
    elif kd=='fly':  P(tri8(cn(5+i%3),0.3,0.03,6,0.6),t0,p)
    elif kd=='catch':P(echo(tri8(cn(6+i//2),0.14,0.06,14)),t0,p)
    elif kd=='crumb':P(tri8(cn(11-i),0.05,0.04,30),t0,0.3+0.1*i)
    elif kd=='tick': P(tri8(cn(9+i%3),0.04,0.025,45),t0,p*0.5)
    elif kd=='ion':  P(tri8(cn(10+(i*3)%5),0.03,0.025,50),t0,p)
    elif kd=='bubble':P(tone(chord_note(i,t0)/2,0.09,0.06,'sine',22,0.9),t0,p)
    elif kd=='vessel':P(tri8(cn(2),0.6,0.05,3,0.4),t0)
    elif kd=='gate': P(tri8(cn(3),0.4,0.07,5,0.8),t0)
    elif kd=='fire': P(crackle(2.0,0.10,i),t0,0.4)
    elif kd=='alarm':P(np.concatenate([tri8(cn(11 if j%2 else 9),0.09,0.06,6) for j in range(4)]),t0)
    elif kd=='therm':P(tri8(cn(4),0.6,0.04,2,1.0),t0)
    elif kd=='appear':P(echo(tri8(cn(9),0.08,0.05,18)),t0,0.4)
    elif kd=='reticle':P(tri8(cn(12),0.05,0.04,30),t0); P(tri8(cn(12),0.05,0.04,30),t0+0.07)
    elif kd=='glitch':
        w=lp(noise(0.3,9),900)*np.sin(np.linspace(0,np.pi,int(0.3*SR)))*0.25; P(w,t0-0.15,0,False)
    elif kd=='bite':
        P(el('crack',1.5,0.6,3,fc=9000),t0,0,False)
        for j,d in enumerate((0.15,0.32,0.5,0.7,0.9,1.1)): P(el('clack',0,0.5,5-j,fc=6000),t0+d,(-0.3 if j%2 else 0.3),False)
    elif kd=='zoom': P(el('whoosh',0.1,0.5,-8,fc=3500),t0,0,False)
    elif kd=='gulp': P(el('clack',0,0.4,4,0.5,fc=1200),t0,0,False)
    elif kd=='impact': P(tone(110,0.5,0.12,'sine',6,-0.3,0.02),t0,0,False)
# continuous ASMR textures
wet=lp(noise(D,21),700)*(0.5+0.5*np.abs(np.sin(T*3.1)))*0.25
wet2=lp(noise(D,22),700)*(0.5+0.5*np.abs(np.sin(T*2.7+1)))*0.25
duck=OUTM*0.85+INS*0.3
_X=np.fft.rfft(mus); _fq=np.fft.rfftfreq(len(mus),1/SR)
_X*=np.clip((_fq-90)/110,0,1)          # sanfter Hochpass: unter 90 Hz weg, bis 200 Hz eingeblendet
musf=np.fft.irfft(_X,len(mus))*duck*0.6
bed=(mouth_l*MOUTH*0.45+mem_l*MEM*0.5+brain_l*BRAIN*0.35+gut_l*GUT*0.35)*1.3
Lm=musf+bed+wet*(MOUTH+GUT)+L*(1+0.5*INS)
Rm=musf+bed+wet2*(MOUTH+GUT)+Rr*(1+0.5*INS)
pk=max(np.abs(Lm).max(),np.abs(Rm).max())/0.9; Lm/=pk; Rm/=pk
st=np.stack([Lm,Rm],1)
w=wave.open(OUT,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((st*32767).astype(np.int16).tobytes()); w.close()
