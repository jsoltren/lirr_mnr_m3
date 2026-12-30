#!/usr/bin/env python3
"""Waterslide decals for one married pair of LIRR M3s, HO 1:87.1.

    python3 decals/decals.py [car number, default 9773]      # needs pycairo

Give either car of the pair. Writes decals/M3_decals_<odd>-<even>.pdf, four US Letter pages, to print at 100%:
1 for clear film, 2 for white film, 3 where everything goes, 4 painting and order of work.

Drawing units are prototype inches, measured as in m3.scad: x from the cab face, y to the right, z above the rail.
All lettering is drawn as outlines, so the PDF does not depend on fonts.
"""
import bisect, math, os, re, sys
import cairo

HERE = os.path.dirname(os.path.abspath(__file__))
MM = 72 / 25.4
SCALE = 87.1
IN = 72 / SCALE                                   # one prototype inch, in points


def scad(path):
    """The plain numbers and lists at the top of m3.scad, so that the decals cannot drift away from the shell."""
    env = {}
    for line in open(path):
        if line.startswith((" ", "module", "function")): continue
        for m in re.finditer(r"(\w+)\s*=\s*([-\d.,\[\]\s+*/]+);", line.split("//")[0]):
            try: env.setdefault(m[1], eval(m[2], {"__builtins__": {}}))
            except Exception: pass
    return env


P = scad(os.path.join(HERE, "..", "m3.scad"))
L, DOORS, WINS, WIN_Z, BELT = P["Lb"], P["doors"], P["wins"], P["win_z"], P["z_belt"]
DOOR_W, DOOR_T, FLOOR, SILL, DRIP, JOINT = P["door_w"], P["door_t"], P["z_floor"], P["z_sill"], P["z_drip"], P["x_joint"]
TRIM = P["line"] * SCALE / 25.4 / 2               # half the width of a raised line on the shell, in inches

BLUE, NAVY, FLAG, INK, SILVER = (0, .224, .651), (.13, .17, .42), (.16, .27, .62), (.07, .07, .08), (.90, .90, .89)
YELLOW, SIGN, ORANGE, RED, CREAM, WHITE = (.98, .82, .05), (.99, .85, .10), (.96, .55, .10), (.80, .10, .12), (.96, .95, .87), (1, 1, 1)
OLD = (.20, .23, .30)                             # the worn serif lettering over the windows

# ---- The cab end, unrolled ----
# Plan of the cab end where the body is widest, [back, out], from plan_c in m3.scad
PLAN = [(0, 0), (0, 16), (.3, 20.6), (1.4, 28.6), (2.7, 34.8), (4.2, 41.0), (6.8, 50.5), (8.8, 55.9), (9.6, 57.4), (10.4, 58.7),
        (11.4, 60.0), (12.3, 61.0), (12.9, 61.45), (13.9, 62.1), (15.6, 62.75), (17.4, 63)]
PLAN_S = [0]
for a, b in zip(PLAN, PLAN[1:]): PLAN_S.append(PLAN_S[-1] + math.dist(a, b))


def lookup(v, tab):
    i = min(max(bisect.bisect([a for a, _ in tab], v), 1), len(tab) - 1)
    (a, p), (b, q) = tab[i-1], tab[i]
    return p + (q - p) * min(max((v - a) / (b - a), 0), 1)


def halfw(z): return lookup(z, [(30, 55.13), (40, 57.5), (55, 61.05), (57, 61.53), (61, 62.25), (79, 63), (95, 62.4), (131, 58.4)])


def front_s(y, z):
    """Distance along the surface from the middle of the cab face to what a front view shows at y, height z."""
    w = halfw(z) / 63
    return math.copysign(w * lookup(abs(y) / w, [(p[1], s) for p, s in zip(PLAN, PLAN_S)]), y)


def joint_s(z, x=JOINT - TRIM):
    """The same to a point on the side, x behind the cab face."""
    w = halfw(z) / 63
    return w * PLAN_S[-1] + x - 17.4 * w


# ---- Pen ----
class Pen:
    def __init__(s, c, f=lambda x, z: (x, z)): s.c, s.f = c, f
    def poly(s, pts, close=True):
        for i, p in enumerate(pts):
            h, v = s.f(*p); (s.c.line_to if i else s.c.move_to)(h, -v)
        if close: s.c.close_path()
    def fill(s, col, keep=False): s.c.set_source_rgb(*col); (s.c.fill_preserve if keep else s.c.fill)()
    def stroke(s, col=INK, w=.5): s.c.set_source_rgb(*col); s.c.set_line_width(w); s.c.stroke()
    def rrect(s, x, z, w, h, r=0):
        s.poly(fillet([(x-w/2, z-h/2, r), (x+w/2, z-h/2, r), (x+w/2, z+h/2, r), (x-w/2, z+h/2, r)]))
    def box(s, x, z, w, h, col, r=0): s.rrect(x, z, w, h, r); s.fill(col)
    def circle(s, x, z, r, n=72): s.poly([(x + r*math.cos(2*math.pi*k/n), z + r*math.sin(2*math.pi*k/n)) for k in range(n)])
    def line(s, pts, col=INK, w=.5): s.poly(pts, False); s.stroke(col, w)
    def text(s, x, z, h, txt, col, font="Nimbus Sans", bold=True, align=.5, width=None):
        """Outlined text with capitals h inches tall, z at their middle. width: squeeze or stretch to that."""
        c = s.c; c.save(); a, b = s.f(x, z); c.translate(a, -b)
        c.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
        c.set_font_size(h / .729); e = c.text_extents(txt)
        if width: c.scale(width / e.width, 1)
        c.move_to(-e.width*align - e.x_bearing, h/2); c.text_path(txt); c.restore(); c.set_source_rgb(*col); c.fill()


def fillet(pts):
    """Polygon with rounded corners, from (x, y, radius)."""
    out = []
    for i, (x, y, r) in enumerate(pts):
        (ax, ay, _), (bx, by, _) = pts[i-1], pts[(i+1) % len(pts)]
        la, lb = math.hypot(ax-x, ay-y), math.hypot(bx-x, by-y)
        ux, uy, vx, vy = (ax-x)/la, (ay-y)/la, (bx-x)/lb, (by-y)/lb
        cosv = ux*vx + uy*vy
        if r <= 0 or abs(cosv) > .9999: out.append((x, y)); continue
        half = math.acos(cosv)/2; d = min(r/math.tan(half), la/2, lb/2); r = d*math.tan(half)
        m = math.hypot(ux+vx, uy+vy); cx, cy = x + (ux+vx)/m*r/math.sin(half), y + (uy+vy)/m*r/math.sin(half)
        a0, a1 = math.atan2(y+uy*d-cy, x+ux*d-cx), math.atan2(y+vy*d-cy, x+vx*d-cx)
        da = (a1-a0+math.pi) % (2*math.pi) - math.pi
        out += [(cx + r*math.cos(a0+da*k/8), cy + r*math.sin(a0+da*k/8)) for k in range(9)]
    return out


# ---- The wide, square numerals of the front, sides and ends, drawn after the photos of 9773, 9945 and 8023 (6 not seen). Height 1 ----
W, T, B, R_, Q = .76, .25, .18, .21, .06          # width, upright and level strokes, outer and inner radius
def flip(cs): return [[(W-x, 1-y, r) for x, y, r in c] for c in cs]
NINE = [[(0, 1, R_), (0, .40, R_), (W-T, .40, 0), (W-T, B, Q), (T, B, Q), (T, .28, 0), (0, .28, 0), (0, 0, R_), (W, 0, R_), (W, 1, R_)],
        [(T, .58, Q), (W-T, .58, Q), (W-T, 1-B, Q), (T, 1-B, Q)]]
DIGIT = {
    "0": [[(0, 0, R_), (W, 0, R_), (W, 1, R_), (0, 1, R_)], [(T, B, Q), (W-T, B, Q), (W-T, 1-B, Q), (T, 1-B, Q)]],
    "1": [[(.28, 0, 0), (.54, 0, 0), (.54, 1, 0), (.32, 1, 0), (.10, .82, 0), (.10, .62, 0), (.28, .74, 0)]],
    "2": [[(0, 0, 0), (W, 0, 0), (W, .21, 0), (.30, .21, 0), (W, .45, R_), (W, 1, R_), (0, 1, R_), (0, .59, 0), (T, .59, 0), (T, 1-B, Q),
           (W-T, 1-B, Q), (W-T, .585, Q), (0, .39, R_)]],
    "3": [[(0, 0, R_), (W, 0, R_), (W, .47, .10), (W-.05, .51, .02), (W, .55, .10), (W, 1, R_), (0, 1, R_), (0, .72, 0), (T, .72, 0), (T, 1-B, Q),
           (W-T, 1-B, Q), (W-T, .59, Q), (.23, .59, 0), (.23, .42, 0), (W-T, .42, Q), (W-T, B, Q), (T, B, Q), (T, .28, 0), (0, .28, 0)]],
    "4": [[(.46, 0, 0), (.69, 0, 0), (.69, .20, 0), (.77, .20, 0), (.77, .39, 0), (.69, .39, 0), (.69, 1, 0), (.32, 1, 0), (0, .42, 0), (0, .20, 0), (.46, .20, 0)],
          [(.23, .39, 0), (.46, .39, 0), (.46, .80, 0)]],
    "5": [[(0, 0, R_), (W, 0, R_), (W, .70, R_), (T, .70, 0), (T, 1-B, 0), (W-.04, 1-B, 0), (W-.04, 1, 0), (0, 1, 0), (0, .46, 0), (.23, .46, 0),
           (T, .53, Q), (W-T, .53, Q), (W-T, B, Q), (T, B, Q), (T, .30, 0), (0, .30, 0)]],
    "6": flip(NINE),
    "7": [[(.14, 0, 0), (.42, 0, 0), (W, .78, 0), (W, 1, 0), (0, 1, 0), (0, .80, 0), (.46, .80, 0)]],
    "8": [[(0, 0, R_), (W, 0, R_), (W, .48, .10), (W-.04, .515, .02), (W, .55, .10), (W, 1, R_), (0, 1, R_), (0, .55, .10), (.04, .515, .02), (0, .48, .10)],
          [(T, B, Q), (W-T, B, Q), (W-T, .42, Q), (T, .42, Q)], [(T, .60, Q), (W-T, .60, Q), (W-T, 1-B, Q), (T, 1-B, Q)]],
    "9": NINE}


def number(p, x, z, h, num, pitch, col=INK):
    x0 = x - (3*pitch + W) * h / 2
    p.c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    for i, d in enumerate(str(num)):
        for contour in DIGIT[d]: p.poly([(x0 + (i*pitch + a)*h, z + (b - .5)*h) for a, b in fillet(contour)])
        p.fill(col)
    p.c.set_fill_rule(cairo.FILL_RULE_WINDING)


# ---- The MTA disc: outline from "MTA New York City Subway - Roundel.svg", Wikimedia Commons ----
LOGO = (
    "m 294.73611,431.94799 -11.0756,-0.9405 0,58.3986 -16.48616,2.88785 -0.0331,-62.72483 -14.01877,-1.23925 0,-23.00313 "
    "41.61369,7.23618 0,19.38508 z m 31.40113,50.06699 -9.78103,1.68182 -1.15071,-8.51969 -9.53764,1.23921 -1.1839,9.37165 "
    "-12.60252,2.22398 12.46975,-73.64551 11.86116,2.04695 9.92489,65.60159 z m -12.67994,-21.21072 -2.61125,-22.49419 "
    "-0.57534,0 -2.6555,22.83721 5.84209,-0.34302 z m -54.50388,89.68911 c 56.40697,0 102.1256,-45.72971 102.1256,-102.13669 "
    "0,-56.40698 -45.71863,-102.12564 -102.1256,-102.12564 -35.37331,0 -66.54209,17.97987 -84.86496,45.30927 l "
    "28.30307,4.95692 7.78943,59.27269 c 0.0331,-0.0995 0.56429,-0.0334 0.56429,-0.0334 l 8.53076,-56.29631 28.33627,4.93475 "
    "0,91.37092 -17.8803,3.10912 0,-39.25696 c 0,0 0.67493,-16.91766 0.27674,-19.79443 0,0 -0.77452,0 -0.7856,-0.0554 l "
    "-10.67727,61.09833 -17.74749,3.1202 -13.05617,-65.81185 -0.78557,-0.0664 c -0.28769,2.38993 0.95156,23.04741 "
    "0.95156,23.04741 l 0,45.07692 -11.67308,2.04691 c 18.55522,25.59227 48.69498,42.23334 82.71843,42.23334 ")


def path_ops(d):
    tok = re.findall(r"[A-Za-z]|-?[\d.]+(?:e-?\d+)?", d); i, ops, cmd = 0, [], ""; x = y = sx = sy = 0.0
    while i < len(tok):
        if tok[i].isalpha(): cmd = tok[i]; i += 1
        C, rel = cmd.upper(), cmd.islower()
        if C == "Z": ops.append(("Z", ())); x, y = sx, sy; continue
        n = {"M": 2, "L": 2, "H": 1, "V": 1, "C": 6}[C]; v = [float(q) for q in tok[i:i+n]]; i += n
        if C == "H": v = [v[0] + (x if rel else 0), y]
        elif C == "V": v = [x, v[0] + (y if rel else 0)]
        elif rel: v = [q + (y if j % 2 else x) for j, q in enumerate(v)]
        x, y = v[-2:]
        if C == "M": sx, sy = x, y; cmd = "l" if rel else "L"
        ops.append((C if C in "MC" else "L", tuple(v)))
    return ops


LOGO_OPS = path_ops(LOGO)
_c = cairo.Context(cairo.RecordingSurface(cairo.CONTENT_COLOR_ALPHA, None))
def _logo(c):
    for op, q in LOGO_OPS: {"M": c.move_to, "L": c.line_to, "C": c.curve_to, "Z": c.close_path}[op](*q)
_logo(_c); LX0, LY0, LX1, LY1 = _c.path_extents(); LD = LY1 - LY0           # cut off a little at the left, so the height is the diameter


def disc(p, x, z, d, col=BLUE):
    """x, z: middle of the full circle."""
    c = p.c; c.save(); h, v = p.f(x, z); c.translate(h, -v); c.scale(d/LD, d/LD); c.translate(-(LX1 - LD/2), -(LY0 + LY1)/2)
    _logo(c); c.restore(); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); p.fill(col); c.set_fill_rule(cairo.FILL_RULE_WINDING)


# ---- The markings, each drawn round its own middle: (width, height, function) in prototype inches ----
def front_logo(p):                                 # 30.9 x 30: disc over two lines
    disc(p, -15.4 + 8.1, 6.9, 16.2)
    p.text(-15.4, -4.5, 3.8, "Long Island", BLUE, align=0, width=30.8); p.text(-15.4, -10.4, 3.8, "Rail Road", BLUE, align=0, width=25.2)

def side_logo(p):                                  # on a panel of bright metal
    p.box(0, 0, 40, 22.8, SILVER)                  # 43 on the car; the space ahead of door 2 is flat for only 40.4 on the model
    disc(p, -20 + 6.2, .8, 9.7)
    p.text(-20 + 12.9, .9, 3.1, "Long Island", BLUE, align=0, width=25.8); p.text(-20 + 12.9, -3.95, 3.1, "Rail Road", BLUE, align=0, width=21.1)

def star(p, x, z, r):
    p.poly([(x + (r if k % 2 == 0 else r*.4)*math.sin(k*math.pi/5), z + (r if k % 2 == 0 else r*.4)*math.cos(k*math.pi/5)) for k in range(10)]); p.fill(FLAG)

def one_flag(p, m):
    """Drooping flag on a slanted staff; m = -1 for the left one."""
    A, Bt, C, D = (1.4, 4.6), (.0, -.6), (10.4, 1.6), (9.0, -3.7)            # at the staff, top and bottom; at the fly, top and bottom
    q = lambda u, v: (m*((A[0]*(1-v) + Bt[0]*v)*(1-u) + (C[0]*(1-v) + D[0]*v)*u), (A[1]*(1-v) + Bt[1]*v)*(1-u) + (C[1]*(1-v) + D[1]*v)*u)
    for i in range(13): p.poly([q(0, i/13), q(1, i/13), q(1, (i+1)/13), q(0, (i+1)/13)]); p.fill((.78, .12, .18) if i % 2 == 0 else WHITE)
    p.poly([q(0, 0), q(.42, 0), q(.42, 7/13), q(0, 7/13)]); p.fill(NAVY)
    for r in range(4):
        for k in range(5): p.circle(*q(.42*(k+.5)/5, 7/13*(r+.5)/4), .16, 8); p.fill(WHITE)
    p.line([(m*1.9, 6.4), (-m*1.3, -5.2)], NAVY, .32)

def pride(p):                                      # flags, five stars, motto
    c = p.c; c.save(); c.translate(-5.6, -3.0)
    for m in (-1, 1): one_flag(p, m)
    c.restore()
    for x, z in ((11.8, 7.9), (8.3, 5.4), (15.0, 5.6), (9.2, 1.5), (13.4, 1.6)): star(p, x, z, 1.75)
    p.text(0, -5.6, 2.2, "WE SERVE WITH PRIDE", FLAG, width=32.2)

WORDS = (("METROPOLITAN", 346.7, 446.0), ("TRANSPORTATION", 463.2, 578.9), ("AUTHORITY", 594.2, 669.6))
AUTH_X = (WORDS[0][1] + WORDS[2][2]) / 2
def authority(p, flipx=False):
    """Letters spread evenly over the length of each word. It reads from left to right on both sides of the car."""
    for word, a, b in WORDS:
        step = (b - a - 3.4) / (len(word) - 1)
        for i, ch in enumerate(word): p.text(a + 1.7 + i*step - AUTH_X, 0, 3.4, ch, OLD, font="C059", bold=False)

def plate(num):
    def f(p):
        p.box(0, 0, 16.4, 5.5, INK, 1.4); p.box(0, 0, 15.2, 4.5, CREAM, 1.0); p.text(0, 0, 3.5, str(num), INK, width=11.6)
    return f

def side_number(num): return lambda p: number(p, 0, 0, 3.9, num, 1.01)
def front_number(num): return lambda p: number(p, 0, 0, 4.3, num, 1.13)

def gap(p):
    """Watch the Gap: warning triangle over two lines of text."""
    p.poly(fillet([(-3.9, -4.4, .5), (3.9, -4.4, .5), (3.9, -1.0, .6), (0, 5.3, .7), (-3.9, -1.0, .6)])); p.fill((.97, .97, .95))
    p.poly(fillet([(-3.4, -1.5, .5), (3.4, -1.5, .5), (0, 4.6, .5)])); p.fill(INK)
    p.poly(fillet([(-2.75, -1.1, .3), (2.75, -1.1, .3), (0, 3.7, .3)])); p.fill(SIGN)
    p.box(-1.05, -.35, 1.5, 1.1, INK); p.line([(-.35, 1.5), (.25, .75), (.75, .95)], INK, .35)     # platform edge, foot, car step
    for z in (.75, .1, -.55): p.box(1.0 + (.75 - z)*.35, z, 1.3, .32, INK)
    p.box(0, -2.35, 7.2, 1.3, ORANGE); p.text(0, -2.35, .95, "WARNING", INK, width=5.2); p.text(0, -3.65, .9, "Watch the Gap", INK, width=6.6)

def black_sign(p):                                 # its print is too small to read on the photos
    p.box(0, 0, 5.2, 4.4, INK, .2); p.box(0, 1.3, 4.2, .55, (.85, .85, .85))
    for i in range(3): p.box(.3, .2 - .6*i, 3.4, .2, (.75, .75, .75))
    p.box(-1.9, -.4, .7, .9, RED)

def knock_in(p):
    p.box(0, 0, 16, 9, (.97, .96, .94), .5)
    p.text(0, 3.2, 1.25, "EMERGENCY ACCESS", RED, width=13.4); p.text(0, 1.3, 1.25, "WINDOW", RED, width=6.4); p.text(0, -3.4, 1.25, "KNOCK IN", RED, width=6.8)
    p.line([(-5.5, -1.9), (-1.5, -.9), (4, -1.5), (6.2, -2.0)], RED, .3); p.line([(-1.5, -.9), (-3.4, .2)], RED, .3)

def door_red(p):
    p.box(0, 0, 5.9, 2.7, RED, .2)
    for z, w in ((.5, 4.6), (-.5, 2.8)): p.box(0, z, w, .32, WHITE)

def caution(p):
    p.box(0, 0, 8, 3.7, ORANGE, .2); p.text(0, 1.0, .95, "CAUTION", INK, width=5.4)
    for i in range(3): p.box(0, -.1 - .55*i, 6.4, .18, (.45, .25, .05))

def arrow_sign(p):                                 # white, a red arrow down and three lines of red print, not legible
    p.box(0, 0, 10.8, 2.9, (.97, .96, .94), .4)
    p.line([(-4.1, 1.0), (-4.1, -.3)], RED, .4); p.poly([(-4.7, -.2), (-3.5, -.2), (-4.1, -1.0)]); p.fill(RED)
    for z, w in ((.75, 6.8), (0, 7.6), (-.75, 5.6)): p.box(.9, z, w, .32, (.85, .35, .35))

def danger(p):
    p.box(0, 0, 9.2, 5, (.97, .96, .95), .2); p.box(0, 1.15, 8.6, 2.1, RED); p.text(0, 1.15, 1.45, "DANGER", WHITE, width=7.2); p.text(0, -1.25, 1.45, "750 VOLTS", RED, width=7.6)

def wheelchair(p):
    p.box(0, 0, 7.4, 7.6, (.05, .33, .70), .4)
    p.circle(-.55, 2.7, .55); p.fill(WHITE)
    p.line([(-.45, 1.9), (-.2, -.3), (1.5, -.3), (2.1, -2.3), (2.8, -2.0)], WHITE, .55); p.line([(-.35, .9), (1.2, .9)], WHITE, .45)
    p.line([(-.35 + 1.95*math.cos(a), -1.0 + 1.95*math.sin(a)) for a in [math.radians(d) for d in range(125, 345, 10)]], WHITE, .45)

def letter_f(p): p.text(0, 0, 3.4, "F", INK)
def sill(p): p.box(0, 0, 54.4, 2.5, YELLOW)

BAND_Z = (BELT[0] + TRIM + .25, BELT[1] - TRIM - .25)
def band(num, holes=True):
    """Yellow band round the cab, unrolled, with holes for the rims of the lamps. Seen from outside: the engineer's side is on the left."""
    zm = sum(BAND_Z) / 2
    def f(p):
        zs = [BAND_Z[0] + (BAND_Z[1] - BAND_Z[0])*i/10 for i in range(11)]
        c = p.c; c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
        p.poly([(joint_s(z), z - zm) for z in zs] + [(-joint_s(z), z - zm) for z in zs[::-1]])
        if holes:
            for y in (-45, -32, 32, 45): p.poly([(front_s(y + 5.5*math.cos(a), 68.2), 68.2 + 5.5*math.sin(a) - zm) for a in [k*math.pi/36 for k in range(72)]])
        p.fill(YELLOW); c.set_fill_rule(cairo.FILL_RULE_WINDING)
        if num: number(p, 0, 68.7 - zm, 4.3, num, 1.13)
    return f

# ---- Where they go ----
LOGO_X = [(DOORS[0] + DOOR_W/2 + 1.5 + WINS[1][0] - 1.5)/2, (WINS[3][1] + 1.5 + DOORS[1] - DOOR_W/2 - 1.5)/2]
def side_marks(num, k):
    """(letter, x, z, function) for one side; k = -1 for the left side."""
    even = num % 2 == 0
    m = [("C", x, 97.8, side_logo) for x in LOGO_X]
    m += [("D", 36.5, 125.5, plate(num)), ("E", 108.5, 119.6, pride), ("F", AUTH_X, 117.5, authority), ("G", 296, 71, side_number(num))]
    m += [("H", x, 116.7, gap) for x in (213, 277, 736.4, 806.2 if even and k < 0 else 801.5)] + [("H", d + j*12.6, 104.8, gap) for d in DOORS for j in (-1, 1)]
    m += [("J", x, 115.2, black_sign) for x in (284.4, 729)] + [("K", x, 106, knock_in) for x in (208.7, 805.6)]
    m += [("L", d + j*12.6, 119, door_red) for d in DOORS for j in (-1, 1)] + [("M", x, 43, caution) for x in (216, 735.5)]
    m += [("N", d, FLOOR - 1.4, sill) for d in DOORS] + [("P", 26.5, 45, letter_f), ("S", 190.7, 42.6, arrow_sign)]
    if even: m.append(("Q", 798.1 if k < 0 else 810, 116.6, wheelchair))
    return m


# ---- Sheets ----
def note(c, x, y, txt, size=6, bold=False, col=(.35, .35, .35), align=0):
    c.select_font_face("Nimbus Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size); c.move_to(x - c.text_extents(txt).x_advance*align, y); c.set_source_rgb(*col); c.show_text(txt); c.new_path()

def ruler(c, x, y):
    for i in range(101): h = 3 if i % 10 == 0 else 2 if i % 5 == 0 else 1.2; c.move_to(x + i*MM, y); c.line_to(x + i*MM, y - h*MM)
    c.move_to(x, y); c.line_to(x + 100*MM, y); c.set_source_rgb(0, 0, 0); c.set_line_width(.3); c.stroke()
    for i in (0, 50, 100): note(c, x + i*MM, y + 3*MM, f"{i}" + (" mm: must measure 100 mm" if i == 100 else ""), 5.5)

def sheet(c, W_, groups, x0, y, right):
    """Rows of (letter, title, count, (w, h, function) in inches), at full size. Returns the y below the last."""
    gapy = 2.2*MM
    for g in groups:
        x, rowh = x0, 0
        for letter, name, n, (w, h, f) in g:
            wp, hp = w*IN, h*IN; gapx = 60*MM if w > 300 else 2.2*MM
            tw = max(len(f"{letter}  {name}")*2.75, 1)
            if x > x0 and x + max(wp, tw) > right: x = x0; y += rowh + gapy + 3*MM; rowh = 0
            note(c, x, y + 1.6*MM, f"{letter}  {name}", 5)
            yy = y + 2.8*MM
            start = x
            for i in range(n):
                if x + wp > right: x = start; yy += hp + gapy
                c.save(); c.translate(x + wp/2, yy + hp/2); c.scale(IN, IN); f(Pen(c)); c.restore()
                BOXES.append((letter, x, yy, x + wp, yy + hp)); x += wp + gapx
            rowh = max(rowh, yy + hp - y)
            x = max(x, start + tw) + 5*MM
        y += rowh + gapy + 2*MM
    return y

BOXES = []

def main():
    a = sys.argv[1] if len(sys.argv) > 1 else "9773"; n = int(a) if a.isdigit() else 0
    if not (9771 <= n <= 9890 or 9893 <= n <= 9946): sys.exit("LIRR M3s are 9771-9890 and 9893-9946")
    odd = n - 1 + n % 2; even = odd + 1; pair = f"{odd}-{even}"
    out = os.path.join(HERE, f"M3_decals_{pair}.pdf")
    PW, PH = 8.5*72, 11*72
    s = cairo.PDFSurface(out, PW, PH); s.set_metadata(cairo.PDFMetadata.TITLE, f"LIRR M3 decals, {pair}, HO 1:87.1"); c = cairo.Context(s)
    x0, right = 12*MM, PW - 12*MM
    note(c, x0, 12*MM, f"1  CLEAR FILM    LIRR M3 {pair}    HO 1:87.1    print at 100%", 8, True, INK)
    y = sheet(c, PW, [
        [("A", "front logo: 1 per car, 1 spare", 3, (31, 30.4, front_logo)), ("E", "flags and motto: 2 per car, 2 spare", 6, (32.6, 20, pride))],
        [("F", "over the windows: 2 per car, 1 spare", 5, (325, 4, authority))],
        [("G", f"{odd}: 2 sides, 1 blind end, 1 spare", 4, (15, 4.4, side_number(odd))), ("G", f"{even}: 2 sides, 1 blind end, 1 spare", 4, (15, 4.4, side_number(even)))],
        [("B", f"front {odd}, only over painted yellow", 2, (18, 4.6, front_number(odd))), ("B", f"front {even}, only over painted yellow", 2, (18, 4.6, front_number(even))), ("P", "F-end: 2 per car, 2 spare", 6, (3, 3.6, letter_f))],
    ], x0, 17*MM, right)
    ruler(c, x0, y + 8*MM); c.show_page()

    note(c, x0, 12*MM, f"2  WHITE FILM    LIRR M3 {pair}    HO 1:87.1    print at 100%    trim close to the color", 8, True, INK)
    bw = 2*max(joint_s(z) for z in BAND_Z)
    y = sheet(c, PW, [
        [("B", f"front band {odd}: 1, 1 spare", 2, (bw, BAND_Z[1]-BAND_Z[0], band(odd))), ("B", f"front band {even}: 1, 1 spare", 2, (bw, BAND_Z[1]-BAND_Z[0], band(even)))],
        [("C", "side logo: 4 per car, 2 spare", 10, (40, 22.8, side_logo))],
        [("D", f"plate {odd}: 2, 1 spare", 3, (16.4, 5.5, plate(odd))), ("D", f"plate {even}: 2, 1 spare", 3, (16.4, 5.5, plate(even))), ("Q", f"{even} only: 2, 1 spare", 3, (7.4, 7.6, wheelchair)), ("R", "blind end: 1 per car, 1 spare", 3, (9.2, 5, danger))],
        [("H", "gap signs: 16 per car, 8 of them on the door glass, 8 spare", 40, (7.8, 9.8, gap))],
        [("K", "beside the doors: 4 per car, 2 spare", 10, (16, 9, knock_in)), ("J", "beside the gap signs: 4 per car, 2 spare", 10, (5.2, 4.4, black_sign))],
        [("L", "top of the door glass: 8 per car, 4 spare", 20, (5.9, 2.7, door_red))],
        [("M", "skirt: 4 per car, 2 spare", 10, (8, 3.7, caution)), ("S", "skirt: 2 per car, 2 spare", 6, (10.8, 2.9, arrow_sign))],
        [("N", "door sills: 4 per car, 2 spare", 10, (54.4, 2.5, sill))],
    ], x0, 17*MM, right)
    ruler(c, x0, y + 8*MM); c.show_page()
    guide(s, c, odd, even)
    s.finish(); print(out)
    print(f"band {bw*25.4/SCALE:.1f} x {(BAND_Z[1]-BAND_Z[0])*25.4/SCALE:.1f} mm, {len(BOXES)} decals")

METAL, EDGE, GLASS, GRAY = (.80, .81, .82), (.40, .40, .42), (.33, .36, .40), (.72, .73, .74)
def badge(c, x, y, t, r=5.2):
    c.arc(x, y, r, 0, 7); c.set_source_rgb(.05, .22, .50); c.fill(); note(c, x, y + 2.3, t, 6.4, True, WHITE, .5)

def draw_side(c, x, y, k, num, side, tags, marks=None, nose=YELLOW):
    """x, y: the cab face or blind end at the left, and the rail. side -1 is the left side of the car, with the cab at the left."""
    fx = (lambda a: a) if side < 0 else (lambda a: L - a)
    c.save(); c.translate(x, y); c.scale(k, k); p = Pen(c, lambda a, z: (fx(a), z))
    def b(a0, a1, z0, z1, col, r=0): p.rrect((a0+a1)/2, (z0+z1)/2, a1-a0, z1-z0, r); p.fill(col, True); p.stroke(EDGE, .7)
    b(0, L, SILL, 153, METAL); b(0, JOINT, SILL, 153, GRAY)
    b(0, JOINT, BELT[0], BELT[1], nose)
    for z in (*BELT, DRIP): p.line([(JOINT, z), (L, z)], EDGE, .8)
    b(24, 49, 84, 119, GLASS, 3)
    for w in WINS: b(w[0], w[1], *WIN_Z, GLASS, 3)
    for d in DOORS:
        b(d-DOOR_W/2, d+DOOR_W/2, FLOOR, DOOR_T, METAL, 2.5); p.line([(d, FLOOR), (d, DOOR_T)], EDGE, .8)
        for j in (-1, 1): b(d+j*12.6-7.3, d+j*12.6+7.3, 88, 121.5, GLASS, 3)
    first = {}
    for letter, a, z, f in marks or side_marks(num, side):
        c.save(); c.translate(fx(a), -z); f(Pen(c)); c.restore(); first.setdefault(letter, (a, z))
    c.restore()
    for letter, (a, up) in tags.items():
        a1, z1 = first[letter]; zb = 170 if up else 24
        c.move_to(x + k*fx(a), y - k*zb); c.line_to(x + k*fx(a1), y - k*(z1 + (3 if up else -1.5))); c.set_source_rgb(.05, .22, .50); c.set_line_width(.6); c.stroke()
        badge(c, x + k*fx(a), y - k*zb, letter)

def draw_end(c, x, y, k, num, front):
    c.save(); c.translate(x, y); c.scale(k, k); p = Pen(c)
    zs = [SILL, 47, 55, 61, 70, 79, 95, 110, 131, 137, 142, 147, 150.6, 152.9, 154.6, 155.7]; hw = [57.5, 59.3, 61, 62.25, 62.7, 63, 62.4, 61, 58.4, 56.7, 53.4, 47, 39.3, 30, 20, 10]
    p.poly([(-h, z) for h, z in zip(hw, zs)] + [(h, z) for h, z in zip(hw[::-1], zs[::-1])]); p.fill(GRAY if front else METAL, True); p.stroke(EDGE, .7)
    def b(y0, z0, w, h, col, r=0): p.rrect(y0, z0, w, h, r); p.fill(col, True); p.stroke(EDGE, .6)
    if front:
        c.save(); c.translate(0, -sum(BAND_Z)/2)
        p.rrect(0, 0, 125.2, BAND_Z[1]-BAND_Z[0]); p.fill(YELLOW); number(p, 0, 68.7 - sum(BAND_Z)/2, 4.3, num, 1.13); c.restore()
        b(-33.8, 107, 36, 49.5, INK, 4); b(-34.9, 107, 26, 41.5, GLASS, 4)
        p.rrect(0, 92, 30.4, 79.5); p.stroke(EDGE, .7); b(0, 107.3, 30.4, 49, INK, 0); b(0, 107.6, 20, 41.5, GLASS, 4)
        for a in (-45, -32, 32, 45): p.circle(a, 68.2, 5); p.fill(GRAY, True); p.stroke(EDGE, .6); p.circle(a, 68.2, 3.4); p.fill(RED if abs(a) > 40 else WHITE)
        b(0, 145.5, 18.5, 11.5, INK, 2.5)
        for a in (-4.3, 4.3): p.circle(a, 145.5, 3.5); p.fill(WHITE)
        c.save(); c.translate(36.1, -117.6); front_logo(p); c.restore()
    else:
        b(0, 91, 60, 102, (.45, .45, .47)); b(0, 90, 31, 80, METAL, 2); b(0, 107, 20, 38, GLASS, 3)
        c.save(); c.translate(46, -81.5); side_number(num)(p); c.restore(); c.save(); c.translate(46, -56); danger(p); c.restore()
    c.restore()
    for letter, a, z, a1, z1 in ((("A", 72, 132, 46, 124), ("B", 74, 69, 56, 69)) if front else (("G", 74, 82, 55, 81.5), ("R", 74, 56, 51, 56))):
        c.move_to(x + k*a, y - k*z); c.line_to(x + k*a1, y - k*z1); c.set_source_rgb(.05, .22, .50); c.set_line_width(.6); c.stroke(); badge(c, x + k*a, y - k*z, letter)

def guide(s, c, odd, even):
    PW, PH = 11*72, 8.5*72
    s.set_size(PW, PH); x0 = 13*MM; k = .62
    note(c, x0, 12*MM, f"3  WHERE THEY GO    LIRR M3 {odd}-{even}", 10, True, INK); note(c, x0, 16.5*MM, "Left and right are the car's own, as you face the cab end from behind. A picture for placing, not for cutting.", 7)
    up, down = lambda a: (a, True), lambda a: (a, False)
    base = {"D": up(36), "E": up(108), "K": up(192), "L": up(225), "H": up(258), "J": up(292), "C": up(328), "F": up(508), "P": down(26), "S": down(165), "M": down(205), "N": down(244), "G": down(296)}
    for y, num, side, tags, label in ((172, odd, -1, base, f"{odd}, left side"), (276, odd, 1, {}, f"{odd}, right side"),
                                      (369, even, -1, {**base, "Q": up(770)}, f"{even}, left side"), (474, even, 1, {"Q": up(835)}, f"{even}, right side")):
        draw_side(c, x0, y, k, num, side, tags); note(c, x0 + L*k + 4*MM, y - 95*k, label, 8, True, INK); note(c, x0 + L*k + 4*MM, y - 95*k + 10, "cab at the left" if side < 0 else "cab at the right", 7)
    y = 556; k2 = k*1.1
    for i, (num, front, label) in enumerate(((odd, True, f"{odd} front"), (odd, False, f"{odd} blind end"), (even, True, f"{even} front"), (even, False, f"{even} blind end"))):
        x = x0 + 24*MM + i*49*MM; draw_end(c, x, y + 40*k2, k2, num, front); note(c, x, y + 8, label, 7, True, INK, .5)
    tx, ty = x0 + 200*MM, y - 27*MM
    for i, t in enumerate(("H and L also go on the door windows.", "Q is only on the even car.", "The logo C reads the same way on both sides:", "disc at the left.", "R, and G on the blind end, go to the right", "of the end door as you look at it.")): note(c, tx, ty + i*3.6*MM, t, 7, col=INK)
    c.show_page()

    PW, PH = 8.5*72, 11*72; s.set_size(PW, PH); y = 16*MM
    note(c, x0, y, "4  PAINT AND ORDER OF WORK", 12, True, INK)
    def head(t):
        nonlocal y
        y += 8.5*MM; note(c, x0, y, t, 9.5, True, INK); y += 1*MM
    def lines(*ts):
        nonlocal y
        for t in ts: y += 4.6*MM; note(c, x0, y, t, 8.3, col=INK)
    head("Paint before the decals")
    for col, part, what in ((METAL, "Body, roof, side doors, blind ends", "stainless steel; a little darker between the two mouldings and below them"),
                            (GRAY, "Cab end, ahead of the raised joint", "light gray"), (INK, "Panel round the engineer's window, and the storm door above the yellow", "black, from a little over the upper moulding to the top of the door"),
                            (YELLOW, "Cab front between the two mouldings", "yellow, or the band B on white film. Not needed under the band"),
                            (INK, "Headlight housing, grid mesh, underfloor, trucks", "black or very dark gray; grab irons and wheel treads steel"),
                            (RED, "Outer lamps on the front", "red; inner lamps and headlights silver or clear"), (YELLOW, "Thresholds of the side doors", "yellow, or the strips N"),
                            (SILVER, "Window frames on the sides", "bright metal"), ((.55, .12, .14), "Seats", "dark red and dark blue vinyl; end walls wood grain, walls beige, floor tan")):
        y += 5.6*MM; c.rectangle(x0, y - 3*MM, 6*MM, 3.8*MM); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(.3, .3, .3); c.set_line_width(.4); c.stroke()
        note(c, x0 + 9*MM, y, part, 8.3, True, INK); note(c, x0 + 9*MM, y + 3.1*MM, what, 7.4); y += 2.2*MM
    head("Printing")
    lines("Each sheet is less than half full: turn the film round and print a second set, or cut it in two.",
          "Print page 1 on clear and page 2 on white waterslide film, at 100% (\"actual size\"). The ruler on each page must measure 100 mm.",
          "Try both pages on plain paper first and hold the pieces against the shell.",
          "Inkjet: spray two or three coats of clear acrylic over the dry print, or the ink will run in the water. Laser: one light coat helps.",
          "Printers cannot print white. On clear film the white stripes of the flags show the body color.")
    head("Putting them on")
    lines("1. Decals need a gloss surface: spray the painted shell with gloss clear, or smooth silver, and let it dry.",
          "2. Trim close, above all on white film. Touch up white edges with a marker of the same color.",
          "3. Band B first. Punch out the four holes for the lamp rims. Start at the storm door and work round both corners. It fits between the mouldings",
          "    and stops just ahead of the cab joint. One raised handrail crosses it: slit the film there if it does not settle.",
          "4. Then A, C, D, E, F and G. F is one strip: its first and last letters are over the second and fourth windows. Cut it between the words if you like.",
          "5. The small signs last. Those for the door windows go on the clear glazing, not on the shell.",
          "6. Setting solution makes the film lie down over the raised lines. Finish with matt or satin clear.")
    head("What is copied from what")
    lines("The look from about 2009, when the triangular gap signs came, to 2024.",
          "Positions and sizes measured on photos of 9773, 9945, 9946, 9818 and 9825, good to about 2 in (0.6 mm).",
          "The wheelchair sign is on both even cars (9818, 9946) and on neither odd one (9773, 9945) in those photos.",
          "Side logo C is 40 in long instead of 43: the space ahead of the second door is flat for only that much on the model.",
          "The smallest print on the signs could not be read, and is drawn as plain lines. Not every car had every sign.",
          "The MTA logo and the names are trademarks of the Metropolitan Transportation Authority: for your own models.")
    c.show_page()

if __name__ == "__main__":
    main()
