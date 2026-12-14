import subprocess
D=17.0;K=0.5
KB='atrim=0:0.75,afade=t=out:st=0.55:d=0.2,'
S=[('sfx2/pop',20,.35),('sfx2/pop',800,.3),('sfx2/pop',1550,.3),('sfx2/heartbeep',150,1.6),('sfx2/shutter',820,.55),('sfx2/stockdown',1570,.35),
('sfx2/zoomin',2950,.35),('sfx2/siren',3300,.6,'atrim=0:1.6,afade=t=out:st=1.1:d=0.5,'),('sfx/hit',3450,.4),('sfx2/zoomout',4700,2.2),('sfx/boom',5100,.5),
('sfx2/switch',5250,.55),('sfx2/keyboard',6350,1.1,KB),('sfx2/keyboard',7420,1.1,KB),
('sfx/whoosh',8420,.35),('sfx2/zoomin',9300,.3),('sfx2/pop',9750,.35),('sfx2/rise',10830,.4),('sfx2/pop',11200,.4),('sfx2/follow',12000,.9),
('sfx2/keyboard',12600,1.1,KB),('sfx2/keyboard',14950,1.1,KB)]
inp=['-i','voice1.wav','-i','voice2.wav','-i','music.wav'];fl=['[0]adelay=0|0[v0]','[1]adelay=8400|8400[v1]',f'[v0][v1]amix=inputs=2:normalize=0,apad=whole_dur={D}[vo]','[vo]asplit[vox][sc]','[2]volume=0.32[mu]','[mu][sc]sidechaincompress=threshold=0.04:ratio=5:attack=20:release=250[mud]']
labs=['[vox]','[mud]']
for i,x in enumerate(S):
    inp+=['-i',x[0]+'.mp3'];pre=x[3] if len(x)>3 else ''
    fl.append(f'[{i+3}]{pre}volume={x[2]*K:.3f},adelay={x[1]}|{x[1]}[s{i}]');labs.append(f'[s{i}]')
fl.append(''.join(labs)+f'amix=inputs={len(labs)}:normalize=0,atrim=0:{D},afade=t=out:st={D-0.4}:d=0.4,loudnorm=I=-15:TP=-1.5:LRA=11,aresample=48000[out]')
subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',';'.join(fl),'-map','[out]','-ac','2','mix17.wav'],check=True)
