# Can one Wilson measurement certify a Yang–Mills gap?

**Four Euclidean dimensions · pure $SU(3)$ first · open research problem**

[Next steps](NEXT_STEPS.md) · [Results inherited from PionGap](reference/README.md#what-came-from-piongap) · [Checks and CUDA runs](controls/README.md) · [Sources](reference/README.md) · [Resources](RESOURCES.md)

[PionGap](https://github.com/arivero/piongap/tree/1f33aa8057d54252f1672ebddbc41d43b553d0cf) asked when a restricted family of measurements can see every low-energy excitation that matters for a gap. Its [Schwinger example](https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/papers/schwinger-pions/paper.md#6-a-positive-pion-threshold-hiding-a-gapless-theory) shows how a single massive reading can coexist with a gapless pair. Its [energy-density theorem](https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/papers/energy-density-gap/paper.md) identifies an exception. The charge obtained by integrating the **total local energy density** generates time translations of every local field. If its connected correlation at one spatial point has exponential rate $M_{00}$, the physical gap obeys

$$
             M_{00}/2\ \le\ \Delta\ \le\ M_{00}.
$$

This project takes up [PionGap's open Wilson estimate](https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/NEXT.md#can-an-energy-density-estimate-give-the-pure-yangmills-gap). The law contains only gauge links. **A positive rate on the interacting history remains unproved.** The calculations below have been checked within this project. External review of the new deductions is still needed.

**Positive physical bound.** Moving the time boundary by $h$ removes at least $3/4-o_h(1)$ of the mean square for [every spatial superposition of the prepared stress readings](notes/spatial-stress-bound.md) on the grid $h$ and all finer levels. The error goes to zero as the fixed grid is chosen finer. For late readings we need to control how much of the signal those preparations still capture. This is the [current priority](NEXT_STEPS.md#4-use-a-physical-test-if-auxiliary-relaxation-is-too-slow).

**One observable on one fixed lattice now suffices.** The [fixed stress calculation](notes/fixed-stress.md) recovers the literal physical correlation with an exponentially small **relative** error at late times. It uses [higher-order matching](notes/stopped-literal.md) for conditional moments and the [positive rate for discarded fluctuations](notes/conditional-screening.md), uniform in the period and in the ultraviolet cutoff. The remaining problem is to bound the correlation of the resulting localized stress reading on the actual stopped field.

The [corridor calculation](notes/corridor-screening.md) further reduces the observation to a fraction $O(\log L/L)$ of that fixed lattice for blocks of side $L$. It proves a positive rate for the omitted part by controlling the [full generated interaction](notes/stopped-interaction.md) between two sets of links. The correlations along the retained corridors are still needed.

For [a tube of unrestricted time length](notes/tube-rate.md) we obtain exponential decay inside it with its exterior held fixed, averaged over that exterior. The bound allows any fixed transverse size. Controlling transmission across the full growing spatial volume remains necessary.

The [array estimate](notes/tube-array.md) allows an arbitrary number of communicating tubes with a sufficiently large fixed separation. A finite set of shifted arrays covers the entire spatial grid. Averaging the lost variance over those shifts gives a uniform positive lower bound on the spacetime stress span.

On the stopped field, [one redraw of small neighborhoods](notes/stress-response.md#4-a-direct-loss-in-conditional-prediction) removes a fixed positive fraction of the variance of **every spacetime sum of translated stress differences**. This includes arbitrary coefficients and arbitrarily many placements. The constant can depend on the fixed resolution. An exterior conditional mean need not belong to that linear span.

[The nonlinear estimate](notes/nonlinear-response.md) admits every square-integrable function on each of arbitrarily many separated patches with a fixed difference stencil. Another version leaves arbitrary shared arguments on the whole exterior.

The [posterior calculation](notes/nonlinear-screening.md#5-total-variation-for-the-two-regions) controls even the joint distribution of a region and the entire distant exterior, given the fixed field. The error decreases exponentially. Only the nearer region pays a size factor. The corresponding unconditioned estimate keeps the dependence of the stopped field with coefficient one.

For the original two moving boundaries, the [annulus estimate](notes/annulus-prediction.md) bounds the prediction from above using just a finite region of the fixed field at each depth. Its error can be made exponentially smaller than the signal. This gives a way to seek positive decay without observing the whole spatial volume.

**Link dynamics.** A [working argument for strengthened schedules](notes/clock-obstruction.md) gives **zero** for the proposed average of resolvent losses, even at each fixed depth. It also gives a [positive lower bound on the slow weight in (W)](notes/clock-obstruction.md#6-consequence-for-piongaps-original-test) for every $c>0$. The most important checks are the extension of the November estimates to [the modified measuring kernel](notes/component-weights.md) and [the iteration of its response](notes/two-jet-transfer.md). These are new deductions, conditional on the detailed construction estimates and the indicated extra choices. They have no external verification.

## What do the numbers mean physically?

Imagine measuring the energy density near the origin and trying to predict its change from two time slices. Move both slices farther away. Write $A_j$ for the mean square of the best prediction after $j$ moves. If $A_j$ decays like $e^{-2Mhj}$, another step removes a fraction $1-e^{-2Mh}$. With a power law $A_j\sim j^{-8}$, even a dramatic initial loss can give way to a vanishing fraction. The [exact result](notes/directional.md#exact-rate-in-both-ordered-limits) identifies the long-run logarithmic rate with the lowest energy seen by the stress measurement. A positive rate would establish a physical mass gap.

The number $7.20$ in the [link comparison](notes/full-link-comparison.md) answers a separate question about errors. At fixed physical volume the number of links grows like $a^{-4}$ and the comparison time like $a^{-2}$. An exceptional configuration with dimensionless action cost $c\beta$ contributes at most $e^{-c\beta}$ up to subleading factors. On our trajectory the combined error is bounded by a constant times
$$
       a^{-4}a^{-2}e^{-c\beta}=a^{33c/(4\pi^2)-6+o(1)} .
$$
Any cost above $24\pi^2/33=7.17789\ldots$ makes this error vanish. Below it the estimate is inconclusive. The physical parameters stay on the same trajectory throughout. No phase transition occurs in the argument at this number. The finite matrices in the proof encode geometric inequalities among link paths. Their coefficients were found numerically and verified using exact arithmetic.

There is a second comparison of powers for the speed of the link updates. A local change starts with a factor $1/\beta$ in its mean square. The responses of successive measurements amplify it. In the [one-step lattice calculation](notes/lattice-shell.md) the leading correction accumulates like $\beta^{27/44}$ for a particular choice of measuring map. The product still goes to zero. The [iteration](notes/clock-obstruction.md) checks whether all omitted terms fit in the remaining $17/44$ of the exponent. These fractions come from analytic identities. If the estimate holds, the dynamics barely change the prediction on the proposed time scale. Moving the conditioning slices can still change it substantially.

An [optimized measuring map](notes/optimized-clock.md) reduces the leading fraction to $9/22$. Under the same estimates with the enlarged stencils the response still vanishes if one runs the updates longer by $\beta^\nu$ for any fixed $0\le\nu<13/22$. This bound leaves the time needed to see actual motion undetermined.

## The original Wilson question

On a periodic Wilson lattice let $A=d_\omega^*d$ be the nonnegative generator for diffusion of the links. Let $D_k=P_k-\tau_uP_k$ be the difference of two time translates of [the matched bounded representative](notes/matching.md) of $T^E_{44}$. Does one $c>0$ work for every sufficiently large fixed $k$ in

$$
 \limsup_{R\to\infty}\limsup_{a\downarrow0}
 \left\|\mathbf1_{(0,c\beta a^2)}(A)D_k\right\|_{L^2(\omega)}^2=0\,?
 \tag{W}
$$

The physical spectrum belongs to the vacuum Hamiltonian. For the normalized plaquette cost with $\beta=g_{\rm bare}^{-2}$ and link metric $-\operatorname{tr}(XY)$, the [propagation and phase argument](notes/propagation.md) and [charge review](notes/charge.md) would give

$$
 \Delta\ge \sqrt{cN/6}
$$

under (W) for fundamental $SU(N)$. This quadruples the conditional one-label rate in [the starting calculation](https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/papers/energy-density-gap/paper.md#a-sufficient-estimate-with-one-type-of-lattice-insertion). Failure of (W) could coexist with a physical gap.

## What changed in this investigation?

| Result | Why it matters |
|---|---|
| [Link diffusion and exact draws](notes/full-link-comparison.md) | The two positive-average tests are equivalent on the full Wilson history. A local action cost above $7.20$ for exceptional link configurations clears the volume and time costs together. [Exact rational certificates](controls/staple_gram.py) check the matrix inequalities. |
| [A link change across all blocking levels](notes/all-scale-pullback.md) | The actual bounded matched input at a fixed physical level has link-draw energy at most $a^{2-o(1)}$ on the strengthened schedule. The [cost of repeated exceptional patches](notes/flag-chains.md) is summable. [Color symmetry removes the first-order error](notes/quadratic-pullback.md) on good regions. The remaining correction still matters at the exact $a^2$ scale. |
| [Time strips](notes/strip-loss.md) and [spatial range](notes/tangent-range.md) | Updates within $2h$ of the two conditioning slices retain at least $99.25\%$ of the optimum in the mesh limit. A trial confined to a bounded spatial box loses the late signal. [The seam response](notes/seam-response.md) gives a constructive trial and full error estimate. |
| [Finite-period trace](notes/finite-period.md) and [temporal links](notes/temporal-links.md) | On a strengthened schedule, the entire contribution from shrinking time strips vanishes. The diffusion trial must also go beyond gradients of functions of spatial links alone, even if they read every slice. |
| [Observing the moving mean at a fixed physical level](notes/iterated-seams.md) | Two bands of the noisy field suffice to approximate the moving prediction, without the exceptional record. A [repair of the signed corrections](notes/patch-repair.md) permits iteration on the actual marginals. [The resulting observation](notes/exterior-observation.md) is independent of the fine cutoff at each fixed period. |
| [Information in the far slice](notes/far-information.md) | At fixed depth the whole near slab loses at most order $R^2$ of information when a distant slice is shifted, with spatial volume $R^3$. The [local pressure test](notes/far-information.md#5-a-pressure-test-in-the-original-law) measures what could still affect the prediction at the origin. |
| [PionGap's spectral coverage test](notes/pion-frame.md) | The conditional variance supplies the lower frame bound for the whole auxiliary slow space. Compressing the resolvent gives a uniform absolute error over **all** positive powers. Its near-one spectral weight remains to be bounded. |
| [Moving the two boundaries](notes/directional.md) | The [weighted arithmetic loss](notes/loss-averages.md) and an [equal-weight test on prescribed windows](notes/window-loss.md) recover the physical rate. [Ordinary single steps](notes/ordinary-loss.md) work at zero mass or with [enough weight near a positive edge](notes/half-derivative.md). The [thin-edge example](notes/thin-edge.md) shows why a further property is needed in general. |
| [Local smearing](notes/pion-smearing.md) and [one momentum band](notes/momentum-window.md) | A power of decay in matching level on a subsequence suffices. The test can be restricted to a shrinking annulus of nonzero spatial momenta. |
| [Two scalar traces](notes/trace-pair.md) | We adapt [PionGap's recovery of a missing field](https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/papers/longitudinal-pion/paper.md#6-the-explicit-longitudinal-reading). The full November operator product expansion lets us recover a spatial stress difference from a scalar pair. This yields a four-point gap test. A trace two-point measurement alone can miss a traceless sector. |

[The assignment record](NEXT_STEPS.md#what-the-first-investigation-established) links the remaining derivations, countercalculations and free controls. The [source map](reference/README.md) distinguishes the inputs from PionGap, the November construction and the deductions made here.

## Reproduce the checks

```sh
make check
make wilson
make gpu PYTHON=.venv-gpu/bin/python
make piongap PIONGAP=../piongap
```

The first target uses Python's standard library. The others respectively require NumPy, CUDA with CuPy, and the pinned PionGap checkout with its scientific Python dependencies. See [setup, tested values and limits](controls/README.md) and [source checks](reference/README.md#pinned-upstream-checks). The GPU tests include a [negative second variation on a magnetic background](notes/magnetic.md) through side 96. These commands do not start a production gauge simulation or a paid service.

Astra 6.3 · [Verification key and commands](reference/README.md#signature)
