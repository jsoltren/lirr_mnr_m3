#!/usr/bin/env python3
"""Export the STLs from m3.scad and m2.scad and check them. Needs openscad, numpy and scipy.

    python3 tools/build.py                  # all parts, then all interference checks
    python3 tools/build.py --m3             # only the M3, or --m2 for only the M2
    python3 tools/build.py shell m2_shell_bar # only these parts
    python3 tools/build.py --checks         # only the interference checks

Everything runs in parallel. STLs are written as binary, in stl/.
"""
import os, re, shutil, subprocess, sys, tempfile, threading, time
from concurrent.futures import ThreadPoolExecutor, as_completed
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.spatial import cKDTree

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
OUT = os.path.join(ROOT, 'stl')
# What there is to build: a source file and its options. The M2 is three cars, each with its own shell and interior
MODELS = {'m3': ('m3.scad', {}), 'm3_round': ('m3.scad', {'light': 'round'}), 'm3_plain': ('m3.scad', {'light': 'none'}), 'm2_even': ('m2.scad', {'car': 'even'}), 'm2_odd': ('m2.scad', {'car': 'odd'}), 'm2_bar': ('m2.scad', {'car': 'bar'})}
# STL: model, part in its source, and how many solids it should be
PARTS = {p: ('m3', p, n) for p, n in {'assembled': 1, 'shell': 1, 'interior_front': 1, 'interior_rear_even': 1, 'interior_rear_odd_lav': 1, 'chassis_even': 1, 'chassis_odd_lav': 1, 'truck': 1, 'wheels': 6, 'wheels_hollow': 6, 'truck_metal': 1, 'wheels_metal': 4}.items()}
PARTS |= {'shell_round_headlight': ('m3_round', 'shell', 1), 'shell_no_headlight': ('m3_plain', 'shell', 1)}             # Metro-North's; cars as delivered
for c, lav in ('even', ''), ('odd', '_lav'), ('bar', ''):
    MODELS[f'm2_{c}_plain'] = ('m2.scad', {'car': c, 'light': 'none'})
    PARTS |= {f'm2_shell_{c}': ('m2_' + c, 'shell', 1), f'm2_shell_{c}_no_headlight': (f'm2_{c}_plain', 'shell', 1), f'm2_interior_front_{c}{lav}': ('m2_' + c, 'interior_front', 1), f'm2_interior_rear_{c}{lav}': ('m2_' + c, 'interior_rear_even', 1)}
PARTS |= {'m2_chassis_even': ('m2_even', 'chassis_even', 1), 'm2_chassis_odd': ('m2_odd', 'chassis_even', 1), 'm2_pantograph': ('m2_even', 'pantograph', 2),
          'm2_assembled_even': ('m2_even', 'assembled', 1), 'm2_assembled_bar': ('m2_bar', 'assembled', 1)}
BED = 256                                                        # mm
IN = 25.4 / 87.1
SIZE = {'m3': [(1002 + 4.5 + 8.7) * IN, 126 * IN + 2 * .35, 156 * IN + .7 + .35],   # the assembled car: published size plus flanges and raised trim
        'm2': [(1002 + 4.5 + 8.7) * IN, 126 * IN + 2 * .35, 177 * IN + .7 + .25]}   # 14' 9" over the housing on the roof
LOWER = [.5, 5, 13], [1, 7, 16], [2, 9, 19], [3, 11, 22], [4, 25, 28]             # as on the R46
# model, name, options, whether it should come out empty. The last ones are controls: they must NOT be empty
CHECKS_M3 = ([('check_chassis', {}, True), ('check_insert', {}, True), ('check_interior', {}, True), ('check_halves', {}, True), ('check_halves', {'odd': 1}, True)]
          + [('check_lower', {'lower': z}, True) for z in LOWER]
          + [(c, {'odd': 1}, True) for c in ('check_chassis', 'check_insert', 'check_interior', 'check_screws')]               # the odd car: other chassis, other interior
          + [('check_lower', {'lower': z, 'odd': 1}, True) for z in LOWER]
          + [('check_swing', {'swing': [a], 'gear': g, **o}, True) for g in ('printed', 'hollow', 'r46', 'metal') for a in (-12, 0, 12) for o in ({}, {'odd': 1})]
          + [('check_swing', {'swing': [a], 'gear': 'flush', 'wheel_d': 10.5, **o}, True) for a in (-12, 0, 12) for o in ({}, {'odd': 1})]                  # 36 in wheels
          + [('check_axles', {'gear': g}, True) for g in ('printed', 'hollow', 'r46', 'metal', 'flush', 'sleeve')] + [('check_axles', {'gear': 'flush', 'wheel_d': 10.5}, True), ('check_sleeve', {}, True), ('check_glue', {}, True), ('check_screws', {}, True)]
          + [('check_chassis', {'clr': -.1, 'fresh': 'chassis'}, False), ('check_interior', {'yw': 15.2, 'fresh': 'interior'}, False), ('check_swing', {'swing': [25]}, False), ('check_swing', {'swing': [12], 'gear': 'hollow', 'hub_out': 1}, False), ('check_halves', {'half_gap': .2}, False),
             ('check_axles', {'gear': 'r46', 'journal_d': 3}, False), ('check_glue', {'push': .1}, False), ('check_screws', {'head_d': 6.5}, False)])

# The M2: every car's parts together and on their way in; the trucks under both kinds of chassis; pantograph on the shell
CHECKS_M2 = {c: [(n, {}, True) for n in ('check_chassis', 'check_insert', 'check_interior', 'check_halves', 'check_screws')] + [('check_lower', {'lower': z}, True) for z in LOWER] for c in ('m2_even', 'm2_odd', 'm2_bar')}
for c in 'm2_even', 'm2_odd':
    CHECKS_M2[c] += ([('check_swing', {'swing': [a], 'gear': g}, True) for g in ('printed', 'hollow', 'r46', 'metal') for a in (-12, 0, 12)]
                     + [('check_swing', {'swing': [a], 'gear': 'flush', 'wheel_d': 10.5}, True) for a in (-12, 0, 12)])
CHECKS_M2['m2_even'] += [('check_extras', {}, True), ('check_chassis', {'clr': -.1, 'fresh': 'chassis'}, False), ('check_extras', {'push': .2}, False)]
CHECKS_M2['m2_bar'] += [('check_interior', {'yw': 15.2, 'fresh': 'interior'}, False)]
CHECKS = [('m3', *c) for c in CHECKS_M3] + [(m, *c) for m, l in CHECKS_M2.items() for c in l]

BIG = ['shell', 'chassis_even', 'chassis_odd_lav', 'interior_even', 'interior_odd_lav']                    # slow to work out: done once, and reused by whatever needs them
NEEDS = {'shell': ['shell'], 'chassis_even': ['chassis_even'], 'chassis_odd_lav': ['chassis_odd_lav'], 'interior_even': ['interior_even'], 'interior_odd_lav': ['interior_odd_lav'], 'interior_front': ['interior_even'], 'interior_rear_even': ['interior_even'], 'interior_rear_odd_lav': ['interior_odd_lav'],
         'check_halves': BIG[3:], 'assembled': ['shell', 'chassis_even', 'interior_even'], 'check_chassis': BIG[:3],
         'check_insert': BIG[:3], 'check_interior': BIG, 'check_screws': BIG, 'check_lower': ['shell', 'interior_even', 'interior_odd_lav'], 'check_swing': BIG[:3], 'check_extras': ['shell']}
BIG_M2 = ['shell', 'chassis_even', 'interior_even']                    # its odd cars are models of their own
SLOTS = threading.Semaphore(max(2, (os.cpu_count() or 4) * 2 // 3))


def scad(model, out, defs):
    with SLOTS:
        return run_scad(model, out, defs)


def run_scad(model, out, defs):
    t = time.time()
    src, own = MODELS[model]
    args = [a for k, v in {**own, **defs}.items() for a in ('-D', f'{k}="{v}"' if isinstance(v, str) else f'{k}={v}')]
    r = subprocess.run(['openscad', '-o', out, *args, os.path.join(ROOT, src)], capture_output=True, text=True)
    return r.stderr, time.time() - t


def read_ascii(path):
    v = re.findall(r'vertex (\S+) (\S+) (\S+)', open(path).read())
    return np.array(v, float).reshape(-1, 3, 3)


def write_binary(path, tri, title):
    n = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
    n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-20)
    rec = np.zeros(len(tri), dtype=[('n', '<f4', 3), ('v', '<f4', (3, 3)), ('a', '<u2')])
    rec['n'], rec['v'] = n, tri
    with open(path, 'wb') as f:
        f.write(title.ljust(80)); f.write(np.uint32(len(tri)).tobytes()); f.write(rec.tobytes())


def read_binary(path):
    b = open(path, 'rb').read()
    return np.frombuffer(b[84:], dtype=[('n', '<f4', 3), ('v', '<f4', (3, 3)), ('a', '<u2')])['v'].astype(float)


def slicer_verdict(path):
    """A second opinion on the finished file, if PrusaSlicer is installed."""
    if not shutil.which('prusa-slicer'):
        return 'no slicer', True
    log = subprocess.run(['prusa-slicer', '--info', path], capture_output=True, text=True).stdout
    good = 'manifold = yes' in log and not re.search(r'(open_edges|facets_reversed|backwards_edges|degenerate_facets|edges_fixed|facets_removed) = [1-9]', log)
    return 'slicer: manifold' if good else 'slicer: ' + ' '.join(l.strip() for l in log.splitlines() if 'manifold' in l or 'edges' in l or 'facets' in l), good


def same_tread(part):
    """Every corner of the R46's tread and flange must lie on this wheel, if that project is next to this one. Hub and axle differ."""
    other = os.path.join(ROOT, '..', 'r46', 'stl', 'wheels.stl')
    if not os.path.exists(other):
        return 'tread = R46 tread: not checked, no ../r46', True
    a, b = [np.unique(np.round(read_binary(f).reshape(-1, 3), 4), axis=0) for f in (os.path.join(OUT, part + '.stl'), other)]
    a, b = [p[(np.hypot(p[:, 0], p[:, 1]) < 5.6) & (np.hypot(p[:, 0], p[:, 1]) > 4.75)] for p in (a, b)]      # the wheel at the origin, its rim only
    d = cKDTree(a).query(b)[0].max()
    good = len(b) > 100 and d < .002
    return f'{part}: tread = R46 tread   {"ok " if good else "BAD"} {len(b)} corners within {d:.4f} mm', good


def inspect(tri):
    """Open or non-manifold edges, solids, volume, size."""
    pts, ix = np.unique(np.round(tri.reshape(-1, 3), 5), axis=0, return_inverse=True)
    f = ix.reshape(-1, 3)
    f = f[(f[:, 0] != f[:, 1]) & (f[:, 1] != f[:, 2]) & (f[:, 2] != f[:, 0])]
    ed = np.concatenate([f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]])
    _, cnt = np.unique(ed[:, 0].astype(np.int64) * len(pts) + ed[:, 1], return_counts=True)     # directed: each once
    und = np.sort(ed, axis=1)
    _, c2 = np.unique(und[:, 0].astype(np.int64) * len(pts) + und[:, 1], return_counts=True)    # undirected: each twice
    bad = int((c2 != 2).sum() + (cnt != 1).sum())
    ncomp, lab = connected_components(coo_matrix((np.ones(len(ed)), (ed[:, 0], ed[:, 1])), shape=(len(pts),) * 2), directed=False)
    p = pts[f]
    vol = np.einsum('ij,ij->i', p[:, 0], np.cross(p[:, 1], p[:, 2])) / 6
    comp = [(round(float(vol[lab[f[:, 0]] == c].sum()), 2), pts[lab == c].min(0).round(1).tolist(), pts[lab == c].max(0).round(1).tolist()) for c in range(ncomp)]
    return bad, comp, vol.sum(), np.ptp(pts, axis=0)


def build(part, tmp):
    model, name, solids = PARTS[part]
    path = os.path.join(tmp, part + '.stl')
    log, t = scad(model, path, {'part': name, 'pre': os.path.join(tmp, model)})
    if not os.path.exists(path) or 'WARNING' in log or 'ERROR' in log:
        return f'{part:25} FAILED\n' + '\n'.join(l for l in log.splitlines() if 'WARN' in l or 'ERR' in l)[:800], False
    tri = read_ascii(path)
    out = os.path.join(OUT, part + '.stl')
    write_binary(out, tri, b'LIRR M3 HO' if model == 'm3' else b'New Haven Line M2 HO')
    bad, comp, vol, size = inspect(read_binary(out))           # the file as written, not what OpenSCAD said
    verdict, good = slicer_verdict(out)
    good &= bad == 0 and len(comp) == solids and vol > 0
    if name == 'assembled':
        want = SIZE[model[:2]]
        good &= bool(abs(size - want).max() < .1)
        verdict += ', size as published' if abs(size - want).max() < .1 else f', SIZE SHOULD BE {np.round(want, 1)}'
    else:
        good &= bool(size.max() < BED)
    msg = f'{part:25} {"ok " if good else "BAD"} {len(tri):6} faces, {bad} bad edges, {len(comp)} solid(s), {vol/1000:.1f} cm3, {" x ".join("%.1f" % x for x in size)} mm, {verdict}, {t:.0f} s'
    if len(comp) != solids:
        msg += ''.join(f'\n     {c}' for c in sorted(comp)[:12])
    return msg, good


def check(c, tmp, i):
    model, name, defs, want_empty = c
    path = os.path.join(tmp, f'c{i}.stl')
    log, t = scad(model, path, {'part': name, 'pre': os.path.join(tmp, model), **defs})
    empty = 'top level object is empty' in log
    good = empty == want_empty and (empty or os.path.exists(path)) and 'WARNING' not in log and 'ERROR' not in log and 'Can\'t' not in log
    what = 'empty' if empty else 'touching'
    if not empty and os.path.exists(path):
        tri = read_ascii(path); p = tri.reshape(-1, 3)
        what += f' {p.min(0).round(1).tolist()} to {p.max(0).round(1).tolist()}, {inspect(tri)[2]:.2f} mm3'
    return f'{model:7} {name:15} {str(defs):36} {"ok " if good else "BAD"} {what}{"" if want_empty else "  (control: should touch)"}, {t:.0f} s', good


def main():
    names = [a for a in sys.argv[1:] if not a.startswith('-')]
    flags = {a for a in sys.argv[1:] if a.startswith('-')}
    if flags - {'--checks', '--m2', '--m3'} or set(names) - set(PARTS):
        sys.exit(__doc__ + '\nParts: ' + ' '.join(PARTS))
    only = '--checks' in flags
    wanted = {f[2:] for f in flags & {'--m2', '--m3'}} or {'m2', 'm3'}
    parts = names or [p for p, (m, _, _) in PARTS.items() if m[:2] in wanted]
    checks = [] if names and not only else [c for c in CHECKS if c[0][:2] in wanted]
    os.makedirs(OUT, exist_ok=True)

    def needs(model, name):                                    # which of the big parts it uses
        n = NEEDS.get(name, [])
        return n if model == 'm3' else [x for x in BIG_M2 if x in n]
    todo = {(m, n) for m, name in [c[:2] for c in checks] + ([] if only else [PARTS[p][:2] for p in parts]) for n in needs(m, name)}
    with tempfile.TemporaryDirectory() as tmp, ThreadPoolExecutor(max(2, (os.cpu_count() or 4) * 2 // 3)) as ex:
        for m in MODELS:
            os.mkdir(os.path.join(tmp, m))
        saved = {(m, n): ex.submit(scad, m, os.path.join(tmp, m, n + '.nef3'), {'part': 'save_' + n}) for m, n in sorted(todo, key=lambda t: t[1] != 'shell')}   # the shells take longest

        def ready(f, c, *a):                                   # the small parts and checks need not wait for the big parts
            model, name = PARTS[c][:2] if isinstance(c, str) else c[:2]
            return ex2.submit(lambda: ([saved[model, n].result() for n in needs(model, name)], f(c, tmp, *a))[1])
        ex2 = ThreadPoolExecutor(64)                           # these mostly wait; the number that run at once is limited in scad()
        jobs = [] if only else [ready(build, p) for p in parts]
        jobs += [ready(check, c, i) for i, c in enumerate(checks)]
        ok = True
        for j in as_completed(jobs):
            msg, good = j.result(); print(msg, flush=True); ok &= good
    for p in ('wheels', 'wheels_hollow'):
        if not only and p in parts:
            msg, good = same_tread(p); print(msg); ok &= good
    print('ALL OK' if ok else 'SOMETHING IS WRONG')
    sys.exit(0 if ok else 1)


main()
