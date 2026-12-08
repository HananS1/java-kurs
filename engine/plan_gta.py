# Drehbuch für das GTA-6-Video: was passiert bei welchem Wort. Erzeugt plan.json für die Engine.
import json, sys
D = sys.argv[1]
A = json.load(open(f'{D}/align.json')); W = A['words']; S = [w['start'] for w in W]; E = [w['end'] for w in W]
r = lambda x: round(x, 3)
# --- Produkt-Zustände: Zeit -> {item: (x, y, s)}; fehlt ein Item = nicht im Bild ---
three = {'xs': (195, 820, .8), 'xx': (540, 820, .8), 'ps': (885, 820, .8)}
low = {'xs': (230, 900, .62), 'xx': (540, 900, .62), 'ps': (850, 900, .62)}
STATES = [
 (S[0]-.06, {'xs': (540, 820, 1.05)}),
 (S[3]+.02, {'xs': (300, 820, .95), 'xx': (780, 820, .95)}),
 (S[6]+.02, three),
 (S[7], low),
 (S[11]-.06, {**low, 'gta': (540, 470, .75)}),
 (S[14], three),
 (S[42], {'xs': (540, 870, 1.15)}),
 (S[83]-.04, {'ps': (540, 900, 1.0)}),
 (S[107]-.04, {'xx': (540, 890, 1.05)}),
 (S[140], {'xx': (290, 880, .82), 'pp': (790, 880, .82)}),
]
# --- Puls, wenn ein Produkt genannt wird ---
PUL = [['xs', S[2]], ['xx', S[4]], ['ps', S[6]], ['gta', S[11]], ['gta', S[12]], ['xs', S[31]], ['xx', S[32]-.08], ['ps', S[32]], ['xs', S[47]], ['ps', S[84]], ['xx', S[109]], ['xx', S[138]], ['pp', S[147]]]
# --- Wackeln (ruckelt) ---
JIT = [['ps', S[101], S[101]+.6], ['xs', S[64], S[64]+.45]]
# --- Schilder/Tags: id, Text, Hintergrund, Textfarbe, x, y, Drehung, von, bis ---
X = 99
TAGS = [
 ['t30', '30 FPS', '#ffd60a', '#111', 540, 250, -4, S[35], S[42]],
 ['tmax', 'MAX!', '#e5312f', '#fff', 230, 340, 8, S[37], S[42]],
 ['tgun', '€ GÜNSTIG', '#2fb34a', '#fff', 830, 380, 6, S[51], S[56]],
 ['t720', '720P', '#e5312f', '#fff', 830, 420, 5, S[61], S[80]],
 ['t25', '25 FPS', '#ff8a00', '#fff', 250, 400, -6, S[67], S[80]],
 ['t20', '20 FPS', '#e5312f', '#fff', 250, 560, -3, S[73], S[80]],
 ['t1440', '1440P', '#2fb34a', '#fff', 840, 380, 5, S[87], S[104]],
 ['trk', 'RUCKLER', '#e5312f', '#fff', 250, 560, -5, S[101], S[104]],
 ['tstab', 'STABIL ✓', '#2fb34a', '#fff', 830, 400, 5, S[116], S[130]],
 ['t120', '120 HZ', '#2f7bff', '#fff', 250, 420, -5, S[120], S[130]],
 ['tvrr', 'VRR', '#2f7bff', '#fff', 250, 560, -3, S[124], S[130]],
 ['ttip', 'MEIN TIPP', '#ffd60a', '#111', 840, 470, -3, S[133], S[140]],
 ['tpro', 'AM STABILSTEN', '#a98ad8', '#fff', 720, 250, 4, S[148], X],
]
# große Bewertungen
RATE = [['r4', '4/10', '#e5312f', S[80], S[83]], ['r8', '8/10', '#ff8a00', S[104], S[107]], ['r9', '9/10', '#2fb34a', S[130], S[133]]]
# Icons: id, Art, x, y, von, bis
ICONS = [['imute', 'mute', 830, 620, S[78], S[80]], ['iboom', 'boom', 250, 400, S[100], S[104]], ['icrown', 'crown', 540, 250, S[133]+.15, S[140]]]
# Überschriften + ?/10 aus dem Hook
HEADS = [['hd2', 'FALLE?', '#e5312f', S[21], S[22]], ['hd3', 'FALLE!', '#e5312f', S[56], S[58]]]
QB = [[S[27], 195], [S[27]+.13, 540], [S[27]+.26, 885]]; QB_END = S[30]
# --- Posen ---
POSE = [[0,'oben'],[S[7],'denken'],[S[14],'duda'],[S[21],'schock'],[S[22],'daumen'],[S[30],'oben'],[S[37],'zucken'],[S[42],'denken'],[S[51],'geld'],[S[56],'schock'],
 [S[58],'runter'],[S[74],'denken'],[S[78],'zucken'],[S[80],'runter'],[S[83],'oben'],[S[90],'daumen'],[S[94],'denken'],[S[100],'schock'],[S[104],'zucken'],
 [S[107],'oben'],[S[114],'daumen'],[S[117],'denken'],[S[125],'cool'],[S[130],'lachen'],[S[133],'cool'],[S[140],'geld'],[S[145],'daumen'],[S[153],'duda']]
POSE = [[r(max(0, t-.04)), p] for t, p in POSE]
# --- Kamera: Zoom-Puls, langsamer Zoom, Wackler ---
PUNCH = [S[7], S[30], S[42], S[83], S[107], S[133], S[140]]
SLOWZ = [[S[14], S[22]]]
SHAKE = [S[21], S[56]]
# --- Untertitel: Anzeige-Text (leer = Wort weglassen) + gelbe Schlüsselwörter ---
DISP = {61: '720P', 62: '', 67: '25', 73: '20', 35: '30', 87: '1440P', 88: '', 120: '120', 80: '4/10', 104: '8/10', 130: '9/10', 82: '', 106: '', 132: '', 81: '', 105: '', 131: ''}
KEY = [2,4,6,11,12,21,29,35,36,47,51,56,61,67,73,78,80,82,84,87,92,101,104,106,109,116,120,124,130,132,138,146,147,152]
# --- Sounds: sanft, abwechselnd, nicht bei allem ---
SFX = [('swish',S[0]-.1,.35),('click',S[3]+.03,.45),('blubb',S[6]+.04,.55),('swish',S[11]-.1,.3),('clack',S[12],.18),('hit',S[21],.28),
 ('blubb',S[27],.5),('blubb2',S[27]+.13,.5),('blubb3',S[27]+.26,.5),('blubb',S[35],.5),('swish',S[42]-.05,.32),('click',S[51],.45),('hit',S[56],.28),
 ('blubb2',S[67],.45),('click',S[78],.5),('clack',S[80],.3),('swish',S[83]-.08,.32),('blubb3',S[87],.45),('hit',S[100],.18),('clack',S[104],.3),
 ('swish',S[107]-.08,.32),('click',S[116],.45),('blubb',S[120],.45),('clack',S[130],.3),('blubb3',S[133]+.15,.5),('swish',S[140]-.05,.32),('click',S[148],.4)]
json.dump(dict(dur=A['dur'], words=[[w['word'], w['start'], w['end']] for w in W], STATES=[[r(t), {k: list(v) for k, v in st.items()}] for t, st in STATES],
  PUL=[[k, r(t)] for k, t in PUL], JIT=[[k, r(a), r(b)] for k, a, b in JIT], TAGS=[t[:7]+[r(t[7]), r(t[8])] for t in TAGS], RATE=[[a,b,c,r(d),r(e)] for a,b,c,d,e in RATE],
  ICONS=[i[:4]+[r(i[4]), r(i[5])] for i in ICONS], HEADS=[h[:3]+[r(h[3]), r(h[4])] for h in HEADS], QB=[[r(t), x] for t, x in QB], QB_END=r(QB_END),
  POSE=POSE, PUNCH=[r(x) for x in PUNCH], SLOWZ=[[r(a), r(b)] for a, b in SLOWZ], SHAKE=[r(x) for x in SHAKE], DISP={str(k): v for k, v in DISP.items()}, KEY=KEY,
  SFX=[[k, r(t), v] for k, t, v in SFX]), open(f'{D}/plan.json', 'w'), ensure_ascii=False)
print('Plan ok')
