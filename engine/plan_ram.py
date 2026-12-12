# Drehbuch: Warum ist RAM so teuer? Kaufen oder warten?
import json, sys
D = sys.argv[1]
A = json.load(open(f'{D}/align.json')); W = A['words']; S = [w['start'] for w in W]
r = lambda x: round(x, 3)
K = lambda i: S[i] - .12
ITEMS = {k: k for k in ['ram', 'ramx', 'tag100', 'tag500', 'chartup', 'chartfc', 'server', 'factory', 'us', 'gpu', 'pc', 'pcok', 'cart', 'clock', 'money', 'warn']}
ITEMS['ram2'] = 'ram'; ITEMS['ram3'] = 'ram'; ITEMS['server2'] = 'server'; ITEMS['clock2'] = 'clock'
CTA = [S[41]-.05, S[45]-.1]
STATES = [
 (S[0]-.06, {'ram': (540, 860, 1.25)}),
 (K(8), {'ram': (540, 800, .9)}),
 (K(12), {'cart': (290, 880, .8), 'clock': (790, 880, .85)}),          # kaufen oder warten
 (K(21), {'tag100': (540, 860, 1.3)}),                                   # Sommer 2025: 100 €
 (K(31), {'tag100': (290, 880, .9)}),
 (K(35), {'tag100': (290, 880, .85), 'tag500': (790, 860, 1.05)}),       # 500 €
 (K(36), {'warn': (540, 860, 1.3)}),                                     # Schuld
 (K(38), {'server': (540, 900, .95)}),                                   # KI
 (CTA[1]+.05, {'factory': (300, 900, .72), 'server2': (800, 900, .68)}), # Hersteller -> Rechenzentrum
 (K(52), {'money': (540, 860, 1.4)}),                                    # mehr Geld
 (K(57), {'us': (540, 880, 1.15)}),                                      # für uns weniger
 (K(62), {'chartup': (540, 880, 1.15)}),                                 # Preis steigt
 (K(66), {'ram2': (540, 860, 1.15)}),                                    # nicht nur RAM
 (K(72), {'gpu': (540, 860, 1.15)}),                                     # Grafikkarten
 (K(78), {'gpu': (300, 880, .75), 'ram3': (790, 860, .7)}),              # gleiche Chips
 (K(81), {'tag500': (540, 860, 1.3)}),                                   # billiger?
 (K(85), {'chartfc': (540, 880, 1.15)}),                                 # Prognose
 (K(102), {'pc': (540, 880, 1.1)}),                                      # brauchst du PC
 (K(110), {'clock2': (540, 880, 1.1)}),                                  # 2 Jahre warten
 (K(116), {'pcok': (540, 880, 1.1)}),                                    # läuft noch
 (K(121), {'ramx': (540, 860, 1.15)}),                                   # nicht aufrüsten
 (K(127), {'clock': (540, 880, 1.1)}),                                   # warte ab
]
PUL = [['ram', S[0]], ['ram', S[5]], ['cart', S[13]], ['clock', S[15]], ['tag500', S[35]], ['server', S[39]], ['money', S[55]], ['gpu', S[73]], ['pc', S[108]]]
JIT = [['tag500', S[35]+.2, S[35]+.8], ['warn', S[36], S[36]+.5], ['chartup', S[63], S[63]+.5], ['tag500', S[84], S[84]+.4]]
ANIM = [
 ['ram_b', 'sc', [[S[5], 0], [S[5]+.18, 1.2], [S[5]+.3, 1]], [0, 0]],
 ['clock_h', 'rot', [[K(12)+.2, 0], [S[20], 540]], [0, -210]],
 *[[f'server_l{i}', 'op', [[K(38)+(i % 5)*.11 + j*.55, v] for j in range(8) for v in (1, .2)]] for i in range(12)],
 *[[f'server2_l{i}', 'op', [[CTA[1]+(i % 5)*.11 + j*.5, v] for j in range(8) for v in (1, .2)]] for i in range(12)],
 ['chartup_p', 'dash', [[S[62], 0], [S[65]+.3, 100]]],
 ['gpu_f0', 'rot', [[K(72), 0], [S[81], 1800]], [-130, -185]],
 ['gpu_f1', 'rot', [[K(72), 0], [S[81], 1800]], [130, -185]],
 ['chartfc_p', 'dash', [[S[85], 0], [S[89], 28], [S[90], 28], [S[95], 70], [S[96], 70], [S[100]+.4, 100]]],
 ['clock2_h', 'rot', [[K(110)+.1, 0], [S[115], 720]], [0, -210]],
 ['clock_h', 'rot', [[K(127)+.1, 0], [S[128]+1.5, 360]], [0, -210]],
 ['pcok_k', 'sc', [[S[118], 0], [S[118]+.18, 1.2], [S[118]+.3, 1]], [0, 0]],
 ['ramx_x', 'sc', [[S[124], 0], [S[124]+.18, 1.15], [S[124]+.28, 1]], [0, -200]],
]
TAGS = [
 ['tx5', 'FÜNFMAL!', '#e5312f', '#fff', 540, 300, -4, S[5], K(8)],
 ['t25', 'SOMMER 2025', '#2f7bff', '#fff', 540, 300, -4, S[22], K(31)],
 ['theute', 'HEUTE', '#e5312f', '#fff', 790, 330, 5, S[31], K(36)],
 ['tki', 'RECHENZENTREN', '#a98ad8', '#fff', 540, 280, -3, S[40], CTA[0]],
 ['tlieber', 'LIEBER DORTHIN', '#ff8a00', '#fff', 540, 300, 4, S[50], K(52)],
 ['tweniger', 'WENIGER FÜR UNS', '#e5312f', '#fff', 540, 300, -4, S[60], K(62)],
 ['tteurer', 'AUCH TEURER', '#e5312f', '#fff', 540, 300, 4, S[74], K(78)],
 ['tchips', 'GLEICHE CHIPS', '#2f7bff', '#fff', 540, 300, -4, S[78], K(81)],
 ['t27', '2027: LANGSAMER', '#ff8a00', '#fff', 540, 280, -3, S[90], K(96)],
 ['t28', '2028: BILLIGER', '#2fb34a', '#fff', 540, 280, 3, S[97], K(102)],
 ['tkauf', 'KAUFEN ✓', '#2fb34a', '#fff', 540, 300, -4, S[108], K(110)],
 ['tbringt', 'BRINGT NICHTS', '#e5312f', '#fff', 540, 300, 4, S[112], K(116)],
 ['twarte', 'WARTE AB ✓', '#2fb34a', '#fff', 540, 300, -4, S[127], A['dur']+1],
]
RATE = []
ICONS = []
HEADS = [['hd0', 'KAUFEN?', '#2fb34a', S[12], S[14]], ['hd0b', 'ODER WARTEN?', '#2f7bff', S[14], S[21]], ['hd1', 'BILLIGER?', '#2f7bff', S[83], K(85)]]
QB = []; QB_END = 0
POSE = [[0,'schock'],[S[5],'wow'],[S[8],'kratzen'],[S[12],'denken'],[S[16],'daumen'],[S[21],'oben'],[S[31],'zucken'],[S[35],'panik'],[S[36],'skeptisch'],
 [S[38],'oben'],[CTA[1],'denken'],[S[52],'geld'],[S[57],'runter'],[S[63],'wut'],[S[66],'oben'],[S[72],'schock'],[S[78],'kratzen'],[S[81],'was'],[S[85],'denken'],
 [S[90],'zucken'],[S[97],'wow'],[S[101],'duda'],[S[107],'daumen'],[S[110],'skeptisch'],[S[116],'oben'],[S[121],'cool'],[S[127],'lachen']]
POSE = [[r(max(0, t-.04)), p] for t, p in POSE]
PUNCH = [S[0], S[5], S[35], S[38], S[63], S[73], S[100], S[108], S[127]]
SLOWZ = [[S[8], S[15]]]
SHAKE = [S[5], S[35], S[63]]
DISP = {5: 'FÜNFMAL', 23: '2025', 25: '32 GB', 26: '', 29: '100 €', 30: '', 35: '500 €', 40: 'KI-ZENTREN', 90: '2027', 100: '2028'}
KEY = [0, 5, 13, 15, 23, 29, 35, 39, 40, 55, 63, 65, 73, 75, 84, 90, 95, 97, 100, 108, 112, 120, 124, 127]
SFX = [('click',S[0],.45),('whoosh',S[0]+.02,.18),('pop',S[5],.4),('hit',S[5]+.05,.18),('swish',K(8)-.05,.25),('swish',K(12)-.05,.3),('tick',K(12)+.25,.13),
 ('swish',K(21)-.05,.3),('ding',S[29],.2),('swish',K(35)-.05,.3),('rise',S[34]+.1,.18),('hit',S[35],.25),('clack',S[36],.3),('swish',K(38)-.05,.3),('zap',S[39],.14),
 ('pop',CTA[0]+.05,.45),('blubb',CTA[0]+.25,.3),('swish',CTA[1],.3),('blubb2',S[50],.35),('swish',K(52)-.05,.3),('ding',S[55],.22),('swish',K(57)-.05,.3),('fall',S[60],.15),
 ('swish',K(62)-.05,.3),('rise',S[62]+.05,.2),('hit',S[63],.2),('swish',K(66)-.05,.3),('swish',K(72)-.05,.3),('wind',K(72)+.2,.1),('clack',S[75],.3),('swish',K(78)-.05,.3),
 ('blubb3',S[80],.3),('swish',K(81)-.05,.3),('clack',S[84],.3),('swish',K(85)-.05,.3),('slide',S[90],.15),('fall',S[97],.15),('ding',S[100],.22),('swish',K(102)-.05,.3),
 ('click',S[108],.5),('swish',K(110)-.05,.3),('tick',K(110)+.2,.13),('hit',S[112],.18),('swish',K(116)-.05,.3),('pop',S[118],.35),('swish',K(121)-.05,.3),('stamp',S[124],.35),
 ('swish',K(127)-.05,.3),('tick',K(127)+.2,.12),('click',S[127]+.1,.4)]
json.dump(dict(dur=A['dur'], words=[[w['word'], w['start'], w['end']] for w in W], ITEMS=ITEMS, STATES=[[r(t), {k: list(v) for k, v in st.items()}] for t, st in STATES],
  PUL=[[k, r(t)] for k, t in PUL], JIT=[[k, r(a), r(b)] for k, a, b in JIT], ANIM=[[a[0], a[1], [[r(t), v] for t, v in a[2]]] + a[3:] for a in ANIM],
  TAGS=[t[:7]+[r(t[7]), r(t[8])] for t in TAGS], RATE=RATE, ICONS=ICONS, HEADS=[h[:3]+[r(h[3]), r(h[4])] for h in HEADS], QB=QB, QB_END=QB_END,
  POSE=POSE, PUNCH=[r(x) for x in PUNCH], SLOWZ=[[r(a), r(b)] for a, b in SLOWZ], SHAKE=[r(x) for x in SHAKE], DISP={str(k): v for k, v in DISP.items()}, KEY=KEY,
  SFX=[[k, r(t), v] for k, t, v in SFX], CTA=[r(x) for x in CTA]), open(f'{D}/plan.json', 'w'), ensure_ascii=False)
print('Plan RAM ok,', len(STATES), 'Bilder, CTA', CTA)
