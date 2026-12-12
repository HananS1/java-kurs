# Drehbuch: 5 Tech-Geschenke unter 50 € (Ranking)
import json, sys
D = sys.argv[1]
A = json.load(open(f'{D}/align.json')); W = A['words']; S = [w['start'] for w in W]
r = lambda x: round(x, 3)
K = lambda i: S[i] - .12
ITEMS = {k: k for k in ['gift', 'powerbank', 'tracker', 'speaker2', 'led', 'phones', 'cheap']}
ITEMS['gift2'] = 'gift'
CTA = [S[75]-.1, S[81]+.2]
STATES = [
 (S[0]-.06, {'gift': (540, 930, 1.05)}),
 (K(19), {'powerbank': (540, 880, 1.2)}),             # Platz 5
 (K(40), {'tracker': (540, 880, 1.05)}),              # Platz 4
 (K(68), {'gift2': (540, 880, 1.1)}),                 # Technik, die sich lohnt
 (K(82), {'speaker2': (540, 860, 1.1)}),              # Platz 3
 (K(102), {'led': (540, 880, 1.1)}),                  # Platz 2
 (K(116), {'phones': (540, 880, 1.1)}),               # Platz 1
 (K(144), {'cheap': (540, 880, 1.15)}),               # Tipp
]
PUL = [['gift', S[0]], ['gift', S[3]], ['powerbank', S[22]], ['tracker', S[43]], ['speaker2', S[86]], ['led', S[105]], ['phones', S[119]], ['cheap', S[154]]]
JIT = [['gift', S[11], S[11]+.5], ['cheap', S[157], S[158]+.6]]
ring = lambda p, t0, n: [[f'{p}_r{i}', 'op', sum([[[t0 + j*.9 + i*.18, 0], [t0 + j*.9 + i*.18 + .12, .9], [t0 + j*.9 + i*.18 + .55, 0]] for j in range(n)], [])] for i in range(3)]
pulse = lambda t0, n: sum([[[t0 + j*.5, 1], [t0 + j*.5 + .08, 1.06], [t0 + j*.5 + .25, 1]] for j in range(n)], [])
wav = lambda k, t0, n: sum([[[t0 + j*.5 + k*.1, .2], [t0 + j*.5 + k*.1 + .1, 1], [t0 + j*.5 + k*.1 + .4, .2]] for j in range(n)], [])
COLS = [S[110], S[110]+.6, S[110]+1.2, S[110]+1.8, S[110]+2.4]
def ledop(i):  # Farbe i an, wenn (Schritt % 3) == i
    kf = [[K(102), 1 if i == 0 else 0]]
    for n, t in enumerate(COLS, 1): kf += [[t, 1 if n % 3 == i else 0], [t+.05, 1 if n % 3 == i else 0]]
    return kf
ANIM = [
 ['gift_tag', 'sc', [[S[3], 0], [S[3]+.18, 1.2], [S[3]+.3, 1]], [0, 0]],
 ['gift_lid', 'ty', [[S[11]-.05, 0], [S[11]+.15, -80], [S[13], -80], [S[13]+.2, 0]], [0]],
 *[[f'powerbank_b{i}', 'op', [[S[31]+i*.35, .15], [S[31]+i*.35+.12, 1]]] for i in range(4)],
 *ring('tracker', S[58], 4),
 ['speaker2_body', 'sc', [[K(82), 1]] + pulse(S[86], 9), [0, 0]],
 *[[f'speaker2_w{k}', 'op', [[K(82), .2]] + wav(0, S[86], 9)] for k in range(2)],
 *[[f'led_s{i}', 'op', ledop(i)] for i in range(3)],
 ['phones_m', 'sc', [[S[121], 0], [S[121]+.18, 1.2], [S[121]+.3, 1]], [0, 0]],
 ['phones_n', 'op', [[K(116), 1], [S[133], 1], [S[135]+.2, 0]]],
]
TAGS = [
 ['t20', 'AB CA. 20 €', '#2fb34a', '#fff', 540, 300, -4, S[28], S[34]],
 ['t2x', '≈ 2× VOLL', '#2f7bff', '#fff', 540, 300, 4, S[35], K(40)],
 ['t30', 'CA. 30 €', '#2fb34a', '#fff', 540, 300, -4, S[49], S[63]],
 ['tand', 'ANDROID: GÜNSTIGER', '#ff8a00', '#fff', 540, 300, 3, S[64], K(68)],
 ['t35', 'CA. 35 €', '#2fb34a', '#fff', 540, 300, -4, S[94], S[96]],
 ['twf', 'WASSERFEST', '#2f7bff', '#fff', 540, 300, 4, S[96], K(102)],
 ['t20b', 'CA. 20 €', '#2fb34a', '#fff', 540, 300, -4, S[108], S[110]],
 ['tapp', 'FARBEN PER APP', '#a98ad8', '#fff', 540, 300, 4, S[110], K(116)],
 ['t30b', 'CA. 30 €', '#2fb34a', '#fff', 540, 300, -4, S[125], S[127]],
 ['tq20', 'Z.B. SOUNDCORE Q20i', '#2f7bff', '#fff', 540, 300, 3, S[127], S[139]],
 ['tstark', 'NICHT GANZ SO STARK', '#ff8a00', '#fff', 540, 300, -3, S[139], K(144)],
 ['tweg', 'FINGER WEG!', '#e5312f', '#fff', 540, 300, -4, S[147], S[155]],
 ['theiss', 'WIRD HEISS', '#e5312f', '#fff', 540, 300, 4, S[157], A['dur']+1],
]
HEADS = [['hd5', 'PLATZ 5', '#2f7bff', S[19], S[26]], ['hd4', 'PLATZ 4', '#2f7bff', S[40], S[47]], ['hd3', 'PLATZ 3', '#2f7bff', S[82], S[89]],
 ['hd2', 'PLATZ 2', '#2f7bff', S[102], S[106]], ['hd1', 'PLATZ 1', '#e5312f', S[116], S[123]], ['hdt', 'TIPP', '#e5312f', S[144], S[147]],
 ['hdq', 'PLATZ 1 = ?', '#e5312f', S[10], K(19)]]
POSE = [[0,'wow'],[S[9],'denken'],[S[16],'geld'],[S[19],'daumen'],[S[30],'oben'],[S[40],'cool'],[S[56],'kratzen'],[S[63],'zucken'],[S[68],'was'],[S[75],'daumen'],
 [S[82],'lachen'],[S[96],'wow'],[S[102],'cool'],[S[110],'oben'],[S[116],'schock'],[S[121],'wow'],[S[132],'lachen'],[S[139],'zucken'],[S[144],'skeptisch'],[S[157],'panik'],[S[161],'runter']]
POSE = [[r(max(0, t-.04)), p] for t, p in POSE]
PUNCH = [S[0], S[11], S[20], S[41], S[83], S[103], S[118], S[147]]
SLOWZ = [[S[9], S[18]]]
SHAKE = [S[118], S[157]]
DISP = {3: '50 €', 4: '', 16: '300 €', 17: '', 24: '10.000 mAh', 25: '', 28: '20 €', 29: '', 49: '30 €', 50: '', 94: '35 €', 95: '', 108: '20 €', 109: '', 125: '30 €', 126: '', 131: 'Q20i'}
KEY = [1, 3, 11, 16, 20, 22, 28, 35, 41, 43, 49, 64, 76, 83, 86, 94, 96, 103, 105, 108, 118, 121, 122, 125, 134, 147, 154, 158]
SFX = [('click',S[0],.45),('pop',S[3],.4),('blubb',S[11],.35),('swish',K(19),.3),('stamp',S[20],.25),('ding',S[28],.18),('swish',K(40),.3),('stamp',S[41],.25),('ding',S[49],.18),
 ('swish',K(68),.3),('pop',CTA[0]+.05,.45),('swish',CTA[1],.3),('swish',K(82),.3),('stamp',S[83],.25),('ding',S[94],.18),('swish',K(102),.3),('stamp',S[103],.25),
 ('swish',K(116),.3),('hit',S[118],.22),('pop',S[121],.35),('click',S[131],.4),('swish',K(144),.3),('clack',S[147],.3),('hit',S[157],.18)]
# Bewegte Bilder: eigener leiser Sound
SFX += [('rise', S[31]-.1, .14)] + [('tk', S[31]+i*.35, .1) for i in range(4)]                       # Akku füllt sich
SFX += [('blip', S[58]+j*.9, .1) for j in range(4)]                                                  # Tracker piept
SFX += [('blubb4', S[86]+j*.5, .14) for j in range(0, 9, 2)]                                         # Lautsprecher-Bass
SFX += [('blip', t, .08) for t in COLS]                                                              # LED-Farbwechsel
SFX += [('wind', K(116)+.1, .14), ('wind', S[130], .1), ('fall', S[133], .12)]                       # Lärm -> Stille
SFX += [('sizzle', S[157], .14)]                                                                     # wird heiß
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
