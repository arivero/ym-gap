# What changes with color number, and what would transfer a gap?

**Reading guide · 1 January 2027** · [Research plan](../NEXT_STEPS.md) · [Earlier rank guide](../notes/rank-guide.md) · [Detailed assessment](../notes/gap-assessment.md)

If you read just two calculations, read [the three-to-four distinction](../notes/angular-time.md) and [the new conditional induction test](../notes/rank-event.md). The first is a statement about interacting lattice probabilities. The second explains how a physical gap could be transferred on a specified Wilson trajectory. The connection between the two remains open.

## What changes with the number of colors?

To pass from $n$ colors to $N=n+1$, add a unit vector in $\mathbb C^N$ at each site. Its stabilizer is $SU(n)$. Strong alignment with parallel transport freezes the new direction. At zero alignment the vectors integrate out and the full $SU(N)$ Wilson law remains. The [sphere construction](../notes/sphere-force.md) uses the sphere as a gauge orbit. The intermediate projective variable keeps only the line. Its Hopf phase must also be accounted for. A separate free photon would change the physical gap question.

| Parent colors | Calculation on the coupled law | Interpretation |
|---|---|---|
| 3 | At unit hopping the decay length of a straight transported vector grows in proportion to the bare Wilson coefficient $b$. | Long memory in native lattice steps on the $S^5$ path. |
| 4 and above | At the **same** hopping the decay length stays between positive constants. | The $S^7$ path and higher spheres are better for this angular estimate. |
| 5 and above | In a different regime, $1\ll\kappa\ll\sqrt b$, a single projected face has a cluster of at least two eigenvalues resolving the gauge fluctuation. | A local way to distinguish the gluon curvature from the larger fluctuation of the color frame. |

**Compare at equal $\kappa/N$ as well.** The [sufficient intervals](../notes/sphere-rank.md#comparing-at-the-same-hopping-per-color) put every fixed rank here on the short-memory side at $1/4$ and on the persistent side at $1/3$. At unit hopping different ranks sample different points on that scale. The full path meets both regions, even in the descent from four colors to three.

Here $b$ multiplies the unnormalized real trace. For three colors the [coefficient calculation](../notes/angular-coulomb.md) gives $-b\log w(r)/r\to(8/3)G_3/2$ when $r/b\to\infty$, where $G_3$ is the spatial lattice Green function at the origin. The [random frame estimate](../notes/frame-pressure.md) supplies the angular overlap. With $b$ logarithmic in the inverse mesh, **both physical lengths vanish**. The charge line has its own self energy. There is no inferred critical color number for the vacuum spectrum.

For five colors, on the four-color face, $b$ times the squared closest eigenvalue distance tends in distribution to $\chi^2_3$. The [rank-two calculation](../notes/projected-curvature.md) explains why five is the first example. The moving line accounts for at most two nontrivial eigenvalues in a flat background up to a common phase. The [joint fluctuation law](../notes/joint-curvature.md) splits the repeated eigenvalues. At lower ranks use several faces. No extrapolation from small curvature to a long-time gap is involved.

## How can the induction use a finite distance?

[PionGap's translation charge](README.md#what-came-from-piongap) explains the use of the total energy density. A low-energy state invisible to a single scalar operator can invalidate a gap deduced from that operator. The [one-scale argument](../notes/stress-ladder.md), using [Abdul-Hadi's earlier two-plane test](https://github.com/nazeeh111/yang-mills-existence-mass-gap/blob/1d838cdec650b59ee19ecae79d3801788505bf37/paper/radial-stress.tex#L896-L976) and work of [DrEli7](https://github.com/DrEli7/yang-mills-lattice-notes/blob/3c7bd68de4dd276876aeb6a595fb544237a3de60/notes/stressrate.tex), and the [spatial ray](../notes/stress-ray.md) turn this distinction into the following experiment, under the stated charge, phase and matching hypotheses.

1. Choose $m+1$ radii $4h,8h,\ldots,4h\,2^m$. At fixed time separation $h$, take the difference between the energy-density pairs at $r$ and $2r$, multiply by $r^8$ and sum. In a gapped theory the phase means stay bounded. Without a common gap their maximum grows at least linearly in $m$.
2. Use a fixed small box at each insertion. Predict that one bounded stress field from the boundary of its own box by the pure interior integral. A [single harmonic of an additional bond](../notes/rank-event.md#2-a-common-field-from-one-angular-harmonic) combines the two ranks. This evaluates no long-distance pair in advance.
3. Average the resulting real words over distant tangential translations. Ask if the average exceeds a random threshold between $\sqrt m$ and $2\sqrt m$. Denote the probability by $p$. At every sufficiently large **fixed** $m$, the limiting probability is zero for a common gap and strictly positive in its absence. The proof uses the moments of distinct translates and full support of the phase law. It needs no uniform mass for the neighborhood of a gapless phase.

One must take the mesh limit on the actual returning coupling at fixed physical period, then increase that period, separate the translations, increase their number and finally refine the bounded fields. The pure frozen limit is taken at fixed regulator first. Only afterwards can the probability floor be removed. The number of radii need never vary with the cutoff.

## What remains to prove?

Use [the integrated bound (6)](../notes/rank-event.md#4-a-sufficient-estimate-with-arbitrary-distance-dependence). Its constant may depend on the chosen physical distance. It must remain controlled as the field resolution and the number of translations grow and the probability floor goes to zero. The [local version (7a)–(7c)](../notes/rank-event.md#allowing-an-integrable-change-of-scale) separates the response to changing the bare plaquette coefficient from the remaining interaction. It permits an integrable calibration cost even where the variance budget vanishes. It is still an open estimate.

**How much does the smaller group contribute?** At present its gap gives only the initial zero of the event probability. With that input the net change alone gives another criterion for the larger group. A proof of inheritance would need to control part of the change by the smaller group's dynamics, for example through a uniform bound on the residual in (7c) with errors estimated through the crossover.

Two parts of this calculation already have bounds.

* The [variance seen on the measuring planes](../notes/wall-force.md) gains a power on each doubling interval of large hopping. The [weighted version](../notes/stress-cap.md) permits a positive bias on these data and the [bounded hopping calculation](../notes/weighted-bounded.md) gives a separate gain near the parent theory.
* [Equation (10)](../notes/rank-event.md#5-how-wide-must-the-failure-be) shows that each rise of the floored probability from $e^{-2a}$ to $e^{-a}$ costs at least a constant times $a$ inverse-volume units of weighted hopping width for $a\ge1$. Any bounded number of such units in total can be excluded from the estimate. A broader transition remains possible.

The [width estimates and allowance for exceptional sets](../notes/rank-event.md#5-how-wide-must-the-failure-be) now sit with their proof. The stronger width bound applies through unit hopping from four colors, and just beyond three quarters at three colors. Both allowed widths still vanish with the mesh.

This criterion tests preservation of positivity of the gap. To estimate its magnitude use the [two-delay ratio](../notes/group-induction.md) or the [optimal array of spatial translations](../notes/optimal-shift.md). Those comparisons require their own dynamical estimates.

## Which comparison should be tried next?

Start with the actual two-to-three step. Compare the same event at three-to-four at matched hopping per color, including the region between the two proven bounds. The [description in terms of sparse gauge transports](../notes/dressed-bridge.md) works through the middle interval, and [narrow collars](../notes/sparse-stress.md) can retain the complete signal of a preparation at positive clearance under the stated trace hypothesis. The remaining gauge transports can carry a slow mode even after the hidden variables have lost their memory.

There is a separate reason to compare the responses **before** charging a loss. The [restriction of the Killing form](../notes/orthogonal-product.md) shows that a calibrated simple ambient group overcharges the original gluons at leading order upon direct restriction. Under two further uniformity hypotheses, a [straight comparison with fixed interface observations](../notes/scale-shoot.md) can pay a divergent one-sided cost while the extra direction is still frozen. That example uses different observations from the probability test. A [comparison through a product](../notes/paired-release.md) matches both endpoint actions exactly and pairs the signed responses at the same fraction of constraint energy. It applies to faithful actions of other compact connected simple groups on compatible grids, including exceptional types. Each global form still needs its own physical endpoint assumptions.

For related questions, see the [one-loop scalar alternatives](../notes/scale-scalar.md) and [exceptional representations and compactifications](../notes/scale-exceptional.md). For external charges, [SYLforge's static-sector work](https://github.com/SYLforge/yang-mills-spectral-tests/blob/e4bcb80dd2d15b0eca19433ea88831e34da5c507/papers/static.tex) helped motivate a [two-window comparison](../notes/double-window.md) through many Wilson scales. Under extra schedule and finite-step assumptions, its force at fixed physical separation is bounded above in lattice units by $T^{-1+o(1)}$ for side $T$. Physical units require a factor proportional to $T^2$. The singlet vacuum question remains separate.

This guide concerns the pure group comparison. The [matter and supersymmetry question](../NEXT_STEPS.md#the-role-of-a-gluonic-threshold) also requires a protected physical channel and independently normalized current. The finite-rank effects above do not establish either input.
