#!/usr/bin/env python3
"""Waterslide decals for the liveries of the LIRR M3 and Metro-North M3A that the other scripts do not cover, HO 1:87.1.

    python3 decals/decals_early.py [lirr1985 | lirr1990s | mnr1984 | mnr2006] [car number]      # needs pycairo
    python3 decals/decals_early.py all                                                          # the four sets in this folder

lirr1985: as delivered, blue band all round and the two-tone "M".   lirr1990s: yellow nose, "M" ball, bare sides.
mnr1984: as delivered, blue band, "M" ball, "Metro-North Commuter Railroad".   mnr2006: MTA disc on a blue panel over a plain blue nose.
Later LIRR: decals_2001.py, then decals.py.   Metro-North about 2001 (1984 and 2006 looks in one): decals_mnr_2001.py; with chevrons: decals_mnr.py.
Writes four US Letter pages: 1 clear film, 2 white film, 3 where everything goes, 4 painting and order of work.
"""
import os, sys
sys.dont_write_bytecode = True
import cairo
import decals as D, decals_2001 as D1, decals_mnr as M, decals_mnr_2001 as M1, kit as K
from decals import INK, WHITE, DOORS
from decals_mnr import RUNS, Z0, Z1, ZM

# The "M" on 9837's sides is lighter than the steel at the left and darker at the right; the photo is black and white, so the blues are a guess
LIGHT, DEEP = (.42, .62, .84), (.10, .24, .54)
FRONT_M, SIDE_M = K.two_tone(12, LIGHT, DEEP, "LONG ISLAND"), K.two_tone(12.5, LIGHT, DEEP)
MID = M1.MID; M_X = (MID[1], MID[2])
BALL_Y, BALL_Z = 36, 123


def ball_logo(p):
    """The older front logo, "M" ball over "Long Island / Rail Road", round the middle of the block."""
    c = p.c; c.save(); c.translate(-6.2, -5.4); M1.ball(14)(p); c.restore()
    p.text(-13.2, -5.9, 3.2, "Long Island", D1.BLUE, align=0, width=26.4); p.text(-13.2, -10.9, 3.2, "Rail Road", D1.BLUE, align=0, width=21.6)


def side_marks(kind, num, k):
    m = [("D", 36.5, 125.5, M.plate(num) if kind == "lirr1985" else D.plate(num) if kind == "lirr1990s" else M1.plate(num))]
    glass = [("H", d + j*12.6, 95.2, M1.gap) for d in DOORS for j in (-1, 1)]
    over = [("E", D.AUTH_X, 117.5, D.authority)]
    if kind == "lirr1985":
        return [("B", (a + b)/2, ZM, D1.blue_band(i, num if i == 1 else None, k)) for i, (a, b) in enumerate(RUNS)] + m + over + [("C", x, 98, SIDE_M) for x in M_X] + [("P", 26.5, 45, D.letter_f)]
    if kind == "lirr1990s":
        return m + over + [("G", 296, 71, D.side_number(num)), ("P", 26.5, 45, D.letter_f)] + [("C", x, 98, SIDE_M) for x in M_X] + glass
    if kind == "mnr1984": return [q for q in M1.side_marks(num, k) if q[0] != "H"]
    return [("C" if q[0] == "Y" else q[0], *q[1:]) for q in M1.side_marks(num, k, True)]


def look(kind, num=0):
    """The front, as draw_front in kit.py wants it."""
    if kind == "lirr1985": return {"nose": D1.BLUE, "black": True, "lamp": "none", "marks": [(36, 113.5, FRONT_M)]}
    if kind == "lirr1990s": return {"nose": D.YELLOW, "black": True, "lamp": "twin", "marks": [(BALL_Y, 118, ball_logo), (0, 68.7, D.front_number(num))]}
    if kind == "mnr1984": return {"nose": M.BLUE, "black": True, "lamp": "none", "marks": [(M1.BALL_Y, M1.BALL_Z, M1.FRONT_BALL), (M1.WORDS_Y, M1.WORDS_Z, M1.FRONT_WORDS)]}
    def logo(p):
        D.disc(p, 24.7, 123, 16.8, WHITE); p.text(18, 111.7, 3.6, "Metro-North", WHITE, align=0, width=27); p.text(18, 106.4, 3.6, "Railroad", WHITE, align=0, width=17.9)
    return {"nose": M.BLUE, "black": True, "half": M.BLUE, "lamp": "single", "marks": [(0, 0, logo)]}


TRADE = "The logos and names are trademarks of the Metropolitan Transportation Authority: for your own models."
WINDOW = (INK, "Storm door above the band, and round the engineer's window", "black or very dark gray, up to the top of the door, 2 to 3 in (0.8 mm) past the window frame")
def paint(kind):
    blue = D1.BLUE if kind.startswith("lirr") else M.BLUE
    return [(M.STEEL, "Body, roof, side doors, door sills, blind ends", "stainless steel. The mouldings above and below the side band are bright"),
            ((.80, .80, .80) if kind.startswith("lirr") else (.86, .86, .85), "Cab end, ahead of the raised joint", "light silver gray"), WINDOW,
            (D.YELLOW if kind == "lirr1990s" else blue, "Nose between the mouldings", "band A, or paint it" + ("" if kind == "lirr1990s" else " with swatch U as a guide") + ". The mouldings themselves stay bright"),
            (INK, "Underfloor and trucks" + (", headlight housing" if kind == "lirr1990s" else ""), "black or very dark gray"), (D.RED, "Outer lamps on the front", "red; inner lamps silver or clear"),
            (D.SILVER, "Window frames on the sides", "bright metal")]


INFO = {
 "lirr1985": ("LIRR M3", "as delivered, 1985", 9837,
    ["No headlight yet: leave it off (see the README), or live with it.", "The \"M\" is on the side of each door toward the middle of the car, and reads the same on both sides.",
     "The number is small, in the band, under the \"M\" at the first door.", "The front has no number. The black round the front windows is paint.", "The blind ends are left plain: no early photo of them was found."],
    ["Nearly all of it is on the builder's photo of 9837, new at Red Lion in 1985 or 1986: band, both kinds of \"M\", letters, number, plate, no headlight.",
     "That photo is black and white. The blue of the band is taken from cars that kept it; the two blues of the \"M\" are a guess.",
     "The small words under the \"M\" on the nose cannot be read on it. LONG ISLAND is by analogy with NEW HAVEN on the M2s.",
     "Forum posts say the blue bands were gone from most cars by 1991."]),
 "lirr1990s": ("LIRR M3", "1990s", 9883,
    ["The front has the car number, on the yellow.", "The \"M\" C is on the side of each door toward the middle of the car.", "H goes on the glass of the doors.",
     "The black round the front windows is paint.", "The blind ends are left plain: no photo from then was found."],
    ["Nose, plate and bare sides: 9883 at Mineola in the 1990s. Its logo is seen at a sharp angle; the size of the words is an estimate.",
     "9883 is only seen as far as the first windows. The \"M\" beside the doors is taken over from the cars as delivered:",
     "it stayed until the MTA disc covered it.",
     "The diamonds on the doors were used from 1990 to 2009.", "The MTA disc came in 1994 and reached the M3s over the years after that."]),
 "mnr1984": ("Metro-North M3A", "as delivered, 1984", 8022,
    ["No headlight yet: leave it off (see the README), or live with it.", "The ball C is left of each door and the name G right of it, on both sides of the car.", "The band B comes in three pieces per side; the long one has the number.",
     "The front has no number. The black round the front windows is paint.", "The blind ends are left plain: no photo of them was found."],
    ["No photo of a new M3A was found. The look is that of Rapido's history of the car: blue band all round, \"M\" ball, Metro-North Commuter Railroad.",
     "Rapido says the headlight was added in the late 1990s.", "Ball and name are measured on M2s with the same markings, photos of 1994 and 2009. Their places on the sides are from Rapido's artwork.",
     "The diamond gap signs are left out: they came in 1990. The set for about 2001 has them."]),
 "mnr2006": ("Metro-North M3A", "2006, before the chevrons", 8022,
    ["The nose is still plain blue; only the panel T is new.", "The logo C reads the same way on both sides: disc at the left.", "H goes on the glass of the doors.", "The front has no number. The black round the engineer's window is paint.",
     "The M3A has a single round headlight: the M2's fits, see the README."],
    ["Nose: an M3A at Croton-Harmon, August 2006. By July 2006 an M1A already had chevrons.", "Sides: 8023 as photographed in 2018, but with the gap signs of before 2009.",
     "In 2006 there were still cars with the \"M\" ball: for those, take the set for 1984 with the diamonds of this one."])}


def make(kind, n=None):
    what, when, default, hints, sure = INFO[kind]; n = n or default; lirr = kind.startswith("lirr")
    if lirr and not (9771 <= n <= 9890 or 9893 <= n <= 9946): sys.exit("LIRR M3s are 9771-9890 and 9893-9946")
    if not lirr and not 8000 <= n <= 8141: sys.exit("Metro-North M3As are 8000-8141")
    a = n - 1 + n % 2 if lirr else n - n % 2; nums = (a, a + 1); pair = f"{a}-{a+1}"
    over = [("E", "over the windows: 2 per car, 1 spare", 5, (D.WORDS[2][2] - D.WORDS[0][1], 4.2, D.authority))]
    f_end = ("P", "F-end: 2 per car, 2 spare", 6, (3, 3.6, D.letter_f))
    blue = D1.BLUE if lirr else M.BLUE
    A = ("A", "front band: 1 per car, 2 spare", 4, (K.BAND_W, K.BAND_H, K.tint(M1.front_band, blue)))
    U = ("U", "swatch, to match paint", 1, (100, 14, lambda p: p.box(0, 0, 100, 14, blue)))
    plate = M.plate if kind == "lirr1985" else D.plate if kind == "lirr1990s" else M1.plate
    plates = [("D", f"plate {q}: 2, 1 spare", 3, (16.4, 5.5, plate(q))) for q in nums]
    gaps = ("H", "gap signs for the door glass: 8 per car, 4 spare", 20, (6.2, 6.8, M1.gap))
    ms = ("C", "\"M\", sides: 4 per car, 2 spare", 10, (14.4, 12.6, SIDE_M))
    ends = lambda f: [[("B", "side band, cab end: 2 per car, 1 spare", 5, (K.RUN_W[0], K.BAND_H, f(0)))], [("B", "side band, blind end: 2 per car, 1 spare", 5, (K.RUN_W[2], K.BAND_H, f(2)))]]
    tags = {"D": (36, True), "E": (508, True)}
    if kind == "lirr1985":
        clear = [[ms, ("T", "\"M\", front: 1 per car, 2 spare", 4, (13.8, 17.6, FRONT_M))], over, [f_end]]
        white = [[A, U]] + [[("B", f"side band {q}, {'left' if k < 0 else 'right'} side", 1, (K.RUN_W[1], K.BAND_H, D1.blue_band(1, q, k)))] for q in nums for k in (-1, 1)] + ends(D1.blue_band) + [plates]
        tags.update(C=(330, True), B=(120, False), P=(26, False)); front = [("T", 74, 118, 48, 114), ("A", 75, 69, 58, 69)]
        logo = "4. T goes opposite the engineer, its top 13 in (4 mm) below the top of the storm door."
    elif kind == "lirr1990s":
        clear = [[("T", "front logo: 1 per car, 2 spare", 4, (27, 26, ball_logo)), ms], over, [("G", f"{q}: 2 sides, 1 spare", 3, (15.4, 3.9, D.side_number(q))) for q in nums] + [f_end]]
        white = [[("A", f"front band {q}: 1, 1 spare", 2, (K.BAND_W, K.BAND_H, D.band(q))) for q in nums], plates, [gaps]]
        tags.update(C=(330, True), G=(296, False), H=(244, False), P=(26, False)); front = [("T", 74, 122, 50, 116), ("A", 75, 69, 58, 69)]
        logo = "4. T goes opposite the engineer, just below the top of the storm door."
    elif kind == "mnr1984":
        clear = [[("G", "name, sides: 4 per car, 2 spare", 10, (37.4, 15.4, M1.SIDE_WORDS))], [("V", "name, front: 1 per car, 2 spare", 4, (24.4, 11, M1.FRONT_WORDS))], over]
        white = [[A, U], [("C", "ball, sides: 4 per car, 2 spare", 10, (24.5, 24.5, M1.SIDE_BALL)), ("T", "ball, front: 1 per car, 2 spare", 4, (19, 19, M1.FRONT_BALL))]] + \
                [[("B", f"side band {q}, between the doors: 2, 1 spare", 3, (K.RUN_W[1], K.BAND_H, M.side_band(1, q)))] for q in nums] + ends(M.side_band) + [plates]
        tags.update(C=(195, True), G=(330, True), B=(120, False)); front = [("T", 74, 126, 47, 122), ("V", 75, 101, 50, 101), ("A", 75, 69, 58, 69)]
        logo = "4. T goes opposite the engineer, just below the top of the storm door; V below it."
    else:
        clear = [[("C", "side logo: 4 per car, 2 spare", 10, (38.8, 12.4, lambda p: (p.c.translate(0, -1.3), M.side_logo(p))))]]
        white = [[A, U], [("T", "front panel: 1 per car, 2 spare", 4, (M.P_W, M.P_H, M.panel))]] + \
                [[("B", f"side band {q}, between the doors: 2, 1 spare", 3, (K.RUN_W[1], K.BAND_H, M.side_band(1, q)))] for q in nums] + ends(M.side_band) + [plates, [gaps]]
        tags.pop("E"); tags.update(C=(180, True), B=(120, False), H=(244, False)); front = [("T", 74, 120, 47, 116), ("A", 75, 69, 58, 69)]
        logo = "4. T goes beside the storm door, from the groove of the door outward, just above the moulding."
    rows = []
    for q in nums:
        for k in (-1, 1):
            t = dict(tags)
            if kind == "mnr1984" and k > 0: t.update(C=(330, True), G=(195, True))
            rows.append((q, k, t, side_marks(kind, q, k), "", None))
    steps = ["1. Decals need a gloss surface: spray the painted shell with gloss clear, or smooth silver, and let it dry.",
             "2. Trim to the edge of the color. Touch up white edges with a marker of the same color.",
             "3. A: punch out the four holes for the lamp rims. Start in the middle of the storm door, then work round both corners.",
             "    One raised handrail crosses it: slit the film there if it does not settle.", logo] + \
            ([] if kind == "lirr1990s" else ["5. B: " + K.BANDS[0], *K.BANDS[1:]]) + \
            [f"{5 if kind == 'lirr1990s' else 6}. Then the logos, the names and the numbers." + (" H goes on the clear glazing of the doors, not on the shell." if gaps in sum(white, []) else ""),
             f"{6 if kind == 'lirr1990s' else 7}. Setting solution, then matt or satin clear."]
    name = {"lirr1985": "M3_1985", "lirr1990s": "M3_1990s", "mnr1984": "M3A_1984", "mnr2006": "M3A_2006"}[kind]
    fronts = [(look(kind, q), front, f"front, {q}") for q in nums] if kind == "lirr1990s" else [(look(kind), front, "front, both cars")]
    K.make(os.path.join(D.HERE, f"{name}_decals_{pair}.pdf"), f"{what} {pair}, {when}", clear, white, rows, fronts, hints, paint(kind), steps, sure + [TRADE], D.YELLOW if kind == "lirr1990s" else blue)


def main():
    a = sys.argv[1:]
    if a == ["all"]:
        for k in INFO: make(k)
    elif not a or a[0] not in INFO or len(a) > 2 or (len(a) == 2 and not a[1].isdigit()): sys.exit(__doc__)
    else: make(a[0], int(a[1]) if len(a) == 2 else None)


if __name__ == "__main__":
    main()
