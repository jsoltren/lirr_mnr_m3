#!/usr/bin/env python3
"""Waterslide decals for one married pair of Metro-North M3As, HO 1:87.1.

    python3 decals/decals_mnr.py [car number, default 8023]      # needs pycairo

Give either car of the pair. Writes decals/M3A_decals_<even>-<odd>.pdf, four US Letter pages, to print at 100%:
1 for clear film, 2 for white film, 3 where everything goes, 4 painting and order of work.
The drawing tools, numerals and MTA disc come from decals.py, the LIRR set. Units are prototype inches here too.
"""
import math, os, sys
sys.dont_write_bytecode = True
import cairo
import decals as D
from decals import MM, IN, SCALE, INK, WHITE, RED, ORANGE, TRIM, JOINT, DOORS, L

BLUE, GOLD, PINK, STEEL = (.05, .19, .50), (.98, .75, .12), (.97, .93, .92), (.80, .81, .82)
Z0, Z1 = D.BAND_Z                                  # between the mouldings
ZM = (Z0 + Z1) / 2
CUT = (.70, .70, .72)                              # hairline round pieces with white edges

# Side band: the flat stretches of the shell between the cab joint, the door frames and the blind end, .3 in clear of each
RUNS = [(JOINT + TRIM + .3, DOORS[0] - 29.8), (DOORS[0] + 27.0, DOORS[1] - 29.8), (DOORS[1] + 27.0, L - .5)]


def side_band(i, num=None):
    a, b = RUNS[i]
    def f(p):
        p.box(0, 0, b - a, Z1 - Z0, BLUE)
        if num: D.number(p, 0, 0, 6.2, num, .89, WHITE)
    return f


def front_band():
    """Chevrons, unrolled round the cab: white stripes 5.3 wide every 10.5, rising to the middle. Holes for the rims of the lamps."""
    def f(p):
        c = p.c; zs = [Z0 + (Z1 - Z0)*i/10 for i in range(11)]
        def outline(): p.poly([(D.joint_s(z), z - ZM) for z in zs] + [(-D.joint_s(z), z - ZM) for z in zs[::-1]])
        def holes():
            for y in (-45, -32, 32, 45): p.poly([(D.front_s(y + 5.5*math.cos(a), 68.2), 68.2 + 5.5*math.sin(a) - ZM) for a in [k*math.pi/36 for k in range(72)]])
        c.save(); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); outline(); holes(); c.clip()
        outline(); p.fill(BLUE)
        s0 = lambda z: .8 + .86*(77.5 - z)
        for m in (-1, 1):
            c.save(); p.poly([(-m*.1, -20), (m*90, -20), (m*90, 20), (-m*.1, 20)]); c.clip()
            for n in range(-3, 7):
                wide = 5.3 if n < 6 else 15         # the last one fills the corner at the cab joint
                p.poly([(m*(s0(z) + 10.5*n + w), z - ZM) for z, w in ((Z0 - 1, 0), (Z1 + 1, 0), (Z1 + 1, wide), (Z0 - 1, wide))]); p.fill(WHITE)
            c.restore()
        c.restore(); outline(); p.stroke(CUT, .3); holes(); p.stroke(CUT, .3)
    return f


# Blue panel beside the storm door, opposite the engineer, with the logo in white. Up to where the face starts to curve back
P_IN, P_Z0, P_Z1 = 16.9, D.BELT[1] + TRIM + .25, 132.8
def p_out(z): return .845 * D.halfw(z)
P_S0, P_S1 = P_IN, D.front_s(p_out(P_Z0), P_Z0)
P_W, P_H = P_S1 - P_S0, P_Z1 - P_Z0
def panel(p):
    s = lambda y, z: D.front_s(y, z) - (P_S0 + P_S1)/2
    zm = (P_Z0 + P_Z1)/2; side = [P_Z0 + (P_Z1 - P_Z0)*i/8 for i in range(9)]
    p.poly(D.fillet([(s(P_IN, P_Z0), P_Z0 - zm, 0)] + [(s(p_out(z), z), z - zm, 2.6 if z == side[-1] else 0) for z in side] + [(s(P_IN, P_Z1), P_Z1 - zm, 0)])); p.fill(BLUE)
    x = P_S0 + 1.1 - (P_S0 + P_S1)/2
    D.disc(p, x + 6.7, 123.0 - zm, 16.8, WHITE)
    p.text(x, 111.7 - zm, 3.6, "Metro-North", WHITE, align=0, width=27); p.text(x, 106.4 - zm, 3.6, "Railroad", WHITE, align=0, width=17.9)


def side_logo(p):                                  # 38.6 long: the flat space between window and door is 40.6
    D.disc(p, -19.3 + 4.1, 0, 9.6, BLUE)
    p.text(-19.3 + 11.2, 0, 3.2, "Metro-North", BLUE, align=0, width=27.3); p.text(-19.3 + 11.2, -5.1, 3.2, "Railroad", BLUE, align=0, width=17.9)

def plate(num):
    def f(p): p.box(0, 0, 16.4, 5.5, INK, 1.4); p.box(0, 0, 15.2, 4.5, WHITE, 1.0); D.number(p, 0, 0, 3.3, num, .98)
    return f

def shield(p):                                     # rounded triangle, point down; its print is not legible
    p.poly(D.fillet([(-2.7, 2.2, 1.0), (2.7, 2.2, 1.0), (0, -3.0, .9)])); p.fill(GOLD); p.box(0, .6, 3.4, .3, (.55, .30, .05))

def strip(p):                                      # orange, two lines
    p.box(0, 0, 18, 5, ORANGE, .2)
    for z in (1.1, -1.0): p.box(0, z, 15, .45, (.55, .28, .05))

def skirt_orange(p): p.box(0, 0, 13.5, 2.6, ORANGE, .2); p.box(0, .5, 11, .3, (.55, .28, .05)); p.box(0, -.5, 11, .3, (.55, .28, .05))
def skirt_red(p):
    p.box(0, 0, 9, 3.2, PINK, .2)
    for z, w in ((.8, 7), (0, 7.4), (-.8, 6)): p.box(0, z, w, .35, RED)

def wheelchair(p): p.c.save(); p.c.scale(.62, .62); D.wheelchair(p); p.c.restore()
def swatch(p): p.box(0, 0, 130, 14, BLUE)

LOGO_X = (197.7, 817.5)
def side_marks(num, k):
    """(letter, x, z, function) for one side; k = -1 for the left side."""
    chair = num % 2 == 0 and k > 0                 # seen on the right side of 8010
    m = [("B", (a + b)/2, ZM, side_band(i, num if i == 1 else None)) for i, (a, b) in enumerate(RUNS)]
    m += [("C", x, 98.5, side_logo) for x in LOGO_X] + [("D", 36.5, 125.5, plate(num)), ("P", 26.5, 45, D.letter_f)]
    m += [("H", x, 116.9, D.gap) for x in (213, 277, 736.4, 801.5)] + [("H", d + j*12.6, 95.2, D.gap) for d in DOORS for j in (-1, 1)]
    m += [("J", 277, 104.1 if chair else 107.6, shield), ("J", 736.4, 107.6, shield), ("K", 508.5 + k*16.8, 83, strip)]
    m += [("M", x, 42.6, skirt_orange) for x in (194, 750)] + [("S", 783, 42.6, skirt_red)]
    if chair: m.append(("Q", 277, 109.4, wheelchair))
    return m


def draw_front(c, x, y, k, tags):
    c.save(); c.translate(x, y); c.scale(k, k); p = D.Pen(c)
    zs = [40, 47, 55, 61, 70, 79, 95, 110, 131, 137, 142, 147, 150.6, 152.9, 154.6, 155.7]; hw = [57.5, 59.3, 61, 62.25, 62.7, 63, 62.4, 61, 58.4, 56.7, 53.4, 47, 39.3, 30, 20, 10]
    p.poly([(-h, z) for h, z in zip(hw, zs)] + [(h, z) for h, z in zip(hw[::-1], zs[::-1])]); p.fill(D.GRAY, True); p.stroke(D.EDGE, .7)
    p.poly(D.fillet([(-53.3, 58, 0), (53.3, 58, 0), (53.3, 79, 0), (49.8, 133, 2.6), (-49.8, 133, 2.6), (-53.3, 79, 0)])); p.fill(BLUE)
    s0 = lambda z: .8 + .86*(77.5 - z)
    c.save(); p.poly([(-62.2, 59), (62.2, 59), (63, 79), (-63, 79)]); c.clip(); p.poly([(-70, 59), (70, 59), (70, 79), (-70, 79)]); p.fill(BLUE)
    for m in (-1, 1):
        c.save(); p.poly([(0, 50), (m*90, 50), (m*90, 90), (0, 90)]); c.clip()
        for n in range(-3, 8): p.poly([(m*(s0(z) + 10.5*n + w), z) for z, w in ((58, 0), (80, 0), (80, 5.3), (58, 5.3))]); p.fill(WHITE)
        c.restore()
    c.restore()
    def b(y0, z0, w, h, col, r=0): p.rrect(y0, z0, w, h, r); p.fill(col, True); p.stroke(INK, 1.6)
    b(-34.9, 107, 28, 43.5, D.GLASS, 4); b(0, 107.6, 22, 43.5, D.GLASS, 4)
    p.rrect(0, 92, 30.4, 79.5); p.stroke(INK, .6)
    for a in (-45, -32, 32, 45): p.circle(a, 68.2, 5); p.fill(D.GRAY, True); p.stroke(D.EDGE, .6); p.circle(a, 68.2, 3.4); p.fill(RED if abs(a) > 40 else WHITE)
    p.circle(0, 145.5, 5); p.fill(D.GRAY, True); p.stroke(INK, .8); p.circle(0, 145.5, 3.5); p.fill(WHITE)
    D.disc(p, 24.7, 123, 16.8, WHITE); p.text(18, 111.7, 3.6, "Metro-North", WHITE, align=0, width=27); p.text(18, 106.4, 3.6, "Railroad", WHITE, align=0, width=17.9)
    c.restore()
    for letter, a, z, a1, z1 in tags:
        c.move_to(x + k*a, y - k*z); c.line_to(x + k*a1, y - k*z1); c.set_source_rgb(.05, .22, .50); c.set_line_width(.6); c.stroke(); D.badge(c, x + k*a, y - k*z, letter)


def guide(s, c, even, odd):
    PW, PH = 11*72, 8.5*72; note = D.note
    s.set_size(PW, PH); x0 = 13*MM; k = .62
    note(c, x0, 12*MM, f"3  WHERE THEY GO    METRO-NORTH M3A {even}-{odd}", 10, True, INK)
    note(c, x0, 16.5*MM, "Left and right are the car's own, as you face the cab end from behind. A picture for placing, not for cutting.", 7)
    up, down = lambda a: (a, True), lambda a: (a, False)
    base = {"D": up(36), "C": up(180), "H": up(277), "J": up(320), "K": up(492), "P": down(26), "B": down(120), "M": down(194), "S": down(800)}
    for y, num, side, tags in ((172, even, -1, base), (276, even, 1, {"Q": up(320)}), (369, odd, -1, base), (474, odd, 1, {})):
        D.draw_side(c, x0, y, k, num, side, tags, side_marks(num, side), BLUE)
        note(c, x0 + L*k + 4*MM, y - 95*k, f"{num}, {'left' if side < 0 else 'right'} side", 8, True, INK)
        note(c, x0 + L*k + 4*MM, y - 95*k + 10, "cab at the left" if side < 0 else "cab at the right", 7)
    y, k2 = 556, k*1.1
    draw_front(c, x0 + 30*MM, y + 40*k2, k2, (("T", 74, 120, 47, 116), ("A", 75, 69, 58, 69)))
    note(c, x0 + 30*MM, y + 8, "front, both cars", 7, True, INK, .5)
    for i, t in enumerate(("The front has no number.", "A is the band with the chevrons, T the panel with the logo. The blue round the two windows is paint.",
                           "The band B comes in three pieces per side; the long one has the number. It leaves the door frames free.",
                           "The logo C reads the same way on both sides: disc at the left.", "H also goes low on the door windows.",
                           f"Q was seen on one even car, on the right side behind the first door: only there on {even}.",
                           "The blind ends are left plain: no photo of them was found.",
                           "The model has the LIRR's twin headlights. The M3A has a single round one, as drawn here.")):
        note(c, x0 + 62*MM, y - 27*MM + i*3.9*MM, t, 7.5, col=INK)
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
    for col, part, what in ((STEEL, "Body, roof, side doors, door sills, blind ends", "stainless steel. The mouldings above and below the side band are bright"),
                            ((.86, .86, .85), "Cab end, ahead of the raised joint", "light silver gray"),
                            (BLUE, "Cab front above the chevrons: storm door, and round the engineer's window", "dark blue like the decals, from the upper moulding to the top of the door, 2 to 3 in (0.8 mm) past the window frame"),
                            (BLUE, "Both mouldings across the cab front", "the same blue; along the sides they stay bright"),
                            (INK, "Rubber frames of the front windows, underfloor, trucks", "black or very dark gray"),
                            (RED, "Outer lamps on the front", "red; inner lamps and headlight silver or clear"),
                            (D.SILVER, "Window frames on the sides", "bright metal")):
        y += 5.6*MM; c.rectangle(x0, y - 3*MM, 6*MM, 3.8*MM); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(.3, .3, .3); c.set_line_width(.4); c.stroke()
        note(c, x0 + 9*MM, y, part, 8.3, True, INK); note(c, x0 + 9*MM, y + 3.1*MM, what, 7.4); y += 2.2*MM
    head("Printing")
    lines("Print page 1 on clear and page 2 on white waterslide film, at 100% (\"actual size\"). The ruler on each page must measure 100 mm.",
          "Page 1 needs only a strip of film. Try both pages on plain paper first and hold the pieces against the shell.",
          "Print the blue swatch U first and match the paint to it. Different printers give different blues.",
          "White is bare film: printers cannot print it. Inkjet needs two or three coats of clear acrylic over the dry print, laser one light coat.")
    head("Putting them on")
    lines("1. Decals need a gloss surface: spray the painted shell with gloss clear, or smooth silver, and let it dry.",
          "2. Trim to the edge of the color; for the chevrons, just inside the gray line. Touch up white edges on blue pieces with a blue marker.",
          "3. A: punch out the four holes for the lamp rims. Start with the point of the chevrons in the middle of the storm door, then work",
          "    round both corners. One raised handrail crosses it: slit the film there if it does not settle.",
          "4. T goes beside the storm door, from the groove of the door outward, just above the moulding.",
          "5. B: the long pieces are 136 mm. Lay them in plenty of water, set one end and draw the rest straight along the moulding.",
          "    The cab end piece crosses the raised grab handle: let it settle over it, then paint the handle silver.",
          "    Painting the band and using only the number, cut from B, works too.",
          "6. Then C, D and the signs. The low H signs go on the clear glazing of the doors, not on the shell.",
          "7. Setting solution, then matt or satin clear.")
    head("What is copied from what")
    lines("Side: photo of 8023 (2018), nearly broadside, good to about 3 in (1 mm), and 8121 and 8010 for the right side.",
          "Front: a telephoto view from 2026 and museum car 8003. Not every car had every sign, and some logos have faded.",
          "Print too small to read is drawn as plain lines. The numerals are drawn after 8023; 4, 5, 7 and 9 come from LIRR cars and 6 is a guess.",
          "The MTA logo and the names are trademarks of the Metropolitan Transportation Authority: for your own models.")
    c.show_page()


def main():
    a = sys.argv[1] if len(sys.argv) > 1 else "8023"; n = int(a) if a.isdigit() else -1
    if not 8000 <= n <= 8141: sys.exit("Metro-North M3As are 8000-8141")
    even = n - n % 2; odd = even + 1; pair = f"{even}-{odd}"; note = D.note
    out = os.path.join(D.HERE, f"M3A_decals_{pair}.pdf")
    PW, PH = 8.5*72, 11*72; x0, right = 12*MM, PW - 11.5*MM
    s = cairo.PDFSurface(out, PW, PH); s.set_metadata(cairo.PDFMetadata.TITLE, f"Metro-North M3A decals, {pair}, HO 1:87.1"); c = cairo.Context(s)
    note(c, x0, 12*MM, f"1  CLEAR FILM    METRO-NORTH M3A {pair}    HO 1:87.1    print at 100%", 8, True, INK)
    y = D.sheet(c, PW, [[("C", "side logo: 4 per car, 2 spare", 10, (38.8, 12.4, lambda p: (p.c.translate(0, -1.3), side_logo(p))))],
                        [("P", "F-end: 2 per car, 2 spare", 6, (3, 3.6, D.letter_f))]], x0, 17*MM, right)
    D.ruler(c, x0, y + 8*MM); c.show_page()

    note(c, x0, 12*MM, f"2  WHITE FILM    METRO-NORTH M3A {pair}    HO 1:87.1    print at 100%    trim close to the color", 8, True, INK)
    bw, bh = 2*max(D.joint_s(z) for z in D.BAND_Z), Z1 - Z0; w = [b - a for a, b in RUNS]
    y = D.sheet(c, PW, [
        [("A", "front band: 1 per car, 2 spare", 4, (bw, bh, front_band()))],
        [("T", "front panel: 1 per car, 2 spare", 4, (P_W, P_H, panel)), ("U", "swatch, to match paint", 1, (130, 14, swatch))],
        [("B", f"side band {even}, between the doors: 2, 1 spare", 3, (w[1], bh, side_band(1, even)))],
        [("B", f"side band {odd}, between the doors: 2, 1 spare", 3, (w[1], bh, side_band(1, odd)))],
        [("B", "side band, cab end: 2 per car, 2 spare", 6, (w[0], bh, side_band(0)))],
        [("B", "side band, blind end: 2 per car, 2 spare", 6, (w[2], bh, side_band(2)))],
        [("D", f"plate {even}: 2, 1 spare", 3, (16.4, 5.5, plate(even))), ("D", f"plate {odd}: 2, 1 spare", 3, (16.4, 5.5, plate(odd))),
         ("Q", f"{even}: 1, 2 spare", 3, (4.6, 4.7, wheelchair)), ("K", "over the band: 2 per car, 1 spare", 5, (18, 5, strip))],
        [("H", "gap signs: 16 per car, 8 of them on the door glass, 8 spare", 40, (7.8, 9.8, D.gap))],
        [("J", "under gap signs: 4 per car, 2 spare", 10, (5.4, 5.2, shield)), ("M", "skirt: 4 per car, 2 spare", 10, (13.5, 2.6, skirt_orange))],
        [("S", "skirt: 2 per car, 2 spare", 6, (9, 3.2, skirt_red))],
    ], x0, 17*MM, right)
    D.ruler(c, x0, y + 6*MM); c.show_page()
    guide(s, c, even, odd); s.finish(); print(out)
    print(f"front band {bw*25.4/SCALE:.1f} mm, panel {P_W*25.4/SCALE:.1f} x {P_H*25.4/SCALE:.1f}, side bands {[round(v*25.4/SCALE, 1) for v in w]}, sheet 2 ends at {(y + 6*MM)/MM:.0f} of 279 mm")


if __name__ == "__main__":
    main()
