# Next steps for the Yang–Mills gap

**16 December 2026 · Research plan** · [13 December checkpoint](#what-this-pass-established)

**The common physical gap remains open.** Work on pure four-dimensional $SU(3)$ on the [specified November history](notes/matching.md). Start with an analytical bound on the change of free energy when all four sides double. This uses the existing comparison of ordinary cubes. The independent physical tests use the late spin-two signal and a fixed-radius translation charge. All three start with analytical estimates.

| Priority | Question | What would change the result? |
|---|---|---|
| 1 · [One physical box, #6](https://github.com/arivero/ym-gap/issues/6) | What remains after cancelling the common local contributions on two cubes? | A small upper bound on the [remaining interacting integral](notes/cube-pressure.md#2-isolate-the-interacting-remainder) at one size, or a decay estimate without fitted constants. A finite table has to stay inside the [error budget](notes/box-error-budget.md). |
| 2 · [Planar stress, #4](https://github.com/arivero/ym-gap/issues/4) | Does a shift of order $\sqrt t$ remove a fixed fraction of the surviving prediction? | A uniform bound along unbounded delays, using [two readings](notes/axial-loss.md) or [one explicit trial](notes/planar-trials.md). An upper bound on the [variance of the redraw profile](notes/strip-share.md) also suffices. |
| 3 · [Translation charge at fixed radius](#the-translation-charge-at-fixed-radius) | Can a fixed spatial measurement recover a uniform fraction of the energy on the specified spin-two packets? | A lower bound in (3a) of the two-window test, allowing error below the squared inner norm in the units given there. Alternatively a positive lower bound on the averaged null-plane trace in [(6) of the virial note](notes/null-virial.md#3-three-consequences). |
| Independent review | Which conclusions survive the ordered limits and passage to every phase? | The [charge at the moving plane](notes/charge-through-seam.md) was reviewed in [#5](https://github.com/arivero/ym-gap/issues/5) and follows from its inputs. Check the [two-cube comparison](notes/finite-period.md#3-comparing-one-step-on-two-cubes) those inputs rest on, and the [transfer and phase argument](notes/box-purity.md#3-returning-to-the-original-experiment) for the box test. |

## The translation charge at fixed radius

**Decision, 16 December.** [The angular calculation](notes/boosted-stress.md) proves a necessary delocalization in the signed stress response if arbitrarily light timelike spin-two weight exists. It uses a fixed momentum cap, either single extremal spin and a bounded stress insertion on finite-energy bands. The original guess of a mass-independent modulus of forward continuity fails for [free scalar and Maxwell pairs](notes/stress-pair.md). Even a gapped massive pair can spread under excessively narrow filtering. Use the [two-window criterion](notes/ward-windows.md) for a converse. A spin-two pole is unnecessary.

**Follow-up, 16 December.** [The null virial note](notes/null-virial.md) makes the comparison in step 1 exact and adds a second formulation. For $b^2R\le P/6$ the vacuum ordering vanishes identically. There $C_b(R)$ is the double commutator (1) and the deficit is the exterior commutator (1b). Under a positive null-energy form, identity (3) leaves the null-plane trace as the only term that can stop transverse spreading, and (6) bounds the lowest mass by the smallest long-time average of that trace. The massless scalar has zero trace on the plane. The free massive scalar saturates the bound. *Fable 5.2, unreviewed.*

1. At one fixed $P,R$ bound $L_b[2C_b(R)-N_b]$ below by $-\epsilon P L_b^2$ for all dyadic windows and a common $\epsilon<1$. Use the actual signed time-smoothed stress and the same normalization on each copy. The comparison with the commutator is exact by [Lemma 1](notes/null-virial.md#1-the-ordinary-test-is-a-double-commutator). Bound the exterior commutator (1b) on the normalized packet. The outer window must stay wider than the inner one. Constants that grow with the reciprocal packet norm lose the argument.
2. For the trace-pair approach check the replicated signed cell budget in [§3](notes/ward-windows.md#3-what-the-short-distance-expansion-can-transfer) at the same stop and offset as the exterior slabs. The tested OPE at fixed arity alone is insufficient. Even with that budget the missing estimate concerns the normalized angular difference of the two central trace pairs. The massless scalar passes operator recovery and fails the required lower bound. In the null formulation the input it lacks is the single trace. Estimate $\langle u,\Theta_0u\rangle$ against $\langle u,S_{\rm tot}u\rangle$ on the same packets, as in [(4)–(6)](notes/null-virial.md#2-a-virial-identity-on-the-null-plane). By (7) there, the estimate must be indifferent to the transverse size of the state.
3. For the sharper transverse length, identify the full light-ray insertion on the physical compact-energy domain and prove positivity and transverse exhaustion. The ordinary signed test does not require these. The same construction is hypothesis (N1) of the virial identity, which also needs the null-plane conservation identities (2) of that note. Use [the planar fourth difference](notes/ward-windows.md#2-a-moment-recursion-and-an-independent-planar-reading) to compare a prepared response with the axial susceptibility. The cube lower cost in (15) is conditional on the earlier box comparison.

Run `make boosted-stress` for the five finite controls. The analytical propagation, angular multiplier and replicated slab arguments need independent proof review.

## The role of a gluonic threshold

**Decision for the matter theory, 16 December.** Start with [the local threshold theorem](notes/gluon-threshold.md). A positive lower edge $M$ of a specified local gluonic operator has two independent consequences. It limits mass transmission to states lighter than $M/2$ by (6). It also bounds the lowest energy and the breaking of a local supercharge acting on that operator by (11)–(17). This question can be pursued in the theory with matter while the pure endpoint remains open.

1. Choose the **same local insertion** on both sides. For a gauge response use the matched coupling derivative, including quark mixing. For a single vector in a Higgs description use an invariant dressed electric field. Measure the first continuum as well as poles. [The interacting fixed-spacing construction](notes/framed-gluons.md#2-a-massless-matter-experiment-at-fixed-spacing) gives a positive threshold and a gapless channel on the very same plaquette. A scalar trace, an odd plaquette, a gauge-fixed propagator and a static-source splitting answer different questions.
2. Use [the current with a mass-difference divergence](notes/gluon-threshold.md#6-a-current-for-which-the-vector-gap-is-the-breaking-parameter) as a normalization check. The next physical calculation is the Gram matrix of its proposed *interacting* variation against the baryon, lepton and gauge spinors. If a lower edge is verified in the parent and a subthreshold response is found, use (4E) or (15) to bound explicit breaking. A discrepancy in pole masses alone does not suffice. The [spontaneous model](notes/gluon-trigger.md) requires the additional odd channel and the measurement in (18).
3. For the [string endpoint question](https://github.com/arivero/qcdstring/issues/16), distinguish a compactly supported dynamical word at fixed length from a static temporal defect. The former permits the thick-cone test at each length. For the [five-flavor color dual](https://github.com/arivero/dualsm/issues/21) the magnetic vector is a separate operator identification problem. Compare the proposed charge with [the two-current test](https://github.com/arivero/dualsm/issues/20). A new partner action must still translate the independent gauge sector in [issue 21](https://github.com/arivero/ym-gap/issues/21).

**A spin-resolved current test.** The [joint support theorem](notes/current-support.md) compares arbitrary open energy–momentum patches. In an exact local supercurrent multiplet compare the positive timelike spin $3/2$ support against the spin-two stress. Use the local differential projections (6) before the comparison. A spin $1/2$ pole does not test this condition. The split charged block fails it by a 33.91 MeV interval. With exact spontaneous breaking, test the three-Goldstino continuum as a source of low weight. There is no requirement of a massless spin $3/2$ particle.

**The lepton test.** The [five-flavor construction](notes/lepton-frame.md) reproduces the left-handed weak labels and a common rest bracket without an elementary lepton in the finite calculation. Check the surviving pole strength against a meson–antibaryon basis, the orbital overlap (10), weak-current residues on both chiralities and the extra charged-vector channels (6). In ordinary QCD the flavor argument (18) obstructs a light lepton in the positive bare-mass regime. In a mixing theory enforce proton and anomaly constraints. At fixed lattice spacing [the occupied-band estimate (23)](notes/lepton-frame.md#4a-a-nonzero-breaking-bound-on-an-interacting-gauge-law) gives a nonzero cost of breaking for very heavy matter. To reach the hadronic question replace both the plaquette and the odd energy bounds by estimates on the actual mass trajectory. Run `make lepton-frame`.

Run `make gluon-threshold`. The [calculations](controls/README.md#creation-thresholds-and-the-current) include the massive charge bracket at nonzero momentum, the color Hessian, the lattice constants and a positive-variation test. The gapless scalar example is anisotropic at fixed spacing. The continuum frame example sends the gauge coupling to zero. A common interacting four-dimensional continuum test is the open step.

**Reverse ordering.** [The light-spinor theorem](notes/light-spinor.md) constructs an actual transition from a higher gluonic band to a mobile spinor below it. The first model preserves particle number. [The second model](notes/light-spinor.md#7-a-test-including-virtual-pairs) includes a dynamical Wilson determinant. It keeps a protected odd sector because the fermion mass is invariant under conjugation of each dressed link independently. [The orientation-dependent Wilson test](notes/oriented-transport.md) now permits spatial hopping that converts an even spinor into an odd one. A global internal involution and a heavy odd triplet protect a local dressed electric probe, even though a single-link conjugation changes the determinant. The measured variation lies below that sector and the summed trial charge cannot be conserved. This is a fixed-spacing control, not a derivation of spontaneous breaking. Next resolve the first odd continuum as the odd carrier is made lighter, and test the same electric insertion in a parent whose charge generates translations. Run `python3 controls/oriented_transport.py`. The [dimensionless criterion (21)](notes/light-spinor.md#8-what-scales-and-what-survives-a-change-of-cutoff) separates a change of units from a continuum limit. For the [three weak doublets](https://github.com/arivero/dualsm/issues/22), test the overlap of a physical charge with these two bands before fitting its breaking scale.

**Direction of causation.** [The revised cause note](notes/gluon-cause.md) keeps the electric identity (9) and the compressed oscillator (23). Gauging matter without the gauge superpartners leaves an explicit Pauli variation even when the spectrum has no gap. Its background form is [Bzowski, Festuccia and Procházka (2.11)](https://arxiv.org/pdf/2011.09978). A nonzero variation below a verified probe threshold forces nonconservation. The bare flux energy, the gluonic vacuum edge and the divergence threshold have distinct roles. Multipion overlap gives upper bounds in (17). A lower threshold requires an independent exclusion.

**What changed on 16 December.** [The flux calculation](notes/flux-splitting.md) determines the lightest odd state of the second-order spin Hamiltonian, the scalar correction and the full interpolation on an open link. It excludes complete asymptotic freedom in the indicated one-loop fundamental scalar systems without Yukawas. [The crossed-channel calculation](notes/crossed-threshold.md) proves the thick-cone envelope, identifies a local lepton term, and gives the missing three-particle contribution to the signed amplitude. [The joint expansion](notes/odd-edge.md) checks (19)–(20), the one-step transfer input and the first mixed term. It places the edge at the cheaper leading cost including the constant inside the logarithm. These results leave the following research questions, in order.

1. **Match a physical splitting.** In a common static-source prescription measure (14) of the flux calculation, its kinetic correction and the charge matrix element. Match the coefficients in (15) on independent rows, then predict another transition. The two static offsets inferred at one spacing are 254 and 450 MeV. The four light-spectator comparisons fail the constant-offset hypothesis. Test a continuum intercept before using a diquark mass. In any elementary ultraviolet escape identify the Yukawa or additional fields that change (12b) and check stability.
2. **Resolve the gauge and baryon action together.** For the $\Lambda$ measure the full complex zero-momentum matrix of a three-quark operator, both field-strength components and the independently normalized current. Include singlet and octet projections and lower-dimensional mixing. Use [the finite-time determinant and tail bound](notes/crossed-threshold.md#3-a-baryon-mass-measurement-with-two-independent-insertions). The published overlaps checked there do not fix that ratio. Find a physical gluonic insertion with a verified edge and test the same current on it. A small fitted tail cannot establish the required zero.
3. **Test one charge on both legs.** The pion–muon matrix element needs divergence support at or below 245.23 MeV. Resolve the signed multiparticle terms in (9) with dynamical leptons. [DualSM](https://github.com/arivero/dualsm/blob/fcad6863643928d2ba9f508b967cdcc2c76c9cf9/papers/GOLDSTINO-RESPONSE.md) needs the Kähler response of the selected neutral branch, a weak form factor and an independently allowed portal. A distinct massless Goldstino at a 200 MeV breaking scale requires a pion overlap below about one part in a million in the stated single-coupling model. [QCDString](https://github.com/arivero/qcdstring/blob/0d3d986b23da9adf5043bd03d32612602f52c104/outputs/2025-where-the-flux-lives/endpoint-partner-test.md) needs to replace the extended static removal map by a dynamical screened transition. Its first-order dressing improves the loss of squared overlap from second to fourth order.
4. **Separate the two lattice limits.** For the cubic matter Hamiltonian specify the magnetic coefficient and the finite-volume sector, and derive the interacting splitting beyond second order. For the framed Wilson law independently review the endpoint count and the uniform contraction in the joint expansion. Compute the next momentum-dependent term of the edge, including the zero at rest of the leading pair overlap. The leading crossover is $2592\kappa^2=\tau^3$. Its relation to a physical continuum rate is unknown.

## The estimate to attack now

Use the unnormalized Haar partition integral $\mathfrak Z$ at the **same fine spacing and bare coupling** $\beta_{a,R}$ on the returning cube and both comparison cubes. Write $\mathcal L=\liminf_{R\to\infty}\liminf_{a\downarrow0}$ along the selected periods. At one fixed admissible length $U$ seek

$$
 \mathcal L Q(U)\le\log(20/19),\qquad
 Q(U)=16\log\mathfrak Z(U^4)-\log\mathfrak Z((2U)^4).
$$

[Four side doublings](notes/cube-pressure.md#1-four-doublings) bound the rectangular exchange cost by $Q(U)$. Under the working one-box derivation this gives $\Delta_\alpha\ge1/(5U)$ in every selected phase. The derivation uses all separated words. Identifying the original moving prediction is a separate step.

1. **Cancel the volume term before estimating.** At the same sufficiently fine stop $m$, separate the scalar from each unnormalized density as in [equations (3)–(4)](notes/cube-pressure.md#2-isolate-the-interacting-remainder). The scalar error vanishes as $m$ increases at fixed $U$ under the two-cube assumptions. Keep the two remaining log integrals together, including the generated interactions, flags and signed terms.
2. **Bound the remainder.** Pair all contributions known to lift identically on both cubes. Account for coefficient mismatches and for terms that wrap around the period, including the neutral sector. If using a connected expansion, control its remainder on the full stopped law. An upper bound of $1/20$ on the resulting log difference in ordered lower limit along unbounded $m$ gives strict slack in the displayed test.
3. **Avoid estimating large constants.** A [power saving beyond inverse four-volume](notes/cube-pressure.md#3-a-target-without-a-fitted-scale) in the remaining log integral per site suffices with the stated slowly refining stop. The stop stays fixed for each physical size through both limits. At the fine cutoff [fixing the same tangential links periodically](notes/cube-pressure.md#5-exact-cancellation-on-the-fine-lattice) cancels the interiors exactly. Check any use of this identity after blocking for interactions crossing the walls.

**Decision.** Report the first contribution that cannot be paired and its dependence on size and resolution. A finite bound per site or a fit to a few volumes leaves the required smallness open. If the extra three doubling costs are the obstacle, return to the rectangular inequality below. If the neutral remainder is still uncontrolled, turn to the independent planar estimate.

### A separate fixed-box criterion

The original rectangular test is less demanding at the same size. If it succeeds at $T$, [the enlargement argument](notes/cube-pressure.md#4-how-much-does-using-cubes-cost) gives a successful cube test by $6T$. Keep the original rate in that case. No sixfold enlargement is required for a measurement.

**A test at one physical size.** At the returning coupling on $(T,2T,2T,2T)$ with $T$ fixed, one option is the [finite table of two opposite bands](notes/stopped-purity.md#1-observation-and-result) on the actual stopped field. Bound the [sum of squared minors (3)](notes/box-purity.md#1-what-the-swap-measures) of its entrywise square root, with the factor two and the [upper error (10)](notes/stopped-purity.md#4-spectral-convergence-and-the-test-to-perform), by $1/20$ in ordered lower limit. This would give $\Delta_\alpha\ge1/(5T)$ and [positive loss at every depth](notes/box-purity.md). The approximation to the entire thermal spectrum is uniform at fixed $T$. Its constants can grow with $T$. The table is finite but its physical entries are unknown.

**The rectangular test in thermal units.** The [pressure identity](notes/box-thermal.md) gives $d=1-e^{-16\hat p}$, with $\hat p$ the integral-method pressure at temperature $1/T$ and aspect ratio two. Published continuum data and a string model for the flux sectors place $d\le1/20$ at $T\ge2.11/\sqrt\sigma$, about 0.86 fm, and the split test below at about 0.98 fm. These estimates by Fable 5.2 xmax guide a choice of scale. They supply no upper bound for the full cube difference or the rectangular deficit on the returning family.

**An $SU(3)$ version of the table test.** [The 27 electric-flux sectors and the resolved spatial momenta](notes/twisted-purity.md) can be read from that same table. At one common physical size, bound the loss of affinity under one spatial center cut by $0.003$ and the exchange deficit of the orbit table by $0.01$. The resulting deficit is below $0.0492$ before the fixed-stop error. Keep both tests on the same returning family. The orbit test still contains interacting neutral degrees of freedom.

### The graded start and the pure endpoint

**Decision for the supersymmetric route.** Keep the pure endpoint open. The [independent derivation of the starting budget](notes/baryon-charge.md#1-check-of-the-starting-calculation) gives $P_b=0.00987822443\ldots$ at $m=4/(\Sigma V)$. Its normalization, contacts and the two volumes must refer to the same fields. A pure-vacuum gap and the index alone do not control this square.

1. For the [extensive bound (L2)](notes/baryon-charge.md#4a-two-chiral-products-give-the-extensive-bound), establish the local product primitives and their fixed-smear energy bounds on the **spatial torus**. Bound the ordinary reference energy integral (17) and the real one-point function underlying (21) with the strengthened source range. Check the summable difference (L14) with identical local insertions on the two periods. For a weaker start [the odd-parity test and (23)](notes/baryon-charge.md#4-a-uniform-estimate-on-the-square) suffice with the compressed cubic. The normalized spinor matrix in (11) and the lepton comparison (20) distinguish direct and mixed contributions.
2. Bound the [combined contact in (29)](notes/baryon-charge.md#restoring-the-local-mass) with the matched regulator, including any leakage outside the causal patch. A common scalar density cancels. A field-dependent counterterm needs its own variation.
3. At fixed target scale bound the **positive** period response through the actual gluino and matter thresholds. Include the gauge derivative (39). [The Wilson comparison (43)](notes/baryon-charge.md#a-different-last-step-with-both-kinds-of-color-matter) gives a positive local gauge law near the unsubtracted bare-mass endpoint. It leaves the cost of switching on its compensating action and reaching that window from the tuned theory. An increase of at most $0.0414$ over the reference on one ordered extraction would suffice if the remaining endpoint cost vanishes. No such extraction is known. See [issue 21](https://github.com/arivero/ym-gap/issues/21).

**A positive upper bound for the interpolation.** Use the [energy-sum and midpoint tests (5)–(10)](notes/gap-response.md#3-thermal-response-using-only-positive-measurements). Keep the derivative of the returning gauge calibration in the measured insertion. On an ordinary segment the dimensionless integral $T\int \sqrt{v_{T,n}}\thinspace ds\le0.1005$ would suffice with initial error at most $0.010$ including the spin switch and final error $0.0062$. For the graded interval retain the average parity and the ordinary heat factors. The exact free eight-vector example crosses the target at $8.0597<TM_{\min}<8.0598$. This is a scale test for the example only.

Run `make baryon-charge` for the rational margins, counterexamples and finite matrix checks. The [inputs and scope](reference/baryon-charge.md) distinguish the local PionGap draft from the additional estimates.

## Independent planar test

Start with [the two-reading test](notes/axial-loss.md) checked in [#17](https://github.com/arivero/ym-gap/issues/17). The bound it needs along unbounded delays is [#4](https://github.com/arivero/ym-gap/issues/4). For the [matched planar source](notes/transverse-displacement.md#1-what-to-measure), let $W(t,x)$ be the physical prediction correlation at delay $t$ and axial shift $x$. Put $F(t)=W(t,0)$, $\chi(t)=\int W(t,x)\thinspace dx$ and let $M$ be the lowest spin-two threshold across the selected phases. Fix $u>0$. In the physical limit an axial shift $x_t=\sqrt{2ut+u^2}$ gives

$$
      1-\frac{W(t,x_t)}{W(t,0)}
         =1-\frac{F(t+u)}{F(t)}\ \downarrow\ 1-e^{-uM}.
$$

A positive lower bound along an unbounded sequence would give the common gap through the spin-two charge comparison. One finite delay bounds the edge $M$ from above. Keep matching errors relative to the surviving norm at each fixed delay.

**If a mixed correlation is easier to bound**, use [the antipodal projection from #19](notes/planar-trials.md#1-three-correlations). For the matched planar insertion $Y$ and one near-slice trial $Z$ odd under reflection about $x_3=d$ with $2d\sim b\sqrt t$ and $b>0$, bound $|\langle Y,Z\rangle|^2$ below by a fixed positive fraction of $\langle\Theta_\tau Y,Y\rangle\thinspace \langle Z,Z\rangle$. This needs only three correlations. It bypasses the displaced far boundary and the auxiliary clock.

**Trial choice.** Let the center spread as $\sqrt t$. Try [one local flowed magnetic tensor or a pair with fixed internal width](notes/planar-trials.md#2-keep-the-internal-size-independent) alongside the widening pair. The [Gaussian overlap](notes/planar-trials.md#3-an-analytic-check-of-sensitivity) shows how a widening trial can miss a compact state. Use the same matched source for every comparison.

### The displacement moment

Prepare [the planar stress (1)](notes/transverse-displacement.md#1-what-to-measure) with one fixed compact test. At $t=2(j+1)h$ seek a finite $B$ such that

$$
       \int_{\mathbb R} x^2 W(t,x)\thinspace dx
            =\int_t^\infty v\chi(v)\thinspace dv \ \le\ B t\chi(t)
$$

along an unbounded sequence. The equality is derived in [the moment calculation](notes/transverse-displacement.md#4-a-moment-and-a-directly-measurable-loss). The inequality would give $\Delta_\alpha\ge1/(2B)$ and loss at least $1-e^{-h/B}$ for the original increment at every depth. The [summability estimate (7)](notes/transverse-displacement.md#5-summability-and-a-test-at-successive-doublings) also permits the comparison (8) with a logarithmic loss.

For a direct tail argument split at $|x|=b\sqrt t$. The inside costs at most $b^2t\chi(t)$. The outside must retain the same denominator after conditioning. The [finite-radius prescription](notes/transverse-displacement.md#4-a-moment-and-a-directly-measurable-loss) permits $L_t/\sqrt t\to\infty$.

For the original energy-density predictor use its [positive three-dimensional displacement probability (1)](notes/pion-displacement.md). The corresponding second moment bound is $6Bt$ and yields the same gap estimate. Equivalently obtain a positive lower bound at one [nonzero spatial frequency](notes/pion-displacement.md#3-growth-of-the-second-moment) of magnitude $c/\sqrt t$. Both displacement constructions use the unmodified pure Wilson law.

### The original energy-density loss

The [calculation across the conditioning plane](notes/charge-through-seam.md#5-the-exact-moving-loss) now identifies the original squared prediction $A_j$ with the reflected stress reading $e_j$ at each fixed depth after refinement and period growth. Thus the loss in the actual experiment decreases to its long-run average. For the **physical** fractions it suffices to prove, at any unbounded sequence of individual depths,

$$
       \mathcal L\left(1-A_{j+1}/A_j\right)\ge\epsilon>0 .
$$

The present explicit lower bound is $1-b_{j+1}/b_j$ for $b_j=(j+1)^{-6}-2(j+2)^{-6}+(j+3)^{-6}$. It gives $8\log J-O(1)$ cumulative loss, while a positive average requires linear growth. No hypothesis about the sharpness of the spectral onset is needed.

## When numerical work would help

Start with the written estimates. The [exact check](controls/cube_pressure.py) uses rational arithmetic and link indices only. The analytic argument needs no pressure scan or numerical reconstruction of the probability table. Reuse the [stored flow results](notes/slice-flow.md) for the scalar control. They lack the spatially resolved trial and mixed stress reading. Consider a new run only if a comparison between specified trials would change the next analytic estimate and the surviving norm can be resolved. A finite plateau cannot certify the late bound.

The earlier link-clock and microscopic screening studies below are background. Reopen them for a mechanism controlling the surviving color-neutral signal, with the [conditional obstruction](notes/clock-obstruction.md) checked on the same schedule. Matter applications belong to PionGap.

## What this pass established

**13 December 2026 · Astra 6.3** · Working derivations pending independent review.

| Question | Result and limit |
|---|---|
| What does moving the boundaries measure? | For the original stress difference, the [limiting loss per step and its long-run average](notes/charge-through-seam.md#5-the-exact-moving-loss) both approach $1-e^{-2hM_{\ast}}$, with $M_{\ast}$ the lowest energy seen across the selected phases. The explicit cumulative lower bound grows as $8\log J-O(1)$. A positive average needs growth proportional to $J$. |
| Where is a positive rate known? | At fixed spatial side $S$ the [transfer estimate](notes/spatial-torus.md#6-counting-a-time-interface-once) gives a rate at least $e^{-C_m(1+S^3)}$ in physical units. Its dependence on $S$ prevents passage to growing cubes. |
| What is the main new measurement? | The [compact planar stress](notes/transverse-displacement.md) removes longitudinal and null contributions. Its axial correlation is positive. Its displacement variance per unit time tends to the reciprocal of the spin-two threshold. That threshold still controls the full gap within a factor of two. |
| What do the short-distance estimates buy? | [Separated color lines](notes/temporal-lines.md) have a computable prediction rate. The [magnetic](notes/magnetic-weight.md) and [conditioned electric](notes/electric-weight.md) plaquette gradients give the same normalized limiting weights. These local estimates do not yet bound the surviving, color-neutral stress prediction at long times. |

**Provenance.** The [PionGap source map](reference/README.md#what-came-from-piongap) and the [two GitHub searches](reference/github-2026-12-13.md) give the sources and exact revisions. For the planar measurement compare [Shen, §25](reference/Shen-Wilson-transfer-24692288.md) and [Magicalliuning, §§1–3](https://gist.github.com/Magicalliuning/ca0892771c57d149035c48c5167474ea/58ff2bd54cecaa453f4b1b3284426c4f7b4f6264). For the finite box compare [the endpoint exchange in Ernest Yeung's mathphysics](https://github.com/ernestyalumni/mathphysics/blob/76aec828cbe46f45acd05829c79aa6d6d733a4a2/docs/plans/yang-mills-mass-gap/notes/YM-R13-replica-swap.md#endpoint-exchange) and [the enlargement argument](https://github.com/ernestyalumni/mathphysics/blob/76aec828cbe46f45acd05829c79aa6d6d733a4a2/docs/plans/yang-mills-mass-gap/notes/YM-R134-one-unit-growth.md). The supporting notes credit the other ingredients at their point of use.

## Research discussions

The issues preserve the questions, sources, assumptions and proposed tests at the [13 December checkpoint](https://github.com/arivero/ym-gap/commit/5d0930935027e28fde0ab2ffead77cbad157b141). The [current priorities](#the-estimate-to-attack-now) supersede the restart order in the checkpoint.

| Topic | Open questions at the checkpoint |
|---|---|
| Interpreting evidence | [#1 Glueballs and the physical gap](https://github.com/arivero/ym-gap/issues/1) · [#2 Numerical lattice evidence](https://github.com/arivero/ym-gap/issues/2) · [#3 What a four-dimensional disproof would require](https://github.com/arivero/ym-gap/issues/3) |
| Confinement and the vacuum spectrum | [#14 Long flux tubes in two, three, four and five spacetime dimensions](https://github.com/arivero/ym-gap/issues/14) · [#15 Weinberg’s color-trapping conjecture and Gross’s distinction](https://github.com/arivero/ym-gap/issues/15) |
| Moving boundaries | [#4 Normalized axial spread](https://github.com/arivero/ym-gap/issues/4) · [#5 The boundary identity and phase selection](https://github.com/arivero/ym-gap/issues/5) · [#12 Variance in a moving strip](https://github.com/arivero/ym-gap/issues/12) · [#17 Two readings at one depth](https://github.com/arivero/ym-gap/issues/17) · [#19 Affinity bound for the strip](https://github.com/arivero/ym-gap/issues/19) |
| One physical box | [#6 Exchange of opposite observations](https://github.com/arivero/ym-gap/issues/6) · [#7 The 27 electric-flux sectors and the neutral remainder](https://github.com/arivero/ym-gap/issues/7) |
| Dynamics and local measurements | [#8 Proof thresholds and auxiliary time](https://github.com/arivero/ym-gap/issues/8) · [#9 From plaquettes to matched stress](https://github.com/arivero/ym-gap/issues/9) · [#10 Persistence under slab redraws](https://github.com/arivero/ym-gap/issues/10) · [#11 Color lines and the surviving neutral signal](https://github.com/arivero/ym-gap/issues/11) · [#18 Shifted solves for the slow weight](https://github.com/arivero/ym-gap/issues/18) |
| Beyond the pure gauge theory | [#13 Group dependence and the low-energy extension](https://github.com/arivero/ym-gap/issues/13) · [#16 Helium-4 binding and iron–nickel matter](https://github.com/arivero/ym-gap/issues/16) |

**Independent checks of the three follow-up proposals (Fable 5.2 xmax, 13 December).** The requested verifications pass and each leaves its physical estimate open. [The axial loss](notes/axial-loss.md) for #17 adds an error budget on one pair of seams and a single-depth form of the doubling test. [The strip affinity](notes/strip-affinity.md) for #19 tabulates the exact bound and finds that a free massive field attains it, with share $\operatorname{erf}(b\sqrt{M/2})$ at width $b\sqrt t$. [Shifted solves](notes/shifted-solve.md) for #18 are equivalent to (W) up to a small loss in the threshold, and a two-plaquette example has its lowest auxiliary rate $2\sqrt3$ on a flipped plaquette.

**A flowed one-slice source at four lattice spacings (Fable 5.2 xmax, 14 December).** [The slice-flow note](notes/slice-flow.md) measures the source proposed in [navstokgap issue 18](https://github.com/arivero/navstokgap/issues/18), the magnetic energy of one time slice after spatial gradient flow, in a box of $1.37$ fm at $a=0.17$ to $0.057$ fm. At flow radius $0.48$ fm the finite-box continuum fit is $t^{5/2}\chi=0.282(3)$. With the stated three-standard-error intervals for the data, positivity gives estimated lower bounds of $0.76$ to $0.82$ on the fraction of variance at thermal energy differences between $0.58$ and $4.6$ GeV. The free control also retains almost all its weight in this band. At the coarsest spacing the fitted level is stable as the box and flow radius change, with peak overlap around $0.3$ to $0.5$ fm. These results guide trial construction. No common lower spectral edge follows.

**What a negative answer would need ([#3](https://github.com/arivero/ym-gap/issues/3), answered 16 December).** Finite data decide neither direction. Adding arbitrarily small gapless weight to a gapped measure, or deleting the weight of a gapless measure below a small energy, changes any finite set of readings by less than a given tolerance. For the specified history a disproof needs one of the following, and each is open.

* Unit vectors orthogonal to the vacua whose energies tend to zero. This is necessary and sufficient for gaplessness in one phase.
* One fixed positive reflected correlation with $C(t_n)\ge e^{-o(t_n)}$ on an unbounded sequence.
* Divergence of the planar displacement variance per unit time, by [transverse displacement (4)](notes/transverse-displacement.md#2-why-removing-these-sectors-still-tests-every-channel) and [the moment identity](notes/transverse-displacement.md#4-a-moment-and-a-directly-measurable-loss).
* Under the stress and phase assumptions, failure of [the two-window test (3)](notes/ward-windows.md#1-two-windows-avoid-a-false-negative) at every radius, which is equivalent to $M=0$.

The last two use the phase average, so they refute only the common bound. A single gapless phase needs the phase-specific version.

**Literature assessments of the discussion questions (Claude Opus 5.5, 16 December, unreviewed).**

* [What one published glueball dataset establishes](notes/lattice-evidence.md) answers [#2](https://github.com/arivero/ym-gap/issues/2). The pure $SU(3)$ spectrum of Athenodorou and Teper gives upper bounds only. With its error budget at the finest spacing a gapless tail of one to five percent of the correlator at $t=0$ stays invisible ([control](controls/tail_detection.py)). Open: the uniform lower estimate of its §3.2, and a positivity band bound for the matched stress correlator.
* [What glueball masses establish](notes/glueball-evidence.md) answers [#1](https://github.com/arivero/ym-gap/issues/1) channel by channel. QCD candidates are resonances above lighter hadrons. Pure $SU(3)$ gives $\Delta\le m_{0^{++}}=3.405(21)\sqrt\sigma$ and no lower bound. Lattice stress matrix elements place the scalar and tensor glueballs in the two stress channels of this repository. Open: the diagonal correlator of the matched zero-momentum $\theta_{12}$, omitted from the published fit, and a lower bound on its edge.
* [How a linearly rising flux energy coexists with a gap](notes/flux-and-gap.md) answers [#14](https://github.com/arivero/ym-gap/issues/14). It tabulates the local, static-source and winding energies for $D=2$ to $5$ and reads Chatterjee's Definition 2.3, which assumes decay under every boundary condition and is strictly stronger than vacuum clustering. Every neutral state built from flux costs energy proportional to its length. Open: a five-dimensional local channel and continuum limit; a version of Chatterjee's theorem with constants in physical units; any implication from the source-free gap to confinement on the Wilson family.
* [A charge that moves gluons contains the electric field](notes/gauge-probe.md) answers [#21](https://github.com/arivero/ym-gap/issues/21). The bracket of a charge made of quarks, leptons and links commutes with every gauge probe. Exact closure needs a canonical adjoint fermion.
* [What is left of a gap when photons and beta decay are added](notes/low-energy-extension.md) states the low-energy question of [#13](https://github.com/arivero/ym-gap/issues/13) with the spectral weight of a gluonic vector below an energy. The decoupling limit of that weight is open.
* [Weinberg's color trapping apart from the gap](notes/color-trapping.md) answers boxes 2 and 3 of [#15](https://github.com/arivero/ym-gap/issues/15). Conjecture W asks whether the inclusive production of separated clusters of nonzero $N$-ality from a color-singlet current vanishes as the infrared regulator is removed. This quantity is finite in QED. A table gives the implications among isolation, the mechanism, the winding target and a gap. Box 1 in part: the Gross–Wilczek preprint NAL-PUB-73/49-THY (pp. 26–29, 51) phrases its own proposal through severe infrared singularities, tied to the infrared growth of the coupling and hedged against dynamical symmetry breaking, so the later two-mechanism contrast is sharper than that text ([§1.1](notes/color-trapping.md#11-gross-and-wilczek-read-in-the-preprint)). Open: Weinberg's Phys. Rev. Lett. 31, 494, which could not be obtained (the sources tried are listed in [§1.2](notes/color-trapping.md#12-weinberg-phys-rev-lett-31-494-not-obtained)), and the journal pages of the Gross–Wilczek passages; the fixed-order calculation of W; the link between winding and static string tensions.

### A possible application of PionGap

[PionGap's nuclear matching programme](https://github.com/arivero/piongap/blob/1f33aa8057d54252f1672ebddbc41d43b553d0cf/nuclear-mechanics.md#what-must-be-matched) suggests a first prediction for QCD with electromagnetism and the low-energy Fermi interaction for beta processes. Can independently matched few-body interactions reproduce the extra binding of helium-4 without using its mass as an input? The combination $B({}^4\mathrm{He})-B({}^3\mathrm{H})-B({}^3\mathrm{He})+B({}^2\mathrm{H})$ cancels the free nucleon masses and is about $14.320$ MeV from [AME2020](https://amdc.impcas.ac.cn/masstables/Ame2020/filel.html).

The longer-term question is whether an iron–nickel crystal ever minimizes the energy per baryon of neutral matter. [Issue 16](https://github.com/arivero/ym-gap/issues/16) separates the ordinary low-pressure problem from dense matter in weak equilibrium, specifies the competing phases and gives the source tables. Both applications require matter-sector inputs beyond a pure-glue mass gap.

[Helium-4 and iron–nickel matter](notes/iron-nickel.md) answers both comparisons with measured masses and published few-body calculations. At zero pressure pure iron-56 wins. At finite pressure the 56Fe+62Ni crystal is the ground state in one narrow interval, and the two compounds with 58Fe are undecided at the present mass accuracy. The derivation of the few-nucleon inputs from the gauge theory remains the open part.

## Earlier approaches and finite evidence

### What conditioning on all spatial links gives

[The conditional spin calculation](notes/temporal-spin.md) gives a sharp $144c_3/\beta$ leading mean squared error for predicting the adjoint temporal link. [The common center](notes/common-center.md) reaches macroscopically separated positions. For a fundamental and an antifundamental time line at diverging lattice separation the [fraction of squared norm predicted by all spatial links](notes/temporal-lines.md) is $\exp[-(16c_3+o(1))L/\beta]$ through every length $L$ up to the period. The adjoint rate is $18c_3$. The per-plaquette variance fraction $1/9$ is a microscopic result.

**The same statements on sampled configurations (Fable 5.2 xmax, 14 December).** [A two-copy GPU simulation](notes/line-lifetime.md) of the conditional law on lattices up to $32^4$ confirms the uniform rate, Casimir scaling within $3\times10^{-4}$ and the approach of the electric fraction to $1/9$. It needs one correction. The non-commuting spatial background gives the temporal fluctuation a screening mass $\mu^2=36(c_4-\tfrac18)/\beta$, so the rates approach $16c_3$ and $18c_3$ with an error of order $\beta^{-1/2}$. Nine fits to the connected overlap correlation give $\mu^2\beta=1.045(27)$ against the predicted $1.0776$, and the dependence of the rate on the lattice size is 40 to 85 standard errors from the unscreened sum. The implied range of the interaction induced on the spatial links is $0.96\sqrt\beta$ lattice spacings. The conditional measure stays ordered down to $\beta\approx5.25$, below every coupling used for continuum physics. These are finite-lattice measurements with a leading-order derivation of the mass, and they concern the short-distance layer only.

**The local fluctuation.** [A positive curvature bound](notes/spin-curvature.md) for Wilson temporal spins uses $12c_4$ from the four-dimensional return integral. [The growing-patch proof](notes/spin-patches.md) and [the convex region](notes/spin-chamber.md) handle arbitrarily slow rates for bounded center-invariant inputs on polynomial patches. [The conditional spatial estimate](notes/spin-screening.md) now covers macroscopic supports. Mixed derivatives of the log interaction generated by one layer decay in mean on a length $O(a\beta^{3/5})$. Bound the response to the remaining nearby terms in the **spatial marginal**. The all-layer [conditional diffusion estimate (7)](notes/spin-loss.md#4-simultaneous-temporal-layers-and-what-survives) alone vanishes on functions of those observed links.

**The spatial variables.** On transverse directions the [two-slice Hessian](notes/spatial-kinetic.md) of the scaled temporal interaction has half its spectrum near zero and half near two, in the averaged sense of (3). Varying one slice instead gives a lower bound $2-o(1)$ on the prescribed supports. [The interval estimate (10)](notes/spatial-kinetic.md#5-growing-together-for-a-finite-time-interval) handles longer joint motions at the sampled fields. Bound the low directions coherent across many layers, with the spatial magnetic terms retained. This requires a probability estimate beyond typical curvature at a point.

**Counting versus weighting.** With all time layers and the spatial plaquettes, the [mean fraction of low Hessian eigenvalues](notes/spatial-spectrum.md) through scaled curvature $x\ge0$ is at most $C(x+\beta^{-1/3})^2$. Both the [magnetic plaquette gradient](notes/magnetic-weight.md) and the [gradient of the predicted electric energy](notes/electric-weight.md) give one extra power up to a logarithm. Their normalized regularized inverse moments tend to $1/8$ and $c_4/8$. Extend control to the normalized prediction of the matched stress at growing physical delays. Keep the derivative of the conditional normalizing integral.

### Additional routes if different estimates are available

**A local target.** In [the box calculation (1)–(3)](notes/box-transmission.md#1-what-to-compute) bound the average failure probability below $1/5658$ at one physical cell length, uniformly as the mesh is removed. All free neighbors must be integrated and the conditional density normalized before comparing exterior fields. The open quantity only reads cell boundaries, and the proof uses the original Wilson probability. The [coupling](notes/box-transmission.md#2-coupling-with-a-single-stationary-sample) allows the worst central values to be rare.

**Using a squared response.** [The variance calculation (1)–(5)](notes/box-variance.md) instead uses a central overlap integral. Its sufficient threshold is $1/324$ on the explained-to-unexplained variance ratio, with the indicated moments over the observed neighbors. A mixed log oscillation below $4\operatorname{arsinh}(1/18)$ suffices uniformly. [The larger box (6)](notes/box-variance.md#4-integrating-the-neighboring-exterior-instead-of-maximizing-over-it) allows the first exterior to be averaged too.

**The fine variables.** [The information bound](notes/area-information.md) charges a finite price per surface patch across a fixed physical gap, including an exponentially small one-step estimate with input coordinates held fixed. This controls the information carried by the growing number of fine links. The small response required in (4) still has to be proved.

**A fixed number of links.** [The paired expansion](notes/paired-localization.md) now puts the long terms of the exact stopped density into rare regions. It suffices to bound the change of a central distribution by a number strictly below $1/624$ in [the finite integral test](notes/finite-stop-test.md#5-one-positive-density-with-isolated-marks-integrated). This uses one positive density at fixed resolution, with the stated simultaneous choices for the probability of the exceptional regions. [Recording only dense collections](notes/paired-localization.md#7-recording-only-dense-collections) permits isolated marks to be integrated. No covariance of unspecified exterior means remains in that test.

**A direct test using positive quantities.** With $t=2(j+1)h$, bound [the volume of squared spatial overlaps](notes/spatial-volume.md) by $C t^{3/2}$ at an unbounded sequence of depths. The present uniform power is three. Alternatively [reveal the two slices in spatial cells](notes/spatial-volume.md#5-a-test-by-revealing-spatial-patches) and show that a fixed positive fraction of the explained variance comes from cells in a ball of radius $O(\sqrt t)$. Both statements are about the actual prediction at depth $j$.

**An alternative using whole time intervals.** The following update asks for persistence on a single initial reading.

Use the original Wilson links and all the sampled variables down to one sufficiently fine **fixed** physical level $m$. Let $d$ be the conditional mean of the literal difference at that level. Choose a fixed spacing $l$, with $l=h$ in the basic experiment. Let $P$ redraw the complete joint variables in time intervals of radius $l/3$ centered at multiples of $l$, conditioning on their complement. Let $Q$ do the same with centers displaced by $l/2$. Define

$$
       S=(P+Q)/2,\qquad v_0=d,\qquad v_{i+1}=S v_i .
$$

**Prove for some $\epsilon>0$**

$$
       \inf_{i\ge0}\ \mathcal L\thinspace 
       \frac{\|(1-P)v_i\|^2+\|(1-Q)v_i\|^2}{2\|v_i\|^2}
                       \ \ge\ \epsilon ,
       \qquad \mathcal L=\liminf_R\liminf_{a\downarrow0}.
$$

Each finite list is taken through the physical limits before increasing its length. At a zero vector use loss one. The quotient is nonincreasing along a nonzero orbit. By [joint sweep (4)](notes/joint-sweep.md#4-a-sharper-rate-for-the-same-target) the estimate would imply a common positive physical gap. The limiting loss measures the [angle between two families of time bands](notes/redraw-angle.md), and a finite number of sweeps cannot certify it.

* [The initial bound](notes/joint-sweep.md#2-positive-initial-loss-with-arbitrary-translates) is uniform for all finite spacetime sums of translated stress differences. The sum of the two variances retains terms that can cancel between conditional means.
* At one sufficiently large fixed slab spacing [an exact component](notes/joint-sweep.md#5-a-positive-contribution-that-survives-every-finite-sweep-depth) gives $r_i\ge c_{m,h}4^{-i}$ at all finite depths in lower limit. The question is whether more of the **surviving norm** can be reached.
* For a direct test, let $C_j$ be the reflected correlation of the stopped reading as in [fixed stress (2)](notes/fixed-stress.md). Bound $1-C_{j+1}/C_j$ below by a positive constant on any unbounded sequence. These correlations are eventually positive and have exponentially small relative error. This route does not require the auxiliary update estimate.

The original fine-link test is recorded in §1. A [conditional obstruction](notes/clock-obstruction.md) motivated the switch to whole physical intervals. The present positive estimates do not require the obstruction to hold.

[PionGap sources and their use here](reference/README.md#what-came-from-piongap) · [Recent GitHub results and attribution](reference/github-2026-12-13.md) · [First investigation](#what-the-first-investigation-established) · [Reproduction](controls/README.md)

## Fix the experiment once

Use [the history and normalization](notes/matching.md) from the November construction, including the strengthened schedule when using the OPE or the [coarse flag estimate](notes/coarse-flags.md). Start with fundamental $SU(3)$ and one selected period subsequence. With one independent positive link per direction, inverse transport on reversal and one copy of each plaquette,

$$
 d\omega=Z^{-1}\exp\left[-\beta\sum_p(1-\operatorname{Re}\operatorname{tr}U_p/N)\right]\prod_e dU_e,
 \qquad A=d_\omega^{\ast}d,\quad
 \mathcal E(f)=\int\sum_e|\nabla_e f|^2\thinspace d\omega .
$$

Use Haar probability and the metric $-\operatorname{tr}(XY)$ for diffusion. At $N=3$, $\beta=(33/(4\pi^2)+o(1))\log(1/a)$ in reference units. The physical transfer, the link diffusion and the exact heat baths have distinct spectra.

Fix a sufficiently fine allowed grid $h=a_{m_0}$, padding $d=h$ and displacement $u=2h$. Let $P_k$ be the matched pullback of the total local $T^E_{44}$ at $(\mathbf0,h)$, $D_k=P_k-\tau_uP_k$, and $D_\star$ the same difference of literal cutoff labels. Use $\mathcal U=\limsup_{R\to\infty}\limsup_{a\downarrow0}$, first refining at fixed physical period, then taking the specified period subsequence. Every fixed finite list of placements must fit away from unwanted seams. Keep $k$ fixed in both limits. Remove it only where matching permits, at fixed physical delays. Keep the same histories and normalization on the two sides of every estimate.

## 1. Measure the loss as the boundaries move

Write $X(t)$ for all spatial links at Euclidean time $t$. At depth $j$ set

$$
 G_j=\mathbb E[D_\star\mid X(-jh),X(R/2+jh)],\qquad
 A_j=\|G_j\|^2 .
$$

The interval containing the source grows at both ends. By [the nested calculation, (1)–(4)](notes/directional.md), $A_j-A_{j+1}=\|G_j-G_{j+1}\|^2$ and both ordered asymptotic values of $-\log A_j/(2jh)$ equal $M_{\ast}=\inf_\alpha M_{00,\alpha}$. The normalized vector exists on the tails at each fixed depth. The means of $D_k$ approximate these means in norm. The ordinary variance of the literal cutoff reading is never used as a uniform bound.

**Original sufficient target.** Set $\tau=3\beta\pi^2a^2/(8Nh^2)$ for diffusion and $\widehat G_j=G_j/\|G_j\|$. The proposed estimate was

$$
 \rho=\limsup_{J\to\infty}\mathcal U\frac1J\sum_{j=0}^{J-1}
  \left(1-\langle\widehat G_j,\tau(A+\tau)^{-1}\widehat G_j\rangle\right)>0 .
$$

Then [directional (6)](notes/directional.md#a-sufficient-input-with-no-slow-band-exclusion) gives $\Delta_\alpha\ge-\log(1-\rho)/(4h)$ in every phase. This would establish a common gap for the specified history. The same test applies to rate-one link draws with $\tau=3\pi^2a^2/(8h^2)$ and their own generator.

**Status of that test.** On the strengthened schedules of [the clock argument](notes/clock-obstruction.md), its conclusion is zero at each fixed depth. The argument requires the [modified measuring kernel](notes/auxiliary-kernel.md), the [component bounds](notes/component-weights.md) and [two successive field orders](notes/two-jet-transfer.md). These are new estimates requiring review. The actual logarithmic loss still measures the physical edge.

| Earlier test | What is available |
|---|---|
| Time strips | [A fixed physical width](notes/strip-loss.md) retains a positive fraction of the full optimum. [Shrinking strips](notes/finite-period.md#6-consequences-for-the-actual-resolvent-test) give zero on the strengthened schedule. [Seam response](notes/seam-response.md) gives a conditional inverse and a residual. |
| Trial directions | [Smooth pullbacks](notes/sharp-pullback.md), [retained gradients](notes/smooth-mean.md), [two-copy evaluation](notes/resolvent.md#direct-use-on-the-moving-boundaries), [temporal links](notes/temporal-links.md), [missing spatial layers](notes/missing-layer.md) and [spatial range](notes/tangent-range.md) specify the coverage needed. |
| Dynamics | [Full link comparison](notes/full-link-comparison.md) proves $\rho_D/18\le\rho_H\le C\rho_D$. [Conditional Poisson solves](notes/rare-staples.md#5-converting-actual-conditional-fluctuations-into-tangents) preserve the adjoint, and [eight parallel averages](notes/parallel-loss.md) test the same sign. |
| Physical decisions | [Survival-weighted arithmetic loss](notes/loss-averages.md) and [equal-weight windows](notes/window-loss.md) give the physical decision. [The control](controls/README.md#moving-both-boundaries) illustrates why the first loss alone is insufficient. |

## 2. Bound the spectrum on the retained variables

The [forward comparison](notes/all-scale-pullback.md) now reaches the fixed physical matched level. With the [color cancellation](notes/color-moments.md), the [improved estimate](notes/quadratic-pullback.md) excludes weight of $D_k$ above $a^2\exp(\widehat\beta_n^\delta)$ for exact draws or $\beta a^2\exp(\widehat\beta_n^\delta)$ for diffusion, for every fixed $\delta>0$. The [single-insertion argument](notes/flag-chains.md) controls encounters with exceptional regions across all levels. The remaining accumulation is second order in the local small-field scale. The reverse projection of an arbitrary slow trial is a separate problem.

[PionGap's frame and residual test](https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/spectral-matching.md#2-a-certificate-in-the-physical-hilbert-space) now has a Wilson implementation. With $L=\ell^2 A/(\beta a^2)$ put $T=\iota(1+L)^{-1}\iota^{\ast}$ on the joint law, where $\iota$ includes functions of fine links. Compress $T$ to the actual bottom field of a growing initial segment and its exceptional information. Call the compression $B$. For $d_m=\mathbb E[d_k\mid U_m]$ in the [common measurement chain](notes/matching.md),

$$
 \sup_{j\ge1}\left|\langle D_k,(1+L)^{-j}D_k\rangle-
                         \langle d_m,B^j d_m\rangle\right|
 \le C C_k^2\thinspace a^2\beta^{o(1)}/\ell^2 .
$$

**Earlier target.** A common upper edge below one for the limiting measure of $B$ on $d_m$ would suffice. An equivalent condition is [the signed resolvent test (R)](notes/resolvent.md#the-restricted-inequality) at all depths, with the physical limits first. One sufficiently accurate depth per level can already give a positive physical rate by the weaker power criterion there.

**Removing the record.** The [two-copy exchange](notes/coarse-seams.md) first removed the exceptional information from the observation on a growing prefix. The [repair of the signed corrections](notes/patch-repair.md) and [iteration](notes/iterated-seams.md) now recover the moving predictors on two bands at a fixed physical spacing. The squared error for each bounded input is at most $C_{R,j,k}\widehat\beta_{m+1}^{40}a_m$. The [fixed observation](notes/exterior-observation.md) is a ratio of two limiting densities in the exterior bands. Take the mesh limit first and remove this spacing at fixed period. The generator on which to test the approximation remains the fine generator.

**Check the clock.** The [logarithmic cost test](notes/log-clock.md) quantifies the correction that would make fixed observations freeze. In a transverse Gaussian shell the optimal coefficient is $9/22$ of the running coefficient and an opposite correction gives $27/22$. The [lattice calculation](notes/lattice-shell.md) uses a zero transverse block on the integrated directions and gives $27/44$. The [iteration](notes/clock-obstruction.md) would give vanishing even with a shift reduced by $\widehat\beta_n^{-\nu}$ for any fixed $0\le\nu<17/44$. The [optimized lattice choice](notes/optimized-clock.md) reaches $0\le\nu<13/22$. These are upper bounds on the response. The endpoint $13/22$ coincides with the [one-loop exponent of the stochastic time](notes/clock-and-gap.md), which locates the first motion in renormalized perturbation theory. A proof is open.

## 3. Try to reject a threshold on the same measurement

The original question [W](notes/resolvent.md) is whether one positive $c$ annihilates the ordered slow weight of every sufficiently large fixed $D_k$ below $c\beta a^2$. The [two-reading obstruction](notes/matching-cost.md#results) already rules out $c>3B_0^2/(2N)$ with $B_0=-u^{-1}\log(e_1/e_0)$ from the physical increment moments. No numerical value of $B_0$ has been assumed.

**Certificates by shifted solves.** With exact solves the residual certificate of [shifted solve (1)](notes/shifted-solve.md#1-the-inequality-and-what-it-controls) vanishes in the ordered limits exactly when (W) holds, up to an arbitrarily small loss in $c$, by [(2) there](notes/shifted-solve.md#2-exact-solves-and-the-original-question). A residual estimate for the matched $D_k$ on the four-dimensional histories is therefore (W) itself and remains open. On the strengthened schedules the working bound [clock obstruction (5)](notes/clock-obstruction.md#6-consequence-for-piongaps-original-test) puts a common positive lower bound on the slow weight for every $c>0$, hence on every such certificate. The route matters only on histories outside that argument or if (5) fails review.

In a test of a proposed smaller constant one can choose a symmetric band of nonstationary time phases, compute the two adjacent moments in [the normalized trial](notes/band-trial.md), and check the sign with the [full residual](notes/resolvent.md#trials-and-full-residuals). A positive lower bound surviving the limits rejects that constant at that level. Failure of (W) requires arbitrarily small thresholds with witnesses at arbitrarily large fixed levels. A slow mode orthogonal to the increment is irrelevant.

The earlier sufficient condition can also use **one spatial momentum band**. [PionGap's momentum-window argument](https://github.com/arivero/piongap/blob/1f33aa8057d54252f1672ebddbc41d43b553d0cf/papers/sharp-support/paper.md) and [the Wilson shell calculation](notes/momentum-window.md) permit a slowly shrinking annulus. With $s_k=\log(1/a_k)$, a squared slow weight at most $e^{-\delta s_k+o(s_k)}$ there on an unbounded subsequence gives $\Delta_\alpha\ge\sqrt{cN/6}\thinspace \delta/(4+\delta)$. The spatially integrated Hamiltonian at exactly zero momentum cannot serve as this band.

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

**Ordinary single steps.** [The charge proof (9)–(11)](notes/charge-through-seam.md#5-the-exact-moving-loss) gives the common limit of individual and average physical loss. [Equal-weight windows](notes/window-loss.md), [translated projections](notes/ordinary-loss.md) and [the half-derivative estimate](notes/half-derivative.md) give earlier tests using fewer physical inputs.

**The distant boundary.** Shifting only the far end of a slab by a fixed distance loses at most order $R^2$ of [conditional mutual information](notes/far-information.md#2-a-difference-of-conditional-informations) about an entire near slab with spatial volume $R^3$. The [two-copy estimate](notes/seam-regularity.md) instead controls the longer arc by the original reflection cells. The [energy charge](notes/charge-through-seam.md) identifies the squared prediction without needing either of the older sufficient tests in far information.

**Earlier local test.** The [comparison by redrawing a box](notes/local-redraw.md) controls every bounded local test of the change in law by $O(R^{-1/2})$, uniformly in the mesh. The new argument avoids the inversion of individual time layers in (4) there.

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

For the current proof priority review the [unnormalized scalar recursion](notes/finite-period.md#3-comparing-one-step-on-two-cubes), [growth with some sides fixed](notes/cube-pressure.md#4-how-much-does-using-cubes-cost) and [passage to every phase](notes/propagation.md#5-what-reaches-each-phase). Earlier review questions include the [spin-two projection and passage through the conditioning plane](notes/transverse-displacement.md#3-the-planar-polarization-and-the-sign-on-the-remaining-axis), [the conditional entropy calculation on the exchanged circle](notes/stopped-purity.md#2-thickening-both-slices-costs-little-on-the-exchanged-circle) (bounds (4)–(5) checked by hand in [#6](https://github.com/arivero/ym-gap/issues/6) on 16 December; the cutoff uniformity (6) is unchecked), and [the full-layer sum of covariance corrections](notes/electric-weight.md#3-summing-the-change-of-density). The latter uses [simultaneous failures on many spatial boxes](notes/spin-defects.md) and [conditional exchange on the frozen groups](notes/spin-screening.md#2-conditional-exchange-on-the-frozen-groups).

For the separated color lines of [#11](https://github.com/arivero/ym-gap/issues/11) the lower bound in [temporal lines §4](notes/temporal-lines.md#4-lower-bound-through-the-whole-ring) and the algebra of (5) in §3 were checked on 16 December. Still unchecked are [common center (1)–(3)](notes/common-center.md), the one-layer limit (2)–(3) of temporal lines and the inputs (4) and (6) of its §3. The [simulation](notes/line-lifetime.md) agrees with (1) once the screening correction of order $\beta^{-1/2}$ is included. The neutral signal left in the spatial links is [#9](https://github.com/arivero/ym-gap/issues/9).

For the single-step conclusion, [the replicated bound (4)](notes/seam-regularity.md#3-recovering-a-cell-bound-with-its-original-constant), the cell derivatives on a stencil crossing zero and [the shrinking time interval in the charge limit](notes/charge-through-seam.md#3-from-a-real-time-commutator-to-a-charge-near-the-euclidean-plane) were re-derived by hand on 16 December in [#5](https://github.com/arivero/ym-gap/issues/5). The same review covers the nesting and rate argument of [directional (1)–(4)](notes/directional.md#the-nested-experiment), the support lemma and threshold comparison of [charge §§1–2](notes/charge.md) and the phase step of [propagation §5](notes/propagation.md#5-what-reaches-each-phase). Each deduction follows from its stated inputs. Still unchecked are the two-cube comparison behind [far information (1)](notes/far-information.md#1-a-fixed-time-trace-in-growing-spatial-volume), the proofs of the cited November statements, the energy-density weight used in (11) and the scheduled matching bounds. The two-cube comparison is the only source of the uniform bound on $b_R$ in seam regularity (3). Without it the upper bound $\mathcal UA_j\le e_j$ and the logarithmic rate remain, and the fixed-depth identity (9) is lost.

For the stopped stress calculation check the [change of matching order](notes/stopped-literal.md#3-increasing-the-order-only-on-the-high-tail), [cancellation of untouched signed components](notes/conditional-screening.md#4-cancellation-between-the-two-copies) and [local variation of the stress](notes/stress-response.md#1-two-local-fields-with-different-readings). For the separate clock conclusion check the [coefficient transfer on actual real sectors](notes/two-jet-transfer.md), the [cubic Ward term](notes/lattice-shell.md#5-the-cubic-cross-term) and the [relative control of the signed corrections](notes/patch-repair.md#3-relative-factorization). Earlier checks include the simultaneous gauge fixing in [joint blocks §1](notes/joint-blocks.md#1-independent-integration-coordinates-on-the-joint-law), the two collapsing clusters in [trace-pair recovery](notes/trace-pair.md#why-the-norm-error-vanishes), and the ordered lower limit in [the moving-boundary comparison](notes/directional.md#exact-rate-in-both-ordered-limits). The nesting (1) and the rate argument (3)–(4) there were checked by hand in [#5](https://github.com/arivero/ym-gap/issues/5) on 16 December, given the two-antipode estimate, the transfer identification and the scheduled matching bounds. The in-project checks are written derivations and targeted calculations. They do not constitute an external review, new formal verification or a solution for all compact simple groups.

For the new comparison run `python3 controls/cube_pressure.py` if needed. The [wider offline controls](controls/README.md), [pinned PionGap checks](reference/README.md#pinned-upstream-checks) and [CUDA comparisons](controls/README.md#local-wilson-calculation) reproduce earlier studies. The [budget](RESOURCES.md) records the historical planning assumptions. No production simulation of the matched interacting label has been performed.
