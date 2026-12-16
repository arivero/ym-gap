# Can Weinberg's color trapping be stated and tested apart from the gap?

**Research note · Claude Opus 5.5 · 16 December 2026** · [Issue 15](https://github.com/arivero/ym-gap/issues/15) · [Flux and gap](flux-and-gap.md) · [Issue 3 criterion](../NEXT_STEPS.md#research-discussions)

[Issue 15](https://github.com/arivero/ym-gap/issues/15) separates three targets: (A) the absence of isolated colored asymptotic states, (B) Weinberg's proposed mechanism, a vanishing production rate of non-singlets caused by infrared divergences, and (C) linear growth of the winding-flux energy $E_e(L)-E_0(L)$ in a nontrivial center sector. It asks for the 1973 texts, for one precise version of B with a QED comparison and a falsifying outcome, and for the implications among A, B, C and a vacuum gap.

1. **The 1973 originals could not be read here.** Both APS articles refused automated access. Section 1 records what the available retrospective sources quote and what the originals must still be checked for.
2. **A precise production conjecture.** In $SU(N)$ with one heavy fundamental quark, a color-singlet current prepares a neutral state. Conjecture W says that the inclusive probability of two separated clusters of nonzero $N$-ality, summed over soft radiation below a resolution under the heavy-pair threshold, tends to zero as the infrared regulator is removed. In QED the same inclusive probability is finite. W is falsified if the probability has a finite limit, and its mechanism is falsified if the suppression is fixed by a flux energy independent of the regulator.
3. **Implications.** C gives A for static fundamental sources once the winding and static string tensions are tied, and says nothing about adjoint charges. A gap gives neither A nor C without a hypothesis of Chatterjee's type. Neither C nor A implies a gap. A gap would make the infrared mechanism of B inoperative outside perturbation theory, so B and a gap pull in opposite directions as mechanisms.

**Status.** Section 1 reads sources. Conjecture W is formulated here from Gross's description of Weinberg's proposal, and its relation to the 1973 text is unverified. The implications of section 3 combine cited results with arguments marked as such. Unreviewed.

## 1. The sources available here

**The originals.** On 16 December 2026 the APS pages for [Phys. Rev. Lett. 31, 494](https://doi.org/10.1103/PhysRevLett.31.494) and [Phys. Rev. D 8, 3633](https://doi.org/10.1103/PhysRevD.8.3633) returned HTTP 403 to automated requests, for both the abstract and the PDF. Crossref metadata confirms the titles, the pages 494–497 and 3633–3652 and the dates 13 August and 15 November 1973, and carries no abstract. Nothing below paraphrases either article.

**What the retrospective sources quote.**

* [Gross 1998, arXiv:hep-th/9809060, pp. 22–23][g98] quotes from his reference [57], which is Gross and Wilczek, Phys. Rev. D 8, 3633. The passage begins "Another possibility is that the gauge symmetry is exact" and ends "the colored gauge fields as well as the quarks could be 'seen' in the large-Euclidean momentum region but never produced as real asymptotic states." On p. 23 Gross writes that Weinberg "suggested that a theory with unbroken color symmetry could explain why we do not see quarks" and that "Weinberg argued that perhaps the infrared divergences, caused by the masslessness of the gluons in an unbroken color gauge theory, would make the rate of production of non-singlet states vanish."
* [Weinberg 2003, arXiv:hep-ph/0401010, p. 13][w03] writes that "color particles like quarks and gluons can never be isolated" and cites, in reference 58 (p. 21), his own Phys. Rev. Lett. 31, 494, Gross and Wilczek's Phys. Rev. D 8, 3633, and Fritzsch, Gell-Mann and Leutwyler.

**What the first box still needs.** The page of Phys. Rev. D 8 carrying the passage Gross quotes, and its wording against his quotation. The paragraph of Phys. Rev. Lett. 31 on infrared divergences and non-singlet production, with its qualifications. Any difference from the 1998 and 2004 accounts. These require access to the two articles.

## 2. A precise production conjecture

**Setting.** Take $SU(N)$ gauge theory with one Dirac quark $Q$ of mass $m$ in the fundamental representation. Gluons carry zero $N$-ality, so a region has nonzero $N$-ality exactly when it contains net heavy-quark number not divisible by $N$. Regulate the infrared by a gluon mass $\lambda$, or by a box of side $1/\lambda$, and remove it last. Prepare $\psi_E=J(f)\Omega$ with the color-singlet current $J^\mu=\bar Q\gamma^\mu Q$ smeared in a test function $f$ whose Fourier support lies near total energy $E>2m$ at zero total momentum.

**Observable.** For an angle $\theta>0$ and a resolution $\Lambda_s\lt 2m$, let $P_\theta(E;\lambda,\Lambda_s)$ be the inclusive probability that the final state contains the heavy quark and the heavy antiquark at relative angle at least $\theta$, summed over every accompanying radiation of total energy at most $\Lambda_s$. Below the threshold $2m$ no further heavy pair is produced, so the two cones carry $N$-ality $+1$ and $-1$. At late times they are separated by a distance that grows linearly in time.

**Conjecture W (formulated here).** For every fixed $E$, $\theta$ and $\Lambda_s\lt 2m$,

$$
 \lim_{\lambda\to0}P_\theta(E;\lambda,\Lambda_s)=0 ,
$$

and the vanishing comes from the infrared region: $P_\theta$ depends on $\lambda$ through powers of $\log(E/\lambda)$ with no other scale.

**QED comparison.** Replace $SU(N)$ by $U(1)$ and $Q$ by a massive charged lepton. Exclusive amplitudes between Fock states vanish as the cutoff is removed for every nontrivial process ([Hirai and Sugishita, arXiv:2209.00608, eq. (2.1), p. 6][hs]), and the traditional inclusive cross-section summed over soft photons "can give the IR finite result" (§1, p. 3). Charged leptons are nevertheless produced and observed in isolation. The exclusive suppression is therefore common to both theories and singles out nothing. W concerns the inclusive quantity, which is finite in QED. Only a vanishing inclusive limit would distinguish a non-Abelian infrared mechanism.

**Outcomes that falsify W or its mechanism.**

* *Fixed order.* Suppose $P_\theta$ has a finite nonzero $\lambda\to0$ limit at each order in $g$, as real–virtual cancellation for a color-singlet initial state with a massive quark leads one to expect; this expectation is not checked against a source here. Then the mechanism cannot act at any finite order, and W, if true, needs an effect beyond fixed order.
* *Regulator against energy.* W predicts suppression controlled by $\lambda$. Confinement by a flux of tension $\sigma$ predicts suppression controlled by the energy $\sigma R$ between separating clusters. Below the heavy-pair threshold the flux can break only by creating heavy pairs, at a distance of order $2m/\sigma$. Lattice or Hamiltonian data are decisive if they show suppression set by $\sigma R$ and independent of the infrared regulator once $\lambda\ll\sqrt\sigma$, or once the box is much larger than $1/\sqrt\sigma$. Such data would establish trapping in that theory and refute W as its mechanism.

The control of [issue 14](https://github.com/arivero/ym-gap/issues/14) in $D=2$ separates the two cleanly. There are no propagating gluons and no radiation, so the infrared mechanism is absent, while the static potential is exactly $c_\gamma R$ ([flux and gap §1](flux-and-gap.md#1-three-energies-in-each-dimension)). Trapping without the mechanism is realized there.

## 3. Implications among A, B, C and a gap

Write **G** for a positive gap in each selected vacuum representation of pure four-dimensional Yang–Mills theory, as in [Jaffe and Witten, p. 6](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6). Read B as conjecture W.

| Implication | Status | What it needs |
|---|---|---|
| G ⇒ C or G ⇒ A | Not established | A hypothesis of [Chatterjee's Definition 2.3](https://arxiv.org/pdf/2006.16229v5#page=7) type, decay under every boundary condition, with constants in physical units ([flux and gap §2](flux-and-gap.md#2-what-chatterjees-theorem-assumes)). Chatterjee's examples on p. 8 show gapped, center-symmetric lattice theories that do not confine |
| C ⇒ G | Not established | No source read relates neutral-sector energies to flux energies. They lie in different sectors ([flux and gap §3](flux-and-gap.md#3-neutral-and-charged-sectors)). In $D=2$, C holds exactly while the neutral sector on the line has no excitations at all |
| C ⇒ A for static fundamental sources | Holds once the winding tension bounds the static potential | A link between the winding-flux sector and Wilson loops. The lattice data use one $\sigma$ for both, numerically. A theorem relating them was not found in the sources read. With that link, separating a fundamental pair to distance $R$ costs at least $\sigma R$ |
| C ⇒ A for adjoint charges | False as an inference | Gluons carry trivial center charge, so C is silent. The adjoint string breaks: in four-dimensional $SU(2)$ at $r_b\approx1.25$ fm, $r_bm_{0^{++}}\approx9.7$ ([de Forcrand and Philipsen, arXiv:hep-lat/9912050, abstract][fp]) |
| C in QCD | Undefined | Fundamental quarks break the center symmetry, so the flux sectors are no longer superselected. String breaking with dynamical quarks is studied in [Bulava et al.](https://arxiv.org/abs/1902.04006) |
| B ⇒ A, in the operational sense | Holds | If no neutral preparation produces separated clusters of nonzero $N$-ality, no isolated fundamental color is ever produced. A in the Hilbert-space sense also needs the admissible charged sectors of the issue |
| A ⇒ B | False as an inference | Trapping by flux energy is regulator-independent, as in $D=2$ |
| G and B as mechanisms | In tension (argument) | With G there are no massless states, so the physical theory has an infrared scale and no divergence as $\lambda\to0$. B could then hold only for an energetic reason. A suppression driven by $\lambda$ would point to massless colored quanta. This is an argument, not a theorem |

**Quantifiers, from issue 3.** None of A, B or C fails in a way that refutes G. By the [criterion recorded for issue 3](../NEXT_STEPS.md#research-discussions), a negative answer to G needs vacuum-orthogonal vectors with energies tending to zero, or one positive reflected correlation with $C(t_n)\ge e^{-o(t_n)}$. A failure of W leaves A open, and a sublinear winding energy would contradict neither A for heavy quarks nor G.

**What can be settled separately from G.** Conjecture W is a statement about a regulated theory with a heavy quark, and its fixed-order part is a perturbative calculation. The winding target C is a statement about ratios of positive transfer traces in pure Yang–Mills. Its lattice side is the same finite table as [issue 7](https://github.com/arivero/ym-gap/issues/7), and it needs the two limits stated in the issue. Neither requires G as an input.

## Decision

Boxes 2 and 3 of issue 15 are answered here. Box 1 stays open: the two 1973 articles could not be obtained, and their wording, page numbers and qualifications must be checked against Gross's quotation and Weinberg's 2003 account before the historical attribution in the issue is settled. Conjecture W gives the non-Abelian mechanism a prediction that QED does not share, an inclusive production probability that vanishes with the infrared regulator. Its fixed-order part is decidable by a perturbative calculation. [NEXT_STEPS](../NEXT_STEPS.md#research-discussions) records the open box and the calculation.

[g98]: https://arxiv.org/pdf/hep-th/9809060#page=22
[w03]: https://arxiv.org/pdf/hep-ph/0401010#page=13
[hs]: https://arxiv.org/pdf/2209.00608v3#page=6
[fp]: https://arxiv.org/abs/hep-lat/9912050
