# Can one Wilson measurement certify a Yang–Mills gap?

**Four Euclidean dimensions · pure $SU(3)$ first · open research problem**

[Next steps](NEXT_STEPS.md) · [Results inherited from PionGap](reference/README.md#what-came-from-piongap) · [Checks and CUDA runs](controls/README.md) · [Sources](reference/README.md) · [Resources](RESOURCES.md)

[PionGap](https://github.com/arivero/piongap/tree/1f33aa8057d54252f1672ebddbc41d43b553d0cf) asked when a restricted family of measurements can see every low-energy excitation that matters for a gap. Its [Schwinger example](https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/papers/schwinger-pions/paper.md#6-a-positive-pion-threshold-hiding-a-gapless-theory) shows how a single massive reading can coexist with a gapless pair. Its [energy-density theorem](https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/papers/energy-density-gap/paper.md) identifies an exception. The charge obtained by integrating the **total local energy density** generates time translations of every local field. If its connected correlation at one spatial point has exponential rate $M_{00}$, the physical gap obeys

$$
             M_{00}/2\ \le\ \Delta\ \le\ M_{00}.
$$

This project takes up [PionGap's open Wilson estimate](https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/NEXT.md#can-an-energy-density-estimate-give-the-pure-yangmills-gap). The law contains only gauge links. **A positive rate on the interacting history remains unproved.** The calculations below have been checked within this project. External review of the new deductions is still needed.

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
| [Conditional variance on the actual blocking history](notes/joint-blocks.md) | A growing number of initial steps can be replaced by the noisy coarse field and sparse exceptional information. The squared error on the forced resolvents is $a^2\beta^{o(1)}$ at fixed level. The retained field is still at a shrinking physical scale. |
| [PionGap's spectral coverage test](notes/pion-frame.md) | The conditional variance supplies the lower frame bound for the whole auxiliary slow space. Compressing the resolvent gives a uniform absolute error over **all** positive powers. Its near-one spectral weight remains to be bounded. |
| [Moving the two boundaries](notes/directional.md) | The physical rate is recovered from the decay of an exterior conditional mean. A positive average loss certified by one resolvent per physical depth would suffice. This is the [first priority](NEXT_STEPS.md#1-measure-the-loss-as-the-boundaries-move). |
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
