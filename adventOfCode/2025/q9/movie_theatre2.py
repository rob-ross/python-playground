"""
Fresh solution for q9 Part 1 and Part 2 implemented here (leaving movie_theater.py untouched).

Problem:
- Part 1: Largest area of an axis-aligned rectangle using two red tiles (points) as opposite corners.
- Part 2: Same, but the rectangle may only include tiles that are red or green. "Green" tiles are the axis-aligned loop
          obtained by connecting consecutive red points (wrapping), plus all tiles in the interior of that loop.

What is a scanline fill?
- The scanline fill algorithm determines which cells lie inside a polygon by sweeping a line (a "scanline") across one
  axis and, at each position, finding where that scanline intersects the polygon boundary. For a given row (or y-band),
  you collect all x positions where vertical polygon edges cross that row; after sorting those crossing x positions,
  the even–odd rule says: segments between 0-1, 2-3, 4-5, ... crossings are inside the polygon and should be marked as
  filled/allowed. For rectilinear polygons (axis-aligned edges), this simplifies to checking only vertical edges.
- A common subtlety is vertex handling: to avoid double-counting at corners, treat edges as half-open intervals. Here we
  include an edge for a scanline at y if y_min <= y < y_max (notice the strict inequality at the max). This ensures a
  vertex shared by an upper and a lower edge contributes only once.

Why not build a 100k×100k bitmap?
- A naive grid of booleans for a ~100,000 by ~100,000 coordinate space requires on the order of 10^10 cells; even a bit
  per cell would be many gigabytes, which is infeasible on typical machines.
- Coordinate compression avoids this by noticing that the polygon and all candidate rectangles only change at x and y
  coordinates mentioned in the input (and their +1 boundaries for unit tiles). We form "bands" between consecutive unique
  x's and y's, producing a much smaller logical grid. Each band cell represents a rectangle of size dx×dy in real space.
- We run the scanline fill on this compressed grid to mark interior and boundary cells as allowed, then build a weighted
  prefix-sum where each cell contributes its true area (dx×dy). This lets us test any red-corner rectangle in O(1): the
  rectangle is valid if and only if the allowed_area equals its true tile area.

Approach implemented below:
- Part 1: Brute-force over all pairs of points; area = (|dx|+1)*(|dy|+1).
- Part 2 (memory-efficient):
    1) Create compressed axes from unique x, x+1 and y, y+1 coordinates appearing in points to preserve unit tile bands.
    2) Build rectilinear polygon edges from consecutive points (wrap around). The puzzle guarantees axis-aligned steps.
    3) Scanline fill on y-bands using vertical edge intersections (even–odd rule; half-open intervals at edges).
    4) Mark boundary edges as allowed so the loop itself counts as green.
    5) Build a weighted prefix-sum over bands; each band cell carries area weight dx*dy.
    6) For each pair of red points, map the rectangle into band indices and verify allowed_area == true rectangle area.

This runs in O(N^2 + E + H*V) roughly, where N is number of red points and E ~ N edges; efficient for typical inputs.
"""
from __future__ import annotations

import itertools
import os
from bisect import bisect_left
from pathlib import Path
from typing import List, Tuple

PATH = os.path.dirname(__file__)
DATA_FILE_NAME = "data.txt"
TEST_FILE_NAME = "test_file.txt"


def load(file_name: str) -> list[tuple[int, int]]:
    data_file_path = Path(PATH, file_name)
    points: list[tuple[int, int]] = []
    with open(data_file_path, mode="r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            x, y = map(int, line.split(","))
            points.append((x, y))
    return points


def part1(points: list[tuple[int, int]]) -> int:
    max_area = 0
    for (x1, y1), (x2, y2) in itertools.combinations(points, 2):
        area = (abs(x2 - x1) + 1) * (abs(y2 - y1) + 1)
        if area > max_area:
            max_area = area
    return max_area


def _compressed_axes(points: list[tuple[int, int]]) -> tuple[list[int], list[int]]:
    xs_set = set()
    ys_set = set()
    for x, y in points:
        xs_set.add(x)
        xs_set.add(x + 1)
        ys_set.add(y)
        ys_set.add(y + 1)
    xs = sorted(xs_set)
    ys = sorted(ys_set)
    return xs, ys


def _edge_list(points: list[tuple[int, int]]):
    n = len(points)
    for i in range(n):
        yield points[i], points[(i + 1) % n]


def _build_allow_mask(points: list[tuple[int, int]]):
    """
    Build a compressed allow mask for the polygon: True where tiles are red-or-green (boundary + interior).

    Returns: xs, ys, allow, dx, dy
      - xs, ys: sorted unique compressed axes
      - allow: 2D bool matrix sized (len(ys)-1) x (len(xs)-1)
      - dx, dy: band widths/heights for converting band counts to true tile areas
    """
    xs, ys = _compressed_axes(points)
    w = len(xs) - 1
    h = len(ys) - 1
    allow: List[List[bool]] = [[False] * w for _ in range(h)]

    vertical_edges: list[tuple[int, int, int]] = []  # (x, y_min, y_max)
    horizontal_edges: list[tuple[int, int, int]] = []  # (y, x_min, x_max)

    for (x1, y1), (x2, y2) in _edge_list(points):
        if x1 == x2:
            y_min, y_max = (y1, y2) if y1 <= y2 else (y2, y1)
            vertical_edges.append((x1, y_min, y_max))
        elif y1 == y2:
            x_min, x_max = (x1, x2) if x1 <= x2 else (x2, x1)
            horizontal_edges.append((y1, x_min, x_max))
        else:
            raise ValueError("Input must define axis-aligned edges between consecutive points")

    # Fill interior via scanline: for each y-band, find vertical edge crossings, fill between pairs
    for jy in range(h):
        # Choose a representative y within the band [ys[jy], ys[jy+1]). Using the midpoint is robust.
        y_mid = (ys[jy] + ys[jy + 1]) / 2.0
        xs_hits: list[int] = []
        for x, y_min, y_max in vertical_edges:
            # Half-open interval: include the edge if y_min <= y < y_max to avoid double-counting at vertices.
            if y_min <= y_mid < y_max:
                xs_hits.append(x)
        if not xs_hits:
            continue
        xs_hits.sort()
        for k in range(0, len(xs_hits), 2):
            if k + 1 >= len(xs_hits):
                break
            xL = xs_hits[k]
            xR = xs_hits[k + 1]
            # Map real coordinates to compressed band indices. bisect_left aligns to the band starting at x.
            ix0 = bisect_left(xs, xL)
            ix1 = bisect_left(xs, xR)
            for ix in range(ix0, ix1):
                allow[jy][ix] = True

    # Draw boundary (vertical edges)
    for x, y_min, y_max in vertical_edges:
        # Mark all band cells touched by the vertical edge as allowed (boundary counts as green).
        ix = bisect_left(xs, x)
        jy0 = bisect_left(ys, y_min)
        jy1 = bisect_left(ys, y_max + 1)
        for jy in range(jy0, jy1):
            if 0 <= ix < w:
                allow[jy][ix] = True

    # Draw boundary (horizontal edges)
    for y, x_min, x_max in horizontal_edges:
        # Similarly mark horizontal edge coverage on the compressed grid bands.
        jy = bisect_left(ys, y)
        ix0 = bisect_left(xs, x_min)
        ix1 = bisect_left(xs, x_max + 1)
        for ix in range(ix0, ix1):
            if 0 <= jy < h:
                allow[jy][ix] = True

    dx = [xs[i + 1] - xs[i] for i in range(w)]
    dy = [ys[j + 1] - ys[j] for j in range(h)]
    return xs, ys, allow, dx, dy


def _build_weighted_prefix_sum(allow: list[list[bool]], dx: list[int], dy: list[int]):
    h = len(allow)
    w = len(allow[0]) if h > 0 else 0
    ps = [[0] * (w + 1) for _ in range(h + 1)]
    for jy in range(h):
        row_sum = 0
        for ix in range(w):
            # Each compressed cell represents an area of (dx[ix] * dy[jy]) tiles in real space.
            val = (dx[ix] * dy[jy]) if allow[jy][ix] else 0
            row_sum += val
            ps[jy + 1][ix + 1] = ps[jy][ix + 1] + row_sum
    return ps


def _rect_sum(ps: list[list[int]], x0: int, y0: int, x1: int, y1: int) -> int:
    if x1 < x0 or y1 < y0:
        return 0
    xa, xb = x0 + 1, x1 + 1
    ya, yb = y0 + 1, y1 + 1
    return ps[yb][xb] - ps[ya - 1][xb] - ps[yb][xa - 1] + ps[ya - 1][xa - 1]


def part2(points: list[tuple[int, int]]) -> int:
    if not points:
        return 0
    xs, ys, allow, dx, dy = _build_allow_mask(points)
    ps = _build_weighted_prefix_sum(allow, dx, dy)

    max_area = 0
    for (x1, y1), (x2, y2) in itertools.combinations(points, 2):
        xl, xr = (x1, x2) if x1 <= x2 else (x2, x1)
        yb, yt = (y1, y2) if y1 <= y2 else (y2, y1)

        # Map the real rectangle into inclusive band indices on the compressed axes.
        ix0 = bisect_left(xs, xl)
        ix1 = bisect_left(xs, xr + 1) - 1
        jy0 = bisect_left(ys, yb)
        jy1 = bisect_left(ys, yt + 1) - 1

        allowed_area = _rect_sum(ps, ix0, jy0, ix1, jy1)
        rect_area = (xr - xl + 1) * (yt - yb + 1)
        if allowed_area == rect_area and rect_area > max_area:
            max_area = rect_area
    return max_area


def main() -> None:
    # Uncomment to verify against the sample diagrams in test_file.txt
    test_points = load(TEST_FILE_NAME)
    print("TEST Part 1:", part1(test_points))  # Expect 50
    print("TEST Part 2:", part2(test_points))  # Expect 24

    prod_points = load(DATA_FILE_NAME)
    print("PROD Part 1:", part1(prod_points))  # Expect 4749838800
    print("PROD Part 2:", part2(prod_points))


def t_1():
    m = {}
    for m[()] in ["a", "b", "c"]:
        print(m, type(next(iter(m.items()))[0] ))


if __name__ == "__main__":
    # main()
    t_1()