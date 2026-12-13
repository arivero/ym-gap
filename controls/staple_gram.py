"""Exact rational certificates for the extended SU(3) staple bound.

No solver is used. Each coefficient is an integer in millionths. The two
certificates are for the three-column and the two-column bounds.
"""

from fractions import Fraction as Q
from itertools import product
from math import lcm

RAYS = (-3, -2, -1, 1, 2, 3)
PAIRS = [(i, j) for i in RAYS for j in RAYS if abs(i) != abs(j)]
TRIPLES = [(i, j, k) for i, j in PAIRS for k in RAYS if abs(k) not in (abs(i), abs(j))]
VERTICES = [(s, i) for s in "xru" for i in RAYS] + [(s, i, j) for s in "YZ" for i, j in PAIRS]

# Multipliers for the mean, the first cap step, the three rotation
# identities and the four endpoint constraints. Five lists of diagonal
# additions follow in the order (x,r,u,Y,Z), then the four chain matrices.
CERTIFICATES = (
    (
        (5599671, 9770822, 9086967, 2633393, -685052),
        (5193674, 6053683, 4057979, 2965157),
        (14373979, 5926993, 10289208, 16059494, 8791160),
        (2596837, 9190889, 2596837),
        (9037525, 23957343, 23957343, 23957343, 9037525),
        (4034215, 11937413, 17953091, 23968768, 10049893),
        (821854, 14072995, 23952254, 23952254, 10701113),
    ),
    (
        (8461784, 8929648, 12970827, 1451844, -159528),
        (4884326, 6096653, 4117904, 3736631),
        (13615532, 5885741, 12028582, 13910806, 10076968),
        (2442163, 8162704, 2442163),
        (9067484, 23923612, 23923612, 23923612, 9067484),
        (4069486, 11874088, 17905690, 23937292, 10101088),
        (1413517, 14741898, 23870501, 23870501, 10542121),
    ),
)


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


class Form:
    """Symmetric rational matrix representing a linear functional of a Gram matrix."""

    def __init__(self, names):
        self.ids = {label: i for i, label in enumerate(names)}
        self.matrix = [[Q(0) for _ in names] for _ in names]

    def add(self, x, y, coefficient):
        a, b = self.ids[x], self.ids[y]
        self.matrix[a][b] += Q(coefficient, 2)
        self.matrix[b][a] += Q(coefficient, 2)

    def positive_definite(self):
        # Clear denominators, then Bareiss elimination without pivoting.
        # Each pivot is the corresponding leading principal minor.
        scale = lcm(*(x.denominator for row in self.matrix for x in row))
        m = [[int(x * scale) for x in row] for row in self.matrix]
        prev = 1
        for k in range(len(m)):
            pivot = m[k][k]
            require(pivot > 0, f"nonpositive leading minor of size {k+1}")
            for i in range(k+1, len(m)):
                for j in range(i, len(m)):
                    value, rem = divmod(pivot*m[i][j] - m[i][k]*m[k][j], prev)
                    require(rem == 0, "nonintegral elimination")
                    m[i][j] = m[j][i] = value
            prev = pivot


def verify(certificate, intercept, slope):
    # Add 30 millionths to each diagonal multiplier to cover rounding.
    rows = [[Q(n + (30 if i >= 2 else 0), 10**6) for n in row]
            for i, row in enumerate(certificate)]
    (lam, cap, a, b, c), (p, q, r, s), diag, *chain_diags = rows
    weights = [(cap, cap), (24,)*4, (12, 12, 24, 24), (24-2*cap, 24, 24, 24)]
    require(0 < cap < 12, "negative chain weight")
    for mult, steps, bounds in zip((p, q, r, s), weights, chain_diags, strict=True):
        m = Form(range(len(bounds)))
        for i, w in enumerate(steps):
            m.add(i, i+1, -w)
        m.add(0, len(steps), mult)
        for i, d in enumerate(bounds):
            m.add(i, i, d)
        m.positive_definite()

    form = Form(VERTICES)
    for i, j in product(RAYS, repeat=2):
        form.add(("x", i), ("x", j), lam/36)
    for i in RAYS:
        form.add(("x", i), ("r", i), -1)
        form.add(("x", i), ("u", i), -2)
    for i, j in PAIRS:
        form.add(("x", i), ("Y", i, j), (a-24)/24)
        form.add(("u", i), ("Z", i, j), -a/24)
        form.add(("Y", i, j), ("Y", j, i), -p/24)
        form.add(("r", i), ("Y", i, j), -q/24)
        form.add(("Z", i, j), ("Z", j, i), -s/24)
        form.add(("Y", i, j), ("Y", i, -j), c/24)
        form.add(("Z", i, j), ("Z", i, -j), -c/24)
    for i, j, k in TRIPLES:
        form.add(("Y", i, j), ("Y", i, k), (b-r)/48)
        form.add(("Z", i, j), ("Z", i, k), -b/48)
    for label, amount in zip("xruYZ", diag, strict=True):
        terms = [v for v in VERTICES if v[0] == label]
        for v in terms:
            form.add(v, v, amount/len(terms))
    form.positive_definite()
    constant = 42 + sum(map(sum, weights)) - sum(map(sum, rows[2:]))
    require(constant >= intercept and 0 <= lam <= slope, "affine minorant")
    print(f"Gram sizes 66, 3, 5, 5, 5 pass. Bound {constant} - ({lam}) u.")


if __name__ == "__main__":
    verify(CERTIFICATES[0], Q("4.78"), Q("5.60"))
    verify(CERTIFICATES[1], Q("5.20"), Q("8.47"))
