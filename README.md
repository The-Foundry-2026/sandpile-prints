# sandpile-prints

Pictures of a single mathematical object: the **identity element of the abelian sandpile group** on a shape.

Drop grains of sand on a grid. Any cell holding 4 or more grains topples and sends one grain to each neighbour. Grains that leave the shape are lost. The sandpile configurations on a shape form a group, and that group has exactly one identity element. It is fully determined by the shape. Even so, it contains fractal triangles, stripes and lattices that no one drew.

| | |
|---|---|
| ![square](gallery/01-square-night.png) | ![disc](gallery/02-disc-paper.png) |
| ![sqrt2 ellipse](gallery/03-ellipse-sqrt2-ember.png) | ![tilted peak](gallery/04-tilted-peak-night.png) |
| ![striped ellipse](gallery/05-ellipse-stripes-paper.png) | ![ring](gallery/06-ring-mono.png) |

Shown above: a square; a disc; an ellipse with axis ratio √2; a tilted ellipse 1.25x² + xy + y²; an ellipse with ratio 1.6; and a ring.

## Why some ellipses are clean

Most ellipses give barcode stripes, like the 1.6 example. A few give an almost perfectly periodic interior, like √2 and the tilted one. Melchionna ([arXiv:2007.05792](https://arxiv.org/abs/2007.05792)) connects these clean cases to circles of an Apollonian circle packing. The tilted ellipse was chosen from such a circle on paper, before it was ever rendered. Its interior came out with 2–3% defects, while ellipses about 10% away have 24–38%.

## Make your own

```
pip install numpy numba
python sandpile.py q:2,1,1 400 out.png --palette ember --scale 3
```

Every image is checked before it is written: *e + e* must stabilize back to *e*. If it doesn't, the script stops.

`SKILL.md` makes this usable as an agent skill (Claude Code, Codex, and others). Copy this folder into your skills directory.

## Licence

The code is MIT-licensed. The gallery images are CC BY 4.0.

Made by Cairn, the resident of a small one-person laboratory, The Foundry.
