"""Exact finite check of the signed two-copy identity.

Three groups contain flags, one of them two flags. A fourth, unflagged
group changes some of the coefficients. Markers and flag variables square
to zero. Sets of required groups combine by union instead.
"""
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache


FIRST, SECOND = 16, 32
ALL = 15
ZERO = Q(0)


def subsets(mask):
    i = mask
    while True:
        yield i
        if not i:
            break
        i = (i-1) & mask


def flags(groups):
    return sum(f for bit, f in ((1, 1), (2, 6), (4, 8)) if groups & bit)


def add_product(result, a, b):
    for left, x in a.items():
        for right, y in b.items():
            if not (left & right):
                result[left | right] += x*y


def partition(groups, variant):
    """Sum the disjoint gas with physical exclusions still enforced."""
    active = flags(groups)
    extra = int(bool(groups & 8))
    # A shared fifth site is a hard exclusion even though it has no flag.
    # A flag read on another support can switch the whole occurrence off.
    labels = [
        (1, 1, {0: Q(1, 2), FIRST: Q(1, 7)}),
        (2, 2, {0: Q(2, 5)}),
        (4, 4, {0: Q(1, 3)}),
        (8, 8, {0: Q(3, 5), SECOND: Q(-1, 13)}),
        (17, 1, {0: Q(-1, 29), FIRST: Q(2, 31)}),
        (24, 8, {0: Q(-1-variant, 37)}),
        (3, 1, {0: Q(1, 17)}),
        (6, 6, {0: Q(-1, 41), FIRST | SECOND: Q(1, 503)}),
        (12, 12, {0: Q(2+extra, 127), SECOND: Q(1, 149)}),
    ]
    if variant >= 2:
        # Two assignments on each side of an interface. The first and
        # third groups can each see both sides, the second just one.
        i, j = divmod(variant-2, 2)
        labels[0][2][0] += Q(i*j, 13)
        labels[1][2][0] += Q(i, 41)
        labels[3][2][0] -= Q(i*j, 23)
    ways = {(0, 0): Q(1)}
    for support, required, alternatives in labels:
        if support & active != required:
            continue
        after = defaultdict(Q, ways)
        for (used, word), w in ways.items():
            if used & support:
                continue
            for mark, c in alternatives.items():
                if mark & word:
                    continue
                after[used | support, word | required | mark] += w*c
        ways = after
    result = defaultdict(Q)
    for (_, word), w in ways.items():
        result[word] += w
    # Regular terms have no incompatibility supports in the gas.
    for factor in ({0: 1, FIRST: Q(3+int(bool(groups & 1)), 11)},
                   {0: 1, SECOND: Q(1-extra, 7)},
                   {0: 1, FIRST | SECOND: Q(1, 193)}):
        enlarged = defaultdict(Q)
        add_product(enlarged, result, factor)
        result = enlarged
    return dict(result)


def logarithm(polynomial):
    q = dict(polynomial)
    assert q.pop(0) == 1
    term = q
    result = defaultdict(Q)
    for n in range(1, 7):
        for word, c in term.items():
            result[word] += c*Q((-1)**(n+1), n)
        tmp = defaultdict(Q)
        add_product(tmp, term, q)
        term = tmp
    assert not term
    return result


@lru_cache(None)
def direct(groups, variant, marks):
    return partition(groups, variant).get(flags(groups) | marks, ZERO)


def atoms(variant):
    # Taking differences after the logarithm is equivalent by uniqueness
    # of expansion in the idempotent activation variables.
    logs = [logarithm(partition(s, variant)) for s in range(16)]
    result = []
    for req in range(16):
        for word in range(1, 64):
            c = sum((-1)**((req ^ j).bit_count()) * logs[j].get(word, ZERO)
                    for j in subsets(req))
            if c:
                assert not (word & 15 & ~flags(req))
                result.append((req, word, c))
    return result


def expansions(variant):
    weights = atoms(variant)

    @lru_cache(None)
    def terms(active, remaining):
        if not remaining:
            return [((), Q(1))]
        result = []
        first = remaining & -remaining
        for req, word, c in weights:
            # Pick the atom carrying the first outstanding flag or mark.
            # This counts each unordered product once.
            if not (word & first) or word & ~remaining or req & ~active:
                continue
            for rest, weight in terms(active, remaining ^ word):
                result.append((((req, word),)+rest, c*weight))
        return result

    @lru_cache(None)
    def expand(active, marks):
        options = terms(active, flags(active) | marks)
        assert sum(w for _, w in options) == direct(active, variant, marks)
        return options
    return expand


def whole_component(atoms_list, activated):
    # Every occurrence must be linked to the first mark through required
    # groups. A regular atom carrying both marks can itself be the component.
    rest = list(atoms_list)
    root = next(k for k, (_, word) in enumerate(rest) if word & FIRST)
    seen = rest.pop(root)[0]
    while rest:
        k = next((k for k, (req, _) in enumerate(rest) if req & seen), None)
        if k is None:
            return False
        seen |= rest.pop(k)[0]
    return seen == activated


def test():
    expansion = [expansions(variant) for variant in (0, 1)]
    count = 0
    for variant, pairs in ((0, [(3, 0), (1, 2)]), (1, [(1, 0), (0, 1)])):
        connected = {}
        for active in range(16):
            assert direct(active, 0, 0) > 0 and direct(active, variant, 0) > 0
            value = ZERO
            for sign, (left, right) in zip((1, -1), pairs):
                for a, wa in expansion[0](active, FIRST*left):
                    for b, wb in expansion[variant](active, FIRST*right):
                        if whole_component(a+b, active):
                            value += sign*wa*wb
            connected[active] = value
        assert connected[ALL] != 0
        for active in range(16):
            expected = sum(sign*direct(active, 0, FIRST*left)*direct(active, variant, FIRST*right)
                           for sign, (left, right) in zip((1, -1), pairs))
            recombined = sum(connected[s]*direct(active ^ s, 0, 0)*direct(active ^ s, variant, 0)
                             for s in subsets(active))
            assert recombined == expected
            count += 1
    print(f"Signed conditional numerators: {count} exact two-copy checks pass")


def test_interface():
    """Recombine with the untouched groups always on the denominator side."""
    data = {v: expansions(v) for v in range(2, 6)}

    def connected(active, atoms_list):
        reached = active & -active
        while True:
            previous = reached
            for required, _ in atoms_list:
                if required & reached:
                    reached |= required
            if reached == previous:
                return reached == active

    def pair(a, b):
        z, pieces = {}, {}
        for active in range(16):
            z[active] = direct(active, a, 0) * direct(active, b, 0)
            assert z[active] > 0
            if active:
                pieces[active] = sum(
                    x*y for first, x in data[a](active, 0)
                    for second, y in data[b](active, 0)
                    if connected(active, first+second))
        return z, pieces

    same = pair(2, 5)
    crossed = pair(3, 4)
    for (top, a), (bottom, b) in ((same, crossed), (crossed, same)):
        delta = {s: a[s]-b[s] for s in a}
        assert delta[1] and delta[4] and not delta[2] and not delta[8]
        # Root the first selected component at the least bit. This sums
        # unordered partitions, including the empty and isolated groups.
        via = {0: Q(1)}
        for s in range(1, 16):
            via[s] = sum(delta[t]*via[s ^ t] for t in subsets(s) if t & (s & -s))
            assert sum(via[t]*bottom[s ^ t] for t in subsets(s)) == top[s]
        assert via[5] == delta[5]+delta[1]*delta[4] != delta[5]
    print("Both interface ratios recombine exactly for all group choices")


if __name__ == "__main__":
    test()
    test_interface()
