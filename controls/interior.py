"""Check the two-slice interior tests against explicit stress shells. h = 1."""
from fractions import Fraction
from math import atan, comb, cos, exp, fsum, hypot, isclose, log, pi, tan


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)


def null_reading(a, j):
    """Integral of p^5 exp(-a p) sinc(j p) on the positive half-line."""
    return Fraction(24*(5*a**4-10*a*a*j*j+j**4), (a*a+j*j)**5)


def null_stencil(n):
    """Direct spatial pairings for a null shell, exactly summed, in units of pi."""
    total = Fraction()
    for j in range(-4*n, 4*n+1, 2):
        a = 2*n+2
        value = null_reading(a, j)-2*null_reading(a+2, j)+null_reading(a+4, j)
        sign = 1 if j % 4 == 0 else -1
        total += sign*comb(8*n, 4*n+j)*value
    return float(2*total/(1 << (8*n)))


def edge(mass):
    """Minimize the attenuation as a function of dimensionless momentum."""
    lo, hi = 0., pi/2
    for _ in range(60):
        p = (lo+hi)/2
        if 2*p/hypot(p, mass) < 4*tan((pi/2-p)/2):
            lo = p
        else:
            hi = p
    return p, 2*hypot(p, mass)-8*log(cos((pi/2-p)/2))


def shell(n, mass, rate, step=.005):
    """Positive spectral integral C_n exp(n rate)/pi after transverse integration."""
    def value(p):
        a = hypot(p, mass)
        phase = abs(cos((p-pi/2)/2))
        if not phase:
            return 0.
        # Integrate (E^2-m^2)^2 exp(-s E) for E >= a, separating exp(-s a).
        def tail(s):
            return (p**4/s + 4*a*p*p/s**2 + (12*a*a-4*mass**2)/s**3
                    + 24*a/s**4 + 24/s**5)
        s, t = 2*n+2, exp(-2*a)
        return (exp(n*(rate-2*a+8*log(phase))) * t
                * (tail(s)-2*t*tail(s+2)+t*t*tail(s+4)))
    end = round(24/step)
    return step*fsum(value((i+.5)*step) for i in range(-end, end))


def filtered_ratios():
    p, rate0 = edge(0.)
    check(isclose(p, atan(.75)), "null maximizing momentum")
    check(isclose(exp(-rate0), (.8**4)*exp(-2*p)), "null endpoint")
    for n in (0, 1, 5, 15, 35):
        check(isclose(null_stencil(n)*exp(n*rate0), shell(n, 0., rate0),
                      rel_tol=1e-10), "binomial stencil versus shell integral")
    print("2h time step, h=1, four spatial averages per half and step")
    print(" mass     ratio n=0    ratio n=8    ratio n=64   ratio n=256   endpoint")
    for mass in (0., .5, 1.):
        _, rate = edge(mass)
        limit = exp(-rate)
        ratios = [limit*shell(n+1, mass, rate)/shell(n, mass, rate)
                  for n in (0, 8, 64, 256)]
        check(all(a < b for a, b in zip(ratios, ratios[1:]+[limit])),
              "monotone approach to the endpoint")
        check(limit-ratios[-1] < .01*limit, "late ratio")
        delta = rate-rate0
        check(p*delta+delta**2/4 <= mass**2+1e-12, "gap lower bound")
        print(f" {mass:.1f}", *(f"{v:13.9f}" for v in ratios+[limit]))


def squares():
    """Integrate a mixed shell law against the proposed weighted squares."""
    # The third atom is on the boundary s=2b. Only the wider square sees it.
    atoms = [(0., .2), (.15, 1.), (.4, 3.), (.7, .5)]
    for center in (1., 4.):
        for b in (.2, .5):
            step = .0005
            integral = 0.
            for i in range(round(2*b/step)):
                v = center-b+step*(i+.5)
                for mass2, weight in atoms:
                    t = v+mass2
                    if t < center+b:
                        energy = t**.5
                        tilt = exp(-2*energy)*(1-exp(-2*energy))**2
                        density = pi * v**2.5/energy * tilt
                        multiplier = energy/(pi * v**2.5 * tilt)
                        integral += step*weight*density*multiplier
            target = fsum(max(0., 2*b-s)*weight for s, weight in atoms)
            check(isclose(integral, target, rel_tol=1e-11), "mass reconstruction")
    print("Two square centers and widths: null, interior and boundary atoms pass")


if __name__ == "__main__":
    squares()
    filtered_ratios()
