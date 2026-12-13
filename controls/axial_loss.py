"""Independent checks for the two-reading axial loss test (issue 17).

Only analytic test spectra enter. Lengths are in units of the radius of
the disk supporting the test g(y)=(3/pi)(1-|y|^2)^2, whose transform is
48 J_3(r)/r^3. No Wilson configurations or fitted data are used.
"""
from fractions import Fraction as Q
from math import (acosh, atan, cos, cosh, exp, factorial, fsum, gamma, hypot,
                  isclose, log, pi, sinh, sqrt, tanh)
from random import Random


def k0e(b):
    """exp(b) K_0(b) by the trapezoid rule, exponentially accurate."""
    step = min(1/16, .5/sqrt(b))
    last = acosh(1+45/b)
    n = int(last/step)+1
    return step*(.5+fsum(exp(-b*(cosh(i*step)-1)) for i in range(1, n+1)))


def shell(mu, t, x):
    """Axial kernel of one shell from its cosine transform, k=mu sinh(y)."""
    step = min(1/16, .5/sqrt(mu*t), atan(t/x)/12 if x else 1.)
    last = acosh(1+45/(mu*t))
    n = int(last/step)+1
    total = .5+fsum(exp(-mu*t*(cosh(i*step)-1))*cos(mu*x*sinh(i*step))
                    for i in range(1, n+1))
    return mu/pi*step*total*exp(-mu*t)


def ghat2(r):
    """Squared transform of the compact test, by its power series."""
    z = r*r/4
    term, total = 1/6, 1/6
    for k in range(1, 60):
        term *= -z/(k*(k+3))
        total += term
        if abs(term) < 1e-18:
            break
    return (6*total)**2


def tanh_sinh(f, upper, step=1/8, count=26):
    """Integral over (0, upper) of f(v, upper-v); endpoint powers allowed."""
    total = 0.
    for i in range(-count, count+1):
        u = pi/2*sinh(i*step)
        weight = pi/2*cosh(i*step)/cosh(u)**2
        low = upper/(1+exp(-2*u))
        high = upper/(1+exp(2*u))
        total += weight*f(low, high)
    return total*step*upper/2


def displacement():
    """W(t, x_t) on a shell equals the on-axis value at t+u."""
    for mu, t, u in ((.35, 1., .5), (.9, 2., 1.), (2.1, 1.5, .25), (.2, 40., 3.)):
        x = sqrt(2*u*t+u*u)
        assert isclose(hypot(t, x), t+u, rel_tol=1e-15)
        later = mu/pi*k0e(mu*(t+u))*exp(-mu*(t+u))
        assert isclose(shell(mu, t, x), later, rel_tol=2e-11)
        assert isclose(shell(mu, t, 0), mu/pi*k0e(mu*t)*exp(-mu*t), rel_tol=2e-11)
        # One depth also reads the doubled time, at displacement sqrt(3) t.
        double = mu/pi*k0e(2*mu*t)*exp(-2*mu*t)
        assert isclose(shell(mu, t, sqrt(3)*t), double, rel_tol=2e-10)


def massive(mass, t):
    """exp(mass t) F(t) for one spin-two shell at s=mass^2."""
    last = sqrt((mass+45/t)**2-mass**2)
    n = 600

    def f(r):
        e = hypot(mass, r)
        return r**5*ghat2(r)*e*e*k0e(t*e)*exp(-t*(e-mass))

    h = last/n
    simpson = fsum((1 if i in (0, n) else 4 if i % 2 else 2)*f(i*h)
                   for i in range(n+1))*h/3
    return pi*mass**2*simpson


def zero_edge(alpha, t):
    """t^(12+2 alpha) F(t) for d beta_2 = s^alpha ds on 0<s<1."""
    step = 1/16
    total = 0.
    for i in range(-320, 90):
        m = exp(i*step)
        top = min(1., (t/m)**2)

        def inner(v, rest):
            # rest = top - v; at top=1 it resolves the factor (1-v)^2.
            w = rest+(1-top)
            return v**(alpha+1)*w*w*ghat2(m*sqrt(w)/t)

        total += m**(2*alpha+12)*k0e(m)*exp(-m)*tanh_sinh(inner, top)
    return pi*step*total


def zero_edge_direct(alpha, t, n=400):
    """The same quantity by a midpoint rule in x=sqrt(s) t and r t."""
    top = min(t, 60.)
    hx, hr = top/n, 60./n
    total = 0.
    for i in range(n):
        x = (i+.5)*hx
        for j in range(n):
            r = (j+.5)*hr
            m = hypot(x, r)
            if m < 60:
                total += (x**(2*alpha+3)*r**5*ghat2(r/t)*m*m*k0e(m)*exp(-m))
    return 2*pi*total*hx*hr


def constant(alpha):
    """Limit of t^(12+2 alpha) F(t): pi B(alpha+2, 3) 4^(alpha+5) Gamma(alpha+6)^2."""
    beta = gamma(alpha+2)*2/gamma(alpha+5)
    return pi*beta*4**(alpha+5)*gamma(alpha+6)**2


def edges():
    """The ratio F(t+u)/F(t) increases to exp(-u M); each reading bounds M above."""
    mass, u = .8, 1.
    previous = 0.
    scaled = []
    for t in (2, 4, 8, 16, 32, 64, 128, 256, 512):
        ratio = massive(mass, t+u)/massive(mass, t)*exp(-mass*u)
        assert previous < ratio < exp(-mass*u)
        previous = ratio
        scaled.append((-log(ratio)/u-mass)*(t+u/2))
    # One shell has F ~ t^(-7/2) exp(-M t): K_0 gives 1/2 and r^5 dr gives 3.
    limit = 2*scaled[-1]-scaled[-2]
    assert isclose(limit, 3.5, rel_tol=2e-4)
    print(f"massive shell: t*(effective mass - M) = {scaled[-1]:.5f} at t=512, "
          f"extrapolated {limit:.5f} (limit 7/2)")


def positive_shell():
    """Zero edge: power law 12+2 alpha and a loss that vanishes like 1/t."""
    u = 1.
    for alpha in (-.5, 0., 1.5):
        p = 12+2*alpha
        for t in (64., 256., 1024.):
            scaled = zero_edge(alpha, t)
            later = zero_edge(alpha, t+u)*(t/(t+u))**p
            loss = 1-later/scaled
            assert isclose(loss, 1-(1+u/t)**-p, rel_tol=40/t**2)
            assert isclose(scaled, constant(alpha), rel_tol=60/t**2)
        print(f"alpha={alpha:4.1f}: t^p F -> {scaled/constant(alpha):.7f} of the "
              f"limit at t=1024, t*loss/u={t*loss/u:.4f} (limit {p:g})")
    assert isclose(zero_edge_direct(0., 64.), zero_edge(0., 64.), rel_tol=1e-6)
    # Local finiteness of beta_2 at zero is exactly the on-axis power above ten.
    assert all((12+2*a > 10) == (a > -1) for a in (Q(-3, 2), Q(-1), Q(-9, 10)))


def thin_tail():
    """A gapped plateau followed by the 1/t law of an arbitrarily thin tail."""
    mass, u, eps = 1., 1., 1e-12
    gap = 1-exp(-mass*u)
    c0 = constant(0.)

    def reading(t):
        heavy = massive(mass, t)*exp(-mass*t)
        return heavy+eps*c0/t**12

    losses = [1-reading(t+u)/reading(t) for t in (8., 16., 32., 400., 4000.)]
    assert all(l > gap for l in losses[:3]) and losses[2] < 1.2*gap
    assert losses[3] < .05 and losses[4] < .005
    print("thin tail: losses", " ".join(f"{l:.4f}" for l in losses),
          f"against the gapped limit {gap:.4f}")


def dyadic():
    """Exponents and constants in the on-axis doubling variant."""
    # Wallis: the k integral of (1+k^2)^(-11/2) is 2*(8/9)(6/7)(4/5)(2/3).
    wallis = 2*Q(8, 9)*Q(6, 7)*Q(4, 5)*Q(2, 3)
    assert wallis == Q(256, 315)
    n, h = 4000, 1/100
    numeric = 2*h*(.5+fsum((1+(i*h)**2)**-5.5 for i in range(1, n+1)))
    assert isclose(numeric, float(wallis), rel_tol=1e-12)
    # Time integral: t^9 exp(-tE) over t>t0 is at most 2^10 9! exp(-t0 E/2)/E^10.
    for t0, e in ((.5, .3), (2., 1.), (3., 7.)):
        m = 20000
        top = t0+60/e
        dt = (top-t0)/m
        value = fsum((1 if i in (0, m) else 4 if i % 2 else 2)
                     * (t0+i*dt)**9*exp(-(t0+i*dt)*e) for i in range(m+1))*dt/3
        assert value <= 2**10*factorial(9)*exp(-t0*e/2)/e**10
    # y_j = 2^11 C (1+j) t_j^10 F(t_j) obeys y_{j+1} <= y_j^2 under the comparison.
    for j in range(40):
        step = Q(2**11*(2+j)*2**10*(1+j), (2**11*(1+j))**2)
        assert step == Q(2+j, 2*(1+j)) <= 1
    # A massive shell satisfies the comparison; a zero edge violates it.
    mass = 1.
    quotients = []
    for j in range(2, 8):
        t = 2.**j
        f1 = massive(mass, t)*exp(-mass*t)
        f2 = massive(mass, 2*t)*exp(-2*mass*t)
        quotients.append(f2/(t**10*f1*f1))
    assert all(a > b for a, b in zip(quotients, quotients[1:]))
    growth = [zero_edge(0., 2*t)/(2*t)**12/(t**10*(zero_edge(0., t)/t**12)**2)
              for t in (64., 128., 256.)]
    assert all(isclose(b/a, 4, rel_tol=.02) for a, b in zip(growth, growth[1:]))


def relative_error():
    """Both readings move by at most the same relative predictor error."""
    rng = Random(17)
    worst = 0.
    for _ in range(2000):
        size = rng.randrange(3, 9)
        g = [rng.gauss(0, 1) for _ in range(size)]
        shift = rng.randrange(1, size)
        noise = [rng.gauss(0, 1) for _ in range(size)]
        scale = rng.uniform(0, .3)*sqrt(fsum(x*x for x in g)/fsum(x*x for x in noise))
        cut = [x+scale*y for x, y in zip(g, noise)]

        def root_loss(v):
            moved = v[shift:]+v[:shift]
            return sqrt(fsum((a-b)**2 for a, b in zip(v, moved))
                        / (2*fsum(a*a for a in v)))

        eps = scale*sqrt(fsum(y*y for y in noise)/fsum(x*x for x in g))
        true, seen = root_loss(g), root_loss(cut)
        assert seen <= (true+sqrt(2)*eps)/(1-eps)+1e-12
        assert true >= (1-eps)*seen-sqrt(2)*eps-1e-12
        worst = max(worst, abs(seen-true)/eps if eps else 0.)
    print(f"relative error: largest observed |change of root loss|/eps = {worst:.4f}")


if __name__ == "__main__":
    displacement()
    edges()
    positive_shell()
    thin_tail()
    dyadic()
    relative_error()
    print("Displacement identity, edge, zero-edge shells and doubling exponents pass")
