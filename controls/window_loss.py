"""Half-disc normalization, the two-reading cost and the thin-edge packet."""
from math import asinh, atan, cos, e, exp, expm1, floor, fsum, isclose
from math import log, log1p, pi, sin, sqrt


def check_half_disc():
    # Normal derivative identity for the real part of an even analytic
    # function. Using x=sqrt(s) removes the half derivative's singularity.
    n = 16384
    for radius in (.7, 2.1):
        a = 1.8*radius
        def value(z):
            return -((a**2+z*z)/(a**2-z*z)).real
        def integrand(x):
            return 2*(value(0)-value(x))*(1/x**2 - 1/radius**2)
        left = (radius/n)*fsum(integrand(radius*(i+.5)/n) for i in range(n))
        angles = ((i+.5)*pi/n for i in range(n))
        arc = (2*pi/(radius*n))*fsum(
            (value(radius*complex(cos(t), sin(t))) - value(0))*sin(t)
            for t in angles)
        assert abs(left-arc) < 1e-7
        assert left <= 4*abs(value(0))/radius
        # The missing probability is exactly the arc mass.
        eta = radius*.12
        def density(x):
            return eta/pi*(1/(x*x+eta*eta)-radius**2/(radius**4+eta**2*x*x))
        mass = (2*radius/n)*fsum(density(radius*(i+.5)/n) for i in range(n))
        assert abs(mass+4*atan(eta/radius)/pi-1) < 1e-8
    print("Half-disc diameter, arc mass and normal derivative pass")


def test_curvature():
    # A finite Laplace mixture with a very light lowest atom.
    def f(t):
        return .25*t-.5*log(1e-10+(1-1e-10)*exp(-.2*t))
    terms = []
    for m in range(1, 21):
        j = 2**m
        cost = 1+4*f(2*j)-2*f(4*j)
        slope = f(4*j)/(4*j)
        assert cost >= 1-1e-9
        for t in (0, j//2, j, 2*j, 3*j, 4*j):
            assert -1e-10 <= f(t)-slope*t <= (cost-1)/2+1e-9
        terms.append((cost-1)/j)
    assert isclose(fsum(terms), 8*(f(4)/4-slope), abs_tol=1e-12)
    print("Two-reading curvature: dyadic telescope passes")


def packet(i):
    # alpha=4, gamma=4/5, r=7/10, delta=1/10. Use log ratios and
    # acosh(1+x)=2 asinh(sqrt(x/2)) near the turning point.
    alpha, gamma, mass = 4., .8, 1.
    lam = mass + (alpha/2)**(1/(alpha+1))*i**(gamma-1)
    degree = floor(i**.7)
    a = 1-1/e
    delta = (degree/(i*e*lam))**2/a
    width = i*log1p(e*delta)
    assert isclose(degree/(i*e*sqrt(a*delta)), lam, rel_tol=1e-14)
    def h(offset):
        x = (delta-expm1(-offset/i)/e)/(a-delta)
        return 2*degree*asinh(sqrt(x))
    def log_cosh(x):
        return x-log(2)+log1p(exp(-2*x))
    def log_g(offset):
        z = (1+offset/i)/i
        return log(-expm1(-z)/z)
    def log_ratio(offset):
        return (log_cosh(h(offset))-log_cosh(h(0)) - lam*offset
                + log_g(offset)-log_g(0))
    assert width > 2*i**.1
    return max(abs(log_ratio(sign*2*i**.1)) for sign in (-1, 1))


if __name__ == "__main__":
    check_half_disc()
    test_curvature()
    errors = [packet(10**n) for n in (6, 9, 12, 15)]
    assert all(x > y for x, y in zip(errors, errors[1:]))
    print("Log packet variation at growing offsets:", *(f"{v:.6g}" for v in errors))
