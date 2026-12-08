# Drehbuch: Ninja Crispi – lohnt sich das? (jedes Bild auf seinem Schlüsselwort)
import json, sys
D = sys.argv[1]
A = json.load(open(f'{D}/align.json')); W = A['words']; S = [w['start'] for w in W]
r = lambda x: round(x, 3)
K = lambda i: S[i] - .12          # Bild ist fertig eingeflogen, wenn das Wort kommt
ITEMS = {k: k for k in ['crispi', 'basket', 'scratch', 'eye', 'table', 'fridge', 'dish', 'jug', 'plates', 'pricecmp', 'flame', 'family', 'dual', 'follow']}
ITEMS['crispi2'] = 'crispi'
STATES = [
 (S[0]-.06, {'crispi': (540, 900, 1.15)}),                               # Ninja Crispi
 (K(19), {'basket': (540, 890, 1.1)}),                                   # die meisten Körbe
 (K(22), {'basket': (230, 900, .72), 'scratch': (700, 880, 1.0)}),        # Antihaft-Beschichtung … zerkratzen
 (K(30), {'crispi': (540, 900, 1.1)}),                                   # Beim Crispi … Glas
 (K(42), {'eye': (300, 700, .85), 'crispi': (740, 910, .78)}),            # Du siehst dein Essen
 (K(54), {'crispi2': (540, 900, 1.12)}),                                 # Heizkopf abnehmbar
 (K(57), {'table': (540, 900, 1.25)}),                                   # Glas auf den Tisch, Deckel drauf
 (K(68), {'fridge': (540, 900, 1.0)}),                                   # Kühlschrank
 (K(74), {'dish': (540, 900, 1.05)}),                                    # Spülmaschine
 (K(78), {'jug': (540, 900, 1.15)}),                                     # Behälter 3,8 Liter
 (K(89), {'plates': (540, 880, 1.25)}),                                  # zwei Personen
 (K(93), {'pricecmp': (540, 900, 1.15)}),                                # teurer
 (K(100), {'flame': (540, 900, 1.15)}),                                  # heiß
 (K(106), {'crispi': (540, 900, 1.0)}),                                  # Singles, Paare, Meal-Prep 9/10
 (K(114), {'family': (540, 900, 1.15)}),                                 # Familien 5/10
 (K(121), {'dual': (540, 900, 1.1)}),                                    # große mit Doppelkorb
 (K(124), {'follow': (540, 740, 1.3)}),                                  # Folg mir
]
PUL = [['crispi', S[1]], ['crispi', S[5]], ['crispi', S[35]], ['crispi', S[38]], ['jug', S[81]], ['crispi', S[110]], ['dual', S[123]]]
JIT = [['scratch', S[28], S[28]+.45], ['basket', S[22], S[22]+.3], ['flame', S[103], S[103]+.6]]
ANIM = [
 *[[f'scratch_s{i}', 'dash', [[S[28]+i*.1, 0], [S[28]+i*.1+.25, 100]]] for i in range(4)],
 ['eye_pu', 'ty', [[K(42), 0], [S[44], 0], [S[44]+.3, 30], [S[47], 30], [S[47]+.2, -10], [S[49], 25]], [.9]],
 ['crispi2_head', 'ty', [[S[54]+.25, 0], [S[56]+.15, -200]], [-.4]],
 ['table_lid', 'op', [[S[62]-.05, 0], [S[62]+.12, 1]]],
 *[[f'dish_b{i}', 'ty', [[K(74)+.2, 0], [S[74]+1.2, -60 - i*12]], [0]] for i in range(6)],
 ['jug_f', 'op', [[S[81], .2], [S[84], .8]]],
 ['follow_h', 'sc', [[S[124]+.2, 1], [S[125], .85], [S[125]+.12, 1], [S[127], .85], [S[127]+.12, 1]], [120, 20]],
 ['follow_btn', 'sc', [[S[125], 1], [S[125]+.06, .9], [S[125]+.2, 1], [S[127], 1], [S[127]+.06, .9], [S[127]+.2, 1]], [0, 0]],
]
TAGS = [
 ['tname', 'NINJA CRISPI', '#111', '#fff', 540, 250, -4, S[1]-.05, S[6]],
 ['tglas', 'GLAS!', '#2f7bff', '#fff', 820, 330, 6, S[5], K(19)],
 ['tcoat', 'BESCHICHTUNG', '#e5312f', '#fff', 540, 300, -4, S[22]+.2, K(30)],
 ['tohne', 'OHNE BESCHICHTUNG ✓', '#2fb34a', '#fff', 540, 300, 4, S[38], S[39]],
 ['tsee', 'IMMER IM BLICK', '#ffd60a', '#111', 760, 330, 5, S[44], S[51]],
 ['tab', 'ABNEHMBAR', '#ffd60a', '#111', 540, 280, -4, S[56]+.2, K(57)],
 ['tspuel', 'SPÜLMASCHINE ✓', '#2fb34a', '#fff', 540, 300, -4, S[74]+.1, S[75]],
 ['tnur', 'NUR', '#e5312f', '#fff', 300, 330, -8, S[80], K(89)],
 ['t2p', 'CA. 2 PERSONEN', '#ff8a00', '#fff', 540, 300, 4, S[90], K(93)],
 ['theiss', 'HEISS!', '#e5312f', '#fff', 540, 300, -5, S[103], S[104]],
 ['tsing', 'SINGLES', '#2f7bff', '#fff', 230, 340, -6, S[106], K(114)],
 ['tpaar', 'PAARE', '#a98ad8', '#fff', 850, 360, 6, S[107], K(114)],
 ['tmeal', 'MEAL-PREP', '#ff8a00', '#fff', 540, 440, -3, S[109], K(114)],
 ['tdk', 'DOPPELKORB', '#2fb34a', '#fff', 540, 300, -4, S[123], K(124)],
]
RATE = [['r9', '9/10', '#2fb34a', S[110], K(114)], ['r5', '5/10', '#e5312f', S[115], K(121)]]
ICONS = []
HEADS = [['hd0', 'FÜR WEN NICHT?', '#e5312f', S[9], S[16]], ['hd1', 'VORTEIL #1', '#2fb34a', S[16], S[19]], ['hd2', 'VORTEIL #2', '#2fb34a', S[39], S[41]],
 ['hd3', 'VORTEIL #3', '#2fb34a', S[51], S[53]], ['hd4', 'ABER…', '#e5312f', S[75], S[77]], ['hd5', 'FAZIT', '#2f7bff', S[104], S[106]]]
QB = [[S[6], 820]]; QB_END = S[16]
POSE = [[0,'oben'],[S[6],'denken'],[S[9],'duda'],[S[16],'oben'],[S[22],'zucken'],[S[30],'daumen'],[S[39],'oben'],[S[42],'lachen'],[S[51],'oben'],[S[57],'daumen'],
 [S[69],'cool'],[S[75],'runter'],[S[85],'zucken'],[S[91],'geld'],[S[98],'schock'],[S[104],'oben'],[S[110],'lachen'],[S[113],'denken'],[S[115],'runter'],[S[118],'daumen'],[S[124],'duda']]
POSE = [[r(max(0, t-.04)), p] for t, p in POSE]
PUNCH = [S[0], S[19], S[30], S[54], S[68], S[78], S[93], S[100], S[110], S[121], S[124]]
SLOWZ = [[S[6], S[16]]]
SHAKE = [S[28], S[103]]
DISP = {81: '3,8 L', 84: '', 82: '', 83: '', 110: '9/10', 111: '', 112: '', 115: '5/10', 116: '', 117: ''}
KEY = [0,1,5,8,12,19,22,28,30,35,38,42,44,48,50,54,56,60,68,74,75,80,81,84,89,90,93,100,103,106,107,109,110,114,115,123,124]
SFX = [('swish',S[0]-.1,.35),('blubb',S[5],.45),('click',S[6],.45),('hit',S[12],.25),('swish',K(19)-.05,.3),('clack',S[22]+.1,.25),('scratch',S[28],.35),
 ('swish',K(30)-.05,.3),('blubb2',S[38],.45),('click',S[44],.4),('swish',K(54)-.05,.3),('blubb3',S[56]+.1,.45),('clack',S[62],.3),('swish',K(68)-.05,.3),
 ('blubb',S[74]+.2,.4),('blubb2',S[74]+.5,.35),('hit',S[75],.25),('swish',K(78)-.05,.3),('click',S[81],.45),('blubb3',S[90],.4),('clack',S[93],.3),('swish',K(100)-.05,.35),
 ('hit',S[103],.25),('blubb',S[106],.4),('blubb2',S[107],.4),('blubb3',S[109],.4),('click',S[110],.5),('clack',S[115],.35),('swish',K(121)-.05,.3),('click',S[125],.5),('click',S[127],.5)]
json.dump(dict(dur=A['dur'], words=[[w['word'], w['start'], w['end']] for w in W], ITEMS=ITEMS, STATES=[[r(t), {k: list(v) for k, v in st.items()}] for t, st in STATES],
  PUL=[[k, r(t)] for k, t in PUL], JIT=[[k, r(a), r(b)] for k, a, b in JIT], ANIM=[[a[0], a[1], [[r(t), v] for t, v in a[2]]] + a[3:] for a in ANIM],
  TAGS=[t[:7]+[r(t[7]), r(t[8])] for t in TAGS], RATE=[[a,b,c,r(d),r(e)] for a,b,c,d,e in RATE],
  ICONS=ICONS, HEADS=[h[:3]+[r(h[3]), r(h[4])] for h in HEADS], QB=[[r(t), x] for t, x in QB], QB_END=r(QB_END),
  POSE=POSE, PUNCH=[r(x) for x in PUNCH], SLOWZ=[[r(a), r(b)] for a, b in SLOWZ], SHAKE=[r(x) for x in SHAKE], DISP={str(k): v for k, v in DISP.items()}, KEY=KEY,
  SFX=[[k, r(t), v] for k, t, v in SFX]), open(f'{D}/plan.json', 'w'), ensure_ascii=False)
print('Plan Crispi ok,', len(STATES), 'Bilder')
