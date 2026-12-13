"""Exact signed-residual identity and insertion on a toy flagged gas."""
from fractions import Fraction as Q
from itertools import combinations


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)


def noise():
    # A translated discrete product-noise factor at a fixed exterior.
    p = [Q(j, 28) for j in (2, 5, 6, 8, 4, 2, 1)]
    chi = [Q(j, 4) for j in (4, 4, 3, 0, 0, 2, 4)]
    h = [2, -1, 7, 42, -31, -8, 1]
    n = len(p)
    for k in range(1, n):
        s = lambda i: (i+k) % n
        other = [p[i-k] for i in range(n)]
        diff = sum((p[i]-other[i])*h[i] for i in range(n))
        kept = sum(p[i]*chi[i]*chi[s(i)]*(h[i]-h[s(i)]) for i in range(n))
        signed = [p[i]*(1-chi[i]*chi[s(i)]) - other[i]*(1-chi[i]*chi[i-k])
                  for i in range(n)]
        check(sum(signed) == 0, "unequal residual masses")
        rest = sum(signed[i]*other[j]*(h[i]-h[j]) for i in range(n) for j in range(n))
        check(diff == kept+rest, "signed remainder after independent subtraction")
    print("Signed residuals: exact for all nontrivial shifts.")


def gas():
    # Each tuple is (support, covered flags, coefficient), with bit masks.
    flags = 0b100101
    labels = [(a, a & flags, v) for a, v in
              ((1, 1), (3, -2), (4, 3), (6, -1), (12, 4), (7, 2),
               (32, 5), (48, -1), (56, 1), (44, -3), (63, 2))]

    def product_of(ids):
        result = 1
        for i in ids:
            result *= labels[i][2]
        return result

    def selections(forbidden=0, remaining=flags):
        for size in range(remaining.bit_count()+1):
            for ids in combinations(range(len(labels)), size):
                used = forbidden
                todo = remaining
                for i in ids:
                    x, d, _ = labels[i]
                    if x & used or d & ~todo:
                        break
                    used |= x
                    todo ^= d
                else:
                    if todo == 0:
                        yield ids

    original = list(selections())
    for z in (1, 4, 32):
        for x in (0, 2, 8, 16, 10, 26):  # Good regular support.
            regrouped = []
            for size in range(1, 4):
                for group in combinations(range(len(labels)), size):
                    union, covered = x, 0
                    picked = 0
                    for i in group:
                        a, d, _ = labels[i]
                        if a & picked or (not d & z and not a & x):
                            break
                        picked |= a
                        union |= a
                        covered |= d
                    else:
                        if not z & covered:
                            continue
                        for rest in selections(union, flags ^ covered):
                            regrouped.append(tuple(sorted(group+rest)))
            check(sorted(regrouped) == sorted(original), "lost or duplicated selection")
        for marker in range(len(labels)):
            # An old forced coefficient replaces its weight on that label.
            old = sum(product_of(set(ids)-{marker}) for ids in original if marker in ids)
            x, d, _ = labels[marker]
            merged = 0
            for other in ([None] if d & z else range(len(labels))):
                a, b, weight = (0, 0, 1) if other is None else labels[other]
                if other is not None and (a & x or not b & z):
                    continue
                merged += weight * sum(product_of(ids)
                                       for ids in selections(x | a, flags ^ (d | b)))
            check(old == merged, "incorrect forced merger")
    print(f"One-marker merger preserves {len(original)} signed gas selections.")


if __name__ == "__main__":
    noise()
    gas()
