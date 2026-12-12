import subprocess,numpy as np,json,sys
sr=44100
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','voice.wav','-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32)
h=441;db=np.array([20*np.log10(np.sqrt(np.mean(x[i:i+h]**2))+1e-9) for i in range(0,len(x)-h,h)])
q=list(db<-45)+[False];cuts=[];c=0
for i,v in enumerate(q):
    if v:c+=1
    else:
        if c*0.01>0.12 and i-c>0 and i<len(db): cuts.append(((i-c)*0.01+0.03,i*0.01-0.03))  # keep 0.06
        c=0
print(cuts)
keep=[];p=0
for a,b in cuts: keep.append((p,a));p=b
keep.append((p,len(x)/sr))
y=np.concatenate([x[int(a*sr):int(b*sr)] for a,b in keep])
def m(t):
    s=0
    for a,b in cuts:
        if t>=b:s+=b-a
        elif t>a:s+=t-a
    return round(t-s,3)
S=json.load(open('sentences.json'))
for s in S:
    s['start']=m(s['start']);s['end']=m(s['end'])
    s['words']=[[w,m(a),m(b)] for w,a,b in s['words']]
json.dump(S,open('sentences.json','w'),indent=1,ensure_ascii=False)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(sr),'-ac','1','-i','-','voice.wav'],input=y.astype(np.float32).tobytes())
print(len(y)/sr)
