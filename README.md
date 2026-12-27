# Elliptical gears

Round gears pass motion on at a steady pace. This small thought experiment explores what happens when they are not round: you turn the crank evenly, but further along the gears rush and crawl by turns.

It is meant as a 3D-printable conversation piece, and comes in two versions.

![Six elliptical gears stacked on three levels, turned by a crank](images/stacked_ellipses.gif)

## The idea

Two identical ellipses, each turning about one of its focal points, always stay in contact even though the distance between their axles is fixed. When one reaches far, the other reaches exactly that much less. The point of contact moves back and forth, so the speed ratio keeps changing.

## The two models

### Stacked ellipses

Three pairs of true ellipses on three levels. Gears that share an axle turn together, so the speed changes of the pairs multiply. The last gear goes from almost standing still to nearly 13 times the speed of the crank, once per turn.

The levels are joined by splines. Lift the upper gear, turn it one or more steps of 30° and put it back, and the rhythm changes.

### Lobe chain

![Five gears with one to five lobes turning together](images/lobe_chain.gif)

Five gears of different sizes, with one to five lobes. Turn the largest at a steady pace, and the smallest runs between 2 and 11 times as fast.

## Printing

Each model takes two prints. The gears are version 2 and the base plate is version 3.

| | Lobe chain | Stacked ellipses |
|---|---|---|
| Gears and caps: files ending in `_utan_platta` | about 3 h 5 min, 43 g | about 2 h 20 min, 35 g |
| Base plate and bridge: files with `v3_platta_brygga` | about 1 h 40 min, 33 g | about 1 h 30 min, 30 g |

The `.bgcode` files are sliced for a Prusa MK3.5 with PLA, a 0.4 mm nozzle and 0.2 mm layers. The version 3 files use 6 perimeters, which makes the axles solid. For another printer, slice the STL files.

### Versions

- **Version 1** was test-printed. Elephant footing made assembly tricky: the holes had to be reamed and every tooth trimmed.
- **Version 2** has a 0.5 mm chamfer around the underside of all teeth, holes and splines, and wider axle holes. It was test-printed and went together well, but the gears had so much play that they could tilt out of mesh.
- **Version 3** keeps the version 2 gears and changes the base plate: thicker axles (0.4 mm play in diameter instead of 0.6), wider supports under the gears and less vertical play. The optional bridge joins the tops of the axles and takes load off them. It has not been test-printed yet.

## Assembly

**Stacked ellipses**

1. Put the large gear with the tall sleeve on the thickest axle. Turn it until its dot points at the next axle.
2. Add its twin, with the dot pointing straight away from the first gear.
3. Press the next size onto the twin, with the two line marks meeting. Turn until its dot points at the next axle, and repeat.
4. Fit the bridge over the three axles without a crank, or a cap on each. Then fit the crank and its cap.

If it feels stiff, start with the levels turned 90°. The last gear then peaks at about 7 times the speed instead of 13, and the crank turns more easily.

**Lobe chain**

1. Start with the largest gear and work down in size.
2. Turn until a dot points at the next axle. Add the next gear with a line mark facing that dot. The smallest gear has no line, so turn its narrowest side towards the dot.
3. Fit the bridge over the four smaller gears and the large cap on the largest gear, or a cap on every axle. The bridge cannot reach the largest gear, because its handle has to pass.

## What is in the repository

| Folder | Contents |
|---|---|
| [`1_Lobe_chain`](1_Lobe_chain) | Print file, STEP assembly, print-bed STL and separate parts |
| [`2_Stacked_ellipses`](2_Stacked_ellipses) | The same for the stacked model |
| [`3_Interactive_pages`](3_Interactive_pages) | Two animated sketches and a 3D view. Download and open in a web browser |
| [`4_Documentation`](4_Documentation) | How the geometry is calculated (Word, in Swedish) |
| [`5_Source_code`](5_Source_code) | The scripts that generated everything. Some contain absolute paths that must be changed |

File names and the interactive pages are in Swedish: *hjul* = gear, *platta* = plate, *lock* = cap, *vev* = crank, *par* = pair.

## På svenska

Vanliga kugghjul är runda och för rörelsen vidare i jämn takt. Det här lilla tankeprojektet utforskar vad som händer när de inte är runda. Man vevar jämnt i ena änden, men längre bort i kedjan rusar och kryper hjulen om vartannat. Tanken är ett bordsföremål att veva på och prata om.
