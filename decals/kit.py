"""What decals_m2.py and decals_early.py share: logos of the older liveries, and a set of four pages made from a list of pieces.

The drawing tools come from decals.py, bands and logos of Metro-North from decals_mnr.py and decals_mnr_2001.py. Units are prototype inches.
"""
import math, os, sys
sys.dont_write_bytecode = True
import cairo
import decals as D, decals_mnr as M, decals_mnr_2001 as M1
from decals import MM, SCALE, INK, WHITE, L, DOORS
from decals_mnr import RUNS, Z0, Z1, ZM

LAMPS = (-45, -32, 32, 45)
BAND_W, BAND_H = 2*max(D.joint_s(z) for z in D.BAND_Z), Z1 - Z0
RUN_W = [b - a for a, b in RUNS]
RED = (.80, .11, .13)


def tint(f, col):
    """A piece of Metro-North's blue sets in another color."""
    def g(p):
        old = M.BLUE, M1.BLUE; M.BLUE = M1.BLUE = col
        try: f(p)
        finally: M.BLUE, M1.BLUE = old
    return g


# ---- Logos ----
SLATE, PLUM = (.31, .41, .51), (.33, .15, .34)
def two_tone(h, left=SLATE, right=PLUM, below=None):
    """The "M" of 1968 in two colors, h high and 1.145 h wide, drawn after an M2 at Westport in 1980. below: small words under it."""
    stroke = [(.205, 1), (.435, 1), (.667, 0), (.445, 0), (.312, .59), (.200, 0), (0, 0)]
    def f(p):
        p.poly([((.5725 - x)*h, (z - .5)*h) for x, z in stroke]); p.fill(right)            # the right half lies behind the left one
        p.poly([((x - .5725)*h, (z - .5)*h) for x, z in stroke]); p.fill(left)
        if below: p.text(0, -.5*h - 1.75, 1.35, below, INK, width=1.145*h)
    return f


TEAL, OLIVE, LEAF, GOLD = (.06, .22, .40), (.50, .49, .20), (.10, .40, .24), (.70, .62, .30)
def on_arc(p, r, h, txt, spread, top=True):
    """Capitals h tall round a circle, spread degrees from the first to the last. top: over the circle, else under it, both read upright."""
    c = p.c; c.select_font_face("Nimbus Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(h/.729)
    adv = [c.text_extents(ch).x_advance for ch in txt]; mid = [sum(adv[:i]) + adv[i]/2 for i in range(len(txt))]
    for ch, m in zip(txt, mid):
        a = math.radians(spread*((m - mid[0])/(mid[-1] - mid[0]) - .5)); e = c.text_extents(ch); c.save()
        if top: c.rotate(a); c.translate(0, -r)
        else: c.rotate(-a); c.translate(0, r)
        c.move_to(-e.width/2 - e.x_bearing, h/2); c.text_path(ch); c.restore()
    p.fill(WHITE)


def seal(d):
    """STATE OF CONNECTICUT: shield with three grape vines and the ribbon, simplified, after an M2 at Danbury."""
    def f(p):
        c = p.c; c.save(); c.scale(d/20, d/20)
        p.circle(0, 0, 10, 120); p.fill(TEAL)
        for r in (9.6, 6.65): p.circle(0, 0, r, 120); p.stroke(GOLD, .22)
        on_arc(p, 8.1, 1.75, "STATE OF", 78); on_arc(p, 8.1, 1.75, "CONNECTICUT", 138, False)
        half = [(0, -3.4), (1.3, -2.6), (2.3, -1.7), (2.6, -.2), (2.2, 1.5), (2.45, 2.7), (3.0, 3.7), (2.3, 4.0), (1.5, 3.3), (.7, 3.2), (0, 3.7)]
        out = half + [(-x, z) for x, z in half[-2:0:-1]]
        for x, z, r in ((0, 4.5, .8), (-.7, 4.1, .6), (.7, 4.1, .6), (2.7, .2, .55), (-2.7, .2, .55), (1.9, -2.3, .5), (-1.9, -2.3, .5)): p.circle(x, z, r, 24); p.fill(LEAF)
        p.poly(out); p.fill(WHITE, True); p.stroke(GOLD, .3)
        for x, z in ((-1.15, 1.2), (1.15, 1.2), (0, -1.5)):                                # vines
            p.line([(x - .75, z - 1.1), (x + .75, z - 1.1)], LEAF, .22); p.line([(x, z - 1.1), (x, z + 1.3)], LEAF, .2)
            for a, b, r in ((-.42, .9, .33), (.42, .9, .33), (-.4, -.3, .32), (.4, -.3, .32), (0, 1.35, .3)): p.circle(x + a, z + b, r, 16); p.fill(LEAF)
            for a, b in ((-.42, .3), (.42, .3)): p.circle(x + a, z + b, .2, 12); p.fill(PLUM)
        low = lambda x: -4.35 + .045*x*x                                                   # ribbon
        xs = [-4.6 + .46*i for i in range(21)]
        p.poly([(x, low(x) + .55) for x in xs] + [(x, low(x) - .55) for x in xs[::-1]]); p.fill(GOLD, True); p.stroke(OLIVE, .15)
        p.line([(x, low(x)) for x in xs[4:-4]], OLIVE, .28)
        c.restore()
    return f


def spaced(words, a, b, h=3.4):
    """Serif capitals spread evenly from x = a to b, as over the windows."""
    n = sum(len(w) for w in words) - 1 + 1.3*(len(words) - 1); step = (b - a - h)/n
    def f(p):
        x = a + h/2 - (a + b)/2
        for w in words:
            for ch in w: p.text(x, 0, h, ch, D.OLD, font="C059", bold=False); x += step
            x += 1.3*step
    return f


def side_band(i, col, num=None, at=None, k=-1, h=6.2):
    """at: (x, z) of the number. k: side of the car, since the cab is at the other end there."""
    a, b = RUNS[i]; x, z = at or ((a + b)/2, ZM)
    def f(p):
        p.box(0, 0, b - a, Z1 - Z0, col)
        if num: D.number(p, -k*(x - (a + b)/2), z - ZM, h, num, .89 if h > 5 else 1.01, WHITE)
    return f


def panel(col, emblem):
    """Beside the storm door: emblem over "Metro-North / Railroad" in white. emblem(p, x, z) in the space of decals_mnr's panel."""
    def f(p):
        disc = D.disc
        D.disc = lambda q, x, z, d, c: emblem(q, x, z, d)
        try: tint(M.panel, col)(p)
        finally: D.disc = disc
    return f


def small_words(txt, h, w, col=INK, back=None):
    def f(p):
        if back: p.box(0, 0, w + 1.6, h + 1.2, back)
        p.text(0, 0, h, txt, col, width=w)
    return f


def phone(p):
    p.box(0, 0, 6.2, 8, (.10, .25, .55), .3)
    p.line([(1.3, 2.4), (-.4, 1.7), (-.9, 0), (-.4, -1.7), (1.3, -2.4)], WHITE, 1.1)
    for z in (2.1, -2.1): p.box(1.1, z, 1.3, 1.7, WHITE, .2)


# ---- The pages ----
def draw_front(c, x, y, k, look, tags):
    """look: nose (color), stripes (bool), panel (color or None), black (bool), lamp (none, single, twin), marks [(y, z, function)]."""
    c.save(); c.translate(x, y); c.scale(k, k); p = D.Pen(c); nose = look["nose"]
    zs = [40, 47, 55, 61, 70, 79, 95, 110, 131, 137, 142, 147, 150.6, 152.9, 154.6, 155.7]; hw = [57.5, 59.3, 61, 62.25, 62.7, 63, 62.4, 61, 58.4, 56.7, 53.4, 47, 39.3, 30, 20, 10]
    p.poly([(-h, z) for h, z in zip(hw, zs)] + [(h, z) for h, z in zip(hw[::-1], zs[::-1])]); p.fill(D.GRAY, True); p.stroke(D.EDGE, .7)
    if look.get("panel"): p.poly(D.fillet([(-53.3, 79, 0), (53.3, 79, 0), (49.8, 133, 2.6), (-49.8, 133, 2.6)])); p.fill(look["panel"])
    if look.get("black"): p.poly(D.fillet([(-51, 83, 3), (15.2, 83, 0), (15.2, 133, 0), (-49, 133, 3)])); p.fill(INK)
    if look.get("half"): p.poly(D.fillet([(16.9, 80.5, 0), (53.3, 80.5, 0), (49.8, 133, 2.6), (16.9, 133, 0)])); p.fill(look["half"])
    p.poly([(-62.2, 59), (62.2, 59), (63, 79), (-63, 79)]); p.fill(nose)
    if look.get("stripes"):
        s0 = lambda z: .8 + .86*(77.5 - z)
        c.save(); p.poly([(-62.2, 59), (62.2, 59), (63, 79), (-63, 79)]); c.clip()
        for m in (-1, 1):
            c.save(); p.poly([(0, 50), (m*90, 50), (m*90, 90), (0, 90)]); c.clip()
            for n in range(-3, 8): p.poly([(m*(s0(z) + 10.5*n + w), z) for z, w in ((58, 0), (80, 0), (80, 5.3), (58, 5.3))]); p.fill(WHITE)
            c.restore()
        c.restore()
    for z in (59, 79): p.line([(-D.halfw(z), z), (D.halfw(z), z)], (.93, .93, .93), 1.4)
    for y0, z0, w in ((-34.9, 107, 28), (0, 107.6, 22)): p.rrect(y0, z0, w, 43.5, 4); p.fill(D.GLASS, True); p.stroke((.35, .35, .38), .8)
    p.rrect(0, 92, 30.4, 79.5); p.stroke(INK, .6)
    for a in LAMPS: p.circle(a, 68.2, 5); p.fill(D.GRAY, True); p.stroke(D.EDGE, .6); p.circle(a, 68.2, 3.4); p.fill(D.RED if abs(a) > 40 else WHITE)
    if look["lamp"] == "single": p.circle(0, 145.5, 5); p.fill(D.GRAY, True); p.stroke(INK, .8); p.circle(0, 145.5, 3.5); p.fill(WHITE)
    if look["lamp"] == "twin":
        p.box(0, 145.5, 18.5, 11.5, INK, 2.5)
        for a in (-4.3, 4.3): p.circle(a, 145.5, 3.5); p.fill(WHITE)
    for a, z, f in look["marks"]: c.save(); c.translate(a, -z); f(p); c.restore()
    c.restore()
    for letter, a, z, a1, z1 in tags:
        c.move_to(x + k*a, y - k*z); c.line_to(x + k*a1, y - k*z1); c.set_source_rgb(.05, .22, .50); c.set_line_width(.6); c.stroke(); D.badge(c, x + k*a, y - k*z, letter)


PRINTING = ("Print page 1 on clear and page 2 on white waterslide film, at 100% (\"actual size\"). The ruler on each page must measure 100 mm.",
            "Try both pages on plain paper first and hold the pieces against the shell. Print the swatch U first and match the paint to it.",
            "White is bare film: printers cannot print it. Inkjet needs two or three coats of clear acrylic over the dry print, laser one light coat.")
BANDS = ("the long pieces are 136 mm. Lay them in plenty of water, set one end and draw the rest straight along the moulding.",
         "    The cab end piece crosses the raised grab handle: let it settle over it, then paint the handle silver.",
         "    Painting the band and using only the number, cut from it, works too.")

def make(path, title, clear, white, rows, fronts, hints, paint, steps, sure, nose):
    """Writes the PDF. rows: (number, side, tags, marks, note, wins); fronts: (look, tags, caption)."""
    note = D.note; W, H = 8.5*72, 11*72; x0, right = 12*MM, 8.5*72 - 11.5*MM
    s = cairo.PDFSurface(path, W, H); s.set_metadata(cairo.PDFMetadata.TITLE, f"{title}, decals, HO 1:87.1"); c = cairo.Context(s); ends = []
    for n, film, groups in ((1, "CLEAR FILM", clear), (2, "WHITE FILM", white)):
        note(c, x0, 12*MM, f"{n}  {film}    {title.upper()}    HO 1:87.1    print at 100%" + ("    trim close to the color" if n == 2 else ""), 8, True, INK)
        y = D.sheet(c, W, groups, x0, 17*MM, right) + 7*MM; D.ruler(c, x0, y); ends.append(y/MM); c.show_page()
    if max(ends) > 272: raise SystemExit(f"{path}: the pieces run off the page, {ends}")

    s.set_size(11*72, 8.5*72); x0 = 13*MM; k = .62
    note(c, x0, 12*MM, f"3  WHERE THEY GO    {title.upper()}", 10, True, INK)
    note(c, x0, 16.5*MM, "Left and right are the car's own, as you face the cab end from behind. A picture for placing, not for cutting.", 7)
    for y, (num, side, tags, marks, extra, wins) in zip((172, 274, 376, 478), rows):
        old = D.WINS; D.WINS = wins or old
        try: D.draw_side(c, x0, y, k, num, side, tags, marks, nose)
        finally: D.WINS = old
        for i, t in enumerate((f"{num}, {'left' if side < 0 else 'right'} side", "cab at the left" if side < 0 else "cab at the right", extra)):
            note(c, x0 + L*k + 4*MM, y - 95*k + 10*i, t, 7 if i else 8, not i, INK if i != 1 else (.35, .35, .35))
    y, k2 = 558, k*1.05; x = x0 + 24*MM
    for look, tags, caption in fronts: draw_front(c, x, y + 40*k2, k2, look, tags); note(c, x, y + 8, caption, 7, True, INK, .5); x += 54*MM
    for i, t in enumerate(hints): note(c, x - 24*MM, y - 25*MM + i*3.9*MM, t, 7.5, not i, INK)
    c.show_page()

    s.set_size(W, H); x0 = 12*MM; y = 16*MM; note(c, x0, y, "4  PAINT AND ORDER OF WORK", 12, True, INK)
    def part(head, lines):
        nonlocal y
        y += 8.5*MM; note(c, x0, y, head, 9.5, True, INK); y += 1*MM
        for t in lines: y += 4.6*MM; note(c, x0, y, t, 8.3, col=INK)
    part("Paint before the decals", ())
    for col, what, how in paint:
        y += 5.6*MM; c.rectangle(x0, y - 3*MM, 6*MM, 3.8*MM); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(.3, .3, .3); c.set_line_width(.4); c.stroke()
        note(c, x0 + 9*MM, y, what, 8.3, True, INK); note(c, x0 + 9*MM, y + 3.1*MM, how, 7.4); y += 2.2*MM
    part("Printing", PRINTING); part("Putting them on", steps); part("How sure this is", sure)
    if y > 270*MM: raise SystemExit(f"{path}: page 4 is too long")
    for n in (steps, sure, hints, PRINTING):
        for t in n:
            c.set_font_size(8.3 if n is not hints else 7.5)
            if n is not hints and c.text_extents(t).width > W - 22*MM: raise SystemExit(f"{path}: line too long: {t}")
    c.show_page(); s.finish(); print(f"{path}: sheets end at {ends[0]:.0f} and {ends[1]:.0f} of 279 mm")
