"""Thermal estimate of the one-box deficit for pure SU(3) from published data.

Units: T_c = 1, x = T'/T_c with T' = 1/T, spatial side L = 2T. The bulk
weight comes from the continuum lattice pressure (Borsanyi et al.,
arXiv:1204.6184) or from a gas of the 20 continuum glueballs of Athenodorou
and Teper (arXiv:2007.06422); electric flux sectors are Nambu-Goto closed
strings with T_c/sqrt(sigma) = 0.6462 (hep-lat/0307017). The script locates
the temperature where the one-box test d <= 1/20 and the split targets of
notes/twisted-purity.md would hold, and the gap bound b(w)/T they would give.
It is an estimate from external data and a free-particle model. It is not a
proof, not a simulation, and it certifies nothing about the scaling theory.
"""
from math import acosh, cosh, exp, expm1, fsum, isclose, log, log1p, pi, sqrt

TC = .6462                      # T_c/sqrt(sigma)
SIGMA = 1/TC**2                 # string tension in T_c units
GLUEBALLS = ((0, "0++", 3.405), (0, "0++*", 5.855), (2, "2++", 4.894),
             (2, "2++*", 6.788), (0, "0-+", 5.276), (0, "0-+*", 7.29),
             (2, "2-+", 6.32), (2, "2-+*", 8.18), (1, "1+-", 6.065),
             (1, "1+-*", 7.82), (3, "3+-", 7.27), (3, "3++", 7.71),
             (4, "4++", 7.60), (2, "2--", 8.08), (1, "1--", 8.31),
             (1, "1-+", 8.48), (1, "1-+*", 8.57), (1, "1-+**", 8.66),
             (2, "2+-", 8.74), (4, "4+-", 9.02))
SPECIES = [(2*j+1, m/TC) for j, _, m in GLUEBALLS]
# p/T'^4 below T_c. The paper fixes its integration constant at the lowest
# temperature with a glueball gas extended by a Hagedorn spectrum.
LATTICE = ((.70, .0015), (.74, .0023), (.78, .0033), (.82, .0046),
           (.86, .0064), (.90, .0087), (.94, .0118), (.98, .0164))
TOP = 2500                      # largest |n|^2 in the shell tables


def shells(dim):
    """Pairs (k, number of n in Z^dim with |n|^2 = k) for k <= TOP."""
    count = [1]+[0]*TOP
    for _ in range(dim):
        new = [0]*(TOP+1)
        for k, c in enumerate(count):
            a = 0
            while c and k+a*a <= TOP:
                new[k+a*a] += c*(1 if a == 0 else 2)
                a += 1
        count = new
    return [(k, c) for k, c in enumerate(count) if c]


SHELL2, SHELL3 = shells(2), shells(3)


def box_sum(f, tau, side, mass, shell, cut):
    """Sum of c f(tau E_k) over shells until tau (E_k - mass) exceeds cut."""
    q2 = (2*pi/side)**2
    total = []
    for k, c in shell:
        e = sqrt(mass*mass+q2*k)
        if tau*(e-mass) > cut:
            return fsum(total)
        total.append(c*f(tau*e))
    raise AssertionError("shell table too short")


def glue_box(tau, side, cut=40.):
    """log Z of the free glueball Bose gas on the periodic box."""
    return fsum(g*box_sum(lambda a: -log1p(-exp(-a)), tau, side, m, SHELL3, cut)
                for g, m in SPECIES)


def flux(tau, side, cut=40.):
    """List of (e, z_e) for the 26 nonzero electric flux sectors."""
    # Every sector, diagonal ones included, uses two transverse momenta on
    # (2 pi/L) Z^2 (an approximation); excited string levels are neglected.
    by_n = {}
    for n in (1, 2, 3):
        ell = side*sqrt(n)
        arg = 1-2*pi/(3*SIGMA*ell*ell)
        assert arg > 0, "Nambu-Goto ground state is tachyonic"
        by_n[n] = box_sum(lambda a: exp(-a), tau, side, SIGMA*ell*sqrt(arg),
                          SHELL2, cut)
    sectors = [(a, b, c) for a in (-1, 0, 1) for b in (-1, 0, 1)
               for c in (-1, 0, 1) if (a, b, c) != (0, 0, 0)]
    return [(e, by_n[sum(map(abs, e))]) for e in sectors]


def k2(z):
    """K_2(z) by the trapezoid rule on exp(-z cosh y) cosh(2y)."""
    step = min(1/16, .5/sqrt(z))
    n = int(acosh(1+50/z)/step)+1
    return step*exp(-z)*(.5+fsum(exp(-z*(cosh(i*step)-1))*cosh(2*i*step)
                                  for i in range(1, n+1)))


def glue_pressure(x):
    """Infinite-volume p/T'^4 of the glueball gas."""
    total = []
    for g, m in SPECIES:
        u, k = m/x, 1
        while k*u < 80:
            total.append(g/(2*pi*pi)*u*u*k2(k*u)/k**2)
            k += 1
    return fsum(total)


def lattice_pressure(x):
    for (x0, p0), (x1, p1) in zip(LATTICE, LATTICE[1:]):
        if x0 <= x <= x1:
            t = (x-x0)/(x1-x0)
            return exp((1-t)*log(p0)+t*log(p1))
    raise ValueError("outside the lattice table")


def phi(w):
    return 2*log1p(w)-log1p(w*w)


def rate(w):
    dphi = 2*(1-w)/((1+w)*(1+w*w))
    return -log(w)-3*(phi(w)+w*w*(1-2*log(w)))/(w*dphi)


def solve_w(p):
    if p >= log(2):
        return None
    lo, hi = 0., 1.
    for _ in range(80):
        mid = (lo+hi)/2
        lo, hi = (mid, hi) if phi(mid) < p else (lo, mid)
    return (lo+hi)/2


def state(x, lattice=True):
    t, side = 1/x, 2/x
    glue = glue_box(t, side)
    bulk = 8*lattice_pressure(x) if lattice and x >= .70 else glue
    glue2 = glue_box(2*t, side)
    sectors = flux(t, side)
    z = fsum(v for _, v in sectors)
    z2 = fsum(v for _, v in flux(2*t, side))
    p = 2*(bulk+log1p(z))-(glue2+log1p(z2))
    w = solve_w(p)
    b = rate(w) if w is not None and w < .1 else None
    b = b if b is not None and b > 0 else None
    alpha = z/(1+z)
    d0 = -expm1(-(2*bulk-glue2))    # stand-in for the orbit-table deficit
    r = (1-sqrt(1-2*d0))/2
    bound = alpha+(sqrt(.7*alpha)+sqrt(r))**2
    return dict(x=x, tsig=t/TC, bulk=expm1(bulk), glue=expm1(glue), z=z,
                s=expm1(bulk+log1p(z)), d=-expm1(-p), b=b,
                gap=b*x*TC if b else None, d0=d0, d_split=1-(1-bound)**2,
                twist=1.5*fsum(v for e, v in sectors if e[0])/(1+z))


def largest(test, lo=.5, hi=.98):
    assert test(lo)
    if test(hi):
        return hi
    for _ in range(40):
        mid = (lo+hi)/2
        lo, hi = (mid, hi) if test(mid) else (lo, mid)
    return lo


def checks():
    for w, rmin, rmax in ((33/1250, .2, None), (61/2000, .006, .02)):
        assert rate(w) > rmin and (rmax is None or rate(w) < rmax)
    assert 2*(33/1250)/(1+33/1250)**2 >= 1/20
    for z, tol in ((20, 1e-4), (40, 1e-5)):
        series = sqrt(pi/(2*z))*exp(-z)*(1+15/(8*z)+105/(128*z*z)
                                         - 315/(1024*z**3))
        assert isclose(k2(z), series, rel_tol=tol)
    assert isclose(k2(.05), 2/.05**2-.5, rel_tol=1e-3)
    assert isclose(glue_box(1/.9, 2/.9), glue_box(1/.9, 2/.9, 70.), rel_tol=1e-12)
    worst = max(abs(glue_box(1/x, 2/x)/(8*glue_pressure(x))-1)
                for x in (.6, .7, .8, .9))
    print(f"finite box vs infinite-volume glueball gas: max deviation {worst:.2e}")
    assert worst < .02
    for x, p in LATTICE:
        assert p > glue_pressure(x)


def report(label, lattice):
    x = largest(lambda v: state(v, lattice)["d"] <= 1/20)
    s = state(x, lattice)
    tfm = s["tsig"]/485*197.327
    gap = s["gap"] or 0.
    print(f"{label}: d <= 1/20 up to x = {x:.4f}, T sqrt(sigma) = "
          f"{s['tsig']:.3f}, T = {tfm:.3f} fm, bound {gap:.4f} sqrt(sigma)"
          f" = {485*gap:.1f} MeV (0++ is {3.405} sqrt(sigma))")


def main():
    checks()
    head = ("x", "T√σ", "S_bulk", "S_glue", "z", "S", "d", "b(w)", "gap/√σ",
            "one_twist", "d0", "d_split")
    print(("{:>5} {:>6}"+" {:>9}"*10).format(*head))
    previous = 0.
    for x in (.50, .55, .60, .65, .70, .74, .78, .82, .86, .90):
        s = state(x)
        assert s["d"] > previous
        previous = s["d"]
        b = f"{s['b']:9.4f}" if s["b"] else f"{'-':>9}"
        g = f"{s['gap']:9.4f}" if s["gap"] else f"{'-':>9}"
        print(f"{x:5.2f} {s['tsig']:6.3f} " + " ".join(
            f"{s[k]:9.2e}" for k in ("bulk", "glue", "z", "s", "d"))
            + f" {b} {g} " + " ".join(
            f"{s[k]:9.2e}" for k in ("twist", "d0", "d_split")))
    report("lattice bulk", True)
    report("glueball bulk", False)
    xt = largest(lambda v: state(v)["twist"] <= .003)
    xd = largest(lambda v: state(v)["d0"] <= .01)
    x = min(xt, xd)
    print(f"split targets hold up to x = {x:.4f}, T sqrt(sigma) = "
          f"{1/x/TC:.3f} (one_twist <= 0.003 to x = {xt:.4f}, "
          f"d0 <= 0.01 to x = {xd:.4f})")
    for x in (.70, .78):
        print(f"lattice / glueball pressure at x = {x}: "
              f"{lattice_pressure(x)/glue_pressure(x):.2f}")


if __name__ == "__main__":
    main()
