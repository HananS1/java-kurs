# Drehbuch v2: bei jedem Satz ein neues Bild (wie beim Konkurrenten, ca. alle 2 s).
import json, sys
D = sys.argv[1]
A = json.load(open(f'{D}/align.json')); W = A['words']; S = [w['start'] for w in W]
r = lambda x: round(x, 3)
ITEMS = {'xs': 'xs', 'xx': 'xx', 'ps': 'ps', 'pp': 'pp', 'gta': 'gta', 'gauge': 'gauge', 'bars': 'bars', 'warn': 'warn', 'tvpix': 'tvpix', 'chartdrop': 'chartdrop',
 'speaker': 'speaker', 'tvhd': 'tvhd', 'car': 'car', 'chartps': 'chartps', 'eq': 'eq', 'chartflat': 'chartflat', 'tv120': 'tvhd', 'money': 'money', 'follow': 'follow'}
three = {'xs': (195, 820, .8), 'xx': (540, 820, .8), 'ps': (885, 820, .8)}
low = {'xs': (230, 900, .62), 'xx': (540, 900, .62), 'ps': (850, 900, .62)}
STATES = [
 (S[0]-.06, {'xs': (540, 820, 1.05)}),
 (S[3]+.02, {'xs': (300, 820, .95), 'xx': (780, 820, .95)}),
 (S[6]+.02, three),
 (S[7], low),
 (S[11]-.06, {**low, 'gta': (540, 470, .75)}),
 (S[14], three),
 (S[30], {'gauge': (540, 860, 1.3)}),                                   # Erstmal: max 30 FPS
 (S[42], {'xs': (540, 870, 1.15)}),                                     # Starten wir mit der Series S
 (S[50], {'bars': (560, 860, 1.15)}),                                   # die günstigste
 (S[52], {'xs': (380, 880, 1.05), 'warn': (800, 860, .95)}),           # aber hier ist die Falle
 (S[57], {'tvpix': (610, 880, 1.15), 'xs': (165, 890, .5)}),           # 720p
 (S[63], {'chartdrop': (540, 880, 1.2)}),                               # 25 / 20 FPS
 (S[74], {'speaker': (540, 850, 1.4)}),                                 # Tonaussetzer
 (S[80], {'xs': (540, 880, 1.1)}),                                      # 4/10
 (S[83]-.04, {'ps': (190, 900, .7), 'tvhd': (640, 880, 1.05)}),         # PS5 1440p
 (S[90], {'tvhd': (540, 880, 1.32)}),                                   # sieht stark aus
 (S[94], {'car': (540, 780, 1.35)}),                                    # schnelle Autofahrten
 (S[99], {}),                                                           # Explosionen (BOOM-Icon)
 (S[101], {'ps': (300, 900, .82), 'chartps': (730, 880, .8)}),          # ruckelt öfter
 (S[104], {'ps': (540, 900, .95)}),                                     # 8/10
 (S[107]-.04, {'xx': (240, 890, .85), 'eq': (540, 760, 1.0), 'ps': (840, 900, .78)}),  # fast gleich
 (S[114], {'chartflat': (540, 880, 1.2)}),                              # stabiler
 (S[117], {'tv120': (600, 880, 1.15), 'xx': (170, 890, .55)}),          # 120 Hz + VRR
 (S[130], {'xx': (540, 890, 1.05)}),                                    # 9/10 + Tipp
 (S[140], {'money': (540, 820, 1.35)}),                                 # Geld egal
 (S[145], {'pp': (540, 900, .9)}),                                      # PS5 Pro
 (S[153], {'follow': (540, 740, 1.3)}),                                # Folg mir
]
PUL = [['xs', S[2]], ['xx', S[4]], ['ps', S[6]], ['gta', S[11]], ['gta', S[12]], ['xs', S[47]], ['ps', S[84]], ['xx', S[109]], ['ps', S[109]+.25], ['xx', S[138]], ['pp', S[147]], ['money', S[142]]]
JIT = [['ps', S[101], S[101]+.7], ['xs', S[56], S[56]+.4], ['tvpix', S[61], S[61]+.35]]
G = 'gauge_n'; cy = -70
ANIM = [
 [G, 'rot', [[S[30]+.2, -90], [S[35]-.1, -88], [S[35]+.35, 2], [S[35]+.5, 0], [S[37], 0], [S[38], 48], [S[39]+.05, 52], [S[40], -2], [S[40]+.15, 0]], [0, cy]],
 ['bars_b0', 'dash', [[S[50]+.15, 0], [S[50]+.55, 100]]], ['bars_b1', 'dash', [[S[50]+.25, 0], [S[50]+.75, 100]]], ['bars_b2', 'dash', [[S[50]+.35, 0], [S[50]+.85, 100]]],
 ['chartdrop_p', 'dash', [[S[63]+.15, 0], [S[73]+.2, 100]]],
 ['speaker_w0', 'op', [[S[74], 1], [S[76], 1], [S[76]+.08, 0], [S[77], 0], [S[77]+.05, 1], [S[78]-.1, 1], [S[78], 0]]],
 ['speaker_w1', 'op', [[S[74], 1], [S[75], 1], [S[75]+.08, 0], [S[76]+.1, 0], [S[76]+.15, 1], [S[78]-.1, 1], [S[78], 0]]],
 ['speaker_w2', 'op', [[S[74], 1], [S[75]+.2, 1], [S[75]+.25, 0], [S[77], 0], [S[77]+.05, 1], [S[78]-.1, 1], [S[78], 0]]],
 ['speaker_x', 'sc', [[S[78], 0], [S[78]+.18, 1.15], [S[78]+.28, 1]], [90, -130]],
 ['tvhd_sp', 'op', [[S[91], 0], [S[92], 1], [S[93], .6], [S[93]+.2, 1]]],
 ['chartps_p', 'dash', [[S[101]+.1, 0], [S[103]+.3, 100]]],
 ['chartflat_p', 'dash', [[S[114]+.1, 0], [S[116]+.4, 100]]],
 ['follow_h', 'sc', [[S[153]+.2, 1], [S[154], .85], [S[154]+.12, 1], [S[156], .85], [S[156]+.12, 1]], [120, 20]],
 ['follow_btn', 'sc', [[S[154], 1], [S[154]+.06, .9], [S[154]+.2, 1], [S[156], 1], [S[156]+.06, .9], [S[156]+.2, 1]], [0, 0]],
]
X = 99
TAGS = [
 ['t30', '30 FPS MAX', '#ffd60a', '#111', 540, 250, -4, S[35], S[42]],
 ['tgun', '€ GÜNSTIG', '#2fb34a', '#fff', 800, 300, 6, S[51], S[52]],
 ['t720', '720P', '#e5312f', '#fff', 610, 330, -4, S[61], S[63]],
 ['t25', '25 FPS', '#ff8a00', '#fff', 300, 330, -6, S[67], S[74]],
 ['t20', '20 FPS', '#e5312f', '#fff', 780, 330, 5, S[73], S[74]],
 ['t1440', '1440P', '#2fb34a', '#fff', 640, 330, 5, S[87], S[90]],
 ['trk', 'RUCKLER', '#e5312f', '#fff', 730, 340, -5, S[101], S[104]],
 ['tstab', 'STABIL ✓', '#2fb34a', '#fff', 540, 330, 4, S[116], S[117]],
 ['t120', '120 HZ', '#2f7bff', '#fff', 300, 330, -5, S[120], S[130]],
 ['tvrr', 'VRR', '#2f7bff', '#fff', 820, 330, 4, S[124], S[130]],
 ['ttip', 'MEIN TIPP', '#ffd60a', '#111', 840, 470, -3, S[133], S[140]],
 ['tgeld', 'GELD EGAL?', '#2fb34a', '#fff', 540, 300, -4, S[142], S[145]],
 ['tpro', 'AM STABILSTEN', '#a98ad8', '#fff', 540, 230, 3, S[148], S[153]],
]
RATE = [['r4', '4/10', '#e5312f', S[80], S[83]], ['r8', '8/10', '#ff8a00', S[104], S[107]], ['r9', '9/10', '#2fb34a', S[130], S[133]]]
ICONS = [['iboom', 'boom', 540, 600, S[99], S[101], 2.2], ['icrown', 'crown', 540, 250, S[133]+.15, S[140]]]
HEADS = [['hd2', 'FALLE?', '#e5312f', S[21], S[22]], ['hd3', 'FALLE!', '#e5312f', S[56], S[57]], ['hd4', 'STARK!', '#2fb34a', S[92], S[94]], ['hd5', 'FAST GLEICH', '#2f7bff', S[111], S[114]], ['hd6', 'TON?', '#a98ad8', S[78], S[80]]]
QB = [[S[27], 195], [S[27]+.13, 540], [S[27]+.26, 885]]; QB_END = S[30]
POSE = [[0,'oben'],[S[7],'denken'],[S[14],'duda'],[S[21],'schock'],[S[22],'daumen'],[S[30],'oben'],[S[37],'zucken'],[S[42],'denken'],[S[50],'geld'],[S[56],'schock'],
 [S[58],'runter'],[S[63],'denken'],[S[73],'schock'],[S[74],'denken'],[S[78],'zucken'],[S[80],'runter'],[S[83],'oben'],[S[90],'daumen'],[S[94],'denken'],[S[99],'schock'],[S[101],'zucken'],
 [S[104],'runter'],[S[107],'oben'],[S[114],'daumen'],[S[117],'denken'],[S[125],'cool'],[S[130],'lachen'],[S[133],'cool'],[S[140],'geld'],[S[145],'daumen'],[S[153],'duda']]
POSE = [[r(max(0, t-.04)), p] for t, p in POSE]
PUNCH = [S[7], S[30], S[42], S[57], S[83], S[94], S[107], S[133], S[140], S[153]]
SLOWZ = [[S[14], S[22]]]
SHAKE = [S[21], S[56], S[99]]
DISP = {61: '720P', 62: '', 67: '25', 73: '20', 35: '30', 87: '1440P', 88: '', 120: '120', 80: '4/10', 104: '8/10', 130: '9/10', 82: '', 106: '', 132: '', 81: '', 105: '', 131: ''}
KEY = [2,4,6,11,12,21,29,35,36,47,51,56,61,67,73,78,80,84,87,92,97,100,101,104,109,116,120,124,130,138,142,146,147,152,153]
# Sounds: sanft, abwechselnd, nur bei etwa der Hälfte der Wechsel
SFX = [('swish',S[0]-.1,.35),('click',S[3]+.03,.45),('blubb',S[6]+.04,.55),('swish',S[11]-.1,.3),('clack',S[12],.18),('hit',S[21],.28),
 ('blubb',S[27],.5),('blubb2',S[27]+.13,.5),('blubb3',S[27]+.26,.5),('swish',S[30]-.05,.3),('click',S[35],.4),('blubb',S[38],.35),('swish',S[42]-.05,.3),
 ('blubb2',S[50]+.15,.4),('hit',S[56],.25),('click',S[61],.45),('swish',S[63]-.05,.25),('blubb3',S[73],.4),('click',S[78],.5),('clack',S[80],.3),
 ('swish',S[83]-.08,.3),('blubb',S[92],.4),('swish',S[94]-.05,.45),('hit',S[99],.2),('clack',S[104],.3),('swish',S[107]-.08,.3),('click',S[116],.45),
 ('blubb2',S[120],.4),('clack',S[130],.3),('blubb3',S[133]+.15,.5),('click',S[142],.4),('swish',S[145]-.05,.3),('click',S[154],.5),('click',S[156],.5)]
json.dump(dict(dur=A['dur'], words=[[w['word'], w['start'], w['end']] for w in W], ITEMS=ITEMS, STATES=[[r(t), {k: list(v) for k, v in st.items()}] for t, st in STATES],
  PUL=[[k, r(t)] for k, t in PUL], JIT=[[k, r(a), r(b)] for k, a, b in JIT], ANIM=[[a[0], a[1], [[r(t), v] for t, v in a[2]]] + a[3:] for a in ANIM],
  TAGS=[t[:7]+[r(t[7]), r(t[8])] for t in TAGS], RATE=[[a,b,c,r(d),r(e)] for a,b,c,d,e in RATE],
  ICONS=[i[:4]+[r(i[4]), r(i[5])]+i[6:] for i in ICONS], HEADS=[h[:3]+[r(h[3]), r(h[4])] for h in HEADS], QB=[[r(t), x] for t, x in QB], QB_END=r(QB_END),
  POSE=POSE, PUNCH=[r(x) for x in PUNCH], SLOWZ=[[r(a), r(b)] for a, b in SLOWZ], SHAKE=[r(x) for x in SHAKE], DISP={str(k): v for k, v in DISP.items()}, KEY=KEY,
  SFX=[[k, r(t), v] for k, t, v in SFX]), open(f'{D}/plan.json', 'w'), ensure_ascii=False)
print('Plan v2 ok,', len(STATES), 'Bilder')
