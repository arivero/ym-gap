# Source map

The [rank calibration note](../notes/rank-calibration.md) links the [PionGap charge theorem](https://github.com/arivero/piongap/blob/62038d8c276ed454983fb1ce588c0a4696e46c92/papers/energy-density-gap/paper.md), [NewtonLean's second force](https://github.com/arivero/newtonlean/blob/531fe222fc9acd0b979d943f97117091b5f6eed8/research/action-arguments/261201gptcodexv1Arg012.md#which-second-force-determines-the-matrix) and [Navstokgap's two choices of scale](https://github.com/arivero/navstokgap/blob/a97f13cf144f569d3c1e6506c00f004891f6a0cb/notes/three-continuum-limits.md#63-varying-plancks-constant-on-the-four-dimensional-wilson-theory). The mechanics supplies the question about identifiability. The spectral calculation uses the relativistic stress representation at both endpoints.

The [seven-day review ending 31 December](week-2026-12-31.md) covers Hexagon, GitHub, Shoal, arXiv and related releases. It separates the new fixed-box and conditional claims and links to [the application to orthogonal doubling](../notes/doubling-local.md).

The [29 December comparison](wilson-provenance.md) traces the Gaussian split, diagonal reflection, translated traces and one-box argument to their sources. It checks which Wilson scale is fixed in the two-torus and Lean claims and identifies the additional estimate proved in this project.

[GitHub search, 10–13 December 2026](github-2026-12-13.md) records the Astra and Claude/Fable searches, the attribution for each reused ingredient, and the links to the resulting derivations. [David Shen's November paper](Shen-Wilson-transfer-24692288.md) is an earlier source for the spin-two displacement and the random reveal of two faces.

The [13 December checkpoint](../NEXT_STEPS.md#what-this-pass-established) separates the remaining physical question from the finite checks. The [planar calculation](../notes/transverse-displacement.md) combines the PionGap charge and displacement arguments below with the transverse polarization. The [temporal-line estimate](../notes/temporal-lines.md) carries the PionGap return-integral calculation through a full period of conditional color predictions. The [Navstokgap calculation of time differences and seams](https://github.com/arivero/navstokgap/blob/3bc80139cb14d0134f68a5f6b8b2da4c12fcbb2e/notes/mass-gap-obligations-lattice.md#time-increments-conditioned-on-the-two-site-seams) supplies earlier context for the two-boundary experiment.

The [charged susceptibility source record](baryon-charge.md) identifies the local gluino draft by hash, the finite-volume assumptions added to Xu's chiral argument, the two independent review reports and the Wilson and current conventions. The 16 December notes are credited to Codex and have separate finite controls.

## What came from PionGap

The [PionGap research questions][next] separate the problem of **detecting** a low state from that of bounding its energy. In this repository the probability law is pure Wilson $SU(3)$ in four dimensions. Results that require a pion spin measure, a quark Hilbert space or a different vacuum cannot establish its gap. The following table records where an argument or a result from those calculations actually enters.

| PionGap input | Use in this project | What changes on the Wilson history |
|---|---|---|
| [One pion, Theorem 3 and (17)–(20)][spin] | [Local smearing and tilted moments](../notes/pion-smearing.md) | Keep the average inside the estimate. Reflection and the forward cone replace the spin-coordinate sign inequalities. The ordinary squared-norm cost drops from exponent eight to four. |
| [Matched spins, (B9)][displacement] and [longer bonds, (M10)–(M15)][moments] | [Positive displacement law](../notes/pion-displacement.md) | An angular average gives positivity despite the signed spatial correlation of the Wilson stress. A conditional second moment and a single nonzero frequency now test the time tail. No pion measure is substituted for the gauge law. |
| [Longer bonds, Theorem 2, (M4)–(M8)][longer] | [A local adjoint fluctuation bound](../notes/pion-fluctuation.md) and [cell Poincaré estimate](../notes/good-cells.md) | The link derivative pays for avoiding a fluctuating plaquette rotation. Gauge averaging annihilates the constant-frame signal of an invariant gradient. Equation (4) quantifies the necessary cancellation. The spin value $0.3936/B$ does not transfer. |
| [Longer bonds, the return integral and local fluctuation][longer] | [Wilson temporal spins](../notes/temporal-spin.md) and [local curvature in a common frame](../notes/local-wilson-limit.md) | The finite Dirichlet test and its infinite-volume Green limit supply the lower bound. Products of spatial curvatures and a covariant spatial average attain it. The coefficient uses $c_3$ on one time layer. |
| [Spectral matching, Propositions 1–2 and (3)][frame] and [longer bonds (B3)–(B4)][schur] | [Coverage and the Schur correction](../notes/pion-frame.md) | A bound on **every** low vector follows from conditional variance instead of a thermal trace. The three operators give an error bound uniform in every positive power of the resolvent. |
| [One time slice, §1, (2)][three] | [Three-time test](../notes/pion-three-times.md) | Certifies an occupied thermal energy-difference band after two-boundary preparation. Long straight-edge trials on a single slice fail. Positive weight in one band does not locate the first state. |
| [Schwinger pion pairs, (18)–(21)][pair] and [longitudinal reconstruction, (17)][reconstruct] | [Recovering a spatial stress difference from two scalar traces](../notes/trace-pair.md) | Keep the whole-pair subtraction. A signed point split and a reflected **norm** estimate recover the missing tensor. The Wilson OPE supplies the contraction and controls both shrinking pairs. |
| [Glue-trace matching, (1)–(4) and the Maxwell example][glue] | [Normalizing the trace pair](../notes/trace-pair.md#coefficient-and-cancellation-of-lower-fields) | The trace amplitude calibrates the scalar input. Adding a free Maxwell sector illustrates why the grade-four tensor multiplicity matters. |
| [Pion histories, Theorem 4][algebra] and [energy-density Corollary 4][coverage] | [Positive spectral coverage by a family of scalar pairs](../notes/trace-pair.md#an-exception-free-test-on-the-wilson-grids) | Use open-interval detection. The earlier neutral-pair proof needs charge reversal and a generation theorem. Here the local stress charge supplies the factor two. |
| [Energy density, Lemma 2 and Theorem 1][charge] | [Independent support and charge check](../notes/charge.md), [shell and dyadic calculation](../notes/infrared.md) | The whole energy slab removes the boost step in the charge proof. The shell estimates additionally use covariance of the tensor. |
| [Wilson, Theorems 1–3, (20), (24)][wilson] | [Propagation](../notes/propagation.md), [cosine identity](../notes/wave-window.md), [matching cost](../notes/matching-cost.md), [alternating slices](../notes/slices.md) | The rate-one and diffusion bounds improve by a factor of four for the same thresholds. An additive bridge and a transfer-ratio experiment separate prediction from physical energy. |
| [Wilson, Theorem 5, Corollary 6 and Proposition 7][baths] | [Weighted divergence](../notes/divergence.md), [moving boundaries](../notes/directional.md), [block rate](../notes/block-rate.md), [heat flow](../notes/bath-flow.md) | Use the commuting-update cancellation and Gaussian interface comparison. A single resolvent per depth can certify a fraction of the conditional loss. |
| [A momentum window for the vacuum energy gap, §§2–7][window] | [Independent check and momentum annuli](../notes/momentum-window.md) | The displaced-cone argument covers a fixed ball. The covariant stress law lets the Wilson test exclude zero momentum altogether, even with a shrinking window. |

### Pinned upstream checks

The original four files in [piongap.sha256](piongap.sha256) are unchanged at the later [13 December revision][window]. [piongap-methods.sha256](piongap-methods.sha256) adds the other inputs above and seven upstream checks. Use PionGap commit `1f33aa8057d54252f1672ebddbc41d43b553d0cf` for the whole set. The earlier inputs were read at `63ed309dd7c79991957c80f6ceb1225f48de8d3e`. The later revision adds the window paper with its own signing key.

```sh
make piongap
# Or specify a separate checkout.
make piongap PIONGAP=/path/to/piongap
```

[The runner](../controls/piongap.py) verifies the 24 file hashes before running copies in a temporary directory here. The geometry check draws its figure only in that copy. The sibling checkout stays untouched. This optional target uses NumPy, SciPy, SymPy, mpmath and Matplotlib. The default local controls use the Python standard library. The seven source checks exercise the spin transfer, longer bonds, scalar recovery, Schwinger pair, energy-density geometry, Wilson estimates and displaced support. Passing checks establish consistency of the tested calculations, without establishing the Wilson gap.

[next]: https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/NEXT.md
[spin]: https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/lattice/pion-spin/gap.md#8-the-gap-of-the-limiting-field-from-one-local-pion
[displacement]: https://github.com/arivero/piongap/blob/1f33aa8057d54252f1672ebddbc41d43b553d0cf/lattice/pion-spin/paper.md#the-remaining-spectral-question
[moments]: https://github.com/arivero/piongap/blob/1f33aa8057d54252f1672ebddbc41d43b553d0cf/papers/pion-range/paper.md#matching-forces-the-mass-adjustment
[longer]: https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/papers/pion-range/paper.md#the-local-fluctuation-estimate
[schur]: https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/papers/pion-range/paper.md#the-fluctuation-term-in-the-inverse-covariance
[frame]: https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/spectral-matching.md#2-a-certificate-in-the-physical-hilbert-space
[three]: https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/papers/fixed-box-continuum/single-slice-density.md#1-three-times-suffice-for-a-certificate
[pair]: https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/papers/schwinger-pions/paper.md#6-a-positive-pion-threshold-hiding-a-gapless-theory
[reconstruct]: https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/papers/longitudinal-pion/paper.md#6-the-explicit-longitudinal-reading
[glue]: https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/glue-trace-matching.md
[algebra]: https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/papers/pion-algebra/paper.md#10-detecting-a-gap-even-when-a-single-state-is-invisible
[coverage]: https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/papers/energy-density-gap/paper.md#a-smaller-matching-obligation-than-full-state-equivalence
[charge]: https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/papers/energy-density-gap/paper.md
[wilson]: https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/papers/ym-gap/paper.md
[baths]: https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/papers/ym-gap/paper.md#9-exact-conditional-updates-on-links-and-overlapping-blocks
[window]: https://github.com/arivero/piongap/blob/1f33aa8057d54252f1672ebddbc41d43b553d0cf/papers/sharp-support/paper.md

## The two PionGap drafts

Both were collected in the [signed edition of 12 December 2026](https://github.com/arivero/piongap/blob/786ea7edeb4cc284fcaedb425eba928bd148f025/releases/2026-12-12/README.md). The links below point to the [subsequent signed Wilson revision](https://github.com/arivero/piongap/commit/63ed309dd7c79991957c80f6ceb1225f48de8d3e), which leaves the energy-density text unchanged. The [charge](../notes/charge.md) and [Wilson](../notes/propagation.md) arguments have been reconstructed separately and cross-checked in this project. External review remains open. The Wilson estimate needed in four dimensions is open.

| Text | Start with | What to check |
|---|---|---|
| [The energy-density threshold and the full vacuum mass gap](https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/papers/energy-density-gap/paper.md) · [PDF](https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/papers/energy-density-gap/paper.pdf) | Sections 1–3 and 5, equations (1), (2), (17)–(19) | Implementing charge, causal support, single-label sufficient estimate and the factor of two. Section 4 gives a different doubling criterion. |
| [A sufficient Wilson estimate for the Yang–Mills gap](https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/papers/ym-gap/paper.md) · [PDF](https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/papers/ym-gap/paper.pdf) | Sections 3–5, equations (8), (14)–(17), (20) | Weighted inverse, local constant, reflected increments, loss of prefactors and phase selection. Sections 6–8 give the alternating-slice route. Section 9 derives the conditional heat-bath estimate and the Gaussian interface test. |

Equation numbers are local to each paper. In particular **energy-density (18)** is the proposed single-label inequality. Wilson (18) is a bound on a different quantity.

For a separate local PionGap clone at `63ed309dd7c79991957c80f6ceb1225f48de8d3e`, check the two manuscripts and two PDFs against [piongap.sha256](piongap.sha256). From the root of this repository, with the clone in a sibling directory, run

```sh
(cd ../piongap && sha256sum -c ../ym-gap/reference/piongap.sha256)
```

## Inputs from the November Yang–Mills release

* The [comparator scope](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/README.md) specifies the ultraviolet construction, volume subsequences and vacuum selection. The mass gap and uniqueness of the limiting phase remain outside its conclusions.
* In the [combined manuscript, equation (2.28)](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=13), check the normalization of the Wilson action. [Section 23](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=260) supplies the reflection setup, and [Lemma 33.1, pp. 336–340](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=336) gives bounded grid representatives. Check both clusters in the final replacement argument.
* [The word domain](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/Wightman.lean#L85-L108) and [the Wightman assumptions](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/Wightman.lean#L226-L278) specify the field space. [Vacuum reconstruction](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/VacuumReconstruction.lean#L32-L150) fixes the time-last convention and the local charge identity `ContinuedStress.implements`. For a time translation the continuation factor for the time-time component is $-(-i)^2=1$. Compare [Proposition 46.4](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=396).
* The implementation goes beyond the statement of the interface. [PhaseAwards.continuedStress](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/WilsonProof/PhaseAwards.lean#L27-L70) uses the local commutator and [ContinuumVacua](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/WilsonProof/NativeSupport/IssuedBridge/ContinuumVacua.lean#L12-L25) installs it in the reconstructed phases. The [support calculation](../notes/charge.md) checks the separate PionGap argument.
* The internal [low-energy and heat bounds](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/EveryPhase/Extension.lean#L44-L68) are polynomial for the indicated finite words. Record what extra estimate excludes a full open interval of energy. The source references identify hypotheses and statements. No new formal verification of the PionGap deductions is claimed here.

## Signature

Astra 6.3 is the project credit for this investigation. Its self-issued Ed25519 public key is in [allowed_signers](allowed_signers) and matches the PionGap edition. The expected fingerprint is `SHA256:LshBBubp4EEc49wMyQ6PL9VjhtzY4iXZnhdkvbq9j6I`. Check it against a trusted copy before relying on the signature. The signature authenticates the Git object under this key. It does not certify model identity, GitHub account ownership or the mathematics. The independent checks of 13 December and [the 16 December note on the direction of causation](../notes/gluon-cause.md) are credited to Fable 5.2 xmax. Their commits carry a `Signed-off-by` line with that name and no cryptographic signature, so `verify-commit` applies to the Astra commits only.

```sh
ssh-keygen -lf reference/allowed_signers
git -c gpg.ssh.allowedSignersFile="$PWD/reference/allowed_signers" verify-tag handoff-2026-12-12
git -c gpg.ssh.allowedSignersFile="$PWD/reference/allowed_signers" verify-commit 'handoff-2026-12-12^{commit}'
git -c gpg.ssh.allowedSignersFile="$PWD/reference/allowed_signers" verify-commit HEAD
```
