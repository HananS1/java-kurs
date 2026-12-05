import bpy, bmesh, math, random, os, sys
from mathutils import Vector, Euler, Matrix

HERE = os.path.dirname(os.path.abspath(__file__))
argv = sys.argv[sys.argv.index('--') + 1:]
SHOT = argv[0]                       # A | E | F
MODE = argv[1]                       # still | anim
ARGS = [float(x) for x in argv[2:]]
LOWRES = os.environ.get('LOWRES') == '1'
FPS = 30
SHOTS = {'A': (7.52, 13.50), 'E': (33.70, 40.72), 'F': (40.72, 45.84)}
TS, TE = SHOTS[SHOT]

bpy.ops.wm.read_factory_settings(use_empty=True)
exec(open(os.path.join(HERE, 'doc_lib.py')).read())
M_METAL = principled('metal', (0.06, 0.06, 0.065), rough=0.35, metal=0.9)
S = bpy.context.scene
S.render.fps = FPS
S.render.resolution_x, S.render.resolution_y = 1080, 1920
S.render.resolution_percentage = 50 if LOWRES else 100
S.render.engine = 'BLENDER_EEVEE'
E = S.eevee
E.taa_render_samples = 12
E.use_bloom = True; E.bloom_threshold = 0.8; E.bloom_intensity = 0.07; E.bloom_radius = 6
E.use_ssr = True; E.use_gtao = True; E.gtao_distance = 1.0
E.use_volumetric_lights = True; E.volumetric_tile_size = '8'; E.volumetric_samples = 32
E.volumetric_end = 150 if SHOT == 'F' else 60
E.use_soft_shadows = True; E.shadow_cube_size = '512'; E.shadow_cascade_size = '2048'
S.view_settings.view_transform = 'Standard'; S.view_settings.exposure = 0.0

def clamp(x, a, b): return max(a, min(b, x))
def easeIO(u):
    u = clamp(u, 0, 1); return 4 * u ** 3 if u < .5 else 1 - (-2 * u + 2) ** 3 / 2
def lerp(a, b, u): return a + (b - a) * u
def look(obj, at):
    d = Vector(at) - obj.location; obj.rotation_mode = 'QUATERNION'; obj.rotation_quaternion = d.to_track_quat('-Z', 'Y')

# ---------- materials ----------
def noise_color(name, c1, c2, scale=3.0, rough=(0.75, 0.95), bump=0.25, bscale=25, coords='Object'):
    m, n, l = mat(name); p = n['Principled BSDF']
    tc = n.new('ShaderNodeTexCoord')
    nz = n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = scale; nz.inputs['Detail'].default_value = 8
    cr = n.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color = (*c1, 1); cr.color_ramp.elements[1].color = (*c2, 1)
    cr.color_ramp.elements[0].position = 0.35; cr.color_ramp.elements[1].position = 0.7
    l.new(tc.outputs[coords], nz.inputs[0]); l.new(nz.outputs['Fac'], cr.inputs[0]); l.new(cr.outputs[0], p.inputs['Base Color'])
    mr = n.new('ShaderNodeMapRange'); mr.inputs['To Min'].default_value = rough[0]; mr.inputs['To Max'].default_value = rough[1]
    l.new(nz.outputs['Fac'], mr.inputs[0]); l.new(mr.outputs[0], p.inputs['Roughness'])
    nb = n.new('ShaderNodeTexNoise'); nb.inputs['Scale'].default_value = bscale; nb.inputs['Detail'].default_value = 12
    bp = n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump
    l.new(tc.outputs[coords], nb.inputs[0]); l.new(nb.outputs['Fac'], bp.inputs['Height']); l.new(bp.outputs[0], p.inputs['Normal'])
    return m

def cobble():
    m, n, l = mat('cobble'); p = n['Principled BSDF']
    tc = n.new('ShaderNodeTexCoord'); mp = n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1, 1.6, 1)
    vo = n.new('ShaderNodeTexVoronoi'); vo.feature = 'DISTANCE_TO_EDGE'; vo.inputs['Scale'].default_value = 8
    l.new(tc.outputs['Object'], mp.inputs[0]); l.new(mp.outputs[0], vo.inputs[0])
    cr = n.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].position = 0.0; cr.color_ramp.elements[1].position = 0.22
    l.new(vo.outputs['Distance'], cr.inputs[0])
    bp = n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 1.0; bp.inputs['Distance'].default_value = 0.12
    l.new(cr.outputs[0], bp.inputs['Height']); l.new(bp.outputs[0], p.inputs['Normal'])
    vc = n.new('ShaderNodeTexVoronoi'); vc.inputs['Scale'].default_value = 8; l.new(mp.outputs[0], vc.inputs[0])
    cc = n.new('ShaderNodeValToRGB'); cc.color_ramp.elements[0].color = (0.02, 0.018, 0.017, 1); cc.color_ramp.elements[1].color = (0.075, 0.062, 0.05, 1)
    l.new(vc.outputs['Color'], cc.inputs[0])
    mx = n.new('ShaderNodeMixRGB'); mx.blend_type = 'MULTIPLY'; mx.inputs[0].default_value = 1
    l.new(cc.outputs[0], mx.inputs[1]); l.new(cr.outputs[0], mx.inputs[2]); l.new(mx.outputs[0], p.inputs['Base Color'])
    # wet puddles
    pn = n.new('ShaderNodeTexNoise'); pn.inputs['Scale'].default_value = 0.6; l.new(tc.outputs['Object'], pn.inputs[0])
    pr = n.new('ShaderNodeMapRange'); pr.inputs['From Min'].default_value = 0.45; pr.inputs['From Max'].default_value = 0.6
    pr.inputs['To Min'].default_value = 0.12; pr.inputs['To Max'].default_value = 0.75
    l.new(pn.outputs['Fac'], pr.inputs[0]); l.new(pr.outputs[0], p.inputs['Roughness'])
    return m

M_PLASTER = [noise_color('plaster%d' % k, c1, c2, scale=1.2, bump=0.35) for k, (c1, c2) in enumerate([
    ((0.18, 0.10, 0.05), (0.42, 0.26, 0.12)), ((0.20, 0.07, 0.04), (0.45, 0.18, 0.09)),
    ((0.22, 0.17, 0.10), (0.45, 0.38, 0.25)), ((0.15, 0.09, 0.06), (0.33, 0.2, 0.12))])]
M_STONE = noise_color('stone', (0.12, 0.11, 0.1), (0.3, 0.28, 0.25), scale=4, bump=0.4)
M_ROOF = noise_color('roof', (0.12, 0.04, 0.02), (0.32, 0.12, 0.05), scale=6, bump=0.5, bscale=60)
M_WIN = principled('win', (0.005, 0.005, 0.006), rough=0.15)
M_WINLIT = emission('winlit', (1.0, 0.55, 0.2), 3.0)
M_SHUT = noise_color('shutter', (0.04, 0.06, 0.04), (0.10, 0.13, 0.08), scale=8, bump=0.3, bscale=80)
M_FLAME = emission('flame', (1.0, 0.45, 0.08), 25.0)
M_COBBLE = cobble()
M_RAT = noise_color('rat', (0.03, 0.025, 0.022), (0.08, 0.065, 0.055), scale=30, rough=(0.45, 0.7), bump=0.6, bscale=200)
M_RATTAIL = principled('rattail', (0.16, 0.1, 0.09), rough=0.35)
M_RATEYE = emission('rateye', (1.0, 0.1, 0.05), 30.0)

# ---------- mesh builder (one object per material to keep it fast) ----------
class Builder:
    def __init__(self): self.parts = {}
    def box(self, m, c, size, rz=0.0):
        bm = self.parts.setdefault(m.name, (m, bmesh.new()))[1]
        r = bmesh.ops.create_cube(bm, size=1.0)
        M_ = Matrix.Translation(Vector(c)) @ Matrix.Rotation(rz, 4, 'Z') @ Matrix.Diagonal((*size, 1))
        bmesh.ops.transform(bm, matrix=M_, verts=r['verts'])
    def roof(self, m, c, sx, sy, h, rz=0.0):
        bm = self.parts.setdefault(m.name, (m, bmesh.new()))[1]
        x, y, z = c; hx, hy = sx / 2, sy / 2
        pts = [(-hx, -hy, 0), (hx, -hy, 0), (hx, hy, 0), (-hx, hy, 0), (-hx, 0, h), (hx, 0, h)]
        R = Matrix.Rotation(rz, 3, 'Z')
        v = [bm.verts.new(Vector((x, y, z)) + R @ Vector(p)) for p in pts]
        for f in [(0, 1, 5, 4), (2, 3, 4, 5), (0, 4, 3), (1, 2, 5), (0, 3, 2, 1)]:
            bm.faces.new([v[i] for i in f])
    def build(self, name):
        for k, (m, bm) in self.parts.items():
            me = bpy.data.meshes.new(name + k); bm.to_mesh(me); bm.free()
            o = bpy.data.objects.new(name + k, me); link(o); me.materials.append(m)

def facade_row(B, side, y0, y1, rnd):
    """houses along the street; side=-1 (left, facade at x=-W/2 facing +x) or +1"""
    y = y0
    while y < y1:
        w = rnd.uniform(4.0, 7.5); h = rnd.choice([9.5, 11, 12.5, 14])
        fx = side * 2.3 + side * rnd.uniform(0, 0.35)       # slightly irregular facade line
        pm = rnd.choice(M_PLASTER)
        B.box(pm, (fx + side * 4, y + w / 2, h / 2), (8, w - 0.04, h))
        B.box(M_STONE, (fx - side * 0.04, y + w / 2, 0.45), (0.12, w, 0.9))               # base course
        for fl in range(1, int(h // 3.1)):
            B.box(M_STONE, (fx - side * 0.08, y + w / 2, fl * 3.1 + 0.3), (0.18, w, 0.14))  # cornice
        B.box(M_STONE, (fx - side * 0.25, y + w / 2, h + 0.1), (0.6, w + 0.2, 0.25))       # eave
        B.box(M_ROOF, (fx - side * 0.3, y + w / 2, h + 0.3), (0.7, w + 0.25, 0.2))
        ncol = max(1, int((w - 1.2) // 1.9))
        for fl in range(1, int(h // 3.1)):
            for c in range(ncol):
                wy = y + 0.6 + (c + 0.5) * (w - 1.2) / ncol
                wz = fl * 3.1 + 1.45
                lit = rnd.random() < 0.22
                B.box(M_WINLIT if lit else M_WIN, (fx - side * 0.0, wy, wz), (0.1, 0.8, 1.35))
                B.box(M_STONE, (fx - side * 0.07, wy, wz - 0.75), (0.16, 1.0, 0.1))
                if rnd.random() < 0.7:
                    ang = rnd.uniform(0.2, 1.4)
                    for sy in (-1, 1):
                        B.box(M_SHUT, (fx - side * 0.06 - side * 0.25 * math.sin(ang), wy + sy * (0.42 + 0.25 * math.cos(ang)), wz), (0.05, 0.5, 1.4), rz=sy * side * ang)
        # door
        dy = y + rnd.uniform(1.0, w - 1.6)
        B.box(M_WIN, (fx, dy, 1.15), (0.1, 1.2, 2.3)); B.box(M_STONE, (fx - side * 0.06, dy, 2.38), (0.16, 1.5, 0.2))
        y += w

TORCHES = []
def torch(x, y, z, side):
    add_box((0.06, 0.06, 0.5), (x, y, z - 0.25), M_WOOD)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.09, location=(x, y, z + 0.08)); f = bpy.context.object
    f.scale = (0.8, 0.8, 1.6); f.data.materials.append(M_FLAME)
    bpy.ops.object.light_add(type='POINT', location=(x - side * 0.25, y, z + 0.25)); L = bpy.context.object
    L.data.color = (1.0, 0.42, 0.1); L.data.energy = 260; L.data.shadow_soft_size = 0.15
    TORCHES.append((L, f, random.uniform(0, 100)))

def world_bg(col, dens, vcol=(1, 1, 1)):
    Wd = bpy.data.worlds.new('w'); S.world = Wd; Wd.use_nodes = True
    bg = Wd.node_tree.nodes['Background']; bg.inputs[0].default_value = (*col, 1); bg.inputs[1].default_value = 1
    vs = Wd.node_tree.nodes.new('ShaderNodeVolumePrincipled'); vs.inputs['Density'].default_value = dens
    vs.inputs['Color'].default_value = (*vcol, 1); vs.inputs['Anisotropy'].default_value = 0.4
    Wd.node_tree.links.new(vs.outputs[0], Wd.node_tree.nodes['World Output'].inputs['Volume'])
    return vs

def moon(strength=0.5, rot=(math.radians(55), 0, math.radians(30))):
    bpy.ops.object.light_add(type='SUN', rotation=rot); L = bpy.context.object
    L.data.color = (0.45, 0.6, 1.0); L.data.energy = strength; L.data.angle = math.radians(1.5); return L

def build_rat(name):
    parts = []
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(0, 0, 0.055)); b = bpy.context.object
    b.scale = (0.055, 0.12, 0.05); b.data.materials.append(M_RAT); parts.append(b)
    bpy.ops.mesh.primitive_cone_add(radius1=0.04, radius2=0.008, depth=0.09, location=(0, -0.15, 0.05)); h = bpy.context.object
    h.rotation_euler = (math.radians(95), 0, 0); h.data.materials.append(M_RAT); parts.append(h)
    for sx in (-1, 1):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.018, location=(sx * 0.03, -0.12, 0.09)); e = bpy.context.object
        e.scale = (1, 0.4, 1); e.data.materials.append(M_RATTAIL); parts.append(e)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.006, location=(sx * 0.022, -0.155, 0.068)); ey = bpy.context.object
        ey.data.materials.append(M_RATEYE); parts.append(ey)
    cu = bpy.data.curves.new('tail', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = 0.006; cu.bevel_resolution = 2
    sp = cu.splines.new('BEZIER'); sp.bezier_points.add(2)
    for p, c in zip(sp.bezier_points, [(0, 0.11, 0.045), (0.04, 0.22, 0.02), (-0.03, 0.33, 0.01)]):
        p.co = c; p.handle_left_type = p.handle_right_type = 'AUTO'
    t = bpy.data.objects.new('tail', cu); link(t); cu.materials.append(M_RATTAIL); parts.append(t)
    for p in parts: p.select_set(False)
    bpy.ops.object.select_all(action='DESELECT')
    for p in parts:
        if p.type == 'CURVE':
            bpy.context.view_layer.objects.active = p; p.select_set(True); bpy.ops.object.convert(target='MESH'); p.select_set(False)
    for p in parts: p.select_set(True)
    bpy.context.view_layer.objects.active = parts[0]; bpy.ops.object.join()
    r = bpy.context.object; r.name = name
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
    r.scale = (1.6, 1.6, 1.6); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    bpy.ops.object.shade_smooth(); return r

cam_d = bpy.data.cameras.new('cam'); cam_d.sensor_fit = 'VERTICAL'; cam_d.sensor_height = 36
CAM = bpy.data.objects.new('cam', cam_d); link(CAM); S.camera = CAM
rnd = random.Random(11)

# ================= SHOT A / E : alley =================
if SHOT in ('A', 'E'):
    vs = world_bg((0.002, 0.003, 0.008), 0.022 if SHOT == 'A' else 0.03, (0.75, 0.85, 1.0) if SHOT == 'A' else (0.7, 1.0, 0.6))
    B = Builder()
    facade_row(B, -1, -12, 70, rnd); facade_row(B, 1, -12, 70, rnd)
    B.build('city')
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 29, 0)); st = bpy.context.object
    st.scale = (5.2, 90, 1); bpy.ops.object.transform_apply(scale=True); st.data.materials.append(M_COBBLE)
    # gutter channel
    add_box((0.35, 90, 0.02), (0, 29, 0.005), principled('gutter', (0.01, 0.01, 0.012), rough=0.05))
    for k, y in enumerate(range(-4, 62, 9)):
        side = -1 if k % 2 == 0 else 1
        torch(side * 2.15, y + 2, 3.0, side)
    moon(1.2)
    # far end glow (city fire) for depth
    bpy.ops.object.light_add(type='POINT', location=(0, 64, 4)); fg = bpy.context.object
    fg.data.color = (1.0, 0.3, 0.06); fg.data.energy = 3000; fg.data.shadow_soft_size = 3
    # some barrels / crates
    for y in (6.5, 14, 23, 31):
        sx = rnd.choice((-1, 1))
        add_cyl(0.32, 0.85, (sx * 1.75, y, 0.425), noise_color('barrel%d' % y, (0.07, 0.04, 0.02), (0.16, 0.09, 0.04), scale=12, bump=0.4), 24)
        add_box((0.6, 0.6, 0.5), (sx * 1.7, y + 0.9, 0.25), M_SHUT)
    # the doctor
    root, head = build_doctor('w')
    DOC = (root, head)
    # hanging laundry lines / beams across the alley for silhouette depth
    for y in (9, 21, 37):
        add_box((4.8, 0.12, 0.12), (0, y, 7.5), M_WOOD)
    RATS = []
    if SHOT == 'E':
        base = build_rat('rat0'); RATS.append(base)
        for k in range(1, 40):
            r = base.copy(); r.data = base.data; link(r); RATS.append(r)
        RATP = [(rnd.uniform(-1.6, 1.9), rnd.uniform(2.5, 14), rnd.uniform(1.2, 2.4), rnd.uniform(0, 6.28), rnd.uniform(36.85, 38.8)) for _ in RATS]

    def apply(t):
        for L, f, ph in TORCHES:
            fl = 0.75 + 0.25 * math.sin(t * 13 + ph) * math.sin(t * 7.3 + ph * 2) + 0.08 * math.sin(t * 31 + ph)
            L.data.energy = 260 * fl; f.scale = (0.8, 0.8, 1.6 * (0.85 + 0.25 * fl))
        if SHOT == 'A':
            u = (t - TS) / (TE - TS)
            # doctor walks away down the alley
            dy = 3.0 + 1.25 * (t - TS)
            step = (t - TS) * 5.0
            root.location = (0.35 + 0.1 * math.sin(step * 0.5), dy, abs(math.sin(step)) * 0.035)
            root.rotation_euler = (0, math.sin(step) * 0.03, math.pi + math.sin(step * 0.5) * 0.04)
            head.rotation_euler = (math.radians(4), 0, math.sin(t * 0.8) * 0.15 + (math.radians(-55) * easeIO((t - 11.4) / 0.6) * (1 - easeIO((t - 12.9) / 0.5))))
            # camera: crane up from the cobbles and follow
            k = easeIO(u)
            CAM.data.lens = 26
            CAM.location = (lerp(-0.6, 0.1, k), dy - lerp(4.2, 3.3, k), lerp(0.35, 1.9, k))
            look(CAM, (0.2, dy + 3.5, lerp(1.6, 1.4, k)))
        else:
            # ground-level camera, slow push; doctor waits far away in the fog
            u = (t - TS) / (TE - TS)
            CAM.data.lens = 22
            CAM.location = (0.6, lerp(-1.0, 1.2, easeIO(u)), 0.22)
            look(CAM, (0.0, 20, 2.6))
            root.location = (-0.2, 24, 0); root.rotation_euler = (0, 0, math.pi * 0 + 0)
            head.rotation_euler = (math.radians(-6), 0, math.sin(t * 0.6) * 0.1)
            for r, (x0, y0, sp, ph, t0) in zip(RATS, RATP):
                if t < t0: r.hide_render = True; continue
                e = t - t0; y = y0 - sp * e
                x = x0 + 0.15 * math.sin(e * 4 + ph)
                r.hide_render = y < -2.5
                r.location = (x, y, abs(math.sin(e * 22 + ph)) * 0.02)
                r.rotation_euler = (0, 0, math.cos(e * 4 + ph) * 0.25)
        M_EYE.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 20 if SHOT == 'E' else 6

# ================= SHOT F : aerial over Rome =================
if SHOT == 'F':
    world_bg((0.012, 0.018, 0.04), 0.004, (0.8, 0.8, 0.85))
    B = Builder()
    for bx in range(-7, 8):
        for by in range(-4, 16):
            cx, cy = bx * 14, by * 14
            if rnd.random() < 0.06: continue   # piazza
            # one block = several houses
            for k in range(rnd.randint(3, 6)):
                w, d = rnd.uniform(4, 9), rnd.uniform(4, 9); h = rnd.uniform(7, 17)
                x = cx + rnd.uniform(-4, 4); y = cy + rnd.uniform(-4, 4); rz = rnd.choice((0, math.pi / 2))
                B.box(rnd.choice(M_PLASTER), (x, y, h / 2), (w, d, h), rz)
                B.roof(M_ROOF, (x, y, h), w + 0.4, d + 0.4, rnd.uniform(1.5, 2.6), rz)
                if rnd.random() < 0.35:
                    B.box(M_WINLIT, (x + (w / 2 + 0.01) * (1 if rz == 0 else 0), y + (d / 2 + 0.01) * (0 if rz == 0 else 1), h * 0.6), (0.4, 0.4, 0.8), rz)
    B.build('rome')
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 80, 0)); g = bpy.context.object
    g.scale = (400, 400, 1); bpy.ops.object.transform_apply(scale=True); g.data.materials.append(M_COBBLE)
    # domes (Rome skyline)
    def dome(x, y, r, h):
        add_cyl(r * 1.05, h, (x, y, h / 2), M_PLASTER[2], 48)
        add_cyl(r * 0.9, r * 0.5, (x, y, h + r * 0.25), M_PLASTER[2], 48)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=r * 0.88, location=(x, y, h + r * 0.5), segments=48, ring_count=24)
        o = bpy.context.object; o.scale = (1, 1, 1.15); o.data.materials.append(principled('lead%d' % x, (0.09, 0.1, 0.11), rough=0.4, metal=0.6))
        bpy.ops.object.shade_smooth()
        add_cyl(r * 0.18, r * 0.5, (x, y, h + r * 1.5 + r * 0.25), M_PLASTER[2], 16)
    dome(10, 120, 14, 30); dome(-40, 70, 7, 20); dome(55, 90, 6, 18); dome(-15, 160, 9, 22)
    # plague fires + smoke
    FIRES = []
    M_SMOKE, nS, lS = mat('smoke'); nS.remove(nS['Principled BSDF'])
    vv = nS.new('ShaderNodeVolumePrincipled'); vv.inputs['Color'].default_value = (0.25, 0.23, 0.22, 1)
    tc = nS.new('ShaderNodeTexCoord'); nz = nS.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 1.2; nz.inputs['Detail'].default_value = 6
    gr = nS.new('ShaderNodeTexGradient'); gr.gradient_type = 'SPHERICAL'
    lS.new(tc.outputs['Object'], nz.inputs[0]); lS.new(tc.outputs['Object'], gr.inputs[0])
    mm = nS.new('ShaderNodeMath'); mm.operation = 'MULTIPLY'; lS.new(nz.outputs['Fac'], mm.inputs[0]); lS.new(gr.outputs['Fac'], mm.inputs[1])
    m2 = nS.new('ShaderNodeMath'); m2.operation = 'MULTIPLY'; m2.inputs[1].default_value = 3.0; lS.new(mm.outputs[0], m2.inputs[0])
    lS.new(m2.outputs[0], vv.inputs['Density']); lS.new(vv.outputs[0], nS['Material Output'].inputs['Volume'])
    for k in range(9):
        x, y = rnd.uniform(-60, 60), rnd.uniform(20, 170)
        bpy.ops.object.light_add(type='POINT', location=(x, y, 3)); L = bpy.context.object
        L.data.color = (1.0, 0.35, 0.07); L.data.energy = 150000; L.data.shadow_soft_size = 3
        bpy.ops.mesh.primitive_uv_sphere_add(radius=1.6, location=(x, y, 1.2)); f = bpy.context.object
        f.scale = (1, 1, 1.4); f.data.materials.append(M_FLAME)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(x, y + 4, 22)); sm = bpy.context.object
        sm.scale = (7, 7, 22); sm.data.materials.append(M_SMOKE)
        FIRES.append((L, f, rnd.uniform(0, 50)))
    moon(2.2, (math.radians(62), 0, math.radians(200)))
    def apply(t):
        u = easeIO((t - TS) / (TE - TS))
        CAM.data.lens = 24
        CAM.location = (lerp(-6, 4, u), lerp(-38, 2, u), lerp(70, 52, u))
        look(CAM, (lerp(0, 8, u), lerp(60, 110, u), 0))
        for L, f, ph in FIRES:
            fl = 0.7 + 0.3 * math.sin(t * 9 + ph) * math.sin(t * 5.7 + ph)
            L.data.energy = 150000 * fl; f.scale = (1, 1, 1.4 * (0.8 + 0.3 * fl))

# ---------- render ----------
if MODE == 'still':
    os.makedirs(os.path.join(HERE, 'stills'), exist_ok=True)
    for t in ARGS:
        apply(t)
        if os.environ.get('DBGP'):
            print('DBG objs', len(S.objects), 'cam', tuple(CAM.location), [ (o.name, tuple(round(v,2) for v in o.dimensions)) for o in S.objects if not o.name.startswith(('city','Cyl','Cube','Point','Sphere.0'))][:40]); continue
        S.render.filepath = os.path.join(HERE, 'stills', 'w%s_%05.2f.png' % (SHOT, t))
        bpy.ops.render.render(write_still=True)
else:
    f0, f1 = int(ARGS[0]), int(ARGS[1])
    out = os.path.join(HERE, 'world'); os.makedirs(out, exist_ok=True)
    if os.environ.get('PCT'): S.render.resolution_percentage = int(os.environ['PCT'])
    for f in range(f0, f1):
        t = f / FPS
        if t < TS - 1e-6 or t > TE + 0.02: continue
        apply(t)
        S.render.filepath = os.path.join(out, 'b_%04d.png' % f)
        if os.path.exists(S.render.filepath): continue
        bpy.ops.render.render(write_still=True)
