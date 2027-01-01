# How much positive energy can a local charge miss?

**Independent reduction check.** Fix the pure fundamental $SU(3)$ history of the
[measurement prescription](matching.md)
and one character of its reconstructed hierarchy, after mesh refinement and
volume selection. All statements below concern this one vacuum representation.
There is no assumption on a diffusion or sampling algorithm.

**Result.** The factor of two in [PionGap, Theorem 1 and Lemma 2][draft]
survives the check. In fact the support lemma gives an explicit **whole
energy interval at every spatial momentum**. A momentum shift then proves
the threshold comparison without boost invariance of the physical
spectrum. The lower endpoint of the
interval is optimal under the support hypotheses. This is a deduction
from the stated continuum inputs and a review of their use. No new
formal verification is claimed.

**Related proofs.** The factor-two conclusion also appears in [Nazeeh Abdul-Hadi's Ward-gap theorem](https://github.com/nazeeh111/open-physics/blob/6dcffbb310ad82a72aef36ae135c68f73c27f183/problems/yang-mills-existence-mass-gap/paper/ward-gap.tex#L98-L148) with Euclidean slab and local Ward inputs and in [SYLforge's real-time argument](https://github.com/SYLforge/yang-mills-spectral-tests/blob/c8d253c50ec435d39ae248b7811e2e97c5b37b20/papers/energy-density.tex#L11-L31) for a compactly smeared density. These commits and the PionGap derivation are dated 12 December. For unequal masses of adjacent spectral cuts, compare [Ragin's support proposition](https://github.com/antonragin-icl/pc141-spin-two/blob/1d1285dbe30526b6bee93f6912ed563a596f30e1/PC141_Spin_Two_v2.tex#L453-L551) with our [curved-boundary argument](crossed-threshold.md#1-the-curved-boundary-survives-compact-smearing). The relevant threshold tests the sum of the two invariant masses, distinct from the invariant mass of the momentum transfer.

## 1. The support calculation

Use $d\ge1$ spatial coordinates and Fourier kernel
$e^{-iwt+i\mathbf k\cdot\mathbf x}$. Suppose $u$ is tempered,
$\operatorname{supp}u\subset\{|\mathbf x|\le |t|+R_0\}$ for some finite
$R_0\ge0$, and $0\le D<M$. Then

$$
\widehat u=0\quad\text{for }D-|\mathbf k|<w<M
\quad\Longrightarrow\quad
\widehat u=0\quad\text{for }2D-M<w<M.                       \tag{1}
$$

In particular $M>2D$ gives a neighbourhood of zero. The statement only
concerns exact vanishing of distributions. It supplies no stability
estimate for small nonzero Fourier data.

### Smooth the frequency data

Convolve with a nonnegative smooth probability density supported in
$|w|+|\mathbf k|<\epsilon$. Choose its multiplier $g_\epsilon$ so that
each fixed derivative decays as $O(\exp(-c|x|^{2/3}))$, where $c>0$ may
depend on the derivative and $\epsilon$. Here $x=(t,\mathbf x)$. For
existence take the law of the sum of independent uniforms of half-widths
$C j^{-3/2}$ in one coordinate. Absolute summability gives compact
support. In its product of sinc factors, all indices with
$j\le (C|y|/2)^{2/3}$ contribute at most $1/2$ in modulus. For derivative
order $l$, partition the indices into $l+1$ residue classes. Each
subproduct has the same decay and bounded derivatives of every order
by compact support. The product rule leaves a whole undifferentiated
class. Fourier inversion gives a smooth density. Tensor and rescale in
the finitely many coordinates, with multiplier normalized to one at zero.

Put $q=t^2-|\mathbf x|^2$. Introduce
$V=\mathcal F[u g_\epsilon\cos(s\sqrt q)]$ by testing against the Fourier
kernel with a smooth cutoff equal to one around the support of $u$.
For example choose the cutoff as a function of
$\sqrt{1+|\mathbf x|^2}-\sqrt{1+t^2}$, one below $R_0+2$ and zero above
$R_0+3$. Throughout its support $q_-\le C_{R_0}(1+|t|)$.
The cosine is entire in $q$, so for bounded $s$ each fixed derivative
costs at most a polynomial times $\exp(C\sqrt{1+|t|})$, using the series
near zero and ordinary differentiation for $|q|\ge1$. The decay exponent
$2/3>1/2$ makes every required test Schwartz, locally uniformly in the
parameters. This justifies smoothness and differentiation even for
distributions supported on the boundary of the thick cone.

The multipliers for $\partial_w^2-\Delta_{\mathbf k}$ and for
$\partial_s^2$ both give $-q$. Thus

$$
(\partial_w^2-\Delta_{\mathbf k}-\partial_s^2)V=0,\qquad
(V,V_s)|_{s=0}=(\widehat u_\epsilon,0).
$$

For $D_1>D$ and $M_1<M$, both data vanish on
$w+|\mathbf k|>D_1,\ w<M_1$ if
$\epsilon<\min(D_1-D,M-M_1)$. The plane $s=0$ has normal with
principal symbol of modulus one. Extend by zero on either side locally.
The zero traces remove both possible distributional boundary terms.
[Holmgren–John uniqueness, Laurent and Léautaud, Theorem 1.6][hj]
for this analytic constant-coefficient operator gives an open zero set
around every point of the indicated part of the plane. No uniform
thickness of this first open set is needed.

### From segments to a ball

A smooth solution zero around a compact timelike straight segment
vanishes inside the open diamond with those endpoints. To check this,
use a Lorentz transformation **of the auxiliary wave equation** to put
the segment at the spatial origin during $[a,b]$. Compactness gives a
cylinder of zeros. The spherical harmonic coefficients $F$ of degree
$l$ in $n=d+1$ spatial dimensions satisfy

$$
F_{rr}-F_{ww}=-(n-1)F_r/r+l(l+n-2)F/r^2 .
$$

Choose $r_0>0$ inside the cylinder. Integrate
$|F_r|^2+|F_w|^2+|F|^2$ over
$[a+r-r_0,b-r+r_0]$ starting at $r=r_0$.
The moving endpoints give nonpositive flux by
$2|F_r F_w|\le |F_r|^2+|F_w|^2$. The remaining derivative is at most
a finite constant times the integral, since $r\ge r_0$. Initial energy
zero implies zero on this triangle, coefficient by coefficient.
Completeness and the original cylinder give the diamond. In particular
this conclusion is independent of the cylinder radius. There is no
appeal to uniqueness across a characteristic cone.

Now fix $(w_{\ast},\mathbf k_{\ast})$ in the claimed slab. For
$|\mathbf k_{\ast}|\ge M-D$ the initial hypothesis already applies.
Otherwise choose $D_2>D$ close enough to $D$ and $M_2<M$ close enough
to $M$ that

$$
|\mathbf k_{\ast}|<M_2-D_2,\qquad 2D_2-M_2<w_{\ast}<M_2.
$$

Choose $D<D_1<D_2$ and $M_2<M_1<M$. Take $W>D_2$ sufficiently near
$D_2$ that $|w_{\ast}-W|<\rho<M_2-W$ for some $\rho$. For a unit spatial
vector $\mathbf e$ and large $P$ join the two points
$(D_2-P,\pm P\mathbf e,0)$ to the **shifted** endpoint
$(M_2,\mathbf k_{\ast},0)$. Both segments are timelike by
$P+|\mathbf k_{\ast}|<P+M_2-D_2$. At fraction $t$ along either segment
the reverse triangle inequality gives

$$
w+|\mathbf k|\ge (1-t)D_2+t(M_2-|\mathbf k_{\ast}|)>D_1 .
$$

Thus both diamonds consist of zeros. At wave time $W$ their union
contains the closed ball of radius $\rho$ about $(\mathbf k_{\ast},0)$.
Indeed it is inside the past of the common endpoint. Choose the earlier
endpoint whose sign gives $\pm\mathbf e\cdot\mathbf k\ge0$ at the
point in question. Its spatial distance is at most
$\sqrt{P^2+(|\mathbf k_{\ast}|+\rho)^2}<P+W-D_2$ for all large enough $P$.
Consequently $V$ and $V_w$ have zero Cauchy data throughout that ball.
Finite speed in $w$ in either direction gives zero for

$$
|w-W|+| (\mathbf k-\mathbf k_{\ast},s)|<\rho .
$$

All parameters of this last neighbourhood are independent of sufficiently
small $\epsilon$. Restrict the smooth solutions to $s=0$ first, then use
convergence of the approximate identity in distributions. This proves (1).

**Endpoint test.** Put $m=M-D$ and multiply the Klein–Gordon solution
with initial displacement zero and initial velocity $\delta_{\mathbf0}$
by $e^{iDt}$. It is tempered with support in the ordinary light cone
by finite propagation, also obtained by smoothing the initial delta
and taking its distributional limit. Its spatial transform is
$e^{iDt}\sin(t\sqrt{m^2+|\mathbf k|^2})/\sqrt{m^2+|\mathbf k|^2}$.
The two sheets $w=D\pm\sqrt{m^2+|\mathbf k|^2}$ avoid the initial
strip and touch the two claimed edges at $\mathbf k=0$. At $M=2D>0$
the lower one runs through the origin. This tests the support lemma
alone and makes no assertion about a Wilson trial state.

## 2. A local generator sees the full threshold within a factor two

Let $U(x)=e^{iHt-i\mathbf P\cdot\mathbf x}$ have joint spectral measure
$E$ in the closed forward cone, and let the zero-energy space be
$\mathbb C\Omega$. Use an invariant common field domain with adjoints,
tempered word vectors, translation covariance and dense compactly
smeared vacuum words. Let $B=T_{00}-\langle T_{00}\rangle$ be Hermitian
and local relative to these words. For a compactly smeared product $A$
and real compact smooth time test $f$ of integral one, assume that with
a spatial cutoff $c$ equal to one on a sufficiently large causal ball,

$$
i[B(f\otimes c),A]\Omega
   =\left.\partial_t U(t)A\Omega\right|_{t=0}=iHA\Omega.      \tag{2}
$$

Verification for the chosen history follows in §3.

Write $b(\varphi)=B(\varphi)\Omega$ and
$\widetilde\varphi(p)=\int e^{ip\cdot x}\varphi(x)\thinspace dx$ with Minkowski
pairing. The positive measure $\mu$ of the centred field satisfies
$\|b(\varphi)\|^2=\int |\widetilde\varphi|^2 d\mu$.
Indeed choose a Schwartz $g$ with everywhere positive Gaussian transform.
For compactly supported smooth $\widetilde\varphi$ use translation
covariance and convolution to obtain
$b(\varphi)=(\widetilde\varphi/\widetilde g)(H,\mathbf P)b(g)$.
Hence $d\mu=|\widetilde g|^{-2}\thinspace d\langle b(g),E b(g)\rangle$.
Scaling a smooth Fourier cutoff equal to one on the unit ball gives
polynomial growth of its ball masses by Schwartz continuity of $b$.
Density now extends the norm identity. Centring removes the atom at
zero. Thus $\Delta=\inf\sigma(H|_ {\Omega^\perp})\le M_{00}$,
where $M_{00}=\inf_{\operatorname{supp}\mu}p^0$.

Take $0<M<M_{00}$. In the region $0<p^0<M/2$ cover by countably many
compact patches $K$ so small that for some $\mathbf p_{\ast}$ and $D$
depending on the patch,

$$
\sup_{p\in K}\big(p^0+|\mathbf p-\mathbf p_{\ast}|\big)\le D<M/2 .
$$

For $\psi\in E(K)\mathcal H$, set
$u(x)=\langle\psi,[B(x),A]\Omega\rangle$. Locality gives the thick
cone with any $R_0$ larger than the maximum of
$|z^0|+|\mathbf z|$ on all the supports in $A$. Check the two terms
before subtraction.

* $A B(x)\Omega$ has Fourier support in $w\ge M$. A forbidden test
  gives the zero vector before $A$ acts.
* For $B(x)A(y)\Omega$ with the whole word translated by $y$, test
  against $\psi$ and write $k,l$ for the two Fourier variables.
  Simultaneous translation forces $k+l\in K$. Translation of the suffix
  forces $l\in\overline V_+$, as seen by first smearing $B$ and moving
  its adjoint onto a domain bra. The latter support restriction holds
  for every bra by density on smeared vectors. Thus the $x$ support in
  momentum lies in the closed set $K-\overline V_+$. Testing $x$ off
  that set gives zero as a distribution in $y$, hence also at $y=0$
  by smoothness of translated word tests. No field acts on $\psi$.
  For $k=p-l$ one has $k^0+|\mathbf k-\mathbf p_{\ast}|\le D$.

Apply (1) to $e^{i\mathbf p_{\ast}\cdot\mathbf x}u$. The spatial modulation
moves the tip to zero. Since the conclusion covers **all** spatial
momenta, undoing the modulation still gives $\widehat u=0$ throughout
$2D-M<w<M$. This is where the larger zero set pays off.

To use (2), define the spatial integral $I$ as a tempered distribution
by $I(f)=u(f(t)\chi(t,\mathbf x))$ with the smooth cone cutoff of §1.
For compact time tests choose a fixed spatial cutoff equal to one
around the entire relevant part of the cone. Equation (2) gives
$I(f)=\langle\psi,HA\Omega\rangle\int f$, first for real tests of
integral one, then for every compact test by linearity and finally for
Schwartz tests by continuity. Now choose a Schwartz $f$ of integral one
whose Fourier support lies in a small symmetric interval around zero
inside the slab. For any spatial Schwartz $g$ with $g(0)=1$,
$u(f(t)g(\mathbf x/L))=0$ for every $L>0$. Insert $\chi$ without
changing the pairing. On its support $|\mathbf x|\le |t|+C$, so all
Schwartz tails are uniformly controlled by the time test for $L\ge1$.
Local derivative convergence therefore gives $I(f)=0$ as $L\to\infty$.
This avoids applying the finite-cutoff charge identity to a time test
of infinite support.

Since $K$ is compact, $H\psi$ exists. It is orthogonal to the dense
set of $A\Omega$, hence zero. Each patch has zero projection, proving
$\Delta\ge M/2$. Let $M$ approach $M_{00}$. If $M_{00}=0$ the first
inequality suffices. If $\mu=0$ the argument would exclude every positive
energy and leave only the vacuum. Thus in a nontrivial phase

$$
\boxed{\Delta\le M_{00}\le 2\Delta}.
$$

**Check on the original boost argument.** With the weaker origin-only
lemma one may instead take $\mathbf p_{\ast}=0$ and use Lorentz invariance
of the joint spectrum. A positive energy below $M/2$ has a nonzero
projection in a compact subinterval there, with momentum bounded by
the cone. This gives a joint support point. A timelike point boosts to
rest, a null one to arbitrarily small positive energy by a finite rapidity.
Either image has $p^0+|\mathbf p|<M/2$ and thus a compact neighbourhood
with nonzero projection in that region, a contradiction. This uses
invariance of the joint spectrum, with no invariance assumption on the
individual component's two-point measure.

## 3. Checking the continuum inputs

Use the [same hierarchy and phase data][existence] throughout.

1. [W0–W3][wightman] supply a positive Hilbert representation, the
   forward cone, vacuum uniqueness for translations, covariance and
   locality. The cone makes a zero-energy vector translation invariant.
   The spatial momentum signs from the Euclidean characteristic function
   in W0 are converted by $\mathbf p\mapsto-\mathbf p$, preserving the
   cone. Poincaré covariance of translations gives the joint spectrum
   invariance used in the original proof. [PhaseSource][phase] fixes
   labels under pure translations and the adjoint of the stress.
2. [The word domain][domain] is the span of vacuum words. For fixed
   labels the squared norm of any product vector equals a vacuum moment
   of the reversed adjoint word times the word. By `PhaseSource.tensor`
   and its continuous Schwartz distribution `surface` this is continuous
   in the tests. Multilinearity, or a telescoping difference of products,
   gives joint vector continuity. Thus compact tests suffice by density.
   Translated tests vary smoothly with polynomially bounded Schwartz
   seminorms, giving the smoothness and temperedness used in §2.
3. [Reconstructed.covers and injective][labels] matter here.
   Every label has a grade representative and the map on each grade
   is injective. For [ContinuedStress.implements][implements] choose
   the constant identity Lorentz path, zero matrix derivative and unit
   time vector. The path of lifted labels is then constant by injectivity,
   so its derivative vanishes. The only charge test is $cf$ in the
   time component and the only field derivative test is $-\partial_t m$,
   the derivative of the translated test $m(\cdot-te_0)$. Take the
   compact union $X$ of all word supports and a ball radius greater than
   $\max_{t\in\operatorname{supp} f}|t|+\max_{z\in X}(|z^0|+|\mathbf z|)$.
   This meets the clearance condition for every letter simultaneously.
   The commutator is a derivation on the common domain and the product
   derivative on the vacuum exists by item 2. Subtracting a scalar
   from the stress changes no commutator. This proves (2). The actual
   [proof of the identity][award] uses the commutator at fixed cutoff
   and [applies in every phase][install]. Compare [Proposition 46.4,
   (46.14), pp. 396–399][prop].
4. In the [time-last convention][implements],
   $T^M_{00}=-(-i)^2\Phi_{T^E_{44}}=+\Phi_{T^E_{44}}$.
   To see the point correlation explicitly, take the two-point tube at
   heights $(0,t)$ with $t>0$. Its real-variable boundary is the
   Wightman distribution by [PhaseSource.boundary and tensor][phase].
   For the centred pair, Fourier transform in both real spacetime
   positions and call the second energy $E$. At height $t$ the transform
   solves $\partial_t F_t=-E F_t$ by holomorphy in the second time.
   This holds distributionally by the slice bound, using
   interior Cauchy estimates on compact height intervals. Test locally
   in frequency, multiply by $e^{tE}$ there and use the boundary at
   zero. Thus the total momentum remains zero and the relative
   two-point measure is multiplied by $e^{-tE}$.
   This also identifies the constant one-point term by the same
   argument at zero frequency. Cone support and polynomial growth give
   an absolutely convergent continuous function at positive depth, so
   evaluation at zero spatial separation agrees with the Euclidean
   value. In particular
   $C(t)=\int e^{-t p^0}\thinspace d\mu(p)$ includes every spatial momentum.
   After any positive time tilt this is a finite measure with unchanged
   support. Upper bounding by its full mass and lower bounding by its
   mass within $\epsilon$ of the bottom yield
   $-\lim_{t\to\infty}\log C(t)/t=M_{00}$.
5. Nontriviality can also be checked. The selected character's
   [centred trace two-point asymptotic][trace] has strictly positive
   scaled limit. By centring and the unit law its label is independent
   of the unit. This is a fact about the common label space. In any
   one-dimensional phase, translations fix every vector and every
   translated field test gives the same scalar operator. A translation
   invariant distribution is a constant multiple of integration, so
   some nonzero linear combination of these two labels would act as
   zero for all tests. This contradicts `PhaseSource.faithful`.

**Remaining step.** Neither (1) nor (2) excludes arbitrarily small
positive energy in $\mu$. Even the [internal low-energy and heat
estimates][low] for the specified smeared words permit, at the level
of those inequalities, the measure $\mathbf1_{(0,1)} E\thinspace dE$. Its mass
below $u\le1$ is $u^2/2$ and its Laplace transform is at most $t^{-2}$.
The [Wilson target](resolvent.md)
still needs to eliminate an open band for the matched time difference
on the ordered tails. If that argument gives $M_{00}\ge\gamma$, §2
transfers exactly $\gamma/2$ as a guaranteed lower bound.

[draft]: https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/papers/energy-density-gap/paper.md#2-a-causal-support-lemma
[hj]: https://www.ljll.fr/~laurent/papiers/UC-waves-CIRM-course.pdf#page=6
[existence]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/Existence.lean#L18-L46
[wightman]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/Wightman.lean#L213-L278
[domain]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/Wightman.lean#L62-L114
[phase]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/VacuumReconstruction.lean#L89-L149
[labels]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/CorrelationHierarchy.lean#L117-L134
[implements]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/VacuumReconstruction.lean#L35-L87
[award]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/WilsonProof/PhaseAwards.lean#L27-L70
[install]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/WilsonProof/NativeSupport/IssuedBridge/ContinuumVacua.lean#L12-L25
[prop]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=396
[trace]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/CorrelationHierarchy.lean#L177-L197
[low]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/EveryPhase/Extension.lean#L44-L60
