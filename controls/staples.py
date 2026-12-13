"""Check the distinct plaquettes, multiplicities and clock exponents in rare-staples.md."""

from collections import Counter
from itertools import combinations, product
from math import acos, cos, pi, sqrt


def shift(x, ray):
    y = list(x)
    y[abs(ray) - 1] += 1 if ray > 0 else -1
    return tuple(y)


def face(x, i, j):
    return frozenset([x, shift(x, i), shift(x, j), shift(shift(x, i), j)])


def outward(p, normal):
    """Faces of the outward cube, except p, constructing edges from vertices."""
    far = frozenset(shift(x, normal) for x in p)
    q = {far}
    for x, y in combinations(p, 2):
        if sum(abs(a - b) for a, b in zip(x, y)) == 1:
            q.add(frozenset([x, y, shift(x, normal), shift(y, normal)]))
    assert len(q) == 5
    return q


def geometry():
    x = (0,) * 4
    rays = [i * s for i, s in product((1, 2, 3), (-1, 1))]
    star = {face(x, i, 4) for i in rays}
    sides = {}
    for i, j in combinations(rays, 2):
        if i == -j:
            continue
        sides[face(shift(x, j), i, 4)] = j
        sides[face(shift(x, i), j, 4)] = i
        sides[face(x, i, j)] = -4
        sides[face(shift(x, 4), i, j)] = 4
    buffers = {p: outward(p, d) for p, d in sides.items()}
    mult = Counter(q for others in buffers.values() for q in others)
    assert len(star) == 6 and len(sides) == 48
    assert star.isdisjoint(sides) and (star | sides.keys()).isdisjoint(mult)
    patterns = Counter(tuple(sorted(mult[q] for q in others)) for others in buffers.values())
    assert patterns == {(1, 1, 1, 1, 4): 24, (1, 1, 1, 4, 4): 24}
    print(f"faces {len(star)} + {len(sides)} + {len(mult)}, multiplicity sums {sorted(map(sum, patterns))}")


def constants():
    shell = (12 / 11) * 48 * (1 - cos(acos(1 / 3) / 4))
    c1, c2 = 6 - 2 * sqrt(3) + shell, 4 + shell
    b0 = 33 / (4 * pi**2)
    assert 4 < b0 * c1 < 5
    assert 5.3999 < b0 * c2 < 5.4
    print(f"exterior cost {c1:.9f}, occupied cost {c2:.9f}")
    print(f"all-exterior margin {b0*c1 - 4:.9f}, layers exponent {b0*c2 - 5:.9f}")
    print(f"whole-volume shortfall {6 - b0*c2:.9f}")


if __name__ == "__main__":
    geometry()
    constants()
