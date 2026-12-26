"""Signed Fisher-zero groups for the transfer rings of cube-zeros.md.

The first test uses exact rational bounds.  The second evaluates the local
moment formula in the original polynomial coordinate at two precisions.
No interacting Wilson zeros are used.
"""
from fractions import Fraction

from mpmath import mp


def exact_interval(n):
    # The first nonzero circular moment and an absolute bound on the others.
    v = Fraction(609, 641)**(4*n)
    centre = 384*n**3*v
    error = centre*v/(1-v)
    # x - x^2/2 < log(1+x) < x at x = 1/19.
    x = Fraction(1, 19)
    if n == 112:
        assert centre-error > x
    elif n == 114:
        assert centre+error < x-x*x/2
    return centre, error


def roots(n):
    # In z, each of the 4n phases has both square-root preimages.
    for j in range(4*n):
        half = mp.pi*(2*j+1)/(8*n)
        d = mp.sqrt(-mp.j*mp.tan(half))
        yield 1+d
        yield 1-d


def groups(data, c, side, t):
    h = side/mp.sqrt(2)
    if 2*h <= min(abs(c), abs(c-t)):
        yield data, c, h
        return
    parts = {}
    for z, weight in data:
        offset = mp.mpc(1 if z.real > c.real else -1, 1 if z.imag > c.imag else -1)
        parts.setdefault(offset, []).append((z, weight))
    for offset, part in parts.items():
        yield from groups(part, c+offset*side/4, side/2, t)


def evaluate(n, digits, order=68):
    with mp.workdps(digits):
        t = mp.mpf(21)/25
        data = [(z, 16*24*n**3) for z in roots(n)]
        data += [(z, -24*(2*n)**3) for z in roots(2*n)]
        assert len(data) == 24*n and all(abs(z) < 64 for z, _ in data)
        values, errors = [], []
        for group, c, h in groups(data, mp.mpc(0), mp.mpf(128), t):
            moments = [mp.mpc(0) for _ in range(order+1)]
            for z, weight in group:
                w = (z-c)/h
                assert abs(w) <= 1
                term = mp.mpc(weight)
                for j in range(order+1):
                    moments[j] += term
                    term *= w
            a, b = -h/c, -h/(c-t)
            assert max(abs(a), abs(b)) <= mp.mpf('0.5')
            value = moments[0].real*(mp.log(abs(1-t/c))+(t/c).real)
            aj, bj = a, b
            for j in range(1, order+1):
                value += (((aj-bj)/j+(t/c)*aj)*moments[j]).real
                aj *= a
                bj *= b
            values.append(value)
            errors.append(sum(abs(w) for _, w in group)*mp.power(2, -order)
                          *(2/mp.mpf(order+1)+abs(t/c)))
        v = (mp.mpf(609)/641)**(4*n)
        direct = 192*n**3*(2*mp.log1p(v)-mp.log1p(v*v))
        estimate, tail = mp.fsum(values), mp.fsum(errors)
        assert abs(estimate-direct) <= tail
        return len(values), estimate, tail, mp.fsum(map(abs, values))


if __name__ == '__main__':
    for size in (112, 114):
        centre, error = exact_interval(size)
        print(size, "circular estimate and error", float(centre), float(error))
        low, high = (evaluate(size, d) for d in (35, 55))
        assert low[0] == high[0] and abs(low[1]-high[1]) < mp.mpf('1e-20')
        print("groups, estimate, tail, absolute group sum",
              *(mp.nstr(x, 14) for x in high))
