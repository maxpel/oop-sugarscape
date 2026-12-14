"""The sugar landscape.

A grid is a list of rows: grid[y][x] is the cell in column x of row y, and row 0 is the
northern edge. The grid wraps around at its edges, like a torus: walk off the east edge
and you come back in from the west.
"""
import math


def two_hills(size=50, peak=4):
    """The capacity of every cell: two hills, in the north-east and the south-west."""
    # (x, y) of each summit
    summits = [(0.7 * size, 0.3 * size), (0.3 * size, 0.7 * size)]
    spread = size / 6
    capacity = []
    for y in range(size):
        row = []
        for x in range(size):
            height = max(math.exp(-((x - sx) ** 2 + (y - sy) ** 2) / (2 * spread ** 2))
                         for sx, sy in summits)
            row.append(round(peak * height))
        capacity.append(row)
    return capacity


def full(capacity):
    """A new grid of sugar, every cell filled up to its capacity."""
    return [list(row) for row in capacity]   # a new list for every row: no shared rows


def grow_back(sugar, capacity, rate=1):
    """Rule G: each cell regrows `rate` sugar, up to its capacity. In place."""
    for y, row in enumerate(sugar):
        for x, amount in enumerate(row):
            row[x] = min(amount + rate, capacity[y][x])
