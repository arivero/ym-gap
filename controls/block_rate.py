"""Finite checks for the exact block geometry and the strip integral."""
from itertools import product
from math import asinh, atan, cosh, fsum, isclose, pi, sin, sinh, sqrt


def check(ok, message):
    if not ok:
        raise ArithmeticError(message)


def time_counts():
    """Enumerate possible anchor differences using one common plaquette."""
    zero = (0, 0, 0, 0)
    axes = [tuple(int(i == j) for j in range(4)) for i in range(4)]
    offsets = set()
    for i, j in product(range(4), repeat=2):
        if i >= j:
            continue
        # The three starting sites project to cells 0, 0 or e_i, 0 or e_j.
        for cross_i, cross_j in product((False, True), repeat=2):
            cells = (zero, axes[i] if cross_i else zero, axes[j] if cross_j else zero)
            for x, y in product(cells, repeat=2):
                for v in product((-1, 0, 1), repeat=4):
                    offsets.add(tuple(x[k]-y[k]+v[k] for k in range(4)))
    return tuple(sum(abs(z[3]) == distance for z in offsets) for distance in (2, 1))


def inverse_cost(z):
    """Solve 216 t^2 + 630 t = 16 z for t = cosh(alpha/2)-1."""
    t = 32*z/(630+sqrt(630**2+13824*z))
    return 4*asinh(sqrt(t/2))


def strip_y(lam, b, steps=4096):
    """Original integral on 0 < y < 24 with both signs combined."""
    dy = 24/steps
    s2 = 1+b*b

    def term(y):
        arg = b*b + s2*sinh(y)**2
        return inverse_cost(lam*arg)/arg

    return 2*b*dy/pi * fsum(term((i+.5)*dy) for i in range(steps))


def strip_angle(lam, b, steps=512):
    """Independent form with tanh(y)=b tan(t), t=atan(1/b)*(1-v^4)."""
    angle = atan(1/b)

    def term(v):
        # Factored denominator avoids cancellation near the singular endpoint.
        tail = angle*v**4
        den = (1+b*b)*sin(tail)*sin(2*angle-tail)
        return v**3 * inverse_cost(lam*b*b/den)

    return 8*angle/(pi*steps) * fsum(term((i+.5)/steps) for i in range(steps))


def main():
    full, half = time_counts()
    check((full, half) == (108, 198), "block time multiplicities")
    J = (full+half/4)/16
    check(J == 315/32, "quadratic cost")
    print("Block strip rate, exponents per two-cell distance")
    print("    lambda      old shift    sample strip    b value    strip/sqrt(2 lambda/J)")
    for lam in (1e-8, 1e-4, .1, 1., 16., 128.):
        alpha = inverse_cost(lam)
        direct = (full*(cosh(alpha)-1)+half*(cosh(alpha/2)-1))/16
        check(isclose(direct, lam, rel_tol=1e-12, abs_tol=4e-15), "inverse cost")
        old = asinh(sqrt(lam/(2*J)))
        check(strip_y(lam, 1.) > alpha/2 >= old, "strict gain at s=sqrt(2)")
        # Select a sample, without claiming the search maximizes the integral.
        grid = (2**(j/8) for j in range(-32, 81))
        b = max(grid, key=lambda x: strip_angle(lam, x))
        rate = strip_y(lam, b)
        check(isclose(rate, strip_angle(lam, b, 8192), rel_tol=2e-7),
              "strip quadratures disagree")
        ratio = rate/sqrt(2*lam/J)
        check(old < rate and ratio <= 1+1e-10, "rate bracket")
        if lam == 1e-8:
            check(ratio > .995, "small-threshold comparison")
        print(f"{lam:10g}    {old:11.7f}    {rate:11.7f}  {b:9.4f}    {ratio:.7f}")


if __name__ == "__main__":
    main()
