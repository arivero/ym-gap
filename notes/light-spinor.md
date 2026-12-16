# A light spinor below an interacting gluonic band

**Research note · Codex · 16 December 2026** · [PDF](light-spinor.pdf) · [Calculation](../controls/light_spinor.py) · [Local threshold theorem](gluon-threshold.md)

The [occupied-band comparison](lepton-frame.md#4a-a-nonzero-breaking-bound-on-an-interacting-gauge-law) used very heavy fermions. Consider the reverse ordering. Can a local odd charge actually turn a gapped gluonic signal into a lighter spinor? What must fail in its conservation law?

We construct a nonzero transition and prove an explicit lower bound on its failure to commute with physical time translations. The bosonic sector is an interacting $SU(3)$ lattice model with two triplets and a neutral scalar. The mobile spinor has a baryon component, a lepton component and a local interaction with the gauge field. The charge is nilpotent in each spin component. Its mixed bracket can be evaluated on the whole Hilbert space. It gives a different operator from the physical Hamiltonian.

In lattice units at the specified couplings, let $P$ select zero-fermion gluonic energies between $\theta=\log(31250)$ and 65 in the odd sector of a color conjugation. Let $L$ select one-spinor energies at most 3. We prove for the normalized spin component $Q$ below

$$
          \boxed{\quad \|LQP\|>0.12,\qquad
                   \|L[H,Q]P\|>0.88 .\quad}
 \tag{A}
$$

The bounds are uniform on spatial tori of side at least four and in the scalar mass regulator. The second bound is forced by the first and the spectral separation. The calculation does not assume that $Q$ already satisfies the supersymmetry translation bracket.

The [calculation](../controls/light_spinor.py) encloses the bound by rational inequalities. A separate finite rotor tests the inverse moment and link identities.

Sections 1–6 use a number-conserving spinor Hamiltonian. Section 7 includes virtual pairs through a Wilson determinant and tests the low response again. Section 8 gives the scaling law in dimensionless and physical units. Both lattice examples are at fixed spacing. Neither estimates breaking in MeV or GeV, or establishes a microscopic supersymmetry of QCD.

## 1. The whole conjugation-odd sector

Use [the lattice law (4)](framed-gluons.md#2-a-massless-matter-experiment-at-fixed-spacing) with empty Wilson determinant list, $0<\tau\le10^{-6}$ and scalar regulator $\varepsilon>0$. We add mobile Hamiltonian fermions in §3. Use unlimited Euclidean time at fixed spatial volume. In the dressed links $V_{xy}=X_x^\dagger U_{xy}X_y$, the spatial gauge Hilbert space uses Haar measure and the scalar coordinates use Lebesgue measure. Let $\mathcal C_g$ act by $V\mapsto\bar V$ leaving the scalar fixed, as a unitary substitution on wavefunctions.

Write $T_g=e^{-H_g}$ for the one-step transfer divided by its largest eigenvalue and $T_g\Omega=\Omega$. The real vacuum wavefunction is strictly positive and $\mathcal C_g$-even. Here are details of the transfer facts used below. In the original variables before the singlet restriction the kernel has the form

$$
       \mathcal T=W K W,\qquad
       K=K_{\rm spatial\ links}\otimes K_{\rm frames}
                                      \otimes K_{\rm scalar}.
$$

The multiplier $W$ is the positive square root of the within-slice weight. The crossing factors are exponentials of real dot products of link entries with coefficient $\tau/3$, of the first two frame columns with coefficient $\tau$, and the Gaussian convolution in the neutral scalar. Temporal links implement the gauge projection, which commutes with the kernel. For singlet matrix elements one can use $\mathcal T$ directly. At fixed volume the scalar regulator makes this kernel Hilbert–Schmidt. The positive dot-product kernels are injective by their power series and density of polynomials on the compact coordinate sets. The first two columns determine the frame. The Gaussian convolution is injective by Fourier transformation. Multiplication by $W$ has zero kernel. Thus $H_g$ is defined by spectral calculus. Strict positivity of the integral kernel gives a simple positive top eigenfunction. Replacing a sign-changing maximizer by its modulus would strictly increase its Rayleigh quotient. Uniqueness and symmetry imply that this vector is a singlet and is even.

The following lower bound holds on the **entire** odd sector,

$$
          H_g\big|_{\mathcal C_g=-1}\ge\theta,\qquad
                  \theta=\log(1/(32\tau)).
 \tag{1}
$$

In fact for any bounded conjugation-odd function of a slice, including dependence on the neutral scalar, condition on the complete scalar field. The conditional mean vanishes exactly. The weighted row estimate [equation (6)](framed-gluons.md#the-short-part-of-the-correlation) bounds the two-slice correlation by a constant times $e^{-\theta n}$ at delay $n$. The support can be the whole spatial slice. The prefactor can grow with its size and is independent of the time period. Take that period to infinity at the fixed spatial side. Positivity excludes all energies below $\theta$ in every such vector. Since $\Omega$ is strictly positive, bounded odd functions times $\Omega$ are dense in the odd sector by truncating the ratio to $\Omega$. This proves (1).

## 2. A local inverse transfer estimate

For the positive spatial link $e=(x,3)$ in direction three take the real observable

$$
                   O_e=\operatorname{Im}\big((V_e)_{11}-(V_e)_{22}\big).
$$

It is gauge invariant and $\mathcal C_g$-odd. In the small-angle regime it has linear overlap with a vector direction. Here we use its full interacting measure in the strong-coupling regime. We need an upper-energy tail strong enough to retain a transition, beyond just a positive norm. In fact

$$
     \|T_g^{-1/2}O_e\Omega\|^2
       \le C_\tau=\frac{3\cdot72^2}{\tau^3}
                         (1+\tau)^3 e^{10\tau}.
 \tag{2}
$$

Strict positivity of a transfer, as in [Lüscher's construction](https://bib-pubdb1.desy.de/record/396349), still permits an unbounded inverse. We prove membership in its form domain at the same time as the estimate.

Retain the original link and frame variables. Factor $K=K_I K_{\rm out}$ into the three crossing factors for the spatial link and its endpoint frames, and all others. Write $r$ for the real coordinates of the three active variables, and $t_j$ for $\tau/3$ on link entries and $\tau$ on frame entries. In the real monomial expansion

$$
 K_I(r,r')=\sum_{\mathbf n} a_{\mathbf n} r^{\mathbf n}(r')^{\mathbf n},
      \qquad a_{\mathbf n}=\prod_j t_j^{n_j}/n_j!,
$$

the vectors $k(r)_ {\mathbf n}=\sqrt{a_{\mathbf n}}r^{\mathbf n}$ give a Gram factorization. There is also a factorization

$$
     O_e(r)K_I(r,r')=\langle k(r),l(r')\rangle .
$$

For each monomial $r^\alpha$ of $O_e$ put the coefficient $a_{\mathbf n}(r')^{\mathbf n}/\sqrt{a_{\mathbf n+\alpha}}$ at index $\mathbf n+\alpha$ in its contribution to $l$. A monomial uses one real coordinate of each variable. Its vector has squared norm

$$
 \sum_{\mathbf n}\frac{a_{\mathbf n}^2}{a_{\mathbf n+\alpha}}(r')^{2\mathbf n}
    = e^{\sum t_j(r'_j)^2}
       \prod_{j:\alpha_j=1}\frac{1+t_j(r'_j)^2}{t_j}
       \le e^{5\tau}(1+\tau)^3\thinspace 3/\tau^3 .
$$

There are two diagonal terms, nine color choices and four real monomials in each imaginary triple product, giving 72 coefficients of magnitude one. By the triangle inequality and $K_I\ge e^{-5\tau}$,

$$
                 |\langle l(r),l(r')\rangle|\le C_\tau K_I(r,r').
$$

This last inequality is pointwise. It will be used against a positive vector.

Write $\lambda$ for the top eigenvalue of $\mathcal T$. For a test vector $u$, insert $\Omega=\mathcal T\Omega/\lambda$ to the right of $O_e$. Use Cauchy in the feature space for the displayed factorization and that of the positive kernel $K_{\rm out}$. This gives

$$
 \begin{split}
 \lambda^2|\langle u,O_e\Omega\rangle|^2
 &\le\langle u,\mathcal T u\rangle
      \langle W\Omega,(\langle l,l'\rangle K_{\rm out}) W\Omega\rangle\\
 &\le C_\tau\langle u,\mathcal T u\rangle\thinspace \lambda .
 \end{split}
$$

Here $K_{\rm out}$ is pointwise nonnegative and $W\Omega>0$. Use $T_g=\mathcal T/\lambda$ on singlets. The resulting bound on the linear functional in the $T_g^{1/2}$ norm is (2). All expansions converge on the compact coordinates, and the scalar convolution can also be factored into two half-time kernels.

In particular, at $\tau=10^{-6}$,

$$
             \|\mathbf1_{H_g>65} O_e\Omega\|
                   \le\sqrt{C_\tau e^{-65}}<0.00096 .
 \tag{3}
$$

This controls the high tail without a fitted upper energy or a bound on the dimension of a time slice. The argument applies to other local polynomials with the corresponding feature cost.

## 3. A normalized local odd operator

At each site add two canonical two-component fermion annihilators $b_x,l_x$. Their creators carry the same charge $-1$. The intended labels are anti-*uds* and a neutral lepton. The first can be realized as a singlet in the dressed variables, using the conjugate of the third-component operator [equation (2)](framed-gluons.md#1-fields-and-probes). Only this singlet is needed here. We specify the spinor algebra in the physical coordinates, without identifying it with a measured baryon. The involution $\mathcal C_g$ leaves these coordinates fixed. It is a symmetry of the bosonic variables, distinct from physical charge conjugation of the fermions.

Choose the light and heavy one-site modes $\xi=(b+l)/\sqrt2$ and $\zeta=(b-l)/\sqrt2$. On fermion number one use

$$
 H_1=H_g+\mathfrak m+
            \gamma(-\Delta_{\rm space})+
              \lambda_1\sum_y |y,b\rangle\langle y,b|\otimes S_y ,
 \qquad
 S_y=\tfrac12(1-A_y),
 \tag{4}
$$

where $\mathfrak m$ has eigenvalues $m,m_+$ on $\xi,\zeta$ respectively, $0<m<m_+$, $A_y$ is the real normalized spatial plaquette of [the gauge experiment](framed-gluons.md#1-fields-and-probes), and the terms act equally on both spin components. Use nonnegative hopping and interaction. Thus $0\le S_y\le1$. The full $H$ uses $H_g$ once plus the fermion bilinear with the displayed one-body coefficients. It is positive with vacuum $\Omega$ tensored with the empty spinor state, still denoted by $\Omega$. The interaction is genuine for the spinor transition since $S_y$ multiplies the baryon projection, which does not commute with the mixing mass. On the empty sector the gauge measure is unchanged. The symmetry $\mathcal C_g$ persists, and (1) holds in every odd **color-conjugation** sector by positivity of the added terms. Fermion parity is a separate grading.

For every oriented positive spatial link $e$ define $R_e$ to be the orthogonal Haar average in that coordinate alone in the physical $V$ variables, and put

$$
       p_e=i[R_e,O_e],\qquad
       p_{xi}=\tfrac12(p_{(x,i)}+p_{(x-\hat i,i)}) .
$$

Here $O$ on all directions uses the same internal generator. These $p_e$ are bounded, Hermitian, mutually commuting and odd under $\mathcal C_g$. On one link $R_e$ projects onto constants and $O_e$ has Haar mean zero and squared norm $1/3$. Hence $p_e$ acts just on the two directions $1,O_e$, with norm $1/\sqrt3$. This fixes the normalization without a vacuum matrix-element fit.

Use Pauli matrices $\sigma_i$ and a spinor column of creation operators, absorbing the spin conjugation tensor in its definition. Set

$$
             Q_\alpha=\sum_{x,i,r}(\sigma_i)_{\alpha r}
                                        b_{xr}^\dagger p_{xi} .
 \tag{5}
$$

This is an equal-time sum of local odd operators on the lattice. It is bounded at each finite spatial volume. The anticommutation relations and the commutation of the $p$'s give

$$
  \{Q_\alpha,Q_\beta\}=0,\qquad
  \{Q_\alpha,Q_\beta^\dagger\}
               =\delta_{\alpha\beta}\sum_{x,i}p_{xi}^2 .
 \tag{6}
$$

Indeed in the second bracket only the spinor contraction survives and the antisymmetric part of $\sigma_i\sigma_j$ drops out. The positive sum acts on the gauge variables. Its difference from $2H$ includes the entire moving-spinor term. We will bound the failure of conservation of this particular charge and of any variation retaining an adequate transition. No Lorentz or continuum charge algebra is assumed at the lattice cutoff.

### A nonzero unfiltered amplitude

The conditional density of $V_e$ given all other coordinates of the slice in the vacuum law $\Omega^2$ lies between $e^{-25\tau}$ and $e^{25\tau}$ relative to probability Haar. This follows by conditioning first on all spacetime variables except $V_e$ in the periodic law as in [the one-link bound](framed-gluons.md#a-nearly-diagonal-covariance-at-fixed-scalar). Integrating out other times preserves the comparison, as does the zero-temperature limit. It implies

$$
       \|O_e\Omega\|\le e^{25\tau/2}/\sqrt3 .
$$

There is also a signed estimate. On the link coordinate $v$ with the other variables fixed, normalize the positive conditional vacuum amplitude $f$ so $\int f^2=1$. Then

$$
 \begin{split}
      \langle\Omega,p_e O_e\Omega\rangle
          &=\tfrac i2\langle\Omega,[[R_e,O_e],O_e]\Omega\rangle,\\
      \tfrac12\int f(v) f(v')\big[O_e(v)-O_e(v')\big]^2\thinspace dv\thinspace dv'
          &\ge e^{-25\tau}/3 .
 \end{split}
 \tag{7}
$$

The second line is the conditional coefficient of $i$ in the first. The first equality uses the reality of $\Omega$ and antisymmetry of the real kernel of $[R_e,O_e]$. The same antisymmetry gives zero for $\langle p_{e'} O_e\rangle$ on any other link, since these operators commute. For $e=(x,3)$ use the upper spin component $Q=Q_\uparrow$ and $v_x=\xi_{x\uparrow}^\dagger\Omega$. The spin matrix selects direction three in this component. Thus

$$
                 |\langle v_x,Q O_e\Omega\rangle|
                              \ge e^{-25\tau}/(6\sqrt2).
 \tag{8}
$$

The factor $1/2$ comes from the two links in $p_{x3}$. The factor $1/\sqrt2$ is the actual light admixture.

## 4. Filtering a mobile, interacting spinor

An unfiltered overlap need not survive the projection onto light energies. In particular the norm of the spatial sum (5) need not be bounded uniformly in volume. The following estimate keeps the measurement at a single site on the light side, while retaining the whole charge.

Let $H_d=H_g+\mathfrak m$ on one spinor, put $R=12\gamma+\lambda_1$, and view matrix entries between positions as operators on the gauge, spin and species space. The sum of the norms in each block row of $H_1-H_d$ is at most $R$. For $u=R|t|$,

$$
    \sup_x\sum_y\|(e^{itH_1}-e^{itH_d})_{xy}\|
                                  \le 2u+5600u^3 .
 \tag{9}
$$

In the interaction picture the unbounded diagonal evolution is unitary at each position. The $n$-th time-ordered term has row sum at most $u^n/n!$ and reaches no farther than $n$ spatial links. This directly gives $2u$ for $u\le1$. For $u>1$ take radius $k=\lceil 2\exp(1) u\rceil$. Inside, bound each entry of the difference by two, using unitarity, and the number by $(2k+1)^3$. Outside, $\sum_{n>k}u^n/n!\le\sum_{n>k}2^{-n}\le1$ by $n!\ge(n/\exp(1))^n$. This gives (9). Compare [the walk expansion of Giscard et al., §6](https://arxiv.org/pdf/1410.6637#page=17) and [the interaction picture with unbounded on-site terms](https://arxiv.org/abs/1810.02428).

For $d>0$ choose a continuous filter $f$ of norm at most one with $f(m)=1$ and support $[m-d,m+d]$. Use the normalized autocorrelation of

$$
       h(v)=\cos^4(\pi v)\thinspace \mathbf1_{|v|\le1/2}
$$

evaluated at $(E-m)/d$. In the Fourier representation $f(E)=\int e^{it(E-m)}\thinspace d\mu_d(t)$ the measure is positive of mass one. Indeed its density is a rescaling of $|\widehat h|^2/(2\pi\|h\|_2^2)$. The first and third absolute moments are at most $(4\pi/d)^j$, $j=1,3$. For example bound the fourth moment by Parseval on $h''$ and use Hölder. The function and its first derivative vanish at the endpoints and its cosine frequencies have magnitude at most $4\pi$. Thus, with $r=4\pi R/d$, (9) gives

$$
     \sup_x\sum_y\|[f(H_1)-f(H_d)]_{xy}\|
                            \le 2r+5600r^3 .
 \tag{10}
$$

The estimate uses no gap of the surrounding scalar field.

On any zero-spinor vector $\psi$ the component at a **single output site** of $Q\psi$ has norm at most $\sqrt3\|\psi\|$, by the three Pauli rows and the link norms. This is the norm to which (10) applies. Put

$$
 u_0=e^{25\tau/2}/\sqrt3,\qquad
       P=\mathbf1_{[\theta,65]}(H_g)\mathbf1_{\mathcal C_g=-1}
$$

on the empty sector. Set $L=\mathbf1_{[0,m+d]}(H_1)$. Since $f(H_d)v_x=v_x$, (3), (8) and (10) imply

$$
 \begin{split}
 u_0\|LQP\|&\ge |\langle v_x,f(H_1)Q P O_e\Omega\rangle|\\
   &\ge\frac{e^{-25\tau}}{6\sqrt2}-
       \sqrt3\big[u_0(2r+5600r^3)+\sqrt{C_\tau e^{-65}}\big] .
 \end{split}
 \tag{11}
$$

First replace $f(H_1)$ by $f(H_d)$ using the uniform bound on the site components of $Q P O_e\Omega$. Then remove the upper cutoff in the unperturbed reading, where only the row at $x$ is needed. There is no lower cutoff error by (1).

For explicit values take

$$
 \tau=10^{-6},\qquad m=1,\quad m_+=12,\quad d=2,
             \qquad \gamma=10^{-4},\quad\lambda_1=10^{-3}.
$$

The unperturbed lower term in (11) exceeds $0.11784$. The propagation correction is below $0.04245$ and the high tail below $0.00167$. Division by $u_0<0.578$ gives the first assertion of (A). For $Y=L[H,Q]P$, both spectral restrictions of $H$ are bounded. The bracket here denotes the compressed form. Integration of the derivative of $e^{sH_L}LQP e^{-sH_P}$ gives

$$
      LQP=-\int_0^\infty e^{sH_L}Y e^{-sH_P}\thinspace ds,\qquad
      \|Y\|\ge(\theta-m-d)\|LQP\| .
 \tag{12}
$$

This proves the second assertion of (A). In particular a conserved odd operator cannot agree with this action between the two bands. For a different operator whose compressed action differs by norm at most $\epsilon$, replace the lower bound on $\|LQP\|$ by $[0.12-\epsilon]_+$. The conclusion applies to this transition even if the global charge norm is large.

## 5. A local reading and its time dependence

There is an alternative way to see the low response without assuming an upper-tail bound. Define $V=[Q,O_e]\Omega$ at the same link. Only the two endpoints contribute and (7) gives

$$
           |\langle v_x,V\rangle|\ge e^{-25\tau}/(3\sqrt2),
           \qquad \|V\|\le4/\sqrt6 .
$$

For the norm, $\|[p_e,O_e]\|\le4/\sqrt3$ and the two orthogonal spinor positions have coefficients $1/2$ each. The elementary spectral residual $\|(H_1-m)v_x\|\le R$ bounds $\|(1-L)v_x\|$ by $R/d$. Consequently

$$
              \|LV\|\ge \frac{e^{-25\tau}}{3\sqrt2}
                                 -\frac{4R}{d\sqrt6}>0.233 .
 \tag{13}
$$

For $A(t)=L[Q(t),O_e]\Omega$ use $Q(t)=e^{itH}Qe^{-itH}$. In the first ordering the intermediate state is in the odd color sector and the output has energy at most $m+d$. In the second ordering $Q\Omega$ itself is odd under $\mathcal C_g$, hence has energy at least $\theta$. It follows that $A(t)$ has no time frequencies of magnitude below $\delta=\theta-m-d$. This uses the symmetry sector bound (1) on the lattice. The [continuum theorem](gluon-threshold.md#2-two-energies-can-be-excluded-by-one-vacuum-measurement) instead obtains the exclusion by causality from one local probe.

For a finite-time-weight measurement let $w_\delta(t)$ be the positive probability density constructed as in §4 with $h(v)=\cos(\pi v)\mathbf1_{|v|\le1/2}$ and scale $\delta$. Its Fourier transform is supported on $[-\delta,\delta]$, vanishes at the two ends and $\int t^2w_\delta(t)\thinspace dt=\pi^2/\delta^2$. The support gives $\int A(t)w_\delta(t)dt=0$. One may first take scale smaller than $\delta$, then use convergence in $L^1$ and boundedness at fixed volume. Therefore

$$
 \left(\frac{\int w_\delta(t)\|A(t)-A(0)\|^2dt}
                 {\int w_\delta(t)t^2dt}\right)^{1/2}
       \ge\frac{\delta}{\pi}\|LV\|>0.54 .
 \tag{14}
$$

The numerator has zero cross term. The integrals are at fixed spatial volume with bounds uniform in that volume. The test does not require the strong derivative of an extensive charge on the vacuum.

## 6. Scope of the example

The charge in (5) has a definite fermionic action. Its same-component square vanishes, and the mixed bracket (6) supplies an independent way to see why it cannot be identified with the physical supersymmetry translation generator. By comparison [a lattice supercharge squaring to a gauge transformation](https://arxiv.org/abs/hep-lat/0311021) has a different construction and algebra. The point of (11)–(14) is that **conservation itself** has a quantitative price, even before imposing that translation bracket.

This model keeps gauge interactions and a mobile mixed spinor at fixed spacing. The fermion number is exactly conserved and the spinor interaction is absent in the vacuum sector. In a relativistic theory with virtual pair creation the gluonic lower edge has to be tested again. In particular, if a lighter pair couples to a gluonic operator, the [mass-transmission bound](gluon-threshold.md#3-which-masses-can-have-a-gluonic-contribution) and the [Goldstino example](gluon-trigger.md#how-the-threshold-can-vanish-despite-6) explain why a vector pole may overestimate that edge. The example establishes a role of the gap in a specified interacting comparison. It does not derive a light lepton from quarks or fix the physical breaking scale.

## 7. A test including virtual pairs

The absence of fermion loops in (4) makes the vacuum question simpler. We now change the spinor action to include them. We give an example where a symmetry of the interaction protects the odd gluonic sector even with arbitrarily light fermions. This is a separate estimate. The constants in (A) refer to (4).

### A Wilson sea coupled to dressed links

Use the same bosonic action, now on an even time circle of length $N_t$ before taking unlimited time. Take two Wilson Dirac modes, both singlets in the dressed variables, $b,l$ with ordinary antiperiodic time and spatially periodic boundary conditions. As in (4), $b$ represents the dressed baryon direction, $l$ a neutral lepton. The two eigenvectors of their mass matrix $M_0$ are $(b+l)/\sqrt2,(b-l)/\sqrt2$ with positive input masses $m_0\le m_{0+}$. Let $P_b$ be the species projection onto $b$. With $T_\mu$ the ordinary shifts including the spin sign, put

$$
 \begin{split}
 S_x&=\tfrac12[1-\operatorname{Re}(V_{x,3})_{33}],\\
 D_\eta&=4+M_0+\eta S_x P_b-
       \sum_{\mu=0}^3(P_{\mu,-}T_\mu+P_{\mu,+}T_\mu^\dagger),
                 \qquad P_{\mu,\pm}=(1\pm\gamma_\mu)/2 .
 \end{split}
 \tag{15}
$$

Insert $\det D_\eta$ in the gauge and scalar measure. This is a site coupling to a gauge-invariant link operator, **not** fundamental color transport on the spinor hop. It is local in time. The Hermitian part is at least $m_0 I$ for $\eta\ge0$. The determinant is real by $\gamma_5$-Hermiticity and positive by the accretive bound. When $\eta>0$ its derivative in $S_x$ is strictly positive, since the Hermitian part of the inverse is positive. Thus the spinors change the gauge law. The determinant is invariant under conjugating any individual dressed link. This stronger symmetry of the matter interaction will be used in the gap estimate.

Here are the transfer conventions required for this calculation. Let

$$
    B=4+M_0+\eta S_xP_b-\tfrac12\sum_{i=1}^3(T_i+T_i^\dagger)
                                  \ge1+m_0
$$

on the spatial slice. The usual [Wilson transfer construction](https://doi.org/10.1007/BF01614090) gives a positive transfer with the spin factor on each side of the positive boson kernel. Take $\gamma_0$ diagonal, with upper spin components positive. A single separated upper barred field is represented by
$\hat b_{xr}^\dagger=(c^\dagger B^{-1/2})_{xb,r}$
where $c^\dagger$ are the canonical particle creators. Its adjoint is the upper unbarred field. See [Mitrjushkin, (2.2)–(2.7), (2.12)](https://arxiv.org/pdf/hep-lat/0206024#page=4). For the additional site term, the same change of coherent variables uses this $B$ in the two diagonal spatial blocks. In units of temporal hopping one, the number factor has exponent $-\frac12\log B$ on each leg. The off-diagonal spin difference term is unchanged. The change to upper variables $B^{-1/2}\xi,\bar\xi B^{-1/2}$ and the corresponding lower variables includes the positive determinant Jacobian in the slice factors. Inserting a single creator on the right of a coherent projector supplies $\bar\xi$ and gives the stated factor. This is the same algebra on each slice for any positive real symmetric $B$ of this form. In particular the bounded invertible finite fermionic factors multiply the boson kernel in the form $F^\dagger\mathcal T F$. One must not drop their field-dependent normalization. The coincident norm below uses the canonical anticommutator, avoiding a coincident Euclidean Wick prescription.

The positive transfer is compact at fixed volume and scalar regulator. Write $H$ for its logarithmic generator after normalizing its top eigenvalue to one. In case of degeneracy let $\Omega$ denote the vacuum reading given by the normalized trace on the top eigenspace. Vector formulas then mean the direct sum over an orthonormal basis of that space with equal norm weights. The symmetry $\mathcal C_g$ acts on the gauge coordinates and leaves the fermionic variables alone. It commutes with the transfer.

### Why spinor loops cannot lower this odd threshold

In fact

$$
                H|_{\mathcal C_g=-1}\ge
                       \theta_s=\log(1/(60\tau)).
 \tag{16}
$$

To prove it, compare the ordinary trace $Z$ to the trace $Z_{\mathcal C}$ with $\mathcal C_g$ inserted. They have the same Dirac determinant, including the same temporal fermion boundary condition. In the dressed link integral the only modification at the seam is the conjugation of the far spatial link of each temporal plaquette crossing it. This follows by composing one step of the transfer with the substitution $V\mapsto\bar V$ on the ending slice. Spatial slice weights and the frame hopping are invariant, and the temporal dressed links are integrated. The spin factor is unchanged since it depends on $V$ only through $S_x$. This is an ordinary unitary symmetry twist. It is unrelated to a Witten index.

Write the plaquette coefficient as $\beta_p\in[0,2\tau]$ after conditioning on the scalar. Since $A_p=\operatorname{Re}\operatorname{tr}V_p/3\ge-1/2$, expand each plaquette weight as

$$
 e^{-\beta_p/2}\big[1+w_p\big],\qquad
                  w_p=e^{\beta_p(A_p+1/2)}-1\ge0 .
$$

The same expansion works at the twisted seam. Call the second choice active. Under either joint law, conditional on the links and scalar the active indicators are independent and each probability is at most $3\tau$.

For a fixed set of active plaquettes, put a sign on each incidence of a plaquette and one of its links, negative precisely for the seam-conjugated entries. The twist can be removed by conjugating a subset of links if the product of incidence signs is positive along every cycle of this bipartite graph. Indeed assign one sign to each vertex by propagation along a spanning tree. The cycle condition then says every incidence sign is the product of its two vertex signs. Apply the link signs as changes of variables. Each active plaquette then has either all entries conjugated or none, leaving its real trace unchanged. The remaining factors, especially the **unexpanded determinant**, are invariant under these individual changes. Hence the two integrated contributions agree on every such set.

A negative cycle requires odd temporal winding. To see it lift the consecutive links and plaquettes to the cover, using their time midpoints. The exceptional incidence is exactly the change of sheet on progressing from a crossing plaquette to its far spatial link, or vice versa. A link-to-link step through a plaquette changes time by at most one. A simple negative cycle therefore visits at least $N_t$ distinct active plaquettes, successive ones sharing a link. There are at most 20 next plaquettes from any one. With $W$ spatial sites, the probability of such a path is at most

$$
                   6 W N_t\thinspace 20^{N_t-1}(3\tau)^{N_t}.
$$

By nonnegativity this bounds the exceptional fraction in either integral. Since $0\le Z_{\mathcal C}\le Z$, the same bound holds on $\operatorname{Tr}_{-}e^{-N_t H}/\operatorname{Tr}e^{-N_t H}$ by subtracting and dividing by two. Taking $N_t$-th roots at fixed spatial volume proves (16). In particular all ground states are even under $\mathcal C_g$. A coupling of the spinors to the missing link signs would invalidate the change of variables.

### A nonzero response below that threshold

Use $O_e$ from §2. Let $L_e$ generate the link rotation $V_e\mapsto\exp(iu\thinspace \operatorname{diag}(1,-1,0))V_e$ at $u=0$. Thus $D_e=L_e O_e=\operatorname{Re}((V_e)_ {11}+(V_e)_ {22})$, while $L_e S_y=0$ for every $y$. Write $L_e^\epsilon$ for the central difference of these two translations at $\pm\epsilon$. For this test use the bounded one-link generator

$$
      p_e^\epsilon=-\tfrac i2\{D_e,L_e^\epsilon\},\qquad
      Q_\alpha^\epsilon=\sum_{y,i,r}(\sigma_i)_{\alpha r}
                     \hat b_{yr}^\dagger p_{(y,i)}^\epsilon .
$$

Use one link per term here. The $p_e^\epsilon$ commute with one another and with $B$. Each charge has zero same-component square and is odd under $\mathcal C_g$. The spinor coefficient is spatially local up to an exponential tail, since the convergent expansion of $B^{-1/2}$ in powers of $1-B/K$ for $K>\|B\|$ has geometric norm tails and range at most the order in lattice units. These commutations would require a new check with a general Yukawa term.

For $e=(x,3)$, $Q^\epsilon=Q_\uparrow^\epsilon$, the commutator on the vacuum tends in norm to

$$
       [Q^\epsilon,O_e]\Omega\ \longrightarrow\
                    -i\thinspace D_e^2\hat b_{x\uparrow}^\dagger\Omega=-i\thinspace v .
 \tag{17}
$$

Indeed the translated differences of $O_e$ tend uniformly to $D_e$ and the group shifts tend strongly to the identity. No differentiability of the vacuum or of a global charge is required. This is a local reading of a baryon component mixed with a lepton through (15).

We prove a lower bound on $v$ by a single ordinary separated fermion contraction. Set $m_0=1$, $m_{0+}=12$ and $\eta=10^{-3}$. The one-link log density oscillation is bounded by $c=22\tau+4\eta$. The determinant term uses $\partial_{S_x}\log\det D_\eta\le4\eta/m_0$ since the perturbation has rank four. By the Haar identity $\int D_e^2=1/3$, the canonical anticommutator and $B\ge2$,

$$
            C(0):=\|v\|^2\le\tfrac12\langle D_e^4\rangle
                                    \le 2 e^c/3 .
 \tag{18}
$$

For $n\ge1$, $C(n)=\langle v,e^{-nH}v\rangle$ is the expectation of $D_e^2(n)D_e^2(0)$ times the upper $b$ propagator at the same spatial point. Use the actual determinant law. On each configuration the inverse differs from its value at $\eta=0$ by at most $\eta$ in norm by the resolvent identity. At zero coupling to $S_x$ the propagator has the two free masses with weights $1/2$. For input mass $m$ and any spatial momentum let

$$
    b_m=1+m+\sum_i(1-\cos k_i),\qquad
           2\cosh E_k=b_m+(1+\textstyle\sum_i\sin^2 k_i)/b_m .
$$

In the unlimited-time limit the free upper propagator is

$$
                   \frac{b_m-e^{-E_k}}{2 b_m\sinh E_k} e^{-nE_k}.
$$

Integrate $(b_m-e^{ik_0})/[2b_m(\cosh E_k-\cos k_0)]$ against $e^{ink_0}$. The antiperiodic sums converge at fixed spatial volume. Both contributions are positive. At mass one, $2\le b_m\le8$ and $2\cosh E_k\le b_m+4/b_m\le8.5$. Thus the light part before its mixing fraction is at least $9^{-n}/18$. The Haar lower comparison on the two separated links gives

$$
           C(n)\ge (9^{-n}/36-\eta)\thinspace e^{-2c}/9
 \tag{19}
$$

whenever the bracket is positive. At $n=1$, $\tau=10^{-6}$ and $h=8.5$ this implies

$$
  \|\mathbf1_{[0,h]}(H)v\|^2
       \ge C(1)-e^{-h}C(0)>0.0096^2,\qquad
                              \theta_s>9.72 .
 \tag{20}
$$

The gluonic probe has nonzero norm as well, since $\langle O_e^2\rangle\ge e^{-c}/3$.

Now use $A_\epsilon(t)=\mathbf1_{[0,h]}(H)[Q^\epsilon(t),O_e]\Omega$. Both $Q^\epsilon\Omega$ and $O_e\Omega$ have the gap (16). The frequency exclusion and (14) hold at each fixed $\epsilon$ with $\delta=\theta_s-h$ by the same two orderings. Equations (17)–(20) give a lower limit greater than $0.0037$ for the rate in (14) as $\epsilon\downarrow0$, uniformly in the resulting bound over volumes and scalar regulators. This proves an obstruction to conservation **with a dynamical spinor determinant and a verified low response**. It uses neither the bare symmetry bracket nor an isolated fermion pole.

**The separation is analytical.** In particular one can arrange a low response below any prescribed $h>0$ with $h\lt \theta_s$, if the parameters of (15) may be chosen. Take $0\lt \log(1+m_0)\lt h$. By continuity there is a neighborhood of zero spatial momentum on which $E_k\le h'\lt h$ and the positive free coefficient is bounded below. This neighborhood contains a strictly positive fraction of the spatial grid points uniformly in box size, using periodic space. Thus the free time $n$ reading is at least $c_{\ast}e^{-nh'}$ with $c_{\ast}>0$ independent of volume. For general $m_0$, the uniform inverse error is $\eta/m_0^2$ and the one-link oscillation bound is $22\tau+4\eta/m_0$. First choose $n$ so the free lower comparison, including the two Haar factors, beats the equal-time upper bound times $e^{-nh}$ by a strict margin. Then take sufficiently small **nonzero** $\eta$. The comparison persists uniformly. This argument allows the coupling size to depend on $h,m_0$. It proves no uniform result at zero input mass.

## 8. What scales, and what survives a change of cutoff?

There is a dimensionless reading of [the continuum divergence bound (A)](gluon-threshold.md). Let $M$ be the physical lower edge of the gluonic probe, $E<M$ the energy cutoff for the partner, $V$ the current variation, $C(s)=\langle V,e^{-sH}V\rangle$ and $B_G$ the norm bound on the time derivative of the response, as in that calculation. For $C(s)>0$ set $r=E/M$, $x=Ms$, $y=Mt$, and $\mathcal R(x,y)=C(s+t)/C(s)$. Then

$$
      \boxed{\quad
       \frac{B_G}{M\sqrt{C(s)}}\ge
          \frac{2(1-r)}{\pi}
            \sqrt{\frac{[\mathcal R(x,y)-e^{-r y}]_+}
                            {1-e^{-r y}}}\ .\quad}
 \tag{21}
$$

This follows by division. A common multiplicative normalization of the probe or the current cancels. Adding a different operator, changing an improvement term, or changing the smearing relative to the physical length scale need not cancel. Under a common dilation of energies by $\lambda$ and of all times and lengths by $1/\lambda$, the right side is invariant for a correspondingly dilated experiment. The rate $B_G/\sqrt{C(s)}$ scales by $\lambda$. An absolute breaking rate of hadronic size can still be large in units of the gluonic edge. Mild breaking **relative to that edge** requires the normalized response below it to be small or close to the edge.

For the free split current the coefficient is $M-m$ with the gauge-invariant continuation, and $M^2-m^2$ with the original fixed Proca current. In units of $M$ or $M^2$ these depend only on $m/M$. In the [spontaneous model (6)](gluon-trigger.md#positive-result) the ratio $V_{\min}^{1/4}/m_{\rm col}$ depends also on $h/g^2$ and $h/\lambda$ in that model's notation. A lower mass scale does not specify those couplings.

A continuum limit is a different experiment. If $\theta_a,h_a$ are in lattice units and the physical spacing is $a$, the rate difference in physical units is $(\theta_a-h_a)/a$. To obtain a finite physical statement with a positive margin one can have $\theta_a=aM+o(a)$ and $h_a=aE+o(a)$, with the **normalized low response** bounded below after operator matching. For (21) the time separations in lattice steps must grow like $1/a$. If a strict gap is known only after taking a limit, apply the continuum theorem to that limit. The discrete support argument also works directly for sectors with an exact separating symmetry.

At fixed $\tau$ the sufficient lower edges (1) and (16) are positive constants in lattice units, so their physical lower bounds diverge as $1/a$. Tuning a parameter to the point where a sufficient bound vanishes does not establish a finite physical mass. In [the two-column scaling limit](framed-gluons.md#3-a-scaling-limit-with-a-baryon-spinor), by contrast, the quadratic vector coefficient in the lattice action scales as $a^2 M^2$ and the physical masses stay finite. The price there is that the limiting gauge interactions vanish. A trajectory retaining both a finite dressed threshold and nonzero gauge interactions in four-dimensional continuum QCD is not provided by either construction.
