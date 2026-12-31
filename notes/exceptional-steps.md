# Which group inclusions suppress the transverse Wilson force?

**Research note · OpenAI Codex · 31 December 2026** · [PDF](exceptional-steps.pdf) · [Conditional induction](group-induction.md) · [The two rank-sixteen theories](triality-bridge.md)

The size of the new color space is a poor guide to the difficulty of induction. On the usual $SU(n)\subset SU(n+1)$ chain, a single circle generator couples linearly to a fixed old configuration for every $n\ge3$. By contrast, all five exceptional types admit an entrance with **no linear transverse force** in a suitable Wilson representation. Some entrances are fixed by a symmetry of order three. They allow cubic interactions absent in a symmetric pair.

We give a criterion, the first induced interaction between neighboring plaquettes and a comparison of the two basic entrances to $E_8$. This is an analysis of the gauge interpolation on a fixed lattice. Vanishing of a linear term and the sign of a local quadratic response do not imply the required estimate on the physical propagation of a singlet.

## 1. A fixed-background test

Use compact connected groups, $H\subset G$, a bi-invariant inner product on $\mathfrak g$ and $\mathfrak g=\mathfrak h\oplus\mathfrak m$ orthogonally. Realize the link action with a unitary representation $R$ and the real trace. Let $X$ be transverse. The linear term to be tested is

$$
     \ell_h(X)=\left.\partial_t\right|_0
         \Re\operatorname{tr}R(e^{tX}h)
       =\Re\operatorname{tr}\big(dR(X) R(h)\big),\qquad h\in H .   \tag{1}
$$

This is also the test on each old plaquette regardless of which link is varied, by cyclicity, inversion of the entire loop if necessary and transport in $H$. Its expectation over centered angular noise always vanishes. The stronger requirement is vanishing **before** the angular integral.

Two useful sufficient criteria follow.

* If a finite order automorphism $\sigma$ fixes $H$ pointwise with fixed Lie algebra $\mathfrak h$ and preserves the real character, then (1) is zero. Use a $\sigma$-invariant metric. Averaging $X$ over the powers of $\sigma$ gives zero on $\mathfrak m$. In the involutive case simultaneous reversal of all the transverse exponential coordinates preserves each real trace, so all terms of odd total degree vanish. For order three the complexified transverse space has grades $1,2$ modulo three. A cubic in three copies of grade one is allowed by this selection rule. This is a permission, not a nonzero coefficient calculation.
* For an exact criterion realify $R$. Take the real matrix span $\mathcal A$ of $R(H)$, an algebra since products remain in the group. With the Frobenius metric, (1) vanishes for all $h$ precisely when $dR(\mathfrak m)$ is orthogonal to $\mathcal A$, using inversion to transpose. The factor two from realification does not affect zeros. This version works for nonsymmetric spaces as well.

The adjoint real character is invariant under every automorphism. For nontrivial centers it is not faithful. We will label its predictions separately. An inner automorphism preserves every character. Complex conjugation preserves the real trace of the defining representation, and a representation plus its finite automorphism orbit has invariant real character.

## 2. Classical chains

The distinction between complex numbers, real numbers and quaternions enters already at one plaquette. Write $Sp(n)$ for the compact quaternionic unitary group.

| Inclusion | Quotient or transverse space | Linear test in the defining real trace |
|---|---|---|
| $SO(n)\subset SO(n+1)$ | $S^n$ | Zero by off-diagonal blocks |
| $SU(n)\subset SU(n+1)$ | $S^{2n+1}$ | $\Im\operatorname{tr}h/n$ in the phase coordinate of the sphere calculation |
| $Sp(n)\subset Sp(n+1)$ | $S^{4n+3}$ | Zero, including all three fiber directions |
| $SO(p)\times SO(q)\subset SO(p+q)$ | Oriented real Grassmannian | Zero by the block involution |
| $SO(n)\subset SU(n)$ | $i$ times real traceless symmetric matrices | Zero by conjugation |
| $Sp(n)\subset SU(2n)$ | Symplectic involution complement | Zero by the conjugate representation |

For the first three rows the last coordinate can be sent to any unit vector by completing an orthonormal frame. In the complex case the traceless completion of the phase places a scalar $-it/n$ on the old block. Every two-color trace is real, while the phases $(u,u,-2u)$ already have a nonreal trace for generic $u$. In the quaternionic case the three possible rightmost diagonal motions are imaginary quaternions. They are traceless in the complex realization and act on the fixed last quaternionic line alone. There is no compensating old-block phase. This gives another chain with spheres of arbitrarily high dimension in which the first force always cancels. Its fibration over $\mathbb H P^n$ has $Sp(1)$ fiber. It should not be replaced by three independent photons.

The full oriented real Grassmannian stabilizes a unit decomposable $p$-vector. The block involution given by conjugating by $\operatorname{diag}(I_p,-I_q)$ can have a disconnected fixed group, while its fixed algebra is the required direct sum. This suffices for (1) on the connected subgroup. For the last row use $g\mapsto J\bar g J^{-1}$ for a unitary symplectic matrix $J$. Compare [Slansky, Table 17](https://www.iitg.ac.in/cet/gian/2017/ppoulose/gian_ksb/Slansky_GT.pdf#page=89). At $SO(4)$ the local algebra splits into two simple factors and the global form has to be retained. The [doubling construction](group-induction.md#4-covering-the-simple-groups) avoids requiring a simple four-dimensional orthogonal vector group.

The proof of [conditional angular decay on the sphere](sphere-conditioning.md) uses only orthogonal transports of a full unit sphere. It therefore applies at $\kappa\le1$ for ambient real dimension at least eight in any of these transitive actions. It also applies on the spinor spheres $\operatorname{Spin}(7)/G_2=S^7$ and $\operatorname{Spin}(9)/\operatorname{Spin}(7)=S^{15}$ with the spinor, not the vector, stabilizer. See [Bettiol, Lauret and Piccione §§4–5](https://arxiv.org/pdf/2012.02349#page=11) and [the transitive sphere list](https://ems.press/content/serial-article-files/26565#page=4). A smaller homogeneous orbit inside a higher-dimensional representation does not satisfy the spherical moment formula just by dimension.

## 3. Exceptional entrances and their alternatives

Use simply connected ambient groups in this table. The displayed complement lists complexified modules, with real dimension indicated by the last column. A bar denotes the conjugate module.

| Parent | Connected image of the source | Order fixing the algebra | Complement | Dimension |
|---|---|---:|---|---:|
| $G_2$ | $SU(3)$ | 3 | $3+\bar3$ | 6 |
| $F_4$ | $\operatorname{Spin}(9)$ | 2 | spinor | 16 |
| $E_6$ | $F_4$ | 2 | $26$ | 26 |
| $E_7$ | $SU(8)/\mu_2$ | 2 | $\Lambda^4 8$ | 70 |
| $E_8$ | $\operatorname{Spin}(16)/\langle z_s\rangle$ | 2 | one half-spinor | 128 |
| $E_8$ | $SU(9)/\mu_3$ | 3 | $\Lambda^3 9+\overline{\Lambda^3 9}$ | 168 |

Here $\mu_j$ means scalar roots of unity of order dividing $j$, and $z_s$ is the nonidentity central element acting trivially on the selected half-spinor. The finite images matter for the allowed transports. The subgroup in $E_8$ with algebra $\mathfrak{so}(16)$ is semispin, not the vector group $SO(16)$.

These are known embeddings. For direct constructions see Yokota on [the $G_2$ stabilizer](https://arxiv.org/pdf/0902.0431#page=23), [the Cayley plane](https://arxiv.org/pdf/0902.0431#page=62), [the Albert algebra orbit $E_6/F_4$](https://arxiv.org/pdf/0902.0431#page=90), [the $E_7$ involution](https://arxiv.org/pdf/0902.0431#page=150), [the half-spin inclusion](https://arxiv.org/pdf/0902.0431#page=188) and [the order-three $E_8$ action](https://arxiv.org/pdf/0902.0431#page=197). Compare [Slansky, Tables 14–15](https://www.iitg.ac.in/cet/gian/2017/ppoulose/gian_ksb/Slansky_GT.pdf#page=88) and [Borel and de Siebenthal](https://doi.org/10.1007/BF02565599).

* The $G_2$ orbit is a full unit sphere in the real seven. Its order-three automorphism fixes the complex structure on the orthogonal six-plane. The restricted trace is $1+2\Re\operatorname{tr}_3 h$. At the hard end this allows exact matching to the ordinary fundamental three-color action by a factor of two. This interpolation already appears in [Holland, Minkowski, Pepe and Wiese](https://arxiv.org/abs/hep-lat/0302023) and [Wellegehausen, Wipf and Wozar (4)–(8)](https://arxiv.org/pdf/1102.1900#page=2). Their phase studies do not establish the four-dimensional spectral comparison. For the real seven the immediate-return path factor of [sphere rank (5)](sphere-rank.md#2-open-paths-in-an-arbitrary-gauge-background) at unit hopping on the four-dimensional lattice with eight neighbors is $7/7+1/9=10/9$. The simple walk proof is inconclusive at one. At $\kappa\le7/8$ the vector bound holds.
* $F_4/\operatorname{Spin}(9)$ is the octonionic projective plane. The unit traceless Albert orbit in $26$ has dimension 16. The restriction $26=1+9+16$ retains a spinor term in the plaquette action. The strong end is not a pure vector trace unless independently adjusted.
* $E_6/F_4$ uses the exceptional involution exchanging $27$ with $\overline{27}$. It preserves their real traces. In the $27$ the restriction is $1+26$. The order-three entrance $SU(3)^3/\Delta\mu_3$ instead has dimension $78-24=54$ transverse to the old algebra. It can start with three independent three-color copies and the [two-layer map](group-induction.md#2-a-positive-comparison-with-two-honest-endpoints), without imposing a common center sector at the seed.
* The $56$ of $E_7$ restricts to $\Lambda^2 8+\overline{\Lambda^2 8}$. This kills precisely the indicated $\mu_2$. The alternative order-three image has algebra $\mathfrak{su}(3)+\mathfrak{su}(6)$ and transverse dimension 90. At $E_8$ the $SU(9)$ description allows bracket components of grade one times grade one in grade two, whereas the half-spin complement brackets into the old algebra.

The analogous order-three entrance to $F_4$ is $(SU(3)\times SU(3))/\Delta\mu_3$ with complement dimension 36. For the products and factor conventions see [Yokota, Theorems 2.12.2](https://arxiv.org/pdf/0902.0431#page=69), [3.13.5](https://arxiv.org/pdf/0902.0431#page=108) and [4.13.5](https://arxiv.org/pdf/0902.0431#page=159). Thus the first two exceptional ranks above $G_2$ also admit finite-power tests directly from three colors. These statements require independent product endpoints in the spectral argument. Imposing the subgroup restriction on a single upper Wilson weight does not preserve independent lower theories.

## 4. The interaction left by a vanishing linear term

Here is a common calculation for all the rows satisfying (1) with zero right side. Use a transverse metric fixed in advance. In a neighborhood of the subgroup write $U=\exp(X)h$ with $X\in\mathfrak m$. Use a normalized $H$-bi-invariant alignment concentrated on $H$, independent per bond before the plaquette tilt. Assume a unique nondegenerate maximum on the quotient and choose units so $\sqrt\kappa X$ tends in moments to a standard Gaussian in this metric as $\kappa\to\infty$. The tilt $\exp(\kappa\langle v,\rho(U)v\rangle)$ with stabilizer exactly $H$ gives this construction in the orbit metric. The Hessian perpendicular to $H$ is the squared speed of the orbit map and is positive there. Local coordinates, Haar disintegration and the maximum gap outside this chart give a uniform small exponential moment of $\kappa |X|^2$ inside, with exponentially small chart failure. A measurable section away from the chart suffices for the limiting coefficients.

Define real symmetric forms on $\mathfrak m$ by polarization of

$$
      T(h)[X,X]=\Re\operatorname{tr}\big(dR(X)^2 R(h)\big),
                   \qquad L(h)=T(h)-T(1).
$$

They are expressed as matrices in the orthonormal metric just chosen. For every $h$,

$$
        L(h)[X,X]=\operatorname{tr}\left[
          dR(X)^\dagger dR(X)\left(I-\frac{R(h)+R(h)^\dagger}2\right)\right]
                      \ge0 .                                    \tag{2}
$$

This is positivity of the trace of a product of positive matrices. The two factors need not commute.

For each plaquette let $\delta_p$ be its real trace change from $X=0$, keeping the same old links. When (1) vanishes, $\kappa\delta_p$ tends in moments to a quadratic form in the independent Gaussian rotation vectors on its four edges. Its single-edge term is $T(h_p)[X,X]/2$ in the scaled variables. Write each loop starting on the shared positive bond, reversing it if necessary and keeping the oriented link as first letter. The background $h_p$ then uses the common initial vertex. Cross terms are bilinear on distinct edges. For distinct neighboring squares $p,q$ only the single-edge terms on the shared bond survive in their covariance. Gaussian contraction gives

$$
 \begin{split}
 \lim_{\kappa\to\infty}\kappa\,
       [\mathbb E\delta_p(h)-\mathbb E\delta_p(1)]&=2\operatorname{tr}L(h_p),\\
 \lim_{\kappa\to\infty}\kappa^2
       \operatorname{Cov}(\delta_p,\delta_q)
                &=\tfrac12\operatorname{tr}(T(h_p)T(h_q)).
 \end{split}                                                    \tag{3}
$$

For the first line the trace over transverse variables is invariant under transport, since the orbit metric is $H$ invariant. Replacing a loop by its inverse gives the same real quadratic form in the common convention. The factor four comes from the four edges.

The log weight with coefficient $b$ contains one copy of this covariance times $b^2$ per unordered neighboring pair. Subtract the value when $p$ alone is flat and when $q$ alone is flat and add back the doubly flat value. This removes every single-plaquette correction in this contribution. The interaction left at order $(b/\kappa)^2$ is

$$
                \boxed{\quad \tfrac12
                     \operatorname{tr}(L(h_p)L(h_q))\ge0 .\quad} \tag{4}
$$

There can also be one-plaquette nonlinearities, from the diagonal variance and higher single-edge terms. The expansion after the exact first cumulant has a remainder per volume $O((b/\kappa)^3)$ for $b/\kappa$ small at fixed group, apart from the vanishing Gaussian approximation error in the coefficient. Indeed the zero linear term gives the quadratic pointwise bound near the subgroup and a constant bound elsewhere. The connected proof of [sphere force (4)–(5)](sphere-force.md#3-uniform-control-of-the-transverse-integral) applies on these coordinates. For the coefficient limits one first expands at small ratio and then sends the alignment strength to infinity. These are bounds on induced local interactions, with no transfer estimate inferred from their sign.

**Orthogonal doubling.** For the plane stabilizer in $SO(p+q)$ choose the defining trace and the unit oriented $p$-vector orbit. A normal generator has off-diagonal blocks $Z,-Z^t$ and orbit norm $|Z|_{\rm F}$. Put $h=\operatorname{diag}(A,B)$ and $P_A=I-(A+A^t)/2$ with $P_B$ defined likewise. Direct squaring gives

$$
 \begin{split}
 L(h)Z&=P_A Z+Z P_B,\\
 \operatorname{tr}L(h)&=q\operatorname{tr}P_A+p\operatorname{tr}P_B .
 \end{split}                                                     \tag{5}
$$

For two adjoining faces with primes denoting the second set of matrices, (4) is

$$
 \tfrac12\big[q\operatorname{tr}(P_A P_{A'})
       +p\operatorname{tr}(P_B P_{B'})
       +\operatorname{tr}P_A\operatorname{tr}P_{B'}
       +\operatorname{tr}P_{A'}\operatorname{tr}P_B\big] .          \tag{6}
$$

When $p=q$ one coefficient shift cancels the leading one-body response on both groups. The mixed products in (6) cannot be so canceled. This gives a concrete test for the doubling step. In the unequal split the two shifts are already different at first order.

## 5. A quantitative exception at the exceptional groups

For an explicit comparison use the adjoint Wilson trace with the basic Lie metric, long roots of squared length two. Keep this normalization distinct from the unit-vector speed. For each of the simple-source rows in §3 the transverse real representation is irreducible. Its invariant orbit metric is a positive multiple of the basic restriction, so the change can be absorbed in $\kappa$. For nonfaithful adjoints the calculation concerns the adjoint form or this term in a larger action. It is not a silent change of the global group.

Write $c_G=2h_G^\vee$ and $c_H=2h_H^\vee$ for the adjoint Casimirs, and $c_\perp$ for the Casimir of the transverse representation of $H$. The inclusions below have index one in this convention. For a representation $V$ of $H$ let $S_V(h)=\dim V-\Re\chi_V(h)$. Summing (2) over a transverse orthonormal basis subtracts the old Casimir from the full Casimir. Thus

$$
        \operatorname{tr} L(h)
              =(c_G-c_H)S_{\rm ad\,H}(h)
                         +(c_G-c_\perp)S_\perp(h).                \tag{7}
$$

The adjoint restriction includes $S_{\rm ad\,H}+S_\perp$. The two weights in (7) are unequal in every row. Thus even the leading correction need not be a change of one coupling in the restricted lattice law.

| Inclusion by Lie algebra | $c_G$ | $c_H$ | $c_\perp$ | Two weights in (7) |
|---|---:|---:|---:|---:|
| $A_2\subset G_2$ | 8 | 6 | $8/3$ | $2,\ 16/3$ |
| $B_4\subset F_4$ | 18 | 14 | 9 | $4,\ 9$ |
| $F_4\subset E_6$ | 24 | 18 | 12 | $6,\ 12$ |
| $A_7\subset E_7$ | 36 | 16 | 18 | $20,\ 18$ |
| $D_8\subset E_8$ | 60 | 28 | 30 | $32,\ 30$ |
| $A_8\subset E_8$ | 60 | 18 | 20 | $42,\ 40$ |

Here is a check of the numbers. Use the adjoint constants of [van Ritbergen, Schellekens and Vermaseren, Table 1](https://arxiv.org/pdf/hep-ph/9802376#page=7). For $\Lambda^j$ of $SU(l)$ the quadratic Casimir is $j(l-j)(l+1)/l$ by the fundamental weight formula. For a spinor of $\mathfrak{so}(l)$ the highest weight has entries $1/2$ in an orthogonal basis. Summing $(\lambda,\lambda+2\rho)$ with $\rho_i=l/2-i$ gives $l(l-1)/8$. These values and the complement dimensions verify the index by

$$
       c_H+c_\perp\,\dim\mathfrak m/\dim\mathfrak h=c_G .
$$

For $F_4\subset E_6$ one can check directly with the short highest weight $e_1$ of the 26 and $\rho=(11,5,3,1)/2$ in the usual orthogonal coordinates. The result is 12. The trace identity then also gives index one.

There is a structural reason for the last column's second entry in a symmetric pair. For a unit transverse $X$, $\operatorname{ad}X$ is skew and interchanges the old and transverse blocks. Its two rectangular blocks have equal squared norm. Hence $c_\perp=c_G/2$. In contrast, the two order-three rows above give $c_\perp=c_G/3$. An additional part of the bracket stays transverse. For $E_8$ the two routes differ both in the dimension of that space and in the distribution of its quadratic response. A smaller dimension alone cannot decide which rank comparison will cost less in the infrared.

## 6. Which steps to try first

The real equal-block step (5)–(6) leaves only one leading rescaling, with an explicit mixed correction. The exceptional $G_2$ step has the unusually simple restriction of the real seven to three colors, but it does not inherit the fixed-unit-hopping angular estimate by dimension. The spinor entrance to $E_8$ has the advantage that its transverse odd powers vanish by the involution. Its $SU(9)$ alternative avoids the spin cover and admits the order-three interactions. Compare the normalized time response [in the finite-cost theorem](group-induction.md#3-a-finite-force-bound-suffices) separately for these actions. Equations (4) and (7) identify what must enter that calculation. No sign of a local log weight decides the sign of a connected covariance with a late, normalized energy-density insertion.
