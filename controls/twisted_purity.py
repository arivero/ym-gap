"""Flux-resolved cycle affinities and orbit tests on finite positive tables."""
from fractions import Fraction as Q
from itertools import product
from math import fsum, log, sqrt

from slices import check, close, mul, powers


def gram(p):
    amplitude = [[sqrt(x) for x in row] for row in p]
    return mul(list(zip(*amplitude)), amplitude)


def ring(rho):
    """Three states permuted by a twist. Include an almost vanishing trace."""
    ell, r = 12, 2
    t = 2*ell
    states = range(3)
    step = [[(i == j)*rho+(1-rho)/3 for j in states] for i in states]
    kernel = powers(step, 3*t)
    z = 1+2*rho**t
    p = [[x*x/z for x in row] for row in kernel[ell]]
    thin = powers(gram(p), 3)
    triples = list(product(states, repeat=3))
    index = {x: j for j, x in enumerate(triples)}
    arm, gap = kernel[r], kernel[ell-2*r]
    band = [[arm[u][x]*arm[x][v]*gap[v][a]*arm[a][y]*arm[y][b]*gap[b][u]/z
             for a, y, b in triples] for u, x, v in triples]
    thick = powers(gram(band), 3)
    for k in (1, 2, 3):
        length = k*t
        moments = []
        for twist in states:
            def move(i):
                return (i+twist) % 3

            twist_z = fsum(kernel[length][i][move(i)] for i in states)
            affinity = fsum(thin[k][i][move(i)] for i in states)
            wide = fsum(thick[k][i][index[tuple(map(move, x))]]
                        for i, x in enumerate(triples))
            close(affinity, twist_z/z**k, "twisted affinity")

            def entropy(time):
                return fsum(kernel[time][x][y]*kernel[length-time][y][move(x)]
                            * log(3*kernel[time][x][y])/twist_z
                            for x, y in product(states, repeat=2))

            delta = entropy(ell-2*r)-entropy(ell)
            check(-1e-12 <= affinity-wide <= affinity*4*k*delta+1e-12,
                  "twisted arms")
            check(delta <= 4*r/ell*log((1+2*rho**(ell//2))/twist_z)+1e-12,
                  "twisted entropy slope")
            moments.append(affinity)
        neutral = fsum(moments)/3
        close(neutral, 1/z**k, "neutral projected moment")
        close(moments[0]-neutral, 2*rho**length/z**k, "charged pair of moments")
    print(f"rho={rho:g}, H(1,twist)={(1-rho**t)/z:.9f}, "
          "twisted cycles and sector sums pass")


def orbits(correlation, contrast):
    """Two orbits, each of size 27. Squaring the amplitude changes its average."""
    group = list(product(range(3), repeat=3))
    labels = list(product(range(2), group))
    index = {x: j for j, x in enumerate(labels)}
    orbit = [[(1+(-1)**(x+y)*correlation)/4 for y in range(2)] for x in range(2)]

    def probability(x, g, y, h):
        q = contrast if x == y else contrast/3
        wave = sum(a == b for a, b in zip(g, h))-1
        return orbit[x][y]*(1+q*wave)**2/(27**2*(1+2*q*q/3))

    p = [[probability(x, g, y, h) for y, h in labels] for x, g in labels]
    matrix = gram(p)
    close(fsum(row[i] for i, row in enumerate(matrix)), 1, "full table trace")

    def affinity(z):
        return fsum(matrix[i][index[x, tuple((a+b) % 3 for a, b in zip(g, z))]]
                    for i, (x, g) in enumerate(labels))

    alpha = 1-fsum(affinity(g) for g in group)/27
    loss = 1-affinity((1, 0, 0))
    check(alpha <= 2*loss+1e-12, "single twist to charged probability")
    d0 = 1-fsum(e*e for row in gram(orbit) for e in row)
    r = (1-sqrt(1-2*d0))/2
    bound = alpha+(sqrt(.7*alpha)+sqrt(r))**2
    deficit = 1-fsum(e*e for row in matrix for e in row)
    check(deficit <= 2*bound+1e-12, "orbit approximation")
    if loss <= .003 and d0 <= .01:
        check(deficit < .0492, "one-box margin")
    print(f"orbit deficit {d0:.6f}, one twist loss {loss:.6f}, "
          f"full deficit {deficit:.6f}")


def rational_margin():
    r, alpha = Q(1, 198), Q(6, 1000)
    check(2*r*(1-r) >= Q(1, 100), "orbit residual bound")
    x, y = Q(711, 10000), Q(65, 1000)
    check(x*x > r and y*y > Q(7, 10)*alpha, "square root bounds")
    check(2*(alpha+(x+y)**2) < Q(492, 10000) < Q(1, 20), "slack")


if __name__ == "__main__":
    rational_margin()
    for value in (.65, .95, .99999):
        ring(value)
    for c, a in ((.1, .05), (.125, .1), (.6, .9)):
        orbits(c, a)
