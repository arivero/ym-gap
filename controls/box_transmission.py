"""Exact path count and local sampling identities for the box test."""
from fractions import Fraction
from itertools import product


def maxnorm(x):
    return max(map(abs, x))


def orbit(x):
    return tuple(sorted(map(abs, x)))


def check_step_count():
    steps = [x for x in product(range(-4, 5), repeat=4) if maxnorm(x) >= 3]
    labels = sorted(set(map(orbit, steps)))
    index = {x: i for i, x in enumerate(labels)}
    slots = [index[orbit(w)] for w in steps]
    assert (len(steps), len(labels)) == (5936, 55)
    matrix = []
    for a in labels:
        row = [0]*len(labels)
        for w, slot in zip(steps, slots):
            if any(abs(u+v) >= 3 for u, v in zip(a, w)):
                row[slot] += 1
        matrix.append(row)

    def apply(v):
        return [sum(c*x for c, x in zip(row, v)) for row in matrix]

    once = apply([1]*len(labels))
    assert min(once) == 5490 and max(once) == 5856
    h = apply(once)
    assert min(h) > 0
    assert all(x < 5658*y for x, y in zip(apply(h), h))
    print("55 signed permutation classes certify the integer bound 5658")
    vectors = [tuple(int(axis == j) for j in range(4)) for axis in range(5)]
    shifts = {tuple(x-y for x, y in zip(v, w)) for v in vectors for w in vectors}
    box = set(product(range(-1, 2), repeat=4))
    shell = {tuple(x+y for x, y in zip(i, v)) for i in box for v in shifts} - box
    assert len(shifts) == 21 and len(shell) == 324


def check_coupling():
    # A finite chain with unequal edge weights and three possible cell states.
    # Enumerate both extremes, each partial observation and two mixtures.
    states = range(3)
    t = [[11, 4, 1], [4, 7, 3], [1, 3, 5]]
    groups = range(4)
    for mask in groups:
        for pins in product(states, repeat=mask.bit_count()):
            rows = []
            for left, right in product(states, repeat=2):
                masses = [0]*3
                for a, x, b in product(states, repeat=3):
                    seen = tuple(v for i, v in enumerate((a, b)) if mask & (1 << i))
                    if seen == pins:
                        masses[x] += t[left][a]*t[a][x]*t[x][b]*t[b][right]
                rows.append([Fraction(m, sum(masses)) for m in masses])
            r = [1-min(c)/max(c) for c in zip(*rows)]
            if mask == 3:
                assert not any(r)
            rows.extend([[sum(c)/len(c) for c in zip(*rows)],
                         [(a+2*b)/3 for a, b in zip(rows[0], rows[-1])]])
            for f, g in product(rows, repeat=2):
                residual = [max(0, b-a) for a, b in zip(f, g)]
                mass = sum(residual)
                prob = [max(0, 1-b/a) for a, b in zip(f, g)]
                assert all(x <= y for x, y in zip(prob, r))
                lost = sum(a*x for a, x in zip(f, prob))
                assert lost == mass
                accepted = [a*(1-x) for a, x in zip(f, prob)]
                if mass:
                    assert [a+lost*x/mass for a, x in zip(accepted, residual)] == g
                else:
                    assert accepted == g
    print("All pin sets and conditional mixtures pass the exact sampling test")


def check_variance():
    # A binary exterior w determines distributions on a ternary cell u.
    # The target Y is w itself, making the response bound sharp.
    k = [[Fraction(1, 2), Fraction(2, 5), Fraction(1, 10)],
         [Fraction(1, 5), Fraction(1, 3), Fraction(7, 15)]]
    d2 = [sum((a-b)**2/b for a, b in zip(k[w], k[1-w])) for w in (0, 1)]
    for j in range(1, 20):
        t = Fraction(j, 20)
        p = [t, 1-t]
        marginal = [sum(p[w]*k[w][u] for w in (0, 1)) for u in range(3)]
        mean = [p[1]*k[1][u]/marginal[u] for u in range(3)]
        explained = sum(m*(y-p[1])**2 for m, y in zip(marginal, mean))
        after = sum(m*y*(1-y) for m, y in zip(marginal, mean))
        overlap = sum(a*b/m for a, b, m in zip(*k, marginal))
        assert explained+after == t*(1-t)
        assert after == t*(1-t)*overlap
        assert explained == (1/overlap-1)*after
        # Square (6) to retain only rational operations.
        assert 4*(explained/after)**2 <= 2*t*(1-t)*d2[0]*d2[1]
    print("324-step shell and pinned variance identities pass")


if __name__ == "__main__":
    check_step_count()
    check_coupling()
    check_variance()
