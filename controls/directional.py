"""Check the expanding-interval test on a periodic Gaussian Markov field."""
from math import asinh, cos, exp, expm1, fsum, hypot, isclose, pi, sin, sinh


def reading(mass, period, steps, depth):
    """h=1, u=2. Return the two exterior coefficients and their separation."""
    k = 2*asinh(mass/(2*steps))
    width = steps*(period//2+2*depth)
    start = steps*(depth+1)
    if not (0 < start < start+2*steps < width < period*steps):
        raise ValueError("the two insertions and both seams must fit")

    def bridge(offset):
        return sinh(k*offset)/sinh(k*width)

    left = bridge(width-start)-bridge(width-start-2*steps)
    right = bridge(start)-bridge(start+2*steps)
    return left, right, width


def compare(mass, period, steps, length):
    """Compute norms both by Green functions and by resolving all frequencies."""
    n = steps*period
    a = 1/steps
    k = 2*asinh(mass*a/2)
    tau = (pi*a/2)**2

    def green(lag):
        j = lag % n
        return a*(exp(-j*k)+exp(-(n-j)*k))/(2*sinh(k)*(1-exp(-n*k)))

    def norm(left, right, width):
        return (left*left+right*right)*green(0)+2*left*right*green(width)

    norms = []
    fractions = []
    for depth in range(length+1):
        left, right, width = reading(mass, period, steps, depth)
        variance = norm(left, right, width)
        modes = []
        shifted = []
        for j in range(n):
            angle = 2*pi*j/n
            weight = a*(left*left+right*right+2*left*right*cos(angle*width))/n
            rate = (a*mass)**2+4*sin(angle/2)**2
            modes.append(weight/rate)
            shifted.append(weight/(rate+tau))
        if not isclose(fsum(modes), variance, rel_tol=2e-12):
            raise ArithmeticError("bridge and Fourier norms")
        if depth:
            # Moving both boundaries out one step must give the projection.
            cross = (left*last_left+right*last_right)*green(steps)
            cross += (left*last_right+right*last_left)*green(width-steps)
            if not isclose(cross, variance, rel_tol=2e-12):
                raise ArithmeticError("nested covariance")
            if 1-variance/norms[-1] < fractions[-1]-1e-12:
                raise ArithmeticError("localized variance lower bound")
        last_left, last_right = left, right
        norms.append(variance)
        fractions.append(fsum(shifted)/variance)
    return 1-norms[1]/norms[0], fractions[0]


def continuum_loss(depth, floor, steps=4096):
    """A positive continuum of independent masses m=m0+y/(2j+2), intensity y^6
    up to a common depth-dependent factor. Each mode has variance 1/(2m).
    """
    dt = 60/steps
    weights = []
    shifted = []
    actual = []
    for i in range(steps):
        y = dt*(i+.5)
        m = floor + y/(2*depth+2)
        weight = y**6 * exp(-y)*expm1(-2*m)**2/m
        weights.append(weight)
        shifted.append(weight*m/hypot(m, pi/2))
        actual.append(weight*(-expm1(-2*m)))
    return fsum(shifted)/fsum(weights), fsum(actual)/fsum(weights)


def main():
    print("Moving seams at h=1. Single mass, sites per step, actual loss, certified")
    for m in (.25, 1.):
        for steps in (4, 16, 64):
            loss, cert = compare(m, 128, steps, 6)
            print(f"{m:5.2f} {steps:5} {loss:15.9f} {cert:15.9f}")
        if not (isclose(loss, -expm1(-2*m), abs_tol=2e-5)
                and isclose(cert, m/hypot(m, pi/2), abs_tol=6e-5)):
            raise ArithmeticError("massive single-mode limit")

    print("Continuous masses, edge, depth, actual loss, certified")
    for floor in (0., .5):
        for depth in (0, 8, 128, 4096):
            cert, loss = continuum_loss(depth, floor)
            if not 0 < cert <= loss < 1:
                raise ArithmeticError("continuous loss ordering")
            print(f"{floor:5.2f} {depth:5} {loss:15.9f} {cert:15.9f}")
        if floor:
            if not isclose(cert, floor/hypot(floor, pi/2), abs_tol=.001):
                raise ArithmeticError("massive edge")
        elif not (isclose(depth*loss, 8, abs_tol=.02)
                  and isclose(depth*cert, 8/pi, abs_tol=.01)):
            raise ArithmeticError("gapless edge")


if __name__ == "__main__":
    main()
