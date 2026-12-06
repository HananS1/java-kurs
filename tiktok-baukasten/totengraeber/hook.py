import bpy, bmesh, math, random, json, os, sys
from mathutils import Vector, Euler

HERE = os.path.dirname(os.path.abspath(__file__))
JOB = os.path.join(HERE, '..', 'job')
argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
MODE = argv[0] if argv else 'still'          # still | anim
STILLS = [float(x) for x in argv[1:]] if MODE == 'still' else []
LOWRES = os.environ.get('LOWRES') == '1'

FPS = 30
SP3 = 1.95          # tube spacing (m)
TR = 0.78           # tube radius
GH = 2.55           # glass height
TARGET = 21
T0, T1, LAND, FLASH, REVEAL_END = 0.10, 5.25, 5.35, 5.97, 7.52
SHATTER = FLASH + 0.42
JOBS = ['TOTENGRÄBER', 'HOFNARR', 'KAMINKEHRER', 'LANDSKNECHT', 'GERBER', 'HAUSIERER', 'PESTARZT']
TJOB = os.environ.get('TJOB', 'PESTARZT')
OFF = (JOBS.index(TJOB) - TARGET) % 7
def job_of(i): return JOBS[(i + OFF) % 7]
NFR = int(round(REVEAL_END * FPS)) + 1

def clamp(x, a, b): return max(a, min(b, x))
def ease3(u): u = clamp(u, 0, 1); return 1 - (1 - u) ** 3
def easeIO(u):
    u = clamp(u, 0, 1); return 4 * u ** 3 if u < .5 else 1 - (-2 * u + 2) ** 3 / 2
def pos(t):
    if t < T0: return 0.0
    u = clamp((t - T0) / (T1 - T0), 0, 1)
    p = TARGET * ease3(u) + 0.42 * math.sin(clamp((u - 0.80) / 0.20, 0, 1) * math.pi)
    if t > T1:
        d = t - T1; p = TARGET + math.sin(d * 22) * math.exp(-d * 9) * 0.05
    return p

bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene
S.render.fps = FPS
S.render.resolution_x, S.render.resolution_y = 1080, 1920
S.render.resolution_percentage = 50 if LOWRES else 100
S.render.engine = 'BLENDER_EEVEE'
E = S.eevee
E.taa_render_samples = 12
E.use_bloom = True; E.bloom_threshold = 0.9; E.bloom_intensity = 0.06; E.bloom_radius = 6.5
E.use_ssr = True; E.use_ssr_refraction = True; E.ssr_thickness = 0.3
E.use_gtao = True; E.gtao_distance = 0.6
E.use_volumetric_lights = True; E.volumetric_tile_size = '8'; E.volumetric_samples = 32
E.volumetric_end = 40
E.use_soft_shadows = True; E.shadow_cube_size = '1024'
E.use_motion_blur = True; E.motion_blur_shutter = 0.45
S.view_settings.view_transform = 'Standard'
S.view_settings.exposure = -0.2

FONT = bpy.data.fonts.load(os.path.join(HERE, 'Montserrat-ExtraBold.ttf'))

# ---------- materials ----------
def mat(name):
    m = bpy.data.materials.new(name); m.use_nodes = True
    return m, m.node_tree.nodes, m.node_tree.links
def principled(name, col, rough=.5, metal=0., emis=None, es=0., spec=.5):
    m, n, l = mat(name); p = n['Principled BSDF']
    p.inputs['Base Color'].default_value = (*col, 1); p.inputs['Roughness'].default_value = rough
    p.inputs['Metallic'].default_value = metal
    p.inputs['Specular IOR Level'].default_value = spec
    if emis:
        p.inputs['Emission Color'].default_value = (*emis, 1); p.inputs['Emission Strength'].default_value = es
    return m
def emission(name, col, s):
    m, n, l = mat(name); n.remove(n['Principled BSDF'])
    e = n.new('ShaderNodeEmission'); e.inputs[0].default_value = (*col, 1); e.inputs[1].default_value = s
    l.new(e.outputs[0], n['Material Output'].inputs[0]); return m
def glass_mat(name, scratch=1.0, tint=(0.75, 0.85, 1.0)):
    m, n, l = mat(name); n.remove(n['Principled BSDF'])
    out = n['Material Output']
    lw = n.new('ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value = 0.35
    tr = n.new('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value = (*tint, 1)
    gl = n.new('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value = 0.04
    # scratches / grime: stretched noise -> more reflection + slight white haze
    tc = n.new('ShaderNodeTexCoord'); mp = n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (40, 40, 3)
    nz = n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 6; nz.inputs['Detail'].default_value = 12
    cr = n.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].position = 0.62; cr.color_ramp.elements[1].position = 0.70
    l.new(tc.outputs['Object'], mp.inputs[0]); l.new(mp.outputs[0], nz.inputs[0]); l.new(nz.outputs['Fac'], cr.inputs[0])
    nz2 = n.new('ShaderNodeTexNoise'); nz2.inputs['Scale'].default_value = 2.5; nz2.inputs['Detail'].default_value = 4
    cr2 = n.new('ShaderNodeValToRGB'); cr2.color_ramp.elements[0].position = 0.45; cr2.color_ramp.elements[1].position = 0.8
    l.new(tc.outputs['Object'], nz2.inputs[0]); l.new(nz2.outputs['Fac'], cr2.inputs[0])
    fac = n.new('ShaderNodeMath'); fac.operation = 'ADD'
    l.new(lw.outputs['Facing'], fac.inputs[0])
    sc = n.new('ShaderNodeMath'); sc.operation = 'MULTIPLY'; sc.inputs[1].default_value = 0.35 * scratch
    l.new(cr.outputs[0], sc.inputs[0])
    sm = n.new('ShaderNodeMath'); sm.operation = 'MULTIPLY'; sm.inputs[1].default_value = 0.07 * scratch
    l.new(cr2.outputs[0], sm.inputs[0])
    fac2 = n.new('ShaderNodeMath'); fac2.operation = 'ADD'; l.new(sc.outputs[0], fac2.inputs[0]); l.new(sm.outputs[0], fac2.inputs[1])
    l.new(fac2.outputs[0], fac.inputs[1])
    fcl = n.new('ShaderNodeClamp'); l.new(fac.outputs[0], fcl.inputs[0])
    mx = n.new('ShaderNodeMixShader')
    l.new(fcl.outputs[0], mx.inputs[0]); l.new(tr.outputs[0], mx.inputs[1]); l.new(gl.outputs[0], mx.inputs[2])
    # faint haze emission from grime so the glass reads in the dark
    em = n.new('ShaderNodeEmission'); em.inputs[0].default_value = (0.7, 0.8, 1, 1)
    ems = n.new('ShaderNodeMath'); ems.operation = 'MULTIPLY'; ems.inputs[1].default_value = 0.08
    l.new(fac2.outputs[0], ems.inputs[0]); l.new(ems.outputs[0], em.inputs[1])
    ad = n.new('ShaderNodeAddShader'); l.new(mx.outputs[0], ad.inputs[0]); l.new(em.outputs[0], ad.inputs[1])
    l.new(ad.outputs[0], out.inputs[0])
    m.blend_method = 'BLEND'; m.shadow_method = 'NONE'; m.show_transparent_back = False
    return m
def volume_mat(name, dens, col=(1, 1, 1)):
    m, n, l = mat(name); n.remove(n['Principled BSDF'])
    v = n.new('ShaderNodeVolumePrincipled'); v.inputs['Density'].default_value = dens
    v.inputs['Color'].default_value = (*col, 1); v.inputs['Anisotropy'].default_value = 0.3
    l.new(v.outputs[0], n['Material Output'].inputs['Volume']); return m

M_FLOOR = principled('floor', (0.018, 0.018, 0.02), rough=0.22, metal=0.3)
M_METAL = principled('metal', (0.06, 0.06, 0.065), rough=0.35, metal=0.9)
M_DARKMETAL = principled('dmetal', (0.02, 0.02, 0.022), rough=0.5, metal=0.8)
M_WALL = principled('wall', (0.05, 0.02, 0.02), rough=0.6, metal=0.5)
M_RING = emission('ring', (0.75, 0.85, 1.0), 9.0)
M_LAMP = emission('lamp', (0.9, 0.95, 1.0), 25.0)
M_REDSTRIP = emission('redstrip', (1.0, 0.04, 0.02), 6.0)
M_BEACON = emission('beacon', (1.0, 0.06, 0.02), 30.0)
M_PLATE = principled('plate', (0.02, 0.02, 0.025), rough=0.4, metal=0.6)
M_PLATE_SEL = principled('plate_sel', (0.03, 0.015, 0.005), rough=0.4, metal=0.6, emis=(1.0, 0.30, 0.04), es=0.0)
M_TEXT = emission('text', (1, 1, 1), 2.2)
M_GLASS = glass_mat('glass')
M_FOG = volume_mat('tubefog', 0.05, (0.85, 0.9, 1.0))

# hazard stripe material
def hazard():
    m, n, l = mat('hazard'); p = n['Principled BSDF']
    tc = n.new('ShaderNodeTexCoord'); w = n.new('ShaderNodeTexWave'); w.wave_type = 'BANDS'; w.bands_direction = 'DIAGONAL'
    w.inputs['Scale'].default_value = 3.0; w.inputs['Distortion'].default_value = 0
    cr = n.new('ShaderNodeValToRGB'); cr.color_ramp.interpolation = 'CONSTANT'
    cr.color_ramp.elements[0].color = (0.01, 0.01, 0.01, 1); cr.color_ramp.elements[1].position = 0.5
    cr.color_ramp.elements[1].color = (0.55, 0.38, 0.02, 1)
    l.new(tc.outputs['Object'], w.inputs[0]); l.new(w.outputs['Fac'], cr.inputs[0]); l.new(cr.outputs[0], p.inputs['Base Color'])
    p.inputs['Roughness'].default_value = 0.5
    return m
M_HAZ = hazard()

def link(o, coll=None):
    (coll or S.collection).objects.link(o); return o
def add_cyl(r, d, loc, m, verts=64, cap=True):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=d, location=loc, vertices=verts,
                                        end_fill_type='NGON' if cap else 'NOTHING')
    o = bpy.context.object; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
def add_box(size, loc, m):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o = bpy.context.object
    o.scale = size; o.data.materials.append(m); return o

# ---------- world ----------
W = bpy.data.worlds.new('w'); S.world = W; W.use_nodes = True
bg = W.node_tree.nodes['Background']; bg.inputs[0].default_value = (0.0, 0.0, 0.0, 1); bg.inputs[1].default_value = 0
vs = W.node_tree.nodes.new('ShaderNodeVolumePrincipled'); vs.inputs['Density'].default_value = 0.022
vs.inputs['Anisotropy'].default_value = 0.45
W.node_tree.links.new(vs.outputs[0], W.node_tree.nodes['World Output'].inputs['Volume'])

# floor + wall + ceiling
bpy.ops.mesh.primitive_plane_add(size=1, location=(SP3 * 12, 0, 0)); fl = bpy.context.object
fl.scale = (90, 30, 1); fl.data.materials.append(M_FLOOR)
add_box((SP3 * 60, 0.25, 0.02), (SP3 * 12, -1.35, 0.011), M_HAZ)
add_box((SP3 * 60, 0.3, 7), (SP3 * 12, 2.6, 3.5), M_WALL)
add_box((SP3 * 60, 6, 0.2), (SP3 * 12, 0, 6.2), M_DARKMETAL)
add_box((SP3 * 60, 0.05, 0.05), (SP3 * 12, 2.42, 4.55), M_REDSTRIP)
add_box((SP3 * 60, 0.05, 0.04), (SP3 * 12, 2.42, 0.35), M_REDSTRIP)

# ---------- ghost cards ----------
GMETA = json.load(open(os.path.join(JOB, 'figs', 'ghosts.json')))
def ghost_mat(key):
    m, n, l = mat('g_' + key); n.remove(n['Principled BSDF'])
    tex = n.new('ShaderNodeTexImage'); tex.image = bpy.data.images.load(os.path.join(JOB, 'figs', 'g_%s.png' % key))
    em = n.new('ShaderNodeEmission'); em.inputs[0].default_value = (0.55, 0.66, 0.8, 1); em.inputs[1].default_value = 1.2
    tr = n.new('ShaderNodeBsdfTransparent'); mx = n.new('ShaderNodeMixShader')
    l.new(tex.outputs['Alpha'], mx.inputs[0]); l.new(tr.outputs[0], mx.inputs[1]); l.new(em.outputs[0], mx.inputs[2])
    l.new(mx.outputs[0], n['Material Output'].inputs[0])
    m.blend_method = 'HASHED'; m.shadow_method = 'NONE'; return m
GMATS = {}
M_EYE_RED = emission('eye_red', (1.0, 0.12, 0.03), 40.0)

# ---------- plague doctor ----------
M_LEATHER = principled('wax', (0.04, 0.032, 0.026), rough=0.18, spec=1.0)
M_MASK = principled('mask', (0.16, 0.10, 0.055), rough=0.3, spec=0.7)
M_HAT = principled('hat', (0.012, 0.012, 0.012), rough=0.3, spec=0.6)
M_WOOD = principled('wood', (0.09, 0.05, 0.02), rough=0.55)
M_GLOVE = principled('glove', (0.03, 0.025, 0.02), rough=0.35)
def add_bump(m, scale, strength, stretch=(1,1,1)):
    n = m.node_tree.nodes; l = m.node_tree.links; p = n['Principled BSDF']
    tc = n.new('ShaderNodeTexCoord'); mp = n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = stretch
    nz = n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = scale; nz.inputs['Detail'].default_value = 10; nz.inputs['Roughness'].default_value = 0.6
    bp = n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = strength
    l.new(tc.outputs['Object'], mp.inputs[0]); l.new(mp.outputs[0], nz.inputs[0]); l.new(nz.outputs['Fac'], bp.inputs['Height']); l.new(bp.outputs[0], p.inputs['Normal'])
    rr = n.new('ShaderNodeMapRange'); rr.inputs['To Min'].default_value = 0.12; rr.inputs['To Max'].default_value = 0.5
    l.new(nz.outputs['Fac'], rr.inputs[0]); l.new(rr.outputs[0], p.inputs['Roughness'])
add_bump(M_LEATHER, 2.2, 0.22, (3, 3, 0.5))
add_bump(M_MASK, 7.0, 0.2)
add_bump(M_HAT, 6.0, 0.15)
M_EYE = principled('eyeglass', (0.05, 0.02, 0.0), rough=0.05, emis=(1.0, 0.42, 0.08), es=4.0, spec=1.0)
M_EYE_D = principled('eyeglass_d', (0.05, 0.02, 0.0), rough=0.05, emis=(1.0, 0.42, 0.08), es=1.5, spec=1.0)

def lathe(name, prof, folds=0, famp=0.0, seg=72, flat=0.85, m=None):
    """prof: list of (z, r) bottom->top; folds add vertical cloth folds growing toward the hem."""
    bm = bmesh.new(); rings = []
    zmin, zmax = prof[0][0], prof[-1][0]
    rnd = random.Random(len(name))
    ph = [rnd.uniform(0, 6.28) for _ in range(3)]
    for z, r in prof:
        k = 1 - (z - zmin) / (zmax - zmin + 1e-6)
        ring = []
        for j in range(seg):
            a = 2 * math.pi * j / seg
            f = 1 + famp * k * (math.sin(folds * a + ph[0]) * 0.7 + math.sin(folds * 1.7 * a + ph[1]) * 0.3) if folds else 1
            ring.append(bm.verts.new((math.cos(a) * r * f, math.sin(a) * r * f * flat, z)))
        rings.append(ring)
    for a_, b_ in zip(rings, rings[1:]):
        for j in range(seg):
            bm.faces.new((a_[j], a_[(j + 1) % seg], b_[(j + 1) % seg], b_[j]))
    bm.faces.new(list(reversed(rings[0]))); bm.faces.new(rings[-1])
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); link(o)
    for p in me.polygons: p.use_smooth = True
    if m: me.materials.append(m)
    sub = o.modifiers.new('s', 'SUBSURF'); sub.levels = 1; sub.render_levels = 2
    return o

def cone_between(name, a, b, r1, r2, m, seg=32):
    a, b = Vector(a), Vector(b); d = b - a
    bpy.ops.mesh.primitive_cone_add(radius1=r1, radius2=r2, depth=d.length, vertices=seg, location=(a + b) / 2)
    o = bpy.context.object; o.name = name
    o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = d.to_track_quat('Z', 'Y')
    o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o

def build_doctor(tag, eye_m=None):
    root = bpy.data.objects.new('doc_' + tag, None); link(root)
    parts = []
    robe = lathe('robe_' + tag, [(0, .46), (.25, .43), (.6, .36), (.95, .29), (1.2, .25), (1.38, .22), (1.47, .12)],
                 folds=9, famp=0.17, m=M_LEATHER); parts.append(robe)
    cape = lathe('cape_' + tag, [(1.02, .36), (1.2, .33), (1.36, .27), (1.46, .17), (1.5, .09)], folds=7, famp=0.06, m=M_LEATHER)
    parts.append(cape)
    for sx in (-1, 1):
        parts.append(cone_between('sleeve%d_%s' % (sx, tag), (sx * .25, 0, 1.38), (sx * .33, -.16, .86), .085, .11, M_LEATHER))
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.062, location=(sx * .34, -.19, .82)); g = bpy.context.object
        g.scale = (1, 1, 1.25); g.data.materials.append(M_GLOVE); bpy.ops.object.shade_smooth(); parts.append(g)
    stick = cone_between('stick_' + tag, (.38, -.30, 0.0), (.33, -.19, 1.25), .014, .011, M_WOOD, 12); parts.append(stick)
    for p in parts: p.parent = root
    head = bpy.data.objects.new('head_' + tag, None); link(head); head.parent = root; head.location = (0, 0, 1.55)
    hp = []
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.135, location=(0, .015, .07)); o = bpy.context.object
    o.scale = (1, 1, 1.15); o.data.materials.append(M_HAT); bpy.ops.object.shade_smooth(); hp.append(o)   # hood
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.118, location=(0, -.03, .08)); o = bpy.context.object
    o.data.materials.append(M_MASK); bpy.ops.object.shade_smooth(); hp.append(o)                          # mask
    beak = cone_between('beak_' + tag, (0, -.10, .05), (0, -.48, -.13), .068, .006, M_MASK, 32)
    bd = beak.modifiers.new('b', 'SIMPLE_DEFORM'); bd.deform_method = 'BEND'; bd.angle = math.radians(-28); bd.deform_axis = 'X'
    hp.append(beak)
    for k, (s0, s1) in enumerate([((0, -.15, .03), (0, -.17, .02)), ((0, -.25, -.015), (0, -.27, -.025))]):
        bpy.ops.mesh.primitive_torus_add(major_radius=.058 - .012 * k, minor_radius=.006, location=s0)
        tor = bpy.context.object; tor.rotation_euler = (math.radians(70), 0, 0); tor.data.materials.append(M_LEATHER); hp.append(tor)
    eyes = []
    for sx in (-1, 1):
        bpy.ops.mesh.primitive_cylinder_add(radius=.034, depth=.03, location=(sx * .048, -.115, .11), vertices=32)
        e = bpy.context.object; e.rotation_euler = (math.radians(90), 0, 0); e.data.materials.append(eye_m or M_EYE)
        bpy.ops.object.shade_smooth(); hp.append(e); eyes.append(e)
        bpy.ops.mesh.primitive_torus_add(major_radius=.038, minor_radius=.008, location=(sx * .048, -.122, .11))
        r = bpy.context.object; r.rotation_euler = (math.radians(90), 0, 0); r.data.materials.append(M_METAL); hp.append(r)
    o = add_cyl(.30, .022, (0, 0, .2), M_HAT); hp.append(o)                                             # brim
    bpy.ops.mesh.primitive_cone_add(radius1=.15, radius2=.125, depth=.16, location=(0, 0, .29), vertices=48)
    o = bpy.context.object; o.data.materials.append(M_HAT); bpy.ops.object.shade_smooth(); hp.append(o)
    o = add_cyl(.152, .03, (0, 0, .225), principled('band' + tag, (.08, .03, .01), rough=.4)); hp.append(o)
    for p in hp: p.parent = head
    root['parts'] = [p.name for p in parts + hp]
    return root, head

# ---------- solid 3D occupants for the other jobs (replaces ghost cards) ----------
def P(name, col, rough=.6, metal=0., bump=None):
    m = principled(name, col, rough=rough, metal=metal)
    if bump: add_bump(m, *bump)
    return m
FM = {}
def fm(key, col, rough=.6, metal=0., bump=(5.0, .15)):
    if key not in FM: FM[key] = P('f_' + key, col, rough, metal, bump)
    return FM[key]
def sph(r, loc, m, sc=(1, 1, 1), seg=32):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc, segments=seg, ring_count=seg // 2)
    o = bpy.context.object; o.scale = sc; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
def box(size, loc, m, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o = bpy.context.object
    o.scale = size; o.rotation_euler = rot; o.data.materials.append(m)
    bv = o.modifiers.new('bv', 'BEVEL'); bv.width = min(size) * .2; bv.segments = 2; return o
def cyl(r, d, loc, m, rot=(0, 0, 0), v=32):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=d, location=loc, vertices=v); o = bpy.context.object
    o.rotation_euler = rot; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o

def face(tag, m_skin, hp, beard=None, hz=.07):
    hp.append(sph(.115, (0, 0, hz), m_skin, (1, 1.02, 1.12)))
    hp.append(sph(.022, (0, -.112, hz - .005), m_skin, (1, 1.2, 1.3)))                    # nose
    for sx in (-1, 1):
        hp.append(sph(.013, (sx * .042, -.098, hz + .028), fm('eyedark', (.01, .008, .006), .3, bump=None)))
        hp.append(sph(.022, (sx * .045, -.09, hz + .05), m_skin, (1.3, .6, .5)))            # brow ridge
        hp.append(sph(.025, (sx * .113, 0, hz + .005), m_skin, (.5, 1, 1.2)))               # ears
    if beard: hp.append(sph(.1, (0, -.04, hz - .07), beard, (1, .9, .9)))

def person(tag, robe_prof, m_robe, m_skin, folds=8, famp=.1, sleeve=None, beard=None, legs=None):
    root = bpy.data.objects.new('fig_' + tag, None); link(root)
    parts = [lathe('frobe_' + tag, robe_prof, folds=folds, famp=famp, m=m_robe)]
    ms = sleeve or m_robe
    for sx in (-1, 1):
        parts.append(cone_between('fsl%d_%s' % (sx, tag), (sx * .24, 0, 1.36), (sx * .31, -.12, .9), .075, .085, ms))
        parts.append(sph(.055, (sx * .32, -.15, .85), m_skin, (1, 1, 1.25)))
    if legs:
        for sx in (-1, 1):
            parts.append(cyl(.065, .62, (sx * .1, 0, .33), legs))
            parts.append(sph(.08, (sx * .1, -.05, .04), fm('shoe', (.03, .02, .015), .5), (1, 1.6, .6)))
    parts.append(cyl(.06, .12, (0, 0, 1.47), m_skin))                                       # neck
    for p in parts: p.parent = root
    head = bpy.data.objects.new('fhead_' + tag, None); link(head); head.parent = root; head.location = (0, 0, 1.55)
    hp = []; face(tag, m_skin, hp, beard)
    return root, head, parts, hp

def build_fig(job, tag, eye_m=None):
    skin = fm('skin', (.42, .26, .18), .55, bump=(30., .05))
    J = job
    if J == 'TOTENGRÄBER':
        robe = fm('grave', (.075, .058, .042), .85, bump=(3., .1))
        sack = fm('sack', (.16, .12, .08), .9, bump=(25., .5))
        root, head, parts, hp = person(tag, [(0, .44), (.15, .42), (.4, .38), (.7, .33), (1.0, .29), (1.2, .27), (1.38, .23), (1.47, .1)],
                                       robe, skin, 11, .2, beard=fm('stubble', (.05, .04, .035), .9))
        # deep hood: outer shell + dark inner cavity so the face sits in shadow
        hood = sph(.165, (0, .085, .11), robe, (1.0, .82, 1.2)); hp.append(hood)
        for sx in (-1, 1): hp.append(sph(.06, (sx * .12, -.04, .08), robe, (.5, 1.0, 1.9)))   # hood cheeks frame the face
        hp.append(sph(.07, (0, -.06, .25), robe, (1.6, 1.0, .5)))                                 # brim over forehead
        hp.append(cone_between('fhoodtip_' + tag, (0, .15, .22), (0, .3, .0), .08, .02, robe))
        # shoulders cape + rope belt
        parts.append(lathe('fcape_' + tag, [(1.12, .36), (1.28, .33), (1.4, .26), (1.5, .14)], folds=8, famp=.08, m=sack))
        bpy.ops.mesh.primitive_torus_add(major_radius=.31, minor_radius=.022, location=(0, 0, .95))
        t_ = bpy.context.object; t_.scale = (1, .85, 1); t_.data.materials.append(fm('rope', (.2, .15, .08), .9, bump=(40., .4))); parts.append(t_)
        parts.append(cone_between('fknot_' + tag, (.1, -.26, .93), (.14, -.3, .6), .018, .012, fm('rope', (.2, .15, .08), .9, bump=(40., .4)), 8))
        wood = fm('shovelwood', (.13, .075, .035), .7, bump=(30., .3))
        parts.append(cone_between('fshovel_' + tag, (.5, -.36, .3), (.34, -.17, 1.62), .017, .017, wood, 12))
        parts.append(box((.12, .03, .03), (.34, -.17, 1.64), wood))
        parts.append(box((.22, .025, .3), (.52, -.38, .15), fm('iron', (.1, .09, .08), .4, .85, bump=(12., .4))))
        # lantern in the left hand
        L = fm('lanternframe', (.03, .028, .025), .4, .8)
        parts.append(box((.1, .1, .14), (-.34, -.34, .66), fm('lglass', (1., .55, .18), .2, bump=None)))
        FM['lglass'].node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value = (1., .5, .15, 1)
        FM['lglass'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 6.
        parts.append(box((.12, .12, .02), (-.34, -.34, .74), L)); parts.append(box((.12, .12, .02), (-.34, -.34, .58), L))
        parts.append(cone_between('flh_' + tag, (-.34, -.34, .75), (-.32, -.17, .84), .006, .006, L, 6))
        # dirt on the hem
        parts.append(box((.5, .3, .05), (-.25, .2, .03), fm('dirt', (.09, .06, .035), .95, bump=(8., .6))))
    elif J == 'HOFNARR':
        red = fm('jred', (.45, .03, .03), .5); yel = fm('jyel', (.55, .4, .03), .5)
        root, head, parts, hp = person(tag, [(.62, .26), (.8, .3), (1.05, .28), (1.3, .23), (1.47, .1)], red, skin, 6, .08,
                                       sleeve=yel, legs=yel)
        for k, a in enumerate((-1, 0, 1)):                                                     # collar points
            parts.append(cone_between('fcol%d_%s' % (k, tag), (a * .08, -.12, 1.42), (a * .2, -.24, 1.3), .05, .005, yel if k % 2 else red))
        hp.append(sph(.125, (0, .01, .14), red, (1, 1, .7)))
        for k, (dx, c) in enumerate(((-1, red), (0, yel), (1, red))):
            tip = (dx * .26, .05, .36 - abs(dx) * .1)
            hp.append(cone_between('fcap%d_%s' % (k, tag), (dx * .05, .01, .18), tip, .06, .02, c))
            hp.append(sph(.025, tip, fm('gold', (.6, .45, .1), .25, 1.)))
        parts.append(cyl(.012, .5, (.33, -.22, 1.05), fm('stickw', (.1, .06, .03)), rot=(math.radians(20), 0, 0)))
        parts.append(sph(.05, (.33, -.31, 1.3), yel))
    elif J == 'KAMINKEHRER':
        blk = fm('soot', (.02, .02, .022), .75, bump=(9., .25))
        root, head, parts, hp = person(tag, [(.62, .24), (.85, .27), (1.1, .27), (1.36, .23), (1.47, .1)], blk, skin, 5, .05,
                                       legs=blk, beard=fm('sootbeard', (.03, .025, .02), .9))
        hp.append(cyl(.2, .02, (0, 0, .19), blk, v=48))
        hp.append(cyl(.12, .28, (0, 0, .33), blk, v=48))
        hp.append(cyl(.122, .04, (0, 0, .22), fm('band2', (.15, .1, .05), .5), v=48))
        rope = fm('rope', (.2, .15, .08), .9, bump=(40., .4))
        bpy.ops.mesh.primitive_torus_add(major_radius=.2, minor_radius=.025, location=(-.02, -.02, 1.15))
        t_ = bpy.context.object; t_.rotation_euler = (math.radians(70), math.radians(30), 0); t_.data.materials.append(rope); parts.append(t_)
        parts.append(cone_between('fbr_' + tag, (.35, -.18, .3), (.4, -.25, 1.75), .012, .012, rope, 10))
        parts.append(sph(.13, (.41, -.26, 1.85), fm('bristle', (.01, .01, .01), .95, bump=(60., 1.)), (1, 1, .55)))
    elif J == 'LANDSKNECHT':
        red = fm('lred', (.4, .04, .03), .6); wht = fm('lwht', (.55, .52, .45), .65); steel = fm('steel', (.35, .36, .38), .25, 1.)
        root, head, parts, hp = person(tag, [(.62, .24), (.8, .3), (1.05, .3), (1.32, .25), (1.47, .1)], red, skin, 12, .1,
                                       legs=wht, beard=fm('lbeard', (.2, .1, .04), .9))
        for sx in (-1, 1):                                                                     # puffed slashed sleeves
            parts.append(sph(.12, (sx * .28, -.03, 1.25), wht, (1, 1, 1.2)))
            parts.append(sph(.09, (sx * .3, 0, .62), red, (1, 1, 1.4)))
        parts.append(sph(.2, (0, -.04, 1.15), steel, (1.1, .75, 1.0)))                         # breastplate
        hp.append(sph(.13, (0, 0, .15), steel, (1, 1.1, .8)))                                  # morion
        hp.append(cone_between('fcrest_' + tag, (0, .1, .25), (0, -.1, .25), .03, .03, steel))
        bpy.ops.mesh.primitive_torus_add(major_radius=.17, minor_radius=.025, location=(0, 0, .12))
        t_ = bpy.context.object; t_.scale = (1, 1.3, 1); t_.data.materials.append(steel); hp.append(t_)
        parts.append(cone_between('fpike_' + tag, (.34, -.16, 0.), (.34, -.16, 2.05), .015, .015, fm('pikew', (.13, .08, .04)), 10))
        parts.append(cone_between('fpikeh_' + tag, (.34, -.16, 2.05), (.34, -.16, 2.2), .03, .002, steel, 4))
    elif J == 'GERBER':
        sh = fm('gshirt', (.38, .33, .25), .8); leat = fm('apron', (.18, .09, .04), .4, bump=(4., .3))
        root, head, parts, hp = person(tag, [(.62, .24), (.85, .27), (1.1, .27), (1.36, .23), (1.47, .1)], sh, skin, 6, .06,
                                       legs=fm('gpants', (.1, .08, .06), .8), beard=fm('gbeard', (.12, .08, .05), .9))
        parts.append(box((.36, .02, .75), (0, -.25, .8), leat))
        hide = fm('hide', (.32, .2, .1), .7, bump=(3., .5))
        parts.append(box((.34, .03, .55), (-.36, -.12, .85), hide, rot=(0, math.radians(10), 0)))
        parts.append(cone_between('fscr_' + tag, (.3, -.25, .9), (.45, -.25, .95), .02, .02, fm('iron', (.08, .07, .065), .45, .8)))
        hp.append(sph(.12, (0, .02, .13), fm('cap', (.25, .2, .14), .8), (1, 1, .55)))
    else:  # HAUSIERER
        coat = fm('hcoat', (.18, .14, .07), .8)
        root, head, parts, hp = person(tag, [(.15, .3), (.5, .31), (.9, .29), (1.2, .26), (1.4, .22), (1.47, .1)], coat, skin, 8, .1,
                                       legs=fm('hpants', (.1, .08, .06)), beard=fm('hbeard', (.3, .28, .25), .9))
        hp.append(cyl(.24, .02, (0, 0, .18), fm('hhat', (.08, .06, .04), .7), v=48))
        hp.append(sph(.12, (0, 0, .2), fm('hhat', (.08, .06, .04), .7), (1, 1, .7)))
        crate = fm('crate', (.22, .13, .06), .75, bump=(6., .3))
        parts.append(box((.5, .32, .7), (0, .35, 1.15), crate))
        for k, (c, z) in enumerate(((.5, .07, .05), 1.6), ) if False else []: pass
        for k, (dx, z, c) in enumerate(((-.12, 1.6, (.4, .1, .05)), (.13, 1.58, (.1, .2, .35)), (0, 1.75, (.45, .4, .2)))):
            parts.append(box((.2, .2, .16), (dx, .35, z), fm('pk%d' % k, c, .8)))
        for sx in (-1, 1):
            parts.append(box((.04, .03, .6), (sx * .18, .05, 1.25), fm('strap', (.06, .04, .02), .5)))
        parts.append(cone_between('fwst_' + tag, (.36, -.2, 0.), (.33, -.16, 1.35), .016, .013, fm('stickw', (.1, .06, .03)), 10))
    if eye_m:
        for sx in (-1, 1): hp.append(sph(.016, (sx * .042, -.1, .098), eye_m))
    for p in parts:
        if p.parent is None: p.parent = root
    for p in hp: p.parent = head
    root['parts'] = [p.name for p in parts + hp]
    return root, head

# ---------- tubes ----------
TUBES = {}       # i -> list of objects (for visibility culling)
DOCS = {}
ENDDU = os.environ.get('ENDDU') == '1'
DUI = TARGET + int(float(os.environ.get('ENDN', '6')))
M_PLATE_DU = principled('plate_du', (1.0, 0.45, 0.1), rough=0.4, emis=(1.0, 0.42, 0.1), es=1.1)
def build_tube(i):
    x = i * SP3; objs = []
    objs.append(add_cyl(TR + .14, .30, (x, 0, .15), M_METAL))
    objs.append(add_cyl(TR + .06, .04, (x, 0, .31), M_RING))
    objs.append(add_cyl(TR + .16, .42, (x, 0, .32 + GH + .21), M_METAL))
    objs.append(add_cyl(TR - .25, .02, (x, 0, .32 + GH - .005), M_LAMP))
    objs.append(add_cyl(TR + .06, .03, (x, 0, .32 + GH + .01), M_RING))
    # glass (front/back halves so the front can shatter)
    for half in ('back', 'front'):
        bpy.ops.mesh.primitive_cylinder_add(radius=TR, depth=GH, location=(x, 0, .32 + GH / 2), vertices=96, end_fill_type='NOTHING')
        g = bpy.context.object; g.name = 'glass_%s_%d' % (half, i)
        bm = bmesh.new(); bm.from_mesh(g.data)
        kill = [v for v in bm.verts if (v.co.y < -1e-4 if half == 'back' else v.co.y > 1e-4)]
        bmesh.ops.delete(bm, geom=kill, context='VERTS'); bm.to_mesh(g.data); bm.free()
        g.data.materials.append(M_GLASS); bpy.ops.object.shade_smooth(); objs.append(g)
        g.modifiers.new('sol', 'SOLIDIFY').thickness = 0.012
    # inner fog
    f = add_cyl(TR - .04, GH - .02, (x, 0, .32 + GH / 2), M_FOG, 32); objs.append(f)
    # lamp
    bpy.ops.object.light_add(type='SPOT', location=(x, 0, .32 + GH - .05)); L = bpy.context.object
    L.data.energy = 420; L.data.spot_size = math.radians(75); L.data.spot_blend = 0.7; L.data.color = (0.85, 0.92, 1.0)
    L.data.shadow_soft_size = 0.2; objs.append(L); L.name = 'lamp_%d' % i
    # plate
    pl = add_box((1.45, .08, .27), (x, -.1, 3.72), M_PLATE_DU if (ENDDU and i == DUI) else (M_PLATE_SEL if i == TARGET else M_PLATE)); objs.append(pl); pl.name = 'plate_%d' % i
    bpy.ops.object.text_add(location=(x, -.15, 3.72)); tx = bpy.context.object
    tx.data.body = 'DU?' if (ENDDU and i == DUI) else job_of(i); tx.data.font = FONT; tx.data.size = .15; tx.data.align_x = 'CENTER'; tx.data.align_y = 'CENTER'
    tx.data.space_character = 1.08
    tx.rotation_euler = (math.radians(90), 0, 0); tx.data.materials.append(M_TEXT); objs.append(tx)
    # occupant
    j = job_of(i)
    if ENDDU and i == DUI: pass
    elif j == 'PESTARZT':
        root, head = build_doctor(str(i), None if i == TARGET else M_EYE_D); root.location = (x, 0, .33); DOCS[i] = (root, head)
        objs += [root] + [bpy.data.objects[n] for n in root['parts']]
    else:
        root, head = build_fig(j, str(i), M_EYE if i == TARGET else None); root.location = (x, 0, .33); DOCS[i] = (root, head)
        objs += [root] + [bpy.data.objects[n] for n in root['parts']]
    TUBES[i] = objs
    # beacon between this tube and the next
    bx = x + SP3 / 2
    b = add_cyl(.12, .16, (bx, 2.33, 4.55), M_BEACON, 32); b.rotation_euler = (math.radians(90), 0, 0)
    bpy.ops.object.light_add(type='SPOT', location=(bx, 2.2, 4.55)); BL = bpy.context.object
    BL.data.energy = 2600; BL.data.color = (1.0, 0.05, 0.02); BL.data.spot_size = math.radians(32); BL.data.spot_blend = 0.5
    BL.name = 'beacon_%d' % i
    TUBES[i] += [b, BL]

RANGE = range(-3, TARGET + (14 if os.environ.get('END') == '1' else 4))
for i in RANGE: build_tube(i)

# ---------- shards + cracks for target ----------
random.seed(7)
tx0 = TARGET * SP3
SHARDS = []
M_SHARD = glass_mat('shard', scratch=2.5, tint=(0.85, 0.92, 1.0))
for k in range(170):
    a = random.uniform(math.pi * 1.05, math.pi * 1.95)          # front half (y<0)
    z = random.uniform(.4, .32 + GH - .1); s = random.uniform(.05, .2)
    c = Vector((tx0 + math.cos(a) * TR, math.sin(a) * TR, z))
    bm = bmesh.new()
    pts = [Vector((random.uniform(-s, s), 0, random.uniform(-s, s))) for _ in range(3)]
    vs_ = [bm.verts.new(p) for p in pts]; bm.faces.new(vs_)
    me = bpy.data.meshes.new('sh'); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new('shard%d' % k, me); link(o); me.materials.append(M_SHARD)
    o.modifiers.new('sol', 'SOLIDIFY').thickness = 0.01
    o.location = c; o.rotation_euler = (0, 0, a + math.pi / 2)
    out = Vector((math.cos(a), math.sin(a), 0))
    v = out * random.uniform(1.5, 4.0) + Vector((random.uniform(-.8, .8), -random.uniform(1.5, 5.5), random.uniform(0.0, 3.0)))
    w = Vector([random.uniform(-14, 14) for _ in range(3)])
    SHARDS.append((o, c.copy(), v, w, Euler(o.rotation_euler)))

CRACKS = []
M_CRACK = emission('crack', (0.85, 0.95, 1.0), 6.0)
imp = (math.pi * 1.5, 1.55)
for k in range(11):
    cu = bpy.data.curves.new('crack%d' % k, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = 0.004
    sp = cu.splines.new('POLY'); a, z = imp; ang = random.uniform(0, 2 * math.pi); pts = []
    for st in range(9):
        r_ = TR * 1.004
        pts.append((tx0 + math.cos(a) * r_, math.sin(a) * r_, z))
        ang += random.uniform(-.6, .6); step = random.uniform(.06, .14)
        a += math.cos(ang) * step / TR; z += math.sin(ang) * step
    sp.points.add(len(pts) - 1)
    for p, c in zip(sp.points, pts): p.co = (*c, 1)
    o = bpy.data.objects.new('crack%d' % k, cu); link(o); cu.materials.append(M_CRACK)
    CRACKS.append((o, cu, random.uniform(0, .12)))

# ---------- camera ----------
cam_d = bpy.data.cameras.new('cam'); cam_d.lens = 29.5; cam_d.sensor_fit = 'VERTICAL'; cam_d.sensor_height = 36
CAM = bpy.data.objects.new('cam', cam_d); link(CAM); S.camera = CAM
bpy.ops.object.light_add(type='POINT', location=(0, 0, 0)); EYEL = bpy.context.object
EYEL.data.color = (1.0, 0.4, 0.07); EYEL.data.energy = 0; EYEL.data.shadow_soft_size = 0.05
bpy.ops.object.light_add(type='POINT', location=(tx0, -1.2, 1.6)); BURST = bpy.context.object
BURST.data.color = (0.8, 0.9, 1.0); BURST.data.energy = 0
bpy.ops.object.light_add(type='SPOT', location=(tx0, 1.2, 2.6)); RIM = bpy.context.object
RIM.data.energy = 0; RIM.data.color = (0.6, 0.8, 1.0); RIM.data.spot_size = math.radians(50)
bpy.ops.object.light_add(type='AREA', location=(0, -3, 4.5)); KEY = bpy.context.object
KEY.data.energy = 120; KEY.data.size = 3; KEY.data.specular_factor = 0.0; KEY.data.color = (1.0, 0.15, 0.06)
bpy.ops.object.light_add(type='AREA', location=(0, -2.6, 1.9)); FILL = bpy.context.object
FILL.data.energy = 140; FILL.data.size = 2.5; FILL.data.specular_factor = 0.0; FILL.data.color = (1.0, 0.9, 0.8); FILL.rotation_euler = (math.radians(80), 0, 0)

def look(obj, at):
    d = Vector(at) - obj.location; obj.rotation_mode = 'QUATERNION'; obj.rotation_quaternion = d.to_track_quat('-Z', 'Y')

# ---------- per-frame state ----------
END = os.environ.get('END') == '1'
def pos_end(t):
    ES = float(os.environ.get('ENDSPIN', '57.6')); ED = float(os.environ.get('ENDDUR', '1.8')); EN = float(os.environ.get('ENDN', '6'))
    spin = clamp((t - ES) / ED, 0, 1)
    if ENDDU: return TARGET + (1 - (1 - spin) ** 4) * EN
    return TARGET + ease3(spin) * spin * EN
def apply(t):
    if END: return apply_end(t)
    p = pos(t); x = p * SP3
    # camera: truck with carousel, push-in after landing, then follow the breakout
    push = easeIO((t - LAND) / 0.75) if t > LAND else 0
    sh = SHATTER
    out = easeIO((t - sh) / 1.0) if t > sh else 0
    cy = -5.5 + 1.0 * push - 0.75 * out
    cz = 1.75 - 0.25 * push - 0.45 * out
    shake = 0.05 * max(0, 1 - abs(t - sh) / 0.35) if t > sh - 0.05 else 0
    CAM.location = (x - 0.9 * out + math.sin(t * 61) * shake, cy, cz + math.cos(t * 53) * shake)
    look(CAM, (x - 0.1 * out, 0 - 2.1 * out, 1.62 + 0.25 * push - 0.05 * out))
    # beacons spin, faster after landing
    spin = t * (5.0 if t < LAND else 7.5)
    for i in RANGE:
        BL = bpy.data.objects['beacon_%d' % i]
        BL.rotation_mode = 'XYZ'; BL.rotation_euler = (math.radians(92), 0, spin + i)
        BL.data.energy = 3800 if t < LAND else 6000
    # tube lamp flicker + target lamp goes red
    for i in RANGE:
        L = bpy.data.objects['lamp_%d' % i]
        fl = 1.0 - (0.6 if (math.sin(t * 37 + i * 9) > 0.93) else 0)
        L.data.energy = 420 * fl
        L.data.color = (0.85, 0.92, 1.0)
    LT = bpy.data.objects['lamp_%d' % TARGET]
    if t > LAND:
        r = clamp((t - LAND) / 0.4, 0, 1)
        LT.data.color = (0.85 + .15 * r, 0.92 - .75 * r, 1.0 - .9 * r); LT.data.energy = 420 + 500 * r * (0.7 + 0.3 * math.sin(t * 40))
    M_PLATE_SEL.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 1.1 * clamp((t - T1 + .1) / .2, 0, 1)
    # doctors idle
    for i, (root, head) in DOCS.items():
        bx = i * SP3
        br = math.sin(t * 2.2 + i) * 0.006
        root.location = (bx, 0, .33); root.scale = (1, 1, 1 + br); root.rotation_euler = (0, 0, math.sin(t * .7 + i) * .12)
        head.rotation_euler = (math.radians(8) + math.sin(t * 1.3 + i) * .05, 0, math.sin(t * .9 + i) * .25)
    # target doctor acting
    root, head = DOCS[TARGET]
    eye = 1.5
    if t > LAND:
        k = easeIO((t - LAND) / 0.5)
        head.rotation_euler = (math.radians(8 - 18 * k), 0, math.sin(t * .9) * .25 * (1 - k))
        root.rotation_euler = (0, 0, 0)
        eye = 1.5 + 28.5 * k
    if t > FLASH:
        lean = easeIO((t - FLASH) / 0.35) * (1 - easeIO((t - sh) / 0.3))
        root.rotation_euler = (math.radians(-9) * lean, 0, 0)
    if t > sh:
        w = easeIO((t - sh) / 1.1)
        bob = abs(math.sin((t - sh) * 7.5)) * 0.05 * (1 - clamp((t - sh - 1.1) / .3, 0, 1))
        root.location = (tx0 + 0.05 * w, -2.2 * w, .33 * (1 - w) + bob)
        root.rotation_euler = (math.radians(-4) * (1 - w), 0, math.sin((t - sh) * 7.5) * .05 * (1 - w))
        head.rotation_euler = (math.radians(-12 + 4 * w) + math.sin(t*1.7)*.03, math.radians(14) * w, math.radians(-38) * w)
        eye = 30 + 10 * math.sin(t * 9)
    M_EYE.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = eye
    hw = root.matrix_world if False else None
    bpy.context.view_layer.update()
    hpos = head.matrix_world.translation
    EYEL.location = hpos + Vector((0, -0.45, 0.1)); EYEL.data.energy = 0 if t < LAND else min(60, eye * 2) * (1.0 if TJOB == 'PESTARZT' else 0.25)
    # cracks
    for o, cu, dl in CRACKS:
        u = clamp((t - FLASH - 0.08 - dl) / 0.25, 0, 1)
        cu.bevel_factor_end = u; o.hide_render = (u <= 0) or t >= sh
    # shards
    fg = bpy.data.objects['glass_front_%d' % TARGET]; fg.hide_render = t >= sh
    for o, c0, v, w, r0 in SHARDS:
        if t < sh: o.hide_render = True; continue
        e = t - sh; o.hide_render = False
        pz = c0.z + v.z * e - 4.9 * e * e
        if pz < 0.02: pz = 0.02
        o.location = (c0.x + v.x * e, c0.y + v.y * e, pz)
        o.rotation_euler = (r0.x + w.x * e, r0.y + w.y * e, r0.z + w.z * e)
    BURST.data.energy = 9000 * max(0, 1 - abs(t - sh) / 0.12)
    # visibility culling
    for i, objs in TUBES.items():
        vis = abs(i - p) < 2.6 or (t > FLASH and abs(i - TARGET) < 2.6)
        for o in objs:
            if o.name.startswith('glass_front_%d' % TARGET) and t >= sh: continue
            o.hide_render = not vis
    KEY.location = (x, -3, 4.5); FILL.location = (x, -2.6, 1.9)
    if t > LAND:
        RIM.location = hpos + Vector((0.4, 1.6, 0.6)); look(RIM, hpos - Vector((0, 0, 0.5))); RIM.data.energy = 900 * clamp((t - LAND) / .5, 0, 1)


def apply_end(t):
    p = pos_end(t); x = p * SP3
    CAM.location = (x, -5.5, 1.75); look(CAM, (x, 0, 1.62))
    if ENDDU:
        ES = float(os.environ.get('ENDSPIN')); ED = float(os.environ.get('ENDDUR'))
        k = easeIO((t - ES - ED) / (60 - ES - ED))
        CAM.location = (x, -5.5 + 1.3 * k, 1.75 + .1 * k); look(CAM, (x, 0, 1.75 + .3 * k))
    spin = t * 7.5
    for i in RANGE:
        BL = bpy.data.objects['beacon_%d' % i]
        BL.rotation_mode = 'XYZ'; BL.rotation_euler = (math.radians(92), 0, spin + i); BL.data.energy = 6000
        L = bpy.data.objects['lamp_%d' % i]
        fl = 1.0 - (0.6 if (math.sin(t * 37 + i * 9) > 0.93) else 0)
        L.data.energy = 420 * fl; L.data.color = (0.85, 0.92, 1.0)
    LT = bpy.data.objects['lamp_%d' % TARGET]; LT.data.color = (1.0, 0.17, 0.1); LT.data.energy = 600 * (0.6 + 0.4 * (math.sin(t * 23) > -0.6))
    if ENDDU and t > float(os.environ.get('ENDSPIN')) + float(os.environ.get('ENDDUR')) - .1:
        LD = bpy.data.objects['lamp_%d' % DUI]; LD.data.color = (1.0, 0.12, 0.06); LD.data.energy = 700 * (0.55 + 0.45 * abs(math.sin(t * 3.2)))
    M_PLATE_SEL.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 0.0
    for i, (root, head) in DOCS.items():
        bx = i * SP3; br = math.sin(t * 2.2 + i) * 0.006
        root.location = (bx, 0, .33); root.scale = (1, 1, 1 + br); root.rotation_euler = (0, 0, math.sin(t * .7 + i) * .12)
        head.rotation_euler = (math.radians(8) + math.sin(t * 1.3 + i) * .05, 0, math.sin(t * .9 + i) * .25)
    for o, cu, dl in CRACKS: o.hide_render = True
    for o, c0, v, w, r0 in SHARDS:
        e = 0.42; o.hide_render = False
        o.location = (c0.x + v.x * e, c0.y + v.y * e, 0.015)
        o.rotation_euler = (math.radians(90) * 0 + 1.5708, r0.y + w.y * e, r0.z + w.z * e)
    BURST.data.energy = 0; EYEL.data.energy = 0; RIM.data.energy = 0
    for i, objs in TUBES.items():
        vis = abs(i - p) < 2.6
        for o in objs: o.hide_render = not vis
    root, head = DOCS[TARGET]
    for n in [root.name] + list(root['parts']): bpy.data.objects[n].hide_render = True
    bpy.data.objects['glass_front_%d' % TARGET].hide_render = True
    KEY.location = (x, -3, 4.5); FILL.location = (x, -2.6, 1.9)

def keyall(f):
    for o in S.objects:
        o.keyframe_insert('hide_render', frame=f)
        if o.type in ('CAMERA',) or o.name.startswith(('doc_', 'head_', 'fig_', 'fhead_', 'beacon_', 'shard')) or o in (EYEL,):
            o.keyframe_insert('location', frame=f)
            if o.rotation_mode == 'QUATERNION': o.keyframe_insert('rotation_quaternion', frame=f)
            else: o.keyframe_insert('rotation_euler', frame=f)
            if o.name.startswith(('doc_', 'fig_')): o.keyframe_insert('scale', frame=f)

if MODE == 'still':
    os.makedirs(os.path.join(HERE, 'stills'), exist_ok=True)
    for t in STILLS:
        apply(t); S.frame_set(int(t * FPS))
        apply(t)
        dbg = os.environ.get('DBG', '')
        if dbg == 'nossr': E.use_ssr = False
        if dbg == 'nobloom': E.use_bloom = False
        for o in S.objects:
            if dbg == 'nobeacon' and o.name.startswith('beacon_') and o.type == 'LIGHT': o.data.energy = 0
            if dbg == 'nofog' and o.type == 'MESH' and any(m and m.name == 'tubefog' for m in o.data.materials): o.hide_render = True
            if dbg == 'noeyes' and o.type == 'MESH' and any(m and m.name == 'eye_red' for m in o.data.materials): o.hide_render = True
            if dbg == 'nolamp' and o.name.startswith('lamp_'): o.data.energy = 0
        S.render.filepath = os.path.join(HERE, 'stills', 's%s_%05.2f.png' % (dbg, t))
        bpy.ops.render.render(write_still=True)
else:
    f0 = int(argv[1]); f1 = int(argv[2])
    out = os.environ.get('OUTDIR') or os.path.join(HERE, 'end' if END else 'hook'); os.makedirs(out, exist_ok=True)
    E.use_motion_blur = False   # per-frame state is set procedurally; blur via sub-frame is not keyed
    if os.environ.get('PCT'): S.render.resolution_percentage = int(os.environ['PCT'])
    for f in (range(f0, f1) if END else range(f0, min(f1, NFR))):
        t = f / FPS
        apply(t)
        S.render.filepath = os.path.join(out, 'b_%04d.png' % f)
        if os.path.exists(S.render.filepath): continue
        try: os.close(os.open(S.render.filepath + '.lock', os.O_CREAT | os.O_EXCL))
        except FileExistsError: continue
        bpy.ops.render.render(write_still=True)
