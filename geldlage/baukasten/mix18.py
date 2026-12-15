import subprocess,re,json
C=json.load(open('cues.json'));D=51.8
ms=lambda x:int(round(x*1000))
def peak(f):
    o=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','volumedetect','-f','null','-'],capture_output=True,text=True).stderr
    return float(re.search(r'max_volume: ([-0-9.]+)',o).group(1))
KB='atrim=0:0.75,afade=t=out:st=0.55:d=0.2,'
EV=[('sfx2/money',60,-16),('sfx2/money',ms(C['E0'])+130,-15),('sfx2/keyboard',ms(C['FL']),-20,KB),('sfx2/birds',ms(C['W_VOEG']),-17),('sfx2/keyboard',ms(C['RGB']),-20,KB),
('sfx2/money',ms(C['FZ']),-17),('sfx/stamp',ms(C['ZEHN']),-15),('sfx2/follow',13600,-16),('sfx2/keyboard',ms(C['FAL']),-20,KB),('sfx2/keyboard',ms(C['ALT']),-20,KB),
('sfx/stamp',ms(C['P0'])+30,-14),('sfx2/stockdown',ms(C['P0'])+150,-16),('sfx2/keyboard',ms(C['GW']),-20,KB),('sfx/boom',ms(C['UNTER']),-15),('sfx2/keyboard',ms(C['ZAHLT']),-20,KB),
('sfx2/keyboard',ms(C['ANL']),-20,KB),('sfx2/stockdown',ms(C['NVD']),-16),('sfx2/keyboard',ms(C['DENN']),-20,KB),
('sfx2/rise',ms(C['B0'])+60,-17),('sfx2/rise',ms(C['ACHT']),-15),('sfx2/keyboard',ms(C['KI']),-20,KB),('sfx2/keyboard',ms(C['CLOUD']),-20,KB),('sfx/coins',ms(C['CLOUD'])+1000,-17),('sfx/stamp',ms(C['FAL'])+900,-15),('sfx/stamp',ms(C['ALT'])+250,-16),('sfx/stamp',ms(C['ZAHLT'])+500,-15),('sfx2/switch',ms(C['SELL'])+200,-18),('sfx2/money',ms(C['KIF']),-18)]
TR=[('sfx2/pop',20,.12),('sfx2/pop',800,.1),('sfx2/pop',1550,.1),('sfx2/zoomin',2950,.12),('sfx/hit',ms(C['E0']),.14),('sfx2/zoomout',ms(C['THEMA'])-150,.7),
('sfx2/pop',ms(C['RGB']),.1),('sfx2/pop',12850,.14),('sfx/hit',ms(C['P0']),.14),('sfx2/zoomout',ms(C['NACH'])-70,.7),
('sfx/whoosh',ms(C['A0']),.12),('sfx2/pop',ms(C['A0'])+1250,.12),('sfx/whoosh',ms(C['B0']),.12),('sfx2/zoomout',ms(C['B0'])+170,.6),('sfx2/pop',ms(C['B0'])+1450,.12)]
inp=['-i','hook.wav','-i','d15e/voice.wav','-i','music.wav']
fl=['[0]adelay=0|0[v0]','[1]adelay=3370|3370[v1]',f'[v0][v1]amix=inputs=2:normalize=0,apad=whole_dur={D}[vo]','[vo]asplit[vox][sc]','[2]volume=0.32[mu]','[mu][sc]sidechaincompress=threshold=0.04:ratio=5:attack=20:release=250[mud]']
labs=['[vox]','[mud]'];n=3
for x in EV+TR:
    pre=x[3] if len(x)>3 else ''
    g=10**((x[2]-peak(x[0]+'.mp3'))/20) if x in EV else x[2]
    inp+=['-i',x[0]+'.mp3'];fl.append(f'[{n}]{pre}volume={g:.3f},adelay={x[1]}|{x[1]}[s{n}]');labs.append(f'[s{n}]');n+=1
fl.append(''.join(labs)+f'amix=inputs={len(labs)}:normalize=0,atrim=0:{D},afade=t=out:st={D-0.4}:d=0.4,loudnorm=I=-15:TP=-1.5:LRA=11,aresample=48000[out]')
subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',';'.join(fl),'-map','[out]','-ac','2','mix18.wav'],check=True)
