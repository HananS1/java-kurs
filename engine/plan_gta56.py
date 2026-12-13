# Drehbuch: GTA 5 vs GTA 6 (Format A vs B, Runden mit Punktestand)
import json, sys
D = sys.argv[1]
A = json.load(open(f'{D}/align.json')); W = A['words']; S = [w['start'] for w in W]
r = lambda x: round(x, 3)
K = lambda i: S[i] - .12
ITEMS = {k: k for k in ['gvs', 'tvpix', 'tvhd', 'gstory', 'gmap', 'g6', 'gauge', 'gfps', 'g5', 'gprice', 'gpc', 'xx', 'gonline', 'gscore', 'gfriends']}
ITEMS.update({'g6b': 'g6', 'g5b': 'g5', 'g5c': 'g5', 'gpc2': 'gpc', 'gonline2': 'gonline', 'gstory2': 'gstory'})
CTA = [S[107]-.1, S[116]+.2]
STATES = [
 (S[0]-.06, {'gvs': (540, 960, 1.05)}),
 (K(13), {'tvpix': (300, 920, .72), 'tvhd': (790, 920, .72)}),   # Runde 1 Grafik
 (K(16), {'tvhd': (540, 900, 1.15)}),                            # wie ein Film
 (K(24), {'tvpix': (540, 900, 1.15)}),                           # 13 Jahre alt
 (K(31), {'gstory': (540, 920, 1.0)}),                           # Punkt GTA 6
 (K(35), {'gmap': (570, 940, 1.12)}),                             # Runde 2 Map
 (K(46), {'g6': (540, 900, 1.1)}),                               # wieder GTA 6
 (K(49), {'gauge': (540, 880, 1.35)}),                           # Runde 3 FPS
 (K(61), {'gfps': (540, 880, 1.05)}),                            # 30 vs 60
 (K(68), {'g5': (540, 900, 1.1)}),                               # Punkt GTA 5
 (K(72), {'gprice': (540, 900, 1.05)}),                          # Runde 4 Preis
 (K(89), {'g5b': (540, 900, 1.1)}),                              # wieder GTA 5
 (K(92), {'gpc': (540, 880, 1.0)}),                              # Runde 5 PC
 (K(99), {'xx': (540, 900, 1.0)}),                               # nur Konsole
 (K(102), {'gpc2': (540, 880, 1.0)}),                            # kein PC-Termin
 (K(117), {'g5c': (540, 900, 1.1)}),                             # Punkt GTA 5
 (K(121), {'gonline': (540, 900, 1.0)}),                         # Runde 6 Online
 (K(124), {'g6b': (540, 900, 1.1)}),                             # GTA 6 ohne Online
 (K(129), {'gonline2': (540, 900, 1.0)}),                        # GTA Online seit Jahren
 (K(134), {'gscore': (540, 900, 1.2)}),                          # 4 zu 2
 (K(142), {'gstory2': (540, 920, 1.0)}),                         # Story + Grafik -> GTA 6
 (K(153), {'gfriends': (540, 900, 1.0)}),                        # PC / online -> GTA 5
]
PUL = [['gvs', S[3]], ['tvhd', S[23]], ['gstory', S[33]], ['g6', S[47]], ['g5', S[70]], ['g5b', S[90]], ['g5c', S[119]], ['gscore', S[137]], ['gstory2', S[151]], ['gfriends', S[164]]]
JIT = [['gpc2', S[105], S[106]+.4], ['g6b', S[127], S[128]+.4]]
ANIM = [
 ['gvs_v', 'sc', [[S[0], 0], [S[3]-.05, 0], [S[3]+.15, 1.25], [S[3]+.3, 1]], [0, 0]],
 ['tvhd_sp', 'op', [[K(16), 0], [S[18], 0], [S[18]+.15, 1], [S[23]+.4, 1]]],
 ['gstory_c', 'ty', [[K(31)+.1, -160], [K(31)+.4, 0], [S[34], 0], [S[34]+.12, -20], [S[34]+.25, 0]], [0]],
 ['gmap_big', 'sc', [[K(35), .5], [S[43]-.05, .5], [S[43]+.35, 1.08], [S[43]+.5, 1]], [0, -110]],
 ['gauge_n', 'rot', [[K(49), -90], [S[59]-.1, -88], [S[59]+.4, 6], [S[59]+.55, -3], [S[59]+.7, 0]], [0, -70]],
 ['gfps_a', 'sc', [[K(61), 1]], [0, 0]],
 ['gfps_b', 'sc', [[K(61), 0], [S[67]-.05, 0], [S[67]+.15, 1.2], [S[67]+.3, 1]], [0, 0]],
 ['gprice_a', 'sc', [[K(72), 0], [S[78]-.05, 0], [S[78]+.15, 1.2], [S[78]+.3, 1]], [0, 0]],
 ['gprice_b', 'sc', [[K(72), 0], [S[87]-.05, 0], [S[87]+.15, 1.2], [S[87]+.3, 1]], [0, 0]],
 ['gpc_q', 'sc', [[K(92), 0], [S[94], 0], [S[94]+.15, 1.25], [S[94]+.3, 1]], [0, 0]],
 ['gpc2_q', 'sc', [[K(102), 1]] + sum([[[S[104]+j*.45, 1], [S[104]+j*.45+.1, 1.2], [S[104]+j*.45+.3, 1]] for j in range(3)], []), [0, 0]],
 ['gonline_pl', 'op', [[K(121), 0], [S[123]-.05, 0], [S[123]+.2, 1]]],
 ['gonline2_pl', 'op', [[K(129), 0], [S[131], 0], [S[131]+.2, 1]]],
]
P5, P6 = '#2fb34a', '#9168c0'
TAGS = [
 ['tfilm', 'FAST WIE EIN FILM', P6, '#fff', 540, 300, -3, S[19], K(24)],
 ['t13', '13 JAHRE ALT', '#ff8a00', '#fff', 540, 300, 3, S[28], K(31)],
 ['s1', 'GTA 5  0 : 1  GTA 6', P6, '#fff', 540, 300, -2, S[33], K(35)],
 ['tx2', 'CA. DOPPELT SO GROSS', '#ff8a00', '#fff', 540, 300, -3, S[43], K(46)],
 ['s2', 'GTA 5  0 : 2  GTA 6', P6, '#fff', 540, 300, 2, S[47], K(49)],
 ['t30', 'NUR 30 FPS', '#e5312f', '#fff', 540, 300, -3, S[59], K(61)],
 ['s3', 'GTA 5  1 : 2  GTA 6', P5, '#fff', 540, 300, -2, S[70], K(72)],
 ['s4', 'GTA 5  2 : 2  GTA 6', P5, '#fff', 540, 300, 2, S[90], K(92)],
 ['tkon', 'NUR KONSOLE', '#2f7bff', '#fff', 540, 300, -3, S[100], K(102)],
 ['tpc', 'KEIN PC-TERMIN', '#e5312f', '#fff', 540, 300, 3, S[103], CTA[0]],
 ['s5', 'GTA 5  3 : 2  GTA 6', P5, '#fff', 540, 300, -2, S[119], K(121)],
 ['toff', 'KEIN ONLINE-MODUS', '#e5312f', '#fff', 540, 300, 3, S[127], K(129)],
 ['ton', 'LÄUFT SEIT JAHREN', P5, '#fff', 540, 300, -3, S[131], K(134)],
 ['tf1', 'STORY + GRAFIK: GTA 6', P6, '#fff', 540, 300, -3, S[146], K(153)],
 ['tf2', 'PC + ONLINE: GTA 5', P5, '#fff', 540, 300, 3, S[156], A['dur']+1],
]
HEADS = [['h0', 'GTA 5 VS GTA 6', '#e5312f', S[0], K(13)], ['h1', 'RUNDE 1: GRAFIK', '#2f7bff', S[13], S[19]], ['h2', 'RUNDE 2: MAP', '#2f7bff', S[35], S[43]],
 ['h3', 'RUNDE 3: FPS', '#2f7bff', S[49], S[59]], ['h4', 'RUNDE 4: PREIS', '#2f7bff', S[72], K(89)], ['h5', 'RUNDE 5: PC', '#2f7bff', S[92], S[100]],
 ['h6', 'RUNDE 6: ONLINE', '#2f7bff', S[121], S[127]], ['h7', 'ENDSTAND', '#e5312f', S[134], S[146]]]
POSE = [[0,'wow'],[S[5],'cool'],[S[13],'denken'],[S[16],'wow'],[S[24],'lachen'],[S[31],'daumen'],[S[35],'oben'],[S[43],'schock'],[S[46],'daumen'],[S[49],'skeptisch'],
 [S[57],'runter'],[S[61],'oben'],[S[68],'daumen'],[S[72],'denken'],[S[78],'schock'],[S[84],'geld'],[S[89],'cool'],[S[92],'kratzen'],[S[102],'zucken'],[S[117],'daumen'],
 [S[121],'oben'],[S[127],'was'],[S[129],'lachen'],[S[134],'wow'],[S[141],'denken'],[S[146],'daumen'],[S[153],'oben'],[S[161],'cool']]
POSE = [[r(max(0, t-.04)), p] for t, p in POSE]
PUNCH = [S[0], S[3], S[13], S[33], S[35], S[47], S[49], S[70], S[72], S[90], S[92], S[119], S[121], S[134], S[137]]
SLOWZ = [[S[5], S[12]]]
SHAKE = [S[78], S[137]]
DISP = {1: 'GTA 5', 0: '', 3: '', 4: 'GTA 6', 14: '1', 36: '2', 50: '3', 73: '4', 93: '5', 122: '6', 28: '13', 59: '30', 60: 'FPS', 66: 'PS5', 67: '60 FPS', 78: '80 €', 79: '', 88: '20 €',
  135: '4 : 2', 136: '', 137: '', 16: '', 17: 'GTA 6', 24: '', 25: 'GTA 5', 33: '', 34: 'GTA 6', 47: '', 48: 'GTA 6', 52: '', 53: 'GTA 6', 61: '', 62: 'GTA 5', 70: '', 71: 'GTA 5',
  75: '', 76: 'GTA 6', 80: '', 81: 'GTA 5', 90: '', 91: 'GTA 5', 95: '', 96: 'GTA 6', 119: '', 120: 'GTA 5', 124: '', 125: 'GTA 6', 139: '', 140: 'GTA 5', 151: '', 152: 'GTA 6', 164: '', 165: 'GTA 5'}
KEY = [1, 4, 7, 9, 15, 23, 28, 34, 37, 43, 48, 51, 59, 67, 71, 74, 78, 88, 91, 94, 101, 103, 107, 120, 123, 128, 135, 140, 146, 148, 152, 156, 158, 165]
SFX = [('click', S[0], .45), ('hit', S[3], .2), ('swish', K(13), .3), ('swish', K(16), .3), ('ding', S[18], .3), ('swish', K(24), .3), ('swish', K(31), .3), ('pop2', S[33], .35),
 ('swish', K(35), .3), ('swell', S[43]-.05, .3), ('swish', K(46), .3), ('pop2', S[47], .35), ('swish', K(49), .3), ('rise', S[59]-.1, .25), ('swish', K(61), .3), ('click', S[67], .4),
 ('swish', K(68), .3), ('pop2', S[70], .35), ('swish', K(72), .3), ('g_cash', S[78], .3), ('g_cash', S[87], .3), ('swish', K(89), .3), ('pop2', S[90], .35),
 ('swish', K(92), .3), ('pop', S[94], .35), ('swish', K(99), .3), ('fan', K(99)+.1, .25), ('swish', K(102), .3), ('zap', S[104], .25),
 ('pop', CTA[0]+.05, .45), ('swish', CTA[1], .3), ('swish', K(117), .3), ('pop2', S[119], .35), ('swish', K(121), .3), ('blubb', S[123], .3),
 ('swish', K(124), .3), ('zap', S[127], .22), ('swish', K(129), .3), ('blubb3', S[131], .3), ('swish', K(134), .3), ('stamp', S[137], .3),
 ('swish', K(142), .3), ('ding', S[151], .3), ('swish', K(153), .3), ('click', S[165], .4)]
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
  TAGS=[t[:7]+[r(t[7]), r(t[8])] for t in TAGS], RATE=[], ICONS=[], HEADS=[h[:3]+[r(h[3]), r(h[4])] for h in HEADS], QB=[], QB_END=0,
  POSE=POSE, PUNCH=[r(x) for x in PUNCH], SLOWZ=[[r(a), r(b)] for a, b in SLOWZ], SHAKE=[r(x) for x in SHAKE],
  DISP={str(k): v for k, v in DISP.items()}, KEY=KEY, SFX=[[k, r(t), v] for k, t, v in SFX], CTA=[r(x) for x in CTA]), open(f'{D}/plan.json', 'w'), ensure_ascii=False)
print('Plan GTA5vs6 ok,', len(STATES), 'Bilder, CTA', [r(x) for x in CTA])
