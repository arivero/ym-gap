"""Conditional variance and interface tests for a massive Gaussian ring."""
from math import asinh, cosh, exp, isclose, sinh, tanh


def gap(sites, width, mass=1., cell=1.):
    """Use a stable equivalent of (40) with unit covering rate."""
    k = 2 * asinh(mass * cell / (2 * sites))
    if width == 1:
        return 2 * sinh(sites*k/2) * sinh(k/2) / cosh((sites+1)*k/2)
    if width == 2:
        return 1 - (cosh((sites-.5)*k) + cosh(k/2)) / (2*cosh((sites+.5)*k))
    raise ValueError("use one or two cells")


def check_lower_bound(size, width):
    """A linear interior observable v=b.x and constant tangent h.

    With the exterior fixed, the law has precision K and mean mu. The
    weighted divergence is h.K(x-mu). Thus <v,g>=b.h and ||g||^2=h.K.h.
    Independently compute Var(v | exterior) from the Dirichlet Green kernel.
    """
    a = 1 / size
    k = 2 * asinh(a / 2)
    n = size * width
    b = [0.] * n
    b[size - 1] = 1.
    if width == 2:
        b[size] = 1.
    # In the disjoint case only one of the two seam sites is internal.
    def green(i, j):
        return (a * sinh(min(i, j)*k) * sinh((n+1-max(i, j))*k)
                / (sinh(k) * sinh((n+1)*k)))
    variance = sum(b[i-1] * b[j-1] * green(i, j)
                   for i in range(1, n+1) if b[i-1]
                   for j in range(1, n+1) if b[j-1])
    # Solve K h = b by tridiagonal elimination, without the Green kernel.
    diag = [2 + a*a] * n
    h = [a*x for x in b]
    for i in range(1, n):
        h[i] += h[i-1] / diag[i-1]
        diag[i] -= 1 / diag[i-1]
    h[-1] /= diag[-1]
    for i in reversed(range(n-1)):
        h[i] = (h[i] + h[i+1]) / diag[i]

    def lower(trial):
        linear = sum(x*y for x, y in zip(b, trial))
        padded = [0.] + trial + [0.]
        cost = sum((x-y)**2 / a for x, y in zip(padded, padded[1:]))
        return 2*linear - cost - a*sum(x*x for x in trial)

    # A poor test can give a strict lower bound. The exact solution saturates it.
    if not isclose(lower(h), variance, rel_tol=1e-10):
        raise ArithmeticError("variational equality")
    if not isclose(lower([x / 2 for x in h]), .75 * variance, rel_tol=1e-10):
        raise ArithmeticError("variational loss")
    return variance


def main():
    print("M   disjoint gap   overlap gap   seam variance (one side / both sites)")
    for size in (4, 16, 64, 256, 1024):
        left = check_lower_bound(size, 1)
        both = check_lower_bound(size, 2)
        if left > 1 / size:
            raise ArithmeticError("interface bound")
        print(f"{size:4}  {gap(size, 1):.7f}     {gap(size, 2):.7f}"
              f"         {left:.7f} / {both:.7f}")
    # At the centre of a length-two bridge the variance tends to tanh(1)/2.
    if not isclose(both, 2 * tanh(1.), abs_tol=.002):
        raise ArithmeticError("overlapping seam variance")
    expected = .5 - 1 / (exp(1) + exp(-1))
    if gap(size, 1) >= .001 or abs(gap(size, 2) - expected) >= .001:
        raise ArithmeticError("auxiliary rates")
    print(f"Limiting overlapping gap at mass times cell side one: {expected:.8f}")


if __name__ == "__main__":
    main()
