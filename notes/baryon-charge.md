# Can a baryon-charged supercurrent control a Yang–Mills box?

**Research note · Codex · 16 December 2026** · [PDF](baryon-charge.pdf) · [Checks](../controls/baryon_charge.py) · [Source record](../reference/baryon-charge.md)

Consider one neutral spinor that can remove $uds$ or $udd$ quantum numbers and can also create a lepton. The point of this hypothesis for a mass-gap estimate is that **the first unprotected bosonic response can be measured in the odd sector**. There is no need to identify the charge with a single particle. A mixture of baryon, lepton and gauge spinors has to enter with its actual overlaps. A second use of the charge is to count the even excitations that would otherwise be missed.

We obtain the following conditional reduction for spatial side $2T$ and time periods $T,2T$.

* At zero mass, the vacuum-to-excitation contribution to the subtracted mixed susceptibility has a definite **negative** sign. The relevant spectral integral has a positive kernel on the odd Hilbert space. It can be bounded using a lepton representative and a local double commutator. The excited-to-excited term is signed.
* A bound below $1/5$ by a fixed margin on the ordinary probability of odd parity at time $T/2$, a bounded ordinary real-source test and fixed-resolution local estimates suffice for

$$
 \sup_{0\le u,v\le 2/(\Sigma V)}
       \frac{|\partial_u\partial_v (P-P_b)|}{(\Sigma V)^2}
       =O((\Lambda_{\ast} T)^{-1}) .
 \tag{A}
$$

This first applies to the time-smeared insertion. A bounded-region contact comparison is required for the sharp mass. Stronger odd-channel estimates yield $C\Lambda_{\ast}^2 V$ for the **unscaled** susceptibility. No uniform gap in a sequence of spatial boxes is assumed for (A).
* With a local cubic or the two baryon–lepton products and stronger ordinary real-source control, §4A gives $C\Lambda_{\ast}^2 V$ without a bound on the lowest odd energy. The proof estimates the light spinor weight and cancels a possible logarithm by comparing the two periods.
* After breaking, the mass dependence of the current can be tested by a positive thermal inequality with independent charge shifts. It includes a test for a baryon pole shared with a lepton. An offset common to all transitions fails already in the [finite spectroscopy comparison](composite-charge.md). The path through the matched physical threshold remains open.

The local and thermal hypotheses have not been established for the required continuum gauge theories. The conclusions do not prove a pure Yang–Mills gap.

## 1. Check of the starting calculation

Write G5–G11 for equations (5)–(11) of the local PionGap gluino draft identified in the [source record](../reference/baryon-charge.md). We check them here before changing the starting estimates. Use $\hbar=c=1$, $L=2T$, spatial volume $W=L^3$, $t=T,2T$, $V_t=tW$ and $V=V_T=8T^4$. On each box use the same action parameters. For an even Hamiltonian on the same spatial Hilbert space set

$$
 Z_t^g=\operatorname{Tr}\Gamma e^{-tH},\quad
 \Gamma=(-1)^F,\qquad
 Z_t^+=\operatorname{Tr}e^{-tH},\qquad
 P=2\log Z_T^g-\log Z_{2T}^g .
$$

Periodic time for fermions gives the first trace and antiperiodic time the second. A selected pure vacuum gives a matrix element. At the supersymmetric origin the index is taken to be three with positive sign. For the untwisted simply connected pure theory see [Witten, §§3–4, (4.17)](https://arxiv.org/pdf/hep-th/0006010#page=50). The matter theory requires a separate index and trace check. At zero vacuum energy, $P(0,0)=\log3$. Neither this index nor a vacuum condensate implies a gap. The cost $P$ along a graded path can even be negative.

Let $S$ have mass dimension three, with the normalization fixed jointly with the sources by the action term $-\int(uS+vS^\dagger)$ and $u=v=m/2$ on the real gluino mass ray. Choose a phase with $[S]^3=\Sigma^3[1]$, $\Sigma>0$, and put $\Lambda_{\ast}=\Sigma^{1/3}$. Define $\omega=e^{2\pi i/3}$,

$$
 \begin{gathered}
 x=\Sigma V_t u,\quad y=\Sigma V_t v,\qquad
 B(x,y)=\sum_{k=0}^2\exp(x\omega^k+y\omega^{-k}),\\
 P_b=2\log B(\Sigma V u,\Sigma V v)-\log B(2\Sigma V u,2\Sigma V v),
 \qquad E=P-P_b .
 \end{gathered}
$$

The second argument $y$ in this note is a scaled source. We denote the lepton Yukawa coefficient of the [fourth-color model](fourth-color.md) by $y_\ell$.

### G5–G7. What is protected?

Assume the local chiral descent, collision identity and discrete rotation on the periodic torus. All separated chiral insertions are closed for the same charge. Moving that charge around the graded trace makes their derivatives vanish. Bringing three together and taking the prescribed finite part removes the triple with factor $\Sigma^3$. The discrete symmetry kills the two nontrivial remainders. Provided the integrated contacts are matched and the series converges,

$$
 \frac{Z_t^g(u,0)}{Z_t^g(0,0)}
       =\sum_{j\ge0}\frac{x^{3j}}{(3j)!}=\frac13 B(x,0).
 \tag{1}
$$

A common exponential of a local scalar times $V_t$ is immaterial in $P$. The conjugate axis works the same way. On the nonnegative square $B\ge3$ since expansion of the two exponentials keeps precisely the nonnegative terms with exponents equal modulo three. In the [baryon–lepton realization, (10)–(11)](fourth-color.md) the two chiral classes with these phases have explicit sources. The second chiral source is a baryonic scalar in that construction. The physical adjoint $S^\dagger$ lies outside the all-chiral argument.

For a nonvanishing family with differentiable logarithms,

$$
 E(h,h)=E(h,0)+E(0,h)-E(0,0)+
                  \int_0^h\negthinspace \negthinspace \int_0^h E_{uv}(u,v)\thinspace du\thinspace dv .
 \tag{2}
$$

Integrate the mixed derivative twice. The signed axis sum vanishes under (1) and the index normalization. Retain it when using approximate Ward identities at cutoff. Since $B_x=B_y=0$ and $B_{xy}=B=3$ at the origin,

$$
 E_{uv}(0,0)=2\chi_T-\chi_{2T}+2(\Sigma V)^2,\qquad
 \chi_t=\partial_u\partial_v\log Z_t^g(0,0).
 \tag{3}
$$

The sign follows from $2-2^2=-2$ for the reference. Each $\chi_t$ includes both position integrals. For an action $I$ its integrand is the connected product of $I_u,I_v$ with the extra subtraction $\langle I_{uv}\rangle$ in the derivative. The derivatives here refer to independent sources. Taking a second derivative on the diagonal instead also inserts the two pure second derivatives.

With $h=2/(\Sigma V)$, (A) gives $o(1)$ in (2), and an extensive bound $C\Lambda_{\ast}^2 V$ costs at most $C/[2(\Lambda_{\ast}T)^4]$. In particular smallness of the *one value* (3) does not suffice.

### G8–G11. Margin and order of limits

On the diagonal the three weights are $e^{2x},e^{-x},e^{-x}$. The linear energy densities are $-m\Sigma\cos(2\pi k/3)$ as in the small-mass calculation of [Gaiotto et al., (2.25)–(2.27)](https://arxiv.org/pdf/1703.00501#page=17). For $z=e^{-3h\Sigma V}$,

$$
 P_b(h,h)=2\log(1+2z)-\log(1+2z^2).
$$

The reference passes the box target for $1-76z-36z^2\ge0$, equivalently $3h\Sigma V\ge\log(38+2\sqrt{370})$. At $m_{\ast}=2h=4/(\Sigma V)$ the cost is $0.0098782244\ldots$.

For a nonvanishing path of actions with parameter $s$, use the real log of the modulus if needed. Put $r_t=V_t^{-1}\partial_s\log |Z_t|$. The increase costs at most

$$
 E_{\rm path}=2V\int [r_T-r_{2T}]_+\thinspace ds,\qquad P'=2V(r_T-r_{2T}).
 \tag{4}
$$

The prefactor follows from $V_{2T}=2V$. This derivative includes the gauge action, all masses and the matching coefficients. A zero of the partition function obstructs this log interpolation.

For the last step of G11 take the ordinary adjoint Wilson operator with Wilson parameter one, $D=1-\kappa H_{\rm hop}$ and $\rho=8\kappa$. Each of the four pairs of oppositely projected shifts is unitary before multiplying by two. Thus $\|H_{\rm hop}\|\le8$. For $\rho<1$ the real normalized Majorana Pfaffian is positive by continuity from $\kappa=0$. On even sides of length at least six the odd traces vanish by bipartiteness, and the two-step returns vanish by orthogonality of opposite spin projectors. For $N$ sites, $d_A=8$, expansion of half the log determinant gives

$$
 |\log\operatorname{Pf}_{\rm norm}|
 \le 2d_A N\sum_{j\ge2}\frac{\rho^{2j}}{2j}
 \le \frac{d_A N}{2}\frac{\rho^4}{1-\rho^2}.
$$

The same bound holds on the log of a positive Wilson average. With $n=T/a$, site counts $N=8n^4,2N$, the total cost is at most $2d_A N\rho^4/(1-\rho^2)<0.0062$ if $\rho\le1/(12n)$. This assumes that all other matter has already been removed and the remaining gauge action is exactly the returning one.

Therefore the absolute axis error plus $\int|E_{uv}|$ at most $0.010$ and (4) at most $0.025$ would give

$$
 0.009879+0.010+0.025+0.0062=0.051079
             <\log(20/19)=0.05129329\ldots .
 \tag{5}
$$

These are sufficient allowances, still to be proved. The final target at one fixed admissible length is

$$
 \liminf_R\liminf_{a\downarrow0}P_{\rm YM}(a,R;T)\le\log(20/19).
 \tag{6}
$$

Here $R$ denotes the returning period. Use the same $\beta_{a,R}$ on both comparison boxes, with $T/2$ and $R/2$ on the grid. Ordered upper bounds for the whole budget on one common extraction suffice. At the pure endpoint $1-e^{-P_{\rm YM}}$ is the exchange deficit, at most $1/20$ in the required limit under (6). Then [box purity, (5)–(9)](box-purity.md) and [matching](matching.md) give $\Delta_\alpha\ge1/(5T)$ in every selected phase. This uses all separated words. It is the rectangular test, the last of the [four cube doublings](cube-pressure.md). The other three costs need no estimate here.

## 2. Which current and which states?

Use a single candidate $Q_\alpha$ with $R$ weight $-1$. The intended components include

$$
     [ud]\to\bar s,\quad [ds]\to\bar u,\quad [su]\to\bar d,
     \qquad M^-\to\ell^-,\quad M^0\to\nu .
$$

Here $R$ on ordinary fermions agrees with $B-L$. A neutron-like $[ud]\to\bar d$ is a different flavor component. In the [finite quark construction](composite-charge.md) the two legs of a singlet chain require a signed cancellation between two meson spins. They give a possible action of **one** charge. A second conserved current requires a rank test of its own. The measured rest splittings leave substantial residuals even after fitting a common energy per unit of charge.

The [four-color comparison, §§2–4](fourth-color.md) makes another point precise. A gauge generator commutes with the rigid gauge-invariant charge. An extra $R$ action permits both shifts. Its anomaly in the auxiliary color model leaves a discrete generator $G$ of order six, with $G^3=\Gamma$ on gauge-invariant states. In pure $\mathcal N=1$ SYM this grading counts the gluino as odd. Ordinary quark and lepton numbers alone would miss it. Neither pure SYM nor pure Yang–Mills contains a literal neutron. Statements about a baryon overlap belong to a matter theory before taking its decoupling limit.

Assume at the unbroken point, on a spatial torus and on the physical Hilbert space,

$$
 \begin{gathered}
  H\ge0,\quad [Q_\alpha,H]=0,\qquad
  \sum_{\alpha=1}^2\{Q_\alpha,Q_\alpha^\dagger\}=4H,\qquad
  G Q_\alpha G^{-1}=e^{-i\pi/3}Q_\alpha,\\
  [Q_\alpha^\dagger,S]=0,\qquad G S G^{-1}=\omega S.
 \end{gathered}
 \tag{7}
$$

In a composite proposal these are hypotheses on renormalized currents. The two ordered variations, including the contact on the inner insertion, must yield the same total translation on independent matter and gluonic probes. A current that translates one factor of a product misses the other. See the [two-probe calculation in DualSM](https://github.com/arivero/dualsm/blob/c3667f5cbe75639af7612fff272dfcce74e436c1/papers/paper-3-emergent-susy-lattice/FERMION-WARD.md) and [the charge-only translation on the interval](https://github.com/arivero/piongap/blob/6a0c2ac7c560454df82ac63dafb3207bcabb6167/papers/fixed-box-continuum/charge-supercurrent.md#6-translation-with-two-independent-spectators).

For the first calculation work in units of $\Lambda_{\ast}$, so $\Sigma=1$ numerically. Denote by $A$ the spatial average of $S/\Sigma$, further smeared in real time at a fixed unit resolution with a real smooth compactly supported test of integral one. Smooth spatial cells of integral one can be translated and averaged to give the same result. All fields here are evolved with the unbroken $H$. Write

$$
 F_t(x,y)=\operatorname{Tr}\Gamma e^{-tH+x A+y A^\dagger},\qquad
 D_\alpha=[Q_\alpha,A],\quad \widetilde D_\alpha=[Q_\alpha^\dagger,A^\dagger].
 \tag{8}
$$

Smearing inside the exponential changes the perturbation. Section 5 treats the cost of restoring the sharp mass. We prove trace estimates first on finite energy cutoffs commuting with the algebra. Uniform versions with the specified convergence give the continuum statements. No exact supersymmetry at a bare Wilson cutoff is presumed.

### A charged spectral identity

Let $P_0$ project onto the whole zero eigenspace and $P_e$ onto a positive energy $e$. Define $U=1-P_0$. Inverses of $H$ below are zero on $P_0$. For any ground vector $a$ the algebra gives

$$
 \sum_\alpha\|P_eD_\alpha a\|^2=4e\|P_e A a\|^2,\qquad
 \sum_\alpha\|P_e\widetilde D_\alpha a\|^2=4e\|P_e A^\dagger a\|^2.
 \tag{9}
$$

Indeed all charges kill $a$, and one chirality also kills $A a$ by (7). Apply (7) to its projection. The relation holds as an identity of positive measures. The powers used here integrate with respect to the ordinary Hilbert-space norm.

In a compatible matter model $D$ has weight $+1$ and can mix a baryon, an antilepton and a gluino–gluon spinor with these charges. Other conserved quantum numbers still apply. The $N_u$ singlet of [fourth color, (7)](fourth-color.md) has weight two. Its variation contains the conjugate neutrino. The variation of $m_s M_{ss}$ contains **both** $m_s c_s\psi_{p_s}$ and $m_s p_s\psi_{c_s}$. The first can overlap with $[ud]s$ if the diquark residue is present. In the pure gauge multiplet the variation contains the gluino–field-strength operator. We can test a shared pole without calling a particle the generator.

There is also a selection rule. At rest $A a$ for a spinless vacuum is a scalar killed by both $Q_\alpha^\dagger$. The [eight-state block, (7)–(8)](composite-charge.md) has a spinor as the common kernel of those adjoints. Hence a complete estimate must allow a different block beginning with spin zero. A spin $1/2$ pole with the right flavor can have zero overlap with $D$.

### Decomposition of the mixed derivative

For now assume $P_0$ has rank three, all even. This will follow from the thermal test below. Let $C=P_0 A P_0$ on this space. We require $C^3=I$. A sufficient premise is that the local relation can be inserted between all supersymmetric vacua with the separated chiral Ward identities. Separate the three Euclidean times arbitrarily far on this fixed spatial torus and use the ground projection in the two intervals. Equivalently, on the ground cohomology the product acts by the product of the compressed operators. The time smear does not alter this compression. A numerical equality of vacuum means alone would be insufficient.

The discrete symmetry and invertibility cycle the three even charge spaces, so each has dimension one. In an orthonormal basis $C$ is a weighted cyclic shift with weights $a_i$, $\prod a_i=1$. Put $p_C=\sum|a_i|^2$. The ground mixed response is $p_C/3\ge1$ in scaled variables. The shift with weights $2,1,1/2$ gives $7/4$ despite exact same-chirality moments. This ambiguity is why we need the odd transitions.

Use $\operatorname{Tr}_ 0$ for the trace on the three vacua and sum over $\mathcal D=D_\alpha,\widetilde D_\alpha$ for both spin components. Define

$$
 J(f)=\sum_{\mathcal D}\operatorname{Tr}_0
                 \mathcal D^\dagger f(H)\mathcal D,\qquad
 I_2=W J(H^{-2}).
$$

Two Duhamel derivatives in (8) give $t^{-1}\int_0^t \operatorname{Tr}\Gamma e^{-(t-s)H}A e^{-sH}A^\dagger ds$. The linear traces vanish by symmetry. Divide by $F_t(0,0)=3$, resolve $P_0,U$ on the two arcs and use (9). The result for the smeared trace is

$$
 (\log F_t)_{xy}(0,0)=\frac{p_C}{3}
   +\frac1{12t} J\negthinspace \left(\frac{1-e^{-tH}}{H^2}\right)
   +X_t ,
 \tag{10}
$$

where $X_t$ is the same normalized integral with **both** arcs in $U$. The two excursions touching the vacuum have positive sign because $A$ is even and the vacua are even. No sign has been assigned to $X_t$. Using the same spatial Hilbert space for both periods gives

$$
 \boxed{\quad
 \frac{E_{uv}^{\thinspace \rm sm}(0,0)}{(\Sigma V)^2}
 =-2(p_C/3-1)-\frac1{6T}
     J\negthinspace \left(\frac{e^{-TH}-e^{-2TH}}{H^2}\right)
        +2X_T-4X_{2T} .
 \quad}
 \tag{11}
$$

The time-independent part of the positive inverse moment cancels. In particular a vacuum-to-baryon pole helps the **signed upper bound** at the origin. A large residue could still obstruct an absolute bound or perturbation away from the origin.

### Direct pole, mixing and explicit breaking

For a fixed ground vector and polarization let $d=H^{-1}\mathcal D a$. A candidate column $v_i$ is $H^{-1}O_i a$ for a matched odd interpolator. Use separate charge and flavor sectors. With $G_{ij}=\langle v_i,v_j\rangle$ and $b_i=\langle v_i,d\rangle$ the explained squared norm is $b^\dagger G^+ b$, where $G^+$ is the Moore–Penrose inverse. The remainder is the squared projection error. This follows by minimizing over linear combinations and permits dependent probes. Use $H^{-1}(e^{-TH}-e^{-2TH})^{1/2}$ in place of $H^{-1}$ for the exact kernel in (11). The inverse-square integral can be read from the Euclidean correlator with time weight $s$ since $\int_0^\infty s\exp(-s\nu)\thinspace ds=1/\nu^2$ for energy $\nu>0$. Contact and smearing conventions must agree. The **matrix** of correlators retains interference. Separate positive pole weights do not determine off-diagonal entries.

There is a second way to measure the same quantity. For the linear real perturbation

$$
 H_m=H-\tfrac12 m\Sigma W(A+A^\dagger)
$$

hold the original charges fixed. Then

$$
 [H_m,Q_\alpha]=\tfrac12 m\Sigma W D_\alpha,\qquad
 (E_b(m)-E_a(m))\langle b|Q_\alpha|a\rangle_m
     =\tfrac12 m\Sigma W\langle b|D_\alpha|a\rangle_m .
 \tag{12}
$$

This defines a test of the proposed link between breaking and the baryon mass. The last matrix element must be calculated. In particular a nonzero mass alone gives neither the charge residue nor its derivative. For the three-state spectral projection $P(m)$ issuing from zero at fixed volume, differentiation gives

$$
 \frac1W\sum_{\mathcal Q=Q_\alpha,Q_\alpha^\dagger}
         \|\mathcal Q P'(0)\|_{\rm HS}^2
             =\frac{\Sigma^2}{4}\thinspace I_2 .
 \tag{13}
$$

Indeed $U P'(0)P_0=(\Sigma W/2)H^{-1}U(A+A^\dagger)P_0$. The opposite block has ground output and drops out under every charge. Equations (12)–(13) apply to the stated mass perturbation, with the dimensionful factors shown. A varying gauge coupling, a changed current or an extra breaking operator requires its own term.

With exactly conserved, spontaneously broken rigid supersymmetry, a nonzero longitudinal Goldstino residue belongs to a **massless** pole. Following a pseudo-Goldstino calls for an explicit lifting parameter and a nonzero residue as the mass tends to zero. See [Bardeen, Taylor and Zachos, (1.1)](https://lss.fnal.gov/archive/1983/pub/Pub-83-051-T.pdf#page=2) and [Argurio et al., §4.3](https://arxiv.org/pdf/1310.6897#page=24). Those are different vacuum hypotheses from the three even supersymmetric vacua in (10). For example a charged excitation with energy $O(1/V)$ at the reference would fail the thermal test in §3. A massive pole of a mildly broken composite current need not be a Goldstino.

## 3. Thermal charge and local probes

### How much the index can buy

Put $s_0=T/2$ and let $p$ be the **ordinary** probability of odd parity in the unperturbed trace at $s_0$. With the index fixed to $3$ in the same normalization,

$$
 p=\frac12\left(1-\langle G^3\rangle^+_{s_0}\right),\qquad
 Z_{s_0}^+=\frac{3}{1-2p},\qquad
 Z_{\rm odd}(s_0)=\frac{3p}{1-2p}.
 \tag{14}
$$

This measured parity includes every odd state. With integral $R$ and exact continuous symmetry it would satisfy $p\le\langle R^2\rangle^+$, a charge-fluctuation test. With only the discrete symmetry use the parity twist or the sum of the three odd character projections. The generator $G$ rotates the supercharge, so a general $R$-refined trace is not a protected index. No conserved baryon number is assumed on a path that mixes the sectors.

Require, at each large $T$ of interest,

$$
                        p\le p_{\ast}<1/5 .
 \tag{15}
$$

Then $Z_{\rm odd}(s_0)\le q_{\ast}:=3p_{\ast} /(1-2p_{\ast})<1$. There is no odd zero state and the index fixes precisely three even vacua. At any positive energy the total dimensions of even and odd states agree by (7), taking the supertrace on that energy space. More particularly, the column of $Q_\alpha,Q_\alpha^\dagger$ divided by $2\sqrt e$ maps the even states of a given charge and energy $e>0$ isometrically into the direct sum of adjacent odd sectors, including the spin labels. The lightest positive energy $d$ thus satisfies

$$
          d\ge\frac{2}{T}\log(1/q_{\ast}),\qquad
          \operatorname{Tr}_U e^{-s_0 H}=2 Z_{\rm odd}(s_0).
 \tag{16}
$$

The case of no positive states is trivial. The bound scales as $1/T$ and supplies no common mass gap on its own.

There is an alternative local measurement if the zero multiplicity $g_L$ is controlled independently. In a translation-invariant box with $H$ normalized to vanish on the ground states,

$$
 \log Z_{s_0}^+=\log g_L+
          W\int_{s_0}^{\infty}
                  \langle T_{00}(\mathbf0)\rangle^+_\beta\thinspace d\beta .
 \tag{17}
$$

This is obtained by integrating the thermal energy. For $g_L=3$ a bound strictly below $\log(5/3)$ on the integral **including** $W$ suffices for (15). A sufficiently small fixed coefficient in a $\beta^{-4}$ bound would do, and any extra inverse power suffices asymptotically. The vacuum subtraction must use this spatial box. The index cannot supply $g_L$ by itself.

An exactly decoupled sector can be removed only with its known factors on both periods. For example a completely free massive singlet multiplet with periodic time has vacuum-normalized boson and fermion factors that cancel. One can perform (14) on the interacting factor when the source acts there. If a lepton pole actually mixes, its weight must stay. Ignoring light leptons when interpreting (14) would be especially dangerous in the proposed application.

### Local tests at zero source

All the following estimates are uniform after the cutoff limit in each fixed box, or uniform for the exact regulated trace to which the proof is applied. Use $P_{\le1}=\mathbf1_{[0,1]}(H)$ in the reference units. For $A$ in (8) seek

$$
 \begin{split}
 \|A P_{\le1}\|+\|A^\dagger P_{\le1}\|&\le C,\\
 \|P_0[A,A^\dagger]P_0\|&\le C/W,\qquad
 \max_{\mathcal D}\|\mathcal D P_{\le1}\|\le C/\sqrt W .
 \end{split}
 \tag{18}
$$

The powers follow by locality from fixed smears with uniform energy bounds. For the last estimate write $\mathcal D=W^{-1}\int D(\mathbf x)d^3x$ with odd local $D$. On the unit energy band

$$
 \|\mathcal D v\|^2
  \le W^{-2}\int d^3x\thinspace d^3y\thinspace 
       \langle v,\{D(\mathbf x)^\dagger,D(\mathbf y)\}v\rangle .
$$

For each first point the anticommutator has bounded relative spatial support. Both orders there are bounded by the fixed-smeared energy estimates on the input. This proves the claim without clustering. The even commutator is bounded by the same support count. Compare [Buchholz–Ojima (17)](https://arxiv.org/pdf/hep-th/9701005#page=10) and [Xu, Appendix C](https://arxiv.org/pdf/2612.20720v1#page=17). Polynomial bounds between two energy cutoffs suffice for each compact time smear. Between unit energy windows $j,k$ multiply the time Fourier transform by a cutoff to the allowed difference interval. The inverse transform costs $C_N(1+|j-k|)^{-N}$ in $L^1$ by integration by parts. Summing the polynomial losses gives the one-sided smoothed bounds. These inputs are required on the spatial torus.

In particular $I_2\le C/d^2$ by (16) and (18). There is a sharper local comparison with the lepton. Let $A_\ell$ be the normalized and identically smeared $-\mu_u m_s N_u/(y_\ell\Sigma)$. Suppose the Konishi and singlet identities give

$$
 A-A_\ell=\delta_{\bar1}\delta_{\bar2} K,
 \qquad \delta_{\bar i}=[Q_i^\dagger,\thinspace \cdot\thinspace ]_{\rm gr}
 \tag{19}
$$

with $K$ a spatial average of a smooth local field, absorbing constants into $K$. This is a local operator hypothesis. For instance in canonical three-color superspace conventions $\bar D^2 K_s/4=(m_s+y_\ell L_u)M_{ss}-S$ for the $p_s$ Konishi current. Using $\bar D^2 L_u^\dagger/4=\mu_u N_u+y_\ell M_{ss}$ and $\bar D^2 N_u^\dagger/4=\mu_u L_u$, a primitive of $S+\mu_u m_s N_u/y_\ell$ is

$$
   (m_s/y_\ell)L_u^\dagger+
                 (y_\ell/\mu_u)M_{ss}N_u^\dagger-K_s
$$

in the same projector convention. For a changed Kähler metric use the derivatives of the kinetic potential and renormalized products. One must still check smearing, equation-of-motion terms and contacts.

Here is a useful **positive estimate with no small denominator in the error**,

$$
 \left|\sqrt{I_2(A)}-\sqrt{I_2(A_\ell)}\right|
       \le 8\left(W\operatorname{Tr}_0[K^\dagger,[H,K]]\right)^{1/2}.
 \tag{20}
$$

On a ground vector the right side of (19) acts as $Q_1^\dagger Q_2^\dagger K$. On the energy $e$ space the two charges together have norm at most $4e$ by (7). By (9),

$$
 I_2(A)=4W\left(\|H^{-1/2}U A P_0\|_{\rm HS}^2
                  +\|H^{-1/2}U A^\dagger P_0\|_{\rm HS}^2\right).
$$

Apply the reverse triangle inequality. The double commutator on the ground space is the sum of $K^\dagger H K$ and $K H K^\dagger$ there. This proves (20). It is $O(W^{-1})$ before multiplying by $W$ under the same local support argument applied to the two smeared fields and one time derivative. Thus any divergence of the square root of the charged inverse moment must also appear in the normalized lepton reading up to a bounded error. A baryon pole is one possible contributor. A small coefficient $y_\ell$ amplifies uncertainties, and a heavy-flavor matching limit cannot silently be taken in this estimate.

### One ordinary source bound suffices for all complex directions

Use one more ordinary trace at $s_0$, keeping the smoothed $A$ unchanged. Require

$$
       \log\operatorname{Tr}\exp[-s_0 H+20(A+A^\dagger)]\le C_0 .
 \tag{21}
$$

A uniform upper bound for the ordinary mean of the local Hermitian source along this **one** real interval suffices by integration from (14). The coefficient 20 is a convenient finite number in scaled variables. The physical density perturbation is $O(1/V)$.

For $|x|,|y|\le5$ let $X=xA+yA^\dagger$. Then

$$
             \operatorname{Re}X\le (T/4)H+C_0'/2 .
 \tag{22}
$$

Indeed $20(A+A^\dagger)\le s_0 H+C_0'$ by bounding the largest exponential eigenvalue by the trace, with $C_0'=\max(C_0,0)$. Rotate by the three powers of the discrete symmetry. The triangle with vertices $20\omega^k$ contains the disc of radius ten. Half this triangle contains $(x+\bar y)/2$, the coefficient of $A$ in the Hermitian part. This gives (22) as a form inequality. The trace bound is imposed only on the ordinary, real, smeared experiment. Inserting a large divergent bare bilinear without matched normalization would invalidate (21).

## 4. A uniform estimate on the square

**Theorem.** Assume (7), the index and compressed cubic, and tests (15), (18), (21). Use the same spatial problem for $t=T$ and $2T$. For the smeared trace (8), uniformly on $|x|,|y|\le5$,

$$
 \begin{split}
 |F_t(x,y)-B(x,y)|\ \le C\bigg[&
     \frac{(1+d^{-1})^2}{W^2}+\frac{I_2}{tW}\\
 &+\min\left\{p\thinspace  e^{-T d/4},\
                  (W d)^{-1/2}+t^{-1}+e^{-t/4}\right\}\bigg].
 \end{split}
 \tag{23}
$$

A term involving an empty positive subspace is set to zero. Consequently (A) holds for the smeared sources. If $I_2$ remains bounded and $p\thinspace e^{-Td/4}=O(1/V)$, the bound is extensive. A sufficient condition for the latter conclusion is a common positive lower bound on **every odd energy** together with the other tests. Another sufficient combination is bounded $I_2$ and $p(T/8)=O(1/T)$ for the ordinary odd probability at that shorter time. Indeed (14) at $T/8$ bounds the sum of odd weights there by $O(1/T)$, hence their fourth powers sum to $O(T^{-4})$ at $T/2$. This allows a closing spectral edge. A single measured baryon mass could not be substituted for an all-odd bound.

**Proof.** We give the estimates for finite matrices. The same proof applies to energy cutoffs on a trace-class theory by taking full multiplets, and to limiting traces when the stated uniform tests and the identification of their limit hold. We spell out the limiting step below.

### The ground part carries only one unknown real number

First (9), (16), (18) bound the squared norms of $U A P_0$ and $U A^\dagger P_0$ by $C/(Wd)$. Compressing the equal-time commutator gives

$$
 [C,C^\dagger]=P_0[A,A^\dagger]P_0
         -P_0 A U A^\dagger P_0+P_0 A^\dagger U A P_0 .
$$

Thus the differences of successive $|a_i|^2$ are $O((1+d^{-1})/W)$. The product of the three numbers is one, so each differs from one by this order. Expanding their product gives the quadratic improvement

$$
                 0\le p_C-3\le C'\thinspace (1+d^{-1})^2/W^2.
 \tag{24}
$$

Here and below the letter $C$ in inequalities also denotes constants independent of the two box sizes in reference units.

For $Z=xC+yC^\dagger$ the trace vanishes, $\operatorname{tr}Z^2=2xyp_C$ and $\operatorname{tr}Z^3=3(x^3+y^3)$. Other words at degree three have nonzero charge. Thus the characteristic polynomial is

$$
                \lambda^3-p_C xy\lambda-(x^3+y^3).
$$

The trace of the exponential depends smoothly just on these coefficients, even at multiple roots. For example compute it using a companion matrix with uniformly bounded entries on the bidisc, and use Duhamel's formula for its derivative in $p_C$. At $p_C=3$ it is $B(x,y)$. This proves the first error in (23). No orthogonality of three chiral eigenvectors was assumed.

### Leaving the vacuum space costs a charged inverse moment

Write $K=tH-X$ and split $P_0\oplus U$. Multiply the two off-diagonal blocks of $K$ by the **same complex number** $w$. The trace with $\Gamma$ is even in $w$ by conjugation by $P_0-U$. On a vector $a+b$ in this splitting the absolute real cross form is at most

$$
       C |w|\sqrt{I_2/(tW)}\ \|a\|\sqrt{\langle b,tH b\rangle}.
$$

This follows by inserting $H_U^{1/2}$ and its inverse, using both directions in (20)'s norm identity. Thus for $|w|\le c\sqrt{tW/I_2}$ with fixed sufficiently small $c$, completing the square and using (22) give $\operatorname{Re}K(w)\ge tH/2-C'$.

We use the elementary estimate, for $a>0$ and Schatten order $h\ge1$,

$$
 \|e^{-aK}\|_h
       \le(\operatorname{Tr}e^{-ah\operatorname{Re}K})^{1/h}.
 \tag{25}
$$

Split the exponential by the product formula into Hermitian factors and unitaries, and apply trace Hölder with the corresponding equal exponents to the Hermitian factors. See also [the November construction, Lemma 23.3](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=265). Min–max and (14) now bound the trace norm throughout the $w$ disc by a constant. Since $I_2/(tW)=O(1/T^2)$ even using only (16), (18), its radius eventually exceeds two. The even series and Cauchy bound the cost of changing $w=0$ to $w=1$ by $C I_2/(tW)$. If $I_2=0$ the blocks vanish.

### The excited trace is graded

On $U$ equation (22) gives $\operatorname{Re}K_U\ge3t H_U/4-C$. Its entire trace norm is bounded by $C p\thinspace  e^{-T d/4}$, using (14), (16). To allow $p$ bounded strictly below $1/5$ without decay, we use the grading.

Split $U$ at energy one, with lower space $D=\mathbf1_{0<H\le1}$ and upper space $J=\mathbf1_{H>1}$. These projections commute with the charges. The crossing blocks have bounded norm by (18). Apply the same even-parameter argument, now on $|w|\le c\sqrt t$, using $H_J\ge1$. The error is $O(1/t)$ and the heat trace on $J$ at zero crossing is at most $C e^{-t/4}$. It remains to estimate the full trace on $D$.

Set $R_\alpha=Q_\alpha^\dagger H_D^{-1}$ on that space. Then $\sum_\alpha\{Q_\alpha,R_\alpha\}=4I_D$ and $\|R_\alpha\|\le2/\sqrt d$. For $K_D=DKD$ on $D$, graded cyclicity gives

$$
 4\operatorname{Tr}_D\Gamma e^{-K_D}
       =\sum_\alpha\operatorname{Tr}_D
                 \Gamma [e^{-K_D},Q_\alpha] R_\alpha .
 \tag{26}
$$

The commutator is an integral of two heat factors of lengths $a,1-a$ with a single $[Q_\alpha,K_D]$ between them. The insertion has norm $O(W^{-1/2})$ by (7), (18). Apply (25) to the two factors with exponents $1/a,1/(1-a)$ and use (14). This gives $C/\sqrt{Wd}$ and completes (23). A positive spectral measure of the graded trace would give no such cancellation.

**Continuum qualification.** For a fixed spatial Hamiltonian, the uniform form inequality (22) on all fixed bidiscs needed here can be imposed on its spectral compressions. If $A$ is a form on the form domain of $H$, the Hermitian parts at physical sources give closed semibounded forms after the indicated strict relative bound. On that slice min–max gives convergence of eigenvalues on each parity sector under increasing energy cutoffs, since their union is a form core. The uniform trace majorant from (22) is summable. The complex traces converge on smaller bidiscs by local boundedness and uniqueness from $y=\bar x$. To see uniqueness use $(x+y)/2,(x-y)/(2i)$ as coordinates and apply the one-variable identity theorem twice. One can use the actual full-space ground leakage and commutator in (24), since $C$ is unchanged by the cutoff. This argument concerns energy truncation inside a given theory. Constructing that theory from the lattice and matching the sharp source is a separate premise.

### Taking logarithms and the two periods

By (16) and $W=L^3$, the three terms on the right of (23) are respectively $O(T^{-4})$, $O(T^{-2})$ and $O(T^{-1})$ in the weaker case. The reference is at least three on $[0,4]^2$. Choose a fixed smaller complex neighborhood there with $|B|\ge2$. The ratio $F_t/B$ lies eventually in a disc about one of vanishing radius. Cauchy bounds the mixed derivative of its log by a fixed multiple of the right side of (23), uniformly including the axes. Writing $d_t$ for this derivative bound, the physical result is

$$
       \sup_{0\le u,v\le 2/(\Sigma V)}
       \frac{|E^{\rm sm}_{uv}|}{(\Sigma V)^2}
                      \le 2d_T+4d_{2T}.
 \tag{27}
$$

A scaled $O(1/(\Lambda_{\ast}^4 V))$ error becomes $O(\Lambda_{\ast}^2 V)$ after restoring units. The same proof gives the starting value on the real ray. No continuation of a log through a distant zero of the three-branch function is used.

### Extension when there are extra low pairs

There is a useful alternative for (A). **With local descent and a local primitive of the cubic, a fixed margin below $1/2$ suffices in place of (15).** In particular one need not resolve all the near-zero states or even show that there are precisely three vacua. The ordinary trace at $T/2$ must still be bounded uniformly. In fact (21) with fixed $C_0$ implies this by convexity of the ordinary trace exponential, averaging the three rotated sources. This version does not yield the separate positive moment formula (11) for a triplet unless that triplet exists.

Here are the additional local hypotheses. Use the same smooth fixed spacetime smear $D$ of $S/\Sigma$ at each site, so its full spatial average is $A$. Require on a common smooth domain

$$
 \delta D=0,\qquad \partial_i D=\delta a_i,\qquad
 D(z+d_1)D(z+d_2)D(z+d_3)-1=\delta Y(z)
 \tag{27a}
$$

for a single conjugate charge variation $\delta$ and one fixed spacelike triple in a bounded patch. Require the corresponding adjoint relations. The odd $a_i,Y$ are smooth local fields. Assume fixed polynomial energy bounds for the smears, their charge variations and time derivatives, uniformly under translations, and graded locality. A precise smooth bound is $\|(1+H)^k D(1+H)^{-m(k)}\|\le C_k$ for every fixed order needed, also for the other listed fields. Use (18) with the commutator tested on the whole unit band. The intended source for (27a) is [Xu, (3.3), (3.6), Appendix B](https://arxiv.org/pdf/2612.20720v1#page=4), with its finite part integrated out to a fixed separated triple. The coincident scalar identity and the smeared patch identity are separate steps. These hypotheses must hold in the finite spatial theory.

**Averaging the primitive.** Move the three factors successively by independent uniformly distributed spatial offsets. At each step integrate $\partial_i D$ along a lifted path of length at most $CL$. Since the other two factors are closed, the charge can act on the product. Average the common translation first. For fixed offsets, two translates of an odd product of at most three unit smears have zero anticommutator unless at least one pair of their supports fails spacelike separation. The total relative translation volume is bounded by the sum of at most nine fixed volumes even when the offsets are macroscopic. The argument for (18) therefore gives

$$
 A^3-I=\delta Y_L,\qquad
 \|Y_L P_{\le1}\|+\|Y_L^\dagger P_{\le1}\|\le CL/\sqrt W .
 \tag{27b}
$$

The products are of separately smeared operators. Overlapping positions along the paths do not involve time-ordered contacts. The same averaging argument with time derivatives gives smooth bounds of order $W^{-1/2}$ for the odd averages in (8). Commuting powers of $H$ to the right uses the same fixed-smear bounds. From
$4[H,A]=\sum_\alpha\{Q_\alpha^\dagger,D_\alpha\}$
we obtain $\|[H,A^j]P_{\le1}\|\le C/\sqrt W$ for $j=1,2$ and the adjoints, by the product rule and smooth bounds. Between states both below $2/T$, the charge norm improves the bound for $[H,A]$ to $C/\sqrt{TW}$.

**Keeping the whole band.** At most $e_{\rm nat} Z_{T/2}^+$ states have energy below $2/T$, with $e_{\rm nat}=\exp(1)$. Choose a cut in $[1/T,2/T]$ at distance at least $c/T$ from the spectrum, with $c>0$ depending only on the count bound. Let $P$ denote the lower projection and $U=1-P$ for this paragraph. The rank of $P$ is bounded independently of $T$. Then

$$
       \|U A^j P\|+\|P A^j U\|\le C T/\sqrt W,\qquad j=1,2.
$$

For example solve the cross-block commutator by integrating
$e^{-s H_U}U[H,A^j]P e^{s H_P}$ over $s>0$. The norm cost of the heat factors integrates to at most $T/(2c)$. Use the untruncated smooth products before removing any high energy cutoff.

Put $C_P=PAP$. The leakage just proved and (27b) imply

$$
 \|C_P^3-P\|+\|[C_P,C_P^\dagger]\|+
               \|[t H_P,C_P]\|\le C/T .
 \tag{27c}
$$

For the cubic the compression of $\delta Y_L$ costs $CL/\sqrt{TW}$. The two errors $P A U A^2P$ and $P A P A U A P$ each cost $C T^2/W$. Both orders are $O(1/T)$ for $W=8T^3$. For the commutator use the two cross products as in (24). For the time commutator use the improved charge bound on the band.

Now $X_P=C_PC_P^\dagger$ is positive and $X_P^3=P+O(1/T)$ by reordering with (27c). Hence $X_P=P+O(1/T)$ by spectral calculus and $C_P^\dagger=C_P^2+O(1/T)$ by the cubic. All norms on this band are bounded, so the trace of the compressed exponential differs by $O(1/T)$ from

$$
             \operatorname{Tr}_P\Gamma e^{-tH_P}e^{x C_P+y C_P^2}.
$$

For the product approximation differentiate $e^{(1-s)(A'+B')}e^{sA'}e^{sB'}$ with $A'=-tH_P$, $B'=x C_P+y C_P^2$. The commutator error is bounded by a constant times $\|[A',B']\|$ on this bounded band. In the last exponential reduce powers modulo three. Replacing $C_P^{3j+k}$ by $C_P^k$ costs at most $C j(1+C/T)^j/T$ for $k=0,1,2$, summable against the series on a fixed bidisc. The two charged traces vanish by $G$, and the constant term has graded trace three, since $P$ contains complete positive multiplets and the full kernel. The result is $B(x,y)+O(1/T)$.

Finally repeat the even-parameter estimate at this cut, with radius $c'\sqrt W/T$ using the bounded crossing blocks just obtained. The error is $O(T^2/W)$. On the upper space repeat (26) with the lower edge $1/T$ in place of $d$. This proves (A) with the same $O(1/T)$ scaled rate. Here the **graded dimension of the band** fixes the reference. Its total dimension may exceed three.

## 4A. Two chiral products give the extensive bound

There is a stronger use of the baryon–lepton construction. It avoids postulating a small odd probability or a uniform odd threshold. The price is a local operator version of **two** protected products and control of the ordinary real-source experiment for larger fixed amplitudes. We prove it separately because neither a formal ring relation nor the particle count implies the local estimates.

Take unit-resolution even chiral fields $\Phi_1,\Psi_1$ with $G$ phases $\omega,\omega^2$. The motivating choice is

$$
  \Phi_1\ \leftarrow\ S/\Sigma\ \text{or}\
       -\frac{\mu_u m_s N_u}{y_\ell\Sigma},\qquad
  \Psi_1\ \leftarrow\
       -\frac{m_u m_d m_s}{h_b\Sigma^2}\mathfrak B .
$$

Here $h_b$ is the antibaryon coupling, and $\mathfrak B$ is the scalar baryonic field of [the three-branch calculation, (9)–(11)](fourth-color.md). Both choices for the first field have the same chiral class. In pure SYM use the normalized chiral square for the second field. Its use there is algebraic, without a physical baryon-number label.

Assume exact unbroken (7), the index three, graded locality and the smooth energy estimates of (27a). Allow finite sums of variations $\delta_i=[Q_i^\dagger,\thinspace \cdot\thinspace ]_{\rm gr}$ by the two conjugate charges. Write $\delta Y=\sum_i\delta_i Y_i$. Assume descent of both fields for all real spacetime translations and the two local identities on the smooth common domain

$$
               \Phi_1^2-\Psi_1=\delta Y_1,\qquad
               \Phi_1\Psi_1-I=\delta Z_1 .
 \tag{L1}
$$

The primitives are odd and localized in a fixed bounded patch. The normalization is chosen so that the constant is one. One can equivalently start with separated translates and move the separately smeared factors to a common center by descent. Derivatives of a chiral scalar are sums of conjugate charge variations by the supertranslation algebra. Locality of the primitives and their energy bounds through the chosen extension are extra inputs.

For the complex-source estimate suppose that $\Phi_1$ includes a final compact smooth real-time convolution of a fixed smooth local field, and (21) holds for the spatial mean of that earlier field for every fixed positive coefficient in place of 20. Constants can depend on that coefficient. This amounts to a bounded zero-source heat trace and ordinary one-point bounds on fixed scaled real intervals. Only finitely large coefficients will be used. The zero-source spectral result below does not need these tilted trace tests.

**Two-product theorem.** Under these assumptions the time-smeared estimate is

$$
       \sup_{0\le u,v\le 2/(\Sigma V)}
                  |E^{\rm sm}_{uv}|\le C\Lambda_{\ast}^2 V .
 \tag{L2}
$$

One can use the physical sharp source under the contact test in §5. In particular (L2) does not assume that the mixed product $\Phi_1\Phi_1^\dagger$ is protected.

### How local chirality constrains the light spinor

For dyadic $r$ from one to $r_{\ast}$ comparable to a small fixed fraction of $L$, let $P_r$ average real spacetime translates with a smooth compact product probability kernel dilated by $r$. Use
$\Phi_{2r}=P_r\Phi_r,\ \Psi_{2r}=P_r\Psi_r$. The supports have radius at most $Cr$. Write $D=O_r(b)$ when

$$
        \|K_r^j D K_r^{-k(j)}\|\le C_j b,\qquad K_r=1+rH
$$

and similarly for adjoints. Only a fixed number of orders is needed in each argument. The constants and powers must be independent of $r,L$. Fixed products multiply bounds, and $Q_i,Q_i^\dagger=O_r(r^{-1/2})$ by (7).

An odd field of radius $C s$ and bound $O_s(b_s)$ transported from scale $s$ to $r\ge s$ by the intervening averages is

$$
                       O_r\big(b_s(s/r)^{3/2}\big).
 \tag{L3}
$$

For each common real time the spatial kernel has sup norm $O(r^{-3})$ and the anticommutator has overlap volume $O(s^3)$. Apply the proof of (18) and then average time. To commute powers of $rH$ through the convolution, put the time derivatives on the largest time kernel. Its order $j$ derivative costs $C_j r^{-j}$ in $L^1$. Input powers are absorbed by $K_r$ since $s\le r$. Intermediate probability convolutions do not enlarge these constants. At equal or comparable scales the original bound suffices. For an even field this proves the corresponding estimate without the factor $(s/r)^{3/2}$.

For either $\Xi=\Phi,\Psi$ and an offset $z$ of length at most $C_1r$, descent gives

$$
              \Xi_r(z)-\Xi_r(0)=\delta B_r(z),\qquad
                       B_r(z)=O_r(r^{-1/2}).
 \tag{L4}
$$

Indeed the translated initial odd descent field has averaged size $r^{-3/2}$ by (L3), and a path costs at most $C_1r$. Thus the difference is initially $O_r(r^{-1})$. All products below have the original order even when their smears overlap.

For either product $D_r E_r$ in (L1) the change in passing to the coarser scale is governed by

$$
 P_r(D_r E_r)-(P_r D_r)(P_r E_r)
  =\mathbb E_z[(D_r(z)-P_r D_r)(E_r(z)-P_r E_r)] .
 \tag{L5}
$$

Use (L4) on the first difference, subtract its own mean primitive and pass the charge through the closed second difference. The new primitive is $O_r(r^{-3/2})$ in a patch of radius $C r$. Each primitive at scale $2r$ thus equals the old averaged primitive minus this correction. Unroll the recursion before estimating. By (L3) each scale costs at most $C r^{-3/2}$ at the destination $r$. This first gives $O_r(r^{-3/2}(1+\log r))$ for the two primitives and $O_r(r^{-2}(1+\log r))$ for both defects in (L1).

We can remove the logarithm. The two defects give the same bound on $\Phi_r^3-I$ by multiplication. For spacelike separated translates $A,B$ of $\Phi_r$ with centers at distance $O(r)$, $D=B-A$ initially costs $O_r(r^{-1})$. As the fields commute,

$$
                  3A^2D=B^3-A^3-3AD^2-D^3 .
$$

Multiply by $A$ and use the bound for $A^3-I$. Thus $D=O_r(r^{-2}(1+\log r))$. For two arbitrary translates at the same range, compare each with a common third point spacelike to both smears. Choose $r_{\ast}/L$ small enough to allow these fixed multiples of $r$. The same improvement holds for $\Psi_r$ by the first defect. Redo (L5) with this improved second difference. The correction at $s$ costs $O_s(s^{-5/2}(1+\log s))$. The dyadic sum of $(1+\log s)/s$ converges. The unrolled estimate and the cubic comparison now give

$$
 \begin{split}
 Y_r,Z_r&=O_r(r^{-3/2}),\qquad
 \Phi_r^2-\Psi_r,\ \Phi_r\Psi_r-I=O_r(r^{-2}),\\
 \Xi_r(z)-\Xi_r(0)&=O_r(r^{-2}).
 \end{split}
 \tag{L6}
$$

The two passes use fixed products of smears and the unrolled sums. No growth of the number of energy powers with the number of averaging steps is needed.

For a commutator of two translates at this range, with adjoints allowed, subtract from each a different auxiliary translate spacelike to both originals and to the other auxiliary translate. The commutator is unchanged and is $O_r(r^{-4})$. At greater spatial separation than the causal range it vanishes. It follows that

$$
               \Phi_r^\dagger-\Psi_r=O_r(r^{-2}),\qquad
               [Q_\alpha,\Phi_r]=O_r(r^{-5/2}).
 \tag{L7}
$$

For the first assertion let $X=\Phi_r\Phi_r^\dagger$. Reordering gives $X^3-I=O_r(r^{-2})$. Positivity gives $\|(X-I)v\|\le\|(X^3-I)v\|$ on smooth vectors by factoring the difference of cubes. To commute $K_r^j$ through $X-I$, every positive-order scaled time derivative of $\Phi_r$ costs $O_r(r^{-2})$. Differentiate the last time kernel and subtract a fixed translate at the preceding scale using its zero-integral derivative and (L6). This proves the full smooth bound. Now use
$\Phi_r^\dagger-\Phi_r^2=\Phi_r^2(X-I)-(\Phi_r^3-I)\Phi_r^\dagger$.
For the second assertion in (L7) take the adjoint and use chirality of $\Psi_r$.

**A spectral consequence.** Put $A_r=W^{-1}\int\Phi_r(\mathbf x)d^3x$, $A=A_1$. Spatial averaging the odd variation in (L7) gains another factor $O((r/L)^{3/2})$ on the ground space. The temporal Fourier multiplier between $A$ and $A_r$ is bounded below in modulus by $1/2$ for energy transfer up to $c/r$, since the convolution is normalized and supported in $[-C r,C r]$. Thus on any unit ground vector $a$,

$$
 \sum_{\mathcal D}\|\mathbf1_{(0,e]}(H)\mathcal D a\|^2
       \le \frac{C}{W}\thinspace (e+1/L)^2,\qquad 0<e\le1 .
 \tag{L8}
$$

Choose $r$ comparable to $\min(1/e,r_{\ast})$ up to the fixed Fourier margin and use (18) at order-one energies. At (15), dyadic integration from the lower bound (16) gives $I_2=O(1+\log L)$. A point mass in a charged spinor probe with residue violating (L8) would falsify these assumptions if it had the stated overlap with the actual descendant. The raw spectrum of a baryon interpolator need not obey (L8).

### An estimate for heat traces with local insertions

We give details about the tilted traces because applying a positive spectral bound to a graded measure would invalidate the argument. Write $X_r=xA_r+yA_r^\dagger$, with $|x|,|y|\le5$. Let $Z$ be any convex combination of $X_s$ with $s\ge r$ and $K=tH-Z$ for $T\le t\le2T$. For a fixed number of insertions $D_j=O_r(b_j)$ and $a_j\ge0$, $\sum a_j=1$, we will use

$$
 \left|\operatorname{Tr}\Gamma e^{-a_1 K}D_1
                     \cdots e^{-a_n K}D_n\right|
                 \le C_n\prod_j b_j .
 \tag{L9}
$$

One insertion may require just $\|K_r^{-p}D_j K_r^{-p}\|\le C b_j$ at a fixed order $p$. In particular this covers $D_j=O_v(b_j)$ from a smaller scale $v\le r$. The constants can depend on fixed energy orders and their bounds.

Here is a proof. Let $A_\bullet$ be the spatial mean before the final unit-time convolution. A triangle as in (22) at any sufficiently large fixed coefficient, followed by rescaling, gives for every fixed $\epsilon>0$

$$
 |\langle w,A_\bullet w\rangle|
          \le\epsilon\langle w,(TH+C_\epsilon)w\rangle .
$$

By polarization, $A_\bullet$ between two factors $(TH+C_\epsilon)^{-1/2}$ has norm at most $2\epsilon$ (the usual bound by twice the numerical radius). This holds for real-time translates as well. Convexity at the three rotated sources gives $\operatorname{Tr}e^{-TH/2}\le C$.

Put $Z_j=K_r^j Z K_r^{-j}$. For a nonnegative integer $j$, expand the conjugation using
$\operatorname{ad}_{rH}^k(Z)K_r^{-k}$ for $0\le k\le j$ with binomial coefficients. Each commutator is a linear combination of time averages with $L^1$ costs bounded in terms of $k$ only. Differentiate the last time kernel at scale $s/2$ or the unit convolution for $s=1$. The inverse powers on the right are contractions commuting with $TH$. Negative powers follow by adjoints. Intermediate real powers follow by the three-lines bound on the same sandwiched operators since imaginary powers are unitary. By taking $\epsilon$ sufficiently small, on the finite list of orders we need,

$$
 |\langle w,Z_j w\rangle|
         \le \tfrac14 t\langle w,Hw\rangle+C\|w\|^2 .
 \tag{L10}
$$

All these arguments work with energy cutoffs.

Move energy powers through heat intervals by this conjugation. To see the cost, write $K^{(j)}=tH-Z_j$. For $a$ bounded below by a fixed positive number and at most one, the norm of $K_r^p e^{-aK^{(j)}}$ is bounded for any fixed $p$. Indeed $\|e^{-\zeta K^{(j)}}\|$ is bounded on $|\zeta-a|\le a/3$ by the lower bound on $\operatorname{Re}(\zeta K^{(j)})$ from (L10). Cauchy bounds $K^{(j)}e^{-aK^{(j)}}$, then $\operatorname{Re}K^{(j)}\ge3tH/4-C$ bounds $K_r^{1/2}e^{-aK^{(j)}}$. Split $a$ into a fixed number of pieces and iterate half powers by conjugation. Right powers follow by adjoints.

Start on the two sides of the possible two-sided insertion. Transfer the needed powers outwards through the adjoining factors, using the defining smooth estimates or their adjoints at each insertion. Absorb the two final powers in two short pieces at the opposite ends of a longest heat interval, together using at most one quarter of that interval. If the special insertion is absent start at any insertion. No power has to be absorbed on a shrinking interval. Use (25) and trace Hölder on the remaining conjugated heat factors of lengths $a_i'$, with exponents $(\sum a_i')/a_i'$ and the operator norm at zero length. Since $(3/4)\sum a_i'\ge9/16>1/2$, the zero-source ordinary trace suffices. This proves (L9).

For fixed $L$ one may first use the full local identities on the common smooth domain and then take limits of the energy compressions. The projection commutes with the charges. In replacing products of compressions by compressed smooth products, each error contains an intermediate $\mathbf1_{H>N}$, which costs at most $(1+rN)^{-1}$ for one extra energy power. Bound such traces by the proof of (L9). For the heat factors themselves compare nested cutoffs by extending each compressed perturbation by zero and using Duhamel, with the same extra power on the perturbation difference. The remaining free heat tail tends to zero by the ordinary trace bound. This justifies cyclicity and the insertions in the limit. One must not assert exact locality of the compressed fields.

### Closing the three equations on the largest scale

Let $r=r_{\ast}$ and put $M=A_r$. The spatial averaging at this last scale preserves (L6) and (L7). For offsets up to $L$ one can telescope a bounded number of steps of size $O(r_{\ast})$. In (L5) use the spatial average on the full torus and (L4), (L6). In particular

$$
 \begin{split}
  G_0=M^3-I&=\delta Y,\qquad Y=O_r(r^{-3/2}),\\
  [M,M^\dagger]&=O_r(r^{-4}),\qquad M^\dagger-M^2=O_r(r^{-2}),\\
  [Q_\alpha,M]&=O_r(r^{-5/2}),\qquad [Q_\alpha^\dagger,M]=0 .
 \end{split}
$$

For the cubic multiply the first product defect by the closed $M$ and add the second. For the commutator average the two local commutators with separate offsets.

Use $Z=X_r$ in (L9). In any such graded trace with a fixed number of other insertions $M,M^\dagger$, the insertion $G_0$ costs $O(r^{-4})$. Pass the conjugate charge from $Y$ around the trace. Each hit on a field costs $O_r(r^{-5/2})$, and a hit on a heat interval gives the same cost by Duhamel since the charge commutes with $H$. Multiply by the bound on $Y$. The adjoint works with the other charge. Put $D=MM^\dagger-I=O_r(r^{-2})$. Reordering gives

$$
  3D=G_0+G_0^\dagger+G_0G_0^\dagger-3D^2-D^3+O_r(r^{-4}) .
$$

Hence $D$ in the same traces also costs $O(r^{-4})$. Use
$M^2-M^\dagger=G_0M^\dagger-M^2D$ for the other reduction.

Moving $M$ through a heat interval inserts, up to sign and integration,

$$
  [tH-Z,M]=\tfrac t4\sum_\alpha
              \{Q_\alpha^\dagger,[Q_\alpha,M]\}-[Z,M].
$$

Pass the outer charge around the other factors again. The cost is $O(t r^{-5}+r^{-4})=O(r^{-4})$. The same holds for $M^\dagger$. These operations in the two Duhamel derivatives of $F=F_{t,r}:=\operatorname{Tr}\Gamma e^{-tH+X_r}$ give

$$
       (F_{xy},F_{xx},F_{yy})=(F,F_y,F_x)+O(L^{-4}) .
 \tag{L11}
$$

Along $(\lambda x,\lambda y)$ the column $(F,F_x,F_y)$ therefore satisfies a linear equation. Its matrix has rows $(0,x,y)$, $(y,0,x)$ and $(x,y,0)$, with forcing $O(L^{-4})$. Its initial data $(3,0,0)$ follow from the index and rotation. The reference $B$ solves the unforced equations. Integrating on $0\le\lambda\le1$ proves $F_{t,r_{\ast}}=B+O(1/V_t)$ in reference units.

### What cancels between periods

Returning to unit smearing a scale at a time costs a logarithm in a single trace. Its coefficient can be followed. At $r<r_{\ast}$ put

$$
 \begin{split}
 Z_\theta&=(1-\theta)X_r+\theta X_{2r},\qquad
 Y'=\int f_r(u')\thinspace du'\int_0^{u'}X_r(v')\thinspace dv',\\
 O_{r,\theta}&=iW[Z_\theta,Y']
          =x^2 D^{++}+xy D^{+-}+y^2 D^{--}.
 \end{split}
$$

Here $f_r$ is the temporal kernel of $P_r$, the argument $v'$ denotes real-time translation and the spatial average absorbs the spatial kernel. Since $\partial_\theta Z_\theta=i[H,Y']$, cyclicity as in (29) yields

$$
 F_{t,2r}-F_{t,r}
       =\frac1{V_t}\int_0^1
             \operatorname{Tr}\Gamma e^{-tH+Z_\theta}O_{r,\theta}\thinspace d\theta .
 \tag{L12}
$$

Each coefficient $D^{ij}$ is a spatial mean of a local field $O_r(1)$. The commutator is $O_r(r^{-4})$ by the auxiliary spacelike translates in (L7), the relative spatial volume is $O(r^3)$ and the time integration costs $O(r)$. These coefficients are **identical for both periods**.

We can replace $Z_\theta$ in the inserted trace by $X_{r_{\ast}}$ at cost $O(r^{-2})$. Move through the intervening scales by Duhamel. Each change $X_{2s}-X_s=O_s(s^{-2})$ by (L6). In (L9) keep $D^{ij}$ in the two-sided slot and sum the dyadic costs. To evaluate the last trace with a coefficient $D'$ inserted, use the three functions

$$
       \operatorname{Tr}\Gamma e^{-tH+\lambda X_{r_{\ast}}}M^j D',
                   \qquad j=0,1,2 .
$$

Move the differentiated $X_{r_{\ast}}$ through the adjoining heat to the left of $M^j$, without crossing $D'$. The error is $O(r_{\ast}^{-2})$ by (L9) and the scaled time derivative estimate following (L7). Use $M^\dagger=M^2+O_{r_{\ast}}(r_{\ast}^{-2})$, $M^3=I+O_{r_{\ast}}(r_{\ast}^{-2})$ in smooth norms. This gives the same cyclic system as in (L11), now to this weaker precision.

Write $\tau_t(D')=\operatorname{Tr}\Gamma e^{-tH}D'$. For $D'=D^{+-}$ the initial column is $(\tau_t(D'),0,0)$ by discrete symmetry. For $D^{++}$ all three initial values vanish. Each same-chirality commutator of translates is exact by (L4), since it is the commutator of the first factor with the closed difference of the two, and the extra powers of $M$ are closed. For $D^{--}$ use the system with $(M^\dagger)^j$ and interchange $x,y$. The corresponding initial data also vanish. Thus

$$
 \begin{split}
 F_{t,1}&=B(x,y)\left(1+\frac{xy}{V_t}c_{t,L}\right)+O(1/V_t),\\
 c_{t,L}&=-\frac13\sum_{r<r_{\ast}}\int_0^1\tau_t(D^{+-}_{r,\theta})\thinspace d\theta ,
                       \qquad |c_{t,L}|\le C(1+\log L).
 \end{split}
 \tag{L13}
$$

The errors inside (L12) are summable because $\sum_r r^{-2}$ is a dyadic sum.

There is one more gain. For $D'$ an even spatial mean as above, the unperturbed graded identity gives

$$
    -4\partial_\beta\tau_\beta(D')=
      \sum_\alpha\operatorname{Tr}\Gamma e^{-\beta H}
                            Q_\alpha^\dagger[Q_\alpha,D'] .
$$

The odd local commutator has bound $O_r(r^{-1/2})$. Its spatial mean gains $(r/L)^{3/2}$ by the proof of (L3), with time derivatives on the already smooth field. The remaining charge costs $O(T^{-1/2})$ on the ordinary heat for $T\le\beta\le2T$. For example take a trace in an energy basis, pay the fixed input powers of $1+rH$ out of $e^{-TH/2}$ along with $\sqrt H$, and use the bounded ordinary trace at $T/2$. Integrating gives

$$
       |\tau_{2T}(D')-\tau_T(D')|
                \le C\sqrt T\thinspace r^{-1/2}(r/L)^{3/2}
                \le C' r/T .
 \tag{L14}
$$

The sum of these bounds is finite uniformly in $L$, so $|c_{T,L}-c_{2T,L}|\le C$. On the fixed complex neighborhood used for (27), the two log corrections in $E^{\rm sm}$ now total

$$
          \frac{2xy}{V}(c_{T,L}-c_{2T,L})+O(1/V)
$$

with $x=\Sigma V u,\ y=\Sigma V v$ and the doubled arguments at $2T$. The squared log-expansion error $O((1+\log L)^2/V^2)$ is harmless. Cauchy and restoration of units prove (L2).

For this estimate a single local cubic suffices when it holds for $\Phi_1$ with these smears. Take $\Psi_1=\Phi_1^2$ and obtain its descent by the product rule. The matter proposal gives the independent baryon representative in (L1) and the spinor overlap test (20). The theorem shows exactly which additional estimates make this algebra quantitative. Smooth infinite-volume pure-vacuum clustering by itself supplies neither the torus ordinary trace test nor the uniform local primitives.

## 5. Prescription changes, contacts and the Majorana sign

The first comparison changes the chiral representative. The second undoes the smearing. They require separate estimates even when the chiral classes agree.

### Switching between the gluino and lepton representatives

For two unit-time smears $A_0,A_1$ with the same $C$, take $A_\theta=(1-\theta)A_0+\theta A_1$ and the same linear interpolation of their adjoints. Equation (19) gives the common compression for the two indicated representatives. In (21) use 80 in place of 20 for each endpoint. Then (23) is uniform for complex $\theta$ with $|\theta|+|1-\theta|\le4$, including a fixed open neighborhood of $[0,1]$. Indeed split the Hermitian source coefficients between the two triangles, with weights proportional to $|1-\theta|,|\theta|$. On the whole bidisc their sum in absolute value is at most 20. Both triangles have inradius 40, so the same form estimate (22) holds. The adjoint blocks of the analytic interpolation are bounded by the endpoint estimates and (20). The compressed exponential is independent of $\theta$. Cauchy in $\theta$ now bounds the **total absolute variation** of the smeared period cost along this switch by $O(1/(\Lambda_{\ast}T))$ in the weaker case. The stronger rate applies if the two endpoint inverse moments and the odd trace have the stronger bounds.

This gives a use for the extra lepton operator even when it is a poor interpolator for any one baryon. It provides an independent positive spectral test and a controlled change of small perturbation under the stated assumptions. If the primed singlet of [fourth color, §6](fourth-color.md) is exactly free with canonical action, the **sharp** linear source for $-\mu_u m_s N_u/y_\ell$ even gives the same period cost as the one for $m_s M_{ss}$. The extra free complex scalar of mass $|\mu_u|$ integrates out by completing the constant-mode square and multiplies the partition function by $\exp(V_t uv |m_s/y_\ell|^2)$. This cancels exactly. This control has no dynamical lepton mixing.

### Restoring the local mass

At fixed spatial volume a compact real-time average at first order has the same expectation as the original field. At second order the change is local because of a commutator. For smooth even $A,B$ let

$$
 J_t(A,B)=\int_0^t
     \operatorname{Tr}\Gamma e^{-(t-\tau)H}A e^{-\tau H}B\thinspace d\tau.
$$

With $A(u')=e^{iu'H} A e^{-iu'H}$ we have

$$
     \partial_{u'} J_t(A(u'),B)
           =i\operatorname{Tr}\Gamma e^{-tH}[B,A(u')] .
 \tag{28}
$$

Integrate the imaginary-time derivative of the integrand and use even cyclicity at the ends. Compare [Kubo, §3, (3.9)](https://courses.physics.ucsd.edu/2020/Fall/physics210b/Kubo_Linear%20Response%20Theory.pdf#page=7). For two local fields outside a fixed spatial patch containing the causal reach of the smears this change vanishes. The argument is for regulated products or their matched extensions through coincidence.

For the whole square the following local test suffices. At a cutoff let $X_0$ be the sharp spatial source $x A+y A^\dagger$, and $X_1$ its normalized compact average under real-time translations generated by $H$ before the source is added. In this paragraph the subscript labels the time resolution of a single representative. Put

$$
 X_\theta=(1-\theta)X_0+\theta X_1,\qquad
 Y=\int f(a')\thinspace da'\int_0^{a'} X_0(s)\thinspace ds .
$$

Then $\partial_\theta X_\theta=i[H,Y]$. Write
$F_\theta=e^{V_t c_\theta(u,v)}\operatorname{Tr}\Gamma e^{-tH+X_\theta}$, with the normalization common to both periods. Cyclicity of the commutator with $tH-X_\theta$ gives the exact formula

$$
 V_t\partial_\theta\log F_\theta
    =iW\langle[X_\theta,Y]\rangle^g_\theta+
                          V_t^2\partial_\theta c_\theta .
 \tag{29}
$$

The expectation is normalized. In position space the first term is the integral of a commutator of two **local densities** over the relative spatial coordinate and the displayed real-time intervals. For example, with $X_\theta=W^{-1}\int X_\theta(\mathbf x)d^3x$, it is

$$
 i\int f(a')\thinspace da'\int_0^{a'}ds\int d^3x\thinspace 
       \langle[X_\theta(\mathbf x),X_0(\mathbf0,s)]\rangle^g_\theta .
$$

Use the unperturbed real-time evolution there. The integration extends only over fixed physical separations by causality. A lattice regulator without strict causal support needs a bound on the integrated leakage. A nonlinear source or a transfer Hamiltonian differing from this additive implementation requires its additional derivative times $V_t$ in (29).

**Contact test.** Require the absolute right side of (29) integrated in $\theta$ to be at most a constant on a complex neighborhood of $[0,4]^2$ wherever $|F_\theta|\ge1$, uniformly in the cutoff and large boxes. Require matching of the two endpoint traces there, with the unit-smear endpoint as controlled in §4. Integrating from it costs $C/V_t$ in the log in reference units. For sufficiently large $T$ shrink the neighborhood so $|B|\ge 5/2$. This cost prevents a first crossing of modulus one. Holomorphic endpoint convergence and Cauchy then give a scaled $O(1/V_t)$ change in the mixed log derivative, preserving both rates in (27). On the real mass ray alone the same local test gives the **starting value** without complex differentiation. This argument identifies the remaining comparison through the contact. No assertion of uniform bare equal-time norms is needed.

For $k$ insertions of a dimension-three operator a power-counting extension through a common diagonal can require operators of dimension at most $3k-4(k-1)=4-k$, counting derivatives on delta functions. Only the identity is available at dimension at most two in the pure gauge–gluino system. In a matter model there are further possibilities, including scalar bilinears. The same analysis applies at subdiagonals. Only identical scalar terms $V_t c(u,v)$ cancel automatically. Source calibration and field-dependent counterterms must be transported with the whole product. See [the Wilson supercurrent variation, (2.6), (2.13)–(2.26)](https://arxiv.org/pdf/1209.2473#page=8) for the distinction between separated and integrated identities.

### What the fermion integral measures

For a fixed orientation $W_f=\operatorname{Pf}(C_{\rm cc}D)$, differentiation of $W_f^2=\det(C_{\rm cc}D)$ away from zeros gives

$$
 (\log W_f)_u=\tfrac12\operatorname{Tr}D^{-1}D_u,\quad
 (\log W_f)_{uv}=\tfrac12\operatorname{Tr}
       (D^{-1}D_{uv}-D^{-1}D_vD^{-1}D_u).
$$

The susceptibility includes the mean of the second term and the covariance of the two first terms. Include variations of any other part of the weight as well. At a zero use the unnormalized Pfaffian polynomial. A configuration with zero probability under the massless weight can contribute after zero modes are saturated by differentiation.

In a chiral convention with mass factors $2u,2v$ a nonzero paired mode contributes $\lambda^2+4uv$, with one $\lambda>0$ per adjoint Kramers pair. To see the power, pair opposite chiralities, take the determinant on each two-dimensional block and then the Majorana square root of the doubled factor. Each chiral zero pair contributes its own mass. For a smooth untwisted unit of topological charge the excess number of zero pairs is three. A chiral axis leaves the nonzero modes massless. At the origin the invertible zero-winding part of the mixed derivative is $4\langle\sum'\lambda^{-2}\rangle$ before subtraction. This is the normalization of the leading microscopic result $(\Sigma V_t)^2/4$ in [Smilga and Verbaarschot, (2.10)–(2.12), (4.18)](https://arxiv.org/pdf/hep-th/9404031#page=8). Their massive-branch description cannot bound its own finite-size error. A Wilson regulator needs a separate mass subtraction and sign analysis. The spin and flux projection in the [small twisted torus calculation](https://arxiv.org/pdf/2509.00157#page=16) would need a further comparison to the full untwisted box.

## 6. A pole that is light on the scale of the box

Here is a test of the distinction between the extensive and little-oh assertions. Give each of the three branches a vacuum $\Omega$ and a massive chiral multiplet with common excitation energy $d$. Use two fermionic oscillators with $Q_\alpha=\sqrt{2d}\thinspace c_\alpha^\dagger$ on that multiplet and zero charge action on $\Omega$. Denote the two scalar states at levels zero and two by $b_0,b_2$. Assign weights $2,1,0$ to levels zero, one and two. Let the discrete rotation also cycle the branches so that the diagonal matrix $U_b$ with entries $\omega^k$ has weight two. Put

$$
 A=U_b\otimes I+
       \frac{I\otimes|b_0\rangle\langle\Omega|
            +U_b\otimes|\Omega\rangle\langle b_2|}{\sqrt{2dW}} .
$$

The return from the top scalar needs the branch phase because that scalar and the vacuum both have weight zero. This phase and its conjugate cancel in the characteristic polynomial. The displayed $A$ has both required commutations, $C=U_b$ and $P_0[A,A^\dagger]P_0=0$. Each charge derivative is bounded by $C'/\sqrt W$. The second transition balances the first. The nilpotent fluctuation is exact for a conjugate charge. It commutes with both conjugate charges and has no ground compression, so on its positive-energy input or output use the oscillator contracting homotopy.

The even matrix has one dark scalar at energy $d$ and a two-dimensional characteristic factor. Subtract the two odd spins to get exactly

$$
 F_t=B(x,y)\left[
    2e^{-td/2}\cosh\sqrt{(td/2)^2+xy/(dW)}
                         -e^{-td}\right].
 \tag{30}
$$

In the units of §2 the mixed log response beyond the reference at zero is $(1-e^{-td})/(tW d^2)$. Equation (11) gives

$$
 \frac{E_{uv}(0,0)}{(\Sigma V)^2}
     =-\frac{2(e^{-Td}-e^{-2Td})}{TWd^2}.
 \tag{31}
$$

For $d=6/T$ the odd probability at $T/2$ is $2e^{-3}/(1+4e^{-3})<1/5$. The real source in (21) is bounded as $T$ grows. The error in (31) is a nonzero constant times $T^{-2}$, so the unscaled susceptibility is of order $T^6$. Here $I_2=12/d^2$. The finite family satisfies the matrix tests used for the weaker estimate and fails the stronger inverse-moment test. It has no spatial field algebra. No such pole has been assumed in the interacting theory.

The [matrix control](../controls/baryon_charge.py) also uses two multiplets of different masses with a rotation of the two spinor probes. It compares the Gram projection onto one or both probes and verifies (11) and (13) directly. Assigning a single mass to a mixed direction discards the relative weights.

## 7. A positive test after breaking

The starting argument uses exact supercharges only at the reference. Can the proposed mildly broken action replace a sign assumption on (4)? We first exhibit a failure, then give a sufficient estimate in ordinary thermal quantities.

### The graded sign can be wrong even when every gap is nondecreasing

Add one [eight-state chain](composite-charge.md) at energy $M>0$ to an even vacuum. Raise the two spinor endpoint energies to $M+s$ and leave the four intermediate states at $M$. The partition function is

$$
 Z_t^g=1+4e^{-tM}(1-e^{-ts}),\qquad
 \left.\frac{dP^g}{ds}\right|_{s=0}=8T e^{-TM}(1-e^{-TM})>0 .
$$

The spinor modes stop cancelling the two meson spins. One can tensor this example with any vacuum reference. No positivity argument for that reference fixes the sign on the remaining path.

For the same Hamiltonian at a switch to antiperiodic time let $p_t$ be the physical ordinary odd probability. If $p_T,p_{2T}<1/2$ the cost of the switch is exactly

$$
 P^+-P^g=\log(1-2p_{2T})-2\log(1-2p_T)
                          \le -2\log(1-2p_T).
 \tag{32}
$$

Include it once. Equation (15) at the origin alone does not give a small switching cost at positive mass.

### Two orientations remove the common shift

Consider any point on a physical path with a positive ordinary thermal trace. Use the complete spectrum on the spatial torus and thermal probabilities $\pi_i=e^{-TE_i}/Z_T^+$. Put $p_o=\sum_{i\ {\rm odd}}\pi_i$ and $\pi_{\ast}=\max_i\pi_i$. Consider two columns of bounded odd maps $V_{\pm,a}$ taking even states to odd states. They can come from the two orientations of a mixed current, with the index $a$ resolving spin and any orthogonal output channels. One useful normalization is the polar part of each column $B_\pm$, that is, $V_\pm=B_\pm(B_\pm^\dagger B_\pm)^{-1/2}$ with zero on the kernel. Finite tests must retain the small singular values or account for discarded directions. We allow any contractions $V_\pm^\dagger V_\pm\le I_e$.

For each orientation allow a rank-at-most-one even projection $L_\pm$ with $L_\pm\le I_e-V_\pm^\dagger V_\pm$. Define the uncovered weights and the reverse strengths by

$$
 \begin{split}
 k_\pm&=\operatorname{Tr}\rho_T(I_e-L_\pm-V_\pm^\dagger V_\pm),\\
 r_\pm&=\sum_{a,j\ {\rm odd}}\pi_j\langle j|V_{\pm,a}V_{\pm,a}^\dagger|j\rangle,
 \qquad \rho_T=e^{-TH}/Z_T^+ .
 \end{split}
 \tag{33}
$$

The index $a$ is unrestricted in the sum, only $j$ is odd. If the columns are isometric except for one direction each, $k_\pm=0$. The exceptional direction need not be identified with the vacuum in advance. With two spin components $r_\pm\le2p_o$. If the rank assumption fails, $k_\pm$ is a real cost. In particular a tower of gauge states on which the composite current vanishes cannot be ignored.

For each orientation use the transition weights $\pi_i\sum_a|\langle j|V_{\pm,a}|i\rangle|^2$, even $i$, odd $j$. Denote their sums by $g_\pm$, and their normalized means of $E_j-E_i$ by $\delta_\pm$. A zero sum gives the bound $1-\pi_{\ast}\le p_o+k_\pm$ directly. Otherwise let

$$
     \eta=p_o+\frac{k_++k_-}{2}
      +\sqrt{\frac{(k_+-k_-)^2}{4}
                       +r_+r_- \exp\{T(\delta_++\delta_-)\}} .
 \tag{34}
$$

Then

$$
              1-\pi_{\ast}\le\eta,\qquad P^+\le-2\log(1-\eta)
                        \quad\text{if }\eta<1 .
 \tag{35}
$$

**Proof.** Each lost rank-one weight is at most $\pi_{\ast}$. Thus $g_\pm\ge1-\pi_{\ast}-p_o-k_\pm$. Multiplication of each transition weight by $\exp[-T(E_j-E_i)]$ changes its input probability to the output probability. Consequently $r_\pm\ge g_\pm e^{-T\delta_\pm}$ by Jensen. Multiply the two upper bounds on $g_\pm$ and solve the quadratic when both lower bounds are positive. Otherwise (34) already suffices. Finally $e^{-P^+}=\sum_i\pi_i^2\ge\pi_{\ast}^2$. This uses no graded spectral sign or dominance of a particular pole.

The means are commutator readings,

$$
 \delta_\pm=g_\pm^{-1}\sum_a
       \operatorname{Tr}\rho_T V_{\pm,a}^\dagger[H,V_{\pm,a}] .
$$

They can also be extracted from the logarithmic slope at zero of the corresponding normalized Euclidean correlations. For any proposed common shift $\mu$ the mean shifts $+\mu,-\mu$ cancel in their sum. For example, on the eight-state chain restrict the input to the four meson spins. Divide the raising and lowering maps by $g$ of [the rest algebra](composite-charge.md#4-closure-with-identical-quarks). Both columns are isometries on that space. The mean shifts sum to

$$
       B+l-2\frac{P e^{-TP}+3V' e^{-TV'}}
                         {e^{-TP}+3e^{-TV'}} ,
$$

where $B,l,P,V'$ here denote the two spinor, pseudoscalar and vector energies. At large $T$ the lower meson dominates. A close match of mass centroids alone can therefore be misleading. A nonzero pole admixture affects the weights and the mean shifts in the same experiment. If one orientation has better control, the individual bound $1-\pi_{\ast}\le p_o+k_\pm+r_\pm e^{T\delta_\pm}$ also follows.

The estimate requires actual coverage. As a check tensor an arbitrary neutral spectrum with a two-state spectator of energies $0,m$. Let both trial columns simply create the spectator. They are isometries on the even space, $g_\pm=1-p_o$, $r_\pm=p_o$ and $\delta_\pm=m$. Then $\eta=1$ with $k_\pm=0$. Making a baryonic spectator arbitrarily heavy provides no spurious proof about the neutral sector. Similarly, a physical pole carrying only a small fraction of a column does not fix a mean shift.

### An integrable upper bound for the period response

At a differentiable point on an ordinary path put $w_i=\dot E_i$, diagonalizing the compressed derivative in every degenerate eigenspace. Define $\mathcal V=\sum\pi_i(w_i-\sum\pi_j w_j)^2$. Equivalently use the variance of the energy-diagonal part of the full $\dot H$. Removing the common scalar shift is exact. With $\mathcal P=\sum_i\pi_i^2$,

$$
 \frac{dP^+}{ds}
   =\frac{2T}{\mathcal P}\operatorname{Cov}_{\pi}(w_i,\pi_i),
 \qquad
 \left[\frac{dP^+}{ds}\right]_+
       \le 2T\thinspace \frac{\sqrt{\eta\mathcal V}}{1-\eta} .
 \tag{36}
$$

Indeed the $2T$ probabilities are $\pi_i^2/\mathcal P$. The variance of $\pi_i$ under $\pi$ is bounded by the squared deviation from $\pi_{\ast}$, at most $\pi_{\ast}^2(1-\pi_{\ast})$. Apply Cauchy and (35). The bound on variance can use any larger quantity, for example a controlled ordinary second moment of the centered matched insertion. A divergent equal-time variance must not be used in the continuum. For continuous paths require absolute continuity of the logs and integrability of this majorant.

A more selective version applies if $\eta\le(3-\sqrt5)/2$. Every excited probability is then at most $1-\pi_{\ast}\le\pi_{\ast}^2\le\mathcal P$. Subtract the top-probability slope $w_{\ast}$, which is the lowest-energy slope, and keep only decreasing separations. This gives

$$
 \left[\frac{dP^+}{ds}\right]_+
     \le 2T\sqrt{\eta\sum_{i\ne *}\pi_i[w_{\ast}-w_i]_+^2}.
 \tag{37}
$$

Only a **thermal** slope budget is needed. No assumption about the sign of every level separation is made. Neither (36) nor (37) follows from the observed masses in a few channels. At an endpoint where the comparison to pure gauge is already controlled, $\eta\le1-\sqrt{19/20}$ would suffice directly in (35), before any additional endpoint error. This is an alternative to integrating the entire path.

## 8. Matching and the disappearance of odd states

### Keep the physical target fixed

A possible path starts with the three-flavor $\mathcal N=1$ core in [the fourth-color calculation](fourth-color.md), increases the matter masses and then removes the gluino. One can instead start with pure SYM when no matched matter probe is available. The cubic relation has to be in the actual auxiliary theory used at the start. In the matter theory require the trace and contact estimates independently of the finite holomorphic vacuum count. In an $\mathcal N=2$ origin the extra Higgs modulus, the induced quartic and the additional finite-adjoint branches of [§7A](fourth-color.md#7a-a-second-parent-with-two-supersymmetries) prevent immediate use of a three-state trace. Those steps are unnecessary for (23).

For supersymmetric, full-rank matter masses let $\Lambda_{1,3}$ denote the three-color scale with three flavors. In a common holomorphic convention

$$
 \Lambda_{\rm SYM}^9=(m_u m_d m_s)\Lambda_{1,3}^6 .
$$

The conventional perturbative beta coefficients for one adjoint Majorana and for pure gauge are $9,11$ respectively in $-g^3/(16\pi^2)$, from [Harlander, Mihaila and Steinhauser, (14)](https://arxiv.org/pdf/hep-ph/0509048#page=8). In the hierarchical window with the quark multiplets already heavy and $\Lambda_{\rm YM}\ll M_g\ll a^{-1}$, the leading-log gluino threshold gives

$$
        \Lambda_{\rm YM}^{11}=M_g^2\Lambda_{\rm SYM}^9,\qquad
         d\log\Lambda_{\rm SYM}/d\log M_g=-2/9 .
 \tag{38}
$$

This is at fixed target scale. Finite conversion between holomorphic and canonical schemes is required before combining the two formulas. If the matter multiplets are split across the gluino threshold, run through the actual individual thresholds. In particular a vectorlike flavor pair contributes $2/3$ from its Dirac fermion and $1/3$ from its two complex scalars at one loop, in the same normalization. In the Wilson convention of [matching](matching.md), the leading derivative above the isolated gluino threshold at fixed $a,\Lambda_{\rm YM}$ is $d\beta/d\log M_g=6/(4\pi^2)$. Add the runs of slope $27/(4\pi^2)$ above the threshold and $33/(4\pi^2)$ below it.

At each regulator calibrate the chosen infrared gauge scale to the returning history. Along a path with $S_g=\beta S_{\rm plaq}+\sum_j c_j O_j$, the insertion for (4) includes

$$
 \frac12\operatorname{Tr}D_{\rm adj}^{-1}\dot D_{\rm adj}
  +\sum_f\operatorname{Tr}D_f^{-1}\dot D_f
  -\dot\beta S_{\rm plaq}-\sum_j\dot c_j O_j
  -\partial_s I_{\rm other}.
 \tag{39}
$$

This display assumes independent quadratic fermions after other integrations permit the factorization. For Yukawa mixing use the full skew matrix and its insertions, or differentiate the joint integral. Include the critical-mass and source tunings. The same full response defines $\dot H$ when the ordinary formula is applicable. [The integral method, (2.7)–(2.11)](https://arxiv.org/pdf/1007.2580#page=10) compares matched bare parameters on different time lengths. Leading-log matching, or constancy of the renormalized gauge scale by itself, gives no bound on (39).

### A necessary cost for a pole interpretation

At the very heavy Wilson end the winding terms are much smaller than the absolute estimate used in G11. On each gauge field all hopping traces of length $j<n$ are independent of the temporal spin sign. Using the remainder of the series for both signs gives

$$
 \left|\log W_{\rm per}-\log W_{\rm anti}\right|
       \le \frac{4d_A N}{n}\frac{\rho^n}{1-\rho}.
 \tag{40}
$$

The positive gauge integrals obey the same log comparison. Each independent Wilson Dirac flavor contributes the same bound with $2d_F$ in place of $d_A$, its own $\rho_f$ and $d_F=3$. This is an estimate on the gauge integrals. Whenever both integrals are traces of a common Hamiltonian with the same scalar normalization, (40) bounds $p_o$ by half its right side, since $1-2p_o=Z^g/Z^+$. Any light lepton factors must be separated or included first.

Suppose along a final segment $P^+\ge p_{\min}>0$ at the fixed physical $T$, and put $a_0=1-e^{-p_{\min}/2}$. Then $1-\pi_{\ast}\ge a_0$. With $n_\pm$ output components, the individual bound after (35) requires

$$
    \delta_\pm\ge\frac1T\log
       \frac{a_0-p_o-k_\pm}{n_\pm p_o}
 \tag{41}
$$

when the numerator is positive. If both missing weights stay below $a_0/2$, the two mean shifts must **both** grow as $p_o\to0$. For fixed component counts and $\rho\le1/(12n)$ (40) forces growth at least of order $n\log n/T$. A uniform hadronic mass difference between the two orientations cannot do this. Either the charge loses coverage or its breaking ceases to be mild before full decoupling.

Why consider a strictly positive $p_{\min}$? On a nontrivial selected hierarchy with a finite positive spectral point, the ordered lower limit of $P_{\rm YM}$ at fixed $T$ cannot vanish under [the general one-box implication, (5)](box-purity.md#2-a-rate-as-a-function-of-one-measured-number). Otherwise one could take the initial $w_0$ arbitrarily small and obtain every finite lower bound on the same positive spectrum, since $B(w_0)\to1$ in the notation of that argument. Thus (41) matters even when the target upper bound is true. To transfer this reasoning along a final extraction take, for example, $\rho=o(1/n)$ so the endpoint error in §1 vanishes. No numerical lower bound on $p_{\min}$ has been assumed in the sufficient test.

### A different last step with both kinds of color matter

The following cutoff result isolates the effect of odd winding on the Wilson part of the path. It applies to the actual Haar integration with the stated action. By this point the extra bosonic fields and any nonquadratic couplings have already been removed or separately compared. We derive it because a heavy baryon probe includes fundamental lines, while the pure gluino carries adjoint color. A bound on one sign of the latter alone does not control the former.

Use a fixed list of unimproved Wilson matrices $D_i=1-\rho_i H_i/8$ with temporal sign or, for the fundamental Dirac fields, a unitary temporal phase. Unit spatial periods for the spin signs are understood in the periodic reference. Let $\nu_i=1$ for an adjoint Majorana field and $2$ for a fundamental Dirac field. Write $W_f$ for the product of Pfaffians and determinants normalized at zero hopping. Put $B_0=1+\beta$ with $c_-\log n\le\beta\le c_+\log n$, $0<c_-<c_+$ fixed, and

$$
 \begin{split}
 J&=\lceil(1+\log n)^4\rceil,\qquad
 p_J(y)=\log9-\sum_{j=1}^J(1-y/9)^j/j,\\
 C_J&=\sum_i\frac{\nu_i}{4}
                 \operatorname{Tr}p_J(D_i^\dagger D_i).
 \end{split}
 \tag{42}
$$

Use the same $J$ on both periods. All loop lengths are at most $2J<n$ eventually. Thus $C_J$ is independent of every indicated temporal twist. For example fundamental lines twisted by the imaginary baryon chemical potential carry a factor $e^{i\phi/3}$ at a positive crossing and its inverse at a negative crossing. Only net winding sees $\phi$.

**Wilson comparison.** There is a $\delta>0$ such that throughout $0\le \rho_i\le1+\delta/(16B_0)$ and $0\le\lambda\le1$,

$$
 \begin{aligned}
 Z_f&=\int e^{-\beta S_{\rm plaq}-\lambda C_J} W_f\thinspace dU,\quad
 Z_c=\int e^{-\beta S_{\rm plaq}+(1-\lambda)C_J}\thinspace dU ,\\
 \left|\log\frac{Z_f}{Z_c}\right|
       +\sum_z\left|\partial_z\log\frac{Z_f}{Z_c}\right|
       &\le C_A n^{-A}\qquad\text{for every fixed }A>0 .
 \end{aligned}
 \tag{43}
$$

Here $z$ ranges over the real $\rho_i,\beta,\lambda$. Both integrals are positive on the tail. With $\lambda=0$ this estimates the response of the full fermions by a local gauge action. With $\lambda=1$ and the returning gauge coefficient the variation of $P$ to zero hopping along a path of polynomially bounded total parameter variation vanishes faster than any power of $1/n$. At zero hopping a scalar proportional to site count cancels. Turning on $\lambda$ costs $-\dot\lambda C_J-\lambda\dot C_J$ in (39). This cost is in the positive law $Z_c$. Discarding it would discard the remaining gauge problem.

**A one-link estimate.** In the law of $Z_c$, conditional on all other links, let $U$ denote the selected link. For either unitary color representation $R_i$ and a vector $v$ of norm at least $1/3$,

$$
       \Pr\{\|R_i(U)v-w\|\le h\mid\text{others}\}\le C\sqrt{B_0}\thinspace h .
 \tag{44}
$$

To verify this under the long polynomial in (42), note $\|D_i\|\le1+\rho_i<3$ and
$p_J(y)-\log(y+9/J)$ is increasing on $[0,9]$ with oscillation $\sum_{j=1}^J1/j-\log(J+1)<1$. Use $(1-x)^J\le1/(1+Jx)$ for its derivative. Changing a single link changes each $D_i^\dagger D_i$ by bounded rank. Eigenvalue counts above any cut therefore change by at most this rank by min–max. Integrate the counts against the increasing function. The conditional density is within constant factors of the normalized law proportional to

$$
 e^{\beta F(U)}
   \left[\prod_i \det(D_i^\dagger D_i+9/J)^{\nu_i}\right]^{(1-\lambda)/4},
$$

where $F$ is the [sum of six staples](local-variance.md). Its second derivatives in fixed group directions are bounded. The positive bracket is a polynomial of bounded degree in the link since only a bounded set of rows can depend on it. Its coefficients need no lower bound.

Choose a finite spanning set of generators $X$ of $\mathfrak{su}(3)$ with $e^{2\pi X}=1$. Some $X$ has $\|dR_i(X)v\|\ge c\|v\|$ by compactness and absence of an invariant vector in either representation. Along $Ue^{isX}$ the normalized orbit has speed bounded below and bounded acceleration. Break one period into a fixed number of short arcs with chord distance bounded below by a constant times parameter distance. Thus the event uses length $O(h)$ on every circle.

On the same circle the bracket is a nonnegative trigonometric polynomial of bounded degree $d'$. Start at a maximum of the comparison density and take an arc of length $B_0^{-1/2}$ in the direction in which $F$ has nonnegative derivative. The exponential stays at least a constant times its value at the start. On at least half the arc the polynomial also stays above a fixed fraction of its value there. Otherwise select $2d'+1$ points of the small-value set separated by a fixed fraction of the arc length. Interpolate the polynomial times $e^{id's}$ as a polynomial of $e^{is}$. The Lagrange coefficients at the start are bounded by constants depending only on $d'$ by the chord bounds. A sufficiently small fraction is impossible. The normalized density along the circle is therefore bounded by $C\sqrt{B_0}$. Integrate by Haar invariance to obtain (44).

**Almost parallel fields.** Divide each side into intervals of $b$ through $2b$ sites for $b=\lceil\sqrt{B_0}\rceil$, placing all seams outside the interiors. On a resulting box $D$ with $M$ sites let $\mathcal L_{i,D}$ be the covariant graph Laplacian with crossing links dropped. Then

$$
     \Pr_{c}\{\min\operatorname{spec}\mathcal L_{i,D}\le \delta/B_0\}
                             \le e^{-c M},\qquad M\asymp B_0^2 .
 \tag{45}
$$

This Neumann comparison concerns the non-Abelian Wilson law. For a different scalar flux problem compare [Nakamura, Theorems 1–2 and §3](https://doi.org/10.1007/PL00001016). A single adjoint holonomy always has invariant directions. We test many links against one proposed parallel field.

Condition on a spanning tree and choose vertex frames making the tree links identity. On the event in (45) there is a vector field $v_x$ with $\sum_x\|v_x\|^2=M$ and, for $h=\sqrt{\delta/B_0}$,

$$
        \sum_{\langle xy\rangle\subset D}
             \|v_x-R_i(U_{xy})v_y\|^2\le M h^2 .
$$

The field of lengths obeys the same gradient bound by the triangle inequality. The scalar Neumann Poincaré constant is at most $Cb^2$, by the one-dimensional eigenvalues $2-2\cos(k\pi/m)$ on $m$ sites and tensorization. Thus the length variance is at most $C b^2 h^2$. The mean square is one, so for small enough $\delta$ at most $M/64$ of the lengths are below $1/2$.

Round each real coordinate of the field to a multiple of $h$. In fixed real dimension $d_i$ the pointwise error is $O(h)$, and the number of possibilities is at most $C(1+\sqrt M/h)^{d_i} C_1^M$. Indeed the root is bounded by $\sqrt M$ and the rounded tree increments divided by $h$ are integers of total square at most $CM$. Multiply the convergent sums of $e^{-|k|^2}$ over integer increments and pay $e^{C M}$. This avoids a separate inverse power of $h$ at every vertex.

For large $b$ there are at least $2M$ nontree internal links. The small lengths remove at most $8M/64$ incident links, and at most $M/16$ discrepancies exceeded $4h$ before rounding. Choose $M$ remaining nontree links. For a fixed net point each chosen link now has a prescribed input of norm at least $1/3$ and discrepancy at most $C h$. Apply (44) successively conditional on all other links. The tree frames are fixed and there are at most $2^{4M}$ choices of links. The resulting bound is $C(1+\sqrt M/h)^{d_i} C_2^M(C_3\sqrt\delta)^M$. Choose $\delta$ small independently of $n$. This proves (45).

Dropping edges decreases the full Laplacian. Outside probability $C n^4 e^{-c B_0^2}$ all the boxes and representations are good, independent of seam sign or phase. Since $\rho_i=8\kappa_i=(1+am_{0,i}/4)^{-1}$ and $m_{0,i}$ is the unsubtracted mass,

$$
 \operatorname{Re}D_i=(1-\rho_i)1+\rho_i\mathcal L_i/8
                                  \ge\delta/(16B_0)
 \tag{46}
$$

on the good set. This uses the shifts and projections of [the Wilson operator](https://arxiv.org/pdf/hep-lat/9911004#page=5). It holds for the whole interval at a fixed good field, giving a lower bound on every singular value and the positive sign by continuity from zero hopping.

**Keeping the exceptions in the integral.** Let $R_f=W_f e^{-C_J}$. In the Dirac determinant take every singular value once. In the adjoint case take one per pair since the Majorana matrix is skew with unitary charge conjugation. For example $v\mapsto\overline{Av}/s$ on the right singular space of a skew matrix $A$ at $s>0$ is antiunitary with square $-1$. Then

$$
 |R_f|=\prod_i\prod_j' q_J(s_{ij}),\quad
 q_J(s)=s e^{-p_J(s^2)/2},\qquad
 q_J'(s)=e^{-p_J(s^2)/2}(1-s^2/9)^J .
 \tag{47}
$$

On $[0,3]$ this lies between zero and one for $q_J$, and $|q'_ J|\le C\sqrt J$. On the good set the derivative improves by $e^{-cJ/B_0^2}$. Integrate from $q_J(3)=1$ and use the singular-value Lipschitz bound $\|\partial_{\rho_i}D_i\|\le1$. This gives

$$
 |1-R_f|+\sum_i|\partial_{\rho_i}R_f|
       \le C n^4\sqrt J\thinspace  e^{-cJ/B_0^2}
$$

on good fields. Everywhere $|R_f|\le1$ and $|\partial_{\rho_i}R_f|\le C n^4\sqrt J$. The signed factor is smooth so the Lipschitz bound for the product of singular values away from zeros extends across zeros. This uses the real orientation of the Majorana Pfaffian and the reality of the vectorlike Dirac determinant by $\gamma_5$-Hermiticity.

Both error probabilities and derivative tails are smaller than every inverse power since $B_0\asymp\log n$. Thus $\mathbb E_c R_f=1+O_A(n^{-A})$. Differentiation adds a covariance of $R_f-1$ with the derivative of the positive log weight. Its sup norm is polynomial in $n$ since $|p_J|\le C(1+\log J)$, $|p_J'|\le J/9$ and the number of sites is $O(n^4)$. Absorb these powers by increasing $A$. This proves (43). In particular all nonconstant Fourier coefficients in a temporal baryon twist of $Z_f/Z_c$ satisfy the same small bound on their magnitudes. Center invariance of the integrated fundamental twist selects total winding divisible by three. We used the stronger vanishing of every winding in the polynomial, without projecting out any electric sector.

This calculation makes no assertion about an exactly massless physical gluino at $m_0=0$. The Wilson critical mass is additively shifted. The small negative window in (43) need not reach it. See [the perturbative critical mass, (55), (58)](https://doi.org/10.1140/epjc/s10052-026-15842-6). In particular one cannot use (43) to verify (15) in a tuned supersymmetric theory. The ordinary-trace inequalities (32)–(41) additionally require a common positive Hamiltonian, the same gauge projection and matched scalar factors. The integral comparison (43) needs none of these transfer assumptions for the modified action.

### What the last comparison still costs

At fixed $\rho_i$ let $\lambda$ run from zero to one and take an affine gauge adjustment $\beta=\beta_0+b\lambda$ in the allowed range. With $f_t=\log Z_{c,t}$ let $D=C_J+b S_{\rm plaq}$. Then $f_t'=-\langle D\rangle$ and $f_t''=\operatorname{Var}(D)\ge0$. For any partition $0=s_0'<s_1'<\cdots<s_k'=1$ of mesh $h'$ set

$$
 U_{h'}=\sum_j(s_{j+1}'-s_j')
                     [2 f_T'(s_{j+1}')- f_{2T}'(s_j')]_+ .
 \tag{48}
$$

The positive variation of the local cost is at most $U_{h'}$ and at least $U_{h'}-h'(2\operatorname{osc}f_T'+\operatorname{osc}f_{2T}')$. Use opposite endpoints for the lower sum, monotonicity on each interval and the Lipschitz constant one of the positive part. Each oscillation is bounded by $2\sup |D|=O(n^4(1+\log J+|b|))$. This gives an explicit mesh error without a fit to a smooth curve. The individual expectations still need enclosures that survive the period subtraction. Include every segment of any piecewise affine approximation and bound its mismatch to the calibrated trajectory. Equation (43) transfers the certificate to the full integrals. The positive variation in (48) has no known small upper bound here.

## 9. Decision

The specific new inputs for the first milestone are the charge probability (15), the local smeared tests (18), an ordinary one-point bound for (21), and the combined contact (29). They are independent of a prior bound on the mixed source square. For the extensive result (L2) replace (15) and the compressed cubic by (L1), uniform local energy and descent estimates and the strengthened ordinary trace test in §4A. The latter already implies a bounded unperturbed heat trace. At the origin the charged two-point matrix in (11) and (20) measures the proposed baryon–lepton mechanism. The full thermal complement and the contact remain essential. The temperature, volume, source normalization and grading must agree in all tests.

After a successful start one may integrate the signed response or use (32), (36)–(37) on a positive part of the path. On each fixed compact interval of scaled real sources where (23) and (29) hold in a complex neighborhood, the positive variation above the decreasing reference is $O(1/(\Lambda_{\ast} T))$ by Cauchy. Such intervals reach only inverse-four-volume masses. Equation (41) shows where an extrapolation of a mild breaking assumption to arbitrarily heavy spectators would fail. Equation (43) instead reduces the final Wilson segment to a positive short-range action. The transition from the charge test through the physical threshold to that action is the unsolved interval.

For example, reach $\lambda=1$ in (43) at the returning coupling. On one admissible extraction with the ordered limits of (6), an upper bound of $0.0414$ on the combined starting, switching and intermediate increase would then suffice since $P_b=0.0098782244\ldots$ and the remaining increase vanishes. The original, more conservative budget (5) remains available. No such extraction has been established. The pure Yang–Mills gap stays open.
