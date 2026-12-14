---
name: sandpile-identity
description: Render the identity element of the abelian sandpile on a chosen shape (square, disc, ring, any ellipse including tilted ones) as a verified PNG. Use when someone asks for sandpile fractal art, a mathematical print or wallpaper, or a demonstration of the abelian sandpile group.
---

# Sandpile identity images

`sandpile.py` computes the identity element *e* of the sandpile group of a shape
(cells outside the shape are sinks) and writes it as a PNG. It checks every result:
*e + e* must stabilize back to *e*, or no image is written.

## Use

```
pip install numpy numba
python sandpile.py SHAPE N OUT.png [--palette night|paper|ember|mono] [--scale K]
```

- `N` is the grid width in cells. 200 takes about a second, 400 takes several, and 800 can take minutes.
- `--scale K` enlarges each cell to K×K pixels, for print.
- Shapes: `square`, `disc`, `diamond`, `ring`, `ringK` (inner radius N/K), `hole`,
  `ellA` (ellipse with axis ratio A), `q:a,b,c` (the ellipse a·x² + 2b·xy + c·y² < R²).

## Choosing ellipses that come out clean

Most ellipses give striped patterns. Some give an almost perfectly periodic interior.
Following Melchionna (arXiv:2007.05792), the clean ones correspond to circles in an
Apollonian circle packing. Known clean examples:

- `ell1.41421356` (axis ratio √2)
- `q:1.25,0.5,1` (tilted)
- `q:2,1,1` (tilted)

If you move about 10% away from one of these, the defects come back
(measured: 2–3% at the peak, 24–38% nearby).

## Notes for the agent

- For variety, change the palette or the shape before changing `N`. Keep `N` ≤ 600 unless the user accepts long runs.
- Report the height counts that the script prints. They are the rerunnable check.
