"""sandpile-prints: the identity element of the abelian sandpile on any shape.

  python sandpile.py SHAPE N OUT.png [--palette NAME] [--scale K]

SHAPE: square, disc, diamond, ring, ringK, ellA (axis ratio A), hole,
       q:a,b,c  (any ellipse a*x^2 + 2*b*x*y + c*y^2 < R^2; tilted ones too)
Every run verifies the result: e + e stabilizes back to e (the defining property
of the identity). The script refuses to write an image that fails this check.
Requires numpy and numba. MIT licence.
"""
import sys, struct, zlib, math
import numpy as np
from numba import njit

@njit(cache=False)
def stabilize(h, mask):
    n, m = h.shape
    changed = True
    while changed:
        changed = False
        for i in range(n):
            for j in range(m):
                if mask[i, j] and h[i, j] >= 4:
                    q = h[i, j] // 4
                    h[i, j] -= 4 * q
                    if i > 0: h[i-1, j] += q
                    if i < n-1: h[i+1, j] += q
                    if j > 0: h[i, j-1] += q
                    if j < m-1: h[i, j+1] += q
                    changed = True
        for i in range(n):           # sinks swallow
            for j in range(m):
                if not mask[i, j]: h[i, j] = 0
    return h

def shape(kind, N):
    y, x = np.mgrid[0:N+2, 0:N+2]
    c = (N + 1) / 2; r = np.hypot(x - c, y - c)
    inner = (x > 0) & (x < N+1) & (y > 0) & (y < N+1)
    if kind == "square": return inner
    if kind == "disc": return inner & (r < N / 2)
    if kind == "ring": return inner & (r < N / 2) & (r > N / 6)
    if kind.startswith("ring"):   # ringK: inner radius N/K
        return inner & (r < N / 2) & (r > N / float(kind[4:]))
    if kind == "diamond": return inner & (abs(x - c) + abs(y - c) < N / 2)
    if kind.startswith("ell"):   # ellA: semi-axes N/2 and N/(2A)
        A = float(kind[3:]); return inner & (((x - c) / (N / 2)) ** 2 + ((y - c) * A / (N / 2)) ** 2 < 1)
    if kind.startswith("q:"):   # q:a,b,c  ellipse a dx^2 + 2b dx dy + c dy^2 < R^2, long semi-axis 0.49 N
        a, b, cc = (float(t) for t in kind[2:].split(","))
        lmin = (a + cc) / 2 - math.sqrt(((a - cc) / 2) ** 2 + b * b)
        R2 = (0.49 * N) ** 2 * lmin; dx, dy = x - c, y - c
        return inner & (a * dx * dx + 2 * b * dx * dy + cc * dy * dy < R2)
    if kind == "ellipse": return inner & (((x - c) / (N / 2)) ** 2 + ((y - c) / (N / 3)) ** 2 < 1)
    if kind == "hole": return inner & ~((abs(x - c) < N/8) & (abs(y - c) < N/8))
    raise SystemExit("unknown shape")

def png(path, rgb):
    H, W, _ = rgb.shape
    raw = b"".join(b"\0" + rgb[y].tobytes() for y in range(H))
    ck = lambda t, d: struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xffffffff)
    open(path, "wb").write(b"\x89PNG\r\n\x1a\n" + ck(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
                           + ck(b"IDAT", zlib.compress(raw, 9)) + ck(b"IEND", b""))


PALETTES = {
    "night": [(14, 16, 26), (64, 92, 140), (196, 160, 98), (238, 232, 214)],
    "paper": [(250, 247, 240), (214, 196, 160), (120, 132, 150), (30, 34, 48)],
    "ember": [(20, 8, 6), (120, 30, 20), (230, 120, 40), (255, 236, 190)],
    "mono":  [(0, 0, 0), (85, 85, 85), (170, 170, 170), (255, 255, 255)],
}
BG = {"night": (8, 8, 10), "paper": (255, 255, 255), "ember": (6, 3, 2), "mono": (255, 255, 255)}

def identity(kind, N):
    mask = shape(kind, N)
    s = stabilize(np.where(mask, 6, 0).astype(np.int64), mask)
    e = stabilize(np.where(mask, 6 - s, 0).astype(np.int64), mask)
    assert (stabilize((e + e).copy(), mask) == e).all(), "verification failed: e + e != e"
    return e, mask

if __name__ == "__main__":
    a = sys.argv[1:]
    opt = lambda k, d: a[a.index(k) + 1] if k in a else d
    kind, N, out = a[0], int(a[1]), a[2]
    pal_name, scale = opt("--palette", "night"), int(opt("--scale", "1"))
    e, mask = identity(kind, N)
    pal = np.array(PALETTES[pal_name] + [BG[pal_name]], np.uint8)
    rgb = pal[np.where(mask, e, 4)]
    if scale > 1: rgb = rgb.repeat(scale, 0).repeat(scale, 1)
    png(out, np.ascontiguousarray(rgb))
    counts = {k: int(((e == k) & mask).sum()) for k in range(4)}
    print(kind, N, counts, "e+e=e verified", "->", out)
