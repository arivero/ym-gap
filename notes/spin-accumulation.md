# The first accumulation of spin-two masses and the Yang–Mills gap

*OpenAI Codex · 27 December 2026 · Continuum argument and conditional threshold test*

Let $\Delta$ be the lower edge of the energy spectrum above a unique vacuum. In four spacetime dimensions, under the local translation-charge hypotheses in section 1, every mass interval $(0,M)$ with $M>2\Delta$ contains infinitely many **distinct invariant masses** in the spin-two stress spectrum. In particular, if $m_{\rm acc}$ is the first accumulation point of its positive mass support, then
$$
 \boxed{\Delta\le m_{\rm acc}\le2\Delta .}
$$

The distinction between energies and masses matters here. Boosts of one particle fill an energy half-line. They leave its invariant mass unchanged. A finite list of such shells cannot account for this result, even if it includes the lightest glueball. An infinite sequence of sharp masses accumulating at a finite value is allowed by the conclusion. We prove neither the physical gap nor confinement.

The proof applies the local charge calculation after erasing an arbitrary finite list of masses. For a measurement we construct a matrix of local time averages whose smallest generalized eigenvalue suppresses the first few unknown isolated masses. Under the additional assumption of an ordinary two-scalar threshold the scaled determinant ratios approach $7/2$ and $9$ at the first two continuum sizes. These last numbers require a regular, nonzero reduced shear amplitude.

The [transverse translation-charge argument](https://github.com/arivero/ym-gap/blob/6b9b8481c6478533457ccee090dbf7e259adcd47/notes/transverse-displacement.md#2-why-removing-these-sectors-still-tests-every-channel), credited there to Magicalliuning, locates the lowest spin-two support within a factor two. [The companion PionGap paper](https://github.com/arivero/piongap/blob/8542ee5861fbd93ef459e1115fa2cf8234d89062/papers/energy-density-gap/pion-band.md) uses polynomial removal directly on the density, where a possible null contribution must be excluded. Here the curl suppresses the null and scalar sectors before the finite removal. Sections 1–3 require no assumption of a stable one-particle state.

## 1. Removing a finite list while retaining the charge

Work in one nontrivial relativistic vacuum phase. Assume the unique translation-invariant vacuum, nonempty positive-energy sector, forward spectrum, covariant tempered symmetric stress with positive matrix-valued spectral measures and conservation, and the common local word domain with adjoints, Schwartz continuity of the fixed word vectors and distributional spatial translation implementation of [the local charge argument, §§2–3](https://github.com/arivero/ym-gap/blob/6b9b8481c6478533457ccee090dbf7e259adcd47/notes/charge.md#2-a-local-generator-sees-the-full-threshold-within-a-factor-two). In particular the spatial integral of the full commutator of $T_{0i}$ with a compactly smeared word, tested on the vacuum, gives the constant action of $P_i$ up to the conventional sign. This identity is distributional in time, with the spatial cutoff one on the relevant causal ball.

For the full-space result take all compactly smeared words including the identity as $\mathcal A$, assume cyclicity and put $R=1$, $\mathcal K=\mathcal H$, $m_{\mathcal A}=\Delta$. A simultaneous projected version uses any translation- and Lorentz-stable linear family $\mathcal A$ of such words as in [the separated-pair theorem](https://github.com/arivero/piongap/blob/18541b68b8b3aa5bf2f6abf241fc9233e99a0625/papers/energy-density-gap/pion-pair.md#2-a-charge-bound-with-twice-the-word-length). Take $\mathcal K=\overline{\mathcal A\Omega}$, $R$ the projection onto the closed span of $A^\dagger C\Omega$, and $m_{\mathcal A}$ the finite lower positive energy edge on $\mathcal K$. Both closed spaces reduce the Poincaré action.

Use the curl in [the transverse displacement proof, §2](https://github.com/arivero/ym-gap/blob/6b9b8481c6478533457ccee090dbf7e259adcd47/notes/transverse-displacement.md#2-why-removing-these-sectors-still-tests-every-channel),
$$
 K_{ij}=\partial_i T_{0j}-\partial_j T_{0i},\qquad i\ne j.
$$
The projected vacuum tensor has the same positive shell decomposition by covariance, conservation and commutation of R with the group. In the notation of that proof the squared projected curl carries
$$
 \tfrac12 s|\mathbf p|^2(p_i^2+p_j^2)\,d\beta_{2,R}(s)\,d\Pi_s,
 \qquad s=E^2-|\mathbf p|^2>0,\qquad d\Pi_s=d^3\mathbf p/(2E).
$$
Indeed the transverse vector with entries $(-p_j,p_i)$ in the $i,j$ plane is orthogonal to the spatial momentum, eliminating both the scalar and null terms. Every positive spin-two shell is visible arbitrarily near rest. No local commutation property of a projected operator is assumed.

Suppose the projected positive spin-two mass support below M consists of only $\sqrt{s_1},\ldots,\sqrt{s_k}$, possibly an empty list. Set
$$
 K'_{ij}=\prod_{l=1}^k(1+\Box/s_l)K_{ij}.
$$
The differential polynomial preserves locality and multiplies the vacuum vector by $\prod_l(1-s/s_l)$ on shells. Hence $R K'_{ij}\Omega$ has no energy below M in the distributional sense. For $\psi\in E(\mathcal D)\mathcal K$ take a compact spectral patch $\mathcal D$ at positive energies with $\sup_{p\in\mathcal D}(p^0+|\mathbf p-\mathbf p_*|)\le D<M/2$. For any $A\in\mathcal A$, the matrix element of $A K'_{ij}(x)\Omega$ against $\psi$ has energy at least M. To see it, approximate $\psi$ in norm by $C_n\Omega$, move $A^\dagger$ to $C_n\Omega$, and test the forbidden frequencies on the right before taking the limit. The reversed order has transfer in $\mathcal D-\overline V_+$ by the two-translation argument. The **unprojected** commutator has thick causal support. The [frequency slab lemma](https://github.com/arivero/ym-gap/blob/6b9b8481c6478533457ccee090dbf7e259adcd47/notes/charge.md#1-the-support-calculation) after spatial modulation makes the commutator pairing vanish for $2D-M<w<M$ at every spatial momentum.

Integrate this commutator against $x_j$ in space. Before the differential polynomial, integration by parts gives the charge of $T_{0i}$, hence the constant $\pm\langle\psi,P_i A\Omega\rangle$. Every additional wave operator contributes zero because $\nabla^2 x_j=0$ and time derivatives annihilate that constant. First use compact time tests and a spatial cutoff equal to one on the causal ball. Then the cone cutoff extends the integrated identity by continuity to Schwartz time tests, with the extra linear factor costing one power of $1+|t|$ there. A Schwartz time test of integral one with Fourier support in $(-\epsilon,\epsilon)$ for $0<\epsilon<M-2D$, with spatial factor $x_j c(\mathbf x/L)$, $c$ Schwartz and one near zero, gives zero at every L. Passing to the limit proves $\langle\psi,P_i A\Omega\rangle=0$. Since $P_i\psi\in\mathcal K$, density gives $P_i\psi=0$ for all i. A countable cover by these patches allows only rest momentum in $0<E<M/2$. An arbitrarily small nonzero boost would move a positive rest energy to nonzero spatial momentum in that same interval, contradicting invariance of the spectrum on $\mathcal K$. Thus $m_{\mathcal A}\ge M/2$.

Consequently define
$$
 m_{\rm acc}=\inf\{M>0:\text{infinitely many distinct positive spin-two masses lie below }M\}.
$$
Then $\Delta\le m_{\rm acc}\le2\Delta$ for the full stress. This includes an accumulation at zero. In the pair version the lower bound is the full $\Delta$ and the upper bound $2m_{\mathcal A}$. Accumulation can consist of arbitrarily many discrete lines. This argument alone gives neither absolute continuity nor an interval of support. The result uses the continuum charge hypotheses, without applying a continuum polynomial to unmatched lattice fields.

## 2. A mass matrix from two local readings

In a reconstructed phase let $C(v),F(v)$ be the positive-time centred energy density and trace two-point functions at one spatial point, with the entire apex removed and Wick factors fixed as in [the spin filter, §§1–3, Eq. (4)](https://github.com/arivero/piongap/blob/18541b68b8b3aa5bf2f6abf241fc9233e99a0625/papers/energy-density-gap/spin-window.md#3-exact-extraction-from-the-density-and-trace-alone). Its scalar kernel J satisfies
$$
 J(v)=\frac1{12}\left[\frac35(D-4)(D-6)C(v)-F(v)\right]
 =\int_{s>0} K_s(v)\,d\rho_{12}(s),\qquad D=-v\partial_v ,
$$
$$
 K_s(v)=2\pi\int_{\sqrt s}^\infty e^{-vE}\sqrt{E^2-s}\,dE,\qquad
 d\rho_{12}(s)=s^2 d\beta_2(s)/2 .
$$
Thus the support on positive masses is precisely the one tested by the curl. In particular J is not a boosted local $T_{12}$ autocorrelation. Define $\mathcal D_v=\partial_v^2+3\partial_v/v$. Then $\mathcal D_v K_s=s K_s$, since
$$
 \int_{\sqrt s}^\infty e^{-vE}(E^2-s)^{3/2}dE
 =\frac3v\int_{\sqrt s}^\infty e^{-vE} E\sqrt{E^2-s}\,dE
$$
by integration by parts. The lower boundary term vanishes. Temperedness and heat padding justify any fixed number of derivatives at positive times.

Take a reference mass $\Lambda>0$ and a fixed nonnegative smooth unit-integral test $a$ compactly supported in $(0,\ell)$. For $t>0$ form the $(n+1)$-by-$(n+1)$ matrix
$$
 H_n(t)_{ij}=\int_0^\ell a(u)
 \left[(\mathcal D_v/\Lambda^2)^{i+j}J(v)\right]_{v=t+u}du
 =\int e^{-tE}(s/\Lambda^2)^{i+j}d\mu(s,E),
 \qquad 0\le i,j\le n,
$$
where
$$
 d\mu(s,E)=2\pi\,\widehat a(E)\,\mathbf1_{E\ge\sqrt s}
 \sqrt{E^2-s}\,dE\,d\rho_{12}(s),
 \qquad \widehat a(E)=\int a(u)e^{-uE}du>0.
$$
The radial operator acts **before** smearing, with the denominator $t+u$. The same test for every entry supplies a common strictly positive weight. No stress derivative need be measured. For Lebesgue measure $dv$ put
$$
 \mathcal D_v^*g=g''-\partial_v(3g/v),\quad
 D^*g=g+vg',\qquad
 g(v)=(\mathcal D_v^*/\Lambda^2)^{i+j}a(v-t).
$$
Integration by parts gives
$$
 H_n(t)_{ij}=\int_t^{t+\ell}
 \left[\tfrac1{20}C(v)(D^*-6)(D^*-4)g(v)
       -\tfrac1{12}F(v)g(v)\right]dv .
$$
All endpoint terms vanish. This uses only smooth weighted readings of two matched fields on the same interval. One first takes the ordered continuum limits at fixed physical times and fixed quadrature, then the quadrature limit. The derivatives of the known weights can be large. The formula supplies no conditioning guarantee. For a projected variant one needs the corresponding projected C and F. The full readings do not determine their projection onto a pion space.

## 3. Distinct masses without fitting the lower poles

Put $D_n(t)=\det H_n(t)$, keeping the differential operator D distinct from $D_n$. Expanding and symmetrizing the integrals gives
$$
 D_n(t)=\frac1{(n+1)!}\int e^{-t\sum_l E_l}
 \prod_{l<j}\left(\frac{s_l-s_j}{\Lambda^2}\right)^2\prod_{l=0}^n d\mu_l .
$$
It is positive by §1. For fixed $h>0$,
$$
 r_n(t)=-\frac1{(n+1)h}\log\frac{D_n(t+h)}{D_n(t)}
$$
decreases to the infimum of the **average** of $n+1$ distinct positive spin-two masses. Indeed the Laplace ratio converges to the exponential of the lower edge by positive-measure concentration. Distinct masses in support admit disjoint small neighbourhoods with nonzero Vandermonde and arbitrarily small boosts. Equal masses contribute zero, even with arbitrary multiplicity. For any $M<m_{\rm acc}$ only finitely many distinct masses are below M, so their share of an $(n+1)$-tuple tends to zero. For any $M>m_{\rm acc}$ every tuple size can be filled below M. Hence
$$
 \lim_{n\to\infty}\lim_{t\to\infty} r_n(t)=m_{\rm acc}.
$$

**A sharper reading of the same matrix.** Let $a_n$ be the infimum of the M for which at least $n+1$ distinct positive masses in support lie below M. This repeats the onset of a continuum whenever that onset prevents further discrete ordering. Then the smallest generalized eigenvalue gives
$$
 q_n(t)=\min_{c\ne0}\frac{c^*H_n(t+h)c}{c^*H_n(t)c}
 \ \uparrow\ e^{-ha_n}.
$$
For each fixed vector, the quotient is an average of $e^{-hE}$ with positive weight $e^{-tE}|\sum c_j(s/\Lambda^2)^j|^2d\mu$, hence increases in t by log convexity. There are at most n distinct positive masses strictly below $a_n$. A polynomial vanishing at them gives $q_n(t)\le e^{-ha_n}$. For the reverse limiting inequality choose $a_n<M'<M$. The moment matrix of $d\mu$ restricted to $E<M'$ has a strictly positive smallest eigenvalue $\gamma$, because no nonzero polynomial of degree at most n vanishes on the $n+1$ distinct mass neighbourhoods there. The lower energy contribution to the denominator for every unit vector is at least $\gamma e^{-tM'}$. The contribution from $E\ge M$ is at most $\|H_n(t_0)\|e^{-(t-t_0)M}$ for fixed $0<t_0<t$, uniformly in the vector. The ratio is thus at least $e^{-hM}(1-o(1))$. Let M decrease to $a_n$.

For example, a single isolated tensor mass followed by a continuum is enough for the two-by-two matrix to return the continuum onset in the late-time limit, even if the pole carries most of the norm. If $q_n(t)\le e^{-hM}$ along unbounded times at one fixed n, then $\Delta\ge M/2$ by §1 since $a_n\le m_{\rm acc}$. One finite-time reading gives an upper estimate of $a_n$, with no lower guarantee on the full gap. The limits in n and t have not been interchanged. No late-time lower estimate in Wilson theory is asserted.

## 4. Can a threshold be distinguished from another pole?

Here we add a prediction under stronger low-energy assumptions. Write $d_j(t)=D_{j-1}(t)$ for the determinant of size $j$, with $d_0=1$. Suppose the rest spin-two measure has no support below $M$ other than exactly $r$ distinct positive atoms at masses $m_1<\cdots<m_r<M$ below its first continuum. Assume a positive threshold $M$, no atom at threshold, and an absolutely continuous onset in the **mass** variable
$$
 d\rho_{12}=C_*(m-M)^\alpha(1+o(1))\,dm,\qquad
 C_*>0,\quad\alpha>-1
$$
on a right neighborhood of $M$. Require the finite-time polynomial moments used in the determinants to exist.

For fixed $k\ge1$ this gives
$$
 \boxed{\quad
 \lim_{t\to\infty}
 \frac{\Lambda^4 t^2}{4M^2}\frac{d_{r+k+1}(t)d_{r+k-1}(t)}{d_{r+k}(t)^2}
 = k(k+\alpha).\quad}
$$
This eliminates the spectral normalization, every subthreshold residue and all the subthreshold masses. The threshold itself is the late-time exponential rate of $d_{r+k}/d_{r+k-1}$. In contrast, the unscaled determinant quotient $d_{j+1}d_{j-1}/d_j^2$ at a size $1\le j\le r$ decays exponentially with rate $m_{j+1}-m_j$, setting $m_{r+1}=M$. Thus the first size at which a power replaces this exponential detects the end of the distinct poles under these assumptions.

To verify the formula, the scalar kernel contributes $A(m)t^{-3/2}e^{-mt}(1+O(t^{-1}))$, uniformly for masses on the compact region from the first support point through a fixed distance above $M$, with $A(m)>0$ continuous. This follows by scaling $t(E-m)$ in the shell integral. Here $A(m)=2\pi\sqrt{2m}\,\Gamma(3/2)\widehat a(m)$ already includes the common smearing. In the Vandermonde integral all $r$ subthreshold atoms must occur once each at leading order. A repeated atom gives zero and omitting any one costs a positive exponential. Write $x_i=t(m_i^{\rm cont}-M)$ for the remaining $k$ masses. Their pair differences in mass squared are $(x_i-x_j)[2M+(x_i+x_j)/t]/t$. It follows that
$$
 \frac{d_{r+k}}{d_r}
 \sim B_*^k e^{-kMt} t^{-k(\alpha+5/2)}
      \left(\frac{2M}{t\Lambda^2}\right)^{k(k-1)}
      \prod_{j=0}^{k-1} j!\,\Gamma(j+\alpha+1),
$$
where $B_*=C_* A(M)\prod_{i=1}^{r}[(M^2-m_i^2)/\Lambda^2]^2$. This includes $k=0$ with the empty product. The $1/k!$ integral of the squared Vandermonde against $x^\alpha e^{-x}dx$ equals the determinant of $\Gamma(i+j+\alpha+1)$ for $0\le i,j<k$. Factor $\Gamma(i+\alpha+1)$ out of row $i$ and take the Vandermonde of the remaining monic polynomials on consecutive integers. The local change of variables admits an integrable majorant by a polynomial times the gamma densities. Contributions away from threshold cost a fixed exponential, reserving a fixed positive time for integrability. The displayed quotient follows by cancellation.

For a pair of identical massive scalars the rest shear has two powers of relative momentum in the amplitude. Ordinary two-body phase space adds one further power in the squared-amplitude measure. If the threshold form factor is regular and nonzero and this channel controls the leading behavior of the entire first continuum, then $\alpha=5/2$. For a stable lightest scalar of mass $\Delta$, this additional hypothesis sets $M=2\Delta$ and gives $7/2$ at $k=1$ and $9$ at $k=2$. A threshold zero, another open channel or a threshold resonance can change these values. The charge argument alone fixes neither this exponent nor a pole count.

## 5. Conditional self-conjugate scalar comparison

Suppose separately a pure Yang–Mills phase has a stable self-conjugate scalar glueball of mass $m=\Delta>0$ with a specified interpolator and the corresponding Haag–Ruelle scattering space. Assume the same crossing, total-stress Ward normalization, first-sheet analyticity and Hardy control as in [the companion pion-band calculation](https://github.com/arivero/piongap/blob/8542ee5861fbd93ef459e1115fa2cf8234d89062/papers/energy-density-gap/pion-band.md). Then the exclusive angular calculation uses one species, $\mathcal C=1/(32\pi^2)$, from $1/2!$ times $1/(8\pi)$ times $1/(2\pi)$. Set $G=2\Delta$, $q=4\Delta^2$ and $Z=\pi\mathcal C/(7680q)$ with the conventional Fourier measure $d\Pi_s/(2\pi)^3$ of that calculation. The packet bounds apply in every mass band above $2\Delta$ with no charged-pair factor. A scalar pole in the trace by itself is absent from the transverse traceless projection. For known subthreshold poles of the spin-two form factor the Blaschke correction and its change of Z are required. A lower continuous cut requires independent information on the missing part of the boundary. The gap hypothesis alone supplies none of the particle, interpolation or analytic assumptions. The accumulation result above is independent of them.

## Methods and checks

The proof uses locality and spectral support in the tradition of [Jost and Lehmann](https://doi.org/10.1007/BF02856049), [Dyson](https://doi.org/10.1103/PhysRev.110.1460) and [Bros and Epstein](https://doi.org/10.1103/PhysRevD.65.085023), together with a cut-off charge, related to [Kastler, Robinson and Swieca](https://doi.org/10.1007/BF01773346). The first spatial moment of the curl retains the action of a translation on a positive-energy patch. The support calculation used here is included below.

Hankel pencils using time shifts are standard in spectroscopy, for example [Fischer et al., section 2.3](https://doi.org/10.1140/epja/s10050-020-00205-w). Here the polynomial variable is the mass squared. Consequently a single factor removes the entire momentum orbit. The determinant quotient is a classical recurrence coefficient, as in [Liu and Narayan, section 2.1](https://doi.org/10.1007/s10915-021-01586-w). The calculation above shows why the subthreshold pole factors drop out and the Laguerre coefficient survives in this time-dependent measure.

A check with no unknown cross sections is the normal-ordered free massive real scalar stress. Its charge is the translation generator, its mass gap is the scalar mass and the first stress continuum starts at twice that mass. The spin-two density in [Cappelli, Friedan and Latorre, Eq. (3.32)](https://andrea-cappelli.github.io/papers/papers_old/cfl.pdf) has threshold power $(d+1)/2$ in $d$ dimensions. Thus the upper factor two is attained in the general field-theory class. This example does not imply equality in pure Yang–Mills.

## Appendix. The frequency slab for a thick causal cone

The [earlier charge proof, §1](https://github.com/arivero/ym-gap/blob/6b9b8481c6478533457ccee090dbf7e259adcd47/notes/charge.md#1-the-support-calculation) uses the Fourier kernel $e^{-iwt+i\mathbf k\cdot\mathbf x}$. For transfer $(w,\mathbf k)=p-l$, $l\in\overline V_+$, the patch bound gives
$$
 w+|\mathbf k-\mathbf p_*|\le p^0+|\mathbf p-\mathbf p_*|\le D.
$$
The opposite ordering has $w\ge M$. Multiplying the commutator pairing by $e^{+i\mathbf p_*\cdot\mathbf x}$ evaluates its transform at $(w,\mathbf k+\mathbf p_*)$. Thus the modulated tempered distribution $u$ is supported in $|\mathbf x|\le |t|+R_0$ and $\widehat u=0$ for $w+|\mathbf k|>D$, $w<M$. We prove vanishing throughout $2D-M<w<M$ for $D<M$. This slab survives undoing the modulation.

Convolve in frequency with a smooth probability kernel supported in $|w|+|\mathbf k|<\epsilon$, whose multiplier $g$ and all fixed derivatives decay as $O(e^{-c|(t,\mathbf x)|^{2/3}})$. In each coordinate use the law of a sum of independent uniforms of half-widths $a j^{-3/2}$, $j\ge1$, with $a$ small. The sinc factors through $j\le(a|y|/2)^{2/3}$ have modulus at most $1/2$. For derivative order $l$ divide the factors into $l+1$ residue classes. One class retains this exponential decay undifferentiated, while the others have bounded derivatives by compact support. Fourier inversion gives smoothness.

Put $Q=t^2-|\mathbf x|^2$ and
$$
 V=\mathcal F[u g\cos(\sigma\sqrt Q)],\qquad
 (\partial_w^2-\Delta_{\mathbf k}-\partial_\sigma^2)V=0 .
$$
Insert a smooth cutoff equal to one near the cone and supported on a slightly thicker cone, with bounded derivatives. There $Q_-=O(1+|t|)$, so the entire cosine and its derivatives cost at most polynomial factors times $e^{C\sqrt{1+|t|}}$ for bounded $\sigma$. Thus $V$ is smooth. Both $V,V_\sigma$ vanish on $\sigma=0$ where $w+|\mathbf k|>D+\epsilon$, $w<M-\epsilon$. Extend by zero locally across this plane in either direction. Both traces vanish, so no boundary term appears. [Holmgren–John uniqueness, Theorem 1.6](https://arxiv.org/pdf/2307.02155#page=6) on this noncharacteristic plane gives open neighborhoods of zeros.

Zeros around a compact timelike segment fill its open diamond. In the auxiliary wave rest frame a zero cylinder surrounds the segment. Each degree-$l$ spherical harmonic coefficient in the $n$ auxiliary spatial dimensions satisfies
$$
 f_{rr}-f_{ww}=-(n-1)f_r/r+l(l+n-2)f/r^2 .
$$
Starting inside the cylinder at positive radius, integrate $|f_r|^2+|f_w|^2+|f|^2$ over the segment's time interval shrinking at unit speed from both ends as radius increases. Integration by parts gives nonpositive endpoint flux by $2|f_r f_w|\le |f_r|^2+|f_w|^2$. The remaining derivative is bounded above by a constant times the integral since $r$ stays away from zero. Grönwall and harmonic completeness give the claim.

Fix $D<D'<M'<M$ and take $\epsilon$ below both margins. For any $\mathbf k$ join $(D'-P,P\mathbf e,0)$ to $(M',\mathbf k,0)$ with $\mathbf e$ along $\mathbf k$, arbitrary at zero. For large $P$ this timelike segment lies in the zero region by collinearity. Its diamond contains any prescribed $(w,\mathbf k,\sigma)$ with $D'<w<M'$ and $|\sigma|<M'-w$ for sufficiently large $P$, since
$$
 (w-D'+P)^2-(P-|\mathbf k|)^2-\sigma^2
 =2P(w-D'+|\mathbf k|)+O(1)>0 .
$$
At any $W\in(D',M')$ the Cauchy data therefore vanish for all momenta and $|\sigma|<M'-W$. Finite propagation in wave time $w$ gives zero at $\sigma=0$ throughout $2W-M'<w<M'$. Restrict there before removing the smoothing in distributions. Take $W,D'$ down to $D$ and $M'$ up to $M$.

**Attribution.** [The source record](https://github.com/arivero/ym-gap/blob/6b9b8481c6478533457ccee090dbf7e259adcd47/notes/transverse-displacement.md#2-why-removing-these-sectors-still-tests-every-channel) credits [Magicalliuning, *Transverse translation charges and a pure spin-two threshold test*, §§1–3, (1), (3), (4)](https://gist.github.com/Magicalliuning/ca0892771c57d149035c48c5167474ea/58ff2bd54cecaa453f4b1b3284426c4f7b4f6264) for the stress shell decomposition, momentum-density curl and $\Delta\le M_2\le2\Delta$ for the lowest timelike spin-two mass edge. Finite mass removal is a further step.
