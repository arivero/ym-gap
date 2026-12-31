# Which gluonic edge could break a hadronic supercharge?

**Research note · OpenAI Codex · 31 December 2026** · [PDF](hadronic-test.pdf) · [Local bounds](ward-edge.md) · [Gauge model](exchange-gap.md) · [Wilson experiment](wilson-partner.md)

There are two distinct experimental signatures. A nonzero response **below** a verified gluonic edge excludes conservation of the proposed local current. In a theory with spontaneous breaking and an exactly conserved local current, a massive fermion seen by the variation can instead determine the **edge itself**, with a measurable soft continuum. Both signatures require an identification of the parent operator.

For ordinary isoscalar glue there is an obstacle even to choosing the channel. Every integer $J^{PC}$ admits an isoscalar state of at most five pions. We give explicit local polynomial amplitudes including Bose symmetry. This rules out protection by these quantum numbers alone. An exact spectral upper bound for a particular probe requires a nonzero form factor. We also obtain a bound using two independent vacuum edges, and a test of the interpretation of a massive baryon as the breaking of the charge.

## 1. How many pions can have the quantum numbers?

Take four space-time dimensions, exact two-flavor isospin, standard pseudoscalar pions and unbroken $P,C$. Exclude electromagnetism and weak interactions. A single local gluonic insertion without matter flavor is isoscalar. In a real pion basis charge conjugation acts by $\operatorname{diag}(1,-1,1)$, up to convention. On an isospin singlet it agrees with $G$ parity, so $C=(-1)^n$ on $n$ pions. This also follows directly from the invariant tensors below. See [Lee and Yang](https://doi.org/10.1007/BF02744530) and [Pais](https://doi.org/10.1016/0003-4916(60)90108-1) for the symmetry and permutation problems. Free-state classifications are longstanding, including [Grynberg and Koba, Tables IV and V](https://inspirehep.net/files/4db32150b43c0751390ee11f698605d9#page=2) and [Xuong and Lynch, Table IV](https://doi.org/10.1103/PhysRev.128.1849). The argument below supplies a common local polynomial construction for the threshold question.

The following minima exclude the vacuum and assume unrestricted relative orbital motion.

| Isoscalar channel | Least pion multiplicity allowed |
|---|---:|
| $C=+$, even $J$, $P=+$ | 2 |
| Other $C=+$ | 4 |
| $C=-$, $J\ge1$ with either parity, or $0^{--}$ | 3 |
| $0^{+-}$ | 5 |

**Necessity.** One pion has isospin one. At two pions the isoscalar tensor is symmetric, so the two spinless particles have even orbital angular momentum, hence positive parity. Three spinless particles have only two independent relative momenta in the rest frame. A rotational scalar made from two vectors is parity even. Equivalently, two orbital angular momenta must be equal to couple to zero. The intrinsic parity of three pions is negative. Thus $0^{+-}$ cannot occur at three. The $C$ rule gives the remaining lower bounds.

**Sufficiency, including identical-particle symmetrization.** At two use the symmetric traceless tensor of rank $J$ made from one relative momentum with $\delta_{a_1a_2}$. For $n=3,4,5$ use, in this order,

$$
 \epsilon_{a_1a_2a_3},\qquad \delta_{a_1a_2}\delta_{a_3a_4},\qquad
                  \epsilon_{a_1a_2a_3}\delta_{a_4a_5}.
$$

Write $P=\sum_i p_i$ in the following construction, reserving parity for the accompanying prose. Take a generic on-shell configuration in its rest frame. The energy fractions $q_i=P\cdot p_i/P^2$ are pairwise distinct. Choose momenta 1 and 2 noncollinear, and for $n\ge4$ momenta 1, 2 and 3 linearly independent. These are open conditions. For massless pions choose the first $n-1$ spatial vectors freely, and close with their negative sum. Avoid the finitely many coincidences of lengths and the stated degenerate configurations.

Start with these spatial tensors, with STF denoting projection to the symmetric traceless part,

$$
 \operatorname{STF}(\mathbf p_1^{\otimes J}),\qquad
 \operatorname{STF}\big((\mathbf p_1\times\mathbf p_2)
                         \otimes\mathbf p_1^{\otimes(J-1)}\big)
                       \quad (J\ge1).
$$

They have opposite spatial parity. Both are nonzero, for example by contraction with $J$ copies of a generic complex null vector of the Euclidean quadratic form. For $J=0$ take the constant, or for $n\ge4$ the pseudoscalar $\epsilon(P,p_1,p_2,p_3)$ to reverse parity. Include the intrinsic $(-1)^n$ of the pion fields. The spin construction is local in momentum space in the following precise sense. Use $P^2p_1^\mu-P^\mu(P\cdot p_1)$ and $\epsilon^{\mu\nu\rho\sigma}P_\nu p_{1\rho}p_{2\sigma}$ for the two spatial vectors, apply the transverse trace subtraction and clear denominators by powers of $P^2$. No inverse momentum is needed in the source.

To avoid accidental cancellation by the flavor tensors, fix the above $q_j$ as **numbers** from one reference configuration. At variable momenta multiply the ordered tensor and its flavor factor by

$$
       \prod_{i=1}^n(P\cdot p_i)
          \prod_{i=1}^n\prod_{j\ne i}(P\cdot p_i-q_jP^2).          \tag{1}
$$

Sum over simultaneous permutations of the momenta and flavor indices. At the reference point every nonidentity permutation has a moved slot $i$ filled by some $j\ne i$. Its corresponding factor vanishes. The identity term survives for a suitable choice of external indices. This proves nonvanishing on an open set. The selector is a Lorentz scalar of positive parity and does not change $C$. At zero pion mass the construction is homogeneous and survives at arbitrarily small nonzero total energy. At positive mass the reference point can be chosen arbitrarily close to threshold. A single nonzero polynomial on the connected generic on-shell phase space cannot vanish throughout an open threshold region by real analyticity in the independent spatial momenta.

The first product supplies at least one derivative on each pion even after expanding all total momenta. At leading pion order these are compatible with global chiral symmetry. For example replace a differentiated pion by the corresponding component of $U^\dagger\partial_\mu U$, $U=\exp(i\tau^a\pi_a/F_\pi)$, with additional ordinary derivatives as needed. This transforms by constant conjugation under the right group. Contract the adjoint indices with the indicated invariant tensors. Project on $P,C$ by adding the transformed expressions with the desired signs. The leading nonzero term already has those eigenvalues. See [Bijnens, Hermansson-Truedsson and Ruiz-Vidal, §2.4 and Table 2](https://arxiv.org/pdf/2310.20547#page=8) for the standard building blocks with external sources. The high derivative degree of (1) is intentional. It proves existence without claiming the first nonzero chiral order. For an explicit much lower-order $0^{-+}$ example with four pions see [Guo, Kubis and Wirzba (7)](https://arxiv.org/pdf/1111.5949#page=2).

**Spectral consequence and its limit.** If the matched operator has nonzero weight arbitrarily close to the allowed $n$-pion onset, $M_G\le n m_\pi$. In the chiral limit any finite nonzero leading soft amplitude on an open set gives $M_G=0$ by phase space positivity. Symmetry supplies neither that coefficient nor a proof that it is zero. A centrifugal barrier, Adler zero or high chiral order can make a very long interval dominated by a much heavier pole. This is a specific limitation on transferring the imaginary-plaquette protection of [the Wilson model](wilson-partner.md) to physical charge conjugation.

## 2. Selecting an actual gauge measurement

* **Matched scalar.** The trace has the leading two-pion form factor $S+2m_\pi^2$ in four dimensions, $S$ the pair mass squared. See [Donoghue and Leutwyler](https://doi.org/10.1007/BF01560453), [Zwicky (3.39)](https://arxiv.org/pdf/2306.12914#page=14) and the [chiral spectral calculation (10)–(13)](https://arxiv.org/pdf/hep-ph/9912216#page=5). At zero quark masses the trace anomaly gives an actual gluonic combination with soft support. At nonzero masses subtract the matched mass terms in the chosen scheme. If an isolated stable mass $m$ responds to the gauge coupling, [Del Debbio and Zwicky (21)](https://arxiv.org/pdf/1306.4274#page=7) and the energy-sum exclusion give $M_{\mathcal G}\le2m$ for the corresponding derivative. A leading GMOR mass $m_\pi^2=2m_q B_0+\cdots$ with nonzero matched response of $B_0$ is one realization. A pure-vacuum glueball mass cannot replace this measurement.
* **Dressed field strengths.** With dynamical triplets $u,d$ the local frame $X=(u,d,\overline{u\times d})$ transforms by color on the left. The electric or magnetic components of $X^\dagger F_{\mu\nu} X$ may carry an exact flavor charge absent from any number of pions. An electric variation can have a rest residue even when the spatial curl in the magnetic variation vanishes. A frame built from [composite diquark channels](lepton-frame.md) requires renormalization and independent charged-sector spectroscopy. Charged flavor, ordinary $C$ and interchange of two gauge theories are different symmetry assumptions.
* **Gluelumps and strings.** A timelike adjoint line selects the static-source sector. A common residual energy cancels in excitation differences. It also cancels in the derivative of a same-source difference if differentiated in the same prescription. See [Bali and Pineda, §§3–4](https://arxiv.org/pdf/hep-ph/0310130#page=21). An endpoint amplitude that survives this subtraction still needs an action on the line. In [QCDString #16](https://github.com/arivero/qcdstring/issues/16), the [two spins give the signed difference of their propagations](https://github.com/arivero/qcdstring/blob/101bf136c872e67c2b13fd76fe6d09b868eb3b77/outputs/2025-where-the-flux-lives/endpoint-partner-test.md#two-spin-insertions-and-magnetic-dressing-at-fixed-length). The common gauge factor cannot supply a missing relative sign. A static splitting is not a vacuum threshold of a compact bulk source.
* **Magnetic dual.** The holomorphic mapping of gauge kinetic sources concerns singlet operators. It does not identify a vector potential on one side with an asymptotic particle or a local electric insertion on the other. The full response to varying the electric coupling also includes the induced masses, baryon couplings and kinetic terms in the magnetic variables. A nonzero pole of the appropriate current and its lower continua have to be resolved in the same spectral matrix.

## 3. Two vacuum edges constrain a proposed current

Let $d=\partial_\mu j^\mu$ and assume the local hypotheses and compression bounds of [the checked theorem](ward-edge.md#1-check-of-the-local-theorem) for $G$ and $d$. Center the insertions. Let $M>0$ be a lower edge bound for $G$, $N\ge0$ one for $d$, and $E<M$. Use the exact time-smeared commutator $A(t)$ of the current with $G$, $V=A(0)$ and $B_G=\sup_t\Vert A'(t)\Vert$. Then

$$
 \boxed{\quad B_G\ge\frac2\pi
        \max(M-E,N-2E)\,\Vert P_E V\Vert.\quad}                           \tag{2}
$$

For the first ordering $P_E d(t)G\Omega$, the intermediate energy must be at least $M$ by preparation and at least $N-E$ by compression of $d$. Its frequencies are at most $-\max(M-E,N-2E)$. For the reverse ordering $P_E G d(t)\Omega$ the minimum frequency is $\max(M-E,N)$. Use compact energy patches and the same spatial cutoff limit as for the original bound. These are the frequencies of $P_E A'$. Division by $i\omega$ can leave a zero-frequency distribution, but the original current commutator already has a hole of radius $M-E$. The inverse derivative estimate proves (2). In particular a very high divergence threshold cannot compensate for a large low residue by making breaking harder to excite. A single low line in the negative-frequency ordering requires both $M\le E+|\omega|$ and $N\le2E+|\omega|$.

Conversely, an off-diagonal transition with unequal stable masses and a nonzero charge matrix element in a common rest frame requires

$$
  \langle f|d|i\rangle=i(m_f-m_i)\langle f|j^0|i\rangle,\qquad
                         N\le m_f+m_i .                          \tag{3}
$$

Use form factors with the spatial momentum delta function stripped, or packets approaching rest with a nonzero continuous limit. The second assertion follows by applying the energy-sum rule to $d$. The [mass version](crossed-threshold.md#1-the-curved-boundary-survives-compact-smearing) also works at arbitrary relative rapidity for a covariant family. At zero mass use patches and the appropriate nonzero transfer instead of a rest state.

For the single lowering current taking $B\to P\to\ell$, both $(-1,0)$ and $(0,1)$ lower $B-L$ by one. If both transitions are nondegenerate with the stated residues, $N\le\min(m_B+m_P,m_P+m_\ell)$. A divergence saturated down to its edge by a neutron or $uds$ pole would therefore require $m_{\rm pole}\le m_P+m_\ell$. This fails for a baryon-scale pole paired with a pion and an electron or muon. The allowed escape is a lower continuum or another operator in the **actual divergence**, or suppressed or absent lepton action. For an unstable meson replace the alleged pole by populated spectral packets and the energy of the packet in (3). A soft pion plus lepton cut is not established by writing a baryon interpolator.

For comparison suppose a candidate massive fermion is a pseudo-Goldstino. Strip spinor kinematics so the longitudinal current pole obeys $a m+b m^2=\epsilon d_B$ when its divergence is $\epsilon\mathcal D$. This is just the divergence of the two allowed structures for spin $1/2$ $\gamma^\mu u$ and $p^\mu u$ on shell, with phases included in $a,b,d_B$. For regular $b,d_B$ and $a\to a_0\ne0$, the small branch is $m=\epsilon d_B(0)/a_0+o(\epsilon)$. See [Bardeen, Taylor and Zachos (1.1)](https://lss.fnal.gov/archive/1983/pub/Pub-83-051-T.pdf#page=2) and [the graded calculation §2](baryon-charge.md#direct-pole-mixing-and-explicit-breaking). Neither pole saturation nor a spurion-independent PCAC coefficient follows from $M$. A massive pole of a baryon operator with zero Goldstino limit can instead be an ordinary matter eigenstate, as illustrated by [the two-color mixing residue](exchange-gap.md#4-a-gauge-reading-and-a-baryon-reading).

## 4. A quantitative hadronic-scale test

For explicit breaking use $B_G/(M\sqrt{C(s)})$ at fixed physical smears. If a fraction $p$ of the Euclidean variation norm squared is below $r M$, the bound is at least $2(1-r)\sqrt p/\pi$, strengthened by (2) when $N$ is large. For example $r=1/2$ and $p=1/4$ already require $1/(2\pi)$. The [all-cutoff test](ward-edge.md#2-using-all-the-energy-cutoffs) uses a whole correlator ratio. The [full Wilson hopping example](wilson-partner.md#4-a-genuinely-low-variation) keeps a positive fraction even as the two edges separate. The [interacting electric continuum](electric-ward.md#3-the-divergence-measures-a-spectral-moment) gives the full rest cost $M$ per transition. These two examples have different space-time dimensions and neither supplies the physical hadronic matrix elements.

For spontaneous breaking the complete current gives $B_G=0$. Measure $\sqrt{\mathcal F}$ separately. There is a way to relate the same order parameter to an independent pion-width test. Suppose a protected source has the exclusive large-time coefficient $L$ and spinor normalization $Z$ of [the soft Ward relation (1)](ward-edge.md). Also suppose the pion has one on-shell chiral coupling to a muon and the **same**, distinct, massless Goldstino,

$$
             |g_\pi|=|A_\pi|(m_\pi^2-m_\mu^2)/\mathcal F.
$$

This defines the partner projection including its on-shell form factor. A unit value would be additional physics. For the elementary analogue and momentum corrections see [Lee (2)](https://arxiv.org/pdf/hep-ph/9812451#page=3). Spin summation gives $|g_\pi|^2(m_\pi^2-m_\mu^2)$. The phase space and then the edge relation give

$$
 \boxed{\quad
 \Gamma_{\pi\to\mu\eta}
   =\frac{|A_\pi|^2 m_\pi^5}{16\pi\mathcal F^2}
                   (1-m_\mu^2/m_\pi^2)^4
   =\frac{\pi |A_\pi|^2 m_\pi^5 L}{4 Z}
                   (1-m_\mu^2/m_\pi^2)^4 .\quad}                  \tag{4}
$$

This predicts a width from two different source measurements and the calibrated pion transition. If only a total continuum **upper bound on the exclusive coefficient** is known, (4) gives an upper bound on this width. An exclusion by overproduction needs an exclusive measurement, saturation or a sufficient lower bound.

For perspective use the [charged pion mass and lifetime](https://pdg.lbl.gov/2026/listings/rpp2026-list-pi-plus-minus.pdf#page=3) and [muon mass](https://pdg.lbl.gov/2026/listings/rpp2026-list-muon.pdf), $139.57039$ MeV, $26.033$ ns and $105.6583755$ MeV. The conservative central-width calculation in [DualSM (9)–(10)](https://github.com/arivero/dualsm/blob/d17fee3fb0b9daa50982ab98830f0578edeb7a9c/papers/GOLDSTINO-RESPONSE.md#L129-L146) gives

$$
 |A_\pi|\ \le\ \left(\frac{\sqrt{\mathcal F}}{192.8\ {\rm GeV}}\right)^2 .
$$

Thus a scale of $1$ GeV requires a projection at most about $2.7\times10^{-5}$, and $0.2$ GeV about $1.1\times10^{-6}$. This assigns the whole observed width to the new mode. It is not a statistical confidence bound. The on-shell projection could be suppressed by mixing. An exact parity separating the lepton can make it vanish but would also remove that step of the proposed chain. Identification of the Goldstino with the weak neutrino instead requires matching and adding amplitudes into the same final state. A massive pseudo-Goldstino changes the phase space and the Ward identity.

## 5. What the flavor and charge assignments decide

The [finite charge](composite-charge.md) sends $[ud],[ds],[su]$ to $\bar s,\bar u,\bar d$ respectively. With a spectator it gives the signed cancellation through the two meson spins. The antisymmetric pairing works with a missing top. In the truncated scalar-only block the uncancelled square costs at least $\Vert YF\Vert_{\rm F}^2/4$ for the two up-type rows. A rest block that cancels this square still has to generate translations on the gauge algebra. [YM-gap #21](https://github.com/arivero/ym-gap/issues/21) and [the electric bracket](gauge-probe.md) show that a charge built only from matter and link coordinates misses all the double-commutator strength on a spatial Wilson function. A first-order differential charge needs a canonical electric coefficient on the directions on which the algebra is tested. For a claim on the unconstrained canonical algebra this is an adjoint fermion test. On a constrained physical Hilbert space one must apply the symbol argument only along independent gauge-invariant directions. A gaugino in a supersymmetric parent provides the ordinary completion.

An exact separate $B$ and $L$ resolves the two weights into different current components. For the local chiral products of [PionGap §4](https://github.com/arivero/piongap/blob/187f483bf446d00005f8df71a064ec71d02ecfd0/papers/charged-supercurrents/two-currents.md#4-the-flavour-rule) the vanishing mixed bracket requires disjoint chiral fields. The five-quark lepton sources in [DualSM #22](https://github.com/arivero/dualsm/issues/22) carry ordinary baryon number $-1$. A diagonal $R$ action or additional interactions must be specified before using ordinary lepton poles. A gauge generator alone commutes with the rigid charge. In the [fourth-color parent](fourth-color.md) a separate $R$ action supplies the shift. The [two-parent test from DualSM #20](https://github.com/arivero/dualsm/blob/d17fee3fb0b9daa50982ab98830f0578edeb7a9c/papers/PARENT-RESPONSE.md) distinguishes wall central-charge slopes under the specified matching. It leaves a free metric entry in a lepton pole.

A second supersymmetry would supply another test of the **weight**, not just of the state count. Suppose two broken currents have the ordinary normalized translation matrix $\delta^{IJ}$ on independent matter and gluonic probes and no extra vacuum contact term. Their pole Ward identities give orthogonal Goldstino shifts with the same length $\sqrt2\mathcal F$ by contracting the current-current identity for each complex linear combination. Under the soft hypotheses, summing over the two Goldstino species replaces $Z$ in the edge formula by $Z^{(1)}+Z^{(2)}$. This is a positive sum, with no phase cancellation between distinct species. If only one direction is broken, the unbroken one pairs states without changing the vacuum and needs its own representation test. Partial breaking with extra contact terms requires the actual shift matrix. The two legs of a single charge do not establish its rank.

### Five binding flavors and a heavy top

For the specific electric $SU(3)$ theory the heavy supersymmetric top mass leaves $N_f=5$ and a magnetic $SU(2)$. [Intriligator and Seiberg (5.6),(5.10), §5.5](https://arxiv.org/pdf/hep-th/9509066#page=22) give in the ordered conventions of [DualSM #21](https://github.com/arivero/dualsm/issues/21)

$$
 \Lambda_{e5}^4=m_t\Lambda_{e6}^3,\qquad
 \Lambda_{e5}^4\Lambda_{m5}=\mu^5,\qquad C_5^2=-\Lambda_{e5}^4/\mu^2 .
$$

Each triplet determinant maps to its complementary magnetic pair. The two neutral up-by-down blocks have ranks at most two and contribute twice their ranks to the antisymmetric mass rank. To remove six of ten doublets using just these sources requires $(2,1)$ or $(1,2)$. A lone $uds$ source leaves eight doublets. Ranks $(2,2)$ leave two. For $h_1 B_{uds}+h_2 B_{cbs}+\tilde h\,\widetilde B_{uds}$ the complementary pairs remove $q_c,q_b,q_u,q_d,\tilde q_c,\tilde q_b$. With the six additional active singlet couplings of the proposal, the Pfaffian gives

$$
 \sum_j\eta_j^{-1} W_{\mathcal M_{sj}}W_{Y_j}
   =\frac{\Lambda_{m5} C_5^4 h_1h_2\tilde h}{\mu M_{\ast}}
   =\frac{h_1h_2\tilde h\,m_t\Lambda_{e6}^3}{M_{\ast}}.                \tag{5}
$$

The second equality follows because $C_5^4=\Lambda_{e5}^8/\mu^4$. This eliminates the arbitrary matching scale. The positive energy additionally requires appropriate kinetic control, spectator lifting and exclusion of runaway limits. [DualSM's vacuum analysis](https://github.com/arivero/dualsm/blob/d17fee3fb0b9daa50982ab98830f0578edeb7a9c/papers/MAGNETIC-VACUUM.md) and [its later stability qualifications](https://github.com/arivero/dualsm/blob/d17fee3fb0b9daa50982ab98830f0578edeb7a9c/papers/MAGNETIC-SINGLETS.md#3-the-calculable-regime) matter here. On the fixed-metric branch $V\propto |m_t\Lambda_{e6}^3|$, so $\sqrt{\mathcal F}\propto |m_t|^{1/4}$ at fixed high scale and is independent of $m_t$ at fixed low scale to this order. The top selects a threshold in this route. It does not derive the baryonic texture, the singlet couplings or a physical gluon mass.

There is a useful diagnostic for the electric operator. If all induced sources are matched, differentiate the low energy with respect to the common **electric** logarithmic gauge scale. A nonzero response of $\mathcal F$ rules out assigning a positive edge to that deformation under [the on-shell action principle and single-Goldstino assumptions](ward-edge.md#4-can-a-hard-source-drive-the-order-parameter). Apply the test only after checking for additional massless fields, in particular the flavor Goldstone direction in the magnetic proposal. The gauge kinetic chiral map alone supplies no vector-state map. An independent protected flavor or discrete channel and its electric correlation matrix are still needed. The [two-copy electric construction](exchange-gap.md) shows that the gauge mechanism itself does not require the five-flavor map. Its two-color baryon also illustrates the cost of leaving that map.

## 6. Decision

The strongest causal statements have different hypotheses.

* In the interacting [electric theory](electric-ward.md) the electric energy in Gauss's law generates a gap and an exact divergence. The neutral spinor is left unpaired by that deformation. Completing a full massive supermultiplet removes the implication.
* In [the four-dimensional effective potential](exchange-gap.md) a gauge constraint forces the order parameter and the induced odd mass can be inferred separately from a vacuum curvature. Breaking can open a protected gap. The [heavy-field calculation](induced-odd-mass.md) produces the transmission coupling at one loop and predicts a parametrically small odd mass in its weak regime. The common deformation sensing the order parameter and the source with the positive edge are different. In the coupled vacuum the induced mass also reduces the response to an antisymmetric gauge variation, as quantified there in (15).
* A charge emergent only on the light degrees of freedom can have zero variation of a gluonic probe. It then evades the threshold test but cannot implement the required translations of the independent gauge sector. A four-dimensional gauge current must pass both Ward normalizations before the label “mild breaking” has this meaning.

A decisive QCD result would require the same renormalized current on a gauge insertion and both hadronic steps, an exclusion of lower support in the proposed sector and the independent normalized residues or divergence matrix elements. Neither the ordinary baryon mass nor a glueball pole establishes those conditions.
