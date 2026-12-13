"""Independent checks for the positive spatial law from moving Wilson readings.

Only analytic test spectra are used. Lengths are in units of the filter step.
"""
from fractions import Fraction
from math import exp, expm1, factorial, fsum, hypot, isclose, pi, sin, sqrt

from infrared import integral


def simpson(f, n=96):
    return fsum((1 if j in (0, n) else 4 if j % 2 else 2)*f(j/n)
                for j in range(n+1))/(3*n)


def compare_angular(t, m, r):
    # The signed correlation uses the original three-dimensional sinc.
    def w(z):
        return 105/8*z*z*(1-z*z)**2

    def tilted(y):
        p = sqrt(y/t*(2*m+y/t))
        return p**5 * expm1(-(m+y/t))**2

    def sinc(x):
        return sin(x)/x if x else 1.0

    def signed(z):
        return integral(lambda y: tilted(y)*sinc(z*r*sqrt(y/t*(2*m+y/t))))

    via_three = 2*pi*exp(-t*m)/t * simpson(lambda z: w(z)*signed(z))

    # Proper time in the seven-dimensional transform. Substitute
    # y=(v^2+x^2)/(4a). No trigonometric quadrature on this side.
    def seven(v, x):
        d = hypot(v, x)
        a = (m*d/2)**2
        value = 2.0 if not m else integral(lambda y: y*y*exp(-a/y) if y else 0)
        return 120*pi*value/d**6

    def filtered(z):
        p = [seven(t+j, z*r) for j in range(3)]
        return 7*z**6*(p[0]-2*p[1]+p[2])

    via_seven = simpson(filtered)
    assert via_seven > 0 and isclose(via_three, via_seven, rel_tol=2e-6)
    return signed(1)/signed(0), via_three/(2*pi*exp(-t*m)*signed(0)/t)


def moments(t, m):
    # Strip the common exp(-tm) before comparing at large t.
    def weighted(y):
        return expm1(-(m+y/t))**2

    raw = integral(weighted)/t
    p2 = integral(lambda y: weighted(y)*y/t*(2*m+y/t))/t
    diff = lambda f: f(t)-2*exp(-m)*f(t+1)+exp(-2*m)*f(t+2)
    assert isclose(diff(lambda v: 1/v), raw, rel_tol=2e-8)
    assert isclose(2*diff(lambda v: (1+v*m)/v**3), p2, rel_tol=2e-8)
    return 2*raw/(t*p2)


def exact_zero_edge(t, continuous):
    # Either a null atom or d sigma(s)=ds down to zero mass.
    def delta(k):
        return factorial(k)*sum(Fraction(c, (t+i)**(k+1))
                                for i, c in enumerate((1, -2, 1)))
    i0, i2 = (delta(2), delta(4)/2) if continuous else (delta(0), delta(2))
    return 2*i0/(t*t*i2)


def main():
    for m in (0, .8):
        for r in (.5, 1.5, 3.):
            signed, positive = compare_angular(2., m, r)
            assert 0 < positive <= 1
            print(f"m={m:3.1f} r={r:3.1f}  signed {signed:.7f}  averaged {positive:.7f}")
    for m in (.25, 1., 4.):
        assert isclose(moments(10**5, m), 1/m, rel_tol=2e-4)
    for continuous, target in ((False, Fraction(1, 6)), (True, Fraction(2, 15))):
        assert abs(exact_zero_edge(10**6, continuous)-target) < Fraction(1, 10**6)
    print("Massive, null atom and continuous zero-edge second moments pass")


if __name__ == "__main__":
    main()
