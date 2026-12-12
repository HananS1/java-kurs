# Drehbuch v2 (kurze Hook): 5 Tech-Geschenke unter 50 € (Ranking)
import json, sys
D = sys.argv[1]
A = json.load(open(f'{D}/align.json')); W = A['words']; S = [w['start'] for w in W]
r = lambda x: round(x, 3)
K = lambda i: S[i] - .12
ITEMS = {k: k for k in ['gift', 'powerbank', 'tracker', 'speaker2', 'led', 'phones', 'cheap']}
ITEMS['gift2'] = 'gift'
CTA = [S[68]-.1, S[74]+.2]
STATES = [
 (S[0]-.06, {'gift': (540, 930, 1.05)}),
 (K(12), {'powerbank': (540, 880, 1.2)}),             # Platz 5
 (K(33), {'tracker': (540, 880, 1.05)}),              # Platz 4
 (K(61), {'gift2': (540, 880, 1.1)}),                 # Technik, die sich lohnt
 (K(75), {'speaker2': (540, 860, 1.1)}),              # Platz 3
 (K(95), {'led': (540, 880, 1.1)}),                  # Platz 2
 (K(109), {'phones': (540, 880, 1.1)}),               # Platz 1
 (K(137), {'cheap': (540, 880, 1.15)}),               # Tipp
]
PUL = [['gift', S[0]], ['gift', S[5]], ['powerbank', S[15]], ['tracker', S[36]], ['speaker2', S[79]], ['led', S[98]], ['phones', S[112]], ['cheap', S[147]]]
JIT = [['gift', S[9], S[9]+.5], ['cheap', S[150], S[151]+.6]]
ring = lambda p, t0, n: [[f'{p}_r{i}', 'op', sum([[[t0 + j*.9 + i*.18, 0], [t0 + j*.9 + i*.18 + .12, .9], [t0 + j*.9 + i*.18 + .55, 0]] for j in range(n)], [])] for i in range(3)]
pulse = lambda t0, n: sum([[[t0 + j*.5, 1], [t0 + j*.5 + .08, 1.06], [t0 + j*.5 + .25, 1]] for j in range(n)], [])
wav = lambda k, t0, n: sum([[[t0 + j*.5 + k*.1, .2], [t0 + j*.5 + k*.1 + .1, 1], [t0 + j*.5 + k*.1 + .4, .2]] for j in range(n)], [])
COLS = [S[103], S[103]+.6, S[103]+1.2, S[103]+1.8, S[103]+2.4]
def ledop(i):  # Farbe i an, wenn (Schritt % 3) == i
    kf = [[K(95), 1 if i == 0 else 0]]
    for n, t in enumerate(COLS, 1): kf += [[t, 1 if n % 3 == i else 0], [t+.05, 1 if n % 3 == i else 0]]
    return kf
ANIM = [
 ['gift_tag', 'sc', [[S[5], 0], [S[5]+.18, 1.2], [S[5]+.3, 1]], [0, 0]],
 ['gift_lid', 'ty', [[S[9]-.05, 0], [S[9]+.15, -80], [K(12), -80], [K(12)+.15, 0]], [0]],
 *[[f'powerbank_b{i}', 'op', [[S[24]+i*.35, .15], [S[24]+i*.35+.12, 1]]] for i in range(4)],
 *ring('tracker', S[51], 4),
 ['speaker2_body', 'sc', [[K(75), 1]] + pulse(S[79], 9), [0, 0]],
 *[[f'speaker2_w{k}', 'op', [[K(75), .2]] + wav(0, S[79], 9)] for k in range(2)],
 *[[f'led_s{i}', 'op', ledop(i)] for i in range(3)],
 ['phones_m', 'sc', [[S[114], 0], [S[114]+.18, 1.2], [S[114]+.3, 1]], [0, 0]],
 ['phones_n', 'op', [[K(109), 1], [S[126], 1], [S[128]+.2, 0]]],
]
TAGS = [
 ['t20', 'AB CA. 20 €', '#2fb34a', '#fff', 540, 300, -4, S[21], S[27]],
 ['t2x', '≈ 2× VOLL', '#2f7bff', '#fff', 540, 300, 4, S[28], K(33)],
 ['t30', 'CA. 30 €', '#2fb34a', '#fff', 540, 300, -4, S[42], S[56]],
 ['tand', 'ANDROID: GÜNSTIGER', '#ff8a00', '#fff', 540, 300, 3, S[57], K(61)],
 ['t35', 'CA. 35 €', '#2fb34a', '#fff', 540, 300, -4, S[87], S[89]],
 ['twf', 'WASSERFEST', '#2f7bff', '#fff', 540, 300, 4, S[89], K(95)],
 ['t20b', 'CA. 20 €', '#2fb34a', '#fff', 540, 300, -4, S[101], S[103]],
 ['tapp', 'FARBEN PER APP', '#a98ad8', '#fff', 540, 300, 4, S[103], K(109)],
 ['t30b', 'CA. 30 €', '#2fb34a', '#fff', 540, 300, -4, S[118], S[120]],
 ['tq20', 'Z.B. SOUNDCORE Q20i', '#2f7bff', '#fff', 540, 300, 3, S[120], S[132]],
 ['tstark', 'NICHT GANZ SO STARK', '#ff8a00', '#fff', 540, 300, -3, S[132], K(137)],
 ['tweg', 'FINGER WEG!', '#e5312f', '#fff', 540, 300, -4, S[140], S[148]],
 ['theiss', 'WIRD HEISS', '#e5312f', '#fff', 540, 300, 4, S[150], A['dur']+1],
]
HEADS = [['hd5', 'PLATZ 5', '#2f7bff', S[12], S[19]], ['hd4', 'PLATZ 4', '#2f7bff', S[33], S[40]], ['hd3', 'PLATZ 3', '#2f7bff', S[75], S[82]],
 ['hd2', 'PLATZ 2', '#2f7bff', S[95], S[99]], ['hd1', 'PLATZ 1', '#e5312f', S[109], S[116]], ['hdt', 'TIPP', '#e5312f', S[137], S[140]],
 ['hdq', 'PLATZ 1 = ?', '#e5312f', S[8], K(12)]]
POSE = [[0,'wow'],[S[7],'denken'],[S[10],'lachen'],[S[12],'daumen'],[S[23],'oben'],[S[33],'cool'],[S[49],'kratzen'],[S[56],'zucken'],[S[61],'was'],[S[68],'daumen'],
 [S[75],'lachen'],[S[89],'wow'],[S[95],'cool'],[S[103],'oben'],[S[109],'schock'],[S[114],'wow'],[S[125],'lachen'],[S[132],'zucken'],[S[137],'skeptisch'],[S[150],'panik'],[S[154],'runter']]
POSE = [[r(max(0, t-.04)), p] for t, p in POSE]
PUNCH = [S[0], S[9], S[13], S[34], S[76], S[96], S[111], S[140]]
SLOWZ = [[S[7], S[11]]]
SHAKE = [S[111], S[150]]
DISP = {6: '50 €', 7: '', 21: '20 €', 22: '', 17: '10.000 mAh', 18: '', 42: '30 €', 43: '', 87: '35 €', 88: '', 101: '20 €', 102: '', 118: '30 €', 119: '', 124: 'Q20i'}
KEY = [3, 5, 9, 13, 15, 21, 28, 34, 36, 42, 57, 69, 76, 79, 87, 89, 96, 98, 101, 111, 114, 115, 118, 127, 140, 147, 151]
SFX = [('click',S[0],.45),('pop',S[5],.4),('g_gift',S[9],.38),('swish',K(12),.3),('stamp',S[13],.25),('g_cash',S[21],.3),('swish',K(33),.3),('stamp',S[34],.25),('g_cash',S[42],.3),
 ('swish',K(61),.3),('pop',CTA[0]+.05,.45),('swish',CTA[1],.3),('swish',K(75),.3),('stamp',S[76],.25),('g_cash',S[87],.3),('swish',K(95),.3),('stamp',S[96],.25),
 ('swish',K(109),.3),('hit',S[111],.22),('pop',S[114],.35),('click',S[124],.4),('swish',K(137),.3),('clack',S[140],.3),('hit',S[150],.18)]
# Bewegte Bilder: eigener passender Sound (ElevenLabs-SFX, auf -18 LUFS normalisiert)
SFX += [('g_charge', S[24]-.05, .4)]                                  # Akku füllt sich
SFX += [('g_tracker', S[51], .35)]                                    # Tracker piept
SFX += [('g_melody', S[79], .32)]                                    # Lautsprecher spielt kleine Melodie
SFX += [('g_led', t, .35) for t in COLS]                              # LED-Farbwechsel
SFX += [('g_noise', S[126]-2.4, .4)]                                  # Lärm -> Stille
SFX += [('g_spark', S[150], .45)]                                     # wird heiß
TR = [('swish', .3), ('whoosh', .2), ('swish2', .28), ('slide', .16), ('swish3', .3), ('blubb2', .3)]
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
  POSE=POSE, PUNCH=[r(x) for x in PUNCH], SLOWZ=[[r(a), r(b)] for a, b in SLOWZ], SHAKE=[r(x) for x in SHAKE], DISP={str(k): v for k, v in DISP.items()}, KEY=KEY,
  SFX=[[k, r(t), v] for k, t, v in SFX], CTA=[r(x) for x in CTA]), open(f'{D}/plan.json', 'w'), ensure_ascii=False)
print('Plan Geschenke ok,', len(STATES), 'Bilder, CTA', CTA)
