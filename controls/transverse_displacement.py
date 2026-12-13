"""Algebra and positive-axis integral checks for the planar stress measurement.

No Wilson configurations or fitted spectral data enter these controls.
"""
from fractions import Fraction as Q
from itertools import product
from math import acosh, cos, cosh, exp, fsum, hypot, pi, sinh

from slices import check, close


def tensor_check():
    """Contract the spatial block of both projectors in exact arithmetic."""
    axes = range(3)
    for x, y, z, s in product(range(-2, 3), range(-2, 3), (0, 3), (0, 1, 7)):
        p = x, y, z
        r2 = x*x + y*y
        block = [[p[i]*p[j]+s*(i == j) for j in axes] for i in axes]
        w = [[-x*y, Q(x*x-y*y, 2), 0], [Q(x*x-y*y, 2), x*y, 0], [0, 0, 0]]
        scalar = spin = Q(0)
        for i, j, a, b in product(axes, repeat=4):
            factors = w[i][j]*w[a][b]
            tr = block[i][j]*block[a][b]
            sym = block[i][a]*block[j][b] + block[i][b]*block[j][a]
            scalar += factors*tr
            spin += factors*(Q(sym, 2)-Q(tr, 3))
        check(scalar == 0, "longitudinal part")
        check(2*spin == s*(s+r2)*r2**2, "planar symbol")
    # Change variables v=1/(1+z) in the dimensionless radial integral.
    check(sum(Q((-1)**i*c, i+1) for i, c in enumerate((1, 2, 1))) == Q(1, 3),
          "radial factor (using v=1/(1+z))")


def simpson(function, end, steps):
    return end/(3*steps)*fsum(
        (1 if i in (0, steps) else 4 if i % 2 else 2)*function(end*i/steps)
        for i in range(steps+1))


def axial(mu, t, x):
    # Positive proper-time expression with a=hypot(t,x)*exp(y)/(2*mu).
    b = mu*hypot(t, x)
    return mu/pi*simpson(lambda y: exp(-b*cosh(y)), acosh(1+52/b), 144)


def check_shell(mu, t):
    for x in (0, .3, 1.75, 4):
        # Direct inverse Fourier transform using k=mu*sinh(y).
        bound = acosh(1+52/(t*mu))
        wave = mu/pi*simpson(
            lambda y: exp(-mu*t*cosh(y))*cos(mu*x*sinh(y)), bound, 2048)
        close(wave, axial(mu, t, x), "positive kernel")
        check(axial(mu, t, x) > 0, "strict axial sign")

    # Real-axis integrals with x=t*sinh(z), computed independently of k=0.
    end = acosh(1+52/(mu*t))

    def integral(f):
        return 2*t*simpson(lambda z: cosh(z)*axial(mu, t, t*sinh(z))
                           * f(t*sinh(z)), end, 256)

    mass = integral(lambda x: 1)
    moment = integral(lambda x: x*x)
    close(mass, exp(-mu*t), "axial susceptibility")
    close(moment/mass, t/mu+1/mu**2, "axial moment")
    freq = 1.1
    energy = hypot(mu, freq)
    close(integral(lambda x: cos(freq*x)), mu/energy*exp(-t*energy),
          "frequency transform")
    print(f"mu={mu:.2f} t={t:.2f}  normalized moment per length {moment/(t*mass):.8f}")


def mixtures():
    for t in (1, 4, 17, 100):
        spec = ((.75, .2), (1.2, .7), (4., .1))
        chi = fsum(a*exp(-t*m) for m, a in spec)
        moment = fsum(a*(t/m+1/m**2)*exp(-t*m) for m, a in spec)
        loss = fsum(a*exp(-t*m)*(1-exp(-m)) for m, a in spec)/chi
        check(loss >= 1/(1+moment/(t*chi)), "one-step loss comparison")
    # For d lambda=mu^10 dmu, the susceptibility is 10!/t^11.
    # Integrating v*chi(v) from t to infinity gives t^2/9 times chi(t).
    check(Q(1, 10)+Q(1, 10*9) == Q(1, 9), "zero-edge inverse moments")


if __name__ == "__main__":
    tensor_check()
    for shell, length in ((.35, 1.), (.9, 2.), (2.1, 1.5)):
        check_shell(shell, length)
    mixtures()
    print("Planar tensor, shell integrals and loss comparisons pass")
