# Drehbuch: 5 Fehler, durch die deine Passwörter geklaut werden (Format X Fehler, Anlass Obi-Datenleck)
import json, sys
D = sys.argv[1]
A = json.load(open(f'{D}/align.json')); W = A['words']; S = [w['start'] for w in W]
r = lambda x: round(x, 3)
K = lambda i: S[i] - .12
END = A['dur'] + 1
ITEMS = {k: k for k in ['obihack', 'samepw', 'pw123', 'pwname', 'twofa', 'leak', 'phish', 'obinever', 'update', 'vault', 'sfazit']}
ITEMS.update({'pw123b': 'pw123', 'obihack2': 'obihack', 'phish2': 'phish', 'twofa2': 'twofa'})
CTA = [S[70]-.1, S[83]+.2]
STATES = [
 (S[0]-.06, {'obihack': (540, 930, 1.0)}),        # Obi gehackt
 (K(13), {'samepw': (540, 920, 1.05)}),           # Fehler 1: gleiches Passwort
 (K(33), {'pw123': (540, 900, 1.05)}),            # Fehler 2: 123456
 (K(37), {'pwname': (540, 900, 1.0)}),            # Name + Geburtstag
 (K(41), {'pw123b': (540, 900, 1.05)}),           # beliebteste, <1 s
 (K(58), {'twofa': (540, 900, 1.0)}),             # Fehler 3: 2FA
 (K(70), {'obihack2': (540, 930, 1.0)}),          # neue Lecks -> folg mir
 (K(84), {'phish': (540, 940, 1.0)}),             # Fehler 4: Mails
 (K(92), {'leak': (540, 940, 1.05)}),             # Obi: Namen, Adressen, Bestellungen
 (K(100), {'phish2': (540, 940, 1.0)}),           # echte Bestellung
 (K(108), {'obinever': (540, 920, 1.0)}),         # Obi fragt nie
 (K(117), {'update': (540, 900, 1.05)}),          # Fehler 5: Updates
 (K(129), {'vault': (540, 900, 1.05)}),           # so machst du's / Passwort-Manager
 (K(134), {'twofa2': (540, 900, 1.0)}),           # 2FA an
 (K(137), {'sfazit': (540, 920, 1.1)}),           # nie auf Links
]
PUL = [['obihack', S[2]], ['samepw', S[18]], ['pwname', S[40]], ['twofa', S[61]], ['leak', S[99]], ['obinever', S[111]], ['update', S[120]], ['vault', S[133]], ['sfazit', S[142]]]
JIT = [['obihack2', S[75], S[75]+.4], ['phish2', S[106], S[106]+.4]]
pop = lambda id, t, k=1.2: [id, 'sc', [[t-.3, 0], [t-.05, 0], [t+.12, k], [t+.28, 1]], [0, 0]]
ANIM = [
 ['obihack_cr', 'op', [[S[0], 0], [S[2]-.05, 0], [S[2]+.1, 1]]],
 ['obihack_lk', 'ty', [[S[2], 0], [S[2]+.15, -30], [S[2]+.35, 0]], [0]],
 ['samepw_k', 'ty', [[K(13), 120], [K(15)+.2, 0]], [0]],
 ['samepw_l0', 'op', [[K(13), 0], [S[29]-.05, 0], [S[29]+.12, 1]]],
 ['samepw_l1', 'op', [[K(13), 0], [S[30]-.05, 0], [S[30]+.12, 1]]],
 ['samepw_l2', 'op', [[K(13), 0], [S[32]-.05, 0], [S[32]+.12, 1]]],
 ['pw123_x', 'op', [[K(33), 0]]],
 ['pw123_sw', 'op', [[K(33), 0]]],
 ['pw123b_x', 'op', [[K(41), 0], [S[52]-.05, 0], [S[52]+.1, 1]]],
 pop('pw123b_sw', S[55]),
 pop('twofa_s', S[64], 1.25),
 ['twofa_c', 'op', [[K(58), 0], [S[60], 0], [S[60]+.15, 1]]],
 ['twofa2_s', 'sc', [[K(134), 1]], [0, 0]],
 ['obihack2_cr', 'op', [[K(70), 1]]],
 ['phish_h', 'ty', [[K(84), -260], [S[89], -260], [S[90]+.2, 0]], [0]],
 ['phish2_h', 'ty', [[K(100), 0], [S[104], 0], [S[104]+.15, -30], [S[104]+.3, 0]], [0]],
 pop('leak_c0', S[95]), pop('leak_c1', S[96]), pop('leak_c2', S[98]), pop('leak_c3', S[99]),
 pop('obinever_b', S[111]),
 ['update_bar', 'op', [[K(117), 0], [S[119], 0], [S[121], .4], [S[124], 1]]],
 pop('update_x', S[124], 1.3),
 ['vault_d', 'rot', [[K(129), 0], [S[133], 0], [S[133]+.5, 120], [S[133]+.8, 90]], [0, 0]],
]
TAGS = [
 ['t0', 'DATENLECK BEI OBI', '#ff7a00', '#fff', 540, 300, -3, S[2], K(13)],
 ['t1', 'EIN PASSWORT FÜR ALLES', '#e5312f', '#fff', 540, 300, 3, S[19], K(33)],
 ['t2', 'PLATZ 1 IN DEUTSCHLAND', '#e5312f', '#fff', 540, 300, -3, S[46], S[52]],
 ['t2b', 'GEKNACKT IN < 1 SEKUNDE', '#e5312f', '#fff', 540, 300, 3, S[52], K(58)],
 ['t3', 'PASSWORT REICHT NICHT', '#2fb34a', '#fff', 540, 300, -3, S[64], CTA[0]],
 ['t4', 'ECHTE DATEN', '#e5312f', '#fff', 540, 300, 3, S[90], K(92)],
 ['t4b', 'MIT DEINER ECHTEN BESTELLUNG', '#e5312f', '#fff', 540, 300, -3, S[106], K(108)],
 ['t5', 'THUNDERBIRD-UPDATE', '#2f7bff', '#fff', 540, 300, 3, S[121], K(129)],
]
HEADS = [['h1', 'FEHLER 1', '#e5312f', S[13], S[19]], ['h2', 'FEHLER 2', '#e5312f', S[33], S[46]], ['h3', 'FEHLER 3', '#e5312f', S[58], S[64]],
 ['h4', 'FEHLER 4', '#e5312f', S[84], S[90]], ['h5', 'FEHLER 5', '#e5312f', S[117], S[121]], ['h6', "SO MACHST DU'S", '#2fb34a', S[129], END]]
POSE = [[0, 'schock'], [S[6], 'oben'], [S[13], 'denken'], [S[23], 'schock'], [S[29], 'runter'], [S[33], 'lachen'], [S[37], 'skeptisch'], [S[41], 'oben'],
 [S[52], 'schock'], [S[58], 'denken'], [S[64], 'daumen'], [S[70], 'was'], [S[77], 'cool'], [S[84], 'skeptisch'], [S[92], 'schock'], [S[100], 'runter'],
 [S[108], 'oben'], [S[111], 'zucken'], [S[117], 'kratzen'], [S[121], 'wow'], [S[129], 'oben'], [S[133], 'daumen'], [S[137], 'cool']]
POSE = [[r(max(0, t-.04)), p] for t, p in POSE]
PUNCH = [S[0], S[2], S[13], S[33], S[41], S[58], S[77], S[84], S[93], S[111], S[117], S[124], S[129]]
SLOWZ = [[S[3], S[12]]]
SHAKE = [S[2], S[52]]
DISP = {6: '5', 14: '1', 34: '2', 59: '3', 85: '4', 118: '5', 35: '123456', 41: '123456', 124: '121', 61: '2-FAKTOR', 133: 'MANAGER', 134: '2-FAKTOR'}
KEY = [0, 2, 7, 11, 18, 24, 30, 32, 35, 40, 41, 46, 57, 61, 69, 75, 77, 90, 93, 98, 107, 111, 116, 119, 124, 133, 134, 142]
SFX = [('zap', S[2], .25), ('clack', S[2]+.1, .3), ('swish', K(13), .3), ('g_keys', K(13)+.2, .3), ('tick', S[29], .3), ('tick', S[30], .3), ('tick', S[32], .3),
 ('swish', K(33), .3), ('click', S[35], .4), ('swish', K(37), .3), ('pop', S[40], .3), ('swish', K(41), .3), ('scratch', S[52], .3), ('tick', S[55], .35),
 ('swish', K(58), .3), ('blip', S[60], .3), ('ding', S[64], .3), ('swish', K(70), .3), ('pop', CTA[0]+.05, .45), ('swish', CTA[1], .3),
 ('swish', K(84), .3), ('whoosh', S[89], .2), ('swish', K(92), .3), ('pop2', S[95], .3), ('pop2', S[96], .3), ('pop2', S[98], .3), ('pop2', S[99], .3),
 ('swish', K(100), .3), ('swish', K(108), .3), ('pop', S[111], .35), ('swish', K(117), .3), ('rise', S[119], .22), ('stamp', S[124], .3),
 ('swish', K(129), .3), ('clack', S[133], .35), ('swish', K(134), .3), ('ding', S[135], .3), ('swish', K(137), .3), ('click', S[142], .4)]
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
print('Plan Passwort ok,', len(STATES), 'Bilder, CTA', [r(x) for x in CTA])
