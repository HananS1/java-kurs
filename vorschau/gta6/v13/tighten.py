# Pausen raus + schneller: schneidet Lücken zwischen Wörtern auf GAP und beschleunigt mit TEMPO.
import json, wave, numpy as np, subprocess
W=[('Xbox', 0.16, 0.4), ('Series', 0.48, 0.8), ('S,', 1.04, 1.32), ('Series', 1.44, 1.76), ('X', 2, 2.24), ('oder', 2.32, 2.48), ('PS5.', 2.56, 3.36), ('Auf', 3.52, 3.68), ('welcher', 3.76, 4), ('solltest', 4.04, 4.32), ('du', 4.36, 4.4), ('GTA', 4.48, 4.8), ('6', 4.88, 5.12), ('zocken?', 5.2, 5.68), ('Bei', 6.032, 6.08), ('einer', 6.16, 6.4), ('davon', 6.48, 6.72), ('wirst', 6.8, 6.96), ('du', 7, 7.04), ('dich', 7.12, 7.36), ('richtig', 7.44, 7.84), ('ärgern.', 7.92, 8.491), ('Und', 8.56, 8.72), ('welche', 8.8, 9.04), ('ich', 9.12, 9.28), ('nehmen', 9.36, 9.52), ('würde,', 9.6, 9.88), ('kommt', 9.92, 10.08), ('am', 10.16, 10.24), ('Ende!', 10.32, 10.88)]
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
