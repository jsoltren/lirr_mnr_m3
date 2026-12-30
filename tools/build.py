#!/usr/bin/env python3
"""Export the STLs from m3.scad and check them. Needs openscad, numpy and scipy.

    python3 tools/build.py                  # all parts, then all interference checks
    python3 tools/build.py shell truck      # only these parts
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
SCAD, OUT = os.path.join(ROOT, 'm3.scad'), os.path.join(ROOT, 'stl')
PARTS = {'assembled': 1, 'shell': 1, 'interior_front': 1, 'interior_rear_even': 1, 'interior_rear_odd_lav': 1, 'chassis_even': 1, 'chassis_odd_lav': 1, 'truck': 1, 'wheels': 6, 'wheels_hollow': 6, 'truck_metal': 1, 'wheels_metal': 4}   # and how many solids each should be
BED = 256                                                        # mm
IN = 25.4 / 87.1
SIZE = [(1002 + 4.5 + 8.7) * IN, 126 * IN + 2 * .35, 156 * IN + .7 + .35]   # the assembled car: published size plus flanges and raised trim
# name, options, whether it should come out empty. The last ones are controls: they must NOT be empty
CHECKS = ([('check_chassis', {}, True), ('check_insert', {}, True), ('check_interior', {}, True), ('check_halves', {}, True), ('check_halves', {'odd': 1}, True)]
          + [('check_lower', {'lower': z}, True) for z in ([.5, 5, 13], [1, 7, 16], [2, 9, 19], [3, 11, 22], [4, 25, 28])]    # as on the R46
          + [(c, {'odd': 1}, True) for c in ('check_chassis', 'check_insert', 'check_interior', 'check_screws')]               # the odd car: other chassis, other interior
          + [('check_lower', {'lower': z, 'odd': 1}, True) for z in ([.5, 5, 13], [1, 7, 16], [2, 9, 19], [3, 11, 22], [4, 25, 28])]
          + [('check_swing', {'swing': [a], 'gear': g, **o}, True) for g in ('printed', 'hollow', 'r46', 'metal') for a in (-12, 0, 12) for o in ({}, {'odd': 1})]
          + [('check_swing', {'swing': [a], 'gear': 'flush', 'wheel_d': 10.5, **o}, True) for a in (-12, 0, 12) for o in ({}, {'odd': 1})]                  # 36 in wheels
          + [('check_axles', {'gear': g}, True) for g in ('printed', 'hollow', 'r46', 'metal', 'flush', 'sleeve')] + [('check_axles', {'gear': 'flush', 'wheel_d': 10.5}, True), ('check_sleeve', {}, True), ('check_glue', {}, True), ('check_screws', {}, True)]
          + [('check_chassis', {'clr': -.1, 'fresh': 'chassis'}, False), ('check_interior', {'yw': 15.2, 'fresh': 'interior'}, False), ('check_swing', {'swing': [25]}, False), ('check_swing', {'swing': [12], 'gear': 'hollow', 'hub_out': 1}, False), ('check_halves', {'half_gap': .2}, False),
             ('check_axles', {'gear': 'r46', 'journal_d': 3}, False), ('check_glue', {'push': .1}, False), ('check_screws', {'head_d': 6.5}, False)])

BIG = ['shell', 'chassis_even', 'chassis_odd_lav', 'interior_even', 'interior_odd_lav']                    # slow to work out: done once, and reused by whatever needs them
NEEDS = {'shell': ['shell'], 'chassis_even': ['chassis_even'], 'chassis_odd_lav': ['chassis_odd_lav'], 'interior_even': ['interior_even'], 'interior_odd_lav': ['interior_odd_lav'], 'interior_front': ['interior_even'], 'interior_rear_even': ['interior_even'], 'interior_rear_odd_lav': ['interior_odd_lav'],
         'check_halves': BIG[3:], 'assembled': ['shell', 'chassis_even', 'interior_even'], 'check_chassis': BIG[:3],
         'check_insert': BIG[:3], 'check_interior': BIG, 'check_screws': BIG, 'check_lower': ['shell', 'interior_even', 'interior_odd_lav'], 'check_swing': BIG[:3]}
SLOTS = threading.Semaphore(max(2, (os.cpu_count() or 4) * 2 // 3))


def scad(out, defs):
    with SLOTS:
        return run_scad(out, defs)


def run_scad(out, defs):
    t = time.time()
    args = [a for k, v in defs.items() for a in ('-D', f'{k}="{v}"' if isinstance(v, str) else f'{k}={v}')]
    r = subprocess.run(['openscad', '-o', out, *args, SCAD], capture_output=True, text=True)
    return r.stderr, time.time() - t


def read_ascii(path):
    v = re.findall(r'vertex (\S+) (\S+) (\S+)', open(path).read())
    return np.array(v, float).reshape(-1, 3, 3)


def write_binary(path, tri):
    n = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
    n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-20)
    rec = np.zeros(len(tri), dtype=[('n', '<f4', 3), ('v', '<f4', (3, 3)), ('a', '<u2')])
    rec['n'], rec['v'] = n, tri
    with open(path, 'wb') as f:
        f.write(b'LIRR M3 HO'.ljust(80)); f.write(np.uint32(len(tri)).tobytes()); f.write(rec.tobytes())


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
    path = os.path.join(tmp, part + '.stl')
    log, t = scad(path, {'part': part, 'pre': tmp})
    if not os.path.exists(path) or 'WARNING' in log or 'ERROR' in log:
        return f'{part:21} FAILED\n' + '\n'.join(l for l in log.splitlines() if 'WARN' in l or 'ERR' in l)[:800], False
    tri = read_ascii(path)
    out = os.path.join(OUT, part + '.stl')
    write_binary(out, tri)
    bad, comp, vol, size = inspect(read_binary(out))           # the file as written, not what OpenSCAD said
    verdict, good = slicer_verdict(out)
    good &= bad == 0 and len(comp) == PARTS[part] and vol > 0
    if part == 'assembled':
        good &= bool(abs(size - SIZE).max() < .1)
        verdict += ', size as published' if abs(size - SIZE).max() < .1 else f', SIZE SHOULD BE {np.round(SIZE, 1)}'
    else:
        good &= bool(size.max() < BED)
    msg = f'{part:21} {"ok " if good else "BAD"} {len(tri):6} faces, {bad} bad edges, {len(comp)} solid(s), {vol/1000:.1f} cm3, {" x ".join("%.1f" % x for x in size)} mm, {verdict}, {t:.0f} s'
    if len(comp) != PARTS[part]:
        msg += ''.join(f'\n     {c}' for c in sorted(comp)[:12])
    return msg, good


def check(c, tmp, i):
    name, defs, want_empty = c
    path = os.path.join(tmp, f'c{i}.stl')
    log, t = scad(path, {'part': name, 'pre': tmp, **defs})
    empty = 'top level object is empty' in log
    good = empty == want_empty and (empty or os.path.exists(path)) and 'WARNING' not in log and 'ERROR' not in log and 'Can\'t' not in log
    what = 'empty' if empty else 'touching'
    if not empty and os.path.exists(path):
        tri = read_ascii(path); p = tri.reshape(-1, 3)
        what += f' {p.min(0).round(1).tolist()} to {p.max(0).round(1).tolist()}, {inspect(tri)[2]:.2f} mm3'
    return f'{name:15} {str(defs):36} {"ok " if good else "BAD"} {what}{"" if want_empty else "  (control: should touch)"}, {t:.0f} s', good


def main():
    names = [a for a in sys.argv[1:] if not a.startswith('-')]
    only = '--checks' in sys.argv
    os.makedirs(OUT, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp, ThreadPoolExecutor(max(2, (os.cpu_count() or 4) * 2 // 3)) as ex:
        saved = {n: ex.submit(scad, os.path.join(tmp, n + '.nef3'), {'part': 'save_' + n})
                 for n in (BIG if only or not names or 'assembled' in names else [n for n in BIG if any(n in NEEDS.get(p, []) for p in names)])}

        def ready(f, c, *a):                                   # the small parts and checks need not wait for the big parts
            name = c if isinstance(c, str) else c[0]
            return ex2.submit(lambda: ([saved[n].result() for n in NEEDS.get(name, [])], f(c, tmp, *a))[1])
        ex2 = ThreadPoolExecutor(64)                           # these mostly wait; the number that run at once is limited in scad()
        jobs = [] if only else [ready(build, p) for p in (names or PARTS)]
        if only or not names:
            jobs += [ready(check, c, i) for i, c in enumerate(CHECKS)]
        ok = True
        for j in as_completed(jobs):
            msg, good = j.result(); print(msg, flush=True); ok &= good
    for p in ('wheels', 'wheels_hollow'):
        if not only and (not names or p in names):
            msg, good = same_tread(p); print(msg); ok &= good
    print('ALL OK' if ok else 'SOMETHING IS WRONG')
    sys.exit(0 if ok else 1)


main()
