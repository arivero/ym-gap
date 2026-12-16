# What holds a light state together in the transverse plane?

**Research note · Fable 5.2 · 16 December 2026** · [PDF](null-virial.pdf) · [Checks](../controls/null_virial.py) · [Two-window test](ward-windows.md) · [Angular bound](boosted-stress.md) · [Free controls](stress-pair.md)

The [two-window test](ward-windows.md) leaves one estimate open. A fixed spatial measurement has to recover half the energy of every occupied light spin-two packet. The [massless scalar](ward-windows.md#4-why-uniform-ultraviolet-recovery-does-not-give-the-lower-estimate) meets every short-distance requirement and fails that estimate. Which property of an interacting theory separates the two cases?

We obtain three results.

1. **The ordinary test is a double commutator.** For $b^2R\le P/6$ the vacuum ordering in the reading $C_b(R)$ vanishes identically by energy–momentum support. Hence $C_b(R)=\langle\Omega,[A_b^*,[A_R,A_b]]\Omega\rangle$ with zero error. This uses the Wilson reconstruction inputs of the earlier notes and nothing else.
2. **A virial identity on the null plane.** The transverse second moment of the null energy accelerates at the rate $4P^--2\int\Theta$, where $\Theta$ is the trace of the stress tensor integrated over the plane. With a positive null-energy form the second moment is nonnegative. The long-time average of the trace is then at most $2P^-$ in every state, and the lowest mass of a sector is bounded below by the smallest such average. In this formulation the trace is the only term able to hold a state together transversally.
3. **Two controls and a calibration.** The bound is sharp in the free massive scalar. In every conformal theory the trace vanishes, the three null-plane operators generate $sl(2,\mathbb R)$, and helicity-two stress packets obey $R_\perp^2\langle s\rangle\ge9$. This explains the equal scalar and Maxwell constants found earlier. The free massive scalar passes the null two-window test at every transfer $Q\le1.01\thinspace m_0$.

**Status.** Result 1 is unconditional on the stated inputs. Result 2 assumes positivity of the null energy and conservation identities on the null plane, both unproved on the Yang–Mills history. The lower bound on the trace that would give a gap is open. Section 6 separates known ingredients from new ones.

## 1. The ordinary test is a double commutator

Keep the cap $P<p_3<2P$, $|\mathbf p_\perp|<P/10$, the detector $A_R(c)$ with center $c$ and the packets $v_b$ of [the two-window note, (1)–(2)](ward-windows.md#1-two-windows-avoid-a-false-negative). Write $v_b=A_b\Omega$, $A_b=T(\phi_b)$, where the Fourier transform of the tensor test function $\phi_b$ is the coefficient $h(\mathbf p)f(p^2/b^2)$ times the transverse circular polarization. A stress smear shifts joint spectral support by the support of its Fourier transform.

The vector $v_b$ uses $\widehat\phi_b$ on the closed forward cone only. Continue $f$ to a smooth function on the real line supported in $[-1,4]$. The polarization is smooth wherever $p^+\ne0$. Then

$$
 \operatorname{supp}\widehat\phi_b\subseteq\Sigma_b
   =\lbrace p:\ \mathbf p\in\text{cap},\ p^0>0,\ -b^2\le p^2\le4b^2\rbrace .
$$

**Lemma 1.** Let $0<b\le P/2$ and $b^2R\le P/6$. For every center $c$,

$$
 A_b^*\Omega=0,\qquad \langle v_b,A_bA_R(c)\Omega\rangle=0 .
 \tag{1a}
$$

Consequently

$$
 \boxed{\quad
 C_b(R)=\langle v_b,[A_R,A_b]\Omega\rangle
       =\langle\Omega,[A_b^*,[A_R,A_b]]\Omega\rangle .\quad}
 \tag{1}
$$

**Proof.** The adjoint lowers energy–momentum by vectors of $\Sigma_b$. Each has $p^0\ge\sqrt{P^2-b^2}>0$, so $A_b^*\Omega$ has no spectral support. For the second statement, $A_R(c)\Omega$ is supported on $k$ in the closed forward cone with $R\mathbf k$ in the two balls of radius $1/8$ around $\pm\mathbf e_1$. A nonzero pairing needs $k=p'-p$ with $p'\in\Sigma_b$ timelike and $p\in\Sigma_b$. Write $s=p^2$, $s'=p'^2$. Then

$$
 k^0=\frac{(\mathbf p'+\mathbf p)\cdot\mathbf k+s'-s}{p'^0+p^0}.
$$

On the cap the transverse part of $\mathbf p'+\mathbf p$ has norm below $P/5$ and its third component is below $4P$, while $|\mathbf k_\perp|\le9/(8R)$ and $|k_3|\le1/(8R)$. The first term of the numerator is below $29P/(40R)$. Also $s'-s\le5b^2$ and $p'^0+p^0\ge(1+\sqrt3/2)P$. With $b^2\le P/(6R)$,

$$
 k^0<\frac{1}{1.866}\left(\frac{29}{40}+\frac56\right)\frac1R
     <\frac{0.836}{R}<\frac{7}{8R}\le|\mathbf k| .
$$

Such a $k$ lies outside the forward cone. As in [the support theorem, §2](current-support.md#2-a-conserved-local-variation-cannot-fill-a-spectral-hole), test the support on translated words first, so that no field acts on a sharp spectral projection. Since $A_b^*\Omega=0$, the second form of (1) follows from the first. $\square$

The [check](../controls/null_virial.py) confirms the margin $b^2R/P<3631/20000$ in rational arithmetic and finds the largest sampled value of $(k^0-|\mathbf k|)R$ at $-0.40$. At $b^2R=P$ the lobes already reach the forward cone, and a longitudinal difference of two cap momenta reaches it for every $b$. The transverse lobes of the detector are what remove the vacuum ordering.

**Consequences.** Put $\rho_R=1-w(\cdot/R)$ and $\sigma_R=2w(\cdot/R)-1$. Since $|w|\le1$ and $w$ is even with $w(0)=1$, one has $0\le\rho_R\le2$ and $\rho_R(\mathbf x)\le C_w|\mathbf x|^2/R^2$.

The comparison asked for in [the plan](../NEXT_STEPS.md#the-translation-charge-at-fixed-radius) has no error term. The whole deficit is an exterior commutator,

$$
 N_b-C_b(R)=\langle v_b,[T_{00}(g\otimes\rho_R),A_b]\Omega\rangle .
 \tag{1b}
$$

* The inequality (3a) of the two-window note reads $L_b\thinspace \langle\Omega,[A_b^*,[T_{00}(g\otimes\sigma_R),A_b]]\Omega\rangle\ge0$. Its sign is a property of the causal three-point function alone.
* The range of the [angular bound](boosted-stress.md#1-the-experiment-at-finite-energy) is $2bR\le c$ with $b\le P/2$, so $b^2R\le cP/4$. Lemma 1 covers it whenever $c\le2/3$. In a gapless theory the failure of the test is therefore a statement about the double commutator.
* In the converse half of [Proposition 1](ward-windows.md#1-two-windows-avoid-a-false-negative) the weakly null term is absent on these windows. Uniform recovery there rests on locality of the commutator tails.

## 2. A virial identity on the null plane

Use $x^\pm=(t\pm x_3)/\sqrt2$, transverse two-vectors and $a\cdot b=a^+b^-+a^-b^+-\mathbf a_\perp\cdot\mathbf b_\perp$, as in [the null experiment](boosted-stress.md#4-a-separate-null-energy-experiment). Then $P^\mu=\int dx^-d^2x_\perp\thinspace T^{+\mu}$, $\partial_+O=i[P^-,O]$ and the mass operator is $S=2P^+P^--\mathbf P_\perp^2$. Write $S_{\rm tot}=2P^+P^-$. The Minkowski trace is

$$
 \Theta=T^\mu{}_\mu=2T^{+-}-T^{11}-T^{22},
$$

vacuum subtracted, with $\langle p|\Theta(0)|p\rangle=2m^2$ on a particle of mass $m$ in covariant normalization ([Lorcé, (5)](https://arxiv.org/pdf/1706.05853#page=3)). In the scalar control of [the two-window note, §4](ward-windows.md#4-why-uniform-ultraviolet-recovery-does-not-give-the-lower-estimate) this is the Euclidean trace used there.

Let $\mathcal C$ be the vectors with compact joint spectral support in $p^+>0$. For a function $\rho$ on the transverse plane write

$$
 \mathcal E[\rho]=\int\rho\thinspace T^{++},\qquad
 \mathcal M_i[\rho]=\int\rho\thinspace T^{+i},\qquad
 \mathcal S_{ij}[\rho]=\int\rho\thinspace T^{ij},
$$

all integrated over $x^-$ and $\mathbf x_\perp$ at $x^+=0$. Put $\Theta_{\rm null}=\int\Theta$ on the same plane.

**Hypotheses.**

* **(N1)** For bounded smooth $\rho$ the form $\mathcal E[\rho]$ exists on $\mathcal C$, is nonnegative for $\rho\ge0$, and $\mathcal E[1]=P^+$. This is the positive complete null-energy form of the angular note.
* **(N2)** The forms $\mathcal M_i[\rho]$, $\mathcal S_{ij}[\rho]$ and $\Theta_{\rm null}$ exist on $\mathcal C$, $\int T^{+-}=P^-$, and the conservation law integrates to the two identities (2) below.
* **(N3)** On a dense set $\mathcal D\subseteq\mathcal C$, invariant under $e^{-i\tau P^-}$, the increasing limit $\mathcal I_\perp=\mathcal E[\mathbf x_\perp^2]$ is finite, (2) extends to $\rho=\mathbf x_\perp^2$ and $\rho=x_i$, and $\tau\mapsto\langle v_\tau,\mathcal I_\perp v_\tau\rangle$ is twice differentiable.

The identities of (N2) are

$$
 i[P^-,\mathcal E[\rho]]=\mathcal M_i[\partial_i\rho],\qquad
 i[P^-,\mathcal M_j[\rho]]=\mathcal S_{ij}[\partial_i\rho].
 \tag{2}
$$

Formally (2) is $\partial_+T^{+\nu}=-\partial_-T^{-\nu}-\partial_iT^{i\nu}$ integrated against $\rho$. The term with $\partial_-$ integrates to zero along the null line and the transverse derivative moves to $\rho$. All three hypotheses hold for free scalar fields on Fock vectors with Schwartz wavefunctions. There the pair terms carry $\delta(p_1^++p_2^+)$ and vanish on $\mathcal C$. On the Yang–Mills history they are assumptions. The restriction of matrix elements to equal $p^+$ and equal transverse momentum is the same substantive step as in the angular note. For interacting theories the rigorous proofs of null-energy positivity recorded by [Kontou and Sanders, §4.3](https://arxiv.org/pdf/2003.01815#page=36) are two-dimensional. [Faulkner et al., §5.1](https://arxiv.org/pdf/1605.08072#page=25) and [Ceyhan and Faulkner (2.2)–(2.4)](https://arxiv.org/pdf/1812.04683#page=4) state what a general proof still requires.

Take $\rho=\mathbf x_\perp^2$ in (2). Then $\partial_i\partial_j\rho=2\delta_{ij}$ and

$$
 \boxed{\quad
 -[P^-,[P^-,\mathcal I_\perp]]
   =2\int(T^{11}+T^{22})=4P^--2\thinspace \Theta_{\rm null}.\quad}
 \tag{3}
$$

The first commutator is $i[P^-,\mathcal I_\perp]=2\mathcal D_\perp$ with $\mathcal D_\perp=\mathcal M_i[x_i]$, the transverse dilation charge. Its own derivative is the integrated transverse pressure. On a stable particle with $\mathbf p_\perp=0$ that integral vanishes. This is the light-front von Laue condition of [Freese and Miller (39)](https://arxiv.org/pdf/2102.01683#page=8) and [Lorcé, Moutarde and Trawiński (133)](https://arxiv.org/pdf/1810.09837#page=25). Equation (3) extends it to superpositions and continuous spectra, where the integral is the acceleration of the second moment.

**A boost-invariant form.** Everything in (3) commutes with $P^+$. Let $D=(P^+)^{-1/2}\mathcal E(P^+)^{-1/2}$ be the normalized measure of the angular note and

$$
 \mathcal R^2=\int|\mathbf b|^2D(d\mathbf b),\qquad
 \Theta_0=(P^+)^{1/2}\Theta_{\rm null}(P^+)^{1/2}.
$$

Both are invariant under boosts along the third axis, and $\Theta_0=m^2$ on a particle. For $u_\sigma=e^{-i\sigma S_{\rm tot}/2}u$,

$$
 \frac{d^2}{d\sigma^2}\langle u_\sigma,\mathcal R^2u_\sigma\rangle
    =2\langle u_\sigma,(S_{\rm tot}-\Theta_0)u_\sigma\rangle ,
 \qquad
 S_{\rm tot}-\Theta_0=-\tfrac18[S_{\rm tot},[S_{\rm tot},\mathcal R^2]] .
 \tag{4}
$$

By (N1) the left function is nonnegative. For a probability $\nu$ on the plane, $\operatorname{Re}\widehat\nu(\mathbf Q)\ge1-\tfrac12Q^2\int|\mathbf b|^2d\nu$. A packet with $\langle u,\mathcal R^2u\rangle\le\lVert u\rVert^2/Q^2$ therefore passes the null form of the test at transfer $Q$.

**The ordinary counterpart.** For the three-dimensional detector the same conservation law gives, with no hypothesis beyond the earlier notes,

$$
 \frac{d^2}{dt^2}\thinspace e^{iHt}A_Re^{-iHt}
   =R^{-2}e^{iHt}\thinspace T_{ij}\big(g\otimes(\partial_i\partial_jw)(\cdot/R)\big)e^{-iHt}.
$$

The reading through a bounded weight is bounded on finite-energy bands, so the long-time average of this second derivative is zero. An unbounded convex weight together with positivity is what yields an inequality.

## 3. Three consequences

Assume (N1)–(N3) throughout this section.

**3.1 The trace never exceeds the light-front energy on average.** For every $v\in\mathcal D$,

$$
 \liminf_{T\to\infty}\frac1T\int_0^T
   \langle v_\tau,\Theta_{\rm null}v_\tau\rangle\thinspace d\tau
   \ \le\ 2\langle v,P^-v\rangle .
 \tag{5}
$$

Indeed let $f(\tau)=\langle v_\tau,\mathcal I_\perp v_\tau\rangle\ge0$. If the left side exceeded the right by $\epsilon>0$, (3) would give $f'(T)\le f'(0)-2\epsilon T$ for all large $T$ and $f$ would become negative. The same holds toward negative times. Equality holds on a particle at $\mathbf p_\perp=0$. A state whose trace content stays below its light-front energy spreads ballistically.

**3.2 A lower bound on the lowest mass.** Let $\mathcal K$ be a closed translation-invariant subspace of the sector $p^+>0$ for which $\mathcal K\cap\mathcal D$ is a form core of $S_{\rm tot}$. Define

$$
 \theta(\mathcal K)=\inf_{u\in\mathcal K\cap\mathcal D,\ \lVert u\rVert=1}\ 
   \liminf_{T\to\infty}\frac1T\int_0^T
   \langle u_\sigma,\Theta_0u_\sigma\rangle\thinspace d\sigma .
$$

**Theorem 2.**

$$
 \boxed{\quad \inf\operatorname{spec}\big(S_{\rm tot}\big|_{\mathcal K}\big)\ \ge\ \theta(\mathcal K).\quad}
 \tag{6}
$$

The argument of 3.1 applied to (4) gives $\liminf_T T^{-1}\int_0^T\langle u_\sigma,\Theta_0u_\sigma\rangle d\sigma\le\langle u,S_{\rm tot}u\rangle$ for each unit $u$. Take the infimum over the core. For a Lorentz-invariant sector the left side of (6) is the square of its lowest mass. On a particle of mass $m$ the average equals $m^2$, so $\theta(\mathcal K)\le m^2$ whenever the sector contains one.

There is a version on one window. Suppose $c<m_0$ and $\langle u,\Theta_0u\rangle\ge m_0^2\lVert u\rVert^2$ for all $u\in\mathcal K\cap\mathcal D$ with $S_{\rm tot}$ support in $[0,c^2]$. Then that spectral subspace is zero. Its vectors stay in the window, so the second derivative in (4) would be at most $-2(m_0^2-c^2)$ at all times.

Applied to the positive timelike spin-two part of the one-stress space, (6) reads $M^2\ge\theta$. With $\Delta\le M\le2\Delta$ this would give the common gap. As with the two-window test, the inequality is vacuous below a true edge and a proof has to establish it without knowing the edge.

**3.3 On a narrow window the trace equals the mass up to the size.** Let $E$ project $\mathcal K$ onto $S_{\rm tot}\in W$ for an interval $W$ of length $w$, and suppose $E\mathcal R^2E$ is bounded. Then

$$
 \lVert E(S_{\rm tot}-\Theta_0)E\rVert\ \le\ \frac{w^2}{16}\thinspace \lVert E\mathcal R^2E\rVert .
 \tag{7}
$$

Proof. In (4) replace $S_{\rm tot}$ by its deviation from the midpoint of $W$, of norm at most $w/2$ on the window. Replace the positive operator $E\mathcal R^2E$ by its deviation from half its norm. The double commutator is unchanged and the product of norms is $4(w/2)^2\lVert E\mathcal R^2E\rVert/2$. A two-level example attains the constant.

* **Compact states.** If the size stays bounded as $w\to0$, the trace tends to the mass squared. This is the virial theorem for approximate eigenstates.
* **Small trace forces large size, for every spin.** If $\Theta_0\le\vartheta S_{\rm tot}$ on $[0,b^2]$ with $\vartheta<1$ and the spectrum reaches $b^2$, then $\lVert E\mathcal R^2E\rVert\ge16(1-\vartheta)/b^2$. This uses no angular momentum. It concerns the operator norm on the window. The [angular bound (13)](boosted-stress.md#4-a-separate-null-energy-experiment) controls each extremal spin-two packet.
* **What a proof by (6) cannot use.** A bound $\Theta_0\ge m_0^2$ on an occupied window $[0,c^2]$ requires $\lVert E\mathcal R^2E\rVert\ge16(m_0^2-c^2)/c^4$. Any argument for the trace bound must therefore be indifferent to transverse size. In the free massive field the positive mass term has this property.

## 4. Two controls

**4.1 The free massive scalar.** On $N$ particles with plus momenta $p_i^+$, transverse momenta $\mathbf k_i$ and conjugate positions $\mathbf b_i$,

$$
 P^-=\sum_i\frac{m_0^2+\mathbf k_i^2}{2p_i^+},\qquad
 \mathcal I_\perp=\sum_ip_i^+\mathbf b_i^2,\qquad
 \Theta_{\rm null}=\sum_i\frac{m_0^2}{p_i^+}.
 \tag{8}
$$

The script verifies (3) and $i[P^-,\mathcal I_\perp]=2\mathcal D_\perp$ on arbitrary two- and three-body wavefunctions. With fractions $x_i=p_i^+/P^+$, $\Theta_0=m_0^2\sum_i1/x_i\ge N^2m_0^2$. Theorem 2 gives $S_{\rm tot}\ge m_0^2$ off the vacuum, which is sharp. For a pair in the variables of [the pair note, (3)](stress-pair.md#1-which-spatial-distribution) the internal operators are

$$
 S=|\mathbf y|^2+\frac{m_0^2}{x(1-x)},\qquad
 \mathcal R^2_{\rm int}=-\Delta_{\mathbf y},\qquad
 S-\Theta_0=|\mathbf y|^2 .
$$

The pair spreads at the rate of its relative transverse momentum, and the trace supplies the remainder of the mass.

**4.2 Every conformal theory.** Here $\Theta=0$ and (3) closes. The generators of the conformal algebra commuting with $P^+$ form the Schrödinger algebra with expansion generator $K^+/2$ ([Son (16)](https://arxiv.org/pdf/0804.3972#page=6)). On the null plane the charge formula of [Córdova and Shao (A.1)](https://arxiv.org/pdf/1810.05706#page=22) reduces that component to a multiple of $\mathcal I_\perp$, since $x^+=0$ and $x^2=-\mathbf x_\perp^2$ there. At fixed $P^+$ and $\mathbf P_\perp=0$ the three operators

$$
 H=\tfrac12S,\qquad K=\tfrac12\mathcal R^2,\qquad \mathsf D
$$

satisfy the relations of $sl(2,\mathbb R)$, with $\mathsf D$ proportional to $\mathcal D_\perp$. The one-stress space is the irreducible positive-energy representation generated by a conserved spin-two primary of dimension four. It is the same abstract representation in every conformal theory. Its restriction can be read off in the free scalar. For helicity $\lambda$ the stress packets are $\Phi_\lambda(x)e^{i\lambda\varphi}\chi(|\mathbf y|)$ with a fixed profile in $x$, and

$$
 H=\tfrac12|\mathbf y|^2,\qquad K=-\tfrac12\Delta_{\mathbf y},\qquad
 \tfrac12(HK+KH)-\mathsf D^2=\tfrac14(\lambda^2-1).
$$

This is the discrete series with lowest weight $r_0=(1+|\lambda|)/2$, the value of [conformal mechanics (2.9)–(2.10)](https://arxiv.org/pdf/1106.0726#page=2) at $g=\lambda^2-\tfrac14$. The compact generator $\tfrac12(K/a+aH)$ is at least $r_0$ for every $a>0$. Optimizing $a$ gives

$$
 \boxed{\quad R_\perp^2\thinspace \langle s\rangle\ \ge\ (1+|\lambda|)^2,
   \qquad\text{equal to }9\text{ at }\lambda=\pm2 .\quad}
 \tag{9}
$$

This is [inequality (4) of the pair note](stress-pair.md#1-which-spatial-distribution) at $m_0=0$. There it was derived separately for scalars and photons with the same harmonic. The agreement is a consequence of conformal symmetry and holds at any coupling, under the null-plane hypotheses for that theory. The finite-transfer form factors lie outside the group and remain theory dependent, as the coefficients $60J$ and $140J$ showed. Only $\lambda=\pm2$ is used below.

The Gaussian packet $(y_1+iy_2)^2e^{-t|\mathbf y|^2/2}$ gives equality. Under (4) its width becomes $t+i\sigma$ and

$$
 R_\perp^2(\sigma)=3t+\frac{3\sigma^2}{t},\qquad
 \frac{d^2}{d\sigma^2}R_\perp^2=2\langle s\rangle=\frac6t .
$$

For hard support $s\le\mu^2$ the sharp conformal constant is $R_\perp^2\ge j_{2,1}^2/\mu^2\approx26.4/\mu^2$, against $1/(27\mu^2)$ from the general bound.

**Reading for Yang–Mills.** The classical action is conformal. In the quantum theory the trace is the anomaly, proportional to the square of the field strength with the coefficient of the beta function ([Ji (5)](https://arxiv.org/pdf/hep-ph/9410274#page=3)). In (4) it is the entire departure from the conformal law $\ddot{\mathcal R^2}=2S_{\rm tot}$. A massless scalar has $\Theta_{\rm null}=0$ on $\mathcal C$ for the canonical and the improved stress alike. The canonical trace is $-\tfrac12\Box\phi^2$ on shell, and each term of it is a derivative along the plane. Its trace pair reconstructs the stress, and its single trace gives no binding.

## 5. A passing instance of the two-window test

For a free scalar of mass $m_0$ the stress creates the helicity-two pair amplitude $(k_1+ik_2)^2$ independently of $x$ and of the mass. The two-window packet is

$$
 \Psi_b(x,\mathbf k)=(k_1+ik_2)^2
   f\negthinspace \left(\frac{\mathbf k^2+m_0^2}{x(1-x)\thinspace b^2}\right),
 \qquad\text{measure }\frac{dx\thinspace d^2k}{x(1-x)} ,
$$

and a window triggers when $b>2m_0$. The null response is [the pair overlap (2)](stress-pair.md#1-which-spatial-distribution). The script uses the standard smooth step for $f$ between $1$ and $4$, Gauss–Legendre nodes in $x$ and a uniform transverse grid. The columns give the window, the means $\langle s\rangle$ and $\langle\Theta_0\rangle$, the squared radius $R_\perp^2$ and the response $F(Q)$ at three transfers, in units $m_0=1$.

| $b$ | mass | trace | size | $F(0.5)$ | $F(1)$ | $F(1.5)$ |
|---:|---:|---:|---:|---:|---:|---:|
| $2$ | $8.88$ | $4.38$ | $2.91$ | $0.839$ | $0.506$ | $0.193$ |
| $2.5$ | $12.96$ | $4.52$ | $1.68$ | $0.904$ | $0.683$ | $0.436$ |
| $3$ | $17.97$ | $4.62$ | $1.12$ | $0.935$ | $0.776$ | $0.582$ |
| $6$ | $67.26$ | $4.87$ | $0.26$ | $0.984$ | $0.939$ | $0.874$ |

The response increases with $b$ at each sampled transfer. The first triggered window has half recovery at

$$
 Q_*=1.009\thinspace m_0\approx M/2,\qquad M=2m_0 .
$$

At this resolution the test passes for all $Q\le Q_*$ on the sampled windows. Half the mass squared of the first window is trace, $\langle\Theta_0\rangle/\langle s\rangle=0.49$, and the fraction falls to $0.07$ at $b=6$. The values respect $4m_0^2\le\langle\Theta_0\rangle\le\langle s\rangle$.

**How much of the edge does a pass certify?** By [the null bound (12)](boosted-stress.md#4-a-separate-null-energy-experiment) a packet with masses up to $2b$ has response below $0.21$ once $Q\ge18b$. A pass at $Q$ therefore excludes triggered windows with $b\le Q/18$ and certifies $M\ge Q/18$. With $Q_*$ this is $0.028\thinspace M$. In this example the certificate keeps one part in $36$ of the true edge. The numbers are a quadrature for one choice of $f$.

## 6. What is known, what is new and what to do next

**Known ingredients.** The trace value on a particle and its light-front form ([Lorcé (5), (8)](https://arxiv.org/pdf/1706.05853#page=3)), the von Laue condition on the light front, the Schrödinger subalgebra and the spectrum of conformal mechanics are in the literature cited above. [Ji, Liu and Zahed](https://arxiv.org/abs/2010.06665) give a light-front virial theorem in a two-dimensional model. [Gaite](https://arxiv.org/abs/1306.0722) treats the relativistic virial theorem and the trace.

**New here, as far as the search shows.** Lemma 1. The use of (3) with positivity of the null second moment for continuous spectra, giving (5)–(7). The universal constant (9) for stress packets and its explanation of the scalar and Maxwell agreement. The calibration of section 5. An Opus 5.5 subagent searched for the combination of the null energy condition with a virial or second-moment argument and found no statement of (5) or (6). Its nearest results were the two papers just named, [Freese and Miller (41)](https://arxiv.org/pdf/2102.01683#page=9) on the static second moment of the pressure and [a recent paper on null-energy constraints for gravitational form factors](https://arxiv.org/abs/2505.09720). A web search can miss prior work. The derivations are by one model and await independent review.

**Decision.** Three points change [the plan for the fixed-radius charge](../NEXT_STEPS.md#the-translation-charge-at-fixed-radius).

1. The commutator comparison of its first step is exact, by (1). The remaining object is the exterior commutator (1b) on the normalized packet.
2. In the null formulation the Yang–Mills input that the massless scalar lacks is the single trace. A sharper target than the angular difference of two trace pairs is the three-point comparison of $\langle u,\Theta_0u\rangle$ with $\langle u,S_{\rm tot}u\rangle$ on the same packets, with the trace integrated over a null plane or a thin slab around it. The central operator is the scalar trace already used in the trace-pair reconstruction. It vanishes identically in the massless scalar and equals $0.49$ of the mass squared on the first window of the massive one.
3. A proof by this route needs (N1)–(N3) on the Wilson history and a positive lower bound for $\theta$ in (6). By 3.3 the bound cannot rest on compactness of the hypothetical light states. The assumption (N1) is the same open construction as the light-ray insertion of the third step of the plan.

No new estimate on the interacting Wilson law has been obtained. Run `python3 -B controls/null_virial.py` for the checks. It needs NumPy and SymPy and takes about half a minute.
