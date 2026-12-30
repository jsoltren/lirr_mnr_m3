#!/usr/bin/env python3
"""Labelled drawings of the chassis and truck, drawn from the exported STLs.

    python3 docs/chassis_labels.py      # needs numpy and pycairo; writes docs/chassis_labels.pdf

Positions are prototype inches from the cab face, as in equipment() and truck_gear() in m3.scad. The drawing functions are those of the R46 project.
"""
import os
import cairo
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
STL = os.path.join(HERE, '..', 'stl')
MM = 25.4 / 87.1                    # mm per prototype inch
L, Z_FLOOR, Z_PIV = 1002, 48, 9.6 / MM
PW, PH = 792, 612                   # Letter landscape, points

SEEN, LIKELY, UNKNOWN, MODEL = 'seen', 'likely', 'unknown', 'model'
COLOR = {SEEN: (.05, .42, .25), LIKELY: (.72, .40, .0), UNKNOWN: (.35, .35, .40), MODEL: (.15, .30, .62)}
MEANING = {SEEN: 'Identified: clear from photos or the DOT report', LIKELY: 'Likely: an informed guess',
           UNKNOWN: 'Not identified: it is there, use unknown', MODEL: 'Model only: not on the real car'}
WORD = {SEEN: 'Identified', LIKELY: 'Likely', UNKNOWN: 'Not identified', MODEL: 'Model only'}

# id, x0, x1 in the model, bottom z, y middle, status, name, {car: measured position}, note
# An id that ends in e is only on the even car, in o only on the odd car. "seen": there, but its distance from the side, and so its position, is not certain
PARTS = [
 ('R1', 207, 230, 18, 50, SEEN, 'Crew step, front', {'9818': '210-235', '9945': 'seen'}, 'Also on 9825'),
 ('R2', 262, 373, 15, 34, SEEN, 'Resistor grids, two bays', {'9818': '264-372', '9861': '262-371', '9837': '260-375', '9945': 'set'}, 'White insulators behind mesh'),
 ('R3', 386, 414, 25, 34, UNKNOWN, 'Black box with a warning label', {'9818': '384-416', '9837': '387-411', '9945': '386-418'}, ''),
 ('R4', 392, 406, 16, 38, UNKNOWN, 'Small box under R3', {'9818': '391-405', '9861': '393-406', '9837': '394-409', '9945': '393-405'}, ''),
 ('R5', 419, 438, 24, 37, LIKELY, 'Main knife switch?', {'9818': '421-439', '9861': '417-437', '9837': '418-443', '9945': 'seen'}, 'White, open, with a lever. Simplified'),
 ('R6e', 441, 512, 14, 34, UNKNOWN, 'Gray cabinet, three latches', {'9818': '440-512'}, 'Perhaps propulsion control (GE)'),
 ('R7e', 515, 553, 16, 34, UNKNOWN, 'Mesh box, right', {'9818': '515-553'}, 'Two handles on the front'),
 ('R8e', 590, 604, 18, 40, UNKNOWN, 'Narrow upright box', {'9818': '588-602'}, 'Cream or white'),
 ('R6o', 440, 490, 15, 34, UNKNOWN, 'Panel with a lever and two hooks', {'9861': '441-488', '9837': '444-495', '9945': '438-488'}, 'Curved foot. On 9861 it is off, gear in view'),
 ('R7o', 490, 593, 15, 32, UNKNOWN, 'Long cabinet, two doors', {'9861': '502-593', '9837': '495-593', '9945': '503-594'}, 'Cream on 9945, gray on 9861. A little further in'),
 ('R8o', 600, 612, 18, 40, UNKNOWN, 'Narrow upright box', {'9861': '602-617', '9837': '593-611', '9945': 'seen'}, 'Shorter on 9945'),
 ('R9', 624, 683, 16, 34, UNKNOWN, 'Box with one large cover', {'9818': '624-681', '9861': 'missing', '9837': '624-685', '9945': '622-686'}, 'White, silver or dark. Emblem on 9837'),
 ('R10', 694, 732, 32, 39, UNKNOWN, 'Shallow box', {'9818': '695-734', '9861': 'gear', '9837': 'gear', '9945': '692-731'}, '9837, 9861: open air gear, 680-800'),
 ('R11', 735, 757, 18, 50, SEEN, 'Crew step, rear', {'9818': '734-759', '9945': 'seen'}, ''),
 ('R12o', 778, 789, 24, 47, UNKNOWN, 'Small box behind the step', {'9945': 'seen'}, 'Red label'),
 ('L1', 207, 230, 18, -50, SEEN, 'Crew step, front', {'9773': '206-229', '9946': 'seen'}, ''),
 ('L2', 262, 373, 15, -34, SEEN, 'Resistor grids, two bays', {'9773': '260-376', '8023': '261-371', '9946': 'set'}, 'As R2'),
 ('L3', 382, 441, 31, -32, LIKELY, 'Air duct to the front truck?', {'9773': '382-439', '8023': '423-443', '9946': 'seen'}, 'Flat duct with a hopper'),
 ('L4', 451, 472, 23, -28, LIKELY, 'Traction motor blower', {'9773': '451-473', '8023': '450-472', '9946': 'seen'}, 'Under the air intake louver. Guard marked F-END'),
 ('L5e', 476, 487, 24, -41, LIKELY, 'Hoses', {'9946': 'seen'}, 'Two plain bars here'),
 ('L6e', 497, 549, 14, -34, UNKNOWN, 'White cabinet', {'9946': '497-549'}, 'Post in front, door with slots at the top'),
 ('L7e', 553, 559, 30, -45, UNKNOWN, 'Strap', {'9946': '552-560'}, ''),
 ('L5o', 476, 501, 25, -40, LIKELY, 'Air valves', {'9773': '475-502', '8023': '479-503'}, 'Two plain blocks here'),
 ('L6o', 545, 551, 16, -44, UNKNOWN, 'Hanging post', {'9773': '546-550', '8023': '520-522'}, ''),
 ('L7o', 579, 616, 16, -34, UNKNOWN, 'Mesh box, left', {'9773': '580-618', '8023': '576-614'}, 'Two handles, as R7e'),
 ('L8', 619, 781, 27, -36, SEEN, 'Motor air duct to the rear truck', {'9773': '620-781', '8023': '618-657', '9946': 'seen'}, 'Cream. 8023: the pipe is in shadow'),
 ('L9', 655, 734, 11, -28, UNKNOWN, 'Low box with mesh front', {'9773': '654-736', '9946': '655-736'}, '38 in out, by 9946. Perhaps air conditioning'),
 ('L10', 735, 757, 18, -50, SEEN, 'Crew step, rear', {'9773': '736-761', '8023': '729-751', '9946': 'seen'}, ''),
]
CARS = {'e': ('Even car', 'chassis_even.stl'), 'o': ('Odd car', 'chassis_odd_lav.stl')}


def parts(car, side=''):
    return [q for q in PARTS if q[0].startswith(side) and q[0][-1] not in 'eo'.replace(car, '')]


# id, x, y (inches), name, note, status, where its badge goes on page 1 (up: left side of the car)
STRUCT = [
 ('S1', 244.5, 42.5, 'Shell screw, 4 places', 'M2 x 6, up into the blocks in the shell', MODEL),
 ('S2', 26.4, 0, 'Coupler pad and screw', 'Both ends, for a Kadee-type box', MODEL),
 ('S3', 148.7, 0, 'Socket for the truck, and screw', 'Both trucks. M2 x 6; the truck turns in it', MODEL),
 ('S4', 340, 0, 'Center spine', 'Stiffens the floor', MODEL),
 ('S5', 14, 42, 'Pilot', 'Steel plow under the cab, with an open middle', SEEN),
 ('S6', 31, -51, 'Cab steps', 'Both sides', SEEN),
 ('S7', 862.7, -52, 'Truck suspension, 4 sets', 'Named on page 5', SEEN),
]
# Suspension: name, status, point in the side view (inches from the truck centre toward the cab, height), text place; the same from below
GEAR_SIDE = [
 (24, 19.7, 'Anchor rod', SEEN, 38, -4), (47, 19.7, 'Rod bushing', SEEN, 58, 4), (58, 37, 'V bracket on the sill', SEEN, 70, 28),
 (10, 28, 'Bolster end bracket', SEEN, 14, -4), (0, 39, 'Air spring', SEEN, 12, 56), (-4.5, 22, 'Vertical damper', SEEN, -11, -4),
 (-15.5, 35, 'Lateral damper', SEEN, -26, 56), (-14, 14, 'Third-rail shoe beam', LIKELY, -33, -4), (-33, 13.3, 'Contact shoe', SEEN, -58, 4),
]
GEAR_BELOW = [   # the last number: which margin
 (0, 0, 'Center bowl: socket for the truck', SEEN, 1), (0, 18.4, 'Side bearing', SEEN, 1), (0, -28, 'Bolster', SEEN, 1), (-6, 40, 'Air spring seat', SEEN, 1),
 (30, -55, 'Anchor rod', SEEN, -1), (54, 48, 'V bracket', SEEN, -1), (-15.5, -44, 'Lateral damper', SEEN, 1), (-27, -56, 'Contact shoe', SEEN, 1),
]
TRUCK_SIDE = [   # x, z, name, status, text x, text z, from the exploded view
 (-51, 31, 'Cast frame, arched over the axles', SEEN, -46, 44), (12, 22, 'Frame dips under the bolster', SEEN, 12, 39), (-6, 32.8, 'Center plate', SEEN, -8, 44),
 (51, 16.5, 'Inside bearing; the axle snaps in', SEEN, 46, 1), (0, 11, 'Equalizer beam', SEEN, 0, 1), (-28.5, 17, 'Coil springs, 2 pairs a side', SEEN, -34, 1),
 (25, 26, 'Tread brake', SEEN, 38, 44),
]
TRUCK_TOP = [
 (4, 6, 'Center plate, turns in the bolster', SEEN, 1), (-32, -5, 'Traction motor', SEEN, -1), (46, 5, 'Gear box cover', SEEN, 1), (61.5, -12, 'End cross member', SEEN, 1),
 (28, 27, 'Tread brake', SEEN, 1), (-50, -20, 'Side frame', SEEN, -1), (-48, 5, 'Gear box cover', SEEN, -1), (10, -14, 'Middle of the frame', SEEN, 1), (-28, 27, 'Tread brake', SEEN, -1),
]


def load(name):
    b = open(os.path.join(STL, name), 'rb').read()
    n = int.from_bytes(b[80:84], 'little')
    a = np.frombuffer(b[84:84 + 50 * n], dtype=np.dtype([('n', '<3f4'), ('v', '<9f4'), ('a', '<u2')]))
    return a['v'].reshape(-1, 3, 3).astype(float)


def chassis(name):
    """Undo the print orientation of a chassis STL and return prototype inches."""
    t, c = load(name), np.sqrt(.5)
    x, y, z = (t[..., 0] - t[..., 1]) * c, (t[..., 0] + t[..., 1]) * c, t[..., 2]
    return np.stack([x / MM + L / 2, -y / MM, Z_FLOOR - z / MM], -1)


def truck():
    t = load('truck.stl') / MM
    return np.stack([t[..., 0], -t[..., 1], Z_PIV - t[..., 2]], -1)


def view(tris, right, up, box, px):
    """Orthographic shaded view of box (h0, v0, h1, v1) along right and up, px pixels per inch."""
    r, u = np.array(right, float), np.array(up, float)
    d = np.cross(r, u)
    n = np.cross(tris[:, 1] - tris[:, 0], tris[:, 2] - tris[:, 0])
    ln = np.linalg.norm(n, axis=1)
    ok = ln > 1e-9
    n[ok] /= ln[ok][:, None]
    light = d * .7 + u * .5 - r * .35
    shade = .45 + .5 * np.clip(n @ (light / np.linalg.norm(light)), 0, 1)
    W, H = int((box[2] - box[0]) * px), int((box[3] - box[1]) * px)
    X, Y, Z = (tris @ r - box[0]) * px, (box[3] - tris @ u) * px, tris @ d
    zb, im = np.full((H, W), -1e9), np.ones((H, W))
    for i in np.nonzero(ok & (n @ d > 1e-6))[0]:
        x, y, z = X[i], Y[i], Z[i]
        x0, x1 = max(int(x.min()), 0), min(int(x.max()) + 2, W)
        y0, y1 = max(int(y.min()), 0), min(int(y.max()) + 2, H)
        D = (y[1] - y[2]) * (x[0] - x[2]) + (x[2] - x[1]) * (y[0] - y[2])
        if x0 >= x1 or y0 >= y1 or abs(D) < 1e-9:
            continue
        gx, gy = np.arange(x0, x1) + .5, (np.arange(y0, y1) + .5)[:, None]
        a = ((y[1] - y[2]) * (gx - x[2]) + (x[2] - x[1]) * (gy - y[2])) / D
        b = ((y[2] - y[0]) * (gx - x[2]) + (x[0] - x[2]) * (gy - y[2])) / D
        zz = a * z[0] + b * z[1] + (1 - a - b) * z[2]
        m = (a >= -1e-6) & (b >= -1e-6) & (a + b <= 1 + 1e-6) & (zz > zb[y0:y1, x0:x1])
        zb[y0:y1, x0:x1][m] = zz[m]
        im[y0:y1, x0:x1][m] = shade[i]
    edge = np.zeros((H, W), bool)
    for ax in (0, 1):
        edge |= np.abs(zb - np.roll(zb, 1, ax)) > .7
    im[edge] *= .4
    g = (np.clip(im, 0, 1) * 255).astype('u1')
    return np.dstack([g, g, g, np.where((zb > -1e8) | edge, 255, 0)]).astype('u1').copy()


class Page:
    def __init__(s, c, title, sub):
        s.c = c
        s.text(36, 44, title, 17, bold=True)
        s.text(36, 60, sub, 9.5, color=(.3, .3, .3))

    def font(s, size, bold):
        s.c.select_font_face('sans-serif', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
        s.c.set_font_size(size)

    def width(s, t, size=8.5, bold=False):
        s.font(size, bold)
        return s.c.text_extents(t).x_advance

    def text(s, x, y, t, size=8.5, bold=False, color=(.1, .1, .1), align=0):
        w = s.width(t, size, bold)
        s.c.set_source_rgb(*color)
        s.c.move_to(x - w * align, y)
        s.c.show_text(t)
        s.c.new_path()
        return w

    def badge(s, x, y, t, color, r=8):
        s.c.new_path()
        s.c.arc(x, y, r, 0, 2 * np.pi)
        s.c.set_source_rgb(*color)
        s.c.fill()
        size = min(7.5, 7.5 * (1.72 * r) / s.width(t, 7.5, True))
        s.text(x, y + .36 * size, t, size, True, (1, 1, 1), .5)

    def line(s, pts, color, dot=False):
        s.c.new_path()
        s.c.move_to(*pts[0])
        for p in pts[1:]:
            s.c.line_to(*p)
        s.c.set_source_rgb(*color)
        s.c.set_line_width(.8)
        s.c.stroke()
        if dot:
            s.c.arc(*pts[0], 1.9, 0, 2 * np.pi)
            s.c.fill()

    def image(s, a, x, y, w):
        rgba = a.copy()
        rgba[a[..., 3] == 0] = 0
        surf = cairo.ImageSurface.create_for_data(rgba, cairo.FORMAT_ARGB32, a.shape[1], a.shape[0])
        s.c.save()
        s.c.translate(x, y)
        s.c.scale(w / a.shape[1], w / a.shape[1])
        s.c.set_source_surface(surf)
        s.c.paint()
        s.c.restore()

    def key(s, y, kinds):
        x = 36
        for k in kinds:
            s.c.new_path()
            s.c.arc(x + 4, y - 3, 4, 0, 2 * np.pi)
            s.c.set_source_rgb(*COLOR[k])
            s.c.fill()
            x += 12 + s.text(x + 12, y, MEANING[k], 8) + 16

    def names(s, items, top, step=15, right=()):
        """Badge and name under a drawing for (x, y, id, name, status): names point outward, and rows are chosen so that no line crosses a name.
        right: names that go to the right wherever they are."""
        items = sorted(items)
        span = []
        for x, _, n, name, _ in items:
            w = 13 + s.width(name, 8.5)
            left = (x - w > 16 if x < PW / 2 else x + w > PW - 16) and n not in right
            span.append((x - w - 4, x + 9, left) if left else (x - 9, x + w + 4, left))
        rows = [0] * len(items)
        for _ in range(60):
            for i, (a, b, _) in enumerate(span):
                for j, q in enumerate(items):
                    if j != i and (a - 5 < q[0] < b + 5 and rows[i] <= rows[j] or rows[i] == rows[j] and i < j and a < span[j][1] and span[j][0] < b):
                        rows[i] = rows[j] + 1
        for (x, y, n, name, st), r, (_, _, left) in zip(items, rows, span):
            ly = top + r * step
            s.line([(x, y), (x, ly - 7)], COLOR[st], dot=True)
            s.badge(x, ly, n, COLOR[st], 7.2)
            s.text(x + (-11 if left else 11), ly + 3, name, 8.5, align=1 if left else 0)


def side_names(p, labels, edges, cy):
    """Names beside a drawing seen from above or below, for (px, py, name, status, side): side -1 is the left margin."""
    for side, edge in zip((-1, 1), edges):
        some = sorted([q for q in labels if q[4] == side], key=lambda q: q[1])
        for i, (x, y, name, st, _) in enumerate(some):
            ty = cy + (i - (len(some) - 1) / 2) * 20
            p.line([(x, y), (edge - side * 14, ty), (edge - side * 4, ty)], COLOR[st], dot=True)
            p.text(edge, ty + 3, name, 9, color=COLOR[st], align=0 if side > 0 else 1)


def underside(c, t, car, who, stl):
    p = Page(c, f'{who}: LIRR M3 chassis, seen from below', f'stl/{stl}, cab end at the left. Up on this page is the left side of the car, facing forward. '
             + ('Numbers with an e are on even cars only.' if car == 'e' else 'Numbers with an o are on odd cars only.'))
    k, ox, cy = 700 / L, 46, 215                          # points per inch
    p.image(view(t, (1, 0, 0), (0, -1, 0), (0, -62, L, 62), 3), ox, cy - 62 * k, 700)
    X = lambda x: ox + x * k
    for n, x0, x1, zb, y, st, name, seen, note in parts(car):
        side, xm = (-1 if y < 0 else 1), X((x0 + x1) / 2)
        around = n in ('R4', 'L9')
        far = 97 if around else 80
        if around:                                         # goes round the badge in front of it
            p.line([(xm, cy + y * k), (xm - 11, cy + side * 66), (xm - 11, cy + side * 88), (xm, cy + side * far)], COLOR[st])
        else:
            p.line([(xm, cy + y * k), (xm, cy + side * 73)], COLOR[st])
        p.badge(xm, cy + side * far, n, COLOR[st], 7.8)
    for n, x, y, name, note, st in STRUCT:
        px, py = X(x), cy + y * k
        far = {'S1': (px, cy + 97), 'S2': (px + 8, cy - 80), 'S3': (px, cy - 80), 'S4': (px, cy - 97), 'S5': (px, cy + 80), 'S6': (px - 14, cy - 80), 'S7': (px, cy - 80)}[n]
        p.line([(px, py), far], COLOR[st], dot=True)
        p.badge(*far, n, COLOR[st])
    p.text(396, cy - 112, 'LEFT SIDE OF THE CAR', 8.5, True, align=.5)
    p.text(396, cy + 118, 'RIGHT SIDE OF THE CAR', 8.5, True, align=.5)
    y = 366
    for col, side, head in ((0, 'L', 'Left side'), (1, 'R', 'Right side')):
        x = 36 + col * 230
        p.text(x, y, head, 10, True)
        for i, q in enumerate(parts(car, side)):
            p.badge(x + 8, y + 16 + i * 17, q[0], COLOR[q[5]], 7.5)
            p.text(x + 22, y + 19 + i * 17, q[6], 9, bold=q[0][-1] == car)
    x = 36 + 460
    p.text(x, y, 'Structure, cab end and trucks', 10, True)
    for i, (n, _, _, name, note, st) in enumerate(STRUCT):
        p.badge(x + 8, y + 16 + i * 26, n, COLOR[st], 7.5)
        p.text(x + 22, y + 16 + i * 26, name, 9)
        p.text(x + 22, y + 26 + i * 26, note, 7.5, color=(.35, .35, .35))
    p.key(592, (SEEN, LIKELY, UNKNOWN, MODEL))
    c.show_page()


def sides(c, t, car, who):
    p = Page(c, f'{who}: underfloor equipment from each side', 'Without the trucks. On the car, everything above the dashed line is behind the side skirt.')
    photo = {'eL': '9946', 'eR': '9818', 'oL': '9773', 'oR': '9837, 9861 and 9945'}
    for side, head, base in (('L', 'Left side: cab to the left. Follows ', 168), ('R', 'Right side: cab to the right. Follows ', 352)):
        x0, x1 = 196, 792
        k = 720 / (x1 - x0)
        sg = -1 if side == 'L' else 1
        X = (lambda x: 36 + (x - x0) * k) if side == 'L' else (lambda x: 36 + (x1 - x) * k)
        box = (x0, 8, x1, 48) if side == 'L' else (-x1, 8, -x0, 48)
        near = t[(t[..., 2].min(1) > 40) | (t[..., 1].mean(1) * sg > 8)]     # leave out the far side and the spine
        p.image(view(near, (-sg, 0, 0), (0, 0, 1), box, 6), 36, base - 40 * k, 720)
        Z = lambda z: base - (z - 8) * k
        c.set_dash([3, 3])
        p.line([(36, Z(39.5)), (756, Z(39.5))], (.35, .35, .40))
        c.set_dash([])
        p.text(36, base - 40 * k - 10, head + photo[car + side], 11, True)
        low = {'R3': 32, 'L8': 34, 'L3': 34}
        items = []
        for n, a, b, zb, y, st, name, seen, note in parts(car, side):
            at = {'R3': 388, 'L8': 648, 'L9': 706, 'L5o': 481, 'L5e': 478, 'R4': 402, 'R12o': 784}.get(n, (a + b) / 2)
            items.append((X(at), Z(low.get(n, zb + 3)), n, name, st))
        p.names(items, base + 22, right=('R12o', 'R11', 'R10', 'R9', 'R8o', 'R7o') if car + side == 'oR' else ())
    p.key(592, (SEEN, LIKELY, UNKNOWN))
    c.show_page()


def main():
    t = chassis('chassis_even.stl')
    pdf = cairo.PDFSurface(os.path.join(HERE, 'chassis_labels.pdf'), PW, PH)
    pdf.set_metadata(cairo.PDFMetadata.TITLE, 'LIRR M3 chassis: what each part is')
    c = cairo.Context(pdf)

    for car, (who, stl) in CARS.items():                       # pages 1 and 2
        underside(c, chassis(stl), car, who, stl)
    for car, (who, stl) in CARS.items():                       # pages 3 and 4
        sides(c, chassis(stl), car, who)

    # ---- page 5: suspension on the chassis
    p = Page(c, 'Truck suspension that belongs to the chassis', 'Front truck, left side, without the truck itself. On the real GSI G70, too, these parts stay square to the body while the frame turns under them.')
    tc, k, x0, x1 = 148.7, 4.2, 62, 232
    base, ox = 292, 40
    near = t[(t[..., 2].min(1) > 40) | (t[..., 1].mean(1) < -8)]
    p.image(view(near, (1, 0, 0), (0, 0, 1), (x0, 5, x1, 48), 12), ox, base - 43 * k, (x1 - x0) * k)
    X, Z = (lambda x: ox + (tc - x - x0) * k), (lambda z: base - (z - 5) * k)
    for x, z, name, st, lx, lz in GEAR_SIDE:
        p.line([(X(x), Z(z)), (X(lx), Z(lz) + (3 if lz > z else -9))], COLOR[st], dot=True)
        p.text(X(lx), Z(lz), name, 9.5, color=COLOR[st], align=.5)
    k, cy, ox = 1.75, 462, 104
    p.image(view(t, (1, 0, 0), (0, -1, 0), (70, -62, 210, 62), 8), ox, cy - 62 * k, 140 * k)
    p.text(ox, cy - 62 * k - 6, 'From below, cab at the left, left side of the car up', 9, True)
    side_names(p, [(ox + (tc - x - 70) * k, cy + y * k, name, st, m) for x, y, name, st, m in GEAR_BELOW], (ox - 14, ox + 140 * k + 30), cy)
    for i, s_ in enumerate(('Source: exploded view and tables in', 'DOT/FRA/ORD-96/01, pages A1-30 to A1-41.', 'From the truck center: air springs 40 in out,', 'anchor rods 55.3 in out and 19.7 in up.', '',
                            'The rear truck is the mirror image. On 9773 its', 'V bracket feet measure 891 and 922 in from the', 'cab; the model has 892 and 921.', '',
                            'Shapes of brackets, damper and shoe: photos.', 'The V brackets are hollow behind, for axle points.')):
        p.text(556, 396 + i * 13, s_, 8.5)
    p.key(592, (SEEN, LIKELY))
    c.show_page()

    # ---- page 6: truck
    tr = truck()
    p = Page(c, 'General Steel GSI G70 truck', 'stl/truck.stl, after the exploded view in DOT/FRA/ORD-96/01, page A1-30. One piece here; both trucks on a car are the same.')
    k, x0 = 4.4, -66
    base, ox = 296, 106
    p.image(view(tr, (1, 0, 0), (0, 0, 1), (x0, 5, 66, 36), 14), ox, base - 31 * k, 132 * k)
    X, Z = (lambda x: ox + (x - x0) * k), (lambda z: base - (z - 5) * k)
    for x, z, name, st, lx, lz in TRUCK_SIDE:
        p.line([(X(x), Z(z)), (X(lx), Z(lz) + (3 if lz > z else -9))], COLOR[st], dot=True)
        p.text(X(lx), Z(lz), name, 9.5, color=COLOR[st], align=.5)
    k, cy, ox = 2.5, 436, 140
    p.image(view(tr, (1, 0, 0), (0, 1, 0), (x0, -32, 66, 32), 10), ox, cy - 32 * k, 132 * k)
    p.text(ox, cy - 32 * k - 8, 'From above', 9, True)
    side_names(p, [(ox + (x - x0) * k, cy - y * k, name, st, m) for x, y, name, st, m in TRUCK_TOP], (ox - 26, ox + 132 * k + 40), cy)
    for i, s_ in enumerate(('The bearings are inside the wheels, so the wheels are in plain view.',
                            'The bolster, air springs, dampers and anchor rods are on the chassis: see page 5.',
                            'stl/truck_metal.stl is the same but for smaller bearings, for bought wheelsets. Wheels are 33 in; the real ones are 32 in.')):
        p.text(36, 536 + i * 14, s_, 9)
    p.key(592, (SEEN,))
    c.show_page()

    # ---- page 7: evidence
    p = Page(c, 'How each part was checked', 'Inches from the cab face. Measured by solving for the camera from the doors and windows, allowing for how far in the equipment hangs.')
    y = 74
    for side, cars, cx in (('R', [('9818', 'even'), ('9837', 'odd'), ('9861', 'odd'), ('9945', 'odd')], [232, 290, 346, 402, 458, 516]),
                           ('L', [('9946', 'even'), ('9773', 'odd'), ('8023', 'M3A, odd')], [232, 290, 346, 402, 516])):
        y += 8
        for x, h in zip([36] + cx, ['Right side' if side == 'R' else 'Left side', 'Model'] + [f'{n} {w}' for n, w in cars] + ['Note']):
            p.text(x, y, h, 8 if x > 40 else 9, True)
        for n, a, b, zb, _, st, name, seen, note in [q for q in PARTS if q[0][0] == side]:
            y += 13.4
            p.badge(43, y - 2.8, n, COLOR[st], 6.4)
            p.text(55, y, name, 8.3, color=COLOR[st])
            p.text(cx[0], y, f'{a}-{b}', 8.3, True)
            for x, (num, _) in zip(cx[1:], cars):
                p.text(x, y, seen.get(num, ''), 8.3)
            p.text(cx[-1], y, note, 7.3)
        y += 12
    y += 4
    for s_ in ('"seen": it is there, but how far in it hangs is not certain, and so neither is its position. "set": 9945 and 9946 are oblique views, lined up on the resistor grids.',
               'Both use the focal length recorded in the photo. Even cars have the batteries, low voltage supply and auxiliary inverter; odd ones the air compressor and speed control:',
               'no source says which boxes those are. No photo of the underside itself was found, so how far across most boxes reach is a guess.',
               'Photos: 9818 "Long Island Rail Road M3 (May 2024)", 9945 and 9946 "Long Island Rail Road car 9945 (9946), Port Washington, March 21, 2024", 9773 "LIRR M3 Cars at Jamaica",',
               '8023 "Williams Bridge MNRR; M3A Number 8023" (all Wikimedia Commons). 9837: builder\'s photo; 9861: on a flat car, trucks off, 2021 (both trainsarefun.com).'):
        p.text(36, y, s_, 7.6)
        y += 10.5
    p.key(602, (SEEN, LIKELY, UNKNOWN))
    c.show_page()
    pdf.finish()


if __name__ == '__main__':
    main()
