# Long Island Rail Road M3, HO scale (1:87.1)

![M3](docs/m3.png)

`m3.scad` is the parametric source. There is one kind of car: a married pair is two of these, coupled blind end to blind end.
Made for a Bambu X1C with the 0.4 mm nozzle, in PLA. **Nothing has been test-printed yet.**

| File in `stl/` | Qty per car | What it is | Size (mm) |
|---|---|---|---|
| `shell` | 1 | body with its ceiling built in, open windows | 296 long; 230 x 230 on the bed |
| `interior` | 1 | one drop-in tray: 118 seats, partitions, both cabs | 222 x 222 on the bed |
| `chassis` | 1 | floor, underfloor equipment, pilot, bolster ends | 224 x 224 on the bed |
| `truck` | 2 | GSI 70 frame, with inside bearings | 37 x 13 |
| `wheels` | 2 | 4 wheels and 2 spacer tubes, the same as the R46's | |
| `truck_metal` | 2 | instead of `truck`: for bought metal wheelsets | 37 x 13 |
| `wheels_metal` | 2 | instead of `wheels`: sleeves to put bought wheelsets in the regular `truck` | |
| `assembled` | - | the whole car fused into one solid, to look at and share | 296 long |

Also needed per car: 4 screws M2 x 5 (shell), 2 screws M2 x 8 (trucks), 1.75 mm filament for axles, body-mount
knuckle couplers (Kadee type) with M2 screws, and clear sheet for the windows.

## Printing
Estimates from slicing these files in Bambu Studio 2.9.2, X1C 0.4 mm profiles, Bambu PLA Basic, textured plate.
Print every part the way its STL lies. The long ones lie diagonally on purpose: do not let auto-arrange turn them.

| Part | Profile | Supports | Time | Plastic |
|---|---|---|---|---|
| `shell` | 0.12mm Fine, 3 walls, Arachne | Tree (auto), on build plate only, "Support critical regions only" | 3.0 h | 62 g |
| `interior` | 0.12mm Fine, Arachne | none | 3.2 h | 34 g |
| `chassis` | 0.16mm Optimal | none | 1.2 h | 32 g |
| `truck`, each | 0.12mm Fine | none | 14 min | 1.6 g |
| `wheels`, each | 0.12mm Fine | none; add an outer brim for the two tubes | 16 min | 1.5 g |
| `truck_metal`, each | 0.12mm Fine | none | 14 min | 1.7 g |
| `wheels_metal`, each | 0.12mm Fine, Arachne | none; add an outer brim | 13 min | 0.7 g |
| `assembled` | 0.16mm Optimal; turn it 45 degrees | Tree (auto), build plate only **off**, "Support critical regions only" | 8.0 h | 141 g |

- The shell's only supports are under the four screw blocks in the doorways. Scrape those flat: the chassis seats there.
- The ceiling is a bridge: 17 mm across along the car, 15 mm long at the doors and in the cab. Sag shows only from inside.
- Print one truck and one set of wheels first, to see whether the axles snap in and turn.
- `assembled` cannot be taken apart, its wheels do not turn, and supports inside it stay there.

## Putting it together
1. **Wheels.** Choose printed or bought ones: see "Wheels".
2. **Trucks.** Press each axle into the truck from below: the tube snaps into the bearings and turns there.
3. Set the interior on the chassis. The cab goes at the end with the pilot.
4. Lower the shell over both. Screw it on from below through the four holes near the doors, M2 x 5.
5. Screw the trucks on, M2 x 8, just loose enough to turn. Longer screws come up through the floor.
6. Couplers go on the flat pads at each end.

## Wheels
The real M3 truck has its bearings inside the wheels, so unlike the R46's these trucks have no outside sideframes and no pinpoint cups.
The axle turns in the truck between the wheels. The V-shaped brackets, rods and boxes beside the wheels hang from the body, on the
real car too, so here they are part of the chassis.

| Wheels | Truck | Also print |
|---|---|---|
| Printed `wheels`, the same as the R46's | `truck` | |
| Bought wheelset, 3/32 in (2.38 mm) shaft | `truck_metal`: runs on the bare axle. The best choice for running | |
| Bought wheelset, 3/32 in or 2.0 mm shaft, in a truck you have already printed | `truck` | `wheels_metal`: snap-on sleeves |

**Printed.** `wheels.stl` has 4 wheels and 2 spacer tubes; the axles are 1.75 mm filament. Slide on a wheel, a tube and a wheel, flanges
inward against the tube. Clear the holes with a 1.8 mm drill if they are tight, and put a tiny drop of glue where the filament meets each
wheel. Cut the filament to 19.6 mm, flush with the wheels, as on the real car. Wheelsets made up for the R46, 25.6 mm with pointed ends,
fit as they are. Printed wheels are for display.

**Bought.** Get 4 metal HO 33 in wheelsets per car, RP-25 code 110. Measure the shaft between the wheels first: few makers publish it.
- NorthWest Short Line lists 33 in wheelsets with flush axles, made for inside bearings: #7127-4 with a 3/32 in shaft, #37127-4 with 2.0 mm.
  Flush ends look right here. The list is an old one, so check that they are still sold.
- Ordinary pointed wheelsets fit too, such as those for the R46 (Kadee #520, InterMountain #40050). Their points stick out 3 mm. The backs of the
  brackets are hollowed out to let them pass. InterMountain's shaft looks like about 2.3 mm in a photo; Kadee's is not known.
- `wheels_metal.stl` has two sleeves for each shaft size. Those for 2.0 mm have a notch in the rim. Press the axle in through the slot.
- For any other shaft: `openscad -o truck_metal.stl -D 'part="truck_metal"' -D 'metal_d=2.0' m3.scad`
- For 36 in wheels, closer to the real car, add `-D 'wheel_d=10.5'`. The car stays at the same height. Use flush axles: for
  pointed ones, re-export the chassis with that setting too.

The trucks turn 12 degrees each way without touching anything. A 24 in curve needs about 10.

## Rebuilding

    python3 tools/build.py              # all STLs and all checks, 2 to 3 minutes
    python3 tools/build.py shell        # one part

It needs openscad, numpy and scipy. It checks:
- **Meshes:** every file is read back and must be closed, with no open or non-manifold edges and the right number of solids. PrusaSlicer gives
  a second opinion if it is installed. Parts must fit the bed, and the assembled car must have the published size.
- **Fit:** shell, chassis and interior do not touch when assembled, nor at 2 and 15 heights on the way in. Trucks swing 12 degrees each way
  with printed, R46 and bought wheels. Axles turn freely in the trucks, with every kind of wheel.
- **Wheels:** the same as the R46's, if `../r46` is there.
- **Controls:** four cases that must collide, to show that the checks can fail.

How smooth the curves are is set by `facet_deg` (degrees from one facet to the next) and `$fn`.

## Accuracy
See RESEARCH.md for sources and confidence.
- The lengthwise layout comes from a Budd brochure drawing, and agrees with photos of real M3s to about 3 in (1 mm on the model).
- **The odd and even cars are not quite identical.** Odd cars have a lavatory at the blind end, in place of some seats, and other equipment
  under the floor. This model has the even car's seating in both.
- Skirt bottom is one level at 40 in. On the real car it is about 38 in at the cab and 41-42 in along the sides. Level, it lies flat on the bed.
- Wheels are 33 in, as on the R46; the real ones look closer to 36 in.
- Seats are 17 in wide instead of about 19, to clear the shell's thick walls, and solid underneath.
- Smooth, for decals: number plate, MTA logo, flags, yellow band.
- Left out: horns and antenna, wiper, hoses, chains, amber door lights, luggage racks.
