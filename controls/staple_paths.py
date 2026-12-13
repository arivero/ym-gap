"""Exact path flips, multiplicities and scalar bounds for the SU(3) comparison."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations
from staple_gram import RAYS, PAIRS, TRIPLES, require

ORIGIN = (0,) * 4


def add(x, direction):
    v = list(x)
    v[abs(direction)-1] += 1 if direction > 0 else -1
    return tuple(v)


def vertices(path):
    v = [ORIGIN]
    for d in path:
        v.append(add(v[-1], d))
    return v


def flip(counts, label, path, start, detour=None):
    """Replace one edge by a three-edge detour, or interchange consecutive steps."""
    a = path[start]
    if detour is None:
        b = path[start+1]
        new = path[:start] + [b, a] + path[start+2:]
    else:
        b = detour
        new = path[:start] + [b, a, -b] + path[start+1:]
    require(abs(a) != abs(b), "not a plaquette")
    x = vertices(path[:start])[-1]
    face = frozenset((x, add(x, a), add(x, b), add(add(x, a), b)))
    counts[label][face] += 1
    return new


def geometry():
    counts = defaultdict(Counter)
    for i in RAYS:
        p = flip(counts, "star", [4], 0, i)
        require(p == [i, 4, -i], "one-step staple")
        flip(counts, "R", p, 1, i)
        flip(counts, "T", p, 0, -4)
        flip(counts, "T", p, 2, 4)
    for i, j in PAIRS:
        flip(counts, "A", [i, 4, -i], 1, j)
    for i, j in combinations(RAYS, 2):
        if i == -j:
            continue
        p = [i, j, 4, -j, -i]
        p = flip(counts, "B", p, 0)
        p = flip(counts, "B", p, 3)
        require(p == [j, i, 4, -i, -j], "cap endpoints")
        for reverse in (False, True):
            def turn(seq):
                return [-a if abs(a) == 4 and reverse else a for a in seq]

            # The upper detour starts at the other end of the original link.
            prefix = [4] if reverse else []
            k = len(prefix)
            p = prefix + turn([-4, i, 4, j, 4, -j, -i])
            p = flip(counts, "reused_B", p, k+5)
            for index in (2, 1, 2):
                p = flip(counts, "F", p, k+index)
            require(p == prefix + turn([-4, j, 4, i, 4, -i, -j]), "shifted cap endpoints")

    def square(i, j, k, longitudinal, transverse):
        # Compare the paths through i+j and i+k by routing both through i+j+k.
        p = [i, j, 4, -j, -i]
        p = flip(counts, longitudinal, p, 2, k)
        p = flip(counts, transverse, p, 1)
        p = flip(counts, transverse, p, 4)
        alt = flip(counts, longitudinal, [i, k, 4, -k, -i], 2, j)
        require(p == alt, "paths through the common corner")

    for i, j in PAIRS:
        square(i, i, j, "C", "C")
    for i, j, k in TRIPLES:
        if j < k:
            square(i, j, k, "D", "E")
    require(counts.pop("reused_B") == counts["B"], "shifted paths use the other cap once")
    expected = {"star": 6, "A": 24, "R": 6, "B": 24, "C": 96, "D": 24,
                "E": 48, "T": 12, "F": 72}
    used = set()
    for label, amount in expected.items():
        group = counts[label]
        require(len(group) == amount and used.isdisjoint(group), f"cost class {label}")
        require(set(group.values()) == ({2} if label == "D" else {1}), "multiplicity")
        used.update(group)
    require(sum(expected.values()) == len(used) == 312, "total faces")
    print("All path comparisons pass, 6 incident + 306 distinct exterior plaquettes.")


def scalar():
    # m = tr H, n = squared norm. m <= sqrt(n), n <= 1.
    goal = Q("7.20")
    require(Q(".949")**2 > Q(".9"), "square root comparison")
    require(6-2*Q(".949")+Q("4.78")-Q("5.60")*Q(".9")/3 > goal, "small n")
    require(6-2*Q(".85")+Q("4.78")-Q("5.60")/3 > goal, "small trace")
    require(Q(9, 16)*Q(".1")/Q(".85") < Q(".067"), "imaginary part")
    require(Q(".48")**2 < Q(".9")/3-Q(".067"), "first singular direction")
    require(Q(5, 4)/Q(".48") < Q("2.61"), "initial bound")
    for old, new, real, ratio in (("2.61", "1.49", ".75", "1.58"),
                                  ("1.49", "1.29", ".827", "1.4")):
        old, new, real, ratio = map(Q, (old, new, real, ratio))
        a2 = Q(".9")-old/10
        require(real**2 < a2-Q(".067"), "real part of leading entry")
        require((ratio-1)**2 * a2 >= Q(".08") * old, "singular ratio")
        require((ratio + 1/ratio)/(2*real) <= new, "bootstrap")
    lower = 4+Q(2, 3)*Q("5.20") - (Q("8.47")*Q("1.29")/3-1)/10
    require(lower > goal, "two-column cost")
    # Use pi < 22/7 here so no floating-point data enter the test.
    margin = 33*goal/(4*Q(22, 7)**2) - 6
    require(margin > Q(".01"), "mesh exponent")
    print(f"Two-column case at least {lower}, exponent surplus above six exceeds {margin}.")


if __name__ == "__main__":
    geometry()
    scalar()
