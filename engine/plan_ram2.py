# Drehbuch: Warum ist RAM so teuer? Kaufen oder warten?
import json, sys
D = sys.argv[1]
A = json.load(open(f'{D}/align.json')); W = A['words']; S = [w['start'] for w in W]
r = lambda x: round(x, 3)
K = lambda i: S[i] - .12
ITEMS = {k: k for k in ['ram', 'ramx', 'tag100', 'tag500', 'chartup', 'chartfc', 'server', 'factory', 'us', 'gpu', 'pc', 'pcok', 'cart', 'clock', 'money', 'warn']}
ITEMS['clock3'] = 'clock'; ITEMS['ram2'] = 'ram'; ITEMS['ram3'] = 'ram'; ITEMS['server2'] = 'server'; ITEMS['clock2'] = 'clock'
CTA = [S[44]-.12, S[55]+.2]
STATES = [
 (S[0]-.06, {'ram': (540, 860, 1.25)}),
 (K(8), {'ram': (540, 800, .9)}),
 (K(12), {'cart': (290, 880, .8), 'clock': (790, 880, .85)}),          # kaufen oder warten
 (K(21), {'tag100': (540, 860, 1.3)}),                                   # Sommer 2025: 100 €
 (K(31), {'tag100': (290, 880, .9)}),
 (K(35), {'tag100': (290, 880, .85), 'tag500': (790, 860, 1.05)}),       # 500 €
 (K(36), {'clock3': (540, 880, 1.1)}),                                  # jede Woche neu
 (CTA[1]+.05, {'warn': (540, 860, 1.3)}),                                     # Schuld
 (K(58), {'server': (540, 900, .95)}),                                   # KI
 (K(65), {'factory': (300, 900, .72), 'server2': (800, 900, .68)}), # Hersteller -> Rechenzentrum
 (K(72), {'money': (540, 860, 1.4)}),                                    # mehr Geld
 (K(77), {'us': (540, 880, 1.15)}),                                      # für uns weniger
 (K(82), {'chartup': (540, 880, 1.15)}),                                 # Preis steigt
 (K(86), {'ram2': (540, 860, 1.15)}),                                    # nicht nur RAM
 (K(92), {'gpu': (540, 860, 1.15)}),                                     # Grafikkarten
 (K(98), {'gpu': (300, 880, .75), 'ram3': (790, 860, .7)}),              # gleiche Chips
 (K(101), {'tag500': (540, 860, 1.3)}),                                   # billiger?
 (K(105), {'chartfc': (540, 880, 1.15)}),                                 # Prognose
 (K(122), {'pc': (540, 880, 1.1)}),                                      # brauchst du PC
 (K(130), {'clock2': (540, 880, 1.1)}),                                  # 2 Jahre warten
 (K(136), {'pcok': (540, 880, 1.1)}),                                    # läuft noch
 (K(141), {'ramx': (540, 860, 1.15)}),                                   # nicht aufrüsten
 (K(147), {'clock': (540, 880, 1.1)}),                                   # warte ab
]
PUL = [['ram', S[0]], ['ram', S[5]], ['cart', S[13]], ['clock', S[15]], ['tag500', S[35]], ['server', S[59]], ['money', S[75]], ['gpu', S[93]], ['pc', S[128]]]
JIT = [['tag500', S[35]+.2, S[35]+.8], ['warn', S[56], S[56]+.5], ['chartup', S[83], S[83]+.5], ['tag500', S[104], S[104]+.4]]
ANIM = [
 ['ram_b', 'sc', [[S[5], 0], [S[5]+.18, 1.2], [S[5]+.3, 1]], [0, 0]],
 ['clock_h', 'rot', [[K(12)+.2, 0], [S[20], 540]], [0, -210]],
 ['clock3_h', 'rot', [[K(36)+.1, 0], [CTA[0], 1440]], [0, -210]],
 *[[f'server_l{i}', 'op', [[K(58)+(i % 5)*.11 + j*.55, v] for j in range(8) for v in (1, .2)]] for i in range(12)],
 *[[f'server2_l{i}', 'op', [[K(65)+(i % 5)*.11 + j*.5, v] for j in range(8) for v in (1, .2)]] for i in range(12)],
 ['chartup_p', 'dash', [[S[82], 0], [S[85]+.3, 100]]],
 ['gpu_f0', 'rot', [[K(92), 0], [S[101], 1800]], [-130, -185]],
 ['gpu_f1', 'rot', [[K(92), 0], [S[101], 1800]], [130, -185]],
 ['chartfc_p', 'dash', [[S[105], 0], [S[109], 28], [S[110], 28], [S[115], 70], [S[116], 70], [S[120]+.4, 100]]],
 ['clock2_h', 'rot', [[K(130)+.1, 0], [S[135], 720]], [0, -210]],
 ['clock_h', 'rot', [[K(147)+.1, 0], [S[148]+1.5, 360]], [0, -210]],
 ['pcok_k', 'sc', [[S[138], 0], [S[138]+.18, 1.2], [S[138]+.3, 1]], [0, 0]],
 ['ramx_x', 'sc', [[S[144], 0], [S[144]+.18, 1.15], [S[144]+.28, 1]], [0, -200]],
]
TAGS = [
 ['tx5', 'FÜNFMAL!', '#e5312f', '#fff', 540, 300, -4, S[5], K(8)],
 ['t25', 'SOMMER 2025', '#2f7bff', '#fff', 540, 300, -4, S[22], K(31)],
 ['theute', 'HEUTE', '#e5312f', '#fff', 790, 330, 5, S[31], K(36)],
 ['tki', 'RECHENZENTREN', '#a98ad8', '#fff', 540, 190, -3, S[60], K(65)],
 ['twoche', 'JEDE WOCHE NEU', '#ff8a00', '#fff', 540, 300, -4, S[42], CTA[0]],
 ['tlieber', 'LIEBER DORTHIN', '#ff8a00', '#fff', 540, 300, 4, S[70], K(72)],
 ['tweniger', 'WENIGER FÜR UNS', '#e5312f', '#fff', 540, 300, -4, S[80], K(82)],
 ['tteurer', 'AUCH TEURER', '#e5312f', '#fff', 540, 300, 4, S[94], K(98)],
 ['tchips', 'GLEICHE CHIPS', '#2f7bff', '#fff', 540, 300, -4, S[98], K(101)],
 ['t27', '2027: LANGSAMER', '#ff8a00', '#fff', 540, 280, -3, S[110], K(116)],
 ['t28', '2028: BILLIGER', '#2fb34a', '#fff', 540, 280, 3, S[117], K(122)],
 ['tkauf', 'KAUFEN ✓', '#2fb34a', '#fff', 540, 300, -4, S[128], K(130)],
 ['tbringt', 'BRINGT NICHTS', '#e5312f', '#fff', 540, 300, 4, S[132], K(136)],
 ['twarte', 'WARTE AB ✓', '#2fb34a', '#fff', 540, 300, -4, S[147], A['dur']+1],
]
RATE = []
ICONS = []
HEADS = [['hd0', 'KAUFEN?', '#2fb34a', S[12], S[14]], ['hd0b', 'ODER WARTEN?', '#2f7bff', S[14], S[21]], ['hd1', 'BILLIGER?', '#2f7bff', S[103], K(105)]]
QB = []; QB_END = 0
POSE = [[0,'schock'],[S[5],'wow'],[S[8],'kratzen'],[S[12],'denken'],[S[16],'daumen'],[S[21],'oben'],[S[31],'zucken'],[S[35],'panik'],[S[56],'skeptisch'],
 [S[58],'oben'],[S[36],'skeptisch'],[S[44],'daumen'],[S[56],'oben'],[S[65],'denken'],[S[72],'geld'],[S[77],'runter'],[S[83],'wut'],[S[86],'oben'],[S[92],'schock'],[S[98],'kratzen'],[S[101],'was'],[S[105],'denken'],
 [S[110],'zucken'],[S[117],'wow'],[S[121],'duda'],[S[127],'daumen'],[S[130],'skeptisch'],[S[136],'oben'],[S[141],'cool'],[S[147],'lachen']]
POSE = [[r(max(0, t-.04)), p] for t, p in POSE]
PUNCH = [S[0], S[5], S[35], S[58], S[83], S[93], S[120], S[128], S[147]]
SLOWZ = [[S[8], S[15]]]
SHAKE = [S[5], S[35], S[83]]
DISP = {5: 'FÜNFMAL', 23: '2025', 25: '32 GB', 26: '', 29: '100 €', 30: '', 35: '500 €', 60: 'KI-ZENTREN', 110: '2027', 120: '2028'}
KEY = [0, 5, 13, 15, 23, 29, 35, 59, 60, 75, 83, 85, 93, 95, 104, 110, 115, 117, 120, 128, 132, 140, 144, 147]
SFX = [('click',S[0],.45),('whoosh',S[0]+.02,.18),('pop',S[5],.4),('hit',S[5]+.05,.18),('swish',K(8)-.05,.25),('swish',K(12)-.05,.3),('tick',K(12)+.25,.13),
 ('swish',K(21)-.05,.3),('ding',S[29],.2),('swish',K(35)-.05,.3),('rise',S[34]+.1,.18),('hit',S[35],.25),('clack',S[56],.3),('swish',K(58)-.05,.3),('zap',S[59],.14),
 ('tick',K(36)+.15,.12),('pop',CTA[0]+.05,.45),('blubb',CTA[0]+.25,.3),('swish',CTA[1],.3),('blubb2',S[70],.35),('swish',K(72)-.05,.3),('ding',S[75],.22),('swish',K(77)-.05,.3),('fall',S[80],.15),
 ('swish',K(82)-.05,.3),('rise',S[82]+.05,.2),('hit',S[83],.2),('swish',K(86)-.05,.3),('swish',K(92)-.05,.3),('wind',K(92)+.2,.1),('clack',S[95],.3),('swish',K(98)-.05,.3),
 ('blubb3',S[100],.3),('swish',K(101)-.05,.3),('clack',S[104],.3),('swish',K(105)-.05,.3),('slide',S[110],.15),('fall',S[117],.15),('ding',S[120],.22),('swish',K(122)-.05,.3),
 ('click',S[128],.5),('swish',K(130)-.05,.3),('tick',K(130)+.2,.13),('hit',S[132],.18),('swish',K(136)-.05,.3),('pop',S[138],.35),('swish',K(141)-.05,.3),('stamp',S[144],.35),
 ('swish',K(147)-.05,.3),('tick',K(147)+.2,.12),('click',S[147]+.1,.4)]

# Bewegte Bilder: eigener leiser Sound, solange sie sich bewegen
def ticks(a, b, step=.25, v=.12): return [('tk', a + i*step, v) for i in range(int((b-a)/step)+1)]
SFX = [x for x in SFX if x[0] not in ('tick', 'wind')]
SFX += ticks(K(12)+.2, S[20]) + ticks(K(36)+.1, CTA[0]) + ticks(K(130)+.1, S[135]) + ticks(K(147)+.1, S[148]+1.5, .35)
SFX += [('fan', K(92), .14)]
SFX += [('blip', K(58)+.1+j*.55, .08) for j in range(4)] + [('blip', K(65)+.1+j*.5, .07) for j in range(3)]
SFX += [('slide', S[109]-.6, .12), ('slide', S[115]-.5, .12)]
# Abwechslung: Übergänge und Klicks rotieren, nie zweimal derselbe hintereinander
TR = [('swish', .3), ('whoosh', .2), ('swish2', .28), ('slide', .16), ('swish3', .3), ('blubb4', .3)]
CL = [('click', .45), ('key', .4), ('click2', .4), ('key2', .4), ('click3', .45)]
ti = ci = 0; out = []
for k, t, v in sorted(SFX, key=lambda x: x[1]):
    if k == 'swish': k, v = TR[ti % len(TR)]; ti += 1
    elif k == 'click': k, v = CL[ci % len(CL)]; ci += 1
    out.append((k, t, v))
SFX = out
json.dump(dict(dur=A['dur'], words=[[w['word'], w['start'], w['end']] for w in W], ITEMS=ITEMS, STATES=[[r(t), {k: list(v) for k, v in st.items()}] for t, st in STATES],
  PUL=[[k, r(t)] for k, t in PUL], JIT=[[k, r(a), r(b)] for k, a, b in JIT], ANIM=[[a[0], a[1], [[r(t), v] for t, v in a[2]]] + a[3:] for a in ANIM],
  TAGS=[t[:7]+[r(t[7]), r(t[8])] for t in TAGS], RATE=RATE, ICONS=ICONS, HEADS=[h[:3]+[r(h[3]), r(h[4])] for h in HEADS], QB=QB, QB_END=QB_END,
  POSE=POSE, PUNCH=[r(x) for x in PUNCH], SLOWZ=[[r(a), r(b)] for a, b in SLOWZ], SHAKE=[r(x) for x in SHAKE], DISP={str(k): v for k, v in DISP.items()}, KEY=KEY,
  SFX=[[k, r(t), v] for k, t, v in SFX], CTA=[r(x) for x in CTA]), open(f'{D}/plan.json', 'w'), ensure_ascii=False)
print('Plan RAM ok,', len(STATES), 'Bilder, CTA', CTA)
