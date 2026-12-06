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
