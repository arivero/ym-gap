# Can the gluonic gap be the cause of supersymmetry breaking?

**Research note · Fable 5.2 xmax, corrections by GPT-6 Codex and GPT-6.2 Sol · 16 December 2026** · [PDF](gluon-cause.pdf) · [Checks](../controls/gluon_cause.py) · [Local threshold theorem](gluon-threshold.md)

**Revision of 16 December.** The [original version](https://github.com/arivero/ym-gap/blob/5741d78e8af8a072347e1ecb2409ac2c23840adc/notes/gluon-cause.md) is preserved. The follow-up distinguishes the electric coefficient from a vacuum threshold, corrects the interpretation of a compressed commutator and the normalization of the magnetic vacuum energy, and updates the open tests. See [the singlet calculation](flux-splitting.md), [the mass window](crossed-threshold.md) and [the joint expansion](odd-edge.md).

The [threshold theorem](gluon-threshold.md) shows that a gluonic gap constrains a supercharge. Here we ask for the other direction. Can the cost of a gluonic excitation be the source of the breaking term, with its coefficient fixed by the dynamics?

We work in the theory with matter throughout. The answer has four parts.

1. **The theorem is confirmed, and it contains two further statements.** The slab in its support lemma is the flat part of the Jost–Lehmann–Dyson envelope of the excluded region. The envelope (0) is larger and optimal, including for thick cone support by the follow-up. The time kernel is the Bohr–Favard inequality with its sharp constant. Applied to an odd probe the conservation result (11) is the Goldstino theorem. Applied to the divergence of the current it gives an exact conservation law on a low-energy window, equation (3) below.
2. **A breaking term follows from the dynamics.** Take matter with an exact rigid supersymmetry between scalars $\phi$ and spinors $\psi$ in one color representation and couple it to a gauge field that has no fermionic partner. The supercharges stay nilpotent, and

$$
 \boxed{\quad
 \partial_\mu S^\mu_\alpha=-\sqrt2 g 
     \phi^\dagger\sigma^{\mu\nu}F_{\mu\nu}\psi_\alpha,
 \qquad
 H=\tfrac14\sum_\alpha\lbrace Q_\alpha,Q_\alpha^\dagger\rbrace
        +H_{\rm glue}.\quad}
 \tag{A}
$$

The coefficient is the gauge coupling. No soft mass is inserted. The gluon field energy is exactly the part of the Hamiltonian outside the algebra, and the electric half of the divergence is the variation of that energy under the charge. The divergence is the variation of a gaugino contracted with the matter operator a gaugino would couple to. In that form it is a known Ward identity for background vector multiplets, see §2. Its reading for a dynamical field without partner, the algebra and the lattice statements are made here.
3. **On a Hamiltonian lattice the coefficient is the energy of a gluonic excitation.** On links carrying no flux the electric part of the breaking operator equals $M_E$ times the hopping part of the charge, where $M_E$ is the energy of one unit of fundamental flux. Every normalizable state has a strictly positive order parameter once the links are quantum variables. The splitting between the two species is zero for frozen flat links and reaches the hopping scale at large flux energy, equation (23).
4. **The direction of causation is decided as follows.** In (A) gauging without the gauge superpartners explicitly breaks the matter symmetry. The vacuum edge of the divergence limits where the breaking acts. All first-order breaking amplitudes of the charge connect states whose energies add to at least the vacuum threshold $M_d$ of the divergence. Between states below $M_d/2$ the current is conserved, and a spontaneously broken exact supersymmetry would instead make its own anomaly channel gapless. A stable fermion lighter than half a gluonic threshold has zero forward response to that particular centered probe. A partner with a nonzero mass response to its matched derivative obeys $m\ge M_G/2$.

Sections 5 and 6 give mass relations and identify which gluonic threshold is available in QCD with light quarks. At fixed spacing an odd gluonic band survives spinors that transport color while a pair of them costs more than its edge, and Proposition 3 proves that the odd plaquette has weight at the pair cost once the pair is far below the band. For the proposed chain baryon → meson → lepton the window result is a quantitative obstruction. The divergence of the single charge must have vacuum support at or below $m_M+m_\ell$. The crossed pair is one realization. With separate baryon and lepton numbers a purely hadronic breaking term cannot drive the second leg.

All statements about (A) concern a specified class of models with elementary fields. QCD contains no elementary scalar diquark. The pure Yang–Mills gap, the QCD spectrum and a microscopic supercurrent of QCD remain open.

## 1. Independent check of the threshold theorem

We use the notation of [the theorem](gluon-threshold.md): a centered local probe $G$ with $P_{[0,M)}G\Omega=0$, the projections $P_{\le E}$, the response vectors $A(s),D(s)$ of its (9), and $B_G=\sup_s\lVert D(s)\rVert$.

**The support lemma.** Its (4) states that a tempered $u$ supported in the thick cone, with $\widehat u=0$ on $D-|\mathbf k|<w<M$, has $\widehat u=0$ on the slab $2D-M<w<M$. For the exact cone the zero set follows from the [Jost–Lehmann–Dyson representation](https://doi.org/10.1103/PhysRev.110.1460), in the form of [Maharana, (62)–(63)](https://arxiv.org/pdf/1608.06402#page=25). There $\widehat u$ is a superposition of the two sheets

$$
     w=u^0\pm\sqrt{s+|\mathbf k-\mathbf u|^2},\qquad s\ge0,
$$

restricted to hyperboloids that avoid the region where $\widehat u$ vanishes. The upper sheet avoids $D-|\mathbf k|<w<M$ exactly when $u^0+\sqrt s\ge M$. The lower sheet does so exactly when $u^0+|\mathbf u|\le D$, since $\sup_{\mathbf k}\big(|\mathbf k|-\sqrt{s+|\mathbf k-\mathbf u|^2}\big)=|\mathbf u|$. On an admissible lower sheet

$$
   w\le u^0-\sqrt s\le 2u^0-M\le 2D-M .
$$

Upper sheets lie in $w\ge M$. The slab between them is free, and the choice $\mathbf u=0$, $u^0=D$, $\sqrt s=M-D$ touches both edges at $\mathbf k=0$. This reproduces the slab and its optimal endpoints by a route independent of the wave-equation proof in [the charge note](charge.md#1-the-support-calculation). The thick cone needs that proof. We reviewed its steps: the auxiliary wave equation in $(w,\mathbf k,s)$, the Holmgren step on the plane $s=0$, the two diamonds and the passage to the limit of the smoothing.

**The envelope is larger than the slab.** At fixed $\mathbf k$ write $a=D-u^0\ge|\mathbf u|$. An admissible lower sheet obeys

$$
  w\le D-a-\sqrt{(M-D+a)^2+\max(|\mathbf k|-a,0)^2}
   \le D-\sqrt{(M-D)^2+|\mathbf k|^2},
$$

because the middle expression decreases in $a$. For exact cone support the zero set is therefore

$$
      D-\sqrt{(M-D)^2+|\mathbf k|^2}<w<M .
 \tag{0}
$$

The slab is its flat inscribed part. The Klein–Gordon example in [the endpoint test](charge.md#1-the-support-calculation) has its lower sheet exactly on this boundary, so (0) is optimal at every momentum. Translated to matrix elements, (0) replaces the energy of one of the two states in the selection rule by its invariant mass: the transfer with output energy $e$ vanishes for inputs of mass below $M-e$. For a covariant family the rule becomes a sum of two masses below $M$. This agrees with what analyticity of a form factor in the momentum transfer would give. For compactly smeared words the proof in this repository covers the slab. The [follow-up proof](crossed-threshold.md#1-the-curved-boundary-survives-compact-smearing) now extends (0) to the thick cone. Nothing below uses it. The [calculation](../controls/gluon_cause.py) maximizes over admissible hyperboloids in one and three space dimensions.

**The selection rule.** For $\psi$ in a spectral patch $K$ and the graded commutator $u(x)=\langle\psi,[G(x),A]\Omega\rangle$, the ordering $AG(x)\Omega$ has frequencies $w\ge M$. In the ordering $G(x)A(y)\Omega$ the transfer is $k=p-l$ with $p\in K$ and $l$ in the forward cone, so $k^0+|\mathbf k-\mathbf k_{\ast}|\le p^0+|\mathbf p-\mathbf k_{\ast}|\le D$. These are the premises of the lemma. Its conclusion at all spatial momenta gives (2) and (3) of the theorem. We confirm both, and the conservation result (11), the closure result (12) and the Euclidean form (A) there.

**The time kernel.** Equation (13) of the theorem is the Bohr–Favard inequality, see [Hörmander, (1)](https://doi.org/10.7146/math.scand.a-10392): a bounded function whose spectrum avoids $(-\delta,\delta)$ satisfies $\lVert a\rVert_\infty\le\frac{\pi}{2\delta}\lVert a'\rVert_\infty$, with equality for the triangle wave. The constant $2/\pi$ in (14) is therefore optimal for the stated hypotheses. The radial integral behind (4C) was recomputed and agrees.

**A two-level reading of (14).** Let a boson of energy $M$ be mapped by the charge onto a spinor direction $f_2$ that mixes with a lighter direction $f_1$. The spinor Hamiltonian on these two directions has diagonal entries $m,M$ and off-diagonal entry $\epsilon$. With lower eigenvalue $m_-$ and mixing angle $\vartheta$,

$$
   \frac{B_G}{(M-m_-)\lVert P_{\le m_-}V\rVert}=\frac1{\cos\vartheta}\ \ge1,
   \qquad
   \frac{B_G}{M\lVert V\rVert}=\frac{\epsilon}{M}
      =\Big(1-\frac{m_-}{M}\Big)\tan\vartheta .
 \tag{1}
$$

The first row of the eigenvector equation gives $(M-m_-)\sin\vartheta=\epsilon\cos\vartheta$. The general bound has $2/\pi$ where this system has $1/\cos\vartheta$. The inequality is therefore within a factor $\pi/2$ of an equality whenever the breaking is mild.

### Two corollaries

**The Goldstino theorem.** Let $F$ be a local odd word with threshold $M_F>0$ and $\delta$ a conserved local odd derivation. The conclusion of (11) is $P_{\le E}(\delta F)\Omega=0$ for every $E<M_F$. At $E=0$ this is the vacuum component. Hence

$$
       \langle\Omega,(\delta F)\Omega\rangle\ne0
       \quad\Longrightarrow\quad M_F=0 .
 \tag{2}
$$

Every odd local operator whose variation has an expectation value has spectral weight down to zero energy. An order parameter and a positive threshold of its odd source are incompatible under exact conservation.

**The window of the divergence.** Let $d=\partial_\mu j^\mu$ be the divergence of an explicitly broken current, compactly smeared, and let $M_d$ be its vacuum threshold. It is a local odd field, so (2) of the theorem applies to it:

$$
   \boxed{\quad P_{\le a} d(x) P_{\le b}=0\qquad(a+b<M_d).\quad}
 \tag{3}
$$

The current is conserved as a form between all states whose energies add to less than $M_d$. For two one-particle states $f,b$ of equal momentum the divergence identity gives $i(E_f-E_b)\langle f|j^0|b\rangle=\langle f|d|b\rangle$. Consequently, for every pair with a nonzero charge transition and different energies,

$$
               M_d\le E_f+E_b .
 \tag{4}
$$

This constrains the compression of the charge below $M_d/2$. Invariance of that space and closure of the algebra require additional hypotheses. The threshold $M_d$ is the infimum of vacuum support in $d$, which can be a continuum without a particle at its edge. For a neutral charge of weight $-1$ under $B-L$ it is the role the proposal assigns to a baryon. Equation (4) is the theorem's selection rule read in the crossed channel.

## 2. A breaking term derived from gauging

### The model class

Take $\mathcal N=1$ chiral multiplets in a representation $R$ of the color group, with complex scalars $\phi$ and left-handed Weyl spinors $\psi_\alpha$, any gauge-invariant superpotential, and canonical kinetic terms. Couple them minimally to a gauge field $A_\mu=A_\mu^AT^A$ with coupling $g$ and the ordinary Yang–Mills action. Add neither a gaugino nor the quartic term that a gauge multiplet would bring. At $g=0$ the matter theory is exactly supersymmetric. This is the reference theory.

Use the metric $(+,-,-,-)$, $D_\mu=\partial_\mu-igA_\mu$, the covariant momentum $P_i=-iD_i$, temporal gauge on physical states and

$$
 [P_i,P_j]=ig \epsilon_{ijk}\mathfrak B_k,\qquad
 [H_{\rm glue},P_i]=-ig \mathfrak E_i,\qquad
 H_{\rm glue}=\tfrac12\int(E^AE^A+B^AB^A),
 \tag{5}
$$

with $\mathfrak E=E^AT^A$, $\mathfrak B=B^AT^A$ in the representation $R$. The canonical brackets are $[\phi,\Pi]=i$ and $\lbrace\psi_\alpha,\psi_\beta^\dagger\rbrace=\delta_{\alpha\beta}$ with $\Pi=(D_0\phi)^\dagger$. We display and verify the massless case. A superpotential adds its usual terms to the charge and to $H_m$. Its variation closes with the covariant chain rule alone, so the divergence in (A) is unchanged.

The matter Hamiltonian and the charge are

$$
 \begin{split}
 H_m&=\int\Big[\Pi \Pi^\dagger+(P_i\phi)^\dagger(P_i\phi)
                -\psi^\dagger\sigma^iP_i\psi\Big],\\
 Q_\alpha&=\sqrt2\int\Big[\Pi \psi_\alpha
                -i (P_i\phi)^\dagger\sigma^i\psi_\alpha\Big].
 \end{split}
 \tag{6}
$$

Color indices are contracted between the row $\phi^\dagger$ or $\Pi$ and the column $\psi$. Pauli matrices act on the spinor index, and in $\sigma^i\psi_\alpha$ the free index $\alpha$ is the row index of the matrix. The charge is a gauge singlet. Its second term contains the gauge potential.

### Result

**Proposition 1.** For every gauge field,

$$
 \begin{aligned}
 \lbrace Q_\alpha,Q_\beta\rbrace&=0,\\
 \lbrace Q_\alpha,Q_\beta^\dagger\rbrace
     &=2\delta_{\alpha\beta}H_m
       -2\sigma^k_{\alpha\beta}\Big(\mathcal P_k
          +g\int\phi^\dagger\mathfrak B_k\phi\Big),\\
 [H_m,Q_\alpha]&=i\sqrt2 g\int\phi^\dagger\sigma\cdot\mathfrak B \psi_\alpha,\\
 [H_{\rm glue},Q_\alpha]&=-\sqrt2 g\int\phi^\dagger\sigma\cdot\mathfrak E \psi_\alpha .
 \end{aligned}
 \tag{7}
$$

Here $\mathcal P_k$ is the kinetic momentum of the matter fields. Taking the trace of the second line and adding the last two,

$$
 H=\tfrac14\sum_\alpha\lbrace Q_\alpha,Q_\alpha^\dagger\rbrace+H_{\rm glue},
 \qquad
 \dot Q_\alpha=i[H,Q_\alpha]
   =-i\sqrt2 g\int\phi^\dagger\sigma\cdot(\mathfrak E-i\mathfrak B)\psi_\alpha .
 \tag{8}
$$

With $\sigma^{\mu\nu}=\tfrac i4(\sigma^\mu\bar\sigma^\nu-\sigma^\nu\bar\sigma^\mu)$ and $F_{0i}=-E_i$ one has $\sigma^{\mu\nu}F_{\mu\nu}=i\sigma\cdot(\mathfrak E-i\mathfrak B)$. This is the local form in (A).

**Proof.** The first line holds because $Q_\alpha$ contains only $\Pi,\phi^\dagger,\psi$ and the commuting potentials. For the second use $\lbrace AB,CD\rbrace=A\lbrace B,C\rbrace D+C[D,A]B$ for bosonic $A,D$ and fermionic $B,C$. The contraction term gives $\Pi\Pi^\dagger+(P_i\phi)^\dagger(P_j\phi)\sigma^i\sigma^j$ and the two mixed products. The antisymmetric part of $\sigma^i\sigma^j$ meets $[P_i,P_j]$ and gives the scalar magnetic term. The commutator term gives the spinor energy and momentum. For the third line, $[H_m,\Pi]=i(P^2\phi)^\dagger$, $[H_m,(P_i\phi)^\dagger]$ replaces $\phi^\dagger$ by $-i\Pi$, and $[H_m,\psi]=\sigma\cdot P\psi$. The two terms with $\Pi$ cancel for the relative sign in (6). The remainder is

$$
  i\sqrt2\int\phi^\dagger\big[P^2-(\sigma\cdot P)^2\big]\psi,
  \qquad(\sigma\cdot P)^2=P^2-g \sigma\cdot\mathfrak B .
$$

The last line of (7) follows from the second relation in (5). $\square$

The [calculation](../controls/gluon_cause.py) tests the four lines of (7) as operator identities on a Fock space with noncommuting Hermitian matrices in place of $P_i$. It implements the definitions (6) and does not use the right sides.

### What the proposition says

* **The breaking operator is fixed.** It is linear in the field strength, with the gauge coupling as coefficient. For spinors this is the Pauli term: a particle of spin one half has a color magnetic moment and its scalar partner has none. In the heavy limit the same operator is the $1/m$ chromomagnetic term that breaks the [superflavor symmetry of Georgi and Wise](https://doi.org/10.1016/0370-2693(90)90851-V), as stated in [Grozin, §3.1](https://arxiv.org/pdf/2001.00434#page=17). Equation (7) gives it as the divergence of a relativistic current, together with the anticommutator.
* **The gluon energy is outside the algebra.** The trace of the anticommutator reproduces the covariant matter energy exactly. The difference $H-\tfrac14\sum\lbrace Q,Q^\dagger\rbrace$ is the positive operator $H_{\rm glue}$.
* **The electric half of the breaking is a variation.** The charge acts on the electric field through the potential in (6), $[Q_\alpha,E^A_k]=\sqrt2 g \phi^\dagger T^A\sigma^k\psi_\alpha$. Hence $[H_{\rm glue},Q]=-\tfrac12[Q,\int E^2]$. The response vector $V$ of the [divergence bound](gluon-threshold.md#4-a-quantitative-test-of-local-charge-breaking) for the probe $G=\tfrac12E^AE^A$ is the electric part of the divergence applied to the vacuum. The composite octet spinor $\phi^\dagger T^A\psi$ stands where a gaugino would.
* **A second supersymmetry adds a central charge.** For Dirac matter with mass $m$ the fields form hypermultiplets. The two matter charges have opposite weights and close on $2\epsilon_{\alpha\beta}mN$ with $N$ the conserved matter number. This is the shortened algebra found in [the composite block](composite-charge.md#could-there-be-a-second-supersymmetry). Both charges have a divergence of the form (A). The central charge is exactly conserved while the energy relation fails by $H_{\rm glue}$.

**Known and new.** The divergence in (A) is known in an equivalent form. In a supersymmetric gauge theory the matter Lagrangian comes with the gaugino coupling $-\sqrt2 g(\phi^\dagger T^A\psi)\lambda^A$ and its conjugate, and the action is invariant when the gaugino varies by the field strength and the auxiliary field, [Martin, (3.3.7) and (3.4.9)](https://arxiv.org/abs/hep-ph/9709356). At $\lambda=D=0$ the variations of $A_\mu$ and $D$ vanish, since they are linear in $\lambda$. The matter action alone then varies by minus the gaugino variation times $\partial\mathcal L/\partial\lambda$, which is (A) in one line. [Bzowski, Festuccia and Procházka, (2.11)](https://arxiv.org/abs/2011.09978) write the corresponding Ward identity for an abelian background vector multiplet. The divergence of the supercurrent contains the field strength contracted with the operator sourced by the gaugino, and by their (5.5) that operator is $(i/\sqrt2)\phi^*\psi$ for a chiral multiplet. The coupling of a gaugino to the fermion of a current multiplet is [Meade, Seiberg and Shih, (3.1)](https://arxiv.org/abs/0801.3278). [Closset, Dumitrescu, Festuccia and Komargodski, §1.2](https://arxiv.org/abs/1309.5876) state the condition for a supersymmetric background as the vanishing of the gaugino variation. [Almuhairi and Polchinski, (2.1)–(2.5)](https://arxiv.org/abs/1108.1213) give the levels of a chiral multiplet of charge $q$ in a background magnetic field $B$ with auxiliary field $D$: mass squared $(2n+1)|q|B+qD/2$ for the scalar and $2n|q|B$ for the spinor, aligned at $D=\pm2B$ and displaced by $|q|B$ at $D=0$. The displacement is the scalar magnetic term in the second line of (7). For one of the two components of the charge an auxiliary field of that size cancels it.

For heavy colored particles the breaking of the scalar–spinor symmetry by the magnetic term alone is explicit in [Fleming and Mehen, (1)](https://arxiv.org/pdf/hep-ph/0509313#page=2). [Catto and Gürsey](https://doi.org/10.1007/BF02902548) and [Lichtenberg](https://arxiv.org/pdf/hep-ph/9912280#page=2) attribute the breaking of the quark–diquark symmetry to differences of mass, size and spin. [Komargodski and Seiberg, (5.43)–(5.46)](https://arxiv.org/pdf/0907.2441#page=28) remove a gaugino by a constraint and obtain a Goldstino coupled to the same operator.

The deductions made here are the following. The gauge field is dynamical and has no partner, and (A) is read as the breaking term of the matter symmetry with the gauge coupling as its coefficient. The algebra (7) holds with nilpotent charges for every gauge field, and the trace identity (8) places the field energy outside it. The lattice statements (9)–(11) and (22)–(23) give the electric coefficient and the splitting. A second literature search, through the background-multiplet papers above, the supersymmetric quantum mechanics of the Pauli operator, lattice formulations with exact supercharges and the hadronic supersymmetry literature, found the second line of (7), the identity (8) and the lattice statements in none of them. The nearest lattice relative is [Berenstein and Catterall, §III.C](https://arxiv.org/abs/2509.08885): a Hamiltonian lattice theory with exact supercharges in background unitary links, with the remark that the construction generates no kinetic term for the gauge fields. There the commutators of the bosons are twisted by the links and the charges stay conserved in a background flux. The statements (9)–(11) concern the canonical charge with dynamical links and an electric term. Lattice Ward-identity papers for supersymmetric QCD, the older Hamiltonian lattice papers and the textbooks of Wess and Bagger and of Weinberg were not accessible and remain unchecked.

**Hadronic reading.** Let $R=\bar{\mathbf 3}$, let $\phi$ carry the flavor of a scalar $[ud]$ pair and let $\psi$ annihilate an $\bar s$. Then $Q^\dagger$ implements $[ud]\to\bar s$ and is neutral with $B-L$ weight $-1$. Flavor $SU(3)$ acts on both fields as $\bar{\mathbf 3}$, so the three maps $[ud]\to\bar s$, $[ds]\to\bar u$, $[su]\to\bar d$ are components of one flavor-singlet charge. The divergence in (A) is a local hybrid operator: a color-octet $uds$ source contracted with the field strength. This dictionary describes an effective theory with a diquark field. In QCD the three-quark current has dimension $9/2$ and no such conservation law.

**What quantum corrections add.** The gauge field renormalizes the scalar mass and generates the quartic term. Without a gaugino neither cancels. In a cutoff theory the divergence acquires $\delta m^2 \phi^\dagger\psi$ with $\delta m^2$ of order $g^2$ times the square of the cutoff. For an elementary scalar this is the usual tuning problem. For a composite scalar the cutoff is the compositeness scale. A separate matching condition fixes its coefficient. Dominance for light diquarks does not follow from the cutoff scale. See [the shell integral and the operator ambiguity](flux-splitting.md#5-which-coefficient-can-a-composite-have).

## 3. The lattice form and the electric coefficient

All of Proposition 1 uses only that the $P_i$ are Hermitian, depend on commuting link variables, and that the electric term acts on them. It therefore holds at fixed spatial cutoff. Take the [Kogut–Susskind Hamiltonian](https://doi.org/10.1103/PhysRevD.11.395)

$$
 H=\frac{\kappa}{2}\sum_\ell E_\ell^AE_\ell^A+H_B(U)+H_m(U),\qquad
 (P_i\phi)(x)=\frac{1}{2i}\big[U_{x,i}\phi(x+\hat\imath)
              -U_{x-\hat\imath,i}^\dagger\phi(x-\hat\imath)\big]
$$

in lattice units, with left generators $[E^A_\ell,U_\ell]=-T^AU_\ell$ and $H_m,Q_\alpha$ as in (6). Define $g\mathfrak B_k$ by the first relation in (5). It is a local covariant combination of two-link loops.

**Proposition 2.** (a) The first three lines of (7) hold as written, and $H=\tfrac14\sum_\alpha\lbrace Q_\alpha,Q_\alpha^\dagger\rbrace+\tfrac\kappa2\sum E^2+H_B$.

(b) Write $Q_\alpha=Q^0_\alpha+\sum_\ell Q^1_{\alpha,\ell}$ with the site term and the terms containing the link $\ell$. For the fundamental representation and its conjugate $[E^AE^A,U]=C_FU-2T^AU E^A$, so on every vector annihilated by the $E^A_\ell$,

$$
 \boxed{\quad
 \Big[\frac\kappa2\sum E^2,\ Q^1_{\alpha,\ell}\Big]\Psi
      =M_E Q^1_{\alpha,\ell}\Psi,\qquad
        M_E=\frac{\kappa C_F}{2}.\quad}
 \tag{9}
$$

$M_E$ is the energy of one unit of fundamental electric flux on a link.

(c) For fixed links the ground energy of $H_m(U)$ is

$$
  E_m^0(U)=\operatorname{Tr}\sqrt{P^2}-\tfrac12\operatorname{Tr}|\sigma\cdot P|\ \ge0,
 \tag{10}
$$

with equality exactly when all $\mathfrak B_k(U)=0$. Consequently every normalizable $\Psi$ in the Hilbert space with Haar-distributed links has

$$
 \tfrac14\sum_\alpha\big(\lVert Q_\alpha\Psi\rVert^2
       +\lVert Q_\alpha^\dagger\Psi\rVert^2\big)
     =\langle\Psi,H_m\Psi\rangle
     \ge\int\rho_\Psi(U) E^0_m(U) dU>0 .
 \tag{11}
$$

**Proof.** (a) is the same algebra. For (b), $E^A$ is a derivation with $E^AU=-T^AU$, so $E^AE^A(Uf)=C_FUf-2T^AU E^Af+U E^AE^Af$. The conjugate link uses the right generators and the same Casimir. For (c) the scalar frequencies are the eigenvalues of $\sqrt{P^2}$, one zero-point unit per complex mode. The spinor sea contributes $-\tfrac12\operatorname{Tr}|\sigma\cdot P|$ because $\sigma\cdot P$ is traceless. Averaging over the spin rotations is a unital positive map that sends $(\sigma\cdot P)^2=P^2-g\sigma\cdot\mathfrak B$ to $P^2$. The square root is strictly operator concave, which gives (10) and its equality case. The configurations with all $\mathfrak B_k=0$ form a proper analytic subset of the links, a Haar null set, and the link marginal $\rho_\Psi$ of a normalizable state is absolutely continuous. $\square$

Equation (9) is the lattice form of the statement that prompted this investigation. The hopping part of the charge moves a color charge across a link and must create a unit of flux. On zero-flux inputs the commutator with the electric part is that hopping operator times the electric excitation energy. With frozen flat links, $\kappa=0$, the electric term is absent, $\mathfrak B=0$ and the charge is exactly conserved. Turning on the electric term makes the links dynamical, gives flux a positive energy and produces the breaking term with that energy as its coefficient. At strong coupling the lowest gluonic excitation of the pure gauge sector is a plaquette of flux with energy $4M_E$ at leading order. The ratio of the breaking coefficient to that excitation energy is then the pure number $1/4$.

Equation (11) tests whether all charge components and their adjoints kill the state. The answer is negative under its Haar and geometry hypotheses. With explicit breaking this test does not diagnose a broken exact symmetry. The one-loop matter contribution to the gauge beta function is a separate calculation. Each continuum Weyl fermion and complex scalar in the same representation together lower $b_0$ by $T(R)$. A bound on the sign of a cutoff ground energy alone would not prove the running of a physical threshold.

## 4. Three mechanisms and the direction of causation

The three possibilities differ at the level of operators. Let $G$ be a gluonic probe with vacuum threshold $M_G$.

| Mechanism | Operator statement | What a gluonic threshold does |
|---|---|---|
| Explicit, by matching to a gauge sector without partner | $d=\partial_\mu S^\mu\ne0$ as an operator, given by (A) | The divergence bound (14) of the theorem holds with $d$ known. The window (3) is exact. |
| Spontaneous | $d=0$ and $\langle\delta F\rangle\ne0$ for some odd $F$ | By (2) every such $F$ is gapless. The comparison $M_{\delta G}\ge M_G$ and the closure equality still hold. |
| Emergent, without extension to glue | A conserved odd $Q$ that commutes with the gluonic algebra | $\lbrace Q,Q^\dagger\rbrace$ commutes with every gluonic operator. It can equal a number operator or a central charge. It cannot generate time translations of glue. |

**The emergent case has an exact example.** Give scalars and spinors the same spin-independent one-body operator $h(U)$ on a lattice, $H_m=a^\dagger h(U)a+c^\dagger h(U)c$. Then $Q=\sum_xc_x^\dagger a_x$ contains no link. It commutes with $H_m$, with the electric and magnetic terms and with Gauss's law, for any coupling and any gluonic spectrum. Its bracket is $\lbrace Q,Q^\dagger\rbrace=N$. This is the superflavor symmetry at finite cutoff. A fully gapped, confining gauge sector is compatible with it. A Pauli term $-\lambda \sigma\cdot\mathfrak B$ on the spinor alone breaks it with $[H,Q]=-\lambda\sum_xc_x^\dagger\sigma\cdot\mathfrak B_xa_x$.

**The control.** A supersymmetric gauge theory in a gapped vacuum has a gaugino. The first superpartners of a gluonic probe include the gluino–gluon spinor, and the closure equality (12) of the theorem places the lowest of them exactly at $M_G$. Nothing breaks. The massive vector multiplet of [the theorem's §6](gluon-threshold.md#6-a-current-for-which-the-vector-gap-is-the-breaking-parameter) at equal masses is the free version.

**The additional condition.** In the class (A) the gluon has no elementary partner. The charge still acts on a gauge-invariant gluonic probe. For $G=\tfrac12E^AE^A$ the variation is the electric hybrid spinor $\sqrt2 g \phi^\dagger\sigma\cdot\mathfrak E \psi$, which is also the electric half of the divergence. The threshold theorem forces a mismatch if this spinor channel has weight below the gluonic edge,

$$
              m_B<M_G ,
 \tag{12}
$$

where $m_B$ is the lightest state with the quantum numbers of the charge and nonzero residue in the hybrid operator. We call (12) a partner deficit. It is the physical condition absent in the control. In the control the corresponding spinor is the gluino–gluon state and it sits at $M_G$.

**Does the gap force a nonzero breaking parameter?** In the class (A) the divergence is nonzero as an operator for every $g\ne0$, with or without a gap. Its electric coefficient on the lattice is the flux energy by (9). Under (12) the theorem then gives a lower bound on the measured response of the divergence, $B_G\ge\frac2\pi(M_G-E)\lVert P_{\le E}V\rVert$, in which $V$ is the hybrid operator on the vacuum. Under exact conservation, (2) excludes the spontaneous alternative for a gapped odd source.

**Does the breaking generate or stabilize the gap?** The perturbative screening contribution lowers the one-loop scale at fixed weak ultraviolet gauge coupling. We found no self-consistency equation that determines $M_G$ from the breaking. The relations that do close are the mass identities of §5.

**Why the breaking is seen at the scale of the lightest baryon of the charge.** By (3) the charge is exactly conserved between states whose energies add to less than $M_d$, and $M_d$ equals $m_B$ if that pole is visible and no lighter continuum contributes. All its nonconservation involves energies summing to at least $m_B$. In a theory where the divergence is the hybrid operator of (A), this is the precise sense in which the breaking scale is a baryon mass.

**An obstruction for the second leg.** The proposed charge takes a meson to a lepton of different mass. By (4) its divergence then has vacuum weight at or below $m_M+m_\ell$. In the neutral channel of weight $-1$ this weight is a state with lepton number, a meson–lepton pair or a neutral lepton. For the lightest candidates

$$
  m_{\pi^\pm}+m_\mu=245.23\ {\rm MeV},\qquad
  m_{\pi^\pm}+m_e=140.08\ {\rm MeV},\qquad
  \frac{m_\pi-m_\mu}{m_\pi+m_\mu}=0.138 .
$$

A divergence built from quark and gluon fields in a theory with separate baryon number has $M_d$ at least the mass of the lightest antibaryon with the flavor of the charge. It gives zero for every meson-to-lepton transition between nondegenerate states whose energies add to less than that mass. The second leg therefore needs its own term in the divergence, containing the lepton, with the matrix element $i(m_\ell-m_M)\langle\ell|j^0|M\rangle$ fixed by the two masses and the normalization of the charge. The baryon-to-meson leg is compatible with the hybrid operator. This sharpens [the two-leg tests](composite-charge.md#5-how-mild-is-the-breaking-in-this-block): the two legs of one charge are broken by operators with different vacuum channels.

## 5. Mass relations

**The baryon of the charge.** At fixed volume let $\mathcal D_\alpha=i[H,Q_\alpha]$. For every eigenstate $n$ with $E_n>0$,

$$
   E_n\langle n|Q_\alpha|\Omega\rangle=-i\langle n|\mathcal D_\alpha|\Omega\rangle .
 \tag{13}
$$

In local form, with $\langle0|S^\mu|B(p)\rangle=(f_1\gamma^\mu+f_2p^\mu/m_B)u$ and $\langle0|d|B(p)\rangle=d_Bu$, one has $m_B(f_1+f_2)=i d_B$. This is the analogue of the partially conserved axial current: the mass of each state in the channel is the ratio of its residue in the hybrid operator to its residue in the current. Summing (13),

$$
 \langle\Omega,H_m\Omega\rangle
    =\tfrac14\sum_\alpha\sum_n
     \frac{|\langle n|\mathcal D_\alpha|\Omega\rangle|^2
          +|\langle n|\mathcal D_\alpha^\dagger|\Omega\rangle|^2}{E_n^2},
 \qquad
 m_B\le\frac{\lVert[H,Q_\alpha]\Omega\rVert}{\lVert Q_\alpha\Omega\rVert}.
 \tag{14}
$$

The first relation uses (8) and identifies the order parameter (11) with the inverse second moment of the spectral measure of the breaking operator. The second is the variational bound on the cyclic space of $Q_\alpha\Omega$, with equality when one state saturates the channel. With Euclidean smearing it reads $m_B^2\le C_Q''(s)/C_Q(s)$ for $C_Q(s)=\langle Q\Omega,e^{-sH}Q\Omega\rangle$ at every $s$, and the right side decreases to $m_B^2$. In this class the physical baryon mass measures the breaking of the composite charge: it is the rate at which the charge fails to commute with the Hamiltonian on the vacuum, per unit of charge norm. No elementary partner mass enters. Both sides of (14) are extensive at a cutoff and need the regulator of §2 in the continuum.

**A gluonically inert partner or a heavy one.** By [the mass-response result (6)](gluon-threshold.md#3-which-masses-can-have-a-gluonic-contribution), a stable particle of mass $m<M_G/2$ has zero forward matrix elements of $G$. For a partner created by the variation of $G$ there are two cases.

$$
 \begin{array}{ll}
  m\ge M_G/2: & \text{the mass can respond to glue (baryon-like)},\\
  m<M_G/2: & \text{all forward matrix elements of }G\text{ vanish (lepton-like)} .
 \end{array}
 \tag{15}
$$

A partner with nonzero response to a specified matched gluonic derivative is lighter than its edge by at most a factor two. The ratio $r=E/M$ of [the scaling law (21)](light-spinor.md#8-what-scales-and-what-survives-a-change-of-cutoff) then lies in $[1/2,1)$. A much lighter partner is necessarily inert under every gluonic probe with that threshold. Both kinds of endpoint occur in the proposed chain.

**The centroid rule and the size of the breaking.** The part of the breaking that depends on the orientation of the spin of $\psi$ relative to a spectator is traceless on the spin multiplet formed with that spectator. It drops out of the average $C(P,V)=(P+3V)/4$. With a heavy spectator $X$ the charge relates the baryon $X[q q']$ to the mesons $X\bar q''$, and

$$
   \Delta_{[qq']\bar q''}=m(X[qq'])-C\big(X\bar q''\big)
 \tag{16}
$$

measures the explicit breaking that survives spin averaging: the difference of the two constituent masses including their separate gluonic self-energies. From the [2026 listings](https://pdg.lbl.gov/2026/listings/contents_listings.html):

| Leg | Charm spectator | Bottom spectator |
|---|---:|---:|
| $[ud]\to\bar s$ | $\Lambda_c-C(D_s)=210.2$ | $\Lambda_b-C(B_s)=216.3$ |
| $[ds]\to\bar u$ | $\Xi_c^0-C(D^0)=499.1$ | $\Xi_b^--C(B^-)=483.6$ |
| $[su]\to\bar d$ | $\Xi_c^+-C(D^+)=492.7$ | $\Xi_b^0-C(B^0)=478.2$ |

Values in MeV, recomputed in the [calculation](../controls/gluon_cause.py). The two spectators agree within 6.1 MeV on the first leg and within 16 MeV on the others. The first leg is the mildest, about $0.19 m_\Lambda$. A flavor-singlet charge would make the three rows equal in the limit of flavor symmetry. Their difference, 267 to 289 MeV, is the flavor breaking $(\Xi_Q-\Lambda_Q)+(\bar H_s-\bar H_u)$. Relations of this kind are known from [quark–diquark supersymmetry](https://arxiv.org/abs/hep-ph/9912280) and from [heavy quark–diquark symmetry](https://doi.org/10.1016/0370-2693(90)90035-5). Here they quantify the word mild for the $\overline{uds}$ charge: the spin-averaged breaking is 0.2 to 0.5 GeV, and the spin-dependent part is the vector–pseudoscalar splitting. With a light spectator the same difference is $m_p-C(K)=146$ MeV. The spread measures the corrections in the inverse spectator mass.

## 6. Which gluonic threshold is available?

### With light quarks, multipion channels bound gluonic edges

A local operator made of gluon fields alone is a flavor singlet with zero baryon number. Multipion states must have the permitted spin, parity, flavor and charge conjugation, and a nonzero overlap. For isoscalars $G$-parity equals $C$. An even operator reaches two pions when its spin and parity allow, and four otherwise. An odd operator can reach three when the other quantum numbers permit it. Wherever the overlap is nonzero,

$$
  M_G\le2m_\pi\ \ (0^{++},2^{++}),\qquad
  M_G\le3m_\pi\ \ (C=-),\qquad M_G\le4m_\pi\ \ (0^{-+}).
 \tag{17}
$$

The scalar case has the explicit chiral density quoted in [the color model, §1](gluon-trigger.md#1-what-must-cost-positive-energy). In the chiral limit the edges in (17) vanish when the stated continua have weight arbitrarily close to zero. Soft-pion zeros reduce the weight near the edge and leave the edge in place.

The theorem gives the same conclusion without a model of the pair amplitude. The gluonic stress tensor $T_g^{\mu\nu}$ has a nonzero forward matrix element in the pion, its gluon momentum fraction. A [lattice determination](https://arxiv.org/abs/2109.10692) at the physical pion mass gives $0.52(11)$ at 2 GeV. By the selection rule (2) of the theorem,

$$
       \langle\pi|T_g^{\mu\nu}|\pi\rangle\ne0
       \quad\Longrightarrow\quad M_{T_g}\le2m_\pi .
 \tag{18}
$$

A glueball pole near 1.7 GeV is a feature of the weight. A two-pion upper bound gives equality only after all lower support is excluded.

**Leptons and the half-threshold rule.** With (17), the lepton-like case of (15) for even gluonic probes is $m<m_\pi$. The electron and the muon satisfy it and the tau does not. For a composite lepton built from quark words this is a strong requirement. If its momentum is carried by quarks and gluons, the gluonic and quark stress operators have nonzero forward matrix elements in it, and their vacuum edges are at most $2m_\ell$. A hard gluonic threshold of hadronic size and a light lepton carrying glue exclude each other. This holds in the tuned theory under the hypotheses of the theorem. It stands beside [the positive-mass exclusion (18)](lepton-frame.md#4-a-spectral-test-that-can-reject-the-lepton-interpretation) and [the mixing example (7)](gluon-threshold.md#3-which-masses-can-have-a-gluonic-contribution).

### What protects an edge

An exact symmetry protects a gluonic edge when it acts on the probe and leaves every lighter state invariant. The examples in this repository are of that kind. In [the Wilson sea of the light-spinor note](light-spinor.md#7-a-test-including-virtual-pairs) the spinor action is invariant under conjugation of each dressed link separately. Color transport by the spinor removes that symmetry. Global charge conjugation remains, and the odd sector then contains matter in odd configurations. The edge depends on the full coupled spectral measure.

**Transport that sees the color orientation.** We take up the open step of that note in the setting of [the fixed-spacing theorem](framed-gluons.md#2-a-massless-matter-experiment-at-fixed-spacing), which already contains fundamental Wilson fermions hopping with the links. Its row estimate (6) charges a closed hopping loop of length $j$ the factor $e^{tj}$. Two improvements are available within the same proof.

* Two links on a closed loop of length $j$ are at graph distance at most $j/2$.
* With Wilson parameter one a path that backtracks has zero spin trace, and the lattice is bipartite, so the first link-dependent loops have $j=4$.

With $r_f=16\kappa_f$ and $y_f=r_fe^{t/2}$ the weighted row sum becomes

$$
 q_t\le27\tau e^t+\sum_f\frac{9y_f^4}{(1-y_f)^2},
 \tag{19}
$$

using $\sum_{j\ge4}(j-1)y^j\le3y^4/(1-y)^2$. The one-link oscillation from the determinants is at most $6r_f^4/(1-r_f)$ per flavor. At $t=\theta=\log(1/(32\tau))$ the first term is $27/32$. For one flavor the three requirements $q_\theta<0.85$, $q_0<28\tau$ and oscillation at most $3\tau$ hold when

$$
     y_f\le0.145,\qquad\text{that is}\qquad \kappa_f\le0.051\sqrt\tau ,
 \tag{20}
$$

throughout the range $0<\tau\le10^{-6}$ of that theorem. Under (20) the first line of that theorem's (5) holds unchanged: the odd plaquette and the framed vector probes have no weight below $\theta$. The original condition was $\kappa_f\le\tau/48$. The single-line rate $\alpha_f=\log(1/(2\kappa_f)-3)$ of [the occupied-band estimate](lepton-frame.md#4a-a-nonzero-breaking-bound-on-an-interacting-gauge-law) can now be as low as $\tfrac12\log(1/\tau)+2.28$. At $\tau=10^{-6}$ this gives

$$
      \alpha_f>9.18,\qquad \theta>10.34,\qquad 2\alpha_f>\theta .
$$

A color-transporting spinor line may thus lie below the odd gluonic band, provided the pair stays above it. The [independent count](odd-edge.md#1-positivity-conventions-and-the-earlier-window) confirms these sufficient bounds.

### Weight at the pair cost

The factor two is the limit, and this can be proved beyond the leading order of the hopping expansion. Let $G(n)$ be the correlation of $B$ at one spatial position and time separation $n$, and put $E_B=\inf\operatorname{supp}\sigma_B$. Since $G(n)=\int e^{-nE}d\sigma_B(E)$ with a positive measure, $G(n+1)\le e^{-E_B}G(n)$ and

$$
   E_B\le\log\frac{G(n)}{G(n+1)}\qquad(n\ge0).
 \tag{20a}
$$

Two correlations at fixed finite separation bound the edge from above. An estimate at large times is unnecessary, and a convergent expansion at fixed separation suffices.

**Proposition 3.** Take the weight (4) of [the fixed-spacing theorem](framed-gluons.md#2-a-massless-matter-experiment-at-fixed-spacing) with one Wilson flavor of hopping parameter $\kappa$, without the restriction $48\kappa\le\tau$ made there. There are $\kappa_1>0$ and $C_0<\infty$ such that for $0<\kappa\le\kappa_1$ and $0<\tau\le\kappa^{12}/20$,

$$
  E_B\le2\log\frac1{2\kappa}+C_0\kappa^2+\frac{3\tau}{\kappa^{12}} .
 \tag{20b}
$$

In this range $\theta\ge12\log(1/\kappa)-0.5$. The odd plaquette has weight far below $\theta$, at the cost of a static spinor pair.

**Proof.** *Conditioning.* At fixed scalar field the weight is invariant under complex conjugation of all dressed links, and $B$ is odd. Its conditional mean vanishes for every scalar configuration, as in that proof. Hence $G(n)$ is the scalar average of the conditional expectations of $B_0B_n$.

*Comparison with zero plaquette and frame couplings.* Let $\langle\cdot\rangle^0$ be the law of independent Haar links weighted by the determinant alone, on the same periodic box, and $G^0(n)$ its correlation. At fixed scalar the conditional density of one link given the others is that of $\langle\cdot\rangle^0$ tilted by a function of oscillation at most $18\tau+4\tau$, the plaquette and frame terms counted in that proof. The two conditional laws differ by at most $5.5\tau$ in total variation. For $r=16\kappa\le0.16$ the row sum (19) of $\langle\cdot\rangle^0$ at $t=0$ is below $0.01$. Dobrushin's comparison theorem, in the form of [Rebeschini and van Handel, Corollary 2.6](https://arxiv.org/pdf/1308.4117#page=8) with the total variation distance, bounds the difference of the two expectations of a function by the sum over links of its oscillation in that link, times $5.5\tau/(1-0.01)$. Only one of the two laws needs a small row sum. The values of $B$ lie between $\pm\sqrt3/2$, so $B_0B_n$ has oscillation at most $3/2$ in each of its eight links, and

$$
     |G(n)-G^0(n)|\le70\tau
$$

uniformly in the box, the scalar field and its regulator.

*Expansion at zero plaquette and frame couplings.* On a finite box $G^0(n)$ is a ratio of two polynomials in $\kappa$. It is even, because closed paths on an even periodic lattice have even length. For complex $\kappa$ write $\log\det(1-\kappa H_{\rm hop})=\sum_X\Phi_X$, where $X$ runs over sets of links and $\Phi_X$ collects the closed paths whose set of links is $X$. With $r=16|\kappa|$ the count used for (6) gives $\sum_{X\ni e}\lVert\Phi_X\rVert e^{2|X|}\le\sum_{j\ge4}3(re^2)^j$ for every link $e$. Expand the product of the factors $1+\zeta_X$, $\zeta_X=e^{\Phi_X}-1$. A polymer $\gamma$ is a family of sets connected through shared links. Its weight is the Haar integral of the product of its $\zeta_X$, and polymers with disjoint supports factorize. Removing a set through $e$ from a polymer leaves families attached to its links, and by induction on the size the sum of $|w(\gamma)|e^{|{\rm supp} \gamma|}$ over polymers through $e$ is at most $\sum_{X\ni e}(e^{\lVert\Phi_X\rVert}-1)e^{2|X|}$, which is below $0.6$ for $|\kappa|\le1/250$. This is the criterion of Kotecký and Preiss in the form of [Friedli and Velenik, Theorem 5.4](https://www.unige.ch/math/folks/velenik/smbook/Cluster_Expansion.pdf#page=6), for complex weights and with $a(\gamma)$ the number of links of the support. It holds uniformly in the box. Now insert the factor $1+\lambda B_0B_n$ as one more set, of eight links and modulus at most $|\lambda|$. For $|\lambda|\le e^{-16}$ use the even walk lengths in the previous majorant. With $x=re^2<0.474$, its ordinary interaction part is bounded by $e^{3r^4/(1-r)}3x^4/(1-x^2)<0.20$. The additional source costs at most $3|\lambda|e^{16}/4$ since $|B|\le\sqrt3/2$. Thus the criterion still holds. The logarithm of the partition function is analytic in $\kappa$ and $\lambda$ by [Theorem 5.8 there](https://www.unige.ch/math/folks/velenik/smbook/Cluster_Expansion.pdf#page=10), its derivative at $\lambda=0$ is $G^0(n)$, and by (5.11) there the clusters containing the source sum to at most $0.75$. Cauchy's estimate in $\lambda$ gives $\kappa_0=1/250$ and $M=e^{16}$, independent of the box, such that $G^0(n)$ is analytic and bounded by $M$ for $|\kappa|<\kappa_0$. [Ueltschi, Theorems 1 and 2](https://arxiv.org/abs/math-ph/0304003) treat correlation functions of polymer systems with complex weights directly. Its Taylor coefficients obey $|a_j|\le M\kappa_0^{-j}$.

*The leading coefficient.* Take all sides larger than $2n+10$ and expand the determinant. Each term is $B_0B_n$ times a product of traces along closed paths, integrated over independent Haar links. A link gives zero unless it carries a neutral combination, so every link of the two plaquettes $p_0$ and $p_n$ is traversed, at a cost of at least eight steps. Group the paths into families connected through shared links. If the family attached to $p_0$ contains no link of $p_n$ the integral factorizes. Reversing every path of that family keeps the spin traces and conjugates the color traces. Conjugating the links restores them and changes the sign of $B_0$, so these terms cancel in pairs. A connected family crosses each of the $n$ time layers between the plaquettes, and a closed path that does not wind crosses a layer an even number of times. The order is at least $8+2n$. At that order every plaquette link is used once and each layer is crossed once up and once down. With two different vertical lines each temporal link is used once and the integral vanishes. A path that reverses on a link has the factor $(1-\gamma_\mu)(1+\gamma_\mu)=0$. The surviving terms are single loops: around $p_0$ from one of its four corners with orientation $s_0=\pm1$, up the vertical line at that corner, around $p_n$ with orientation $s_n$, and down.

Let $W_s$ be the product of the four hopping factors around the plaquette. At the first corner $W_s=-2+2s(\gamma_1-\gamma_2)+2s\gamma_1\gamma_2$. The factors $(1\mp\gamma_0)^n$ of the two lines keep the part linear in the spatial matrices, and

$$
  \operatorname{tr}\big[W_{s_0}(1-\gamma_0)^nW_{s_n}(1+\gamma_0)^n\big]
       =16\cdot4^n s_0s_n
$$

at each corner. Integrating the vertical links leaves one third of the product of the two plaquette traces. From $\langle|\operatorname{tr}V|^2\rangle=1$ and $\langle(\operatorname{tr}V)^2\rangle=0$ the mean of $B$ times the trace with orientation $s$ is $i s/6$. A loop enters the determinant with a minus sign. The sum over four corners and four pairs of orientations is

$$
   a_j=0\quad(j<8+2n),\qquad
   a_{8+2n}=c_n=\frac{64}{27}4^n>0 .
 \tag{20c}
$$

*Conclusion.* For $\kappa\le\kappa_0/\sqrt2$ the rest of the even series is at most $2M(\kappa/\kappa_0)^{10+2n}$. With $b_n=2M/(c_n\kappa_0^{10+2n})$ and the comparison,

$$
   G(1)\le c_1\kappa^{10}(1+b_1\kappa^2)+70\tau,\qquad
   G(2)\ge c_2\kappa^{12}(1-b_2\kappa^2)-70\tau .
$$

Here $c_1=256/27$ and $c_2=1024/27$. For $\tau\le\kappa^{12}/20$ the last terms are at most $\kappa^2$ and $2\tau\kappa^{-12}\le0.1$ times the leading ones. Choose $\kappa_1\le\min(\kappa_0/\sqrt2,0.01)$ with $b_2\kappa_1^2\le0.1$. Then (20a) at $n=1$ gives (20b) with $C_0=b_1+1+1.25b_2$. $\square$

The step (20a) at $n=1$ uses positivity of the transfer operator itself, verified in [Lüscher, Proposition 1](https://bib-pubdb1.desy.de/record/396349/files/7611148.pdf#page=7) with $6\kappa<1$. If using only even separations, two and four give the same leading rate with an error $O(\kappa^2+\tau/\kappa^{16})$ for sufficiently small $\tau/\kappa^{16}$. This corrects the power in the earlier fallback.

The constants are explicit and far from optimal. The values of $\kappa_0$ and $M$ above put $\kappa_1$ near $10^{-20}$, because the convergence radius counts sixteen per step where the leading term has two. The proposition is a statement about the asymptotic range. What it settles is the sign and the persistence of the pair term beyond the leading order.

**The lower side.** For $\tau\le20\kappa^2$ and $r\le0.16$ take $y_f=0.4$ in (19), that is $t=2\log(1/(40\kappa))$. Then $q_t\le27\tau/(1600\kappa^2)+0.64<1$, and the path estimate of the fixed-spacing proof gives decay of the conditional correlations at rate $t$. Together with (20b),

$$
   2\log\frac1{40\kappa}\le E_B\le
   2\log\frac1{2\kappa}+C_0\kappa^2+\frac{3\tau}{\kappa^{12}} .
 \tag{20d}
$$

The left inequality holds for all $\tau\le20\kappa^2$ and rests on (19). The right one holds in the range of Proposition 3. There the edge of the odd plaquette equals $2\log(1/\kappa)$ up to an additive constant of order one, uniformly in this range. Independence at finite coupling does not follow.

**Reading.**

* **The pair.** The leading term is one closed spinor line. It creates a pair at a corner of the plaquette in a spin one state polarized in the plane, odd under charge conjugation. For a second plaquette displaced by $y$ in its plane the same computation gives $c_n$ times $1$, $0$ and $-1/4$ at zero, edge and diagonal displacement, with Fourier sum $c_n(1-\cos k_1\cos k_2)$. It vanishes at zero momentum, where parity forbids the axial component $B$ from creating a vector pair at rest. The weight at the pair cost is carried by moving pairs.
* **The rate.** The pair rate is the static one, $2\log(1/(2\kappa))$. It exceeds twice the single-line rate $\alpha_f$ by $-2\log(1-6\kappa)$, about $12\kappa$. The rate $\alpha_f$ bounds one line in an arbitrary gauge field. With $\tau$ far below $\kappa^2$ the two lines of a neutral pair move together. For the Wilson action with three flavors at zero plaquette coupling the meson masses are known rigorously. In the normalization of [Faria da Veiga and O'Carroll, (1)](https://arxiv.org/abs/0707.1677) the hopping parameter is $2\kappa$, and the [abstract of the companion paper on mesons](https://doi.org/10.1103/PhysRevD.77.054503) gives the masses $2\log(1/(2\kappa))-6\kappa^2$ up to fourth order, in the sector with an even number of quarks. The bound (20b) agrees with an edge at the bottom of that band. For plaquette coupling far below the hopping parameter the [abstract of the paper on the meson spectrum](https://www.osti.gov/biblio/21100337) states that the mesons are the only spectrum of the even sector below about $4\log(1/(2\kappa))$. No statement was found there or elsewhere that a probe made of links alone has weight on that band. Proposition 3 supplies it.
* **The counterpart of (15).** Under (20) the pair rate exceeds $\theta$ by more than $8$ and the band is protected. In the range of Proposition 3 the pair lies far below $\theta$ and carries weight. These were two sufficient ranges. The lower certificate $\theta$ need not equal the actual edge.
* **Between the two ranges.** The [joint expansion](odd-edge.md) now gives $e^{-E_B}=\max(4\kappa^2,\tau^3/648)(1+o(1))$ as both couplings go to zero. The first mixed term at separation one is $(32/243)\tau\kappa^8$. In the range $\tau\le C\kappa^2$ the additive error in the pair energy is $O_C(\kappa^2)$.

A physical one-spinor state needs a gauge-invariant dressing. In that model the frame-dressed components propagate with an extra factor of order $\tau$ per step at leading order, which places them above the band. The singlet spinor of the light-spinor note and the color-transporting lines above can be present together.

### The channel used by the breaking operator

The divergence in (A) is the field strength contracted with a color-octet matter source. In the limit of static matter its correlation is that of a field strength attached to an adjoint line, the gluelump of [the color model, §1](gluon-trigger.md#1-what-must-cost-positive-energy). The mass of that object contains the linear self-energy of the line. A splitting between two channels of one source is physical. The second-order spin energy of a heavy constituent has this form. With $\Delta_{\rm src}$ the excitation energy of the gluonic field in the sector of the given sources, and a state $\Psi$ in which the first-order term vanishes by rotation symmetry,

$$
  0\le-\delta E^{(2)}\le
     \frac{\lVert\tfrac{g}{2m}\sigma\cdot\mathfrak B \Psi\rVert^2}{\Delta_{\rm src}} .
 \tag{21}
$$

Here a larger gluonic excitation energy gives a smaller breaking. On the lattice the absolute splitting behaves differently, see (23).

For a dual description the object that matches across the duality is the supercurrent multiplet. Section 8 uses it and makes no identification of a magnetic vector with an electric gluon.

## 7. Scaling and mild breaking

**The normalized breaking can be small.** In the two-level system (1) the observable of [the scaling law](light-spinor.md#8-what-scales-and-what-survives-a-change-of-cutoff) is $B_G/(M\lVert V\rVert)=(1-r)\tan\vartheta$ with $r=m_-/M$. Any value is attained at any $r$ in $(0,1)$. A finite gluonic threshold with a lighter partner is compatible with arbitrarily mild breaking. The quantity that must be small is the mixing angle, the fraction of the charge's image that lies below the edge. By (15) the partner is inert for $r<1/2$.

**What the flux cost does to the low spectrum.** On the lattice of §3 let $\Psi_f,\Psi_b$ carry no flux. The site part $Q^0$ commutes with the electric term. The image $Q^1_\ell\Psi_b$ carries one unit of flux on $\ell$ and is orthogonal to $\Psi_f$. The magnetic term is made of open two-link paths and also changes the flux. Hence

$$
   \langle\Psi_f,[H,Q_\alpha]\Psi_b\rangle=0,\qquad
   P_{\rm ff} [H,Q_\alpha] P_{\rm ff}=0 ,
 \tag{22}
$$

with $P_{\rm ff}$ the projection on flux-free vectors. This is a zero-flux compression. It does not bound the energy difference between eigenstates of the full Hamiltonian. In particular it cannot serve as a lattice proof of (3).

The two species are still split. Restore the hopping scale $t$ in $P_i$, so that $P_i=\tfrac{t}{2i}(U_iT_i-T_i^\dagger U_i^\dagger)$ with the shifts $T_i$. Since $(U_iT_i)(T_i^\dagger U_i^\dagger)=1$,

$$
  P^2=\frac{3t^2}{2}-\frac{t^2}{4}\sum_i\big[(U_iT_i)^2+(T_i^\dagger U_i^\dagger)^2\big],
  \qquad
  \boxed{\quad P_{\rm ff} H_m P_{\rm ff}
      =\Pi \Pi^\dagger+\frac{3t^2}{2}\phi^\dagger\phi .\quad}
 \tag{23}
$$

The return hop of a scalar creates no flux. A scalar quantum in the compressed oscillator Hamiltonian costs $\omega_0=\sqrt{3/2} t$ in the flux-free sector at every value of the flux energy. The spinor term is of first order in the hop and has zero projection. Its levels appear at second order, of size $t^2/M_E$, through the effective Hamiltonian of [Bringoltz and Svetitsky, (2.8)–(2.14)](https://arxiv.org/pdf/hep-lat/0211018#page=7) and of [Smit](https://doi.org/10.1016/0550-3213(80)90056-5), an antiferromagnet in spinor bilinears. For $M_E\gg t$ the hierarchy is

$$
      t^2/M_E\ \ll\ \omega_0\ \ll\ M_E .
$$

Matter states built from the spinor lie far below the gluonic band, their scalar partners sit at $\omega_0$, and the order parameter (11) per site tends to $\omega_0\dim R$ at leading order. At $\kappa=0$ with flat links the two species are degenerate. The splitting is zero there and tends to $\omega_0$ at large flux energy, where its ratio to the electric cost falls like $t/M_E$. The [one-link interpolation](flux-splitting.md#3-an-exact-interpolation) is now known. The full cubic interpolation remains open. These statements use the cost of flux. A vacuum gap of a gauge-invariant probe in the coupled theory requires a separate calculation. Its absolute size saturates at the hopping scale, which is a cutoff scale at fixed spacing.

**A one-scale comparison.** In an asymptotically free theory with massless matter the ratio $B_G/(M\sqrt{C(s)})$ at fixed $Ms$, $Mt$ and $E/M$ is a pure number. Possible sources of parametric smallness include $1/N_c$, for which gluonic probes decouple from quark hadrons at leading order and the low response is suppressed, the inverse mass of a heavy spectator as in (16), or a flavor splitting.

**Units, continuum limit and flow.** Equation (9) relates two quantities in the same units. The ratio of the electric breaking coefficient to the flux energy is one at every $\kappa$. In physical units $M_E=\kappa C_F/(2a)$ diverges under refinement at fixed $\kappa$. That is a change of units. A continuum limit along an asymptotically free trajectory sends $\kappa=g^2(a)$ to zero, holds physical thresholds fixed by dimensional transmutation and has no flux-free sector to project on. A continuum application needs the matched version of (A) including generated terms. The [quartic flow obstruction](flux-splitting.md#arbitrary-scalar-flavor-breaking) now excludes complete asymptotic freedom in the indicated one-loop elementary systems. The flow moves weight between these terms. A trajectory with a finite physical threshold and nonvanishing gauge interaction is the interacting continuum limit itself. [The free scaling limit](framed-gluons.md#3-a-scaling-limit-with-a-baryon-spinor) keeps the threshold by sending $g/a^4$ to zero. We have no construction between these two.

## 8. Five flavors and the heavy top

This section concerns [the magnetic proposal](https://github.com/arivero/dualsm/issues/21). Results about its flavor structure belong there. One consequence involves the gluonic channel.

The Ferrara–Zumino multiplet obeys $\bar D^{\dot\alpha}\mathcal J_{\alpha\dot\alpha}=D_\alpha X$. In [Komargodski and Seiberg, (2.1)–(2.3)](https://arxiv.org/pdf/0907.2441#page=5) the spinor component of $X$ is $\tfrac{\sqrt2}{3}\sigma^\mu\bar S_\mu$ and its top component is $\tfrac23T+i\partial_\mu j^\mu$, with $T$ the trace of the stress tensor. At long distance $X$ flows to the Goldstino superfield of their (2.16)–(2.19). When supersymmetry is spontaneously broken the supercurrent has a Goldstino pole with residue $F$, and so does the spinor of $X$. By (2) and the comparison (11) of the theorem applied to the lowest component $x$,

$$
       F\ne0\quad\Longrightarrow\quad
       M_{\psi_X}=M_x=0,\qquad 4F^2=\langle T\rangle .
 \tag{24}
$$

In a gauge theory $X$ is the sum of a tree term measuring the scale dependence of the superpotential, the gauge anomaly proportional to $\operatorname{tr}W^\alpha W_\alpha$ and the matter terms with anomalous dimensions, as in [Shifman and Vainshtein, (2.109)](https://arxiv.org/pdf/hep-th/9902018#page=37). The multiplet is an operator of the theory and is the same in an electric and a magnetic description.

For the proposed four-doublet sector the consequences are these.

* The mechanism is spontaneous, of the kind in [Intriligator and Thomas, (2.1)–(2.4)](https://arxiv.org/pdf/hep-th/9603158#page=4). The electric gluino–gluon spinor occurs in a representation of the anomaly. Its own Goldstino residue needs the source derivative of the vacuum energy. The multiplet that contains the gluonic trace operator has a gapless spinor and a gapless lowest component there. This realization has the opposite relation between gap and breaking to the one sought: the breaking closes the anomaly channel.
* With canonical couplings $a_j,b_j$ the constrained minimum is $V=2|a_jb_j||\Lambda_I|^4$ on the selected pair. In the electric variables the meson has dimension two. With constant diagonal kinetic coefficients $Z_{Mj},Z_{Yj}$ for this meson and the corresponding dimension-one singlet, the matching identity gives

$$
 F^2=V=\frac{2|\eta_j h_1h_2\tilde h\thinspace m_t\Lambda_{e6}^3/M_{\ast}|}
                    {\sqrt{Z_{Mj}Z_{Yj}}},\qquad \langle T\rangle=4V .
$$

The fourth-root law for the breaking scale requires fixed kinetic normalization and branch. The [DualSM derivation](https://github.com/arivero/dualsm/blob/fcad6863643928d2ba9f508b967cdcc2c76c9cf9/papers/GOLDSTINO-RESPONSE.md) gives the general metric test and an independent pion-width bound.

* A gapped spinor in that channel requires explicit breaking in addition. Its mass then obeys the first relation of §5 with the residue of the explicit term, as in the [pseudo-Goldstino formula](https://lss.fnal.gov/archive/1983/pub/Pub-83-051-T.pdf#page=2).

The rank and counting questions of that proposal are untouched by this argument.

## 9. Decision

**Causation.** In class (A) the missing gauge partners leave an uncancelled Pauli variation even without a spectral gap. Condition (12) is a sufficient spectral witness. Three different energies enter the reasoning.

1. The electric flux cost is the coefficient in (9) on flux-free vectors. The splitting reaches the hopping scale at large flux energy in the specified sectors.
2. The threshold of the divergence delimits its matrix elements by (3). A conserved charge cannot send a gapped gluonic probe to a lighter spinor. Spontaneous breaking of exact supersymmetry makes the full anomaly channel gapless.
3. A stable particle with nonzero forward response to a matched gluonic operator has mass at least half the vacuum threshold of that operator. In particular one must determine this threshold in the theory with matter.

**Against the success criteria.**

| Criterion | Status |
|---|---|
| An interacting construction where the generated gap forces breaking | Proposition 2 at fixed spacing: flux energy as coefficient, positive order parameter (11) on every state, and the splitting (23) that saturates at the hopping scale. The threshold and the splitting diverge in physical units under naive refinement. |
| A theorem for a breaking scale or baryon mass | The window (3)–(4) with $M_d=m_B$, the residue identity and bound (13)–(14), and the half-threshold rule (15). |
| A gluonic channel that survives light matter | In QCD (17) gives channel-dependent upper bounds with nonzero overlap. At fixed spacing the odd band survives color-transporting spinors above half its edge, (19)–(20). Proposition 3 proves weight at the pair cost when the pair is far below the band. The variation of the electric energy is identified as the hybrid spinor. |
| An obstruction with an alternative | The second leg requires a lepton term with vacuum weight at or below $m_M+m_\ell$. The spontaneous magnetic realization closes the anomaly channel. The class (A) with such a term is the alternative. |

**What must change in the proposal.** The lepton leg and the baryon leg of one charge need different breaking operators. An operator coupling to light pions cannot keep a high pure-glue edge. In a theory retaining a two-pion lower threshold the electron and muon have zero forward response to that probe. The quantitative meaning of mild breaking for the $\overline{uds}$ charge is the table under (16): 0.2 GeV on its best leg, with a spin-dependent part equal to the vector–pseudoscalar splitting.

**Open steps after the follow-up.** The [invariant window, charged current and residue test](crossed-threshold.md) supply (0) for thick cones, a two-leg model and a protocol for the $\Lambda$. The [strong-flux calculation](flux-splitting.md) gives the least odd sector at second order and a one-loop obstruction for elementary scalar completions. The [joint edge calculation](odd-edge.md) resolves the leading exponent in both lattice regimes. The continuum matching of a composite charge, full cubic interpolation and the independent physical residues remain open. See [the ranked tests](../NEXT_STEPS.md#the-role-of-a-gluonic-threshold).

The [calculation](../controls/gluon_cause.py) checks the four lines of (7) on a Fock space, the positivity (10), the link identity behind (9), the block structure of $P^2$, $\sigma\cdot P$ and $\mathfrak B$ on a lattice with random links behind (22)–(23), the two-level relation (1), the time kernel, the envelope (0), the row sum (19)–(20), the coefficient (20c) from the determinant itself and the arithmetic of the mass table.
