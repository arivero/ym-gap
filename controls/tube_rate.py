"""Exact interval expansion and exchange cut on a short folded sign line."""
from fractions import Fraction as Q
from itertools import product


def mass(x):
    a, b, c, d = x
    # Positive even weight. Adjacent pairs are strong and there is a
    # genuine four-sign term in addition to the pair terms.
    return (5+4*a*b)*(3+2*b*c)*(6+5*c*d)*(43+a*d)*(101+a*b*c*d)


def main():
    n = 4
    states = list(product((1, -1), repeat=n))
    intervals = [(i, j) for i in range(n) for j in range(i+1, n)]

    def restricted(x, i, j):
        return mass([y if i <= k <= j else 1 for k, y in enumerate(x)])

    def ratio(x, i, j):
        return Q(restricted(x, i, j)*restricted(x, i+1, j-1),
                 restricted(x, i+1, j)*restricted(x, i, j-1))

    def even_weight(x, i, j):
        return ratio(x, i, j)*ratio([-s for s in x], i, j)

    # Work with integer powers of the weights. Symmetrizing the log
    # potentials above amounts to using the squared sign law.
    lower = [min(even_weight(x, i, j) for x in states) for i, j in intervals]
    constant = Q(1)
    for k in range(n):
        constant *= restricted(states[0], k, k)*restricted(states[-1], k, k)
    constant /= mass(states[0])**(2*(n-1))
    connected = total = corr = Q(0)
    odd = [Q(0) for _ in range(1 << len(intervals))]
    for x in states:
        weights = [even_weight(x, i, j) for i, j in intervals]
        reconstructed = constant
        for w in weights:
            reconstructed *= w
        assert reconstructed == mass(x)**2
        total += reconstructed
        corr += x[0]*x[-1]*reconstructed
        for selected in range(1 << len(intervals)):
            term = constant
            covered = set()
            for index, (i, j) in enumerate(intervals):
                if selected & (1 << index):
                    covered.update(range(i, j))
                    term *= weights[index] - lower[index]
                else:
                    term *= lower[index]
            assert term >= 0
            if len(covered) == n-1:
                connected += term
            else:
                odd[selected] += term*x[0]*x[-1]
    assert all(x == 0 for x in odd)
    assert 0 < abs(corr) <= connected < total
    print(f"Folded sign line: correlation {float(corr/total):.8f}, "
          f"connection probability {float(connected/total):.8f}, all cut cancellations exact")


if __name__ == "__main__":
    main()
