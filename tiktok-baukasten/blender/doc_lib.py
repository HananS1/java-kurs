import bpy, bmesh, math, random, os
from mathutils import Vector, Euler
S = bpy.context.scene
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
    sm = n.new('ShaderNodeMath'); sm.operation = 'MULTIPLY'; sm.inputs[1].default_value = 0.18 * scratch
    l.new(cr2.outputs[0], sm.inputs[0])
    fac2 = n.new('ShaderNodeMath'); fac2.operation = 'ADD'; l.new(sc.outputs[0], fac2.inputs[0]); l.new(sm.outputs[0], fac2.inputs[1])
    l.new(fac2.outputs[0], fac.inputs[1])
    fcl = n.new('ShaderNodeClamp'); l.new(fac.outputs[0], fcl.inputs[0])
    mx = n.new('ShaderNodeMixShader')
    l.new(fcl.outputs[0], mx.inputs[0]); l.new(tr.outputs[0], mx.inputs[1]); l.new(gl.outputs[0], mx.inputs[2])
    # faint haze emission from grime so the glass reads in the dark
    em = n.new('ShaderNodeEmission'); em.inputs[0].default_value = (0.7, 0.8, 1, 1)
    ems = n.new('ShaderNodeMath'); ems.operation = 'MULTIPLY'; ems.inputs[1].default_value = 0.25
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

def link(o, coll=None):
    (coll or S.collection).objects.link(o); return o
def add_cyl(r, d, loc, m, verts=64, cap=True):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=d, location=loc, vertices=verts,
                                        end_fill_type='NGON' if cap else 'NOTHING')
    o = bpy.context.object; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
def add_box(size, loc, m):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o = bpy.context.object
    o.scale = size; o.data.materials.append(m); return o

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

def build_doctor(tag):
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
        e = bpy.context.object; e.rotation_euler = (math.radians(90), 0, 0); e.data.materials.append(M_EYE)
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

