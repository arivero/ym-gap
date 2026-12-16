#!/usr/bin/env python3
"""Exact finite identities and rational margins for notes/oriented-transport.md.

No ensembles, fits, or scans. Python 3 standard library only.
"""
from fractions import Fraction as F
from itertools import product
from math import prod


def mm(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)]
            for row in a]


def tr(a):
    return sum(row[j] for j, row in enumerate(a))


def times(*matrices):
    a = matrices[0]
    for b in matrices[1:]:
        a = mm(a, b)
    return a


def transpose(a):
    return list(zip(*a))


def det(a):
    a = [list(map(F, row)) for row in a]
    v = F(1)
    for i, row in enumerate(a):
        if not row[i]:
            pivot = next((j for j in range(i+1, len(a)) if a[j][i]), None)
            if pivot is None:
                return F(0)
            a[i], a[pivot] = a[pivot], row
            row = a[i]
            v = -v
        v *= row[i]
        for j in range(i+1, len(a)):
            f = a[j][i]/row[i]
            a[j] = [x-f*y for x, y in zip(a[j], row)]
    return v


def transfer_check():
    # One upper and one lower component. B_t = r_t^2; off-diagonal
    # Euclidean blocks +Y_t and -Y_t. Basis 1,c*,d*,c*d*.
    r = [2, 3, 2, 4]
    y = [F(1, 3), F(-1, 4), F(2, 5), F(1, 6)]
    n = len(r)
    f = [[[a*a, 0, 0, -s], [0, a, 0, 0], [0, 0, a, 0], [0, 0, 0, 1]]
         for a, s in zip(r, y)]
    step = [mm(transpose(f[(j+1) % n]), f[j]) for j in range(n)]
    c = [[0, 1, 0, 0], [0, 0, 0, 0], [0, 0, 0, 1], [0, 0, 0, 0]]
    for sigma in (1, -1):
        # The Fock insertion sigma^(N_c + N_d) changes AP to -sigma.
        twist = [[1, 0, 0, 0], [0, sigma, 0, 0],
                 [0, 0, sigma, 0], [0, 0, 0, 1]]
        d = [[0]*(2*n) for _ in range(2*n)]
        for t in range(n):
            d[t][t] = d[n+t][n+t] = r[t]**2
            d[t][n+t], d[n+t][t] = y[t], -y[t]
            d[t][(t-1) % n] = sigma if t == 0 else -1
            d[n+t][n+(t+1) % n] = sigma if t == n-1 else -1
        z = tr(times(twist, *reversed(step)))
        assert z == det(d) > 0
        # Upper, separated contraction: det(D)*(D^-1)_{1,0}.
        cofactor = -det([row[:1]+row[2:] for row in d[1:]])
        numerator = tr(times(twist, *reversed(step[1:]), c,
                             step[0], transpose(c)))
        assert cofactor == numerator/(r[0]*r[1])
    print("Transfer, both seams, and separated upper insertion: exact")


def twist_identity():
    # Hop i has sign s_i. Arc i connects hops i-1 and i.
    # Its sign eta_i depends only on the sheet change. On a
    # C-odd arc impose s_{i-1}s_i = eta_i.
    for k in range(1, 5):
        choices = list(product((1, -1), repeat=k))
        for parity, eta, s in product(choices, repeat=3):
            odd = [j for j in range(k) if parity[j] == -1]
            if any(s[j-1]*s[j] != eta[j] for j in odd):
                continue
            hop = prod(parity[j]*parity[(j+1) % k]
                       for j in range(k) if s[j] == -1)
            assert hop == prod(eta[j] for j in odd)
    print("Closed-loop sign identity through four hops: exact")


def orientation_check():
    # Zero spatial momentum, n=1, gamma_0 = diag(1,-1), gamma_i = X
    # in each of two identical spin blocks. Basis b_+, l, b_-.
    a, b, d = F(1, 2**2), F(1, 13**2), F(1, 256**2)
    s = [[(a+b)/2, (a-b)/2, 0], [(a-b)/2, (a+b)/2, 0], [0, 0, d]]
    j = [[0, 0, -1], [0, 0, 0], [1, 0, 0]]
    # Mixed log-det derivative divided by kappa^2.
    h = -2*tr(times(s, j, s, j))
    assert h == 2*(a+b)*d > 0
    print("Positive zero-momentum Hessian / kappa^2, colors 3 and l:", h)


def electric_check():
    # Haar SU(3), a=V11 and b=V22. Conditional on column one,
    # E(|b|^2 | column one)=(1-|V21|^2)/2.
    a2, a4 = F(1, 3), F(1, 6)
    ab = (a2-(a2-a4)/2)/2
    moment2 = (2*a2)/2
    moment4 = F(3, 8)*(2*a4+4*ab)
    assert (moment2, moment4) == (F(1, 3), F(5, 16))
    # Polynomial monomials (r,s) denote O^r D^s. With partial O = D
    # and partial D = -O, G/i = -D partial + O/2.
    def g_over_i(r, s):
        terms = {(r+1, s): s+F(1, 2)}
        if r:
            terms[r-1, s+2] = -r
        return terms

    for r, s in product(range(5), repeat=2):
        og = {(i+1, j): v for (i, j), v in g_over_i(r, s).items()}
        go = g_over_i(r+1, s)
        assert og.get((r, s+2), 0) - go.pop((r, s+2)) == 1
        og.pop((r, s+2), None)
        assert og == go
    assert g_over_i(0, 0)[1, 0]*moment2 == F(1, 6)
    assert moment2 == F(1, 3)
    print("One-link Haar moments and electric sign: exact")


def margins():
    # Monotone majorants for 0 < tau,kappa <= 10^-6.
    tau = k = F(1, 10**6)
    x = 64  # exp(theta)
    s = F(3, 2) + F(256+x, 256*(256-x))
    row = 288*tau*x + 224*k*s/(1-12*k*s)
    assert 12*k*s < 1 and row < F(19, 1000) < F(1, 2)  # < log(2)
    assert 257 < 9*4*2**3  # sqrt(257)/(2*2^(3/2)) < 3
    d = 2*(6*tau+98*k)  # ||G Omega - i O Omega/2||
    c = 22*tau+112*k
    z = F(15, 52)
    v2 = z*F(5, 16)/(1-c)  # exp(c) <= 1/(1-c)
    c1 = (F(1, 8)-6*k)*(1-2*c)/9  # exp(-2c) >= 1-2c
    err = 6*k  # > 12*k/2^(3/2)
    assert c1-v2/16 > (F(9, 100)+err)**2
    upper, lower = F(289, 1000), F(288, 1000)
    assert (upper-d)**2 > F(1, 12)/(1-c)
    assert (lower+d)**2 < ((1-c)/3-F(1, 10**8))/4
    tail = d + F(1, 2*10**4)
    assert tail**2 < lower**2/10**6
    qmax = F(11, 10)
    assert 4*z < qmax**2
    assert F(9, 200)-qmax*tail > F(44, 1000) > upper*F(15, 100)
    assert F(15, 100)/(3*qmax) > F(45, 1000)
    assert v2 < F(301, 1000)**2
    assert F(9, 100)/(3*F(22, 7)*F(301, 1000)) > F(3, 100)
    print("Uniform margins: row < 0.019, response > 0.09, "
          "local transition > 0.15, normalized charge rate > 0.03")


if __name__ == "__main__":
    transfer_check()
    twist_identity()
    orientation_check()
    electric_check()
    margins()
