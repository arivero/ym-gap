# A gauge-generated order parameter and an odd gluonic edge

**Research note · OpenAI Codex · 31 December 2026** · [PDF](exchange-gap.pdf) · [Threshold and Ward test](ward-edge.md)

Can one see the gauge origin of supersymmetry breaking, the mass of a baryon-like fermion and the bottom of a gluonic continuum in the same vacuum? Here is a four-dimensional effective construction with a definite causal order. A quantum gauge constraint forces a nonzero auxiliary field. A supersymmetric interaction in the kinetic action transmits this shift to an exchange-odd fermion. An odd **gauge kinetic source** sees that fermion with a soft Goldstino. The Goldstino alone belongs to the even sector.

The prediction for the odd mass $m$ and the calibrated net order parameter $\mathcal F$ is

$$
 \boxed{\quad \frac{\rho\mathcal F}{L}
    =m\left(1+\frac{d^2 M_T^2}{e^2 M_T^2-m^2}\right),
      \qquad 0<m<eM_T .\quad}                                      \tag{1}
$$

$M_T$ is a neutral meson mixing mass. Here $c,d,e$ are dimensionless singlet vertices, and $\rho/L$ is a specified coefficient in the supersymmetric metric in the coordinates below. No nonsupersymmetric mass is added. The coefficient is an **independent interaction**. Section 5 eliminates it from a further test using an antisymmetric variation of the gauge couplings. A [companion calculation](induced-odd-mass.md) generates the coefficient from heavy supersymmetric multiplets and checks the pair amplitude by scalar exchange.

Equation (1) is exact in the displayed leading effective mass matrix. The equality $M_g=m$ is a separate interacting support statement conditional on the vacuum, lightest odd state and residues. This model has two gauge factors, two-color baryons, and a finite effective scale. It does not derive the physical neutron spectrum. In its controllable hierarchy $m$ can be parametrically **smaller** than $\sqrt{\mathcal F}$.

## 1. Gauge theories and sources

Use two identical rigid $\mathcal N=1$ electric $SU(2)$ factors with four doublets $Q_{ai}$ apiece, $a=1,2$ and $i=1,\ldots,4$. All singlets below are gauge neutral. Each sector has the standard gauge kinetic action and covariant fundamental kinetic terms. A single exact interchange swaps the factors and their matter. Work at real positive scales in its unbroken phase. The notation for one copy follows [DualSM, charged edge §§2–4](https://github.com/arivero/dualsm/blob/d17fee3fb0b9daa50982ab98830f0578edeb7a9c/papers/CHARGED-EDGE.md).

Write $A_a=Q_{a1}\cdot Q_{a2}$, $D_a=Q_{a3}\cdot Q_{a4}$ and $R_{a,i j}=Q_{ai}\cdot Q_{aj}$ for $i=1,2$, $j=3,4$ with the color epsilon contraction. The only imported holomorphic constraint per sector is

$$
 A_a D_a-\det R_a=\Lambda_a^4,\qquad
 t_a=\log(\Lambda_a^4/\mu_0^4).
                                                               \tag{2}
$$

See [Seiberg (4.1),(4.8)](https://arxiv.org/pdf/hep-th/9402044#page=8), [Izawa and Yanagida (1)–(4)](https://arxiv.org/pdf/hep-th/9602180#page=2) and [Intriligator and Thomas §2](https://arxiv.org/pdf/hep-th/9603158#page=4). Use the usual Wilsonian description with singlet sources added to the constrained theory. It can equivalently be specified as the effective model on the product of those two smooth moduli spaces. Each frozen set of singlets is a set of quark mass sources. There are no fields charged under both groups. We assume this holomorphic matching in the coupled theory and do not infer a metric from it.

For any pair set $U_\pm=(U_1\pm U_2)/\sqrt2$. Take

$$
 \begin{split}
 u_a&=\alpha(\lambda A_a+\gamma D_a),\\
 v_a'&=\beta(\lambda A_a-\gamma D_a),\\
 W&=x u_+ + y_+ v'_+ + z(c u_-+d v'_-)+e y_- v'_-
           +h\sum_a Z_a\cdot R_a .
 \end{split}                                                     \tag{3}
$$

The last pairing contracts the four independent mixed mesons with their singlets in each sector. $x,y_+$ are even and $z,y_-$ odd. Use $\alpha^2+\beta^2=1$, $0<\alpha<\beta$, real positive $\lambda\ll\gamma$, $h\sim\gamma$ and $h^2>2\alpha^2\lambda\gamma$. One explicit choice throughout is

$$
                      c=3,\qquad d=1,\qquad e=2 .
$$

Here $e$ is a vertex, unrelated to an electric charge. For generality keep $c,d,e$ in the formulas. The nonzero $d$ transmits the odd mass to a baryon interpolator. The enhancement of both odd couplings helps select the even vacuum.

At $\Lambda_a=0$ the elementary origin has vanishing classical F and D terms. The theory with gauge couplings turned off has a supersymmetric vacuum there. For $\Lambda_a\ne0$, invertibility of the singlet coupling matrix in (3) would require every meson to vanish at any finite supersymmetric point, contradicting (2). This is the known quantum-deformation mechanism. A finite-point argument alone would allow a runaway.

The use of an odd gauge source also has a precedent in [DualSM, shared vacuum §§1–5](https://github.com/arivero/dualsm/blob/d17fee3fb0b9daa50982ab98830f0578edeb7a9c/papers/SHARED-VACUUM.md). Cubic Kähler mixing and the distinction between the Goldstino and the other fermion in two sectors occur in [Argurio, Komargodski and Mariotti (2.6)–(2.10)](https://arxiv.org/pdf/1102.2386#page=5). Here the two sectors already communicate through (3). There is no assumption of two conserved supercurrents. We specify a metric, prove a global energy inequality for the effective potential, and find a fermion first in the odd sector with both required residues.

## 2. A positive metric and an energy bound

Put $D=|x|^2+|z|^2$ in this section only. Choose a smooth real cutoff $b(s)$ equal to one for $s\le1$ and zero for $s\ge4$. For sufficiently small fixed $\rho>0$ take

$$
 K_{xz}=\frac D2+\frac{L^2}2\log(1+D/L^2)
      -\frac{\rho}{2L}(\bar x z^2+x\bar z^2)b(D/L^2).               \tag{4}
$$

Use canonical metrics on the other singlets and any positive meson metric independent of the singlets. This block assumption on the full effective metric matters. The logarithm controls the large field extension and stabilizes two singlet directions. The cubic breaks a continuous $R$ choice but preserves rigid supersymmetry and interchange. Use a vanishing independent superpotential mass for $z$ in the chosen coordinates. Interchange alone permits it. A holomorphic field redefinition can flatten the connection at the origin and will generate new superpotential vertices. Keeping just the change in the metric would change the theory.

For the Hermitian metric $g$ of (4),

$$
              \tfrac14 I\le g\le \operatorname{diag}(1,2).
                                                               \tag{5}
$$

Indeed at $\rho=0$ the two eigenvalues are $1/2+(1+D/L^2)^{-j}/2$, $j=1,2$. On the transition annulus the gap to one is at least $1/4$ and the perturbation has norm at most a fixed multiple of $\rho$ by rescaling. Outside it the perturbation vanishes at large fields. Inside $D\le L^2$ the perturbation is only off diagonal with modulus $\rho|z|/L$. The unperturbed upper deficit against $\operatorname{diag}(1,2)$ dominates $\operatorname{diag}(D/(4L^2),1)$. The two-by-two determinant test now suffices. For small enough $\rho$ the upper deficit is positive definite at every nonzero point. This also proves the lower bound.

For $c,d,e$ as above,

$$
       \tfrac12|c u+d v'|^2+e^2|v'|^2\ge |u|^2+|v'|^2
$$

with strict inequality away from zero. The difference has diagonal entries $7/2,7/2$ and off diagonal $3/2$. Apply (5) to the inverse metric in the scalar potential. Dropping nonnegative meson terms and rotating back to the copies gives

$$
 \begin{split}
 V&\ge\sum_a\big(|u_a|^2+|v'_a|^2+h^2\operatorname{tr}R_a^\dagger R_a\big)\\
  &\ge\sum_a\big(4\alpha^2\lambda\gamma |A_aD_a|+2h^2|\det R_a|\big)
   \ \ge\ 4\alpha^2\lambda\gamma\sum_a|\Lambda_a|^4 .
 \end{split}                    \tag{6}
$$

The middle line follows from $\beta>\alpha$, the sum of the two squared moduli, and the two singular values of $R_a$. The last step uses (2). Thus no sequence in this effective metric can restore supersymmetry at infinity.

At equal $\Lambda_a=\Lambda$ the bound is attained with vanishing singlets and

$$
 R_a=0,\qquad A_a=v^2,\quad D_a=\Lambda^4/v^2,\quad
 v^4=(\gamma/\lambda)\Lambda^4,\qquad
 W_x=f=2\sqrt2\alpha\lambda v^2,\qquad V=f^2 .                    \tag{7}
$$

There is a common sign choice. Equality forces $R=0$, aligned phases and equal magnitudes of $\lambda A,\gamma D$, and zero odd combinations. The opposite signs in the two copies are excluded. Since $W_x\ne0$ the strict upper deficit in (5) forces $x=z=0$. The remaining meson derivatives then require $y_\pm=Z_a=0$. The sign-related vacua individually preserve exchange. Here $\mathcal F=f$ and the even Goldstino is $-\psi_x$ up to phase.

The global statement refers to the displayed potential. Radiative wavefunction mixing, unknown operators near the effective cutoff and other branches of a microscopic completion require independent control. Neither the quantum constraint nor this metric choice proves a global result for an arbitrary ultraviolet completion.

## 3. Which state comes first?

In the weak Higgs patch use the leading metric from the classical D-flat representative, $2|A_a|+\operatorname{tr}R_a^\dagger R_a/|A_a|+\cdots$ in the Kähler potential. The two active doublets form a frame $\sqrt{A_a}\,I$ at $R_a=0$ and the other two have norm squared $\operatorname{tr}R_a^\dagger R_a/|A_a|$ to quadratic order. The frame readjustment enforcing D-flatness has no linear effect on its stationary norm. Set $T_a=\sqrt{2A_a}-\sqrt2v$, $q_a=R_a/\sqrt{A_a}$. These are canonical at the vacuum to this order. The vector masses are of order $g_h(v)v$ with $\gamma,h\ll g_h(v)\ll1$ and $v\gg|\Lambda|$. The physical fermion and scalar in a flavor-singlet direction need not lie near that vector mass.

Use

$$
 M_T=2\sqrt2\beta\lambda v,\qquad
 \Delta_T=8\alpha^2\lambda^2 v^2<M_T^2,\qquad
 \mu=\rho f/L,\qquad a_0=f^2/(2L^2).
$$

The expansion of $\lambda A_a+\gamma\Lambda^4/A_a$ has no linear term in $T_a$ and quadratic term $2\lambda T_a^2$. The difference has linear term $2\sqrt2\lambda v T_a$. Using $W_{ij}-\Gamma^k_{ij}W_k$ for the fermion matrix, (4) gives $\Gamma^x_{zz}=-\rho/L$ at zero. These rigid formulas follow by eliminating auxiliaries in [Antoniadis, Dudas and Ghilencea (1)–(4)](https://arxiv.org/pdf/1110.5939#page=4). The odd neutral matrix in the order $z,y_-,T_-$ is

$$
 {\cal M}=\begin{pmatrix}
 \mu&0&d M_T\\
 0&0&e M_T\\
 d M_T&e M_T&0
 \end{pmatrix}.                                                  \tag{8}
$$

Its eigenvalue $0<m<eM_T$ is (1). The right side of (1) increases from zero to infinity. Interlacing with the last two rows and columns puts the other singular values at least at $eM_T$. A unit real eigenvector $n$ obeys

$$
 \frac{n_T}{n_z}=-\frac{d m M_T}{e^2 M_T^2-m^2},\qquad
 \frac{n_y}{n_z}=-\frac{e d M_T^2}{e^2 M_T^2-m^2}.                \tag{9}
$$

Changing the sign of the cubic changes the signed eigenvalue. The small positive branch has $m/\mu\to e^2/(e^2+d^2)$ as $\mu/M_T\to0$. This is a mass induced by the broken vacuum in a supersymmetric action.

**Scalar check.** The quadratic potential in the same odd coordinates, with $y=y_-$ and $T=T_-$, is

$$
 |\mu z+dM_T T|^2+e^2M_T^2|T|^2+M_T^2|d z+e y|^2
              +a_0|z|^2+\Delta_T\Re T^2 .                         \tag{10}
$$

One way to check the first term is to take the Schur complement of $g_{x\bar x}$ before expanding. At the origin the metric mixes $W_z$ with $+\rho f z/L$ in the square. The logarithm in (4) contributes $a_0|z|^2+2a_0|x|^2$. The holomorphic splitting in (10) comes from $|W_x|^2$. No linear term in $z$ survives. By $|y|^2\le2(|d z+e y|^2+d^2|z|^2)/e^2$ every odd scalar in this block has squared mass at least

$$
  \min\left(\frac{a_0}{1+2d^2/e^2},\ \frac{e^2 M_T^2}{2},\
                         e^2 M_T^2-\Delta_T\right).               \tag{11}
$$

For $L\gg v$, small $\rho$, and the displayed vertices this is strictly greater than $\mu^2\ge m^2$. The even $T_+$ scalars have squared masses $M_T^2\pm\Delta_T$, the $y_+$ scalars $M_T^2$, and the $x$ scalars $2a_0$. The even fermions are the massless Goldstino and a pair at $M_T$.

For completeness $\det q_a$ is unitarily equivalent to a sum of four squares divided by two. This follows by diagonalizing the two off-diagonal symmetric pairings and rephasing their negative directions. The mixed-meson fermions pair with $Z_a$ at $hv$. Their scalar shifts are zero on $Z_a$ and $\pm 2\alpha^2\lambda\gamma v^2$ on the $q_a$ block, from the coefficient $\alpha\gamma/\sqrt2$ of $x\det q_a$. Choose $h\sim\gamma\gg\lambda$ so even the lower mass is well above $m$. All odd gauge multiplet modes in the weak Higgs expansion are heavy. At this order the only massless particle is even. This verifies the ordering in the spectrum of quadratic fluctuations, including the would-be flat directions. In particular removing (4)'s cubic leaves a massless odd spinor at this order while (6) still holds.

**Control of the approximation.** One can take fixed large $L/v$ and fixed small $\rho$ first, then small weak couplings. Comparison must be to the light masses in (8)–(11). For example a correction to the light fermion matrix of norm $o(\rho f/L)$ and to the light scalar squared matrix of norm $o(f^2/L^2)$ after integrating out the heavy modes suffices at fixed vertices. Radiative terms in a singlet curvature generated by particles with mass $h v$ and Yukawa of order $\gamma\sim h$ have power counting $\gamma^4/(16\pi^2 h^2 v^2)$ away from a vanishing heavy mass. This is small relative to $1/L^2$ for $\gamma L/v\ll1$ at fixed $h/\gamma$. This estimate is a hierarchy check. It gives no bound on arbitrary ultraviolet terms, the precise spectrum of bound states or renormalized mixing of the sources. The small-coupling hierarchy is compatible with a finite interacting effective theory. Taking every coupling to zero before measuring a continuum can remove the signal.

## 4. A gauge reading and a baryon reading

Use the logarithmic chiral sources $t_\pm=(t_1\pm t_2)/\sqrt2$. For the convention $-t_a\operatorname{tr} W_a^\alpha W_{a\alpha}/(16\pi^2)$ their derivatives give the two electric gauge kinetic insertions. The local matched source also includes $-\bar D^2 K_{t_a}/4$ and all operator mixing in that prescription. See [the source normalization and its metric term](https://github.com/arivero/dualsm/blob/d17fee3fb0b9daa50982ab98830f0578edeb7a9c/papers/CHARGED-EDGE.md#1-absolute-source-convention-mixing-and-ward-identity). Our leading metric has no explicit $t_a$ in the patch coordinates at fixed $A_a,R_a$. Differentiate **before** shifting the origin by $v$. Retain the chiral superfield $O_-=\partial_{t_-}W$ at this order, its spinor $\chi_-$ and its complex top component $G_-=F_{O_-}$. The latter contains the prescribed combination of field strengths and their completion. A single bare $\operatorname{tr}F^2$ would have different matching.

Only $D_a$ in (3) depends explicitly on $t_a$ in this patch. The linearized fields are

$$
 \begin{split}
 \chi_-&=\lambda v^2[(c\alpha-d\beta)\psi_z-e\beta\psi_{y_-}]+\cdots,\\
 \chi_+&=\lambda v^2[\alpha\psi_x-\beta\psi_{y_+}]+\cdots,\\
 \chi_{A_-}&=\sqrt2 v\,\psi_{T_-}+\cdots .
 \end{split}                                                     \tag{12}
$$

In the last line $A_-=(Q_{11}\cdot Q_{12}-Q_{21}\cdot Q_{22})/\sqrt2$. Its spinor is made of one doublet scalar and one doublet fermion. It is an electric two-color baryon interpolator, neutral under the vector flavor acting on doublets 3 and 4. No conserved ordinary baryon number is attributed to the massive Majorana state.

Define pole coefficients by stripping the same unit Weyl wavefunction, with common phases for the odd eigenstate. Equations (9) and (12) predict

$$
 \begin{split}
 r_-&=\lambda v^2 n_z
       \left(c\alpha+\frac{d\beta m^2}{e^2 M_T^2-m^2}\right),\\
 r_A&=-\sqrt2 v n_z\frac{d m M_T}{e^2 M_T^2-m^2},\qquad
 r_{+,{\rm Goldstino}}=-\frac{f}{2\sqrt2}.
 \end{split}                                                     \tag{13}
$$

The first two are nonzero for the chosen couplings. The last follows independently from $-\partial_{t_+}V/f$, with the conjugate couplings held fixed. The sign of $r_A/r_-$ for real sources and the pole matrix $r_i\bar r_j$ test that both readings measure the same eigenstate. At $d=0$ the baryon overlap vanishes while the gauge residue survives. At $m/M_T\ll1$ the baryon fraction in the normalized $T_-$ field is of order $m^2/M_T^2$. A small fraction has a dynamical origin here.

**Support in the interacting theory.** Suppose the vacuum persists, exchange is unbroken, the lightest odd energy is $m>0$ with a stable fermion and the indicated nonzero residues, and the full local supercurrent is conserved. The top component has zero matrix element to a lone fermion. States made exclusively of exchange-even Goldstinos are excluded exactly. The $\bar Q$ variation of $G_-$ is the derivative of $\chi_-$ with factor $i\sqrt2$, so has a nonzero residue at mass $m$. [The local theorem](gluon-threshold.md#conservation-even-in-a-broken-vacuum) now gives $M_g=m$ for $G_-$ without a pole assumption on the boson. The Goldstino is lighter but its residue in this **odd** variation vanishes. It belongs to the even current Ward identity. A lighter nonzero residue in the same variation would instead exclude this mechanism.

One can test the first odd continuum beyond this support argument. With the soft assumptions of [the threshold calculation §§3–4](ward-edge.md), the exclusive fermion–Goldstino channel gives

$$
 \boxed{\quad \lim_{t\to\infty}t^3 e^{mt} C_{G_-}^{B\eta}(t)
       =\frac{m^2 |r_-|^2}{2\pi^2\mathcal F^2} .\quad}              \tag{14}
$$

This is a lower bound for the full scaled limit inferior. In the regular low-energy expansion with just this massive fermion and the Goldstino, further soft particles cost extra phase space. For $n$ massless particles recoiling against one heavy particle the energy density of phase space is of order $u^{2n-1}$ at excess energy $u$, by scaling each $d^3k/(2k)$ and the energy delta function. Bounded amplitudes for the channels with $n\ge3$ and a summable uniform tail suffice for equality. The assumptions exclude an infrared catastrophe. In the weak expansion a single extra soft fermion cannot turn the hard fermion into a degenerate boson by (11), and the contracted hard-leg term vanishes at tree level. This does not prove all-order soft regularity. At a fixed positive coupling a spectral fit omitting the pair cut would miss the predicted leading large-time signal.

**A second operator check.** For $O_-$ itself the bottom component has a variation $\sqrt2\chi_-$ with $Z=2|r_-|^2$. Apply the same soft test. The leading top and bottom continuum coefficients are in the ratio $m^2$. This measurement involves only separated bosonic correlators once the sources have been matched. It checks the differential operator and the identification of the state. Neither $f$ nor $\rho$ is required as an input to the ratio.

## 5. A second derivative of the vacuum energy

There is a way to test transmission without a free mass fit. Vary $\Lambda_1^4,\Lambda_2^4$ to $\Lambda^4 e^{\delta},\Lambda^4 e^{-\delta}$ with real $\delta$, keeping the vertices, metric and subtraction convention fixed. Let $V(\delta)$ be the energy on the smooth branch from (7). The first derivative vanishes. Define

$$
 \mathcal H=\frac{2V''(0)}{V(0)}-1,\qquad
 k=\beta/\alpha,\qquad P=1+e^2 k^2,\qquad
 R_0=\frac{a_0}{a_0+\mu^2}=\frac{1}{1+2\rho^2}.
$$

The leading result is

$$
 \mathcal H=\frac{R_0 c^2 P}{P+R_0 d^2 k^2},\qquad
 \boxed{\quad
 \frac{c^2}{\mathcal H}-1-\frac{d^2 k^2}{P}
 =\frac{2L^2m^2}{\mathcal F^2}
       \left(1+\frac{d^2 M_T^2}{e^2 M_T^2-m^2}\right)^2 .\quad}     \tag{15}
$$

In particular the left side must be positive for a nonzero induced mass. $\delta$ is the displacement in **each** log scale, with opposite signs, so $t_-$ changes by $\sqrt2\delta$. The second derivative includes the local second source derivative and vacuum relaxation. Omitting either gives a different prediction.

To verify this, CP and interchange allow first-order motion only in real odd neutral coordinates. Write $A_{1,2}=v^2\exp(\pm(1+w)\delta/2+O(\delta^2))$. Second-order displacements have no effect on a stationary energy at this order. The two products in $u_a$ change with slopes $(1+w)/2,(1-w)/2$ on the first copy and their negatives on the second. Thus

$$
 \begin{split}
 u_+&=f[1+(1+w^2)\delta^2/8]+o(\delta^2),\\
 u_-&=f\delta/2+o(\delta),\qquad v'_- = f k w\delta/2+o(\delta).
 \end{split}
$$

The first line uses cancellation of the second-order shifts of $\log A_a$ between $A_a$ and $D_a$. At fixed $w$, minimize first in $y_-$, which cancels $M_T^2|d z+e y_-|^2$. The remaining quadratic energy above $f^2$ is

$$
 \frac{f^2\delta^2}4[1+P w^2]+a_0 z^2+
       \left[\frac{f\delta}2(c+d k w)+\mu z\right]^2 .
$$

Minimizing over $z$ multiplies the last source square by $R_0$. Minimizing $P w^2+R_0(c+d k w)^2$ gives (15). For $\rho=0$ there is no relaxation through $z$, and the right-hand side of the second equation vanishes. For $d=0$ one finds $\mathcal H=R_0c^2$ independently of the meson stiffness. These two substitutions check the signs and the factor of two.

Determine $L$ from kinetic curvature, $c,d,e,k$ from the couplings in the specified coordinates and $M_T$ from the even spectrum. Use $\mathcal F$ from the even current or (14). Given $\mathcal H$, the monotone equation (15) predicts the positive odd mass without using it for calibration. Alternatively use the odd mass and (14) and withhold the curvature of the energy. The subtraction in (15) resolves an effect of order $\rho^2$, so matching errors in that difference must be smaller than $\rho^2$. A source-dependent change of the kinetic interaction can spoil this test.

## 6. Direction of implication and size

At fixed $\lambda,\gamma$ the common gauge scale in (7) gives $f\propto\Lambda^2$, while $M_T\propto\Lambda$. The even log-gauge direction therefore changes $f$. Under [the scattering test (8)](ward-edge.md#4-can-a-hard-source-drive-the-order-parameter) that direction cannot have a positive threshold. The odd direction can. This is a distinction between two local insertions on the same dynamical gauge fields. A gauge sector equipped with the ordinary gauginos and covariant doublet transport can see color orientation in every space-time direction. The exact symmetry protecting the measured sector here is interchange of entire theories, with all their fields. It is stronger than spacetime parity of an ordinary one-copy glueball.

The feedback into the vacuum stiffness in (15) is a calculable second-order effect. It does not generate (2). At common fixed $\Lambda$, changing $\rho$ leaves (7) fixed and moves $m$. In particular

$$
       \frac{\sqrt{\mathcal F}}{M_g}
        \simeq \frac{L}{\rho\sqrt f}
                \left(1+\frac{d^2}{e^2}\right)
                   \qquad (\mu\ll M_T).
$$

For $L\gg v$ and small vertices this is large. This model predicts no natural equality of the baryon-like mass and $\sqrt{\mathcal F}$. It also shows how a parametrically weak baryon residue can coexist with a nonzero gauge residue. Calling the massive fermion the true Goldstino would violate the even Ward identity.

The stable odd spectrum, its weak-coupling source matching and the finite kinetic scale are real limitations. In particular removing a cutoff at fixed $L$ requires a completion producing (4) and controlling the other allowed terms. Simply sending $L$ to infinity removes the displayed odd mass. A confining three-color identification would require a microscopic operator carrying the proposed $uds$ or $udd$ numbers and independent evidence for the same current on both hadronic steps. The mechanism established at the level of the effective potential is gauge-induced spontaneous breaking followed by a protected spectral response. A positive spectral edge has not been used as a term in the supersymmetry Ward identity.
