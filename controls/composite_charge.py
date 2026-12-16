#!/usr/bin/env python3
"""Rest-frame test for notes/composite-charge.md. No fitted transition weights."""
from collections import defaultdict
from itertools import permutations, product
from math import exp, isclose, sqrt

SPIN = range(2)
COLOR = range(3)
EPS = ((0, 1, 1), (1, 0, -1))
SLOTS = {(f, a, r): i for i, (f, a, r) in enumerate(
    product("udsbUScelv", COLOR, SPIN))}
VAC = {0: 1.}


def action(word, state):
    """Strings are left-to-right operator products. A minus sign annihilates."""
    out = defaultdict(complex)
    for coeff, ops in word:
        for ket, weight in state.items():
            value = coeff * weight
            mask = ket
            for sign, f, a, spin in reversed(ops):
                bit = 1 << SLOTS[f, a, spin]
                if bool(mask & bit) != (sign == '-'):
                    break
                if (mask & (bit-1)).bit_count() % 2:
                    value = -value
                mask ^= bit
            else:
                out[mask] += value
    return {k: v for k, v in out.items() if abs(v) > 1e-13}


def dagger(word):
    return [(g.conjugate(), tuple(('+' if s == '-' else '-', f, a, t)
                                 for s, f, a, t in reversed(ops)))
            for g, ops in word]


def add(*states):
    out = defaultdict(complex)
    for state in states:
        for ket, a in state.items():
            out[ket] += a
    return {k: v for k, v in out.items() if abs(v) > 1e-12}


def scale(a, state):
    return {k: a*v for k, v in state.items() if abs(a*v) > 1e-12}


def inner(left, right):
    return sum(v.conjugate()*right.get(k, 0) for k, v in left.items())


def same(a, b):
    diff = add(a, scale(-1, b))
    assert not diff, diff


def pair(j, k, a):
    return [(color*spin/2, (('-', j, b, s), ('-', k, c, t)))
            for b, c in permutations([i for i in COLOR if i != a])
            for s, t, spin in EPS
            for color in [1 if (b-a) % 3 == 1 else -1]]


def baryon(r, j, k, s):
    row = [(g/sqrt(3), (('-', r, a, s),)+ops)
           for a in COLOR for g, ops in pair(j, k, a)]
    return action(dagger(row), VAC)


def meson(r, anti, s, t):
    return action([(1/sqrt(3), (('+', r, a, s), ('+', anti, a, t)))
                   for a in COLOR], VAC)


def lepton(r, s):
    return action([(1, (('+', r, 0, s),))], VAC)


def charge(alpha):
    word = []
    for j, k, anti in [('d', 's', 'U'), ('u', 'd', 'S')]:
        word.extend([(-sqrt(2/3)*g, (('+', anti, a, alpha),)+ops)
                     for a in COLOR for g, ops in pair(j, k, a)])
    for r, anti, ell in [('d', 'U', 'e'), ('s', 'U', 'l'), ('d', 'S', 'v')]:
        word.extend([((1-2*alpha)/sqrt(3),
                      (('+', ell, 0, s), ('-', anti, a, 1-alpha), ('-', r, a, s)))
                     for a, s in product(COLOR, SPIN)])
    return word


def check_gram():
    labels = [(r, i, s) for r in 'dsb' for i in 'dsb' for s in SPIN]
    complement = dict(d='sb', s='bd', b='ds')
    states = {(r, i, s): baryon(r, *complement[i], s) for r, i, s in labels}
    for l, k in product(labels, repeat=2):
        r, i, s = l
        rp, ip, sp = k
        expected = 1.5*(l == k)-.5*(s == sp and r == i and rp == ip)
        assert abs(inner(states[l], states[k])-expected) < 1e-13

    # F = [e_1^T; e_2^T], Y = F^T. Verify the sharp bound on Q_up^2.
    a = [(g, (('+', anti, color, 0),)+ops)
         for anti, pairname in [('U', 'sb'), ('c', 'bd')]
         for color in COLOR for g, ops in pair(*pairname, color)]
    b = [(sgn/sqrt(6), (('+', 'e', 0, 0), ('-', anti, color, t), ('-', r, color, s)))
         for (anti, r), color, (s, t, sgn) in product(
             [('U', 'd'), ('c', 's')], COLOR, EPS)]
    backward = dagger(a+b)
    image = action(backward, action(backward, lepton('e', 0)))
    assert abs(inner(image, image)-.5) < 1e-13
    print("Three-quark Gram matrix and sharp spin-zero obstruction agree")


def check_block():
    qs = [charge(s) for s in SPIN]
    qd = list(map(dagger, qs))
    for spectator, j, k, anti, ell in (
            ('d', 'd', 's', 'U', 'e'), ('s', 'd', 's', 'U', 'l'),
            ('d', 'u', 'd', 'S', 'v')):
        baryons = [scale(sqrt(2/3), baryon(spectator, j, k, s)) for s in SPIN]
        mesons = {(s, t): meson(spectator, anti, s, t) for s, t in product(SPIN, repeat=2)}
        leptons = [lepton(ell, s) for s in SPIN]
        vecs = baryons + list(mesons.values()) + leptons
        for state in vecs:
            assert abs(inner(state, state)-1) < 1e-13
            for a, b in product(SPIN, repeat=2):
                same(add(action(qs[a], action(qs[b], state)),
                         action(qs[b], action(qs[a], state))), {})
                same(add(action(qs[a], action(qd[b], state)),
                         action(qd[b], action(qs[a], state))),
                     state if a == b else {})
                # Q^2_beta = -eps_{beta gamma} (Q^1_gamma)^dagger, phase zero.
                sec = [(g*(2*b-1), ops) for g, ops in qd[1-b]]
                same(add(action(qs[a], action(sec, state)),
                         action(sec, action(qs[a], state))),
                     scale(b-a, state))
        for s, a in product(SPIN, repeat=2):
            same(action(qs[a], baryons[s]), mesons[s, a])
            same(action(qs[a], mesons[s, 1-a]), scale(1-2*a, leptons[s]))
        p = scale(1/sqrt(2), add(mesons[0, 1], scale(-1, mesons[1, 0])))
        v = scale(1/sqrt(2), add(mesons[0, 1], mesons[1, 0]))
        strengths = [inner(z, z) for z in
                     [action(qs[0], x) for x in (p, v, mesons[0, 0], mesons[1, 1])]]
        assert max(abs(u-vv) for u, vv in zip(strengths, (.5, .5, 0., 1.))) < 1e-13
        for tau in (0., .1, 3.):
            initial = action(qs[0], baryons[1])
            evolved = add(scale(exp(-tau)*inner(p, initial), p),
                          scale(exp(-2*tau)*inner(v, initial), v))
            same(action(qs[0], evolved),
                 scale((exp(-2*tau)-exp(-tau))/2, leptons[0]))
    print("Three 8-state blocks: oscillator algebra, central extension and 1:3 strength pass")


def spectroscopy():
    e, mu = .51099895069, 105.6583755
    rows = [('Sigma-', 1197.449, 139.57039, 775.11, e),
            ('Xi-', 1321.71, 493.677, 891.88, mu),
            ('n', 939.56542194, 497.611, 895.56, 0.),
            ('Sigma- swap', 1197.449, 139.57039, 775.11, mu),
            ('Xi- swap', 1321.71, 493.677, 891.88, e)]
    print("MeV            offset   centroid defect   raw RMS   shifted RMS")
    for label, b, p, v, l in rows:
        center = (b-l)/2
        diff = (p+3*v)/4-(b+l)/2
        residual = diff**2+3*(p-v)**2/16
        for x in (0., center, -100.):
            direct = sum((b-m-x)**2+(m-l-x)**2 for m in (p, v, v, v))/8
            assert isclose(direct, (x-center)**2+residual, rel_tol=1e-13)
        print(f"{label:13} {center:8.3f} {diff:14.3f} "
              f"{sqrt(center**2+residual):12.3f} {sqrt(residual):11.3f}")
    print(f"Shared offset test: {(1321.71-1197.449)-(mu-e):.4f} MeV, "
          f"interchanged {(1321.71-1197.449)+(mu-e):.4f} MeV")


if __name__ == "__main__":
    check_gram()
    check_block()
    spectroscopy()
