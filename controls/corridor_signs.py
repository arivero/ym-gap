"""Exact exchange signs and the two independent crossing components."""
from fractions import Fraction as Q
from itertools import product


def test_signs():
    # Coordinates are the shared corridor, three cores, exterior. The two
    # last factors give both a pair and a many-variable conditional effect.
    def weight(x):
        c, a, b, d, z = x
        return (8+7*a*b)*(10+c*b)*(17+b*d)*(23+d*z)*(37+c*a*d*z)

    def left(x):
        return x[1] + x[2] + x[0]*x[1]*x[2]

    def right(x):
        return x[-1]

    def exchange(x, y, mask):
        return tuple(v if mask & (1 << i) else u for i, (u, v) in enumerate(zip(x, y)))

    for c in (-1, 1):
        states = [(c,)+x for x in product((-1, 1), repeat=4)]
        weights = {x: weight(x) for x in states}
        mass = sum(weights.values())
        def mean(h):
            return Q(sum(w*h(x) for x, w in weights.items()), mass)
        direct = mean(lambda x: left(x)*right(x))-mean(left)*mean(right)
        avg = Q(0)
        for x, y in product(states, repeat=2):
            orbit = [exchange(x, y, mask) for mask in range(0, 32, 2)]
            signs = [weights[v]*weights[orbit[15-i]] for i, v in enumerate(orbit)]
            assert signs == signs[::-1]
            # Conditional expectation over signs given which exterior occurs.
            split = [sum(signs[i]*left(orbit[i]) for i in range(t, t+8)) for t in (0, 8)]
            value = Q((right(x)-right(y))*(split[0]-split[1]), sum(signs))
            avg += weights[x]*weights[y]*value
        assert avg/mass**2 == direct and direct > 0
    print("Conditional covariance and exchange signs agree on every corridor assignment")


def test_crossings():
    # Two distinct components can independently see both assignments.
    # Their coefficients depend on neither, one, or both values. Terms
    # with a single tag in a component must cancel in the full numerator.
    def factors(i, j):
        return (Q(4+i+2*j, 5), Q(6+i*j, 7), Q(3+i, 4), Q(7+j, 8))

    def prod(xs):
        val = Q(1)
        for x in xs:
            val *= x
        return val

    def term(s, flip):
        pairs = (factors(1, 1-flip), factors(0, flip))
        return prod(a[k] for a in pairs for k in s)

    def signed(s):
        return term(s, 0)-term(s, 1)

    direct = signed(range(4))
    # Pick a nonempty family of the two crossing components. The complement
    # is the full product evaluated with those groups removed.
    via = Q(0)
    for flip in range(2):
        for chosen in ((0,), (1,), (0, 1)):
            rest = [k for k in range(4) if k not in chosen]
            via += (-1)**(1+len(chosen)+flip)*term(chosen, flip)*term(rest, flip)
    assert direct == via and direct != 0
    assert signed((2, 3)) == 0
    print("Inclusion-exclusion retains the paired crossing term")


if __name__ == "__main__":
    test_signs()
    test_crossings()
