"""Night-city aerial (blue hour), real scale: 1 unit = 1 m.  Cycles CPU.

usage: <bpy python> city_v2.py <outdir> [--preset new|old] [--fps 12|24] [--frame N | --frames A-B] [--res W]
  --frame N   : single test frame  -> <outdir>/test_<preset>_<N>.exr
  --frames A-B: animation chunk    -> <outdir>/frames/f_####.exr (skips existing: resumable)
Output: multilayer EXR (Combined + Mist, scene-linear).  AgX, mist, glare, grain are applied by post_v2.py.
Shots (12 s): 0-4 s over water revealing the skyline, 4-8 s along a glass facade, 8-12 s orbit of the tallest tower.
"""
import bpy, bmesh, math, random, sys, os, time
from math import sin, cos, pi, exp, radians

A = sys.argv[1:]
OUT = A[0]
def arg(name, default):
    return A[A.index(name) + 1] if name in A else default
PRESET = arg("--preset", "new")
FPS = int(arg("--fps", "12"))
TOTAL_S = 12.0
NF = int(TOTAL_S * FPS)
rng = random.Random(7)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
col = sc.collection
bpy.context.preferences.edit.keyframe_new_interpolation_type = "LINEAR"


# ============================================================================ node helper
class NB:
    def __init__(s, nt): s.nt = nt
    def node(s, t, **kw):
        n = s.nt.nodes.new(t)
        for k, v in kw.items(): setattr(n, k, v)
        return n
    def link(s, a, sock):
        if isinstance(a, (int, float)):
            sock.default_value = a
        elif isinstance(a, tuple):
            sock.default_value = a
        else:
            s.nt.links.new(a, sock)
    def m(s, op, a, b=0.0, c=None, clamp=False):
        n = s.node("ShaderNodeMath", operation=op, use_clamp=clamp)
        s.link(a, n.inputs[0]); s.link(b, n.inputs[1])
        if c is not None: s.link(c, n.inputs[2])
        return n.outputs[0]
    add = lambda s, a, b: s.m("ADD", a, b)
    sub = lambda s, a, b: s.m("SUBTRACT", a, b)
    mul = lambda s, a, b: s.m("MULTIPLY", a, b)
    div = lambda s, a, b: s.m("DIVIDE", a, b)
    gt = lambda s, a, b: s.m("GREATER_THAN", a, b)
    lt = lambda s, a, b: s.m("LESS_THAN", a, b)
    mn = lambda s, a, b: s.m("MINIMUM", a, b)
    mx = lambda s, a, b: s.m("MAXIMUM", a, b)
    def mixf(s, f, a, b):           # a + f*(b-a)
        return s.add(a, s.mul(f, s.sub(b, a)))
    def sep(s, vec):
        n = s.node("ShaderNodeSeparateXYZ"); s.link(vec, n.inputs[0]); return n.outputs[0], n.outputs[1], n.outputs[2]
    def comb(s, x, y, z):
        n = s.node("ShaderNodeCombineXYZ"); s.link(x, n.inputs[0]); s.link(y, n.inputs[1]); s.link(z, n.inputs[2]); return n.outputs[0]
    def mixc(s, f, a, b):
        n = s.node("ShaderNodeMix", data_type="RGBA")
        ins = [x for x in n.inputs if x.type == "RGBA"]
        s.link(f, [x for x in n.inputs if x.name == "Factor" and x.type == "VALUE"][0])
        s.link(a, ins[0]); s.link(b, ins[1])
        return [x for x in n.outputs if x.type == "RGBA"][0]
    def wnoise(s, vec, dims="3D"):
        n = s.node("ShaderNodeTexWhiteNoise", noise_dimensions=dims); s.link(vec, n.inputs["Vector"])
        return n.outputs["Value"], n.outputs["Color"]
    def shader_mix(s, f, a, b):
        n = s.node("ShaderNodeMixShader"); s.link(f, n.inputs[0]); s.link(a, n.inputs[1]); s.link(b, n.inputs[2]); return n.outputs[0]


def new_mat(name):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree
    for n in list(nt.nodes):
        if n.type != "OUTPUT_MATERIAL": nt.nodes.remove(n)
    return m, nt, [n for n in nt.nodes if n.type == "OUTPUT_MATERIAL"][0], NB(nt)


def principled(b, base=(0.5, 0.5, 0.5, 1), rough=0.5, metal=0.0, **kw):
    p = b.node("ShaderNodeBsdfPrincipled")
    b.link(base, p.inputs["Base Color"]); b.link(rough, p.inputs["Roughness"]); b.link(metal, p.inputs["Metallic"])
    for k, v in kw.items(): b.link(v, p.inputs[k])
    return p


def glossy_node(b):
    for t in ("ShaderNodeBsdfGlossy", "ShaderNodeBsdfAnisotropic"):
        try:
            return b.node(t)
        except Exception:
            pass


# ============================================================================ materials
def mat_facade():
    """One procedural facade for every building.  Object Info Color = (lit share, module width, floor height, punched).
    Strict floor/module grid, mullions + spandrels, rooms lit in groups (whole office floors / single flats),
    2700-5000 K, varied brightness, curtains, interior mapping (room depth) and wavy reflective glass."""
    m, nt, out, b = new_mat("facade")
    geo = b.node("ShaderNodeNewGeometry"); oi = b.node("ShaderNodeObjectInfo")
    px, py, pz = b.sep(geo.outputs["Position"])
    nx, ny, nz = b.sep(geo.outputs["Normal"])
    ix, iy, iz = b.sep(geo.outputs["Incoming"])
    cr, cg, cb = b.sep(oi.outputs["Color"])
    ca = oi.outputs["Alpha"]; rnd = oi.outputs["Random"]

    hl = b.mx(b.m("SQRT", b.add(b.mul(nx, nx), b.mul(ny, ny))), 1e-4)
    hx = b.div(nx, hl); hy = b.div(ny, hl)
    tx = b.mul(hy, -1.0); ty = hx
    u = b.add(b.mul(px, tx), b.mul(py, ty))
    v = pz
    du = b.mul(b.add(b.mul(ix, tx), b.mul(iy, ty)), -1.0)
    dv = b.mul(iz, -1.0)
    dw = b.mx(b.add(b.mul(ix, hx), b.mul(iy, hy)), 0.03)

    W = b.m("MULTIPLY_ADD", cg, 0.6, 1.25)
    Hf = b.m("MULTIPLY_ADD", cb, 0.5, 3.5)
    litp = b.m("MULTIPLY_ADD", cr, 0.2, 0.15)
    Wr = b.mul(W, 3.0)
    cu = b.div(u, W); iu = b.m("FLOOR", cu); fu = b.sub(cu, iu)
    cv = b.div(v, Hf); iv = b.m("FLOOR", cv); fv = b.sub(cv, iv)
    cur = b.div(u, Wr); iur = b.m("FLOOR", cur); fur = b.sub(cur, iur)
    fum = b.mul(fu, W); fvm = b.mul(fv, Hf)

    punched = b.gt(ca, 0.5)
    gu = b.mixf(punched, b.mul(b.gt(fum, 0.06), b.lt(fum, b.sub(W, 0.06))), b.mul(b.gt(fu, 0.22), b.lt(fu, 0.78)))
    gv = b.mixf(punched, b.mul(b.gt(fvm, 0.95), b.lt(fvm, b.sub(Hf, 0.12))), b.mul(b.gt(fvm, 0.9), b.lt(fvm, 2.5)))
    shop = b.lt(v, 5.2)
    gshop = b.mul(b.mul(b.gt(v, 0.25), b.lt(v, 4.6)), b.mul(b.gt(fum, 0.06), b.lt(fum, b.sub(W, 0.06))))
    tech = b.mul(b.gt(b.m("FLOORED_MODULO", iv, 24.0), 22.5), b.gt(v, 20.0))
    glass = b.mixf(shop, b.mul(b.mul(gu, gv), b.sub(1.0, tech)), gshop)

    # ---- interior mapping (room = 3 modules wide, one floor high, D deep)
    D = 6.0
    ou = b.mul(fur, Wr); ov = fvm
    pu = b.gt(du, 0.0); pv = b.gt(dv, 0.0)
    t_u = b.div(b.add(ou, b.mul(pu, b.sub(Wr, b.mul(ou, 2.0)))), b.mx(b.m("ABSOLUTE", du), 1e-4))
    t_v = b.div(b.add(ov, b.mul(pv, b.sub(Hf, b.mul(ov, 2.0)))), b.mx(b.m("ABSOLUTE", dv), 1e-4))
    t_w = b.div(D, dw)
    tuv = b.mn(t_u, t_v); t = b.mn(tuv, t_w)
    isback = b.lt(t_w, tuv)
    isvert = b.mul(b.lt(t_v, t_u), b.sub(1.0, isback))
    isside = b.m("MAXIMUM", b.sub(b.sub(1.0, isback), isvert), 0.0)
    wd = b.mul(t, dw); hv = b.add(ov, b.mul(t, dv)); hu = b.add(ou, b.mul(t, du))
    depthf = b.sub(1.0, b.mul(b.m("MINIMUM", b.div(wd, D), 1.0), 0.55))
    desk = b.mul(b.lt(hv, 0.8), b.lt(b.m("ABSOLUTE", b.sub(hu, b.mul(Wr, 0.5))), b.mul(Wr, 0.3)))
    spread = b.sub(1.0, b.mul(b.m("ABSOLUTE", b.sub(b.div(hu, Wr), 0.5)), 1.1))
    back = b.mul(b.mul(b.mul(b.m("MULTIPLY_ADD", b.div(hv, Hf), 0.45, 0.55), 0.6), b.sub(1.0, b.mul(desk, 0.75))), spread)
    lampz = b.lt(b.m("ABSOLUTE", b.sub(wd, D * 0.45)), 0.45)
    lamp = b.mul(b.mx(b.lt(b.m("ABSOLUTE", b.sub(hu, b.mul(Wr, 0.27))), 0.5), b.lt(b.m("ABSOLUTE", b.sub(hu, b.mul(Wr, 0.73))), 0.5)), lampz)
    vert = b.mixf(pv, b.mul(b.mul(depthf, depthf), 0.12), b.add(b.mul(depthf, 0.45), b.mul(lamp, 10.0)))
    ival = b.add(b.add(b.mul(isback, back), b.mul(isvert, vert)), b.mul(isside, b.mul(b.mul(depthf, depthf), 0.22)))
    # silhouettes on vertical planes inside the room (parallax-correct): desk+chair at 2.4 m, person at 3.3 m, cabinet at back
    rr, rrc = b.wnoise(b.comb(iur, iv, b.add(b.mul(rnd, 517.0), 9.0)))
    ra, rb_, _ = b.sep(rrc)
    def plane_hit(depth):
        tp = b.div(depth, dw)
        return b.lt(tp, t), b.add(ou, b.mul(tp, du)), b.add(ov, b.mul(tp, dv))
    inf, hu2, hv2 = plane_hit(2.4)
    dcx = b.mul(Wr, b.m("MULTIPLY_ADD", ra, 0.5, 0.25))
    desk_top = b.mul(b.lt(b.m("ABSOLUTE", b.sub(hv2, 0.74)), 0.025), b.lt(b.m("ABSOLUTE", b.sub(hu2, dcx)), 0.8))
    desk_leg = b.mul(b.lt(hv2, 0.74), b.lt(b.m("ABSOLUTE", b.sub(b.m("ABSOLUTE", b.sub(hu2, dcx)), 0.75)), 0.03))
    chair = b.mul(b.lt(hv2, 1.0), b.lt(b.m("ABSOLUTE", b.sub(hu2, b.add(dcx, 0.35))), b.mixf(b.lt(hv2, 0.48), 0.04, 0.22)))
    furn = b.mul(inf, b.mx(b.mx(desk_top, desk_leg), chair))
    inp, hu3, hv3 = plane_hit(3.3)
    pcx = b.mul(Wr, b.m("MULTIPLY_ADD", rb_, 0.6, 0.2))
    pdx = b.sub(hu3, pcx)
    body = b.mul(b.lt(hv3, 1.48), b.lt(b.m("ABSOLUTE", pdx), b.mixf(b.lt(hv3, 0.9), 0.24, 0.12)))
    head = b.lt(b.add(b.mul(pdx, pdx), b.mul(b.sub(hv3, 1.62), b.sub(hv3, 1.62))), 0.012)
    person = b.mul(b.mul(inp, b.mx(body, head)), b.lt(rr, 0.07))
    cab = b.mul(isback, b.mul(b.lt(hv, 1.9), b.lt(b.m("ABSOLUTE", b.sub(hu, b.mul(Wr, b.m("MULTIPLY_ADD", rb_, 0.6, 0.2)))), 0.45)))
    cab = b.mul(cab, b.gt(rr, 0.55))
    ival = b.mixf(b.mx(furn, person), ival, b.mul(ival, 0.12))
    ival = b.mixf(cab, ival, b.mul(ival, 0.45))

    # ---- which rooms are lit (groups: whole office floors / single flats)
    r1, rc = b.wnoise(b.comb(iur, iv, b.mul(rnd, 713.0)))
    r2, r3, _ = b.sep(rc)
    rf, _ = b.wnoise(b.comb(b.mul(rnd, 311.0), iv, 5.0))
    office = b.gt(b.m("FRACT", b.mul(rnd, 7.13)), 0.45)
    lit_apt = b.lt(r1, litp)
    lit_off = b.mx(b.mul(b.lt(rf, b.mul(litp, 0.95)), b.gt(r2, 0.12)), b.lt(r1, 0.06))
    lit = b.mixf(office, lit_apt, lit_off)
    lit = b.mixf(shop, lit, b.lt(r1, 0.75))
    T = b.mixf(office, b.m("MULTIPLY_ADD", b.mul(r3, r3), 2300.0, 2700.0), b.m("MULTIPLY_ADD", r2, 1300.0, 3700.0))
    T = b.mixf(shop, T, 3100.0)
    rbr = b.m("FRACT", b.mul(r1, 37.17))
    bright = b.add(b.m("MULTIPLY_ADD", rbr, 0.45, 0.25), b.mul(b.gt(rbr, 0.9), 2.4))
    curtain = b.mul(b.mul(b.mul(b.lt(r2, 0.22), b.sub(1.0, office)), b.sub(1.0, shop)), b.gt(fvm, b.mul(Hf, b.m("MULTIPLY_ADD", r3, 0.5, 0.25))))
    cval = b.mul(b.m("MULTIPLY_ADD", b.m("SINE", b.mul(u, 18.0)), 0.08, 0.42), 1.0)
    ival = b.mixf(curtain, ival, cval)
    ival = b.mixf(shop, ival, 1.3)
    E = b.add(b.mul(b.mul(b.mul(ival, bright), lit), 5.0), b.mul(ival, 0.015))
    bb = b.node("ShaderNodeBlackbody"); b.link(T, bb.inputs["Temperature"])
    em = b.node("ShaderNodeEmission"); b.link(bb.outputs[0], em.inputs["Color"]); b.link(E, em.inputs["Strength"])

    # ---- glass: slightly wavy panels, varied roughness
    rp, _ = b.wnoise(b.comb(iu, iv, b.mul(rnd, 97.0)))
    nz_ = b.node("ShaderNodeTexNoise", noise_dimensions="4D"); b.link(geo.outputs["Position"], nz_.inputs["Vector"])
    b.link(b.mul(rp, 10.0), nz_.inputs["W"]); nz_.inputs["Scale"].default_value = 0.7; nz_.inputs["Detail"].default_value = 1.0
    bump = b.node("ShaderNodeBump"); bump.inputs["Strength"].default_value = 0.08; bump.inputs["Distance"].default_value = 0.05
    b.link(nz_.outputs["Fac"], bump.inputs["Height"])
    gl = glossy_node(b); gl.inputs["Color"].default_value = (0.72, 0.78, 0.84, 1)
    b.link(b.m("MULTIPLY_ADD", rp, 0.05, 0.012), gl.inputs["Roughness"]); b.link(bump.outputs[0], gl.inputs["Normal"])
    fr = b.node("ShaderNodeFresnel"); fr.inputs["IOR"].default_value = 1.5; b.link(bump.outputs[0], fr.inputs["Normal"])
    gfac = b.m("ADD", fr.outputs[0], 0.24, clamp=True)
    glass_sh = b.shader_mix(gfac, em.outputs[0], gl.outputs[0])

    # ---- frames / spandrels / concrete / louvres
    louv = b.m("MULTIPLY_ADD", b.gt(b.m("FRACT", b.div(v, 0.35)), 0.5), 0.5, 0.5)
    shade = b.mixf(tech, 1.0, louv)
    concrete = b.mul(b.m("MULTIPLY_ADD", rnd, 0.5, 0.75), shade)
    metal = b.mul(0.05, shade)
    basev = b.mixf(punched, metal, b.mul(concrete, 0.17))
    base = b.comb(basev, b.mul(basev, 0.98), b.mul(basev, 0.95))
    fp = principled(b, (0.05, 0.05, 0.05, 1), 0.3, 0.85)
    b.link(base, fp.inputs["Base Color"])
    b.link(b.mixf(punched, 0.32, 0.85), fp.inputs["Roughness"]); b.link(b.mixf(punched, 0.85, 0.0), fp.inputs["Metallic"])
    wall_sh = b.shader_mix(glass, fp.outputs[0], glass_sh)

    # ---- roofs
    rn = b.node("ShaderNodeTexNoise"); b.link(geo.outputs["Position"], rn.inputs["Vector"]); rn.inputs["Scale"].default_value = 0.15
    roof = principled(b, (0.05, 0.05, 0.05, 1), 0.75, 0.0)
    b.link(b.m("MULTIPLY_ADD", rn.outputs["Fac"], 0.05, 0.02), roof.inputs["Base Color"])
    b.link(b.shader_mix(b.gt(nz, 0.6), wall_sh, roof.outputs[0]), out.inputs["Surface"])
    return m


def mat_ground():
    """Streets on a 130 m grid: wet asphalt with puddles, markings, crossings, sidewalks, courtyards,
    plus the warm pools of the street lamps (lamps every 30 m, 1.5 m from the road edge)."""
    m, nt, out, b = new_mat("ground")
    geo = b.node("ShaderNodeNewGeometry"); px, py, _ = b.sep(geo.outputs["Position"])
    gx = b.mul(b.m("FRACT", b.div(b.add(px, 10.0), 130.0)), 130.0)
    gy = b.mul(b.m("FRACT", b.div(b.add(py, 150.0), 130.0)), 130.0)
    rNS = b.lt(gx, 20.0); rEW = b.lt(gy, 20.0)
    aNS = b.mul(b.gt(gx, 3.0), b.lt(gx, 17.0)); aEW = b.mul(b.gt(gy, 3.0), b.lt(gy, 17.0))
    inter = b.mul(rNS, rEW)
    asph = b.mx(b.mx(b.mul(rNS, aNS), b.mul(rEW, aEW)), inter)
    road = b.mx(rNS, rEW)
    side = b.m("MAXIMUM", b.sub(road, asph), 0.0)

    def marks(g, h, along):     # g: across-road coord, h: along other axis grid, along: world coord along road
        lane = b.mul(b.mx(b.lt(b.m("ABSOLUTE", b.sub(g, 6.5)), 0.075), b.lt(b.m("ABSOLUTE", b.sub(g, 13.5)), 0.075)),
                     b.lt(b.m("FRACT", b.div(along, 9.0)), 0.45))
        centre = b.mx(b.lt(b.m("ABSOLUTE", b.sub(g, 9.8)), 0.08), b.lt(b.m("ABSOLUTE", b.sub(g, 10.2)), 0.08))
        cross_zone = b.mx(b.mul(b.gt(h, 20.8), b.lt(h, 24.5)), b.mul(b.gt(h, 125.5), b.lt(h, 129.2)))
        zebra = b.mul(cross_zone, b.lt(b.m("FRACT", b.div(g, 1.2)), 0.5))
        lines = b.mul(b.mx(lane, centre), b.sub(1.0, cross_zone))
        return b.mx(lines, zebra), centre
    mkNS, cNS = marks(gx, gy, py); mkEW, cEW = marks(gy, gx, px)
    mk = b.mul(b.mx(b.mul(mkNS, b.mul(rNS, b.sub(1.0, rEW))), b.mul(mkEW, b.mul(rEW, b.sub(1.0, rNS)))), asph)
    yel = b.mx(b.mul(cNS, b.mul(rNS, b.sub(1.0, rEW))), b.mul(cEW, b.mul(rEW, b.sub(1.0, rNS))))

    def pool(g, along):
        xl = b.mixf(b.gt(g, 10.0), 1.5, 18.5)
        dx = b.sub(g, xl)
        dy = b.mul(b.sub(b.m("FRACT", b.add(b.div(along, 30.0), 0.5)), 0.5), 30.0)
        return b.m("EXPONENT", b.mul(b.add(b.mul(dx, dx), b.mul(dy, dy)), -1.0 / 45.0))
    pl = b.mx(b.mul(pool(gx, py), rNS), b.mul(pool(gy, px), rEW))

    pn = b.node("ShaderNodeTexNoise"); b.link(geo.outputs["Position"], pn.inputs["Vector"])
    pn.inputs["Scale"].default_value = 0.09; pn.inputs["Detail"].default_value = 4.0
    puddle = b.m("MAP_RANGE", pn.outputs["Fac"]) if False else None
    mr = b.node("ShaderNodeMapRange"); b.link(pn.outputs["Fac"], mr.inputs["Value"])
    mr.inputs["From Min"].default_value = 0.45; mr.inputs["From Max"].default_value = 0.56
    wet_r = b.m("MULTIPLY_ADD", mr.outputs["Result"], 0.33, 0.03)
    basev = b.add(b.add(b.mul(asph, 0.011), b.mul(side, 0.10)), b.mul(b.sub(1.0, road), 0.065))
    basev = b.mixf(mk, basev, 0.55)
    basec = b.mixc(b.mul(yel, mk), b.comb(basev, basev, basev), (0.55, 0.38, 0.06, 1))
    rough = b.add(b.add(b.mul(asph, wet_r), b.mul(side, 0.3)), b.mul(b.sub(1.0, road), 0.6))
    rough = b.mixf(mk, rough, 0.45)
    fn = b.node("ShaderNodeTexNoise"); b.link(geo.outputs["Position"], fn.inputs["Vector"]); fn.inputs["Scale"].default_value = 4.0
    bump = b.node("ShaderNodeBump"); bump.inputs["Strength"].default_value = 0.05; b.link(fn.outputs["Fac"], bump.inputs["Height"])
    p = principled(b, (0.03, 0.03, 0.03, 1), 0.3, 0.0)
    b.link(basec, p.inputs["Base Color"]); b.link(rough, p.inputs["Roughness"]); b.link(bump.outputs[0], p.inputs["Normal"])
    p.inputs["Emission Color"].default_value = (1.0, 0.68, 0.38, 1)
    # distant suburbs: sparse warm/white light points beyond the modelled city
    dxy = b.v_len(px, py) if False else b.m("SQRT", b.add(b.mul(b.add(px, 65.0), b.add(px, 65.0)), b.mul(b.sub(py, 500.0), b.sub(py, 500.0))))
    far = b.m("MAP_RANGE", dxy) if False else b.m("MINIMUM", b.m("MAXIMUM", b.div(b.sub(dxy, 3000.0), 900.0), 0.0), 1.0)
    cx_ = b.div(px, 16.0); cy2 = b.div(py, 16.0)
    wv, _ = b.wnoise(b.comb(b.m("FLOOR", cx_), b.m("FLOOR", cy2), 3.0))
    ddx = b.sub(b.m("FRACT", cx_), 0.5); ddy = b.sub(b.m("FRACT", cy2), 0.5)
    spot = b.mul(b.lt(b.add(b.mul(ddx, ddx), b.mul(ddy, ddy)), 0.02), b.gt(wv, 0.8))
    b.link(b.add(b.mul(pl, b.m("MULTIPLY_ADD", side, 0.45, 0.28)), b.mul(b.mul(spot, far), 25.0)), p.inputs["Emission Strength"])
    b.link(p.outputs[0], out.inputs["Surface"])
    return m


def mat_water():
    m, nt, out, b = new_mat("water")
    geo = b.node("ShaderNodeNewGeometry")
    mp = b.node("ShaderNodeMapping"); b.link(geo.outputs["Position"], mp.inputs["Vector"]); mp.inputs["Scale"].default_value = (0.06, 0.22, 1.0)
    n1 = b.node("ShaderNodeTexNoise", noise_dimensions="4D"); b.link(mp.outputs[0], n1.inputs["Vector"])
    n1.inputs["Scale"].default_value = 1.0; n1.inputs["Detail"].default_value = 6.0; n1.inputs["Roughness"].default_value = 0.55
    w = n1.inputs["W"]
    for f, val in ((0, 0.0), (NF, TOTAL_S * 0.12)):
        w.default_value = val; w.keyframe_insert("default_value", frame=f)
    bump = b.node("ShaderNodeBump"); bump.inputs["Strength"].default_value = 0.14; bump.inputs["Distance"].default_value = 0.3
    b.link(n1.outputs["Fac"], bump.inputs["Height"])
    p = principled(b, (0.003, 0.006, 0.01, 1), 0.025, 0.0, IOR=1.33)
    b.link(bump.outputs[0], p.inputs["Normal"])
    b.link(p.outputs[0], out.inputs["Surface"])
    return m


def mat_simple(name, base, rough=0.5, metal=0.0, emit=None, strength=0.0, random_tint=None):
    m, nt, out, b = new_mat(name)
    p = principled(b, (*base, 1), rough, metal)
    if random_tint:
        oi = b.node("ShaderNodeObjectInfo")
        b.link(b.mixc(oi.outputs["Random"], (*base, 1), (*random_tint, 1)), p.inputs["Base Color"])
    if emit:
        p.inputs["Emission Color"].default_value = (*emit, 1); p.inputs["Emission Strength"].default_value = strength
    b.link(p.outputs[0], out.inputs["Surface"])
    return m


def mat_emit(name, colr, strength, blink=False):
    m, nt, out, b = new_mat(name)
    e = b.node("ShaderNodeEmission"); e.inputs["Color"].default_value = (*colr, 1)
    if blink:
        val = b.node("ShaderNodeValue")
        for f in range(NF + 2):
            val.outputs[0].default_value = strength if ((f / FPS) % 1.0) < 0.4 else strength * 0.03
            val.outputs[0].keyframe_insert("default_value", frame=f)
        for fc in (nt.animation_data.action.fcurves if hasattr(nt.animation_data.action, "fcurves") else []):
            for kp in fc.keyframe_points: kp.interpolation = "CONSTANT"
        b.link(val.outputs[0], e.inputs["Strength"])
    else:
        e.inputs["Strength"].default_value = strength
    b.link(e.outputs[0], out.inputs["Surface"])
    return m


def mat_car():
    m, nt, out, b = new_mat("carpaint")
    oi = b.node("ShaderNodeObjectInfo")
    p = principled(b, (0.5, 0.5, 0.5, 1), 0.25, 0.6, **{"Coat Weight": 1.0, "Coat Roughness": 0.03})
    b.link(oi.outputs["Color"], p.inputs["Base Color"])
    b.link(p.outputs[0], out.inputs["Surface"])
    return m


FACADE = mat_facade()
GROUND = mat_ground()
WATER = mat_water()
METAL = mat_simple("metal", (0.06, 0.065, 0.07), 0.35, 0.9)
FIN = mat_simple("fin", (0.55, 0.57, 0.6), 0.22, 1.0)
MECH = mat_simple("mech", (0.08, 0.08, 0.085), 0.55, 0.4)
CONC = mat_simple("quay", (0.12, 0.115, 0.11), 0.7)
GRASS = mat_simple("grass", (0.012, 0.022, 0.009), 0.8)
LEAF = mat_simple("leaf", (0.012, 0.03, 0.01), 0.7, random_tint=(0.03, 0.035, 0.012))
BARK = mat_simple("bark", (0.03, 0.022, 0.016), 0.8)
CARP = mat_car()
HEAD = mat_emit("headlight", (1.0, 0.93, 0.82), 80.0)
TAIL = mat_emit("taillight", (1.0, 0.04, 0.02), 40.0)
LAMPH = mat_emit("lamphead", (1.0, 0.72, 0.42), 60.0)
def mat_spire():
    m, nt, out, b = new_mat("spire")
    geo = b.node("ShaderNodeNewGeometry"); _, _, z_ = b.sep(geo.outputs["Position"])
    p = principled(b, (0.7, 0.72, 0.75, 1), 0.2, 1.0)
    p.inputs["Emission Color"].default_value = (1.0, 0.93, 0.82, 1)
    g = b.m("MINIMUM", b.m("MAXIMUM", b.div(b.sub(z_, 640.0), 190.0), 0.0), 1.0)
    b.link(b.add(b.mul(b.mul(g, g), 6.0), 0.4), p.inputs["Emission Strength"])
    b.link(p.outputs[0], out.inputs["Surface"])
    return m


SPIRE = mat_spire()
AVI = mat_emit("aviation", (1.0, 0.02, 0.01), 160.0, blink=True)


# ============================================================================ geometry helpers
def obj(name, me, mat=None, params=None, loc=(0, 0, 0)):
    ob = bpy.data.objects.new(name, me); col.objects.link(ob); ob.location = loc
    if mat is not None and not me.materials: me.materials.append(mat)
    if params is not None: ob.color = params
    return ob


def mesh_from_bm(name, bm):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); return me


def bm_box(bm, x0, y0, z0, x1, y1, z1, mi=0):
    v = [bm.verts.new(p) for p in ((x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0),
                                     (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1))]
    for f in ((0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)):
        bm.faces.new([v[i] for i in f]).material_index = mi


def bm_prism(bm, pts, z0, z1, cap=True):
    vb = [bm.verts.new((x, y, z0)) for x, y in pts]; vt = [bm.verts.new((x, y, z1)) for x, y in pts]
    n = len(pts)
    for i in range(n):
        j = (i + 1) % n
        bm.faces.new((vb[i], vb[j], vt[j], vt[i]))
    if cap: bm.faces.new(vt)


def bm_fin(bm, p, outward, z0, z1, depth, width):
    ox, oy = outward; tx, ty = -oy, ox
    x, y = p; w = width / 2
    q = [(x - tx * w, y - ty * w), (x + tx * w, y + ty * w), (x + tx * w + ox * depth, y + ty * w + oy * depth), (x - tx * w + ox * depth, y - ty * w + oy * depth)]
    bm_prism(bm, q, z0, z1)


def chamfer_rect(cx, cy, w, d, c, rot=0.0):
    hw, hd = w / 2, d / 2
    pts = [(hw - c, -hd), (hw, -hd + c), (hw, hd - c), (hw - c, hd), (-hw + c, hd), (-hw, hd - c), (-hw, -hd + c), (-hw + c, -hd)]
    cr_, sr = cos(rot), sin(rot)
    return [(cx + x * cr_ - y * sr, cy + x * sr + y * cr_) for x, y in pts]


def ngon(cx, cy, r, n, rot=0.0):
    return [(cx + r * cos(rot + 2 * pi * k / n), cy + r * sin(rot + 2 * pi * k / n)) for k in range(n)]


def bc(i, j):          # centre of city block (i, j)
    return 65.0 + 130.0 * i, -75.0 + 130.0 * j


def aviation(points):
    me = bpy.data.meshes.new("avi"); bm = bmesh.new()
    for x, y, z in points:
        bmesh.ops.create_icosphere(bm, subdivisions=1, radius=0.55, matrix=__import__("mathutils").Matrix.Translation((x, y, z)))
    bm.to_mesh(me); bm.free(); obj("avi", me, AVI)


def rooftop(cx, cy, z, size, spire=0.0):
    bm = bmesh.new()
    s = size * 0.35
    bm_box(bm, cx - s, cy - s * 0.7, z, cx + s, cy + s * 0.7, z + 6)
    bm_box(bm, cx - s * 0.5, cy - s * 0.4, z + 6, cx + s * 0.2, cy + s * 0.3, z + 9)
    obj("mech", mesh_from_bm("mech", bm), MECH)
    pts = [(cx - s, cy - s * 0.7, z + 6.6), (cx + s, cy + s * 0.7, z + 6.6)]
    if spire > 0:
        bm = bmesh.new()
        bmesh.ops.create_cone(bm, segments=12, radius1=1.6, radius2=0.25, depth=spire, cap_ends=True,
                              matrix=__import__("mathutils").Matrix.Translation((cx, cy, z + 9 + spire / 2)))
        obj("spire", mesh_from_bm("spire", bm), FIN)
        pts.append((cx, cy, z + 9 + spire + 1.0))
    aviation(pts)


# ============================================================================ towers
DC = (-65.0, 500.0)
TOWER_BLOCKS = set()
P_TOWER = (0.55, 0.2, 0.5, 0.0)


def hero_tower(cx, cy):
    """Y-plan supertall (828 m) with spiralling setbacks, vertical fins, spire."""
    def fp(L, n=120, w=15.0, rc=20.0):
        pts = []
        for s_ in range(n):
            th = 2 * pi * s_ / n; r = rc
            for k in range(3):
                ph = pi / 2 + 2 * pi * k / 3
                d = (th - ph + pi) % (2 * pi) - pi
                if abs(d) < pi / 2 - 1e-3:
                    rw = L[k] / max(cos(d), 1e-6); rs = w / max(abs(sin(d)), 1e-6)
                    r = max(r, min(rw, rs))
            pts.append((cx + r * cos(th), cy + r * sin(th)))
        return pts
    bm = bmesh.new(); bmf = bmesh.new()
    L = [64.0] * 3; dL = (64.0 - 20.0) / 9.0; z = 0.0; th = 22.0
    for i in range(27):
        pts = fp(L); bm_prism(bm, pts, z, z + th)
        for k in range(0, len(pts), 2):
            x, y = pts[k]; ox, oy = x - cx, y - cy; ln = math.hypot(ox, oy) or 1
            bm_fin(bmf, (x, y), (ox / ln, oy / ln), z + 0.5, z + th, 0.55, 0.28)
        if i % 3 == 2:
            aviation([(pts[0][0], pts[0][1], z + th + 1.5)])
        L[i % 3] = max(20.0, L[i % 3] - dL)
        z += th
    for r_ in (19.0, 16.5, 14.0, 11.5):
        bm_prism(bm, ngon(cx, cy, r_, 48), z, z + 13.0); z += 13.0
    obj("hero", mesh_from_bm("hero", bm), FACADE, P_TOWER)
    obj("hero_fins", mesh_from_bm("hero_fins", bmf), FIN)
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, segments=16, radius1=5.0, radius2=1.25, depth=828.0 - z, cap_ends=True,
                          matrix=__import__("mathutils").Matrix.Translation((cx, cy, z + (828.0 - z) / 2)))
    obj("hero_spire", mesh_from_bm("hero_spire", bm), SPIRE)
    aviation([(cx, cy, 829.5), (cx, cy, z + 40), (cx, cy, z + 100)])


def tiered_tower(name, cx, cy, h, foot, tiers, params, spire=0.0):
    """foot(scale) -> polygon. tiers: [(start fraction, scale)]"""
    bm = bmesh.new()
    for k, (f0, s) in enumerate(tiers):
        f1 = tiers[k + 1][0] if k + 1 < len(tiers) else 1.0
        bm_prism(bm, foot(s), h * f0, h * f1)
    obj(name, mesh_from_bm(name, bm), FACADE, params)
    pts = foot(tiers[-1][1])
    rooftop(cx, cy, h, min(math.dist(pts[0], pts[len(pts) // 2]), 40), spire)
    aviation([(x, y, h + 1.2) for x, y in pts[::max(1, len(pts) // 4)]])


def twisted_tower(name, cx, cy, h, w, twist, params):
    bm = bmesh.new(); n = 44
    for k in range(n):
        bm_prism(bm, chamfer_rect(cx, cy, w, w, 7, radians(twist) * k / n), h * k / n, h * (k + 1) / n)
    obj(name, mesh_from_bm(name, bm), FACADE, params)
    rooftop(cx, cy, h, w * 0.6, 25)


def facade_tower(name, cx, cy, w, d, h, params):
    """Box tower for the close facade shot: mullion fins every module + slab ledges every floor (geometry)."""
    W = 1.25 + params[1] * 0.6; Hf = 3.5 + params[2] * 0.5
    x0, x1, y0, y1 = cx - w / 2, cx + w / 2, cy - d / 2, cy + d / 2
    bm = bmesh.new(); bm_box(bm, x0, y0, 0, x1, y1, h)
    obj(name, mesh_from_bm(name, bm), FACADE, params)
    bm = bmesh.new()
    k0 = math.ceil(x0 / W); k1 = math.floor(x1 / W)
    for k in range(k0, k1 + 1):
        x = k * W
        bm_box(bm, x - 0.06, y0 - 0.38, 5.2, x + 0.06, y0, h - 0.2); bm_box(bm, x - 0.06, y1, 5.2, x + 0.06, y1 + 0.38, h - 0.2)
    k0 = math.ceil(y0 / W); k1 = math.floor(y1 / W)
    for k in range(k0, k1 + 1):
        y = k * W
        bm_box(bm, x0 - 0.38, y - 0.06, 5.2, x0, y + 0.06, h - 0.2); bm_box(bm, x1, y - 0.06, 5.2, x1 + 0.38, y + 0.06, h - 0.2)
    f = 2
    while f * Hf < h - 2:
        z = f * Hf
        bm_box(bm, x0 - 0.3, y0 - 0.3, z - 0.15, x1 + 0.3, y0, z + 0.15); bm_box(bm, x0 - 0.3, y1, z - 0.15, x1 + 0.3, y1 + 0.3, z + 0.15)
        bm_box(bm, x0 - 0.3, y0, z - 0.15, x0, y1, z + 0.15); bm_box(bm, x1, y0, z - 0.15, x1 + 0.3, y1, z + 0.15)
        f += 1
    obj(name + "_fins", mesh_from_bm(name + "_fins", bm), FIN)
    rooftop(cx, cy, h, 30, 0)
    aviation([(x0 + 1, y0 + 1, h + 1), (x1 - 1, y1 - 1, h + 1), (x0 + 1, y1 - 1, h + 1), (x1 - 1, y0 + 1, h + 1)])


HERO = bc(-1, 5)
hero_tower(*HERO); TOWER_BLOCKS.add((-1, 5))
SHOT2 = (195.0, 55.5)
facade_tower("t5", SHOT2[0], SHOT2[1], 69.0, 36.0, 300.0, (0.6, (1.5 - 1.25) / 0.6, 0.6, 0.0)); TOWER_BLOCKS.add((1, 1))
for name, (i, j), h, kind, extra in [
        ("t2", (-3, 3), 460, "cham", dict(w=58, d=58, c=9, tiers=[(0, 1), (0.78, 0.86), (0.92, 0.7)], spire=40)),
        ("t3", (2, 3), 395, "cham", dict(w=64, d=44, c=5, tiers=[(0, 1), (0.85, 0.8)], spire=0)),
        ("t7", (-4, 7), 380, "cham", dict(w=56, d=40, c=8, tiers=[(0, 1), (0.7, 0.9), (0.9, 0.75)], spire=30)),
        ("t8", (5, 2), 262, "cham", dict(w=48, d=40, c=4, tiers=[(0, 1), (0.9, 0.85)], spire=0)),
        ("t9", (-6, 2), 244, "cham", dict(w=44, d=44, c=10, tiers=[(0, 1)], spire=18)),
        ("t10", (1, 8), 305, "cham", dict(w=52, d=52, c=6, tiers=[(0, 1), (0.8, 0.82)], spire=24)),
        ("t11", (-2, 9), 286, "cyl", dict(r=26)),
        ("t6", (3, 6), 350, "cyl", dict(r=27)),
        ("t4", (-2, 1), 330, "twist", dict(w=46, twist=62))]:
    cx, cy = bc(i, j); TOWER_BLOCKS.add((i, j))
    prm = (rng.uniform(0.3, 0.9), rng.uniform(0.0, 0.6), rng.uniform(0.3, 0.8), 0.0)
    if kind == "cham":
        tiered_tower(name, cx, cy, h, lambda s, e=extra, cx=cx, cy=cy: chamfer_rect(cx, cy, e["w"] * s, e["d"] * s, e["c"] * s), extra["tiers"], prm, extra["spire"])
    elif kind == "cyl":
        tiered_tower(name, cx, cy, h, lambda s, e=extra, cx=cx, cy=cy: ngon(cx, cy, e["r"] * s, 28), [(0, 1), (0.88, 0.9)], prm, 20)
    else:
        twisted_tower(name, cx, cy, h, extra["w"], extra["twist"], prm)


# ============================================================================ city (instanced)
bm = bmesh.new(); bm_box(bm, -0.5, -0.5, 0, 0.5, 0.5, 1); CUBE = mesh_from_bm("bld", bm); CUBE.materials.append(FACADE)
bm = bmesh.new(); bm_box(bm, -0.5, -0.5, 0, 0.5, 0.5, 1); UNIT = mesh_from_bm("unit", bm); UNIT.materials.append(MECH)
bm = bmesh.new(); bm_box(bm, -0.5, -0.5, 0, 0.5, 0.5, 1); PARKM = mesh_from_bm("park", bm); PARKM.materials.append(GRASS)
small_objs = []
nb = 0
for j in range(0, 52):
    for i in range(-42, 43):
        if (i, j) in TOWER_BLOCKS: continue
        cx, cy = bc(i, j)
        r = math.dist((cx, cy), DC)
        if rng.random() < 0.05 and r < 1600:            # park block
            ob = obj("park", PARKM, loc=(cx, cy, 0)); ob.scale = (110, 110, 0.06)
            for _ in range(60):
                small_objs.append(("tree", cx + rng.uniform(-50, 50), cy + rng.uniform(-50, 50)))
            continue
        hm = 18 + 170 * exp(-(r / 600) ** 2) + 45 * exp(-(r / 1600) ** 2)
        if r > 3200 and rng.random() < 0.35: continue
        pat = rng.choice([1, 2, 2, 4, 4, 4]) if r < 2200 else rng.choice([1, 2])
        lots = {1: [(0, 0, 92, 92)], 2: [(0, -24, 92, 42), (0, 24, 92, 42)] if rng.random() < 0.5 else [(-24, 0, 42, 92), (24, 0, 42, 92)],
                4: [(-24, -24, 42, 42), (24, -24, 42, 42), (-24, 24, 42, 42), (24, 24, 42, 42)]}[pat]
        for ox, oy, lw, ld in lots:
            h = hm * (0.35 + 1.3 * rng.random() ** 1.6)
            if j == 0: h *= 0.45
            h = max(9.0, h)
            punched = 1.0 if (h < 70 and rng.random() < 0.55) else 0.0
            prm = (rng.random(), rng.random(), rng.random(), punched)
            Hf = 3.5 + prm[2] * 0.5
            h = Hf * max(3, round(h / Hf)) + 1.0
            if h > 110:      # slender tower on a lot
                lw, ld = lw * rng.uniform(0.6, 0.85), ld * rng.uniform(0.6, 0.85)
            else:
                lw, ld = lw * rng.uniform(0.75, 0.95), ld * rng.uniform(0.75, 0.95)
            ob = obj("b", CUBE, params=prm, loc=(cx + ox, cy + oy, 0)); ob.scale = (lw, ld, h); nb += 1
            if r < 1800:
                for _ in range(rng.randint(1, 3)):
                    sx, sy = rng.uniform(3, 9), rng.uniform(3, 7)
                    u = obj("u", UNIT, loc=(cx + ox + rng.uniform(-lw / 2 + sx, lw / 2 - sx) * 0.8, cy + oy + rng.uniform(-ld / 2 + sy, ld / 2 - sy) * 0.8, h))
                    u.scale = (sx, sy, rng.uniform(2, 4.5)); small_objs.append(u)
                if h > 150:
                    aviation([(cx + ox - lw / 2 + 1, cy + oy - ld / 2 + 1, h + 1)])
print("buildings", nb)

# ---- ground, water, quay
bm = bmesh.new(); bm_box(bm, -800000, -150, -0.2, 800000, 800000, 0); obj("ground", mesh_from_bm("ground", bm), GROUND)
bm = bmesh.new(); bm_box(bm, -800000, -800000, -2.2, 800000, -150.5, -1.6); obj("water", mesh_from_bm("water", bm), WATER)
bm = bmesh.new(); bm_box(bm, -6500, -151, -2.4, 6500, -150, 0.6); obj("quay", mesh_from_bm("quay", bm), CONC)

# ---- prototypes: lamp, tree, car
bm = bmesh.new()
bmesh.ops.create_cone(bm, segments=8, radius1=0.12, radius2=0.08, depth=9.0, cap_ends=True, matrix=__import__("mathutils").Matrix.Translation((0, 0, 4.5)))
bm_box(bm, 0, -0.05, 8.85, 1.8, 0.05, 9.0)
bm_box(bm, 1.3, -0.18, 8.72, 2.2, 0.18, 8.88, mi=1)
LAMP = mesh_from_bm("lamp", bm); LAMP.materials.append(METAL); LAMP.materials.append(LAMPH)
bm = bmesh.new()
bmesh.ops.create_cone(bm, segments=6, radius1=0.22, radius2=0.15, depth=3.4, cap_ends=True, matrix=__import__("mathutils").Matrix.Translation((0, 0, 1.7)))
mt = __import__("mathutils").Matrix
r_ = bmesh.ops.create_icosphere(bm, subdivisions=2, radius=2.6, matrix=mt.Translation((0, 0, 5.2)) @ mt.Diagonal((1, 1, 1.25, 1)))
for v_ in r_["verts"]:
    for f_ in v_.link_faces: f_.material_index = 1
TREE = mesh_from_bm("tree", bm); TREE.materials.append(BARK); TREE.materials.append(LEAF)
bm = bmesh.new()
bm_box(bm, -2.25, -0.9, 0.25, 2.25, 0.9, 1.0)
bm_box(bm, -1.3, -0.8, 1.0, 1.1, 0.8, 1.5)
bm_box(bm, 2.25, -0.8, 0.6, 2.3, -0.45, 0.75, mi=1); bm_box(bm, 2.25, 0.45, 0.6, 2.3, 0.8, 0.75, mi=1)
bm_box(bm, -2.3, -0.85, 0.7, -2.25, -0.5, 0.82, mi=2); bm_box(bm, -2.3, 0.5, 0.7, -2.25, 0.85, 0.82, mi=2)
CAR = mesh_from_bm("car", bm); CAR.materials.append(CARP); CAR.materials.append(HEAD); CAR.materials.append(TAIL)

# lamps along roads near downtown (positions match the light pools in the ground shader)
for i in range(-10, 11):
    for k in range(-5, 58):
        for sx, rot in ((-8.5, 0.0), (8.5, pi)):
            ob = obj("lamp", LAMP, loc=(130 * i + sx, 30 * k, 0)); ob.rotation_euler.z = rot; small_objs.append(ob)
for j in range(0, 14):
    for k in range(-43, 44):
        for sy, rot in ((-148.5, pi / 2), (-131.5, -pi / 2)):
            ob = obj("lamp", LAMP, loc=(30 * k, 130 * j + sy, 0)); ob.rotation_euler.z = rot; small_objs.append(ob)
# raised sidewalks with curbs around the shot-2 tower (top uses the street shader: pavers + lamp pools)
bm = bmesh.new()
for i in range(-2, 5):
    for j in range(0, 6):
        y0, y1 = -130 + 130 * j, -20 + 130 * j
        for x0 in (130 * i - 10, 130 * i + 7):
            bm_box(bm, x0, y0, 0, x0 + 3, y1, 0.16)
        x0, x1 = 130 * i + 10, 130 * (i + 1) - 10
        for y_ in (-150 + 130 * j, -133 + 130 * j):
            bm_box(bm, x0, y_, 0, x1, y_ + 3, 0.16)
obj("sidewalks", mesh_from_bm("sidewalks", bm), GROUND)
# plaza trees in front of the shot-2 tower and along the cross street
for k in range(12):
    small_objs.append(("tree", 150.0 + rng.uniform(-1, 1), 4.0 + 9.0 * k))
for k in range(14):
    small_objs.append(("tree", 145.0 + 9.0 * k, 106.5))
# street trees
for i in range(-7, 8):
    for k in range(-4, 50):
        for sx in (-8.7, 8.7):
            if rng.random() < 0.8: small_objs.append(("tree", 130 * i + sx, 30 * k + 15))
for k in range(-120, 121):
    small_objs.append(("tree", 12.5 * k + rng.uniform(-2, 2), -126.0))
for it in list(small_objs):
    if isinstance(it, tuple):
        _, x, y = it
        ob = obj("tree", TREE, loc=(x, y, 0)); s = rng.uniform(0.7, 1.3); ob.scale = (s, s, s * rng.uniform(0.9, 1.2))
        ob.rotation_euler.z = rng.uniform(0, 2 * pi); small_objs.append(ob)
small_objs = [o for o in small_objs if not isinstance(o, tuple)]

# cars: right-hand traffic, 2 lanes per direction; linear motion over the whole clip
PAINT = [(0.8, 0.8, 0.8), (0.02, 0.02, 0.02), (0.35, 0.36, 0.38), (0.15, 0.15, 0.16), (0.03, 0.05, 0.12), (0.4, 0.03, 0.02), (0.6, 0.6, 0.62)]
cars = []
def add_car(x, y, dirx, diry, speed):
    ob = obj("car", CAR, loc=(x, y, 0)); ob.color = (*rng.choice(PAINT), 1)
    ob.rotation_euler.z = math.atan2(diry, dirx)
    ob.keyframe_insert("location", frame=0)
    ob.location = (x + dirx * speed * TOTAL_S, y + diry * speed * TOTAL_S, 0)
    ob.keyframe_insert("location", frame=NF)
    cars.append(ob)
for i in range(-7, 8):
    for lane in (2.0, 5.3):
        for _ in range(26):
            add_car(130 * i + lane, rng.uniform(-140, 1600), 0, 1, rng.uniform(9, 14))
            add_car(130 * i - lane, rng.uniform(-140, 1600), 0, -1, rng.uniform(9, 14))
for j in range(0, 11):
    for lane in (2.0, 5.3):
        n_ = 70 if j == 0 else 22
        for _ in range(n_):
            add_car(rng.uniform(-1500, 1500), -140 + 130 * j - lane, 1, 0, rng.uniform(10, 16) * (1.6 if j == 0 else 1))
            add_car(rng.uniform(-1500, 1500), -140 + 130 * j + lane, -1, 0, rng.uniform(10, 16) * (1.6 if j == 0 else 1))
print("cars", len(cars), "small", len(small_objs))

# ============================================================================ world: blue hour
world = bpy.data.worlds.new("bluehour"); sc.world = world; world.use_nodes = True
wnt = world.node_tree; wb = NB(wnt)
bg = wnt.nodes["Background"]
tc = wb.node("ShaderNodeTexCoord"); _, _, dz = wb.sep(tc.outputs["Generated"])
dx, dy, _ = wb.sep(tc.outputs["Generated"])
ramp = wb.node("ShaderNodeValToRGB"); cr = ramp.color_ramp; cr.interpolation = "EASE"
els = [(0.0, (0.21, 0.105, 0.068)), (0.007, (0.20, 0.10, 0.065)), (0.03, (0.10, 0.075, 0.11)), (0.08, (0.045, 0.05, 0.12)), (0.2, (0.018, 0.032, 0.095)), (0.55, (0.007, 0.014, 0.05))]
cr.elements[0].position, cr.elements[0].color = els[0][0], (*els[0][1], 1)
cr.elements[1].position, cr.elements[1].color = els[-1][0], (*els[-1][1], 1)
for p_, c_ in els[1:-1]:
    e_ = cr.elements.new(p_); e_.color = (*c_, 1)
wb.link(wb.m("MAXIMUM", dz, 0.0), ramp.inputs["Fac"])
# warm band stronger toward the west (sunset side)
west = 1.0   # uniform horizon so the sky matches the haze everywhere
cm = wb.node("ShaderNodeMix", data_type="RGBA"); cm.blend_type = "MULTIPLY"
wb.link(1.0, [x for x in cm.inputs if x.name == "Factor" and x.type == "VALUE"][0])
rgb_in = [x for x in cm.inputs if x.type == "RGBA"]
wb.link(ramp.outputs["Color"], rgb_in[0]); rgb_in[1].default_value = (1, 1, 1, 1)
below = 1.0   # below the horizon = far hazy ground: keep the horizon glow
cm2 = wb.node("ShaderNodeVectorMath", operation="SCALE"); wnt.links.new([x for x in cm.outputs if x.type == "RGBA"][0], cm2.inputs[0]); cm2.inputs[3].default_value = below
cmap = wb.node("ShaderNodeMapping"); wb.link(tc.outputs["Generated"], cmap.inputs["Vector"]); cmap.inputs["Scale"].default_value = (2.2, 2.2, 16.0)
cn = wb.node("ShaderNodeTexNoise"); wb.link(cmap.outputs[0], cn.inputs["Vector"]); cn.inputs["Scale"].default_value = 1.6
cn.inputs["Detail"].default_value = 6.0; cn.inputs["Roughness"].default_value = 0.6
cr2 = wb.node("ShaderNodeMapRange"); wb.link(cn.outputs["Fac"], cr2.inputs["Value"]); cr2.inputs["From Min"].default_value = 0.52; cr2.inputs["From Max"].default_value = 0.72
band = wb.mul(wb.m("MINIMUM", wb.m("MAXIMUM", wb.div(wb.sub(dz, 0.015), 0.06), 0.0), 1.0), wb.m("MAXIMUM", wb.sub(1.0, wb.div(dz, 0.45)), 0.0))
cloud = wb.mul(wb.mul(cr2.outputs["Result"], band), 0.35)
csky = wb.node("ShaderNodeMix", data_type="RGBA")
wb.link(cloud, [x for x in csky.inputs if x.name == "Factor" and x.type == "VALUE"][0])
cin = [x for x in csky.inputs if x.type == "RGBA"]
wnt.links.new(cm2.outputs[0], cin[0]); cin[1].default_value = (0.11, 0.09, 0.12, 1)
wnt.links.new([x for x in csky.outputs if x.type == "RGBA"][0], bg.inputs["Color"])
bg.inputs["Strength"].default_value = 2.4
world.mist_settings.start = 0.0; world.mist_settings.depth = 1000000.0; world.mist_settings.falloff = "LINEAR"


# ============================================================================ cameras: 3 shots x 4 s, level verticals (no pitch, lens shift)
def ease(s):
    s = min(max(s, 0.0), 1.0); return s * s * (3 - 2 * s)


def make_shot(name, k, lens, fn, easef=lambda s: s):
    cd = bpy.data.cameras.new(name); cd.lens = lens; cd.sensor_fit = "VERTICAL"; cd.sensor_height = 24.0 * 1.5
    cd.clip_start = 1.0; cd.clip_end = 2000000.0
    cam = bpy.data.objects.new(name, cd); col.objects.link(cam)
    f0, f1 = int(k * 4 * FPS), int((k + 1) * 4 * FPS)
    for f in range(f0 - 1, f1 + 1):
        s = (f - f0) / (f1 - f0)
        loc, yaw, shift = fn(easef(min(max(s, 0.0), 1.0)))
        cam.location = loc; cam.rotation_euler = (radians(90), 0, radians(yaw)); cd.shift_y = shift
        cam.keyframe_insert("location", frame=f); cam.keyframe_insert("rotation_euler", frame=f); cd.keyframe_insert("shift_y", frame=f)
    mk = sc.timeline_markers.new(name, frame=f0); mk.camera = cam
    return cam


def lerp(a, b, e): return tuple(x + (y - x) * e for x, y in zip(a, b))


hx_, hy_ = HERO
# smooth start only at the head of shot 1, smooth stop only at the tail of shot 3, constant motion through the cuts
EASE_IN = lambda s: 2 * s * s - s ** 3          # v(0)=0, v(1)=1
EASE_OUT = lambda s: 1 - EASE_IN(1 - s)          # v(0)=1, v(1)=0
make_shot("shot1_water", 0, 35, lambda e: (lerp((-30, -800, 5), (-8, -680, 48), e), -1.0 * e, 0.24 - 0.04 * e), EASE_IN)
make_shot("shot2_facade", 1, 35, lambda e: (lerp((121, -2, 66), (125, 28, 74), e), -30 - 4 * e, -0.1))
def orbit(e):
    a = radians(-112 + 30 * e); R = 800.0
    x, y = hx_ + R * cos(a), hy_ + R * sin(a)
    yaw = math.degrees(math.atan2(-(hx_ - x), (hy_ - y)))
    return (x, y, 430.0), yaw, 0.12
make_shot("shot3_orbit", 2, 42, orbit, EASE_OUT)
sc.camera = bpy.data.objects["shot1_water"]

# ============================================================================ render settings
cy_ = sc.cycles
sc.render.engine = "CYCLES"; cy_.device = "CPU"
sc.render.fps = FPS; sc.frame_start = 0; sc.frame_end = NF - 1
sc.render.use_motion_blur = True
sc.render.motion_blur_shutter = 0.25 if FPS == 12 else 0.5        # 1/48 s = 180 deg at 24 fps
cy_.use_adaptive_sampling = True; cy_.use_denoising = True; cy_.denoiser = "OPENIMAGEDENOISE"
cy_.denoising_input_passes = "RGB_ALBEDO_NORMAL"
try: cy_.denoising_prefilter = "ACCURATE"
except Exception: pass
cy_.use_light_tree = True
sc.render.use_persistent_data = True
sc.view_settings.view_transform = "AgX"
try: sc.view_settings.look = "AgX - Punchy"
except Exception: pass
if PRESET == "old":
    resx = int(arg("--res", "720")); cy_.samples = 96; cy_.adaptive_threshold = 0.01
    cy_.max_bounces, cy_.diffuse_bounces, cy_.glossy_bounces, cy_.transmission_bounces = 12, 4, 4, 12
    cy_.caustics_reflective = cy_.caustics_refractive = True
else:
    resx = int(arg("--res", "540")); cy_.samples = 32; cy_.adaptive_threshold = 0.03; cy_.adaptive_min_samples = 8
    for mt_ in (FACADE, GROUND, HEAD, TAIL, LAMPH, AVI):
        try: mt_.emission_sampling = "NONE"
        except Exception: mt_.cycles.emission_sampling = "NONE"
    cy_.max_bounces, cy_.diffuse_bounces, cy_.glossy_bounces, cy_.transmission_bounces = 4, 2, 3, 2
    cy_.volume_bounces = 0; cy_.transparent_max_bounces = 4
    cy_.caustics_reflective = cy_.caustics_refractive = False
    cy_.sample_clamp_indirect = 6.0
    # cull what the camera cannot see (small instanced props); keep everything within 80 m for reflections
    sc.render.use_simplify = True
    cy_.use_camera_cull = True; cy_.camera_cull_margin = 0.1
    cy_.use_distance_cull = True; cy_.distance_cull_margin = 80.0
    for o in small_objs + cars:
        o.cycles.use_camera_cull = True; o.cycles.use_distance_cull = True
if "--samples" in A: cy_.samples = int(arg("--samples", "32"))
sc.render.resolution_x = resx; sc.render.resolution_y = int(round(resx * 16 / 9 / 2) * 2)
if "--wide" in A:     # landscape still (channel banner)
    sc.render.resolution_x = int(arg("--wide", "1600")); sc.render.resolution_y = sc.render.resolution_x * 9 // 16
sc.render.resolution_percentage = 100
sc.view_layers[0].use_pass_mist = True
ims = sc.render.image_settings
try:
    ims.media_type = "MULTI_LAYER_IMAGE"; ims.file_format = "OPEN_EXR_MULTILAYER" if "OPEN_EXR_MULTILAYER" in [i.identifier for i in ims.bl_rna.properties["file_format"].enum_items] else "OPEN_EXR"
except Exception:
    ims.file_format = "OPEN_EXR_MULTILAYER"
ims.color_depth = "16"; ims.exr_codec = "DWAA"
sc.render.use_overwrite = False

os.makedirs(OUT, exist_ok=True)
# per-frame camera data (post uses it to colour the haze like the sky in that exact direction)
import json
cams = {}
for f in range(0, NF + 1):
    sc.frame_set(f)
    cam_ = sc.camera
    for mk in sorted(sc.timeline_markers, key=lambda m: m.frame):
        if mk.frame <= f: cam_ = mk.camera
    cams[f] = dict(m=[list(r) for r in cam_.matrix_world], lens=cam_.data.lens, sh=cam_.data.sensor_height,
                   sx=cam_.data.shift_x, sy=cam_.data.shift_y)
json.dump(dict(fps=FPS, cams=cams), open(os.path.join(OUT, "cams.json"), "w"))
if "--border" in A:
    bx0, bx1, by0, by1 = (float(x) for x in arg("--border", "0,1,0,1").split(","))
    sc.render.use_border = True; sc.render.use_crop_to_border = False
    sc.render.border_min_x, sc.render.border_max_x, sc.render.border_min_y, sc.render.border_max_y = bx0, bx1, by0, by1
sc.frame_step = int(arg("--step", "1"))
t0 = time.time()
if "--frame" in A:
    f = int(arg("--frame", "0")); sc.frame_set(f)
    for mk in sorted(sc.timeline_markers, key=lambda m: m.frame):
        if mk.frame <= f: sc.camera = mk.camera
    if "--wide" in A:
        sc.camera.data.lens = float(arg("--lens", "50"))
    sc.render.filepath = os.path.join(OUT, f"test_{PRESET}_{f:04d}.exr"); sc.render.use_overwrite = True
    bpy.ops.render.render(write_still=True)
    print(f"RENDER_TIME {time.time() - t0:.1f}")
else:
    a, b_ = (int(x) for x in arg("--frames", f"0-{NF - 1}").split("-"))
    sc.frame_start, sc.frame_end = a, b_
    os.makedirs(os.path.join(OUT, "frames"), exist_ok=True)
    sc.render.filepath = os.path.join(OUT, "frames", "f_####")
    bpy.ops.render.render(animation=True)
    print(f"RENDER_TIME {time.time() - t0:.1f}")
