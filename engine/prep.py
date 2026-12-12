# Pipeline: Stimme (wav) + ElevenLabs-Wortzeiten -> Pausen raus, schneller, Laute ausgerichtet, Mundformen.
# python3 prep.py ORDNER   (erwartet ORDNER/voice.wav und ORDNER/words.json)
import sys, os, json, re, wave, subprocess, numpy as np
D = sys.argv[1]; TEMPO = float(os.environ.get('TEMPO', 1.12)); HOOK_END = float(os.environ.get('HOOK_END', 0))
ALIGN = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'align.py')
W = [(w['text'], w['start'], w['end']) for w in json.load(open(f'{D}/words.json'))['words'] if not w['text'].startswith('[')]
# --- Pausen kürzen (Stille > 0.06 s -> 0.04 s, in der Hook -> 0.015 s), dann Tempo ---
w = wave.open(f'{D}/voice.wav'); sr = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), np.int16)
if w.getnchannels() > 1: x = x.reshape(-1, w.getnchannels()).mean(1).astype(np.int16)
h = int(0.01 * sr); xf = x.astype(float)
env = np.array([np.sqrt(np.mean(xf[i:i+h]**2)) for i in range(0, len(xf)-h, h)])
q = env < np.percentile(env, 95) * 0.06; cuts = []; i = 0
while i < len(q):
    if q[i]:
        j = i
        while j < len(q) and q[j]: j += 1
        a, b = i*0.01, j*0.01
        g = 0.015 if b <= HOOK_END else 0.04   # in der Hook (bis HOOK_END s): praktisch keine Pausen
        if b - a > g + 0.02: m = (a+b)/2; cuts.append((m-(b-a-g)/2, m+(b-a-g)/2))
        i = j
    else: i += 1
keep = []; last = 0.0
for a, b in cuts: keep.append((last, a)); last = b
keep.append((last, len(x)/sr))
def mp(t):
    s = t
    for a, b in cuts:
        if t >= b: s -= (b-a)
        elif t > a: s -= (t-a)
    return s/TEMPO
fade = int(0.004*sr); parts = []
for a, b in keep:
    seg = x[int(a*sr):int(b*sr)].astype(float)
    if len(seg) > 2*fade: seg[:fade] *= np.linspace(0,1,fade); seg[-fade:] *= np.linspace(1,0,fade)
    parts.append(seg)
y = np.concatenate(parts).astype(np.int16)
o = wave.open(f'{D}/tight_raw.wav','wb'); o.setnchannels(1); o.setsampwidth(2); o.setframerate(sr); o.writeframes(y.tobytes()); o.close()
subprocess.run(['ffmpeg','-y','-v','error','-i',f'{D}/tight_raw.wav','-af',f'atempo={TEMPO}',f'{D}/voice_fast.wav'], check=True)
json.dump({'words': [[t, round(mp(s),3), round(mp(e),3)] for t,s,e in W], 'dur': round(len(y)/sr/TEMPO,3)}, open(f'{D}/timing.json','w'), ensure_ascii=False)
# --- einfache deutsche Laut-Umschrift (grob, reicht für Mundformen) ---
SPELL = {'A':'A','B':'B E','C':'TS E','D':'D E','E':'E','F':'E F','G':'G E','H':'H A','I':'I','J':'J O T','K':'K A','L':'E L','M':'E M','N':'E N','O':'O','P':'P E','Q':'K U','R':'E R','S':'E S','T':'T E','U':'U','V':'F AU','W':'W E','X':'I K S','Y':'U P S I L O N','Z':'TS E T'}
NUM = {'0':'N U L','1':'AI N S','2':'TS W AI','3':'D R AI','4':'F I R','5':'F U N F','6':'Z E K S','7':'Z I B E N','8':'A CH T','9':'N OI N'}
EXTRA = {'xbox':'E K S B O K S','series':'S I R I S','gta':'G E T E A','ps5':'P E E S F U N F','vrr':'F AU E R E R','foundry':'F AU N D R I','digital':'D I G I T A L','fps':'E F P E E S','hertz':'H E R TS'}
RULES = [('sch','SCH'),('tsch','TSCH'),('ch','CH'),('ck','K'),('tz','TS'),('ph','F'),('qu','K W'),('ei','AI'),('ai','AI'),('ey','AI'),('au','AU'),('eu','OI'),('äu','OI'),('ie','I'),('ß','S'),
 ('ä','E'),('ö','E'),('ü','U'),('a','A'),('e','E'),('i','I'),('o','O'),('u','U'),('y','U'),('b','B'),('d','D'),('f','F'),('g','G'),('h','H'),('j','J'),('k','K'),('l','L'),('m','M'),('n','N'),('p','P'),('r','R'),('s','S'),('t','T'),('v','F'),('w','W'),('x','K S'),('z','TS'),('c','K')]
def g2p(word):
    raw = re.sub(r'[^\wäöüÄÖÜß]', '', word)
    if raw.lower() in EXTRA: return EXTRA[raw.lower()]
    if raw.isdigit(): return ' '.join(NUM[c] for c in raw)
    if raw.isupper() and len(raw) <= 4: return ' '.join(SPELL.get(c, NUM.get(c, 'E')) for c in raw)
    s = raw.lower(); out = []; i = 0
    while i < len(s):
        for a, p in RULES:
            if s.startswith(a, i): out.append(p); i += len(a); break
        else: i += 1
        if out and len(out) > 1 and out[-1] == out[-2] and out[-1] not in ('A','E','I','O','U'): out.pop()  # Doppelkonsonant
    return ' '.join(out) or 'E'
PH = [[t, g2p(t)] for t, s, e in W]
json.dump(PH, open(f'{D}/ph.json','w'), ensure_ascii=False)
subprocess.run(['python3', ALIGN, f'{D}/voice_fast.wav', f'{D}/ph.json', f'{D}/align.json', f'{D}/timing.json'], check=True, stdout=subprocess.DEVNULL)
# --- Mundformen pro Bild ---
A = json.load(open(f'{D}/align.json')); n = int(A['dur']*30)+2
VM = {'A':'A','E':'E','I':'I','O':'O','U':'U','F':'F','W':'F','M':'M','B':'M','P':'M','S':'I','Z':'I','TS':'I','CH':'I','SCH':'U','TSCH':'U','OI':'O'}
fr = ['rest']*n
def put(a, b, v):
    for k in range(int(a*30+0.5), int(b*30+0.5)):
        if k < n: fr[k] = v
for wd in A['words']:
    for p, a, b in wd['ph']:
        if p in ('AU','AI'): m = (a+b)/2; put(a, m, 'A'); put(m, b, 'U' if p == 'AU' else 'I')
        else: put(a, b, VM.get(p, 'C'))
        if p in ('M','B','P'): fr[min(n-1, int((a+b)/2*30))] = 'M'
for k in range(1, n-1):
    if fr[k] != fr[k-1] and fr[k] != fr[k+1] and fr[k] != 'M' and fr[k-1] == fr[k+1]: fr[k] = fr[k-1]
json.dump(fr, open(f'{D}/visemes.json','w'))
print('Dauer', A['dur'], 's,', len(A['words']), 'Wörter')
