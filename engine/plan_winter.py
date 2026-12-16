# Drehbuch: 5 Fehler beim Eincremen im Winter (X Fehler) – erstes Pflege-Video
import json, sys
D = sys.argv[1]
A = json.load(open(f'{D}/align.json')); W = A['words']; S = [w['start'] for w in W]
r = lambda x: round(x, 3)
K = lambda i: S[i] - .12
END = A['dur'] + 1
ITEMS = {k: k for k in ['wdry', 'whot', 'wfat', 'wluke', 'wwet', 'wrich', 'wlips', 'wsun', 'wfazit']}
CTA = [S[75]-.1, S[83]+.25]
STATES = [
 (S[0]-.06, {'wdry': (540, 940, 1.0)}),
 (K(11), {'whot': (540, 940, 1.0)}),
 (K(16), {'wfat': (540, 920, 1.05)}),
 (K(24), {'wluke': (540, 940, 1.0)}),
 (K(36), {'wwet': (540, 930, 1.0)}),
 (K(60), {'wrich': (540, 930, 1.0)}),
 (K(84), {'wlips': (540, 930, 1.0)}),
 (K(102), {'wsun': (540, 940, 1.0)}),
 (K(117), {'wfazit': (540, 930, 1.0)}),
]
PUL = [['wdry', S[10]], ['wfat', S[20]], ['wluke', S[25]], ['wrich', S[73]], ['wlips', S[96]], ['wsun', S[112]]]
JIT = [['wdry', S[4], S[4]+.4]]
pop = lambda id, t, k=1.2: [id, 'sc', [[t-.3, 0], [t-.05, 0], [t+.12, k], [t+.28, 1]], [0, 0]]
op = lambda id, a, t: [id, 'op', [[a, 0], [t-.05, 0], [t+.15, 1]]]
ANIM = [
 op('wdry_c', S[0], S[4]),
 ['whot_t', 'sc', [[K(11), 1]], [0, 0]], op('whot_s', K(11), S[14]),
 ['wfat_f', 'ty', [[K(16), 0], [S[18], 0], [S[21]+.2, -120]], [0]],
 pop('wluke_c', S[33], 1.25),
 pop('wwet_t', S[45]), pop('wwet_x', S[58], 1.25),
 pop('wrich_j', S[73], 1.25),
 ['wlips_z', 'ty', [[K(84), -40], [S[86], -40], [S[87], 0]], [0]], pop('wlips_d', S[96], 1.25),
 op('wsun_uv', K(102), S[110]),
] + [pop(f'wfazit_{i}', S[j], 1.2) for i, j in enumerate([121, 123, 125, 128])]
RED, GRN = '#e5312f', '#2fb34a'
RATE = []
TAGS = [
 ['t1', 'HEISSES WASSER LÖST FETT', RED, '#fff', 540, 300, -3, S[16], K(24)],
 ['t1b', 'LAUWARM + KURZ', GRN, '#fff', 540, 300, 3, S[25], K(36)],
 ['t2', 'DIREKT NACH DEM DUSCHEN', GRN, '#fff', 540, 300, -3, S[48], K(60)],
 ['t3', 'WINTER = FETTREICHER', '#ff8a00', '#fff', 540, 300, 3, S[67], CTA[0]],
 ['t4', 'SPEICHEL TROCKNET AUS', RED, '#fff', 540, 300, -3, S[93], K(102)],
 ['t5', 'SCHNEE WIRFT UV ZURÜCK', '#9168c0', '#fff', 540, 300, 3, S[112], K(117)],
]
HEADS = [['h0', 'WINTERHAUT', '#2f7bff', S[0], K(11)], ['h1', 'FEHLER 1', RED, S[11], S[16]], ['h2', 'FEHLER 2', RED, S[36], S[48]], ['h3', 'FEHLER 3', RED, S[60], S[67]],
 ['h4', 'FEHLER 4', RED, S[84], S[93]], ['h5', 'FEHLER 5', RED, S[102], S[112]], ['h6', "SO MACHST DU'S", GRN, S[117], END]]
POSE = [[0, 'schock'], [S[2], 'oben'], [S[11], 'denken'], [S[13], 'schock'], [S[20], 'runter'], [S[24], 'daumen'], [S[36], 'skeptisch'], [S[45], 'oben'],
 [S[60], 'denken'], [S[67], 'daumen'], [S[75], 'cool'], [S[84], 'was'], [S[93], 'runter'], [S[102], 'skeptisch'], [S[106], 'oben'], [S[112], 'schock'], [S[117], 'oben'], [S[125], 'daumen']]
POSE = [[r(max(0, t-.04)), p] for t, p in POSE]
PUNCH = [S[0], S[2], S[11], S[24], S[36], S[60], S[84], S[102], S[117]]
SLOWZ = [[S[4], S[9]]]
SHAKE = [S[14], S[87]]
DISP = {2: '5', 12: '1', 37: '2', 61: '3', 85: '4', 103: '5', 27: '32 °C', 28: '', 29: '37 °C', 30: '', 110: 'UV', 80: 'PFLEGE-TIPPS'}
KEY = [3, 4, 9, 14, 20, 25, 27, 29, 39, 51, 58, 64, 73, 82, 86, 87, 95, 105, 110, 112, 121, 123, 125, 128]
SFX = [('scratch', S[4], .25), ('swish', K(11), .3), ('g_splash', K(11)+.2, .25), ('sizzle', S[14], .2), ('swish', K(16), .3), ('drip', S[21], .3),
 ('swish', K(24), .3), ('tick', S[33], .35), ('swish', K(36), .3), ('pop', S[45], .35), ('drip', S[58], .3), ('swish', K(60), .3), ('pop2', S[73], .35),
 ('pop', CTA[0]+.05, .45), ('swish', CTA[1], .3), ('swish', K(84), .3), ('blip', S[87], .3), ('drip', S[96], .3), ('swish', K(102), .3), ('zap', S[110], .2),
 ('swish', K(117), .3), ('click', S[121], .4), ('click', S[123], .4), ('click', S[125], .4), ('ding', S[128], .3)]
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
  DISP={str(k): v for k, v in DISP.items()}, KEY=KEY, SFX=[[k, r(t), v] for k, t, v in SFX], CTA=[r(x) for x in CTA], CTA_TXT='Pflege'), open(f'{D}/plan.json', 'w'), ensure_ascii=False)
print('Plan Winter ok,', len(STATES), 'Bilder, CTA', [r(x) for x in CTA])
