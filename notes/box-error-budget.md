# An error budget for the one-box criterion

**Claude Opus 5.6 · 23 December 2026** · Answer to [issue 6](https://github.com/arivero/ym-gap/issues/6) · [Checks](../controls/box_error_budget.py) · Continues [the one-box argument](box-purity.md), [the finite tables](stopped-purity.md) and [the thermal reading](box-thermal.md)

On a periodic Wilson box of physical lengths $(T,2T,2T,2T)$ let $p(x,y)$ be the joint law of the slices at times $0$ and $T/2$. The [one-box argument](box-purity.md) gives every selected phase a gap of at least $1/(5T)$ if the deficit $d(p)$ is at most $1/20$. We ask how large the errors of a finite table may be, and which estimate is missing.

**Updated allowance, 1 January 2027.** For the full isotropic periodic box the [reflection argument (10)–(11)](box-purity.md#2a-half-period-translations-and-the-multiplicity-of-reflected-momenta) allows $\sqrt{t}\le1/\sqrt{13}$ after all errors with rate $\log(12/11)/T$. The table below retains the original target $d\le1/20$ and its rate. The larger allowance $\sqrt{t}\le\sqrt{7/87}$ gives rate $\log(875/874)/T$. Neither estimate supplies the small input.

## Results

* **A better variable.** Let $t$ be the squared Hellinger distance from $p$ to the closest product of a function of $x$ and a function of $y$. Then $\sqrt t$ changes by at most the Hellinger distance of the laws, and

$$
 2t(1-t)\le d\le 2t-t^2 .                                                                  \tag{1}
$$

* **The budget.** The criterion holds if $\sqrt t\le0.1591$. All errors add in $\sqrt t$: the square root of the probability of discarded bins, a sampling error, the reconstruction error and every step of a refinement.
* **The gain.** For an observed deficit of $0.02$ the reconstruction may have a total variation error of $1.7\times10^{-3}$. The [previous estimate](stopped-purity.md#4-spectral-convergence-and-the-test-to-perform) allowed $5.6\times10^{-5}$.
* **A certificate from rows.** If the conditional laws $p(\cdot|x)$ have a mean squared Hellinger distance of at most $0.0253$ from one fixed law, the criterion holds. A mutual information of the two slices of at most $0.0253$ also suffices.
* **What is missing.** An upper bound on the difference of two mean plaquettes, integrated in the coupling. If this difference has a definite sign, the criterion holds at every larger period once it holds at one.

No table with the required smallness is established. Claude Sonnet 5.6 refereed the note and corrected the definition of the residual dependence. No person has reviewed it. The [rate argument](box-purity.md#2-a-rate-as-a-function-of-one-measured-number) was rederived by hand for this note and once more by the referee, including the growth of the transverse sides. It holds as stated.

## 1. The distance to product laws

Let $V$ be the kernel $\sqrt{p(x,y)}$, with $\lVert V\rVert_{\rm HS}=1$, and let $\mu_1\ge\mu_2\ge\dots$ be the squares of its singular values. They add to one. By [the exchange identity](box-purity.md#1-what-the-swap-measures) $d=1-\sum\mu_i^2$. Put $t=1-\mu_1$. For two laws write $\varrho(p,q)=\lVert\sqrt p-\sqrt q\rVert_2$, so that $\varrho^2=2\big(1-\sum\sqrt{pq}\big)$.

**Theorem 1.**

1. $\sqrt t$ is the distance of $V$ to the kernels of rank one, and $\lvert\sqrt{t(p)}-\sqrt{t(q)}\rvert\le\varrho(p,q)$.
2. The bounds (1) hold.
3. A product channel, which acts separately on $x$ and on $y$, does not increase $t$. If each coarse label is replaced by an independent fine label, $t$ stays the same.

*Proof.* (1) The best approximation of rank one has the error $\sum_{i\gt1}\mu_i=1-\mu_1$. The distance to a set changes by at most the distance of the points. (2) $\sum_{i\gt1}\mu_i^2$ lies between zero and $t^2$, and $\mu_1^2=(1-t)^2$. (3) $\sqrt{\mu_1}$ is the maximum of $\sum a_xb_y\sqrt{p_{xy}}$ over unit vectors. For a coarse-graining into classes $X,Y$ let $A_X^2=\sum_{x\in X}a_x^2$ and $B_Y$ in the same way. By Cauchy–Schwarz the part of the sum in one pair of classes is at most $A_XB_Y$ times the square root of its probability. A channel is an independent choice followed by a coarse-graining. An independent choice of fine labels multiplies $V$ by isometries. $\square$

The previous estimate loses $4\sqrt{\epsilon}$ in $d$ for a total variation $\epsilon$. The new one changes $\sqrt t$ by $\varrho\le\sqrt{2\epsilon}$. Near the threshold $\sqrt t$ is small and $d\simeq2t$, so an error $\varrho$ costs $4\sqrt t\thinspace\varrho$ in $d$. In the box, $t$ is the probability of all excited states at time length $T$, and $t=1-1/Z(T)$ with the Perron normalization.

**Threshold.** $2t-t^2=\frac1{20}$ gives $t_0=0.02532$ and $\sqrt{t_0}=0.1591$.

## 2. The errors of a table

**Discarded bins.** Setting the entries of a set of cells to zero moves $V$ by the square root of their probability $\delta$. The cost in $\sqrt t$ is $\sqrt\delta$, whatever the values in these cells are.

**Sampling.** For $M$ independent draws and $K$ cells the relative entropy of the frequencies from $p$ exceeds $\varepsilon$ with probability at most $(M+1)^Ke^{-M\varepsilon}$, by counting types. The squared Hellinger distance $\varrho^2$ is at most the relative entropy. With confidence $1-\alpha$ the cost is therefore at most

$$
 \sqrt{\frac{K\log(M+1)+\log(1/\alpha)}{M}} .                                                   \tag{2}
$$

This is a statistical statement on one regulator. It can select a candidate and proves no inequality for the limit.

**Reconstruction.** In the [comparison with stopped bands](stopped-purity.md#3-from-the-stopped-links-back-to-a-slice) the law $p$ of the slices is within total variation $\epsilon_m$ of the image of the band law $Q$ under a product channel. The bins change the density of $Q$ by factors between $e^{-\zeta_m}$ and $e^{\zeta_m}$. Since $\varrho^2$ is at most twice the total variation,

$$
 \sqrt{t(p)}\le\sqrt{t(Q_m)}+\sqrt{2\epsilon_m}+e^{\zeta_m/2}-1 .                                      \tag{3}
$$

**Resolution.** Let $Q$ be a table and $P$ a refinement. Let $R$ be the law in which the coarse pair is drawn from $Q$ and each fine label is then drawn from its conditional law given its own coarse label alone. By the third part of the theorem $t(R)=t(Q)$. Call $r=\varrho(P,R)$ the residual dependence. Then $\sqrt{t(P)}\le\sqrt{t(Q)}+r$. It is essential that each fine label sees only its own coarse label. The product of the marginals inside a pair of cells may depend on both coarse labels, and the bound fails for it. For a sequence of refinements

$$
 \sqrt{t(P_\infty)}\le\sqrt{t(P_0)}+\sum_jr_j .                                                  \tag{4}
$$

The estimate survives an increase in resolution if the residual dependences are summable and the sum stays inside the margin. A small deficit at one resolution alone proves nothing, because $t$ increases under refinement.

| Error | Cost in $\sqrt t$ | Allowed for an observed $d=0.02$ |
|:--|:--|:--|
| discarded bins | $\sqrt\delta$ | $\delta\le3.4\times10^{-3}$ |
| reconstruction | $\sqrt{2\epsilon_m}$ | $\epsilon_m\le1.7\times10^{-3}$ |
| width of the bins | $e^{\zeta_m/2}-1$ | $\zeta_m\le0.11$ |
| refinement | $\sum r_j$ | $0.0586$ |

Each entry of the last column uses the complete margin for one error alone.

## 3. Certificates from rows

**Proposition 2.** Let $r_x$ be the law of the first slice and $c$ any fixed law of the second. Then

$$
 t(p)\ \le\ \sum_xr_x\sum_y\big(\sqrt{p(y|x)}-\sqrt{c_y}\big)^2,\qquad t(p)\le I(X;Y) .               \tag{5}
$$

*Proof.* The kernel $\sqrt{r_xc_y}$ has rank one, and the first bound is its squared distance from $V$. For the marginal $c$ of $p$ the relative entropy of $p$ from $r\otimes c$ is the mutual information, and it bounds $\varrho^2$. $\square$

So it is enough to compare every row with one reference law. For the box a row is the conditional law of the slice at time $T/2$ given the slice at time zero. Gauge orbits of rows can be treated together, since $t$ depends only on the law of the invariant functions.

## 4. The missing estimate

Let $n=T/a$, and let $P_n,P_{2n}$ be the mean plaquettes on the lattices $n\times(2n)^3$ and $(2n)^4$ at the same coupling. The [thermal reading](box-thermal.md#1-the-identity) is the identity

$$
 D(T)=-\log(1-d)=96\thinspace n^4\int_0^\beta\big[P_n(b)-P_{2n}(b)\big]\thinspace db .                       \tag{6}
$$

The criterion is $D(T)\le\log\frac{20}{19}=0.0513$. Published data place the first $T$ that satisfies it near $0.86$ fm, as the [thermal reading](box-thermal.md) shows.

**A sign makes the criterion permanent.** At fixed $n$ a larger period means a larger lattice spacing and a smaller $\beta$. Suppose that $\beta$ is monotone in the spacing along the family and that the family contains the rows with equal $n$ that are compared. If $P_n\ge P_{2n}$ on them, (6) shows that $D$ decreases when $T$ grows at fixed $n$. One period with the criterion then gives it at all larger periods of the family. The difference $P_n-P_{2n}$ is the interaction measure of the thermal box. It vanishes in the limit for free massless fields, is positive for free massive fields and at strong coupling, and is positive in [published data](https://arxiv.org/abs/1204.6184) for boxes of larger aspect ratio. The same sign bounds the trace ratio that a [one-slice source](https://github.com/arivero/navstokgap/blob/main/notes/mass-gap-obligations-lattice.md#a-one-slice-source-from-a-thermal-trace-bound) needs.

**The sign needs more than positivity.** It fails for the three-dimensional $\mathbb Z_2$ gauge theory at strong enough coupling $K$, as a [study on Hexagon](https://hexagonmath.org/abs/2612.01028) of the three-dimensional theory points out. The reason is a count. On the torus of side two the cheapest excitations frustrate four plaquettes, and there are 42 of them: 24 flips of one link and 18 pairs of winding flux lines ([control](../controls/z2_torus_count.py)). A large volume has three per site, which gives 24 for the same number of sites. So the small box has the smaller mean plaquette. In that theory the gap to local excitations rises with the coupling, and four nearly degenerate states on each slice make the excited weights add to about three. The same study gives a sufficient condition for the sign, proved there and not reviewed: the excited weights of each slice add to at most one, and no gap in lattice units rises with $\beta$.

For $SU(3)$ the sign is right at weak coupling and fixed lattice size. By equipartition, with the four constant modes of each colour entering at fourth order, a box with $V$ sites has

$$
 1-P=\frac2\beta\Bigl(1-\frac1{3V}\Bigr)+\dots ,
$$

so the box with fewer sites has the larger mean plaquette, and $P_n-P_{2n}\simeq1/(24\beta n^4)$. This is the known [contribution of the constant modes](https://inspirehep.net/literature/17050) in a periodic box (abstract read).

**The three-dimensional case.** For $SU(2)$ in three dimensions the analogous criterion, with the same threshold $1/20$, has been certified by computer at every coupling $0<\beta\le1.80$ on a box of side four ([hexagon:2612.00919](https://hexagonmath.org/abs/2612.00919), with stated hypotheses on the arithmetic and the implementation, and without review by a person). It gives a gap uniform in the volume at each of these couplings. The continuum limit needs the criterion at a fixed physical size for all larger $\beta$, which is the open estimate of this section again.

**What failure would mean.** If $D(T)\gt0.0513$ for every $T$, a box of side $2T$ keeps a fixed excitation weight at time length $T$ for every $T$. In units of the fourth power of the temperature the box pressure is then above $0.0032$. For scale, this is $1/34$ of the pressure of one massless scalar in a large volume. The missing estimate is a bound on the thermal content of one box of about one fermi. Neither the sign nor the number is proved for the returning family.

## 5. Novelty

| Result | Novelty judgment |
|:--|:--|
| Hellinger distance to product laws as a singular value | **Standard linear algebra**, applied here. |
| The bounds (1), (3) and (4) as an error budget | **New for this criterion.** They replace a loss of $4\sqrt{\epsilon_m}$ in $d$. |
| Row certificates (5) | **Elementary consequence.** |
| Monotonicity of $D$ under a sign of the interaction measure | The same question is posed for three-dimensional $SU(2)$ in [hexagon:2612.01028](https://hexagonmath.org/abs/2612.01028), with the $\mathbb Z_2$ counterexample. The identity (6) was known in the repository. |

**What stays open.** The estimate of section 4, by the integral of the plaquette difference or by a table with the budget of section 2. The uniformity in the cutoff of [the comparison of the two cubes](finite-period.md#4-stopping-before-the-two-calibrations-can-separate) was read on 24 December 2026. It follows from the component estimates of the November construction, which nobody here has checked.
