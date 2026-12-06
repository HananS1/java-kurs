import subprocess, os
E=os.path.join(os.path.dirname(os.path.abspath(__file__)),"../audio/elevenlabs"); D=21
cues=[('whoosh',0.1,0.5,0.05,-4),('crack',1.5,0.6,0.68,4),('clack',0,0.5,0.85,10),('clack',0,0.5,1.0,10),('clack',0,0.5,1.2,10),
('stamp',0,0.3,1.05,8),('whoosh',0.1,0.5,1.5,0),('hiss',0.3,2.0,1.95,26),('stamp',0,0.3,3.4,8),('whoosh',0.1,0.5,3.8,0),
('quill',0.3,0.8,5.0,16),('hit',0,1.0,6.0,0),('spin',0.5,1.6,6.3,8),('boom',1.3,1.0,7.9,-2),('whoosh',0.1,0.5,9.0,0),
('spin',0.5,0.9,9.4,8),('alarm',2.7,1.7,10.3,-2),('stamp',0,0.3,12.4,6),('stamp',0,0.3,12.9,6),('stamp',0,0.3,13.4,6),
('bell',0,0.7,14.3,6),('whoosh',0.1,0.5,15.0,0),('clack',0,0.5,15.4,8),('clack',0,0.5,15.6,8),('clack',0,0.5,15.8,8),
('hit',0,0.8,17.6,-4),('whoosh',0.1,0.5,18.0,0),('bell',0,1.6,19.2,6)]
args=['ffmpeg','-y','-v','error']; fl=[]
for i,(f,ss,d,at,g) in enumerate(cues):
    args+=['-ss',str(ss),'-t',str(d),'-i',f'{E}/{f}.mp3']
    fl.append(f'[{i}:a]aformat=channel_layouts=mono,aresample=11025,acrusher=bits=8:mix=0.6:samples=2,aresample=44100,volume={g}dB,afade=t=out:st={d-0.08}:d=0.08,adelay={int(at*1000)}:all=1,apad=whole_dur={D}[s{i}]')
k=len(cues); args+=['-i','music21.wav']; fl.append(f'[{k}:a]volume=-9dB[mu]')
fl.append(''.join(f'[s{i}]' for i in range(k))+f'[mu]amix=inputs={k+1}:normalize=0,atrim=0:{D},loudnorm=I=-15:TP=-1.5:LRA=11,aresample=44100[out]')
args+=['-filter_complex',';'.join(fl),'-map','[out]','-ac','2','mix21.wav']
subprocess.run(args,check=True)
