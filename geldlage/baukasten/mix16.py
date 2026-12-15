import subprocess,re
D=48.9
def peak(f):
    o=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','volumedetect','-f','null','-'],capture_output=True,text=True).stderr
    return float(re.search(r'max_volume: ([-0-9.]+)',o).group(1))
KB='atrim=0:0.75,afade=t=out:st=0.55:d=0.2,'
EV=[('sfx2/money',60,-16),('sfx2/money',3500,-15),('sfx2/keyboard',6950,-20,KB),('sfx2/birds',7550,-17),('sfx2/keyboard',8660,-20,KB),
('sfx2/money',9620,-17),('sfx/stamp',11630,-15),('sfx2/follow',13600,-16),('sfx2/keyboard',14450,-20,KB),('sfx2/keyboard',16000,-20,KB),
('sfx/stamp',17100,-14),('sfx2/stockdown',17250,-16),('sfx2/keyboard',18830,-20,KB),('sfx/boom',20330,-15),('sfx2/keyboard',22030,-20,KB),
('sfx2/keyboard',25640,-20,KB),('sfx2/stockdown',30810,-16),('sfx2/keyboard',34710,-20,KB),
('sfx2/rise',37900,-17),('sfx2/rise',40700,-15),('sfx2/keyboard',42490,-20,KB),('sfx2/keyboard',45490,-20,KB),('sfx/coins',46400,-17)]
TR=[('sfx2/pop',20,.12),('sfx2/pop',800,.1),('sfx2/pop',1550,.1),('sfx2/zoomin',2950,.12),('sfx/hit',3370,.14),('sfx2/zoomout',6900,.7),
('sfx2/pop',8660,.1),('sfx2/pop',12850,.14),('sfx/hit',17020,.14),('sfx2/zoomout',18350,.7),
('sfx/whoosh',24250,.12),('sfx2/pop',25500,.12),('sfx/whoosh',37830,.12),('sfx2/zoomout',38000,.6),('sfx2/pop',39300,.12)]
inp=['-i','hook.wav','-i','d15d/voice.wav','-i','puma_cut.wav','-i','d15d/voice.wav','-i','music.wav']
fl=['[0]adelay=0|0[v0]','[1]atrim=0:13.45,adelay=3370|3370[v1]','[2]adelay=17020|17020[v2]','[3]atrim=start=13.45,asetpts=PTS-STARTPTS,adelay=24150|24150[v3]',
f'[v0][v1][v2][v3]amix=inputs=4:normalize=0,apad=whole_dur={D}[vo]','[vo]asplit[vox][sc]','[4]volume=0.32[mu]','[mu][sc]sidechaincompress=threshold=0.04:ratio=5:attack=20:release=250[mud]']
labs=['[vox]','[mud]'];n=5
for x in EV+TR:
    pre=x[3] if len(x)>3 else ''
    g=10**((x[2]-peak(x[0]+'.mp3'))/20) if x in EV else x[2]
    inp+=['-i',x[0]+'.mp3'];fl.append(f'[{n}]{pre}volume={g:.3f},adelay={x[1]}|{x[1]}[s{n}]');labs.append(f'[s{n}]');n+=1
fl.append(''.join(labs)+f'amix=inputs={len(labs)}:normalize=0,atrim=0:{D},afade=t=out:st={D-0.4}:d=0.4,loudnorm=I=-15:TP=-1.5:LRA=11,aresample=48000[out]')
subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',';'.join(fl),'-map','[out]','-ac','2','mix16.wav'],check=True)
# voice-only gap check
subprocess.run(['ffmpeg','-v','error','-y',*inp[:8],'-filter_complex',';'.join(fl[:5]).replace(f',apad=whole_dur={D}','')+',atrim=0.2:48.3[o]','-map','[o]','vo16.wav'],check=True)
