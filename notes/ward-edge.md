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

Here $\mathcal F^2$ is the vacuum energy density in the rigid algebra normalization. Equality for the coefficient needs control of other channels. Positivity gives a one-sided test without saturation. This differs from [the earlier edge equality](charged-threshold.md) and from the [four-Goldstino test of a neutral insertion](https://github.com/arivero/dualsm/blob/d17fee3fb0b9daa50982ab98830f0578edeb7a9c/papers/GOLDSTINO-CALIBRATION.md). Equation (1) uses one massive pole in a **fermionic** correlator and no bosonic pole ansatz. Sections 1 and 2 give an independent check and an improvement of the explicit-breaking test. Sections 3 and 4 derive (1) and a restriction on causation.

## 1. Check of the local theorem

Retain the Hilbert space, forward cone, unique zero direction, common domain of graded local tempered fields, adjoints, and density of compact word vectors in [gluon-threshold §§1–2](gluon-threshold.md). Center the compact word $G$, assume $P_{[0,M)}G\Omega=0$, and write $P_a=P_{[0,a]}$. The argument below concerns one vacuum of the matter theory. The [November assessment, pp. 1–3](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/docs/assessment-1.pdf) separates reconstruction and a gap. Its pure-gauge existence statement provides no supersymmetric matter current. The [massive target, fields](https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/Massive/Target/Labels.lean#L186-L191) supplies an epsilon-contracted baryon label. A normalized current is extra data.

### Recovering the forbidden slab

Use the causal construction of [PionGap §2](https://github.com/arivero/piongap/blob/187f483bf446d00005f8df71a064ec71d02ecfd0/papers/energy-density-gap/paper.md) and [charge §1](charge.md). A useful way to check the geometry is to slice the auxiliary wave by the additional spatial coordinate $s$. For tempered $u$ supported in $|\mathbf x|\le |t|+R$ suppose its transform with time kernel $e^{-iwt}$ vanishes at $D-|\mathbf k|<w<M$, $0\le D<M$. Convolve in frequency inside an $\epsilon$ ball in the sum norm. One may use the infinite convolution of uniform laws of widths proportional to $j^{-3/2}$ in each variable. For large time the first $\lfloor c\,|t|^{2/3}\rfloor$ factors of the Fourier product each cost at most $1/2$ after adjusting the constant. Splitting into residue classes before differentiating retains this decay for each derivative.

Multiply the smoothed inverse transform by $\cos(s\sqrt{t^2-|\mathbf x|^2})$ on the support. The growth on a slightly thicker cone is at worst a polynomial times $\exp(C_s\sqrt{1+|t|})$ for bounded $s$. Fourier transformation gives a smooth wave in time $w$ with spatial variables $(\mathbf k,s)$, with zero normal data and zero values on the initial open strip at $s=0$ reduced by the smoothing margin. Local zero extension and [Holmgren–John, Theorem 1.6](https://arxiv.org/pdf/2307.02155#page=6) apply there. The normal is spacelike and noncharacteristic.

For $D+\epsilon<d<h<M-\epsilon$ and a target momentum $\mathbf k_0$ with $|\mathbf k_0|<h-d$, join $(d-P,\pm P\mathbf e,0)$ to $(h,\mathbf k_0,0)$ with $P$ large. These timelike segments have $w+|\mathbf k|\ge\min(d,h-|\mathbf k_0|)$ throughout. Each open diamond is zero. Indeed, in the segment rest frame start in a zero cylinder at radius $r_0>0$ and use the spherical harmonics of degree $l$. The radial equation is a wave equation in $(r,w)$ with lower order coefficients bounded on $r\ge r_0$ for fixed $l$. The energy of the function and its first derivatives on the time segment shortened by $r-r_0$ at each end has nonpositive boundary flux and derivative bounded above by a constant times that energy. Zero initial data give the assertion for every harmonic.

At $W>d$ close to $d$, the diamonds together cover any closed spatial ball centered at $(\mathbf k_0,0)$ of radius $\rho<h-W$ for sufficiently large $P$. For each point choose the earlier endpoint with nonnegative signed projection on its momentum. The squared distance to that endpoint in auxiliary space is at most $P^2+(|\mathbf k_0|+\rho)^2$, below $(P+W-d)^2$. The later endpoint covers the ball by construction. Ordinary wave propagation in both directions from $W$ proves vanishing at $|w-W|<\rho$ at its center. Removing strict margins gives the slab $2D-M<w<M$. Outside $|\mathbf k_0|<M-D$ the original strip suffices. No uniqueness across a null surface enters.

### Both orderings

Localize a bra in an energy-momentum patch $(e,\mathbf p)$ of radius $\eta$ in each variable. For the commutator of $G(x)$ and a word $J(y)$ against this bra and the vacuum let the frequencies be $k,l$. Both orders have $k+l$ in the patch. In $G(x)J(y)$, $l$ lies in the forward cone, hence $k^0+|\mathbf k-\mathbf p|\le e+2\eta$. In $J(y)G(x)$, $k^0\ge M$. After spatial modulation the slab therefore applies with $D=e+2\eta$, uniformly in the compact test on $y$. The second ordering vanishes separately on that slab. In the first ordering $0\le l^0<M-e-5\eta$ puts $k^0$ strictly inside it. In the second $l^0\le e+\eta-M$. Cover the compact output cone and shrink the patches. This proves

$$
 P_a G P_b=0\quad(a+b<M),\qquad
 \widehat{P_a[J(y),G]_{\rm gr}\Omega}=0\quad(|l^0|<M-a).       \tag{2}
$$

The first conclusion initially holds on energy-filtered words. To pass to arbitrary inputs use a smooth energy filter equal to one on $[0,b]$ supported below $b'<M-a$ and boundedness of the compressed form at $b'$. The second conclusion needs only the word argument. The Wick product of two independent free fields of masses $a,b$ converts one into the other and has edge $a+b$. The strict inequality cannot include the boundary as a claim about form factors.

For the translated unit-integral time smear of the spatial current commutator use $A(u)$, $V=A(0)$ and the corresponding divergence commutator $D(u)$ of [equations (9)–(10)](gluon-threshold.md#4-a-quantitative-test-of-local-charge-breaking). Then $A'=D$. A spatial cutoff equal to one on the causal ball removes the boundary term. For a Schwartz time filter let the spatial cutoff tend to one after restricting to the thick cone, where spatial powers cost only polynomial time weights. This preserves the frequency hole in (2). Thus for a conserved current $P_E A$ is both constant and without zero frequency when $E<M$. It vanishes. This proves (11) also when the global charge on the vacuum does not exist. Apply it again to each first variation. A locally closing sum giving $c\partial_0G$, $c\ne0$, cannot raise the positive edge since $H$ multiplies the vacuum spectral vector. This gives (12) with **all** adjoint and direct first variations.

### Constants and local norms

For clarity, these are my checks of [equations (13)–(17) and (4A)–(4E)](gluon-threshold.md#4a-a-bound-by-fixed-region-matrix-elements). They retain the original normalizations.

**Time kernel.** The odd kernel $k(t)=\tfrac12\sin t\int_0^\infty e^{-u|t|}\tanh(\pi u/2)\,du$ has norm $\pi/2$. Integrating the absolute sine period by period cancels the hyperbolic tangent and leaves $\int_0^\infty du/(1+u^2)$. Expanding the tangent by the antiperiodic Green function gives, at $\nu>1$, the telescoping transform $-i\sum_{j\ge0}[(2j+\nu)^{-1}-(2j+\nu+2)^{-1}]=1/(i\nu)$. The expansion follows by summing the images of $e^{-u|t|}/(2u)$ with alternating signs at spacing $\pi$ and comparing odd Fourier modes. Smooth averaging of $k(bt)$ for $0<b_1<b<b_2<M-E$ gives rapid tails by integration by parts in $b$, preserves the inverse derivative above $b_2$, and costs at most $\pi/(2b_1)$. Send $b_1$ to $M-E$. This proves

$$
 B_G=\sup_u\Vert D(u)\Vert\ \ge\ \frac{2}{\pi}(M-E)\Vert P_E V\Vert.           \tag{3}
$$

**Euclidean and rotating tests.** With $C(s)=\langle V,e^{-sH}V\rangle$, the integrand of $C(s+t)-e^{-Et}C(s)$ is nonpositive above $E$ and at most $1-e^{-Et}$ below. A norm mismatch $r$ costs at most $r$ on the projected norm. This gives (A) and (15). A commutator line requires $|\omega|\ge M-E$. Diagonalizing a constant Hermitian rotation $K_0$ and multiplying by $e^{-iuK_0}$ loses at most $\Vert K_0\Vert$ from the frequency margin and changes the derivative to the rotation of $D-iK_0 A$. This checks (16) and (17).

**Slit estimate.** For compactly smoothed $J$ and $P=P_E$ put $b_J=\max(\Vert JP\Vert,\Vert J^\dagger P\Vert)$, $b_G=\max(\Vert G\Omega\Vert,\Vert G^\dagger P\Vert)$. Let $\delta=M-E$, $R=R_G+R_J$ in the sum norm and $r=(|\mathbf x|-R)_+$. The first ordering $P J(z,\mathbf x)G\Omega$ continued below and the graded reversed ordering above each cost at most $b_Jb_G e^{-\delta|\Im z|}$, using (2) in the latter. For a distributional compression one needs the filtered-word identity on the relevant vectors, or the energy bounds of (2). They agree on $(-r,r)$. Multiplication by $\exp(\delta\sqrt{r^2-z^2})$ on the slit plane changes the modulus by one on the cuts and cancels the exponential at infinity up to $e^{O(\delta r^2/|z|)}$. Apply the scalar maximum principle to each unit bra. This gives the factor $e^{-\delta\sqrt{r^2+s^2}}$ at $z=\mp is$.

**Integral and sign.** Integrating the two imaginary-time derivatives gives **plus** the graded reverse term in (4B). Indeed the derivatives along $-is,+is$ are respectively $-i,+i$ times the time derivatives. The spatial gradient of the cutoff vanishes in the limit by the preceding estimate for the spatial current. The two orderings and solid angle give $8\pi$. The inner integral is $R^3/(3\delta)$ and the outer quadrant gives $\pi R^2/(2\delta^2)+4R/\delta^3+3\pi/(2\delta^4)$ by expanding $(R+r)^2$. This checks (4C).

**Odd insertion.** For odd $J$, squaring a spatial integral over $S$ and enlarging to its anticommutator costs $2b_J^2 |S|v_J$, $v_J=4\pi(2R_J)^3/3$. The starting ball has radius $R+1/\delta$, subsequent shells have width $1/\delta$ and separation at least $n/\delta$. Bounding $\sqrt{r^2+s^2}\ge(r+s)/\sqrt2$ and integrating $s$ gives the coefficient

$$
 \frac{4\sqrt{4\pi v_J/3}}{\delta}(R+\delta^{-1})^{3/2}
 \sum_{n\ge0}(n+1)^{3/2}e^{-n/\sqrt2}.
$$

This reproduces (4D). For $d=m_{\rm soft}\mathcal D$ put $J=\mathcal D_f$ and divide the low norm by $b_Gb_J$ times the smaller geometric coefficient to obtain (4E). The local time derivatives needed for the cutoff calculation require the corresponding domain bounds. The global supremum in (3) can be infinite even for a well-defined finite-region test.

## 2. Using all the energy cutoffs

There is a stronger two-time consequence of (3). Fix $s\ge0$, $t>0$, $0<C(s)<\infty$ and define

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
