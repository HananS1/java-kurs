import subprocess,re
D=39.2
def peak(f):
    o=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','volumedetect','-f','null','-'],capture_output=True,text=True).stderr
    return float(re.search(r'max_volume: ([-0-9.]+)',o).group(1))
KB='atrim=0:0.75,afade=t=out:st=0.55:d=0.2,'
EV=[('sfx2/stockdown',30,-16),('sfx2/stockdown',1570,-17),('sfx/stamp',3450,-14),('sfx2/stockdown',3600,-16),
('sfx2/keyboard',5180,-20,KB),('sfx/boom',6680,-15),('sfx2/keyboard',8380,-20,KB),
('sfx2/stockdown',12430,-16),('sfx2/follow',13600,-16),('sfx2/keyboard',14590,-20,KB),
('sfx2/stockdown',17900,-18),('sfx2/keyboard',22320,-20,KB),('sfx2/stockdown',23540,-16),('sfx2/keyboard',25010,-20,KB),
('sfx/coins',26500,-17),('sfx2/stockdown',28420,-16),('sfx2/rise',30730,-17),('sfx2/rise',32710,-15),('sfx2/keyboard',34090,-20,KB),('sfx2/keyboard',37460,-20,KB)]
TR=[('sfx2/pop',20,.12),('sfx2/pop',800,.1),('sfx2/pop',1550,.1),('sfx2/zoomin',2950,.12),('sfx/hit',3370,.14),('sfx2/zoomout',4700,.8),
('sfx/whoosh',10600,.12),('sfx2/zoomin',11400,.1),('sfx2/pop',11800,.12),('sfx2/pop',12850,.14),
('sfx/whoosh',16350,.12),('sfx2/pop',17600,.12),('sfx/whoosh',26100,.12),('sfx2/zoomout',26300,.6),('sfx2/pop',26440,.12),('sfx/whoosh',29980,.1),('sfx2/zoomin',30500,.1),('sfx2/pop',31100,.12)]
inp=['-i','hook.wav','-i','d15/voice.wav','-i','d15b/voice.wav','-i','music.wav'];fl=['[0]adelay=0|0[v0]','[1]adelay=3350|3350[v1]','[2]adelay=16350|16350[v2]',f'[v0][v1][v2]amix=inputs=3:normalize=0,apad=whole_dur={D}[vo]','[vo]asplit[vox][sc]','[3]volume=0.32[mu]','[mu][sc]sidechaincompress=threshold=0.04:ratio=5:attack=20:release=250[mud]']
labs=['[vox]','[mud]'];n=4
for x in EV+TR:
    pre=x[3] if len(x)>3 else ''
    g=10**((x[2]-peak(x[0]+'.mp3'))/20) if x in EV else x[2]
    inp+=['-i',x[0]+'.mp3'];fl.append(f'[{n}]{pre}volume={g:.3f},adelay={x[1]}|{x[1]}[s{n}]');labs.append(f'[s{n}]');n+=1
fl.append(''.join(labs)+f'amix=inputs={len(labs)}:normalize=0,atrim=0:{D},afade=t=out:st={D-0.4}:d=0.4,loudnorm=I=-15:TP=-1.5:LRA=11,aresample=48000[out]')
subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',';'.join(fl),'-map','[out]','-ac','2','mix15full.wav'],check=True)
