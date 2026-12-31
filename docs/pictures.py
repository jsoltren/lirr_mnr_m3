#!/usr/bin/env python3
"""Draws the README's pictures from the STLs, with paint and decals in place.

    python3 docs/pictures.py [--draft] [--gpu] [picture ...]      # needs pycairo, OpenSCAD and Blender 4.2 or later

Pictures: train, front, liveries, exploded, interior, truck, family, and of the M2: m2, m2_liveries, m2_interior,
m2_pantograph, m2_pantograph_on, m2_headlight (default: all). Writes docs/<picture>.jpg. Renders on the CPU unless told otherwise.
family also needs the R46 project, https://github.com/jsoltren/nyc_subway_r46, in ../r46 or in the folder $R46.
--draft: half size and quick, into the folder $DRAFTS or the current one.
The script runs twice: under Python it draws the paint and decals as textures, then Blender runs it again to render. After the R46's docs/pictures.py.
"""
import math, os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
PICTURES = ("train", "front", "liveries", "exploded", "interior", "truck", "family", "m2", "m2_liveries", "m2_interior", "m2_pantograph", "m2_pantograph_on", "m2_headlight")
R46 = os.path.abspath(os.environ.get("R46", os.path.join(ROOT, "..", "r46")))
K = 9                                            # texture pixels per prototype inch
SCALE, L, JOINT = 87.1, 1002, 20.5
def s(v): return v * 25.4 / SCALE
Z0, Z1, HS = 30, 160, 95                         # texture windows: heights, and half the way round the cab
SETS = {"lirr": (9773, 9774), "lirr01": (9821, 9822), "mnr": (8023, 8022), "lirr1985": (9837,), "lirr1990s": (9883,), "mnr1984": (8023,), "mnr2006": (8023,),
        "m2_1973_mta": (8440,), "m2_1973_ct": (8706,), "m2_1983_mta": (8440,), "m2_1983_ct": (8706, 8657), "m2_2001_mta": (8440,), "m2_2001_ct": (8706, 8707)}
NO_TWIN = ("lirr1985", "mnr1984", "mnr2006", "mnr")          # without the twin headlight
ONE_LAMP = ("mnr2006", "mnr", "m2_1983_mta", "m2_1983_ct", "m2_2001_mta", "m2_2001_ct")          # with the round one
def m2(kind): return kind.startswith("m2")

# ================= Under Python: textures, and the parts that have no STL of their own =================
def prepare_r46(tmp):
    """The R46's own script draws its decals; it runs apart from this one because both projects have a decals.py. The truck comes the right way up."""
    os.mkdir(tmp); f = os.path.join(tmp, "truck.scad"); open(f, "w").write(f'include <{R46}/r46.scad>\npart="none";\ntruck();\n')
    job = subprocess.Popen(["openscad", "-q", "-o", os.path.join(tmp, "truck.stl"), f])
    subprocess.run([sys.executable, "-B", "-c", "import sys; sys.path.insert(0, sys.argv[1]); import pictures; pictures.prepare(sys.argv[2], [])", os.path.join(R46, "docs"), tmp], check=True)
    if job.wait(): sys.exit("OpenSCAD failed")

def prepare(tmp):
    sys.dont_write_bytecode = True
    sys.path.insert(0, os.path.join(ROOT, "decals"))
    import cairo, json
    import decals as D, decals_2001 as D1, decals_mnr as M, decals_mnr_2001 as M1, decals_early as E, decals_m2 as M2, kit
    def era(kind): return int(kind[3:7]), kind.endswith("ct")                       # of an M2
    def sheet(name, w, x0, draw):
        """Transparent image w inches wide with x0 at its left edge, from Z0 to Z1; draw(c) works in inches, down is positive."""
        im = cairo.ImageSurface(cairo.FORMAT_ARGB32, round(w*K), round((Z1-Z0)*K)); c = cairo.Context(im)
        o = cairo.FontOptions(); o.set_hint_style(cairo.HINT_STYLE_NONE); o.set_hint_metrics(cairo.HINT_METRICS_OFF); c.set_font_options(o)
        c.scale(K, K); c.translate(-x0, Z1); draw(c); im.write_to_png(os.path.join(tmp, name + ".png"))
    def at(c, x, z, f): c.save(); c.translate(x, -z); f(D.Pen(c)); c.restore()
    def lamps(p, twin):                          # outer lamps red, inner ones clear, and the twin headlight in its black housing
        for a in (-45, -32, 32, 45): p.circle(a, 68.2, 3.6); p.fill(D.RED if abs(a) > 40 else D.WHITE)
        if not twin: return
        p.box(0, 145.5, 20, 13, D.INK)
        for a in (-4.3, 4.3): p.circle(a, 145.5, 3.5); p.fill(D.WHITE)
    def front(kind, num):
        def go(c):                               # seen from in front, unrolled round the corners. p: flat view, bent to that
            p = D.Pen(c, lambda y, z: (D.front_s(y, z), z)); zm = sum(D.BAND_Z)/2
            def black(): p.poly(D.fillet([(-51, 83, 3), (15.2, 83, 0), (15.2, 133, 0), (-49, 133, 3)])); p.fill(D.INK)
            if m2(kind):
                year, ct = era(kind)
                if year == 2001: p.poly(D.fillet([(-53.3, 79, 0), (53.3, 79, 0), (49.8, 133, 2.6), (-49.8, 133, 2.6)])); p.fill(M2.RED[year])
                else: black()
                for a, z, f in M2.front_marks(year, ct): at(c, a, z, f)
            elif kind in E.INFO:
                black(); at(c, 0, zm, D.band(num, False)) if kind == "lirr1990s" else at(c, 0, M.ZM, kit.tint(M1.front_band, E.look(kind)["nose"]))
                if kind == "mnr2006": at(c, (M.P_S0 + M.P_S1)/2, (M.P_Z0 + M.P_Z1)/2, M.panel)
                else:
                    for a, z, f in E.look(kind, num)["marks"]:
                        if a: at(c, D.front_s(a, z), z, f)
            elif kind.startswith("lirr"):
                p.box(-33.8, 107, 36, 49.5, D.INK, 4); p.box(0, 107.3, 30.4, 49, D.INK); at(c, 0, zm, D.band(num, False))
                if kind == "lirr": at(c, 36.1, 117.6, D.front_logo)
                else: at(c, D1.PATCH_S, D1.PATCH_Z, D1.patch)
            elif kind == "mnr":
                p.poly(D.fillet([(-53.3, 79, 0), (53.3, 79, 0), (49.8, 133, 2.6), (-49.8, 133, 2.6)])); p.fill(M.BLUE)
                at(c, 0, M.ZM, M.front_band()); at(c, (M.P_S0 + M.P_S1)/2, (M.P_Z0 + M.P_Z1)/2, M.panel)
            lamps(p, not m2(kind) and kind not in NO_TWIN)
        return go
    def marks(kind, num, k):
        if m2(kind): year, ct = era(kind); return [q for q in M2.picture_extras(num, k, num == 8657) if q[2]] + M2.side_marks(year, num, k, ct, num == 8657)
        return E.side_marks(kind, num, k) if kind in E.INFO else {"lirr": D, "lirr01": D1, "mnr": M}[kind].side_marks(num, k)
    def on_glass(x, z): return 88 < z < 121.5 and any(abs(x - d - j*12.6) < 7.3 for d in D.DOORS for j in (-1, 1))
    for kind, nums in SETS.items():
        for num in nums:
            sheet(f"front_{kind}{num}", 2*HS, -HS, front(kind, num))
            for k in (-1, 1):
                for glass in (False, True):
                    def side(c):
                        for _, x, z, f in marks(kind, num, k):
                            if on_glass(x, z) == glass: at(c, x if k < 0 else L - x, z, f)
                    sheet(f"{'glass' if glass else 'side'}_{kind}{num}{k:+d}", L, 0, side)
    z = list(range(30, 161)); json.dump({"plan": D.PLAN, "plan_s": D.PLAN_S, "z": z, "halfw": [D.halfw(v) for v in z]}, open(os.path.join(tmp, "shape.json"), "w"))
    glass = "difference() { body(-.9); body(-1.05); translate([-20,-50,0]) cube([400,100,s(83)]); translate([-20,-50,s(134)]) cube([400,100,50]); translate([s(Lb)-1,-50,0]) cube([9,100,99]); }"
    loose = lambda k, what: f"translate([0,{k}*7.2,0]) rotate([{-90*k},0,0]) {{ {what} }}"
    jobs = []
    for name, what in (("wheelset", "wheelset();"), ("lamp", "lamp_part();"), ("pantograph", "translate([0,0,s(z_pad)]) pan_deck(); translate([0,0,s(z_ins)]) pan_frame();"), ("deck", "translate([0,0,s(z_pad)]) pan_deck();"), ("frame", "translate([0,0,s(z_ins)]) pan_frame();"),
                       ("glass", glass), ("rod", "rotate([90,0,0]) translate([0,0,-wheel_gap/2]) hollow_axle();"),
                       ("disks", "".join(loose(k, "translate([0,0,4]) hollow_wheel();") for k in (-1, 1))),
                       ("screws", "".join(loose(k, "translate([0,0,10]) difference() { union() { cylinder(d=2, h=6); translate([0,0,5.99]) cylinder(d1=5, d2=4.2, h=1.7); }"
                                                   " for (a=[0,90]) rotate(a) translate([-1.3,-.3,6.9]) cube([2.6,.6,2]); }") for k in (-1, 1)))):
        f = os.path.join(tmp, name + ".scad")
        open(f, "w").write(f'include <{ROOT}/{"m2" if name in ("lamp", "pantograph", "deck", "frame") else "m3"}.scad>\npart="none";\n{what}\n'); jobs.append(subprocess.Popen(["openscad", "-q", "-o", f[:-4] + "stl", f]))
    if any([j.wait() for j in jobs]): sys.exit("OpenSCAD failed")

def main():
    a = sys.argv[1:]; names = [x for x in a if not x.startswith("--")] or list(PICTURES)
    if set(names) - set(PICTURES) or {x for x in a if x.startswith("--")} - {"--draft", "--gpu"}: sys.exit(__doc__)
    if "family" in names and not os.path.exists(os.path.join(R46, "docs", "pictures.py")):
        if len(a) > len([x for x in a if x.startswith("--")]): sys.exit("family needs the R46 project in ../r46, or its folder in $R46")
        names.remove("family"); print("Leaving out family: no R46 project in ../r46 or $R46")
    with tempfile.TemporaryDirectory() as tmp:
        prepare(tmp)
        if "family" in names: prepare_r46(os.path.join(tmp, "r46"))
        threads = [] if "--gpu" in a else ["-t", str(max(1, (os.cpu_count() or 4)*3//4))]        # leave some of the computer free
        subprocess.run(["blender", "-b", "--factory-startup", *threads, "--python-exit-code", "1", "-P", os.path.abspath(__file__), "--",
                        tmp, "draft" if "--draft" in a else "final", "gpu" if "--gpu" in a else "cpu", *names], check=True)

# ================= Under Blender: scenes =================
def render(tmp, draft, cpu, names):
    import bpy, json
    import numpy as np
    from mathutils import Vector
    U = .1                                       # Blender units per mm
    shape = json.load(open(os.path.join(tmp, "shape.json"))); BACK, OUT = np.array(shape["plan"]).T; ROUND = np.array(shape["plan_s"])
    def halfw(z): return np.interp(z, shape["z"], shape["halfw"])

    def linear(rgb): return [v/12.92 if v <= .04045 else ((v + .055)/1.055)**2.4 for v in rgb]
    def material(name, rgb, rough=.45, metal=0.):
        m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
        b.inputs["Base Color"].default_value = (*rgb, 1); b.inputs["Roughness"].default_value = rough; b.inputs["Metallic"].default_value = metal
        return m
    def art(t, png):
        uv = t.nodes.new("ShaderNodeUVMap"); uv.uv_map = "art"
        im = t.nodes.new("ShaderNodeTexImage"); im.image = bpy.data.images.load(os.path.join(tmp, png + ".png"), check_existing=True); im.extension = "CLIP"
        t.links.new(uv.outputs[0], im.inputs[0]); return im
    def painted(name, rgb, png, metal, rough=.38):
        """Bare surface with the paint and decals of the picture png over it."""
        m = material(name, rgb, rough, metal); t = m.node_tree; b = t.nodes["Principled BSDF"]; im = art(t, png)
        mix = t.nodes.new("ShaderNodeMix"); mix.data_type = "RGBA"; mix.inputs[6].default_value = (*rgb, 1)
        t.links.new(im.outputs["Alpha"], mix.inputs[0]); t.links.new(im.outputs["Color"], mix.inputs[7]); t.links.new(mix.outputs[2], b.inputs["Base Color"])
        sh = t.nodes.new("ShaderNodeMix"); sh.inputs[2].default_value = metal; sh.inputs[3].default_value = 0
        t.links.new(im.outputs["Alpha"], sh.inputs[0]); t.links.new(sh.outputs[0], b.inputs["Metallic"]); return m
    def glazing(name, png=None):
        """Tinted clear sheet, thin enough not to bend the light, with the signs of the picture png on it."""
        m = bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree; new = t.nodes.new; b = t.nodes["Principled BSDF"]
        clear = new("ShaderNodeBsdfTransparent"); clear.inputs[0].default_value = (.62, .66, .68, 1)
        gloss = new("ShaderNodeBsdfGlossy"); gloss.inputs["Roughness"].default_value = .04
        fr = new("ShaderNodeFresnel"); fr.inputs[0].default_value = 1.35; mix = new("ShaderNodeMixShader")
        t.links.new(fr.outputs[0], mix.inputs[0]); t.links.new(clear.outputs[0], mix.inputs[1]); t.links.new(gloss.outputs[0], mix.inputs[2]); last = mix
        if png:
            im = art(t, png); b.inputs["Roughness"].default_value = .4; t.links.new(im.outputs["Color"], b.inputs["Base Color"])
            last = new("ShaderNodeMixShader"); t.links.new(im.outputs["Alpha"], last.inputs[0]); t.links.new(mix.outputs[0], last.inputs[1]); t.links.new(b.outputs[0], last.inputs[2])
        t.links.new(last.outputs[0], t.nodes["Material Output"].inputs["Surface"]); return m

    def load(path):
        bpy.ops.object.select_all(action="DESELECT"); bpy.ops.wm.stl_import(filepath=path)
        o = bpy.context.selected_objects[0]; v = np.empty(3*len(o.data.vertices)); o.data.vertices.foreach_get("co", v); return o, v.reshape(-1, 3)
    def store(o, v, at=(0, 0, 0), turned=False):
        """at: where the car's origin goes, in mm. turned: with the cab the other way."""
        if turned: v = v*(-1, -1, 1)
        o.data.vertices.foreach_set("co", (v + np.array(at)).ravel()); o.data.update(); o.scale = (U,)*3
    def straight(v):                             # the long parts lie at 45 degrees on the bed: turn them back, cab face at x=0
        r = math.sqrt(.5); return np.stack([r*(v[:, 0]-v[:, 1]) + s(L)/2, r*(v[:, 0]+v[:, 1]), v[:, 2]], 1)
    BARE, CAB = linear((.66, .67, .69)), linear((.70, .71, .72))
    GREY, DARK, STEEL, SEAT = material("chassis", (.035, .036, .04), .55), material("truck", (.06, .06, .065), .5), material("wheel", (.45, .43, .41), .35, .8), material("tray", (.42, .06, .05), .5)
    PANTO = material("pantograph", (.10, .10, .11), .5, .3)
    def part(stl, mat, fix=lambda v: v, **where):
        o, v = load(stl); store(o, fix(v), **where); o.data.materials.clear(); o.data.materials.append(mat); return o
    STL = os.path.join(ROOT, "stl")

    def faces(o, v):                             # corners, unit normals and middles of the triangles, in prototype inches
        me = o.data; idx = np.empty(3*len(me.polygons), int); me.loops.foreach_get("vertex_index", idx); p = (v[idx]/s(1)).reshape(-1, 3, 3)
        n = np.cross(p[:, 1]-p[:, 0], p[:, 2]-p[:, 0]); n /= np.maximum(np.linalg.norm(n, axis=1), 1e-12)[:, None]; return p, n, p.mean(1)
    def side_uv(p, n, m):                        # each side as seen from outside
        far = m[:, 1] > 0; uv = np.stack([np.where(far[:, None], L-p[..., 0], p[..., 0])/L, (p[..., 2]-Z0)/(Z1-Z0)], 2)
        uv[~((n[:, 1]*m[:, 1] > 0) & (np.abs(n[:, 1]) > .5) & (np.abs(m[:, 1]) > halfw(m[:, 2]) - 3.5))] = -5; return uv, far
    def which(kind, num, piece):                 # the STL for this car
        if piece == "shell": return f"m2_shell_{'bar' if num == 8657 else 'odd' if num % 2 else 'even'}.stl" if m2(kind) else "shell_no_headlight.stl" if kind in NO_TWIN else "shell.stl"
        if m2(kind): return f"m2_{piece}_{'odd' if num % 2 else 'even'}.stl" if piece == "chassis" else f"m2_{piece}_{'bar' if num == 8657 else 'odd_lav' if num % 2 else 'even'}.stl"
        return "interior_front.stl" if piece == "interior_front" else f"{piece}_{'odd_lav' if num % 2 else 'even'}.stl"
    def shell(kind, num, panto=True, light=True, **where):
        o, v = load(os.path.join(STL, which(kind, num, "shell"))); v = straight(v); v[:, 2] += s(40); p, n, m = faces(o, v); me = o.data; tag = f"{kind}{num}"
        me.materials.clear(); cab = m[:, 0] < JOINT - .3
        for k in (-1, 1): me.materials.append(painted(f"side{tag}{k}", BARE, f"side_{tag}{k:+d}", .45))
        me.materials.append(painted("front" + tag, CAB, "front_" + tag, .1))
        uv, far = side_uv(p, n, m); me.polygons.foreach_set("material_index", np.where(cab, 2, far).astype(np.int32))
        # round the cab: distance along the surface from the middle of the face, taken from y on the face and from x past the corner
        w = halfw(p[..., 2])/63; x, y = p[..., 0]/w, np.abs(p[..., 1])/w; flat = (np.abs(m[:, 1])/halfw(m[:, 2])*63 < 59)[:, None]
        way = w*np.where(flat, np.interp(y, OUT, ROUND), np.interp(x, BACK, ROUND) + np.maximum(x - BACK[-1], 0))
        front = np.stack([(HS - np.sign(p[..., 1])*way)/(2*HS), (p[..., 2]-Z0)/(Z1-Z0)], 2)
        front[(n[:, 0]*(m[:, 0]-40) + n[:, 1]*m[:, 1] <= 0) | (np.abs(n[:, 2]) > .8)] = -5
        uv[cab] = front[cab]; me.uv_layers.new(name="art").data.foreach_set("uv", uv.ravel()); store(o, v, **where)
        if light and kind in ONE_LAMP: part(os.path.join(tmp, "lamp.stl"), STEEL, **where)
        if panto and m2(kind) and num % 2 == 0: part(os.path.join(tmp, "pantograph.stl"), PANTO, **where)
        o, v = load(os.path.join(tmp, "glass.stl")); p, n, m = faces(o, v); uv, far = side_uv(p, n, m); me = o.data; me.materials.clear()
        for k in (-1, 1): me.materials.append(glazing(f"glass{tag}{k}", f"glass_{tag}{k:+d}"))
        me.polygons.foreach_set("material_index", far.astype(np.int32)); me.uv_layers.new(name="art").data.foreach_set("uv", uv.ravel()); store(o, v, **where)
    def under(num, kind="lirr", **where):        # the chassis is printed turned over
        part(os.path.join(STL, which(kind, num, "chassis")), GREY, lambda v: straight(v)*(1, -1, -1) + (0, 0, s(48)), **where)
    def truck(t=0, **where):
        part(os.path.join(STL, "truck.stl"), DARK, lambda v: v*(1, -1, -1) + (s(t), 0, 9.6), **where)
        for k in (-1, 1): part(os.path.join(tmp, "wheelset.stl"), STEEL, lambda v: v + (s(t + k*51), 0, 4.8), **where)
    def trucks(**where): truck(148.7, **where); truck(862.7, **where)
    def inside(num, apart=0, kind="lirr", **where):          # apart: gap between the halves
        part(os.path.join(STL, which(kind, num, "interior_front")), SEAT, lambda v: v + (-apart/2, 0, s(48)), **where)
        part(os.path.join(STL, which(kind, num, "interior_rear")), SEAT, lambda v: v + (HALF + apart/2, 0, s(48)), **where)
    o, v = load(os.path.join(STL, "interior_front.stl")); HALF = v[:, 0].max(); bpy.data.objects.remove(o)
    def car(kind, num, **where): shell(kind, num, **where); under(num, kind, **where); trucks(**where); inside(num, kind=kind, **where)
    def subway(car, num, x0, y0):
        """An R46 car, after shell(), under(), trucks() and inside() in the R46's docs/pictures.py."""
        LS, T46, S46 = 896.5, os.path.join(tmp, "r46"), os.path.join(R46, "stl"); at = (x0, y0, 0); ORANGE = material("orange tray", (.78, .30, .06), .5)
        def turn(v): r = math.sqrt(.5); return np.stack([r*(v[:, 0]+v[:, 1]) + s(LS)/2, r*(v[:, 1]-v[:, 0]), v[:, 2]], 1)
        o, v = load(os.path.join(S46, car + "_shell.stl")); v = turn(v); v[:, 2] += s(34); p, n, m = faces(o, v); me = o.data; me.materials.clear()
        silver = (.40, .41, .43)
        for k in (-1, 1): me.materials.append(painted(f"r46 {num}{k}", silver, f"r46/side{num}{k:+d}", .25, .42))
        if car == "A": me.materials.append(painted("r46 front", silver, "r46/front", .25, .42))
        far = m[:, 1] > 0; index = far.astype(np.int32); z = (p[..., 2]-30)/105
        uv = np.stack([np.where(far[:, None], LS-p[..., 0], p[..., 0])/LS, z], 2)
        uv[~((n[:, 1]*m[:, 1] > 0) & (np.abs(m[:, 1]) > 52) & (np.abs(m[:, 1]) < 58.75) & (np.abs(n[:, 1]) > .8))] = -5
        if car == "A":
            face = (n[:, 0] < -.3) & (m[:, 0] < 40) & (m[:, 0] > 9.75 + m[:, 1]**2/276) & (np.abs(n[:, 2]) < .6)
            index[face] = 2; uv[face] = np.stack([(70-p[..., 1])/140, z], 2)[face]
        me.polygons.foreach_set("material_index", index); me.uv_layers.new(name="art").data.foreach_set("uv", uv.ravel()); store(o, v, at=at)
        part(os.path.join(S46, "chassis.stl"), GREY, lambda v: turn(v)*(1, -1, -1) + (0, 0, s(46)), at=at)
        part(os.path.join(S46, car + "_interior.stl"), ORANGE, lambda v: turn(v) + (0, 0, s(46)), at=at); part(os.path.join(T46, f"corners_{car}.stl"), ORANGE, at=at)
        for t, way in (((LS-648)/2, 1), ((LS+648)/2, -1)):
            part(os.path.join(T46, "truck.stl"), DARK, lambda v: v*(way, way, 1) + (s(t), 0, 0), at=at)
            for k in (-1, 1): part(os.path.join(T46, "wheelset.stl"), STEEL, lambda v: v + (s(t + k*41), 0, 4.8), at=at)
    def box(mat, a, b):
        bpy.ops.mesh.primitive_cube_add(size=1); o = bpy.context.object
        o.scale = [U*(q-p) for p, q in zip(a, b)]; o.location = [U*(p+q)/2 for p, q in zip(a, b)]; o.data.materials.append(mat)
    rail, tie = material("rail", (.35, .32, .30), .35, .7), material("tie", (.10, .075, .055), .8)
    def track(x0, x1, y=0):
        for k in (-1, 1): box(rail, (x0, y+k*8.65-.4, -2), (x1, y+k*8.65+.4, 0)); box(rail, (x0, y+k*8.65-.9, -2.2), (x1, y+k*8.65+.9, -1.9))
        for i in range(int((x1-x0)/6.5)): box(tie, (x0+6.5*i+2, y-15, -4), (x0+6.5*i+4.8, y+15, -2.2))
    def floor(z):
        bpy.ops.mesh.primitive_plane_add(size=900, location=(0, 0, U*z)); bpy.context.object.data.materials.append(material("floor", (.86, .87, .88), .7))

    def flat(name, rgb):                         # a color that takes no shadow, for labels and guide lines
        m = bpy.data.materials.get(name)
        if not m:
            m = bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree; e = t.nodes.new("ShaderNodeEmission"); e.inputs[0].default_value = (*rgb, 1)
            t.links.new(e.outputs[0], t.nodes["Material Output"].inputs["Surface"])
        return m
    def label(text, x, y, eye, aim, lens, w, h, size=.03):       # x, y: where it starts in the picture, 0 to 1 from the top left; size in picture widths
        q = (Vector(aim)-Vector(eye)).to_track_quat("-Z", "Y"); wide = 36/lens*20        # it stands 20 mm before the camera, in front of everything
        c = bpy.data.curves.new("label", "FONT"); c.body = text; c.size = U*size*wide; c.align_y = "CENTER"; o = bpy.data.objects.new("label", c); bpy.context.scene.collection.objects.link(o)
        o.location = U*(Vector(eye) + q @ Vector(((x-.5)*wide, (.5-y)*wide*h/w, -20))); o.rotation_euler = q.to_euler(); c.materials.append(flat("ink", (.01, .01, .012)))
    def line(a, b, name, rgb, d=.22):
        a, b = Vector(a)*U, Vector(b)*U; bpy.ops.mesh.primitive_cylinder_add(radius=U*d/2, depth=(b-a).length, location=(a+b)/2, rotation=(b-a).to_track_quat("Z", "Y").to_euler())
        bpy.context.object.data.materials.append(flat(name, rgb))

    def shoot(name, eye, aim, lens, w, h, sun=(-.45, -.75, .75)):
        sc = bpy.context.scene; cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera = cam
        cam.location = [U*v for v in eye]; cam.rotation_euler = (Vector(aim)-Vector(eye)).to_track_quat("-Z", "Y").to_euler()
        cam.data.lens = lens; cam.data.clip_end = 2000
        for d, power, size in ((sun, 1, 14), ((sun[0]*.3, -sun[1], sun[2]*1.5), .35, 25)):       # key and fill
            l = bpy.data.lights.new("key", "AREA"); l.size = size; o = bpy.data.objects.new("key", l); sc.collection.objects.link(o)
            v = Vector(d).normalized()*32; o.location = Vector(aim)*U + v; o.rotation_euler = v.to_track_quat("Z", "Y").to_euler(); l.energy = 11000*power
        wd = bpy.data.worlds.new("w"); sc.world = wd; wd.use_nodes = True; bg = wd.node_tree.nodes["Background"]; bg.inputs[0].default_value = (.93, .96, 1, 1); bg.inputs[1].default_value = .5
        sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; pr = bpy.context.preferences.addons["cycles"].preferences
        for t in () if cpu else ("OPTIX", "CUDA", "HIP", "METAL", "ONEAPI"):
            try: pr.compute_device_type = t; pr.get_devices()
            except Exception: continue
            if any(d.type == t for d in pr.devices):
                for d in pr.devices: d.use = d.type == t
                sc.cycles.device = "GPU"; break
        sc.cycles.samples = 48 if draft else 160; sc.cycles.use_denoising = True; sc.cycles.denoising_use_gpu = not cpu; sc.cycles.transparent_max_bounces = 24
        sc.view_settings.view_transform = "Standard"; sc.view_settings.exposure = -.45        # keeps the decal colors true
        sc.render.resolution_x, sc.render.resolution_y = w, h; sc.render.resolution_percentage = 50 if draft else 100
        sc.render.image_settings.file_format = "JPEG"; sc.render.image_settings.quality = 90
        sc.render.filepath = os.path.join(os.environ.get("DRAFTS", os.getcwd()) if draft else HERE, name + ".jpg"); bpy.ops.render.render(write_still=True)

    for name in names:
        bpy.ops.object.select_all(action="SELECT"); bpy.ops.object.delete()
        if name == "train":                      # a married pair, blind end to blind end
            car("lirr", 9773); car("lirr", 9774, at=(2*s(L + 8.7) + 1, 0, 0), turned=True); track(-150, 800); floor(-4)
            shoot(name, (-165, -265, 88), (118, 0, 9), 48, 2000, 860)
        elif name == "front":
            car("lirr", 9773); track(-150, 450); floor(-4); shoot(name, (-122, -62, 58), (8, -1, 16), 70, 1400, 1100)
        elif name in ("liveries", "m2_liveries"):                      # all the decal sets, oldest at the back. Metro-North's M3As in front of the LIRR's
            kinds = ("lirr1985", "lirr1990s", "lirr01", "lirr", "mnr1984", "mnr2006", "mnr") if name == "liveries" else ("m2_1973_mta", "m2_1973_ct", "m2_1983_mta", "m2_1983_ct", "m2_2001_mta", "m2_2001_ct")
            for i, kind in enumerate(kinds): y = 26*(len(kinds) - 1) - 52*i; car(kind, SETS[kind][0], at=(0, y, 0)); track(-240, 450, y)
            floor(-4); shoot(name, (-420, -205, 150), (10, -26, 8) if name == "liveries" else (10, -14, 8), 50 if name == "liveries" else 58, 2000, 1000)
        elif name == "m2":                       # Connecticut's, rebuilt; the even car has the pantograph
            car("m2_2001_ct", 8706); car("m2_2001_ct", 8707, at=(2*s(L + 8.7) + 1, 0, 0), turned=True); track(-150, 800); floor(-4)
            shoot(name, (-150, -255, 128), (126, 0, 14), 46, 2000, 960)
        elif name == "m2_interior":              # bar car in front, coach behind
            inside(8707, kind="m2_2001_ct", at=(0, 25, 0)); inside(8657, kind="m2_1983_ct", at=(0, -25, 0)); floor(s(48)-.8); shoot(name, (80, -285, 330), (146, 0, 14), 48, 2000, 900)
        elif name == "m2_pantograph":            # how its two pieces go on; the colors are only to tell them apart
            eye, aim = (352, -104, 128), (262, 0, 60); up, top = 13, 27; shell("m2_2001_ct", 8706, panto=False)
            part(os.path.join(tmp, "deck.stl"), material("deck", (.12, .25, .45), .5), at=(0, 0, up)); part(os.path.join(tmp, "frame.stl"), material("frame", (.55, .09, .05), .5), at=(0, 0, top))
            for x in (846, 981): line((s(x), 0, 46.8), (s(x), 0, 46.1 + up), "guide", (.9, .45, .02))
            for x in (854, 910):
                for y in (-15, 15): line((s(x), s(y), 51 + up), (s(x), s(y), 50.2 + top), "guide", (.9, .45, .02))
            for text, x, y in (("head: toward the middle of the car", .10, .10), ("frame", .75, .32), ("deck", .81, .59), ("two pins", .80, .73), ("four pegs", .19, .36)): label(text, x, y, eye, aim, 62, 1600, 1200)
            shoot(name, eye, aim, 62, 1600, 1200)
        elif name == "m2_pantograph_on":
            shell("m2_2001_ct", 8706); under(8706, "m2_2001_ct"); trucks(); track(-150, 450); floor(-4); shoot(name, (372, -96, 112), (262, 0, 42), 62, 1600, 1000)
        elif name == "m2_headlight":             # on its way to the cab
            eye, aim = (-92, -58, 74), (-5, -3, 36); shell("m2_2001_ct", 8707, light=False); red = material("lamp", (.55, .09, .05), .5); floor(0)
            part(os.path.join(tmp, "lamp.stl"), red, at=(-13, 0, 0)); line((-9.5, 0, s(143)), (1, 0, s(143)), "guide", (.9, .45, .02))
            shoot(name, eye, aim, 70, 1400, 1100)
        elif name == "family":                   # with the R46 on the next track; the M3s as in 2001
            car("lirr01", 9821, at=(0, -26, 0)); car("lirr01", 9822, at=(2*s(L + 8.7) + 1, -26, 0), turned=True)
            subway("A", 6194, -48, 26); subway("B", 6195, s(896.5) - 45, 26)
            for y in (-26, 26): track(-300, 800, y)
            floor(-4); shoot(name, (-222, -185, 82), (38, 0, 13), 54, 2000, 1000)
        elif name == "exploded":
            trucks(); under(9773, at=(0, 0, 24)); inside(9773, 8, at=(0, 0, 54)); shell("lirr", 9773, at=(0, 0, 94)); floor(-.72)
            shoot(name, (-50, -530, 205), (146, 0, 62), 58, 1800, 1200)
        elif name == "interior":                 # even car behind, odd car in front
            inside(9774, at=(0, 24, 0)); inside(9773, at=(0, -24, 0)); floor(s(48)-.8); shoot(name, (60, -285, 330), (146, 0, 14), 48, 2000, 900)
        elif name == "truck":                    # and a wheelset that screws together, taken apart
            truck(at=(-6, 4, 0)); floor(-.72)
            for f, mat in (("rod", DARK), ("disks", STEEL), ("screws", STEEL)): part(os.path.join(tmp, f + ".stl"), mat, at=(31, 0, 4.8))
            shoot(name, (-66, -104, 66), (7, 0, 3), 66, 1400, 900)

if __name__ == "__main__":
    if "bpy" in sys.modules or "--" in sys.argv:
        a = sys.argv[sys.argv.index("--")+1:]; render(a[0], a[1] == "draft", a[2] == "cpu", a[3:])
    else: main()
