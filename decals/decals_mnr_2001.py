#!/usr/bin/env python3
"""Waterslide decals for one married pair of Metro-North M3As as they looked about 2001, HO 1:87.1.

    python3 decals/decals_mnr_2001.py [car number, default 8023]      # needs pycairo

The "M" ball with "Metro-North Commuter Railroad" and a plain blue nose, before the chevrons; also the front panel and
side logos for a car that already had the MTA disc. Writes decals/M3A_2001_decals_<even>-<odd>.pdf, four US Letter
pages, to print at 100%: 1 for clear film, 2 for white film, 3 where everything goes, 4 painting and order of work.
Drawing tools come from decals.py, bands and later logos from decals_mnr.py. Units are prototype inches here too.
"""
import math, os, sys
sys.dont_write_bytecode = True
import cairo
import decals as D, decals_mnr as M
from decals import MM, SCALE, INK, WHITE, RED, L, DOORS
from decals_mnr import BLUE, Z0, Z1, ZM, RUNS

NAME = ("Metro-North", "Commuter", "Railroad")


def ball(d):
    """White M in a blue ball, after the front of an M2."""
    def f(p):
        p.circle(0, 0, d/2, 120); p.fill(BLUE)
        half = [(-.285, .385), (-.155, .385), (0, -.005)]                                  # outside top, inside top, notch
        foot = [(.405, -.285), (.262, -.285), (.158, .115), (.073, -.285)]                 # right foot, inner slope, middle foot
        pts = half + [(-x, z) for x, z in half[1::-1]] + foot + [(-x, z) for x, z in foot[::-1]]
        p.poly([(x*d, z*d) for x, z in pts]); p.fill(WHITE)
    return f


def words(w, cap, pitch):
    """The three slanted lines, "Metro-North" w wide, round the middle of the block."""
    def f(p):
        c = p.c; c.save(); c.select_font_face("Nimbus Sans", cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_BOLD); c.set_font_size(cap/.729)
        k = w / c.text_extents(NAME[0]).width
        for i, t in enumerate(NAME):
            c.save(); c.translate(-w/2, pitch*(i - 1) + cap/2); c.scale(k, 1); c.move_to(-c.text_extents(t).x_bearing, 0); c.text_path(t); c.restore()
        c.restore(); p.fill(BLUE)
    return f


FRONT_BALL, SIDE_BALL = ball(19), ball(24.5)
FRONT_WORDS, SIDE_WORDS = words(24, 3.1, 3.7), words(37, 4.5, 5.2)


def front_band(p):
    """Plain blue, unrolled round the cab, with holes for the rims of the lamps."""
    c = p.c; zs = [Z0 + (Z1 - Z0)*i/10 for i in range(11)]; c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    p.poly([(D.joint_s(z), z - ZM) for z in zs] + [(-D.joint_s(z), z - ZM) for z in zs[::-1]])
    for y in (-45, -32, 32, 45): p.poly([(D.front_s(y + 5.5*math.cos(a), 68.2), 68.2 + 5.5*math.sin(a) - ZM) for a in [k*math.pi/36 for k in range(72)]])
    p.fill(BLUE); c.set_fill_rule(cairo.FILL_RULE_WINDING)


def plate(num):
    def f(p): p.box(0, 0, 16.4, 5.5, INK, 1.4); p.box(0, 0, 15.2, 4.5, D.CREAM, 1.0); D.number(p, 0, 0, 3.3, num, .98)
    return f


def gap(p):
    """Yellow diamond on the glass of the doors, used from 1990 to 2009."""
    p.poly(D.fillet([(0, 3.4, .35), (3.1, 0, .35), (0, -3.4, .35), (-3.1, 0, .35)])); p.fill((.98, .72, .08))
    for z, t, w in ((.95, "WATCH", 3.3), (-.35, "THE", 1.85), (-1.6, "GAP", 1.9)): p.text(0, z, .95, t, INK, width=w)


# Seen from outside, on both sides of the car: ball left of each door, name right of it. Each in the middle of its flat space
SPACES = [(177.4, 218), (271, 316.4), (700.6, 741), (794, 841)]
MID = [(a + b)/2 for a, b in SPACES]
def side_marks(num, k, later=False):
    """(letter, x, z, function) for one side; k = -1 for the left side. later: with the MTA disc."""
    m = [("B", (a + b)/2, ZM, M.side_band(i, num if i == 1 else None)) for i, (a, b) in enumerate(RUNS)]
    if later: m += [("Y", x, 98.5, M.side_logo) for x in M.LOGO_X]
    else:
        first, second = (0, 1) if k < 0 else (1, 0)
        m += [("C", MID[first + i], 98.5, SIDE_BALL) for i in (0, 2)] + [("G", MID[second + i], 98, SIDE_WORDS) for i in (0, 2)] + [("E", D.AUTH_X, 117.5, D.authority)]
    return m + [("D", 36.5, 125.5, plate(num))] + [("H", d + j*12.6, 95.2, gap) for d in DOORS for j in (-1, 1)]


BALL_Y, BALL_Z, WORDS_Y, WORDS_Z = 39.4, 121.8, 38.5, 102
def draw_front(c, x, y, k, tags, later=False):
    c.save(); c.translate(x, y); c.scale(k, k); p = D.Pen(c)
    zs = [40, 47, 55, 61, 70, 79, 95, 110, 131, 137, 142, 147, 150.6, 152.9, 154.6, 155.7]; hw = [57.5, 59.3, 61, 62.25, 62.7, 63, 62.4, 61, 58.4, 56.7, 53.4, 47, 39.3, 30, 20, 10]
    p.poly([(-h, z) for h, z in zip(hw, zs)] + [(h, z) for h, z in zip(hw[::-1], zs[::-1])]); p.fill(D.GRAY, True); p.stroke(D.EDGE, .7)
    p.poly([(-62.2, 59), (62.2, 59), (63, 79), (-63, 79)]); p.fill(BLUE)
    p.poly(D.fillet([(-51, 83, 3), (15.2, 83, 0), (15.2, 133, 0), (-49, 133, 3)])); p.fill(INK)
    if later: p.poly(D.fillet([(16.9, 80.5, 0), (53.3, 80.5, 0), (49.8, 133, 2.6), (16.9, 133, 0)])); p.fill(BLUE)
    for z in (59, 79): p.line([(-D.halfw(z), z), (D.halfw(z), z)], (.93, .93, .93), 1.4)
    for y0, z0, w in ((-34.9, 107, 28), (0, 107.6, 22)): p.rrect(y0, z0, w, 43.5, 4); p.fill(D.GLASS, True); p.stroke((.35, .35, .38), .8)
    p.rrect(0, 92, 30.4, 79.5); p.stroke(INK, .6)
    for a in (-45, -32, 32, 45): p.circle(a, 68.2, 5); p.fill(D.GRAY, True); p.stroke(D.EDGE, .6); p.circle(a, 68.2, 3.4); p.fill(RED if abs(a) > 40 else WHITE)
    p.circle(0, 145.5, 5); p.fill(D.GRAY, True); p.stroke(INK, .8); p.circle(0, 145.5, 3.5); p.fill(WHITE)
    if later: D.disc(p, 24.7, 123, 16.8, WHITE); p.text(18, 111.7, 3.6, "Metro-North", WHITE, align=0, width=27); p.text(18, 106.4, 3.6, "Railroad", WHITE, align=0, width=17.9)
    else:
        for f, a, z in ((FRONT_BALL, BALL_Y, BALL_Z), (FRONT_WORDS, WORDS_Y, WORDS_Z)): c.save(); c.translate(a, -z); f(p); c.restore()
    c.restore()
    for letter, a, z, a1, z1 in tags:
        c.move_to(x + k*a, y - k*z); c.line_to(x + k*a1, y - k*z1); c.set_source_rgb(.05, .22, .50); c.set_line_width(.6); c.stroke(); D.badge(c, x + k*a, y - k*z, letter)


def guide(s, c, even, odd):
    PW, PH = 11*72, 8.5*72; note = D.note
    s.set_size(PW, PH); x0 = 13*MM; k = .62
    note(c, x0, 12*MM, f"3  WHERE THEY GO    METRO-NORTH M3A {even}-{odd}, ABOUT 2001", 10, True, INK)
    note(c, x0, 16.5*MM, "Left and right are the car's own, as you face the cab end from behind. A picture for placing, not for cutting.", 7)
    up, down = lambda a: (a, True), lambda a: (a, False)
    rows = ((168, even, -1, False), (270, even, 1, False), (372, odd, 1, False), (474, odd, -1, True))
    for y, num, side, later in rows:
        tags = {"D": up(36), "B": down(120), "H": down(220)}
        tags.update({"Y": up(180)} if later else {"C": up(195 if side < 0 else 330), "G": up(330 if side < 0 else 195), "E": up(508)})
        D.draw_side(c, x0, y, k, num, side, tags, side_marks(num, side, later), BLUE)
        note(c, x0 + L*k + 4*MM, y - 95*k, f"{num}, {'left' if side < 0 else 'right'} side", 8, True, INK)
        note(c, x0 + L*k + 4*MM, y - 95*k + 10, "cab at the left" if side < 0 else "cab at the right", 7)
        if later: note(c, x0 + L*k + 4*MM, y - 95*k + 20, "with the later logos", 7, col=INK)
    y, k2 = 556, k*1.05
    draw_front(c, x0 + 24*MM, y + 40*k2, k2, (("T", 74, 126, 47, 122), ("V", 75, 101, 50, 101), ("A", 75, 69, 58, 69)))
    draw_front(c, x0 + 78*MM, y + 40*k2, k2, (("X", 74, 120, 47, 116), ("A", 75, 69, 58, 69)), True)
    note(c, x0 + 24*MM, y + 8, "front", 7, True, INK, .5); note(c, x0 + 78*MM, y + 8, "front with the later logo", 7, True, INK, .5)
    for i, t in enumerate(("Two looks, both without chevrons. Dress both cars of the pair alike:",
                           "M ball: T, V, C, G and E.  Later logo: X and Y instead.  A, B, D and H go on both.",
                           "The ball C is left of each door and the name G right of it, on both sides of the car.",
                           "The front has no number. The black round the front windows is paint.",
                           "The band B comes in three pieces per side; the long one has the number.",
                           "H goes on the glass of the doors. The blind ends are plain: no photo was found.",
                           "The model has the LIRR's twin headlights. The M3A has a single round one.")):
        note(c, x0 + 110*MM, y - 25*MM + i*3.9*MM, t, 7.5, i == 0, INK)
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
    for col, part, what in ((M.STEEL, "Body, roof, side doors, door sills, blind ends", "stainless steel. The mouldings above and below the side band are bright"),
                            ((.86, .86, .85), "Cab end, ahead of the raised joint", "light silver gray, also beside and below the storm door"),
                            (INK, "Storm door above the blue band, and round the engineer's window", "black or very dark gray, up to the top of the door, 2 to 3 in (0.8 mm) past the window frame"),
                            (BLUE, "Nose between the mouldings", "band A, or paint it with swatch U as a guide. The mouldings themselves stay bright"),
                            (INK, "Underfloor and trucks", "black or very dark gray"),
                            (RED, "Outer lamps on the front", "red; inner lamps and headlight silver or clear"),
                            (D.SILVER, "Window frames on the sides", "bright metal")):
        y += 5.6*MM; c.rectangle(x0, y - 3*MM, 6*MM, 3.8*MM); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(.3, .3, .3); c.set_line_width(.4); c.stroke()
        note(c, x0 + 9*MM, y, part, 8.3, True, INK); note(c, x0 + 9*MM, y + 3.1*MM, what, 7.4); y += 2.2*MM
    head("Printing")
    lines("Print page 1 on clear and page 2 on white waterslide film, at 100% (\"actual size\"). The ruler on each page must measure 100 mm.",
          "Try both pages on plain paper first and hold the pieces against the shell.",
          "Print the blue swatch U first and match the paint to it. Different printers give different blues.",
          "White is bare film: printers cannot print it. Inkjet needs two or three coats of clear acrylic over the dry print, laser one light coat.")
    head("Putting them on")
    lines("1. Decals need a gloss surface: spray the painted shell with gloss clear, or smooth silver, and let it dry.",
          "2. Trim to the edge of the color. Cut the balls round, just inside the blue, and touch up white edges with a blue marker.",
          "3. A: punch out the four holes for the lamp rims. Start in the middle of the storm door, then work round both corners.",
          "    One raised handrail crosses it: slit the film there if it does not settle.",
          "4. T goes opposite the engineer, just below the top of the storm door; V below it. With the later logo, X covers that whole space,",
          "    from the groove of the door outward, just above the moulding.",
          "5. B: the long pieces are 136 mm. Lay them in plenty of water, set one end and draw the rest straight along the moulding.",
          "    The cab end piece crosses the raised grab handle: let it settle over it, then paint the handle silver.",
          "    Painting the band and using only the number, cut from B, works too.",
          "6. Then C, G, E and D. H goes on the clear glazing of the doors, not on the shell.",
          "7. Setting solution, then matt or satin clear.")
    head("How sure this is")
    lines("No dated photo of an M3A from 1997-2005 was found. The look is put together from these:",
          "Ball, name and front: a Metro-North M2 with the same body, still in this look in 2009, and the side of another M2 in 1994.",
          "Places on the sides, and E: Rapido's artwork for its M3A with headlight, which has this look. E was seen nowhere else.",
          "The later logo with a plain blue nose: photo of an M3A at Croton-Harmon, August 2006.",
          "In 2001 there were probably cars of both kinds: sources put the change of logo at about 1998 and in the mid-2000s.",
          "Other small signs are left out, because none are documented for that time.",
          "The logos and names are trademarks of the Metropolitan Transportation Authority: for your own models.")
    c.show_page()


def main():
    a = sys.argv[1] if len(sys.argv) > 1 else "8023"; n = int(a) if a.isdigit() else -1
    if not 8000 <= n <= 8141: sys.exit("Metro-North M3As are 8000-8141")
    even = n - n % 2; odd = even + 1; pair = f"{even}-{odd}"; note = D.note
    out = os.path.join(D.HERE, f"M3A_2001_decals_{pair}.pdf")
    PW, PH = 8.5*72, 11*72; x0, right = 12*MM, PW - 11.5*MM
    s = cairo.PDFSurface(out, PW, PH); s.set_metadata(cairo.PDFMetadata.TITLE, f"Metro-North M3A decals, about 2001, {pair}, HO 1:87.1"); c = cairo.Context(s)
    note(c, x0, 12*MM, f"1  CLEAR FILM    METRO-NORTH M3A {pair}, ABOUT 2001    HO 1:87.1    print at 100%", 8, True, INK)
    y = D.sheet(c, PW, [[("G", "name, sides: 4 per car, 2 spare", 10, (37.4, 15.4, SIDE_WORDS))],
                        [("V", "name, front: 1 per car, 2 spare", 4, (24.4, 11, FRONT_WORDS))],
                        [("E", "over the windows: 2 per car, 1 spare", 5, (D.WORDS[2][2] - D.WORDS[0][1], 4.2, D.authority))],
                        [("Y", "later side logo, instead of C, G and E: 4 per car, 2 spare", 10, (38.8, 12.4, lambda p: (p.c.translate(0, -1.3), M.side_logo(p))))]], x0, 17*MM, right)
    D.ruler(c, x0, y + 8*MM); c.show_page()

    note(c, x0, 12*MM, f"2  WHITE FILM    METRO-NORTH M3A {pair}, ABOUT 2001    HO 1:87.1    print at 100%    trim close to the color", 8, True, INK)
    bw, bh = 2*max(D.joint_s(z) for z in D.BAND_Z), Z1 - Z0; w = [b - a for a, b in RUNS]
    y = D.sheet(c, PW, [
        [("A", "front band: 1 per car, 2 spare", 4, (bw, bh, front_band))],
        [("C", "ball, sides: 4 per car, 2 spare", 10, (24.5, 24.5, SIDE_BALL)), ("T", "ball, front: 1 per car, 2 spare", 4, (19, 19, FRONT_BALL))],
        [("X", "later front panel, instead of T and V: 1 per car, 2 spare", 4, (M.P_W, M.P_H, M.panel)), ("U", "swatch, to match paint", 1, (130, 14, M.swatch))],
        [("B", f"side band {even}, between the doors: 2, 1 spare", 3, (w[1], bh, M.side_band(1, even)))],
        [("B", f"side band {odd}, between the doors: 2, 1 spare", 3, (w[1], bh, M.side_band(1, odd)))],
        [("B", "side band, cab end: 2 per car, 2 spare", 6, (w[0], bh, M.side_band(0)))],
        [("B", "side band, blind end: 2 per car, 2 spare", 6, (w[2], bh, M.side_band(2)))],
        [("D", f"plate {even}: 2, 1 spare", 3, (16.4, 5.5, plate(even))), ("D", f"plate {odd}: 2, 1 spare", 3, (16.4, 5.5, plate(odd)))],
        [("H", "gap signs for the door glass: 8 per car, 4 spare", 20, (6.2, 6.8, gap))],
    ], x0, 17*MM, right)
    D.ruler(c, x0, y + 6*MM); c.show_page()
    guide(s, c, even, odd); s.finish(); print(out)
    print(f"front band {bw*25.4/SCALE:.1f} mm, side bands {[round(v*25.4/SCALE, 1) for v in w]}, sheet 2 ends at {(y + 6*MM)/MM:.0f} of 279 mm")


if __name__ == "__main__":
    main()
