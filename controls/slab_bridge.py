"""Small interacting checks for notes/slab-bridge.md. Python 3 and NumPy."""
from fractions import Fraction
from itertools import product
from math import atanh, sqrt

import numpy as np


def projection(spins, probability, keep):
    # L^2 represented in orthonormal coordinates sqrt(probability) times values
    codes = sum((spins[:, j] > 0).astype(int) << j for j in keep)
    affinity = np.sqrt(probability)
    z = np.bincount(codes, weights=probability)
    law = affinity/np.sqrt(z[codes])
    return np.outer(law, law)*(codes[:, None] == codes[None, :])


def sum_gap(n, bonds, ends=None):
    s = np.array(list(product([-1, 1], repeat=n)))
    if ends is None:
        score = np.sum(s*np.roll(s, -1, axis=1)*bonds, axis=1)
    else:
        ext = np.column_stack((np.full(len(s), ends[0]), s, np.full(len(s), ends[1])))
        score = np.sum(ext[:, 1:]*ext[:, :-1]*bonds, axis=1)
    prob = np.exp(score)
    prob /= prob.sum()
    one = np.eye(len(s))
    all_sites = set(range(n))
    defects = [one-projection(s, prob, all_sites-{j}) for j in range(n)]
    h = sum(defects)
    return s, prob, defects, h, np.linalg.eigvalsh(h)[1]


def run():
    j, k = (atanh(.84)+atanh(.76))/2, (atanh(.84)-atanh(.76))/2
    for length in (2, 5):
        seq = (k, j)*3
        gaps = [sum_gap(length, seq[:length+1], ends)[-1]
                for ends in product((-1, 1), repeat=2)]
        if length == 2:
            assert max(abs(g-.2) for g in gaps) < 1e-12
        else:
            assert min(gaps) > .16
        print(length, "open gap minimum", min(gaps))
    weights = [5, 8, 9, 8, 5]
    c0 = sum(x*x for x in weights)
    c1 = sum(x*y for x,y in zip(weights, weights[1:]))
    b = (sum(weights)**2*Fraction(4, 25)/5-c0+c1)/c1
    assert b == Fraction(3, 160)
    q = sqrt(2/(2+b))
    floor = (3-sqrt(1+8*q))/4
    n = 8
    s, prob, defects, h, gap = sum_gap(n, (k,j)*4)
    assert abs(gap-.16) < 1e-12
    a = sum(sum(w*defects[(i+t) % n] for t,w in enumerate(weights))
            @sum(w*defects[(i+t) % n] for t,w in enumerate(weights))
            for i in range(n))
    assert np.linalg.eigvalsh(c1*h@h+(c0-c1)*h-a)[0] > -1e-9
    p = projection(s, prob, range(1, n, 2))
    qmat = projection(s, prob, range(0, n, 2))
    f = qmat@p
    assert np.linalg.eigvalsh(2*(p-f.T@f)-f.T@h@f)[0] > -1e-11
    v = (s[:,0]*s[:,2]-s[:,2]*s[:,4])*np.sqrt(prob)
    sweep = (p+qmat)/2
    losses = []
    for _ in range(32):
        v /= np.linalg.norm(v)
        losses.append(1-v@sweep@v)
        v = sweep@v
    assert min(losses) >= floor
    print("loss floor", floor, "32-step minimum", min(losses))

    # Each retained band has a face and an independent fair hidden bit.
    # A centred contrast on an even hidden bit is killed by P and kept by Q.
    avg = np.ones((2,2))/2
    full = (np.kron(p, avg)+np.kron(qmat, np.eye(2)))/2
    edge = np.kron(sweep, avg)
    interior = np.kron(qmat, np.eye(2)-avg)
    data = np.arange(2*len(prob), dtype=float) % 17
    x = y = data
    for i in range(1, 9):
        x, y = full@x, edge@y
        assert np.linalg.norm(x-y-2.**(-i)*(interior@data)) < 1e-10
    print("interior decomposition passed")


if __name__ == '__main__':
    run()
