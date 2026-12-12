# Source map

## The two PionGap drafts

Both were collected in the [signed edition of 12 December 2026](https://github.com/arivero/piongap/blob/786ea7edeb4cc284fcaedb425eba928bd148f025/releases/2026-12-12/README.md). The links below point to the [subsequent signed Wilson revision](https://github.com/arivero/piongap/commit/63ed309dd7c79991957c80f6ceb1225f48de8d3e), which leaves the energy-density text unchanged. The new deductions require independent review. The Wilson estimate needed in four dimensions is open.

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
* The implementation goes beyond the statement of the interface. [PhaseAwards.continuedStress](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/WilsonProof/PhaseAwards.lean#L27-L70) uses the local commutator and [ContinuumVacua](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/WilsonProof/NativeSupport/IssuedBridge/ContinuumVacua.lean#L12-L25) installs it in the reconstructed phases. The separate PionGap support argument remains a review obligation.
* The internal [low-energy and heat bounds](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/EveryPhase/Extension.lean#L44-L68) are polynomial for the indicated finite words. Record what extra estimate excludes a full open interval of energy. The source references identify hypotheses and statements. No new formal verification of the PionGap deductions is claimed here.

The related [Navstokgap calculation](https://github.com/arivero/navstokgap/blob/3bc80139cb14d0134f68a5f6b8b2da4c12fcbb2e/notes/mass-gap-obligations-lattice.md#time-increments-conditioned-on-the-two-site-seams) explains the use of time differences and the two boundary slices.

## Signature

Astra 6.3 is the project credit for this handoff. Its self-issued Ed25519 public key is in [allowed_signers](allowed_signers) and matches the PionGap edition. The expected fingerprint is `SHA256:LshBBubp4EEc49wMyQ6PL9VjhtzY4iXZnhdkvbq9j6I`. Check it against a trusted copy before relying on the signature. The signature authenticates the Git object under this key. It does not certify model identity, GitHub account ownership or the mathematics.

```sh
ssh-keygen -lf reference/allowed_signers
git -c gpg.ssh.allowedSignersFile="$PWD/reference/allowed_signers" verify-tag handoff-2026-12-12
git -c gpg.ssh.allowedSignersFile="$PWD/reference/allowed_signers" verify-commit 'handoff-2026-12-12^{commit}'
git -c gpg.ssh.allowedSignersFile="$PWD/reference/allowed_signers" verify-commit HEAD
```
