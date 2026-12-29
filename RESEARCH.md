# LIRR M3 research notes

Findings behind `m3.scad`, 2026-12-29. Heights are above top of rail (ATR); lengths are from the cab face.
HO conversion: mm = inches x 25.4 / 87.1.

Confidence: **W** published figure, **d** scaled from the Budd brochure drawing, **M** measured from photos, **G** guess or simplification.

## Main dimensions
No dimensioned drawing of the M3 was found. nycsubway.org has datasheets for subway cars only; its LIRR pages are photo galleries.

| Item | Prototype | From |
|---|---|---|
| Length per car | 85' 0" | W [1] [2] |
| Width, height, floor | 10' 6", 13' 0" without horns, 4' 0" | W [1] [2] |
| Truck centers, wheelbase | 59' 6", 8' 6" | d: see below |
| Door centers | 244.5" and 767.5" | d, M |
| Door opening | 50" wide, top at 127.5" ATR | d |
| Cab face to blind end wall | 1002" | d |
| Window groups | 59-177, 318-436, 451-566, 582-699, 842-960" | d, M |
| Window frame heights | 87-109.5" ATR | M, from 9825 and 8023; the drawing gives 88.7-110.3 |
| Mouldings | 59" and 79" ATR | M, from the head-on photo; the drawing agrees |
| Trucks | General Steel GSI 70, cast by Buckeye | W [1] [3] |

**The brochure drawing [4]** is a side elevation and floor plan of the M2, the New Haven Line version of the same Budd body. It has no
dimensions. Its scale comes from assuming 59' 6" truck centers, usual for 85 ft Budd cars:
- The truck centers and wheelbase then measure 59' 6" and 8' 6" (ratio 7.0), and cab face to the middle of the pair 1019", against 1020" for 85 ft.
- 16 points along the side (doors, windows, ends) were compared with two M3 photos by a projective fit: 1.6" rms for 9837, 2.8" for 9818.
  So the drawing holds lengthwise, unlike the R46 datasheet.
- What the M2 has and the M3 does not: the high roof equipment and the pantograph.

## What makes it an M3
- **Air intake louver** in place of one pane of the middle window group, for the traction motors [2] [5]. It is the front pane on the
  left side (9946, 8023) and the rear pane on the right side (9945, 9818). No photo shows both sides of one car.
- **Sliding cab side window** on outside tracks [2].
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
- **Odd ("B") cars** have the lavatory, air compressor and speed control; even ("A") cars the batteries and inverter [2]. In photo [d], 9807, the
  lavatory is beside the blind end door.
- **Seat backs:** the aisle seat of a bench for three has a lower back with a grab rail [c] [6].
- **Ducts:** tapered housings against the wall, one per side, behind the louvers [c].
- **Cab:** engineer on the right, desk with controller, reverser and display, door control panel by the side window, from photos of an M3 desk
  [2] and an M1 cab [e]. Cab size is from the floor plan. The other side is simplified (G).
- **Ceiling:** flat strip between sloped coves, lower and flat over the doorways [6]. Heights are estimates (G). It fills up to the roof so
  that the shell prints without supports there.
- **Colors, for painting:** LIRR cars have red and blue seats, wood-grain bulkheads, beige walls and ceiling.

## Trucks and underfloor (M)
- **Inside bearings:** clear in the builder's photo of 9837 [2], in [f] and on preserved M1 9548. Wheel faces are fully exposed.
- The anchor rod joins the bolster to a V bracket on the sill, so the bolster turns with the body, not with the wheels. Putting these on the
  chassis is right for the real car and leaves the trucks free to swing.
- Positions come from the same projective fits as above, good to about 10":

| Item | 9818, right | 9837, right | 8023, left | Used |
|---|---|---|---|---|
| V bracket feet | 85-115 | 86-115 | 100-125 | 88-123 |
| Bolster end | 128-153 | 131-146 | 144-165 | 134-158 |
| Step | 202-225 | 203-225 | 214-237 | 205-226 |
| Resistor grids | 249-358 | 230-364 | 268-378 | 252-362 right, 257-367 left |
| Gray cabinet, right | 422-494 | 432-482 | | 427-490 |
| Mesh box | 497-534 | | 577-614 | 494-534 right, 574-611 left |
| White box, right | 604-659 | 597-670 | | 602-662 |
| Blower end, left | | | 454-475 | 445-467 |

- 8023 reads about 11" too far back near the front, judging by its V bracket and step, and was corrected for that. It is a Metro-North car.
- Grids behind mesh right behind the first door are certain. What most other boxes are is not known, nor how far in they reach (G).
- 9837 (odd) has a large cabinet at 486-577" where 9818 (even) has the mesh box. The model follows 9818.

## Model engineering
| Item | Value |
|---|---|
| Shell wall | 1.3 mm at the thinnest |
| Raised trim | 0.45 wide, 0.35 mm high |
| Chassis clearance | 0.25 mm per side |
| Interior partitions | 0.85 mm, two lines of a 0.4 nozzle |
| Bearings | bore .3 mm over the axle or tube, mouth .23 mm under it |
| Bought wheelsets | 33" HO, code 110, 3/32" or 2.0 mm shaft, axle up to 1.018" |

- `wheels.stl` has the R46's dimensions with rounder circles: every corner of the R46's mesh lies on it.
- Screw blocks are in the doorways, where nothing stands over them. That is why the interior is a single piece, without the R46's loose corners.
- Checked in software: closed meshes; no contact between shell, interior, chassis and trucks (at 0 and 12 degrees either way), or between trucks and axles; chassis and
  interior passing into the shell at 2 and 15 heights. This is the R46's list of checks, without those for its split and paper parts.
- Not checked: a real print, the snap fit, coupler height, coupled pairs on curves.

## Wheelsets
- NorthWest Short Line's catalog [7] is the only maker's list found with shaft sizes: 33"/110 wheelsets come with 3/32" or 2.0 mm shafts, and with
  pointed (1.015") or flush (.797") axles. It describes flush axles as meant for wheelsets with inside journals.
- InterMountain gives 1.006" [8] and a retailer gives 1.018" for Kadee #520, but no shaft sizes. In InterMountain's photo the shaft is straight and
  about 2.3 mm (M, poor resolution).
- Pointed axles would touch the V brackets from somewhere between 4 and 8 degrees of swing, so the brackets are hollowed out behind.
- None of this has been tried with real wheelsets.

## Open questions, most useful first
1. A dimensioned M1 or M3 drawing. It would settle the truck centers, wheel size and skirt.
2. Whether both louvers are placed as modelled on every car: two photos of one car, one from each side.
3. The M3's own floor plan, for the seats next to the ducts, and which side the bench for three is on in odd cars.
4. The blind end, straight on.

## Sources
1. https://en.wikipedia.org/wiki/M1/M3_(railcar)
2. http://www.trainsarefun.com/lirr/M3/M3.htm (builder's photos of 9837, cab controls, side view of 9825, front of 9928, 2008 fleet list)
3. "M-3 Commuter Rail Car Specifications", MTA press release, April 1983, scanned on [2]
4. https://en.wikipedia.org/wiki/File:COSMOPOLITAN_SEATING.png (Budd brochure, M2)
5. https://railroad.net/m3-car-diagram-t161563.html
6. Interior of 9837, builder's photo, on [2]
7. https://cdn.shopify.com/s/files/1/0250/4032/2669/files/Wheel_sets_2.pdf (NorthWest Short Line wheelset catalog)
8. https://www.intermountain-railway.com/wheels.htm

Photos on Wikimedia Commons, https://commons.wikimedia.org/wiki/Category:M1/M3_(railcar). Not copied here; check each page for its license.
- 9818: `Long Island Rail Road M3 (May 2024).jpg`; 9945 and 9946: `Long Island Rail Road car 9945 (9946), Port Washington, March 21, 2024.jpg`
- 8023: `Williams Bridge MNRR; M3A Number 8023.jpg`
- [a] `Metro-North M3A train approaching Harlem-125th Street July 2026 2.jpg`
- [b] `LIRR-Budd-M3-Interior.png`
- [c] `Budd Company M3A Metro-North Railcar Interior @ Grand Central Terminal.jpg`
- [d] `LIRR M3 Car Interior bathroom entrance.jpg`
- [e] `M1 cab RMLI 240727.jpg`
- [f] `LIRR M-1 Car No. 9548 - August 2023.jpg`

nycsubway.org's robots.txt disallows `/perl/show` to automated tools, which is where its LIRR photos are. Five wiki pages and three thumbnails were
fetched, with pauses. Its LIRR galleries are worth browsing by hand, starting at https://www.nycsubway.org/wiki/LIRR_Long_Island_Rail_Road.
