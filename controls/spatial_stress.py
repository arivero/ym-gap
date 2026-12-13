"""Independent radial checks on the physical stress inequalities.

The intensity used for the UV integrals is the constant in the scaling
limit. The finite Gram test includes multiple noncommuting return matrices.
No Wilson ensemble, no mass fit.
"""
from math import exp, expm1, fsum, isclose, pi, sqrt
from itertools import product

from slices import check, close, mul, powers


def returns():
    # The transfer and its complement are positive by diagonal dominance.
    t = [[.16, .03, .05, .025], [.03, .18, .014, .03],
         [.05, .014, .65, 0.], [.025, .03, 0., .94]]
    def top(m):
        return [r[:2] for r in m[:2]]
    def step(n):
        if n == 1:
            return top(t)
        return [[fsum(t[i][k]*t[k][k]**(n-2)*t[k][j] for k in (2, 3))
                 for j in range(2)] for i in range(2)]
    check(abs(mul(step(1), step(2))[0][1] - mul(step(2), step(1))[0][1]) > 1e-6,
          "return matrices must test mixing")
    prop = [top(m) for m in powers(t, 1200)]
    for n in range(1, 16):
        terms = [mul(step(k), prop[n-k]) for k in range(1, n+1)]
        for i, j in product(range(2), repeat=2):
            close(fsum(m[i][j] for m in terms), prop[n][i][j], "ordered renewal")
    a, b, d = (fsum(m[i][j] for m in prop) for i, j in ((0, 0), (0, 1), (1, 1)))
    det = a*d-b*b
    expected = [[1-d/det, b/det], [b/det, 1-a/det]]
    total = [step(k) for k in range(1, len(prop))]
    for i, j in product(range(2), repeat=2):
        close(fsum(m[i][j] for m in total), expected[i][j], "total return")
    print("Noncommuting compressed propagators and sum of first returns pass")


def intensity():
    # The free normalization uses six curvature components for each color.
    wick = fsum(.5 for _ in product(range(8), range(6)))/pi**4
    density = wick / (2880*pi)
    assert isclose(density, 1/(120*pi**5), rel_tol=1e-14)
    # With ds/(2E)=dE and h=1 integrate directly above each momentum.
    n = 32768
    for p in (0., .1, 1., 5., 25.):
        cells = [p+20*(i+.5)/n for i in range(n)]
        z = -expm1(-2*p)
        norms = []
        for power in (1, 2, 3):
            value = (20/n)*fsum(exp(-2*(x-p))*(-expm1(-2*x))**power for x in cells)
            exact = fsum(z**k for k in range(power+1))/(2*(power+1))
            assert abs(value - exact) < 5e-8
            norms.append(value)
        assert norms[2] >= .75*norms[1] - 1e-7
        assert norms[0] <= 1.5*norms[1] + 1e-7
    print("SU(3) stress intensity and three radial Gram entries pass")


def capture(t, mass, trial):
    # Compare one measured shell with a probe whose lower radial shape
    # uses another mass. The upper shape is a normalized flat annulus.
    def w(p, power):
        energy = sqrt(mass**2+p**2)
        return exp(-2*energy)*(-expm1(-2*energy))**power/(2*energy)

    def decayed(p):
        return exp(-t*p*p/(sqrt(mass**2+p*p)+mass))

    def integral(a, b, fun, n=16384):
        return (b-a)/n*fsum(fun(a+(i+.5)*(b-a)/n) for i in range(n))

    def low(fun):
        scale = 1/sqrt(t)
        return integral(0., min(.5/scale, 20.), lambda y: y**6*fun(y*scale))*scale**7

    def high(fun):
        return integral(1., 2., lambda p: p**6*fun(p))

    def profile(p):
        return exp(-t*p*p/(2*trial))
    amp2 = low(lambda p: profile(p)**2*w(p, 1))/high(lambda p: w(p, 2))
    norm = low(lambda p: profile(p)**2*w(p, 2)) + amp2*high(lambda p: w(p, 2))
    inverse = low(lambda p: profile(p)**2*w(p, 1)) + amp2*high(lambda p: w(p, 1))
    assert inverse <= norm*(1+1/(1-exp(-2)))
    pair = low(lambda p: profile(p)*decayed(p)*w(p, 2))
    pair += sqrt(amp2)*high(lambda p: decayed(p)*w(p, 2))
    target = integral(0., 20., lambda y: y**6*decayed(y/sqrt(t))**2*w(y/sqrt(t), 2))/t**3.5
    got = pair**2/(norm*target)
    expected = -expm1(-2*mass)/(2-exp(-2*mass)) * (2*sqrt(mass*trial)/(mass+trial))**7
    assert abs(got-expected) < 2e-5
    print(f"Spatial capture for mass {mass:g}, trial {trial:g}: {got:.8f} (limit {expected:.8f})")


if __name__ == "__main__":
    intensity()
    returns()
    for params in ((.5, 1.), (1., 1.), (1.2, .4)):
        capture(10**6, *params)
