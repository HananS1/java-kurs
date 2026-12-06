"""Pestarzt story (13.5 s .. ~55 s): one Blender scene with several sets, camera/animation per shot.
usage: blender -b -P story.py -- still <shot> <u0> <u1> ...   (u = 0..1 inside the shot)
       blender -b -P story.py -- anim f0 f1                  (global frames -> story/b_####.png)
       blender -b -P story.py -- list
"""
import bpy, bmesh, math, random, os, sys, json
from mathutils import Vector, Euler, Matrix

HERE = os.path.dirname(os.path.abspath(__file__))
argv = sys.argv[sys.argv.index('--') + 1:]
MODE = argv[0]
FPS = 30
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
E.use_volumetric_lights = True; E.volumetric_tile_size = '8'; E.volumetric_samples = 32; E.volumetric_end = 40
E.use_soft_shadows = True; E.shadow_cube_size = '1024'; E.shadow_cascade_size = '2048'
S.view_settings.view_transform = 'Standard'
exec(open(os.path.join(HERE, 'world_lib.py')).read())

def clamp(x, a, b): return max(a, min(b, x))
def easeIO(u):
    u = clamp(u, 0, 1); return 4 * u ** 3 if u < .5 else 1 - (-2 * u + 2) ** 3 / 2
def ease3(u): u = clamp(u, 0, 1); return 1 - (1 - u) ** 3
def lerp(a, b, u): return a + (b - a) * u
def vlerp(a, b, u): return Vector(a).lerp(Vector(b), u)
def look(obj, at):
    d = Vector(at) - obj.location; obj.rotation_mode = 'QUATERNION'; obj.rotation_quaternion = d.to_track_quat('-Z', 'Y')
def sphere(r, loc, m, scale=(1, 1, 1), seg=32, name=None, parent=None):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc, segments=seg, ring_count=seg // 2)
    o = bpy.context.object; o.scale = scale; o.data.materials.append(m); bpy.ops.object.shade_smooth()
    if name: o.name = name
    if parent: o.parent = parent
    return o
def empty(name, loc=(0, 0, 0), parent=None):
    o = bpy.data.objects.new(name, None); link(o); o.location = loc
    if parent: o.parent = parent
    return o

# ---------------- timeline ----------------
S0 = 13.62                                    # story voice starts here (hook voice ends 13.46)
WORDS = json.load(open(os.path.join(HERE, '..', 'job', 'aud', 'story2_words.json')))
WT = [(w, s + S0, e + S0) for w, s, e in WORDS]
def wstart(i): return WT[i][1]
# (shot name, index of first word). Cuts land 0.12 s before that word.
CUTS = [('coins', 0), ('grab', 4), ('herbs', 9), ('door', 19), ('mother', 22), ('boy', 24),
        ('lift', 29), ('neck', 37), ('list', 41), ('cart', 47), ('aerial', 51), ('room', 56),
        ('under', 64), ('laugh', 67), ('beak', 70), ('coat', 75), ('fur', 83), ('jump', 91), ('end', 98)]
SHOTS = []
for k, (n, wi) in enumerate(CUTS):
    t0 = 13.50 if k == 0 else wstart(wi) - 0.12
    if n == 'laugh': t0 = WT[67][2] + 0.05          # cut right after "Ratten." -> laugh fills the gap
    SHOTS.append([n, t0, None])
for k in range(len(SHOTS) - 1): SHOTS[k][2] = SHOTS[k + 1][1]
SHOTS[-1][2] = 60.0
def shot_at(t):
    for n, a, b in SHOTS:
        if a <= t < b: return n, a, b
    return SHOTS[-1]
if MODE == 'list':
    for n, a, b in SHOTS: print('SHOT %-7s %6.2f %6.2f  f%d-%d' % (n, a, b, round(a * 30), round(b * 30)))
    sys.exit(0)

# ---------------- extra materials ----------------
M_SKIN = principled('skin', (0.45, 0.30, 0.23), rough=0.5, spec=0.4)
M_SKINB = principled('skinboy', (0.42, 0.26, 0.21), rough=0.22, spec=0.7)
M_EYEW = principled('eyew', (0.8, 0.78, 0.72), rough=0.1)
M_PUPIL = principled('pupil', (0.01, 0.008, 0.006), rough=0.05)
M_HAIR = noise_color('hair', (0.03, 0.018, 0.01), (0.09, 0.05, 0.025), scale=40, bump=0.6, bscale=300)
M_DRESS = noise_color('dress', (0.05, 0.035, 0.025), (0.12, 0.08, 0.05), scale=6, bump=0.3, bscale=120)
M_SHAWL = noise_color('shawl', (0.08, 0.06, 0.05), (0.18, 0.15, 0.12), scale=10, bump=0.5, bscale=200)
M_LINEN = noise_color('linen', (0.32, 0.29, 0.24), (0.55, 0.5, 0.42), scale=8, bump=0.5, bscale=150)
M_WOOL = noise_color('wool', (0.15, 0.06, 0.03), (0.3, 0.14, 0.07), scale=14, bump=0.6, bscale=180)
M_PLANK = noise_color('plank', (0.05, 0.03, 0.015), (0.13, 0.08, 0.04), scale=2, bump=0.1, bscale=40)
M_WALL = noise_color('wallp', (0.10, 0.07, 0.05), (0.26, 0.19, 0.13), scale=1.5, bump=0.12, bscale=12)
M_BEAM = noise_color('beam', (0.03, 0.018, 0.01), (0.08, 0.05, 0.025), scale=5, bump=0.15, bscale=60)
M_WAX = principled('candlewax', (0.8, 0.72, 0.55), rough=0.4, emis=(1.0, 0.6, 0.3), es=0.15)
M_GOLD = principled('gold', (0.9, 0.62, 0.25), rough=0.22, metal=1.0)
M_BUBO = principled('bubo', (0.05, 0.012, 0.025), rough=0.35, spec=0.6)
M_LEAF = noise_color('leaf', (0.05, 0.12, 0.03), (0.15, 0.3, 0.08), scale=20, bump=0.3, bscale=100)
M_HOLE = emission('hole', (0, 0, 0), 0)
M_FLEA = principled('flea', (0.12, 0.05, 0.02), rough=0.15, spec=1.0)
M_FUR = noise_color('fur', (0.035, 0.03, 0.025), (0.12, 0.1, 0.085), scale=6, bump=0.3)
M_RED = emission('fever', (1.0, 0.12, 0.03), 2.5)

def parchment_texture():
    return os.path.join(HERE, 'parchment.png'), 0

# ---------------- humans ----------------
def build_face(tag, parent, r, m_skin, eyes_closed=False, brow=0.0):
    hd = sphere(r, (0, 0, 0), m_skin, (0.92, 1.0, 1.08), seg=48, name='face_' + tag, parent=parent)
    for sx in (-1, 1):
        ex, ey, ez = sx * r * .36, -r * .86, r * .18
        if eyes_closed:
            lid = sphere(r * .2, (ex, ey + r * .05, ez), m_skin, (1, .55, .6), name='lid%d_%s' % (sx, tag), parent=parent)
            bpy.ops.mesh.primitive_torus_add(major_radius=r * .17, minor_radius=r * .03, location=(ex, ey - r * .06, ez - r * .02))
            l = bpy.context.object; l.rotation_euler = (math.radians(80), 0, 0); l.scale = (1, .3, 1); l.data.materials.append(M_PUPIL); l.parent = parent
        else:
            sphere(r * .19, (ex, ey + r * .06, ez), M_EYEW, (1, .7, .85), parent=parent)
            sphere(r * .1, (ex, ey - r * .04, ez), M_PUPIL, (1, .6, 1), parent=parent)
        b = add_box((r * .38, r * .07, r * .06), (ex, ey - r * .02, ez + r * .3), M_HAIR); b.parent = parent
        b.rotation_euler = (0, sx * brow, 0)
    n = cone_between('nose_' + tag, (0, -r * .85, r * .12), (0, -r * 1.12, -r * .12), r * .13, r * .07, m_skin, 16); n.parent = parent
    mo = sphere(r * .2, (0, -r * .86, -r * .42), M_PUPIL, (1, .3, .35 if eyes_closed else .5), parent=parent)
    return hd

def build_mother():
    root = empty('mother')
    body = lathe('mbody', [(0, .42), (.3, .38), (.7, .3), (1.0, .26), (1.22, .24), (1.36, .2), (1.46, .1)], folds=10, famp=.12, m=M_DRESS)
    body.parent = root
    shawl = lathe('mshawl', [(1.05, .33), (1.25, .3), (1.42, .24), (1.56, .2), (1.72, .16), (1.78, .07)], folds=8, famp=.05, m=M_SHAWL)
    shawl.parent = root
    head = empty('mhead', (0, -.03, 1.58), root)
    build_face('m', head, .1, M_SKIN, brow=0.25)
    hood = sphere(.125, (0, .03, .03), M_SHAWL, (1.05, 1, 1.12), parent=head)
    for sx in (-1, 1):
        cone_between('marm%d' % sx, (sx * .22, 0, 1.36), (sx * .1, -.3, 1.0), .07, .06, M_DRESS).parent = root
        sphere(.045, (sx * .08, -.33, .99), M_SKIN, parent=root)
    # candle in hands
    add_cyl(.022, .16, (0, -.36, 1.08), M_WAX, 16).parent = root
    fl = sphere(.018, (0, -.36, 1.19), M_FLAME, (1, 1, 2.2), parent=root)
    bpy.ops.object.light_add(type='POINT', location=(0, -.42, 1.24)); L = bpy.context.object
    L.data.color = (1, .5, .18); L.data.energy = 40; L.data.shadow_soft_size = .02; L.parent = root
    return root, head, L, fl

def build_boy():
    root = empty('boy')
    head = empty('bhead', (0, 0, 0), root)
    build_face('b', head, .1, M_SKINB, eyes_closed=True)
    hair = sphere(.108, (0, .03, .045), M_HAIR, (0.98, 1, 1.0), parent=head)
    neck = add_cyl(.054, .17, (0, 0, 0), M_SKINB, 24); neck.parent = root
    sh_ = sphere(.2, (0, .04, -.28), M_LINEN, (1.05, .5, .42), parent=root)
    neck.location = (0, .02, -.15); neck.rotation_euler = (0, 0, 0)
    bub = []
    for k, (dz, s) in enumerate([(-.12, .022), (-.17, .017), (-.095, .013)]):
        b = sphere(s, (-.036 + .008 * k, -.008, dz), M_BUBO, (.8, .55, 1), parent=root); bub.append(b)
    return root, head, neck, bub

def build_hand(tag, m=M_GLOVE):
    """gloved right hand, palm toward +z. returns root, list of finger root empties"""
    root = empty('hand_' + tag)
    palm = add_box((.085, .095, .028), (0, 0, 0), m); bpy.ops.object.transform_apply(scale=True); palm.parent = root
    bv = palm.modifiers.new('bv', 'BEVEL'); bv.width = .01; bv.segments = 3
    palm.modifiers.new('s', 'SUBSURF').levels = 1
    fingers = []
    for k, x in enumerate((-.03, -.01, .01, .03)):
        L = (.045, .05, .048, .038)[k]
        f0 = empty('f%d_%s' % (k, tag), (x, .045, 0), root)
        seg = []
        prev = f0
        for j in range(3):
            fj = empty('f%d%d_%s' % (k, j, tag), (0, 0 if j == 0 else L * .5 * (.9 ** (j - 1)), 0), prev)
            c = cone_between('fc%d%d_%s' % (k, j, tag), (0, 0, 0), (0, L * .5 * (.9 ** j), 0), .0105, .0095, m, 16); c.parent = fj
            sphere(.0105, (0, L * .5 * (.9 ** j), 0), m, parent=fj)
            seg.append(fj); prev = fj
        fingers.append(seg)
    th0 = empty('th_' + tag, (-.045, -.01, .005), root); th0.rotation_euler = (0, 0, math.radians(35))
    cone_between('thc_' + tag, (0, 0, 0), (0, .05, 0), .012, .01, m, 16).parent = th0
    sphere(.011, (0, .05, 0), m, parent=th0)
    cuff = add_cyl(.06, .07, (0, -.075, 0), M_LEATHER, 32); cuff.rotation_euler = (math.radians(90), 0, 0); cuff.parent = root
    return root, fingers, th0
def curl(fingers, th, a):
    for seg in fingers:
        for fj in seg: fj.rotation_euler = (a * math.radians(70), 0, 0)
    th.rotation_euler = (a * math.radians(50), 0, math.radians(35) - a * math.radians(20))

def build_flea(tag):
    root = empty('flea_' + tag)
    sphere(.12, (0, 0, .1), M_FLEA, (.55, 1, .8), parent=root)
    sphere(.05, (0, -.13, .1), M_FLEA, (.8, 1, .9), parent=root)
    for sx in (-1, 1):
        for k, (y, L) in enumerate([(-.06, .16), (.0, .2), (.08, .34)]):
            a = Vector((sx * .05, y, .08)); b = Vector((sx * (.12 + .05 * k), y + .05 * (k - 1), -.02))
            cone_between('fl%d%d' % (sx, k), a, b, .012, .008, M_FLEA, 8).parent = root
            c = Vector((sx * (.15 + .07 * k), y + .08 * (k - 1) + (.1 if k == 2 else 0), -.0))
            cone_between('fm%d%d' % (sx, k), b, c, .008, .004, M_FLEA, 8).parent = root
    return root

# ================== SET 1: ALLEY (origin) for the cart ==================
rnd = random.Random(11)
cam_d = bpy.data.cameras.new('cam'); cam_d.sensor_fit = 'VERTICAL'; cam_d.sensor_height = 36
CAM = bpy.data.objects.new('cam', cam_d); link(CAM); S.camera = CAM
WBG = world_bg((0.002, 0.003, 0.008), 0.02, (0.75, 0.85, 1.0))
SETS = {}
def collect(name):
    before = set(S.objects)
    def done():
        SETS[name] = [o for o in S.objects if o not in before]
    return done

d = collect('alley')
B = Builder(); facade_row(B, -1, -12, 40, rnd); facade_row(B, 1, -12, 40, rnd); B.build('city')
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 14, 0)); st = bpy.context.object
st.scale = (5.2, 60, 1); bpy.ops.object.transform_apply(scale=True); st.data.materials.append(M_COBBLE)
for k, y in enumerate(range(-4, 34, 9)): torch((-1 if k % 2 == 0 else 1) * 2.15, y + 2, 3.0, -1 if k % 2 == 0 else 1)
moon(1.2)
bpy.ops.object.light_add(type='POINT', location=(0, 36, 4)); fg = bpy.context.object; fg.data.color = (1, .3, .06); fg.data.energy = 3000; fg.data.shadow_soft_size = 3
# cart: bed + wheels + shrouded bodies + puller
CART = empty('cart')
cb = add_box((1.3, 2.2, .12), (0, 0, .75), M_PLANK); cb.parent = CART
for sx in (-1, 1):
    add_box((.06, 2.2, .35), (sx * .65, 0, .95), M_PLANK).parent = CART
WHEELS = []
for sx in (-1, 1):
    w = add_cyl(.55, .08, (sx * .74, -.2, .55), M_BEAM, 40); w.rotation_euler = (0, math.radians(90), 0); w.parent = CART; WHEELS.append(w)
    for k in range(6):
        sp = add_box((.03, .05, 1.0), (sx * .74, -.2, .55), M_BEAM); sp.rotation_euler = (math.radians(30 * k), 0, 0); sp.parent = w; sp.location = (0, 0, 0)
        sp.parent = w
for k in range(4):
    bod = sphere(.3, (rnd.uniform(-.3, .3), -.8 + k * .5, 1.0), M_LINEN, (.75, 1.6, .45)); bod.parent = CART
    bod.rotation_euler = (0, 0, rnd.uniform(-.3, .3))
arm = add_box((.05, 1.4, .05), (.4, -1.8, .8), M_BEAM); arm.parent = CART
add_box((.05, 1.4, .05), (-.4, -1.8, .8), M_BEAM).parent = CART
pr, ph = build_doctor('cartman'); PULLER = (pr, ph)
for n in pr['parts']:
    o = bpy.data.objects[n]
    if o.name.startswith(('beak', 'mask', 'Torus')): pass
d()

# ================== SET 2: HOUSE (x = -60) ==================
HX = -60
d = collect('house')
def hb(size, loc, m): return add_box(size, (HX + loc[0], loc[1], loc[2]), m)
bpy.ops.mesh.primitive_plane_add(size=1, location=(HX, 0, 0)); fl_ = bpy.context.object
fl_.scale = (7, 7, 1); bpy.ops.object.transform_apply(scale=True); fl_.data.materials.append(M_PLANK)
# back wall with door opening at x=-1.2 (width 1.0, height 2.1)
hb((1.4, .2, 3.2), (-2.4, 3.0, 1.6), M_WALL)             # left of door  (x -4..-1.7)
hb((3.9, .2, 3.2), (-.7 + 1.95, 3.0, 1.6), M_WALL)                  # right of door (x -0.7..3.2)
hb((1.0, .2, 1.1), (-1.2, 3.0, 2.65), M_WALL)                       # lintel
hb((.2, 7, 3.2), (-3.1, 0, 1.6), M_WALL); hb((.2, 7, 3.2), (3.1, 0, 1.6), M_WALL)
for x in (-2, -.5, 1, 2.5): hb((.25, 7, .25), (x, 0, 3.0), M_BEAM)
hb((1.2, .25, .2), (-1.2, 2.95, 2.18), M_BEAM)
DOORH = empty('doorhinge', (HX - 1.7, 3.0, 0))
dp = add_box((1.0, .07, 2.1), (.5, 0, 1.05), M_PLANK); dp.parent = DOORH
for z in (.4, 1.6): add_box((1.0, .1, .1), (.5, -.03, z), M_BEAM).parent = DOORH
sphere(.035, (.9, -.08, 1.05), M_METAL, parent=DOORH)
# outside: dark street plane + fog + blue light
bpy.ops.mesh.primitive_plane_add(size=1, location=(HX, 8, 0)); o = bpy.context.object; o.scale = (8, 9, 1); bpy.ops.object.transform_apply(scale=True); o.data.materials.append(M_COBBLE)
hb((8, .3, 8), (0, 10, 4), M_PLASTER[1])
bpy.ops.object.light_add(type='SPOT', location=(HX - 1.2, 6, 4)); OUTL = bpy.context.object
OUTL.data.color = (.45, .6, 1); OUTL.data.energy = 900; OUTL.data.spot_size = math.radians(60); look(OUTL, (HX - 1.2, 3.5, 0))
# window with moon beam on left wall
hb((.25, 1.0, 1.0), (-3.1, -.6, 1.9), M_WIN)
bpy.ops.object.light_add(type='SPOT', location=(HX - 5, -.6, 3.2)); MOONB = bpy.context.object
MOONB.data.color = (.5, .65, 1); MOONB.data.energy = 1500; MOONB.data.spot_size = math.radians(18); MOONB.data.shadow_soft_size = .1
look(MOONB, (HX + .5, .6, 0))
# bed (right side), head at +y
BX, BY = HX + 1.9, 1.3
add_box((1.0, 2.1, .12), (BX, BY, .42), M_BEAM)
for sx in (-1, 1):
    for sy in (-1, 1): add_box((.08, .08, .5 if sy < 0 else .95), (BX + sx * .46, BY + sy * 1.0, .25 if sy < 0 else .47), M_BEAM)
mat_ = add_box((.92, 2.0, .16), (BX, BY, .56), M_LINEN); mat_.modifiers.new('b', 'BEVEL').width = .05
PILLOW = sphere(.3, (BX, BY + .78, .7), M_LINEN, (1.2, .6, .25))
BLANK = add_box((.98, 1.22, .14), (BX, BY - .365, .7), M_WOOL)
BLANK.modifiers.new('bv', 'BEVEL').width = .06
FLAPH = empty('flaphinge', (BX + .47, BY + .40, .8))
flap = add_box((.96, .34, .07), (-.48, 0, 0), M_WOOL); flap.parent = FLAPH
flap.modifiers.new('bv', 'BEVEL').width = .03
BOY, BHEAD, BNECK, BUBO = build_boy()
BOY.location = (BX, BY + .64, .74); BOY.rotation_euler = (math.radians(-90), 0, 0)   # face up
BHEAD.rotation_euler = (0, 0, math.radians(15))
ROD = add_cyl(.012, 1.0, (0, 0, 0), M_WOOD, 12)
def set_rod(o, a, b):
    a, b = Vector(a), Vector(b); dv = b - a
    o.location = (a + b) / 2; o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = dv.to_track_quat('Z', 'Y'); o.scale = (1, 1, dv.length)
# fever glow light near boy
bpy.ops.object.light_add(type='POINT', location=(BX - .5, BY + .5, 1.3)); FEVER = bpy.context.object
FEVER.data.color = (1, .25, .08); FEVER.data.energy = 25; FEVER.data.shadow_soft_size = .3
# table + candle + list
TX, TY = HX - 2.0, .4
add_box((1.3, .8, .06), (TX, TY, .78), M_BEAM)
for sx in (-1, 1):
    for sy in (-1, 1): add_box((.06, .06, .78), (TX + sx * .58, TY + sy * .33, .39), M_BEAM)
add_cyl(.03, .22, (TX + .4, TY + .2, .92), M_WAX, 16)
CFL = sphere(.022, (TX + .4, TY + .2, 1.05), M_FLAME, (1, 1, 2.2))
bpy.ops.object.light_add(type='POINT', location=(TX + .4, TY + .2, 1.12)); CANDLE = bpy.context.object
CANDLE.data.color = (1, .5, .18); CANDLE.data.energy = 60; CANDLE.data.shadow_soft_size = .02
bpy.ops.object.light_add(type='POINT', location=(HX - .5, 2.1, 1.9)); DOORL = bpy.context.object
DOORL.data.color = (1, .55, .25); DOORL.data.energy = 0; DOORL.data.shadow_soft_size = .1
ppath, py_end = parchment_texture()
im = bpy.data.images.load(ppath)
mP, nP, lP = mat('parch'); pP = nP['Principled BSDF']; tx_ = nP.new('ShaderNodeTexImage'); tx_.image = im
lP.new(tx_.outputs[0], pP.inputs['Base Color']); pP.inputs['Roughness'].default_value = .7
bpy.ops.mesh.primitive_plane_add(size=1, location=(TX - .1, TY - .05, .815)); PAPER = bpy.context.object
PAPER.scale = (.42, .58, 1); PAPER.data.materials.append(mP); PAPER.rotation_euler = (0, 0, math.radians(-8))
# "ink" cover for the last line (slides away while writing)
mC, nC, lC = mat('cover'); nC['Principled BSDF'].inputs['Base Color'].default_value = (.5, .42, .28, 1); nC['Principled BSDF'].inputs['Roughness'].default_value = .7
QUILL = empty('quill')
cone_between('qshaft', (0, 0, 0), (0, .02, .3), .004, .002, principled('qs', (.6, .55, .45), rough=.4)).parent = QUILL
fe = sphere(.05, (0, .015, .2), principled('feather', (.75, .72, .65), rough=.8), (.25, .1, 1.4)); fe.parent = QUILL
# doctor + mother in the house
DOC, DHEAD = build_doctor('h')
MOM, MHEAD, MLIGHT, MFLAME = build_mother()
MOM.location = (HX - 1.2, 3.75, 0); MOM.rotation_euler = (0, 0, 0)
# rats under the bed
RATS = []
base = build_rat('hrat0'); RATS.append(base)
for k in range(1, 7):
    r = base.copy(); r.data = base.data; link(r); RATS.append(r)
RATP = [(BX + rnd.uniform(-.35, .35), BY + rnd.uniform(-.8, .8), rnd.uniform(0, 6.28)) for _ in RATS]
d()

# ================== SET 3: MACRO (x = +60) hand/coins/stick/mask/fur ==================
MX = 60
d = collect('macro')
bpy.ops.mesh.primitive_plane_add(size=1, location=(MX, 0, 0)); o = bpy.context.object; o.scale = (6, 6, 1); bpy.ops.object.transform_apply(scale=True); o.data.materials.append(M_BEAM)
# bokeh candles in background
BOKEH = []
for k in range(7):
    p = (MX + rnd.uniform(-1.5, 1.5), rnd.uniform(2, 4), rnd.uniform(.3, 1.6))
    BOKEH.append(sphere(.03, p, M_FLAME, (1, 1, 1.8)))
bpy.ops.object.light_add(type='POINT', location=(MX - .4, .2, .9)); MKEY = bpy.context.object
MKEY.data.color = (1, .55, .22); MKEY.data.energy = 30; MKEY.data.shadow_soft_size = .05
bpy.ops.object.light_add(type='SPOT', location=(MX + .6, .8, 1.0)); MRIM = bpy.context.object
MRIM.data.color = (.5, .65, 1); MRIM.data.energy = 60; MRIM.data.spot_size = math.radians(50); look(MRIM, (MX, 0, .4))
HAND, FING, THUMB = build_hand('m')
COINS = []
for k in range(3):
    c = add_cyl(.03, .006, (0, 0, 0), M_GOLD, 32); COINS.append(c)
STICK = add_cyl(.014, 1.4, (0, 0, 0), M_WOOD, 16)
# loose mask with open beak for the herbs
MASK = empty('loosemask')
bk = bpy.ops.mesh.primitive_cone_add(radius1=.07, radius2=.008, depth=.4, vertices=48, end_fill_type='NOTHING'); bk = bpy.context.object
bk.data.materials.append(M_MASK); bpy.ops.object.shade_smooth(); bk.parent = MASK; bk.location = (0, 0, .2)
bk.modifiers.new('so', 'SOLIDIFY').thickness = .006
hole = add_cyl(.064, .002, (0, 0, .012), M_HOLE, 48); hole.parent = MASK
rim = bpy.ops.mesh.primitive_torus_add(major_radius=.068, minor_radius=.007, location=(0, 0, .0)); rim = bpy.context.object; rim.data.materials.append(M_LEATHER); rim.parent = MASK
LEAVES = []
for k in range(14):
    bpy.ops.mesh.primitive_plane_add(size=.035); lf = bpy.context.object; lf.scale = (.45, 1, 1); lf.data.materials.append(M_LEAF)
    lf.modifiers.new('sd', 'SIMPLE_DEFORM').angle = math.radians(40); LEAVES.append((lf, rnd.uniform(0, 6.28), rnd.uniform(-.03, .03), rnd.uniform(-.03, .03), k * .09))
# green "bad air" volume
GREEN = sphere(.5, (MX, 0, .6), volume_mat('badair', 0.0, (.5, 1, .4)), (1.6, 1.2, 1))
GREENM = GREEN.data.materials[0].node_tree.nodes['Principled Volume']
# fur surface + sleeve for the flea
FURB = sphere(1.0, (MX + 3, 0, -.75), M_FUR, (1.4, 2.0, 1.0), seg=64)
ps = FURB.modifiers.new('hair', 'PARTICLE_SYSTEM').particle_system.settings
ps.type = 'HAIR'; ps.count = 90000; ps.hair_length = .13; ps.use_advanced_hair = True
ps.child_type = 'NONE'; ps.material = 1
FURB.data.materials.append(principled('hairmat', (.06, .05, .045), rough=.4))
ps.brownian_factor = .02
SLEEVE = add_cyl(.5, 3, (MX + 3, 1.35, .05), M_LEATHER, 96); SLEEVE.rotation_euler = (0, math.radians(90), 0)
FLEA = build_flea('a')
bpy.ops.object.light_add(type='SPOT', location=(MX + 3.9, -1.7, 1.7)); FURL = bpy.context.object
FURL.data.color = (1, .6, .3); FURL.data.energy = 400; FURL.data.spot_size = math.radians(40); look(FURL, (MX + 3, 0, .25))
bpy.ops.object.light_add(type='SPOT', location=(MX + 2.2, 2.2, 1.2)); FURR = bpy.context.object
FURR.data.color = (.5, .65, 1); FURR.data.energy = 300; FURR.data.spot_size = math.radians(45); look(FURR, (MX + 3, .3, .3))
MDOC, MDHEAD = build_doctor('mx'); MDOC.location = (MX + 1.5, 0, 0)
SLOT = sphere(.025, (0, -.17, .085), M_HOLE, (.7, 1.4, .25), parent=MDHEAD)
d()

ALL_SETS = SETS
DOCROOT = DOC

def show(setname):
    for n, objs in ALL_SETS.items():
        for o in objs: o.hide_render = (n != setname)

# ---------------- per-shot state ----------------
def doc_idle(root, head, t):
    br = math.sin(t * 2.2) * .006
    root.scale = (1, 1, 1 + br)

def vis(o, v=True):
    o.hide_render = not v
    for c in o.children_recursive: c.hide_render = not v

def apply(t):
    name, a, b = shot_at(t)
    u = (t - a) / (b - a); e = t - a
    cam = CAM.data; cam.dof.use_dof = False; cam.lens = 30
    WBG.inputs['Density'].default_value = .02; WBG.inputs['Color'].default_value = (.75, .85, 1, 1)
    S.view_settings.exposure = 0.0
    fl = .8 + .2 * math.sin(t * 13) * math.sin(t * 7.3) + .05 * math.sin(t * 31)
    CANDLE.data.energy = 60 * fl; MLIGHT.data.energy = 35 * fl; MKEY.data.energy = 30 * fl
    for L, f, ph in TORCHES:
        k = .75 + .25 * math.sin(t * 13 + ph) * math.sin(t * 7.3 + ph * 2); L.data.energy = 260 * k
    ROD.hide_render = True
    if name in ('herbs', 'fur', 'jump'):
        show('macro')
        for o in COINS + [STICK, MASK, HAND, FLEA, GREEN, MDOC] + [lf for lf, *_ in LEAVES]: vis(o, False)
        cam.dof.use_dof = True; cam.dof.aperture_fstop = 1.8
        S.view_settings.exposure = 0.4
        if name == 'coins':
            vis(HAND); HAND.location = (MX, 0, .45); HAND.rotation_euler = (math.radians(-15), 0, math.radians(25)); curl(FING, THUMB, .25)
            for k, c in enumerate(COINS):
                vis(c)
                t0 = .2 + k * .3; ee = max(0, e - t0)
                land = .48 + .006 * k
                z = 1.0 - 4.9 * ee * ee
                if z < land:
                    tb = math.sqrt((1.0 - land) / 4.9); bt = ee - tb
                    z = land + max(0, .04 * math.sin(bt * 16) * math.exp(-bt * 7))
                c.location = (MX - .005 + .012 * k, .005 * k, z)
                c.rotation_euler = (math.radians(80 * math.exp(-ee * 2.5) + 6 * k), math.radians(8 * k), ee * 7)
            CAM.location = (MX + .26, -.36 + .05 * u, .74 - .04 * u); look(CAM, (MX, .0, .48)); cam.lens = 55
            cam.dof.focus_distance = (CAM.location - Vector((MX, 0, .48))).length
        elif name == 'grab':
            vis(HAND); vis(STICK)
            g = easeIO((e - .3) / .5)
            STICK.location = (MX, .03, .6 + .06 * easeIO((e - 1.0) / .6)); STICK.rotation_euler = (0, 0, 0)
            HAND.location = (MX - .075 + .045 * g, .03, .66); HAND.rotation_euler = (0, math.radians(-90), math.radians(90)); curl(FING, THUMB, .05 + .95 * g)
            CAM.location = (MX + .05, -.42, .72 - .04 * u); look(CAM, (MX - .03, .03, .66)); cam.lens = 50
            cam.dof.focus_distance = (CAM.location - Vector((MX - .03, .03, .66))).length
        elif name == 'herbs':
            vis(MDOC)
            MDOC.location = (MX + 1.5, 0, 0); MDOC.rotation_euler = (0, 0, 0)
            MDHEAD.rotation_euler = (math.radians(-6), 0, .04 * math.sin(e))
            hp = MDHEAD.matrix_world.translation
            bpy.context.view_layer.update()
            slot = SLOT.matrix_world.translation.copy()
            for lf, ph, dx, dy, t0 in LEAVES:
                ee = e - t0 * 1.2
                if ee < 0 or ee > 1.0: continue
                lf.hide_render = False
                k = clamp(ee / .7, 0, 1)
                p = Vector((slot.x + dx * 3 * (1 - k), slot.y + dy * 2 * (1 - k), slot.z + .35 * (1 - k) ** 1.6))
                lf.location = p; lf.scale = (.45 * (1 - .7 * k ** 4), 1 - .7 * k ** 4, 1)
                lf.rotation_euler = (ph + ee * 5, ph * 2 + ee * 3, ph)
            gr = easeIO((e - 2.0) / 1.4)
            WBG.inputs['Color'].default_value = (lerp(.75, .55, gr), lerp(.85, 1.0, gr), lerp(1, .35, gr), 1)
            WBG.inputs['Density'].default_value = .02 + .35 * gr
            CAM.location = hp + Vector((.55 - .1 * u, -.38 + .06 * u, .12)); look(CAM, hp + Vector((0, -.2, .02))); cam.lens = 45
            cam.dof.focus_distance = (CAM.location - (hp + Vector((0, -.18, .05)))).length
        else:
            vis(FLEA); cam.dof.aperture_fstop = 2.2
            if name == 'fur':
                FLEA.location = (MX + 3, -.1, .27 + .01 * math.sin(e * 30)); FLEA.rotation_euler = (0, 0, math.radians(20) + .2 * math.sin(e * 3))
                CAM.location = (MX + 3 + .8 - .2 * u, -1.1 + .25 * u, .75 - .15 * u); look(CAM, (MX + 3, -.1, .27)); cam.lens = 50
                cam.dof.focus_distance = (CAM.location - FLEA.location).length
            else:
                j = clamp((e - .5) / .5, 0, 1)
                p0 = Vector((MX + 3, -.1, .27)); p1 = Vector((MX + 3, .9, .56))
                p = p0.lerp(p1, j); p.z += math.sin(j * math.pi) * .8
                FLEA.location = p; FLEA.rotation_euler = (j * 6.28 * 1.5, 0, math.radians(20))
                CAM.location = (MX + 3 + 1.7, .25, .95); look(CAM, (MX + 3, .4 + .25 * j, .35 + .2 * j)); cam.lens = 40
                cam.dof.focus_distance = (CAM.location - FLEA.location).length
        return
    if name == 'cart':
        show('alley')
        CART.location = (lerp(3.5, -3.0, u), 8.0, abs(math.sin(e * 9)) * .02); CART.rotation_euler = (0, 0, math.radians(90))
        for w in WHEELS: w.rotation_euler = (lerp(0, 6, u), math.radians(90), 0)
        pr, ph = PULLER; pr.location = (CART.location.x - 2.6, 8.0, abs(math.sin(e * 5)) * .03); pr.rotation_euler = (0, 0, math.radians(90))
        CAM.location = (lerp(.8, .3, u), 4.6, .35); look(CAM, (0, 9, 1.0)); cam.lens = 24
        return
    show('house')
    S.view_settings.exposure = 0.7
    vis(DOC); vis(BOY); vis(MOM, name == 'mother')
    for r in RATS: r.hide_render = True
    vis(QUILL, False); DOORL.data.energy = 0
    for c in COINS: vis(c, False)
    DOORH.rotation_euler = (0, 0, 0); FLAPH.rotation_euler = (0, 0, 0)
    DOC.location = (HX + .5, -2.5, 0); DOC.rotation_euler = (0, 0, 0); DHEAD.rotation_euler = (0, 0, 0)
    MOONB.data.energy = 1500; FEVER.data.energy = 18 * (0.8 + .2 * math.sin(t * 3))
    WBG.inputs['Density'].default_value = .03
    if name == 'coins':
        vis(BOY, False); vis(DOC, False)
        for k, c in enumerate(COINS):
            vis(c)
            t0 = .15 + k * .3; ee = max(0, e - t0)
            land = .813 + .006 * k
            z = 1.35 - 4.9 * ee * ee
            if z < land:
                tb = math.sqrt((1.35 - land) / 4.9); bt = ee - tb
                z = land + max(0, .05 * math.sin(bt * 16) * math.exp(-bt * 7))
            c.location = (TX + .15 + .02 * k, TY - .2 + .012 * k, z)
            c.rotation_euler = (math.radians(80 * math.exp(-ee * 2.5) + 4 * k), math.radians(6 * k), ee * 7)
        CAM.location = (TX + .38, TY - .45 + .03 * u, .95 - .02 * u); look(CAM, (TX + .17, TY - .19, .83)); cam.lens = 55
        cam.dof.use_dof = True; cam.dof.focus_distance = (CAM.location - Vector((TX + .17, TY - .19, .83))).length; cam.dof.aperture_fstop = 2.0
        S.view_settings.exposure = 0.4
    elif name == 'grab':
        vis(BOY, False)
        DOC.location = (HX - 1.6, -.2, 0); DOC.rotation_euler = (0, 0, math.radians(-20))
        DHEAD.rotation_euler = (math.radians(-12) + .03 * math.sin(e), 0, math.radians(-10))
        CAM.location = (HX - 1.6 + .75 - .15 * u, -1.35 + .25 * u, .35 + .1 * u); look(CAM, (HX - 1.6, -.2, 1.25)); cam.lens = 26
    elif name == 'door':
        vis(BOY, False); DOORL.data.energy = 120
        sh = 0
        for kt in (.95, 1.45, 1.95):
            dt = e - kt
            if 0 <= dt < .3: sh += math.sin(dt * 90) * math.exp(-dt * 16) * .025
        DOORH.rotation_euler = (0, 0, sh)
        DOC.location = (HX + .9, 1.3, 0); DOC.rotation_euler = (0, 0, math.radians(215))
        DHEAD.rotation_euler = (math.radians(-5), 0, math.radians(-20) * easeIO((e - 1.0) / .5))
        CAM.location = (HX + .2 + .2 * u, -.4 + .4 * u, .95); look(CAM, (HX - 1.2, 3.0, 1.25)); cam.lens = 24
    elif name == 'mother':
        vis(BOY, False); vis(DOC, False); DOORL.data.energy = 60
        DOORH.rotation_euler = (0, 0, math.radians(-100) * ease3(e / .45))
        MHEAD.rotation_euler = (math.radians(-5) + .03 * math.sin(e * 2), 0, math.sin(e * 1.3) * .08)
        MOM.location = (HX - 1.2, lerp(3.9, 3.5, ease3(e / 1.0)), 0)
        DOC.location = (HX - .85, 1.9, 0); DOC.rotation_euler = (0, 0, math.radians(180))
        CAM.location = (HX - .45, 1.15 + .2 * u, 1.62); look(CAM, (HX - 1.2, 3.55, 1.5)); cam.lens = 40
        cam.dof.use_dof = True; cam.dof.focus_distance = (CAM.location - Vector((HX - 1.2, 3.5, 1.55))).length; cam.dof.aperture_fstop = 2.8
    elif name in ('boy', 'lift', 'neck'):
        DOC.location = (BX - 1.0, BY + .25, 0); DOC.rotation_euler = (0, 0, math.radians(-90))
        hd = Vector((BX, BY + .64, .8))
        BHEAD.rotation_euler = (0, 0, math.radians(15) + .05 * math.sin(t * 1.7))
        if name == 'boy':
            vis(DOC, False)
            CAM.location = hd + Vector((-.3 + .06 * u, -.6 + .08 * u, .62 - .06 * u)); look(CAM, hd + Vector((0, -.08, 0))); cam.lens = 40
            cam.dof.use_dof = True; cam.dof.focus_distance = (CAM.location - hd).length; cam.dof.aperture_fstop = 2.4
            FEVER.data.energy = 30 * (0.8 + .2 * math.sin(t * 3))
        elif name == 'lift':
            g = easeIO((e - .25) / 1.3)
            FLAPH.rotation_euler = (0, math.radians(80) * g, 0)
            bpy.context.view_layer.update()
            tip = FLAPH.matrix_world @ Vector((-.9, 0, -.02))
            vis(ROD); set_rod(ROD, (BX - .72, BY + .05, 1.05), tip)
            DHEAD.rotation_euler = (math.radians(22), 0, math.radians(15))
            CAM.location = (BX - .15, BY - 1.0, 1.35); look(CAM, (BX - .1, BY + .45, .8)); cam.lens = 30
        else:
            FLAPH.rotation_euler = (0, math.radians(80), 0)
            vis(DOC, False)
            nk = Vector((BX - .045, BY + .5, .78))
            CAM.location = nk + vlerp((-.08, -.12, .75), (-.05, -.06, .45), easeIO(u)); look(CAM, nk + Vector((0, .07, 0))); cam.lens = 40
            cam.dof.use_dof = True; cam.dof.focus_distance = (CAM.location - nk).length; cam.dof.aperture_fstop = 2.0
    elif name == 'list':
        vis(BOY, False); vis(QUILL)
        wx = lerp(-.25, .2, clamp(e / 1.3, 0, 1))
        QUILL.location = (TX - .1 + wx, TY - .38 + .01 * math.sin(e * 25), .82 + .005 * abs(math.sin(e * 25))); QUILL.rotation_euler = (math.radians(-25), math.radians(25), 0)
        CAM.location = (TX - .05, TY - .75, 1.25); look(CAM, (TX - .05, TY - .25, .81)); cam.lens = 40
        cam.dof.use_dof = True; cam.dof.focus_distance = (CAM.location - Vector((TX, TY - .3, .81))).length; cam.dof.aperture_fstop = 2.2
        S.view_settings.exposure = 0.2
    elif name == 'room':
        vis(BOY, False); FEVER.data.energy = 0
        walk = easeIO(u)
        DOC.location = (HX - 1.2, lerp(2.6, .8, walk), abs(math.sin(e * 5)) * .02 * (1 - walk)); DOC.rotation_euler = (0, 0, 0)
        DHEAD.rotation_euler = (0, 0, math.radians(40) * easeIO((e - 1.6) / .5))
        CAM.location = (HX - 2.2 + 1.0 * u, -2.2, 1.6); look(CAM, (lerp(HX - 1.2, BX, easeIO((e - 1.6) / .9)), 1.2, .9)); cam.lens = 24
        MOONB.data.energy = 2200
    elif name == 'under':
        vis(BOY, False); FEVER.data.energy = 0
        for k, (r, (x0, y0, ph_)) in enumerate(zip(RATS, RATP)):
            r.hide_render = False
            mv = clamp((e - .4 - k * .1) / 1.5, 0, 1)
            r.location = (x0 - .3 * mv, y0 + .3 * math.sin(ph_ + e * 3) * mv, 0); r.rotation_euler = (0, 0, math.radians(-90) + .4 * math.sin(e * 6 + ph_))
        CAM.location = (BX - 1.4 + .25 * u, BY - .3, .1); look(CAM, (BX, BY, .12)); cam.lens = 28
        MOONB.data.energy = 2200
    elif name in ('laugh', 'beak'):
        vis(BOY, False)
        DOC.location = (HX - .6, .2, 0); DOC.rotation_euler = (0, 0, math.radians(-15))
        hp = DOC.location + Vector((0, 0, 1.6))
        if name == 'laugh':
            DHEAD.rotation_euler = (math.radians(-24) * easeIO(e / .45) * (1 - easeIO((e - 1.3) / .4)) + .045 * math.sin(e * 30) * (1 - clamp(e / 1.6, 0, 1)), 0, math.radians(-8))
            CAM.location = hp + Vector((.45 - .1 * u, -.95 + .2 * u, -.12)); look(CAM, hp + Vector((0, -.15, .0))); cam.lens = 40
        else:
            DHEAD.rotation_euler = (math.radians(4), 0, math.radians(-12) + .04 * math.sin(e * 2))
            CAM.location = hp + Vector((-.12, -.75 + .15 * u, .1)); look(CAM, hp + Vector((0, -.2, .08))); cam.lens = 50
        cam.dof.use_dof = True; cam.dof.focus_distance = (CAM.location - (hp + Vector((0, -.15, .05)))).length; cam.dof.aperture_fstop = 2.4
        CANDLE.data.energy = 120 * fl
    elif name == 'coat':
        vis(BOY, False)
        DOC.location = (HX - .3, .4, 0); DOC.rotation_euler = (0, 0, 0)
        RATS[0].hide_render = False; RATS[0].location = (HX - .55, -.15, 0); RATS[0].rotation_euler = (0, 0, math.radians(150) + .3 * math.sin(e * 5))
        z = lerp(1.55, .18, easeIO(u))
        CAM.location = (HX - .55, -.8, z + .05); look(CAM, (HX - .35, .35, z - .1)); cam.lens = 32


# ---------------- run ----------------
if MODE == 'still':
    shot = argv[1]; us = [float(x) for x in argv[2:]]
    for n, a, b in SHOTS:
        if shot != 'all' and n != shot: continue
        if n in ('aerial', 'end'): continue
        for uu in us:
            t = a + (b - a) * uu
            apply(t)
            os.makedirs(os.path.join(HERE, 'stills'), exist_ok=True)
            S.render.filepath = os.path.join(HERE, 'stills', 'st_%s_%.2f.png' % (n, uu))
            bpy.ops.render.render(write_still=True)
elif MODE == 'anim':
    f0, f1 = int(argv[1]), int(argv[2])
    out = os.path.join(HERE, 'story'); os.makedirs(out, exist_ok=True)
    for f in range(f0, f1):
        t = f / FPS
        n = shot_at(t)[0]
        if n in ('aerial', 'end') or t < 13.5: continue
        S.render.filepath = os.path.join(out, 'b_%04d.png' % f)
        if os.path.exists(S.render.filepath): continue
        apply(t)
        bpy.ops.render.render(write_still=True)
