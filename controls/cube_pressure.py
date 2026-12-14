"""Exact constants and Wilson wall geometry for notes/cube-pressure.md.

Only rational arithmetic and link indices enter. No ensembles or fits.
"""
from fractions import Fraction as Q
from itertools import combinations, product

from box_purity import log_bounds
from slices import check


def growth_bounds():
    """Enclose the margins in (6) and (7) via the log series in box_purity."""
    w, v, c = Q(33, 1250), Q(265, 10000), Q(1144, 1000)
    check(2*w/(1+w)**2 > Q(1, 20), "slack at the rectangular threshold")
    check(log_bounds(1/w)[0] - 3*c > Q(1, 5), "growth rate for three sides")
    phi = log_bounds((1+v)**2/(1+v*v))[1]
    deriv = 2*(1-v)/((1+v)*(1+v*v))
    bound = (phi + v*v*(1+2*log_bounds(1/v)[1]))/(v*deriv)
    check(bound < Q(1143, 1000) < c, "intermediate transverse cost")

    # Enclose exp(-4/5) and exp(c) without floating point.
    check(log_bounds(Q(20, 9))[1] < Q(4, 5), "decay in the first stage")
    check(log_bounds(Q(16, 5))[0] > c, "cost per growing axis")
    weights = [2**(3-r) for r in range(4)]
    # Coefficients of z_0,...,z_4 in sum_j weights[j-1]*(2*z_{j-1}-z_j).
    coeff = [2*x-y for x, y in zip(weights + [0], [0] + weights)]
    check(coeff == [16, 0, 0, 0, -1], "the four doublings must telescope")
    upper = 2*w*w*Q(9, 20)*sum(x*Q(16, 5)**r for r, x in enumerate(weights))
    check(upper < Q(465, 10000) < log_bounds(Q(20, 19))[0], "cube threshold")
    print(f"From d(T) <= 1/20, the bound in (7) for Q(6T) is at most {upper}.")


def wall_geometry(n):
    """Check all plaquette factors, including corners and periodic wraparound."""
    axes = range(4)

    def tangential(site, direction):
        return any(site[i] % n == 0 for i in axes if i != direction)

    def cell(site):
        return tuple(x//n for x in site)

    def step(site, direction):
        return tuple((x+(i == direction)) % (2*n) for i, x in enumerate(site))

    walls = 0
    for x in product(range(2*n), repeat=4):
        walls += sum(tangential(x, mu) for mu in axes)
        for mu, nu in combinations(axes, 2):
            # The other two positive links of the plaquette start at x.
            for y, direction in ((step(x, mu), nu), (step(x, nu), mu)):
                check(cell(y) == cell(x) or tangential(y, direction),
                      "unretained link across a cell boundary")
    check(walls == 16*4*(n**4-n*(n-1)**3), "wall links per cell")
    print(f"Cell side {n}: {walls//16} tangential links per cell.")


if __name__ == "__main__":
    growth_bounds()
    for side in (2, 3):
        wall_geometry(side)
