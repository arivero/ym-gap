"""Conditional information and the unequal-arc inequality on a finite ring."""
from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import comb, fsum, log

from slices import check, close, powers


def entropy(prob, columns):
    counts = defaultdict(float)
    for indices, mass in prob.items():
        counts[tuple(indices[c] for c in columns)] += mass
    return -fsum(v*log(v) for v in counts.values() if v)


def information(prob, x, y, given):
    return (entropy(prob, given + x) + entropy(prob, given + y)
            - entropy(prob, given) - entropy(prob, given + x + y))


def ring():
    # Symmetric positive transfer with Perron value one and a slow direction.
    t = [[.95, .04, .01], [.04, .94, .02], [.01, .02, .97]]
    states = range(3)
    r, s = 40, 2
    p = powers(t, r)

    def partition(length):
        return fsum(p[length][j][j] for j in states)

    z = partition(r)

    def joint(*times):
        # Allows coincident times so increments include the first step.
        gaps = [b-a for a, b in zip(times, times[1:]+(r+times[0],))]
        prob = {}
        for indices in product(states, repeat=len(times)):
            mass = 1/z
            for i, gap in enumerate(gaps):
                mass *= p[gap][indices[i]][indices[(i+1) % len(times)]]
            if mass:
                prob[indices] = mass
        close(fsum(prob.values()), 1, "ring probability")
        return prob

    def b(time):
        return information(joint(0, s, time), (1,), (2,), (0,))

    def length_info(length, v):
        return information(joint(0, length, v), (1,), (2,), (0,))

    def prediction(length, a, end):
        # Conditional probability of observing color 1 at time s.
        return p[s][a][1]*p[length-s][1][end]/p[length][a][end]

    def norm(length):
        return fsum(mass*prediction(length, a, y)**2
                    for (a, y), mass in joint(0, length).items())

    mid = r//2
    for d in (1, 3, 5):
        for v in (mid-d, mid):
            far = information(joint(0, s, v, v+d), (1,), (2,), (0, 3))
            close(far, b(v)-b(v+d), "far information difference")
            n = r//(4*s)
            for i in range(n):
                gain = length_info((i+1)*s, v) - length_info(i*s, v)
                close(gain, b(v-i*s)-b(r-i*s), "bridge increment")
                check(gain + 1e-12 >= far, "wrong increment orientation")
            total = information(joint(0, n*s, v), (0, 1), (2,), ())
            check(n*far <= total + 1e-12 and
                  total <= 2*log(partition(4))-log(z)+1e-12, "trace bound")

        short, anti, long = (norm(i) for i in (mid-d, mid, mid+d))
        check(0 < long < anti < short and anti**2 <= long*short, "unequal arcs")
        shared = defaultdict(float)
        for (x, y, w), mass in joint(0, mid-d, mid).items():
            for a, b0 in product(states, repeat=2):
                def state_prob(j):
                    return p[s][x][j]*p[mid-d-s][j][y]/p[mid-d][x][y]
                shared[x, a, w, b0] += mass * state_prob(a)*state_prob(b0)
        base = joint(0, s, mid, r-s)
        close(fsum(mass for (_, a, _, b0), mass in shared.items()
                   if a == b0 == 1), short, "replica gain")
        div = fsum(mass*log(mass/base[key]) for key, mass in shared.items())
        close(div, information(shared, (1,), (3,), (0, 2)), "conditional information")
        check(0 < div <= b(mid-d)-b(mid)+1e-12, "replica entropy")
        print(f"shift {d}: gain {short-anti:.8g}  loss {anti-long:.8g}  "
              f"replica entropy {div:.8g}")


def longer_arc():
    """Exact endpoint weights and fourth-moment bound for a positive transfer."""
    states = range(2)
    transfer = [[7, 2], [2, 5]]
    r = 16
    half = r//2
    p = [[[1, 0], [0, 1]]]
    for _ in range(3*r):
        p.append([[sum(row[k]*transfer[k][j] for k in states)
                   for j in states] for row in p[-1]])

    def trace(t):
        return sum(p[t][i][i] for i in states)

    def test(left, center, right):
        return 2+left-3*center+right-4*left*right

    # Square the test and reflect the entire central half of the original ring.
    replica = 0
    for x, y in product(states, repeat=2):
        inserted = sum(p[half//2-1][x][l]*transfer[l][a]*transfer[a][z]*
                       p[half//2-1][z][y]*test(l, a, z)**2
                       for l, a, z in product(states, repeat=3))
        replica += inserted**2

    for d in range(half):
        wide, short = half+d, half-d
        mass = lift = cost = direct = Fraction()
        for l, a, z, y in product(states, repeat=4):
            left = transfer[a][l]*p[wide-1][l][y]
            right = transfer[a][z]*p[wide-1][z][y]
            ratio = Fraction(p[short][a][y], p[wide][a][y])
            w = left*right
            mass += w*ratio
            lift += w*ratio*test(l, a, z)
            cost += w*ratio**2
            # Original endpoint weight times two conditional probabilities.
            direct += (p[wide][a][y]*p[short][a][y]*test(l, a, z)*
                       Fraction(left, p[wide][a][y])*Fraction(right, p[wide][a][y]))
        assert mass == trace(r) and direct == lift
        assert cost == trace(r-2*d)
        assert lift**4 <= cost**2 * replica * trace(r+4*d)
    print("All eight longer-arc displacements pass the exact fourth-moment check")


def charge_and_loss():
    for order in range(1, 25):
        for degree in range(order):
            for sign in (-1, 1):
                value = sum((-1)**(l-1)*comb(order, l)*(sign*l)**degree
                            for l in range(1, order+1))
                assert value == int(degree == 0)

    def b(j):
        return sum(Fraction(c, (j+k)**6) for k, c in enumerate((1, -2, 1), 1))

    prev = Fraction(1)
    for j in (*range(101), 1000, 10**6):
        loss = 1-b(j+1)/b(j)
        assert 1-Fraction(j+3, j+4)**8 <= loss <= 1-Fraction(j+1, j+2)**8
        assert 0 < loss < prev
        prev = loss
    assert 8-Fraction(1, 10000) < j*loss < 8
    print("Two-sided extrapolation and null-shell loss factors pass in exact arithmetic")


if __name__ == "__main__":
    ring()
    longer_arc()
    charge_and_loss()
