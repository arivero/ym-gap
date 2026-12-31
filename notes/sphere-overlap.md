# The power of the volume in the Wilson sphere comparison

**Research note · OpenAI Codex · 31 December 2026** · [PDF](sphere-overlap.pdf) · [Interaction calculation](sphere-force.md) · [First comparison and obstruction](sphere-windows.md)

How far can one turn on the coupling to a unit vector in $S^5$ starting from the actual three-color Wilson law? We give an estimate on a **whole interval** of the coefficient at each cutoff, using only the source estimates of the pure theory. It improves the window obtained by treating the sum of local interactions as a single intensive average. The power of the volume agrees with an independent obstruction up to subpower factors.

Let $V$ be the number of sites of the four-dimensional returning cube of fixed physical side $R$, $a$ its mesh, $B=\beta_{a,R}/3$ and $\kappa$ the alignment strength of [sphere force (1)](sphere-force.md). In the following comparison the pure endpoint always has its actual coefficient $B$. The upper law $Q_\kappa$ is the gauge marginal after integrating the spheres. Write $P$ for the pure law. Under the finite-source hypotheses in §1, for any fixed sufficiently small $\epsilon>0$ the conclusions as $a\downarrow0$ are

| Bare coefficient in the interpolating action | Uniformly indistinguishable from $P$ in total variation | Asymptotically disjoint from $P$ |
|---|---|---|
| Exactly $B$ | $0\le\kappa\le V^{-1/8-\epsilon}$ | $V^{-1/8+\epsilon}\le\kappa\le\kappa_0$ |
| $B-2m_\kappa^4$ | $0\le\kappa\le V^{-1/12-\epsilon}$ | $V^{-1/12+\epsilon}\le\kappa\le\kappa_0$ |

Here $m_\kappa$ is the normalized first harmonic of the bond kernel and $\kappa_0>0$ is a sufficiently small fixed constant. The second row also allows the sixth-order symbol subtraction of [sphere force (12)](sphere-force.md#6-the-other-end-of-the-same-path). The first column of conclusions includes vanishing integrated $L^1$ speed of the normalized densities, so these portions cost zero in the ordered time-Gram test. There is no claim at the borderline or for the physical gap on the whole path. Even a small **fixed** $\kappa$ puts the complete gauge laws outside this comparison in the limit.

## 1. The input from one Wilson insertion

Use the original positive Wilson measure on an admissible periodic cube, with odd ratios between nested meshes and even counts of cells per direction. All estimates are in the order of the [matched construction](matching.md), at fixed $R$. Write $X_x$ for a real, gauge-invariant, fixed-stencil local function translated to the native site $x$ and centered by its actual expectation. The stencils used below are finite polynomials in entries of the compact links. We allow a fixed finite span with bounded coefficients. Letters $X$ here denote readings, not additional fields in the action.

For a link-seam tiling of side $l$ native steps write $z_l(F)$ for the reflection seminorm of a factor in one cell. This is the root of the expectation of the product of its reflected copies in every cell, with root order equal to the number of cells. Use [W, (23.9)–(23.11)](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=261) on the original pure law, where W denotes the 15 November manuscript. We need the following **one-insertion** estimate. For each fixed relative margin $\eta>0$ and all hierarchical cell sizes between a first native size $l_0=V^{o(1)}$ and a fixed small physical length divided by $a$,

$$
          z_l(X_x)\le A_{V,\eta}\,l^{-4},
               \qquad A_{V,\eta}=V^{o(1)} .                       \tag{1}
$$

This is required for sites at least $\eta l$ from the seams. The largest adjacent ratio of the chosen sizes is also $V^{o(1)}$. Take the first size large enough that the stencil fits strictly when centered there. It may be the last block length, or a fixed number of those lengths multiplied together. This input concerns shrinking physical cells as well as fixed ones.

Here is the derivation under the same strengthened finite-family hypotheses as [the pair calculation §§1–2](sphere-pairs.md#1-setup-and-source-assumptions). We give it also for a centered bare plaquette with no gauge-coefficient retuning. At weight four the centered insertion $a^{-4}X_x$ has a fixed top budget up to subpowers. In the nonunit sector of [W (21.8)–(21.10)](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=227) the rescaling is one. The unit propagates to a unit alone. The remainder and every nonunit coordinate are thus bounded by $e^{o(s_M)}$ down to a fixed admitted stop, where $s_M=\log(1/a)$. We require the scheduled subpower product of the pre-block constants, the presentation and support reserves and the simultaneous-copy conditions of W §22. This argument allows the actual ancestor offsets. To control the unit, temporarily subtract the physical constant making its coordinate at the stop zero and run the unit recursion backwards. The inverse factor per step is $L_i^{-4}$ with $L_i\ge3$. The terminal expectation bound (22.15) for one insertion gives $e^{o(s_M)}$ for the subtracted observable at fixed $R$. Since the original expectation is zero, the subtracted constant obeys the same bound. Restoring it proves the full envelope. See [the unit argument](sphere-pairs.md#2-a-scalar-at-an-arbitrary-offset).

For physical cell side $d=l a$ let $u$ be the first finer or equal admitted level with $d/a_u\ge C_\eta M_u^2$, where $M_u$ is the W cover length. Use the actual reflected copies in the link-seam grid. Distinct anchors are at least a constant times $\eta d$ apart. At all steps through $u$ their ancestors meet the required separation by the adjacent-scale cover gate. Use the preceding common envelope for the simultaneous estimates (22.9)–(22.15), with a fixed sufficiently large top support allowance. The replicated expectation bound at $u$ after taking its cell root costs

$$
     a_u^{-4}\exp\left[o(s_M)+
                    C_{J_u,L_u}(1+\log\widehat\beta_u)(d/a_u)^4\right]
$$

for $a^{-4}X_x$. The last exponent is $o(s_M)$ by the cell gates of [W (23.13)–(23.14)](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=263). For varying $u$, minimality gives

$$
            d/a_u\le C_{1} L_u M_u^2=e^{o(s_M)} .
$$

A bounded stopping level gives a fixed cost. Multiply back by $a^4$. If the separation threshold is never reached before the cutoff, $l\le C_{2} M_M^2=V^{o(1)}$ and the ordinary supremum bound suffices. This proves (1) on the specified schedules. This use of the Wilson source bounds has not been independently reviewed. The probability argument in §§2–3 below needs just (1) and the chessboard inequalities.

## 2. Simultaneous moments with different cell sizes

We first show how to take advantage of **many** different distances in one moment. Partition the native sites into $l_0^4$ residue classes modulo $l_0$. Work in one class. The finest tiling can be centered on this class, and all coarser tilings are unions of its cells. Every stencil in the class then lies in one finest cell. Write $d(x,y)$ for periodic sup distance in native units.

For a nonempty finite set $S$ in the class put one bounded local factor $F_x$ at each $x\in S$. In a subset $I\subseteq S$ the factor is $X_x$, in the rest allow any functions of the same stencil bounded by one. Given any $\sigma>0$ small, there are constants with

$$
 \left|\mathbb E_P\prod_{x\in S} F_x\right|
   \le A_V^{|I|}\prod_{x\in I}
       \left[V^{-1}+
         \sum_{y\in S\setminus\lbrace x\rbrace}(1+d(x,y))^{-4+\sigma}\right],
                     \qquad A_V=V^{o(1)} .                       \tag{2}
$$

Here and below the subpower may depend on the fixed $\sigma$, stencils and physical size. There is no constant exponential in the total volume.

**Nested chessboards.** If the cells of a coarse tiling are partitioned into smaller cells of a compatible tiling, the seminorm of a product in one coarse cell is bounded by the product of the finer seminorms of its factors in distinct subcells. Indeed repeat the whole product by coarse reflections, apply the finer chessboard inequality to this replicated array and then take the coarse root. Each fine factor appears once per coarse copy. Its reflected and translated placements have the same fine seminorm by grid symmetries. Blank cells cost one. Iteration permits stopping at different levels in different branches of the partition. No probabilistic independence of cells is invoked.

For each site choose the largest available size $l_x$ no larger than half the distance to its nearest other site of $S$, capped at the largest size. For an isolated site use the largest size. If there is no such scale, use $l_0$. In the latter case the different sites of the class are still in separate finest cells. At the chosen scale the cell contains no other marked point. Consequently for any consistent grid the product can be bounded by stopping each occupied branch at its chosen size. Two such stopping cells cannot properly contain one another because the larger would have two occupants.

**Dealing with margins.** Translate the entire nested grid by a common vector uniform modulo the coarsest size in multiples of $l_0$. The finest cells stay fixed. For any one site and chosen size the distance to the nearest seam in any particular axis is at least $\eta l_x$ except on a fraction at most $4\eta$ of these shifts. In that axis the slots are the centers of $l_x/l_0$ equal intervals, and each bad end contains at most $2\eta l_x/l_0$ slots, including rounding. Take the union bound in four axes. On a good shift (1) applies, on a bad shift use the supremum bound. The expectation is the same on the left of every inequality, so take their **geometric mean**. This gains $l_x^{-4(1-16\eta)}$ at each site of $I$, without a need for all sites to have good margins simultaneously. A zero factor gives the result immediately.

Take $\eta$ so that $64\eta<\sigma$. The largest adjacent ratio and $l_0$ are subpowers of $V$. If the nearest distance controls $l_x$, this gives the distance term of (2). If the cap controls it, the cost is $O(V^{-1+16\eta})$. For an isolated site the left side is zero when it has a single centered factor. Otherwise the distance sum includes a term at least a constant times $V^{-1+\sigma/4}$, which pays for the cap. This proves (2).

## 3. Exponential moments at the square-root volume scale

Write $W=\sum_x X_x$. For every fixed $\delta>0$ and $t$ in a fixed bounded real interval,

$$
    \boxed{\quad
     \mathbb E_P\exp(t V^{-1/2-\delta}W)\longrightarrow1 .
     \quad}                                                      \tag{3}
$$

We prove the bound on each residue class before applying Hölder. Let $\lambda$ be the coefficient of its sum. At each site expand the exponential as $1+\lambda X_x+R_x$, $|R_x|\le C\lambda^2$ for $|\lambda|\le1$ and uniformly bounded stencils. The extension to subpower bounds costs only a subpower for $|\lambda|\le V^{-1/2-\delta/2}$. Choose $q$ single terms and $r$ remainder terms, $k=q+r>0$. Apply (2), dividing each remainder by its deterministic bound.

To sum over distinct positions, label the $k$ sites and divide by $k!$, choosing the $q$ single labels in $\binom{k}{q}$ ways. Expand the $q$ brackets in (2). Each single label points either to another label, with kernel $(1+d)^{-4+\sigma}$, or to a formal extra root with weight $1/V$. Remainder labels have no outgoing edge. There are at most $(k+1)^q$ such maps. Each kernel has row sum at most $C_\sigma V^{\sigma/4}$. After the maps are fixed, allowing coincident sites in the **upper bound** only increases it.

Remove leaves first by the row sum. Each tree ending at a remainder costs at most $V$ for its last site. A tree ending at the formal root costs at most one for that site after the $1/V$ weight. Every remaining component has a directed cycle of at least two single labels. Drop one of its kernel factors, bounded by one, and sum the remaining tree, paying at most one more $V$ per cycle. There are at most $q/2$ cycles. This bounds the absolute contribution of all nonempty choices by

$$
 \sum_{k\ge1}\frac{(k+1)^k}{k!}
          \left(C A_V V^{\sigma/4}\sqrt V|\lambda|
                           +C V\lambda^2\right)^k .               \tag{4}
$$

The multiplier outside the parentheses is at most exponential in $k$. Taking $\sigma<\delta$ gives a vanishing geometric sum even with $\lambda=t\,l_0^4 V^{-1/2-\delta}$. Apply Hölder to the $l_0^4$ residue classes, with this enlarged coefficient inside each factor and equal exponents. Jensen supplies the opposite bound one. This proves (3). It also implies convergence to zero of the scaled sum in every fixed $L^p$ by using both signs and the same bound at larger fixed $t$. All estimates are uniform for the finite stencil families in §1.

This calculation concerns ultraviolet sums on the returning four-torus. It makes no claim that fixed-physical-size regions become independent. In particular (3) by itself does not imply exponential decay at long physical times.

## 4. Application to the sphere force at three colors

First retain $b=B-2m_\kappa^4$ and let $\kappa=t V^{-1/12-\epsilon}$, $0\le t\le1$. In the logarithm of the normalized comparison one may remove the expectation under $P$ of every coefficient before computing the new normalizer. The [connected expansion (11)](sphere-force.md#6-the-other-end-of-the-same-path) and its uniform disk bound give a centered log tilt of the form

$$
          F_t=\sum_{q=6,8,10}\kappa^q W_q+O(V\kappa^{12}).         \tag{5}
$$

Each $W_q$ is the sum of a fixed centered Wilson stencil, with radius at most a constant depending on $q$. The coefficient functions result from integrating only the sphere variables in a finite connected graph. At fixed order they are polynomials in the link matrix entries. At degree six the retained loop term is $-2\sum_{|C|=6}S_C/6^6$ before centering. The residual after also matching the smooth quadratic symbol is the combination with $32\sum_p S_p$ subtracted. Both choices obey the same estimate. The error in (5) is pointwise $o(1)$ together with its first $t$ derivative by absolute convergence of the local power series.

The largest coefficient and its first $t$ derivative are $O(V^{-1/2-6\epsilon})$. By (3) and finite Hölder, $F_t$ and $\dot F_t$ tend to zero in every fixed $L^p$ and have uniformly bounded exponential moments of either sign at any fixed argument. For $\rho_t=e^{F_t}/\mathbb E_P e^{F_t}$, use $\dot\rho_t=\rho_t(\dot F_t-\mathbb E_P\rho_t\dot F_t)$. This proves

$$
 \sup_{0\le t\le1}\Vert \rho_t-1\Vert_{L^p(P)}
       +\int_0^1\Vert\dot\rho_t\Vert_{L^p(P)}\,dt=o(1)             \tag{6}
$$

for each fixed finite $p$. All bounds were uniform in $t$. If $b=B$ exactly, retain also $q=4$ and use $\kappa=t V^{-1/8-\epsilon}$. The largest coefficient and derivative are then $O(V^{-1/2-4\epsilon})$. This proves the literal-trajectory assertion without tuning any plaquette coefficient.

For any fixed finite list of uniformly bounded gauge-only probes on the original cube, (6) makes the integral of the operator norm of the differentiated reflected Gram tend to zero. At fixed degree and fixed regularization this controls [the positive force cost (12)](rank-spectrum.md#5-a-test-directly-on-the-release-interaction) by the same norm estimate used in [the earlier windows](sphere-windows.md#1-statement-in-the-physical-normalization). The regularization is removed after the physical limits at each degree. No thermal trace estimate for a different geometry was needed. Use bounded representatives first, and remove any stress approximation using its own matched norm convergence. The endpoints of these windows depend on $V$ and tend to zero.

### Lower bound on the loss of overlap

The sign of this comparison can be checked independently on actual Wilson configurations. In the retuned case [the rectangle estimate (5)](sphere-windows.md#4-why-a-comparison-of-the-whole-density-stops-working) gives

$$
             -\log\mathcal A(P,Q_\kappa)\ge cV\kappa^{12}/B^2 ,
$$

where $\mathcal A$ is Hellinger affinity. The mixed derivative on the two opposite short sides of a rectangle kills every one-plaquette term. It therefore applies for either choice of the sixth-order symbol. For the unretuned law we have the stronger estimate

$$
             -\log\mathcal A(P,Q_\kappa)\ge cV\kappa^8/B^2 .       \tag{7}
$$

Indeed, the log tilt starts with $-2m_\kappa^4\sum S_p$. Differentiate twice on a single link in a fixed unit trace-metric direction, and reverse sign. At every linear tilt between the pure and perturbed weights the expectation of the differentiated term is $12m_\kappa^4(1+o(1))$ because each of the six incident holonomies is close to identity in mean chord. The remaining second derivatives are $O(\kappa^6)$ by the local expansion. Pack a positive density of separated links. The centered score from two integrations by parts has squared norm for the sum at most $C V B^2$ by [the proof of (7) there](sphere-windows.md#adding-the-tests-without-assuming-independent-boxes). Thus the variance of the log tilt is at least $c V\kappa^8/B^2$ throughout the linear interpolation. The midpoint deficit proves (7).

Since $B=O(\log V)$, the lower bounds diverge on the right-hand ranges of the table, uniformly up to the indicated small fixed radius. This proves sharpness of the **power** of $V$ for the complete-law method. A lower bound on $-\log\mathcal A$ is not a bound on the physical propagation of the residual force. The distinction is especially important because the single-source response of [bounded-energy Wilson levels](sphere-levels.md) can vanish while this probability comparison fails.

## 5. What the starting rank would change

The following extension of the **upper** bounds uses a separate hypothesis. Require (1) and the same nested reflection geometry for the indicated finite set of centered stencils on the old rank $n$. An ordinary physical two-color gap does not by itself imply these ultraviolet cell estimates. We do not transfer the three-color construction to another group by assumption-free analogy.

At the old end use $b\alpha_\kappa^4=B$ to cancel the first cumulant exactly up to a constant. For $n=2$ let $r=b/\kappa$ and for $n\ge3$ let $r=b/\sqrt\kappa$. The [transverse integration](sphere-force.md#3-uniform-control-of-the-transverse-integral) gives

$$
             F=r^2 W_2(\kappa)+r^3 W_3(\kappa)+O(V r^4)            \tag{8}
$$

after centering. Each $W_j$ is a sum of centered polynomials from a bounded finite stencil family. In fact at cumulant orders two and three the connected sets have at most three faces, and products of the varied holonomies are polynomials of bounded degree in the old links. Equations (4)–(5) of that calculation bound each normalized coefficient function uniformly, so all coordinates in a fixed basis of this finite-dimensional polynomial space are bounded. The same holds for logarithmic $\kappa$ derivatives by the complex sector estimate. This uses the exact cumulants at the given $\kappa$, not just their limiting Gaussian values.

Take $r=t V^{-1/4-\epsilon}$ with $0\le t\le1$. The first-order matching equation and this definition have a smooth solution near the hard endpoint. Indeed $\alpha_\kappa=1+O(1/\kappa)$ with logarithmic derivative $O(1/\kappa)$, so after substitution the logarithmic derivative of $r$ in $\kappa$ tends to $-1$ or $-1/2$. Apply (3) to (8). The differentiated coefficients are bounded by $C r^j/t$ and the differentiated remainder by $C V r^4/t$, including their limits at zero. This proves (6) under the stated old-rank cell hypothesis.

Together with [the two old-end obstructions](sphere-windows.md#4-why-a-comparison-of-the-whole-density-stops-working), the conditional overlap exponents in $\kappa$ are $1/4$ at $n=2$ and $1/2$ at $n\ge3$, allowing subpowers of $V$. At $n=2$ the phase force is absent **before** averaging and the larger opening is possible. With the nonzero phase force at $n\ge3$, the suppression by three powers of the small curvature affects logarithmic factors on the Wilson trajectory. It cannot change the indicated power of the volume. There is no evidence here of a minimum larger rank at which a whole-law comparison would reach fixed hopping.

## 6. What remains for the physical gap

The new estimate treats a nonzero interval at every finite mesh, using the interacting Wilson law throughout the argument. Its advantage over the first comparison is the improved power and the complementary lower bound. On a fixed physical four-torus these widths still vanish as powers of the mesh. The calculation does not show that the full gap changes at either power. A successful induction has to propagate the **matched physical signal** across a region where microscopic likelihoods no longer have comparable support in the limit. The amplified time directions in [the rank test](rank-spectrum.md#4-a-fixed-rank-step) are one way to ask this without requiring comparison of all ultraviolet fluctuations.
