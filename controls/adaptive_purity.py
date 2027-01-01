"""Rational certificates for notes/box-purity.md §2A. Run with --trace for all 15 stages."""
from argparse import ArgumentParser
from fractions import Fraction as Q
from itertools import combinations
from math import isqrt

from box_purity import log_bounds
from slices import check

GRID = 10**14
START = Q(87419, 10**6)
TARGET = Q(166613911519, 25000000000000)
BRIDGE = Q(1, 125)


def up(x):
    return Q(-(-x * GRID // 1), GRID)


def decimal(x):
    n = x * GRID
    check(n.denominator == 1, "off grid")
    whole, frac = divmod(n.numerator, GRID)
    return f"{whole}.{frac:014d}"


def phi(w):
    return log_bounds((1+w)**2/(1+w*w))


def loose(k, a, q, h):
    """(13a)-(14), unscaled. h may be a loose bound even when q < h."""
    d = 2**k
    b0 = (q, 2*h+q, 5*h+2*q)[k-1]
    b1 = (q/3, (2*h+5*q)/9, (11*h+26*q)/27)[k-1]
    nu = Q(3, 8)**k * (a*a+2*a*b1+((d-2)*Q(4, 3)**k+1)*q*q)
    return (a+b0)/d, nu


def fixed():
    """Verify both original tables and a third small-mass row, including (15)."""
    unit = Q(1, 10**8)
    tables = [
        (Q(7, 80), Q(874, 875)*Q(80, 7), [
            tuple(map(Q, line.split())) for line in (
                ".007176 .191205 .014509 .010624",
                ".014985 .441 .0307 .0173", ".041 1.166 .0874 .041")]),
        (Q(1, 12), Q(11), [(Q(v)/144, Q(r)/12, Q(c)/144, Q(c)/144)
                           for v, r, c in [(".94", "2.18", "1.90"),
                                           ("1.94", "5", "4"), ("5.20", "13", "11")]]),
        (Q(1, 10000), Q(169, 50), [(Q(v)*unit, Q(r), Q(c)*unit, Q(c)*unit)
                                    for v, r, c in [(".7502", ".00020002", "1.5005"),
                                                    ("1.126", ".0004001", "2.2521"),
                                                    ("1.6899", ".0008005", "3.38")]])]
    for m, coefficient, rows in tables:
        r, c, h = m, m*m, m*m
        for k, (v, rp, cp, hp) in enumerate(rows, 1):
            a = 2*r+r*r
            mu, nu = loose(k, a, c, h)
            check(0 < h <= c and 0 < v < 1 and nu < 2*v*(1-mu-v)
                  and a/(1+a) < 1-mu-v, "fixed roots")
            check((a+v)/(1-v) < rp and v*(2-v)/(1-v)**2 < cp
                  and ((mu+v)/(1-v))**2 < hp and c*c < hp <= cp, "fixed outputs")
            r, c, h = rp, cp, hp
        check(c == coefficient*m*m < m, "fixed contraction")


def sign_row(k, p):
    # Average the other j-1 shifts over the old long axes, with p odd labels.
    row = []
    for j in range(1, k+1):
        signs = [(-1)**sum(i < p for i in subset)
                 for subset in combinations(range(k-1), j-1)]
        row.append(Q(sum(signs), len(signs)))
    return tuple(row)


def vertices(k, c, h):
    """Nonnegative masses indexed by (p, short sign), including the origin."""
    yield []
    for sign in (-1, 1):
        yield [(0, sign*h)]
    for p in range(1, k):
        for sign in (-1, 1):
            yield [(p, sign*c)]
            for other in (-1, 1):
                yield [(0, other*h), (p, sign*(c-h))]


def joint(k, a, c, h):
    d = 2**k
    rows = [sign_row(k, p) for p in range(k)]
    check(rows == [[(1,)], [(1, 1), (1, -1)],
                   [(1, 1, 1), (1, 0, -1), (1, -1, 1)]][k-1], "shared signs")
    for vertex in vertices(k, c, h):
        q = sum((abs(m) for p, m in vertex), Q(0))
        t = [a] + [sum((m*rows[p][g.bit_count()-1] for p, m in vertex), Q(0))
                   for g in range(1, d)]
        # Evaluate (13) twice, by Walsh inversion and by its positive kernel.
        coeff = [sum((-1)**((g & e).bit_count())*t[g] for g in range(d))/d
                 for e in range(d)]
        nu = sum(x*x/2**e.bit_count() for e, x in enumerate(coeff))
        kernel = sum(x*y/3**((g ^ f).bit_count())
                     for g, x in enumerate(t) for f, y in enumerate(t))
        check(nu == Q(3, 8)**k*kernel, "Walsh/kernel disagreement")
        yield coeff[0], nu, q


def stage(k, r, c, h, parity, holder):
    check(0 < h <= c and r > 0 and (k == 1 or h < c), "input caps")
    a = 2*r+r*r
    if parity:
        points = list(joint(k, a, c, h))
        check(len(points) == 6*k-3, "vertex count")
    else:
        points = [(*loose(k, a, q, h), q) for q in (Q(0), c)]
    # An affine lower bound on z keeps the residual convex in the masses.
    forms = [(m, n, (3*c*c*q-2*c**3)/r**2 if holder else Q(0))
             for m, n, q in points]
    v = Q(0)
    for m, n, z in forms:
        disc = (1-m)**2-2*(n-z)
        check(disc > 0, "discriminant")
        lower = Q(isqrt(disc*GRID**2 // 1), GRID)
        v = max(v, up((1-m-lower)/2))
    # Certify the proposal independently of how the square root was bounded.
    u_max = a/(1+a)
    check(0 < v < u_max < 1, "loss range")
    for m, n, z in forms:
        check(0 <= m and n-z <= 2*v*(1-m-v)
              and n-z < 2*u_max*(1-m-u_max), "convex exclusion")
    rp = up((a+v)/(1-v))
    cp = up(max(v*v+2*m*v+n for m, n, z in forms)/(1-v)**2)
    hp = up(((max(m for m, n, z in forms)+v)/(1-v))**2)
    check(c*c <= hp <= cp and a <= rp, "b > 1 branch")
    return rp, cp, hp, v, len(points)


def iterate(w, steps, parity=True, holder=True, trace=False):
    bounds = []
    count = 0
    for j in range(1, steps+1):
        r, c, h = w, w*w, w*w
        for k in (1, 2, 3):
            r, c, h, v, size = stage(k, r, c, h, parity, holder)
            count += size
            if trace:
                print(j, k, size, *(decimal(x) for x in (v, r, c, h)))
        w = c
        bounds.append(2*w)
        if parity and j == 5:
            check(count == 135, "15 stages")
    return bounds


def rates(bound, wide):
    # Here bound and wide are upper bounds for 2W, not the measured log defects.
    check(TARGET/2 < Q(1, 12) and log_bounds(2/(11*TARGET))[0] > 32*Q(".103318"), "32T")
    for cost, rate in [(bound, Q(".13969")), (wide, Q(".12903"))]:
        check(cost/2 < Q(1, 10000) and log_bounds(100/(169*cost))[0] > 64*rate, "64T")
    lo, hi = log_bounds(Q(125, 78))
    check(32*Q(".01473765") < lo <= hi < 32*Q(".01473766"), "bridge target")


def main(trace):
    fixed()
    check(phi(Q(".087418"))[1] < Q(4, 25) < phi(START)[0], "small branch")
    check(phi(Q(7, 80))[0] > Q(".160135"), "wider input")
    boston = [Q(5, 32)*Q(24, 25)**s for s in (32, 64, 128)]
    check(Q(3, 20) < Q(31, 200) < Q(4, 25) and boston[0] < Q(".055")
          and boston[2] < BRIDGE < boston[1], "Boston")
    print("Boston from .150, 32/64/128:", *(decimal(up(x)) for x in boston))
    print("Upper bounds for 2W at 2, 4, 8, 16, 32, 64 times L")
    for parity, holder, entry, rounds, floor in [
            (False, False, ".087710", 7, ".160485"),
            (False, True,  ".087768", 5, ".160582"),
            (True,  False, ".087923", 6, ".160840"),
            (True,  True,  ".087982", 5, ".160938")]:
        if trace and parity and holder:
            print("round k vertices v R' C' H'")
        costs = iterate(START, 6, parity, holder, trace and parity and holder)
        print(f"joint={parity} Holder={holder}", *(decimal(x) for x in costs))
        if not parity and not holder:
            check(costs[4] < Q(".022317") and costs[5] < Q(".000943"), "adaptive")
        if parity and holder:
            check(costs[3] < Q(".055") and costs[4] == TARGET < BRIDGE, "32L certificate")
            check(costs[5] == Q(".00007750122302"), "64L certificate")
            final = costs[5]
        else:
            check(costs[4] > BRIDGE > costs[5], "comparison at 32L and 64L")
        # A finite prefix proves sufficiency without assuming a sharp fixed point.
        check(phi(Q(entry))[0] > Q(floor)
              and iterate(Q(entry), rounds, parity, holder)[-1] < 2*START, "entry")
    wide = iterate(Q(7, 80), 6)
    check(wide[4:] == [Q(".00931252911022"), Q(".00015336849014")], "7/80 path")
    rates(final, wide[-1])
    print("15 stages, 135 vertices. P(32L) <=", TARGET, "< 1/125")
    print("Conditional gap times T > .13969 at P <= .160, > .12903 at W <= 7/80")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--trace", action="store_true")
    main(parser.parse_args().trace)
