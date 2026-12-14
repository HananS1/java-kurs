# Drehbuch: GTA 6 ohne Konsole? Mythos oder Wahrheit (Cloud Gaming)
import json, sys
D = sys.argv[1]
A = json.load(open(f'{D}/align.json')); W = A['words']; S = [w['start'] for w in W]
r = lambda x: round(x, 3)
K = lambda i: S[i] - .12
END = A['dur'] + 1
ITEMS = {k: k for k in ['cvs', 'cnocon', 'ctv', 'cpay', 'cxone', 'cwifi', 'cfazit']}
CTA = [S[62]-.1, S[76]+.2]
STATES = [
 (S[0]-.06, {'cvs': (540, 930, 1.0)}),
 (K(10), {'cnocon': (540, 920, 1.0)}),
 (K(20), {'ctv': (540, 940, 1.0)}),
 (K(34), {'cpay': (540, 930, 1.0)}),
 (K(77), {'cxone': (540, 930, 1.0)}),
 (K(100), {'cwifi': (540, 940, 1.0)}),
 (K(122), {'cfazit': (540, 920, 1.05)}),
]
PUL = [['cvs', S[3]], ['ctv', S[30]], ['cxone', S[92]], ['cfazit', S[129]]]
JIT = [['cwifi', S[110], S[110]+.5]]
pop = lambda id, t, k=1.2: [id, 'sc', [[t-.3, 0], [t-.05, 0], [t+.12, k], [t+.28, 1]], [0, 0]]
ANIM = [
 pop('cvs_q', S[3], 1.3),
 ['cnocon_x', 'op', [[K(10), 0], [S[18]-.05, 0], [S[18]+.12, 1]]],
 pop('ctv_cl', S[24], 1.25),
 pop('cpay_a', S[45]), pop('cpay_b', S[56]),
 pop('cxone_sw', S[97], 1.25),
 ['cwifi_px', 'op', [[K(100), 0], [S[110]-.05, 0], [S[110]+.1, 1]]],
 pop('cwifi_cb', S[121], 1.25),
 pop('cfazit_t', S[132], 1.25),
]
RED, GRN = '#e5312f', '#2fb34a'
RATE = [['r1', 'MYTHOS', RED, S[19], S[30]], ['r2', 'WAHRHEIT', GRN, S[40], S[47]], ['r3', 'MYTHOS', RED, S[85], S[97]], ['r4', 'WAHRHEIT', GRN, S[106], S[117]]]
TAGS = [
 ['t1', 'ÜBER DIE XBOX-APP', '#107c10', '#fff', 540, 300, -3, S[30], K(34)],
 ['t2', 'SPIEL + SPIELZEIT', RED, '#fff', 540, 300, 3, S[47], CTA[0]],
 ['t3', 'KAUM SPÜRBAR', GRN, '#fff', 540, 300, -3, S[98], K(100)],
 ['t4', 'AM BESTEN PER KABEL', '#2f7bff', '#fff', 540, 300, 3, S[118], K(122)],
]
HEADS = [['h0', 'OHNE KONSOLE?', '#9168c0', S[0], K(10)], ['h1', 'NUMMER 1', '#2f7bff', S[10], S[19]], ['h2', 'NUMMER 2', '#2f7bff', S[34], S[40]],
 ['h3', 'NUMMER 3', '#2f7bff', S[77], S[85]], ['h4', 'NUMMER 4', '#2f7bff', S[100], S[106]], ['h5', "SO MACHST DU'S", GRN, S[122], END]]
POSE = [[0, 'wow'], [S[4], 'oben'], [S[10], 'skeptisch'], [S[19], 'lachen'], [S[20], 'oben'], [S[30], 'daumen'], [S[34], 'denken'], [S[40], 'zucken'], [S[45], 'geld'],
 [S[56], 'denken'], [S[62], 'was'], [S[71], 'cool'], [S[77], 'skeptisch'], [S[85], 'lachen'], [S[92], 'oben'], [S[100], 'denken'], [S[106], 'runter'], [S[110], 'schock'],
 [S[117], 'daumen'], [S[122], 'oben'], [S[129], 'cool'], [S[132], 'daumen']]
POSE = [[r(max(0, t-.04)), p] for t, p in POSE]
PUNCH = [S[0], S[3], S[10], S[19], S[34], S[40], S[45], S[77], S[85], S[100], S[106], S[122]]
SLOWZ = [[S[4], S[9]]]
SHAKE = [S[19], S[110]]
DISP = {1: '6', 7: '4', 11: '1', 35: '2', 78: '3', 101: '4', 13: 'PS5', 23: '2021', 45: '80 €', 46: '', 60: '3,49 €', 61: '', 135: '3,49 €', 136: '', 21: 'SAMSUNG', 129: 'SAMSUNG',
  97: '1/100', 98: 'SEKUNDE', 30: 'XBOX-APP', 27: '6', 66: '6', 56: '10', 132: '10'}
KEY = [0, 1, 3, 9, 15, 19, 21, 23, 30, 39, 40, 45, 52, 60, 71, 85, 92, 97, 105, 106, 109, 121, 129, 133, 135]
SFX = [('pop', S[3], .35), ('swish', K(10), .3), ('scratch', S[18], .3), ('stamp', S[19], .3), ('swish', K(20), .3), ('blip', K(20)+.25, .3), ('whoosh', S[24], .2),
 ('swish', K(34), .3), ('stamp', S[40], .3), ('g_cash', S[45], .3), ('tick', S[56], .35), ('pop', CTA[0]+.05, .45), ('swish', CTA[1], .3),
 ('swish', K(77), .3), ('clack', K(77)+.25, .3), ('stamp', S[85], .3), ('tick', S[97], .35), ('swish', K(100), .3), ('stamp', S[106], .3), ('zap', S[110], .22),
 ('click', S[121], .4), ('swish', K(122), .3), ('pop2', S[132], .35), ('ding', S[140], .3)]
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
print('Plan Cloud ok,', len(STATES), 'Bilder, CTA', [r(x) for x in CTA])
