import numpy as np,sys,wave
sr=44100;dur=float(sys.argv[1]);bpm=120;beat=60/bpm;N=int(sr*dur)
t=np.arange(N)/sr;out=np.zeros(N)
def note(f):return 440*2**((f-69)/12)
def env(n,a=0.005,r=0.2):
    x=np.arange(n)/sr;e=np.minimum(1,x/a)*np.exp(-x/r);return e
def add(start,sig):
    i=int(start*sr);j=min(N,i+len(sig));
    if i<N: out[i:j]+=sig[:j-i]
# chords Am F C G (1 bar = 4 beats = 2s)
ch=[[57,60,64],[53,57,60],[48,52,55],[55,59,62]];bass=[45,41,48,43]
bars=int(dur/(4*beat))+1
for b in range(bars):
    t0=b*4*beat;c=ch[b%4]
    # soft pad (sines with slow attack)
    n=int(4*beat*sr);x=np.arange(n)/sr;pe=np.minimum(1,x/0.4)*np.minimum(1,(4*beat-x)/0.4)
    pad=sum(np.sin(2*np.pi*note(m+12)*x)*0.5+np.sin(2*np.pi*note(m+12)*1.003*x)*0.5 for m in c)
    add(t0,pad*pe*0.045)
    # pulsing 8th bass (triangle-ish, filtered by using few harmonics)
    for k in range(8):
        n=int(beat/2*sr);x=np.arange(n)/sr;f=note(bass[b%4])
        s=np.sin(2*np.pi*f*x)+0.25*np.sin(2*np.pi*2*f*x)
        add(t0+k*beat/2,s*env(n,0.004,0.12)*(0.22 if k%2==0 else 0.15))
    # pluck arpeggio 16ths, quiet
    arp=[c[0]+12,c[1]+12,c[2]+12,c[1]+12]
    for k in range(16):
        n=int(0.25*sr);x=np.arange(n)/sr;f=note(arp[k%4]+12)
        add(t0+k*beat/4,np.sin(2*np.pi*f*x)*env(n,0.002,0.06)*0.05)
    # soft kick on 1 and 3 (sine drop)
    for k in (0,2):
        n=int(0.25*sr);x=np.arange(n)/sr;f=110*np.exp(-x*25)+45
        add(t0+k*beat,np.sin(2*np.pi*np.cumsum(f)/sr)*env(n,0.001,0.09)*0.35)
    # clock tick (tonal, high sine blip) every beat
    for k in range(4):
        n=int(0.03*sr);x=np.arange(n)/sr
        add(t0+k*beat+beat/2,np.sin(2*np.pi*2600*x)*env(n,0.0005,0.006)*0.09)
out*=np.minimum(1,(dur-t)/0.6)  # fade out
out=out/np.max(np.abs(out))*0.8
w=wave.open('music.wav','w');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((out*32767).astype(np.int16).tobytes());w.close()
