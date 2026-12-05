import numpy as np,wave,json,re
SR=44100
def ld(f):
    w=wave.open(f);return np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(float)
I=[("Einer",0.08,0.4),("dieser",0.453,0.64),("Arbeiter",0.72,1.12),("ist",1.24,1.36),("ausgebrochen.",1.48,2.36),("Mal",2.64,2.8),("sehen,",2.96,3.227),("wessen",3.253,3.52),("Schicht",3.6,3.84),("du",3.92,4.08),("heute",4.12,4.4),("Nacht",4.44,4.64),("übernimmst!",4.72,5.44),("Der",6.4,6.64),("Pestarzt!",6.72,7.92),("Rom,",8.24,8.8),("1656.",8.96,10.84),("Die",11.232,11.28),("Pest",11.32,11.68),("wütet,",11.76,12.44),("und",12.64,12.8),("du",12.88,13.04),("gehst",13.12,13.44),("freiwillig",13.6,14.08),("rein.",14.16,14.72)]
S=json.load(open('story_words.json'));N=json.load(open('insert_words.json'))
def clean(ws): return [(w['text'],w['start'],w['end']) for w in ws if not w['text'].startswith('[') and not w['text'].endswith(']')]
S=clean(S);N=clean(N)
iv=ld('voice5.wav');sv=ld('story.wav');nv=ld('insert.wav')
gap=lambda s:np.zeros(int(s*SR))
split=35.10
parts=[(iv,0,len(iv)/SR,I),(sv,0,split,[w for w in S if w[1]<split]),(nv,0,len(nv)/SR,N),(sv,split,len(sv)/SR,[w for w in S if w[1]>=split])]
buf=[];words=[];t=0
for k,(x,a,b,ws) in enumerate(parts):
    seg=x[int(a*SR):int(b*SR)];buf.append(seg)
    for w,s,e in ws: words.append([w,t+s-a,t+e-a])
    t+=len(seg)/SR;buf.append(gap(0.22));t+=0.22
x=np.concatenate(buf)
h=int(0.01*SR);env=np.array([np.sqrt(np.mean(x[i:i+h]**2)) for i in range(0,len(x)-h,h)]);thr=np.percentile(env,95)*0.04
q=env<thr;runs=[];i=0
while i<len(q):
    if q[i]:
        j=i
        while j<len(q) and q[j]: j+=1
        runs.append((i*0.01,j*0.01));i=j
    else:i+=1
L=len(x)/SR;cuts=[]
for a,b in runs:
    if a<0.05 or b>L-0.05: continue
    tgt=0.22
    if b-a>tgt+0.02: m=(a+b)/2;cuts.append((m-(b-a-tgt)/2,m+(b-a-tgt)/2))
def mp(t):
    s=t
    for a,b in cuts:
        if t>=b: s-=(b-a)
        elif t>a: s-=(t-a)
    return s
keep=[];last=0
for a,b in cuts: keep.append((last,a));last=b
keep.append((last,L))
y=np.concatenate([x[int(a*SR):int(b*SR)] for a,b in keep])
T=1.04
o=wave.open('voicefull_pre.wav','w');o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes(np.clip(y,-32768,32767).astype(np.int16).tobytes());o.close()
out=[{"w":w,"s":round(mp(s)/T,3),"e":round(mp(e)/T,3)} for w,s,e in words]
json.dump({"words":out},open('../timing_full.json','w'),ensure_ascii=False)
print(len(y)/SR/T); print(' '.join(f"{d['w']}@{d['s']}" for d in out))
