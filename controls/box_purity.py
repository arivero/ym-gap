"""Opposite-slice exchange on a finite Markov ring and the box rate constants.

These controls use a known positive transfer and artificial eigenvalue lists.
They do not assign a purity to the interacting scaling trajectory.
"""
from fractions import Fraction as Q
from itertools import combinations, product
from math import exp, fsum, log, log1p, sqrt

from slices import check, close, mul, powers


def log_bounds(x):
    """Enclose log of a positive rational at or above 1."""
    check(x >= 1, "log range")

    def series(value, n=14):
        z = (value-1)/(value+1)
        low = 2*sum(z**(2*j+1)/(2*j+1) for j in range(n))
        return low, low + 2*z**(2*n+1)/((2*n+1)*(1-z*z))

    count = 0
    while x > 2:
        x /= 2
        count += 1
    return tuple(a+count*b for a, b in zip(series(x), series(Q(2))))


def rate_bounds():
    for w, deficit, rate in ((Q(33, 1250), Q(1, 20), Q(1, 5)),
                             (Q(61, 2000), Q(574, 10000), Q(6, 1000))):
        low, high = log_bounds(1/w)
        _, phi = log_bounds((1+w)**2/(1+w*w))
        deriv = 2*(1-w)/((1+w)*(1+w*w))
        bound = low-3*(phi+w*w*(1+2*high))/(w*deriv)
        check(bound > rate, "enclosed physical rate")
        check(2*w/(1+w)**2 >= deficit, "enclosed deficit allowance")
        print(f"w = {w}, d <= {deficit}, certified rate times T > {rate}")


def short_axis():
    def cost(spectrum, v):
        return 2*log1p(fsum(x**v for x in spectrum))-log1p(
            fsum(x**(2*v) for x in spectrum))

    for xs in ((.025,), (.009, .004, .015), (.001,)*20):
        d = 1-exp(-cost(xs, 1))
        w = d/(1-d+sqrt(1-2*d))
        for v in (1, 1.0001, 1.5, 2, 4):
            phi_v = 2*log1p(w**v)-log1p(w**(2*v))
            check(cost(xs, v) <= phi_v+1e-14, "inverse cost contraction")
            if len(xs) == 1:
                close(cost(xs, v), phi_v, "binary equality")
            dilation = v*log1p(fsum(x*x for x in xs))-log1p(
                fsum(x**(2*v) for x in xs))
            check(dilation <= (v-1)*w*w*(1-2*log(w))+1e-14,
                  "transverse dilation")


def moments(p):
    """Cycle affinities by matrix multiplication and a separate minor sum."""
    root = [[sqrt(x) for x in row] for row in p]
    matrix = mul(root, list(zip(*root)))
    trace = [fsum(row[i] for i, row in enumerate(m)) for m in powers(matrix, 5)]
    close(trace[1], 1, "table normalization")
    minors = (root[i][x]*root[j][y]-root[i][y]*root[j][x]
              for i, j in combinations(range(len(p)), 2)
              for x, y in combinations(range(len(p[0])), 2))
    close(2*fsum(a*a for a in minors), 1-trace[2], "sum of squared minors")
    return trace


def ring(rho, ell=24):
    # The Perron vector is (2,1)/sqrt(5). Use the Haar-counting matrix
    # to form the band probabilities and the Markov kernel in the KL check.
    states = range(2)
    psi = [2/sqrt(5), 1/sqrt(5)]
    step = [[(1-rho)*psi[i]*psi[j]+rho*(i == j) for j in states] for i in states]
    t = 2*ell
    kernels = powers(step, 5*t)
    z = [m[0][0]+m[1][1] for m in kernels]
    center = [[kernels[ell][i][j]**2/z[t] for j in states] for i in states]
    thin = moments(center)
    for k in (2, 3, 5):
        close(thin[k], z[k*t]/z[t]**k, "cycle trace")

    def markov(b, x, y):
        return kernels[b][x][y]/(psi[x]*psi[y])

    def f(b, length):
        return fsum(kernels[b][x][y]*kernels[length-b][y][x]
                    * log(markov(b, x, y))/z[length]
                    for x, y in product(states, repeat=2))

    for r in (1, 3, 6):
        # Integrate the interiors of the bands between the three retained
        # sections. The missing pieces are independent bridges given the three.
        triples = list(product(states, repeat=3))
        arm = kernels[r]
        mid = kernels[ell-2*r]
        band = [[arm[u][x]*arm[x][v]*mid[v][s]*arm[s][y]*arm[y][b]*mid[b][u]/z[t]
                 for s, y, b in triples] for u, x, v in triples]
        thick = moments(band)
        for k in (2, 3, 5):
            length = k*t
            average = 0.
            for x, y, u, v in product(states, repeat=4):
                # Ordered edge of the cycle followed by the two short arms.
                weight = (kernels[length-ell][y][x]*arm[x][u]*mid[u][v]
                          * arm[v][y]/z[length])
                average += weight*log(markov(ell-2*r, u, v)/markov(ell, x, y))
            close(average, f(ell-2*r, length)-f(ell, length), "bridge KL")
            loss = 1-thick[k]/thin[k]
            check(-1e-12 <= loss <= 4*k*average+1e-12,
                  "swapped band affinity")
            check(average <= 4*r/ell*log(z[ell//2])+1e-12, "entropy slope")
    print(f"two-state ring rho = {rho}, H2 = {thin[2]:.9f}, "
          "three band widths and cycles of length 2, 3, 5 pass")


if __name__ == "__main__":
    rate_bounds()
    short_axis()
    for second_eigenvalue in (.75, .91, .99):
        ring(second_eigenvalue)
