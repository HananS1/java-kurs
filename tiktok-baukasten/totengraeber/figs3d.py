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
