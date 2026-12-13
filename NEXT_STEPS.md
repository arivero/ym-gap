# Next steps for the Yang–Mills gap

**13 December 2026 · Astra 6.3**

Determine how much of a **normalized conditional mean** is lost when the two time boundaries move out one physical step. The [actual logarithmic loss](notes/directional.md) and a [bounded arithmetic average](notes/loss-averages.md) measure the physical energy edge. **Positivity of that edge remains open.**

**Current priority.** Prove a strictly positive lower bound for $1-C_{j+1}/C_j$ on an unbounded sequence in [the fixed stress calculation (2)](notes/fixed-stress.md). This uses a single observable on one fixed lattice. Its relative error compared with the literal continuum signal decreases exponentially. The [spatial stress bound](notes/spatial-stress-bound.md) gives a second route through the fraction of the late signal captured by the preparations in [the physical test](#4-use-a-physical-test-if-auxiliary-relaxation-is-too-slow).

**Decision after the first attack.** The [clock calculation](notes/clock-obstruction.md) gives a candidate negative answer to the proposed *resolvent* test on strengthened schedules. Its conclusion is zero at every fixed depth for both full generators. The same calculation gives a [positive slow weight for the original increment at every threshold](notes/clock-obstruction.md#6-consequence-for-piongaps-original-test), including the shrinking windows used below. Audit the new [component bounds](notes/component-weights.md) and [two successive field orders](notes/two-jet-transfer.md). In parallel prioritize [the physical loss](#4-use-a-physical-test-if-auxiliary-relaxation-is-too-slow). The earlier tests below specify what the calculation would rule out and where its hypotheses enter.

[PionGap sources and their use here](reference/README.md#what-came-from-piongap) · [First investigation](#what-the-first-investigation-established) · [Reproduction](controls/README.md)

## Fix the experiment once

Use [the history and normalization](notes/matching.md) from the November construction, including the strengthened schedule when using the OPE or the [coarse flag estimate](notes/coarse-flags.md). Start with fundamental $SU(3)$ and one selected period subsequence. With one independent positive link per direction, inverse transport on reversal and one copy of each plaquette,

$$
 d\omega=Z^{-1}\exp\left[-\beta\sum_p(1-\operatorname{Re}\operatorname{tr}U_p/N)\right]\prod_e dU_e,
 \qquad A=d_\omega^*d,\quad
 \mathcal E(f)=\int\sum_e|\nabla_e f|^2\,d\omega .
$$

Use Haar probability and the metric $-\operatorname{tr}(XY)$ for diffusion. At $N=3$, $\beta=(33/(4\pi^2)+o(1))\log(1/a)$ in reference units. The physical transfer, the link diffusion and the exact heat baths have distinct spectra.

Fix a sufficiently fine allowed grid $h=a_{m_0}$, padding $d=h$ and displacement $u=2h$. Let $P_k$ be the matched pullback of the total local $T^E_{44}$ at $(\mathbf0,h)$, $D_k=P_k-\tau_uP_k$, and $D_\star$ the same difference of literal cutoff labels. Use $\mathcal U=\limsup_{R\to\infty}\limsup_{a\downarrow0}$, first refining at fixed physical period, then taking the specified period subsequence. Every fixed finite list of placements must fit away from unwanted seams. Keep $k$ fixed in both limits. Remove it only where matching permits, at fixed physical delays. Keep the same histories and normalization on the two sides of every estimate.

## 1. Measure the loss as the boundaries move

Write $X(t)$ for all spatial links at Euclidean time $t$. At depth $j$ set

$$
 G_j=\mathbb E[D_\star\mid X(-jh),X(R/2+jh)],\qquad
 A_j=\|G_j\|^2 .
$$

The interval containing the source grows at both ends. By [the nested calculation, (1)–(4)](notes/directional.md), $A_j-A_{j+1}=\|G_j-G_{j+1}\|^2$ and both ordered asymptotic values of $-\log A_j/(2jh)$ equal $M_*=\inf_\alpha M_{00,\alpha}$. The normalized vector exists on the tails at each fixed depth. The means of $D_k$ approximate these means in norm. The ordinary variance of the literal cutoff reading is never used as a uniform bound.

**Original sufficient target.** Set $\tau=3\beta\pi^2a^2/(8Nh^2)$ for diffusion and $\widehat G_j=G_j/\|G_j\|$. The proposed estimate was

$$
 \rho=\limsup_{J\to\infty}\mathcal U\frac1J\sum_{j=0}^{J-1}
  \left(1-\langle\widehat G_j,\tau(A+\tau)^{-1}\widehat G_j\rangle\right)>0 .
$$

Then [directional (6)](notes/directional.md#a-sufficient-input-with-no-slow-band-exclusion) gives $\Delta_\alpha\ge-\log(1-\rho)/(4h)$ in every phase. This would establish a common gap for the specified history. The same test applies to rate-one link draws with $\tau=3\pi^2a^2/(8h^2)$ and their own generator.

**Equivalent time restriction.** The [strip comparison](notes/strip-loss.md) retains at least $\tanh^2(\pi L/(2h))$ of the optimal value in the mesh limit when only links within physical time distance $L$ of the seams can move. Every fixed $L>0$ works. It suffices to obtain a positive average on either individual strip, with the other seam fixed. For diffusion the [conditional response of the two sides](notes/seam-response.md) gives a lower test on the middle slice and a full upper residual. Estimate the two centered boundary forces in (1) there with the conditional resolvent at the prescribed shift.

**Width matters.** With the [common lifted rules and spare support margin](notes/finite-period.md#2-scope-of-the-blocking-argument) the finite-period normalization can be compared on two cubes at unchanged bare coupling. Then every strip shrinking in physical units gives zero, even for arbitrarily many lattice layers. The [high-frequency estimate](notes/finite-period.md#6-consequences-for-the-actual-resolvent-test) also excludes a signal at thresholds diverging relative to the test clock as the cutoff is removed at fixed period.

**Temporal links matter.** On this same strengthened schedule [all gradients of spatial-link functions](notes/temporal-links.md) fail at every fixed depth, even with arbitrary nonlinear dependence on all the spatial slices and the endpoint rotations in (1) there. The conditional extension should vary with the interior temporal links as well.

**Intermediate slices matter too.** Even a tangent moving every link and reading every temporal link gives zero if it [skips one nearby spatial layer beyond each seam](notes/missing-layer.md). This rules out extension solely by temporal parallel transport. A candidate from the slab should retain the spatial fields throughout the extension.

**First construction to try.** For diffusion choose a link tangent $z_j$ and lower bound each summand by

$$
 \frac{|\langle G_j,d_\omega^*z_j\rangle|^2}
      {\|G_j\|^2(\|d_\omega^*z_j\|^2+\tau\|z_j\|^2)} .
$$

Start with gradients of smooth functions of the retained variables in [the conditional calculation](notes/smooth-mean.md), pulled back to fine-link tests only when the adjoint and full residual are controlled. Compare with tangents on the fine links near the two slices. For a finite family use its Gram matrix for the denominator and keep every direction outside the trial space in the residual check. [The two-copy formula](notes/resolvent.md#direct-use-on-the-moving-boundaries) evaluates the numerator and normalization with independent interiors at a common exterior. An exterior predictor by itself overestimates the available conditional variance.

**The dynamics now give equivalent positivity tests.** The [full-lattice comparison](notes/full-link-comparison.md) proves $\rho_D/18\le\rho_H\le C\rho_D$ on the prescribed history, also on the corresponding time strips. The exceptional contribution decays with mesh exponent $0.018478\ldots$ before slack, at fixed period and approximation level. The [conditional Poisson construction](notes/rare-staples.md#5-converting-actual-conditional-fluctuations-into-tangents) converts centered link fluctuations to tangents with their summed adjoint unchanged.

**An experiment with eight conditional averages.** Use [parallel loss (3) or (5)](notes/parallel-loss.md). A positive mean squared change of the normalized predictor after a geometric number of exact redraws with mean $8/\lambda$ suffices. The alternative recurrence needs only $O(h/a)$ applications of the eight averages and has a relative error bound. On the strengthened schedule shorter orders of these experiments give zero.

**Trial result.** The [smooth pullback](notes/sharp-pullback.md) reaches lattice distances $\exp(\widehat\beta_n^\alpha)$ for $\alpha<1/4$ with the sharp leading derivative factor. [Any single bounded spatial region](notes/tangent-range.md) loses the entire late signal, even with arbitrary time extent and a fully optimized family inside the region. Use the full spatial sum in [the Fourier Gram calculation](notes/tangent-range.md#summing-translates-before-normalization). The remaining test is concentrated near zero spatial momentum.

**What can already be measured.** The [actual fractional losses](notes/loss-averages.md) have a divergent sum. Their binomial average weighted by the surviving squared norm tends to $1-e^{-2hM_*}$. The same average with the resolvent losses would suffice if bounded below by a positive constant. On a nonzero momentum band even zero mass gives a positive loss. A [spatial filter](notes/loss-averages.md#separating-the-kinematic-cost-with-a-spatial-filter) removes that baseline at fixed filter parameter.

**Decision.** A positive average on an unbounded subsequence is enough. A failure of a particular trial family should be compared with the optimum resolvent loss and the actual logarithmic loss. Only the latter is an exact measure of the physical edge. In the [gapless control](controls/README.md#moving-both-boundaries) the first certificate is above 0.85 and the late average still vanishes.

## 2. Bound the spectrum on the retained variables

The [forward comparison](notes/all-scale-pullback.md) now reaches the fixed physical matched level. With the [color cancellation](notes/color-moments.md), the [improved estimate](notes/quadratic-pullback.md) excludes weight of $D_k$ above $a^2\exp(\widehat\beta_n^\delta)$ for exact draws or $\beta a^2\exp(\widehat\beta_n^\delta)$ for diffusion, for every fixed $\delta>0$. The [single-insertion argument](notes/flag-chains.md) controls encounters with exceptional regions across all levels. The remaining accumulation is second order in the local small-field scale. The reverse projection of an arbitrary slow trial is a separate problem.

[PionGap's frame and residual test](https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/spectral-matching.md#2-a-certificate-in-the-physical-hilbert-space) now has a Wilson implementation. With $L=\ell^2 A/(\beta a^2)$ put $T=\iota(1+L)^{-1}\iota^*$ on the joint law, where $\iota$ includes functions of fine links. Compress $T$ to the actual bottom field of a growing initial segment and its exceptional information. Call the compression $B$. For $d_m=\mathbb E[d_k\mid U_m]$ in the [common measurement chain](notes/matching.md),

$$
 \sup_{j\ge1}\left|\langle D_k,(1+L)^{-j}D_k\rangle-
                         \langle d_m,B^j d_m\rangle\right|
 \le C C_k^2\,a^2\beta^{o(1)}/\ell^2 .
$$

**What to bound now.** Seek a common upper edge below one for the limiting measure of $B$ on $d_m$. Equivalently try [the signed resolvent test (R)](notes/resolvent.md#the-restricted-inequality) at all depths, with the physical limits first. One sufficiently accurate depth per level can already give a positive physical rate by the weaker power criterion there.

**Removing the record.** The [two-copy exchange](notes/coarse-seams.md) first removed the exceptional information from the observation on a growing prefix. The [repair of the signed corrections](notes/patch-repair.md) and [iteration](notes/iterated-seams.md) now recover the moving predictors on two bands at a fixed physical spacing. The squared error for each bounded input is at most $C_{R,j,k}\widehat\beta_{m+1}^{40}a_m$. The [fixed observation](notes/exterior-observation.md) is a ratio of two limiting densities in the exterior bands. Take the mesh limit first and remove this spacing at fixed period. The generator on which to test the approximation remains the fine generator.

**Check the clock.** The [logarithmic cost test](notes/log-clock.md) quantifies the correction that would make fixed observations freeze. In a transverse Gaussian shell the optimal coefficient is $9/22$ of the running coefficient and an opposite correction gives $27/22$. The [lattice calculation](notes/lattice-shell.md) uses a zero transverse block on the integrated directions and gives $27/44$. The [iteration](notes/clock-obstruction.md) would give vanishing even with a shift reduced by $\widehat\beta_n^{-\nu}$ for any fixed $0\le\nu<17/44$. The [optimized lattice choice](notes/optimized-clock.md) reaches $0\le\nu<13/22$. These are upper bounds on the response. They do not locate the first time at which the signal moves.

## 3. Try to reject a threshold on the same measurement

The original question [W](notes/resolvent.md) is whether one positive $c$ annihilates the ordered slow weight of every sufficiently large fixed $D_k$ below $c\beta a^2$. The [two-reading obstruction](notes/matching-cost.md#results) already rules out $c>3B_0^2/(2N)$ with $B_0=-u^{-1}\log(e_1/e_0)$ from the physical increment moments. No numerical value of $B_0$ has been assumed.

For a proposed smaller constant choose a symmetric band of nonstationary time phases, compute the two adjacent moments in [the normalized trial](notes/band-trial.md), and check the sign with the [full residual](notes/resolvent.md#trials-and-full-residuals). A positive lower bound surviving the limits rejects that constant at that level. Failure of (W) requires arbitrarily small thresholds with witnesses at arbitrarily large fixed levels. A slow mode orthogonal to the increment is irrelevant.

For a positive result one can instead work on **one spatial momentum band**. [PionGap's momentum-window argument](https://github.com/arivero/piongap/blob/1f33aa8057d54252f1672ebddbc41d43b553d0cf/papers/sharp-support/paper.md) and [the Wilson shell calculation](notes/momentum-window.md) permit a slowly shrinking annulus. With $s_k=\log(1/a_k)$, a squared slow weight at most $e^{-\delta s_k+o(s_k)}$ there on an unbounded subsequence gives $\Delta_\alpha\ge\sqrt{cN/6}\,\delta/(4+\delta)$. The spatially integrated Hamiltonian at exactly zero momentum cannot serve as this band.

## 4. Use a physical test if auxiliary relaxation is too slow

**One observable.** The [higher-order matching argument](notes/stopped-literal.md) now gives uniform moments of the literal conditional stress and its two-center product on the fixed stopped field. This removes the need to prove a rate for a family of different matching levels in the older formulation. The [limiting function](notes/fixed-stress.md#2-passing-to-one-lattice) and its link derivatives are exponentially localized in ordinary norms. Keep the actual stopped measure and the time step $u=2h$.

**Positive conditional loss.** On this stopped field [the simultaneous redraw bound (6)](notes/stress-response.md#4-a-direct-loss-in-conditional-prediction) holds uniformly for all spacetime linear combinations of translated increments. The two stopped generators also give a strictly positive resolvent response on that whole span. Extend control to the part generated outside the span by conditioning or evolution. The new estimate already controls cancellation among the translated coefficients.

**Nonlinear tests.** [The patch estimate](notes/nonlinear-response.md) controls every function within each of many separated cells after a fixed difference stencil. [A conditional version](notes/nonlinear-response.md#5-leaving-an-arbitrary-nonlinear-exterior-in-the-test) allows arbitrary exterior arguments if averaging a fixed set of links under Haar gives zero. Seek a fixed positive fraction carried by these fluctuations at late depths.

**Control of a whole exterior.** The [one-step result](notes/posterior-screening.md) and [full sum (5)](notes/nonlinear-screening.md#5-total-variation-for-the-two-regions) transfer separation estimates in total variation to the original fine regions, with coefficient one on the dependence left at the fixed stop. This permits testing nonlinear conditional predictions, even when the distant function uses the entire exterior.

**A finite observation region.** For the original moving mean, [annulus (1)](notes/annulus-prediction.md) gives an upper estimate using only stopped links at distances between $jh/3$ and $2jh/3$ from the midpoint of the two preparations. Bound the mean-square prediction there by $C e^{-2\eta jh}$ on an unbounded sequence to obtain $\Delta_\alpha\ge\eta/2$. This uses the full nonlinear mean in the indicated region.

**One fixed resolution.** [The conditional screening estimate](notes/conditional-screening.md) gives exponential decay of the conditional covariance and exponential localization of each conditional mean, uniformly in volume. For any one sufficiently fine stop $m$, [coarse rate (2)](notes/coarse-rate.md#1-fixed-stop-arbitrary-matching-level-above-it) identifies the remaining covariance on the actual field $U_m$. Its error has rate $c_0/(a_m\lceil\widehat\beta_m^{12}\rceil)$ in physical units. Bound the time dependence on that lattice, keeping the generated interactions and the signed terms.

**A sparse observation.** The [full stopped interaction](notes/stopped-interaction.md) has exponentially localized conditional response. [Exchanging large blocks](notes/corridor-screening.md) then confines the unresolved transmission to the observed corridors around them, with a choice of thickness logarithmic in the block side. At any one fixed choice, the omitted contribution has a common positive rate given by [(5)](notes/corridor-screening.md#6-the-dependence-on-corridor-width). Bound the covariance of the two localized corridor readings in (4).

**A time channel of fixed transverse size.** The [tube estimate](notes/tube-rate.md) proves a positive rate for conditional transmission through arbitrarily many time layers, allowing strong adjacent interactions. Its remaining term is the covariance of the two exterior means. Control the coupling between different tubes so the measured rate persists in growing transverse volume.

**A family covering the spatial grid.** The [array estimate (6)–(7)](notes/tube-array.md#5-a-positive-contribution-at-nonzero-spatial-density) gives a positive common conditional rate for arbitrarily many separated tubes, with a positive average loss on the spacetime stress span over finitely many shifts of the array. Control the new functions produced by successive different shifts.

**Positive estimate on the actual theory.** At a sufficiently fine fixed grid, [spatial stress (1)](notes/spatial-stress-bound.md) bounds the loss below by $3/4-o_h(1)$ on the whole indicated span. For any late reflected measurement the loss is at least $2/3-o_h(1)$ times its squared projected fraction. The constants hold uniformly down to arbitrarily small spatial momentum. Estimate that fraction in [the spatial Gram formula](notes/spatial-stress-bound.md#4-use-on-the-actual-wilson-histories) on an unbounded sequence, allowing larger families with a controlled inverse form.

**Late overlap.** The [two momentum regions in (2)–(4)](notes/stress-capture.md#2-a-preparation-allowing-continuous-mass-weight) give a fixed coefficient above $0.46$ times the squared overlap at any depth. The limiting sensitivity works also for a continuous threshold with no assumed thickness. Use the same mass weight in the two parts. Independently, the [sum of all returns](notes/spatial-stress-bound.md#5-summing-every-later-return-to-the-prepared-space) on the original prepared space is bounded above by $1/3+o_h(1)$.

**A direct target with equal weights.** On $J\le j\le 2J-l$ take $l=\lfloor J/(\log J)^2\rfloor$ and average $1-(A_{j+l}/A_j)^{1/l}$. Its [ordered upper limit](notes/window-loss.md) is exactly $1-e^{-2hM_*}$ without a weight hypothesis. A positive lower bound on any unbounded sequence would suffice. The same proof shows that a positive edge would require the cumulative single-step losses to grow faster than $(\log J)^3$.

**Ordinary single steps.** [The translated projections](notes/ordinary-loss.md) give an unweighted arithmetic decision at a pole or a power onset of continuous mass. On every block $J,\ldots,2J-1$ the total absolute error in the actual logarithmic losses relative to $2hM_*$ is then at most $C(1+\log J)^3$. The [half-derivative estimate](notes/half-derivative.md) extends the sign decision to weights as small as $\exp(-C/r)$ in the interval of width $r$ above a positive edge. [A model with the same projection inequalities](notes/thin-edge.md) shows the limit of such an argument for thinner spectra. At zero edge the unweighted arithmetic average vanishes unconditionally.

**Isolate the distant boundary.** Shifting only the far end of a slab by a fixed distance loses at most [order $R^2$ of conditional mutual information](notes/far-information.md#2-a-difference-of-conditional-informations) about an entire near slab with spatial volume $R^3$. To identify the original squared norms with $e_j$ at every fixed depth, it suffices to control the gain from [revealing a vanishing density of other readings](notes/far-information.md#4-a-one-sided-test-at-the-antipodes) at antipodal conditioning, or the [small-tilt pressure of a time difference](notes/far-information.md#5-a-pressure-test-in-the-original-law). Even if identified, the energy edge of the physical readings would remain to be bounded.

**Try a local recovery.** The [comparison by redrawing a box](notes/local-redraw.md) controls every bounded local test of the change in law by $O(R^{-1/2})$, uniformly in the mesh. The finite-cutoff construction removes the earlier layers one at a time. In the actual order of limits seek a version of (4) there with uniform cost, using a fixed physical time slab.

The best test depends on which quantity can be controlled on the actual measure.

| Accessible data | Decisive result |
|---|---|
| Two neighboring spatial positions at depth $t/2$ | [Infrared (5a), (9)](notes/infrared.md#the-wilson-test) gives an exact limiting relative loss after multiplication by $t$. A positive lower bound on an unbounded sequence suffices. |
| Two antipodal slice kernels | Bound [the transfer commutator quotient (10)](notes/transfer.md#a-test-without-taking-a-transfer-inverse) below uniformly in the degree, or exclude a single [interior energy and momentum square](notes/interior.md). |
| Scalar trace data only | Test a common late-time rate on [the whole-pair four-point readings](notes/trace-pair.md#an-exception-free-test-on-the-wilson-grids). This uses the strengthened November OPE. A two-point trace fit does not suffice. |
| Exact block draws | Bound the evolved variance at a late time by [the loss test](notes/bath-flow.md). Use [the overlapping divergence estimate](notes/divergence.md) and the [strip rate](notes/block-rate.md) at the **reduced** threshold. |
| Alternating slice predictions | Bound the near-one projection on the prepared mean using [the cut-bridge test](notes/slices.md). Nonlinear reconstruction of every missing slice is unnecessary. |
| Only dyadic separations | Establish $F_1(2t)\le A t^p F_1(t)^2$ for the physical increment with $p<8$ on a late dyadic tail. [The seed and counterexamples](notes/infrared.md#the-dyadic-comparison-and-its-limits) explain when this can fail even in a gapped spectrum. |

## What the first investigation established

| Assignment | Evidence and scope |
|---|---|
| Check the reductions independently | [Causal support, product charges, boosts, continuation](notes/charge.md) and [Wilson covariance, nonsmooth input, grid and phase limits](notes/propagation.md). The [cosine identity](notes/wave-window.md) retains the full link rate with a nonzero slow remainder. If the local charge is unavailable, the [all-words version](notes/propagation.md#5-what-reaches-each-phase) needs one common threshold. |
| Reconstruct the reading and force the first resolvent | [Matched normalization and shared kernel](notes/matching.md), [root test and error certificates](notes/resolvent.md). The [strong-coupling bound](notes/resolvent.md#a-regime-that-can-be-proved-directly) does not survive the running trajectory. |
| Compare one and two steps | [Single links and pairs](notes/local-variance.md), [sharp staple barrier](notes/staple-barrier.md), [cost of direct bisection](notes/blocking.md), [whole cells](notes/good-cells.md) and [the actual joint chain](notes/joint-blocks.md). The conditional error now vanishes on a growing prefix, including the first two steps. The [magnetic example](notes/magnetic.md) limits an extension by pointwise convexity alone. |
| Control the surviving mean | [All-bond response](notes/mean-gradients.md), [smooth approximation](notes/smooth-mean.md), [coarse flags](notes/coarse-flags.md) and [PionGap compression](notes/pion-frame.md). The near-one spectral weight remains open. |
| Compare exact updates and free controls | [Weighted divergences at two resolutions](notes/divergence.md), [bounded seam and heat flow](notes/bath-flow.md), [massive and massless time bands](notes/band-trial.md) and [four-dimensional free curvature](notes/maxwell.md). The massless bounded free stress has fifth-power slow weight. This does not imply failure on the interacting law. |
| Check obstructions and fallbacks | [Power-sized errors](notes/matching-cost.md), [physical smearing](notes/pion-smearing.md), [the local fluctuation mechanism](notes/pion-fluctuation.md), [straight coarse transports](notes/straight-graphs.md) and [the three-time band test](notes/pion-three-times.md). Straight-edge trials fail even with a growing microscopic diameter. |

### Review and reproducibility

The next independent review should try to break the [coefficient transfer on actual real sectors](notes/two-jet-transfer.md), the [cubic Ward term](notes/lattice-shell.md#5-the-cubic-cross-term) and the [relative control of the signed corrections](notes/patch-repair.md#3-relative-factorization). Earlier checks include the simultaneous gauge fixing in [joint blocks §1](notes/joint-blocks.md#1-independent-integration-coordinates-on-the-joint-law), the two collapsing clusters in [trace-pair recovery](notes/trace-pair.md#why-the-norm-error-vanishes), and the ordered lower limit in [the moving-boundary comparison](notes/directional.md#exact-rate-in-both-ordered-limits). The in-project checks are written derivations and targeted calculations. They do not constitute an external review, new formal verification or a solution for all compact simple groups.

Run [the offline controls](controls/README.md), the [pinned PionGap checks](reference/README.md#pinned-upstream-checks) and, when relevant, the [CUDA comparisons](controls/README.md#local-wilson-calculation). The [budget](RESOURCES.md) is a planning estimate. No production simulation of the matched interacting label has been performed.
