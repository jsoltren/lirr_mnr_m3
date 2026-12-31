# LIRR M3 and Metro-North M2 research notes

Findings behind `m3.scad`, 2026-12-29, and `m2.scad`, 2026-12-31: see [The M2](#the-m2). Heights are above top of rail (ATR); lengths are from the cab face.
HO conversion: mm = inches x 25.4 / 87.1.

Confidence: **W** published figure, **D** the DOT truck report [9], **d** scaled from the Budd brochure drawing, **M** measured from photos, **G** guess or simplification.

## Main dimensions
No dimensioned drawing of the whole M3 was found; the DOT report [9] has figures for its trucks. nycsubway.org has datasheets for subway cars only; its LIRR pages are photo galleries.

| Item | Prototype | From |
|---|---|---|
| Length per car | 85' 0" | W [1] [2] |
| Width, height, floor | 10' 6", 13' 0" without horns, 4' 0" | W [1] [2] |
| Truck centers | 59' 6" | D (p. A1-40); d agrees |
| Wheelbase, wheel diameter | 102", 32" | D (p. A1-32); d agrees on the wheelbase |
| Door centers | 244.5" and 767.5" | d, M |
| Door opening | 50" wide, top at 127.5" ATR | d |
| Cab face to blind end wall | 1002" | d |
| Window groups | 59-177, 318-436, 451-566, 582-699, 842-960" | d, M |
| Window frame heights | 87-109.5" ATR | M, from 9825 and 8023; the drawing gives 88.7-110.3 |
| Mouldings | 59" and 79" ATR | M, from the head-on photo; the drawing agrees |
| Trucks | General Steel GSI G70, drawing 35765, cast by Buckeye | W [1] [3], D |

**The brochure drawing [4]** is a side elevation and floor plan of the M2, the New Haven Line version of the same Budd body. It has no
dimensions. Its scale comes from 59' 6" truck centers. That was an assumption at first; the DOT report confirms it:
- The truck centers and wheelbase then measure 59' 6" and 8' 6" (ratio 7.0), and cab face to the middle of the pair 1019", against 1020" for 85 ft.
- 16 points along the side (doors, windows, ends) were compared with two M3 photos by a projective fit: 1.6" rms for 9837, 2.8" for 9818.
  So the drawing holds lengthwise, unlike the R46 datasheet.
- What the M2 has and the M3 does not: the high roof equipment and the pantograph.

Figures that disagree: the DOT report rounds the car to 10.7 ft wide and 12.9 ft high. The model keeps 10' 6" and 13' 0" from [2].

## The cars (W, from [2] unless noted)
- **Order:** 316 M-3 cars, 174 for the LIRR and 142 M3A for Metro-North (8000-8141). 130 were ordered from Budd in April 1981 and an option for
  186 more taken up in April 1982. $317,867,677 in all, $1,887,860 per pair as the base price [3].
- **Builder:** Budd, later Transit America, Red Lion plant, Philadelphia. Stainless steel, shot-welded, with fiberglass ends on the cab ends only.
- **Dates:** the first two cars were shown at Penn Station on April 5, 1983 [3]. Built 1984-86; the fleet list says 1985-86 for the LIRR's. First LIRR trip
  September 10, 1985, Jamaica to Penn Station.
- **Numbers:** 9771-9944. 9891 and 9892 became 9945 and 9946 after the shooting at Merillon Avenue on December 7, 1993.
- **Pairs:** even "A" cars have the batteries, low voltage supply and auxiliary inverter; 112,400 lb (the DOT report has the same).
  Odd "B" cars have the lavatory, air compressor and speed control; 109,200 lb. LIRR trains are 2 to 12 cars (170 to 1,020 ft), and M1 and M3 pairs run mixed.
- **Changes from the M1:** GSI trucks, cooled and stronger traction motors, an inverter in place of the motor-alternator set, better heating and air conditioning,
  no automatic train operation circuits [3].
- **Equipment:** third rail, 650-750 V DC; cam-controlled resistance switching; 4 motors, GE 1261; dynamic and air brakes; WABCO N-2 couplers; Trane air conditioning
  [3]; halogen headlights; cab signals with ATC, later PTC. 100 mph design, 80 mph service.
- **Power:** the sources differ. 4 x 150 hp in the 1983 specification [3], 4 x 160 = 640 hp in the page's table, 704 hp per car in the LIRR fleet list of 2008.
- **Doors:** at the quarter points, two leaves. An indicator light over each is lit red while it is open.
- **Later:** 9776 was wrecked in the 1990s and its mate 9775 became adhesion car E775; 9901-9902 became E901-E902 in 2018. 9870 burned in 2013, and its mate 9869 then ran
  with 9772. Twenty cars were stripped for parts from 2011 to 2013 and scrapped in 2018. More left on flat cars in November 2021. Some went back into service in August 2022.
- **For lettering:** the older cars have the two-tone "M" logo, later covered by the blue MTA disc. The page [2] says a horizontal yellow band marks a car without PTC, which may not lead a train (9825 in 2022).
  That cannot be the band across the front: 9779 leads a train with it in 2007, 9772 and 9925 in 2019. What it looked like is not known.
  "Watch the Gap" signs beside the doors: diamond shape 1990-2009, triangle since. An emergency access label is on the other side of the door.

## What makes it an M3
- **Air intake louver** in place of one pane of the middle window group, for the traction motors [2] [5]. It is the front pane on the
  left side (9946, 9773, 8023) and the rear pane on the right side (9945, 9818). No photo shows both sides of one car.
- **Sliding cab side window** on outside tracks, three marker lights behind it, and no covered-over destination sign [2].
- **Locker for the safety chains:** a thin upright door in the face [2].
- **Yellow lips** on the sills of the side doors [2]. For painting.
- **Twin headlights** in a box over the storm door: LIRR cars. Metro-North's have one lamp.

## Shape (M)
- **Cross-section and face:** measured on a telephoto view, almost head-on, of a Metro-North M3A [a], scaled to 10' 6" at the upper moulding.
  Width is 126" at 79" ATR, about 124" at 59", 116" at the roof seam (131"). The bottom of the skirt, 115", is the least certain.
- **Cab end in plan (d):** nearly flat across the door, swept back 9" at 56" from the center, then a sharp corner back to 17". The fiberglass
  part ends 20.5" back. The corners are round (9928, 9946) and run into the brow and roof without an edge.
- **Forehead (d):** starts at 133-136" and curves back about 20" to the roof.
- **Surface:** smooth curves through the measured points above. In between it is interpolated. The skirt really has a crease at the lower
  moulding; here it is rounded a little, behind the moulding.
- **Roof:** corrugated along the middle, smooth shoulders, one low intake over each shoulder at about four places. Ribs are at 1.2 mm
  pitch, coarser than real. The blind end is flat with a diaphragm frame.

## Interior
- **Seats (d) [4]:** 2+3 across, rows about 33.5" apart, all facing the nearest doorway, with pairs backed onto each doorway partition. The bench for
  three is on the left ahead of the first door and on the right behind it. Photos [b] [c] [6] show the same pattern.
- **Count:** 118 in the model. The published figure is 120 [1]. A forum post says the motor air ducts cost the M3 three seats [5]; the
  model loses two, one at each duct.
- **Two interiors:** odd ("B") cars have the lavatory, air compressor and speed control; even ("A") cars the batteries and inverter [2].
- **Lavatory (d, M):** the brochure's B car [4] gives place and size: 932-984" from the cab, side wall 20" from the center, folding door, counter, toilet, a
  locker behind it, and three rows of seats for two in front. It is on the left there, but on the right in 9807 [d] and M1 9547 [g], seen toward the blind end with the numbers readable.
  So the LIRR's B car is the brochure's, mirrored. That fits 9837 [6], an odd car whose bench for three is on the left at the front. Then the front and middle are
  the same as in even cars, and only the rear differs. Seats: 114 (118 less 4). The sinks were removed later and the water shut off [2]; the model has the counter.
- **Wheelchair space:** the 2012 LIRR photo [2] shows a wheelchair sign on the partition at the second door, right side, and no seats behind it. Car number not known. Optional in the model.
  Probably the even cars: 9946 (left) and 9818 (right) have a blue wheelchair sign outside at the second door, 9773 (left) and 9945 (right) do not.
- Not found: any other kind of interior. Metro-North refreshed some M3As in 2006/07; the LIRR's kept wood grain and red and blue seats [1].
- **Seat backs:** the aisle seat of a bench for three has a lower back with a grab rail [c] [6].
- **Ducts:** tapered housings against the wall, one per side, behind the louvers [c].
- **Cab:** engineer on the right, desk with controller, reverser and display, door control panel by the side window, from photos of an M3 desk
  [2] and an M1 cab [e]. Cab size is from the floor plan. The other side is simplified (G).
- **Ceiling (M):** measured by perspective in the photo of M1 9547 [g], where the window height and wall width give the scale, and compared with 9807 [d], 9837 [6] and the
  M3A photos [c]. Expect errors of 2 to 3".

| Item | Used |
|---|---|
| Panel down the middle | 138" ATR, 60" wide, edges slanting up over 4" |
| Coves | top 141", radius 17", down to the racks |
| Lower ceiling at the doors | 130.5" ATR, 64" to each side of the door center, which is where the door pockets end |
| Lights in the panel | 54 x 5", across the car, 33.7" apart like the seats: 11 between the doors (counted 10 or 11 in [c]) |
| At the doors | two square panels in the middle, grilles beside them, lights at the doors and over the seats behind them |
| At the blind end | two short lights with a grille between |
| Luggage racks | wall at 115", edge at 120" and 16" out, cross slats; steeper and shorter in the model |

- Positions of the lights ahead of the first door are a guess (G). The space above the ceiling is solid in the model.
- **The model's ceiling is simpler than this,** to print with a single line of supports. The table is the real car. The first version followed it, but the hanging panel, the round coves and the sunken lights needed supports
  under the whole ceiling: 2.8 h and 20 g per car. What is kept: both heights, how far the low parts go, and the places of the lights. What is changed:
  - One flat middle, 68" wide in the high parts and 84" in the low ones, and sides that slope up to it at 30 degrees. Nothing hangs lower than what is beside it. In the low parts the slope ends just above the door windows.
  - Lights are outlines, 0.5 mm wide and two layers (0.24 mm) deep, right across the flat middle. They run the way the bridges do, so no bridge ends in mid-air. Lines along the car would cut the bridges.
  - No grilles, square panels or joints in the coves.
- **Desk, as labelled in [2]:** master controller (power, coast and brake in one handle) on the right, reverser and key switch left of it, display with
  signal speeds in front, horn, acknowledgment lever, uncoupling switch and ammeter at the left, buzzer and brake pipe charge at the right. A tray for the timetable was added with
  PTC. The model has the controller, reverser and display.
- **Colors, for painting:** LIRR cars have red and blue seats, wood-grain bulkheads, beige walls and ceiling, wallpaper with the state seal, tan ribbed floor in the doorways.

## Markings (M)
For `decals/decals.py`. Inches: x from the cab face, z above the rail, y from the middle of the car. Measured on 9773 [h], 9945 and 9946 [i] and 9818, against the windows and doors of the model;
the sides agree to about 2". The main ones look the same from 9779 in 2007 to 9818 in 2024 [2].

| Marking | Size | Where |
|---|---|---|
| Front logo: MTA disc over "Long Island / Rail Road", blue | disc 16.2, text 31 wide | opposite the engineer; disc y 28.6, z 125; the text starts under its left edge |
| Front band, yellow | between the mouldings, z 59-79 | round to the cab joint; number on the storm door, 17.4 x 4.3, z 68.7 |
| Black panel | y 15-51, z 83-131 | round the engineer's window, and the storm door over the yellow |
| Side logo on a bright panel | 43 x 23, disc 9.8 | behind door 1 and ahead of door 2, z 86-109; disc on the left on both sides of the car |
| Number, wide and square | 15 x 4 | sides: x 295, z 71; blind end: right of the door, z 81.5 |
| Number plate | 17 x 6 | over the cab window. White on 9818, cream on 9945 and 9946 |
| Flags, five stars, "WE SERVE WITH PRIDE" | 32 wide | x 92-125, z 114-127; not mirrored |
| METROPOLITAN TRANSPORTATION AUTHORITY, spaced serif capitals | 3.3 high | x 347-446, 463-579, 594-670, z 117.5 |
| "Watch the Gap" triangle | 8.5 x 9 | both sides of each door, z 117, and on each door window, z 105 |
| Emergency access label | 16 x 8 | ahead of door 1 and behind door 2, z 106 |
| Wheelchair sign, blue | 8 x 7 | behind door 2 of even cars, z 116 |
| Caution label, orange; white label with a red arrow | 8 x 4; 11 x 3 | skirt, x 216 and 735; x 191 (seen on 9773 only) |
| "DANGER 750 VOLTS" | 9 x 5 | blind end, right of the door, z 56 |

- The black sign beside the gap signs, the red one at the top of the door windows and the white one with the arrow are too small to read on any of the photos.
- The space ahead of door 2 is flat for 40.4" on the model, so the side logo decal is 40" long, not 43".
- The outline of the MTA disc comes from `MTA New York City Subway - Roundel.svg` on Wikimedia Commons. The square numerals are drawn after the photos; Metro-North used the same ones, and 8023 shows 0 and 2. 6 was not seen.

### LIRR M3 about 2001
For `decals/decals_2001.py`. Sizes and places are those of the later set, except as noted.

| Feature | About 2001 | Evidence |
|---|---|---|
| Nose | yellow band, black number, twin headlight | M1 or M3, September 2002 [o]; 9821, April 2006 [p]. The yellow came to the M1s by the late 1980s and to the M3s too [13] |
| Front logo | MTA disc on a pale patch, about 40 x 32 | [o]. Without the patch on 9821 [p] and 9779. The patch covers the older M logo |
| Older front logo | M ball over "Long Island / Rail Road" | 9883 on [2], Mineola, "1990's". In the set for the 1990s |
| Sides | bare steel | 9883 in the 1990s, 9779 in 2007 [2] |
| Blue side band | on a few cars | Gone from most by 1991 [14]; the M3s that kept it had their original paint [13]. 9804 in a photo on [10] |
| White number in the band | near the first door | [11] only |
| Gap signs | diamonds, about 6.2 x 6.8, low on the door glass, z 95 | 9779 in 2007 [2]. [2] dates the diamond 1990-2009, the triangle from 2009 |
| Door sills | bare | 9779 in 2007 [2] |
| Red sign at the top of the door glass, emergency access label, white label on the skirt | as in the later set | 9779 in 2007 [2] |
| Flags and motto | probably not before September 11, 2001 | revived after that, say posts of 2005 and 2006 [15]; not on 9883 in the 1990s, there on 9779 in 2007 |

- On the decal the patch is 37 x 29 and its logo 5% smaller, so that it ends above the raised hatch beside the storm door.
- The black sign, the caution labels and the wheelchair signs of the later set are left out: no early photo shows them. The blind end is taken from the later set.

### LIRR M3 as delivered, and in the 1990s
For `decals/decals_early.py`. Nearly all of the first is on the builder's photo of 9837 [2], black and white, 1985 or 1986. Scaled with the doors, mouldings and windows of the model.

| Marking, 1985 | Size | Where |
|---|---|---|
| Band, blue | between the mouldings | all round, on the nose too; the mouldings are bright |
| Two-tone "M" | 14 x 12.5 | sides: beside each door, toward the middle of the car, x 294 and 721, z 98; left stroke lighter than the steel, right one darker |
| The same, dark, with small words under it | 14 x 12 | nose, opposite the engineer, y 36, z 113 |
| Number, white | 15 x 4 | in the band, x 296, z 71 |
| METROPOLITAN TRANSPORTATION AUTHORITY, number plate, F | as later | as later |

- No headlight over the storm door, and the window surrounds are one dark panel with the storm door.
- Guesses: the two blues of the "M", and LONG ISLAND as the words under it, after NEW HAVEN on the M2s. The logo was designed by Peter Muller-Munk Associates in 1968 and replaced in 1994 [16].
- **1990s:** 9883 at Mineola [2]: yellow nose with the number, "M" in a blue ball about 14 across over two lines of blue words, no band on the side. Only its first few feet are in the picture. The two-tone "M" on
  the sides is kept from 1985, since [2] says the MTA disc later covered it. Diamonds on the doors from 1990 [2].

### Metro-North M3A
For `decals/decals_mnr.py`. Sides from 8023 (left, nearly broadside, 2018), to about 3"; 8121 and 8010 (right) for what differs there. Front from the telephoto view [a] and museum car 8003 [j].

| Marking | Size | Where |
|---|---|---|
| Chevrons, blue and white | white 5.3 of every 10.5, slope 49 degrees | front, z 59-79, round to the cab joint; rising to the middle of the storm door |
| Front panel, blue | y to 53 at the bottom and 50 at the top | z 79 to about 134, over the storm door and round the engineer's window |
| Front logo, white | disc 17, text 27 wide | opposite the engineer; disc y 24, z 123; text z 112 and 106. No front number |
| Side band, blue | between the mouldings | cab joint to blind end, except at the doors |
| Number, white, in the band | 21.6 x 6 | x 508, below the middle windows |
| Side logo, blue | disc 9.7, about 40 long | between door 1 and the windows ahead of it, and behind door 2; disc on the left on both sides |
| Number plate | as on the LIRR's | white |
| Gap triangle | as on the LIRR's | the same places, but low on the door windows, z 95 |
| Yellow shield | 5 x 5 | under the triangle behind door 1 and ahead of door 2 |
| Orange label | 18 x 5 | under the middle windows: x 492 on the left side, about 525 on the right |
| Wheelchair sign | 5 | even car 8010, right side, behind door 1. Not on 8121 or 8023. The LIRR's is at door 2 |
| Labels on the skirt | orange 13 x 3, white and red 9 x 3 | x 194, about 750 and 783; estimates |

- The door sills are bare metal, not yellow. The words METROPOLITAN TRANSPORTATION AUTHORITY and the flags are not there.
- Blind ends not seen. The left side of an even car not seen.

### Metro-North M3A in 1984 and 2006
For `decals/decals_early.py`. 1984 is the look of the first row of the next table [10], without the diamonds and the headlight, which came later. 2006 is [k]: blue panel with the white MTA disc beside a black storm
door, over a plain blue nose. Its sides are not seen; they are those of 8023, with the diamonds of the time.

### Metro-North M3A about 2001
For `decals/decals_mnr_2001.py`. No dated photo of an M3A from 1997-2005 was found, so this is put together from other cars and from Rapido's artwork.

| When | What | Source |
|---|---|---|
| 1984 | Blue band all round, "M" ball, "Metro-North Commuter Railroad" | [10] |
| late 1990s | headlight added over the storm door | [10] |
| about 1998, or the mid-2000s | "M" ball gives way to the MTA disc. A forum post says most M-1s and M-3s still had the ball until about 1998; Rapido says it went in the mid-2000s | [12], [10] |
| 2006 | Both noses in service: M3A with the MTA disc on a blue panel over a plain blue nose, August [k]; M1A with chevrons, by July [l] | photos |

So in 2001 the nose was very likely still plain, and there were probably cars with either logo. The decal set has both; the ball is the main one.

| Marking | Size | Where | Source |
|---|---|---|---|
| Ball, front | 19 | opposite the engineer, y 39.4, z 122 | M2 in 2009 [m]; Rapido draws 17 |
| Name, front: three slanted lines | 24 wide, capitals 3.1, 3.7 apart | y 26-50, z 97-107 | [m] |
| Ball, sides | 24.5 | left of each door, z 98.5 | [11] |
| Name, sides | 37 wide, capitals 4.5, 5.2 apart | right of each door, z 98 | M2 in 1994 [n], flattened with the window as the scale: 37.3 wide, 5.1 apart. [11] gives 37.6 |
| METROPOLITAN TRANSPORTATION AUTHORITY | as on the LIRR's | over the windows | [11] only |
| Number plate | as on the LIRR's | cream | [n] |
| "Watch the Gap" diamond | about 6.2 x 6.8, as on LIRR 9779 | low on the door windows | [n] |

- The M is white, clearly lighter than the body [m]. The storm door and the surround of the engineer's window were black, and the mouldings across the nose bright.
- The M2s have the state seal where Rapido puts the ball on the sides, and red where the M3A has blue.
- Left out: "NO SMOKING" over the name, the telephone and wheelchair signs of the M2 [n], since nothing shows them on an M3A.

## Trucks (D)
The DOT report [9] has an exploded view of this truck (PDF page 108, A1-30), a schematic (A1-31) and tables (A1-32 to A1-41). The PDF is [in `docs/`](docs/DOT-FRA-ORD-96-01-Design%20Data%20on%20Suspension%20Systems%20of%20Selected%20Rail%20Passenger%20Cars.pdf).
The truck in the model was redrawn from it. Before that its frame was a guess.

| Part | Report, inches | In the model |
|---|---|---|
| Frame | one casting, arched over the axles, dipped under the bolster, with end cross members | same; top at 33", 24" at the dip |
| Equalizer beams | 22.9 from the center line, center of mass 14.4 up | set in the face of the frame, 9 to 14 up; the hooks over the bearings are merged into the frame |
| Primary springs | 28.5 from the truck center, 19.2 up; 4 sets of double coils | same places, two coils side by side |
| Motors | 31.8 from the truck center, 17.35 up | same |
| Gear boxes | on the axles, 4.8 off center | covers above the axles, so that the axles can be snapped in |
| Tread brakes | one at each wheel, bolted to the outside of the frame | same; shape from the drawing |
| Center bowl | 22 diameter | same: a plate on the truck in a socket in the bolster |
| Side bearings | 2, between frame and bolster | on the bolster, .4 mm above the frame |
| Air springs | 40 from the center line, middle 39 up | same place; the top is hidden in the floor |
| Anchor rods | 55.3 from the center line, 19.7 up | same |
| Vertical dampers | 56.7 from the center line | 55.2: kept inside the skirt |
| Lateral dampers | not given; 15.5 from the truck center on the MBTA version (A1-20) | there |

- **What turns:** the frame turns under the bolster. The anchor rods and dampers tie the bolster to the body, so it does not turn with the wheels. On the model,
  too, bolster, air springs, dampers, rods and brackets are part of the chassis, and frame, beams, springs, brakes and motors are the truck.
- **Photo check:** 9818 shows the bracket at the end of the bolster with the damper in its slot, the rod with round bushings at both ends, and the V bracket, as in the drawing.
- Wheels are 32" (profile AAR B-32). The model's 33" ones come from the R46 and are what is sold in HO. An earlier guess of 36" from photos was wrong.

## Underfloor (M)
- **Inside bearings:** clear in the drawing, in the builder's photo of 9837 [2], in [f] and on preserved M1 9548. Wheel faces are fully exposed.
- **Every part, with its position in each photo: `docs/chassis_labels.pdf`.** Positions were solved again on 2026-12-29 with a camera fit for each photo (position, direction, focal
  length) that puts the equipment 10 to 20" behind the side of the car. The first version ignored that and had most boxes 5 to 25" too far forward.
  Now the cars agree to about 5": the resistor grids, for one, start at 260-264" and end at 371-376" on the five measured that way.
- **9945 and 9946 [i]**, a pair photographed from a platform on the same day, fill the two gaps: an even car from the left and a recent odd car from the right. The views are very oblique, so an
  error of 1" in depth moves a part 5" lengthwise. The camera was solved in three dimensions with the focal length from the EXIF data (57 and 52 mm), then lined up on the resistor grids.
- **Even, left:** 9946. White cabinet at 497-549" with a slotted door, hoses and a strap, where odd cars have valves, a post and a mesh box.
- **Odd, left:** 9773 [h], broadside and in the sun. Cream air duct with a round pipe to the rear truck and a low mesh-fronted box under it.
- **Low box, left rear:** the same on both. Its length and its height off the rail on 9946 match 9773 only if its face is about 38" from the center, so it hangs well in from the side, behind the duct.
- **Even, right:** 9818. Gray cabinet at 441-512", mesh box at 515-553".
- **Odd, right:** 9837 and 9861 [2] and 9945. Panel at about 440-490", then a long cabinet that ends at 593-594" on all three. 9945 has the box at 624-683" and the shallow box at 694-732"
  like 9818; 9861 has lost the first, and 9837 and 9861 have open air equipment at about 680-800", perhaps the compressor. The model follows 9945 there.
- **Blower:** right under the air intake louver, which supports both its name and the louver's place on the left side.
- The brackets of the rear truck on 9773 measure within 1" of where the DOT report puts them.
- What most boxes are is not known, nor how far in they reach (G).

## The M2
The New Haven Line's M2 "Cosmopolitan", for `m2.scad`: the M3's body, trucks and wheels, and what follows.

### The cars (W)
- 244 cars, 1973-77, by General Electric with Budd, Canadian Vickers and Avco, for the MTA and the Connecticut Department of Transportation [17]. Penn Central ran them, from 1976 Conrail, from 1983 Metro-North.
- Third rail, 650 V DC, and catenary, 12.5 or 13.2 kV AC. Length 85' 1 1/2", width 10' 8", roof 13' 0", top of the housing 14' 9", floor 4' 3" [17] [18]. The model keeps the M3's 10' 6" and 48" floor.
- **Even "A" cars** have the pantograph at the blind end and 120 seats, with the four folding ones beside the cab; **odd "B" cars** the lavatory and 114 seats [18]. The model has 116 in the even car.
- **Numbers:** 8400-8471 MTA, 8500-8571 Connecticut, 8650-8669 Connecticut's bar cars and their mates, 8700-8747 and 8800-8851 divided. Seen: 8706, 8707, 8741 and 8744 Connecticut; 8440, 8448 and 8846 MTA.
- **Critical systems rebuilding** 2001-2008 [19]: from then the red front. Last run December 2018. 8706-8707 are at the Danbury Railway Museum.
- **Bar cars:** 20, built in 1974 as the last of the first order; $436,000 each, 30 ft bar, 180 people with those standing, wood-grain walls with railroad scenes [20]. 8601-8619 (odd) for the MTA, coaches from the
  1980s; 8651-8669 (odd) for Connecticut, last run May 9, 2014 [21] [22]. That their mates are the even numbers one lower is an assumption.

### Outside (d, from the brochure [4]; P, from photos)
| Item | Where, inches | From |
|---|---|---|
| Middle windows | second and third pane blank on both sides, for the air housings behind; no louver | P |
| Bar car | no windows in the three middle groups on the right side, all of them on the left | P: 8657 [22], last trip [q] |
| Housing on the roof | x 176-837 at the foot, 218-802 at the top, z to 177; louvers x 272-742, z 152-169, sloped ends with mesh. Half width 46 at the foot, 38 at z 173 | d; widths P |
| Pantograph, single arm | deck x 839-988, four insulators at x 854 and 910, y 15; knee at x 970, head at 862 | d, P |
| Low box, odd cars | x 867-893, z to 162 | d |
| Marker lights | two, x 77, z 122 and 128 | d |
| Door light, red | x 508, z 137, one each side | P |
| Handrails at the doors | at the left of each door as you face it. On the M3 it is ahead of each door | P |
| Headlight | none when delivered (brochure cover, 1973; Westport, 1980 [r]); later one round lamp, 11" across, z 147 | P |

### Underfloor
- **Even, right, and odd, left:** the brochure draws them as mirror images. 8744 (right) agrees with it.
- **Even, left:** a photo of an MTA "844-" car, with the camera solved in plan from the windows (rms 2.4 pixels). Other focal lengths move the boxes by up to 5".
- **Odd, right:** 8707 at Danbury [s], as far back as the round drum at x 377. Behind it a guess (G).
- **Moved to fit:** the front ladder on the left side of the even car is 7" ahead of its place, since a shell screw is there. The first box starts at x 225, not 222, so that the wheels can turn.
- What was under the bar cars is not known. The model gives them the odd coach's chassis.

### Interior
- **Coaches:** the brochure's plans. Air housings on both sides at x 476-540, 16.5" deep. The odd car is the M3's odd car mirrored: lavatory on the left.
- **Bar car (P):** 8657 [22], a photo of 2012 [23] and the last trip [q], scaled from the windows, doors and ceiling panels.

| Item | Where, inches |
|---|---|
| Bar | right side, x about 352-658, 42 high, both ends turned back to the wall; front at y 7, 6 in the model |
| Behind it | shelves between two columns, slanted picture in the middle |
| Counters | along the walls beside the bar, and under the windows across from it, 37 high there, with openings for waste |
| Lounges | at both ends, x 51-213 and 799-962: benches round three sides, two poles with round tables in each |
| At the doors | screens, wood below and glass above |
| Lockers | at the blind end, both sides, x 962-1002 |

  The model's walls are thicker, so bar, aisle and counters are each 1 to 3" narrower. The ends of the bar are good to about 10". No photo shows a lavatory.

### Liveries
For `decals/decals_m2.py`. Names and logos in the sizes measured for the M3A, which had the same ones.

| | 1973 to 1983 | from 1983 | from 2001 |
|---|---|---|---|
| Nose | red band, black round the windows | the same | red panel up to the top of the door, red and white chevrons below |
| Nose logo, MTA | two-tone "M" 14 x 12 over NEW HAVEN, slate and plum [r] | "M" ball 19, slanted Metro-North Commuter Railroad [m] | white MTA disc, Metro-North Railroad |
| Nose logo, Connecticut | state seal: no early photo (G) | seal 19, same name; white NO SMOKING under the storm door window, New Canaan 2011 [t] | seal 17, same name in white; 8707 [s] |
| Sides, MTA | "M" as on M3 9837 (G) | ball 24.5 beside each door toward the middle, name on the other side, 8448 [24] | small MTA disc and name on the outer side of the doors |
| Sides, Connecticut | seal (G) | seal 24.5 and name, Stamford 1994 [n], New Haven [24] | name as on 8707; disc from other cars (G) |
| Over the windows | METROPOLITAN TRANSPORTATION AUTHORITY (G) | the same, or CONNECTICUT DEPARTMENT OF TRANSPORTATION, x 342-670 [24] [q] | none |
| Number in the band | small, low, just ahead of door 1: brochure | 6" high, x 290: 8440, 8846 | 6" high, x 508 |
| Signs | none | NO SMOKING over the name, telephone and wheelchair at door 1 [n], diamonds on the doors | triangles, orange label |

- **Bar cars** wore the coaches' liveries. 8669 had the red front [25]. On the last trip in 2014 the sides still had the seal and Metro-North Commuter Railroad, with triangular gap signs, and a "Café Car" sign at the door [q].
- The red of 1980 [r] is brighter and more orange than that of the rebuilt cars. The seal is simplified: vines, ribbon and crest are too small to print.
- Some early cars are said to have had PENN CENTRAL under the cab window [26]. No photo was found; it is not in the sets.

## Model engineering
| Item | Value |
|---|---|
| Shell wall | 1.3 mm at the thinnest |
| Raised trim | 0.45 wide, 0.35 mm high |
| Chassis clearance | 0.25 mm per side |
| Interior partitions | 0.85 mm, two lines of a 0.4 nozzle |
| Bearings | bore .3 mm over the axle, which turns well in print. Mouth .32 mm under it for .25 mm of height; it was a sharp edge .23 under, and axles fell out. `truck_metal`: still that, not printed yet |
| Printed wheelsets, glued | 3.6 mm axle, 2.1 mm into each wheel, 14.4 mm between wheels. Recess .12 mm wider than the axle along three lines, .32 between them. It was round, .25 wider and 1.5 deep, which left a little play in print |
| Printed wheelsets, screwed | from the R46: 3.6 mm axle with 2.0 mm bore, 1.8 mm hole in the wheel, M2 x 6. Head (5 x 1.7) seated .7 mm below the wheel face; about 4 mm of thread in the axle. Clear to 13 degrees of swing; on the R46's 1 mm hub it touches the brackets somewhere between 8 and 10 |
| Bought wheelsets | 33" HO, code 110, 3/32" or 2.0 mm shaft, axle up to 1.018" |

- `wheels.stl` has the R46's tread and flange with rounder circles: every corner of that part of the R46's mesh lies on it. The dished face, hub and axle end follow the DOT drawing.
- Screw blocks are in the doorways, where nothing stands over them. That is why the interior has no loose corners like the R46's.
- The interior is printed in two halves, cut at 503" between the back-to-back benches, where only the floor crosses. Ahead of the second door the two interiors are the same,
  so there are three halves, not four.
- Checked in software: closed meshes; no contact between shell, interior, chassis and trucks (at 0 and 12 degrees either way), or between trucks and axles; chassis and
  interior passing into the shell at 2 and 15 heights. This is the R46's list of checks, without those for its split and paper parts.
- A whole M3 has been printed. Not checked: the grip of the new clips and recesses in a print, coupler height, coupled pairs on curves.

## One plate per car
`plates/M3_plates.3mf` and `plates/M2_plates.3mf`, written by `plates/make_plates.py`, after the R46's. Checked by slicing all five plates with Bambu Studio 2.9.2 from the command line, without warnings, and measuring
the G-code. Not checked: opening them in the program's window, and a print of these files.

**The whole car fits on one bed,** which we first found by printing one. A first calculation, with rectangles and the whole front kept free for the purge lines, had said no. In fact:
- On the bed they are narrower than higher up: shell 34.3 of 37.4 mm, chassis 30.4 of 35.6. Their ends are rounded.
- Only the shell has to stay off the purge lines. The chassis lies on its floor, which the interior covers.
- Brims may be cut off at the edge of the bed.

| Angle | Kept at the edge | Between shell and chassis | The same, first layer |
|---|---|---|---|
| 37 | 1 mm | 9.4 mm | 13.5 mm |
| **37** | **1.5** | **8.0** | **12.1**, room for two 5 mm brims |
| 38 | 2 | 4.8 | 8.9 |
| 39 | 3 | 0.4 | 4.5 |

- **Limits of the X1C:** it cannot print the front left 18 x 28 mm. Purge lines take the front up to y = 5 at x = 18-240, and up to y = 14 at x = 239; flow calibration draws up to y = 14 as well. Those are places on the bed: in the
  G-code y is 2 mm lower, the profile's `extruder_offset`. Everything but the chassis stays clear of all of it.
- **Layout:** the long parts fall from the back left to the front right, the shell behind the chassis, half an interior on each side. The small parts go in the corners. The script stops if parts or brims come too close.
- **Supports down the ceiling:** a line 6 mm wide in pieces that stop 1.2 mm short of each step in the ceiling, as on the R46, and pads under the four screw blocks.
  - **The type must be "tree (manual)".** With "tree (auto)" the slicer supported the whole ceiling, even with "Support critical regions only" and with a ceiling that prints without any.
  - In the first layer of the high ceiling no line runs more than 10 mm with nothing under it. In the low ones it is about 9 mm, but for 8 lines right beside the steps, with up to 17 mm.
  - The even M3's plate, all with the 0.12 mm profile:

| Ceiling | Supports | Time | Plastic |
|---|---|---|---|
| the first one, panel and coves | tree (auto), critical regions only | 11.5 h | 150 g |
| simplified | tree (auto), critical regions only | 11.3 | 151 |
| **simplified** | **tree (manual), 6 mm line** | **9.8** | **140** |
| simplified | tree (manual), 3 mm line: bridges up to 20 mm at the steps | 9.5 | 138 |
| simplified | normal (manual), 6 mm line | 9.3 | 153 |
| simplified | none | 8.6 | 132 |

- Bambu Studio puts three or four plates two to a row, the next row below. With the third plate in the first row it reported an empty plate.

## Lessons for the next car
Written for the Amfleet model, whose shell has the same kind of ceiling as the M3's first one, and for any other car of this length. All of it comes from slicing with Bambu Studio 2.9.2 for the X1C, 0.4 mm nozzle, 0.12 mm
layers, and from reading the G-code. **The simplified ceiling has not been printed yet:** print a shell before relying on it.

### A ceiling that needs one line of supports
1. **Nothing may hang lower than what is beside it.** A panel 1 mm below its coves starts in mid-air over its whole length, and the slicer fills everything below it with trees. This cost 2.8 h and 20 g per car, a quarter of the plate.
2. **Bring the sides up at 30 degrees from the horizontal,** straight, from the wall to the edge of a flat middle. Each 0.12 mm layer then steps out 0.21 mm, half a line. The top of a round cove is too flat for that.
3. **Keep the flat middle at 25 mm or less.** With a 6 mm line of supports under it, 9 mm is left to bridge at each side. Here it is 20 mm in the high ceiling and 24 in the low one.
4. **Lower parts at the doors or the ends are fine.** Give each the same section at its own height. The step between two heights is a plain vertical wall. Check that the slope ends above the door windows.
5. **Draw the lights, do not sink them:** grooves 0.5 mm wide and two layers deep, **across** the car, right over the flat middle and 1.5" into the slopes. Bridges run across too, so each stays held at both ends. A line along the car
   would cut every bridge it meets. Lights that run along the real car, like the Amfleet's two strips, are better drawn on the slopes, or shown by the crease where the slope begins (not tried).
6. **The interior follows the ceiling.** Its partitions are cut 0.4 mm below it, so new shells need new interiors. If the new ceiling is nowhere higher than the old one, new interiors still fit old shells.

In `m3.scad` this is `above_2d()`, `above()`, `above_low()`, `drawn()` and `lights()`: about 20 lines, with height, half width and slope as parameters.

### Supports
- **Use "tree (manual)" with support enforcers.** The automatic types add supports of their own, even with "Support critical regions only" and an enforcer already in place: 11.3 h against 9.8 for the same shell.
- **Mark everything that needs support,** as nothing else gets any: here the line, and the four screw blocks that stick out from the walls.
- Enforcer strips are 6 mm wide, from 0.7 mm below the ceiling to 1.4 mm above it, one for each part of the ceiling. They stop 1.2 mm short of each step. Under 1 mm the slicer may support the full width (seen on the R46, with automatic
  supports); over 2 mm, lines beside the step bridge the full width.
- A 3 mm line saves 0.3 h but leaves bridges of 20 mm at the steps. "Normal" supports are 0.6 h faster than trees and use 13 g more. No supports at all saves another 1.2 h and leaves 20 to 24 mm bridges everywhere.

### A whole car on one plate
- **Two parts of 296 x 37 and 288 x 36 mm fit side by side** on the 256 mm bed at 37 degrees, with both halves of the interior and all the small parts. Work with the real outlines, layer by layer, not with boxes: a car body is narrower at the
  bottom, and its ends are rounded.
- Only the part has to fit, 1.5 mm from the edge. **Its brim may be cut off** by the edge of the bed.
- **Put the chassis over the purge lines,** at the front. It is printed on its floor, which the interior hides. The shell stands on its visible lower edge, so keep it clear.
- Aim for 10.4 mm between big parts on the first layer: two 5 mm brims.
- Give small parts with little contact a brim too, like the axles: one loose piece can spoil a 10 hour plate. Better still, build tiny parts into the big one: the M2's headlight was a part to glue on at first,
  and is now part of the shell.
- `plates/make_plates.py` can be taken over: change `PROJECTS`, `PLACES`, `CEILING` and `BLOCKS`. It stops if anything is too close. The angle came from trying every degree, pushing each part as far into its corner as it goes, and
  measuring the gap; the edge distance and the gap trade against each other as in the table above.

### Checking it
- Slice from the command line, a minute per project:
  `flatpak run --filesystem=home com.bambulab.BambuStudio --slice 0 --outputdir OUT --export-3mf sliced.3mf project.3mf`.
  With `--debug 2` it also prints the warnings that its window shows: look for "slicing warnings". They are **not** in the sliced file, and the return code is 0 all the same.
  Start two of these at least 3 seconds apart: in the same second they share a temporary folder and one fails with "can not be parsed". Look at the return code, as an old result may still be there.
- `python3 tools/check_gcode.py OUT/sliced.3mf 1 first.png` lists the bridges over 10 mm by layer, weighs the supports and draws the first layer. Lines that lean out along a wall, over windows and under racks, are in the list too:
  compare with a shell that printed well.
- Compare time and weight with supports turned off. The difference is what the supports cost.
- **"Floating regions" names a part without supports whose first layers step out over nothing.** The M2's first headlight did: the front of its foot was curved like the cab and lay nearly flat on the bed, so the second to fourth layers
  reached up to 1.1 mm past the ones below. Give such a part a flat face to lie on, or do away with it: the headlights are now part of the
  shells, where they print upright. A lamp that sticks out needs a 45 degree slope below it.

## Wheelsets
- NorthWest Short Line's catalog [7] is the only maker's list found with shaft sizes: 33"/110 wheelsets come with 3/32" or 2.0 mm shafts, and with
  pointed (1.015") or flush (.797") axles. It describes flush axles as meant for wheelsets with inside journals.
- InterMountain gives 1.006" [8] and a retailer gives 1.018" for Kadee #520, but no shaft sizes. In InterMountain's photo the shaft is straight and
  about 2.3 mm (M, poor resolution).
- Pointed axles would touch the V brackets from somewhere between 4 and 8 degrees of swing, so the brackets are hollowed out behind.
- None of this has been tried with real wheelsets.

## Open questions, most useful first
For the M2: a color photo of an M2's side before 1983, above all of a Connecticut car; the right side of an odd car behind the middle, underfloor; and what was under a bar car.

For the M3:
1. A dimensioned M1 or M3 drawing. It would settle the skirt and the underfloor boxes. General Steel drawing 35765 would settle the truck.
2. Whether both louvers are placed as modelled on every car: two photos of one car, one from each side.
3. The M3's own floor plan, for the seats next to the ducts, and proof that the wheelchair space is in the even cars.
4. A broadside view of the left side of an even car, underfloor; and any photo of the underside.
5. The blind end, straight on.

## Sources
1. https://en.wikipedia.org/wiki/M1/M3_(railcar)
2. http://www.trainsarefun.com/lirr/M3/M3.htm (history, data table, 2008 fleet list, labelled cab controls, builder's photos of 9837, assembly line, side view of 9825, front of 9928). Its data table and history are partly from Wikipedia
3. "M-3 Commuter Rail Car Specifications", MTA press release, April 1983, scanned on [2]
4. https://en.wikipedia.org/wiki/File:COSMOPOLITAN_SEATING.png (Budd brochure, M2)
5. https://railroad.net/m3-car-diagram-t161563.html
6. Interior of 9837, builder's photo, on [2]
7. https://cdn.shopify.com/s/files/1/0250/4032/2669/files/Wheel_sets_2.pdf (NorthWest Short Line wheelset catalog)
8. https://www.intermountain-railway.com/wheels.htm
9. "Design Data on Suspension Systems of Selected Rail Passenger Cars", DOT/FRA/ORD-96/01, section A1.3 "Powered GSI-G70 truck for LIRR M3 MU car", pages A1-29 to A1-41
10. https://rapidotrains.com/m3-m3a-railcar-history-masterclass
11. Brochure for Rapido's HO M3 and M3A, artwork "Blue Band / w/Headlight", https://rapidotrains.com/media/pdf/207%20-%20Budd%20M3_M3A%20Cars%20WEB%20(2).pdf
12. https://railroad.net/the-name-metro-north-t43957.html (post of October 2007)
13. https://railroad.net/first-day-of-m1-service-t157169-15.html (post #1288394)
14. https://railroad.net/p72-mta-quot-blue-stripe-quot-paint-schemes-t174227.html
15. https://railroad.net/post201754.html
16. https://www.nytransitmuseumstore.com/pin-m-logo-dual-color.html
17. https://en.wikipedia.org/wiki/M2/M4/M6_(railcar)
18. Brochure "The Cosmopolitan", 1973: `COSMOPOLITAN.png` and [4] on Wikimedia Commons
19. https://portal.ct.gov/dot/publictrans/office-of-rail/m2
20. Penn Central Post, March 1974, p. 7, http://www.canadasouthern.com/caso/post/images/post-0374.pdf
21. https://railroad.net/bar-cars-end-of-an-era-t151855.html, https://en.wikipedia.org/wiki/Bar_car
22. https://www.untappedcities.com/when-metro-north-had-a-jungle-tiki-bar-car-on-its-trains/ (inside 8657)
23. https://www.flickr.com/photos/qsctmc295/8172150835/
24. https://trainweb.us/asamtrak911/proto/mncrcdot.html (8448, and a broadside view of a Connecticut car at New Haven)
25. https://www.flickr.com/photos/29997762@N05/5365172252
26. https://railroad.net/metro-north-m2-multiple-unit-cars-t33082.html

Photos on Wikimedia Commons, https://commons.wikimedia.org/wiki/Category:M1/M3_(railcar). Not copied here; check each page for its license.
- 9818: `Long Island Rail Road M3 (May 2024).jpg`; 9945 and 9946: `Long Island Rail Road car 9945 (9946), Port Washington, March 21, 2024.jpg`
- 8023: `Williams Bridge MNRR; M3A Number 8023.jpg`
- [a] `Metro-North M3A train approaching Harlem-125th Street July 2026 2.jpg`
- [b] `LIRR-Budd-M3-Interior.png`
- [c] `Budd Company M3A Metro-North Railcar Interior @ Grand Central Terminal.jpg`
- [d] `LIRR M3 Car Interior bathroom entrance.jpg`
- [e] `M1 cab RMLI 240727.jpg`
- [f] `LIRR M-1 Car No. 9548 - August 2023.jpg`
- [g] `M1 interior RMLI 240727.jpg`, M1 9547
- [h] `LIRR M3 Cars at Jamaica.jpg`, 9773
- [j] `MNRR M3A at Danbury RR Museum.jpg`, 8003
- [i] `Long Island Rail Road car 9945, Port Washington, March 21, 2024.jpg` and the same for 9946
- [k] `M3-Harmon.jpg`, [l] `Mnrr M1A.jpg`, [m] `MTACDOTpic.jpg`, M2 at New Haven, [n] `MNRR M2 at Stamford, 1994.jpg`
- [o] `LIRR (39997352).jpg`, September 2002, [p] `Lirr m3.jpg`, 9821, April 2006
- M2s, in https://commons.wikimedia.org/wiki/Category:M2_(railcar)_of_the_Metro-North_Railroad: [q] `Last of the Metro North Bar Cars` (two photos), [r] `MNRR train at Westport station, July 1980.jpg`,
  [s] `MNRR M2 at Danbury RR Museum.jpg`, 8707, [t] `Crew attending to derailed Metro North train, New Canaan, CT.jpg`

nycsubway.org's robots.txt disallows `/perl/show` to automated tools, which is where its LIRR photos are. Five wiki pages and three thumbnails were
fetched, with pauses. Its LIRR galleries are worth browsing by hand, starting at https://www.nycsubway.org/wiki/LIRR_Long_Island_Rail_Road.
