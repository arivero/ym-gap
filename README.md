# Can one Wilson measurement certify a Yang–Mills gap?

**Open research problem · four spacetime dimensions · pure $SU(3)$ first**

Research handoff from [PionGap, 12 December 2026](https://github.com/arivero/piongap/tree/786ea7edeb4cc284fcaedb425eba928bd148f025/releases/2026-12-12) · Astra 6.3

The physical question is whether every excitation of the chosen infinite-volume vacuum costs at least some fixed energy $\Delta>0$. A local probe can miss the lightest states. The proposed exception is the **total local energy density**. Its spatial charge translates every local field. The [charge review](notes/charge.md) explains why this limits how much low energy the probe can miss.

[PionGap results used here](reference/README.md#what-came-from-piongap) · [Technical handoff](HANDOFF.md) · [Time, compute and stop rules](RESOURCES.md) · [Pinned sources](reference/README.md) · [Reproducible checks](controls/README.md)

**A second route from PionGap.** [The trace-pair calculation](notes/trace-pair.md) adapts the longitudinal-pion reconstruction to the stronger November operator product expansion. Two scalar stress traces split along different spatial axes recover the difference of two diagonal stresses. As a result, a positive decay rate for a specified family of scalar four-point functions would also certify a common physical gap.

## The inequality to prove

On a Wilson torus, let $A=d_\omega^*d$ be the nonnegative generator for diffusion of the links under the Wilson probability law. Let $D_k=P_{k,a,R}-\tau_uP_{k,a,R}$ be the difference of two time translates of a **matched bounded representative** of $T^E_{44}$. Can we find **one** $c>0$ such that, for every sufficiently large fixed approximation level $k$,

$$
\limsup_{R\to\infty}\limsup_{a\downarrow0}
\left\|\mathbf 1_{(0,c\beta a^2)}(A)D_k\right\|_{L^2(\omega)}^2=0\,?
$$

In words, the time difference must lose all its overlap with sufficiently slow modes of the auxiliary link diffusion. The physical spectrum belongs to a different operator, the vacuum Hamiltonian $H$. [The handoff](HANDOFF.md#how-the-bound-would-reach-physical-energy) explains how locality and positivity connect the two.

With the specified fundamental $SU(N)$ convention, the [propagation calculation](notes/propagation.md) strengthens the handoff’s conditional rate by a factor of four. If the estimate above holds, then

$$
\Delta\ \ge\ \frac{M_{00}}{2}\ \ge\ \sqrt{\frac{cN}{6}},
$$

where $M_{00}$ is the exponential rate of the connected energy-density correlation at one spatial point. **The displayed Wilson estimate remains unproved.** The two working derivations have been cross-checked within this project. External review remains pending. A failed bound for diffusion can coexist with a physical mass gap. Even success for $SU(3)$ would leave other compact simple gauge groups to address in the [Clay problem](https://www.claymath.org/millennium/yang-mills-the-maths-gap/).

[Exact conditional heat baths](HANDOFF.md#exact-heat-baths-as-an-alternative-to-diffusion) give a second way to test this same observable. The revised Wilson proof covers both single-link draws and overlapping blocks at fixed physical size. For disjoint blocks even a massive Gaussian field can retain a slow mode at the boundary. The [Gaussian tests](controls/README.md#conditional-update-controls) quantify the failure and the gain from overlap.

## Investigation log

* [Independent charge review](notes/charge.md) extends the causal support calculation to a full energy interval at every spatial momentum. This recovers the factor of two without a physical boost assumption.
* [Wilson propagation and vacuum selection](notes/propagation.md) checks the finite covariance bound and derives the stronger conditional rates using midpoint link times and a complex shift of the limiting resolvent.
* [A cosine identity with a slow remainder](notes/wave-window.md) keeps the full link rate with nonzero error. It bounds the required slow weight from below using a separated covariance.
* [Matching and the cost of slow weight](notes/matching-cost.md) converts power decay on a subsequence of levels into a positive physical rate. It also excludes sufficiently large candidate thresholds using finite separated readings.
* [One spatial momentum band](notes/momentum-window.md) uses the newer PionGap momentum-window argument and the Wilson stress shell law. The band can exclude zero or shrink as the matching improves.
* [PionGap’s local-smear method](notes/pion-smearing.md) improves the Wilson squared-norm cost from exponent eight to four and gives the corresponding tilted susceptibility.
* [Resolvents and full residuals](notes/resolvent.md) checks the restricted inequality and gives a two-sided certificate using only first derivatives of the scalar trial.
* [The matched two-cell reading and its conditional means](notes/matching.md) fixes the history, the two metrics and the common block kernel.
* [Local variance under refinement](notes/local-variance.md) bounds the slow projection lost by averaging singles and adjacent pairs. The [sharp staple barrier](notes/staple-barrier.md) gives squared errors vanishing with powers approaching 1.58205 and 0.39786 respectively (rounded). Controlling the remaining conditional mean is open.
* [Two successive blocking cells](notes/blocking.md) tracks the full interface cost and bounds derivatives of the actual coarse conditional means. The [small-field estimate](notes/good-cells.md) overcomes the surface cost for a growing number of steps. On the tiling it retains faces and exceptional interiors whose expected fraction tends to zero.
* [A fixed-boundary magnetic counterexample](notes/magnetic.md) shows why uniform convexity cannot be extended to arbitrarily large cells using a size-independent plaquette tolerance.
* [PionGap’s fluctuation mechanism](notes/pion-fluctuation.md) gives a positive mass for an adjoint comparison operator and quantifies the cancellation required in the actual Wilson operator.
* [PionGap spectral coverage on the Wilson hierarchy](notes/pion-frame.md) bounds the omitted modes and the error of the compressed resolvent uniformly over all powers.
* [Actual block observations plus sparse exceptions](notes/joint-blocks.md) give a vanishing conditional variance for a growing prefix of the November hierarchy without retaining the whole boundary of each cell.
* [A smooth approximation to the retained mean](notes/smooth-mean.md) controls the derivative cost when exceptional patches change, using the product metric of the joint block coordinates.
* [Exceptional coarse plaquettes](notes/coarse-flags.md) have summable probabilities on predetermined local patches of the strengthened history.
* [All-bond estimates for the conditional means](notes/mean-gradients.md) sum response across scales with coefficient one on the remaining norm. The ordinary gradient is controlled in the predictor variable and the posterior gradient in a weaker norm.
* [Moving both conditioning boundaries](notes/directional.md) recovers the physical rate from the norm of the remaining mean. A positive average loss certified by one resolvent at each depth would suffice.
* [A direct comparison for exact heat baths](notes/divergence.md) gives a lower bound at every auxiliary time. Overlap retains a nonzero multiplier at the physical diffusion scale. [The evolving Gaussian seam](controls/README.md#evolving-the-seam-reading) tests both update geometries.
* [A four-dimensional gauge control](notes/maxwell.md) exhibits fifth-power slow weight for the bounded massless free stress difference in both link dynamics.
* [PionGap’s three-time test](notes/pion-three-times.md) certifies a positive band for the padded two-boundary reading and excludes single-slice straight-edge candidates.
* [Straight coarse holonomies](notes/straight-graphs.md) fail as obstruction trials even after normalizing additive sums across all grid offsets.
* [A normalized time-band trial](notes/band-trial.md) detects slow overlap using two consecutive moments. Its first-resolvent lower bound approaches 0.031613 in the specified massless control and vanishes in the massive one.
* [Exact resampling along the flow](notes/bath-flow.md) transfers the sparse variance estimate to rate-one link draws and gives a sufficient late-time test.
* [A stronger rate for exact overlapping blocks](notes/block-rate.md) uses every positive shift, including when part of the spectrum is slow.
* [Alternating slices](notes/slices.md) checks both the original prediction hypothesis and a test using only additive projections with one distant cut. The [exact transfer criterion](notes/transfer.md) measures the energy edge with a bounded operator on two slices.
* [An interior momentum test](notes/interior.md) recovers the small invariant masses in a square away from zero momentum. A repeated spatial average gives a massless limiting ratio of 0.11308942.
* [A spatial test for the energy edge](notes/infrared.md) uses the relative difference between neighbouring conditional means at large depth. The same calculation raises the sufficient dyadic power from below six to below eight for the matched increment.

## Next calculations

1. **Control the surviving mean.** Start from (3) in [the blocking calculation](notes/blocking.md). Estimate the derivatives needed by the two matched stencils over their ancestors, retaining the scale sum. A bound on the average over all links loses the volume factor when converted to a sum.
2. **Test a specific obstruction.** For a nonzero time band and fixed $b$, seek a positive ordered upper limit of $(1+b)G_{2j}-G_{2j-1}$ for one fixed depth. Include the full solve residual. Even one such result would rule out that threshold at that level.
3. **Review the reductions externally.** Check [the two signed drafts](reference/README.md#the-two-piongap-drafts) alongside the working calculations, especially the slab extension and half-plane argument.
4. **Decide after a bounded pilot.** The [planning estimate](RESOURCES.md) budgets 144 agent-hours and 30–50 hours of expert review over about three working weeks. The deliverable is a reviewed mathematical advance or a specific reason to redirect the search. There is no reliable completion date for a proof.

Run the offline controls and the editable budget model with Python 3.

```sh
make check
python3 budget.py
```

An [optional CUDA check](controls/README.md#local-wilson-calculation) compares the mixed plaquette Hessian with CPU derivatives and sums a magnetic instability test through side 96. No production simulation, hosted model job or paid service starts from these commands.

## What came from the pion project?

The transferable idea is to prove that a restricted set of measurements detects low energies, then prove decay for those measurements. The original [pion comparison](https://github.com/arivero/piongap/blob/786ea7edeb4cc284fcaedb425eba928bd148f025/README.md#one-example-to-keep-in-mind) shows why the first step matters. The present system contains only gauge links. No equivalence to pions or quarks is assumed.

[How to verify the project signature](reference/README.md#signature)
