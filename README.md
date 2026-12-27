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

| | Lobe chain | Stacked ellipses |
|---|---|---|
| Parts | 5 gears, base plate, 5 caps + 1 spare | 6 gears, base plate, crank, 4 caps + 1 spare |
| Print time | about 3 h 50 min | about 3 h 15 min |
| Filament | about 58 g PLA | about 57 g PLA |

The `.bgcode` files are sliced for a Prusa MK3.5 with PLA, a 0.4 mm nozzle and 0.2 mm layers. Everything for one model fits on a single print bed. For another printer, slice the STL files.

> [!NOTE]
> Both models have been test-printed. In the first version, elephant footing made assembly tricky: the holes had to be reamed and every tooth trimmed.
>
> The current files therefore have a 0.5 mm chamfer around the underside of all teeth, holes and splines, and slightly wider axle holes. This version has not been test-printed yet.
>
> If parts are still tight, trim the edge of the first layer with a sharp knife, or increase *Elephant foot compensation* in PrusaSlicer. The supplied files use 0.2 mm.

The base plate axles are the same in both versions, so an existing plate can be reused. The files ending in `_utan_platta` (without plate) print everything except the plate.

## Assembly

**Stacked ellipses**

1. Put the large gear with the tall sleeve on the thickest axle. Turn it until its dot points at the next axle.
2. Add its twin, with the dot pointing straight away from the first gear.
3. Press the next size onto the twin, with the two line marks meeting. Turn until its dot points at the next axle, and repeat.
4. Fit the caps, then the crank, and finally the cap on the crank.

If it feels stiff, start with the levels turned 90°. The last gear then peaks at about 7 times the speed instead of 13, and the crank turns more easily.

**Lobe chain**

1. Start with the largest gear and work down in size.
2. Turn until a dot points at the next axle. Add the next gear with a line mark facing that dot. The smallest gear has no line, so turn its narrowest side towards the dot.
3. Fit the caps last.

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
