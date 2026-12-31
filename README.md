# Long Island Rail Road M3 and Metro-North M2, HO scale (1:87.1)

![A married pair of LIRR M3s, 9773 and 9774, with paint and decals](docs/train.jpg)

Two models that share their body, trucks and wheels: the **M3** of the Long Island Rail Road (and, as the M3A, of Metro-North), and the New Haven Line's **[M2](#the-m2-and-its-bar-car)**, with pantograph,
and with a bar car. There are [decals](#decals-and-paint) for every livery of each.

`m3.scad` is the parametric source of the M3. A married pair is two cars, coupled blind end to blind end, and they share everything but two parts:

| | Even-numbered car | Odd-numbered car |
|---|---|---|
| Inside, rear half | `interior_rear_even`: 118 seats in all | `interior_rear_odd_lav`: restroom, 114 seats in all |
| Under the floor | `chassis_even` | `chassis_odd_lav` |

Made for a Bambu X1C in PLA, with the standard **0.4 mm nozzle for every part**. Test-printed so far: a whole M3, on one plate. In early prints the axle clips and the fit of the axles in
the wheels were too loose. Both are tighter now, here and in the R46, but the new versions have not been printed yet.

## Family photo
![The LIRR M3 as in 2001, and the New York subway's R46 on the next track](docs/family.jpg)

The M3 in its LIRR look of about 2001, next to its older sibling: the [NYC Subway R46](https://github.com/jsoltren/nyc_subway_r46), an HO model made the same way.
"The R46" below means that project. It is not needed to build this one.

## Parts

| File in `stl/` | Qty per car | What it is | Size (mm) |
|---|---|---|---|
| `shell` | 1 | body with its ceiling and luggage racks built in, open windows. With the LIRR's twin headlight | 296 long; 230 x 230 on the bed |
| `shell_round_headlight` | 1 | instead of `shell`: Metro-North's M3A, with one round headlight | the same |
| `shell_no_headlight` | 1 | instead of `shell`: cars as delivered, without a headlight. See [Which shell](#which-shell) | the same |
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

### Which shell
The headlight over the end door is part of the shell: nothing to glue on. The build plates have the modern ones, the first row for each car.

| Car | Look | Shell |
|---|---|---|
| M3 | LIRR since the 1990s: twin headlight | `shell` |
| | Metro-North's M3A since the late 1990s: round headlight | `shell_round_headlight` |
| | either railroad as delivered, 1984-85: none | `shell_no_headlight` |
| M2 | Metro-North, sets for 1983 and 2001: round headlight | `m2_shell_even`, `m2_shell_odd`, `m2_shell_bar` |
| | as delivered, set for 1973: none | `m2_shell_even_no_headlight`, `m2_shell_odd_no_headlight`, `m2_shell_bar_no_headlight` |

![The three fronts: LIRR with the twin headlight, Metro-North with the round one, and an LIRR car as delivered](docs/headlights.jpg)

The pictures are computer renderings of the STLs, painted, with the decals on and clear sheet in the windows. Couplers are not shown.

## The M2 and its bar car
![A Connecticut pair of M2s as rebuilt, the even car with its pantograph](docs/m2.jpg)

The M2 "Cosmopolitan" of 1973 came before the M3: 244 cars for the New Haven Line, which runs from Grand Central on third rail and into Connecticut under catenary. New York's MTA and the State of
Connecticut each bought a part of them. It has the same Budd body, so `m2.scad` takes `m3.scad` and replaces only what differs: the long housing on the roof, the pantograph, the blank plates in the
middle windows, the underfloor equipment and the interior. **Trucks and wheels are the M3's.**

There are three cars. A pair is an even and an odd one; a bar car takes the place of an odd one.

| File in `stl/` | Even car | Odd car | Bar car |
|---|---|---|---|
| Shell | `m2_shell_even` | `m2_shell_odd` | `m2_shell_bar`: no middle windows on the right |
| The same without a headlight, for 1973 | `m2_shell_even_no_headlight` | `m2_shell_odd_no_headlight` | `m2_shell_bar_no_headlight` |
| Interior, front half | `m2_interior_front_even` | `m2_interior_front_odd_lav` | `m2_interior_front_bar` |
| Interior, rear half | `m2_interior_rear_even` | `m2_interior_rear_odd_lav`: restroom | `m2_interior_rear_bar` |
| Chassis | `m2_chassis_even` | `m2_chassis_odd` | `m2_chassis_odd` |
| Pantograph, two pieces | `m2_pantograph` | - | - |
| Trucks and wheels | `truck`, `wheels` or `wheels_hollow`, 2 of each | the same | the same |
| Whole car in one piece, to look at | `m2_assembled_even` | - | `m2_assembled_bar` |

- **Assembly** is as for the M3, with the same screws. Then the even car gets its [pantograph](#pantograph).
- **Height:** the housing on the roof takes the car to 14' 9", 51.6 mm.

![The bar car's interior in front, an odd coach behind](docs/m2_interior.jpg)

### Pantograph
Only the even car has one. It is modeled folded down and does not move. `m2_pantograph` prints as two pieces: the **deck**, a plate with four insulators, and the **frame**, the flat arms with the head.
The colors in the first picture are only to tell them apart.

![The frame goes on the four pegs of the deck, and the deck on two pins on the roof](docs/m2_pantograph.jpg)

1. Take both pieces off the bed when it is cold. Push the frame off from several sides, not by its thin arms. Clean strings off the four pegs.
2. Paint the pieces now, if you want to, but keep paint off the pegs and out of the holes.
3. **Try the deck on the roof without glue.** It goes at the end of the car away from the cab, with its two holes over the two pins. **The insulators go toward the middle of the car.** It also fits the wrong way round, so look at the picture.
4. **Try the frame on the four pegs,** flat side down and with the head, its wide end, toward the middle of the car. Turned round it hits the housing on the roof; upside down it does not sit flat.
5. If something is tight, open the holes a little: they are drawn 1.25 mm for pegs of 1.0 mm in the frame, and 1.9 mm for pins of 1.6 mm in the deck. Do not force the pegs, as they snap easily.
6. Glue the deck to the roof with a few small drops. Then put a very small drop on each peg and set the frame on. Press it down until it rests on all four insulators.

![The pantograph in place](docs/m2_pantograph_on.jpg)

**The bar car:** 20 were built in 1974, ten for each owner, all with odd numbers: 8601-8619 (MTA, made into coaches in the 1980s) and 8651-8669 (Connecticut). They were the last bar cars on any commuter
railroad in the country when they stopped running on May 9, 2014. The model has the 30 ft bar with its shelves and picture on the right side, counters along the walls, and a lounge with benches at each end.

## Printing
**Print everything with the 0.4 mm nozzle.** We do, and no part needs a finer one. The 0.12 and 0.16 mm in the table are layer heights, from Bambu Studio's
profiles for the 0.4 mm nozzle.

### The quick way: one plate per car
Two Bambu Studio projects have everything placed and set up, one plate for each car: the shell, the chassis, both halves of the interior, two `truck` and two sets of `wheels_hollow`. The M2 even car
also gets its pantograph. You add screws, couplers and glazing.

| Project in `plates/` | Plate | Time | Plastic |
|---|---|---|---|
| `M3_plates.3mf` | 1, even car | 9.8 h | 140 g |
| | 2, odd car | 9.9 h | 141 g |
| `M2_plates.3mf` | 1, even car with pantograph | 10.3 h | 154 g |
| | 2, odd car with restroom | 10.3 h | 154 g |
| | 3, bar car | 8.8 h | 149 g |

![First layer of the M2 even car's plate, from the sliced file](docs/plate.png)

1. Open it with Bambu Studio 2.9.2 or later, as a project, not "import geometry only". Do not use auto-arrange or auto-orient: the long parts only just fit, at 37 degrees.
2. Check the plate type. It is set to **Smooth PEI Plate / High Temp Plate** with the bed at 65 C, for a Garolite (G10) plate; let it warm up for 10 minutes. For another plate, choose it from the list,
   and for smooth PEI itself put the bed back to 55 C.
3. Slice, look at the preview, print.

- **Brims are cut off at the edge of the bed** at the ends of the shell and the chassis. That is fine.
- **The chassis lies over the printer's purge lines** at the front right. That is fine too: it is the top of the floor, which the interior covers.
- Set in it, for the 0.4 mm nozzle: "0.12mm Fine" and Arachne walls for everything, 3 walls for the shell; 5 mm brims, outer for the chassis, interior and axles, outer and inner for the shell.
- **Supports: a single line down the middle of the shell's ceiling,** 6 mm wide, and a little under the four screw blocks in the doorways. The type is "tree (manual)", which supports only what is marked. The marks are
  the part "where to support" inside each shell, a support enforcer. Do not change the type to "tree (auto)": it fills the whole shell with supports, for about 1.5 h and 10 g more.
- **The shells on the plates have the modern headlights:** the LIRR's twin on the M3, Metro-North's round one on the M2. `python3 plates/make_plates.py M3 round`, `M3 none` or `M2 none` writes a project
  with one of the [other shells](#which-shell), such as `plates/M3_round_plates.3mf`.
- These files slice without warnings but have not been printed yet, nor has the simplified ceiling. We have printed a whole M3 on one plate, laid out by hand, with the earlier ceiling. One failed part can spoil the whole plate, so try a truck and a set of
  wheels first.

### Part by part
Times and weights are estimates from slicing these files in Bambu Studio 2.9.2 for the X1C, Bambu PLA Basic, textured plate.
Print every part the way its STL lies. The long ones lie diagonally on purpose: do not let auto-arrange turn them.

**Recommended with a Garolite (G10) build plate:**
- Bed at 65 C for PLA, with a 10 minute warm-up before the print starts.
- A 5 mm brim on all the big pieces: "Outer brim only" for the chassis and interior halves, "Outer and inner brim" for the shell.
  With it the shell and the chassis still fit the 256 mm bed, with at least 7 mm to spare.

| Part | Profile (0.4 mm nozzle) | Supports | Time | Plastic |
|---|---|---|---|---|
| `shell`, `shell_round_headlight` or `shell_no_headlight` | 0.12mm Fine, 3 walls, Arachne, 5 mm outer and inner brim | Tree (manual): a line down the middle, see below | 4.6 h | 70 g |
| `interior_front`, `interior_rear_even` or `interior_rear_odd_lav`, each | 0.12mm Fine, Arachne, 5 mm outer brim | none | 1.7 h | 18 g |
| `chassis_even` or `chassis_odd_lav` | 0.16mm Optimal, 5 mm outer brim | none | 1.4 h | 34 g |
| `m2_shell_even`, `m2_shell_odd` or `m2_shell_bar`, with or without headlight | as `shell` | as `shell` | 4.9 h | 79 g |
| the six `m2_interior_...`, each | as `interior_front` | none | 1.1 to 1.8 h | 17 to 19 g |
| `m2_chassis_even` or `m2_chassis_odd` | as `chassis_even` | none | 1.4 h | 37 g |
| `m2_pantograph` | 0.12mm Fine | none | 14 min | 1.5 g |
| `truck`, each | 0.12mm Fine | none | 19 min | 2.2 g |
| `wheels`, each | 0.12mm Fine | none; add an outer brim for the two axles | 19 min | 1.7 g |
| `wheels_hollow`, each | 0.12mm Fine | none; add an outer brim for the two axles | 16 min | 1.5 g |
| `truck_metal`, each | 0.12mm Fine | none | 19 min | 2.2 g |
| `wheels_metal`, each | 0.12mm Fine, Arachne | none; add an outer brim | 13 min | 0.7 g |
| `assembled` | 0.16mm Optimal; turn it 45 degrees | Tree (auto), build plate only **off**, "Support critical regions only" | 9.3 h | 150 g |

- **The shell needs one line of supports down the middle of its ceiling,** and a little under the four screw blocks in the doorways: scrape those flat, the chassis seats there. To print a shell by itself, open the
  project in `plates/`, where the line is set up, and delete everything else from its plate. The rest of the ceiling holds itself up: the sides rise at 30 degrees and the flat middle bridges 7 to 9 mm to the line. With
  no supports at all it bridges 20 to 24 mm.
- **Shells and interiors from before December 31, 2026** had another ceiling, which needed far more support. The new interiors fit the old shells. The old interiors do not fit the new shells: the upper corners of
  their partitions are in the way.
- Print one truck and one set of wheels first, to see whether the axles snap in and turn. If they fall out, raise `clip_grip` in `m3.scad` by .04 at a time;
  if they are hard to push in, file the mouths of the clips a little, and lower it for the next print. It does not change how freely they turn.
- **The M2's parts print the same way** as their M3 counterparts. The housing on the roof is part of the shell and needs no supports of its own.
- `assembled` cannot be taken apart, its wheels do not turn, and supports inside it stay there.
- **Designing another car?** What we learned about ceilings, supports and plates is in RESEARCH.md, [Lessons for the next car](RESEARCH.md#lessons-for-the-next-car).
  `tools/check_gcode.py` lists the long bridges in a sliced plate and weighs its supports.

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
- The ceiling follows photos in its heights, lower at the doors and in the cab, and in the places of its lights, which are drawn as fine lines. Its shape is simplified to print with little support.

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
Each PDF has everything for one pair, with spares, at full size. Print it at 100%; the rulers must measure 100 mm.

| Page | Print on | What is on it |
|---|---|---|
| 1 | clear waterslide film | names, letters and other markings without white in them |
| 2 | white waterslide film | front and side bands, logos with white, number plates, signs, a swatch to match paint |
| 3 | paper | where each one goes, on both sides and the front of both cars |
| 4 | paper | paint colors, printing, order of work, and how sure each marking is |

Home printers cannot print white, hence the two films. The black or colored panel round the engineer's window and the storm door are paint, not decals: the raised frames leave too narrow a strip.

### M3 and M3A
![Seven M3s, from the back: LIRR 1985, 1990s, 2001 and since 2009; Metro-North 1984, 2006 and with chevrons](docs/liveries.jpg)

| Railroad, time | File in `decals/` | Look | Another pair |
|---|---|---|---|
| LIRR, 1985 | `M3_1985_decals_9837-9838.pdf` | as delivered: blue band all round, two-tone "M", no headlight | `decals_early.py lirr1985 9801` |
| LIRR, 1990s | `M3_1990s_decals_9883-9884.pdf` | yellow nose, "M" in a blue ball, bare sides | `decals_early.py lirr1990s 9801` |
| LIRR, about 2001 | `M3_2001_decals_9821-9822.pdf` | yellow nose, MTA logo; also the blue side bands a few cars still had, and flags for after September 11 | `decals_2001.py 9801` |
| LIRR, since about 2009 | `M3_decals_9773-9774.pdf` | the same nose, logos on the sides, flags, yellow door sills, triangular gap signs | `decals.py 9945` |
| Metro-North, 1984 | `M3A_1984_decals_8022-8023.pdf` | as delivered: blue band all round, "M" ball, Metro-North Commuter Railroad, no headlight | `decals_early.py mnr1984 8046` |
| Metro-North, about 2001 | `M3A_2001_decals_8022-8023.pdf` | the same with gap signs and a round headlight, and with the later logos to choose | `decals_mnr_2001.py 8046` |
| Metro-North, 2006 | `M3A_2006_decals_8022-8023.pdf` | MTA logo on a blue panel, nose still plain | `decals_early.py mnr2006 8046` |
| Metro-North, last | `M3A_decals_8022-8023.pdf` | blue and white chevrons | `decals_mnr.py 8120` |

![Cab front with the yellow band, number and logo](docs/front.jpg)

### M2
![Six M2s, from the back: as delivered, Metro-North from 1983, rebuilt from 2001; of each an MTA car and a Connecticut car](docs/m2_liveries.jpg)

| Time | MTA | State of Connecticut | With a bar car |
|---|---|---|---|
| 1973-83, Penn Central and Conrail: red band, no headlight, "M" or state seal | `M2_1973_MTA_decals_8440-8441.pdf` | `M2_1973_CT_decals_8706-8707.pdf` | `M2_1973_MTA_decals_8600-8601.pdf`, `M2_1973_CT_decals_8656-8657.pdf` |
| from 1983, Metro-North Commuter Railroad: "M" ball or state seal, headlight | `M2_1983_MTA_decals_8440-8441.pdf` | `M2_1983_CT_decals_8706-8707.pdf` | `M2_1983_CT_decals_8656-8657.pdf` |
| from 2001, rebuilt: red front, chevrons, MTA logo or state seal | `M2_2001_MTA_decals_8440-8441.pdf` | `M2_2001_CT_decals_8706-8707.pdf` | `M2_2001_CT_decals_8668-8669.pdf` |

Connecticut's cars have the state seal where the MTA's have its logo, and CONNECTICUT DEPARTMENT OF TRANSPORTATION over the windows. For another pair: `python3 decals/decals_m2.py 1983 8510`. The number
tells whose car it is; the 8700s and 8800s were divided, and there `mta` or `ct` at the end decides. The scripts need pycairo.

## Rebuilding

    python3 tools/build.py              # all STLs and all checks, about 7 minutes
    python3 tools/build.py --m2         # only the M2, or --m3
    python3 tools/build.py shell        # one part

It needs openscad, numpy and scipy. It checks:
- **Meshes:** every file is read back and must be closed, with no open or non-manifold edges and the right number of solids. PrusaSlicer gives
  a second opinion if it is installed. Parts must fit the bed, and the assembled car must have the published size.
- **Fit, for every car of both models:** shell, chassis and interior do not touch when assembled, nor at 2 and 15 heights on the way in. Trucks swing 12 degrees each way
  with printed (glued, and screwed with the heads in place), R46 and bought wheels. Axles turn freely in the trucks, with every kind of wheel, and fit the recesses in the wheels.
  Screws with 5 mm heads reach their seats, with room for the screwdriver.
- **Wheels:** tread and flange the same as the R46's, if `../r46` is there.
- **Interior halves:** together they are exactly the whole tray, in the even and in the odd car.
- **Controls:** eleven cases that must collide, to show that the checks can fail.

`python3 docs/pictures.py` redraws the pictures in this file from the STLs and the decals, except the cut through the shell. It needs Blender, OpenSCAD and pycairo,
and for the family photo also the R46 project in `../r46` or the folder `$R46`. It takes about 8 minutes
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
- **M2:** outside from the maker's brochure drawing and photos. Underfloor: the left side of the odd and the right side of the even car follow the drawing, the left side of the even car a photo; the right side of
  the odd car is a guess behind its first third. The bar car's interior is measured from photos of 8657; its chassis is the odd coach's, since no photo shows what was under it.
  The published width of the M2 is 10' 8"; the model keeps the M3's 10' 6".
- Left out: horns and antenna, wiper, hoses, chains, amber door lights.

## License
- **Models and documents** (`stl/`, `docs/`, the PDFs, README and RESEARCH): CC BY 4.0, see `LICENSE`.
- **Exception:** the report DOT/FRA/ORD-96/01 in `docs/` is a publication of the US Department of Transportation, released to the public. It is not ours to license.
- **Code** (`m3.scad`, `m2.scad` and the Python scripts): MIT, see `LICENSE-CODE`.
- **Not covered:** the logos and names of the MTA, the Long Island Rail Road and Metro-North are trademarks of the Metropolitan Transportation Authority, and the seal is
  the State of Connecticut's. The decals are for your own models. This project is not connected with or endorsed by either.
