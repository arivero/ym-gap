"""Independent finite tests for notes/slices.md and notes/transfer.md."""
from math import exp, fsum, isclose, sqrt


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)


def close(x, y, label):
    check(isclose(x, y, rel_tol=2e-10, abs_tol=2e-12), label)


def dot(a, b):
    return fsum(x*y for x, y in zip(a, b, strict=True))


def mul(a, b):
    columns = list(zip(*b))
    return [[dot(row, col) for col in columns] for row in a]


def minus(a, b):
    return [[x-y for x, y in zip(v, w)] for v, w in zip(a, b)]


def norm2(a):
    return fsum(dot(row, row) for row in a)


def powers(t, last):
    rows = [[[float(i == j) for j in range(len(t))] for i in range(len(t))]]
    for _ in range(last):
        rows.append(mul(rows[-1], t))
    return rows


def solve(gram, rhs):
    """Eliminate without pivoting on a positive definite slice Gram matrix."""
    a = [row+[value] for row, value in zip(gram, rhs)]
    n = len(a)
    for i in range(n):
        check(a[i][i] > 1e-12, "slice Gram pivot")
        for j in range(i+1, n):
            ratio = a[j][i]/a[i][i]
            for k in range(i, n+1):
                a[j][k] -= ratio*a[i][k]
    x = [0.]*n
    for i in reversed(range(n)):
        x[i] = (a[i][n]-dot(a[i][i+1:n], x[i+1:]))/a[i][i]
    return x


def bridge():
    """Global additive projections on a biased binary Markov ring."""
    m = 20
    t = [[.93, .12], [.12, .78]]
    power = powers(t, 2*m)
    z = power[2*m][0][0]+power[2*m][1][1]
    sites = list(range(1-m, m))
    # At fixed cut b the conditional additive subspace on a parity is
    # constants plus the span of its centered single-site indicators.
    for n in range(4):
        total = [0.]*(2*n+1)
        for b in (0, 1):
            den = power[2*m][b][b]

            def mean(i):
                return power[i+m][b][1]*power[m-i][1][b]/den

            def cov(i, j):
                i, j = sorted((i, j))
                pair = power[i+m][b][1]*power[j-i][1][1]*power[m-j][1][b]/den
                return pair-mean(i)*mean(j)

            # The right input is E[1_{X_1=1} - 1_{X_3=1} | X_0, b].
            c = mean(1)-mean(3)
            weights = {0: (cov(1, 0)-cov(3, 0))/cov(0, 0)}
            i, j = -2*n-1, -2*n-3
            for step in range(2*n+1):
                check(all(abs(w) < 1e-10 for k, w in weights.items() if abs(k) > step),
                      "projection spread beyond adjacent sites")
                pairing = c*(mean(i)-mean(j)) + fsum(
                    w*(cov(i, k)-cov(j, k)) for k, w in weights.items())
                total[step] += den*pairing/z
                if step == 2*n:
                    break
                labels = [r for r in sites if (r-step) % 2]
                gram = [[cov(r, s) for s in labels] for r in labels]
                rhs = [fsum(w*cov(r, k) for k, w in weights.items()) for r in labels]
                weights = dict(zip(labels, solve(gram, rhs)))

        def pair(d):
            return power[d][1][1]*power[2*m-d][1][1]/z
        expected = pair(2*n+2)-2*pair(2*n+4)+pair(2*n+6)
        for value in total:
            close(value, expected, "separated additive projection identity")
    print("Bridge, 40 slices: additive support and all intermediate pairings pass")


def transfer():
    """Kernel products versus eigenvalue ratios, including a zero mode."""
    m, rho = 12, .83
    lam = (1., rho, 0.)
    basis = [[1/sqrt(3)]*3, [1/sqrt(6), 1/sqrt(6), -2/sqrt(6)],
             [1/sqrt(2), -1/sqrt(2), 0.]]
    t = [[fsum(x*v[i]*v[j] for x, v in zip(lam, basis))
          for j in range(3)] for i in range(3)]
    p = powers(t, 2*m)
    z = sum(p[2*m][i][i] for i in range(3))
    y = [[-1., 0., 0.], [0., 2., 0.], [0., 0., 1.3]]

    def insert(length, start):
        return mul(mul(p[start], y), p[length-start])

    def in_basis(w):
        return mul(mul(basis, w), list(zip(*basis)))

    marked = in_basis(insert(m, 1))
    d = in_basis(minus(insert(m, 1), insert(m, 3)))
    for i in range(3):
        close(abs(d[2][i])+abs(d[i][2]), 0., "null transfer direction")
    atoms = []
    for i in range(2):
        for j in range(2):
            x = (lam[i]/lam[j])**2
            close(d[i][j], (1-x)*marked[i][j], "ratio orientation")
            atoms.append((x, marked[i][j]**2/z))

    def corr(distance):
        a = mul(mul(mul(y, p[distance]), y), p[2*m-distance])
        return sum(a[i][i] for i in range(3))/z

    for n in range(4):
        expected = corr(2+2*n)-2*corr(4+2*n)+corr(6+2*n)
        close(fsum(w*x**n*(1-x)**2 for x, w in atoms), expected, "thermal moment")
    q = .95
    high = fsum(w*(1-x)**2 for x, w in atoms if 2*sqrt(x)/(1+x) > q)
    check(0 < high <= 4*(q**-2-1)*corr(4), "two-slice upper bound")
    check(any(w > 0 and x > 1 for x, w in atoms), "reversed thermal ratio")

    # p(x) = 1 - x/3 in (10), built on a shorter strip.
    a = minus(insert(m-1, 1), insert(m-1, 3))
    b = minus(insert(m-1, 3), insert(m-1, 5))
    a = minus(a, [[x/3 for x in row] for row in b])
    left, right = mul(t, a), mul(a, t)
    quotient = norm2(minus(left, right))/(norm2(left)+norm2(right))
    weighted = [(x, w*(1-x)**2*(1-x/3)**2) for x, w in atoms]
    close(quotient, fsum(w*(1-sqrt(x))**2 for x, w in weighted)
          / fsum(w*(1+x) for x, w in weighted), "commutator quotient")
    print(f"Two-slice multiplier: projected square {high:.8f}, quotient {quotient:.8f}")


def projective(p):
    """Predict an increment from odd neighbors using exact finite joint tables."""
    pts = ([(1, i, j) for i in range(p) for j in range(p)]
           + [(0, 1, i) for i in range(p)]+[(0, 0, 1)])
    n = len(pts)
    root = sqrt(p)
    # K=aL+bI+cJ, where L is projective orthogonality and J is all ones.
    a = (1-1/p)/(p+1+2*root)
    b, c = 2*root*a, 1/(p*n)
    lines = [{j for j, (u, v, w) in enumerate(pts) if (x*u+y*v+z*w) % p == 0}
             for x, y, z in pts]
    check(all(len(row) == p+1 for row in lines), "polar line sizes")
    f = [float(i < n//2)-(n//2)/n for i in range(n)]
    lf = [fsum(f[j] for j in row) for row in lines]
    diagonal = a*a*p+b*b
    common = a*a+2*c*(a*(p+1)+b)+n*c*c
    cross = (diagonal*dot(f, f)+2*a*b*dot(f, lf))/n
    # The joint density with a middle reading is K diag(f) K. Compute the
    # line-intersection contribution a row at a time in quadratic time.
    rows = []
    for i, row in enumerate(lines):
        shared = [0.]*n
        for z in row:
            for j in lines[z]:
                shared[j] += f[z]
        values = []
        for j in range(i+1):
            joint = (a*a*shared[j]+a*b*(j in row)*(f[i]+f[j])+b*b*(i == j)*f[i]
                     +a*c*(lf[i]+lf[j])+b*c*(f[i]+f[j]))
            prob = diagonal*(i == j)+common+2*a*b*(j in row)
            values.append((1 if i == j else 2)*joint**2/prob)
        rows.append(fsum(values))
    pred2 = fsum(rows)/n
    if p == 3:
        k = [[a*(j in row)+b*(i == j)+c for j in range(n)]
             for i, row in enumerate(lines)]
        k2 = mul(k, k)
        table = mul([[u*v for u, v in zip(row, f)] for row in k], k)
        close(pred2, fsum(table[i][j]**2/k2[i][j]
                          for i in range(n) for j in range(n))/n, "direct posterior")
        close(cross, dot(f, [dot(row, f) for row in k2])/n, "direct two steps")
    # Given the odd grid, X_0 and X_2 are independent, so the cross term
    # is the same in the increment and its conditional mean.
    ratio = (pred2-cross)/(dot(f, f)/n-cross)
    rho = (1-1/p)*3*root/(p+1+2*root)
    additive = (2*rho/(1+rho**2))**2
    check(0 < ratio < 1, "projective ratio")
    return ratio, additive


def shell():
    """Compare the low fraction of two massive shells with the null shell."""
    step = .005
    def integral(mass, upper):
        def density(z):
            return max(0., z*z-mass*mass)**2.5 * exp(-z)*(1-exp(-z))**2
        return step*fsum(density((i+.5)*step) for i in range(round(upper/step)))
    close(integral(0., 60.), 120*(1-2/2**6+1/3**6), "null shell normalization")
    fractions = [integral(m, 2.)/integral(m, 60.) for m in (0., .5, 1.)]
    check(0 < fractions[2] < fractions[1] < fractions[0], "filtered shell ordering")
    print("Fraction below 2hE=2 at 2hm=0, 0.5, 1:", *(f"{v:.8f}" for v in fractions))


if __name__ == "__main__":
    bridge()
    transfer()
    shell()
    print("Prime    nonlinear increment prediction²    additive upper bound²")
    for prime in (3, 7, 11, 23, 31):
        nonlinear, linear = projective(prime)
        if prime == 31:
            check(nonlinear > .6 > .45 > linear, "nonlinear versus additive separation")
        print(f"{prime:5}         {nonlinear:.8f}                      {linear:.8f}")
