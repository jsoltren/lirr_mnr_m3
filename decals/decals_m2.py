#!/usr/bin/env python3
"""Waterslide decals for one pair of New Haven Line M2s, coaches or with a bar car, HO 1:87.1.

    python3 decals/decals_m2.py [1973 | 1983 | 2001] [car number] [mta | ct]      # needs pycairo
    python3 decals/decals_m2.py all                                              # the ten sets in this folder

1973: as delivered, Penn Central and Conrail.  1983: Metro-North Commuter Railroad.  2001: after the rebuilding, red front with chevrons.
Give either car of the pair; the number tells whose car it is, the MTA's or the State of Connecticut's. 8700s and 8800s were divided between them:
there, 87xx is taken as Connecticut's and 88xx as the MTA's unless you say mta or ct. Bar cars are 8601-8619 and 8651-8669, odd.
Writes decals/M2_<year>_<owner>_decals_<even>-<odd>.pdf, four US Letter pages: 1 clear film, 2 white film, 3 where everything goes, 4 painting.
"""
import os, sys
sys.dont_write_bytecode = True
import decals as D, decals_mnr as M, decals_mnr_2001 as M1, kit as K
from decals import INK, WHITE, DOORS, WINS, WIN_Z
from decals_mnr import RUNS, Z0, Z1, ZM

RED = {1973: (.89, .19, .14), 1983: (.84, .17, .14), 2001: K.RED}
FRONT_M, SIDE_M = K.two_tone(12, below="NEW HAVEN"), K.two_tone(12.5)
FRONT_SEAL, SIDE_SEAL = K.seal(19), K.seal(24.5)
MTA_WORDS, CT_WORDS = ("METROPOLITAN", "TRANSPORTATION", "AUTHORITY"), ("CONNECTICUT", "DEPARTMENT", "OF", "TRANSPORTATION")
CT_OVER = K.spaced(CT_WORDS, 342.5, 669.6)
MID = M1.MID                                       # the flat spaces: ahead of and behind door 1, ahead of and behind door 2
NO_SMOKING, NO_SMOKING_FRONT = K.small_words("NO SMOKING", 1.7, 15), K.small_words("NO SMOKING", 1.7, 15, WHITE, INK)
SETS = [(1973, 8440, None), (1973, 8706, None), (1973, 8600, None), (1973, 8656, None), (1983, 8440, None), (1983, 8706, None), (1983, 8656, None),
        (2001, 8440, None), (2001, 8706, None), (2001, 8668, None)]


def owner(n):
    """Whose car, and whether the odd one of the pair has the bar."""
    for a, b, who, bar in ((8400, 8471, "mta", 0), (8500, 8571, "ct", 0), (8600, 8619, "mta", 1), (8650, 8669, "ct", 1), (8700, 8747, "ct", 0), (8800, 8851, "mta", 0)):
        if a <= n <= b: return who, bool(bar)
    sys.exit("M2s are 8400-8471, 8500-8571, 8600-8619, 8650-8669, 8700-8747 and 8800-8851")


def cafe_sign(p):                                  # held or hung at the door; its small print is not legible
    p.poly(D.fillet([(-3.6, 1, .5), (3.6, 1, .5), (3.6, 4.9, 1.8), (-3.6, 4.9, 1.8)])); p.fill((.93, .90, .80), True); p.stroke((.45, .45, .45), .2)
    p.box(0, 3.4, 5, .5, INK); p.box(0, 2.55, 3.4, .35, INK)
    p.box(0, -1.4, 16.4, 6.2, (.60, .60, .60), .4); p.box(0, -1.4, 16.0, 5.8, (.98, .97, .96), .3); p.text(0, -1.4, 3.1, "Café Car", (.72, .08, .12), width=13)


def emblem(ct):
    if ct: return lambda p, x, z, d: (p.c.save(), p.c.translate(x + 2.9, -z), K.seal(17.2)(p), p.c.restore())    # a full circle; the MTA disc is cut off at the left
    return lambda p, x, z, d: DISC(p, x, z, d, WHITE)
DISC = D.disc


def side_marks(year, num, k, ct, bar):
    """(letter, x, z, function) for one side; k = -1 for the left side."""
    red = RED[year]; bar = bar and num % 2
    at, h = {1973: ((197, 65.5), 3.9), 1983: ((290, 68), 6.2), 2001: ((508.5, ZM), 6.2)}[year]
    i = 0 if year == 1973 else 1
    m = [("B", (a + b)/2, ZM, K.side_band(j, red, num if i == j else None, at, k, h)) for j, (a, b) in enumerate(RUNS)] + [("D", 36.5, 125.5, M.plate(num))]
    over = [("E", D.AUTH_X, 117.5, D.authority)] if not ct else [("E", 506, 117.5, CT_OVER)]
    if year == 1973: return m + over + [("C", x, 98, SIDE_SEAL if ct else SIDE_M) for x in (MID[1], MID[2])]
    diamonds = [("H", d + j*12.6, 95.2, M1.gap) for d in DOORS for j in (-1, 1)]
    if year == 1983:
        m += over + [("C", x, 98, SIDE_SEAL if ct else M1.SIDE_BALL) for x in (MID[1], MID[2])] + [("G", x, 97.5, M1.SIDE_WORDS) for x in (MID[0], MID[3])]
        m += [("N", x, 110, NO_SMOKING) for x in (MID[0], MID[3])] + diamonds
        m += [("Q", 275.3, 105.5, M.wheelchair), ("T", 275.3, 121.5, K.phone)]
    else:
        m += [("C", x, 98.5, M.side_logo) for x in M.LOGO_X] + [("K", 508.5 + k*16.8, 83, M.strip)]
        m += [("H", x, 116.9, D.gap) for x in (213, 277, 736.4, 801.5)] + [("H", d + j*12.6, 95.2, D.gap) for d in DOORS for j in (-1, 1)]
    if bar and k > 0: m.append(("Y", 729, 121, cafe_sign))
    return m


def look(year, ct):
    """The front, as draw_front in kit.py wants it."""
    red = RED[year]
    if year == 1973: return {"nose": red, "black": True, "lamp": "none", "marks": [(36, 113.5, FRONT_M)] if not ct else [(38.5, 113.5, FRONT_SEAL)]}
    if year == 1983: return {"nose": red, "black": True, "lamp": "single", "marks": [(M1.BALL_Y, M1.BALL_Z, FRONT_SEAL if ct else M1.FRONT_BALL), (M1.WORDS_Y, M1.WORDS_Z, M1.FRONT_WORDS), (0, 84.8, NO_SMOKING_FRONT)]}
    def logo(p):
        emblem(ct)(p, 24.7, 123, 16.8); p.text(18, 111.7, 3.6, "Metro-North", WHITE, align=0, width=27); p.text(18, 106.4, 3.6, "Railroad", WHITE, align=0, width=17.9)
    return {"nose": red, "panel": red, "stripes": True, "lamp": "single", "marks": [(0, 0, logo)]}


def front_marks(year, ct):
    """[(distance round the corner, z, function)] for the unrolled front; the same places as in look()."""
    red = RED[year]
    if year == 2001: return [(0, ZM, K.tint(M.front_band(), red)), ((M.P_S0 + M.P_S1)/2, (M.P_Z0 + M.P_Z1)/2, K.panel(red, emblem(ct)))]
    return [(0, ZM, K.tint(M1.front_band, red))] + [(D.front_s(y, z), z, f) for y, z, f in look(year, ct)["marks"]]


def picture_extras(num, k, bar, lamp=True):
    """What the M2's side has that the M3's has not, for the drawing: housing on the roof, blank panes, pantograph."""
    def hump(p):
        c = p.c; q = [(176, 153), (218, 176), (802, 176), (837, 153)]
        p.poly([(x - 506.5 if k < 0 else 506.5 - x, z) for x, z in q]); p.fill(D.METAL, True); p.stroke(D.EDGE, .7)
        p.box(0, 161, 470, 14, (.45, .46, .48))
        if num % 2 == 0:
            f = lambda x: (x - 506.5)*(-k)
            p.line([(f(845), 158), (f(985), 158)], (.3, .3, .32), 4); p.line([(f(855), 172), (f(970), 172)], (.3, .3, .32), 2.5)
            for x in (854, 910): p.line([(f(x), 158), (f(x), 172)], (.3, .3, .32), 3)
        else: p.box((880 - 506.5)*(-k), 157, 26, 8, D.METAL)
    e = [("", 506.5, 0, hump)]
    if not (bar and num % 2 and k > 0):
        a, b = WINS[2]; w = (b - a)/2
        e.append(("", (a + b)/2, sum(WIN_Z)/2, lambda p: p.box(0, 0, w - 2, WIN_Z[1] - WIN_Z[0] - 3, (.62, .63, .65), 1)))
    return e


PAINT = lambda year: [(M.STEEL, "Body, roof with its housing, side doors, door sills, blind ends", "stainless steel; the louvers of the housing, the pantograph and its insulators darker"),
    ((.62, .63, .65), "The two blank plates in the middle windows, both sides", "gray, a little darker than the body"),
    ((.86, .86, .85), "Cab end, ahead of the raised joint", "light silver gray")] + (
    [(RED[year], "Cab front above the chevrons: storm door, and round the engineer's window", "red like the decals, from the upper moulding to the top of the door, 2 to 3 in (0.8 mm) past the window frame"),
     (RED[year], "Both mouldings across the cab front", "the same red; along the sides they stay bright")] if year == 2001 else
    [(INK, "Storm door above the red band, and round the engineer's window", "black or very dark gray, up to the top of the door, 2 to 3 in (0.8 mm) past the window frame"),
     (RED[year], "Nose between the mouldings", "band A, or paint it with swatch U as a guide. The mouldings themselves stay bright")]) + [
    (INK, "Underfloor and trucks", "black or very dark gray"),
    (D.RED, "Outer lamps on the front, small light over the middle windows", "red; inner lamps silver or clear"),
    (D.SILVER, "Window frames on the sides" + ("" if year == 1973 else ", headlight"), "bright metal")]


def make(year, n, who=None):
    even = n - n % 2; odd = even + 1; w, bar = owner(n); who = who or w; ct = who == "ct"; red = RED[year]; pair = f"{even}-{odd}"
    if bar and who == "mta" and year == 2001: sys.exit("The MTA's bar cars were coaches again by then")
    title = f"{'Connecticut' if ct else 'MTA'} M2 {pair}, " + {1973: "as delivered", 1983: "Metro-North from 1983", 2001: "rebuilt, from 2001"}[year]
    name = "state seal" if ct else {1973: "\"M\"", 1983: "\"M\" ball"}.get(year)
    over = ("E", "over the windows: 2 per car, 1 spare", 5, (328, 4.2, CT_OVER) if ct else (D.WORDS[2][2] - D.WORDS[0][1], 4.2, D.authority))
    band = lambda i, num=None, k=-1: (K.RUN_W[i], K.BAND_H, K.side_band(i, red, num, {1973: (197, 65.5), 1983: (290, 68), 2001: (508.5, ZM)}[year], k, 3.9 if year == 1973 else 6.2))
    numbered = 0 if year == 1973 else 1
    # -- white film, common to all years
    A = ("A", "front band: 1 per car, 2 spare" if year == 2001 else "front band: 1 per car, 1 spare", 4 if year == 2001 else 3, (K.BAND_W, K.BAND_H, K.tint(M.front_band() if year == 2001 else M1.front_band, red)))
    U = ("U", "swatch, to match paint", 1, (100, 14, lambda p: p.box(0, 0, 100, 14, red)))
    plates = [("D", f"plate {num}: 2, 1 spare", 3, (16.4, 5.5, M.plate(num))) for num in (even, odd)]
    sides = []
    for num in (even, odd):
        if year == 2001: sides.append([("B", f"side band {num}, between the doors: 2", 2, band(1, num))])
        elif year == 1983: sides += [[("B", f"side band {num}, {'left' if k < 0 else 'right'} side", 1, band(1, num, k))] for k in (-1, 1)]
    if year == 1973:
        sides = [[("B", "side band, between the doors: 2 per car", 4, band(1))]]
        sides += [[("B", f"cab end, {num} {'left' if k < 0 else 'right'}", 1, band(0, num, k)) for num in (even, odd) for k in (-1, 1)]]
    else: sides.append([("B", "side band, cab end: 2 per car, 1 spare", 5, band(0))])
    sides.append([("B", "side band, blind end: 2 per car, 1 spare", 5, band(2))])
    big = ("C", f"{name}, sides: 4 per car, 2 spare", 10)
    cafe = [("Y", f"at the door of {odd}: 1, 2 spare", 3, (16.8, 9.8, cafe_sign))] if bar else []
    if year == 1973:
        clear = [[over]] + ([] if ct else [[(*big, (14.4, 12.6, SIDE_M)), ("T", "\"M\", front: 1 per car, 2 spare", 4, (13.8, 17.6, FRONT_M))]])
        white = [[A, U]] + ([[(*big, (24.5, 24.5, SIDE_SEAL)), ("T", "state seal, front: 1 per car, 2 spare", 4, (19, 19, FRONT_SEAL))]] if ct else []) + sides + [plates]
        front = (("T", 74, 118, 48, 114), ("A", 75, 69, 58, 69))
        tags = {"D": 36, "C": 330, "E": 508}
    elif year == 1983:
        clear = [[("G", "name, sides: 4 per car, 2 spare", 10, (37.4, 15.4, M1.SIDE_WORDS))], [("V", "name, front: 1 per car, 2 spare", 4, (24.4, 11, M1.FRONT_WORDS)), ("N", "over G: 4 per car, 2 spare", 10, (15, 2, NO_SMOKING))], [over]]
        signs = [("T", "at door 1: 2 per car, 1 spare", 5, (6.2, 8, K.phone)), ("Q", "under T: 2 per car, 1 spare", 5, (4.6, 4.7, M.wheelchair)), ("N", "front, on the black: 1 per car, 1 spare", 3, (16.6, 2.9, NO_SMOKING_FRONT))]
        white = [[A, U], [(*big, (24.5, 24.5, SIDE_SEAL if ct else M1.SIDE_BALL)), ("X", f"{name}, front: 1 per car, 2 spare", 4, (19, 19, FRONT_SEAL if ct else M1.FRONT_BALL))]] + sides + [plates + cafe] + \
                [signs + [("H", "gap signs for the door glass: 8 per car, 2 spare", 18, (6.2, 6.8, M1.gap))]]
        if bar: white.append([("H", "gap signs of the last years, instead: beside the doors", 8, (7.8, 9.8, D.gap))])
        front = (("X", 74, 126, 47, 122), ("V", 75, 101, 50, 101), ("A", 75, 69, 58, 69), ("N", -74, 85, -9, 85))
        tags = {"D": 36, "G": 180, "N": 215, "T": 262, "C": 330, "E": 508, "H": -244, "Q": -285}
    else:
        clear = [[("C", "side logo: 4 per car, 2 spare", 10, (38.8, 12.4, lambda p: (p.c.translate(0, -1.3), M.side_logo(p))))]]
        white = [[A], [("X", "front panel: 1 per car, 2 spare", 4, (M.P_W, M.P_H, K.panel(red, emblem(ct)))), U]] + sides + [plates + cafe + [("K", "over the band: 2 per car, 1 spare", 5, (18, 5, M.strip))]] + \
                [[("H", "gap signs: 16 per car, 8 of them on the door glass, 4 spare", 36, (7.8, 9.8, D.gap))]]
        front = (("X", 74, 120, 47, 116), ("A", 75, 69, 58, 69))
        tags = {"D": 36, "C": 180, "H": 277, "K": 492}
    if bar and year != 1973: tags["Y"] = 700
    tags = {a: (abs(x), x > 0) for a, x in tags.items()}; tags["B"] = (120, False)
    rows = []
    for num, k in ((even, -1), (even, 1), (odd, -1), (odd, 1)):
        marks = picture_extras(num, k, bar) + side_marks(year, num, k, ct, bar); have = {m[0] for m in marks}; b = bar and num % 2
        rows.append((num, k, {a: v for a, v in tags.items() if a in have}, marks, "bar car" if b else "with pantograph" if num % 2 == 0 else "", [WINS[0], WINS[4]] if b and k > 0 else None))
    hints = {1973: ["Before the headlight: do not glue it on.", "The number is small, low in the band, just ahead of the first door.", "Nothing reads differently on the two sides of the car.",
                    "The front has no number. The black round the front windows is paint.", "The blind ends are plain: no photo of them was found."],
             1983: ["Glue the headlight on for this set.", f"C, {'the seal' if ct else 'the ball'}, is on the side of each door toward the middle of the car,", "G and N on the other side, the same on both sides of the car.",
                    "H goes low on the glass of the doors. T and Q are at the first door only.", "The band B comes in three pieces per side; the long one has the number.", "The front has no number. The black round the front windows is paint."],
             2001: ["Glue the headlight on for this set.", "A is the band with the chevrons, X the panel with the logo. The red round the windows is paint.", "The number is in the middle of the band. C reads the same way on both sides.",
                    "H also goes low on the door windows.", "The front has no number. The blind ends are plain: no photo of them was found."]}[year]
    if bar: hints.append(f"{odd} is the bar car. " + ("" if year == 1973 else "Y is the sign put out at its door when the bar was open."))
    steps = ["1. Decals need a gloss surface: spray the painted shell with gloss clear, or smooth silver, and let it dry.",
             "2. Trim to the edge of the color. Cut round pieces just inside their rim, and touch up white edges with a marker of the same color.",
             "3. A: punch out the four holes for the lamp rims. Start in the middle of the storm door, then work round both corners.",
             "    One raised handrail crosses it: slit the film there if it does not settle.",
             "4. " + {1973: "T goes opposite the engineer, its top 13 in (4 mm) below the top of the storm door.", 1983: "X goes opposite the engineer, just below the top of the storm door; V below it.",
                      2001: "X goes beside the storm door, from the groove of the door outward, just above the moulding."}[year],
             "5. B: " + K.BANDS[0], *K.BANDS[1:], "6. Then the logos, the names and the signs." + ("" if year == 1973 else " The low H signs go on the clear glazing of the doors, not on the shell."), "7. Setting solution, then matt or satin clear."]
    legal = "The logos and names are trademarks of the Metropolitan Transportation Authority" + (", and the seal is the State of Connecticut's" if ct else "") + ": for your own models."
    sure = {1973: ["Nose: an M2 at Westport, July 1980, in color, with the \"M\", NEW HAVEN, the bright red band and no headlight. Its \"M\" may have faded.",
                   "Side: the maker's brochure of 1973 for the band and the number. The letters over the windows: M3 9837 of 1985 and later M2s.",
                   "The \"M\" on the sides is taken from 9837 too. " + ("The seal instead of it is from later photos; no early photo of a Connecticut car was found." if ct else "No early photo of an M2's side was good enough to tell."),
                   "Some of the first cars are said to have had PENN CENTRAL under the cab window. That is not in the set."],
            1983: ["Nose: " + ("New Canaan, January 2011. Side: Stamford, 1994, and a broadside view at New Haven." if ct else "New Haven, 2009. Side: 8448 at New Haven, and 8440."),
                   "This look began with Metro-North in 1983 and lasted, on cars not rebuilt, to about 2011.", "The diamonds date from 1990; leave them off for an earlier car. The sizes of the phone sign and NO SMOKING are estimates."],
            2001: ["Nose: " + ("8707 at the Danbury museum, and others in service." if ct else "an M2 at Grand Central."), "Chevrons, panel and the places on the sides are those of the M3A, which match the photos of 8744 and 8707.",
                   "The rebuilding ran from 2001 to 2008. The last M2s ran in December 2018."] + (["On the sides of 8707 only the faint outline of the two words is left; the MTA disc beside them is taken from other cars."] if ct else [])}[year]
    if bar: sure.append({1973: "Bar car: photos of the bar cars are all later; number and band are taken to be like the coaches'.",
                         1983: "Bar car: photos of the last trip, May 2014. They show the later triangular gap signs, with this older name and seal.",
                         2001: "Bar car: 8669 at Grand Central about 2011, with this front. Other bar cars kept the older look to the end, May 2014."}[year])
    K.make(os.path.join(D.HERE, f"M2_{year}_{who.upper()}_decals_{pair}.pdf"), title, clear, white, rows, [(look(year, ct), front, "front, both cars")], hints, PAINT(year), steps, sure + [legal], red)


def main():
    a = sys.argv[1:]
    if a == ["all"]:
        for s in SETS: make(*s)
        return
    year = [int(x) for x in a if x in ("1973", "1983", "2001")]; who = [x for x in a if x in ("mta", "ct")]; num = [int(x) for x in a if x.isdigit() and int(x) not in year]
    if len(year) != 1 or len(who) > 1 or len(num) > 1 or len(year + who + num) != len(a): sys.exit(__doc__)
    n = num[0] if num else 8706 if who == ["ct"] else 8440
    if who and who[0] != owner(n)[0] and not 8700 <= n <= 8851: sys.exit(f"{n} belonged to the other owner")
    make(year[0], n, who[0] if who else None)


if __name__ == "__main__":
    main()
