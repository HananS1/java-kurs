# Ton-Mix: Stimme + sanfte Effekte + Hintergrundmusik (leiser, duckt unter der Stimme), Ziel -14 LUFS.
import json, sys, os, subprocess
D, MUSIC = sys.argv[1], sys.argv[2]
PL = json.load(open(f'{D}/plan.json')); dur = PL['dur'] + 0.8
SFXD = os.environ.get('SFXD', '/tmp/claude-0/s/523204879055/scratchpad/sfx')
inp = ['-i', f'{D}/voice_fast.wav', '-i', MUSIC]; flt = []
for i, (k, t, v) in enumerate(PL['SFX']):
    p = next(x for x in [f'{SFXD}/{k}.wav', f'{SFXD}/{k}.mp3'] if os.path.exists(x))
    inp += ['-i', p]; d = int(max(0, t) * 1000); flt.append(f'[{i+2}]aformat=channel_layouts=stereo,volume={v},adelay={d}|{d}[s{i}]')
n = len(PL['SFX'])
# Stimme klarer: Rumpeln weg, Mulm (280 Hz) runter, Präsenz (3,5 kHz) + Luft rauf
EQ = 'highpass=f=80,equalizer=f=280:t=q:w=1.1:g=-3.5,equalizer=f=3500:t=q:w=1:g=3,highshelf=f=9000:g=2.5'
flt.append(f'[0]aformat=channel_layouts=stereo,{EQ},loudnorm=I={os.environ.get("VOICE_LUFS","-17")}:TP=-2,apad,atrim=0:{dur},asplit=2[v][vk]')
# Musik: auf -25 LUFS, weich ein-/ausblenden, unter der Stimme etwas abgesenkt (Sidechain)
flt.append(f'[1]aformat=channel_layouts=stereo,atrim=0:{dur},dynaudnorm=f=750:g=31:m=6,loudnorm=I={os.environ.get('MUSIC_LUFS','-26.5')}:TP=-4,afade=t=in:d=0.4,afade=t=out:st={dur-1.2}:d=1.2[m0]')
flt.append('[m0][vk]sidechaincompress=threshold=0.03:ratio=3:attack=30:release=350:makeup=1[m]')
flt.append(f'[v][m]' + ''.join(f'[s{i}]' for i in range(n)) + f'amix=inputs={n+2}:normalize=0:duration=first,loudnorm=I={os.environ.get("OUT_LUFS","-15")}:TP=-1.5[o]')
subprocess.run(['ffmpeg', '-v', 'error', '-y', *inp, '-filter_complex', ';'.join(flt), '-map', '[o]', '-ar', '44100', '-t', str(dur), f'{D}/mix.wav'], check=True)
# Kontrolle: Lautheit Musik allein vs. gesamt
print(subprocess.run(['ffmpeg', '-i', f'{D}/mix.wav', '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr.split('Summary:')[1].split('LRA')[0].strip())
