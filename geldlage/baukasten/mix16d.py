import subprocess,re,json
C=json.load(open('cues16.json'));D=43.5;S0=3.37
ms=lambda x:int(round(x*1000))
def peak(f):
    o=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','volumedetect','-f','null','-'],capture_output=True,text=True).stderr
    return float(re.search(r'max_volume: ([-0-9.]+)',o).group(1))
KB='atrim=0:0.75,afade=t=out:st=0.55:d=0.2,'
EV=[('sfx2/stockdown',ms(S0)+100,-16),('sfx/boom',ms(C['N25']),-15),('sfx2/keyboard',ms(C['ANL']),-20,KB),('sfx2/money',ms(C['MRD']),-18),('sfx2/keyboard',ms(C['ZINS']),-20,KB),
('sfx/stamp',ms(C['ERW'])+700,-16),('sfx2/follow',13600,-16),('sfx2/stockdown',ms(C['VERL']),-17),('sfx2/keyboard',ms(C['VERL']),-20,KB),
('sfx2/rise',ms(C['P1'])+100,-17),('sfx/boom',ms(C['N17']),-15),('sfx/stamp',ms(C['GRUND1'])+300,-15),('sfx2/keyboard',ms(C['TR']),-20,KB),('sfx/stamp',ms(C['BT'])+350,-15),('sfx2/keyboard',ms(C['BT']),-20,KB),('sfx2/keyboard',ms(C['BR']),-20,KB),
('sfx2/siren',ms(C['P2'])+100,-19),('sfx/stamp',ms(C['VWW'])+500,-15),('sfx/boom',ms(C['KEINE']),-16),('sfx2/rise',ms(C['FUENF']),-16),('sfx2/keyboard',ms(C['DROHT']),-20,KB),('sfx2/keyboard',ms(C['KOST']),-20,KB),('sfx2/keyboard',ms(C['DREI']),-20,KB)]
TR=[('sfx2/pop',20,.12),('sfx2/pop',800,.1),('sfx2/pop',1550,.1),('sfx2/zoomin',2950,.12),('sfx/hit',ms(S0),.14),('sfx2/zoomout',ms(C['WAR'])-70,.7),('sfx2/pop',12850,.14),
('sfx/hit',ms(C['P1']),.14),('sfx2/zoomout',ms(C['AB'])-70,.7),('sfx/hit',ms(C['P2']),.14),('sfx2/zoomout',ms(C['VWW'])-70,.7),('sfx2/pop',ms(C['DREI']),.1),('sfx2/pop',ms(C['DREI'])+250,.1),('sfx2/pop',ms(C['DREI'])+500,.1)]
inp=['-i','hook.wav','-i','d16/voice.wav','-i','music.wav']
fl=['[0]adelay=0|0[v0]','[1]adelay=3370|3370[v1]',f'[v0][v1]amix=inputs=2:normalize=0,apad=whole_dur={D}[vo]','[vo]asplit[vox][sc]','[2]volume=0.32[mu]','[mu][sc]sidechaincompress=threshold=0.04:ratio=5:attack=20:release=250[mud]']
labs=['[vox]','[mud]'];n=3
for x in EV+TR:
    pre=x[3] if len(x)>3 else ''
    g=10**((x[2]-peak(x[0]+'.mp3'))/20) if x in EV else x[2]
    inp+=['-i',x[0]+'.mp3'];fl.append(f'[{n}]{pre}volume={g:.3f},adelay={x[1]}|{x[1]}[s{n}]');labs.append(f'[s{n}]');n+=1
fl.append(''.join(labs)+f'amix=inputs={len(labs)}:normalize=0,atrim=0:{D},afade=t=out:st={D-0.4}:d=0.4,loudnorm=I=-15:TP=-1.5:LRA=11,aresample=48000[out]')
subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',';'.join(fl),'-map','[out]','-ac','2','mix16d.wav'],check=True)
