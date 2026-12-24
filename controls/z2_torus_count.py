"""The sign of P_n - P_2n fails for the three-dimensional Z2 gauge theory. Check of section 4 of notes/box-error-budget.md. Needs NumPy, a few seconds.

All 2^24 link configurations of the torus of side 2 are enumerated. The cheapest excitations frustrate four plaquettes:
24 flips of one link and 18 pairs of winding flux lines. A large volume has three per site, 24 for eight sites.
"""
from itertools import combinations, product

import numpy as np

N = 2


def site(p):
    return sum((c % N)*N**i for i, c in enumerate(p))


def plaquettes():
    unit = np.eye(3, dtype=int)
    for p in product(range(N), repeat=3):
        for a, b in combinations(range(3), 2):
            yield (3*site(p) + a, 3*site(p + unit[a]) + b, 3*site(p + unit[b]) + a, 3*site(p) + b)


def frustrated_histogram():
    masks = [np.uint32(sum(1 << link for link in p)) for p in plaquettes()]
    assert len(masks) == 24 and all(bin(int(m)).count("1") == 4 for m in masks)
    total = np.zeros(25, np.int64)
    block = 1 << 20
    for k in range(1 << 4):
        config = np.arange(k*block, (k + 1)*block, dtype=np.uint32)
        count = np.zeros(block, np.uint8)
        for m in masks:
            v = config & m
            for shift in (16, 8, 4, 2, 1):
                v = v ^ (v >> shift)
            count += (v & 1).astype(np.uint8)
        total += np.bincount(count, minlength=25)
    return total//total[0]                                              # per flat configuration


def main():
    h = frustrated_histogram()
    print("configurations by number of frustrated plaquettes:", {k: int(v) for k, v in enumerate(h) if v})
    lines = 3*(4*3//2)                                                  # pairs among the four parallel dual lines, three directions
    assert h[1] == h[2] == h[3] == 0 and h[4] == 3*N**3 + lines == 42
    for coupling in (0.775, 1.0, 1.3):
        weight = h*np.exp(-2*coupling*np.arange(25.))
        deficit = 2*(weight*np.arange(25.)).sum()/24/weight.sum()       # 1 - P on side 2
        print(f"K = {coupling}: 1-P on side 2 {deficit:.6f}, leading large-volume value {8*np.exp(-8*coupling):.6f}")
    assert abs(deficit*np.exp(8*coupling)/14 - 1) < .05                 # 2*(4/24)*42 = 14 against 2*(4/24)*24 = 8


if __name__ == "__main__":
    main()
