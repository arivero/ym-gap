"""Positive depth windows and the moving spatial filter. h = 1, no gauge samples."""
from math import cos, exp, fsum, hypot, isclose, isqrt, log, log1p, pi, sin, sqrt


def check_staircase(n, p):
    """Test (4) with losses only immediately before perfect squares."""
    logb = n * log1p(-p)
    entries = []
    for j in range(n + 1):
        loss = 1 - exp(isqrt(j) ** 2 - isqrt(j + 1) ** 2)
        entries.append((logb - isqrt(j) ** 2, loss))
        if j != n:
            logb += log((n - j) / (j + 1) * p / (1 - p))
    largest = max(a for a, _ in entries)
    soft = [(exp(a - largest), loss) for a, loss in entries]
    weighted = fsum(x * y for x, y in soft) / fsum(x for x, _ in soft)
    plain = fsum(y for _, y in soft) / (n + 1)
    print(f"staircase {n:6d}   uniform {plain:.7f}   weighted {weighted:.7f}")
    return plain, weighted


def coefficients(v):
    """Check individual signed Fourier coefficients by midpoint quadrature."""
    count = 16384
    for k in (0, 1, 2, 9, 44):
        exact = v * ((-1) ** k - exp(-pi * v)) / (pi * (v**2 + k**2))
        approx = fsum(exp(v * (x - pi)) * cos(k * x)
                      for x in ((i + .5) * pi / count for i in range(count))) / count
        assert isclose(exact, approx, abs_tol=2e-9)
        assert exact * (-1) ** k > 0


def filter_test(mass, v, p, n):
    """Use a continuum of phase modes with squared survival exp(-2E) per step."""
    x0 = min(pi, v * mass / sqrt(1 - v**2))
    peak = exp(-2 * (hypot(x0, mass) + v * (pi - x0)))
    # Sum in j first. At each phase the posterior denominator is the
    # binomial generating function, including the spatial attenuation.
    r = p / (1 - p + p * peak)
    terms = []
    count = 262144
    for k in range(count):
        x = (k + .5) * pi / count
        q = exp(-2 * hypot(x, mass))
        weight = exp(n * log1p(r * (q * exp(2 * v * (x - pi)) - peak)))
        terms.append((weight, 1 - q, 2 * sin(x / 2)**2))
    norm = fsum(a for a, _, _ in terms)
    actual = fsum(a * b for a, b, _ in terms) / norm
    spatial = fsum(a * c for a, _, c in terms) / norm
    assert abs(actual - (1 - exp(-2 * hypot(x0, mass)))) < .002
    assert abs(spatial - (1 - cos(x0))) < .002
    print(f"mass {mass:.2f}  v {v:.3f}  phase {x0:.5f}  "
          f"time loss {actual:.7f}  space loss {spatial:.7f}")


if __name__ == "__main__":
    for length in (256, 4096, 65536):
        unweighted, averaged = check_staircase(length, .5)
    assert unweighted < .005 and abs(averaged - (1 - exp(-1))) < .01
    for velocity in (.8, .995):
        coefficients(velocity)
        for edge in (0., .4):
            filter_test(edge, velocity, .999, 500000)
