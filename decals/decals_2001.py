#!/usr/bin/env python3
"""Waterslide decals for one married pair of LIRR M3s as they looked about 2001, HO 1:87.1.

    python3 decals/decals_2001.py [car number, default 9821]      # needs pycairo

Yellow nose and MTA disc like the later set, but with the diamond gap signs of 1990-2009, bare door sills and no flags;
also the blue side bands that a few cars still had. Writes decals/M3_2001_decals_<odd>-<even>.pdf, four US Letter pages,
to print at 100%: 1 for clear film, 2 for white film, 3 where everything goes, 4 painting and order of work.
Drawing tools and most markings come from decals.py. Units are prototype inches here too.
"""
import os, sys
sys.dont_write_bytecode = True
import cairo
import decals as D
from decals import MM, SCALE, INK, WHITE, L, DOORS
from decals_mnr import RUNS, Z0, Z1, ZM
from decals_mnr_2001 import gap

BLUE = (.10, .24, .54)                             # there were at least two shades, and the paint has faded since

# Front logo on the pale patch that covers the older logo; sits a little lower than without it, to stay clear of the curve at the top
PATCH_S, PATCH_Z = 36.1, 116.3                     # middle of the logo, along the surface and up
PATCH = (-17.4, -12.7, 19.4, 16.4)                 # left, bottom, right, top
PW_, PH_ = PATCH[2] - PATCH[0], PATCH[3] - PATCH[1]
def patch(p):                                      # round the middle of the logo
    p.box((PATCH[0] + PATCH[2])/2, (PATCH[1] + PATCH[3])/2, PW_, PH_, D.SILVER, .6)
    p.c.save(); p.c.translate(-.8, -.9); p.c.scale(.95, .95); D.front_logo(p); p.c.restore()          # 5% smaller, so that the patch ends above the raised hatch
def patch_mid(p): p.c.save(); p.c.translate(-(PATCH[0] + PATCH[2])/2, (PATCH[1] + PATCH[3])/2); patch(p); p.c.restore()


def blue_band(i, num=None, side=-1):
    """num: small, white, near the first door. side: which side of the car, since the cab is at the other end there."""
    a, b = RUNS[i]
    def f(p):
        p.box(0, 0, b - a, Z1 - Z0, BLUE)
        if num: D.number(p, -side*(296 - (a + b)/2), 71 - ZM, 3.9, num, 1.01, WHITE)
    return f


def side_marks(num, k, blue=False):
    """(letter, x, z, function) for one side; k = -1 for the left side. blue: with the side band."""
    m = [("X", (a + b)/2, ZM, blue_band(i, num if i == 1 else None, k)) for i, (a, b) in enumerate(RUNS)] if blue else [("G", 296, 71, D.side_number(num))]
    m += [("C", x, 97.8, D.side_logo) for x in D.LOGO_X] + [("D", 36.5, 125.5, D.plate(num)), ("F", D.AUTH_X, 117.5, D.authority)]
    m += [("H", d + j*12.6, 95.2, gap) for d in DOORS for j in (-1, 1)] + [("L", d + j*12.6, 119, D.door_red) for d in DOORS for j in (-1, 1)]
    return m + [("K", x, 106, D.knock_in) for x in (208.7, 805.6)] + [("P", 26.5, 45, D.letter_f), ("S", 190.7, 42.6, D.arrow_sign)]


def guide(s, c, odd, even):
    PW, PH = 11*72, 8.5*72; note = D.note
    s.set_size(PW, PH); x0 = 13*MM; k = .62
    note(c, x0, 12*MM, f"3  WHERE THEY GO    LIRR M3 {odd}-{even}, ABOUT 2001", 10, True, INK)
    note(c, x0, 16.5*MM, "Left and right are the car's own, as you face the cab end from behind. A picture for placing, not for cutting.", 7)
    up, down = lambda a: (a, True), lambda a: (a, False)
    base = {"D": up(36), "K": up(192), "L": up(232), "C": up(312), "F": up(508), "P": down(26), "S": down(165), "H": down(244), "G": down(296)}
    for y, num, side, blue in ((168, odd, -1, False), (270, odd, 1, False), (372, even, -1, False), (474, even, 1, True)):
        tags = dict(base)
        if blue: tags["X"] = down(120); del tags["G"]
        D.draw_side(c, x0, y, k, num, side, tags, side_marks(num, side, blue))
        note(c, x0 + L*k + 4*MM, y - 95*k, f"{num}, {'left' if side < 0 else 'right'} side", 8, True, INK)
        note(c, x0 + L*k + 4*MM, y - 95*k + 10, "cab at the left" if side < 0 else "cab at the right", 7)
        if blue: note(c, x0 + L*k + 4*MM, y - 95*k + 20, "with the blue band", 7, col=INK)
    y, k2 = 556, k*1.05
    for i, (num, front) in enumerate(((odd, True), (odd, False))):
        x = x0 + 24*MM + i*52*MM; D.draw_end(c, x, y + 40*k2, k2, num, front)
        if front:
            c.save(); c.translate(x, y + 40*k2); c.scale(k2, k2); c.translate(PATCH_S, -PATCH_Z); c.rectangle(PATCH[0], -PATCH[3], 54 - PATCH_S - PATCH[0], PH_); c.clip(); patch(D.Pen(c)); c.restore()
        note(c, x, y + 8, "front, both cars" if front else "blind end, both cars", 7, True, INK, .5)
    for i, t in enumerate(("Most cars had bare sides, as in the first three views. Dress both cars of the pair alike.",
                           "The blue band X replaces G: its long piece has the number in white.",
                           "A comes with the pale patch (white film) or without it (clear film). Both were seen.",
                           "The logo C reads the same way on both sides: disc at the left.",
                           "H and L go on the glass of the doors.",
                           "Blind end: G and R go to the right of the end door, as you look at it.",
                           "For a car after September 11, 2001, add the flags E over the first windows,",
                           "x 92 to 125 in, with the motto just above the window. See page 4.")):
        note(c, x0 + 108*MM, y - 27*MM + i*3.8*MM, t, 7.5, i == 0, INK)
    c.show_page()

    PW, PH = 8.5*72, 11*72; s.set_size(PW, PH); y = 16*MM
    note(c, x0, y, "4  PAINT AND ORDER OF WORK", 12, True, INK)
    def head(t):
        nonlocal y
        y += 8*MM; note(c, x0, y, t, 9.5, True, INK); y += 1*MM
    def lines(*ts):
        nonlocal y
        for t in ts: y += 4.5*MM; note(c, x0, y, t, 8.3, col=INK)
    head("Paint before the decals")
    for col, part, what in ((D.METAL, "Body, roof, side doors, door sills, blind ends", "stainless steel; a little darker between the two mouldings and below them. The sills are not yellow yet"),
                            (D.GRAY, "Cab end, ahead of the raised joint", "light gray"),
                            (INK, "Panel round the engineer's window, and the storm door above the yellow", "black or very dark gray, from a little over the upper moulding to the top of the door"),
                            (D.YELLOW, "Cab front between the two mouldings", "yellow, or the band B on white film. Not needed under the band"),
                            (BLUE, "Sides between the two mouldings, only on a car with the blue band", "medium blue, or the pieces X. The mouldings stay bright"),
                            (INK, "Headlight housing, underfloor, trucks", "black or very dark gray; grab irons and wheel treads steel"),
                            (D.RED, "Outer lamps on the front", "red; inner lamps and headlights silver or clear"),
                            (D.SILVER, "Window frames on the sides", "bright metal")):
        y += 5.5*MM; c.rectangle(x0, y - 3*MM, 6*MM, 3.8*MM); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(.3, .3, .3); c.set_line_width(.4); c.stroke()
        note(c, x0 + 9*MM, y, part, 8.3, True, INK); note(c, x0 + 9*MM, y + 3.1*MM, what, 7.4); y += 2.2*MM
    head("Printing")
    lines("Print page 1 on clear and page 2 on white waterslide film, at 100% (\"actual size\"). The ruler on each page must measure 100 mm.",
          "Try both pages on plain paper first and hold the pieces against the shell.",
          "White is bare film: printers cannot print it. Inkjet needs two or three coats of clear acrylic over the dry print, laser one light coat.")
    head("Putting them on")
    lines("1. Decals need a gloss surface: spray the painted shell with gloss clear, or smooth silver, and let it dry.",
          "2. Trim close, above all on white film. Touch up white edges with a marker of the same color.",
          "3. B first: punch out the four holes for the lamp rims, start at the storm door and work round both corners.",
          "    One raised handrail crosses it: slit the film there if it does not settle.",
          "4. X, if wanted: the long pieces are 136 mm. Lay them in plenty of water, set one end and draw the rest straight along the moulding.",
          "    The cab end piece crosses the raised grab handle: let it settle over it, then paint the handle silver.",
          "5. A with the patch goes beside the storm door, its top level with the top of the door. Then C, D, F and G.",
          "    F is one strip; cut it between the words if you like. On many cars it was worn to a faint gray: leaving it off is fine too.",
          "6. The small signs last. H and L go on the clear glazing of the doors, not on the shell.",
          "7. Setting solution, then matt or satin clear.")
    head("How sure this is")
    lines("Front: an M1 or M3 in September 2002 (logo with the patch, yellow band, twin headlight), and 9821 in April 2006 (without the patch).",
          "Bare sides, white plate and F: 9883 at Mineola in the 1990s, still with the older M ball logo on its yellow nose.",
          "C, K, L, S, the bare sills and the diamonds on the door glass: 9779 in 2007. Diamonds were used from 1990 to 2009.",
          "Blue band: forum posts say it was gone from most cars by 1991, but some M3s kept theirs. 9804 still has it in a later photo.",
          "Its white number is only in Rapido's artwork. Which cars had the band in 2001 is not known.",
          "Flags: forum posts say they were brought back after September 11, 2001. The 1990s photo has none.",
          "Blind ends: from photos of 2024. The other signs of the later set are left out, because no early photo shows them.",
          "The MTA logo and the names are trademarks of the Metropolitan Transportation Authority: for your own models.")
    c.show_page()


def main():
    a = sys.argv[1] if len(sys.argv) > 1 else "9821"; n = int(a) if a.isdigit() else -1
    if not (9771 <= n <= 9890 or 9893 <= n <= 9946): sys.exit("LIRR M3s are 9771-9890 and 9893-9946")
    odd = n if n % 2 else n - 1; even = odd + 1; pair = f"{odd}-{even}"; note = D.note
    out = os.path.join(D.HERE, f"M3_2001_decals_{pair}.pdf")
    PW, PH = 8.5*72, 11*72; x0, right = 12*MM, PW - 11.5*MM
    s = cairo.PDFSurface(out, PW, PH); s.set_metadata(cairo.PDFMetadata.TITLE, f"LIRR M3 decals, about 2001, {pair}, HO 1:87.1"); c = cairo.Context(s)
    note(c, x0, 12*MM, f"1  CLEAR FILM    LIRR M3 {pair}, ABOUT 2001    HO 1:87.1    print at 100%", 8, True, INK)
    y = D.sheet(c, PW, [
        [("A", "front logo without the patch: 1 per car, 2 spare", 4, (31.4, 30, D.front_logo))],
        [("F", "over the windows: 2 per car, 1 spare", 5, (D.WORDS[2][2] - D.WORDS[0][1], 4.2, D.authority))],
        [("G", f"{odd}: 2 sides, blind end, 1 spare", 4, (15.4, 3.9, D.side_number(odd))), ("G", f"{even}: 2 sides, blind end, 1 spare", 4, (15.4, 3.9, D.side_number(even))),
         ("P", "F-end: 2 per car, 2 spare", 6, (3, 3.6, D.letter_f))],
        [("E", "flags, only after Sept. 11, 2001: 2 per car, 1 spare", 5, (33, 13.5, D.pride))]], x0, 17*MM, right)
    D.ruler(c, x0, y + 8*MM); c.show_page()

    note(c, x0, 12*MM, f"2  WHITE FILM    LIRR M3 {pair}, ABOUT 2001    HO 1:87.1    print at 100%    trim close to the color", 8, True, INK)
    bw, bh = 2*max(D.joint_s(z) for z in D.BAND_Z), Z1 - Z0; w = [b - a for a, b in RUNS]
    y = D.sheet(c, PW, [
        [("B", f"front band {odd}: 1, 1 spare", 2, (bw, bh, D.band(odd))), ("B", f"front band {even}: 1, 1 spare", 2, (bw, bh, D.band(even)))],
        [("A", "front logo with the patch: 1 per car, 2 spare", 4, (PW_, PH_, patch_mid))],
        [("C", "side logo: 4 per car, 2 spare", 10, (40, 22.8, D.side_logo))],
        [("D", f"plate {odd}: 2, 1 spare", 3, (16.4, 5.5, D.plate(odd))), ("D", f"plate {even}: 2, 1 spare", 3, (16.4, 5.5, D.plate(even))), ("K", "by the doors: 4 per car, 1 spare", 9, (16, 9, D.knock_in))],
        [("H", "gap signs for the door glass: 8 per car, 4 spare", 20, (6.2, 6.8, gap))],
        [("L", "top of the door glass: 8 per car, 2 spare", 18, (5.9, 2.7, D.door_red)), ("S", "skirt: 2 per car, 2 spare", 6, (10.8, 2.9, D.arrow_sign)), ("R", "blind end: 1 per car, 2 spare", 4, (9.2, 5, D.danger))],
        [("X", f"only for cars with the blue band. {odd}, left side", 1, (w[1], bh, blue_band(1, odd, -1)))], [("X", f"{odd}, right side", 1, (w[1], bh, blue_band(1, odd, 1)))],
        [("X", f"{even}, left side", 1, (w[1], bh, blue_band(1, even, -1)))], [("X", f"{even}, right side", 1, (w[1], bh, blue_band(1, even, 1)))],
        [("X", "cab end: 2 per car, 2 spare", 6, (w[0], bh, blue_band(0)))],
        [("X", "blind end: 2 per car, 2 spare", 6, (w[2], bh, blue_band(2)))],
    ], x0, 17*MM, right)
    D.ruler(c, x0, y + 6*MM); c.show_page()
    guide(s, c, odd, even); s.finish(); print(out)
    print(f"patch {PW_*25.4/SCALE:.1f} x {PH_*25.4/SCALE:.1f} mm, sheet 2 ends at {(y + 6*MM)/MM:.0f} of 279 mm")


if __name__ == "__main__":
    main()
