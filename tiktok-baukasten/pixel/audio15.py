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
# ---- MUSIK: pro Abschnitt eine eigene, ähnliche, sanfte Variante (gleiches Tempo, gleiche Tonart-Familie) ----
GRID=60/150/4
A_,C_,D_,E_,F_,G_=57,60,62,64,65,67
def tri_ch(r,minor=False): return [r, r+(3 if minor else 4), r+7]
PROG={
 'out1': [tri_ch(A_,1),tri_ch(F_),tri_ch(C_),tri_ch(G_)],     # Wiese: Am F C G
 'mouth':[tri_ch(A_,1),tri_ch(E_,1),tri_ch(F_),tri_ch(C_)],   # Zunge: Am Em F C
 'mem':  [tri_ch(F_),tri_ch(C_),tri_ch(G_),tri_ch(A_,1)],     # Membran: F C G Am
 'brain':[tri_ch(D_,1),tri_ch(A_,1),tri_ch(F_),tri_ch(G_)],   # Gehirn: Dm Am F G
 'out2': [tri_ch(C_),tri_ch(G_),tri_ch(A_,1),tri_ch(F_)],     # Wiese 2: C G Am F
 'gut':  [tri_ch(A_,1),tri_ch(G_),tri_ch(F_),tri_ch(G_)],     # Darm: Am G F G
 'out3': [tri_ch(A_,1),tri_ch(F_),tri_ch(C_),tri_ch(G_)],     # Ende = wie Anfang (Loop)
}
SEC=[]; oc=0
for k,a0,b0 in AREAS:
    if k=='out': oc+=1; SEC.append(('out%d'%oc,a0,b0))
    elif k=='surf': SEC.append(('mouth',a0,b0))
    else: SEC.append((k,a0,b0))
def sec_at(t):
    for k,a0,b0 in SEC:
        if a0<=t<b0: return k
    return SEC[-1][0]
def chord_at(t): return PROG[sec_at(t)][int(t/(GRID*16))%4]
def smask(name,fade=0.4):
    m=np.zeros(n)
    for k,a0,b0 in SEC:
        if k==name: m=np.maximum(m,np.clip(np.minimum((T-a0)/fade+0.5,(b0-T)/fade+0.5),0,1))
    return m
def pl(fr,d,v,w='tri',dec=6,att=0.01):
    t=np.arange(int(d*SR))/SR; ph=t*fr
    x=(4*np.abs(ph%1-0.5)-1) if w=='tri' else (np.sin(2*np.pi*ph) if w=='sine' else np.where(ph%1<0.25,1,-1)*0.5)
    return x*v*np.minimum(1,t/att)*np.exp(-t*dec)
def pulse(fr,d,v,duty=0.5,dec=3.0,att=0.004,rel=0.04):
    t=np.arange(int(d*SR))/SR; ph=(t*fr)%1
    x=np.where(ph<duty,1.0,-1.0); x=np.round(x*4)/4
    env=np.minimum(1,t/att)*np.exp(-t*dec)*np.clip((d-t)/rel,0,1)
    return x*v*env
PAT={ # Spiel-Melodie: Akkord-Index (0..2, +3 = Oktave), None = Pause; 8 Achtel pro Takt
 'out1':[3,2,1,2, 0,None,1,None],
 'out2':[0,1,2,3, 2,None,1,None],
 'out3':[3,2,1,2, 0,None,1,None],
 'mouth':[2,None,1,None, 0,None,None,None],
 'mem':  [0,None,2,None, 1,None,None,None],
 'brain':[1,None,None,None, 0,None,None,None],
 'gut':  [0,None,1,None, 2,None,1,None],
}
def render_style(style):
    # Spiel-Pixelmusik (NES-Stil), weich: Pulse-Melodie + Dreieck-Bass mit Oktav-Sprung + leiser Akkordteppich
    y=np.zeros(n); bar=GRID*16; e8=GRID*2; t=0.0
    inside=style in('mouth','mem','brain','gut')
    while t<D:
        ch=PROG[style][int(t/bar)%4]
        for nn in ch: put(y,pl(f(nn),bar*1.05,0.018,'tri',0.9,0.3),t)
        # NES-Dreieck-Bass: Grundton / Oktave hüpft (typischer Spiel-Sound)
        for k in range(8 if not inside else 4):
            st=e8 if not inside else e8*2
            r=ch[0]-12+(12 if k%2 else 0)
            put(y,pl(f(r),st*0.9,0.11,'tri',2.5,0.006),t+k*st)
        # Pulse-Melodie
        for k,ix in enumerate(PAT[style]):
            if ix is None: continue
            m=ch[ix%3]+12*(ix//3)+(12 if not inside else 0)
            ln=e8*(1.8 if not inside else 3.5)
            put(y,pulse(f(m),ln,0.045,0.5,2.5 if not inside else 1.4),t+k*e8)
            put(y,pulse(f(m),ln,0.015,0.5,2.5),t+k*e8+e8*1.5)  # leises Echo
        t+=bar
    return lp(lp(y,1900),1900)
mus=np.zeros(n)
for name in PROG:
    if any(k==name for k,_,_ in SEC): mus+=render_style(name)*smask(name)
for i_,m in enumerate([69,72,76,81]): put(mus,lp(pulse(f(m),0.22,0.05,0.5,6),1900),0.02+i_*0.09)
# ---- area layers ----
heart=np.zeros(n)
for tb in np.arange(0,D,0.8): put(heart,tone(75,0.14,0.10,'sine',20,-0.2),tb); put(heart,tone(70,0.15,0.07,'sine',18,-0.2),tb+0.22)
ph=np.cumsum(np.full(n,110.0))/SR
drone=(np.sin(2*np.pi*ph*2)*0.6+0.5*np.sin(2*np.pi*ph*1.5))*0.04
mouth_l=heart+drone
shim=(np.sin(2*np.pi*660*T)+0.6*np.sin(2*np.pi*880*T))*0.035*(0.6+0.4*np.sin(T*6))
mem_l=lp(shim,1800)+drone*0.6+heart*0.4
hum=lp(np.sign(np.sin(2*np.pi*220*T))*0.025,900)
crk=np.zeros(n)
rr=np.random.default_rng(3)
for tb in rr.uniform(0,D,int(D*6)): put(crk,noise(0.01,int(tb*100))*0.1,tb)
brain_l=hum+heart*0.5
gurg=np.zeros(n)
for tb in rr.uniform(0,D,int(D*5)): put(gurg,tone(rr.uniform(90,220),rr.uniform(0.1,0.25),0.22,'sine',10,rr.uniform(-0.5,0.6)),tb)
gut_l=lp(gurg,900)+heart*0.4
# ---- ASMR SFX: soft 8-bit (triangle), panned, quiet ----
SC=[57,60,62,64,67,69,72,74,76,79,81,84,86,88,91,93]
def nt(i): return f(SC[max(0,min(len(SC)-1,i))])
GRID=60/150/4
CH=[[69,72,76],[69,72,76],[72,76,79],[67,71,74]]   # Am Am C G (wie die Musik)
CUR=[0.0]
def chord_note(i,t0):
    ch=[x+12 for x in chord_at(t0)]; o=(i//3)%3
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
    if kd=='fall':
        if i%2==0: P(tri8(cn(9-i%3),0.18,0.02,9,-0.3),t0,p)
    elif kd=='land': P(echo(tri8(cn(7+i%3),0.05,0.05,40)),t0,p)
    elif kd=='dock': P(echo(tri8(cn(5+i%3),0.09,0.06,22,0.15),0.1,0.25,2),t0,p)       # soft "plop"
    elif kd=='fly':  P(tri8(cn(5+i%3),0.3,0.03,6,0.6),t0,p)
    elif kd=='catch':P(echo(tri8(cn(6+i//2),0.14,0.06,14)),t0,p)
    elif kd=='crumb':
        if i%2==0: P(tri8(cn(8-i),0.05,0.03,30),t0,0.3+0.1*i)
    elif kd=='tick' and False: P(tri8(cn(9+i%3),0.04,0.025,45),t0,p*0.5)
    elif kd=='ion':
        if i%3==0: P(tri8(cn(7+(i*3)%5),0.05,0.015,30),t0,p)
    elif kd=='bubble':P(tone(chord_note(i,t0)/2,0.09,0.06,'sine',22,0.9),t0,p)
    elif kd=='vessel':P(tri8(cn(2),0.6,0.05,3,0.4),t0)
    elif kd=='gate': P(tri8(cn(3),0.4,0.07,5,0.8),t0)
    elif kd=='fire':
        for j in range(4): P(tri8(chord_note(j,t0+j*0.4),0.3,0.02,6),q(t0+j*0.4),(-0.3 if j%2 else 0.3))
    elif kd=='alarm':P(np.concatenate([tri8(cn(8 if j%2 else 6),0.18,0.04,4) for j in range(2)]),t0)
    elif kd=='therm':P(tri8(cn(4),0.6,0.04,2,1.0),t0)
    elif kd=='appear':P(echo(tri8(cn(9),0.08,0.05,18)),t0,0.4)
    elif kd=='reticle':P(tri8(cn(9),0.08,0.03,20),t0)
    elif kd=='glitch': P(tri8(chord_note(2,t0)/2,0.25,0.05,6,1.0),t0-0.1,0,False)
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
_X*=np.clip((_fq-70)/80,0,1)
musf=np.fft.irfft(_X,len(mus))*(OUTM*1.0+INS*0.75)*1.1
bed=(mouth_l*MOUTH*0.45+mem_l*MEM*0.5+brain_l*BRAIN*0.35+gut_l*GUT*0.35)*1.3
Lm=musf+bed+L*(1+0.5*INS)
Rm=musf+bed+Rr*(1+0.5*INS)
pk=max(np.abs(Lm).max(),np.abs(Rm).max())/0.9; Lm/=pk; Rm/=pk
st=np.stack([Lm,Rm],1)
w=wave.open(OUT,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((st*32767).astype(np.int16).tobytes()); w.close()
