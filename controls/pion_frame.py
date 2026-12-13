"""Small exact-spectrum tests of PionGap compression on a slow/fast pair."""
from math import fsum, isclose, sqrt


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)


def pair(slow, fast, angle2):
    # T=diag(1/(1+slow),1/(1+fast)).  W=(cos,sin).
    lo, hi = 1/(1+slow), 1/(1+fast)
    u, v = 1-angle2, angle2
    # The optimal eps² is the squared norm of Q L^(-1/2).
    eps2 = v/slow + u/fast
    b, qtq = u*lo+v*hi, v*lo+u*hi
    c2 = u*lo**2+v*hi**2
    residual2 = u*v*(lo-hi)**2
    check(isclose(residual2, c2-b*b, abs_tol=5e-16), "C2-B²")
    check(residual2 <= eps2*(b-c2)+1e-15, "relative residual")
    check(residual2 <= eps2*b*(1-b)/(1+eps2)+1e-15, "rearranged residual")
    check(qtq <= eps2/(1+eps2), "complement")
    schur = residual2/(1-qtq)
    check(schur <= eps2*b*(1-b)+1e-15, "Schur loss")
    check(u >= 1-eps2*slow, "lower frame bound")

    def error(j):
        return fsum((u*lo**j, v*hi**j, -b**j))

    depths = list(range(1, 200)) + [2**p for p in range(8, 41)]
    worst = max(abs(error(j)) for j in depths)
    check(worst <= eps2/(2*sqrt(1+eps2)), "depth accumulation")

    # K=C*C is rank one, with top unit eigenvector (sqrt(u lo),sqrt(v hi))/sqrt(b).
    # At d=1-b, e=2d, compare with the true low eigenvector of I-T.
    d, e = 1-b, 2*(1-b)
    check(1-lo <= d and e < 1-hi, "deficit window")
    check(sqrt(v*hi/b) <= eps2*sqrt(d*e)/(e-d), "angle bound")
    return eps2, schur/(1-b), worst


if __name__ == "__main__":
    print("Slow eigenvalue, eps², relative Schur loss, largest sampled moment error")
    for slow in (1e-2, 1e-5, 1e-8):
        result = pair(slow, 1e4, 1e-3*slow)
        print(f"{slow:10.1e}", *(f"{x:12.5e}" for x in result))
    # Source countertest. A perfect residual on the fast vector alone
    # cannot certify the full space. The absent low vector has frame value zero.
    fast_readings = tuple((1/101)**j for j in range(3))
    check(fast_readings[2] == fast_readings[1]**2 and 1/(1+1e-8) > .99999,
          "undetected direction")
