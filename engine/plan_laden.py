# Drehbuch: Handy laden – normal, Schnellladen oder kabellos?
import json, sys
D = sys.argv[1]
A = json.load(open(f'{D}/align.json')); W = A['words']; S = [w['start'] for w in W]
r = lambda x: round(x, 3)
K = lambda i: S[i] - .12
ITEMS = {k: k for k in ['cable', 'fast', 'pad', 'therm', 'bat', 'clock', 'toggle', 'brands', 'bat100', 'pillow', 'sun', 'follow']}
ITEMS['therm2'] = 'therm'
T3 = {'cable': (195, 870, .72), 'fast': (560, 870, .72), 'pad': (880, 860, .72)}
STATES = [
 (S[0]-.06, {'cable': (540, 880, 1.05)}),
 (K(1), {'cable': (250, 880, .85), 'fast': (760, 880, .85)}),
 (K(3), T3),                                                   # normal / schnell / kabellos
 (K(26), {'bat': (540, 860, 1.2)}),                              # Akkus
 (K(28), {'therm': (540, 880, 1.15)}),                           # Hitze
 (K(36), {'bat': (540, 860, 1.2)}),                              # schneller altert
 (K(39), {'cable': (540, 900, 1.2)}),                            # normal laden mit Kabel
 (K(47), {'cable': (290, 900, .85), 'clock': (790, 880, .85)}),   # dauert länger
 (K(56), {'fast': (560, 900, 1.15)}),                            # Schnellladen
 (K(59), {'fast': (420, 900, .95), 'therm2': (860, 900, .8)}),    # mehr Hitze
 (K(76), {'pad': (540, 880, 1.3)}),                              # Kabellos
 (K(98), {'toggle': (540, 860, 1.25)}),                          # der Trick: 80 %
 (K(106), {'brands': (540, 880, 1.05)}),                         # iPhones / Samsung
 (K(118), {'bat100': (540, 880, 1.15)}),                         # dauerhaft 100 %
 (K(127), {'pillow': (300, 880, .95)}),                          # Kopfkissen
 (K(131), {'pillow': (300, 880, .95), 'sun': (790, 880, .9)}),    # Sonne
 (K(132), {'follow': (540, 740, 1.3)}),
]
PUL = [['cable', S[0]], ['fast', S[1]], ['pad', S[3]], ['therm', S[28]], ['cable', S[43]], ['fast', S[57]], ['pad', S[81]], ['toggle', S[102]], ['brands', S[106]], ['brands', S[109]]]
JIT = [['cable', S[10], S[10]+.4], ['fast', S[10], S[10]+.4], ['pad', S[10], S[10]+.4], ['bat', S[37], S[37]+.5], ['therm2', S[60], S[60]+.5], ['bat100', S[120], S[120]+.8]]
ANIM = [
 ['therm_m', 'dash', [[K(28)+.2, 10], [S[28]+.6, 92]]],
 ['therm2_m', 'dash', [[S[59], 30], [S[60]+.4, 85], [S[65], 85], [S[66]+.3, 60]]],     # bremst ab
 ['bat_f', 'dash', [[S[36], 100], [S[38], 45]]],
 *[[f'cable_d{i}', 'op', [[S[43]+i*.12, 0], [S[43]+i*.12+.1, 1], [S[45], 1], [S[45]+.1, .3], [S[46], .3]]] for i in range(3)],
 ['clock_h', 'rot', [[K(47)+.2, 0], [S[52], 720]], [0, -210]],
 ['pad_hw', 'op', [[S[81]-.1, 0], [S[81]+.15, 1]]],
 ['pad_ph', 'rot', [[S[85]-.1, 0], [S[85]+.3, 16]], [0, -80]],
 ['toggle_k', 'tx', [[S[102]-.1, 0], [S[102]+.15, 84]]],
 ['toggle_g', 'op', [[S[102]-.1, 0], [S[102]+.15, 1]]],
 *[[f'bat100_s{i}', 'ty', [[S[120]+i*.15, 0], [S[122]+i*.15, 40]], [0]] for i in range(3)],
 ['pillow_x', 'sc', [[S[127]+.2, 0], [S[127]+.38, 1.15], [S[127]+.48, 1]], [0, -200]],
 ['sun_x', 'sc', [[S[131]+.1, 0], [S[131]+.28, 1.15], [S[131]+.38, 1]], [0, -200]],
 ['follow_h', 'sc', [[S[132]+.2, 1], [S[133], .85], [S[133]+.12, 1], [S[135], .85], [S[135]+.12, 1]], [120, 20]],
 ['follow_btn', 'sc', [[S[133], 1], [S[133]+.06, .9], [S[133]+.2, 1], [S[135], 1], [S[135]+.06, .9], [S[135]+.2, 1]], [0, 0]],
]
TAGS = [
 ['tfeind', 'FEIND NR. 1', '#e5312f', '#fff', 540, 300, -4, S[28], K(36)],
 ['talt', 'ALTERT!', '#e5312f', '#fff', 540, 300, 5, S[37], K(39)],
 ['tweni', 'WENIG HITZE ✓', '#2fb34a', '#fff', 540, 300, -4, S[45], K(47)],
 ['tlang', 'LANGSAMER', '#ff8a00', '#fff', 790, 330, 5, S[48], K(56)],
 ['tviel', 'VIEL STROM', '#ff8a00', '#fff', 540, 300, -4, S[57], K(59)],
 ['tbrems', 'BREMST AB', '#2f7bff', '#fff', 860, 330, 5, S[63], S[73]],
 ['twarm', 'AM WÄRMSTEN', '#e5312f', '#fff', 540, 300, -4, S[81], S[85]],
 ['tschief', 'SCHIEF = NOCH HEISSER', '#e5312f', '#fff', 540, 300, 3, S[85], S[92]],
 ['tset', 'EINSTELLUNGEN', '#2f7bff', '#fff', 540, 215, -4, S[115], K(118)],
 ['tstress', 'STRESS!', '#e5312f', '#fff', 540, 300, 5, S[120], K(127)],
]
RATE = [['r9', '9/10', '#2fb34a', S[53], K(56)], ['r7', '7/10', '#ff8a00', S[73], K(76)], ['r6', '6/10', '#e5312f', S[92], S[95]]]
ICONS = []
HEADS = [['hd0', 'TRICK?', '#2f7bff', S[13], S[21]], ['hd2', 'DER TRICK', '#2fb34a', S[95], K(98)+.6]]
QB = [[S[5], 195], [S[5]+.13, 560], [S[5]+.26, 880]]; QB_END = S[11]
POSE = [[0,'oben'],[S[4],'denken'],[S[10],'schock'],[S[11],'duda'],[S[21],'oben'],[S[28],'schock'],[S[36],'runter'],[S[39],'daumen'],[S[47],'zucken'],[S[53],'lachen'],
 [S[56],'oben'],[S[59],'schock'],[S[63],'denken'],[S[73],'zucken'],[S[76],'oben'],[S[85],'schock'],[S[92],'runter'],[S[95],'duda'],[S[102],'cool'],[S[104],'oben'],
 [S[118],'zucken'],[S[123],'runter'],[S[127],'schock'],[S[132],'duda']]
POSE = [[r(max(0, t-.04)), p] for t, p in POSE]
PUNCH = [S[0], S[28], S[39], S[56], S[76], S[98], S[102], S[118], S[132]]
SLOWZ = [[S[4], S[11]]]
SHAKE = [S[10], S[28], S[85]]
DISP = {53: '9/10', 54: '', 55: '', 73: '7/10', 74: '', 75: '', 92: '6/10', 93: '', 94: '', 102: '80%', 103: '', 118: '100%', 119: ''}
KEY = [0,1,3,10,13,28,37,39,42,46,52,53,56,57,60,72,73,76,81,85,92,98,102,106,109,115,118,120,127,131,132]
SFX = [('click',S[0],.45),('swish',K(1)-.05,.3),('swish',K(3)-.05,.3),('blubb',S[5],.5),('blubb2',S[5]+.13,.5),('blubb3',S[5]+.26,.5),('hit',S[10],.25),
 ('swish',K(26)-.05,.3),('hit',S[28],.25),('blubb3',S[37],.4),('click',K(39),.45),('blubb',S[43],.35),('clack',S[48],.3),('click',S[53],.45),
 ('swish',K(56)-.05,.3),('blubb2',S[60],.35),('clack',S[63],.3),('click',S[73],.4),('swish',K(76)-.05,.3),('blubb',S[81],.35),('hit',S[85],.2),('clack',S[92],.3),
 ('swish',K(98)-.05,.3),('click',S[102],.6),('blubb2',S[106],.4),('blubb3',S[109],.4),('clack',S[115],.3),('swish',K(118)-.05,.3),('hit',S[120],.2),
 ('stamp',S[127]+.2,.35),('stamp',S[131]+.1,.35),('click',S[133],.5),('click',S[135],.5)]
json.dump(dict(dur=A['dur'], words=[[w['word'], w['start'], w['end']] for w in W], ITEMS=ITEMS, STATES=[[r(t), {k: list(v) for k, v in st.items()}] for t, st in STATES],
  PUL=[[k, r(t)] for k, t in PUL], JIT=[[k, r(a), r(b)] for k, a, b in JIT], ANIM=[[a[0], a[1], [[r(t), v] for t, v in a[2]]] + a[3:] for a in ANIM],
  TAGS=[t[:7]+[r(t[7]), r(t[8])] for t in TAGS], RATE=[[a,b,c,r(d),r(e)] for a,b,c,d,e in RATE],
  ICONS=ICONS, HEADS=[h[:3]+[r(h[3]), r(h[4])] for h in HEADS], QB=[[r(t), x] for t, x in QB], QB_END=r(QB_END),
  POSE=POSE, PUNCH=[r(x) for x in PUNCH], SLOWZ=[[r(a), r(b)] for a, b in SLOWZ], SHAKE=[r(x) for x in SHAKE], DISP={str(k): v for k, v in DISP.items()}, KEY=KEY,
  SFX=[[k, r(t), v] for k, t, v in SFX]), open(f'{D}/plan.json', 'w'), ensure_ascii=False)
print('Plan Laden ok,', len(STATES), 'Bilder')
