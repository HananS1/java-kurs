"""Totengräber story (7.52 s .. 50.9 s): sets street / church / cemetery+hut, one camera.
usage: blender -b -P story_tg.py -- list
       blender -b -P story_tg.py -- still <shot|all> u0 u1 ...
       blender -b -P story_tg.py -- anim f0 f1          (-> story_tg/b_####.png)
"""
import bpy, bmesh, math, random, os, sys, json
from mathutils import Vector, Euler, Matrix

HERE = os.path.dirname(os.path.abspath(__file__))
argv = sys.argv[sys.argv.index('--') + 1:]
MODE = argv[0]
FPS = 30

# ---------------- timeline ----------------
WT = json.load(open(os.path.join(HERE, '..', 'v2', 'aud', 'words_v2.json')))
def ws(i): return WT[i][1]
CUTS = [('town', 15), ('cross', 17), ('digger', 21), ('hand', 26), ('church', 31), ('moon', 35), ('wheel', 36),
        ('doors', 39), ('lift', 46), ('cartup', 52), ('cemetery', 56), ('dig', 63), ('pit', 68), ('crosses', 70),
        ('graves', 75), ('tired', 78), ('whisper', 83), ('eyes', 87), ('well', 92), ('mob', 96), ('window', 106),
        ('door', 114), ('burst', 117)]
START = 7.52
SHOTS = []
for k, (n, wi) in enumerate(CUTS):
    SHOTS.append([n, START if k == 0 else ws(wi) - 0.12, None])
for k in range(len(SHOTS) - 1): SHOTS[k][2] = SHOTS[k + 1][1]
SHOTS[-1][2] = 54.6
SHOTS.append(['final', 54.6, 60.0])
def shot_at(t):
    for n, a, b in SHOTS:
        if a <= t < b: return n, a, b
    return SHOTS[-1]
if MODE == 'list':
    for n, a, b in SHOTS: print('SHOT %-9s %6.2f %6.2f  f%d-%d  %.2fs' % (n, a, b, round(a * 30), round(b * 30), b - a))
    sys.exit(0)

bpy.ops.wm.read_factory_settings(use_empty=True)
exec(open(os.path.join(HERE, 'doc_lib.py')).read())
M_METAL = principled('metal', (0.06, 0.06, 0.065), rough=0.35, metal=0.9)
S = bpy.context.scene
S.render.fps = FPS
S.render.resolution_x, S.render.resolution_y = 1080, 1920
S.render.resolution_percentage = int(os.environ.get('PCT', '100'))
S.render.engine = 'BLENDER_EEVEE'
E = S.eevee
E.taa_render_samples = 12
E.use_bloom = True; E.bloom_threshold = 0.8; E.bloom_intensity = 0.07; E.bloom_radius = 6
E.use_ssr = True; E.use_gtao = True; E.gtao_distance = 0.6
E.use_volumetric_lights = True; E.volumetric_tile_size = '8'; E.volumetric_samples = 32; E.volumetric_end = 60
E.use_soft_shadows = True; E.shadow_cube_size = '1024'; E.shadow_cascade_size = '2048'
S.view_settings.view_transform = 'Standard'
exec(open(os.path.join(HERE, 'world_lib.py')).read())
exec(open(os.path.join(HERE, 'figs3d.py')).read())

def clamp(x, a, b): return max(a, min(b, x))
def easeIO(u):
    u = clamp(u, 0, 1); return 4 * u ** 3 if u < .5 else 1 - (-2 * u + 2) ** 3 / 2
def ease3(u): u = clamp(u, 0, 1); return 1 - (1 - u) ** 3
def lerp(a, b, u): return a + (b - a) * u
def vlerp(a, b, u): return Vector(a).lerp(Vector(b), u)
def look(obj, at):
    d = Vector(at) - obj.location; obj.rotation_mode = 'QUATERNION'; obj.rotation_quaternion = d.to_track_quat('-Z', 'Y')
def empty(name, loc=(0, 0, 0), parent=None):
    o = bpy.data.objects.new(name, None); link(o); o.location = loc
    if parent: o.parent = parent
    return o
def point(loc, col, en, soft=.2, parent=None):
    bpy.ops.object.light_add(type='POINT', location=loc); L = bpy.context.object
    L.data.color = col; L.data.energy = en; L.data.shadow_soft_size = soft
    if parent: L.parent = parent
    return L
def spot(loc, at, col, en, size=40, blend=.6):
    bpy.ops.object.light_add(type='SPOT', location=loc); L = bpy.context.object
    L.data.color = col; L.data.energy = en; L.data.spot_size = math.radians(size); L.data.spot_blend = blend
    look(L, at); return L

# ---------------- materials ----------------
M_LINEN = noise_color('linen', (0.32, 0.29, 0.24), (0.55, 0.5, 0.42), scale=8, bump=0.5, bscale=150)
M_PLANK = noise_color('plank', (0.05, 0.03, 0.015), (0.13, 0.08, 0.04), scale=2, bump=0.1, bscale=40)
M_BEAM = noise_color('beam', (0.03, 0.018, 0.01), (0.08, 0.05, 0.025), scale=5, bump=0.15, bscale=60)
M_DOOR = noise_color('doorw', (0.05, 0.03, 0.017), (0.14, 0.09, 0.05), scale=3, bump=0.25, bscale=60)
M_PAINT = principled('chalkcross', (0.85, 0.82, 0.75), rough=0.9, emis=(1, .95, .85), es=0.15)
M_DIRT = noise_color('dirtg', (0.04, 0.03, 0.02), (0.13, 0.095, 0.06), scale=3, bump=0.6, bscale=40)
M_GRASS = noise_color('grassg', (0.03, 0.04, 0.02), (0.09, 0.1, 0.05), scale=2, bump=0.4, bscale=90)
M_CROSS = noise_color('crossw', (0.04, 0.028, 0.018), (0.12, 0.085, 0.05), scale=4, bump=0.2, bscale=50)
M_FLOORS = noise_color('floorstone', (0.06, 0.055, 0.05), (0.17, 0.155, 0.14), scale=2, bump=0.3, bscale=30)
M_CWALL = noise_color('churchwall', (0.12, 0.11, 0.1), (0.28, 0.26, 0.23), scale=1.5, bump=0.25, bscale=15)
M_WATER = principled('water', (0.004, 0.006, 0.008), rough=0.03, spec=1.0)
M_GLASSW = emission('glassw', (0.35, 0.45, 0.8), 1.4)
M_EYEG = principled('eyeg', (0.05, 0.02, 0.0), rough=0.05, emis=(1.0, 0.35, 0.06), es=3.0)
M_CANDLEF = emission('candlef', (1.0, 0.55, 0.15), 18.0)

rnd = random.Random(23)
cam_d = bpy.data.cameras.new('cam'); cam_d.sensor_fit = 'VERTICAL'; cam_d.sensor_height = 36
CAM = bpy.data.objects.new('cam', cam_d); link(CAM); S.camera = CAM
WBG = world_bg((0.004, 0.006, 0.014), 0.02, (0.7, 0.8, 1.0))
SETS = {}
def collect(name):
    before = set(S.objects)
    def done(): SETS[name] = [o for o in S.objects if o not in before]
    return done

# ---------------- characters ----------------
PAL = [(.16, .1, .06), (.1, .09, .08), (.2, .14, .09), (.13, .06, .04), (.07, .08, .1), (.18, .16, .12)]
def villager(tag, k, torch_=False, female=None):
    r = random.Random(k * 7 + 3)
    skin = fm('skin', (.42, .26, .18), .55, bump=(30., .05))
    col = PAL[k % len(PAL)]; m = fm('vc%d' % (k % len(PAL)), col, .85, bump=(4., .12))
    fem = r.random() < .45 if female is None else female
    prof = [(0, .4), (.4, .36), (.8, .31), (1.1, .28), (1.38, .23), (1.47, .1)] if fem else [(.62, .24), (.85, .28), (1.1, .28), (1.36, .23), (1.47, .1)]
    root, head, parts, hp = person(tag, prof, m, skin, 8, .08, legs=None if fem else fm('vleg', (.06, .05, .04), .8),
                                   beard=None if fem or r.random() < .5 else fm('vbeard', (.09, .06, .04), .9))
    hat = r.random()
    if fem: hp.append(sph(.14, (0, .03, .1), fm('shawl%d' % (k % 3), [(.3, .27, .22), (.2, .12, .08), (.12, .12, .14)][k % 3], .9), (1.02, 1.0, 1.18)))
    elif hat < .5:
        hp.append(sph(.12, (0, .01, .14), fm('vcap', (.08, .06, .05), .8), (1.05, 1.05, .6)))
    else:
        hp.append(cyl(.2, .02, (0, 0, .19), fm('vhat', (.04, .035, .03), .7), v=40)); hp.append(sph(.12, (0, 0, .2), fm('vhat', (.04, .035, .03), .7), (1, 1, .7)))
        hp.append(sph(.1, (0, .03, .09), fm('vhair', (.07, .045, .03), .9), (1.1, 1.05, .8)))
    fl = L = None
    if torch_:
        parts.append(cone_between('vt_' + tag, (.33, -.17, .78), (.38, -.26, 1.85), .018, .022, M_WOOD, 8))
        fl = sph(.07, (.385, -.265, 1.94), M_FLAME, (1, 1, 1.9)); parts.append(fl)
        L = point((.39, -.3, 2.05), (1, .42, .1), 220, .1); parts.append(L)
    for p in parts:
        if p.parent is None: p.parent = root
    for p in hp: p.parent = head
    root['parts'] = [p.name for p in parts + hp]
    return root, head, fl, L

def build_cart(tag):
    C = empty('cart_' + tag)
    add_box((1.3, 2.2, .12), (0, 0, .75), M_PLANK).parent = C
    for sx in (-1, 1): add_box((.06, 2.2, .35), (sx * .65, 0, .95), M_PLANK).parent = C
    wl = []
    for sx in (-1, 1):
        w = add_cyl(.55, .08, (sx * .74, -.2, .55), M_BEAM, 40); w.rotation_euler = (0, math.radians(90), 0); w.parent = C; wl.append(w)
        for k in range(6):
            sp = add_box((.03, .05, 1.0), (0, 0, 0), M_BEAM); sp.parent = w; sp.rotation_euler = (0, 0, 0)
            sp.location = (0, 0, 0); sp.rotation_mode = 'XYZ'; sp.rotation_euler = (0, 0, 0)
            sp.matrix_parent_inverse = Matrix.Identity(4); sp.rotation_euler = (0, 0, math.radians(30 * k))
        hub = add_cyl(.09, .14, (0, 0, 0), M_METAL, 16); hub.parent = w; hub.matrix_parent_inverse = Matrix.Identity(4)
        rim = bpy.ops.mesh.primitive_torus_add(major_radius=.53, minor_radius=.035, location=(0, 0, 0)); rr = bpy.context.object
        rr.data.materials.append(M_METAL); rr.parent = w; rr.matrix_parent_inverse = Matrix.Identity(4)
    for sx in (-1, 1): add_box((.05, 1.4, .05), (sx * .4, -1.8, .8), M_BEAM).parent = C
    return C, wl
def bundle(r=None):
    b = sph(.3, (0, 0, 0), M_LINEN, (.62, 1.55, .42))
    for k in range(3):
        bpy.ops.mesh.primitive_torus_add(major_radius=.24, minor_radius=.018, location=(0, -.25 + k * .25, 0))
        t_ = bpy.context.object; t_.rotation_euler = (math.radians(90), 0, 0); t_.scale = (.82, 1, .62)
        t_.data.materials.append(fm('rope', (.2, .15, .08), .9, bump=(40., .4))); t_.parent = b; t_.matrix_parent_inverse = Matrix.Identity(4)
    return b
def vis(o, v=True):
    o.hide_render = not v
    for c in o.children_recursive: c.hide_render = not v

# ================== SET street (origin) ==================
d = collect('street')
B = Builder(); facade_row(B, -1, -14, 46, rnd); facade_row(B, 1, -14, 46, rnd); B.build('city')
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 16, 0)); st = bpy.context.object
st.scale = (5.2, 64, 1); bpy.ops.object.transform_apply(scale=True); st.data.materials.append(M_COBBLE)
for k, y in enumerate(range(-6, 40, 8)): torch((-1 if k % 2 == 0 else 1) * 2.15, y + 2, 3.0, -1 if k % 2 == 0 else 1)
# church tower closing the street
TB = Builder(); TB.box(M_STONE, (0, 52, 14), (7, 7, 28)); TB.box(M_STONE, (0, 52, 28.6), (7.6, 7.6, .8))
TB.box(M_WINLIT, (0, 48.45, 20), (1.0, .1, 2.6)); TB.box(M_WIN, (0, 48.45, 24.5), (1.4, .1, 2.2)); TB.build('tower')
bpy.ops.mesh.primitive_cone_add(radius1=4.4, radius2=0, depth=11, vertices=8, location=(0, 52, 34.5)); sp_ = bpy.context.object; sp_.data.materials.append(M_ROOF)
MOONL = moon(1.6)
bpy.ops.mesh.primitive_uv_sphere_add(radius=6, location=(-5, 160, 80)); MD = bpy.context.object; MD.data.materials.append(emission('moondisc', (.75, .85, 1.0), 6.0))
fg = point((0, 40, 4), (1, .3, .06), 2500, 3)
# street doors on the left facade with bundles
DOORS = []; BUNDLES_ST = []
for k, y in enumerate([3.0, 8.0, 13.0, 18.0]):
    dr = add_box((.14, 1.2, 2.3), (-2.2, y, 1.15), M_DOOR); DOORS.append(dr)
    for zz in (.5, 1.6): add_box((.03, 1.25, .08), (-2.12, y, zz), M_METAL)
    if k == 1:
        add_box((.02, .12, 1.0), (-2.12, y, 1.35), M_PAINT); add_box((.02, .8, .12), (-2.12, y, 1.55), M_PAINT)
    b = bundle(); b.location = (-1.7, y + .2, .14); b.rotation_euler = (0, 0, math.radians(rnd.uniform(-20, 20))); BUNDLES_ST.append(b)
CANW = point((-2.6, 8.6, 3.0), (1, .5, .15), 60, .1)
# well
WX, WY = 1.2, 24.0
WELL = empty('well', (WX, WY, 0))
wr = add_cyl(.75, .8, (WX, WY, .4), M_STONE, 32); wi_ = add_cyl(.6, .82, (WX, WY, .42), M_WATER, 32)
wl_ = add_cyl(.58, .01, (WX, WY, .25), M_WATER, 32)
for sx in (-1, 1): add_box((.1, .1, 1.6), (WX + sx * .7, WY, 1.4), M_BEAM)
add_box((1.6, .08, .08), (WX, WY, 2.1), M_BEAM)
BUCKET = add_cyl(.14, .22, (WX, WY, 1.4), M_PLANK, 16)
ROPE = add_cyl(.008, 1.0, (WX, WY, 1.8), fm('rope', (.2, .15, .08), .9, bump=(40., .4)), 6)
# cart + gravedigger hero
CART, WHEELS = build_cart('st')
CB = []
for k in range(6):
    b = bundle(); b.parent = CART; b.matrix_parent_inverse = Matrix.Identity(4)
    b.location = ((-.28 if k % 2 else .28), -.7 + (k // 2) * .7, 1.0 + (k // 4) * .25); b.rotation_euler = (0, 0, rnd.uniform(-.2, .2)); CB.append(b)
GD, GDH = build_fig('TOTENGRÄBER', 'hero', M_EYEG)
GDL = point((0, 0, 0), (1, .55, .2), 25, .05); GDL.parent = GD; GDL.location = (-.34, -.45, .66)
# villagers for hand / whisper
V1 = villager('v1', 1, female=False); V2 = villager('v2', 2, female=True); V3 = villager('v3', 4, female=False)
WL = point((0, 0, 0), (1, .5, .18), 0, .3)
KEYST = spot((3, -3, 6), (0, 8, 1), (.7, .8, 1), 600, 50)
d()

# ================== SET church (x = -60) ==================
CX = -60
d = collect('church')
bpy.ops.mesh.primitive_plane_add(size=1, location=(CX, 8, 0)); f_ = bpy.context.object; f_.scale = (12, 30, 1)
bpy.ops.object.transform_apply(scale=True); f_.data.materials.append(M_FLOORS)
for sx in (-1, 1):
    add_box((.6, 30, 12), (CX + sx * 6, 8, 6), M_CWALL)
    for y in range(0, 22, 5): add_box((.1, 1.4, 4.0), (CX + sx * 5.68, y, 6.5), M_GLASSW)
add_box((12, .6, 12), (CX, 21, 6), M_CWALL); add_box((12, .6, 12), (CX, -6, 6), M_CWALL)
add_box((3, 1.2, 1.1), (CX, 18.5, .55), M_STONE)
for k in range(4):
    add_cyl(.05, .6, (CX - 1.2 + k * .8, 18.5, 1.4), M_LINEN, 12); sph(.03, (CX - 1.2 + k * .8, 18.5, 1.75), M_CANDLEF, (1, 1, 1.8))
point((CX, 17.5, 2.5), (1, .55, .2), 900, .5)
PEWV = []
for row in range(6):
    y = 4 + row * 2.2
    for sx in (-1, 1):
        add_box((3.6, .45, .5), (CX + sx * 2.3, y, .45), M_PLANK); add_box((3.6, .1, 1.0), (CX + sx * 2.3, y + .3, .7), M_PLANK)
        for j in range(3):
            if rnd.random() < .75:
                v = villager('cv%d%d%d' % (row, sx + 1, j), row * 6 + j + sx * 3)
                v[0].location = (CX + sx * 2.3 + (j - 1) * 1.1, y + .05, -.42); v[0].rotation_euler = (0, 0, math.radians(180)); PEWV.append(v)
GDC, GDCH = build_fig('TOTENGRÄBER', 'church', M_EYEG)
GDC.location = (CX - 4.2, -2.5, 0); GDC.rotation_euler = (0, 0, math.radians(200))
spot((CX - 4.2, -2.5, 6), (CX - 4.2, -2.5, 0), (.7, .8, 1), 500, 25, .4)
spot((CX + 4, 0, 9), (CX, 12, 0), (.55, .65, 1), 1200, 60)
d()

# ================== SET cemetery + hut (x = +60) ==================
GX = 60
d = collect('cem')
PX, PY = GX, 6.0                                       # pit centre
PW, PL, PD = 3.2, 2.4, 1.4
for (cx, cy, sx, sy) in [(PX - (PW / 2 + 30) / 1, PY, 60 - 0, 80), ]: pass
def gbox(x0, x1, y0, y1):
    add_box((x1 - x0, y1 - y0, 2), ((x0 + x1) / 2, (y0 + y1) / 2, -1), M_GRASS)
gbox(PX - 40, PX - PW / 2, PY - 40, PY + 60); gbox(PX + PW / 2, PX + 40, PY - 40, PY + 60)
gbox(PX - PW / 2, PX + PW / 2, PY - 40, PY - PL / 2); gbox(PX - PW / 2, PX + PW / 2, PY + PL / 2, PY + 60)
add_box((PW, PL, .1), (PX, PY, -PD), M_DIRT)
for sx in (-1, 1): add_box((.05, PL, PD), (PX + sx * (PW / 2 - .02), PY, -PD / 2), M_DIRT)
for sy in (-1, 1): add_box((PW, .05, PD), (PX, PY + sy * (PL / 2 - .02), -PD / 2), M_DIRT)
MOUND = sph(1.0, (PX + 2.8, PY + .4, 0), M_DIRT, (1.2, 1.6, .45))
PITB = []
for k in range(9):
    b = bundle(); b.location = (PX - 1.1 + (k % 3) * 1.1, PY - .6 + (k // 3) * .6 + rnd.uniform(-.1, .1), -PD + .2 + (k // 6) * .2)
    b.rotation_euler = (0, 0, math.radians(90) + rnd.uniform(-.3, .3)); PITB.append(b)
# crosses: 170 objects, ordered by distance (for the time-lapse)
CROSSES = []
pts = []
for k in range(600):
    x = rnd.uniform(-22, 22); y = rnd.uniform(-4, 42)
    if abs(x) < 3.5 and abs(y - PY) < 3.5: continue
    if abs(x - 9) < 4 and abs(y - 15) < 4: continue
    pts.append((x, y))
pts = pts[:170]; pts.sort(key=lambda p: math.hypot(p[0], p[1] - PY))
for k, (x, y) in enumerate(pts):
    bm = bmesh.new(); h = rnd.uniform(1.2, 1.6); lean = rnd.uniform(-.12, .12)
    for (c, sz) in [((0, 0, h / 2), (.12, .12, h)), ((0, 0, h * .72), (.75, .1, .12))]:
        r_ = bmesh.ops.create_cube(bm, size=1.0)
        bmesh.ops.transform(bm, matrix=Matrix.Translation(Vector(c)) @ Matrix.Diagonal((*sz, 1)), verts=r_['verts'])
    me = bpy.data.meshes.new('cross%d' % k); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new('cross%d' % k, me); link(o); me.materials.append(M_CROSS)
    o.location = (GX + x, y, -.05); o.rotation_euler = (lean, rnd.uniform(-.1, .1), rnd.uniform(-.3, .3))
    mo = sph(1, (GX + x, y + .7, -.05), M_DIRT, (.45, .9, .16), seg=16)
    CROSSES.append((o, mo))
# stone wall + gate
for y in range(-4, 44, 4): add_box((.5, 4.05, 1.1), (GX - 24, y, .55), M_STONE); add_box((.5, 4.05, 1.1), (GX + 24, y, .55), M_STONE)
for x in range(-24, 25, 4):
    if abs(x) > 2: add_box((4.05, .5, 1.1), (GX + x, -5, .55), M_STONE)
# hut
HUX, HUY = GX + 9, 15.0
HB = Builder()
HB.box(M_PLANK, (HUX - 2, HUY, 1.3), (.2, 4, 2.6)); HB.box(M_PLANK, (HUX + 2, HUY, 1.3), (.2, 4, 2.6)); HB.box(M_PLANK, (HUX, HUY + 2, 1.3), (4.2, .2, 2.6))
HB.box(M_PLANK, (HUX - 1.45, HUY - 2, 1.3), (1.3, .2, 2.6))          # front wall left of door
HB.box(M_PLANK, (HUX + 1.25, HUY - 2, .45), (1.7, .2, .9)); HB.box(M_PLANK, (HUX + 1.25, HUY - 2, 2.25), (1.7, .2, .7))
HB.box(M_PLANK, (HUX + 1.9, HUY - 2, 1.4), (.3, .2, 1.0)); HB.box(M_PLANK, (HUX + .55, HUY - 2, 1.4), (.3, .2, 1.0))  # window gap x .7..1.75
HB.box(M_PLANK, (HUX - .3, HUY - 2, 2.35), (1.0, .2, .5))             # lintel over door (door x -.8..+.2)
HB.roof(M_ROOF, (HUX, HUY, 2.6), 4.6, 4.8, 1.6, rz=math.radians(90))
HB.box(M_PLANK, (HUX, HUY, .02), (4, 4, .04)); HB.build('hut')
HDH = empty('hutdoorh', (HUX - .8, HUY - 2, 0))
HDOOR = add_box((1.0, .1, 2.1), (.5, 0, 1.05), M_DOOR); HDOOR.parent = HDH; HDOOR.matrix_parent_inverse = Matrix.Identity(4)
HCAN = point((HUX + .8, HUY + 1, 1.2), (1, .5, .15), 60, .1)
add_box((.8, .6, .7), (HUX + .9, HUY + 1.2, .35), M_PLANK); add_cyl(.03, .15, (HUX + .9, HUY + 1.2, .78), M_LINEN, 8); sph(.02, (HUX + .9, HUY + 1.2, .88), M_CANDLEF, (1, 1, 1.8))
# mob
MOB = [villager('m%d' % k, 10 + k, torch_=True) for k in range(8)]
GDG, GDGH = build_fig('TOTENGRÄBER', 'cem', M_EYEG)
GDGL = point((0, 0, 0), (1, .55, .2), 25, .05); GDGL.parent = GDG; GDGL.location = (-.34, -.45, .66)
SHOVEL = empty('shovel')
s1 = cone_between('shv', (0, 0, .3), (0, 0, 1.6), .017, .017, fm('shovelwood', (.13, .075, .035), .7, bump=(30., .3)), 12); s1.parent = SHOVEL; s1.matrix_parent_inverse = Matrix.Identity(4)
s2 = add_box((.22, .025, .3), (0, 0, .15), fm('iron', (.1, .09, .08), .4, .85, bump=(12., .4))); s2.parent = SHOVEL; s2.matrix_parent_inverse = Matrix.Identity(4)
CLODS = [sph(.022 + rnd.uniform(0, .02), (0, 0, 0), M_DIRT, seg=10) for _ in range(14)]
CLODV = [(rnd.uniform(-.5, .5), rnd.uniform(-.2, .6), rnd.uniform(2.2, 3.4)) for _ in CLODS]
CART2, WHEELS2 = build_cart('cem')
for k in range(6):
    b = bundle(); b.parent = CART2; b.matrix_parent_inverse = Matrix.Identity(4)
    b.location = ((-.28 if k % 2 else .28), -.7 + (k // 2) * .7, 1.0 + (k // 4) * .25)
KEYC = spot((GX + 6, -8, 9), (GX, 8, 0), (.6, .7, 1), 5000, 60)
DL = point((0, 0, 0), (1, .5, .18), 0, .3)
FILLC = point((PX, PY - 3, 3), (1, .6, .3), 0, 1)
d()

SETS['street'] = [o for o in SETS['street'] if o not in (MOONL, MD)]
def show(name):
    for n, objs in SETS.items():
        for o in objs: o.hide_render = (n != name)

TORCH_ALL = [(L, ph) for L, f, ph in TORCHES]
# ---------------- per-shot state ----------------
def walk(root, t, speed=1.0, amp=.025):
    root.rotation_euler.y = math.sin(t * 6 * speed) * .04
    root.location.z += abs(math.sin(t * 6 * speed)) * amp
def apply(t):
    name, a, b = shot_at(t)
    u = (t - a) / (b - a); e = t - a
    cam = CAM.data; cam.dof.use_dof = False; cam.lens = 30; cam.clip_end = 300
    WBG.inputs['Density'].default_value = .02; WBG.inputs['Color'].default_value = (.7, .8, 1, 1)
    S.view_settings.exposure = 0.6
    fl = .8 + .2 * math.sin(t * 13) * math.sin(t * 7.3) + .05 * math.sin(t * 31)
    for L, ph in TORCH_ALL: L.data.energy = 300 * (.75 + .25 * math.sin(t * 13 + ph) * math.sin(t * 7.3 + ph * 2))
    for k, v in enumerate(MOB):
        if v[3]: v[3].data.energy = 260 * (.75 + .25 * math.sin(t * 14 + k) * math.sin(t * 6.7 + k * 3))
    M_EYEG.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 3.0
    if name in ('town', 'cross', 'digger', 'hand', 'moon', 'wheel', 'doors', 'lift', 'cartup', 'whisper', 'eyes', 'well'):
        show('street'); WL.data.energy = 0; MOONL.data.energy = 1.6
        for o in [CART, GD, BUCKET, ROPE] + [v[0] for v in (V1, V2, V3)]: vis(o, False)
        for b_ in BUNDLES_ST: vis(b_)
        GD.rotation_euler = (0, 0, 0)
        if name == 'town':
            vis(GD); GD.location = (0, 14 + 1.2 * e, 0); GD.rotation_euler = (0, 0, math.radians(180)); walk(GD, t, .9)
            k = easeIO(u)
            CAM.location = (lerp(.6, .3, k), lerp(-10, -4, k), lerp(16, 2.2, k)); look(CAM, (0, lerp(48, 30, k), lerp(14, 3.5, k))); cam.lens = 22
            WBG.inputs['Density'].default_value = .03
        elif name == 'cross':
            CAM.location = (lerp(-.2, -.9, ease3(u)), lerp(6.0, 7.0, ease3(u)), 1.55); look(CAM, (-2.2, 8.05, 1.45)); cam.lens = 30
            cam.dof.use_dof = True; cam.dof.focus_distance = (Vector((-2.2, 8, 1.45)) - CAM.location).length; cam.dof.aperture_fstop = 2.2
        elif name == 'digger':
            vis(GD); GD.location = (0, 10 - .3 * u, 0)
            CAM.location = (.5, lerp(7.0, 7.6, easeIO(u)), .35); look(CAM, (0, 10, 1.45)); cam.lens = 22
        elif name == 'hand':
            vis(GD); GD.location = (0, 10, 0)
            vis(V1[0]); k = easeIO((e - .25) / .6)
            V1[0].location = (.2, 8.6 - 1.3 * clamp((e - .7) / 1.0, 0, 1), 0); V1[0].rotation_euler = (0, 0, math.radians(180) * (1 - k))
            if e > .7: walk(V1[0], t)
            V1[1].rotation_euler = (0, 0, math.radians(-25) * k)
            CAM.location = (.55, 10.9, 1.75); look(CAM, (.15, 8.5, 1.4)); cam.lens = 30
        elif name == 'moon':
            CAM.location = (.5, -8, 1.8); look(CAM, (lerp(-.5, -2.0, u), 52, lerp(24, 27, u))); cam.lens = 40
            WBG.inputs['Density'].default_value = .03
        elif name == 'wheel':
            vis(CART); CART.location = (.4, 4 + 1.3 * e, 0); CART.rotation_euler = (0, 0, math.radians(180))
            for w in WHEELS: w.rotation_euler = (1.3 * e / .55, math.radians(90), 0)
            for b_ in CB: vis(b_)
            CAM.location = (2.05, CART.location.y - .6, .55); look(CAM, (1.14, CART.location.y + .2, .5)); cam.lens = 30
            WL.location = (1.9, CART.location.y - .2, 1.3); WL.data.energy = 120
            cam.dof.use_dof = True; cam.dof.focus_distance = 1.2; cam.dof.aperture_fstop = 2.2
        elif name == 'doors':
            y = lerp(1.0, 19.0, u)
            CAM.location = (.9, y, 1.2); look(CAM, (-2.2, y + 2.6, .55)); cam.lens = 28
        elif name == 'lift':
            vis(CART); CART.location = (-.4, 9.3, 0); CART.rotation_euler = (0, 0, math.radians(90))
            for k_, b_ in enumerate(CB): vis(b_, k_ < 3)
            vis(GD); GD.location = (-1.0, 7.6, 0); GD.rotation_euler = (math.radians(-18) * math.sin(clamp(u * 1.4, 0, 1) * math.pi), 0, math.radians(-30))
            bb = BUNDLES_ST[1]; k = easeIO(clamp((u - .1) / .7, 0, 1))
            bb.location = (lerp(-1.7, -.4, k), lerp(8.2, 9.3, k), .14 + 1.1 * math.sin(k * math.pi * .5) + .1 * math.sin(k * math.pi))
            bb.rotation_euler = (0, 0, math.radians(lerp(0, 90, k)))
            CAM.location = (1.8, 5.6, 1.4); look(CAM, (-.8, 8.6, .9)); cam.lens = 28
        elif name == 'cartup':
            vis(CART); CART.location = (0, 12, 0); CART.rotation_euler = (0, 0, 0)
            n_ = int(clamp(e / ((b - a) / 6.2), 0, 6)) + 1
            for k_, b_ in enumerate(CB):
                vis(b_, k_ < n_)
            for b_ in BUNDLES_ST: vis(b_, False)
            CAM.location = (.05, 12.0, lerp(5.2, 4.4, u)); look(CAM, (0, 12.02, 0)); CAM.rotation_mode = 'XYZ'; CAM.rotation_euler = (0, 0, math.radians(lerp(-8, 8, u)))
            cam.lens = 28
        elif name == 'whisper':
            vis(V2[0]); vis(V3[0])
            V2[0].location = (-.55, 20.2, 0); V2[0].rotation_euler = (0, 0, math.radians(-60))
            V3[0].location = (.35, 20.0, 0); V3[0].rotation_euler = (0, 0, math.radians(60))
            k = easeIO((u - .55) / .35)
            V2[1].rotation_euler = (math.radians(15), 0, math.radians(lerp(-20, 50, k)))
            V3[1].rotation_euler = (math.radians(10), 0, math.radians(lerp(30, -55, k)))
            CAM.location = (lerp(-.1, -.05, u), lerp(17.4, 18.3, easeIO(u)), 1.55); look(CAM, (-.1, 20.1, 1.55)); cam.lens = 35
            cam.dof.use_dof = True; cam.dof.focus_distance = (Vector((-.1, 20.1, 1.55)) - CAM.location).length; cam.dof.aperture_fstop = 2.0
        elif name == 'eyes':
            vis(GD); GD.location = (0, 10, 0); GD.rotation_euler = (0, 0, 0)
            M_EYEG.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = lerp(3, 40, easeIO(u))
            hp_ = Vector((0, 10, 1.88 + .07))
            CAM.location = hp_ + Vector((0, lerp(-2.4, -.7, easeIO(u)), -.05)); look(CAM, hp_); cam.lens = 45
            cam.dof.use_dof = True; cam.dof.focus_distance = (hp_ - CAM.location).length; cam.dof.aperture_fstop = 2.2
        elif name == 'well':
            vis(BUCKET); vis(ROPE)
            k = clamp((u - .15) / .7, 0, 1); z = 1.4 - 1.25 * k * k
            BUCKET.location = (WX, WY, max(z, .2)); ROPE.location = (WX, WY, (2.1 + z) / 2); ROPE.scale = (1, 1, max(.05, 2.1 - z))
            CAM.location = (WX + .05, WY - .25, lerp(3.4, 2.5, easeIO(u))); look(CAM, (WX, WY, 0)); cam.lens = 28
            S.view_settings.exposure = 0.9
    elif name == 'church':
        show('church'); MOONL.data.energy = 0
        CAM.location = (CX + lerp(-1.5, -2.6, easeIO(u)), lerp(-4.8, -4.2, u), 3.6); look(CAM, (CX - 1.5, 6, .9)); cam.lens = 24
        S.view_settings.exposure = 0.7
    elif name in ('cemetery', 'dig', 'pit', 'crosses', 'graves', 'tired', 'mob', 'window', 'door', 'burst', 'final'):
        show('cem'); DL.data.energy = 0; MOONL.data.energy = 3.0
        for o in [GDG, SHOVEL, CART2] + CLODS + [m[0] for m in MOB]: vis(o, False)
        for k_, (c, mo) in enumerate(CROSSES): vis(c, k_ < 40); vis(mo, k_ < 40)
        HDH.rotation_euler = (0, 0, 0)
        if name == 'cemetery':
            vis(CART2); CART2.location = (GX - 1.2, lerp(-7, -3.5, u), 0); CART2.rotation_euler = (0, 0, math.radians(180))
            for w in WHEELS2: w.rotation_euler = (3.5 * u / .55 * 1.0, math.radians(90), 0)
            vis(GDG); GDG.location = (GX - 1.2, CART2.location.y + 2.3, 0); GDG.rotation_euler = (0, 0, math.radians(180)); walk(GDG, t)
            CAM.location = (GX + lerp(3.5, 2.2, u), lerp(-4.2, -3.2, u), lerp(2.6, 2.1, u)); look(CAM, (GX - .5, 10, .8)); cam.lens = 24
        elif name == 'dig':
            vis(SHOVEL); vis(GDG); GDG.location = (PX + 1.4, PY + 1.8, 0); GDG.rotation_euler = (math.radians(-12), 0, math.radians(150))
            for c_ in CROSSES[:40]: pass
            cyc = (e % .95) / .95
            dz = -.35 * math.sin(clamp(cyc / .35, 0, 1) * math.pi * .5) + .55 * clamp((cyc - .45) / .3, 0, 1) * (1 - clamp((cyc - .8) / .2, 0, 1))
            SHOVEL.location = (PX + .9, PY + .8, -PD + 1.5 + dz); SHOVEL.rotation_euler = (math.radians(-20 - 25 * clamp((cyc - .4) / .3, 0, 1)), 0, 0)
            for k_, cl in enumerate(CLODS):
                tt = ((e - .45 - (k_ % 4) * .04) % .95)
                vx, vy, vz = CLODV[k_]
                cl.location = (PX + .9 + vx * tt, PY + .8 + vy * tt, -PD + 1.2 + vz * tt - 4.9 * tt * tt)
                cl.hide_render = cl.location.z < -PD + 1.0 or e < .45
            CAM.location = (PX + .2, PY - .4, .45); look(CAM, (PX + .9, PY + .9, .35)); cam.lens = 26
            cam.dof.use_dof = True; cam.dof.focus_distance = 1.2; cam.dof.aperture_fstop = 2.4
            DL.location = (PX - .3, PY - .8, 1.2); DL.data.energy = 80
            S.view_settings.exposure = 0.9
        elif name == 'pit':
            CAM.location = (PX + .1, PY + .05, lerp(5.0, 3.6, easeIO(u))); CAM.rotation_mode = 'XYZ'; CAM.rotation_euler = (0, 0, math.radians(lerp(0, 14, u))); cam.lens = 24
            FILLC.data.energy = 120
            S.view_settings.exposure = 0.9
        elif name in ('crosses', 'graves'):
            if name == 'crosses':
                n_ = int(lerp(40, 170, clamp(u * 1.08, 0, 1)))
                MOONL.rotation_euler = (math.radians(55), 0, math.radians(lerp(10, 70, u)))
            else: n_ = 170
            for k_, (c, mo) in enumerate(CROSSES):
                vis(c, k_ < n_); vis(mo, k_ < n_)
                if k_ < n_ and name == 'crosses':
                    age = (k_ - (n_ - 6)) / 6.0
                    if age > 0: c.scale = (1, 1, clamp(1 - age, .05, 1))
                    else: c.scale = (1, 1, 1)
                else: c.scale = (1, 1, 1)
            if name == 'crosses':
                CAM.location = (GX + 6, -4, 4.0); look(CAM, (GX - 1, 14, 0)); cam.lens = 22
            else:
                k = easeIO(u)
                CAM.location = (GX + lerp(2, 0, k), lerp(-6, -8, k), lerp(3, 22, k)); look(CAM, (GX, lerp(10, 16, k), 0)); cam.lens = 22
            S.view_settings.exposure = 0.9
        elif name == 'tired':
            vis(GDG); GDG.location = (PX + .4, PY - PL / 2 - .25, -.62); GDG.rotation_euler = (math.radians(14), 0, math.radians(0))
            GDGH.rotation_euler = (math.radians(22 + 3 * math.sin(t * 1.1)), 0, 0)
            CAM.location = (PX + lerp(1.4, 1.0, u), PY - PL / 2 - lerp(3.4, 2.4, easeIO(u)), 1.0); look(CAM, (PX + .4, PY - PL / 2 - .3, .9)); cam.lens = 45
            cam.dof.use_dof = True; cam.dof.focus_distance = (Vector((PX + .4, PY - PL / 2 - .3, .9)) - CAM.location).length; cam.dof.aperture_fstop = 2.0
        elif name == 'mob':
            for k_, m in enumerate(MOB):
                vis(m[0]); r_ = k_ % 4; row = k_ // 4
                m[0].location = (HUX - 2.4 + r_ * 1.4 + .3 * row, HUY - 10 + row * -1.3 + 2.6 * e, 0); m[0].rotation_euler = (0, 0, math.radians(180 + (r_ - 1.5) * 6))
                walk(m[0], t + k_ * .4, .8)
            CAM.location = (HUX + .3, HUY - 14.5 + 1.2 * e, 1.1); look(CAM, (HUX, HUY - 1, 1.6)); cam.lens = 26
            S.view_settings.exposure = 0.7
        elif name in ('window', 'door', 'burst', 'final'):
            for k_, m in enumerate(MOB):
                vis(m[0]); r_ = k_ % 4; row = k_ // 4
                m[0].location = (HUX - 2.6 + r_ * 1.6 + .3 * row, HUY - 5.4 - row * 1.3 + .4 * min(e, 2), 0); m[0].rotation_euler = (0, 0, math.radians(180 + (r_ - 1.5) * 10))
            vis(GDG); GDG.location = (HUX + .6, HUY - .4, 0); GDG.rotation_euler = (0, 0, math.radians(180)); GDGL.data.energy = 15
            if name == 'window':
                CAM.location = (HUX + 1.0, HUY + 1.5, 1.6); look(CAM, (HUX + 1.15, HUY - 2, 1.45)); cam.lens = lerp(24, 30, u)
            elif name == 'burst':
                op = easeIO(clamp((e - .35) / .5, 0, 1))
                HDH.rotation_euler = (0, 0, math.radians(-4 * max(0, math.sin(e * 9)) ** 6 * (1 - op) - 100 * op))
                CAM.location = (HUX - .3, HUY + 1.1 - .5 * u, 1.3); look(CAM, (HUX - .3, HUY - 2, 1.25)); cam.lens = 26
                vis(GDG, False)
                DL.location = (HUX - .3, HUY + .4, 1.9); DL.data.energy = 90 + 160 * op
            elif name == 'final':
                vis(GDG, False); HDH.rotation_euler = (0, 0, math.radians(-100))
                k = easeIO(u)
                CAM.location = (HUX + lerp(.4, 4.5, k), HUY - lerp(9.5, 17, k), lerp(1.4, 10, k)); look(CAM, (HUX, HUY - lerp(3, 1, k), lerp(1.4, .6, k))); cam.lens = 24
            else:
                bang = max(0, math.sin(e * 9)) ** 6
                HDH.rotation_euler = (0, 0, math.radians(-4 * bang))
                CAM.location = (HUX - .3, HUY + 1.4 - .3 * u, 1.3); look(CAM, (HUX - .3, HUY - 2, 1.2)); cam.lens = 26
                vis(GDG, False)
                DL.location = (HUX - .3, HUY + .4, 1.9); DL.data.energy = 90
            S.view_settings.exposure = 0.8

# ---------------- run ----------------
if MODE == 'still':
    shot = argv[1]; us = [float(x) for x in argv[2:]]
    os.makedirs(os.path.join(HERE, 'stills_tg'), exist_ok=True)
    for n, a, b in SHOTS:
        if shot != 'all' and n != shot: continue
        if n == 'end': continue
        for uu in us:
            t = a + (b - a) * uu
            apply(t)
            S.render.filepath = os.path.join(HERE, 'stills_tg', 'st_%s_%.2f.png' % (n, uu))
            bpy.ops.render.render(write_still=True)
elif MODE == 'anim':
    f0, f1 = int(argv[1]), int(argv[2])
    out = os.path.join(HERE, 'story_tg'); os.makedirs(out, exist_ok=True)
    for f in range(f0, f1):
        t = f / FPS
        n = shot_at(t)[0]
        if n == 'end' or t < START: continue
        S.render.filepath = os.path.join(out, 'b_%04d.png' % f)
        if os.path.exists(S.render.filepath): continue
        try: os.close(os.open(S.render.filepath + '.lock', os.O_CREAT | os.O_EXCL))
        except FileExistsError: continue
        apply(t)
        bpy.ops.render.render(write_still=True)
