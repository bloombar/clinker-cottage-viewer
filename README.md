# Clinker Cottage

A 3D-printable model of a small Tudor Revival house from 1928, at a scale of 1:96, with all its rooms. It comes apart floor by floor and needs no glue.

![The model in the viewer](preview.png)

- **Look at it in your browser:** <https://bloombar.github.io/clinker-cottage-viewer/>
- **Download the print files:** [latest release](https://github.com/bloombar/clinker-cottage-viewer/releases/latest)

## Which files do I need?

| Your printer | Download |
|---|---|
| Flashforge Adventurer 4 or 4 Lite with a 0.4 mm nozzle | `clinker-cottage-sliced-adventurer4.zip`: ready to print, PLA |
| Any other printer | `clinker-cottage-stl.zip`: the plain shapes in millimeters, to slice yourself |

The house is 23 print files, about 44 hours of printing and 355 g of PLA. `exterior_closed` is a different model: the outside only, in one piece. The bed must be at least 220 x 200 mm. `PRINTING.pdf` in the release explains every step, and `door_map.png` shows which door is which.

The files were checked on a computer, but nobody has test-printed them yet. Start with `deck_frame_inner`, which takes about five minutes.

The viewer uses [three.js](https://threejs.org), under the MIT license in `three.LICENSE.txt`.
