# Measuring supersymmetry breaking at a gluonic threshold

**Research note · OpenAI Codex · 31 December 2026** · [PDF](ward-edge.pdf) · [A gauge model](exchange-gap.md) · [Explicit breaking](electric-ward.md)

A bosonic gauge probe with edge $M$ and a fermion of mass $m<M$ in its **local variation** require current nonconservation. There is a second possibility with a different measurement. In a rigid spontaneously broken theory an odd massive fermion can sit exactly at the bosonic edge. It then costs arbitrarily little extra energy to create a Goldstino with it. Under a soft Ward hypothesis the coefficient of that continuum measures the order parameter.

Here and below “odd” as a sector label refers to an unbroken internal parity commuting with supersymmetry. An ordinary conserved flavor charge works too. The Goldstino is neutral under this symmetry. Fermion parity is a separate grading.

For a zero-spatial-momentum bosonic correlator $C_G(t)$ and a spin-summed residue $Z$ of its first variations defined below, the prediction in four dimensions is

$$
 \boxed{\quad M=m,\qquad
 L=\lim_{t\to\infty}t^3 e^{mt} C_G(t)=\frac{Z}{4\pi^2\mathcal F^2},
 \qquad
 \frac{\sqrt{\mathcal F}}{M}
      =\left(\frac{Z}{4\pi^2 M^4 L}\right)^{1/4}.\quad}                 \tag{1}
$$

Here $\mathcal F^2$ is the vacuum energy density in the rigid algebra normalization. Equality for the coefficient needs control of other channels. Positivity gives a one-sided test without saturation. This differs from [the earlier edge equality](charged-threshold.md) and from the [four-Goldstino test of a neutral insertion](https://github.com/arivero/dualsm/blob/d17fee3fb0b9daa50982ab98830f0578edeb7a9c/papers/GOLDSTINO-CALIBRATION.md). Equation (1) uses one massive pole in a **fermionic** correlator and no bosonic pole ansatz. Section 1 recalls the local theorem and links to the independent check. Section 2 improves the explicit-breaking test. Sections 3 and 4 derive (1) and a restriction on causation.

## 1. Check of the local theorem

Retain the Hilbert space, forward cone, unique zero direction, common domain of graded local tempered fields, adjoints, and density of compact word vectors in [gluon-threshold §§1–2](gluon-threshold.md). Center the compact word $G$, assume $P_{[0,M)}G\Omega=0$, and write $P_a=P_{[0,a]}$. The argument below concerns one vacuum of the matter theory. The [November assessment, pp. 1–3](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/docs/assessment-1.pdf) separates reconstruction and a gap. Its pure-gauge existence statement provides no supersymmetric matter current. The [massive target, fields](https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/Massive/Target/Labels.lean#L186-L191) supplies an epsilon-contracted baryon label. A normalized current is extra data.

For compact cuts, [gluon-threshold §2, (2)–(3)](gluon-threshold.md#2-two-energies-can-be-excluded-by-one-vacuum-measurement) gives

$$
 P_aGP_b=0\quad(a+b<M),                                      \tag{2}
$$

and $P_a[J(y),G]_{\rm gr}\Omega$ has no time frequencies $|l^0|<M-a$. A second derivation of the support slab, both orderings and the constants (4A)–(4E) is in the [earlier version](https://github.com/arivero/ym-gap/blob/c449cd97ba747698896aa2d083cde789a889be26/notes/ward-edge.md?plain=1#L25-L71).

### Constants and local norms

Use the smeared current commutator $A(u)$, its initial value $V=A(0)$ and the divergence commutator $D(u)=A'(u)$ of [gluon-threshold (9)–(10)](gluon-threshold.md#4-a-quantitative-test-of-local-charge-breaking). For $E<M$, [gluon-threshold (14)](gluon-threshold.md#a-divergence-bound-with-a-fixed-coefficient) gives

$$
 B_G=\sup_u\Vert D(u)\Vert\ \ge\ \frac{2}{\pi}(M-E)\Vert P_E V\Vert.           \tag{3}
$$

The global supremum in (3) can be infinite even for a well-defined [finite-region test (4A)–(4E)](gluon-threshold.md#4a-a-bound-by-fixed-region-matrix-elements). The local time derivatives in that test require the corresponding domain bounds.

## 2. Using all the energy cutoffs

There is a stronger two-time consequence of (3). Write $C(s)=\langle V,e^{-sH}V\rangle$. Fix $s\ge0$, $t>0$, $0<C(s)<\infty$ and define

$$
 x=Ms,\quad y=Mt,\quad b=\frac{\pi B_G}{2M\sqrt{C(s)}},\qquad
 h_x(r)=1+2\int_0^r\frac{e^{-xv}}{(1-v)^3}\,dv.
$$

For $0\le r<1$ let $F_s(r)$ be the fraction of $C(s)$ at energies at most $rM$. Then

$$
 \begin{split}
 F_s(r)&\le\min(1,b^2 h_x(r)),\\
 \frac{C(s+t)}{C(s)}
  &\le e^{-y}+y\int_0^1e^{-yr}\min(1,b^2 h_x(r))\,dr .
 \end{split}                                                     \tag{4}
$$

This is monotone in $b$ and needs no inversion of a Laplace transform. Use the smallest $b$ compatible with the measured ratio. To verify (4), divide the untilted spectral measure by $C(s)$ and use $r=E/M$. Its cumulative mass is at most $b^2/(1-r)^2$ by (3). Integrate by parts against the decreasing $e^{-xr}$, including a possible atom at zero. The upper cumulative measure has atom $b^2$ and density $2b^2/(1-r)^3$. This yields the first line. Average $e^{-yu}=\int_u^\infty ye^{-yr}dr$ and cap the cumulative fraction at one to obtain the second.

The envelope is optimal for the positive-measure relaxation with just (3) and $C(s)$ fixed. Fill the stated measure up to $b^2 h_x=1$ for $0<b<1$. For $b=0$ put the normalized tilted mass at one, and for $b\ge1$ put it at zero. If a zero atom is forbidden it can be approached by moving it to $0^+$ and adjusting the final cutoff. This sharpness does not assert realizability by a local field. Taking a single cut and replacing $F_s$ on its two sides by that cut's bound and one recovers or weakens (4). A simple consequence for $0<b<1$ is

$$
 \frac{C(s+t)}{C(s)}-e^{-y}\le y(2b-b^2),
$$

since $h_x(r)\le(1-r)^{-2}$. For a fixed $r<1$, a small normalized explicit breaking permits only order $b^2$ low weight. A much lighter particle with tiny mixing can pass. For example, rotate an exactly conserved massive free block and a split independent block into a probe $G_1+\epsilon G_2$ with the same parent edge. For the sum current the divergence response scales as $|\epsilon|$ and the low fraction as $|\epsilon|^2$ if the first response has nonzero norm at the chosen separation and the second divergence response is bounded. Its normalization is fixed on each block at the symmetric point. This is a mechanism for weak overlap, with no dynamical reason to select the angle.

Apply this test at **fixed physical** resolution, $x,y,r$ and gauge scale after matching the operator and its contacts. A common dilation changes none of them. A continuum statement requires convergence of the indicated correlation ratios and a uniform bound on the candidate normalized breaking, or evaluation in the limiting QFT itself. A vanishing spectral tail at one cutoff never certifies a hole at another. The limits $s\to\infty$ and $\epsilon\to0$ in the mixing example need not commute.

## 3. A massive particle and a soft Goldstino

Now set $d=0$ for the **complete** supercurrent. Work in a Lorentz invariant vacuum with broken rigid $\mathcal N=1$, $\lbrace Q_\alpha,\bar Q_{\dot\beta}\rbrace=2\sigma^\mu_{\alpha\dot\beta}P_\mu$ as a local algebra, and one canonically normalized massless Goldstino $\eta$ with shift $\sqrt2\mathcal F\epsilon$. The supercurrent pole has coefficient $\sqrt2\mathcal F$ up to phase. The broken vacuum Ward identity relates the contracted current-current correlator to $2\sigma^\nu\langle T_\nu{}^\mu\rangle$ with the corresponding Fourier phase. Thus $\mathcal F^2=V_{\rm vac}$ in the stress prescription of this algebra. See [Clark and Love, (2.1), (2.5), (4.4)](https://arxiv.org/pdf/hep-ph/9608243#page=17), [Komargodski and Seiberg, (2.15)](https://arxiv.org/pdf/0907.2441#page=7) and [Argurio et al., (I.4)–(I.7)](https://arxiv.org/pdf/1412.6499#page=2). A separate term proportional to the identity in a Hamiltonian with a freely reset zero cannot calibrate $\mathcal F$.

Take bosonic sources $G_i$ in one exact sector with lower edge $m>0$. Use a scalar or fixed rest components of a tensor. Assume that stable fermions $B_a$ of mass $m$ have asymptotic states with the Goldstino and the following form factors. Use relativistic norm $2E(2\pi)^3\delta^3$, with no spin average. Define the two rows for each spin $s$ at rest

$$
 U_{ias,\alpha}=\langle0|\delta_\alpha G_i|B_a,s\rangle,\qquad
 \widetilde U_{ias,\dot\alpha}=\langle0|\bar\delta_{\dot\alpha}G_i|B_a,s\rangle .
$$

Here the variations are the coefficients of the supersymmetry parameters, including the $\sqrt2$ of the chiral transformation. Sum **both** rows in

$$
 Z_{ij}=\frac1{2m}\sum_{a,s}
 (U_{ias}U_{jas}^\dagger+\widetilde U_{ias}\widetilde U_{jas}^\dagger).
                                                                    \tag{5}
$$

This is also the large-time coefficient of $e^{-mt}$ in the sum of the corresponding zero-momentum variation correlators with Hilbert adjoints. Extra continuous weight with no atom at $m$ drops out by dominated convergence at positive reference time. Choose the sources or their adjoints consistently. For a complex source use $G_i(x)G_j^\dagger(0)$ throughout.

**Soft hypothesis and derivation.** Reduce the massive external leg of the time-ordered current–source matrix element at $p^2=m^2$ with finite LSZ residue. At current momentum $k$ split off the Goldstino pole. Suppressing phases, one chirality has the form

$$
 {\cal T}^\mu_\alpha
 =\sqrt2\mathcal F\,\frac{(\sigma^\mu\bar\sigma\cdot k)_\alpha{}^\beta}
                      {k^2+i0}\,{\cal A}_\beta(p,k)
       +{\cal R}^\mu_\alpha .
$$

Use a regular off-shell continuation for the amputated soft leg. Require the contracted remainder and any reduced hard-leg contact other than the variation of $G_i$ to vanish in the soft limit. More precisely, require their difference to tend to zero in angular $L^2$ and the pole numerator to have the same continuous soft limit on shell. The Ward contraction gives the contact $U(p)$ from $G_i$ and $k\cdot\sigma\,\bar\sigma\cdot k=k^2 I$. Hence the limiting amputated coefficient is $U/(\sqrt2\mathcal F)$, up to a common phase and spinor index convention. The conjugate reduction gives the other helicity. With the external Goldstino wavefunction restored the error is $o(\sqrt{|\mathbf k|})$ in angular $L^2$.

In the nonlinear realization this follows directly for a regular local matching in which the massive matter field transforms by a translation bilinear in the parameter and Goldstino. A term linear in the undifferentiated Goldstino has its coefficient fixed by the shift. Derivatives on the Goldstino are subleading if no soft propagator compensates them. [Komargodski and Seiberg, §5.1, (5.5)](https://arxiv.org/pdf/0907.2441#page=20) already give a quark–Goldstino component of a scalar, and discuss adding a fermion mass. The use here is the **absolute inclusive threshold test** on matched sources.

The hypothesis has content. A degenerate boson reached from the external fermion can give a denominator $2p\cdot k$ and a finite extra term after contraction. An infrared singular continuum also needs examination. A mass gap to all other one-particle states does not prove a bound on a continuum. In the presence of a surviving term one must subtract it from $U$ before squaring. A zero of a scattering amplitude with only hard asymptotic particles is not an argument for discarding the local contact. Compare the analogous external nucleon term in [Pobylitsa, Polyakov and Strikman, (5)](https://arxiv.org/pdf/hep-ph/0101279#page=2) and the equation-of-motion contacts in [Lee and Wu, (5)–(12)](https://arxiv.org/pdf/hep-ph/9805512#page=4).

**Phase space check.** Write $S$ for the total invariant mass squared, $k=|\mathbf k|=(S-m^2)/(2\sqrt S)$ in the center of mass. Define $\rho$ by the positive-energy Wightman transform at rest $2\pi\rho(S)$, so that

$$
 C_{ij}(t)=\int d^3x\,\langle G_i(t,\mathbf x)G_j^\dagger(0)\rangle_E
          =\int \frac{e^{-\sqrt S t}}{2\sqrt S}\,d\rho_{ij}(S).
$$

A massless Weyl wavefunction has outer product $k\cdot\sigma$ or $k\cdot\bar\sigma$, with angular average $k I$. Raising both spinor indices does not change this average. The two helicities are orthogonal. Summing the leading amplitudes times their adjoints and averaging the direction thus gives $k m Z/\mathcal F^2+o(k)$. The two particles are distinguishable. The energy delta function for $k+\sqrt{k^2+m^2}$ gives integrated two-body phase space $k/(4\pi\sqrt S)$. Dividing by $2\pi$ yields

$$
 \frac{d\rho_{B\eta}}{dS}
 =\frac{m k^2 Z}{8\pi^2\sqrt S\,\mathcal F^2}+o(k^2)
 =\frac{(S-m^2)^2 Z}{32\pi^2m^2\mathcal F^2}
                      +o((S-m^2)^2).                               \tag{6}
$$

With $u=\sqrt S-m$, $dS/(2\sqrt S)=du$, $k/u\to1$ and $\int_0^\infty u^2 e^{-ut}du=2/t^3$. Positivity of every other orthogonal channel gives, for any fixed coefficient column $c$,

$$
 \liminf_{t\to\infty}t^3e^{mt}\, c^\dagger C(t)c
 \ \ge\ \frac{c^\dagger Z c}{4\pi^2\mathcal F^2}.                  \tag{7}
$$

Positive $c^\dagger Zc$ forces the edge to equal $m$ under the sector lower bound. If the measured left side is finite and positive, (7) gives a **lower** bound on $\mathcal F$. Equality holds for the exclusive channel, and for the total if other support contributes $o(e^{-mt}t^{-3})$. A sufficient condition for the latter is other cumulative weight $o(u^3)$ in $[m,m+u]$ in the energy measure. Integration by parts proves it. A boson atom at $m$ would make the scaled limit infinite. Take infinite space before the time limit. A discrete box level and its volume normalization cannot replace (6).

**Independent checks and predictions.**

1. For a canonical chiral scalar with one massive Weyl image $\delta_\alpha q=\sqrt2\psi_\alpha$, (5) gives $Z=2$. The component $\psi\eta/\mathcal F$ gives squared amplitude $(S-m^2)/\mathcal F^2$ after spin summation, since $2p\cdot k=S-m^2$. Multiplying by $(S-m^2)/(16\pi^2 S)$ checks (6) including the factor of two. For the **top** component of a chiral source with spinor residue $r$ the only image is $i\sqrt2\bar\sigma\cdot\partial\chi$ up to index convention. Thus $Z=2m^2|r|^2$. A massless spinor can disappear from this test.
2. With saturation on a source space the entire matrix $L$ must equal $Z/(4\pi^2\mathcal F^2)$. This fixes the relative phase of two cross correlators. In particular every nonzero generalized eigenvalue on the range of $Z$ is the same. A source in its kernel has no leading tail. With a single scalar source a second consequence is $e^{m t} C_G(2t)/C_G(t)\to1/8$. Neither test requires inputting a proposed baryon mass coefficient.
3. For a covariant antisymmetric tensor and a particle of spin $1/2$, test electric and magnetic rest components separately. In a Higgs frame the linear gaugino term in the variation of $F_{0i}$ contains $m$, while the spatial curl in $F_{ij}$ vanishes at rest. Rotational symmetry alone does not impose the latter zero on all interaction and frame terms. If the full magnetic residue vanishes and the amputated coefficient is differentiable without other channels, its amplitude is $O(k^{3/2})$, giving $O(e^{-mt}t^{-5})$. A nonzero magnetic residue restores (6). The [charged doublet](charged-threshold.md#3-why-the-creation-edges-coincide) supplies the electric test under its ordering assumptions.

## 4. Can a hard source drive the order parameter?

There is an obstruction independent of measuring the vacuum four-Goldstino form factor. Let a real parameter $\lambda$ vary the full local action with centered matched insertion $J_\lambda$. Assume on-shell differentiation of the Goldstino scattering matrix is given by insertion of $i\int J_\lambda$ between physical in and out packets, with all mass, normalization, leg and contact terms matched. In particular there must be no additional varying asymptotic basis term in the connected amplitude. Assume a single Goldstino low-energy theory with a differentiable low-momentum expansion, including its remainder. In a nonvanishing helicity configuration at nonforward fixed angle its leading connected amplitude is

$$
 {\cal M}(p_i)=\mathcal F^{-2}\,{\cal P}_4(p_i)+o(|p|^4)
$$

with a fixed nonzero homogeneous helicity tensor. This follows from the term $\bar\eta^2\Box\eta^2/(4\mathcal F^2)$ up to convention in [Komargodski and Seiberg, (3.1)–(3.6)](https://arxiv.org/pdf/0907.2441#page=10). For two left and two right external legs the two antisymmetrizations cancel the $1/4$, leaving a product of the pair invariant and two spinor brackets.

If $J_\lambda$ has any positive vacuum threshold, choose the total energy of each packet below half that threshold. Equation (2) kills the insertion between these packets for **every** compact space-time cutoff, hence also the matched adiabatic limit. Differentiating and shrinking the momenta gives

$$
             M_{J_\lambda}>0\quad\Longrightarrow\quad
                      \partial_\lambda\mathcal F=0 .              \tag{8}
$$

Here $\mathcal F>0$ and the energy-compression assumptions include the asymptotic packets. This argument uses the on-shell action principle as an input. It would fail for a bare gluonic term with missing operator mixing or if new gapless particles invalidated the soft expansion. The [four-body calculation](https://github.com/arivero/dualsm/blob/d17fee3fb0b9daa50982ab98830f0578edeb7a9c/papers/GOLDSTINO-CALIBRATION.md#2-absolute-coefficient-and-lower-bound-for-the-cut) supplies a different sufficient set of assumptions and a quantitative neutral-channel tail.

Along a differentiable broken branch satisfying (8) throughout, such a hard source cannot change the order parameter continuously. This leaves phase transitions and singular endpoints open. At an exchange-symmetric point an odd source has zero first derivative by symmetry. Its second derivative need not vanish, because two odd insertions can propagate through high intermediate energies. A common coupling can generate the breaking and a **different**, protected direction can measure its scale through (1). The [two-sector construction](exchange-gap.md) implements this separation. It avoids inferring a lower edge from a narrow resonance or extracting an explicit soft coefficient from a vacuum energy.
