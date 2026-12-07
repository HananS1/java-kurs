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
ACT=np.zeros(n)  # wird nach dem Event-Laden gefüllt (Action-Kurve)
# Jede Abteilung = andere Spielmusik-Kategorie, gleiche Instrumente/Tempo/Klang
STY={
 # Wiese = Oberwelt: hüpfender Bass, Melodie in Achteln, Arpeggio aufwärts
 'out1': dict(cat='Oberwelt', mel=[3,None,2,None,1,None,2,None,0,None,None,None,1,None,2,None], duty=0.25, arp='up',   bass='bounce', drum='x.o.x.o.', mo=12, ml=1.6),
 'out3': dict(cat='Oberwelt', mel=[3,None,2,None,1,None,2,None,0,None,None,None,1,None,2,None], duty=0.25, arp='up',   bass='bounce', drum='x.o.x.o.', mo=12, ml=1.6),
 # Zunge = Höhle: langsam, lange Töne, Arpeggio auf-ab, kaum Drums
 'mouth':dict(cat='Hoehle',   mel=[2,None,None,None,None,None,1,None,0,None,None,None,None,None,None,None], duty=0.5, arp='updown', bass='pedal', drum='x.......', mo=0, ml=5.0),
 # Membran = Unterwasser-Level: wiegend (Dreier-Gefühl), weiche Pulse
 'mem':  dict(cat='Unterwasser',mel=[0,None,None,2,None,None,1,None,None,3,None,None,2,None,None,None], duty=0.5, arp='wave',  bass='sway',  drum='x..x..x.', mo=12, ml=3.0),
 # Gehirn = Rätsel/Boss leise: wiederholtes Muster, angespannt
 'brain':dict(cat='Raetsel',  mel=[0,None,0,None,1,None,0,None,0,None,0,None,2,None,1,None], duty=0.125, arp='pulse', bass='eighth', drum='x.x.x.x.', mo=0, ml=1.2),
 # Wiese 2 = Dorf: gemütlich, Melodie mit Pausen, Arpeggio gebrochen
 'out2': dict(cat='Dorf',     mel=[0,None,1,None,2,None,None,None,1,None,0,None,None,None,None,None], duty=0.25, arp='broken', bass='walk',  drum='x...o...', mo=12, ml=2.0),
 # Darm = Reise/Abenteuer: gleichmäßiger Marsch
 'gut':  dict(cat='Reise',    mel=[0,None,None,None,1,None,None,None,2,None,None,None,1,None,None,None], duty=0.25, arp='up',    bass='march', drum='x.o.x.o.', mo=0, ml=3.0),
}
def render_style(style):
    c=STY[style]; y=np.zeros(n); arp=np.zeros(n); dr=np.zeros(n); bar=GRID*16; t=0.0
    while t<D:
        ch=PROG[style][int(t/bar)%4]; r0=ch[0]-12
        bp={'bounce':[(k*2,r0+(12 if k%2 else 0)) for k in range(8)],
            'pedal':[(0,r0),(8,r0)],
            'sway':[(0,r0),(6,r0+7),(12,r0+12)],
            'eighth':[(k*2,r0) for k in range(8)],
            'walk':[(0,r0),(4,r0+4),(8,r0+7),(12,r0+9)],
            'march':[(0,r0),(4,r0+7),(8,r0),(12,r0+7)]}[c['bass']]
        for st,m in bp: put(y,pl(f(m),GRID*(3.6 if c['bass'] in('pedal','sway') else 1.8),0.06,'tri',2.0,0.006),t+st*GRID)
        for k,ix in enumerate(c['mel']):
            if ix is None: continue
            m=ch[ix%3]+12*(ix//3)+c['mo']; ln=GRID*2*c['ml']*0.5
            put(y,pulse(f(m),ln,0.040,c['duty'],2.5 if ln<0.4 else 1.2),t+k*GRID)
            put(y,pulse(f(m),ln,0.013,c['duty'],2.5),t+k*GRID+GRID*3)
        seq={'up':[0,1,2]*6,'updown':[0,1,2,1]*4,'wave':[0,2,1]*6,'pulse':[0,0,2,0]*4,'broken':[0,2,1,2]*4}[c['arp']]
        for k in range(16):
            if c['arp']=='wave' and k%3==2: continue
            put(arp,pulse(f(ch[seq[k]]),GRID*0.9,0.028,0.125,6),t+k*GRID)
        for k,ch_ in enumerate(c['drum']):
            if ch_=='x': put(dr,tone(220,0.09,0.07,'tri',35,-0.5),t+k*GRID*2)
            elif ch_=='o': put(dr,pulse(f(ch[0]+12),0.05,0.022,0.5,40),t+k*GRID*2)
        t+=bar
    return lp(y,3400),lp(arp,3000),lp(dr,2500)
MUSL={}
mus=np.zeros(n); ARP=np.zeros(n); DRM=np.zeros(n)
for name in PROG:
    if any(k==name for k,_,_ in SEC):
        _m,_a,_d=render_style(name); _s=smask(name); mus+=_m*_s; ARP+=_a*_s; DRM+=_d*_s
for i_,m in enumerate([69,72,76,81]): put(mus,lp(pulse(f(m),0.22,0.05,0.25,6),3400),0.02+i_*0.09)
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
def px(fr,d,v=0.06,dec=10,sl=0.0,duty=0.25):
    t=np.arange(int(d*SR))/SR; fr=min(fr,900); ph=np.cumsum(fr*(1+sl*t/d))/SR
    x=np.where(ph%1<duty,1.0,-1.0)*0.7
    return lp(x*v*np.minimum(1,t/0.004)*np.exp(-t*dec)*np.clip((d-t)/0.02,0,1),3800)
def run(notes,st,v,dec=12,duty=0.25):
    return np.concatenate([px(fr,st,v,dec,0,duty) for fr in notes])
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
        if i%2==0: P(px(cn(8-i%3),0.18,0.025,8,-0.35),t0,p)
    elif kd=='land': P(echo(px(cn(4+i%3),0.06,0.045,30)),t0,p)
    elif kd=='dock': P(echo(run([cn(4+i%3),cn(7+i%3)],GRID*0.9,0.045,14),0.1,0.25,2),t0,p)   # Münz-Ton       # soft "plop"
    elif kd=='fly':  P(px(cn(3+i%3),0.25,0.035,6,0.7),t0,p)   # Sprung-Ton
    elif kd=='catch':P(echo(run([cn(3),cn(4),cn(5),cn(6)],GRID*0.8,0.045,12)),t0,p)   # Power-up
    elif kd=='crumb':
        if i%2==0: P(px(cn(6-i%3),0.05,0.03,30),t0,0.3+0.1*i)
    elif kd=='tick' and False: P(tri8(cn(9+i%3),0.04,0.025,45),t0,p*0.5)
    elif kd=='ion':
        if i%3==0: P(tri8(cn(7+(i*3)%5),0.05,0.015,30),t0,p)
    elif kd=='bubble':P(tone(chord_note(i,t0)/2,0.09,0.06,'sine',22,0.9),t0,p)
    elif kd=='vessel':P(tri8(cn(2),0.6,0.05,3,0.4),t0)
    elif kd=='gate': P(tri8(cn(3),0.4,0.07,5,0.8),t0)
    elif kd=='fire':
        for j in range(4): P(tri8(chord_note(j,t0+j*0.4),0.3,0.02,6),q(t0+j*0.4),(-0.3 if j%2 else 0.3))
    elif kd=='alarm':P(run([cn(6),cn(4),cn(6),cn(4)],GRID*1.5,0.045,5,0.5),t0)
    elif kd=='therm':P(tri8(cn(4),0.6,0.04,2,1.0),t0)
    elif kd=='appear':P(echo(run([cn(3),cn(5),cn(7)],GRID*0.7,0.04,14)),t0,0.4)
    elif kd=='reticle':P(tri8(cn(9),0.08,0.03,20),t0)
    elif kd=='glitch': P(tri8(chord_note(2,t0)/2,0.25,0.05,6,1.0),t0-0.1,0,False)
    elif kd=='bite':
        P(el('crack',1.5,0.6,3,fc=9000),t0,0,False)
        for j,d in enumerate((0.15,0.32,0.5,0.7,0.9,1.1)): P(el('clack',0,0.5,5-j,fc=6000),t0+d,(-0.3 if j%2 else 0.3),False)
    elif kd=='zoom': P(el('whoosh',0.1,0.5,-8,fc=3500),t0,0,False)
    elif kd=='gulp': P(el('clack',0,0.4,4,0.5,fc=1200),t0,0,False)
    elif kd=='impact': P(tone(110,0.5,0.12,'sine',6,-0.3,0.02),t0,0,False)
ACT=np.zeros(n)
for t0,kd in EV:
    i0=int(t0*SR); put(ACT,np.ones(int(0.6*SR)),max(0,t0-0.1))
ACT=np.clip(lp(np.clip(ACT,0,1),3),0,1)
FILL=np.zeros(n)
for k,a0,b0 in SEC[1:]:
    ch=PROG[k][0]
    for j,m in enumerate([ch[2]+12,ch[1]+12,ch[0]+12,ch[2]]):
        put(FILL,lp(pulse(f(m),GRID*0.9,0.035,0.25,8),3400),max(0,a0-GRID*4)+j*GRID)
mus=mus+ARP*(0.35+0.65*ACT)+DRM*(0.3+0.7*ACT)+FILL
# continuous ASMR textures
wet=lp(noise(D,21),700)*(0.5+0.5*np.abs(np.sin(T*3.1)))*0.25
wet2=lp(noise(D,22),700)*(0.5+0.5*np.abs(np.sin(T*2.7+1)))*0.25
duck=OUTM*0.85+INS*0.3
_X=np.fft.rfft(mus); _fq=np.fft.rfftfreq(len(mus),1/SR)
_X*=np.clip((_fq-70)/80,0,1)
musf=np.fft.irfft(_X,len(mus))*(OUTM*1.0+INS*0.75)*0.7   # Musik leiser als Effekte
bed=(mouth_l*MOUTH*0.45+mem_l*MEM*0.5+brain_l*BRAIN*0.35+gut_l*GUT*0.35)*1.3
Lm=musf+bed+L*(1+0.5*INS)
Rm=musf+bed+Rr*(1+0.5*INS)
pk=max(np.abs(Lm).max(),np.abs(Rm).max())/0.9; Lm/=pk; Rm/=pk
st=np.stack([Lm,Rm],1)
w=wave.open(OUT,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((st*32767).astype(np.int16).tobytes()); w.close()
