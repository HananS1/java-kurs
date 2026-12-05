import sys,subprocess,numpy as np
def load(f,ss=0,t=60):
    b=subprocess.run(['ffmpeg','-loglevel','error','-ss',str(ss),'-t',str(t),'-i',f,'-ac','1','-ar','16000','-af','highpass=f=70,lowpass=f=3500','-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(b,dtype=np.float32)
for f in sys.argv[1:]:
    x=load(f);sr=16000;fr=int(.04*sr);hop=int(.01*sr);f0=[];en=[]
    for i in range(0,len(x)-fr,hop):
        s=x[i:i+fr]*np.hanning(fr);e=np.sqrt(np.mean(s**2));en.append(e)
        if e<0.01: continue
        ac=np.correlate(s,s,'full')[fr-1:];lo,hi=sr//300,sr//60
        k=lo+np.argmax(ac[lo:hi]);
        if ac[k]/ac[0]>0.45: f0.append(sr/k)
    en=np.array(en);sm=np.convolve(en,np.ones(5)/5,'same');th=np.percentile(sm,60)
    peaks=sum(1 for i in range(1,len(sm)-1) if sm[i]>sm[i-1] and sm[i]>=sm[i+1] and sm[i]>th)
    spec=np.abs(np.fft.rfft(x[:sr*20]));fq=np.fft.rfftfreq(len(x[:sr*20]),1/sr);cen=(spec*fq).sum()/spec.sum()
    f0=np.array(f0);print(f, 'F0 median %.0f Hz (p10 %.0f, p90 %.0f)'%(np.median(f0),np.percentile(f0,10),np.percentile(f0,90)),'| ~silben/s %.1f'%(peaks/(len(x)/sr)),'| centroid %.0f Hz'%cen,'| dur %.1f'%(len(x)/sr))
