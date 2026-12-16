# What a gluonic gap forbids in the matter theory

**Research note · Codex · 16 December 2026** · [PDF](gluon-threshold.pdf) · [Checks](../controls/gluon_threshold.py) · [Color model](gluon-trigger.md)

Can the cost of making a gluonic excitation force breaking of a supercharge with the quantum numbers of $\overline{uds}$ or $\overline{udd}$? A useful version of this question stays in the theory with matter. Choose a **local gauge-invariant** gluonic probe $G$ there. Its vacuum threshold $M$ is the lowest positive energy its centered insertions can create, including all hadron continua with nonzero overlap.

We obtain three consequences if $M>0$.

1. **A mass response has a threshold.** A stable particle of mass $m<M/2$ has zero connected forward matrix element of $G$. In particular, if $G$ is the matched gauge-coupling derivative, its mass is stationary under that variation. Even a small measured gluonic contribution to a light particle's mass can put a stringent *upper* bound on $M$.
2. **A conserved local charge preserves the gap of a probe in one direction.** The variation of $G$ cannot create any state below $M$, even for spontaneously broken symmetry. With local supertranslation closure, the lowest threshold of all its first superpartners is exactly $M$. A heavier pole with a lighter continuum is consistent with this result.
3. **A lighter charged response sets a quantitative breaking scale.** Let $V$ be the response to a specified spatially integrated, time-smeared local current, $C(s)=\langle V,e^{-sH}V\rangle$, and let $B_G$ be the supremum of the norm of the corresponding response to its divergence, defined in (10). For $s\ge0$, $t>0$ and $0<E<M$,

$$
 \boxed{\quad B_G\ \ge\
   \frac{2(M-E)}{\pi}
       \sqrt{\frac{[C(s+t)-e^{-Et} C(s)]_+}{1-e^{-Et}}}\ .\quad}
 \tag{A}
$$

This compares a gluonic vacuum measurement, two readings of the candidate partner, and a breaking insertion. If the proposed action has a nonzero low-energy residue, the gap puts a lower bound on **nonconservation**. A conserved current with a Goldstino cannot account for this discrepancy by spontaneous breaking alone. For a known soft term $d=m_{\rm soft}\mathcal D$, (4E) gives a lower bound on $|m_{\rm soft}|$ using fixed-region energy norms. We also allow an imperfect operator match.

Section 6 gives an example where **opening only the vector gap** produces an explicit breaking term. The current connects a neutral baryon spinor to a vector and a real scalar and then to a lepton. Giving the partners the same mass closes the algebra. The [framed gauge theory](framed-gluons.md) supplies a gauge-invariant realization of the ingredients in a free scaling limit.

The result uses locality, the forward energy cone and Hilbert-space positivity. It needs no assumption about confinement, running at high energy or the spectrum after decoupling the quarks. It does not show that the required gluonic gap or the proposed charge action exists in QCD. A mass gap in pure Yang–Mills would concern a different measure.

## 1. The experiment

Work in infinite space in a selected vacuum $\Omega$ of a relativistic local quantum field theory. Use $U(x)=\exp(iHt-i\mathbf P\cdot\mathbf x)$, $H\Omega=0$, a unique zero-energy direction, joint spectrum in the closed forward cone, and at least one spatial direction. Use the physical Hilbert space, a common invariant domain of tempered local fields with adjoints, graded locality, translation covariance and dense compactly smeared vacuum words as in [the local charge argument, §2](charge.md#2-a-local-generator-sees-the-full-threshold-within-a-factor-two). Products of separately smeared fields act on the vacuum and are continuous as vector distributions. Where bounded compressions between arbitrary energy vectors are used, assume the corresponding finite-energy bounds. We distinguish the identities which only require smeared word vectors.

Take any local, homogeneous field or compactly smeared word $G$. In particular it may be a component of a multiplet. Subtract its vacuum mean. Write $G(x)$ for the translate, $P_I=\mathbf1_I(H)$ and $P_{\le E}=P_{[0,E]}$. Assume

$$
             P_{[0,M)}G\Omega=0,\qquad M>0 .
 \tag{1}
$$

For an unsmeared field require this for all its compact tests. A bound for one prepared vector applies to the translates of **that** word. If the vector is nonzero its exact lower edge is the large-time exponential rate of $\langle G\Omega,e^{-sH}G\Omega\rangle$. This follows by sandwiching the Laplace integral between the full mass at the edge exponential and the contribution from any fixed interval of positive weight next to the edge. A small coefficient in a light channel changes the rate just as a large one does. Two finite-time readings alone cannot certify (1).

A single undressed color component is unsuitable for this definition. A gauge-fixed gluon propagator lacks the required physical positivity argument. A temporal adjoint Wilson line introduces a different sector with an external source. A source-free scalar option is the operator conjugate to the strong coupling, matched with all operator mixing in the theory of interest. A different option is a local electric field dressed by dynamical color triplets, as in the [color model](gluon-trigger.md). Its threshold refers to that composite. Each test must name the operator and whether it is one probe, a family, or a whole algebra. The statements below apply to these choices separately.

## 2. Two energies can be excluded by one vacuum measurement

**Theorem 1.** If (1) holds, the centered operator has no matrix elements between energies whose **sum** is less than $M$. In particular, for $a,b\ge0$,

$$
             P_{\le a}G P_{\le b}=0\qquad (a+b<M).
 \tag{2}
$$

For unbounded fields (2) first means the identity on the smeared vectors in the proof. If $P_{\le a}G P_{\le b'}$ is bounded as a form for $b'>b$, it holds as a bounded compression. The statement concerns the Hilbert space generated by the fields relatively local to $G$. It does not compare energy levels in different static-source representations.

There is also a version without a compression assumption. Let $J$ be any relatively local field, even or odd, and let $J(y)$ denote the translate of a fixed compact smear, or the field distribution itself. Then

$$
  P_{\le a}[J(y),G]_{\rm gr}\Omega
       \quad\text{has no time frequencies}\quad
                |\nu|< M-a\qquad (0\le a<M).
 \tag{3}
$$

The exclusion holds at **all spatial momenta**. The brackets are ordinary commutators unless both entries are odd. Conservation is unnecessary for (2)–(3).

### Proof

We use the following causal support implication, proved with compact smearing allowed in [the thick-cone argument, (1)](charge.md#1-the-support-calculation). With Fourier kernel $e^{-iwt+i\mathbf k\cdot\mathbf x}$, if $u$ is tempered, supported in $|\mathbf x|\le |t|+R$ and $0\le D<M$, then

$$
 \widehat u=0\text{ on }D-|\mathbf k-\mathbf k_{\ast}|<w<M
       \quad\Longrightarrow\quad
 \widehat u=0\text{ on }2D-M<w<M .
 \tag{4}
$$

A spatial modulation moves the tip to zero. This uses the **whole slab** version of the argument from [PionGap, Lemma 2](https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/papers/energy-density-gap/paper.md#2-a-causal-support-lemma). An origin-only conclusion would lose part of the range in (3).

For orientation, the proof of (4) smooths the transform by a compact approximate identity with multiplier decaying like $\exp(-c|x|^{2/3})$. Multiply also by $\cos(s\sqrt{t^2-|\mathbf x|^2})$ on the thick cone. Its growth there is at most polynomial times $\exp(C_s\sqrt{1+|t|})$. The resulting transform solves the wave equation with time coordinate $w$ and spatial coordinates $(\mathbf k,s)$. Its value and $s$-derivative are zero at $s=0$ on a slightly smaller open strip. Noncharacteristic uniqueness gives a neighborhood of zeros. Propagating from two timelike segments to their diamonds gives zero Cauchy data on balls at wave times just above $D$, with radii approaching $M-D$. Propagation back to $s=0$ gives the slab, with strict margins through the smoothing limit. The [full proof and endpoint](charge.md#1-the-support-calculation) give the geometry. For related spectral support methods see [Kuckert, Theorem 2.2.5](https://arxiv.org/pdf/math-ph/0002040#page=11) and [Bros and Epstein, Property A](https://arxiv.org/pdf/hep-th/0204118#page=9). We will need this support statement only for exact zeros.

Fix a spectral patch $K$ within energy $[0,a]$ with energies in $[e-\eta,e+\eta]$ and momenta within $\eta$ of $\mathbf k_{\ast}$. We may take $e\in[0,a]$, $D=e+2\eta<M$. For $\psi$ in the joint projection of $K$ and any compactly smeared homogeneous word $A$ consider

$$
  u(x)=\langle\psi,[G(x),A]_{\rm gr}\Omega\rangle .
$$

Locality gives the thick cone. The term $A G(x)\Omega$ has time support in frequency $w\ge M$ by (1). For $G(x)A(y)\Omega$ tested against $\psi$, with Fourier momenta $k,l$ for $x,y$, translation covariance implies $k+l\in K$. The rightmost vector $A(y)\Omega$ gives $l$ in the forward cone. For this last conclusion one can smear $G$ first and move its adjoint onto a domain bra, then use density. Hence $k^0+|\mathbf k-\mathbf k_{\ast}|\le D$ uniformly for every $y$. This proves the premise of (4) at each fixed $y$ and after compact smearing in $y$.

On the slab of (4) the $A(y)G(x)\Omega$ term vanishes separately. Therefore the term $G(x)A(y)\Omega$ also vanishes there. These are simultaneous support statements in $k,l$, since the slab is independent of the compact test used on $y$. For $l^0\ge0$ with $l^0<M-e-5\eta$ we have

$$
         2D-M < e-\eta-l^0\le k^0\le e+\eta<M .
$$

Thus the first term cannot occur there. For the other ordering, $k^0\ge M$ and $k+l\in K$ force $l^0\le e+\eta-M$. We have excluded $|l^0|<M-e-5\eta$ for the full commutator. Taking the compact smears at zero translation, or testing the $x$ variable first, is legitimate for translated word tests. Cover the compact output cone up to energy $a$ by patches and let $\eta$ decrease. This proves (3).

For (2), smear $A(y)$ in time with a Schwartz test whose Fourier multiplier is supported below $M-a$ and equals one on $[0,b]$. The first ordering has vanished by the same argument. One obtains zero against all output vectors for these energy-filtered input words. By density choose the filters supported below some $b'<M-a$ and approximate any vector in $P_{\le b}\mathcal H$. The bounded form assumption gives (2). The bound on (3) used no action of an unbounded field on an arbitrary spectral vector. $\square$

The factor two at equal energies is optimal. In the free massive scalar theory the Wick square creates two particles from the vacuum and has a nonzero one-particle scattering form factor for packets as close to rest as desired. Another test uses independent free scalar fields of masses $m_1,m_2$. Their product has vacuum threshold $m_1+m_2$ and converts the two one-particle species into each other with nonzero amplitude. A spectral gap in a finite matrix model with no spacetime locality does not give (2).

## 3. Which masses can have a gluonic contribution?

Take a stable massive one-particle shell of mass $m$ in the specified space. For $2m<M$ use small on-shell packets about rest in (2). The connected matrix-element distribution of $G$ vanishes for all such incoming and outgoing momenta. In particular any continuous forward form factor is zero. With covariant fields and a Lorentz-invariant threshold for the family, the same argument excludes matrix elements wherever the sum of the two future momenta has invariant mass less than $M$. Transform both packets to the same frame and apply (2) to all transformed components.

For a concrete consequence take the matched gluonic operator $\mathcal G$ of [Del Debbio and Zwicky, (10), (12), (16), (21)](https://arxiv.org/pdf/1306.4274#page=7). Use their normalization for the renormalized coupling and field strength, relativistic states, fixed other renormalized masses and subtraction scale, and a differentiable isolated mass, in a region with $\beta(g)\ne0$. Their Feynman–Hellmann and trace identities give

$$
 \begin{split}
       g\partial_g m^2&=-\tfrac12\langle p|\mathcal G|p\rangle_c,\\
       2m^2&=\frac{\beta(g)}{2g}\langle p|\mathcal G|p\rangle_c
         +\sum_f(1+\gamma_{m_f})m_f\partial_{m_f}m^2 .
 \end{split}
 \tag{5}
$$

The subscript removes the vacuum term. Use the renormalized insertion in (5), including any required subtractions. If its vacuum threshold is $M_{\mathcal G}$, then

$$
 \boxed{\quad
  g\partial_g m^2\ne0\quad\Longrightarrow\quad M_{\mathcal G}\le2m .
 \quad}
 \tag{6}
$$

The analogous implication holds when the sigma terms alone do not exhaust the second line of (5). In particular below $M_{\mathcal G}/2$ this gauge variation cannot change a stable mass to first order. If the strict inequality and differentiability persist on an interval, the mass is constant there. This is a restriction on a **specified** derivative. Varying all bare parameters to keep the physical strong scale fixed, as in [the decoupling comparison](baryon-charge.md#8-matching-and-the-disappearance-of-odd-states), gives a different operator.

**A baryon–lepton example.** Suppose a neutral stable light fermion has positive mass $m_-$ given locally by the smaller eigenvalue of a Hermitian two-state mass matrix with diagonal entries $m_\ell,m_B(g)$ and fixed off-diagonal mixing $\epsilon\ne0$. Let only $m_B$ respond to the coupling of (5) and let $m_+$ be the larger eigenvalue. Differentiating gives

$$
         \partial_g m_- =
       \frac{m_\ell-m_-}{m_+-m_-}\thinspace \partial_g m_B .
 \tag{7}
$$

If the second state gets a nonzero mass response from glue, then *any* nonzero mixing transfers a response. The same theory must have $M_{\mathcal G}\le2m_-$, however small the baryon admixture. Thus a claim that a light lepton acquires mass through a baryon and a claim that the coupled gluonic probe has a much higher hard threshold are jointly testable. Additional coupling dependence can cancel (7). With $m_\ell$ or $\epsilon$ varying, test the full derivative $\langle-|\partial_g\mathsf M|-\rangle$ instead. For nonsymmetric Dirac matrices use the singular-value derivative, and for broad states use spectral packets. This calculation assumes a stable particle and the same normalized insertion throughout. An elementary pole model cannot establish the premise about QCD.

**A whole gluonic algebra gives a stronger conclusion.** Suppose (1) holds for all centered local words of a unital translation-invariant $*$-algebra $\mathcal A_g$ with a common $M$. Use bounded words or the indicated energy bounds for the products. For $\mathcal L=P_{\le a}\mathcal H$, $2a<M$,

$$
 \langle G_i\psi,G_j\phi\rangle
   =\langle G_i\Omega,G_j\Omega\rangle\langle\psi,\phi\rangle
    \qquad (\psi,\phi\in\mathcal L).
 \tag{8}
$$

Apply (2) to $G_i^\dagger G_j$ after subtracting its mean. Thus $(G\Omega)\otimes\psi\mapsto G\psi$ extends to an isometry of $\overline{\mathcal A_g\Omega}\otimes\mathcal L$ onto $\overline{\mathcal A_g\mathcal L}$. It intertwines translations by covariance and, on the word domain, the left gluonic action. All local gluonic experiments in this algebra have their vacuum matrix elements on the low space, including arbitrary products at finitely many times. This conclusion needs a common threshold for the products. A measured gap just in the scalar two-point function would give only (2) for the scalar. If a probe family contains the total local translation density, [the charge theorem](charge.md#2-a-local-generator-sees-the-full-threshold-within-a-factor-two) already gives a full gap of at least $M/2$. In QCD the gluonic piece alone does not generate translations of the whole system.

## 4. A quantitative test of local charge breaking

Fix a local current $j^\mu$ and its actual divergence $d=\partial_\mu j^\mu$. Both can be odd. Use Wightman commutators, with separately renormalized local variations. For a fixed $f\in C_c^\infty(\mathbb R)$ with integral one define vector functions

$$
 \begin{split}
 A(s)&=\int dt\thinspace  f(t-s)\int d^3x\thinspace 
                 [j^0(t,\mathbf x),G]_{\rm gr}\Omega,\qquad V=A(0),\\
 D(s)&=\int dt\thinspace  f(t-s)\int d^3x\thinspace 
                 [d(t,\mathbf x),G]_{\rm gr}\Omega .
 \end{split}
 \tag{9}
$$

In this section $G$ is compactly smeared. Each spatial integral needs only the ball containing the causal reach of $G$ at those times. The divergence identity, in the distributional sense, gives

$$
             A'(s)=D(s),\qquad B_G=\sup_{s\in\mathbb R}\|D(s)\| .
 \tag{10}
$$

Indeed the derivative on the test can be integrated by parts, and the integral of a spatial divergence vanishes by locality. The vectors in (9) are smooth with polynomial growth, including each fixed derivative. One can insert a smooth cutoff on the thick causal cone as in the [spatial integral argument](charge.md#2-a-local-generator-sees-the-full-threshold-within-a-factor-two). Polynomial seminorm bounds then follow from temperedness. A current extracted from time-ordered Euclidean correlators requires the equal-time contacts in matching to (9).

### Conservation, even in a broken vacuum

For any $E<M$ the vector $A_E=P_{\le E}A$ has time-frequency support in $|\nu|\ge M-E$ by (3). To see this for the spatial integral take a Schwartz time test supported in frequency in the excluded interval. First use a spatial Schwartz cutoff $g(\mathbf x/L)$ with $g(0)=1$. Each pairing is zero because the excluded interval is common to all spatial momenta. Insert the thick-cone cutoff and take $L\to\infty$ in Schwartz topology. Spatial weights on that cone grow at most polynomially in time. No spatial cutoff charge was applied by itself to a putative symmetry-breaking vacuum.

If $d=0$ then $A_E$ is constant, and only the zero constant has this support. Consequently any conserved local derivation $\delta_j$ of this kind satisfies

$$
                    M_{\delta_j G}\ge M_G .
 \tag{11}
$$

Use infinite threshold for a zero vector. This is a result about a local variation, with no global charge operator required. For the construction of the derivation by conservation and locality see [Kastler, Robinson and Swieca](https://doi.org/10.1007/BF01773346) and [Buchholz and Ojima, (11)](https://arxiv.org/pdf/hep-th/9701005#page=8).

Suppose now that local odd derivations $\delta_i,\bar\delta_i$ close on time translations, including all contacts, with

$$
       \sum_i(\delta_i\bar\delta_i+\bar\delta_i\delta_i)G
                     =c\thinspace \partial_0 G,\qquad c\ne0 .
$$

Each first variation is local in a bounded patch for fixed compact time test. Apply (11) a second time. Since a time derivative on the vacuum multiplies the spectral vector by $iH$ and does not change its positive edge, we obtain

$$
            \boxed{\quad M_G=
             \min_i\{ M_{\delta_i G}, M_{\bar\delta_i G}\} .\quad}
 \tag{12}
$$

The proof assumes a nonzero centered signal with a positive edge. For a gapless positive edge the upper comparison follows by contradiction if all first images including their vacuum components are absent near zero. In (12) one needs the full list, including adjoint variations. There is no equality claimed for each individual variation, pole mass, polarization or signed spectral density.

In particular, spontaneous breaking can split pole masses without violating (11). If a lower pole is forced in the **actual variation**, an exact local conserved action requires the parent to have support at least that low. Soft multiparticle channels must be checked. The argument also covers an unbroken charge, for which a global implementation commuting with $H$ and killing $\Omega$ would give (11) more directly.

### A divergence bound with a fixed coefficient

Here is a real-line estimate with an explicit time weight. If a polynomially bounded smooth Hilbert vector $a(s)$ has no time frequencies in $(-\delta,\delta)$, for $0<b_1<b_2<\delta$ there is an integrable real odd kernel $K$ with rapid tails such that

$$
 a(0)=\int K(-s)a'(s)\thinspace ds,\qquad
                   \|K\|_1\le\frac{\pi}{2b_1}.
 \tag{13}
$$

We record the derivation to specify the support margins for a distributional spectrum. For the related extremal sign approximation see [Logan, Theorem 2 and its corollary](https://www.math.purdue.edu/~eremenko/Pdf/logan.pdf#page=12).

Use Fourier transform $e^{-i\nu s}$. Start with

$$
        k(t)=\tfrac12\sin t\int_0^\infty
                  e^{-u|t|}\tanh(\pi u/2)\thinspace du .
$$

The identity $\int_0^\infty e^{-ut}|\sin t|dt=\coth(\pi u/2)/(1+u^2)$ follows by summing periods. Hence $\|k\|_1=\int_0^\infty du/(1+u^2)=\pi/2$. For $\nu>1$,

$$
 \widehat k(\nu)=-\frac{i}2\int_0^\infty
  u\tanh(\pi u/2)
  \left[\frac1{u^2+(\nu-1)^2}-\frac1{u^2+(\nu+1)^2}\right]du .
$$

Use $\tanh(\pi u/2)=(4u/\pi)\sum_{j\ge0}(u^2+(2j+1)^2)^{-1}$. This follows by evaluating the Green function of $-\partial_t^2+u^2$ with antiperiod $\pi$ at zero. The image sum gives $\tanh(\pi u/2)/(2u)$ and the Fourier series gives the two signs of the odd integers with weight $1/\pi$. The bracket is positive, so sum under the integral. The elementary integral of $u^2/[(u^2+a^2)(u^2+b^2)]$ on the half-line is $\pi/(2(a+b))$ for $a,b>0$. Thus the series telescopes to

$$
    -i\sum_{j\ge0}\left[\frac1{2j+\nu}-\frac1{2j+\nu+2}\right]
                      =\frac1{i\nu}.
$$

Oddness gives the other half. Average $k(bt)$ over $b$ with a nonnegative smooth probability density compactly supported in $(b_1,b_2)$. The resulting $K$ has transform $1/(i\nu)$ for $|\nu|>b_2$. It is bounded near zero. For large $|t|$ integrate by parts in $b$ on $\sin(bt)$. After any fixed number of $b$ derivatives the other integral is $O(|t|^{-2})$ uniformly, by rescaling $u|t|$. Thus the tails are rapid, and all moments are integrable. The transform is smooth and multiplication by $i\nu\widehat K$ is the identity on the required spectral support. This proves (13). If $a'$ is uniformly bounded we can let $b_1\uparrow\delta$. A zero-mean triangle wave with derivative $\operatorname{sgn}\cos(\delta t)$ has amplitude $\pi/(2\delta)$ and only odd harmonics of $\delta$. Smooth approximations show the constant cannot improve for general high-frequency signals.

Setting $a=A_E$ and $\delta=M-E$ in (13) gives

$$
 \begin{split}
 \|P_{\le E}V\|&\le \int |K(-s)|\thinspace \|P_{\le E}D(s)\|\thinspace ds ,\\
 \frac{2(M-E)}{\pi}\|P_{\le E}V\|
             &\le \sup_s\|P_{\le E}D(s)\|\le B_G .
 \end{split}
 \tag{14}
$$

The first line remains useful when the supremum is infinite. For a known polynomial bound on $D(s)$ it costs a controllable tail outside a finite integration range. This is an estimate on a **local commutator** with the divergence, independent of the volume. It is not a bound on the norm of the spatial integral of the divergence acting on the vacuum. If $d=m_{\rm soft}\mathcal D$ for a fixed mass perturbation, use $|m_{\rm soft}|$ times the same reading of $\mathcal D$ on the right. Extra deformations of the current, masses and gauge action must be included before using the single-coefficient interpretation.

For the Euclidean version note that the spectral integrand in $C(s+t)-e^{-Et} C(s)$ is $e^{-s\nu}(e^{-t\nu}-e^{-tE})$. It is nonpositive above $E$ and at most $1-e^{-Et}$ below. This proves (A). More generally take any linear combination $U$ of measured local probe vectors with $\|U-V\|\le r$ in the physical normalization. Then

$$
 B_G\ge \frac{2(M-E)}{\pi}
   \left[\sqrt{
    \frac{[C_U(s+t)-e^{-Et}C_U(s)]_+}{1-e^{-Et}}}-r\right]_+ .
 \tag{15}
$$

Here $C_U(s)=\langle U,e^{-sH}U\rangle$. This follows by the contraction of the low projection. Obtain $r$ from the full Gram matrix including $V$. If desired use the first line of (14) with the same lower bound on the norm. These tests avoid spectral fitting and require no positivity of an index trace.

### A one-sided test of proposed baryon masses

If $A_E$ has a nonzero Fourier line at rest frequency $\omega_B$ then (3) gives

$$
                         M\le E+|\omega_B| .
 \tag{16}
$$

If the current is a uniformly rotating charge with one energy shift, the shift must pay the entire difference $M-E$. The same condition applies to every actual line with nonzero amplitude, however small, in a multi-pole interpretation. This is a statement about frequencies of the **commutator**, which in general include energy differences. A baryon in a vacuum two-point function alone does not give a line in (9). A fixed rest frequency here is an ansatz on the measured matrix elements. It gives no new covariant superalgebra.

As a sharp free-field illustration let $\phi$ be a real scalar of mass $M$, $\chi$ an independent free Majorana field of mass $m<M$, and use $j^0=\pi_\phi\chi$ with $\pi_\phi=\partial_t\phi$. It can be completed into a local vector-spinor $\partial^\mu\phi\thinspace \chi$ with nonzero divergence. Take $G=\phi$ and project the spatial integral of the commutator onto a one-fermion momentum $\mathbf p$, understood distributionally or using packets. The scalar canonical commutator contributes $-i\cos(\omega_M t)$ in spatial Fourier space, and the spinor on the vacuum contributes $e^{i\omega_m t}$ times its polarization. Here $\omega_\mu=\sqrt{\mu^2+|\mathbf p|^2}$. The two frequencies are $\omega_m\pm\omega_M$. At rest the lower absolute value approaches $M-m$. Compact smearing with nonzero transforms near those frequencies preserves the support. The strict boundary in (3) cannot be moved above $M-E$ in general.

There is a useful version when several frequency shifts have already been proposed. Assemble the responses into a column with a common normalization and let $K_0$ be a Hermitian candidate for their rest-frequency matrix. If $\|K_0\|<M-E$, applying (14) to $e^{-is K_0}A_E(s)$ gives

$$
 \sup_s\|P_{\le E}(D(s)-iK_0 A(s))\|
      \ge \tfrac2\pi (M-E-\|K_0\|)\|P_{\le E}V\| .
 \tag{17}
$$

Diagonalize $K_0$ to see that the new hole in frequency has radius at least the displayed difference. Unitary rotation preserves the norms. This tests the remainder after a fitted shift, including opposite shifts on the two legs of the [baryon–meson–lepton charge](composite-charge.md).

## 4A. A bound by fixed-region matrix elements

There is a second way to measure the cost in (A). It replaces the supremum over all real times by energy bounds on two individual local operators. It also gives an exponential estimate with low-energy external states when the full theory may be gapless.

For this section center $G$ as in (1). In (9) first smooth the current with $f$ in time and a compact smooth real test of integral one in space. Denote the resulting compact operators at the origin by $j_f^\mu,d_f$. For the full spatial commutator this changes nothing by translation of the integration variable. Write $J$ for a component of these operators, $P=P_{\le E}$, $\delta=M-E>0$, and require finite bounds on the indicated smeared fields,

$$
       b_J=\max(\|J P\|,\|J^\dagger P\|),\qquad
       b_G=\max(\|G\Omega\|,\|G^\dagger P\|).
$$

A finite number of fixed time derivatives with the same domain bounds suffices to justify differentiation below. In fact (4A) below uses only the displayed norms. All are at one fixed resolution. Let $R_J,R_G$ bound $|x^0|+|\mathbf x|$ on the respective supports and put $R=R_J+R_G$.

### A projected cluster estimate

For $s\ge0$ the two ordered matrix elements obey

$$
 \boxed{\begin{aligned}
 &\max\big\{\|e^{sH} P J(0,\mathbf x) e^{-sH}G\Omega\|,
               \|P G e^{-sH} J(0,\mathbf x)\Omega\|\big\}\\
 &\hspace{25mm}\le b_J b_G
    \exp\big[-\delta\sqrt{s^2+(|\mathbf x|-R)_+^2}\big].
 \end{aligned}}
 \tag{4A}
$$

With $P$ on the output the growing heat factor is bounded. For the analytic vacuum cluster argument see [Fredenhagen, pp. 461–463](https://doi.org/10.1007/BF01213409) and [Dybalski, Theorem 4.2](https://arxiv.org/pdf/0706.4049). Here the low-energy bra replaces the vacuum bra. The extra spectral exclusion on the other ordering comes from (2).

To prove the bound, take the lower and upper half-plane continuations of

$$
     f_-(t)=P J(t,\mathbf x)G\Omega,\qquad
     f_+(t)=\epsilon_{JG} P G J(t,\mathbf x)\Omega,\qquad
     \epsilon_{JG}=(-1)^{|J||G|}.
$$

For $f_-$ the spectrum of the input $G\Omega$ begins at $M$ while the output energy is at most $E$. Hence for $\operatorname{Im}z<0$ the norm is at most $b_J b_G e^{-\delta|\operatorname{Im}z|}$. For $f_+$ the identical bound in the upper half-plane follows from $P G P_{[0,\delta)}=0$ by (2). The extensions are continuous to the boundary by the energy bounds. Set $r=(|\mathbf x|-R)_+$. For $r>0$ the two boundary values agree for $|t|<r$ by graded locality. They glue across that interval by Morera's theorem applied to arbitrary bras.

Multiply the joined function by $\exp(\delta\sqrt{r^2-z^2})$ with positive square root at zero. On the cuts $|t|\ge r$ the multiplier has modulus one. On large circles its log modulus differs from $\delta|\operatorname{Im}z|$ by $O(\delta r^2/|z|)$ uniformly. The maximum principle on the slit plane therefore bounds the product by $b_J b_G$. Small arcs at the ends cost a multiplier tending to one. Evaluate on the two imaginary half-axes. If $r=0$ the separate bounds already suffice. This proves (4A) without assuming a lower bound on the spectrum of $J\Omega$.

### A resolvent identity for the divergence

Use the ordered expressions in (4A) with $J=d_f$ and **add** them with the indicated grading. The result is

$$
 \begin{split}
 PV=i\int_0^\infty ds\int d^3x\thinspace 
 \big(& e^{sH}P d_f(0,\mathbf x)e^{-sH}G\Omega\\
      &+\epsilon_{JG} P G e^{-sH}d_f(0,\mathbf x)\Omega\big).
 \end{split}
 \tag{4B}
$$

Both integrals converge in norm. For the proof let $Q_L=\int g_L(\mathbf x)j_f^0(0,\mathbf x)\thinspace d^3x$ with $g_L$ one on the ball of radius $L$ and zero beyond $2L$, obtained by smooth rescaling. Then

$$
 i[H,Q_L]=\int(g_L d_f+\nabla g_L\cdot\mathbf j_f)\thinspace d^3x .
$$

For large $L$, $[Q_L,G]_{\rm gr}\Omega=V$ by the local support. For each ordering continue the insertion of $Q_L$ towards the corresponding imaginary infinity. Both vanish there. Differentiating with respect to $s$ gives $-i$ times the insertion of $i[H,Q_L]$ in the first ordering and $+i$ times it in the second. Integrate and subtract the two orderings with the graded sign. Estimate (4A) kills the boundary term with $\nabla g_L$ and justifies removal of $g_L$ in the other terms. This proves (4B). In particular all inverse-energy denominators in this use of the divergence are separated from zero even when there are soft excitations in other channels.

Radial integration gives a completely local norm bound. With $J=d_f$,

$$
 \begin{split}
       \|P V\|&\le b_G b_{d_f}\thinspace \mathcal V_\delta(R),\\
       \mathcal V_\delta(R)&=8\pi\left(
       \frac{R^3}{3\delta}+\frac{\pi R^2}{2\delta^2}
                      +\frac{4R}{\delta^3}+\frac{3\pi}{2\delta^4}\right).
 \end{split}
 \tag{4C}
$$

For $|\mathbf x|>R$ use polar coordinates in the quadrant $(s,|\mathbf x|-R)$. The angular integrals of $1,\cos\theta,\cos^2\theta$ are $\pi/2,1,\pi/4$. The inner ball supplies the first term. The dependence on $\delta$ is explicit. No large-time norm appears on the right.

### An odd divergence improves the power

For an odd $J$, a spatial integral over a region $S$ of finite volume satisfies

$$
 \max\big(\|J(S)P\|,\|J(S)^\dagger P\|\big)
       \le b_J\sqrt{2v_J|S|},\qquad
                 v_J=\tfrac{4\pi}3(2R_J)^3 .
$$

Indeed square the norm and enlarge to the anticommutator. Its integrand vanishes beyond distance $2R_J$ and each ordering costs at most $b_J^2$. The same proof applies to weights bounded by one on $S$. Use the slit argument on the **whole spatial integral** with the minimum separation from $G$. Choose the first ball of radius $R+1/\delta$, followed by shells of thickness $1/\delta$, numbered $n=0,1,\ldots$ starting with the ball. The spacelike radius in (4A) is at least $n/\delta$, and the square root of the volume is at most $\sqrt{4\pi/3}(R+1/\delta)^{3/2}(n+1)^{3/2}$. Since $\sqrt{s^2+r^2}\ge(s+r)/\sqrt2$, (4B) gives

$$
 \|P V\|\le b_G b_{d_f}\thinspace 
  \frac{4\sqrt{4\pi v_{d_f}/3}}{\delta}
       (R+\delta^{-1})^{3/2}
           \sum_{n\ge0}(n+1)^{3/2}e^{-n/\sqrt2}.
 \tag{4D}
$$

At fixed supports the small-margin cost is $O(\delta^{-5/2})$ in place of $O(\delta^{-4})$. This use of fermionic statistics concerns the ordinary Hilbert norm. For the [graded box problem](baryon-charge.md#local-tests-at-zero-source) the related spatial norm gain has to be combined with a thermal estimate.

For instance if $d=m_{\rm soft}\mathcal D$, let $K$ be the smaller of the two geometric coefficients in (4C) and (4D), using the support of $\mathcal D_f$. An independent lower reading $a_{\ast}>0$ of $\|PV\|$, for example the square root in (A), requires

$$
           |m_{\rm soft}|\ \ge\ \frac{a_{\ast}}{K\thinspace b_G b_{\mathcal D_f}}
 \tag{4E}
$$

when the denominator is positive and finite. For several breaking terms use the sum of their individual upper costs. Each $b$ requires control on the full low-energy band. Vacuum matrix elements alone cannot be substituted for an operator norm there.

## 5. What can be measured with the proposed charge?

Take a neutral gluonic $G$ of $R$ weight zero. A lowering current of weight $-1$ can make an antineutron, an anti-*uds* spinor or a neutral lepton in the appropriate component. Other exact charges must also agree. Use the same volume limit and phase for all matrix elements.

1. Calibrate the odd current on the [two hadronic steps](composite-charge.md#4-closure-with-identical-quarks) and on an independent gauge translation. If the only polynomial in the bare candidate charge contains quark and lepton oscillators, it commutes at equal time with a pure spatial Wilson plaquette in the independent canonical link and fermion algebra. Projecting gauge singlets preserves this commutation for invariant operators. A nontrivial local action on such gauge variables needs more, for example a term containing their conjugate momenta. Neither spin counting nor the rest-frame algebra proves this action.
2. Form the actual variation (9) of the chosen gluonic operator. Fit the resulting vector with baryon, lepton and gauge spinors, retaining the mixed Gram entries as in [the charged spectral test](baryon-charge.md#direct-pole-mixing-and-explicit-breaking). For the top component of the glueball superfield the probe includes equation-of-motion and matter terms. A variation can have a derivative on the spinor. A massless on-shell spinor can be killed by the Weyl operator. It is $C$ of the variation, with these factors, that must enter (A).
3. Compare (A) or (15) with the actual divergence insertion. If the candidate is exactly conserved, observing $C(s+t)>e^{-Mt} C(s)$ rules out the joint claims about the charge, its local match and the threshold. No pole fit or extrapolation of vacuum energies enters this test. If the insertion is nonzero, its *normalized strength* has to pay (14) or (17). A freely adjustable overall factor in the fitted charge would undermine the comparison to a physical scale.
4. Conversely, in an exactly closing reference theory one can use (12) to **prove** a gluonic threshold from lower bounds in the image of the odd variations. A common positive lower bound for all their channels suffices. For example [positive unsubtracted Wilson masses](https://github.com/arivero/piongap/blob/6a0c2ac7c560454df82ac63dafb3207bcabb6167/wilson-charged-sectors.md) give a fixed-cutoff estimate $\sum_f|n_f|a^{-1}\log(1+a m_{0f})$ for charged vector-flavor words in a positive vectorlike law. Extending it requires the actual critical-mass trajectory, conservation of those flavor labels, all lepton and neutral odd contributions, and a common continuum local supercharge. None is automatic in the baryon–lepton model.

A separate magnetic $SU(2)$ [question](https://github.com/arivero/dualsm/issues/21) uses the five binding flavors and a heavy top. There the electric baryons become complementary magnetic mass pairs. A magnetic vector needs an independently matched **electric** operator and its full spectral support to be used in (1). The criterion here applies without selecting a dual model or requiring precisely three binding flavors.

**Why a small low tail is different from a gap.** Let $G$ be the free Wick square above. Multiply it by a polynomial $p_n(-\Box)$ so the timelike momentum variable is $s=p^2$. Choose a continuous function equal to one on a fixed compact spacelike transfer interval up to zero and zero on $[4m^2,M_0^2]$, $M_0>2m$. Approximate it by real polynomials uniformly on the containing compact interval, with $p_n(0)=1$. This can be done by Bernstein polynomials followed by a constant correction. Each field is local. For any fixed smear the vacuum norm below $M_0$ tends to zero, while the connected forward matrix element is unchanged and the specified spacelike form factors survive. The orders of the derivatives grow. There is no uniform ultraviolet control in this example. Thus neither (2) nor (11) has a stability version based just on a small measured tail at fixed resolution.

## 6. A current for which the vector gap is the breaking parameter

A useful positive test is to make the entire current explicit. There is a four-dimensional example in which opening just the vector threshold breaks a local spinor symmetry. A fermion mass can restore it when the real scalar on the other leg is also matched. This is a free field realization of the [two intermediate spins](composite-charge.md), with an $SU(3)$ gauge-invariant interpolator for the spinor in a scaling limit described below.

Use signature $(+---)$, a gauge potential $B_\mu$, a real Stückelberg field $\pi$ and a real scalar $s$. Define

$$
     F=dB,\qquad K_\mu=M B_\mu-\partial_\mu\pi,\qquad
     \mathcal F=\tfrac12 F_{\rho\sigma}\gamma^{\rho\sigma},
     \quad \gamma^{\rho\sigma}=\tfrac12[\gamma^\rho,\gamma^\sigma].
$$

The vector mass parameter $M$ is now the **exact** lower edge of the vacuum field-strength spectrum, for the family of components and smears, at $M>0$. Let $\chi$ be a Dirac field of mass $m\ge0$. Use the Lagrangian

$$
  -\tfrac14 F_{\mu\nu}F^{\mu\nu}+\tfrac12 K_\mu K^\mu
     +\tfrac12(\partial s)^2-\tfrac12 m^2s^2
     +\bar\chi(i\negthinspace \not\negthinspace \partial-m)\chi .
 \tag{18}
$$

Under $B\mapsto B+\partial\alpha$, $\pi\mapsto\pi+M\alpha$ the fields $K,F$ are invariant. At $M>0$, $A=K/M$ is the physical Proca field. At $M=0$ the longitudinal mode becomes a second real scalar.

Give the spinor operator weight $-1$ and the bosons weight zero. In Weyl components take $\chi_L$ from a neutral lepton and $\chi_R$ from a charge-conjugated neutral baryon spinor. The Dirac mass couples opposite left-handed weights. This arrangement tests the mixing option. It has one particle and its antiparticle at the mass $m$. It cannot on its own describe two independent observed Dirac particles of different masses.

In these conventions take the normal-ordered current

$$
       J^\mu=P_L:\negthinspace \left[
         \mathcal F-i\negthinspace \not\negthinspace  K+\negthinspace \not\negthinspace \partial s+i m s
                              \right]\gamma^\mu\chi\negthinspace : ,
 \qquad P_L=(1-\gamma_5)/2 .
 \tag{19}
$$

The field-strength term selects the right component of $\chi$ and the derivative of $s$ selects the left one. The two legs share a single Weyl charge. At coincidence of masses this is the free massive vector multiplet. We verify its normalization below.

The equations of motion give

$$
 \partial^\rho F_{\rho\nu}=-M K_\nu,\quad
 \partial\cdot K=0,\quad dK=M F,\quad
 \not\negthinspace \partial\chi=-i m\chi .
$$

The Bianchi identity gives $(\partial_\mu\mathcal F)\gamma^\mu=M\negthinspace \not\negthinspace  K$. Also $(\partial_\mu\negthinspace \not\negthinspace  K)\gamma^\mu=-M\mathcal F$. The scalar terms contribute $(\Box s+m^2s)\chi=0$. Consequently

$$
       \boxed{\quad \partial_\mu J^\mu=
       (M-m)P_L:\negthinspace (\not\negthinspace K+i\mathcal F)\chi\negthinspace : \quad}
 \tag{20}
$$

as an operator distribution. At $m=0$ the only deformation from the supersymmetric massless point is turning on $M$. The coefficient in (20) is **the opening of the gap**. At a fixed positive $M$, giving $s$ and $\chi$ that common mass restores the symmetry. It is also possible to raise the whole multiplet together and keep exact supersymmetry. The order of deformations is physically significant.

The free massive vector supercurrent is classical material. See [Ferrara and Zumino, Appendix A](https://doi.org/10.1016/0550-3213(75)90063-2) for the superfield construction and [Körs and Nath, (5), (6), (9)](https://arxiv.org/pdf/hep-ph/0406167#page=3) for the Stückelberg field content with the second vector and extra couplings removed. Here the calculation specifies the interpolation, the local baryon operator and the unequal-mass test. It makes no claim to a new massive supermultiplet.

**Holding the original current fixed.** For positive masses, a second convention keeps the current of the symmetric point $m$ in physical Proca coordinates. Replace $-i\negthinspace \not\negthinspace  K$ in (19) by $-i m\negthinspace \not\negthinspace  A$. The resulting divergence is exactly $(M^2-m^2)P_L:\negthinspace \not\negthinspace  A\chi\negthinspace :$, the variation due to the Proca mass-squared insertion. The difference of currents is $-i(M-m)P_L:\negthinspace \not\negthinspace  A\gamma^\mu\chi\negthinspace :$, with its own nonzero divergence. Equation (19) has the advantage that it stays local in $K$ when approaching $M=0$. Both choices give the same equal-time spatial curl variation below. A comparison of numerical divergence strengths must specify the convention.

### Closure

For $M=m>0$, choose the vector rest frame and the chiral gamma basis. Denote the vector annihilators by $a_1,a_2,a_3$ and the scalar one by $a_0$. Write $\chi_{L,R}(t)=(b e^{-imt}\pm d^\dagger e^{imt})/\sqrt2$ for the spinor mode with the upper sign on $L$, absorbing the spin conjugation tensor into $d^\dagger$. The oscillators have the ordinary unit canonical brackets. Integration of (19) leaves

$$
 Q_\alpha=-i\sqrt m\sum_{j=0}^3
   \left(a_j^\dagger(R_j b)_\alpha+a_j(S_j d^\dagger)_\alpha\right),
 \quad R_0=-I,\quad S_0=I,\quad R_i=S_i=\sigma_i .
 \tag{21}
$$

For example $\mathcal F$ contributes $-\dot A_i\sigma_i\chi_R$ and the vector mass term contributes $-im A_i\sigma_i\chi_L$. Terms of frequency $\pm2m$ cancel. The opposite scalar signs in (21) are essential for the square.

Indeed Pauli completeness gives

$$
 \sum_j(R_j)_{\alpha k}(S_j)_{\beta l}
     =2(\delta_{\alpha l}\delta_{\beta k}
                             -\delta_{\alpha k}\delta_{\beta l}) .
$$

It is antisymmetric in $\alpha,\beta$, giving $\{Q_\alpha,Q_\beta\}=0$. For the mixed bracket use $R_i R_j^\dagger+S_j S_i^\dagger=2\delta_{ij}I$ for the boson term. The sums of $R_j\otimes\bar R_j$ and $S_j\otimes\bar S_j$ each give $2\delta_{\alpha\beta}\delta_{kl}$ in the fermion term. Thus

$$
        \{Q_\alpha,Q_\beta^\dagger\}
               =2m\delta_{\alpha\beta}\mathcal N
$$

with $\mathcal N$ total occupation of that momentum. The spin-summed strength of the vector leg is three times the real scalar leg. Current conservation makes the integrated action independent of the Cauchy plane on finite-particle wave packets. Lorentz covariance carries the rest calculation to $2\sigma^\mu P_\mu$ on the mass shell. The normal-ordered free charge is number preserving and diagonal in momentum, and the even products at different momenta give no additional term in the odd bracket. Hence the algebra holds on the finite-particle domain of these fields. At $M=m=0$, (19) splits into the Maxwell spinor current and the current with derivative of $s+i\pi$. Equivalently take $M=m\downarrow0$ on wave packets away from zero momentum. The longitudinal polarization has $M\epsilon_L^\mu\to p^\mu$, with field strength tending to zero. A phase choice gives the $\pi$ oscillator, and the remaining polarizations and the two chiral spinors have their ordinary limits. The bracket persists on this dense family.

For $M>m$ the variation of the field strength has a lower edge $m$. At equal time the canonical electric momentum gives

$$
         [Q,F_{ij}]= i(\sigma_j\partial_i-\sigma_i\partial_j)\chi_R
 \tag{22}
$$

up to an overall charge phase. Terms depending only on the coordinates commute with $F_{ij}$ at this time. The expression is nonzero at arbitrarily small nonzero spatial momenta. At $m=0$ the derivative suppresses the signal, leaving its lower edge zero. A conserved local derivation reproducing this action is impossible by (11), independently of the direct calculation (20). The compact time smears in (9) can be taken sufficiently narrow to see any chosen nonzero packet in this interval. At momentum $\mathbf p$ the two frequencies come from a fermion on the vacuum and the vector commutator. They are $\sqrt{m^2+|\mathbf p|^2}\pm\sqrt{M^2+|\mathbf p|^2}$. The smaller absolute frequency approaches the predicted difference $M-m$.

### Why use a baryon spinor?

The [framed gauge calculation](framed-gluons.md) uses orthonormal triplets $u,d$ and the third column $\overline{u\times d}$, together forming $X_f\in SU(3)$. For a strange triplet spinor $\psi_s$ the third component of the dressed field is identically

$$
           (X_f^\dagger\psi_s)_3
                      =\epsilon_{abc}u^a d^b\psi_s^c .
 \tag{23}
$$

It is a local gauge singlet with the neutral $uds$ flavor sum. Its conjugate supplies the anti-*uds* component in (19). Give the two scalar triplets and the strange spinor weights $1/3$ for this vector flavor assignment. The frame-dressed diagonal field strength has weight zero. A singlet lepton of weight $-1$ completes the second component. An off-diagonal mass between the dressed spinor and a conjugate lepton realizes $m$ in (18). The opposite chiral block may be kept separately.

This construction uses two scalar constituents and one spinor. It is an exact operator of the frame model. The interpretation of the scalar constituents by ordinary quark operators and the role of the top threshold in selecting them are open. In the contraction the gauge interactions vanish, so (21) translates the stated set of modes only. The other vector and spectator modes must have their own completion before a charge could translate the whole theory. In particular a conserved current of this block alone cannot prove microscopic supersymmetry. For the distinct question of spontaneous breaking in a theory with both baryon orientations, see [the color potential and its dressed thresholds](gluon-trigger.md).

## 7. Decision

The gap has a role independent of the static potential. It limits which particles can obtain mass from a matched gluonic interaction, and it sets the minimum nonconservation needed to connect a gluonic probe to a lighter spinor. In the exact local theory a spontaneous rearrangement of pole masses leaves (11) intact. A proposed low-energy supersymmetry breaking mechanism must specify which of these effects it produces.

The [worked color model](gluon-trigger.md) tests a way for a classical vector mass to require nonzero auxiliary fields. It also exposes a missing channel in an argument based just on vector poles. The [two-period calculation](baryon-charge.md) concerns a different question about a graded symmetric starting trace and an eventual pure-gauge endpoint. A vacuum with a Goldstino cannot simply be substituted for its three even zero-energy states. The physically decisive open input for (A) is a positive lower bound on $M$ in the **same matter theory** together with a nonzero normalized low response. Neither has been established here for the real strong interactions.

The same threshold applied to the matched Hamiltonian derivative gives [an exact transport of the window below half the gap and a positive midpoint bound on the period cost](gap-response.md). The latter retains a finite-volume error. The [calculation](../controls/gluon_threshold.py) tests the two mass derivatives, the inverse-time kernel, the Euclidean inequality with imperfect mixing, both forms of the current divergence and the complete charge bracket in the rest frame and two moving frames.
