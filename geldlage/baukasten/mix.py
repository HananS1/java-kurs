import subprocess,re
D=17.0
def peak(f):
    o=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','volumedetect','-f','null','-'],capture_output=True,text=True).stderr
    return float(re.search(r'max_volume: ([-0-9.]+)',o).group(1))
KB='atrim=0:0.75,afade=t=out:st=0.55:d=0.2,'
# EVENTS: (file, ms, target peak dBFS, prefilter) -> clearly audible, ~4-6 dB under voice peak (-6)
EV=[('sfx2/heartbeep',150,-14),('sfx2/shutter',820,-12),('sfx2/stockdown',1570,-13),
('sfx2/siren',3300,-10,'atrim=0:2.0,afade=t=out:st=1.4:d=0.6,'),('sfx2/switch',5250,-11),
('sfx2/keyboard',6350,-17,KB),('sfx2/keyboard',7420,-17,KB),
('sfx2/taxi',9700,-12),('sfx2/rise',10830,-13),('sfx2/follow',12000,-13),('sfx2/keyboard',12600,-17,KB),('sfx2/keyboard',14950,-17,KB)]
# TRANSITIONS: quiet, (file, ms, linear gain)
TR=[('sfx2/pop',20,.17),('sfx2/pop',800,.15),('sfx2/pop',1550,.15),('sfx2/zoomin',2950,.17),('sfx/hit',3450,.2),('sfx2/zoomout',4700,1.1),('sfx/boom',5100,.25),
('sfx/whoosh',8420,.17),('sfx2/zoomin',9300,.15),('sfx2/pop',9750,.17),('sfx2/pop',11200,.2)]
inp=['-i','voice1.wav','-i','voice2.wav','-i','music.wav'];fl=['[0]adelay=0|0[v0]','[1]adelay=8400|8400[v1]',f'[v0][v1]amix=inputs=2:normalize=0,apad=whole_dur={D}[vo]','[vo]asplit[vox][sc]','[2]volume=0.32[mu]','[mu][sc]sidechaincompress=threshold=0.04:ratio=5:attack=20:release=250[mud]']
labs=['[vox]','[mud]'];n=3
for x in EV+TR:
    pre=x[3] if len(x)>3 else ''
    g=10**((x[2]-peak(x[0]+'.mp3'))/20) if x in EV else x[2]
    inp+=['-i',x[0]+'.mp3'];fl.append(f'[{n}]{pre}volume={g:.3f},adelay={x[1]}|{x[1]}[s{n}]');labs.append(f'[s{n}]');n+=1
fl.append(''.join(labs)+f'amix=inputs={len(labs)}:normalize=0,atrim=0:{D},afade=t=out:st={D-0.4}:d=0.4,loudnorm=I=-15:TP=-1.5:LRA=11,aresample=48000[out]')
subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',';'.join(fl),'-map','[out]','-ac','2','mix17.wav'],check=True)
