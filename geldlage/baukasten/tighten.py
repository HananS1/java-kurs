import sys,json,subprocess,numpy as np
sr=44100
a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','voice_raw.mp3','-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
hop=int(sr*0.01);e=np.array([np.sqrt((a[i:i+hop]**2).mean()) for i in range(0,len(a)-hop,hop)])
thr=max(e)*0.04;quiet=e<thr
# find runs of quiet frames > 7 (70ms)
segs=[];i=0
while i<len(quiet):
    if quiet[i]:
        j=i
        while j<len(quiet) and quiet[j]: j+=1
        if j-i>=7: segs.append((i*0.01,j*0.01))
        i=j
    else: i+=1
keep=0.045
# trim leading silence fully, trailing to 0.1
cuts=[]
for s,e2 in segs:
    if s==0: cuts.append((0,e2));continue
    if e2>=len(a)/sr-0.02: cuts.append((s+0.08,len(a)/sr));continue
    W0=json.load(open('w_raw.json'));end_sent=any(w['text'][-1] in '.!?:' and s-0.15<=w['end']<=e2+0.05 for w in W0)
    k=0.16 if end_sent else 0.06
    if e2-s>k: cuts.append((s+k*0.6,e2-k*0.4))
print('cuts',[(round(x,2),round(y,2)) for x,y in cuts])
# build output and mapping
out=[];pos=0.0;mp=[]  # list of (orig_start, orig_end, new_start)
t=0.0;new=0.0
for s,e2 in cuts:
    if s>t: out.append(a[int(t*sr):int(s*sr)]);mp.append((t,s,new));new+=s-t
    t=e2
if t<len(a)/sr: out.append(a[int(t*sr):]);mp.append((t,len(a)/sr,new));new+=len(a)/sr-t
y=np.concatenate(out)
# 6ms fades at joins skipped (cuts in silence)
open('vt.raw','wb').write(y.astype(np.float32).tobytes())
SPD=float(sys.argv[1])
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(sr),'-ac','1','-i','vt.raw','-af',f'atempo={SPD}','-ar','44100','voice.wav'])
def m(x):
    for s,e2,n in mp:
        if x<=e2: return (n+max(0,x-s))/SPD
    return new/SPD
json.dump({'map':mp,'spd':SPD},open('map.json','w'))
W=json.load(open('w_raw.json'))
J=[dict(t=w['text'],a=round(m(w['start']),3),b=round(m(w['end']),3)) for w in W if not w['text'].startswith('[') and not w['text'].endswith(']') and w['text'] not in('fast,','punchy,','energetic,','no')]
json.dump(J,open('wt.json','w'),ensure_ascii=False)
print('dur',len(y)/sr/SPD);print(J)
