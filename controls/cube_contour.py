"""Group Fisher zeros of the transfer rings used in cube_zeros.py.

Run with Python 3 and NumPy. No Wilson partition data are supplied.
Independent of individual root locations and of the real-axis pressure formula.
"""
from math import exp, fsum, log, log1p, pi, sqrt
import numpy as np
from numpy.polynomial.legendre import leggauss


def kernel(w, m, order):
    """Return [log(1-w)+sum_{j=1}^m w^j/j]/w^m without large powers."""
    result = np.empty_like(w)
    outside = abs(w) >= .125**(1/m)
    v = w[outside]
    val = np.log(1-v)
    for j in range(1, m+1):
        val = val/v + 1/j
    result[outside] = val
    # For |w| < 1 substitute r = exp[-u/(m+1)] into
    # -w int_0^1 r^m/(1-wr) dr. The tail beyond u=50 is negligible.
    v = w[~outside]
    val = np.zeros_like(v)
    nodes, weights = leggauss(order)
    for j in range(10):
        for x, weight in zip(nodes, weights):
            u = 5*j + 2.5*(1+x)
            val += 2.5*weight*exp(-u)/(1-v*exp(-u/(m+1)))
    result[~outside] = -v*val/(m+1)
    return result


def integrand(z, n, beta, m, order):
    """H_m(z) times the signed logarithmic derivative, after bulk cancellation."""
    length = 4*n
    # v = tanh(z)^length, evaluated stably for both signs of Re z.
    sign = np.where(z.real >= 0, 1, -1)
    y = np.exp(-2*sign*z)
    lv = length*(np.log1p(-y)-np.log1p(y))
    # Make the real part via log1p of real numbers even at large Re z.
    lv.real = length/2*np.log1p(-4*y.real/abs(1+y)**2)
    v = np.exp(lv)
    dlv = length*4*sign*y/(1-y*y)
    # Combine the powers before exponentiation, including close to the origin.
    w = beta/z
    f = kernel(w, m, order)
    return (384*n**3 * np.exp(lv+m*np.log(w)) * f * dlv
            * (-np.expm1(lv))/((1+v)*(1+v*v)))


def quadrature(lo, hi, cells, order):
    nodes, weights = leggauss(order)
    dx = (hi-lo)/cells
    points = lo + (np.arange(cells)[:, None]+(1+nodes)/2)*dx
    return points.ravel(), np.tile(weights*dx/2, cells)


def contour(n, beta, m, eta, order):
    halfwidth = beta+1
    x, wx = quadrature(-halfwidth, halfwidth, 2*int(10*halfwidth+1), order)
    y, wy = quadrature(0., eta, 2, order)
    z = np.concatenate((x+1j*eta, -halfwidth+1j*y, halfwidth+1j*y))
    w = np.concatenate((-1j*wx, wy, -wy))/pi
    values = w*integrand(z,n,beta,m,order)
    return fsum(values.real), fsum(abs(values))


def run(n, beta, m=None):
    s = 8*n*exp(-2*beta)
    if m is None:
        m = round(2*beta*s)
    eta = 1/(2*sqrt(s))
    assert 0 < m < 4*n and eta < pi/4
    estimate, cost = contour(n,beta,m,eta,24)
    coarse, _ = contour(n,beta,m,eta,16)
    y = exp(-2*beta)
    v = exp(4*n*(log1p(-y)-log1p(y)))
    exact = 192*n**3*(2*log1p(v)-log1p(v*v))
    print(f'{n:7d} {beta:10.7f} {m:4d} {estimate:15.10g} {exact:15.10g}'
          f' {cost:12.5g} {abs(estimate-exact):10.3g} {abs(estimate-coarse):10.3g}')
    error = 1e-5 if m == 1 else 1e-9
    assert abs(estimate-exact) < error and abs(coarse-exact) < error
    if m > 1:
        assert cost < 2
    return estimate


if __name__ == '__main__':
    print("      n       beta    m        integral          direct       L1 sum     error    change")
    fixed = -log(.16)
    for side in [112,114]:
        run(side, fixed, 1)
        value = run(side, fixed)
        assert (value < log(20/19)) == (side == 114)
    for side in [128, 512, 2048, 8192, 32768, 131072, 524288]:
        run(side, .5*log(8*side/log(384*side**3/.05)))
