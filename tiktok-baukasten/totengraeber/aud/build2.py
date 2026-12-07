import json,subprocess,numpy as np,wave
SR=44100;TEMPO=0.93;CAP=0.33
def load(fn):
    raw=subprocess.run(['ffmpeg','-v','error','-i',fn,'-af','atempo=%f'%TEMPO,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,stdin=subprocess.DEVNULL).stdout
    a=np.frombuffer(raw,np.float32).copy(); return a/np.abs(a).max()*0.89
def silences(a,thr_db=-42,minlen=0.30):
    hop=int(0.01*SR); n=len(a)//hop
    rms=np.sqrt(np.mean(a[:n*hop].reshape(n,hop)**2,axis=1)+1e-12); db=20*np.log10(rms)
    q=db<thr_db; out=[];i=0
    while i<n:
        if q[i]:
            j=i
            while j<n and q[j]: j+=1
            if (j-i)*0.01>=minlen and i>0 and j<n: out.append((i*0.01,j*0.01))
            i=j
        else: i+=1
    return out
def squeeze(a,W,keep=None):
    W=[(w,s/TEMPO,e/TEMPO) for w,s,e in W]
    S=silences(a); out=[];last=0.0;offs=[]
    for s0,s1 in S:
        L=s1-s0; want=CAP
        if keep and s0<keep[0]<s1: want=L if keep[1] is None else keep[1]
        if L<=want: continue
        cut=L-want; m0=s0+want/2
        out.append(a[int(last*SR):int(m0*SR)]); last=m0+cut; offs.append((m0,-cut))
    out.append(a[int(last*SR):]); y=np.concatenate(out)
    def mp(t): return t+sum(d for m,d in offs if t>m)
    return y,[(w,mp(s),mp(e)) for w,s,e in W]
W=json.load(open('voice_words.json'))
a=load('voice.mp3')
iu=[w for w in W if w[0]=='übernimmst!'][0]; ider=[w for w in W if w[0]=='Der'][0]
y,W2=squeeze(a,W,keep=((iu[2]+ider[1])/2/TEMPO,None))
# hook pause: place 'Der' at 5.97 by padding at the gap after übernimmst
d=[w for w in W2 if w[0]=='Der'][0][1]; pad=5.97-d
m=([w for w in W2 if w[0]=='übernimmst!'][0][2]+d)/2
if pad>0:
    y=np.concatenate([y[:int(m*SR)],np.zeros(int(pad*SR),np.float32),y[int(m*SR):]]); W2=[(w,s+pad if s>m else s,e+pad if e>m else e) for w,s,e in W2]
OW=[('Schreib\'s',.24,.56),('in',.64,.72),('die',.76,.8),('Kommentare.',.88,1.88),('Und',2.16,2.32),('folg',2.48,2.72),('mir.',2.8,3.32),('Sonst',3.6,3.92),('stehst',4.0,4.32),('du',4.4,4.48),('als',4.6,4.72),('Nächstes',4.8,5.2),('in',5.24,5.28),('der',5.36,5.44),('Röhre.',5.48,6.24)]
o,OW2=squeeze(load('outro.mp3'),OW)
st=OW2[0][1]-0.04; o=o[int(st*SR):]; OW2=[(w,s-st,e-st) for w,s,e in OW2]
# trim tail silence of main
hop=int(0.01*SR); n=len(y)//hop; db=20*np.log10(np.sqrt(np.mean(y[:n*hop].reshape(n,hop)**2,axis=1))+1e-9)
endm=(np.where(db>-42)[0][-1]+1)*0.01
t0=endm+0.25
yy=np.zeros(int((t0+len(o)/SR)*SR)+10,np.float32); yy[:int(endm*SR)]=y[:int(endm*SR)]; yy[int(t0*SR):int(t0*SR)+len(o)]+=o
ALL=W2+[(w,s+t0,e+t0) for w,s,e in OW2]
with wave.open('voice_v2.wav','wb') as f:
    f.setnchannels(1);f.setsampwidth(2);f.setframerate(SR);f.writeframes((np.clip(yy,-1,1)*32767).astype(np.int16).tobytes())
json.dump(ALL,open('words_v2.json','w'),ensure_ascii=False)
print('len %.2f'%(len(yy)/SR),'Der %.2f'%[w for w in ALL if w[0]=='Der'][0][1],'Schicht? %.2f'%W2[-1][2],'outro %.2f'%t0)
