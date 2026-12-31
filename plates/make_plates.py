#!/usr/bin/env python3
"""Writes the Bambu Studio projects: one X1C plate per car, everything for a car on its plate.

    python3 plates/make_plates.py [M3 | M2 | both [round | none] [settings.3mf]]

Writes M3_plates.3mf and M2_plates.3mf in this folder, with the shells that have the modern headlights: the LIRR's on the M3,
Metro-North's on the M2. round (M3 only) or none: with the other shells, as M3_round_plates.3mf and so on. settings.3mf: a project saved by Bambu Studio for the X1C, 0.4
nozzle, "0.12mm Fine" and Bambu PLA Basic, to take the printer, filament and process settings from; normally the project
being replaced. Needs numpy. It stops if two parts, or a part and the edge, come too close.
RESEARCH.md, "One plate per car", has the reasons for the numbers. The file format part is the R46 project's make_plate.py.
"""
import json, struct, sys, zipfile
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
STL = HERE.parent / 'stl'
BED = 256
STRIDE = BED * 1.2                          # Bambu Studio's distance from one plate to the next; two plates to a row, rows go down
CORNER = (0, 0, 18, 28)                     # the X1C cannot print here
LINES = (18, 0, 240.5, 14.4)                # its start code draws purge and calibration lines here
EDGE = 1.5                                  # parts keep this far from the edge. Brims do not: the slicer cuts them off there

BRIM = dict(brim_width=5)
OUTER = dict(BRIM, brim_type='outer_only')
NONE = dict(brim_type='no_brim')
SHELL = dict(BRIM, brim_type='outer_and_inner', enable_support=1, support_type='tree(manual)',     # manual: only under the enforcers
             support_on_build_plate_only=1, wall_loops=3)

# Where the parts go: degrees counterclockwise from the way the STL lies, and the middle of the outline on the bed.
# The four long parts lie at 37 degrees, falling to the right. The chassis runs over the purge lines at the front right:
# its underside here is the floor, which the interior covers. Nothing else may touch them.
PLACES = {
    'shell':          (8,    [(128.05, 152.85)]),
    'chassis':        (188,  [(125.05, 99.8)]),
    'interior front': (-37,  [(168.9, 178.4)]),
    'interior rear':  (-37,  [(84.2, 75.4)]),
    'truck':          (0,    [(234, 243), (234, 222)]),
    'wheels':         (0,    [(240, 197), (196, 240)]),
    'axle':           (0,    [(206, 217), (191, 217), (206, 202), (220, 203)]),
    'pantograph deck':  (150, [(26.4, 34)]),
    'pantograph frame': (165, [(36, 45.5)]),
}

# The parts of the shell's ceiling, (from, to) along the car from the middle of the bed's diagonal: high ones, and low ones at the
# cab and the doors. A single line of supports, WIDE to each side, goes along the middle of each and stops SHORT mm from its ends:
# with 2 or more, lines beside the steps bridge the full width.
HIGH, LOW = (27.9, 30), (25.7, 27.8)                    # heights of the strips
CEILING = [(-143.34, -131.52, LOW), (-131.52, -93.47, HIGH), (-93.47, -56.14, LOW), (-56.14, 59.05, HIGH), (59.05, 96.38, LOW), (96.38, 144.8, HIGH)]
WIDE, SHORT = 3, 1.2
# The four screw blocks in the doorways, which stick out from the walls: along the car, across it, height
BLOCKS = [((u - 2.6, u + 2.6), y, (1.6, 3.4)) for u in (-74.81, 77.71) for y in ((-15.5, -10), (10, 15.5))]

PROJECTS = {
    'M3': [('M3 even car', 'shell', 'chassis_even', 'interior_front', 'interior_rear_even'),
           ('M3 odd car', 'shell', 'chassis_odd_lav', 'interior_front', 'interior_rear_odd_lav')],
    'M2': [('M2 even car', 'm2_shell_even', 'm2_chassis_even', 'm2_interior_front_even', 'm2_interior_rear_even'),
           ('M2 odd car', 'm2_shell_odd', 'm2_chassis_odd', 'm2_interior_front_odd_lav', 'm2_interior_rear_odd_lav'),
           ('M2 bar car', 'm2_shell_bar', 'm2_chassis_odd', 'm2_interior_front_bar', 'm2_interior_rear_bar')],
}

def load(name):
    b = (STL / f'{name}.stl').read_bytes()
    n, = struct.unpack('<I', b[80:84])
    t = np.frombuffer(b[84:], np.dtype([('n', '<3f4'), ('v', '<9f4'), ('a', '<u2')]), n)['v'].reshape(-1, 3)
    v, i = np.unique(t, axis=0, return_inverse=True)
    return v.astype(float), i.reshape(-1, 3)

def pieces(v, f):
    """Splits a mesh into its connected pieces."""
    p = np.arange(len(v))
    while True:
        q = p.copy()
        m = p[f].min(1)
        for k in range(3): np.minimum.at(q, f[:, k], m)
        q = q[q]
        if (q == p).all(): break
        p = q
    for r in np.unique(p):
        g = f[p[f[:, 0]] == r]
        u, i = np.unique(g, return_inverse=True)
        yield v[u], i.reshape(-1, 3)

def join(ms):
    v, f, n = [], [], 0
    for a, b in ms: v.append(a); f.append(b + n); n += len(a)
    return np.vstack(v), np.vstack(f)

def turn(v, deg):
    t = np.radians(deg)
    return v @ np.array([[np.cos(t), np.sin(t), 0], [-np.sin(t), np.cos(t), 0], [0, 0, 1]])

def supports():
    """Support enforcers, lying as the STLs do: the car runs from the back left to the front right."""
    f = np.array([(0, 2, 1), (1, 2, 3), (4, 5, 6), (5, 7, 6), (0, 1, 4), (1, 5, 4), (2, 6, 3), (3, 6, 7), (0, 4, 2), (2, 4, 6), (1, 3, 5), (3, 7, 5)])
    boxes = [((a + SHORT, b - SHORT), (-WIDE, WIDE), z) for a, b, z in CEILING] + BLOCKS
    return join([(turn(np.array([(a, b, c) for c in z for b in y for a in x], float), -45), f) for x, y, z in boxes])

def parts(shell, chassis, front, rear):
    """name, mesh, settings, support enforcer"""
    wheels = list(pieces(*load('wheels_hollow')))
    tall = [m for m in wheels if np.ptp(m[0][:, 2]) > 8]
    flat = [m for m in wheels if np.ptp(m[0][:, 2]) <= 8]
    assert len(tall) == 2 and len(flat) == 4, (len(tall), len(flat))
    out = [('shell', load(shell), SHELL, supports()), ('chassis', load(chassis), OUTER, None),
           ('interior front', load(front), OUTER, None), ('interior rear', load(rear), OUTER, None),
           ('truck', load('truck'), NONE, None), ('wheels', join(flat), NONE, None), ('axle', tall[0], OUTER, None)]
    if shell.startswith('m2_shell_even'):
        frame, deck = sorted(pieces(*load('m2_pantograph')), key=lambda m: np.ptp(m[0][:, 2]))
        out += [('pantograph deck', deck, NONE, None), ('pantograph frame', frame, NONE, None)]
    return out

# --- checks: how far apart the parts are
def hull(p):
    p = np.unique(p.round(3), axis=0)
    def half(q):
        h = []
        for a in q:
            while len(h) > 1 and (h[-1][0]-h[-2][0])*(a[1]-h[-2][1]) <= (h[-1][1]-h[-2][1])*(a[0]-h[-2][0]): h.pop()
            h.append(a)
        return h[:-1]
    return np.array(half(p) + half(p[::-1]))

def gap(a, b):
    """Distance between two convex outlines along the best of their sides' directions; never more than the real one."""
    best = -1e9
    for p, q in ((a, b), (b, a)):
        e = np.roll(p, -1, 0) - p
        e = e[np.hypot(*e.T) > 1e-6]
        n = np.stack([e[:, 1], -e[:, 0]], 1) / np.hypot(*e.T)[:, None]
        best = max(best, ((q @ n.T).min(0) - (p @ n.T).max(0)).max())
    return best

def slices(v, f, step=.4):
    """Convex outline of each layer."""
    t = v[f]; out = []
    for z in np.arange(.1, v[:, 2].max(), step):
        s = []
        for i in range(3):
            a, b = t[:, i], t[:, (i + 1) % 3]
            m = (a[:, 2] < z) != (b[:, 2] < z)
            a, b = a[m], b[m]
            s.append((a + ((z - a[:, 2]) / (b[:, 2] - a[:, 2]))[:, None] * (b - a))[:, :2])
        out.append(hull(np.vstack(s)))
    return out

def check(placed):
    box = lambda r: np.array([(r[0], r[1]), (r[2], r[1]), (r[2], r[3]), (r[0], r[3])], float)
    room = 1e9
    for i, (n, brim, ls) in enumerate(placed):
        everything = np.vstack(ls)
        side = min(everything.min(), BED - everything.max())
        assert side >= EDGE - .01, (n, 'is too near the edge', side)
        assert gap(hull(everything), box(CORNER)) > 1, (n, 'is in the corner that cannot be printed')
        assert n == 'chassis' or gap(ls[0], box(LINES)) > 1, (n, 'is on the purge lines')
        for m, brim2, ms in placed[:i]:
            assert min(gap(a, b) for a, b in zip(ls, ms)) > 1.4, (n, 'touches', m)
            g = gap(ls[0], ms[0]) - brim - brim2
            assert g > .4, (n, m, 'brims meet', g)
            room = min(room, g)
    return room

# --- the project file
U = '-61cb-4c03-9d28-80fed5dfa1dc'
MATRIX = '      <metadata key="matrix" value="1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1"/>\n    </part>\n'

def mesh(i, v, f):
    return (f'<object id="{i}" p:UUID="{i:08x}{U}" type="model"><mesh><vertices>' +
            ''.join('<vertex x="%.7g" y="%.7g" z="%.7g"/>' % tuple(p) for p in v) + '</vertices><triangles>' +
            ''.join('<triangle v1="%d" v2="%d" v3="%d"/>' % tuple(t) for t in f) + '</triangles></mesh></object>\n')

def write(cars, title, settings, out):
    assert len(cars) <= 4, 'more than four plates go three to a row'
    objs, build, conf, plates = [], [], [], []
    new = iter(range(1, 1000)).__next__
    ident = 100
    for k, (car, *stls) in enumerate(cars):
        inst, placed = [], []
        for part, (v, f), cfg, enf in parts(*stls):
            name = f'{car}, {part}'
            deg, where = PLACES[part]
            v = turn(v, deg)
            lo, hi = v.min(0), v.max(0)
            mid = (lo + hi) / 2                              # centered, as Bambu Studio keeps them
            ids = [new()]
            xml = mesh(ids[0], v - mid, f)
            if enf:
                ids.append(new())
                xml += mesh(ids[1], turn(enf[0], deg) - mid, enf[1])
            obj = new()
            objs.append((ids, obj, name, xml))
            conf.append(f'  <object id="{obj}">\n    <metadata key="name" value="{name}"/>\n    <metadata key="extruder" value="1"/>\n' +
                ''.join(f'    <metadata key="{a}" value="{b}"/>\n' for a, b in cfg.items()) +
                ''.join(f'    <part id="{i}" subtype="{t}">\n      <metadata key="name" value="{n}"/>\n' + MATRIX
                        for i, t, n in zip(ids, ('normal_part', 'support_enforcer'), (name, 'where to support'))) + '  </object>\n')
            ls = slices(v - (mid[0], mid[1], lo[2]), f)
            for n, (x, y) in enumerate(where):
                placed.append((part, cfg.get('brim_width', 0), [s + (x, y) for s in ls]))
                ident += 1
                build.append(f'  <item objectid="{obj}" p:UUID="{ident:08x}-b1ec-4553-aec9-835e5b724bb4" '
                             f'transform="1 0 0 0 1 0 0 0 1 {x + k % 2 * STRIDE:.7g} {y - k // 2 * STRIDE:.7g} {(hi[2] - lo[2]) / 2:.7g}" printable="1"/>\n')
                inst.append(f'    <model_instance>\n      <metadata key="object_id" value="{obj}"/>\n'
                            f'      <metadata key="instance_id" value="{n}"/>\n      <metadata key="identify_id" value="{ident}"/>\n    </model_instance>\n')
        print(f'{car}: {len(placed)} pieces, at least {check(placed):.1f} mm between brims')
        plates.append(f'  <plate>\n    <metadata key="plater_id" value="{k + 1}"/>\n    <metadata key="plater_name" value="{car}"/>\n'
                      '    <metadata key="locked" value="false"/>\n' + ''.join(inst) + '  </plate>\n')

    ns = ('unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" '
          'xmlns:BambuStudio="http://schemas.bambulab.com/package/2021" '
          'xmlns:p="http://schemas.microsoft.com/3dmanufacturing/production/2015/06" requiredextensions="p"')
    head = '<?xml version="1.0" encoding="UTF-8"?>\n'
    s = json.loads(zipfile.ZipFile(settings).read('Metadata/project_settings.config'))
    s.update(wall_generator='arachne', enable_support='0', support_critical_regions_only='0',
             support_on_build_plate_only='0', curr_bed_type='High Temp Plate',      # as we set up the Garolite plate
             hot_plate_temp=['65'], hot_plate_temp_initial_layer=['65'],
             different_settings_to_system=['wall_generator', 'hot_plate_temp;hot_plate_temp_initial_layer', ''])
    app = s['version']

    with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
        z.writestr('[Content_Types].xml', head + '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">\n'
            ' <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>\n'
            ' <Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/>\n</Types>')
        z.writestr('_rels/.rels', head + '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">\n'
            ' <Relationship Target="/3D/3dmodel.model" Id="rel-1" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/>\n</Relationships>')
        z.writestr('3D/_rels/3dmodel.model.rels', head + '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">\n' +
            ''.join(f' <Relationship Target="/3D/Objects/object_{o}.model" Id="rel-{o}" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/>\n'
                    for _, o, _, _ in objs) + '</Relationships>')
        for ids, obj, name, x in objs:
            z.writestr(f'3D/Objects/object_{obj}.model', f'{head}<model {ns}>\n <metadata name="BambuStudio:3mfVersion">1</metadata>\n'
                       f' <resources>\n{x} </resources>\n <build/>\n</model>')
        z.writestr('3D/3dmodel.model', f'{head}<model {ns}>\n <metadata name="Application">BambuStudio-{app}</metadata>\n'
            f' <metadata name="BambuStudio:3mfVersion">1</metadata>\n <metadata name="Title">{title}</metadata>\n <resources>\n' +
            ''.join(f'  <object id="{o}" p:UUID="{o:08x}{U}" type="model">\n   <components>\n' +
                    ''.join(f'    <component p:path="/3D/Objects/object_{o}.model" objectid="{p}" '
                            f'p:UUID="{p:08x}-b206-40ff-9872-83e8017abed1" transform="1 0 0 0 1 0 0 0 1 0 0 0"/>\n' for p in ids) +
                    '   </components>\n  </object>\n' for ids, o, _, _ in objs) +
            ' </resources>\n <build p:UUID="2c7c17d8-22b5-4d84-8835-1976022ea369">\n' + ''.join(build) + ' </build>\n</model>')
        z.writestr('Metadata/project_settings.config', json.dumps(s, indent=4))
        z.writestr('Metadata/model_settings.config', head + '<config>\n' + ''.join(conf) + ''.join(plates) + '</config>\n')
    print(out, Path(out).stat().st_size)

if __name__ == '__main__':
    args = sys.argv[1:]
    which = args.pop(0) if args else 'both'
    light = args.pop(0) if args and args[0] in ('round', 'none') else ''
    if which not in (*PROJECTS, 'both') or len(args) > 1 or light == 'round' and which != 'M3': sys.exit(__doc__)
    for p in PROJECTS if which == 'both' else [which]:
        cars = [(n, shell + (f"_{'no' if light == 'none' else light}_headlight" if light else ''), *rest) for n, shell, *rest in PROJECTS[p]]
        usual = HERE / f'{p}_plates.3mf'
        write(cars, f'{p}, HO scale', args[0] if args else usual, HERE / f'{p}_{light}_plates.3mf' if light else usual)
