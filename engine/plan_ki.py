# Drehbuch: Lohnt sich ein KI-Abo? Jedes Abo bewertet (Format: Lohnt sich + Noten wie beim Konkurrenten)
import json, sys
D = sys.argv[1]
A = json.load(open(f'{D}/align.json')); W = A['words']; S = [w['start'] for w in W]
r = lambda x: round(x, 3)
K = lambda i: S[i] - .12
ITEMS = {k: k for k in ['kgrid', 'kfree', 'kgo', 'kplus', 'kgpro', 'kcpro', 'kperp', 'kgrok', 'kprofi', 'kschool', 'kchat', 'kall', 'kcloud', 'kcode', 'klimit', 'ksearch', 'kmoney', 'kfazit']}
ITEMS['kmoney2'] = 'kmoney'
CTA = [S[70]-.1, S[83]+.2]
STATES = [
 (S[0]-.06, {'kgrid': (540, 990, .86)}),
 (K(5), {'kmoney': (540, 920, 1.05)}),            # eins kostet über 200 €
 (K(10), {'kfree': (540, 900, 1.1)}),             # Gratis-Versionen
 (K(27), {'kgo': (540, 880, 1.2)}),               # ChatGPT Go
 (K(32), {'kchat': (540, 900, 1.1)}),             # mehr Nachrichten
 (K(36), {'kschool': (540, 900, 1.05)}),          # Schule
 (K(43), {'kplus': (540, 880, 1.2)}),             # ChatGPT Plus
 (K(48), {'kall': (540, 900, 1.05)}),             # Allround
 (S[51]-.2, {'kplus': (540, 880, 1.2)}),          # Note
 (K(54), {'kgpro': (540, 880, 1.2)}),             # Google AI Pro
 (K(62), {'kcloud': (540, 880, 1.15)}),           # 2 TB
 (S[67]-.2, {'kgpro': (540, 880, 1.2)}),          # Note
 (K(84), {'kcpro': (540, 880, 1.2)}),             # Claude Pro
 (K(89), {'kcode': (540, 900, 1.05)}),            # Texte und Code
 (K(95), {'klimit': (540, 860, 1.15)}),           # Limits
 (S[101]-.2, {'kcpro': (540, 880, 1.2)}),         # Note
 (K(104), {'kperp': (540, 880, 1.2)}),            # Perplexity
 (K(109), {'ksearch': (540, 900, 1.05)}),         # Netz + Quellen
 (S[117]-.2, {'kperp': (540, 880, 1.2)}),         # Note
 (K(120), {'kgrok': (540, 880, 1.2)}),            # SuperGrok
 (K(131), {'kprofi': (540, 860, 1.25)}),          # Profi-Abos
 (K(145), {'kmoney2': (540, 920, 1.05)}),         # über 200 €
 (S[155]-.2, {'kprofi': (540, 860, 1.25)}),       # Note
 (K(158), {'kfazit': (540, 985, 1.0)}),          # Fazit
]
PUL = [['kgrid', S[3]], ['kfree', S[17]], ['kgo', S[30]], ['kplus', S[46]], ['kgpro', S[58]], ['kcpro', S[87]], ['kperp', S[107]], ['kgrok', S[122]], ['kfazit', S[168]], ['kfazit', S[175]]]
JIT = [['klimit', S[97], S[100]+.4], ['kgrok', S[124], S[125]+.3]]
pulse = lambda t0, n: sum([[[t0 + j*.45, 1], [t0 + j*.45 + .08, 1.12], [t0 + j*.45 + .25, 1]] for j in range(n)], [])
FAN = [-50, -18, 18, 50]
ANIM = [
 ['kfree_z', 'sc', [[K(10), 0], [S[16]-.05, 0], [S[16]+.15, 1.2], [S[16]+.3, 1]] + pulse(S[17], 2), [0, 0]],
 *[[f'kchat_b{i}', 'op', [[K(32), 0], [K(32)+.1+i*.3, 0], [K(32)+.22+i*.3, 1]]] for i in range(3)],
 ['kschool_pen', 'rot', [[K(36), 0]] + [[K(36)+.15+j*.14, (8 if j % 2 else -8)] for j in range(8)] + [[K(36)+1.4, 0]], [0, 0]],
 *[[f'kall_t{i}', 'rot', [[K(48)+.1, -a], [K(48)+.55+i*.05, 0]], [0, 0]] for i, a in enumerate(FAN)],
 ['kcloud_ar', 'ty', [[K(62), -30]] + sum([[[S[63]+j*.5, -30], [S[63]+j*.5+.25, 25]] for j in range(4)], []) + [[S[66]+.4, 0]], [0]],
 ['klimit_bar', 'op', [[K(95), 1]] + sum([[[S[97]+j*.3, .25], [S[97]+j*.3+.15, 1]] for j in range(6)], [])],
 ['ksearch_m', 'tx', [[K(109)+.1, -260], [S[111], 0], [S[113], -40], [S[116], 0]]],
 *[[f'ksearch_q{i}', 'op', [[K(109), 0], [S[114]+i*.2, 0], [S[114]+i*.2+.1, 1]]] for i in range(3)],
 *[[f'kmoney_m{i}', 'ty', [[K(5)+i*.09, -500], [K(5)+i*.09+.22, 0]], [0]] for i in range(5)],
 *[[f'kmoney2_m{i}', 'ty', [[K(145)+i*.09, -500], [K(145)+i*.09+.22, 0]], [0]] for i in range(5)],
]
G, O, RD = '#2fb34a', '#ff8a00', '#e5312f'
TAGS = [
 ['tfree', 'REICHT MEISTENS', '#2f7bff', '#fff', 540, 300, -3, S[19], S[24]],
 ['tgo', 'CA. 8 €', G, '#fff', 540, 300, -4, S[29], S[32]],
 ['tgo2', 'MEHR NACHRICHTEN', '#2f7bff', '#fff', 540, 300, 3, S[32], S[36]],
 ['tplus', 'CA. 23 €', G, '#fff', 540, 300, -4, S[45], S[48]],
 ['tplus2', 'ALLROUNDER', '#2f7bff', '#fff', 540, 300, 3, S[48], S[51]-.2],
 ['tgpro', 'CA. 22 €', G, '#fff', 540, 300, -4, S[57], S[60]],
 ['tgpro2', '+ 2 TB SPEICHER', '#1c7cf4', '#fff', 540, 300, 3, S[63], S[67]-.2],
 ['tcpro', 'CA. 20 €', G, '#fff', 540, 300, -4, S[86], S[89]],
 ['tcpro2', 'TEXT + CODE', '#d97757', '#fff', 540, 300, 3, S[89], S[95]],
 ['tcpro3', 'SCHNELL VOLL', RD, '#fff', 540, 300, -3, S[97], S[101]-.2],
 ['tperp', 'CA. 20 €', G, '#fff', 540, 300, -4, S[106], S[109]],
 ['tperp2', 'MIT QUELLEN', '#20b8cd', '#fff', 540, 300, 3, S[114], S[117]-.2],
 ['tgrok', 'CA. 30 €', O, '#fff', 540, 300, -4, S[121], S[124]],
 ['tgrok2', 'KAUM BESSER', RD, '#fff', 540, 300, 3, S[125], S[128]],
 ['tprofi', 'ÜBER 200 € / MONAT', RD, '#fff', 540, 300, -3, S[145], S[150]],
 ['tprofi2', 'NUR FÜR PROFIS', '#555', '#fff', 540, 300, 3, S[150], S[155]-.2],
 ['tfz1', 'GRATIS STARTEN', G, '#fff', 540, 300, -3, S[162], S[164]],
 ['tfz2', 'MEHR? PRO ODER PLUS', '#2f7bff', '#fff', 540, 300, 3, S[164], A['dur']+1],
]
RATE = [['r1', '8/10', G, S[24], K(27)], ['r2', '7/10', G, S[40], K(43)], ['r3', '8/10', G, S[51], K(54)], ['r4', '9/10', G, S[67], S[70]-.15],
        ['r5', '7/10', G, S[101], K(104)], ['r6', '6/10', O, S[117], K(120)], ['r7', '4/10', RD, S[128], K(131)], ['r8', '1/10', RD, S[155], K(158)]]
HEADS = [['h0', 'JEDES KI-ABO', '#2f7bff', S[0], K(5)], ['h1', 'GRATIS', G, S[11], S[19]], ['h2', 'CHATGPT GO', '#111', S[27], S[29]],
 ['h3', 'CHATGPT PLUS', '#2f7bff', S[43], S[45]], ['h4', 'GOOGLE AI PRO', '#1c7cf4', S[54], S[57]], ['h5', 'CLAUDE PRO', '#d97757', S[84], S[86]],
 ['h6', 'PERPLEXITY', '#20b8cd', S[104], S[106]], ['h7', 'SUPERGROK', '#555', S[120], S[121]], ['h8', 'PROFI-ABOS', RD, S[131], S[145]],
 ['h9', "SO MACHST DU'S", RD, S[158], S[162]]]
QB = [[S[1], 880]]; QB_END = K(5)
POSE = [[0,'wow'],[S[5],'schock'],[S[10],'lachen'],[S[16],'daumen'],[S[27],'cool'],[S[32],'oben'],[S[36],'lachen'],[S[43],'wow'],[S[48],'daumen'],[S[54],'denken'],[S[62],'wow'],[S[67],'daumen'],
 [S[84],'cool'],[S[89],'oben'],[S[95],'kratzen'],[S[101],'denken'],[S[104],'skeptisch'],[S[109],'oben'],[S[117],'zucken'],[S[120],'skeptisch'],[S[124],'was'],[S[128],'runter'],
 [S[131],'denken'],[S[145],'schock'],[S[150],'zucken'],[S[155],'runter'],[S[158],'daumen'],[S[164],'lachen']]
POSE = [[r(max(0, t-.04)), p] for t, p in POSE]
PUNCH = [S[0], S[8], S[11], S[27], S[43], S[54], S[84], S[104], S[120], S[131], S[146], S[158]]
SLOWZ = [[S[5], S[9]]]
SHAKE = [S[8], S[146]]
DISP = {8: '200 €', 9: '', 24: '8/10', 25: '', 26: '', 30: '8 €', 31: '', 40: '7/10', 41: '', 42: '', 46: '23 €', 47: '', 51: '8/10', 52: '', 53: '', 58: '22 €', 59: '',
  63: '2 TB', 64: '', 67: '9/10', 68: '', 69: '', 87: '20 €', 88: '', 101: '7/10', 102: '', 103: '', 107: '20 €', 108: '', 117: '6/10', 118: '', 119: '', 122: '30 €', 123: '',
  128: '4/10', 129: '', 130: '', 146: '200 €', 147: '', 155: '1/10', 156: '', 157: ''}
KEY = [3, 8, 11, 17, 24, 27, 28, 30, 40, 43, 44, 46, 49, 51, 54, 56, 58, 63, 67, 76, 77, 84, 87, 97, 101, 104, 107, 117, 120, 122, 127, 128, 133, 146, 155, 163, 168, 170, 175, 176]
SFX = [('click', S[0], .45), ('stamp', S[1], .2), ('swish', K(5), .3), ('g_cash', S[8], .35), ('swish', K(10), .3), ('ding', S[16], .3),
 ('swish', K(27), .3), ('g_cash', S[30], .3), ('swish', K(32), .3), ('swish', K(36), .3), ('swish', K(43), .3), ('g_cash', S[46], .3), ('swish', K(48), .3),
 ('swish', K(54), .3), ('g_cash', S[58], .3), ('swish', K(62), .3), ('pop', CTA[0]+.05, .45), ('swish', CTA[1], .3),
 ('swish', K(84), .3), ('g_cash', S[87], .3), ('swish', K(89), .3), ('swish', K(95), .3), ('swish', K(104), .3), ('g_cash', S[107], .3), ('swish', K(109), .3),
 ('swish', K(120), .3), ('g_cash', S[122], .3), ('swish', K(131), .3), ('swish', K(145), .3), ('swish', K(158), .3), ('click', S[168], .4), ('click', S[175], .4)]
SFX += [('stamp', t[3], .28) for t in RATE]                                      # Noten-Stempel
SFX += [('blip', K(32)+.1+i*.3, .3) for i in range(3)]                           # Chat-Blasen
SFX += [('scratch', K(36)+.15, .3)]                                              # Stift schreibt
SFX += [('slide', K(48)+.1, .25)]                                                # Werkzeugfächer klappt auf
SFX += [('rise', S[63], .25)]                                                    # Download in die Cloud
SFX += [('key', K(89)+.2, .35), ('key2', K(89)+.45, .3), ('key', K(89)+.7, .3)]  # Tippen: Text + Code
SFX += [('zap', S[97], .3)]                                                      # Limit erreicht
SFX += [('pop2', S[114]+i*.2, .3) for i in range(3)]                             # Quellen erscheinen
SFX += [('g_cash', K(145)+.2, .35)]                                              # Geldstapel
SFX += [('hit', S[128], .18), ('hit', S[155], .2)]                               # schlechte Noten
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
  TAGS=[t[:7]+[r(t[7]), r(t[8])] for t in TAGS], RATE=[[a, b, c, r(d), r(e)] for a, b, c, d, e in RATE], ICONS=[], HEADS=[h[:3]+[r(h[3]), r(h[4])] for h in HEADS],
  QB=[[r(t), x] for t, x in QB], QB_END=r(QB_END), POSE=POSE, PUNCH=[r(x) for x in PUNCH], SLOWZ=[[r(a), r(b)] for a, b in SLOWZ], SHAKE=[r(x) for x in SHAKE],
  DISP={str(k): v for k, v in DISP.items()}, KEY=KEY, SFX=[[k, r(t), v] for k, t, v in SFX], CTA=[r(x) for x in CTA]), open(f'{D}/plan.json', 'w'), ensure_ascii=False)
print('Plan KI ok,', len(STATES), 'Bilder, CTA', [r(x) for x in CTA])
