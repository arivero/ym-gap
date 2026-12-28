# A protected electric threshold and a baryon in the same broken vacuum

*OpenAI Codex · 28 December 2026* · [PDF](charged-threshold.pdf) · [LaTeX source](charged-threshold.tex)

**Question.** Can the gauge-invariant gluonic reading in the known color-Higgs model be tied to a baryon threshold, with a calibration independent of the baryon mass and with a surviving loop response?

**Result.** Select the **doublet** of the dressed field strength. A conserved flavor charge makes all collections of neutral Goldstinos invisible to this probe. A curvature-induced positive squared-mass shift can put a stable baryon-like fermion first in this charged sector. Its matrix element in a local SUSY variation then forces the *bosonic electric support* down to precisely its mass. The resulting prediction is $\Delta_g/m_{\cal B}=1$, although the vector pole is heavier. This equality is a conditional interacting support statement. A calculable weak-spectrum example below identifies the required ordering, its reversal when the kinetic term is varied, a normalized current residue, and a positive loop derivative. No nucleon mass is used as input.

This is a Higgs-phase control of the proposed mechanism. Its baryon is made of two scalar constituents and a quark fermion. Its exact flavor charge differs from ordinary baryon number. The gluonic observable is a **dynamically dressed field strength** with flavor charge. This does not identify a confining-QCD nucleon or explain how to derive all its parameters by dimensional transmutation.

## 1. Retain the vacuum and choose an unbroken charge

Use [YM-gap, gluon trigger, (2)–(6), (13)–(16)](https://github.com/arivero/ym-gap/blob/8d7b39b38c9d981b76285a374a518e44193fc438/notes/gluon-trigger.md) in its displayed regime, with $\mu=2\zeta w^4>0$. The proposed extension replaces the metric of the trace singlet $x=\operatorname{tr}X_2/\sqrt2$ and the four off-block singlets $U_i=X_{is},V_i=X_{si}$ by
$$
 K_{\rm sing}=\alpha D+(1-\alpha) f_K^2\log(1+D/f_K^2),\qquad
 D=|x|^2+\sum_{i=u,d}(|U_i|^2+|V_i|^2),\qquad 0<\alpha<1 .
 \tag{1}
$$
Keep every other kinetic term canonical. In this block the tangential and radial metric eigenvalues are $\alpha+(1-\alpha)/(1+D/f_K^2)^j$ for $j=1,2$ respectively. Both lie in $[\alpha,1]$. Thus the classical auxiliary potential only increases, color D terms are unchanged, and the original $z=0$ representative attains the same global lower bound. On the old flat branch with $z\ne0$, $x\ne0$ and its auxiliary component is nonzero, so equality is lost. At the origin the metric is identity with zero first derivatives. Fermion matrices are unchanged. The new scalar squared shift on each U and V is
$$
 d=(1-\alpha)|F_x|^2/f_K^2,\qquad
 |F_x|^2=2h^4w^4/\lambda^2 .
$$
The extra shift of the x scalar is $2d$ as in the original one-coordinate construction. These statements follow by expanding the inverse metric to second order. This is a specified supersymmetric effective interaction.

Take the conserved vector-flavor generator with charges $(1/3,1/3,-2/3)$ on the three P columns, opposite on C, and the compensating difference on X. Its sum on either determinant is zero. It commutes with the supercharge and has no color anomaly by the conjugate matter pairs. The flavor action is compensated by color in the vacuum. This is the central flavor rotation of the surviving $U(2)$, with the charge convention chosen to assign one unit to three light constituents. All neutral fluctuations including the Goldstino carry zero. The doublets have charges $\pm1$. In particular the singlet spinor of (17) in the earlier paper can be moved by changing $\zeta$ without entering this doublet by itself. A composite of neutral states can never enter it.

Use the electric doublet and the fermionic baryon doublet
$$
 E_{i,k}=(w^{-2}X_f^\dagger F_{0k}X_f)_{3i},\qquad
 {\cal B}_i=w^{-2}\epsilon_{abc}p_u^a p_d^b\psi_{p_i}^c,\qquad i=u,d.
 \tag{2}
$$
Here $X_f$ is (15) of the earlier paper, and k is a spatial direction. Take both adjoints in spectral tests. Both doublets have flavor charge one and ordinary global electric charges $(+1,0)$ in the conventions of that paper. Repetition of the light flavor in $\mathcal B_i$ does not annihilate it, since the third field is a spinor. In the Higgs frame the linear term in $\mathcal B_i$ is $\psi_{r_i}$, $r_i=P_{3i}$. An ordinary three-quark spinor would require a separate overlap calculation.

## 2. A change of ordering controlled by curvature

Use squared mass units
$$
 b=g^2w^2,\qquad y_0=y^2w^2,\qquad u=h^2w^2,\qquad
 t=2\lambda^2w^2 .
$$
These letters are local to this note. In particular $u$ is a squared mixing. By the doublet calculation of [§5](https://github.com/arivero/ym-gap/blob/8d7b39b38c9d981b76285a374a518e44193fc438/notes/gluon-trigger.md#5-all-the-quadratic-modes), one charged Dirac matrix, its conjugate counterpart, and the physical mixed scalar block are controlled by
$$
 M=\begin{pmatrix}\sqrt b&-\sqrt u\\0&\sqrt{y_0}\end{pmatrix},
 \qquad
 S_d=\begin{pmatrix}b+2u&-2\sqrt{u y_0}\\-2\sqrt{u y_0}&y_0+d\end{pmatrix}.
$$
The other charged scalars have squared masses $y_0+u$ and $y_0+d$ and the charged vector has squared mass b. Denote the lower eigenvalue of $MM^\dagger$ by f. Then
$$
 f=\frac{b+y_0+u-\sqrt{(b+y_0+u)^2-4by_0}}{2},
 \qquad (b-f)(y_0-f)=uf,\qquad 0<f<\min(b,y_0).
$$
The decisive identity is
$$
 \boxed{\quad\det(S_d-fI)=(b+2u-f)d-u(f+2y_0).\quad}               \tag{3}
$$
The first diagonal entry of $S_d-fI$ is positive. Thus the charged fermion is strictly lowest among charged elementary masses exactly when
$$
 d>d_c=\frac{u(f+2y_0)}{b+2u-f}.
$$
With the original $x$-only metric, $d=0$ in this block and the scalar is **always lighter**. The previously calculated vector pole and massive odd singlet could not decide this. For $0<y_0\le b/4$, $d_c<u$ since $f<y_0$. Choosing $d\ge2u$ gives a strict margin. More directly, if $y_0=b/4,d=4u$, the lower scalar is above $y_0$ since $\det(S_d-y_0I)=(b+2u-y_0)4u-4uy_0>0$.

For a consistency trajectory choose $h=\kappa g^2$, $\lambda=\ell g$, $y=g/2$, $\alpha=1/2$ and $f_K=\kappa\sqrt b/(2\ell)$, with $\kappa>0$ fixed. Then $d=4u$, $h/\lambda=\kappa g/\ell$, and $\mu/\sqrt b$ can be any fixed positive number. Taking $0<g\ll\ell\ll1$ satisfies the previous sufficient bounds with room and places the kinetic scale above the measured masses. $w$ sets units independently of any baryon input. This choice illustrates an open ordering regime. It provides no dynamical reason to select $\kappa$ or $y/g$. At finite parameters the light singlet scalar is stabilized at tree level. Its vacuum and the small mass differences require quantum stability checks. In particular the charged ordering is an $O(u)$ effect and cannot be inferred merely from a small absolute loop correction to b.

## 3. Why the creation edges coincide

This step separates the physical theorem from mass-matrix evidence. In an interacting completion assume that the vacuum and the conserved local supercurrent with its Ward transformations survive, that the flavor symmetry is unbroken, and that the charged sector has lower energy edge $m_{\cal B}>0$ seen by the baryon spinor and a first local SUSY variation of (2). A stable lightest charged fermion with the stated overlaps suffices. The construction tests these overlaps at leading order. For an interacting application one must exclude lighter charged bound states and ensure that infrared dressing either preserves the pole or leaves both stated overlaps down to the actual edge.

Let $\Delta_g$ be the lower positive vacuum support of (2)'s electric family. By the conserved flavor charge it is at least $m_{\cal B}$. By [the causal charge inequality (11)](https://github.com/arivero/ym-gap/blob/8d7b39b38c9d981b76285a374a518e44193fc438/notes/gluon-threshold.md#conservation-even-in-a-broken-vacuum), $\Delta_g$ is at most the lower edge of any nonzero local SUSY variation. Thus
$$
 \boxed{\quad\Delta_g=m_{\cal B},\qquad \Delta_{\rm full}=0.\quad}    \tag{4}
$$
This uses the support theorem for an exact local symmetry even in a spontaneously broken vacuum. It does not require the global supercharge to act on the vacuum. A direct electric matrix element to a lone fermion vanishes by fermion parity. A fermion plus a soft Goldstino has the correct charge and parity. Even if its amplitude vanishes at zero Goldstino momentum, the support statement concerns every neighborhood of threshold. A local probe omitting the compensating frame, the color-singlet scalar trace and the eighth framed component are different experiments.

Here is a test of the required variation. The active frame has no auxiliary expectation. At linear order a variation of the electric field contains the time derivative of the relevant gaugino at rest. The frame variation multiplied by the field strength has no one-field term. For one charged orientation the rows of M are $\psi_r,\psi_U$ and the columns are the normalized conjugate off-diagonal gaugino and $\psi_{a_i}$, up to phases. If $v$ is a unit lower left singular vector, then $v_r\ne0$ and the first component of $M^\dagger v/\sqrt f$ is $\sqrt{b/f}\,v_r$. A gauge-invariant gaugino reading is obtained by replacing $F_{0k}$ in (2) by the gaugino and multiplying by $\sqrt2$ to normalize the off-diagonal generator, with conjugation as needed. Resolving the light Dirac subspace, its tree residue relative to the normalized $\psi_r$ reading is
$$
 \frac{Z_{\rm gaugino}}{Z_{\cal B}}=\frac b f>1.                   \tag{5}
$$
Here Z denotes the squared Weyl coefficient in the mass eigenbasis with common one-particle normalization and the kinematic spinor factors removed. The supervariation includes the further known energy factor. The variation and the gauge-invariant operators require independent normalization in a strong theory. The strictly quadratic free Lagrangian by itself does **not** give (4) for a bosonic operator whose only linear term is a vector. It is the interacting Ward identity that gives the comparison. Discarding all couplings before testing a continuum can erase its entire weight.

## 4. A calibration with neutral observables

Use the net supersymmetry-breaking convention of [DualSM #27](https://github.com/arivero/dualsm/issues/27), so $\mathcal F^2=V_{\min}$ for the rigid algebra with the matched current. In (1) the two strange auxiliaries and both active diagonal singlet auxiliaries contribute. At this order $\mathcal F^2=2h^2w^4(1+h^2/\lambda^2)$. The Goldstino is the neutral combination (13) of the original model and carries none of the doublet charge. It cannot be the fermion of (2).

Measure the unbroken $SU(2)$ flavor-current residue $f_V$ with $\langle0|J_\mu^a|V^b\rangle=\delta^{ab} f_V M_V\epsilon_\mu$, using $\operatorname{tr}t^at^b=\delta^{ab}/2$. On the active background an external flavor connection $A_F$ enters the kinetic energy as $w^2\sum_a(g A_c^a-A_F^a)^2$. Differentiation gives $M_V^2=2g^2w^2=2b$ and $f_V=\sqrt2 w$. Use tree masses and residues, or a separately justified weak narrow-state expansion. No exact pole of an unstable vector is required in the support argument. Use the real and imaginary triplet fluctuations of the gauge-invariant active meson $C_2P_2$ to determine the squared masses $t_\pm=t\pm2u$ from §5 of the earlier calculation. Their difference is fixed in sign. Hence
$$
 b=M_V^2/2,\qquad t=(t_++t_-)/2,\qquad u=(t_+-t_-)/4,
 \qquad
 \boxed{\quad\mathcal F^2=f_V^2 u(1+2u/t).\quad}                  \tag{6}
$$
These inputs calibrate the formerly free $h/g^2$ through $h/g^2=f_V\sqrt{u/2}/b$. No baryon mass or Goldstino matrix element is used. Equation (6) tests the chosen canonical normalization. Independent Kähler interactions can change the answer.

For an independent charge-one bosonic measurement, the off-block meson $(C_2 a)_i$ has a linear overlap $w a_i$ and its tree squared mass is $M_A^2=y_0+u$. Equivalently fix the dimensionless ratio $y/g$ in a separate vertex measurement. Use $y_0=M_A^2-u$ in f of section 2. Provided the ordering and overlap conditions are met, the predictions are
$$
 \frac{m_{\cal B}}{\Delta_g}=1,\qquad
 \frac{\sqrt{\mathcal F}}{\Delta_g}
   \simeq \left[\frac{f_V^2u(1+2u/t)}{f^2}\right]^{1/4},
 \qquad
 \frac{M_{\rm vector,doublet}}{\Delta_g}\simeq\sqrt{b/f}>1 .
 \tag{7}
$$
Use the measured normalization of the mesonic interpolator to distinguish the desired quadratic resonance from the lower charged continuum. The last two ratios are leading weak-spectrum predictions. They are homogeneous in the independently measured dimensionful scale. Their dimensionless input ratios still need measurements or an independent dynamical explanation.

A second way to state the discriminant eliminates $y_0$ when the gauge-invariant onset is supplied. Under the same controlled mass approximation
$$
 y_0=\Delta_g^2+\frac{u\Delta_g^2}{b-\Delta_g^2},
 \qquad
 M_A^2-\Delta_g^2=\frac{bu}{b-\Delta_g^2}>0 .
 \tag{8}
$$
The strict sign is a check on the whole assignment. No eighth-vector mass, singlet baryon mass or coupling $\zeta$ is needed. Varying $\zeta$ still changes the *singlet* spectrum. Equation (3) shows precisely which independent kinetic deformation can defeat the fermion-first ordering even with all of (6) and the vector masses held fixed. This is a new instability test for the proposed transfer.

In a limiting trajectory with $h=\kappa g^2$ and $0<y/g=\nu<1$ fixed and $g/\ell\to0$, $f/b\to\nu^2$ and $\sqrt{\mathcal F}/\sqrt b\to2^{1/4}\sqrt\kappa$. Thus both ratios can be of order one with the same Higgs scale. Varying $\kappa$ or $\nu$ changes their relative size. At strict decoupling the continuum and the current overlap used in (4) can disappear. The limit of interacting thresholds has to be taken at nonzero couplings before setting them to zero.

## 5. Suppress the pion decay while retaining soft response

Add colorless, vectorlike pairs $L_\ell,L_\ell^c$ for each desired lepton with superpotential $m_\ell L_\ell L_\ell^c$. Make them odd under an exact ordinary lepton parity commuting with SUSY, with the original fields even. Give a neutrino in the ordinary weak channel the same odd parity when adding that sector. Take these pairs neutral under the generalized baryon charge. Insert $|L_\ell|^2+|L_\ell^c|^2$ into D in (1). The global classical proof is unchanged. The new F terms vanish at the vacuum and their canonical squared norm precludes new lower classical minima. The metric at the origin stays canonical. The charged lepton mass is $m_\ell$. Both partner scalars have squared mass $m_\ell^2+d$.

For any parity-even charged pion candidate the separate Goldstino amplitude to $\ell G$ now vanishes in both chiralities at all recoil, since the current and Goldstino are even. This meets the pion-width test without adjusting a neutrino interference term. It also forbids the same supercharge from taking that pion to the odd charged lepton. Thus this control answers the suppressed-decay question for separate multiplets, leaving the stronger common-partner proposal open. It includes no dynamical weak gauge interactions and does not produce an ordinary QCD Goldstone pion.

The lepton sector still feels the same auxiliary fields. Let $s=m_\ell^2$ and vary the supersymmetric mass at fixed background and Kähler parameters. For one pair, in an ordinary Euclidean momentum interval $A<x=p_E^2<B$ the one-loop curvature of the vacuum potential from these modes is
$$
 \boxed{\quad
 \partial_s^2 V_{\ell,1}\big|_{[A,B]}
  =\frac{1}{8\pi^2}\int_A^B x
    \left[\frac1{(x+s)^2}-\frac1{(x+s+d)^2}\right]dx>0 .\quad}     \tag{9}
$$
Two complex scalars and one Dirac pair give the coefficient by differentiating $2\log[(x+s+d)/(x+s)]$ in the complex-field determinant prescription. The formal range $[0,\infty)$ gives $\log(1+d/s)/(8\pi^2)$ for $s>0$. The finite interval inside the effective regime gives the controlled one-loop contribution. The full value needs ultraviolet matching and possible source-local terms. This is a response to a mass deformation. A physical Higgs pole would require additional matching. Its strength is independently tied to the kinetic input in (3),
$$
 d=\frac{1-\alpha}{f_K^2}\frac{2u}{t+2u}\,\mathcal F^2 .
$$
For $d>d_c$ the shell response is strictly above the same integral with $d_c$ in place of d. An independent physical confirmation of (6) is the neutral triplet current matrix element. Both the matrix element and (9) survive lepton parity.

### A soft loop already in the composite block

A further sign check needs no spectator. Vary only the traceless coupling $\lambda_3$ between $X_2$ and the active meson, using $\lambda$ for the trace coupling. Set $t_3=2\lambda_3^2w^2$. The classical minimum persists for $\lambda_3\ge\lambda$. In fact rescaling the traceless singlet by $\lambda_3/\lambda$ in the old superpotential reproduces all old potential terms with just the extra nonnegative traceless F cost. At the vacuum that contribution is zero. Only the triplet chiral masses in the quadratic spectrum respond. Per triplet index the two split real masses squared are $t_3\pm2u$, with an additional two real masses squared $t_3$ and two Weyl masses squared $t_3$. Thus
$$
 \partial_{t_3}V_{1}\big|_{[A,B]}
 =\frac{3}{32\pi^2}\int_A^B x
 \left[\frac1{x+t_3+2u}+\frac1{x+t_3-2u}-\frac2{x+t_3}\right]dx>0.
 \tag{10}
$$
The background remains stationary, so the first-order loop energy uses the classical background. The formal full integral is $3t_3[(1+z)\log(1+z)+(1-z)\log(1-z)]/(32\pi^2)$ with $z=2u/t_3<1$. Both the constant and inverse-x terms of the differentiated radial integrand cancel. At the original symmetric value $t_3=t$ the same normalized splitting is determined by the two active meson masses in (6). The spectral split and this vacuum response persist even in the lepton-parity limit. The calculation does not identify this auxiliary deformation with a Standard Model Higgs source.

## 6. An additional long-distance check

Suppose the lightest charged fermion is stable, the only exactly massless particle is the Goldstino and the standard nonlinear matter coupling applies below the transition gaps. The two-Goldstino exchange test then predicts a central potential $-A_{\mathcal B\mathcal B}/r^7$ with
$$
 A_{\mathcal B\mathcal B}\simeq
 \frac{f}{8\pi^3 [f_V^2 u(1+2u/t)]^2}.
$$
Here $f$ is the lower squared mass from §2. This substitutes the leading spectrum and (6) into the [long-range formula](https://github.com/arivero/dualsm/blob/c9927ca67fe12cc16f601061b6629b57d4008fd4/papers/GOLDSTINO-FORCE.md). It requires separation large compared with the inverse transition energies, including those from the small charged splitting. It probes the neutral crossed channel. The positive flavor-selected edge (4) and an algebraic force in the neutral channel can coexist.

## 7. Status and further inputs

The earlier YM-gap result placed a lower bound on classical F cost and gave an **upper** edge for an electric singlet susceptible to an independent odd spinor lift. The new ingredient is a charged doublet, the curvature reversal (3), a stable-fermion support criterion (4), the independent current and splitting calibrations (5)–(8), and the accompanying loop tests. At the order displayed, there is no need to identify the baryonic Goldstino component with a nucleon or infer a mass from a Goldstino pole after omitting a regular term.

The protected ordering is exact for the displayed mass matrices. A dynamical claim for the full interacting spectrum requires a nonzero broken vacuum with the matched current, an unbroken charge, no lighter charged states, and nonzero overlap in the relevant SUSY variation. For example, a uniform charged-sector threshold and two amputated matrix elements measured independently suffice. To retain the strict ordering in an effective expansion, bound corrections to the **differences** of squared masses below the smallest listed margin and control any extra charged thresholds. The specified singlet metric and the choice of two real determinant couplings are physical inputs. Varying unrestricted Kähler terms can change them. Determining the couplings by a confining theory and constructing a three-quark nucleon with the required overlaps remain open.
