# Long Island Rail Road M3, HO scale (1:87.1)

![A married pair of LIRR M3s, 9773 and 9774, with paint and decals](docs/train.jpg)

`m3.scad` is the parametric source. A married pair is two cars, coupled blind end to blind end, and they share everything but two parts:

| | Even-numbered car | Odd-numbered car |
|---|---|---|
| Inside, rear half | `interior_rear_even`: 118 seats in all | `interior_rear_odd_lav`: restroom, 114 seats in all |
| Under the floor | `chassis_even` | `chassis_odd_lav` |

Made for a Bambu X1C in PLA, with the standard **0.4 mm nozzle for every part**. Test-printed so far: the truck and the glue-up wheels. The axle clips and the fit of the axles in
the wheels were too loose. Both are tighter now, but the new versions have not been printed yet.

## Family photo
![The LIRR M3 as in 2001, and the New York subway's R46 on the next track](docs/family.jpg)

The M3 in its LIRR look of about 2001, next to its older sibling: the [NYC Subway R46](https://github.com/jsoltren/nyc_subway_r46), an HO model made the same way.
"The R46" below means that project. It is not needed to build this one.

## Parts

| File in `stl/` | Qty per car | What it is | Size (mm) |
|---|---|---|---|
| `shell` | 1 | body with its ceiling and luggage racks built in, open windows | 296 long; 230 x 230 on the bed |
| `interior_front` | 1 | front half of the interior, the same in every car: seats, partitions, both cabs | 144 x 29 |
| `interior_rear_even` | 1 | even cars: rear half of the interior | 144 x 29 |
| `interior_rear_odd_lav` | 1 | odd cars, instead of `interior_rear_even`: lavatory in the right rear corner | 144 x 29 |
| `chassis_even` | 1 | even cars: floor, underfloor equipment, pilot, bolster ends | 224 x 224 on the bed |
| `chassis_odd_lav` | 1 | odd cars, instead of `chassis_even`: other equipment in the middle | 224 x 224 on the bed |
| `truck` | 2 | GSI G70 truck: frame, equalizer beams, springs, brakes, motors in one piece | 37 x 17 |
| `wheels` | 2 | 4 wheels and 2 solid axles, to glue up into 2 wheelsets | |
| `wheels_hollow` | 2 | instead of `wheels`: 4 wheels and 2 hollow axles, to screw together | |
| `truck_metal` | 2 | instead of `truck`: the same truck with smaller bearings, for bought metal wheelsets | 37 x 17 |
| `wheels_metal` | 2 | instead of `wheels`: not wheels, but sleeves to put bought wheelsets in the regular `truck` | |
| `assembled` | - | the whole even car fused into one solid, to look at and share | 296 long |

Also needed per car: 6 screws M2 x 6 with 5 mm pan heads (4 for the shell, 2 for the trucks), 8 more for `wheels_hollow`
(self-tapping), glue for the interior and for the solid `wheels`, body-mount
knuckle couplers (Kadee type) with M2 screws, and clear sheet for the windows.

![Exploded view of the odd car: shell, the two halves of the interior, chassis and trucks](docs/exploded.jpg)

The pictures are computer renderings of the STLs, painted, with the decals on and clear sheet in the windows. Couplers are not shown.

## Printing
**Print everything with the 0.4 mm nozzle.** We do, and no part needs a finer one. The 0.12 and 0.16 mm in the table are layer heights, from Bambu Studio's
profiles for the 0.4 mm nozzle.

Times and weights are estimates from slicing these files in Bambu Studio 2.9.2 for the X1C, Bambu PLA Basic, textured plate.
Print every part the way its STL lies. The long ones lie diagonally on purpose: do not let auto-arrange turn them.

**Recommended with a Garolite (G10) build plate:**
- Bed at 65 C for PLA, with a 10 minute warm-up before the print starts.
- A 5 mm brim on all the big pieces: "Outer brim only" for the chassis and interior halves, "Outer and inner brim" for the shell.
  With it the shell and the chassis still fit the 256 mm bed, with at least 7 mm to spare.

| Part | Profile (0.4 mm nozzle) | Supports | Time | Plastic |
|---|---|---|---|---|
| `shell` | 0.12mm Fine, 3 walls, Arachne, 5 mm outer and inner brim | Tree (auto), on build plate only | 6.8 h | 83 g |
| `interior_front`, `interior_rear_even` or `interior_rear_odd_lav`, each | 0.12mm Fine, Arachne, 5 mm outer brim | none | 1.7 h | 18 g |
| `chassis_even` or `chassis_odd_lav` | 0.16mm Optimal, 5 mm outer brim | none | 1.4 h | 34 g |
| `truck`, each | 0.12mm Fine | none | 19 min | 2.2 g |
| `wheels`, each | 0.12mm Fine | none; add an outer brim for the two axles | 19 min | 1.7 g |
| `wheels_hollow`, each | 0.12mm Fine | none; add an outer brim for the two axles | 16 min | 1.5 g |
| `truck_metal`, each | 0.12mm Fine | none | 19 min | 2.2 g |
| `wheels_metal`, each | 0.12mm Fine, Arachne | none; add an outer brim | 13 min | 0.7 g |
| `assembled` | 0.16mm Optimal; turn it 45 degrees | Tree (auto), build plate only **off**, "Support critical regions only" | 10.8 h | 163 g |

- **The shell needs supports down the middle.** The middle of its ceiling hangs lower than the sides, as on the real car, so it starts in mid-air.
  Supports also go under the four screw blocks in the doorways: scrape those flat, the chassis seats there. The luggage racks need none.
  With "Support critical regions only" it takes 6.0 h, but the rounded sides of the ceiling get less support.
- Print one truck and one set of wheels first, to see whether the axles snap in and turn. If they fall out, raise `clip_grip` in `m3.scad` by .04 at a time;
  if they are hard to push in, lower it. It does not change how freely they turn.
- `assembled` cannot be taken apart, its wheels do not turn, and supports inside it stay there.

## Putting it together
1. **Wheels.** Screw or glue the printed wheelsets together, or choose bought ones: see "Wheels".
2. **Trucks.** Press each wheelset into the truck from below: the axle snaps into the bearings and turns there.
3. Glue the two halves of the interior onto the chassis. The cab goes at the end with the pilot. Trim the brim off the cut edges first: they meet in the
   middle, between the two benches that stand back to back. Keep glue out of the screw holes.
4. Lower the shell over both. Screw it on from below through the four holes near the doors, M2 x 6.
5. Screw the trucks on, M2 x 6, just loose enough to turn. The round plate on the truck goes into the socket under the bolster.
   Do not use longer screws: in the shell they hit the end of the hole, and in the trucks they come up through the floor.
6. Couplers go on the flat pads at each end.

## Interior
![Interior trays: even car behind, odd car with the lavatory in front, cabs at the left](docs/interior.jpg)

![Cut through the shell with the odd car's interior, and the rear end of that interior](docs/interior.png)

- **Restrooms:** odd-numbered cars have one, even cars do not. In odd cars the bench for three behind the second door is on the left, across from the lavatory.
- **Wheelchair space:** a photo of one LIRR car shows no seats in front of the second door on the right side. It is probably the even cars: both even cars
  in the photos have a wheelchair sign outside at that door, and neither odd one does. Still an option, not in `interior_rear_even.stl`:
  `openscad -o interior_rear_even.stl -D 'part="interior_rear_even"' -D chair_space=true m3.scad`
- The ceiling follows photos: a flat panel with lights across it between round coves, lower at the doors, ribbed grilles, luggage racks.

## Chassis
Trucks, steps, resistor grids, motor blower, motor air duct and the low box at the left rear are the same on both cars. Between the grids and the rear truck they differ:

| | Even | Odd |
|---|---|---|
| Right side | gray cabinet with three latches, mesh box | panel with a lever, long cabinet with two doors, small box behind the rear step |
| Left side | white cabinet with a slotted door | air valves, hanging post, mesh box |

`docs/chassis_labels.pdf` names every part of both chassis and the truck, how sure that is, and where it was measured on each photographed car.
`python3 docs/chassis_labels.py` redraws it from the STLs; it needs numpy and pycairo.

## Wheels
![Truck with its wheels, and a wheelset that screws together, taken apart](docs/truck.jpg)

The real M3 truck has its bearings inside the wheels, so unlike the R46's these trucks have no outside sideframes and no pinpoint cups.
The axle turns in the truck between the wheels. That is the only difference between the two trucks: how thick an axle they take.

| File | What it is | Takes |
|---|---|---|
| `truck` | regular truck, bearings for a 3.6 mm axle | printed `wheels` or `wheels_hollow`; the R46's printed wheels; bought wheelsets with `wheels_metal` sleeves on |
| `truck_metal` | the same truck, bearings for a bare 3/32 in (2.38 mm) metal axle | bought metal wheelsets as they come |
| `wheels` | 4 plastic wheels and 2 solid plastic axles: glue | |
| `wheels_hollow` | 4 plastic wheels and 2 hollow plastic axles: M2 x 6 screws | |
| `wheels_metal` | 4 plastic sleeves, no wheels. They make a thin metal axle 3.6 mm thick | |

So there are three ways to do it:
1. **All printed:** `truck` + `wheels_hollow` (screws) or `wheels` (glue).
2. **Bought wheels, for running:** `truck_metal` + metal wheelsets. Nothing else to print.
3. **Bought wheels in trucks you already have:** `truck` + `wheels_metal` + metal wheelsets.

**Printed, screwed together (`wheels_hollow`).** The R46's wheels and axle tubes, which have worked very well with **M2 x 6 self-tapping pan head screws**. Trim the brim off
the axles, hold one against the back of a wheel and drive a screw through the wheel into it, then do the other end. The length of the axle sets the gauge, 14.4 mm.
Stop as soon as the screw is snug. Check that the wheels run true, then snap the wheelset into the truck.
- Holes and size are the R46's: 1.8 mm through the wheel, 2.0 mm in the axle, 9.6 mm tread. Both models use 33 in wheels, so nothing had to be scaled.
- One change: the screw head sits in a shallow dish instead of on a hub. On a hub it would hit the brackets beside the truck in curves. So the R46's own `wheels.stl`
  with screws fits here too, but turns only 8 degrees each way, not 12.
- To adjust: `wheel_hole`, `axle_bore`, and `hub_out` for the depth of the head (`hub_out=1` is the R46's hub).

**Printed, glued (`wheels`).** Each wheel has a recess in its back, 2.1 mm deep, and each axle is a solid 3.6 mm rod, 18.6 mm long. Trim the brim off the axles. Put
a drop of glue in a recess, push the axle in until it stops, and do the other wheel. The bottoms of the recesses set the gauge: 14.4 mm between the
backs of the wheels. Check that, or use an NMRA gauge, and see that the wheels run true before the glue sets. Then snap the wheelset into the truck. The recess
grips the axle along three lines, tight enough to hold without glue; if yours is too tight or loose, change `axle_fit`. Do not mix these with wheels or axles printed
before December 30, 2026: the old recesses were 1.5 mm deep and the old axles 17.4 mm long, so the gauge would be wrong. Tread and flange are exactly the R46's, and the R46's own
`wheels.stl` on filament axles fits these trucks as well.

**Bought.** Get 4 metal HO 33 in wheelsets per car, RP-25 code 110. Measure the shaft between the wheels first: few makers publish it.
- NorthWest Short Line lists 33 in wheelsets with flush axles, made for inside bearings: #7127-4 with a 3/32 in shaft, #37127-4 with 2.0 mm.
  Flush ends look right here. The list is an old one, so check that they are still sold.
- Ordinary pointed wheelsets fit too, such as those for the R46 (Kadee #520, InterMountain #40050). Their points stick out 3 mm. The backs of the
  brackets are hollowed out to let them pass. InterMountain's shaft looks like about 2.3 mm in a photo; Kadee's is not known.
- `wheels_metal.stl` has two sleeves for each shaft size. Those for 2.0 mm have a notch in the rim. Press the axle in through the slot.
- For any other shaft: `openscad -o truck_metal.stl -D 'part="truck_metal"' -D 'metal_d=2.0' m3.scad`

The trucks turn 12 degrees each way without touching anything. A 24 in curve needs about 10.

## Decals and paint
![The four decal sets: LIRR, LIRR about 2001, Metro-North, Metro-North about 2001](docs/liveries.jpg)

`decals/M3_decals_9773-9774.pdf` has everything for one pair, with spares, at full size. Print it at 100%; the rulers must measure 100 mm.

| Page | Print on | What is on it |
|---|---|---|
| 1 | clear waterslide film | front MTA logos, METROPOLITAN TRANSPORTATION AUTHORITY, black car numbers, flags and "We serve with pride" |
| 2 | white waterslide film | yellow front bands with number and lamp holes, side logo panels, number plates, yellow door sills, warning signs, wheelchair signs |
| 3 | paper | where each one goes, on both sides and both ends of both cars |
| 4 | paper | paint colors, printing and order of work |

For another pair: `python3 decals/decals.py 9945` (either car's number; needs pycairo). Home printers cannot print white, hence the two films.
The black panel round the engineer's window and the black storm door are paint, not decals: the raised frames leave too narrow a strip.

![Cab front with the yellow band, number and logo](docs/front.jpg)

**Metro-North:** `decals/M3A_decals_8022-8023.pdf` dresses the same model as a pair of M3As, laid out the same way: chevrons and logo panel for the front, the blue
side band with the number, side logos and signs. For another pair: `python3 decals/decals_mnr.py 8120`. The blue round the front windows is paint; page 2 has a
swatch to match. The model stays an LIRR car in one visible way: twin headlights, where the M3A has a single round one.

**Metro-North about 2001:** `decals/M3A_2001_decals_8022-8023.pdf` is the look before the chevrons: plain blue nose, "M" in a blue ball, slanted "Metro-North Commuter Railroad".
It also has the later MTA logos for the front and sides, since some cars may already have had them by then. For another pair: `python3 decals/decals_mnr_2001.py 8046`.
No dated photo of an M3A from those years was found; page 4 and RESEARCH.md say what it is based on.

**LIRR about 2001:** `decals/M3_2001_decals_9821-9822.pdf`: yellow nose, MTA logo on a pale patch, bare sides and door sills, diamond "Watch the Gap" signs, no flags. It also has
the blue side bands that a few cars still had, and flags for a car after September 11, 2001. For another pair: `python3 decals/decals_2001.py 9883`.

## Rebuilding

    python3 tools/build.py              # all STLs and all checks, about 4 minutes
    python3 tools/build.py shell        # one part

It needs openscad, numpy and scipy. It checks:
- **Meshes:** every file is read back and must be closed, with no open or non-manifold edges and the right number of solids. PrusaSlicer gives
  a second opinion if it is installed. Parts must fit the bed, and the assembled car must have the published size.
- **Fit, for the even and the odd car:** shell, chassis and interior do not touch when assembled, nor at 2 and 15 heights on the way in. Trucks swing 12 degrees each way
  with printed (glued, and screwed with the heads in place), R46 and bought wheels. Axles turn freely in the trucks, with every kind of wheel, and fit the recesses in the wheels.
  Screws with 5 mm heads reach their seats, with room for the screwdriver.
- **Wheels:** tread and flange the same as the R46's, if `../r46` is there.
- **Interior halves:** together they are exactly the whole tray, in the even and in the odd car.
- **Controls:** eight cases that must collide, to show that the checks can fail.

`python3 docs/pictures.py` redraws the pictures in this file from the STLs and the decals, except the cut through the shell. It needs Blender, OpenSCAD and pycairo,
and for the family photo also the R46 project in `../r46` or the folder `$R46`. It takes about 5 minutes
and renders on the CPU unless you add `--gpu`.

How smooth the curves are is set by `facet_deg` (degrees from one facet to the next) and `$fn`.

## Accuracy
See RESEARCH.md for sources and confidence.
- The lengthwise layout comes from a Budd brochure drawing, and agrees with photos of real M3s to about 3 in (1 mm on the model).
- **Underfloor:** each side of each car follows photos of that side: even 9818 (right) and 9946 (left), odd 9837, 9861 and 9945 (right) and 9773 (left). Cars changed over
  the years: 9837 and 9861 have open air equipment where 9945 has the shallow box at the right rear. What about half of the boxes are is not known.
- Skirt bottom is one level at 40 in. On the real car it is about 38 in at the cab and 41-42 in along the sides. Level, it lies flat on the bed.
- **Trucks** follow the exploded view and tables of the GSI G70 truck for the LIRR M3 in the report DOT/FRA/ORD-96/01 ([included here](docs/DOT-FRA-ORD-96-01-Design%20Data%20on%20Suspension%20Systems%20of%20Selected%20Rail%20Passenger%20Cars.pdf), 7 MB; the M3 is in section A1.3, PDF pages 107 to 119). Frame, equalizer beams, springs,
  brakes and motors are one piece; the bolster with its air springs, dampers and anchor rods is part of the chassis, because on the
  real car too it stays square to the body while the frame turns under it.
- Wheels are 33 in, as on the R46; the real ones are 32 in new. That is 0.3 mm on the model.
- Seats are 17 in wide instead of about 19, to clear the shell's thick walls, and solid underneath.
- Luggage racks reach 11 in out and rise 45 degrees, instead of about 16 in and 18 degrees, to print without supports.
- Decals follow photos of 9773, 9945, 9946, 9818 and 9825 to about 2 in (0.6 mm). Print too small to read there is drawn as plain lines.
- Left out: horns and antenna, wiper, hoses, chains, amber door lights.

## License
- **Models and documents** (`stl/`, `docs/`, the PDFs, README and RESEARCH): CC BY 4.0, see `LICENSE`.
- **Exception:** the report DOT/FRA/ORD-96/01 in `docs/` is a publication of the US Department of Transportation, released to the public. It is not ours to license.
- **Code** (`m3.scad` and the Python scripts): MIT, see `LICENSE-CODE`.
- **Not covered:** the logos and names of the MTA, the Long Island Rail Road and Metro-North are trademarks of the Metropolitan Transportation Authority. The decals are
  for your own models. This project is not connected with or endorsed by the MTA.
