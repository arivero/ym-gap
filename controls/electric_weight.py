"""Check the derivative of a predicted electric energy and its scalar symbol.

A finite three-site spin quadrature tests normalization, orientation and
the covariance term. No statistical estimate of the Wilson law is used.
"""
from itertools import product

import numpy as np

from spin_screening import rotation
from temporal_links import special_unitary
from wilson import adj, basis


def conditional_gradient():
    rng = np.random.default_rng(433913)
    links = np.asarray([[special_unitary(rng) for _ in range(3)] for side in range(2)])
    reps = [special_unitary(rng) for _ in range(3)]
    spins = np.array([v*np.exp(2j*np.pi*k/3) for v in reps for k in range(3)])
    v = spins[np.array(list(product(range(len(spins)), repeat=3)))]
    s = .71

    def mean(group):
        face = group[0]@np.roll(v, -1, axis=1)@adj(group[1])@adj(v)
        energy = (3-np.trace(face, axis1=-2, axis2=-1).real)/s**2
        w = np.exp(-energy.sum(axis=1))
        w /= w.sum()
        return w@energy[:, 0], w, energy[:, 0], face

    average, prob, y, w = mean(links)
    projected = (w-adj(w))/(2*s)
    tr = np.trace(projected, axis1=-2, axis2=-1)
    projected -= tr[:, :, None, None]*np.eye(3)/3
    reversed_field = -adj(v)@projected@v
    correction = 0.
    error = 0.
    for side, field in enumerate((projected, reversed_field)):
        for edge, gen in product(range(3), basis()):
            score = np.einsum("aij,ij->a", field[:, edge], gen.conj()).real
            direct = prob@score if edge == 0 else 0.
            change = prob@((y-average)*score)
            correction = max(correction, abs(change))

            def value(t):
                changed = links.copy()
                changed[side, edge] = rotation(t, gen)@links[side, edge]
                return mean(changed)[0]

            h = 2.e-5
            finite = s*(value(h)-value(-h))/(2*h)
            error = max(error, abs(finite-(direct-change)))
    assert correction > .01 and error < 2e-8
    print(f"Normalized gradient, max covariance term {correction:.7g}, error {error:.3g}")


def transverse_symbol():
    # A common nonzero midpoint frequency grid avoids a spatial zero atom.
    n = 20
    roots = np.exp(2j*np.pi*(np.arange(n)+.5)/n)-1
    a, b, c, time = np.ix_(*(abs(roots)**2 for _ in range(4)))
    spatial = a+b+c
    energy = spatial+time
    weight = time*(1-a/spatial)
    np.testing.assert_allclose(weight.mean()*8/6, 16/9, atol=1e-14)
    for t in (0., .1, 1., 5.):
        test = np.exp(-t*energy)
        np.testing.assert_allclose((weight*test).mean(), (energy*test).mean()/6,
                                   rtol=2e-14)
    p = roots[[2, 4, 8]][:, None]
    d = (adj(p)@p).item().real
    q = np.eye(3)-p@adj(p)/d
    for steps in (2, 7, 42):
        lazy = 1-d/12
        qj = np.eye(3)-p@adj(p)*sum(lazy**i for i in range(steps))/12
        np.testing.assert_allclose(qj@qj-q, (np.eye(3)-q)*lazy**(2*steps), atol=1e-14)
    print("Projection remainder, 16/9 norm and four electric heat weights pass")


if __name__ == "__main__":
    conditional_gradient()
    transverse_symbol()
