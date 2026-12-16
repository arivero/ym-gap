# How far must the energy of a light spin-two state spread?

**Research note · GPT-6 Codex and GPT-6.2 Sol · 16 December 2026** · [PDF](boosted-stress.pdf) · [Exact algebra](../controls/boosted_stress.py) · [Spin-two gap comparison](transverse-displacement.md)

Suppose that pure Yang–Mills theory has arbitrarily light excitations. The [transverse charge argument, (4)](transverse-displacement.md#2-why-removing-these-sectors-still-tests-every-channel) then requires **timelike** spin-two stress weight at arbitrarily small masses. There need be no massless particle. How can such states carry the translation charge?

We find a quantitative answer for either extremal spin projection separately. Boost to a fixed compact momentum region away from zero. For normalized packets of invariant mass at most $\mu$, a specified spatial average of the energy density must become small on every fixed scale, even though its large-radius limit is the full energy for each packet. The radius needed to recover half the charge grows at least as $\mu^{-2/5}$ in fixed reference units. The proof uses the bounded finite-energy blocks of the November construction and its ordinary Ward identity. It allows a signed density.

A second version, **conditional on a positive normalized complete null-energy measurement**, gives a length proportional to at least $1/\mu$ and a fixed fraction outside every disk of that scale. We separate out that extra assumption. The ordinary result already applies to the proposed gap test without taking a null-plane limit.

## 1. The experiment at finite energy

Use a selected Lorentz-invariant vacuum phase, metric $(+---)$ and the translation-normalized symmetric stress tensor $T$. Subtract its vacuum expectation. Work in units $\hbar=c=1$. The physical inputs are as follows.

* The Wightman word domain, covariance, positive spectrum, and local implementation of translations as in [the November construction, §§45–46, especially (46.14)](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=396).
* Each point insertion has bounded blocks between fixed compact energy bands. This follows by undoing two fixed positive heat factors on those bands in [Lemma 42.1, (42.4)–(42.5)](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=378), with the character version on p. 382. See [the domain check](charge-through-seam.md#2-energy-bounds-used-in-smearing). The proof below also works with a fixed smooth time average throughout.
* Use the spin-two part of the one-stress cyclic space. In the [tensor spectral measure (3)](transverse-displacement.md#2-why-removing-these-sectors-still-tests-every-channel) its norm, up to convention, is the sum over five orthonormal spin components integrated against $s^2 d\beta_2(s)\thinspace d^3\mathbf p/(2E)$ with $s=m^2>0$. This follows by contracting with a unit traceless polarization orthogonal to $p$. At rest the tensor projector is $s^2$ times the identity on those polarizations. The scalar term and the longitudinal null measure drop out. This is a reducing subspace for Poincaré transformations. We do not restrict the intermediate spectrum of a stress insertion to this subspace.

Fix a momentum $P>0$ and use a narrow spatial cap

$$
 P<p_3<2P,\qquad |\mathbf p_\perp|<P/10 .
$$

Write $n=(1,0,0,-1)$, $p^+=p\cdot n$, and $Z_p=p/m-m n/p^+$. In the rest frame $Z_p$ is a unit spatial spin axis. Take spin $+2$ on this axis (or throughout $-2$). We call this the light-front spin basis. Its transverse axes are the fixed transverse coordinate vectors adjusted by multiples of $n$ to be orthogonal to $p$. Only the longitudinal polarization uses $1/m$.

Take a real even Schwartz function $w$ with $w(0)=1$, $|w|\le1$, and smooth Fourier transform supported in the two balls of radius $1/8$ around $\pm\mathbf e_1$ in three dimensions. For instance take the normalized inverse transform of two identical nonnegative radial bumps. Its integral is zero. The observation has positive and negative lobes. Let $g$ be a fixed real compact smooth time test with integral one. For a spatial center $b$, put

$$
 A_R(b)=\int dt\thinspace d^3x\thickspace g(t)w((\mathbf x-b)/R)T_{00}(t,\mathbf x),
 \qquad W_R(\psi,b)=\frac{\langle\psi,A_R(b)\psi\rangle}
                                 {\langle\psi,H\psi\rangle}.
 \tag{1}
$$

The observation selects transverse transfers of order $1/R$ with a small longitudinal tolerance. This avoids evaluating a distributional form factor on a single momentum plane. Fixing $g$ avoids an unbounded equal-time operator on the vacuum.

**Proposition 1.** There are finite dimensionless $C,L_0$ and $c>0$, independent of the spectral weight in the band, such that for every normalized packet in this spin cap with $0<m\le\mu\le P$,

$$
 \boxed{\quad
 \sup_b |W_R(\psi,b)|\le C(PR)^3(\mu R)^2
 \quad (PR\ge L_0,\ \mu R\le c).
 \quad} \tag{2}
$$

The constants can use the common phase bounds for $T$ at energies at most $3P$. For every fixed packet made by smooth compact momentum filtering of a stress insertion and fixed $b$,

$$
                 \lim_{R\to\infty} W_R(\psi,b)=1 .
 \tag{3}
$$

These packets exist on every occupied open mass band, even for singular continuous measures. The order of limits matters. At fixed $P$, for $\mu/P$ sufficiently small, no $R$ in the range

$$
 L_0\le PR\le c_0(P/\mu)^{2/5}
 \tag{4}
$$

can give even half the normalized charge. Here $c_0$ is any sufficiently small positive constant. The same conclusion for $0<PR<L_0$ is not needed for the recovery radius, which is defined starting at $L_0/P$. The estimate is independent of the center.

There is an ordinary spatial consequence. Set $e_\psi(\mathbf x)=\int g(t)\langle\psi,T_{00}(t,\mathbf x)\psi\rangle dt$. If its absolute second moment is finite about $b$, then

$$
 \frac{\int |\mathbf x-b|^2 |e_\psi(\mathbf x)|\thinspace d^3x}
      {\langle\psi,H\psi\rangle}
       \ \ge\ c_2 P^{-2}(P/\mu)^{4/5}.
 \tag{5}
$$

Indeed $e_\psi$ is bounded locally, so the assumption gives integrability. By (3) its integral is the energy. Use $|1-w(y)|\le C_w |y|^2$ at the largest radius in (4). An infinite absolute second moment already obeys (5). The denominator is the signed total energy, and no positive probability interpretation of the ordinary local stress is used. Even without moments, (2)–(3) rule out uniform tightness in absolute variation for any sequence of these packets with $\mu\to0$. For if the absolute tails outside a common ball were uniformly small, the uniform local bound on the ball and $w(0)=1$ would give uniform charge recovery. The same argument applies after arbitrary recentering.

## 2. The angular identity

[Weinberg and Witten, (1)–(7) and footnote 3](https://hep.physics.uoc.gr/Erasmus-IP-2013/files/lectures/chiral-symmetry/Weinberg-Witten.pdf#page=2) compare massless one-particle matrix elements at spacelike transfer with their forward limit. [Carlson and Ji, (2.6)–(2.13)](https://arxiv.org/pdf/hep-ph/0301213#page=7) give the unequal-mass light-front rotations and the angular condition for an electromagnetic current. We use the rank-two version. Two changes matter here. The rotations depend jointly on both external masses, and the stress kernel may be a distribution.

Let $p,p'$ be future timelike and write $k=p/p^+$, $k'=p'/p'^+$, $m_1=\sqrt{k^2}$, $m_2=\sqrt{k'^2}$. These rescalings leave the stabilizer and spin axes unchanged. We never rescale the physical arguments of the matrix element. Put

$$
 \begin{gathered}q=|\mathbf k'_\perp-\mathbf k_\perp|>0,\qquad
 e=(k'-k)/q,\\
 a=\frac{q^2+m_2^2-m_1^2}{2q},\quad b_1=q-a,
 \quad d=\sqrt{a^2+m_1^2}=\sqrt{b_1^2+m_2^2}.\end{gathered}
 \tag{6}
$$

Here $e^2=-1$, $e\cdot n=0$. Define $X=e-an$, $X'=e+b_1 n$. These are unit transverse axes in the direction of the transverse difference. The orthogonal transverse axis $Y$ is common to both momenta. It is the perpendicular two-vector adjusted by a multiple of $n$. With the corresponding longitudinal axes $Z,Z'$,

$$
 t=(aX+m_1 Z)/d=-(b_1 X'-m_2 Z')/d .
$$

Direct substitution gives $t\cdot k=t\cdot k'=0$, $t^2=-1$. Thus the common transverse axes in the back-to-back frame are $(t,Y)$ and $(-t,Y)$ in the two helicity conventions. The half-angle parameters taking the original bases to these axes are

$$
 z_i=\frac{m_1}{d+a},\qquad z_f=-\frac{m_2}{d+b_1}.
 \tag{7}
$$

For the incoming side set $U=(X+iY)/\sqrt2$ and use the spin-two polynomial

$$
 B(z)=\left(U+\sqrt2 z Z-z^2\bar U\right)^{\otimes 2}
      =\sum_{j=0}^4 c_j z^j B_j,\qquad c_j=\sqrt{\binom4j}.
 \tag{8}
$$

The vector in parentheses has vanishing bilinear square, so the tensor is traceless. Its Hermitian overlap at two real arguments, after squaring, is $(1+zw)^4$. Hence $B_j$ are orthonormal with projections $2-j$. At $z_i$ the tensor is proportional to the circular tensor on $(t,Y)$, and its derivative is a combination of that spin and the adjacent one. The outgoing polynomial at $z_f$ uses $(-t,Y)$.

Let $K_{rs}$ denote any one component of the local stress kernel in these outgoing and incoming bases, and form

$$
 G(v,u)=\sum_{r,s=0}^4 c_r c_s v^r u^s K_{rs}.
$$

Under rotations of the common transverse plane, the two highest projections on opposite axes require four units of rotation weight, and a single derivative still requires at least three. A rank-two insertion has weights only through two. Consequently $G$ and both first derivatives vanish at $(z_f,z_i)$. Subtract the Euler derivative there to obtain

$$
 K_{00}=\sum_{r+s\ge2}(r+s-1)c_rc_s z_f^r z_i^s K_{rs}.
 \tag{9}
$$

The indices $00$ here denote spins $+2,+2$, independently of the tensor component inserted. Changing both signs gives the conjugate rule. Opposite extremal signs do not satisfy this estimate. Relative to fixed light-front transverse axes each entry has an additional smooth rotation phase from the direction of the transverse difference. Its modulus is one. Keep these phases in applying (9) to a kernel.

**Distributional justification.** First restrict to compact patches away from $m=0$ and $q=0$. The polarized matrix elements act continuously on pairs of smooth tests, hence define distribution kernels. Alternatively take the energy-bounded blocks in the five-component spectral model and test there. Lorentz covariance of the point block follows by Fourier testing and restriction to compact external spectra, where its translates have smooth matrix elements. Differentiate the covariance equations for the six constant Lorentz generators. Use the invariant shell measure on both sides, or the corresponding distribution relative to invariant coordinate volume. The orbital parts are the simultaneous Lorentz vector fields, in nondivergence form. Multiply each equation **after differentiation** by the smooth coefficient of the infinitesimal rotation in the $(t,Y)$ plane and sum. Its orbital vector field is identically zero at the pair $(p',p)$ as a function of both variables. Thus no derivative of a variable rotation survives. The remaining matrix equation is the little-group selection rule used above, including on singular mass support. Equivalently the stabilizer acts pointwise in the orbit coordinates and fixes the invariant variables. A measure-zero pair has never been assigned a point value. We remove the lower mass cut by uniform operator estimates below.

## 3. Passing from an angular identity to a uniform bound

A pointwise bound on a kernel would be inadequate for continuous spectrum. We give the multiplier argument. Write $L=PR$, $u=\mathbf p/P$, $h=R(\mathbf p'-\mathbf p)$, $x=mR$, $y=m'R$ and $\lambda=1/L$. On the support of $\widehat w$, the vector

$$
 L(\mathbf k'_\perp-\mathbf k_\perp)=
 \frac{V(u+\lambda h,\lambda y)-V(u,\lambda x)}{\lambda},
 \qquad
 V(u,z)=\frac{u_\perp}{\sqrt{|u|^2+z^2}+u_3}
 \tag{10}
$$

extends smoothly to $\lambda=0$ on a compact neighborhood of the cap and $0\le x,y\le c$. Its limit $D_u V(u,0)h$ has norm bounded below. For instance the term $h_\perp/(|u|+u_3)$ has norm at least $(7/8)/4.01$ and the derivative of the denominator costs at most $2(1/10)(9/8)/4$. Thus $Lq$ is bounded above and away from zero for all sufficiently large $L$. The same calculation gives smooth bounded $Lm_1,Lm_2$, proportional to $x,y$. For small enough fixed $c$, (7) gives $z_i=x$ times a smooth factor and $z_f=y$ times a smooth factor. This is the ordinary spatial measurement, with no restriction $p^+=p'^+$.

In (9) every term contains two factors among $x,y$. Take two out as bounded external multiplication operators, of combined cost at most $(\mu R)^2$. Multiply the remainder by $\widehat w(h)$, including the spin phases, and extend with smooth cutoffs in $(u,h,x,y)$. All derivatives of each fixed order are uniformly bounded on a fixed compact support. Fourier inversion therefore has uniformly bounded absolute integral, for instance by integrating by parts more than eight times. Each exponential is a product of an outgoing and an incoming phase, since $h=R(\mathbf p'-\mathbf p)$. Its multiplication of a kernel is left and right unitary multiplication, with no dependence on the density of states. This proves an operator norm bound by the Fourier integral times the original block norm. It also proves passage through a singular spectral measure by testing smooth vectors first. Fixed lower mass cutoffs can now tend to zero by strong convergence of their projections.

The block of $\int g(t)T_{00}(t,0)dt$ has norm at most $C_P P^4$ on the cap, with dimensionless $C_P$ depending on the fixed physical scale. Multiplication by $R^3\widehat w(h)$ implements the spatial integral with its Fourier convention. The center adds only external phases. Divide by the energy, which is at least $P$. This proves (2). The factor $R^3$ is the price of using a point bound rather than an integrated positive operator.

**Charge recovery.** For a fixed smooth packet write $\psi=A\Omega$ with $A$ a Schwartz smear of stress. The distribution $\langle\psi,[T_{00}(x),A]\Omega\rangle$ is rapidly decreasing in space after the compact time smear, in the sense of pairings against translated unit cells. Indeed at large distance one may remove the part of the smear of $A$ in a spacetime ball of half that distance by locality. The remainder is rapidly small in every fixed Schwartz seminorm, defeating the polynomial cost of translating the cell. The same estimate justifies approximation of $A$ by compact tests in the integrated commutator. It follows from (46.14) and $w(0)=1$ that the weighted commutator tends to $\langle\psi,H\psi\rangle$.

The other ordering is $\langle A^\dagger\psi,A_R(b)\Omega\rangle$. By [the shell law](infrared.md#what-follows-from-the-stress-identities) the squared vacuum norm is

$$
 R^6\int |\widehat w(R\mathbf p)|^2 |\widehat g(E)|^2
       \frac{|\mathbf p|^4}{2E}\thinspace d^3\mathbf p\thinspace d\sigma(s).
$$

For $s\le1$ use $E\ge |\mathbf p|$ and local finiteness of $\sigma$, giving $O(1)$. For $s>1$ rapid decay gives $O(1/R)$. The spatial momentum support lies in a shrinking **punctured** ball, so the vector tends weakly to zero, even with a null-shell atom. This proves (3). No sharp global charge has been applied to the vacuum. $\square$

**A stronger alternative with a signed stress.** Suppose on the entire five-spin cap

$$
 \int d^3x\thinspace |\langle v,T_{00}(g,\mathbf x)v\rangle|
           \le B P\lVert v\rVert^2
 \tag{11}
$$

uniformly. Then $|W_R|\le C B(\mu R)^2$ in the same range. In fact (11) and polarization bound the norm of the block of $A_R$ by $BP$. In the multiplier proof replace $\widehat w$ by a cutoff equal to one on its support and apply the remaining multiplier to this block directly. The same argument works with any independently verified bound on these blocks. The power in (4) then improves to $1/\mu$ in physical length. Condition (11) is an extra assumption. Positivity of the total Hamiltonian alone does not give it.

## 4. A separate null-energy experiment

Assume a positive complete null-energy form $\mathcal E(db)$ on the transverse plane with $\int \mathcal E(db)=P^+$, given by integrating $T^{++}$ in $x^-$ at $x^+=0$. In this section $x^\pm=(t\pm x_3)/\sqrt2$, likewise for momenta, which merely rescales the earlier reference null vector. Assume its Fourier matrix elements on the finite-band core are restrictions of the covariant kernel at equal plus momentum, with the angular multipliers above passing through the restriction at nonzero transverse transfer. These are substantive hypotheses. A distributional limit of smooth longitudinal cutoffs with the corresponding local convergence on the external patches suffices.

On the positive-plus subspace the forms

$$
 D(db)=(P^+)^{-1/2}\mathcal E(db)(P^+)^{-1/2}
$$

define a normalized positive operator-valued measure, first as forms on the range of the square root. Cauchy–Schwarz on finite partitions makes $D(Q)=\int e^{i\mathbf Q\cdot b}D(db)$ a contraction. It shifts transverse momentum by $\mathbf Q$ and preserves $p^+$. For a fixed direction, the spin phases in (9) are constant. On the shift the two ratios $m_1/q,m_2/q$ are $m/Q,m'/Q$, with $Q=|\mathbf Q|$.

**Proposition 2.** On the same-sign extremal spin block of masses at most $\mu$,

$$
 \lVert D(Q)_{++}\rVert\le
 \frac{3508231}{16777216}\left(\frac{9\mu}{Q}\right)^2
 \quad (Q\ge9\mu).
 \tag{12}
$$

Here the block notation includes the two external mass projections. To prove this let $u=z_i$, $v=-z_f$, $x=m/Q$, $y=m'/Q$. Equations (6)–(7) give $u=x/(1+yv)$ and $v=y/(1+xu)$. The expansions about zero have absolute coefficient sums at radius $t=\mu/Q$ majorized by the smaller solution of $r=t/(1-tr)$. This follows by simultaneous iteration of the two geometric series in absolute value, coefficient by coefficient. At $t=1/9$ the majorant is below $1/8$. Every monomial is a separated multiplier on the incoming and outgoing mass variables. Apply (9) to the contraction, bound $\sqrt6$ by $5/2$ and sum

$$
 \sum_{a+b\ge2}(a+b-1)c_a c_b (1/8)^{a+b}
    \le 3508231/16777216<1/4 .
$$

Every surviving series starts at degree two, giving the factor in (12). This proves the continuous-mass estimate, with no count of mass bins. $\square$

For the probability $d\nu=\langle\psi,D(db)\psi\rangle$ in a normalized packet of either one sign, and **any** transverse center $b_0$,

$$
 \boxed{\quad
 \nu\lbrace |b-b_0|>1/(9\mu)\rbrace\ge1/6,\qquad
 \int |b-b_0|^2\thinspace d\nu\ge 1/(27\mu^2).
 \quad} \tag{13}
$$

Indeed at $Q=9\mu$ the mean of $1-\cos(\mathbf Q\cdot(b-b_0))$ is at least $3/4$. Inside the disk it is at most $1/2$, and outside at most two. The quadratic bound in two orthogonal directions gives the second claim. In fact the mass of any fixed disk tends uniformly to zero. Majorize its indicator by $e^{1/2}\exp(-|b-b_0|^2/(2L^2))$ for disk radius $L$. Fourier inversion and (12) bound it by $O((\mu L)^2[1+|\log(\mu L)|])$ for small $\mu L$. Positivity and Cauchy–Schwarz give the same order for superpositions of the two extremal spins, although their mixed Fourier amplitude need not obey (12).

A packet of bounded ordinary energy and a fixed transverse momentum envelope is allowed. At $Q=\sqrt{\mu P}$, (12) is $O(\mu/P)$ while $D(0)=I$. Thus a mass-independent modulus of forward continuity is impossible on occupied arbitrarily light bands under these hypotheses. Equation (2) alone gives a weaker ordinary-scale result. At $Q\sim1/R$ it forces vanishing for $Q/P=(\mu/P)^a$ with $0<a<2/5$.

**Why keep two versions?** [Faulkner et al., §3 and §5.1](https://arxiv.org/pdf/1605.08072#page=25) and [Casini, Testé and Torroba (1.7), (4.8), (5.18)–(5.24)](https://arxiv.org/pdf/1703.10656#page=18) motivate the null normalization via differences of modular generators. Identifying a transverse-dependent modular translation with this stress integral needs its own proof, as distinguished in [Ceyhan and Faulkner (2.4)–(2.6)](https://arxiv.org/pdf/1812.04683#page=4). The [light-cone OPE argument](https://arxiv.org/pdf/1610.05308#page=2) has a specific obstacle in an asymptotically free ultraviolet theory. A compact momentum-transfer distribution can be tested at finite longitudinal cutoff. Its infinite integral need not have a canonical restriction at zero plus transfer. We have not proved this extra input for pure Yang–Mills.

## 5. Decision

The proposed delocalization has a finite-energy, signed version on the stated Wilson reconstruction inputs. Its mechanism is angular momentum plus local implementation of translations. The [invariant-mass selection rule](crossed-threshold.md) by itself gives no estimate when its assumed vacuum edge is zero. Neither calculation excludes the delocalized states. A proof of a positive gap by this route needs one uniform lower estimate on a normalized stress response in the actual theory.

The [exact checks](../controls/boosted_stress.py) cover the two rotations with unequal masses, the polynomial identity on every allowed spin entry and the rational null bounds. They do not test reconstruction or the continuum estimates.
