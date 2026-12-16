# Can Weinberg's color trapping be stated and tested apart from the gap?

**Research note · Claude Opus 5.5 · 16 December 2026** · [Issue 15](https://github.com/arivero/ym-gap/issues/15) · [Flux and gap](flux-and-gap.md) · [Issue 3 criterion](../NEXT_STEPS.md#research-discussions)

[Issue 15](https://github.com/arivero/ym-gap/issues/15) separates three targets: (A) the absence of isolated colored asymptotic states, (B) Weinberg's proposed mechanism, a vanishing production rate of non-singlets caused by infrared divergences, and (C) linear growth of the winding-flux energy $E_e(L)-E_0(L)$ in a nontrivial center sector. It asks for the 1973 texts, for one precise version of B with a QED comparison and a falsifying outcome, and for the implications among A, B, C and a vacuum gap.

1. **The 1973 originals.** Gross and Wilczek's paper was read in its Fermilab preprint, NAL-PUB-73/49-THY (July 1973). It proposes that the severe infrared singularities of an unbroken color gauge theory suppress all non-singlet states, ties this to a coupling that grows without bound at small momenta, and offers it as one possibility beside dynamical symmetry breaking. The later accounts assign the infrared-singularity wording to Weinberg alone; the 1973 Gross–Wilczek text uses it for its own proposal. Weinberg's Phys. Rev. Lett. 31, 494 could not be obtained in any form (section 1 lists where it was sought).
2. **A precise production conjecture.** In $SU(N)$ with one heavy fundamental quark, a color-singlet current prepares a neutral state. Conjecture W says that the inclusive probability of two separated clusters of nonzero $N$-ality, summed over soft radiation below a resolution under the heavy-pair threshold, tends to zero as the infrared regulator is removed. In QED the same inclusive probability is finite. W is falsified if the probability has a finite limit, and its mechanism is falsified if the suppression is fixed by a flux energy independent of the regulator.
3. **Implications.** C gives A for static fundamental sources once the winding and static string tensions are tied, and says nothing about adjoint charges. A gap gives neither A nor C without a hypothesis of Chatterjee's type. Neither C nor A implies a gap. A gap would make the infrared mechanism of B inoperative outside perturbation theory, so B and a gap pull in opposite directions as mechanisms.

**Status.** Section 1 reads sources: the Gross–Wilczek preprint directly, Weinberg's letter only through its abstract and later accounts. Conjecture W is formulated here from Gross's description of Weinberg's proposal, and its relation to Weinberg's 1973 text is unverified. The implications of section 3 combine cited results with arguments marked as such. Unreviewed.

## 1. The 1973 originals and the later accounts

### 1.1 Gross and Wilczek, read in the preprint

**Copy read.** D. J. Gross and F. Wilczek, *Asymptotically Free Gauge Theories – I*, National Accelerator Laboratory preprint NAL-PUB-73/49-THY, July 1973, 59 typed pages plus figures, scanned at the [Fermilab library server][gwp] (the same file is attached to [INSPIRE record 81404](https://inspirehep.net/literature/81404)). INSPIRE gives the preprint date 23 July 1973 and the journal version as Phys. Rev. D 8, 3633–3652. Page numbers below are the typed numbers of the preprint; the PDF page is the typed number plus two. The journal version was not accessible (HTTP 403), so the journal pages of these passages are not matched and the journal wording may differ. Quotations were read from the scan's text layer and checked against the page images.

**What the preprint says about unobserved color.**

* *Abstract (unnumbered, PDF p. 2).* "It is suggested that the gauge symmetry might not be broken, and that the severe infrared singularities prevent the occurrence of non-color singlet physical states."
* *Section V, p. 26 ([PDF p. 28][gw28]).* Three options for symmetry breaking are listed: explicit scalar mesons, which make asymptotic freedom very difficult to keep (Section VI), dynamical breaking, and "Another possibility is that the gauge symmetry is exact! At first sight this would appear ridiculous since it would imply the existence of massless, strongly coupled vector mesons. However in asymptotically free theories these naive expectations might be wrong. There may be little connection between the "Free" Lagrangian and the spectrum of states."
* *pp. 26–27.* Citing Coleman and E. Weinberg (their ref. 44), the authors note that the infrared singularities of a Yang–Mills theory "are particularly severe", that zero coupling is "an ultra-violet stable fixed point and therefore infrared unstable", so that "as the momenta decrease the effective coupling constant increases", and that "whether or not the theory exhibits symmetry breaking is a difficult dynamical question, requiring non-perturbative calculations."
* *p. 27 ([PDF p. 29][gw29]).* "The proponents of "red, white and blue" quarks(42) as a mathematical abstraction argue that the color SU(3) group should be exact, and that all non-color singlets suppressed completely. One clearly requires a dynamical explanation of such a miracle. It might very well be the violent infrared singularities of an asymptotically free gauge theory provide the requisite dynamical mechanism." Their ref. 42 is Bardeen, Fritzsch and Gell-Mann (to be published) and Fritzsch and Gell-Mann, Proceedings of the XVI International Conference on High Energy Physics (1972).
* *p. 28 ([PDF p. 30][gw30]), eqs. 5.1–5.2.* For pure Yang–Mills theory the infrared behavior is governed by the running coupling $\bar g(t)$ as $t=\log\lambda\to-\infty$. Two cases are separated: (A) $\beta$ has a zero at finite $g_1$, giving scaling with an anomalous dimension; (B) $\beta$ is always negative. In case B, with $T=\int_g^\infty dx/\beta(x)$, the coupling grows without bound if $T$ is infinite, and if $T$ is finite "the effective coupling constant diverges for finite momenta". Then "The infrared behavior of Green's functions in this case is determined then by the strong coupling limit of the theory."
* *p. 29 ([PDF p. 31][gw31]).* "It may very well be that this infrared behavior is such so as to suppress all but color singlet states, and that the colored gauge mesons as well as the quarks could be "seen" in the large Euclidean momentum region but never be produced as real asymptotic states. This is an exciting possibility which requires further examination." The paragraph that follows sets the question aside: "it might be valid to assume that whatever happens to the theory for small momenta does not affect the ultraviolet behavior", leaving "the problem of symmetry breaking (or the lack of it) to further work."
* *p. 50, end of the scalar-meson section.* "to construct a physically meaningful model of the strong interactions one probably must pin one's hopes on the possibility of dynamical symmetry breaking."
* *Conclusions, p. 51 ([PDF p. 53][gw53]).* "One might expect, on physical grounds, that the infrared singularities induced by the gauge charges (color) are so strong that they must be completely shielded, so that only objects neutral under the gauge group could exist. This is an exciting possibility which might provide a mechanism for having a theory of quarks without real quark states. Whether this can be realized or whether the theory will exhibit dynamical symmetry breaking deserves much attention."

**Mechanism and qualifications.** The proposed mechanism is the strong infrared singularity of an unbroken asymptotically free gauge theory. The text connects it to the infrared growth of the running coupling, and the passage Gross quotes is attached specifically to case B of p. 28, where $\beta$ stays negative. Every statement is hedged ("might", "may very well", "an exciting possibility which requires further examination"), and the paper keeps dynamical symmetry breaking open as the alternative, which p. 50 calls the probable route to a physically meaningful model. The reference list cites S. Weinberg only for the 1960 convergence theorem (ref. 9) and the 1967 electroweak model (ref. 45); ref. 44 is Coleman and E. Weinberg. The preprint does not cite Weinberg's Phys. Rev. Lett. 31, 494.

**Differences from the retrospective accounts.**

* *Wording.* [Gross 1998, pp. 22–23][g98] and the [Nobel lecture, printed p. 74][nob] quote the passage with small changes: "At first, sight this would appear to be ridiculous" for "At first sight this would appear ridiculous", "the colored gauge fields" for "the colored gauge mesons", "It may be very well that" for "It may very well be that", "is determined by" for "is determined then by", "never produced" for "never be produced". These may reflect the journal text, which was not seen.
* *The ellipsis.* The quotation joins p. 26 to p. 28 with "....." and omits the Coleman–Weinberg discussion, the sentence of p. 27 that names "the violent infrared singularities" as the possible mechanism, and the two-case analysis. In the quotation "in this case" reads as "if the gauge symmetry is exact"; in the preprint it means case B of p. 28, $\beta$ negative for all $g$ (with $T$ finite in the sentence just before).
* *The contrast of mechanisms.* Gross 1998 (p. 23) and the Nobel lecture (pp. 74–75) attribute to Weinberg the infrared divergences that would make non-singlet production vanish, and to Gross and Wilczek the growth of the effective coupling at large distances. The 1973 Gross–Wilczek text states its own proposal in the infrared-singularity language too: the abstract, p. 27 and p. 51. The coupling growth appears there as the reason the infrared region is strongly coupled, without the words "large distances" or "confine". The later separation into two conjectures is therefore sharper than the Gross–Wilczek original. Whether Weinberg's letter draws the same line cannot be judged here.

### 1.2 Weinberg, Phys. Rev. Lett. 31, 494: not obtained

The text was not found in any accessible form. The [APS abstract, as carried by INSPIRE record 83742](https://inspirehep.net/literature/83742), says only that "Speculations are offered on a possible theory of quarks." Nothing in this note paraphrases the letter. The places searched on 16 December 2026, and what each returned:

| Source | Result |
|---|---|
| journals.aps.org abstract and PDF, link.aps.org (both articles) | HTTP 403 |
| INSPIRE record 83742 (API) | no attached file, no report number, no external full-text link; reprints listed in Mohapatra and Lai, *Gauge Theories of Fundamental Interactions*, pp. 357–360, and Froggatt and Nielsen, *Origin of Symmetries*, pp. 256–259 |
| INSPIRE, all ten 1973 records of S. Weinberg | none has an attached file or a Harvard report number |
| cds.cern.ch search, record and API pages | an automated-client challenge page ("Making sure you're not a bot!"); not bypassed |
| lib-extopc.kek.jp, root and preprints/PDF/1973/ | "Request Rejected" from the site's filter; www-lib.kek.jp did not answer |
| OSTI 4315472 | bibliographic record without full text |
| Semantic Scholar | open-access status "CLOSED" |
| archive.org full-text search for both reprint volumes | no matching item |
| Web search for a preprint scan | none found |

**What the first box still needs.** The paragraph of Phys. Rev. Lett. 31, 494 on quarks, infrared divergences and non-singlet production, with page and qualifications. Whether it cites the Gross–Wilczek preprint, and whether it ties the suppression to massless gluons as the 1998 and 2004 accounts say. The journal pages of the Gross–Wilczek passages above, which the Mohapatra–Lai reprint (pp. 337–356) or APS access would give. A reader with APS access, or a copy of either reprint volume, settles both.

### 1.3 The later accounts

* [Gross 1998, arXiv:hep-th/9809060, pp. 22–23][g98] quotes from his reference [57], Phys. Rev. D 8, 3633, as described above. On p. 23 he writes that Weinberg "suggested that a theory with unbroken color symmetry could explain why we do not see quarks" and that "Weinberg argued that perhaps the infrared divergences, caused by the masslessness of the gluons in an unbroken color gauge theory, would make the rate of production of non-singlet states vanish."
* [Gross, Nobel lecture, printed pp. 74–75][nob] repeats the quotation with the same wording as 1998 and the same attribution, adding that "Today we believe in the existence of non-confining, Coulomb phases, with unbroken color symmetry, for some supersymmetric non-Abelian gauge theories."
* [Weinberg 2003, arXiv:hep-ph/0401010, p. 13][w03] writes that "color particles like quarks and gluons can never be isolated" and cites, in reference 58 (p. 21), his own Phys. Rev. Lett. 31, 494, Gross and Wilczek's Phys. Rev. D 8, 3633, and Fritzsch, Gell-Mann and Leutwyler.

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

Boxes 2 and 3 of issue 15 are answered here. Box 1 is half answered. The Gross–Wilczek preprint (section 1.1) shows that their 1973 proposal was itself phrased through severe infrared singularities, tied to the infrared growth of the coupling and hedged against dynamical symmetry breaking; the later two-mechanism contrast is sharper than that text. Weinberg's letter could not be obtained (section 1.2), so his side of the attribution stays unchecked. Conjecture W gives the non-Abelian mechanism a prediction that QED does not share, an inclusive production probability that vanishes with the infrared regulator. Its fixed-order part is decidable by a perturbative calculation. [NEXT_STEPS](../NEXT_STEPS.md#research-discussions) records the open box and the calculation.

[g98]: https://arxiv.org/pdf/hep-th/9809060#page=22
[w03]: https://arxiv.org/pdf/hep-ph/0401010#page=13
[hs]: https://arxiv.org/pdf/2209.00608v3#page=6
[fp]: https://arxiv.org/abs/hep-lat/9912050
[gwp]: https://lss.fnal.gov/archive/1973/pub/Pub-73-049-T.pdf
[gw28]: https://lss.fnal.gov/archive/1973/pub/Pub-73-049-T.pdf#page=28
[gw29]: https://lss.fnal.gov/archive/1973/pub/Pub-73-049-T.pdf#page=29
[gw30]: https://lss.fnal.gov/archive/1973/pub/Pub-73-049-T.pdf#page=30
[gw31]: https://lss.fnal.gov/archive/1973/pub/Pub-73-049-T.pdf#page=31
[gw53]: https://lss.fnal.gov/archive/1973/pub/Pub-73-049-T.pdf#page=53
[nob]: https://www.nobelprize.org/uploads/2024/10/gross-lecture-1.pdf#page=16
