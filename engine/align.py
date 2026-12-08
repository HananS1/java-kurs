# Mini-Forced-Aligner: legt Laute (grobe Klassen) per Viterbi auf die Aufnahme.
# Aufruf: python3 align.py voice.wav phonemes.json out.json
import sys, json, wave, numpy as np
wav, phf, outf = sys.argv[1:4]
ANC = json.load(open(sys.argv[4]))['words'] if len(sys.argv) > 4 else None  # grobe Wortzeiten als Leitplanke
w = wave.open(wav); sr = w.getframerate()
x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float)
if w.getnchannels() > 1: x = x.reshape(-1, w.getnchannels()).mean(1)
H = 0.01; h = int(sr * H); n = len(x) // h
rms = np.array([np.sqrt(np.mean(x[i*h:(i+1)*h]**2)) + 1 for i in range(n)])
zcr = np.array([np.mean(np.abs(np.diff(np.sign(x[i*h:(i+1)*h])))) / 2 * sr for i in range(n)])
ref = np.percentile(rms, 95)
loud = np.clip((np.log(rms) - np.log(ref * 0.04)) / (np.log(ref * 0.5) - np.log(ref * 0.04)), 0, 1)
fric = np.clip((zcr - 2500) / 3500, 0, 1) * np.clip(loud * 3, 0, 1)
VOW = {'A','AI','E','I','O','U','AU','EI','Ä','Ö','Ü','OI'}
FRI = {'S','Z','TS','CH','F','SCH','TSCH','X','H'}
STO = {'K','T','P','G','D','B'}
def cls(p): return 'V' if p in VOW else 'F' if p in FRI else 'S' if p in STO else 'N'
def cost(c, t):
    L, F = loud[t], fric[t]
    if c == 'sil': return L * 4
    if c == 'V': return (1 - L) * 3 + F * 2
    if c == 'N': return abs(L - 0.6) * 2 + F * 2
    if c == 'F': return (1 - F) * 2.5
    if c == 'S': return min(L * 2, (1 - F) * 2 + 0.3)
MIN = {'V': 3, 'N': 2, 'F': 2, 'S': 2, 'sil': 1}
words = json.load(open(phf))  # [[wort, "A U F"], ...]
# Zustandskette: optionale Pause vor jedem Wort, dann Laute mit Mindestdauer
states = []  # (klasse, wort_idx, laut_idx, ist_letzter_subzustand, optional)
for wi, (wd, ph) in enumerate(words):
    states.append(('sil', wi, -1, True, True))
    for pi, p in enumerate(ph.split()):
        c = cls(p)
        for k in range(MIN[c]): states.append((c, wi, pi, k == MIN[c]-1, False))
states.append(('sil', len(words), -1, True, True))
S = len(states); INF = 1e18
D = np.full((n, S), INF); B = np.zeros((n, S), int)
# Startzustände: erster Zustand oder (wenn optional) übersprungen
def entry(s):  # Zustände, die direkt von s-Vorgänger erreichbar sind inkl. Überspringen optionaler
    pass
pred = [[] for _ in range(S)]
for s in range(S):
    st = states[s]
    if st[3]: pred[s].append(s)  # Selbstschleife nur im letzten Subzustand
    j = s - 1
    while j >= 0:
        pred[s].append(j)
        if states[j][4]: j -= 1  # optionale Pause darf übersprungen werden
        else: break
starts = [0] + ([1] if states[0][4] else [])
for s in starts: D[0, s] = cost(states[s][0], 0)
for t in range(1, n):
    cs = {c: cost(c, t) for c in ('sil','V','N','F','S')}
    for s in range(S):
        best, bj = INF, -1
        for j in pred[s]:
            if D[t-1, j] < best: best, bj = D[t-1, j], j
        if bj >= 0:
            c0 = cs[states[s][0]]; wi = states[s][1]
            if ANC and states[s][2] >= 0:
                a, b = ANC[wi][1] - 0.15, ANC[wi][2] + 0.18
                tt = t * H
                if tt < a or tt > b: c0 += 3
            D[t, s] = best + c0; B[t, s] = bj
end = S - 1 if D[n-1, S-1] <= D[n-1, S-2] else S - 2
path = [end]
for t in range(n-1, 0, -1): path.append(B[t, path[-1]])
path = path[::-1]
out = []; ph_t = {}
for t, s in enumerate(path):
    c, wi, pi, _, _ = states[s]
    if pi >= 0: ph_t.setdefault((wi, pi), [t, t]); ph_t[(wi, pi)][1] = t
for wi, (wd, ph) in enumerate(words):
    ps = ph.split(); seg = [[p, round(ph_t[(wi, i)][0]*H, 3), round((ph_t[(wi, i)][1]+1)*H, 3)] for i, p in enumerate(ps)]
    out.append({'word': wd, 'start': seg[0][1], 'end': seg[-1][2], 'ph': seg})
json.dump({'words': out, 'dur': round(len(x)/sr, 3)}, open(outf, 'w'), ensure_ascii=False, indent=0)
for o in out: print(f"{o['word']:10s} {o['start']:.2f}-{o['end']:.2f}  " + ' '.join(f"{p}@{a:.2f}" for p, a, b in o['ph']))
