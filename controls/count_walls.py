"""Rational controls for notes/count-walls.md, using the standard library.

The Wilson constants are checked by inequalities. The small transfer examples
check the algebra separately and do not supply a Wilson pressure.
"""
from fractions import Fraction as F
from itertools import product
from math import comb, factorial


def exp_bounds(x, order):
    """Enclose exp(x) from its positive series and a geometric majorant."""
    assert 0 <= x < order+2
    partial = sum(x**j/factorial(j) for j in range(order+1))
    first = x**(order+1)/factorial(order+1)
    return partial, partial+first/(1-x/(order+2))


def poisson_tail(mean, cap):
    assert mean < cap+2
    lower, _ = exp_bounds(mean, 2*cap+16)
    return mean**(cap+1)/factorial(cap+1)/(1-mean/(cap+2))/lower


def boundary(n, beta, c):
    """Prove the claimed single-link and full-slice bounds."""
    assert n >= 4 and n % 2 == 0 and 0 < beta <= F(1, 4)
    _, exp_up = exp_bounds(6*beta, 18)
    multiplier = (1+(exp_up-1)/6)/(1+(F(1, 2)-beta/6)*2*beta**2)
    assert beta**2*multiplier < 24*c*c and 18*c < 1

    # Work with cosh(theta) directly. No logarithms or floating-point
    # hyperbolic functions enter the inequalities.
    a = 6*c/(1-6*c)
    x = (1-12*c-4*c*a)/(2*c*(1+2*a))
    assert x > 1
    cosh = [F(1), x]
    for _ in range(2, n//2+1):
        cosh.append(2*x*cosh[-1]-cosh[-2])
    s = [cosh[abs(j-n//2)]/cosh[-1] for j in range(n+1)]
    t = [a*(s[j]+s[j+1]) for j in range(n)]
    assert s[0] == s[-1] == 1
    for j in range(1, n):
        assert s[j] == c*(12*s[j]+s[j-1]+s[j+1]+2*t[j-1]+2*t[j])
    for j in range(n):
        assert t[j] == 6*c*(s[j]+s[j+1]+t[j])
    return (2*(2*n)**3+1)*(3*beta*s[n//2]/c)**2/16


def truncation(n, beta, k, degree):
    wall = 3*(2*n)**3
    bulk = 6*n*(2*n)**3-2*wall
    return 4*wall*poisson_tail(11*beta/2, k), 2*bulk*poisson_tail(3*beta/2, degree)


def wilson():
    rows = [
        # n, beta ceiling, TV ceiling, count cap, bulk degree, deficit and tail bounds
        (28, F(11, 50), F(531, 10000), 14, 10, F(1587, 100000), F(15, 10**6)),
        (48, F(9, 40), F(546, 10000), 14, 11, F(2131, 100000), F(65, 10**6)),
        (236, F(57, 250), F(555, 10000), 16, 13, F(471, 10000), F(52, 10**6)),
    ]
    for n, beta, c, k, degree, goal, allowance in rows:
        defect = boundary(n, beta, c)
        seam, bulk = truncation(n, beta, k, degree)
        tail = seam+bulk
        assert defect < goal and tail < allowance
        # Both the true and truncated tables meet the criterion, even
        # after charging the truncation allowance once in each direction.
        assert goal+2*allowance < F(1, 20)
        print(n, 'beta <=', beta, 'cap', k, 'd <=', float(defect),
              'seam, bulk <=', float(seam), float(bulk), 'labels per bond', comb(k+27, 27))
    n = 16
    tail = sum(truncation(n, F(129, 20), 78, 38))
    assert tail < F(93, 10**6)
    print(n, 'beta = 6.45, cap 78, degree 38, truncation only <=', float(tail))


def frame():
    """Basis E_ij and omega E_ij tests over the real matrix space."""
    roots = (F(1), F(-1, 2), F(-1, 2))

    def inner(g, v):
        a, b, k = g  # omega^k shift^a clock^b
        i, j, m = v
        return roots[(m-k-b*j) % 3] if i == (j+a) % 3 else F(0)

    vectors = list(product(range(3), range(3), range(2)))
    frames = list(product(range(3), repeat=3))
    columns = {v: [1+F(2, 3)*inner(g, v) for g in frames] for v in vectors}
    for v, w in product(vectors, repeat=2):
        expected = roots[(w[2]-v[2]) % 3] if v[:2] == w[:2] else F(0)
        assert sum(columns[v]) == 27
        assert sum(x*y for x, y in zip(columns[v], columns[w])) == 27+2*expected


def transpose(a):
    return list(zip(*a))


def mul(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in transpose(b)] for row in a]


def power(a, n):
    b = a
    for _ in range(n-1):
        b = mul(b, a)
    return b


def trace(a):
    return sum(row[i] for i, row in enumerate(a))


def exchange(v, k):
    """Explicit orbit sum with a possibly rectangular positive table root."""
    length = 2*k
    edges = [v, transpose(v)]*k
    states = [range(len(m)) for m in edges]
    paths = {}
    for path in product(*states):
        weight = 1
        for j, mat in enumerate(edges):
            weight *= mat[path[j]][path[(j+1) % length]]
        paths[path] = weight
    z = sum(paths.values())
    a = power(mul(v, transpose(v)), k)
    assert z == trace(a)
    d = 1-F(trace(mul(a, a)), z*z)
    signed = local = F(0)
    for x, y in product(paths, repeat=2):
        bias = F(1)
        weight = paths[x]*paths[y]
        for j, mat in enumerate(edges):
            i = (j+1) % length
            r = mat[x[j]][x[i]]*mat[y[j]][y[i]]
            s = mat[x[j]][y[i]]*mat[y[j]][x[i]]
            t = F(r-s, r+s)
            bias *= t
            p = abs(t)**length
            local += weight*2*p/(1+p)
        signed += weight*2*bias/(1+bias)
    assert signed/(z*z) == d
    assert (local/(z*z*length) == d) if k == 1 else (local/(z*z*length) >= d)
    print('k', k, 'd', float(d), 'local upper', float(local/(z*z*length)))


def controls():
    v = [[2, 3, 5], [7, 11, 19]]
    t = mul(v, transpose(v))
    g = mul(transpose(v), v)
    for k in (1, 2):
        assert trace(power(t, k)) == trace(power(g, k))
        exchange(v, k)
    # A positive 3-state example with both signs of the cycle product.
    exchange([[5, 2, 1], [2, 6, 3], [1, 3, 4]], 2)


if __name__ == '__main__':
    frame()
    wilson()
    controls()
