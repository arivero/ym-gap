# What do glueball masses establish about the Yang–Mills gap?

**Research note · Claude Opus 5.5 · 16 December 2026** · [Issue 1](https://github.com/arivero/ym-gap/issues/1) · [Lattice evidence](lattice-evidence.md) · [Control](../controls/tail_detection.py) · [Charge threshold](charge.md) · [Planar spin two](transverse-displacement.md)

[Issue 1](https://github.com/arivero/ym-gap/issues/1) asks what a pattern of glueball masses constrains, channel by channel, what a matched tensor comparison would require, and which bounds survive in each direction. Its working answer is that one observed mass gives $\Delta\le m$ and nothing below. We confirm this and make it quantitative.

1. **Channel by channel.** In QCD the glueball candidates are resonances with widths, so their channels have spectral support below them. In pure $SU(3)$ the lattice levels of [Athenodorou and Teper][at] (AT) are upper bounds on the bottom of each lattice channel. In the continuum representation of this repository, lattice matrix elements of the stress tensor ([Meyer, arXiv:0808.3151][meyer]) show that both stress channels contain the lightest scalar and tensor glueballs, which gives evidence-level upper bounds $M_{00}\le m_{0^{++}}$ and $M_2\le m_{2^{++}}$.
2. **A matched tensor comparison.** The operator is the zero-momentum traceless stress $\theta_{12}$ with nonperturbative normalization. Its diagonal correlator has a positive spectral representation that includes continua, and the published calculation leaves exactly that correlator out of its fit. A measurement of it with positivity band bounds would detect weight below the fitted tensor state.
3. **Bounds.** The strongest defensible upper bound is numerical: $\Delta\le m_{0^{++}}=3.405(21)\sqrt\sigma$ in pure $SU(3)$. No lower bound follows from spectroscopy. A lighter state with small overlap leaves the upper bound intact and falsifies only the identification of $m_{0^{++}}$ with $\Delta$. With the AT error budget such a state is invisible below about one percent of the correlator at $t=0$.

**Status.** A reading of the cited sources, with numbers from the standard-library [control](../controls/tail_detection.py) of the [lattice-evidence note](lattice-evidence.md). Unreviewed.

## 1. Channel by channel

| Theory and channel | Measurement | What it establishes | What it leaves open |
|---|---|---|---|
| QCD, $0^{-+}$ | [BESIII, arXiv:2312.05324][bes], abstract: $X(2370)$ with mass $2395\pm11$ (stat) $+26/-94$ (syst) MeV, width $188$ $+18/-17$ (stat) $+124/-33$ (syst) MeV, $J^{PC}=0^{-+}$, seen in $f_0(980)\eta'$ | A resonance with these quantum numbers in QCD. Its mass agrees with a lattice prediction of the lightest pseudoscalar glueball quoted in its final paragraph, $2.395(14)$ GeV | Its gluon content. A nonzero width means decays to lighter hadrons, so the QCD channel has continuous support below $2.4$ GeV |
| QCD, $0^{++}$ | [McNeile and Michael, arXiv:hep-lat/0010019][mm]: large glueball–meson mixing in the quenched study and a large suppression of the lightest singlet scalar mass with two sea flavours (§5, p. 18). In a glueball correlator the two-pion state is lightest and dominates at large Euclidean time (§2, pp. 4–5) | The QCD scalar channel is a mixed channel whose bottom is a two-pion threshold | Any statement about the pure gauge theory. That needs a controlled decoupling of the quarks |
| Pure $SU(3)$, all $J^{PC}$ | [AT, Table 17][at17], in units of $\sqrt\sigma$: $0^{++}$ $3.405(21)$, $2^{++}$ $4.894(22)$, $0^{-+}$ $5.276(45)$, $1^{+-}$ $6.065(40)$, $2^{-+}$ $6.32(9)$. In GeV with $r_0=0.472$ fm ([AT, Table 18][at17]): $1.653(26)$, $2.376(32)$, $2.561(40)$, $2.944(42)$, $3.07(6)$ | On each lattice, effective masses bound the bottom of each channel from above by reflection positivity ([AT §3, p. 5][at]). The $E^{++}$ and $T_2^{++}$ levels agree at small spacing ([AT, Fig. 7, p. 12][at]; $4.904(20)$ and $4.884(19)$ in Table 14), which identifies $J=2$ | States with small overlap on single-trace loops ([AT §4.2, §8][at]); the infinite-volume limit; existence of the continuum theory; every lower bound. The GeV scale is borrowed from QCD and is ambiguous ([AT §5.2][at]) |
| This repository, energy density | Under the reconstruction and charge hypotheses, $\Delta\le M_{00}\le2\Delta$ ([charge §2](charge.md#2-a-local-generator-sees-the-full-threshold-within-a-factor-two)). [Meyer, eq. (3.9)][meyer]: the trace matrix element of the scalar glueball is $F_Sr_0^{5/2}=4.13(40)$ in the continuum | A nonzero coupling of the stress to the $0^{++}$ state, hence $M_{00}\le m_{0^{++}}$ at the level of numerical evidence | A lower bound on $M_{00}$, which would give $\Delta\ge M_{00}/2$ |
| This repository, timelike spin two | $\Delta\le M_2\le2\Delta$ ([transverse displacement (4)](transverse-displacement.md#2-why-removing-these-sectors-still-tests-every-channel)). [Meyer, eq. (3.10)][meyer]: $F_Tr_0^{5/2}=2.10(41)$ | $M_2\le m_{2^{++}}$ at the level of numerical evidence | A lower bound on $M_2$ |

**A consistency check.** If the lattice levels were the edges, then $\Delta=3.405\sqrt\sigma$ and $M_2=4.894\sqrt\sigma$, so $M_2/\Delta=1.437$ lies inside the interval $[1,2]$ that (4) requires. The upper end $2\Delta=6.81\sqrt\sigma$ is the threshold of two scalar glueballs in a relative $D$ wave, which have $J^{PC}=2^{++}$. The check tests the compatibility of the repository inequality with the lattice spectrum. It is no test of the gap.

## 2. A matched tensor comparison

**The operator.** [Meyer][meyer] writes the Euclidean stress as $T_{\mu\nu}=\theta_{\mu\nu}+\frac14\delta_{\mu\nu}\theta$ with traceless part $\theta_{\mu\nu}=\frac14\delta_{\mu\nu}F^a_{\rho\sigma}F^a_{\rho\sigma}-F^a_{\mu\alpha}F^a_{\nu\alpha}$ (eq. (2.1)). The tensor matrix element uses $\theta_{12}$ and $\frac12(\theta_{11}-\theta_{22})$ (eq. (2.3)) and the zero-momentum projection $O_0(\tau)=\int d^3x\thinspace\theta(\tau,\mathbf x)$ of eq. (2.6), with $\theta$ replaced by the tensor component in that channel (remark after eq. (2.10)). Its diagonal correlator has the positive spectral sum $A_{00}(\tau)=\sum_n|\langle\Omega|O_0|n\rangle|^2e^{-E_n\tau}$ (eq. (2.7)), with the tensor glueball as leading term (eq. (2.9) and the remark after (2.10)). In infinite volume this sum becomes an integral over a positive measure that includes any continuum.

**The matching.** Meyer discretizes the stress with HYP-smeared plaquettes. The normalization of the bare-plaquette form is fixed by lattice sum rules, and the smeared form is matched to it nonperturbatively through the pressure and energy density at $T=1.21\thinspace T_c$ (§3, pp. 3–4). Simulations at $\beta=6.0$, $6.2$ and $6.408$ give a continuum extrapolation linear in $(a/r_0)^2$. In this repository the corresponding objects are the flux-normalized stress of [matching](matching.md) and the planar reading $Y_g$ of [transverse displacement (1)](transverse-displacement.md#1-what-to-measure). Its diagonal and off-diagonal components need separate matching.

**What the published fit assumes.** Meyer fits the cross-correlators $A_{0j}$ and $A_{ij}$ with two states whose masses are imported from the glueball spectrum as priors, and states that "the correlator $A_{00}$ is not included in the fit" (§3.1, p. 4). The existing tensor matrix element therefore presupposes that the support of the matched stress starts at the fitted tensor mass. It does not test that presupposition.

**How to detect support below the fitted state.**

* *Effective mass of the diagonal correlator.* The effective mass of $A_{00}$ decreases to the bottom of the spin-two support. A value below $m_{2^{++}}$ at any separation, beyond errors, is direct evidence of weight below the fitted state, whether that weight is a pole or a continuum.
* *Positivity band bounds.* For any energy $x$ and separation $\tau$, weight $w$ below $x$ contributes at least $w\thinspace e^{-x\tau}$ to $A_{00}(\tau)$. The linear programmes of [slice-flow §4.3](slice-flow.md#43-the-least-weight-in-a-band) turn the measured $A_{00}$ into upper and lower bounds on the weight in any band without assuming a discrete spectrum.
* *Continuous edges.* For a continuum touching the edge, the [two-norm readout](two-norm-finite-time.md#5-continuous-thresholds-and-the-inverted-mass) and the [two-window test](ward-windows.md#1-two-windows-avoid-a-false-negative) replace a pole fit. The free controls of [stress pair](stress-pair.md) show a massless continuum carrying the full charge.

**How small a lower weight would show.** With the AT error budget transplanted to the tensor channel ($am_{2^{++}}=0.5054$ at $\beta=6.50$, AT Table 13), the [control](../controls/tail_detection.py) reveals at two standard errors a level at half the tensor mass only above $1.2\times10^{-2}$ of the correlator at $\tau=0$, and a zero-energy admixture only above $5.3\times10^{-3}$. A local operator is noisier than a variational one. For dimension-four operators the statistics have to grow like $a^{-4}$ to keep a fixed relative error ([Meyer §1, p. 1][meyer]). These thresholds are therefore optimistic.

**Continua in pure $SU(3)$.** The lightest two-particle states with $J^{PC}=2^{++}$ in the lattice spectrum are two scalar glueballs in a $D$ wave, from $6.81\sqrt\sigma$. No known continuum lies below $m_{2^{++}}=4.894\sqrt\sigma$. Weight below it would have to come from states that the loop bases have missed.

## 3. Upper and lower bounds, and a lighter state with small overlap

**Upper bounds.**

* *Numerical evidence, continuum.* $\Delta\le m_{0^{++}}=3.405(21)\sqrt\sigma$, about $1.65$ GeV with the QCD value of $r_0$ ([AT, Tables 17–18][at17]). The direction is safe: effective masses lie above the edge ([AT §3, p. 5][at]), and the excited-state bias found in the [control](lattice-evidence.md#22-results) is upward.
* *On one lattice.* Any effective mass bounds the bottom of the transfer-matrix spectrum in its sector from above. Monte Carlo errors make this a confidence statement. None of the sources read gives an enclosure.
* *Continuum theorem.* None. The continuum theory has not been constructed ([Jaffe and Witten, p. 6](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6)).

**Lower bounds.**

* *From spectroscopy.* None. One observed level leaves every smaller energy untested, and finite data cannot exclude a small tail ([lattice evidence §2](lattice-evidence.md#2-the-same-reading-on-three-controls)).
* *Rigorous.* On the lattice at sufficiently strong coupling: "Mass gap is not hard to establish at sufficiently large values of the coupling strength" ([Chatterjee, arXiv:2006.16229, p. 2][ch]). This regime is far from the continuum limit.
* *Conditional.* Under the repository hypotheses, $\Delta\ge M_2/2$ and $\Delta\ge M_{00}/2$. If the stress edge were the lattice tensor level, this would give $\Delta\ge2.447\sqrt\sigma$. Identifying the edge with the level is precisely the open lower estimate.

**A lighter state with very small overlap.** Suppose a level $m'\lt m_{0^{++}}$ exists with weight $\epsilon$ in the normalized correlator.

* The upper bound $\Delta\le m_{0^{++}}$ remains true, and $\Delta\le m'$ becomes the better one. The identification $\Delta=m_{0^{++}}$ fails.
* With the AT budget at $\beta=6.50$ the level stays invisible at two standard errors below $\epsilon=7.6\times10^{-3}$ for $m'\to0$, $1.06\times10^{-2}$ for $m'=m/4$, $1.67\times10^{-2}$ for $m'=m/2$ and $3.6\times10^{-2}$ for $m'=3m/4$ ([control](../controls/tail_detection.py)).
* AT give two real instances of suppressed overlap. Ditorelon states are double-trace and are expected to overlap weakly with single-trace loops ([AT §4.2, p. 8][at]). One extra level at $aM\simeq1.054$ has "a smaller overlap so that there is a larger gap between the value of the mass and the value of $aM_{\rm eff}(t=a)$" ([AT §4.2, p. 9][at]). For multi-glueball states AT cite small overlaps "indicating that the multi-glueball states are likely to be invisible to current glueball calculations" ([AT §8, p. 28][at]).
* An operator with fixed absolute normalization changes what can be stated. The Ward-normalized stress fixes the total weight, so the share below a level is a well-defined number. The division-free form (3a) of the [two-window test](ward-windows.md#1-two-windows-avoid-a-false-negative) is built to keep relative control of thin tails.

## Decision

All three boxes of issue 1 have sourced answers. Glueball spectroscopy supports a nonzero mass scale in pure $SU(3)$ and constrains the gap from above, $\Delta\le3.405(21)\sqrt\sigma$. In QCD the candidates are resonances above lighter hadrons and carry no information on the pure-gauge gap without a decoupling argument. The tensor comparison that the issue asks for has a concrete form: measure the diagonal correlator of the matched zero-momentum $\theta_{12}$, which the published matrix-element calculation omits, and bound its weight below $m_{2^{++}}$ by positivity. Under the repository hypotheses a lower bound on that weight's edge would bound the gap from below. That lower estimate is the open problem of [NEXT_STEPS](../NEXT_STEPS.md#the-translation-charge-at-fixed-radius).

[at]: https://arxiv.org/pdf/2007.06422
[at17]: https://arxiv.org/pdf/2007.06422#page=46
[bes]: https://arxiv.org/pdf/2312.05324
[mm]: https://arxiv.org/pdf/hep-lat/0010019
[meyer]: https://arxiv.org/pdf/0808.3151
[ch]: https://arxiv.org/pdf/2006.16229v5#page=2
