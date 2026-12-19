# Stimme am Stueck: nur atempo, dann echte Stille (>0.12 s, < -45 dB) mittig auf 0.07 s kuerzen, mit 12-ms-Blenden.
import subprocess,numpy as np,json,sys
raw,words,script,tempo=sys.argv[1],sys.argv[2],sys.argv[3],float(sys.argv[4])
sr=44100
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',raw,'-af',f'atempo={tempo}','-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
h=441;db=np.array([20*np.log10(np.sqrt(np.mean(x[i:i+h]**2))+1e-9) for i in range(0,len(x)-h,h)])
cuts=[];c=0
for i,v in enumerate(list(db<-45)+[False]):
    if v:c+=1
    else:
        if c*0.01>0.12 and i-c>5: 
            a,b=(i-c)*0.01,i*0.01; m=(a+b)/2; cuts.append((m-(b-a)/2+0.035,m+(b-a)/2-0.035))
        c=0
fd=int(0.012*sr);segs=[];p=0
for a,b in cuts+[(len(x)/sr,None)]:
    s=x[int(p*sr):int(a*sr)].copy()
    if p>0: s[:fd]*=np.linspace(0,1,fd)
    if b is not None: s[-fd:]*=np.linspace(1,0,fd)
    segs.append(s); p=b if b else 0
y=np.concatenate(segs)
def m(t):
    t=t/tempo;s=0
    for a,b in cuts:
        if t>=b:s+=b-a
        elif t>a:s+=t-a
    return round(t-s,3)
W=[w for w in json.load(open(words))['words']]
ws=[];tag=False
for w in W:
    if w['text'].startswith('['):tag=True
    if not tag: ws.append(w)
    if w['text'].endswith(']'):tag=False
S=[];k=0
for line in open(script).read().strip().split('\n'):
    n=len(line.split());seg=ws[k:k+n];k+=n
    tw=[[w['text'],m(w['start']),m(w['end'])] for w in seg]
    S.append({"text":line,"start":tw[0][1],"end":tw[-1][2],"words":tw})
json.dump(S,open('sentences.json','w'),indent=1,ensure_ascii=False)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(sr),'-ac','1','-i','-','voice.wav'],input=y.astype(np.float32).tobytes())
print('cuts',[(round(a,2),round(b-a,2)) for a,b in cuts],'len',round(len(y)/sr,2))
