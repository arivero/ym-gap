#!/usr/bin/env python3
"""Lepton candidate from two antidiquarks. Exact occupation signs and color masses.

No elementary lepton modes enter the fermion calculation. The bosonic-frame
calculation treats its triplet columns as commuting fields, a separate model.
"""
from collections import Counter
from itertools import permutations, product
from math import sqrt

import numpy as np
from wilson import basis
from composite_charge import (SPIN, COLOR, VAC, SLOTS, action, dagger, add,
                              scale, inner, same, pair, baryon, meson)

QUARKS = "udscbt"
MODES = QUARKS+"UDSCW"  # W is another orbital of U in one test


def norm2(v):
    return inner(v, v).real


def close(x, y):
    np.testing.assert_allclose(x, y, atol=2e-12, rtol=2e-12)


def mul(a, b):
    return [(g*h, op+op2) for g, op in a for h, op2 in b]


def total(labels):
    return [(1., (('+', f, c, t), ('-', f, c, t)))
            for f, c, t in product(labels, COLOR, SPIN)]


def four(c, w="U"):
    # The two minus signs from reversing the two creation pairs cancel.
    out = []
    for a, b in permutations(i for i in COLOR if i != c):
        eps = 1 if (a-c) % 3 == 1 else -1
        word = mul(dagger(pair(w, 'D', a)), dagger(pair(w, 'S', b)))
        out.extend((eps*g, op) for g, op in word)
    return out


def endpoint(f, s, w="U"):
    return action([(g/sqrt(6), (('+', f, c, s),)+op)
                   for c in COLOR for g, op in four(c, w)], VAC)


def generator(alpha, w, v="U", blocking=False):
    first = [(-g, (('+', v, c, alpha),)+op) for c in COLOR
             for g, op in pair('d', 's', c)]
    # Correct the norm exactly when the spectator repeats a pair flavor.
    delta = sqrt(2/3)-1
    norm = [(1-2*delta, ())]+[(delta*g, ops) for g, ops in total("ds")]
    first = mul(first, norm)
    second = [((2*alpha-1)*g/sqrt(2), op+(('-', v, c, 1-alpha),))
              for c in COLOR for g, op in four(c, w)]
    if blocking:
        # A local number correction on the designated one-spectator blocks.
        # This version makes no claim to a zero square on all other sectors.
        h = [(1., ())]+[(-.5*g, ops) for g, ops in total("DS")]
        return mul(first+second, h)
    return first+second


def obstruction():
    kk = [action(four(c), VAC) for c in COLOR]
    close([[inner(a, b) for a in kk] for b in kk], 2*np.eye(3))
    # Integer multiplicity check on coefficients *before* normalizing. We
    # scale the two factors K by 4 and multiply by a unit spectator.
    raw = [(4*g, op+(('-', 'U', c, 1),)) for c in COLOR for g, op in four(c)]
    ket = action([(4*g, (('+', 'b', 0, 0),)+op) for g, op in four(0)], VAC)
    result = action(raw, ket)
    counts = Counter(abs(a) for a in result.values())
    assert counts == {1: 92, 2: 16, 3: 4}
    close(norm2(result), 192.)
    for v, eta in (("U", 1.), ("C", 0.)):
        for t in SPIN:
            f = generator(t, "U", v)
            for spectator in QUARKS[:-1]:
                y = meson(spectator, v, 0, 1-t)
                ell = endpoint(spectator, 0)
                same(action(f, y), scale(1-2*t, ell))
                close(norm2(action(f, action(f, y))), 3*eta**2/16)
            close(norm2(action(dagger(f), endpoint("b", 0)))-1., eta**2)
    # Continuous real mixture v=cos(phi) U + sin(phi) C. Both legs are
    # linear for real coefficients. The intermediate meson uses v as well.
    for a in (-.8, .25, .6):
        b = sqrt(1-a*a)
        q = [(u*g, s) for u, v in ((a, "U"), (b, "C"))
             for g, s in generator(0, "U", v)]
        ket = add(scale(a, meson("d", "U", 0, 1)), scale(b, meson("d", "C", 0, 1)))
        close(norm2(action(q, action(q, ket))), 3*a*a/16)
    print("Pauli contractions   multiplicities 92, 16, 4   squared leakage 3|<v,w>|^2/16")


def blocks(w, blocking=False):
    q = [generator(t, w, blocking=blocking) for t in SPIN]
    qs = q+list(map(dagger, q))
    for f in QUARKS[:-1]:
        rho = sqrt(1.5 if f in "ds" else 1.)
        bv = [scale(1/rho, baryon(f, 'd', 's', s)) for s in SPIN]
        mv = {(s, t): meson(f, 'U', s, t) for s, t in product(SPIN, repeat=2)}
        lv = [endpoint(f, s, w) for s in SPIN]
        states = bv+list(mv.values())+lv
        close([[inner(v, u) for v in states] for u in states], np.eye(8))
        # Checking each exact image includes any components outside the block.
        for alpha in SPIN:
            a, at = qs[alpha], qs[alpha+2]
            for s in SPIN:
                same(action(a, bv[s]), mv[s, alpha])
                same(action(at, bv[s]), {})
                same(action(a, lv[s]), {})
                same(action(at, lv[s]), scale(1-2*alpha, mv[s, 1-alpha]))
                for t in SPIN:
                    same(action(at, mv[s, t]), bv[s] if t == alpha else {})
                    same(action(a, mv[s, t]), scale(t-alpha, lv[s]))
        images = [[action(op, u) for u in states] for op in q]
        rep = np.array([[[inner(v, u) for u in cols] for v in states]
                        for cols in images])
        for a, b in product(SPIN, repeat=2):
            close(rep[a]@rep[b]+rep[b]@rep[a], 0.)
            close(rep[a]@rep[b].conj().T+rep[b].conj().T@rep[a], (a == b)*np.eye(8))
    print(f"Five complete blocks   w={w}   number correction={blocking}")


def color():
    rng = np.random.default_rng(20261216)
    T = -1j*basis()/np.sqrt(2)
    for k in range(25):
        x = rng.normal(size=(3, 2))+1j*rng.normal(size=(3, 2))
        if k == 0:
            x[:, 1] = x[:, 0]
        if k == 1:
            x = np.eye(3, dtype=complex)[:, :2]
        gram = x.conj().T @ x
        b, a = np.linalg.eigvalsh(gram)
        line = np.cross(x[:, 0], x[:, 1])
        strength = np.vdot(line, line).real
        close(strength, a*b)
        color_mass = 2*np.einsum("ab,ibc,jca->ij", x@x.conj().T, T, T).real
        vals = np.linalg.eigvalsh(color_mass)
        delta = np.sqrt(a*a-a*b+b*b)
        pred = [(a+b-delta)/3, (a+b+delta)/3]+2*[a/2, b/2, (a+b)/2]
        close(vals, np.sort(pred))
        close(3*vals[0]*vals[-1], strength)
    # All charges in thirds.
    for q in (2, -1):
        dress = np.array([q, q, q])-[-1, -1, 2]
        close(dress/3, [1., 1., 0.] if q == 2 else [0., 0., -1.])
    close((np.ones(3)-[-2, -2, 4])/3, [1., 1., -1.])
    for f in QUARKS:
        v = lambda i: np.eye(6)[QUARKS.index(i)]
        u, d, s = map(v, "uds")
        lower = -u-d-s
        close(v(f)+d+s+2*lower, v(f)-(u+d)-(u+s))
    print("Color masses   all eight modes and the lepton norm identity agree")


def weak_sources():
    # A,D are dotted left-antiquarks, U,V,S are charge conjugates of
    # right-handed quarks. j,k,b,l,m are the right d,s,b,u,c spinors.
    # Treat a polynomial in the components as an exterior tensor.
    labels = "ADUVSudcsjkblmGEQz"  # G,E,Q are the intermediate anti-u_R, anti-u_L, anti-d_L
    SLOTS.clear()
    SLOTS.update({label: i for i, label in enumerate(product(labels, COLOR, SPIN))})
    ysix = dict(zip(labels, (-1, -1, -4, 2, 2, 1, 1, 1, 1, -2, -2, -2, 4, 4, -4, -1, -1, -2)))
    raise_op = [(z, (('+', f, c, r), ('-', k, c, r)))
                for f, k, z in [('u', 'd', 1), ('c', 's', 1), ('D', 'A', -1), ('Q', 'E', -1)]
                for c, r in product(COLOR, SPIN)]
    lower_op = dagger(raise_op)

    def form(f, anti, spin, exchange=False, weight=1, operators=False):
        # Both singlet spin pairs have a factor 1/2. Keep the signs on
        # reversing creation order with dagger(pair).
        out = []
        for a, b, c in permutations(COLOR):
            eps = 1 if (b-a) % 3 == 1 else -1
            X = [(-g, op) for g, op in dagger(pair('A', 'D', a))]
            if exchange:
                Y = [(z*(1-2*u)/2,
                      (('+', 'S', j, spin), ('+', anti, i, u), ('+', f, c, 1-u)))
                     for i, j in permutations(k for k in COLOR if k != b)
                     for z in [1 if (i-b) % 3 == 1 else -1] for u in SPIN]
            else:
                Y = [(-g, op+(('+', f, c, spin),))
                     for g, op in dagger(pair(anti, 'S', b))]
            out += [(eps*weight*g, op) for g, op in mul(X, Y)]
        return out if operators else action(out, VAC)

    def charges(ket, y, check_r=True):
        assert norm2(ket) > 0
        for word in ket:
            names = [name for (name, _, _), index in SLOTS.items() if word >> index & 1]
            assert sum(ysix[n] for n in names) == y
            if check_r:
                assert sum(1 if n.islower() else -1 for n in names) == -3

    all_states = []
    for spin in SPIN:
        doublets = [(form(i, 'U', spin), form(j, 'U', spin))
                    for i, j in [('u', 'd'), ('c', 's')]]
        doublets += [(form('b', 'D', spin, True), form('b', 'A', spin, True, -1))]
        singlets = ([form(f, 'U', spin) for f in "jkb"]
                    + [form(f, 'U', spin) for f in "lm"]+[form('b', 'V', spin)])
        for up, down in doublets:
            same(action(raise_op, down), up)
            same(action(lower_op, up), down)
            same(action(raise_op, up), {})
            same(action(lower_op, down), {})
            for state in [up, down]:
                charges(state, -3)
                all_states.append(state)
        for i, s in enumerate(singlets):
            charges(s, -6 if i < 3 else 0)
            same(action(raise_op, s), {})
            same(action(lower_op, s), {})
            all_states.append(s)
        a = form('d', 'U', spin)
        b = form('d', 'U', spin, True)
        close(abs(inner(a, b))**2/(norm2(a)*norm2(b)), .25)
    gram = np.array([[inner(a, b) for a in all_states] for b in all_states])
    assert np.linalg.matrix_rank(gram) == 24
    print("Three doublets and six weak singlet sources   spin Gram rank 24")

    # A single pair of spinor maps for the six members, including the third
    # row where the weak action sits on the intermediate antiquark.
    def weak_q(a):
        # z is a second orbital of the right strange field in the third pair.
        first = [(-g*sgn, (('+', anti, c, a),)+ops)
                 for f, h, anti, sgn in [('j', 'k', 'G', 1), ('u', 'z', 'Q', 1),
                                         ('d', 'z', 'E', -1)]
                 for c in COLOR for g, ops in pair(f, h, c)]
        second = []
        for i, j, c in permutations(COLOR):
            eps = 1 if (j-i) % 3 == 1 else -1
            X = dagger(pair('A', 'D', i))
            Y = dagger(pair('U', 'S', j))
            second += [(eps*(2*a-1)*g/sqrt(2), op+(('-', 'G', c, 1-a),))
                       for g, op in mul(X, Y)]
        third = []
        for anti, l in [('Q', 'D'), ('E', 'A')]:
            for spin in SPIN:
                # The signs on the two conjugate weak doublets multiply to +.
                ket = form('b', l, spin, True, operators=True)
                bra = dagger([(1/sqrt(3), (('+', 'b', c, spin), ('+', anti, c, 1-a)))
                              for c in COLOR])
                third += [((1-2*a)*g/sqrt(6), op) for g, op in mul(ket, bra)]
        return first+second+third

    # Compile an occupancy precondition for a normal-ordered operator.
    def compile_op(word):
        return [(sum(1 << SLOTS[f, c, t] for sign, f, c, t in ops if sign == '-'),
                 (g, ops)) for g, ops in word]

    def apply_q(compiled, v):
        return add(*(action([term for need, term in compiled if mask & need == need],
                            {mask: coeff}) for mask, coeff in v.items()))

    q = [weak_q(a) for a in SPIN]
    maps = [compile_op(op) for op in q+list(map(dagger, q))]
    upper_block = []
    for f, weak, left in [('u', 1, True), ('d', -1, True), ('c', 1, True),
                          ('s', -1, True), ('b', 1, False), ('b', -1, False)]:
        upper = weak == 1
        anti = 'G' if left else ('Q' if upper else 'E')
        sign = 1 if left or upper else -1
        bary_flavors = ('j', 'k') if left else (('u' if upper else 'd'), 'z')
        b = [baryon(f, *bary_flavors, s) for s in SPIN]
        mid = {(s, t): scale(sign, meson(f, anti, s, t))
               for s, t in product(SPIN, repeat=2)}
        l = [scale(sign/sqrt(6), form(f, 'U' if left else ('D' if upper else 'A'),
                                     s, not left)) for s in SPIN]
        block = b+list(mid.values())+l
        if upper:
            upper_block = block
        else:
            for vu, vd in zip(upper_block, block):
                same(action(raise_op, vd), vu)
                same(action(lower_op, vu), vd)
        for s in SPIN:
            for v in [b[s], mid[s, 0], mid[s, 1], l[s]]:
                close(norm2(v), 1)
                charges(v, -3, check_r=False)
                same(action(raise_op if upper else lower_op, v), {})
            for alpha in SPIN:
                a, at = maps[alpha], maps[2+alpha]
                same(apply_q(a, b[s]), mid[s, alpha])
                same(apply_q(at, b[s]), {})
                same(apply_q(a, l[s]), {})
                same(apply_q(at, l[s]), scale(1-2*alpha, mid[s, 1-alpha]))
                for t in SPIN:
                    same(apply_q(a, mid[s, t]), scale(t-alpha, l[s]))
                    same(apply_q(at, mid[s, t]), b[s] if t == alpha else {})
    print("All six weak components   one anti-uds charge   exact forward and adjoint actions")


def bands():
    """Lower costs in (23) by rational inequalities. Constants in (21)."""
    from fractions import Fraction as F
    from box_purity import log_bounds

    t = F(1, 10**6)
    # Check the monomial multiplicities entering K_I >= c O x O.
    # Trace around four oriented edges, 3^4 choices, 8 imaginary products.
    trace_norm = sum(F(1, 9) for _ in product(COLOR, repeat=4)
                     for b in product((0, 1), repeat=4) if sum(b) % 2)
    vector_norm = sum(1 for _ in product(SPIN, COLOR, COLOR)
                      for b in product((0, 1), repeat=3) if sum(b) % 2)
    assert trace_norm == vector_norm == 72
    # Lower theta, upper L, lower alpha. The exponential in c_F contributes
    # additively to log(2 U_F / c_F).
    theta = log_bounds(1/(32*t))[0]
    LB = log_bounds(2*trace_norm*18**2*(3/t)**4)[1]+204*t
    LO = log_bounds(8*3*vector_norm*9/t**3)[1]+55*t
    assert theta > F("10.3497") and LB < F("70.4073") and LO < F("51.0986")
    for kappa, count, h_min, b_min, o_min in [
            (t**2, 3, F("80.8136"), 66, 191),
            (t**6, 1, F("82.1999"), 75, 200)]:
        assert 5*48*kappa <= t
        h = count*log_bounds(1/(2*kappa)-3)[0]
        assert h > h_min > LB > LO > theta
        for L, minimum in [(LB, b_min), (LO, o_min)]:
            assert 4*theta*(h-L)**2 > minimum**2
        print(f"Odd threshold > {float(h_min)}   plaquette cost > {b_min}"
              f"   dressed vector cost > {o_min}")

def main():
    saved = SLOTS.copy()
    try:
        SLOTS.clear()
        SLOTS.update({label: i for i, label in enumerate(product(MODES, COLOR, SPIN))})
        obstruction()
        blocks("W")
        blocks("C")
        blocks("U", blocking=True)
        weak_sources()
    finally:
        SLOTS.clear()
        SLOTS.update(saved)
    color()
    bands()


if __name__ == "__main__":
    main()
