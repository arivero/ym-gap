"""A pinned Green function and a nonlinear periodic control of the seam residual."""

from collections import defaultdict
from math import acosh, asinh, fsum, hypot, isclose, pi, sinh, tanh


def shifted_kernel(d, m, s):
    """Solve (2+m²+s)u_i - u_{i-1}-u_{i+1} = delta_i, with walls at +/-d."""
    a = [2 + m*m + s] * (2*d - 1)
    f = [float(i == d-1) for i in range(len(a))]
    for i in range(1, len(a)):
        f[i] += f[i-1] / a[i-1]
        a[i] -= 1 / a[i-1]
    f[-1] /= a[-1]
    for i in range(len(a)-2, -1, -1):
        f[i] = (f[i] + f[i+1]) / a[i]
    return f[d-1]


def strip_test():
    for d in (1, 5, 16, 64):
        for am in (0., .05, .6):
            shift = (pi / (2*d))**2
            alpha = acosh(1 + shift/2)
            k = 2 * asinh(hypot(am, shift**.5)/2)
            pinned = shifted_kernel(d, am, shift)
            assert isclose(pinned, tanh(d*k)/(2*sinh(k)), rel_tol=2e-12)
            for period in (2*d, 4*d, 16*d):
                ring = 1 / (tanh(period*k/2) * 2*sinh(k))
                assert pinned/ring + 1e-12 >= tanh(alpha*d)**2
                if period == 2*d and am == 0:
                    assert isclose(pinned/ring, tanh(alpha*d)**2, rel_tol=2e-12)
    print("Pinned recurrence, finite strip inequality and limiting equality pass.")


def solve(rhs, c, shift, full, nmax=15):
    """Fourier solve by diagonal iteration. Retain the full exterior residual."""
    def scatter(f):
        diagonal, offdiag = {}, defaultdict(complex)
        for key, value in f.items():
            q = 1 - sum(key) if full else 0
            diagonal[key] = shift + q*q + sum(n*n for n in key)
            for i, n in enumerate(key):
                for sign in (-1, 1):
                    other = key[:i] + (n + sign,) + key[i+1:]
                    offdiag[other] += sign * c * (n - q) * value / 2
        return diagonal, offdiag

    u = {}
    for _ in range(220):
        diag, off = scatter(u)
        keys = set(rhs) | set(off) | set(u)
        res = {k: rhs.get(k, 0) - off[k] - diag.get(k, 0)*u.get(k, 0)
               for k in keys}
        error = fsum(map(abs, res.values()))
        if error < 1e-13:
            return u, error
        for key, value in res.items():
            if abs(value) > 1e-18 and max(map(abs, key)) <= nmax:
                q = 1 - sum(key) if full else 0
                u[key] = u.get(key, 0) + value/(shift + q*q + sum(n*n for n in key))
    raise ArithmeticError(f"Fourier residual {error}")


def compact_test(c=.65, shift=.8):
    # x is uniform and v_i=y_i-x are independent with weight exp(c cos(v_i)).
    # Compute I_n(c)/I_0(c) using the positive power series.
    def bessel(n):
        seed = 1.
        for j in range(1, n+1):
            seed *= c/(2*j)
        total = seed
        for j in range(1, 32):
            seed *= c**2/(4*j*(n+j))
            total += seed
        return total

    moments = [bessel(n)/bessel(0) for n in range(40)]

    def inner(f, g):
        return sum(a.conjugate()*b*moments[abs(k-l)]
                   for (k,), a in f.items() for (l,), b in g.items()).real

    score = {(1,): -.5j*c, (-1,): .5j*c}
    unit = {(0,): 1.}
    response, error1 = solve(score, c, shift, False)
    derivative = {(n,): 1j*n*x for (n,), x in response.items()}
    cost = inner(score, response)
    assert isclose(cost, inner(derivative, derivative) +
                   shift*inner(response, response), abs_tol=1e-12)
    assert isclose(cost, inner(unit, derivative), abs_tol=1e-12)
    metric = 1 + 2*cost
    lower = 1/(1 + shift*metric)
    bare = 1/(1 + shift + 2*inner(score, score))
    residual = 2 * shift * lower**2 * (inner(response, response)
               + inner(derivative, derivative) - cost**2)
    u, error2 = solve({(0, 0): 1.}, c, shift, True)
    avg = sum(x*moments[abs(i)]*moments[abs(j)] for (i, j), x in u.items())
    truth = 1 - shift * avg.real
    assert abs(avg.imag) < 1e-12
    assert bare < lower < truth < lower + residual
    print(f"two conditional circles: bare {bare:.9f}  extended {lower:.9f}  "
          f"full {truth:.9f}  upper {lower+residual:.9f}")
    print(f"Fourier residual bounds {error1:.2e} and {error2:.2e}")


if __name__ == "__main__":
    strip_test()
    compact_test()
