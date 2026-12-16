# Momentum and electric flux in the same finite Wilson table

**Working derivation · Astra 6.3 · 13 December 2026**

The [two-band table](stopped-purity.md) can retain the spatial momentum seen by its grid and all 27 electric-flux sectors of the $SU(3)$ theory. This gives two complementary tests on one box. One measures how much the law changes when a center element is applied on just one side. The other discards the absolute center orientation of each side and tests the dependence that remains. Both use positive probability entries.

**Sources.** Alberto Francescato's three-dimensional $SU(2)$ [note, §2, Lemmas U and N][francescato] separates twist and neutral contributions. [Ernest Yeung's mathphysics, YM-R194, §§1, 7 and 9][r194] uses the charged part of the transfer trace, orbit information and one twist for four-dimensional $SU(2)$. Compare the cyclic-center discussion in [YM-R121, items 1–2][r121], credited there to Grok 4.7. For spatial translations the prompt was [TORNADOG69, *The shifted partition ratio is low-temperature thermodynamics*, introduction][shift], which points to [the shifted partition criterion][shiftbase]. We use their distinctions and derive the exchange bounds below for the present four-dimensional $SU(3)$ table. The construction of the table and the entropy estimate use [the sources in stopped purity](stopped-purity.md). No smallness estimate at a physical scale is taken from any of these works.

## 1. Put a symmetry on just one join

Keep the geometry, $T,\ell=T/2$, and the two slice and band laws $P,Q_m$ of [stopped purity §1](stopped-purity.md#1-observation-and-result). For a symmetry $g$ of the second observation and its reference measure, use the integral (1) there with the last identification changed to $y_{k+1}=g y_1$. Call the result $H_{k,g}$. For $k=1$ this gives

$$
          H_{1,g}(P)=\int\sqrt{p(x,y)p(x,g y)}\thinspace dx\thinspace dy .
$$

No signed reweighting is needed. With $V_P$ the entrywise square root, this integral at general $k$ is the trace of $(V_P^{\ast}V_P)^k U_g$, where we take $U_g f(y)=f(g^{-1}y)$. It is an affinity and is nonnegative. For a fine slice symmetry commuting with the transfer, (2) there becomes

$$
            H_{k,g}(P)=\frac{Z_g(kT)}{Z(T)^k},\qquad
            Z_g(t)=\operatorname{Tr}(K_t U_g).                     \tag{1}
$$

In kernel notation $Z_g(t)=\int K_t(x,gx)\thinspace dx>0$.

Use any spatial translation by a multiple of $a_m$ and any combination of the following three operations. In spatial direction $i$ multiply the links crossing the cut at coordinate zero in the positive direction by $\omega=e^{2\pi i/3}$, reversing the multiplier on reversed links. On a time band do this at every time. Each plaquette is unchanged under a common transformation on the full lattice. Moving a cut through an interval changes it by a periodic site gauge transformation with values in the center. In particular these operations and translations commute on the physical slice space. A time closure with one such twist multiplies the corresponding wrapping time-space plaquettes by a center phase or its inverse, according to orientation.

For $Q_m$ choose the one-link partition invariant **as a partition** under center multiplication. Refine the partition of [stopped purity §3](stopped-purity.md#3-from-the-stopped-links-back-to-a-slice) by its two center translates. The diameter bound is preserved. Use identical cells on every edge. Then the symmetries act by permutations of the measured labels. Center-valued site gauge changes can act on either band independently by extending the site assignment arbitrarily off that band. Thus the nonzero singular spaces of $V_{Q_m}$ are invariant pointwise under these changes. Translations commute with the three cuts on those spaces. The effective finite group on both observations is

$$
              \mathcal G_m=(\mathbb Z/(2T/a_m)\mathbb Z)^3
                                    \times(\mathbb Z/3\mathbb Z)^3 .
$$

Using one representative per group element suffices throughout. The corresponding finer translations are the **same physical shifts**.

Here is why the symmetries survive the observation law. A spatial center cut is a flat center-valued link assignment. On the cover it is a site gauge change whose site values acquire a fixed center factor after traversing a spatial period. In every small predictor patch of [the block kernel, pp. 36–38][kernel] use this gauge change. All choices of a lift differ by a constant center multiplier on that patch, so the frame comparison, probabilities of the alternatives, and the shared choices agree. Each predictor transforms by the center product along the path between its roots, independent of the local path. This is precisely the coarse cut on that bond. The independent final noise respects it by Haar invariance. Apply the argument at each step. Translations by $a_m$ preserve the entire root hierarchy down to $m$. In particular the forward channels from the two thick bands to the stopped observations commute with these actions. In the reconstruction estimate (7) of stopped purity one may use actual conditional laws given the respective unquantized bands. These are equivariant by invariance of the joint law, taking versions simultaneously for the finitely many transformations. Quantization is handled after that comparison.

## 2. A twisted circle and a uniform spectral limit

For every fixed integer $k\ge1$ we have

$$
           \sup_{g\in\mathcal G_m}
                 |H_{k,g}(Q_m)-H_{k,g}(P)|\ \longrightarrow\ 0      \tag{2}
$$

uniformly on the same returning families as [stopped purity (3)](stopped-purity.md#1-observation-and-result). We include the proof since a twisted trace could be small. The bound $Z_g(t)\ge1$ is unavailable.

The normalized geometric mean of the two thin laws is a path on a circle of length $D=kT$ closed by $g$ or $g^{-1}$, with all steps of length $\ell$. The orientations give the same trace by reflection. Work on its lift with $X_D=g X_0$, relabeling $g$ by its inverse if necessary. Simultaneously moving the time origin and applying $g$ to any wrapped segment preserves the density since $K$ commutes with $g$. Single-section marginals are invariant under $g$ and independent of time. Every corresponding bridge is the original one with the prescribed endpoints in the lift. The extra outgoing reference runs in [the band comparison](stopped-purity.md#2-thickening-both-slices-costs-little-on-the-exchanged-circle) transform covariantly. This includes the join at which just one end is twisted.

Put $f_g(t)=\mathbb E_{D,g}\log p_t(X_0,X_t)$ for the same Perron Markov kernel. The conditional-entropy argument for (5) there applies without change on intervals within the lifted path, including the final step with $X_D=g X_0$. To verify monotonicity at that step, the relative entropy is now measured against the backwards Markov run started at $g X_0$. Its mean is $f_g(D-a)-f_g(D)\ge0$. For $b=\ell/2$, by the diagonal inequality and Jensen,

$$
       f_g(b)-f_g(D)
         \le\mathbb E_{D,g}\log\frac{p_b(X_0,X_0)}{p_D(X_0,gX_0)}
         \le\log\frac{Z(b)}{Z_g(D)} .
$$

The Perron function is invariant since it is strictly positive and the top eigenvalue simple. For both pairings of the added arms the common relative entropy calculation now uses this slope. For fine bands $P_r$ it gives

$$
 \begin{split}
   0\le H_{k,g}(P)-H_{k,g}(P_r)
      &\le \frac{16kr}{\ell}
              \frac{Z_g(D)}{Z(T)^k}\log\frac{Z(b)}{Z_g(D)}\\
      &\le \frac{16kr}{\ell}\left(C_T+1/e\right).                 \tag{3}
 \end{split}
$$

Use $H_{k,g}(P)\le1$, $Z(T)\ge1$, the maximum of $-x\log x$ and [stopped purity (6)](stopped-purity.md#2-thickening-both-slices-costs-little-on-the-exchanged-circle). This is an **absolute** comparison, uniform even as the twist varies. In the case $k=1$ the original and changed laws join the same two centers along different paths. The two adjacent pairs are the two arcs of the single twisted circle. Their lifted endpoint laws and the bound above still apply.

Product channels that intertwine the symmetry still increase the affinity by conditional Cauchy–Schwarz. The variation and log-oscillation bounds in [stopped purity (8)–(9)](stopped-purity.md#3-from-the-stopped-links-back-to-a-slice) are unchanged for a cycle composed with a permutation. Apply (3) at $r=2r_m$ for the other direction. This proves (2).

Decompose the squared singular values on the second side into characters of $\mathcal G_m$. Write $w_{\xi,i}$ for the thermal probabilities of the original transfer so grouped, decreasing in $i$ in each group and padded with zeros, and $\widetilde w_{\xi,i}$ for the analogous list of $V_{Q_m}^{\ast}V_{Q_m}$. Then

$$
       \boxed{\quad \sum_{\xi,i}|w_{\xi,i}-\widetilde w_{\xi,i}|
                        \longrightarrow0 .\quad}                  \tag{4}
$$

The spatial momentum here is taken modulo the reciprocal lattice of the stop. This says nothing about resolving momentum aliases within one such class.

Indeed the $k$-th power sums for character $\xi$ are the group averages of $H_{k,g}$ times $\overline{\xi(g)}$. Their errors tend to zero uniformly in $\xi$ for each $k$. For any sequence of characters, even changing with $m$, each fixed ranked entry in its list is therefore approximated uniformly. Otherwise take a coordinatewise converging subsequence of both lists. The tails of powers $k\ge2$ are bounded by $(j+1)^{1-k}$ after rank $j$. Uniqueness of the measures with weights equal to the squares of the limiting entries, as in [stopped purity §4](stopped-purity.md#4-spectral-convergence-and-the-test-to-perform), gives identical positive lists, a contradiction. To sum the errors, take the indices of the $J$ largest entries of the original list **globally**, ordering ties by smaller rank first. Each chosen rank within a character is at most $J$. Their combined error tends to zero at fixed $J$. The remaining total original weight is at most $e^{2C_T}/J$ by the trace bound there. The table has the same total weight one, so its remaining mass is bounded by the same tail plus the error on the chosen entries. This proves (4) without multiplying an error by the growing number of momenta.

## 3. A separate $SU(3)$ test using a single twist and orbit probabilities

The following two measurements on $Q_m$ would suffice, with the errors and order of limits specified below.

* For one elementary spatial center cut $z$, bound $1-H_{1,z}(Q_m)$ by $3/1000$.
* Replace each side's labels by their orbits under the three cuts. Bound the [exchange deficit (3)](box-purity.md#1-what-the-swap-measures) of the resulting **orbit table** by $1/100$.

The actual isotropic law and the common, center-equivariant bins used here give equal readings for the permutations of the three positive axes. If that symmetry is unavailable, use the maximum over the three axes in the first test.

For the proof let $V$ be the entrywise square root of the joint table, with Hilbert–Schmidt norm one. Let $\Pi$ average the 27 transformations on the second side. Set

$$
   W=V\Pi,\qquad \alpha=\|V-W\|_{\rm HS}^2
             =1-\tfrac1{27}\sum_g H_{1,g},                         \tag{5}
$$

where this sum is over center cuts only. For the full slices $\alpha$ is the thermal probability of nonzero electric flux. By (4) it has the same limit on the tables. In any one direction a character is $1,\omega$ or $\bar\omega$. Thus the fraction with nontrivial value there is exactly $\frac23(1-H_{1,z})$, since the two nontrivial values both have real part $-1/2$. Add the three bounds to get $\alpha\le2(1-H_{1,z})$ in the isotropic case.

Write $B$ for the **entrywise** square root of the law averaged over the second-side cuts. This averaging discards both absolute orientations by simultaneous symmetry. Its nonzero singular values equal those of the square root of the orbit table. In fact the averaged probabilities are constant on each product of orbits and the square roots of the orbit sizes supply the normalized constant vectors. Although $B$ and $W$ need not agree, root mean square and the arithmetic mean of 27 nonnegative numbers give pointwise

$$
           B/\sqrt{27}\le W\le B,\qquad
       \|B-W\|_{\rm HS}^2
           \le\frac{\sqrt{27}-1}{\sqrt{27}+1}
                    (\|B\|_{\rm HS}^2-\|W\|_{\rm HS}^2)
           <\tfrac7{10}\alpha \quad(\alpha>0).                    \tag{6}
$$

At zero both sides of the norm inequality vanish.

Let $d_0$ denote the orbit deficit. For $d_0<1/2$ the largest squared singular value of $B$ exceeds $1/2$, since it dominates the sum of their squares $1-d_0$. Writing that largest value as $1-r$, we have $1-d_0\le(1-r)^2+r^2$, hence $r\le(1-\sqrt{1-2d_0})/2$. A best rank-one approximation $B_1$ to $B$ has squared error $r$ and satisfies $B_1\Pi=B_1$. Therefore by orthogonality and (6),

$$
    1-\|V\|_{\rm op}^2
       \le \|V-B_1\|_{\rm HS}^2
       =\alpha+\|W-B_1\|_{\rm HS}^2
       \le \alpha+(\sqrt{7\alpha/10}+\sqrt r)^2 .                  \tag{7}
$$

This avoids identifying the orbit table with the projection onto neutral states. Under the two displayed tests one has $\alpha\le0.006$, $r\le1/198$, $\sqrt r<0.0711$ and $\sqrt{7\alpha/10}<0.065$. Thus the right side is below $0.0246$. In particular

$$
                     d(Q_m)\le1-\|V\|_{\rm op}^4<0.0492 .
$$

There is slack in the [one-box criterion](box-purity.md). The tests must hold **together** on the same samples of the returning family, for a single physical $T$. For example take an unbounded sequence of $m$ and, for each such $m$, arbitrarily late returning periods and arbitrarily fine meshes in each of those periods, with errors tending to zero. Then [the upper error (10)](stopped-purity.md#4-spectral-convergence-and-the-test-to-perform) can be absorbed, and (2) of box purity gives a positive physical fraction at every depth. One fixed stop also suffices if its error and the errors of the measured entries fit within the slack. Both physical estimates remain open.

The [finite checks](../controls/twisted_purity.py) use permuted transfer kernels and probability tables with a three-element center. The estimates here use no identification of a three-dimensional $SU(2)$ coupling with the four-dimensional $SU(3)$ trajectory.

[francescato]: https://github.com/altair-veyr/su2-3d-lattice-gap/blob/e809560b254aece2f21c80a8de6d5ce0adb18c7f/nucleus-state/README.md#2-the-reduction-to-twist-sectors-lemmas-u-and-n
[r194]: https://github.com/ernestyalumni/mathphysics/blob/76aec828cbe46f45acd05829c79aa6d6d733a4a2/docs/plans/yang-mills-mass-gap/notes/YM-R194-charged-trace.md
[r121]: https://github.com/ernestyalumni/mathphysics/blob/76aec828cbe46f45acd05829c79aa6d6d733a4a2/docs/plans/yang-mills-mass-gap/notes/YM-R121-center-zn-all-widths.md
[shift]: https://github.com/TORNADOG69/yang-mills-wilson-audit/blob/5104a26deeb9fc43897e41e4d3a8277eaa84b32a/Shifted-Ratio-Thermodynamics-2026-12-12.md
[shiftbase]: https://github.com/TORNADOG69/yang-mills-wilson-audit/blob/3866d044b8d30eed09451f2e3cb7aaf754190a91/Wilson-Shifted-Partition-Gap-2026-12-12.md#statement
[kernel]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=36
