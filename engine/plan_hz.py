# Drehbuch: Ich bewerte jede Hz-Zahl beim Monitor (Lohnt sich + Noten)
import json, sys
D = sys.argv[1]
A = json.load(open(f'{D}/align.json')); W = A['words']; S = [w['start'] for w in W]
r = lambda x: round(x, 3)
K = lambda i: S[i] - .12
END = A['dur'] + 1
ITEMS = {k: k for k in ['hzall', 'hz60', 'hz144', 'hz240', 'hzcon', 'hz360', 'hz500', 'hzfazit']}
CTA = [S[87]-.1, S[93]-.15]
STATES = [
 (S[0]-.06, {'hzall': (540, 930, 1.0)}),
 (K(11), {'hz60': (540, 950, 1.0)}),
 (K(28), {'hz144': (540, 950, 1.0)}),
 (K(47), {'hz240': (540, 950, 1.0)}),
 (K(69), {'hzcon': (540, 930, 1.0)}),
 (K(93), {'hz360': (540, 950, 1.0)}),
 (K(113), {'hz500': (540, 950, 1.0)}),
 (K(132), {'hzfazit': (540, 920, 1.05)}),
]
PUL = [['hzall', S[3]], ['hz144', S[36]], ['hz240', S[50]], ['hzcon', S[86]], ['hz360', S[105]], ['hzfazit', S[143]]]
JIT = [['hz60', S[18], S[18]+.5]]
pop = lambda id, t, k=1.2: [id, 'sc', [[t-.3, 0], [t-.05, 0], [t+.12, k], [t+.28, 1]], [0, 0]]
slide = lambda id, a, b: [id, 'tx', [[a, -60], [b, 0]], [0]]
ANIM = [
 pop('hzall_m', S[10], 1.3),
 pop('hz60_p', S[18], 1.25), slide('hz144_s', K(28), S[36]), slide('hz240_s', K(47), S[50]),
 pop('hz144_p', S[42]), pop('hz240_p', S[58]), pop('hzcon_s', S[79], 1.25), pop('hz360_p', S[101]), pop('hz500_p', S[124]), pop('hzfazit_b', S[143]),
]
RED, GRN, ORA = '#e5312f', '#2fb34a', '#ff8a00'
RATE = [['r60', '3/10', RED, S[25], K(28)], ['r144', '9/10', GRN, S[44], K(47)], ['r240', '8/10', GRN, S[66], K(69)], ['r360', '4/10', ORA, S[110], K(113)], ['r500', '2/10', RED, S[129], K(132)]]
TAGS = [
 ['t60', '144 HZ KOSTET KAUM MEHR', '#2f7bff', '#fff', 540, 300, -3, S[21], S[25]],
 ['t144', 'GRÖSSTER SPRUNG', GRN, '#fff', 540, 300, 3, S[31], S[42]],
 ['t240', 'TOP FÜR SHOOTER', '#2f7bff', '#fff', 540, 300, -3, S[60], S[66]],
 ['t360', 'MERKEN NUR PROFIS', ORA, '#fff', 540, 300, 3, S[105], S[110]],
 ['t500', 'NUR FÜR E-SPORT', RED, '#fff', 540, 300, -3, S[118], S[129]],
]
HEADS = [['h0', 'HZ BEWERTET', '#2f7bff', S[0], K(11)], ['h1', 'PS5 & XBOX', RED, S[73], CTA[0]], ['h2', "SO MACHST DU'S", GRN, S[132], END]]
POSE = [[0, 'oben'], [S[10], 'geld'], [S[11], 'denken'], [S[18], 'runter'], [S[21], 'skeptisch'], [S[25], 'zucken'], [S[28], 'wow'], [S[36], 'lachen'], [S[42], 'daumen'],
 [S[47], 'cool'], [S[58], 'geld'], [S[62], 'oben'], [S[66], 'daumen'], [S[69], 'was'], [S[79], 'schock'], [S[87], 'cool'], [S[93], 'denken'], [S[101], 'schock'],
 [S[105], 'skeptisch'], [S[113], 'kratzen'], [S[124], 'lachen'], [S[129], 'runter'], [S[132], 'oben'], [S[140], 'daumen']]
POSE = [[r(max(0, t-.04)), p] for t, p in POSE]
PUNCH = [S[0], S[10], S[11], S[25], S[28], S[44], S[47], S[66], S[69], S[79], S[93], S[110], S[113], S[129], S[132]]
SLOWZ = [[S[4], S[9]]]
SHAKE = [S[10], S[79]]
DISP = {3: 'HERTZ', 11: '60 HZ', 12: '', 21: '144 HZ', 28: '144 HZ', 29: '', 47: '240 HZ', 48: '', 93: '360 HZ', 94: '', 113: '500 HZ', 114: '', 79: '120 HZ', 80: '',
  137: '120 HZ', 138: '', 143: '144', 145: '240', 42: '80 €', 43: '', 58: '105 €', 59: '', 101: '600 €', 102: '', 25: '3/10', 26: '', 27: '', 44: '9/10', 45: '', 46: '',
  66: '8/10', 67: '', 68: '', 110: '4/10', 111: '', 112: '', 129: '2/10', 130: '', 131: '', 124: '500', 73: 'PS5'}
KEY = [10, 11, 18, 21, 25, 28, 36, 42, 44, 47, 58, 62, 66, 73, 75, 79, 87, 93, 101, 109, 110, 113, 118, 124, 129, 137, 143, 145]
SFX = [('g_cash', S[10], .3), ('swish', K(11), .3), ('zap', S[18], .22), ('stamp', S[25], .3), ('swish', K(28), .3), ('whoosh', S[36], .2), ('g_cash', S[42], .3), ('stamp', S[44], .3),
 ('swish', K(47), .3), ('g_cash', S[58], .3), ('stamp', S[66], .3), ('swish', K(69), .3), ('hit', S[79], .25), ('pop', CTA[0]+.05, .45), ('swish', CTA[1], .3),
 ('swish', K(93), .3), ('g_cash', S[101], .3), ('stamp', S[110], .3), ('swish', K(113), .3), ('drip', S[124], .3), ('stamp', S[129], .3),
 ('swish', K(132), .3), ('ding', S[140], .3), ('click', S[143], .4)]
TR = [('swish', .3), ('whoosh', .2), ('swish2', .28), ('slide', .16), ('swish3', .3), ('blubb2', .3), ('blubb4', .3)]
CL = [('click', .45), ('key', .4), ('click2', .4), ('key2', .4), ('click3', .45)]
ti = ci = 0; out = []
for k, t, v in sorted(SFX, key=lambda x: x[1]):
    if k == 'swish': k, v = TR[ti % len(TR)]; ti += 1
    elif k == 'click': k, v = CL[ci % len(CL)]; ci += 1
    out.append((k, t, v))
SFX = out
json.dump(dict(dur=A['dur'], words=[[w['word'], w['start'], w['end']] for w in W], ITEMS=ITEMS, STATES=[[r(t), {k: list(v) for k, v in st.items()}] for t, st in STATES],
  PUL=[[k, r(t)] for k, t in PUL], JIT=[[k, r(a), r(b)] for k, a, b in JIT], ANIM=[[a[0], a[1], [[r(t), v] for t, v in a[2]]] + a[3:] for a in ANIM],
  TAGS=[t[:7]+[r(t[7]), r(t[8])] for t in TAGS], RATE=[t[:3]+[r(t[3]), r(t[4])] for t in RATE], ICONS=[], HEADS=[h[:3]+[r(h[3]), r(h[4])] for h in HEADS], QB=[], QB_END=0,
  POSE=POSE, PUNCH=[r(x) for x in PUNCH], SLOWZ=[[r(a), r(b)] for a, b in SLOWZ], SHAKE=[r(x) for x in SHAKE],
  DISP={str(k): v for k, v in DISP.items()}, KEY=KEY, SFX=[[k, r(t), v] for k, t, v in SFX], CTA=[r(x) for x in CTA]), open(f'{D}/plan.json', 'w'), ensure_ascii=False)
print('Plan Hz ok,', len(STATES), 'Bilder, CTA', [r(x) for x in CTA])
