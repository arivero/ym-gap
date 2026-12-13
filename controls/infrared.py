"""Threshold and spatial-spread tests for conserved stresses, no gauge ensemble."""
from math import exp, expm1, factorial, fsum, isclose, log2, pi, sin, sqrt


def integral(f, steps=800):
    """Simpson in x=sqrt(y), y the dimensionless excess energy. Include e^-y."""
    dx = 9 / steps
    terms = []
    for i in range(steps + 1):
        x = i * dx
        weight = 1 if i in (0, steps) else (4 if i % 2 else 2)
        terms.append(2*x*weight*exp(-x*x)*f(x*x))
    return dx/3 * fsum(terms)


def massive_pair(t):
    """e^(2t) C(t) for the improved free pair at mass one."""
    moment = [integral(lambda y: y**n * sqrt(y*(2+y/t))) for n in range(5)]
    pair = 2*moment[0]*moment[4] - 8*moment[1]*moment[3] + 6*moment[2]**2
    return pair / (8*(4*pi*pi)**2 * t**7)


def difference(f, t, mass):
    """e^(mass*t) times the second forward difference, in unit time steps."""
    return f(t)-2*exp(-mass)*f(t+1)+exp(-2*mass)*f(t+2)


def gap_controls():
    # Canonical massless stress plus the linear improvement of strength one.
    A, B = 30/pi**2, 1.5/pi**4
    null = lambda t: A/t**6+B/t**8
    print("Dyadic controls: t, null exponent, massive pair exponent")
    for t in (16, 128, 1024, 8192):
        if null(2*t) > t**6 * null(t)**2/(64*A):
            raise ArithmeticError("critical dyadic bound")
        # Compare ratios at t and 2t. All exponential factors cancel.
        def slope(f):
            return log2(f(4*t)*f(t)**2 / f(2*t)**3)
        print(f"{t:6}  {slope(null):.6f}  {slope(massive_pair):.6f}")
    if not isclose(t**8*difference(null, t, 0), 42*A, rel_tol=.002):
        raise ArithmeticError("null filtered power")
    pair_limit = 45/(256*pi**3)
    if not isclose(t**7 * massive_pair(t), pair_limit, rel_tol=.001):
        raise ArithmeticError("massive pair threshold")
    if not isclose(t**7*difference(massive_pair, t, 2),
                   (1-exp(-2))**2*pair_limit, rel_tol=.002):
        raise ArithmeticError("massive pair filtered power")


def shell(t, mass, theta=.5):
    """One invariant shell, filtered by a unit time increment."""
    def radial(y):
        return y*(2*mass+y/t)  # t |p|^2
    def weight(y):
        return radial(y)**2.5 * expm1(-mass-y/t)**2
    norm = integral(weight)
    def mean(f):
        return integral(lambda y: weight(y)*f(radial(y))) / norm
    def sinc(x):
        return sin(x)/x if x else 1.
    # Angular average over the unit sphere, displacement sqrt(t).
    shift = mean(lambda z: sinc(sqrt(z)))
    # One physical grid step h=1/2 instead of a growing displacement.
    fixed = mean(lambda z: t*(1-sinc(.5*sqrt(z/t))))
    loss = mean(lambda z: -expm1(-theta*z))
    # h=1/2 for u=1. The grid walk loss lies between loss-error and loss.
    error = theta*.5**2*mean(lambda z: z*z)/(12*t)
    return mean(lambda z: z), shift, fixed, loss, error


def spatial_controls():
    print("mass, t, mean t|p|^2, shifted ratio, t*fixed loss, heat loss, grid error bound")
    for mass in (0, 1):
        for t in (16, 128, 1024, 32768):
            mean, shift, fixed, loss, error = shell(t, mass)
            print(f"{mass} {t:6} {mean:.7f} {shift:.7f} {fixed:.7f} {loss:.7f} {error:.7f}")
        if not (abs(mean-7*mass) < .003
                and abs(shift-exp(-mass/2)*(1-2*mass/3+mass**2/15)) < .001
                and abs(fixed-7*mass/24) < .0001
                and abs(loss - (1-(1+mass)**-3.5)) + error < .002):
            raise ArithmeticError("spatial scaling limit")


def volume(t, mass):
    """Continuous integral of the squared profile by momentum Parseval."""
    b = mass*t

    def q(z):
        return sqrt(z*(z+2*b)/(1+b))

    def factor(z):
        return expm1(-(mass+z/t))/expm1(-(mass+1/t))

    def square(z):
        if z == 0:
            return 0
        return exp(-z)*q(z)**9 * (1+b)/(z+b)*factor(z)**4

    norm = 4*pi*integral(lambda z: q(z)**5*factor(z)**2)
    return (2*pi*t/sqrt(1+b))**3 * 4*pi*integral(square)/norm**2


def volume_controls():
    constant = 21*pi**1.5/80
    position = 2*pi*integral(lambda y: sqrt(y)*(1-2*y/3+y*y/15)**2)
    assert isclose(position, constant, rel_tol=1e-12)
    t = 10**6
    for mass in (0.25, 1, 4):
        ratio = (mass/t)**1.5*volume(t, mass)
        assert isclose(ratio, constant, rel_tol=5e-5)
    null = 2*pi*pi*factorial(12)/(2**13*factorial(7)**2)
    assert isclose(volume(t, 0)/t**3, null, rel_tol=1e-5)
    print(f"Spatial volume coefficient {constant:.8f} in position and momentum")


if __name__ == "__main__":
    gap_controls()
    spatial_controls()
    volume_controls()
