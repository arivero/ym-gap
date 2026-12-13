"""Independent checks for the eight-projection experiment on a biased spin ring."""
from math import acosh, ceil, cosh, exp, fsum, isclose, sinh


N = 8
CONFIGS = range(2**N)


def spin(x, i):
    return 2*((x >> (i % N)) & 1)-1


def equilibrium():
    weights = [exp(fsum(.51*spin(x, i)*spin(x, i+1) + .13*spin(x, i)
                        for i in range(N))) for x in CONFIGS]
    norm = fsum(weights)
    return [w/norm for w in weights]


def dot(law, u, v):
    return fsum(w*x*y for w, x, y in zip(law, u, v, strict=True))


def add(a, x, b, y):
    return [a*u + b*v for u, v in zip(x, y, strict=True)]


def project(law, u, i):
    out = list(u)
    for x in CONFIGS:
        if spin(x, i) == 1:
            continue
        y = x ^ (1 << i)
        out[x] = out[y] = (law[x]*u[x] + law[y]*u[y])/(law[x]+law[y])
    return out


def average(vs):
    return [fsum(xs)/len(vs) for xs in zip(*vs, strict=True)]


def inputs(law):
    raw = [spin(x, 1)-spin(x, 3) for x in CONFIGS]
    g = [0.]*len(law)
    for i in range(4):
        ids = [x for x in CONFIGS if (x & 1)+2*((x >> 4) & 1) == i]
        value = fsum(law[x]*raw[x] for x in ids) / fsum(law[x] for x in ids)
        for x in ids:
            g[x] = value
    scale = dot(law, g, g)**-.5
    return [scale*x for x in g]


def check(law, g, shift, m):
    # First compute the geometric sum directly on scalar functions.
    v, ratio, probability = g, 8/(8+shift), shift/(8+shift)
    ordinary = geom = 0.
    k = 0
    while probability > 1e-16 or k <= ceil(8/shift):
        value = 1 - dot(law, v, g)
        geom += probability * value
        if k == ceil(8/shift):
            ordinary = value
        v = average([project(law, v, i) for i in range(N)])
        probability *= ratio
        k += 1
    assert 0 < geom <= ordinary <= (1 + ceil(8/shift)*shift/8)*geom

    c = 1 + shift/4
    a = acosh(c)
    eps = 1/cosh(m*a)
    weights = [eps*(c-1)*(1 if j == 0 else 2)*sinh((m-j)*a)/sinh(a)
               for j in range(m)] + [eps]
    assert isclose(fsum(weights), 1., abs_tol=1e-13)
    # Use the mean norm for the lifted vectors so Jg = (g,...,g).
    vecs = [g]*N
    prev, now = None, g
    sums = []
    for j in range(1, m+1):
        diagonal = [add(2, project(law, x, i), -1, x) for i, x in enumerate(vecs)]
        common = average(diagonal)
        vecs = [add(2, common, -1, x) for x in diagonal]
        assert isclose(fsum(dot(law, x, x) for x in vecs)/N, 1., abs_tol=1e-12)
        # Recompute the same observation by the scalar recurrence.
        p = average([project(law, now, i) for i in range(N)])
        t = add(2, p, -1, now)
        prev, now = now, (t if j == 1 else add(2, t, -1, prev))
        assert max(abs(x-y) for x, y in zip(average(vecs), now)) < 1e-12
        dist = [add(1, x, -1, g) for x in vecs]
        sums.append(weights[j]*fsum(dot(law, x, x) for x in dist)/(2*N))
    result = fsum(sums)
    assert (1-eps)*geom < result < (1+eps)*geom
    print(f"shift {shift:.2f}  degree {m:3d}  ordinary {ordinary:.8f}  "
          f"geometric {geom:.8f}  recurrence {result:.8f}  relative limit {eps:.6f}")


if __name__ == "__main__":
    law = equilibrium()
    g = inputs(law)
    for shift in (1., .4):
        for degree in (4, 12):
            check(law, g, shift, degree)
