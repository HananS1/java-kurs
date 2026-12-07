# Pausen raus + schneller: schneidet Lücken zwischen Wörtern auf GAP und beschleunigt mit TEMPO.
import json, wave, numpy as np, subprocess
W=[("Auf",0.137,0.16),("welcher",0.24,0.56),("Konsole",0.64,0.96),("solltest",1.04,1.36),("du",1.44,1.6),("GTA",1.64,2),("6",2.08,2.32),("zocken?",2.36,2.84),("Xbox",3.04,3.28),("Series",3.36,3.68),("S,",3.84,4.24),("Series",4.32,4.64),("X",4.8,5.12),("oder",5.28,5.44),("PS5?",5.52,6.32),("Bei",6.672,6.72),("einer",6.8,7.04),("davon",7.12,7.36),("wirst",7.44,7.6),("du",7.64,7.68),("dich",7.76,8),("richtig",8.08,8.48),("ärgern.",8.56,9.211),("Ich",9.28,9.44),("bewerte",9.52,9.92),("alle",10,10.16),("drei!",10.24,10.8)]
GAP=0.03; TEMPO=1.12; PAD=0.04
w=wave.open('voice.wav'); sr=w.getframerate(); x=np.frombuffer(w.readframes(w.getnframes()),np.int16)
# Segmente: Lücke > GAP wird auf GAP gekürzt (Schnitt in der Mitte der Lücke)
# Stille per Lautstärke finden (10-ms-Fenster), jede Stille > 0.07 s auf 0.04 s kürzen
h=int(0.01*sr); xf=x.astype(float)
env=np.array([np.sqrt(np.mean(xf[i:i+h]**2)) for i in range(0,len(xf)-h,h)])
thr=np.percentile(env,95)*0.06; q=env<thr; cuts=[]; i=0
while i<len(q):
    if q[i]:
        j=i
        while j<len(q) and q[j]: j+=1
        a,b=i*0.01,j*0.01
        if b-a>0.07: m=(a+b)/2; cuts.append((m-(b-a-0.04)/2, m+(b-a-0.04)/2))
        i=j
    else: i+=1
start=0.0; end=len(x)/sr
cuts=[(max(a,start),b) for a,b in cuts if b>start]
keep=[];last=start
for a,b in cuts: keep.append((last,a)); last=b
keep.append((last,end))
def mp(t):
    s=t-start
    for a,b in cuts:
        if t>=b: s-=(b-a)
        elif t>a: s-=(t-a)
    return s/TEMPO
fade=int(0.004*sr); parts=[]
for a,b in keep:
    seg=x[int(a*sr):int(b*sr)].astype(float)
    seg[:fade]*=np.linspace(0,1,fade); seg[-fade:]*=np.linspace(1,0,fade); parts.append(seg)
y=np.concatenate(parts).astype(np.int16)
o=wave.open('tight_raw.wav','wb'); o.setnchannels(1); o.setsampwidth(2); o.setframerate(sr); o.writeframes(y.tobytes()); o.close()
subprocess.run(['ffmpeg','-y','-v','error','-i','tight_raw.wav','-af',f'atempo={TEMPO}','voice_fast.wav'],check=True)
T={f"{i}:{t}":round(mp(s),3) for i,(t,s,e) in enumerate(W)}
json.dump({'words':[[t,round(mp(s),3),round(mp(e),3)] for t,s,e in W],'dur':round(len(y)/sr/TEMPO,3)},open('timing.json','w'),ensure_ascii=False)
print(json.load(open('timing.json')))
