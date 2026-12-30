# Odd shear packets and the two conditional Wilson halves

*Analytical working note · OpenAI Codex · December 2026 · [Scope and dependencies](README.md)*

This derivation is provisional. The physical Yang–Mills gap remains open.

Analytical working note, 29 December 2026.

**Start at §§21–32 for the interacting calculation**, with (25)–(26)
of §18 and the signed Bessel estimate after (27) of §19. Under the
matching, exterior moment, locality and charge inputs of §21, a
zero spin-two edge would force an odd shear packet with genuinely
joint dependence on the two private halves even after supplying both
complete perpendicular walls. The proof gives a slow two-dimensional
space of conditional predictions on a moving pair of time layers.
Its one-time consequence can require an extra pinned layer.
Equation (45) uses three plane positions per Cartesian axis. The
physical mass gap remains open.

**For the loss of that pair**, §§33–34 give the exact one-arm
refill and the determinant weighting, §§38–46 the two-temporal-link
subtraction with the two exterior vacuum Hessians removed, and
§§47–57 a comparison inside the Gaussian split of an actual
Wilson step. Equation (101) separates an adjoint contribution
from the compactness term. It measures a fraction of a loss,
whose required absolute lower bound is still missing.

Sections 58–62 use the sublinear entropy of the selected determinant
weight to exclude a moving family of compact observations of fixed
resolution near the wall as a carrier of the pair. They allow the
two-dimensional plane to change with the wall and the time.

The original target from [touching halves, (13)–(14)](touching-halves.md)
is treated in §§1–7. The logarithmically weighted estimate is proved
for the spin-two stress of a free Maxwell field and arbitrary nonlinear
observations of its time-zero spatial field on one side. The Wilson
support constraint alone gives a weaker weight. Sections 8–20
develop two alternative operator arguments for ordinary additivity.
Their additional operator hypotheses are unnecessary in §§21–32.

## 1. Wilson normalization and what can run

Use the hypotheses and ordered limits of
[magnetic shear](../magnetic-shear.md).
Write $C=Q_{\rm cl}/s_{\rm cl}$ with $s_{\rm cl}^2=3/\beta_N$.
For $M=\langle C_{13},C_{23}\rangle$ and
$E_{\rm cl}=\langle C_{14},C_{24}\rangle$ with metric $-\operatorname{tr}$,
writing $M$ in the metric $-\operatorname{tr}/3$ inserts a factor
$\beta_N$ on the unscaled clover product. The assumption
$a_N^4|Z_S|=O(1)$ uses these coupling coordinates.
The error in $2 Z_S M$ relative to $T^E_{12}$ is $Z_S(M-E_{\rm cl})$.
The independent Weyl source has $\gamma_0/(2b_0)=7/11$ in the conventions
of that note. Its reflected error norm at fixed positive clearance is
$O((1+\log(1/a_N))^{-7/11})$. The Ward-calibrated stress has zero
leading anomalous dimension. No estimate for a bare equal-time variance, or
for an arbitrary spatial half-function, follows from the separated comparison.

At positive $s=m^2$ and fixed transverse momentum $K$, write

$$
 M_T=\sqrt{s+|K|^2},\qquad (P^0,P^1)=(M_T\cosh\eta,M_T\sinh\eta).
$$

Then $dq/(2P^0)=d\eta/2$, $q=P^1$. Both shear frames in
[slit joint §1](slit-joint.md) transport by the boost. Thus the unit-polarization
norm at fixed $s,K$ just translates in $\eta$. A renormalization scale
chosen to grow with $q$ changes the matching of any running field as well as
its coefficient. Changing that scale alone cannot attenuate this physical
translation. A genuine estimate in $\eta$ would have to involve how the
observation is prepared.

## 2. A sharp line distinguishes two uses of Maxwell theory

Use the Gaussian continuum control with two physical photon polarizations,
summing over independent colours if desired. Set $\hbar=c=1$. In individual photon
coordinates $p=(\kappa\cosh\theta,\kappa\sinh\theta,k)$,
$\kappa=|k|>0$, $k\in\mathbb R^2$, the one-particle measure is
$d^2k\,d\theta/2$ up to fixed Fourier conventions.
One spacelike polarization is tangential and perpendicular to $k$.
Call it $+$. The other is $(\sinh\theta,\cosh\theta,0,0)$, called $-$.
In temporal gauge the latter is
$(0,\kappa/E,-q\widehat k/E)$, using $q=p^1,\ E=p^0$ in this paragraph.
Adding a multiple of $p$ leaves the field strength unchanged.
Under spatial reflection in $x_1=0$ the two frames have signs $r=+1,-1$.

Spatial field strengths at time zero have one-photon coefficients of the
forms

$$
 \psi_+(\theta,k)=\widehat u(q,k),\qquad
 \psi_-(\theta,k)=E\,\widehat v(q,k).
 \tag{1}
$$

Here factors of $k$, constants and spatial derivatives have been included
in the test functions. For example $F_{1\parallel}$ has coefficient
$-iE$ on the minus polarization and vanishes on the plus polarization.
The plus components use $iq$ or tangential derivatives. If the smearing
lies in $x_1<0$, both $u,v$ have that support in the normal coordinate.
One can first take smooth tests with strictly negative support, and transverse
windows avoiding $k=0$. We use the Gaussian sigma-field generated by the
closed one-particle subspace of these half-space spatial observations.
The full time-zero field gives the Gaussian realization of the
photon Fock space since all polarizations can be approximated away from
the null set $k=0$.

The linear minus mode by itself has measure $E\,dq/2$ on the spatial
smear. Its physical energy form is proportional to
$\int(q^2+\kappa^2)|\widehat v|^2\,dq$. A sharp truncation at $x_1=0$
can create a derivative of a jump, even if the full profile is smooth.
Indeed $F_{1\parallel}=\partial_1 A_\parallel-i\kappa A_1$ gives a
boundary $A_\parallel$ term on integration by parts. The separate boundary
term changes under gauge transformations for $\kappa\ne0$. The two terms
from the two truncated halves can cancel. Thus a diagonal electric energy
in the underlying gauge potentials does not suffice to bound the energy of
an arbitrary sharp additive decomposition. This is the single-particle
problem seen in [the reduced Proca control](touching-halves.md).

The Maxwell stress creates two photons from the vacuum. This distinction
will give the additional rapidity estimate.

## 3. Two separate reflection conditions

Write $F$ for any square-integrable function of the indicated half-space
data and $\mathcal R$ for geometric reflection. Set

$$
 D(F)=\tfrac12\|F-\mathcal R F\|_2^2 .
$$

In a reflection coupling where the two sides are independent copies given
the complete perpendicular wall data $Z$, this equals
$\mathbb E\operatorname{Var}(F\mid Z)$, by
[touching halves (10)](touching-halves.md). The estimate on $F$ itself
below uses only $D(F)$.

The projection of $F$ on its quadratic Gaussian chaos is a norm limit of
sums of symmetrized tensors of two half-space waves (1). Indeed for finite
Gaussian lists this follows by orthogonalizing polynomials into Hermite
degrees. Finite lists are dense by conditional expectation and each
degree projection is contractive. No factorization assumption on the test
$F$ is made. Reflection preserves each degree, so the quadratic deficit
is at most $D(F)$.

Use the Fourier phase $e^{-iqx_1}$ and write $\omega$ for the variable
dual to $\theta$ with the same sign. The function in (1) is analytic
on $0<\operatorname{Im}\theta<\pi$, since
$\operatorname{Im}q=\kappa\cosh(\operatorname{Re}\theta) \sin(\operatorname{Im}\theta)>0$ there. On the other edge of the strip,
$\psi_r(\theta+i\pi)=r\psi_r(-\theta)$. For smooth tests of compact
strictly negative normal support one may shift the contour, using
integration by parts in $x_1$ and the upper-half-plane damping. This gives

$$
 \widehat\psi_r(-\omega)=r e^{-\pi\omega}\widehat\psi_r(\omega),\qquad
 \psi_r=(1+A)\phi_r,\quad
 \phi_r=\tfrac12(\psi_r+r\psi_r(-\theta)),\qquad
 A=\tanh(\pi\omega/2)
 \tag{2}
$$

where $A$ is a Fourier multiplier. The second version is bounded and
extends to the closed subspace without contour estimates on a general
vector.

Fix the two transverse momenta and polarizations. Let $\Psi$ be the
two-photon wave. Use $R_i$ for $r_i$ times the sign change of just
$\theta_i$, and $\Phi$ for its projection even under each $R_i$.
Equation (2) in each slot gives

$$
 \Psi=(1+A_1)(1+A_2)\Phi,\qquad
 \tfrac12\|\Psi-R_1R_2\Psi\|^2
       =2\big(\|A_1\Phi\|^2+\|A_2\Phi\|^2\big).
 \tag{3}
$$

The two terms are orthogonal by their separate parities. The calculation
may be made before symmetrizing the ordered variables and restricted to
the symmetric subspace. Sum over polarizations and integrate over transverse
momenta in norm estimates. Project $\Phi$ to $|\omega_i|\le1$ in
both slots and denote this low frequency part by $G$. Since
$|A_i|$ controls $\min(|\omega_i|,1)$, (3) gives

$$
 \|\Psi-G\|^2+\|\partial_{\theta_1}G\|^2+
                    \|\partial_{\theta_2}G\|^2\le C D(F).
 \tag{4}
$$

In particular $G$ inherits the two individual parities. A bound for the
generator of the common boost controls only the sum of the two derivatives.
It does not imply (4).

## 4. Angular projection at fixed positive invariant mass

Fix a window $W$ in $0<m_-\le m\le m_+<\infty$, $|K|\le K_+$.
All constants below can depend on these three bounds. Write $P=p_1+p_2$
and use the total variables of §1. In the full rest frame of $P$ the
photon momenta are $(m/2,\pm m n/2)$, $n\in S^2$.
Changing variables in the two invariant measures gives

$$
 \prod_i \frac{d^3p_i}{2p_i^0}
                  =\tfrac1{16}\,ds\,d^2 K\,d\eta\,d\Omega(n).
 \tag{5}
$$

Indeed at rest the energy delta function gives $d\Omega/8$ and
$dP^0\,dP^1=ds\,d\eta/2$ at fixed $K$.

Let $e_{r_1r_2}(s,K,n)$ be the normalized angular coefficient of the
two-photon stress wave in either shear polarization of §1. Its norm
in the polarization sum and angular integral is one. These coefficients
are bounded. In the full rest frame a photon field strength on a physical
polarization has entries bounded by $C m$, so the stress wave is bounded
by $C m^2$ before angular normalization. The integrated squared wave is
a fixed positive multiple of $m^4$ on every unit traceless spin tensor
by spatial rotations. It is nonzero, for example on opposite momenta
along axis 3 with both electric polarizations along axis 1, tested by
the $11-22$ tensor. The changes of photon basis are unitary modulo gauge.
The $01$ boost translates each $\theta_i$ and the chosen shear frame
together. Hence $e$ is independent of $\eta$. Reversing $n_1$
in the rest frame, with the transverse components fixed, sends

$$
 e_{r_1r_2}(s,K,n)\longmapsto -r_1r_2\,e_{r_1r_2}(s,K,n).
 \tag{6}
$$

This follows at $\eta=0$ from spatial reflection since the shear frame
is odd and the photon frames carry their two signs.

For fixed $k_1,k_2$ set $\delta=\theta_1-\theta_2$. The sum of the
two $01$ momenta gives

$$
 M_T^2=\kappa_1^2+\kappa_2^2+2\kappa_1\kappa_2\cosh\delta,\qquad
 \theta_1=\eta+a(\delta),\quad\theta_2=\eta-b(\delta),\qquad a+b=\delta .
 \tag{7}
$$

Here $a,b$ are odd and their derivatives lie in $[0,1]$. For instance
$a=\tfrac12\log[(\kappa_1+\kappa_2 e^\delta)/ (\kappa_1+\kappa_2 e^{-\delta})]$. Thus
$d\theta_1\,d\theta_2=d\eta\,d\delta$ in absolute measure.
Write $g(\eta,\delta)=G(\eta+a,\eta-b)$, suppressing the fixed transverse
arguments. In (6) the angle reversal takes $\delta$ to $-\delta$
with the same $k_i$ and $\eta$.

For each fixed finite $p\ge0$,

$$
 \sup_W\int_{S^2}(1+|\delta|)^p\,d\Omega <\infty .
 \tag{8}
$$

To see this, boost from the full rest frame to $P^1=0$ along $K$.
For an axis perpendicular to $K$ in the transverse plane, both
$\kappa_i\ge m|n_\perp|/2$. At $P^1=0$ each energy is at most $M_T$.
This bounds $|a|,|b|$ by $\log(4 M_T/(m|n_\perp|))$.
The logarithmic singularity has every finite angular moment. At $K=0$
use any transverse axis. No lower bound on an individual $\kappa_i$
is required.

## 5. The weighted estimate

Let $\Pi_W$ project to the selected unit shear in the two-photon stress
span and window. In (5) its scalar coefficient is the angular inner product
with $e$. We claim

$$
 \int_W \frac{|(\Pi_W\Psi)(s,K,\eta)|^2}{1+|\eta|}
                     \,ds\,d^2K\,d\eta\le C_W D(F),
 \tag{9}
$$

using the angular normalization of §4. By contraction and (4), it suffices
to prove this for $G$. Take any fixed $p>2$, for example $p=4$.
Apply Cauchy in the angular variables with $(1+|\delta|)^p$ on
$|e|^2$ and the inverse weight on the wave. The first cost is bounded
by (8). For the second use (5) and then (7), keeping $k_1,k_2$ fixed
in the following estimates. Nonnegative integrals can be enlarged to all
$\eta,\delta$ after dropping the window.

* If $r_1r_2=+1$, (6) permits replacing $g$ in the angular pairing
  by $(g(\eta,\delta)-g(\eta,-\delta))/2$. Its squared absolute value
  is at most $C|\delta|\int_{-|\delta|}^{|\delta|} |\partial_\delta g(\eta,u)|^2\,du$. The integral of
  $|\delta|(1+|\delta|)^{-p}$ is finite. Thus the two derivatives in
  (4) suffice even without the factor $1/(1+|\eta|)$.
* If $r_1r_2=-1$, take $r_2=-1$ after relabeling. The trace of
  $G$ on $\theta_2=0$ vanishes by parity, so the line Hardy inequality
  gives $\int |G|^2/\theta_2^2\le4\int|\partial_{\theta_2}G|^2$.
  Put $R=1+|\eta|$. For $|\delta|\le R$ the one-dimensional
  fundamental theorem and Cauchy give

$$
   |g(\eta,\delta)|^2\le C\left(
       R^{-1}\int_{-R}^R |g(\eta,u)|^2du+
       R\int_{-R}^R|\partial_u g(\eta,u)|^2du\right).
$$

  Integrate against $R^{-1}(1+|\delta|)^{-p}$. The first term now
  has weight $C/R^2$, bounded by $4C/\theta_2^2$ since
  $|\theta_2|\le2R$ on this interval. The second term uses (4).
  Outside the interval $|\theta_2|\le2|\delta|$, so the same Hardy
  estimate suffices there. This proves (9).

For $Q=2^j\ge2,\ Q\le |q|<2Q$, the quantities $1+|\eta|$ and
$\log Q$ are comparable with constants depending on $W$ in fixed
momentum units. Consequently

$$
 \boxed{\quad\sum_{Q=2^j\ge2}
       \frac{\|\Pi_{W,Q} F\|^2}{\log Q}
                   \le C_W D(F).\quad}
 \tag{10}
$$

Retaining only the odd momentum component is a further contraction.
If the full wall conditional identity holds, one may replace $F$ on the
left by $J=\mathbb E[F\mid Z]$. Indeed the sum of the squared projection
errors with these weights is at most $\|F-J\|^2/\log 2$.
No localization assumption on the time extent of $J$ enters this step.

This excludes the unbounded cancelling additive approximation of
[touching halves §5](touching-halves.md) in this Gaussian stress example.
At fixed small positive window, (13) there would give a harmonic sum
diverging as the error tolerance tends to zero, with bounded $D(F)$.
The same model has gapless timelike spin-two support. A genuinely joint
reading remains possible, so the additive estimate is only one part of
the physical problem.

## 6. The Wilson step still needed

For the actual isotropic Wilson law, complete-wall conditioning does give
the deficit in §3. What is missing is the two-slot control (4) together
with an angular projection such as §4. The Gaussian proof used the
quadratic chaos of the **observation**, including separate signed strip
conditions in both slots. Writing a clover stress as a product of two
curvatures gives no orthogonal chaos expansion of a half-observation in
the interacting measure. Even representing a timelike spin-two wave
abstractly by two momenta would leave only a common rapidity translation.
The true mass measure may also have singular parts. None of the estimates
uses an absolutely continuous approximation to that unknown measure.

Use the mesh limit at fixed returning period and fixed positive supports,
then the common period limit for each prescribed window and finite dyadic
list. The tolerance limit comes last. A comparison needing only a bounded
list but with a constant growing with its last rapidity would have to be
checked against the divergent sum in (13)–(14). The ultraviolet clover
comparison of §1 supplies no such control on arbitrary half-functions.

## 7. A weaker estimate on the actual Wilson law

On the hypotheses of [localization (L10)](low-mass-localization.md)
and [touching halves §§2,4](touching-halves.md), let $\psi$ be the
selected unit shear amplitude of a spatial left-half observation $F$.
Use the true mass measure $d\beta_2(s)$, which can have atoms. For every
positive-mass window with $M_T>0$,

$$
 \int \frac{|\psi(\eta,K,s)|^2}{(1+|\eta|)^2}
                 \frac{d\eta}{2}\,d^2K\,d\beta_2(s)
       \le C\,\mathbb E\operatorname{Var}(F\mid Z).
 \tag{11}
$$

The constant is numerical in the rapidity convention of §1. The claim
holds equally for the chosen projection of the conditional mean $J$,
up to an absolute constant, by $\|J-F\|^2=D(F)$.

Indeed (L10) gives $\psi=E\widehat v$, $E=M_T\cosh\eta$, with $v$
supported in the closed negative half-line and
$\int E|\widehat v|^2\,dq<\infty$ on almost every such fiber. At each
fixed $M_T>0$ this is an inhomogeneous half-derivative Sobolev norm.
Translation a small distance to the left, smooth convolution within the
clearance and then a growing smooth spatial cutoff approximate $v$ in
that norm by smooth tests supported strictly to the left. For the cutoff
step one can first use the $H^1$ norm of the smoothed function.
Consequently (2) applies with sign $r=-1$, now to the single physical
spin-two amplitude with rapidity $\eta$.

Write $\phi$ for the part odd in $\eta$. The projected odd
spatial-reflection part has amplitude $A\phi$, so
$2\|A\phi\|^2\le D(F)$. With $G=1_{|\omega|\le1}\phi$ in the rapidity
Fourier transform, $\|\psi-G\|^2+\|\partial_\eta G\|^2\le C D(F)$.
Now $G$ is odd. The one-dimensional Hardy inequality for $G(0)=0$
gives (11). The approximation was fiberwise only to derive (2), after
which all multiplier and Hardy constants are independent of $M_T$.
No regularity of the disintegration in $s$ was used.

This power of the rapidity weight is sharp under (L10) alone. For a fixed
$M_T>0$ take a smooth odd nonzero bump $u$ supported in $1<|x|<2$.
Set $\phi_B(\eta)=B^{1/2}u(\eta/B)$ and
$\psi_B=(1+A)\phi_B$ for $B\ge1$.
Then $\|A\phi_B\|\le C\|\partial_\eta\phi_B\|=O(1)$, whereas the
squared norm of $\psi_B$ with weight $(1+|\eta|)^{-p}$ is at least
$c_p B^{2-p}$ for $0\le p<2$ by odd projection. These are allowed
half-line coefficients. The Fourier multiplier $1+A$ gives a bounded
analytic continuation of $\psi_B$ through $0<\operatorname{Im}\eta<\pi$
continuous to the edges for each $B$, with
$\psi_B(i\pi-\eta)=-\psi_B(\eta)$ by (2). Therefore
$\psi_B/(M_T\cosh\eta)$ descends to an analytic function of
$q=M_T\sinh\eta$ in the upper half-plane. The apparent branch point at
$iM_T$ is removable since the quotient is regular and invariant under
the exchange of the two branches. It decays as $O_B(1/|q|)$ at infinity.
Pairing the inverse transform with a smooth compact test in $x_1>0$
and closing the contour above gives zero. This proves the support statement.
The example concerns the single-component constraints only. It does not
supply an interacting Wilson observation.

At fixed $W$ this gives the counterpart of (10) with denominator
$(\log Q)^2$. In particular, if a residual in the actual shear amplitude
were bounded on each dyad by $(\log Q)^{-1/2}$ times a component obeying
(11) with the same deficit budget, its contribution to (10) would be
controlled. The Weyl exponent $7/11$ is larger than $1/2$, but §1
shows why this numerical comparison does not imply the needed statement.
The disappearing Weyl term is a different field and its large scale
parameter there is the inverse mesh. A bound on the residual proportional
to $\|F\|$ alone would still allow the divergent half-functions.

## 8. A different obstruction using the two-cut Hilbert space

Here is a conditional route to a statement on the actual Wilson law. It
targets the hypothesis that **every** fixed low-positive-mass shear is
additively readable at one fixed plane. It does not impose a norm budget
on the two summands. The conclusion below concerns general packets,
including packets with no reflection parity. Section 13 describes the
additional issue for the particular odd packet in (13) of touching halves.

Use the actual Wilson cube with time direction 4 and separating spatial
plane $x_1=c$. Include its spatial antipode in each half. Put

$$
 \mathcal H_n=L^2(dX\,dY),\qquad
 \Omega_n(X,Y)=P^{n/2}(X,Y)/\sqrt{\operatorname{Tr}P^n},
 \tag{12}
$$

where $X,Y$ are the spatial links at times $0,R/2$, with product
probability Haar, $P$ is the Wilson transfer in Haar coordinates and
$n=R/a$ is even. Scalar normalization of $P$ cancels. Multiplication
by $\Omega_n$ identifies the two-cut probability space isometrically
with this Hilbert space. Keep the full link Hilbert space, before taking
any physical gauge quotient. All the following limits mean mesh first,
then period, on a common extraction including the matrix elements used.

The two spatial cuts divide the links of $X,Y$ into private left
variables $l$, private right variables $r$, and shared tangential
variables $z$. Write $\mathcal L_n,\mathcal R_n$ for the commuting
algebras of all bounded operators acting on $l,r$ respectively with
measurable dependence on $z$, leaving $z$ unchanged. They are mutual
commutants. Normal bonds adjoining a wall belong to its appropriate
private side. These are tensor factors at fixed $z$. They differ from
conditioning on the whole perpendicular wall history in §3.

Here are the additional physical inputs used in §§9–12. They should
be checked on the chosen extraction before treating the implication as
a theorem about a constructed continuum model.

* Use the two-cut inserted-kernel realization of fixed separated
  stress words, including mixed components and all coordinate orientations.
  Assume their convergent Gram matrices give the same physical stress-word
  Hilbert space, with the translation cone, the Wick signs and the
  separated heat-placement formula. Take the closure of this word sector.
  Require a separable sector or a common limiting construction for the
  needed matrix elements. No convergence of products at coincident
  spacetime points is used.
* Require polynomial energy bounds for the smeared stresses and their
  finite products, and density of separated heat words in sufficiently
  high powers of the energy graph norm on this sector. Require the
  corresponding domain and translation bounds for one boost derivative
  of a two-field word. The needed estimates are spelled out below. These
  are conditions of the kind used in [one slice, scope for several
  insertions](../one-slice.md) and
  [charge through the plane](../charge-through-seam.md).
* Assume the real compactly smeared stress components used as right
  probes are essentially self-adjoint on the smooth common energy
  domain, with their closures determined by the separated heat-word
  cores. This self-adjointness is a separate input. A polynomial bound
  with a large power of energy alone does not prove it. Equivalently for
  the lifting step one can require strong commutation of the bounded
  compressions of §9 with the spectral resolutions of these probes.
* Use the exact local spatial-translation charge commutator on the word
  domain, locality at spacelike separation, and the spectral stress
  projectors of [transverse displacement](../transverse-displacement.md).
  The charge is normalized so the commutator with a field translated
  along axis 2 is $\pm i\partial_2$ of that field.
* Use the two-cut representation of the selected stress vectors as
  multiplication of the vacuum by ordinary probability variables.
  Time-odd Hermitian vacuum vectors multiplied by $i$ are real in
  this representation. This is the time-reflection convention on the
  real cut, including the Wick phases. A claimed additive representation
  by one-time functions is also a two-cut representation by nesting.
  The one-slice statements for fixed labels suffice for that application.

## 9. Compressing right operators and crossing the time plane

Represent a positive-time Euclidean word $F$ by its inserted half-period
kernel $v_n(F)$ in (12). For a sequence $B_n\in\mathcal R_n$ of
contractions, extract the mixed matrix elements
$\langle v_n(F),B_n v_n(G)\rangle$ on a dense list. By the Gram bounds
the limiting form is a bounded contraction $D$ on the physical sector.
Hermitian or positive input gives the same property for $D$.

A useful observation is that the **whole operator insertion**, even an
off-diagonal one in $r$, has a bounded spatial reflection norm. Let
$\vartheta$ reflect in $x_1=c$ with the appropriate bond inversions.
Write $\overline B_n$ for complex conjugation of the kernel in real
link coordinates. The spatial reflected norm squared is

$$
  \langle\Omega_n,(\vartheta\overline B_n\vartheta)B_n\Omega_n\rangle
         \ \le\ \|B_n\Omega_n\|^2\ \le 1 .
 \tag{13}
$$

For the first inequality as written take $B_n=B_n^*$. For general
contractions use the product of $\|B_n^*\Omega_n\|$ and
$\|B_n\Omega_n\|$. Indeed at fixed spatial walls each temporal cut is
glued by identity on the left and by the indicated operator kernel on
the right. All Wilson plaquettes and Haar integrations within either
private spatial half stay on that side. The two insertions in (13) act
on disjoint private variables and diagonally on the shared ones. The
conditioned half integrals are conjugates when there are no other
insertions. The upper bound follows by Hilbert Cauchy and reflection of
the real $\Omega_n$. One may first compress the operators onto finite
Haar bases in their private variables and then use strong convergence
of both compressions and adjoints at the fixed regulator. This also
proves the Cauchy inequality pairing one such operator with an ordinary
word in the other spatial half. No operator positivity of a cut kernel
as a pointwise density is needed.

Take a stress letter $T(t,x)$ to the left of $c$, with Euclidean
time $t$ near zero. Put all spectators $F,G$ strictly farther to
the left, separated from the letter and from each other in $x_1$.
Keep them at nonzero Euclidean times. On the spatial side (13) gives
a Riesz vector against the entire left word. The cone and separated
heat factors give an analytic function of the continued transverse
coordinate $t$ through zero. In fact one can take
$|\operatorname{Im}t|$ strictly less than the smaller of the two
adjacent spatial gaps to the letter, counting the plane as an endpoint.
A complex shift of $t$ inserts opposite exponentials of the transverse
momentum on its two adjacent energy legs. The cone absorbs these
exponentials in the two positive gaps. The remaining positive gaps and
energy bounds control the momentum polynomials. On the two real
sides of zero the same function has the ordinary time descriptions

$$
  \langle v(F),D\,v(T(t,x)G)\rangle,\qquad
  \langle v(\Theta T(t,x) F),D\,v(G)\rangle .
 \tag{14}
$$

The two descriptions use the reflected negative-time insertion on
the bra side. Choose Wick factors so its continued Minkowski letter is
Hermitian. Identity of the spatial and temporal expressions at real
placements follows before taking limits by integrating the same Wilson
weights. Countable dense grids and norm continuity of the separated
words suffice for extraction.

Take the boundary values at $t=i\tau$ from both sides, with the
admitted $|\tau|<c-x_1$. In the time description the other letters
provide strictly positive heat padding on the input side of the
moving letter. Smear $\tau,x$ inside this wedge. The energy bounds
permit the boundary limit in the physical Hilbert norm. One explicit
argument inserts unit energy bands on both sides of the letter, uses
the padding on the adjoining fixed word, and integrates by parts in
$\tau$ to arbitrary fixed order in the band difference. This gives
a summable majorant uniform in the small remaining positive clearance.

Consequently for a real smeared Hermitian $A$ there,

$$
               \langle v,D A u\rangle=\langle A v,D u\rangle .
 \tag{15}
$$

The distant spectator locations form a core under §8. To restrict
a given dense heat-word core to these locations, test against a
graph-norm continuous functional. By the energy cone, its pairing
with a fixed-length word of strictly ordered positive times is real
analytic in the positions and times. Vanishing on the indicated open
locations implies vanishing on the connected ordered domain. Repeat
for each length. The same applies to the bra. If $A$ is essentially
self-adjoint on that core, (15) makes $D$ commute with its
resolvents, first on the core and then on the domain by closedness.
Thus $D$ commutes with the bounded spectral functions. All of these
arguments have a left-right reversed version.

We also need the reality statement for a **mass-projected** vacuum
vector. Let $B_n$ be Hermitian. For a time-odd Hermitian left letter
smeared strictly in the wedge let $a=i P A\Omega$, with $P$ the
positive-mass spin-two projection onto the shear with transverse axis
perpendicular to $K$, further restricted to $0<m<\delta_0$.
Then

$$
             \operatorname{Re}\langle a,D\Omega\rangle=0 .
 \tag{16}
$$

Here is a direct masswise argument to avoid assuming that projection
commutes with a local operator. In (14) take empty spectators.
On either open overlap the spatial and temporal Fourier–Laplace
representations give the same distribution in the common invariant
mass, by applying the Euclidean Laplacian to all orders. Both measures
have an exponential moment in $\sqrt{s}$ from their positive gaps.
Even extension in $\sqrt{s}$ and strip uniqueness identify the
measures, as in [localization §1](low-mass-localization.md).
Fourier disintegration also identifies the common transverse $K$.

In these fibers the shear projector is the outer product of
$(b\otimes u+u\otimes b)/\sqrt2$ with itself, where
$b=(q,E,0,0)/M_T$ and $u$ is the unit tangential axis perpendicular
to $K$. Use metric contractions. In the $01$ variables the projector
is an even differential polynomial divided by $M_T^2$, using the
appropriate Wick factors. In the tangential variables $u u^{\mathsf T}$
is real and even. Hence its continuation respects adjoints on opposite
sides of the real-time boundary. Equivalently one may take the two
oriented $01$ curls in the projector and then divide by the real
positive fiber factor. First keep compact mass and transverse bounds,
avoiding zero denominators. Apply the same continuation through zero
to the projected correlation. Its two boundary values are conjugates
by Hermiticity, hence real. Remove the bounds in the ordinary physical
norm by contraction, with $s>0$ throughout. This proves (16). It
uses the spatial representation through zero, which would be missing
for a generic pair of timelike matrix elements.

## 10. Lifting a bounded physical right probe

Let $V$ be any unitary in the physical algebra generated by the
right-wedge stress spectral functions of §9 and take
$b=V\Omega$. Realize $b$ as a norm limit of two-cut vectors
$b_n$, normalized. The reduced states of $b_n$ and $\Omega_n$
on $\mathcal L_n$ approach each other in the norm of normal
functionals. Indeed otherwise choose contractions detecting a positive
difference, pass to a common further compression $D_L$, and use
$V^*D_L V=D_L$ from (15).

It follows that there are contractions $V_n\in\mathcal R_n$ with
$V_n\Omega_n-b_n\to0$ in norm. For detail, at each $z$ regard
the two wavefunctions as Hilbert–Schmidt matrices $X,Y$ with the
left index first, so the two reduced densities are $XX^*,YY^*$.
The integral over $z$ of their trace-norm difference tends to zero.
Polar decomposition writes $X=\sqrt{XX^*}U_X$ and likewise for $Y$.
Right multiplication by $U_X^*U_Y$ takes $X$ to
$\sqrt{XX^*}U_Y$. Its error squared is bounded in integral by the
trace-norm difference by the positive square-root inequality.
One can see the inequality for positive Hilbert–Schmidt $S,T$
directly. Pair $S^2-T^2=S(S-T)+(S-T)T$ with
$\operatorname{sgn}(S-T)$. In the eigenbasis of $S-T$ the trace
is $\sum_i|\lambda_i|(S+T)_{ii}\ge\sum_i\lambda_i^2$.
Use $S=\sqrt{XX^*}$, $T=\sqrt{YY^*}$.
The partial isometries are measurable by regularizing their polar
formulas. Transpose the right multiplier when acting on wavefunctions.

Every physical compression $D_R$ of these contractions sends
$\Omega$ to $V\Omega$ and commutes with the bounded local left
spectral functions. Require strong locality of the two physical
wedge algebras and cyclicity of $\Omega$ for the left one on the
word sector. Then $D_R=V$ on a dense set and hence everywhere.
For the cyclicity input it suffices that the local real smeared words
generate the vacuum sector, with the usual positive-energy continuation
from a nonempty open box. These algebra statements must be checked
separately if only a formal word domain is available. If $V$ is a
Hermitian unitary, replace $V_n$ by its Hermitian part. Thus every
such probe has bounded Hermitian representatives giving its physical
matrix elements. This argument uses the full two-cut purification.
A diagonal conditional expectation onto only the right slice would
give a smaller test algebra.

## 11. The commuting phases test

Let $a,w$ be two **real** cut variables representing vectors as in
(16) and suppose that both are in the closed additive span across the
same plane. Then for any physical Hermitian right probe $B$ lifted by
§10,

$$
                     \operatorname{Im}\langle a,Bw\rangle=0 .
 \tag{17}
$$

Use the inner product conjugate linear on the left. Here and below a
real variable also denotes the corresponding vector obtained by
multiplying the vacuum. No triple product of arbitrary $L^2$ variables
is assumed integrable.

Take real additive approximants $a_n,w_n$ in the two-cut probability
norm and use their multiplication phases
$U_n(s,t)=\exp(i(sa_n+tw_n))$. They conjugate $\mathcal R_n$ into
itself since each phase factors as a left and a right unitary. Norm
approximation suffices for this step, with no bound on either summand.
Use a diagonal choice of approximants inside the common limiting norm
construction. For clarity all the following limits can be taken via
an ultralimit refining the ordered extraction and the prescribed
norm approximations.

The squared tails of $a_n,w_n$ are uniformly small as the truncation
height tends to infinity in this limiting sense. This follows by norm
approximation by bounded two-cut predictions at each fixed accuracy,
as in [slit joint §3](slit-joint.md). Consequently

$$
 U_n(s,t)^*\Omega_n=\Omega_n-i(sa_n+tw_n)\Omega_n+o(\rho),
 \quad (U_n(s,t)^*-1)a_n\Omega_n=o(1),\qquad \rho=\sqrt{s^2+t^2}.
$$

Here the remainders are in the limiting norm as $\rho\downarrow0$.
For the second assertion truncate $a_n$ first. The same holds for
$w_n$.

Take Hermitian $B_n$ as in §10 and let
$b_n=B_n\Omega_n/\Omega_n$ in probability coordinates. The real
function

$$
  F(s,t)=\lim \operatorname{Im}\mathbb E_n[U_n(s,t)b_n]
$$

has $s$ derivative
$\lim\operatorname{Re}\langle a_n\Omega_n,U_n(s,t)B_n\Omega_n\rangle$,
by the same truncation and the uniform $L^2$ bound on $b_n$.
The $t$ derivative uses $w_n$. Apply (16) to the Hermitian right
contraction $U_n B_n U_n^*$ for every fixed $s,t$. Subtracting its
vanishing real pairing yields

$$
 \begin{split}
 \partial_s F&=-\operatorname{Im}\langle a,B(sa+tw)\rangle+o(\rho),\\
 \partial_t F&=-\operatorname{Im}\langle w,B(sa+tw)\rangle+o(\rho).
 \end{split}
$$

The two linear terms form a skew matrix since $B=B^*$. A derivative
of a gradient at the origin must be symmetric, as one also sees by
integrating this expansion around a small square. This proves (17).
Linearity extends from Hermitian unitaries to all bounded Hermitian
probes in the algebra by the spectral theorem. Truncation then permits
an unbounded self-adjoint physical probe on the indicated matrix
element domain. The lattice limit used bounded operators throughout.

## 12. A Ward test at arbitrarily low invariant mass

Assume positive spin-two intensity arbitrarily close to $m=0$. Fix
any $\delta_0>0$. Suppose every real packet of the perpendicular shear
in $0<m<\delta_0$ were additive across the chosen plane. Under the
inputs of §§8–10 we derive a contradiction. All spacetime smearings
in this section are in Minkowski coordinates in fixed physical units.

Let $h$ be a smooth even nonnegative unit-integral test supported
in $(-1,1)$, and let $h_N$ be its $N$-fold convolution. Its
support lies in $(-N,N)$. On energies $E\ge\delta_0$ the bound
$|\widehat h_N(E)|\le e^{-c_0(N-1)}|\widehat h(E)|$ holds with
$c_0>0$ since the modulus is strictly below one away from zero and
decays at infinity. Take the time-odd Hermitian shear curl

$$
  C=\partial_2(\partial_0 T_{13}-\partial_1T_{03})
        -\partial_3(\partial_0 T_{12}-\partial_1 T_{02}).
$$

Its tangential axis is perpendicular to $K$. The squared shell
coefficient is $\tfrac12 |K|^2 s^2 M_T^2$ in the normalization of
[slit joint §1](slit-joint.md). The scalar and null terms vanish.
Let $W_y$ be $C$ smeared with $h_N$, a nonnegative smooth
profile supported in $|x_1|<1$, and a compact smooth transverse
bump of nonzero integral centered at $y$. Let $B_y$ be the same
smear of $\partial_2 C$ displaced by $8N$ along the positive
1 axis.

Take $A$ to be the momentum density $T_{0j}$, $j=2,3$, smeared
with the same $h_N$, a longitudinal cutoff $\chi(x_1/N)$ equal
to 1 on $[-3,3]$ and supported in $(-4,4)$ in its argument,
and a smooth transverse divergence-free vector $V(x_\perp/L)$.
Choose $V=e_2$ on the unit disk and zero outside radius 2 by
taking a transverse curl of a cutoff linear function. Use
$|y|\le L/4$, $L\gg N$. The cut $c=6N$ puts $A,W_y$ strictly
inside the left wedge and $B_y$ in the right one. Translate all
supports rigidly to use the original fixed plane if needed.

The charge plateau contains the causal shadow of $W_y$ at each
time of $A$. Thus the charge and locality assumptions give

$$
  2|\operatorname{Im}\langle A\Omega,B_y W_y\Omega\rangle|
  =|\langle\Omega,[A,W_y] B_y\Omega\rangle|
  =|\langle(\partial_2 W_y)\Omega,B_y\Omega\rangle| .
 \tag{18}
$$

Here $\partial_2 W_y$ differentiates the field, and the common
charge sign is immaterial. The sign of the imaginary part is fixed
independently of $y$.
The right side has lower bound $c_* N^{-1/2} e^{-8 M_* N}$
for any sufficiently small fixed $M_*>0$, with a positive constant
depending on its window. Indeed at fixed $s,K$ the extra weight
is $K_2^2$ times the squared curl coefficient and the squared
transverse Fourier profile. The remaining $q$ integral at spacelike
separation $d=8N+O(1)$, $|t|<2N$, is a positive constant times
$K_0(M_T\sqrt{d^2-t^2})$. This follows by the $01$ boost to
zero relative time and the Fourier transform of $1/(2E)$, or by
shifting the rapidity contour.

Restrict to a positive-weight compact subwindow with $m>0$,
$K_2\ne0$ and $M_T<M_*$. There is no cancellation from the rest.
The bound follows by integrating the defining positive representation
of $K_0(z)$ over rapidities of size $O(N^{-1/2})$ at $z=O(N)$.
The time and longitudinal smears are nonnegative, with fixed positive
integrals.

For comparison, write $P$ as in §9, and take $a=iPA\Omega$,
$w_y=iP W_y\Omega$ in (17). For the projected matrix element this
gives zero imaginary part. The following estimates show that the
removed parts cannot account for (18). All polynomial factors in
$N$ below have fixed degree and are independent of $L$.

The norm of $A\Omega$ is at most ${\rm poly}(N)L$ by transverse
Parseval, the polynomial stress measure and the time smearing.
The part with $m\ge\delta_0$ has in addition the exponential
$e^{-c_0(N-1)}$. For $W_y\Omega$ there is no $L$ factor, and
its discarded part has this exponential bound in every fixed energy
graph norm. Thus the high-mass errors are bounded by
${\rm poly}(N)L e^{-c_0(N-1)}$ using the one-field energy bounds
on $B_y$. Translations of $B_y$ preserve these bounds.

There is one other component of $A\Omega$. At $K\ne0$ its transverse
symbol is perpendicular to $K$ by construction. In the rest-space
orthonormal basis $u,b,a_{\parallel}$ of [slit joint §1](slit-joint.md)
only $u\otimes b$ and $u\otimes a_\parallel$, symmetrized, can
contribute to $T_{0u}$. The second has coefficient
$m|K|E/(\sqrt2 M_T)$, bounded by $|K|E/\sqrt2$. Write $A_e$
for this omitted vacuum vector below $\delta_0$.

The factor $|K|$ removes the transverse $L$ by
$\int |K|^2|\widehat V_L|^2\,d^2K=\mathrm{const}$, in Fourier
units. The shell measure contributes $1/(2E)$. Consequently

$$
  \|A_e\|\le{\rm poly}(N),\qquad
  \|1_{H\le\epsilon}A_e\|\le{\rm poly}(N)\sqrt\epsilon,\quad
                       0<\epsilon<1.
 \tag{19}
$$

Local finiteness of the positive mass measure here also follows from
the stress spectral bound at a compact set of spatial momenta away
from zero using a longitudinal component. No lower bound on that
measure has been used.

Average (18), keeping the signed imaginary part, over $y$ with
a smooth probability density $L^{-2}\rho(y/L)$ supported in the
indicated disk. In the pairing against $A_e$ the translated
two-field word $v=B_0 W_0\Omega$ is multiplied by
$\widehat\rho(LP_\perp)$. The norms $\|v\|+\|K_2^{\rm boost}v\|$
are at most ${\rm poly}(N)$. Indeed the boost differentiates the
two real-time test functions by the linear Lorentz vector field
and rotates their tensor indices. The support radii are $O(N)$
and the fixed derivative $L^1$ norms of $h_N$ are bounded by
those of $h$ by convolution. Use the fixed-order two-field energy
bounds on these tests. The subscript 0 here denotes zero transverse
translation.

Use (19) below energy $L^{-1/4}$. Above that energy the sector
$|P_2|\le L^{-1/2}$ has rapidity width $O(L^{-1/4})$ in direction
2 on each mass and complementary momentum fiber. Indeed
$d\theta_2=dP_2/E$. Project $v$ first onto the timelike spin-two
vacuum stress sector, which is invariant under the boost. In a fiber
frame transported along this one boost, its generator is the
rapidity derivative up to a factor $i$.

The one-dimensional Sobolev bound on the supremum along each line
therefore gives norm at most ${\rm poly}(N)L^{-1/8}$ in this sector.
Outside it the transverse averaging multiplier decays faster than any
fixed power of $L^{-1}$. With (19), the omitted contribution is at
most ${\rm poly}(N)L^{-1/8}$.

Set $L=e^{\gamma N}$ with $0<\gamma<c_0/2$, and then choose a fixed
$M_*>0$ with $8M_*<\gamma/8$. The upper bound

$$
       {\rm poly}(N)\big(L e^{-c_0(N-1)}+L^{-1/8}\big)
$$

contradicts the lower bound in (18) for large $N$. Every such $N,L$
and every placement is fixed before the ordered physical limits. One
may average in the continuum after applying (17) to each fixed placement.
Thus under the above hypotheses, if timelike spin-two support accumulates
at zero, **some** real perpendicular-shear vector below every prescribed
positive invariant-mass cap lies outside the closed additive span across
a fixed plane. This is a relative obstruction to additive reconstruction.
It gives no lower bound uniform in the cap on the size of the joint
component, and it allows non-additive reconstruction in a gapless theory.

## 13. Remaining distinction for the reflection-odd slit

The proof of §12 used the low-mass projection of a left-local charge
and a left-local shear test, without antisymmetrizing about the cut.
It does not prove (14) on the interacting theory, or the same assertion
for every odd slit state. Odd packets at two displaced cuts span a
dense family in the selected shear sector when one allows arbitrary
compact normal profiles. Indeed perpendicularity to both odd subspaces
requires invariance under the product of the two reflections, a
nonzero spatial translation with no normalizable invariant wave on
this sector.

There is an ordering problem in using this observation. On an infinite
line, if the right probing operators can be chosen in the smaller
right half, conjugating by finitely many of the shifted additive phases
only spreads their support to the larger right half. On the finite
periodic Wilson cube, moving the plane also moves its spatial antipode.
For centers in $[c_1,c_2]$ the union of right halves has length
$R/2+c_2-c_1$. The argument for (13) applies directly to one
half-period. A bound for raw exterior random variables on a shorter
complementary arc, such as [short bridge](../bridge-locality.md), cannot
simply be applied to an insertion with an off-diagonal kernel at the
two temporal cuts. Establishing a sufficient version of that enlarged
operator estimate, or avoiding the two shifted supports, would be an
additional step.

## 14. A way around the two displaced supports

The following refinement uses one additive packet in each matrix
element and keeps a fixed half-period for that packet. The separating
plane can then change from term to term. Together with a fourth-moment
bound for **positively padded** measurements, this yields a conditional
obstruction for the reflection-odd packets themselves.

Here is the implication to check. Keep the two-cut word, energy,
locality, translation-charge and matching hypotheses of §§8–9. For
all three spatial axes use the corresponding mixed word estimates.
Assume polynomial energy bounds for the fixed finite products below.
We will need only a fixed finite number of factors, including up to
seven powers of the same smeared stress on a smooth vacuum vector.
Also assume the one-slice heat realization and the fourth moments
specified in §16. The construction in §15 avoids the essential
self-adjointness, strong commutation of spectral functions and cyclic
unitary lifting assumptions of §§8–10. Only the weak form (15) is used.

If the spin-two edge is zero, then for **every** $\delta>0$ the
collection of both shear polarizations with
$0<m,\ M_{T,j}=\sqrt{s+|p_{\perp j}|^2}<\delta$, odd under physical
reflection in the cutting plane normal to $j$, cannot all lie in
the closed additive half-space span. Here odd physical parity means
even coefficient in the transported shear frame. The statement tests
the collection of planes and packets. Signed lattice permutations and
translations may take a resulting plane to the reference plane. This
will not specify the polarization of a particular nonadditive packet,
or confine the tilted family to $|p_{\perp j}|/m$ near one.

## 15. A bounded right operator from a symmetric field

This paragraph replaces §10 for a domain where the local smeared
stress is known as a symmetric operator. Fix a limiting realization of
the two-cut Hilbert spaces, for instance their Hilbert ultraproduct
$\mathscr K$ refining the ordered limits. Let $\mathcal L_*,\mathcal R_*$
be the algebras represented by uniformly bounded sequences from the two
algebras of §8. The physical word space $\mathcal H$ embeds isometrically
in $\mathscr K$.

First, the strong closure of $\mathcal R_*$ is the commutant of
$\mathcal L_*$. For the nontrivial inclusion let $V$ be a unitary
commuting with $\mathcal L_*$. For any finite vector list $v_i$ in
$\mathscr K$, use the tuples $(v_i)$ and $(Vv_i)$ as single
vectors with a finite auxiliary index on the left. Their reduced
left densities differ by a quantity tending to zero in trace norm
integrated over $z$. Otherwise choose detecting matrix contractions
on the left, contradicting commutation entry by entry. The polar
argument of §10 produces a right contraction taking all $v_i$ to
$Vv_i$ in the limit. Add $V^*v_i$ to the list to approximate
adjoints too, using equality of the norms under $V$. For a Hermitian
contraction $D$ in the commutant take
$V=D+i\sqrt{1-D^2}$ and use the Hermitian parts. This proves the
claimed approximation with the operator norm bound retained. In
particular (16), or its unprojected version from (15), extends to
Hermitian operators in this commutant.

Let $B$ be a Hermitian Minkowski stress smearing strictly in the
right wedge. Let $\mathscr D\subset\mathcal H$ be a dense smooth
energy domain preserved by this smearing. The energy-band bounds on a
smeared field suffice when the common domain uses all polynomial
weights. By the reversed form of (15), for $L\in\mathcal L_*$
one has
$\langle u,L Bv\rangle=\langle Bu,Lv\rangle$ on this domain.
On the linear span of $L\mathscr D$ define

$$
             T\sum_i L_i v_i=\sum_i L_i Bv_i .
$$

This is symmetric by applying the form identity to $L_i^*L_j$.
It is well-defined, since if the input sum is zero then the proposed
output has squared norm equal to the pairing of that zero sum with
$\sum_i L_i B^2v_i$. Take the closure on the closed span and extend
by zero on its orthogonal complement. This closed symmetric operator
commutes with left unitaries on its domain, including domain
invariance. Denote it again by $T$.

For $M\ge1$ set $r_M(z)=1-(z/(M^2+z))^3$. Take $B_M$ to be the
Hermitian part of $T r_M(T^*T)$. It belongs to $\mathcal L_*'$,
has norm at most $C M$, and on $u\in\mathscr D$ satisfies

$$
                  \|(B_M-B)u\|\le M^{-6}\|B^7u\|.
 \tag{20}
$$

Indeed $T^*T u=B^2u$ and this can be iterated on these vectors.
Bound $\sqrt z\,r_M(z)$ by $C M$ and
$1-r_M(z)$ by $z^3/M^6$. The adjoint term acts as
$r_M(T^*T)B u$, with the same error. Thus the bound requires no
choice of a local self-adjoint extension of the physical smearing.

## 16. Fourth moments for a Gaussian average in real time

Use the actual one-slice operators $S(h)$ of
[one slice, (7)–(8)](../one-slice.md), and their heat action
on the selected singleton stress labels, including the mixed components
with their Wick factors. Take as additional input a uniform fourth
moment for $e^{-\sigma H}T_{\mu\nu}(x)\Omega$ represented on the raw
slice at one fixed $\sigma>0$. The source of this proposed input is
[the bounded replacement and increment estimate,
§§6–10, (23)](growing-bridges.md), with the higher horizon of
[stopped literal §§3–4](../stopped-literal.md). As pointed out
by the YM Codex analysis, the adjacent supremum $e^{4s_k+o(s_k)}$ and
the exterior $L^1$ difference $e^{-(D-5)s_k+o(s_k)}$ give fourth
power at most $e^{-(D-17)s_k+o(s_k)}$. Thus use $D>17$ in those
hypotheses and sum the fourth norms. They must be valid for each
required component. The earlier fixed-stop bound alone is insufficient.
The moment bound for spatial tests then costs at most their $L^1$
norms by translation invariance and integration.

For each $N\ge1$ and every fixed nonnegative integer $j$, a
uniform fourth-norm estimate also holds for

$$
             H^j e^{-N H^2/2}T_{\mu\nu}(x)\Omega .
 \tag{21}
$$

To see this take $D_h=(1-S(h))/h$ at each regulator. It is
nonnegative on $L^2$. On complex $L^4$ the numerical form
$\langle |f|^2 f,D_h f\rangle$ lies in the sector of angle $\pi/6$.
Indeed the reversible Markov kernel pairs the two-point expression
$(|z|^2\bar z-|w|^2\bar w)(z-w)$.

At moduli $r,u$ the maximal absolute ratio of imaginary and real
parts is bounded by $ru/\sqrt{r^4+r^2u^2+u^4}\le1/\sqrt3$, as follows
by maximizing in the angle. Differentiating the fourth power gives
contractivity of $e^{-t e^{i\theta}D_h}$ for $|\theta|<\pi/3$.
For $z$ on either ray of angle $\varphi$, with
$\pi/6<\varphi<\pi/4$, the $L^4$ resolvent bound is $C_\varphi/|z|$.
Use a Laplace integral for $D_h-z$ rotated by an angle of the same
sign and magnitude between $\pi/2-\varphi$ and $\pi/3$.

Apply Cauchy on these rays to

$$
 m_N(z)=z^j e^{-Nz^2/2+\sigma z}
                    -{\bf1}_{j=0}e^{-\sqrt N z}.
$$

It vanishes at zero and the integral of its absolute value against
$d|z|/|z|$ is uniformly bounded by rescaling $z$ by $\sqrt N$.
This gives a uniformly bounded $L^4$ multiplier by the resolvent
estimate, agreeing with the spectral multiplier on $L^2$ by the
scalar formula. Restore the subtracted contraction. Apply this
multiplier to the fixed padded vector. At each fixed $h$ the
one-slice polynomial approximation identifies its limiting vector
with the same multiplier of $(1-e^{-hH})/h$. Only then let
$h\downarrow0$. Spectral dominated convergence on the padded vector
and lower semicontinuity of the fourth norm prove (21). Use a common
extraction for each finite list and the positive-time approximation.

In the limiting cut Hilbert space, vectors approximable in norm by
bounded raw variables times the vacuum can be treated as ordinary
$L^2$ functions. One can use the completion of their commuting
multiplication algebra in the vacuum state. Uniform fourth moments
pass by truncation, and a product of two $L^4$ functions is in
$L^2$. This does not claim that every physical projection of (21)
also has a bounded fourth moment.

## 17. One phase and two physical probes

Take Hermitian time-odd smeared stresses $A,B$ in opposite wedges
at a given plane. Spatial or temporal derivatives with real smears
are allowed. Set $a=iA\Omega,\ b=iB\Omega$, with the time-odd
profiles chosen so the vectors are real in the cut space. Suppose
$g_a,g_b,g$ are real cut functions with fourth norms bounded by a
fixed polynomial in $N$. Suppose a real additive vector $d$ at
this plane obeys

$$
  \|a-g_a\|+\|b-g_b\|+\|d-g\|
                      \le {\rm poly}(N)e^{-\nu N},\qquad \nu>0 .
 \tag{22}
$$

Assume the same polynomial control for the smooth physical vector
$g$ in the energy norms needed for $\|B^7g\|$, and for
$\|B^7\Omega\|$. Here additive includes the closed span. All spaces
use the same limiting state.

The phase $U=e^{i\rho d}$ preserves the right algebra by conjugation
for exact additive sums. For $B_M$ of (20) the weak commutation
of the compression of $U B_M U^*$ with $A$ gives

$$
                   \operatorname{Re}\langle a,U B_M U^*\Omega\rangle=0 .
 \tag{23}
$$

For a norm limit of sums it suffices to approximate $U^*a,U^*\Omega$
in these two matrix entries. Use the Lipschitz bound on the scalar
exponential in the vacuum norm and truncate $a$ to a bounded
function. Thus (23) is valid with no uniform bound on the summands,
without a claim about conjugation by the limiting phase on other
sectors of the enlarged space.

Write $\epsilon=e^{-\nu N}$, suppressing polynomial factors in the
next estimates. On subtracting (23),

$$
 \operatorname{Re}\langle a,U B_M\Omega\rangle
           =\operatorname{Re}\langle U^*a,B_M(1-U^*)\Omega\rangle .
$$

On the left, (20) costs $O(M^{-6})$ and replacing $a,b$ by their
fourth-moment approximants costs $O(\epsilon)$. Division by
$\rho>0$ gives $\mathbb E[g_a g_b g]$ up to
$O((M^{-6}+\epsilon)/\rho+\rho)$. Indeed the remaining integrand
uses $\sin(\rho d)/\rho$ and

$$
 \|\sin(\rho d)/\rho-g\|_2\le
                     \|d-g\|_2+C\rho\|g\|_4^2 .
$$

For the right side,

$$
 \|(1-U^*)\Omega/\rho-i g\|\le C(\epsilon+\rho),\qquad
 \|(U^*-1)a\|\le C(\epsilon+\rho+\sqrt{\rho\epsilon}) .
$$

The latter inequality uses $g_a$ and the phase of $g$ in place of
$a,d$. For the phase difference use the $L^2$ error at most
$\rho\|d-g\|$, the supremum 2 and Hölder against $g_a$.
Consequently the right side after division is
$-\operatorname{Im}\langle a,Bg\rangle$ with error
$O(M(\epsilon+\rho+\sqrt{\rho\epsilon})+M^{-6})$.
Take $M=e^{\gamma N}$, $\rho=e^{-3\gamma N}$,
$0<\gamma<\nu/8$. Restoring polynomial factors gives

$$
 \left|\mathbb E[g_a g_b g]+\operatorname{Im}\langle a,Bg\rangle\right|
                       \le {\rm poly}(N)e^{-2\gamma N}.
 \tag{24}
$$

Only the additive **target** $d$ used the particular plane. The two
physical probes can be kept fixed over any interval of separating
planes with the indicated spacelike clearances.

## 18. Spatial curls and odd synthesis at separated planes

The use of both polarizations allows a local identity without any
division by a small momentum. For distinct spatial axes $j,\ell$
put

$$
  C_{j\ell}=\partial_0 T_{j\ell}-\partial_j T_{0\ell},\qquad
  C_{j\ell}-C_{\ell j}
               =-\partial_j T_{0\ell}+\partial_\ell T_{0j}.
 \tag{25}
$$

On each massive shell $C_{j\ell}\Omega$ is in the two shears with
normal $j$. This follows by resolving $e_\ell$ into the parallel
and perpendicular tangential directions in [slit joint §1](slit-joint.md).
The scalar and null tensors vanish under the curl. Thus a momentum
density smeared with a compact spatial curl is a sum of the $C_{j\ell}$
with compact smears. It can act as a translation charge on a plateau
even though each single shear uses a derivative. Under reflection
in the $j$ direction $C_{j\ell}$ changes sign.

Fix a unit interval $I$ of plane positions along axis $j$ and a
smooth probability density $\lambda$ supported inside it, a translate
of one fixed nontrivial density. Any Schwartz profile $f(x_j)$ can
be written as $\int_I f_c\,d\lambda(c)$, with $f_c$ even about
$c$. Other spatial arguments can be retained as parameters. For
$\xi(q)=\int e^{-2iqc}\,d\lambda(c)$ take

$$
 \widehat f_c(q)=
 \frac{(1-e^{-2iqc}\overline{\xi(q)})\widehat f(q)
          +(e^{-2iqc}-\xi(q))\widehat f(-q)}{1-|\xi(q)|^2}.
 \tag{26}
$$

Averaging and the reflection relation are immediate off $q=0$.
The numerator vanishes to second order at zero because its two
linear terms cancel. The denominator is
$4\operatorname{Var}_{\lambda}(c)q^2+O(q^4)$.

Away from zero the denominator is bounded below, uniformly in the
translation of $I$. The coefficients are smooth after division,
preserve reality, and every fixed Schwartz seminorm of $f_c$ is
bounded by a polynomial in the center of $I$ times finitely many
seminorms of $f$. This follows by Taylor's integral remainder near
zero and ordinary differentiation elsewhere. Compact approximants
can be used before taking norm limits. The profiles need not be
localized in $I$.

Use a real even temporal Gaussian of variance $N$, so the vacuum
multiplier is $e^{-N H^2/2}$. For each $C_{j\ell}(f_c)$ let $g$
be $i$ times that vacuum vector. Equation (21) gives the polynomial
fourth-moment bounds, including the time derivative by $j=1$ in
(21). The vector $d$ obtained by projection to $M_{T,j}<\delta$
is real, physically odd about $c$, and differs from $g$ in norm
by ${\rm poly}(N)e^{-\nu N}$ for some fixed $\nu=\nu(\delta)>0$.
Indeed $H\ge M_{T,j}$ and the remaining exponential controls all
fixed energy powers. No regularity of the **projected** vector as an
$L^4$ function is claimed.

If all the odd slit packets in §14 were additive, each such $d$
would be additive at its own plane. To see the density statement,
take the two polarization coefficients separately and first restrict
to compact positive mass and transverse windows. The scalar normal
coefficients are even in $q$. Finite tensor products of transverse
and mass tests with Fourier transforms of even compact smooth normal
functions are dense there, with the shell norm $dq/(2E)$.
Indeed approximate first by compact smooth momentum tests, then
truncate their Schwartz inverse transforms. The nonzero-integral
restriction on the normal test is harmless by taking differences.
Increasing the windows gives the assertion by norm convergence.
For complex labels use the complexification and take the real part
of the final additive approximation.

## 19. Three separated axes force a nonadditive odd packet

In fixed units put $n=(1,1,1)/\sqrt3$, $D=12\sqrt3 N$.
Take the Gaussian of §18 and multiply it by a smooth nonnegative
even cutoff equal to one for $|t|<N/2$ and vanishing at $|t|\ge N$.
Normalize to integral one. Its difference from the full Gaussian is
$O({\rm poly}(N)e^{-cN})$ in every fixed Schwartz seminorm with
absolute $c>0$. Denote this compact time smear by $h_N^{\rm loc}$.
All supports below use this same compact time smear. Let
$\xi,\zeta$ be orthogonal unit tangential axes perpendicular to $n$.
The three real time-odd Hermitian probes are as follows.

* $W$ is the spatial curl
  $\partial_\xi T_{0\zeta}-\partial_\zeta T_{0\xi}$, smeared with a
  product of a nonnegative smooth longitudinal bump of unit integral
  and a real smooth transverse bump of nonzero integral in a unit ball
  centered at the origin.
* $B$ is its translate by $D n$, with no extra derivative.
* $A$ is $T_{0j}$ integrated against a smooth compact spatial curl
  equal to $n$ on the ball of radius $3N$ and supported inside the
  ball of radius $4N$. For example take
  $\nabla\times[\tfrac12\chi(|x|/N)\,n\times x]$ with the indicated
  plateau.

Both $W$ and $A$ are sums of the Cartesian terms in (25), by
antisymmetry for $W$ and integration by parts for $A$. The choice
of $n$ uses only linear combinations of continuum tensor components.
For each Cartesian axis all planes with $6N<c<6N+1$ separate
both $W,A$ in the strict left wedge from $B$ in the strict right
wedge. No rotated fine torus is used.

Write $g_W,g_A,g_B$ for $i$ times the corresponding vacuum vectors
with the full Gaussian time profile. Their fourth norms are polynomial
in $N$ by (21). The respective errors compared with the compact
profiles have exponentially small norms even with any fixed energy
weights. This follows by the polynomial field bounds on the omitted
test tails. Use the smaller of this rate and the mass-tail rate of
§18 as $\nu$, with fixed slack.

Assume for contradiction that all the odd packets of §14 are additive.
In (24) use $A,B$ as probes. Decompose $g_W$ into the curls
of (25), each using (26) with its own normal. Apply (24) to each
such $g$ with the corresponding odd low-mass $d$ at that plane,
then integrate and sum. All errors are uniform in the averaging
interval by the polynomial seminorm bounds. The choice of an additive
approximation does not have to be measurable in $c$, since (24)
after estimation uses only physical functions continuous in $c$.
Now reverse the roles of $A,W$, decomposing $g_A$ instead. In
both cases the ordinary probability product is exactly the same.
Replacing the target Gaussian by the compact smear in the physical
matrix element costs an additional exponentially small error by the
energy estimates. Thus

$$
 \begin{split}
 \mathbb E[g_A g_B g_W]&=-\operatorname{Im}\langle A\Omega,BW\Omega\rangle
                                    +O({\rm poly}(N)e^{-2\gamma N}),\\
 \mathbb E[g_W g_B g_A]&=-\operatorname{Im}\langle W\Omega,BA\Omega\rangle
                                    +O({\rm poly}(N)e^{-2\gamma N}).
 \end{split}
$$

The two imaginary parts are opposite by symmetry of $B$. The
spatial charge commutator and spacelike locality, now in direction
$n$, imply

$$
   \left|\langle(\partial_n W)\Omega,B\Omega\rangle\right|
       =2\left|\operatorname{Im}\langle A\Omega,BW\Omega\rangle\right|
                       \le {\rm poly}(N)e^{-2\gamma N}.
 \tag{27}
$$

The spatial plateau covers the causal shadow of $W$ throughout
the support of $A$. The equality uses no choice of equal-time
contact prescription for products of unbounded lattice fields.

There is a signed lower estimate for the left side. Resolve momentum
as $q n+k$ and put $\mu^2=s+|k|^2$. The transverse curl of the
momentum density has squared coefficient $\tfrac12 s(E^2-s)|k|^2$
on spin two, zero on scalar and null components. Indeed the curled
axis is orthogonal to the full spatial momentum. Contracting the
$0u,0u$ massive projector gives $s^2(E^2/s-1)/2$ since the
temporal rest projection has squared length $E^2/s-1$.
The $-s$ term distinguishes this momentum reading from the
spatial stress.

At spacelike displacement $d=D+O(1)$, $|t|<2N$, the normal
Fourier transform of $1/(2E)$ with time factor $e^{-itE}$ is
a positive constant times $K_0(\mu\sqrt{d^2-t^2})$. Thus the
$E^2-s$ factor gives

$$
           (-\partial_t^2-s)K_0(\mu\sqrt{d^2-t^2}).
$$

Its derivative in $d$ has strictly positive sign for $s>0$.
Indeed put $r=\sqrt{d^2-t^2}$, $\lambda=\mu\cosh u$ and use
$K_0(\mu r)=\int_0^\infty e^{-\lambda r}\,du$. The positive
integrand for the negative of the last display is

$$
 e^{-\lambda r}\big(s+\lambda/r+
            \lambda t^2/r^3+\lambda^2t^2/r^2\big).
$$

It decreases strictly with $d>0$. The overall sign of the physical
derivative depends on which letter is moved and disappears in (27).

Take $0<\mu_*<2\gamma/(12\sqrt3)$ and restrict to a compact
positive-weight window with $s>0$, $k\ne0$, $\mu<\mu_*$, on
which the transverse test has nonzero Fourier transform. Such a window
exists by the zero-edge premise. For the derivative, keep only the
term from differentiating the exponential times $s$ and integrate
over $0<u<N^{-1/2}$. All other factors have the same sign, including
the nonnegative time and longitudinal smearings of unit integral.
This gives a lower bound

$$
             c_* N^{-1/2} e^{-12\sqrt3\mu_* N}
$$

with $c_*>0$ depending on the fixed window. It contradicts (27).
Every test geometry and Gaussian approximation is fixed before the
physical limits. Increase $N$ only afterwards.

This argument needs at most one plane at a time in (23), so the far
antipode issue of §13 is avoided. It is an obstruction to an additive
description of all odd packets. The hypothesis on the moment estimates
is separate from algebraic crossing. In particular a finite-cutoff
formal factorization into two gauge curvatures was never used as a
two-particle Hilbert decomposition on the Wilson trajectory.

## 20. What the odd-packet conclusion gives

The argument is quantitative at fixed $N,\delta$. It would still
give (27) if every projected vector $d$ used in (26) were within
$e^{-\nu N}$ of the additive span, by using real additive approximants
in (22). Thus for all sufficiently large $N$ some member of that
family has distance at least $e^{-\nu N}$ in these unnormalized units.
The onset in $N$ depends on the unknown weight in the lower-bound
window. There is no uniform relative estimate as $\delta$ decreases.

By the density argument in §18 there is also a compact-profile odd
packet in a positive mass annulus outside the additive closure. One can
keep the nonzero integral and the fixed high-dyad lower estimates of
[touching halves §§2–5](touching-halves.md). For example take a
nonadditive tensor-product packet on this annulus, fix its transverse
and mass test, and add an arbitrarily small nonzero multiple of its
real even normal profile to a fixed smooth even unit-scale profile
with positive integral. At most one coefficient can give an additive
vector. Choose the coefficient small enough to preserve a fixed
positive Fourier lower bound near zero, the required upper decay bounds
and the normalization comparison. This can enlarge the spatial support
of the profile. It does not show nonadditivity for a prescribed unit
slit, nor does it quantify the conditional interaction after the
**whole** perpendicular walls have been supplied to both arms.

The gap remains open. In particular this obstruction can also occur
for a gapless field, as §§2–5 demonstrate. It identifies a necessary
failure of unconditioned additivity if the stated Wilson matching,
moment, energy, locality and charge inputs hold and the positive-mass
spin-two edge is zero.

## 21. A direct test of the interaction after conditioning on the complete walls

This is a stronger route for the actual Wilson law. It uses the two
physical currents of §19, the curl identity (25) and even-profile
synthesis (26). It is independent of the operator lifting and phase
arguments in §§8–17. The core of the argument is a signed sum of
Euclidean-time measurements whose continuation on the perpendicular
wall has a definite parity at low transverse frequency.

For each Cartesian plane and its spatial antipode use the notation of
[joint slit loss §1](joint-slit-loss.md). Thus $Z$ consists of both
**complete** perpendicular walls at every Euclidean time, $L,R$ are
the two private half-histories, and

$$
  \mathcal K=(1-\mathbb E[\,\cdot\mid Z,L])
             (1-\mathbb E[\,\cdot\mid Z,R])
$$

is the orthogonal projection onto the conditionally centered
interaction. The two projections commute by independence given $Z$.
In this section $\mathcal K$ denotes this projection, not an
inserted transfer kernel. It kills every additive sum of private
readings even when both terms depend on every wall coordinate.

Under the inputs below, suppose the positive-mass spin-two support
accumulates at zero. Then for each $\delta>0$ **some reflection-odd
shear packet** with $0<m,\ M_{T,j}<\delta$ has nonzero
$\|\mathcal K w\|$ in a common limiting realization. Both shear
families are tested. This is stronger than nonadditivity without the
walls. There is still no uniform fraction of the norm in this
interaction as the mass window varies.

The inputs for this route are as follows.

* Use the original Wilson measure, both reflections, the two-cut
  spatial and temporal kernel realizations, the separated continuum
  stress moments and their analytic heat representations on one
  common extraction. Include all stress components used in the
  coordinate orientations below, with the usual Wick phases.
  Use the translation cone, Euclidean covariance, polynomial energy
  bounds for fixed smeared stress products, spacelike locality,
  the local spatial-translation charge commutator and the stress
  projectors as in §§8 and 19. Require separated moments through
  the four-point functions used in the reflection bounds, with no
  equal-point limit.
* For every required literal Euclidean momentum density $T^E_{4i}$
  assume a uniform eighth norm of its conditional expectation on the
  full exterior of a fixed unit ball about the insertion, in the
  ordered upper limit. Uniformity includes spatial and temporal
  translations at each fixed geometry. This is the exterior version
  of the proposed moment input in §16. Under
  [growing bridges §§6–10, (23)](growing-bridges.md) and the
  strengthened source hypotheses there, the adjacent supremum and
  first norm give eighth power at most
  $\exp(-(D_{\rm jet}-33)s_k+o(s_k))$ for the adjacent increments.
  Take a fixed $D_{\rm jet}>33$, then telescope. The YM Codex analysis
  suggested the moment interpolation and checked the exterior version
  in [the source analysis §5, (G)](bridge-markers.md).
  It must apply to the actual
  chosen mixed stress components with their common normalization.
  Conditioning on any smaller raw data set contracts this moment.
* Use the one-slice conclusion for the corresponding fixed single
  stress vectors when reading the final packet as an actual time-zero
  observation. The calculation itself uses the two time cuts $X,Y$
  at $0$ and the antipode. One can state it there without replacing
  both by the single cut. The temporal prediction of a fixed
  positive-time stress is exactly its inserted two-cut vector
  before passing to the limits.
  For the replacement of $g$ in §27 it suffices to have the
  one-slice realization on the closed spatial stress span. The
  curl kills the apex, and on positive energy conservation determines
  the temporal components from the spatial ones. Equivalently use
  [the shell density argument §9](low-mass-localization.md).
  No one-slice rate divided by a native step is required.

The moment input concerns a fixed clearance from a literal insertion,
not an ordinary moment of that insertion. No hypothesis about the
probability of a specially chosen wall is needed.

## 22. One multiplier with Euclidean and real-time representations

Fix momentum units. Take
$\lambda=\min(\delta/100,1/100)>0$ and a large positive length $N$.
Define on $\operatorname{Re}z>0$

$$
 f_N(z)=e^{N\lambda-N\sqrt{\lambda^2+z^2}},
 \tag{28}
$$

choosing the square root positive for positive $z$. At $E\ge\delta$
this is at most $e^{-N(\delta-\lambda)}$, with a spare fixed
exponential in energy obtainable by factoring out $f_1(E)$. On the
imaginary axis it is real and even for $|p|<\lambda$, with modulus
at most $e^{N\lambda}$ everywhere in the boundary value. Two
representations of precisely this multiplier will be used.

First it is the Laplace transform of a **real signed measure** supported
at Euclidean times $t\ge N$,

$$
 d\nu_N(t)=e^{N\lambda}
 \left(\delta_N(dt)-
 {\bf1}_{t>N}\frac{\lambda N J_1(\lambda\sqrt{t^2-N^2})}
                            {\sqrt{t^2-N^2}}\,dt\right),\qquad
 \|\nu_N\|_{\rm TV}\le {\rm poly}(N)e^{N\lambda}.
 \tag{29}
$$

For a verification, $J_0(\lambda\sqrt{t^2-N^2}){\bf1}_{t>N}$
solves the $1+1$ Klein–Gordon equation in $t,N$ for $N>0$,
including the characteristic boundary in the distributional sense.
The Bessel equation gives the interior equality and the characteristic
delta terms vanish because the boundary value is constant. Laplace
transform in $t$ gives the decaying solution in $N$ proportional
to $e^{-N\sqrt{\lambda^2+z^2}}$. At $N=0$ its value is
$1/\sqrt{\lambda^2+z^2}$, by the angular integral of $J_0$.
Apply $-\partial_N$ and multiply by $e^{N\lambda}$.

The change of variable $r=\sqrt{t^2-N^2}$ in the variation integral
uses $|J_1(v)|\le C\min(v,v^{-1/2})$. The first bound follows by the
series at zero. For large $v$, in the differentiated angular
integral of $J_0$ remove arcs of size $v^{-1/2}$ at the stationary
points and integrate by parts once on the remainder. Thus the
boundary Fourier transform of (29) is an ordinary bounded function.

Second, on real energies $f_N$ is the Fourier transform of a
nonnegative even probability density $h_N(\tau)$ in real time.
Indeed the identity

$$
 e^{-N\sqrt{\lambda^2+E^2}}=
 \frac{N}{2\sqrt\pi}\int_0^\infty u^{-3/2}
      e^{-N^2/(4u)} e^{-u(\lambda^2+E^2)}\,du
$$

follows by the Gaussian integral. It realizes $h_N$ as a mixture
of the positive normalized heat densities of variance $2u$, with
the restoring factor $e^{N\lambda}$. For $|p|<\lambda$,
$\int e^{p\tau}h_N(\tau)d\tau=f_N(ip)$.
Replace $h_N$ by $h_N^{\rm loc}$, multiplying by a smooth even
cutoff equal to one up to $40N$ in absolute value and zero from
$50N$ onwards, then normalizing. This has the following two bounds:

$$
 \begin{split}
 \|h_N-h_N^{\rm loc}\|_{\mathcal S,k}
      &\le C_{k,\lambda}{\rm poly}(N)e^{-8\lambda N},\\
 \sup_{|p|\le\lambda/4}
 \left| f_N(ip)-\int e^{p\tau} h_N^{\rm loc}(\tau)d\tau\right|
      &\le C_\lambda e^{-9\lambda N}.
 \end{split}
 \tag{30}
$$

Here $k$ is any fixed Schwartz seminorm.

For the first bound, the $j$-th derivative of a component heat
density is bounded by $C_j u^{-j/2}$ times a heat density of
variance $4u$. Integrate its absolute value against
$e^{\lambda|\tau|/2}$ in the mixture. The factor
$2 e^{\lambda^2 u/2}$ is absorbed by $e^{-\lambda^2 u}$.
All fixed derivative orders therefore cost at most
$C_{j,\lambda}{\rm poly}(N)e^{N\lambda}$.
On the omitted tail use part of the exponential weight to pay for
any fixed polynomial and one more derivative for a supremum.
For the second bound use the same moment of the positive density
and $e^{-(\lambda/4)40N}$ on the tail. The normalization error
is $O(e^{-19\lambda N})$ before multiplication by the moment.

The gap $\lambda$ on the imaginary frequency axis is a property of
this test. It is not a mass hypothesis. In particular (28) avoids
equating large longitudinal momentum at fixed invariant mass with
a short-distance scale.

## 23. Center each half-source on the true walls

Use the spatial probes of §19 with the following enlarged geometry.
The unit direction is $n=(1,1,1)/\sqrt3$. Take the spatial charge
profile $A$ equal to $n$ on the ball of radius $110N$ and a
smooth compact curl supported inside radius $120N$. Take $W$ to
be the same transverse spatial curl of $T_{0i}$ with a unit-scale
smear at zero. Its translate $B$ is displaced by
$D n$, $D=1000\sqrt3 N$. For any Cartesian axis and
$500N<c<500N+1$, the spatial supports of $A,W$ are on the
left and that of $B$ on the right, with at least $370N$ of
spatial clearance on the large tails. The real-time probes use
$h_N^{\rm loc}$ from (30). They are spacelike separated left
versus right. The charge plateau contains the causal shadow of $W$.

For each spatial test $J=A,W,B$, let $F_J^+$ denote the
Euclidean momentum-density measurement with time weights (29).
Choose its common real Wick convention so its vacuum vector is
$g_J=i f_N(H) J(0)\Omega$, with $J(0)$ denoting the spatial
field as a vacuum distribution. Equivalently fix the common sign
of the real Euclidean component representing $iT_{0i}$. Put
$F_J^-=\Theta_t F_J^+$. The time reflection **reverses the
sign** of the Euclidean mixed component. Define

$$
  H_J=(F_J^++F_J^-)/2,\quad G_J=\mathbb E[F_J^+\mid X,Y],
  \quad U_J=\mathbb E[H_J\mid Z,X,Y],\quad
  M_J=\mathbb E[H_J\mid Z].
 \tag{31}
$$

The two time cuts $X,Y$ are those in (12), and $Z$ retains all
times on the two perpendicular walls.

At first take finite time and space quadratures of bounded physical
extent, with $N$ fixed, then take the ordered limits and improve
the quadratures. The period is made large enough to keep all positive
times away from the time antipode. One can truncate the variation in
(29) to any tolerance and apply the estimates before removing this
truncation. In particular the $L^8$ input gives

$$
  \|G_J\|_8+\|U_J\|_8+\|M_J\|_8
                         \le {\rm poly}(N)e^{\lambda N}
 \tag{32}
$$

in the limiting bounds, since each conditioning set is separated
from every inserted point by a fixed unit clearance. The estimate
also bounds truncation errors by the omitted variation times a
polynomial. For quadrature refinement on a bounded time range,
positive-time $G_J$ converge in $L^2$ by their separated Gram
and thus in $L^4$ by (32). We do not need convergence of the
other conditional estimators at individual continuum times.

The full-wall mean has a much smaller second norm. Its squared norm
is the reflected Gram in the spatial direction, by the Markov property
at the two spatial cuts. In that orientation Euclidean time $t$
is an ordinary tangential coordinate. The translation multiplier
of $H_J$ is, up to convention,

$$
            \tfrac12\big(f_N(ip_t)-f_N(-ip_t)\big).
$$

It vanishes for $|p_t|<\lambda$. For $|p_t|\ge\lambda$ its
size is at most $e^{\lambda N}$, but the normal heat leg is at
least $370N$ and its energy is at least $|p_t|$. Keep one unit
of heat for the point norm. This gives

$$
  \|M_J\|_2\le {\rm poly}(N)e^{-360\lambda N},\qquad
  \|M_J\|_4\le {\rm poly}(N)e^{-110\lambda N}.
 \tag{33}
$$

The second statement interpolates with (32). The spectral assertion
is made only after the physical limits at each fixed quadrature.

## 24. Conditional joint gain tested by a three-point function

For $J=A$ or $W$, $U_J$ depends on the left cut readings and
$Z$, and $U_B$ on the right readings and $Z$. This is exact
at finite cutoff, including the private normal bonds. The two
histories are independent given $Z$, and remain so after
conditioning in addition on their respective $X,Y$ readings.
Therefore

$$
  D_{JB}=(U_J-M_J)(U_B-M_B),\qquad \mathcal K D_{JB}=D_{JB},\qquad
  \|D_{JB}\|_2\le {\rm poly}(N)e^{2\lambda N}.
 \tag{34}
$$

For an arbitrary real two-cut variable $g$ with polynomial norm,

$$
 \left|\mathbb E[g H_J H_B]\right|
   \le \|\mathcal K g\|\,{\rm poly}(N)e^{2\lambda N}
                         +{\rm poly}(N)e^{-100\lambda N}.
 \tag{35}
$$

Indeed the raw product may be replaced by $U_J U_B$ in the
pairing by the two conditional independences. Subtract (34) and
use Hölder with (32)–(33). In particular (35) requires no uniform
ordinary moment of a raw product at an insertion point. The
conditioned product with the means removed is a test of the actual
skew interaction on an odd target. One may use its odd part there.

Apply the spatial curl decomposition (25) and (26) with
$500N<c<500N+1$, now to the target $g_W$ if $J=A$, and to
$g_A$ if $J=W$. In each term use $g=i f_N(H)C_{j\ell}(f_c)\Omega$.
This is a fixed physical vector of polynomial norm. The time
derivative in the curl acts on the vacuum by a factor $iH$, so
no raw time derivative estimate enters. Real cut coordinates follow
by time parity. Let $d$ retain $M_{T,j}<\delta$. It is odd
about the corresponding plane and

$$
                 \|g-d\|\le {\rm poly}(N)e^{-95\lambda N}.
$$

Suppose every indicated odd packet has zero interaction $\mathcal K$
at its own plane. Then $\mathcal Kd=0$ by §18 and
$\|\mathcal K g\|\le\|g-d\|$. It suffices below even to have
$\|\mathcal Kd\|\le e^{-12\lambda N}$ for the projected terms
of this synthesis. Equation (35) is applied one plane at a time.
The product pairing on its left is independent of the plane. At
each fixed quadrature its norm as a functional of the two-cut
variable is bounded by (32), using any one separating plane. Thus
(26) can be integrated in the limiting vector norm, or first summed
on finite quadratures. No limiting measurability in the plane of
a chosen conditional optimizer is needed.

After this synthesis the two targets are precisely $G_W,G_A$.
By the time Markov property and reflection, for $J'$ the other
one of $W,A$,

$$
  2\mathbb E[G_{J'} H_J H_B]=
    \mathbb E[F_{J'}^- F_J^+ F_B^+]
                     +\mathbb E[G_{J'} G_J G_B].
 \tag{36}
$$

To see this expand the two signs. Same signs give two equal terms,
and the two opposite-sign terms factor given $X,Y$. In the
same-sign term place the source of the target in the other arm.
All equalities hold at fixed regulator first. The same-sign
insertions $J,B$ are spatially separated, although their
Euclidean times can coincide. The triple of predictions is an
ordinary commuting product, identical in both orders. By (35)
and subtraction,

$$
 \left| \mathbb E[F_W^- F_A^+ F_B^+]
              -\mathbb E[F_A^- F_W^+ F_B^+] \right|
                 \le {\rm poly}(N)e^{-10\lambda N}.
 \tag{37}
$$

Here and below the three-point values mean their separated physical
limits with (29). One does not multiply the error in replacing a
target by its time-cut approximation by a bare insertion variance.

## 25. Rotate only the distant insertion

In the first term of (37) first freeze the two Euclidean times in
$F_W^-,F_A^+$. They have opposite signs and are separated by at
least $2N$. Use one Cartesian normal and one separating plane of
§23. In this direction the pair gives a spatial reflection vector
of norm bounded by a polynomial in $N$ uniformly in those times,
before their variation weights. For detail the squared norm uses
four points with mutual Euclidean separations at least one, since
the reflected pair is on the other side of a wide gap. For any
four such points there is a Euclidean time direction on which all
six differences project to length at least a fixed positive number.
The union of six sufficiently small equatorial bands on the unit
sphere has measure less than one. Rotate the tensor components in
the continuum and use the fixed positive heat gaps and the
polynomial field bounds. The spatial test integrals cost at most
a polynomial. This also supplies a uniform separated bound when
removing the time truncations in (29).

For a test point of $B$ keep one unit of spatial heat for the
vacuum norm and at least $360N$ for the tangential momentum $p_t$.
The correlation as a function of its Euclidean time $t_B$ is
analytic for $|\operatorname{Im}t_B|<360N$ by this cone bound.
Compare its average with (29) to its value at $t_B=i\tau$ averaged
with the compact $h_N^{\rm loc}$. On $|p_t|\le\lambda/4$ the
difference of the multipliers is at most $C e^{-9\lambda N}$ by
(30). On the complementary frequencies it is at most
$e^{N\lambda}+e^{50N|p_t|}$, more than paid for by
$e^{-360N|p_t|}$. Cauchy with the spatial norms now bounds the
substitution error by ${\rm poly}(N)e^{-9\lambda N}$ before the
other two time averages, and by ${\rm poly}(N)e^{-7\lambda N}$
after their total variations.

At $t_B=0$ the ordinary time ordering has $B$ between the two
other Euclidean fields. On a real neighborhood its analytic time
expression therefore agrees with that spatial representation.
Continue to the indicated imaginary times. The opposite outer
heat legs of length at least $N$ permit the continuation in the
time description, with the middle field interpreted by its
energy-band bounds. Integrating the two outer time measures gives

$$
  \mathbb E[F_W^- F_A^+ F_B^+]
      =\langle g_W,i B^{\rm loc}g_A\rangle
                +O({\rm poly}(N)e^{-7\lambda N}),
 \tag{38}
$$

up to the common Wick sign. The compact real-time smear is even, so
reversal of the sign of $\tau$ is immaterial. The reflected mixed
component on the negative arm supplies the bra of $g_W$, including
complex conjugation. The same proof with $W,A$ interchanged works
in the second term. Only the distant insertion has crossed between
the spatial and temporal descriptions. In particular no analytic
continuation of an arbitrary conditional half-function was used.

By (30) the two $g$'s can now be replaced by $iW^{\rm loc}\Omega$
and $iA^{\rm loc}\Omega$ at cost
${\rm poly}(N)e^{-8\lambda N}$ by fixed energy estimates. Subtract
the two orders. Up to the immaterial sign, their difference is
$i\langle\Omega,[W^{\rm loc},A^{\rm loc}]B^{\rm loc}\Omega\rangle$
by spacelike commutation with $B^{\rm loc}$. Hence (37) would give

$$
 \left|\langle(\partial_n W^{\rm loc})\Omega,
                               B^{\rm loc}\Omega\rangle\right|
                   \le {\rm poly}(N)e^{-7\lambda N}.
 \tag{39}
$$

Here the local translation charge was used on its exact plateau.

## 26. Consequence for the full-wall conditional problem

The signed spectral estimate after (27) now applies directly with
$D=1000\sqrt3 N$ and $|t|\le100N$. Both real-time smearings are
nonnegative, compact and normalized. On any fixed positive-weight
window $m>0,\ |k|>0,\ \sqrt{s+|k|^2}<\mu_*$, with the transverse
profile nonzero, the derivative of the positive Bessel integrand gives
a lower bound

$$
                 c_* N^{-1/2} e^{-1000\sqrt3\,\mu_* N}
$$

for the left side of (39), with no cancellation from the rest.
Choose $0<\mu_*<\lambda/(1000\sqrt3)$, then choose the fixed
window using the zero-edge premise. For sufficiently large $N$
this contradicts (39). Thus at least one of the projected terms
in §24 has interaction norm exceeding $e^{-12\lambda N}$ in its
unnormalized units. One can also use finite quadratures of (26)
with sufficiently small fixed errors before applying this conclusion.

Density as in §§18 and 20 gives a positive-mass annular packet of one
of the two shears with nonzero conditional interaction at its own
plane. The nonzero profile integral can be preserved by a small
perturbation as in §20. A shared raw wall multiplication, an
arbitrarily large cancelling pair and even additive functions using
all wall coordinates are annihilated by $\mathcal K$. Thus the
conditional conclusion concerns genuinely joint readings. It is
compatible with the Gaussian Maxwell example.

This argument has no lower bound for the relative interaction
uniform in the mass window. The constant $c_*$, and hence the
threshold in $N$, can depend on arbitrarily small spectral
weight. The obstruction does not by itself provide the persistence
relative to the full packet norm needed for the near-unit singular
values in [joint slit loss §§2–3](joint-slit-loss.md). The Yang–Mills
gap remains open.

The normal-profile density here allows compact profiles of arbitrary
fixed physical width. It cannot be restricted by density to a
prescribed slit of width two. At positive $M_T$, convergence in
$L^2(dq/E)$ implies distributional convergence of the inverse
transforms, by Cauchy against $\int E|\widehat\phi|^2\,dq$ for a
smooth compact $\phi$. A common closed support interval is therefore
preserved. The packet perturbation of §20 keeps the Fourier bounds
for the touching-halves argument, but need not keep that interval.

## 27. The measured pair itself can be made slow

The full-packet norm in (39) need not control a small interaction
relative to that norm. A different choice of response does yield two
conditionally persistent directions. Use **the test pair in (34)**,
and expose the two sides of an increasing central interval in ordinary
Euclidean time. The resulting directions concern a moving pair of
slices. They are not claimed to be two modes of a single slice.

First retain the size of the witness. By (36)–(39) and the signed
lower bound of §26, for all sufficiently large fixed $N$ some
choice of $J=A$ or $W$, Cartesian axis, plane $c$, and real
odd $g$ from the synthesis of the other letter satisfies

$$
  |\langle g,D_{JB}\rangle|\ \ge\ {\rm poly}(N)^{-1}
                  c_* N^{-1/2} e^{-1000\sqrt3\,\mu_* N}
 \tag{40}
$$

up to a fixed factor. Indeed first bound the larger of the two left
sides of (36) below by half their difference. Integrate (26) with
its probability weights and use the finite number of Cartesian terms.
The centering errors in (35) have the stated smaller order. All
polynomial factors in this argument refer to the unnormalized tests
used above. Use $\mu_*<\lambda/(1000\sqrt3)$ with strict slack.

One may fix sufficiently accurate **finite** quadratures at each
$N$ before selecting the witness. The omitted variation in (29)
can be made arbitrarily small at this fixed $N$, retaining the
total variation bound. The temporal prediction norms and spatial
wall norms converge under refinement by their respective reflected
Grams. The pairings in (36) have the same limits by (32) and the
separated three-point functions. Choose the quadratures also fine
enough for (33), allowing for example its last exponent to be
reduced to $90$. The normal synthesis can first be approximated
in norm to any required accuracy, by (32) and conditioning the two
insertions on the cuts and one separating pair of walls. Thus no
continuum function of arbitrarily many bare time readings is needed.

Take $g$ in its **one-slice** realization on $X=X_0$ using
the one-slice hypothesis in §21. Approximation of such vectors has a
uniform cost in the pairing at fixed $N$ by (32). In (34) now
condition the two private factors on $Z,X_0$ only. This preserves
the pairing in (40), since the extra variables in the two slots
are independent given $Z,X_0$ and $g$ is measurable there.
Take the spatially odd part of the resulting product. The witness
$g$ is odd, so again the pairing is unchanged. With the reflection
identification of the two private halves let $u_0,v_0$ be the
two centered row functions, $v_0$ obtained from the right one by
reflection. At $Z$ the odd product is

$$
  D_0(x,x')=\tfrac12\big(u_0(x)v_0(x')-v_0(x)u_0(x')\big).
$$

Since $\|g\|$ is polynomial, (40) implies
$\|D_0\|\ge e^{-2\lambda N}$ on the relevant fine and period
tails, or a further common extraction of them. All the following
comparisons can be made at the finite cutoff on such tails.

## 28. Two simultaneous directions and the true wall weighting

For each mesh $0\le h\le N/2$ take the same predictions $u_h,v_h$
from each half's time pair $(-h,h)$, with $Z$ still fixed and
the same wall means subtracted. These are predictions of the same
two fixed sources, all of whose times satisfy $|t|\ge N$.
Let $D_h$ be their odd product as above and
$p_h(Z)=\|D_h\|^2_{Z}$, $P_h=\mathbb E_Z p_h(Z)$.
For $0\le h'\le h$ the conditional expectation $T_{h',h}$ from
the pair at $h$ onto the pair at $h'$ under the true single
private history has

$$
  T_{h',h}u_h=u_{h'},\qquad T_{h',h}v_h=v_{h'},\qquad
                  T_{h',h}^{\otimes2}D_h=D_{h'} .
 \tag{41}
$$

The two cuts at $\pm h$ separate the central time interval from
the sources by the Wilson plaquettes at fixed $Z$. This proves
(41) including $h'=0$. No time homogeneity in a prescribed wall
background is used. It also proves $p_h(Z),P_h$ are nondecreasing.
The upper estimate (32) holds uniformly for all these conditioning
sets because each avoids the same unit hole about any inserted
point. Thus at large $N$,

$$
 e^{-4\lambda N}\le P_0\le P_h\le e^{6\lambda N},\qquad
                 \log P_{N/2}-\log P_0\le10\lambda N .
 \tag{42}
$$

Round $N/2$ down on meshes where necessary.

At $p_h(Z)>0$ the two centered rows at $h$ span a real
two-dimensional space $E_h(Z)$. For any orthonormal basis there,
the Gram matrix of its images under $T_{h',h}$ has determinant
$p_{h'}(Z)/p_h(Z)$, by the exterior square of (41). Both
eigenvalues are at most one. Every unit direction $e$ in this
**same space** therefore satisfies

$$
  1-\|T_{h',h}e\|_Z^2\le 1-p_{h'}(Z)/p_h(Z).
 \tag{43}
$$

Let $a\le T\le N/8$ in mesh units of physical length, with $a$
the spacing. Average the two log differences of $P_h$ at lags
$a,T$ over $N/4\le h\le N/2$. By monotonicity and (42) their
averages are at most $C\lambda a,C\lambda T$, respectively.
Indeed a mesh increment of $\log P$ is counted at most $T/a$
times in the second sum. Minimize the sum of the two differences
divided by their lags to obtain a common $h$ with both bounds
up to a fixed factor. For this $h$ use the probability

$$
               d\pi_h(Z)=p_h(Z)\,dP_Z/P_h .
$$

Then the mean of the right side of (43) is exactly
$1-P_{h'}/P_h\le \log P_h-\log P_{h'}$. This gives

$$
 \begin{split}
 \mathbb E_{\pi_h}\sup_{e\in E_h,\,\|e\|_Z=1}
                (1-\|T_{h-a,h}e\|_Z^2)&\le C\lambda a,\\
 \mathbb E_{\pi_h}\sup_{\substack{h-T\le h'\le h\\
                                    e\in E_h,\,\|e\|_Z=1}}
                (1-\|T_{h',h}e\|_Z^2)&\le C\lambda T.
 \end{split}
 \tag{44}
$$

## 29. Scope of the persistence result

Take, for example, $T=\lambda^{-1/2}$ in the reference units and
$N$ sufficiently large depending on $\lambda$ and the unknown
spectral weight used in (40). The second error in (44) tends to zero
while the time window grows. The two directions are built from
conditional predictions of separated **raw stress probes**, with
the original wall law weighted by their squared exterior product.
This yields a small relative loss for the observed two-direction
space even though the lower bound on $\|\mathcal K g\|/\|g\|$
may be small. The selected $h$ can depend on the regulator. The
first bound is a finite-cutoff telescope, with no division by a
one-slice convergence error. In particular the independent heat
inequality of [joint slit loss (16)](joint-slit-loss.md) gives
an averaged sum of squared smoothed gradients at most
$C b\lambda a$ in each of these normalized modes on the moving
pair, with $b=\beta/3$, heating the private links only. It applies
since the pair at $h-a$ is disjoint from the heated pair and its
prediction error is (43).

The two times are separated by $2h$, a macroscopic interval on
this construction. These two modes might use one direction at each
end of the interval. Equation (44) does not by itself give two
persistent modes on one time slice or a lower bound uniform in
ordinary, unweighted wall probability. The elementary Gaussian
controls remain gapless. A physical gap argument would still have
to control these interacting responses.

## 30. A one-time consequence with the other time pinned

There is a useful exact distinction between duplicating a channel
at two times and retaining a common channel on both. Use the same
$h$ as in (44), the actual wall-weighted law $\pi_h$, and
write $l=X_{-h}, r=X_h$ in one private history. At fixed $Z$
put $C_l,C_r$ for conditional projections onto those individual
times. Fix $0<\epsilon<1/2$.

If on a set of $\pi_h$-weight at least $1/3$ both
$\|(1-C_l)|_{E_h}\|^2,\|(1-C_r)|_{E_h}\|^2<\epsilon$, the two
dimensional space $C_l E_h$ consists of genuine centered one-time
directions readable from $r$ with squared relative prediction
error at most $4\epsilon/(1-\epsilon)$. Indeed for every
$e\in E_h$, $\|C_l e\|^2\ge(1-\epsilon)\|e\|^2$ and
$\|C_l e-C_r e\|\le2\sqrt\epsilon\|e\|$. Here the only pins are
the two original spatial walls.

Otherwise, after a possible time reversal there is a set $S$ of
weight at least $1/3$ and a measurable unit vector $e_Z\in E_h$
with $\|(1-C_r)e_Z\|^2\ge\epsilon$. Choose a maximizing
eigenvector on the two-dimensional space at each $Z$.
Pin the private $r$ as well as $Z$. Put

$$
  \tau(Z,r)=\operatorname{Var}(e_Z\mid Z,r),\qquad
  u_{Z,r}(l)=(e_Z(l,r)-C_r e_Z(r))/\sqrt{\tau(Z,r)}
$$

where the denominator is nonzero. Use the probability proportional
to ${\bf1}_S\,\tau(Z,r)\,d\pi_h(Z)\,dP_Z(r)$, whose normalizing
integral is at least $\epsilon/3$.

At $0<t\le T$, predicting $e_Z$ from $X_{-h+t}$ and $r$
has no greater error than predicting it from the pair at $h-t$.
Indeed supply $r$ to the latter predictor. On the actual conditional
circle $X_{-h+t},r$ then screen $X_{h-t}$ from $l$ by the
temporal Markov property. Subtract the known mean at $r$. Thus
at fixed $Z$

$$
 \int \tau(Z,r)
   \left(1-\|\mathbb E[u_{Z,r}\mid Z,r,X_{-h+t}]\|_{Z,r}^2\right)
                                                     \,dP_Z(r)
                         \le 1-p_{h-t}(Z)/p_h(Z) .
$$

The conditional one-time error is nondecreasing in $t$, since the
fixed pin opens the temporal circle. By (44) the two errors at
$t=a,T$ in the new probability are at most $C\lambda a/\epsilon$
and $C\lambda T/\epsilon$. For example take
$\epsilon=\sqrt{\lambda T}$. This yields either two one-time
directions at opposite times given the walls, or a persistent
one-time direction with an additional private layer pinned. It
does not remove that additional layer in the second case.

The separate [YM calculation §§10–11](bridge-markers.md)
shows how the same Ward witness yields a product of two compact
raw readings and a component missed by both receding end strips.
The compact detector was noted independently in both calculations.
Its relative weight can be small. The persistence result here uses
the explicitly measured pair of conditional predictions, whose
wall weight need not agree with that of the entire soft state.

## 31. Three plane positions per axis suffice

The synthesis (26) has a finite version with polynomial bounds. Use
the equally weighted three points

$$
  c_0=500N+\tfrac18,\qquad c_1=c_0+\tfrac14,\qquad
  c_2=c_0+\tfrac{\sqrt2}{4}
$$

as the probability measure in that formula. They lie in the same
separating interval. With $v=q/4$ the denominator
$1-|\xi(q)|^2$ is at least a positive numerical multiple of
$\sin^2 v+\sin^2(\sqrt2 v)$. It is bounded below by
$c/(1+q^2)$ away from a fixed neighborhood of zero. Indeed, for
the nearest integers $k,l$ to $v/\pi,\sqrt2 v/\pi$, the two
distances have sum at least a constant times
$|\sqrt2 k-l|$. For $k\ne0$ the integer $2k^2-l^2$ has
absolute value at least one, so this last quantity is at least
$c/(1+|q|)$. The remaining bounded region away from zero follows
by continuity. The same removable ratio applies at zero as in §18.
Every fixed derivative of the reciprocal away from zero costs at
most a fixed polynomial in momentum, so the Schwartz estimates
and (26) still hold. Take each of the three exact physical
positions by mesh rounding before taking limits.

Thus the two choices of the signed source $J=A,W$, the three
Cartesian normals and these three positions suffice for the
conditional pair test. With $P_0(J,j,c_i)$ defined in §28,
the upper estimate corresponding to the lower witness (40) can
be stated as

$$
 |\langle(\partial_n W^{\rm loc})\Omega,B^{\rm loc}\Omega\rangle|
 \le {\rm poly}(N)\left(e^{-7\lambda N}
        +\max_{J,j,i}\sqrt{P_0(J,j,c_i)}\right).
 \tag{45}
$$

Here use the full unprojected $g$ in (35), with its actual
pairing against $D_{JB}$ kept. Remove $Y$ in that pairing
and use oddness as in §27. The term in the maximum is understood
at sufficiently accurate finite quadratures, allowing an additional
error $e^{-10\lambda N}$ before the estimate. One can take a
common ordered lower limit of the **maximum**, since the charge,
wall and separated approximation bounds apply on every further
common extraction. No convergence of a conditional prediction at a
moving quadrature node is needed.

For an even smaller list take the transverse test of $W$ radial
and its longitudinal test as in §19. The charge profile from §23
uses the spatial curl of a radial cutoff times $n\times x$.
Permutations of the three spatial axes then fix $n,A$ and change
both $W,B$ by at most their common orientation sign. Choose the
finite spatial quadratures in permutation orbits. The isotropic
Wilson law, the walls and the two temporal cuts are carried exactly
to the permuted experiment. Consequently the squared skew norms
do not depend on the chosen Cartesian axis. The maximum in (45)
then needs just six readings, one for each of the two source pairs
at each of the three plane positions on one axis.

This gives a quantitative target independent of prior knowledge of
the mass window. For example, an upper bound by
${\rm poly}(N)e^{-r N}$ on the maximum of the square roots in
(45), with $r>0$ at one fixed $\lambda>0$ and arbitrarily
accurate quadratures along unbounded $N$, would exclude spin-two
support in

$$
           0<m<\min(r,7\lambda)/(1000\sqrt3).
$$

Use any compact window strictly inside this bound and nonvanishing
small transverse momenta in the lower-bound calculation of §26.
No such exponential upper bound has been proved.

## 32. Persistence in terms of the actual spectral tail

Here is a version that makes the dependence on small window weight
explicit. Write $v$ for the transverse test of $W$. In the
fixed reference units set

$$
 R_N=\min\left(1,\ c\!\!\int_{0<s\le1,\ |k|\le1}\!
       s^2 |k|^2 |\widehat v(k)|^2\,\mu
       e^{-2(D+2)\mu}\,d^2k\,d\beta_2(s)\right),\qquad
 \mu=\sqrt{s+|k|^2}.
$$

Here $D=1000\sqrt3 N$ and $c>0$ is a sufficiently small fixed
Fourier normalization constant. The left side of (45) is at least
$R_N$ for every $h_N^{\rm loc}$ used in §23. Indeed keep the
derivative of the exponential multiplying $s$ in the Bessel
integrand of §19 and integrate $0<u<1$. There $d/r\ge1$,
$\cosh u<2$, and $r\le D+2$. The normal and temporal test
integrals are one. Under the zero-edge premise, $R_N>0$ and
$\log(1/R_N)=o(N)$ by restriction to any fixed subwindow with
arbitrarily small $\mu$, followed by taking $N$ large.

Choose

$$
 \lambda_N=\frac{\log(1/R_N)+\log^2(2+N)}{N},\qquad
                         \delta_N=100\lambda_N .
$$

This choice is an analytic consequence of the spectral measure,
not a proposed tuning from lattice data. Eventually
$N^{-1}\le\lambda_N\le1/100$ and $\lambda_N\to0$.
The estimates of §§22–28 still have only polynomial prefactors.
For (29) this follows directly from the variation integral. The
mixture bounds in (30) involve only fixed powers of
$N,\lambda_N^{-1}$, by the Gaussian integral with the remaining
$e^{-N^2/(4u)} e^{-\lambda_N^2u/2}$.

All fixed powers are absorbed by the $\log^2(2+N)$ slack in
$N\lambda_N$. The three-plane synthesis uses no inverse mass
weight. In particular (42)–(44) hold with this $\lambda_N$.
For a polynomial lower tail $R_N\ge C N^{-b}$ they would give,
for example, two-direction relative losses tending to zero through
$T=N/\log^3(2+N)$ and a native loss
$O(a\log^2(2+N)/N)$. That polynomial lower tail is not assumed
or established. For a thinner zero-edge measure one can always use
$T=\lambda_N^{-1/2}$.

Each $N$ and its weights, axes, clearance and finite quadratures
are still chosen before the physical limits. No time depth growing
with the reciprocal mesh enters the continuum spectral identities.

## 33. One independent refill in the actual measured pair

Keep the moving pair of §§27–28, with the original two complete
perpendicular walls $Z$. This section and the next concern finite
cutoffs first. Suppress $Z$ in the notation. In one private arm
let $F=(u_h,v_h)^{\mathsf T}$, real and centered, and put
$G=E_Z[FF^{\mathsf T}]$. Write $X,X'$ for the two private
readings at the outer time pair, identifying their laws by reflection.
They are independent at fixed $Z$. Put

$$
  D(X,X')=\tfrac12 F(X)^{\mathsf T}
              \begin{pmatrix}0&1\\-1&0\end{pmatrix} F(X'),\qquad
  p=E_Z D^2=\tfrac12\det G .
$$

For a retained observation $Y$ in the first private history put
$m=E_Z[F\mid Y]$ and
$L=E_Z[(F-m)(F-m)^{\mathsf T}]$. The observation may use arbitrary
pins and extra observation randomness private to its own arm.
Refill the first arm independently given $Z,Y$, leaving the second
untouched, and write $D^*$ for the resulting value. Then

$$
 \tfrac12 E_Z|D-D^*|^2
       =E_Z\operatorname{Var}(D\mid Y,X')
       =\tfrac14\operatorname{tr}(\operatorname{adj}G\,L).
 \tag{46}
$$

Indeed the residual in the first factor is $F-m$, independent of
the second factor given $Z$. Contraction against the skew matrix
on both sides takes $G$ to its adjugate.

Use $P=E p$ and $d\pi=p\,dP_Z/P$, where $P_Z$ is the original
wall law. For $p>0$ set $f=G^{-1/2}F$, $g=G^{-1/2}m$,
$A=G^{-1/2} L G^{-1/2}$. Then $0\le A\le I$ and

$$
  \frac{E|D-D^*|^2}{2P}
       = \tfrac12 E_\pi\operatorname{tr}A
       = \tfrac12 E_\pi E_Z|f-g|^2 .
 \tag{47}
$$

If both arms are independently refilled at the same retained
geometry, the normalized loss at $Z$ is
$\operatorname{tr}A-\det A$, between one and two times the
one-arm loss. Indeed the predicted Gram becomes $G-L$.
In particular with $Y$ the inner pair at $h-t$ the both-arm
loss is $1-p_{h-t}(Z)/p_h(Z)$, by (41). The one-arm loss here
is an actual conditional resampling deficit. It need not equal
the displacement of a single translated test. A refill from the
whole private law with no retained observation has normalized
loss one by centering.

The adjugate formula (46) applies also at singular $G$. A zero
determinant has zero contribution since $0\le L\le G$.
Whitening is only inside the weighted identity. The eigenvectors
and the scale of the two measurements can change on each wall.
There is no selection of a common basis over wall values.

## 34. How much concentration the determinant permits

For the specific probes on the extraction of §27 take
$d\widehat P=D_h^2\,dP_{\rm Wilson}/P_h$. The wall marginal is
$\pi_h$. Its marginal on $Z$ and a single private history is

$$
           \tfrac12 |f(X)|^2\,d\pi_h(Z)\,dP_Z^{\rm arm},
 \tag{48}
$$

by integrating the other factor in (46). In particular the weighted
squared contribution of **any** conditionally unit direction
$c(Z)^{\mathsf T} f$ to an event in this reduced data is bounded
by twice its probability under $\widehat P$.

Uniformly on the time interval of §28 the eighth moments in (32)
give $\|D_h\|_4\le{\rm poly}(N)e^{2\lambda N}$. With (42),

$$
 \left\|\frac{d\widehat P}{dP_{\rm Wilson}}\right\|_2
       \le {\rm poly}(N)e^{8\lambda N},\qquad
 D_{\rm KL}(\widehat P\Vert P_{\rm Wilson})
       \le 16\lambda N+O(\log N).
 \tag{49}
$$

The entropy estimate uses Jensen under the tilted law. Every
marginal has the same bounds by contraction. With the choices in
§32 this is $o(N)$ in entropy even for a spectrally thin branch.
In particular an event of original probability $O(e^{-cN})$,
with fixed $c>0$, cannot carry a fixed fraction of either of
these normalized directions. This deduction would not be available
from an arbitrary soft packet normalized in a shrinking mass
interval. It relies on keeping the measured pair which the Ward
argument selected.

There is also a comparison along the **same** wall histories.
For $h'<h$, project the tilt at $h$ onto $Z$ and the two
private histories in the central interval $[-h',h']$.
Its density there is
$(D_{h'}^2+\operatorname{Var}(D_h\mid\text{central interval},Z))/P_h$
by (41) and the conditional Markov property. Thus it is a mixture
with weight $P_{h'}/P_h$ of the corresponding smaller tilt and
a probability from the residual variance. For example its total
variation distance from that smaller tilt is at most
$1-P_{h'}/P_h$ in the convention with maximum one.
For any of these tilts the conditional distribution of private
temporal links, given all spatial layers and the walls, is unchanged
exactly. The weight depends on the spatial readings and walls only.
This last observation will avoid an exceptional-probability estimate
for the angular comparison.

## 35. A non-Abelian angular residual after two arbitrary force directions

The lead Codex analysis suggested controlling the adjoint transmitted down
one private temporal link at arbitrary fixed staples by Haar integration
by parts. Here is a projected version. It allows even a correction
chosen **after seeing the temporal link**, provided its possible
directions are fixed before that draw.

On $SU(3)$ use the Lie metric $-\operatorname{tr}(XY)$.
Condition on every link except a private temporal $U$, reversing
its orientation if needed. Its density relative to Haar is
proportional to $\exp(b\operatorname{Re}\operatorname{tr}(US))$,
with $b=\beta/3$ and $S$ the sum of at most six unitary staples.
This is the actual isotropic Wilson density. Let $v,w$ be
arbitrary color vectors and $S_0$ a subspace of rank $r\le2$,
all measurable under this conditioning. Then

$$
 E_U\inf_{s\in S_0}
       \big| v-\operatorname{Ad}_U(w+s)\big|^2
       \ \ge\ \frac{d}{6b+3/2+27/d}\,|v|^2,\qquad d=6-2r .
 \tag{50}
$$

The right hand side for $r=0$ is $6/(6b+6)$.
For $r=1,2$ it retains a strictly positive coefficient of $1/b$.
An Abelian adjoint representation would give no such bound.

Let $P$ be the orthogonal projection onto $S_0^\perp$,
$V=-b\operatorname{Re}\operatorname{tr}(US)$,
$L=\Delta-\nabla V\cdot\nabla$ and
$Y=P\operatorname{Ad}_{U^{-1}}v$.
The left side of (50) is $E_U|Y-Pw|^2$.

Write $y=\operatorname{Ad}_{U^{-1}}v$. In the left invariant frame
the first derivatives before the projection are $-[e_i,y]$.
The adjoint Casimir is 6. This also follows by diagonalizing $y$
with eigenvalues $i\theta_k$ and summing the squared eigenvalue
differences over the ordered pairs. For any unit color direction
$s_i$, $|[s_i,y]|^2\le2|y|^2$, since each squared difference
is at most $2\sum_k\theta_k^2$. Thus pointwise

$$
             \Gamma=|\nabla Y|^2\ge d\,|v|^2 .
$$

The Hessian before projection is the symmetrized iterated bracket.
The full ordered second derivatives have squared sum $36|v|^2$
by two Casimir sums. The antisymmetric part has squared sum
$9|v|^2$, since it is half the bracket along $[e_i,e_j]$.
Therefore $\|\nabla^2 Y\|^2\le27 |v|^2$. Ricci curvature in
this metric is $3/2$ by the same bracket sum divided by four.
Along a group geodesic of unit speed the second derivative of $V$
is bounded above by $6b$, since the trace norm of the negative
square of a unit generator is one.

Weighted integration by parts and the integrated Bochner formula
applied componentwise on the compact group give

$$
 \begin{split}
 E_U\Gamma&=-E_U\langle Y-Pw,LY\rangle,\\
 E_U|LY|^2&=E_U\big(\|\nabla^2Y\|^2+
             ({\rm Ric}+\nabla^2V)(\nabla Y,\nabla Y)\big)\\
 &\le(6b+3/2+27/d)E_U\Gamma .
 \end{split}
$$

Cauchy gives (50). In particular no regularity or moment of a
wall-dependent choice of $v,w,S_0$ relative to its own scale was
used. No approximation by a flat connection is involved.

## 36. Apply the angular residual to the advancing Ward pair

Take $t=a$ in (47), with $X$ the outer pair and $Y$ the
inner one, and keep the walls fixed. For a private spatial link
$e=(x,y)$ orient it with a private tail $x$. This is possible
also for the bonds joining a fixed wall to its neighboring layer.
Use the same convention at both times. Denote by $U_x,U_y$
the short temporal transports from inner to outer in the appropriate
time direction. The kinetic factor is
$\exp(b\operatorname{Re}\operatorname{tr} (Y_e^\dagger U_x X_e U_y^\dagger))$.
Write $A(X)$ for the unmarked exterior arc weight with the spatial
endpoint plaquette factors allocated to it. Put

$$
  \eta_{ie}=\nabla_{X_e} f_i,\qquad v_{ie}=\nabla_{Y_e} g_i,\qquad
  \zeta_e=\nabla_{X_e}\log A,\qquad \delta_i=f_i-g_i ,
$$

where the gradient coordinates are for **left multiplication**.
These functions use the dimensionless coupling $b$. Differentiating
the normalized Markov integral gives

$$
       v_{ie}=E_Z\!\left[\operatorname{Ad}_{U_x}
                          (\eta_{ie}+\delta_i\zeta_e)\mid Y\right].
 \tag{51}
$$

Indeed a left change of $Y_e$ is compensated in the kinetic
factor by the corresponding conjugated left change of $X_e$.
Change that Haar variable before differentiating. A factor depending
only on the new reading $Y$ cancels in the ratio. The normalization
derivative gives precisely the subtraction of $g_i$. Differentiability
at fixed cutoff follows by integrating the finite positive kernels
away from the marked supports. The two entries are in the same
$G^{-1/2}$ frame of the **outer** pair. No derivative acts on
the walls or on that frame.

Keeping the spatial data fixed, apply (50) with $S_0$ the
span of $\zeta_e$, or the span of the exterior and magnetic
scores if these are kept separately. Thus for $\mathcal R_e$
equal to projection off this span,

$$
  E_\pi E_Z\sum_{i,e}
       |\mathcal R_e(\operatorname{Ad}_{U_x}^{-1}v_{ie}-\eta_{ie})|^2
       \ge \frac{2}{6b+15}\ E_\pi E_Z\sum_{i,e}|v_{ie}|^2 .
 \tag{52}
$$

With just the total force the coefficient is $4/(6b+33/4)$.
The temporal-link conditional mean on the left has integrated out
the very link which is varied. In particular $\zeta_e$ is the
gradient of the **integrated** exterior arc and is independent of
this draw. The estimate permits arbitrary scalar multiples of either
direction, rather than a bound on their coefficients. It holds
also with extra weights on the spatial readings or with the
full tilt (48). Different links can use the same temporal bond,
since the estimate is summed after expectation. These are positive
quadratic-form inequalities, first on bounded subsets of the
finite-cutoff wall coordinates and then by exhaustion.

Here is another exact subtraction. For one real direction replace
its marked weight by $A e^{it f_i}$. The transferred gradient
before division by the changed-end normalization is represented
in units of the original weight by
$\operatorname{Ad}_{U_x}e^{it f_i}(\zeta_e+it\eta_{ie})$.
Condition on every bond except $U_x$.
With $M=E_{U_x}\operatorname{Ad}_{U_x}$ and $Q=I-M^*M$, the
difference between its squared fluctuation and the same fluctuation
for the unmarked gradient is exactly

$$
           t^2\langle \eta_{ie},Q\eta_{ie}\rangle
                    \ge t^2\frac6{6b+6}|\eta_{ie}|^2 .
 \tag{53}
$$

The cross term vanishes by reality. This comparison subtracts
the vacuum at the single temporal bond. It is not a comparison
of the full integrated force variances on successive layers.

## 37. The signed term still needed in the physical loss

Use $I_X=E_\pi E_Z\sum|\eta_{ie}|^2$ and
$I_Y=E_\pi E_Z\sum|v_{ie}|^2$. The gradient discrepancy before
the force correction satisfies the exact identity

$$
 \begin{split}
 E_\pi E_Z\sum_{i,e}
   |\operatorname{Ad}_{U_x}^{-1}v_{ie}-\eta_{ie}|^2
       &= I_X-I_Y+2E_\pi E_Z\sum_i\delta_i S_i,\\
 S_i&=\sum_e \langle v_{ie},\operatorname{Ad}_{U_x}\zeta_e\rangle .
 \end{split}
 \tag{54}
$$

It follows from (51) by pairing with $v$. In the last term one
can subtract the full conditional mean of $S_i$ given $Y,Z$.
Let $R^2=E_\pi E_Z\sum_i\operatorname{Var}_Z(S_i\mid Y)$.
With just the total force, (52), (54) and Cauchy show that the
one-refill loss $\ell$ in (47) satisfies

$$
   \left[\left(1+\frac4{6b+33/4}\right)I_Y-I_X\right]_+
                                 \le 2\sqrt{2\ell}\,R .
 \tag{55}
$$

Every derivative is a raw link derivative. At fixed cutoff with
a fixed finite list the kernels and scores have finite bounds,
and the wall integration against the determinant cancels inverse
eigenvalues from whitening. In particular
$(\det G)G^{-1}=\operatorname{adj}G$ wherever needed. No
pointwise inverse Gram estimate is required.

The positive angular term (52) does survive projection off both
listed force directions in color space. But (54) has the signed
covariance term even when this component of the *sampled*
discrepancy cannot be regenerated. The subspace removed on the
outer layer depends on that layer. Projecting it off does not
commute with taking the conditional mean onto the inner layer.
Equation (53) would have a related issue if applied directly to
the lower-level variance after the nearby spatial links were
integrated out. A mean gradient can be regenerated by a force
covariance while its individual transports remain dispersed.
Neither (52) nor (55) alone bounds $\ell/a$ away from zero.

## 38. A mixed temporal variance that no single-site force can reproduce

The following stronger subtraction is inside the conditional Fisher
bound for the actual refill (47). It uses the two **different**
temporal bonds at the ends of a spatial link, unlike (50).
Continue with one step and condition on all raw spatial layers and
the true walls. Denote this conditioning by $\mathscr S$.
For a Lie-algebra test array $v=(v_e)$ independent of the private
temporal links under this conditioning, let $S_v$ be the directional
log derivative in the inner reading $Y$ of the kinetic kernel,
before integrating those links. Use the same left variations as (51).
At one time it is

$$
 S_v=-b\sum_{e=(x,y)}\Re\operatorname{tr}
                      (Y_e^\dagger v_e U_x X_e U_y^\dagger) .
 \tag{56}
$$

The second time adds a separate list. Matrices on a spatial wall
are held fixed. The following holds for every $b\ge1$ and every
configuration under this conditioning, with a numerical $c>0$:

$$
 \boxed{
 \quad E\left[\left|S_v-Q_0-\sum_x Q_x(U_x)\right|^2
                      \bigm|\mathscr S\right]
    \ \ge\ c\sum_{e\ {\rm with\ two\ private\ ends}} |v_e|^2 .\quad}
 \tag{57}
$$

Here $Q_0,Q_x$ may be arbitrary square-integrable functions of
the frozen data and the indicated **one** temporal link. The sites
include the choice of time. In particular unmarked magnetic and
exterior forces carried along either one of the two temporal
links, and arbitrary one-site angular contributions, can all be
removed. The bound is uniform before averaging any wall law.

### The group coefficient

Freeze all but the temporal pair $U_x,U_y$ of an edge $e$
with two private endpoints. There is only one kinetic plaquette
using both of them on a sufficiently large torus. Use the right
variations of the two links by generators of an orthonormal skew
basis $T_\alpha,T_\beta$ in the metric $-\operatorname{tr}$.
Conjugate one whole basis by $X_e$ if needed. The mixed derivative
of (56), divided by $b$, has entries

$$
  H_{\alpha\beta}=\Re\operatorname{tr}(T_\alpha T_\beta C),\qquad
                   C=X_e U_y^\dagger Y_e^\dagger v_e U_x
$$

up to sign and the fixed basis convention. Indeed the variation
of the second adjoint uses the negative generator and
$U_x T_\alpha X_e T'_\beta U_y^\dagger =U_x T_\alpha T_\beta X_e U_y^\dagger$.

Write $C=H+K$ with $H$ Hermitian and $K$ skew-Hermitian.
Use subscripts $0,\perp$ for scalar and traceless parts. In the
Frobenius norm

$$
 \sum_{\alpha,\beta}|H_{\alpha\beta}|^2
       =\tfrac83 |H_0|^2+\tfrac56 |H_\perp|^2+
                                     \tfrac32 |K_\perp|^2 .
 \tag{58}
$$

To see this first sum the squared **complex** traces. Two uses of
orthogonal projection off the identity in the complex matrix space
give $(7/3)|C|^2+|\operatorname{tr}C|^2/9$.
For a Hermitian input the antisymmetric part of the trace array
is purely imaginary. Its squared sum is $6|H_\perp|^2/4$ by the
bracket calculation of §35. Subtract it to get the first two
coefficients. The real trace array of a skew input is antisymmetric
and has just that bracket coefficient. This proves (58).

The only missing direction is a purely imaginary scalar matrix.
A left-right unitary multiple $C$ of a traceless skew $3\times3$
matrix has

$$
  |\operatorname{tr}C|^2
       \le \Big(\sum_j|\theta_j|\Big)^2
       \le \tfrac83\sum_j\theta_j^2=\tfrac83|v_e|^2 ,
$$

where the eigenvalues of $v_e$ are $i\theta_j$ with sum zero.
The middle inequality follows by separating the single sign from
the opposite two signs and applying Cauchy to the pair. Thus
$|K_0|^2\le(8/9)|v_e|^2$. In particular

$$
              \sum_{\alpha,\beta}|H_{\alpha\beta}|^2
                         \ge (5/54)|v_e|^2.                       \tag{59}
$$

This is a non-Abelian contribution even at a flat plaquette. If
the relative matrix without $v_e$ is identity, the coefficient
is exactly $3/2$ by the commutator term in (58). The uniform
extension through all plaquettes also uses the odd dimension three.
In an Abelian compact link model the mixed derivative of the
kinetic sine vanishes at identity. For a single sharply aligned
Abelian pair the mixed component of that sine after removing the
two individual terms starts at cubic order, whose variance after
the $b$ normalization is $O(1/b)$ at Gaussian width $b^{-1/2}$.
The noncompact free Maxwell kinetic score is exactly linear.

### Integration without a good-field event

Use $D_\alpha,D'_\beta$ for the derivatives of the two links
and their weighted adjoints under the true conditional **pair**
law. Its log density $L$ obeys $|D_\alpha^2 L|\le6b$ and
$|D_\alpha D'_\beta L|\le b$, and similarly on the other link.
For either constant Haar direction $D$,

$$
 E(DL)^2\le6b,\qquad E(DL)^4\le3(6b)^2 ,
$$

by integrating $D(DL)$ and $D((DL)^3)$ against the density.
Define $W_e=\sum_{\alpha,\beta}(D'_\beta)^*D_\alpha^*H_{\alpha\beta}$.
It is orthogonal to functions of either link alone, by the mixed
derivative identity. The energy of the two-link test is bounded
without a small-field event. Indeed the entries of $H$, their
first derivatives and the indicated mixed derivatives are
bounded by $|v_e|$ by the Frobenius and operator norm bounds.
Since $D^*=-D-DL$, each of the 64 terms has second norm at most

$$
  (1+2\sqrt{6b}+b+6\sqrt3\,b)|v_e|\le20 b |v_e| .
$$

In particular $\|W_e\|_2\le1280 b |v_e|$.
Two integrations by parts give

$$
               E[W_e S_v]= b\sum_{\alpha,\beta}E H_{\alpha\beta}^2
                         \ge (5/54)b |v_e|^2
$$

with consistent choice of sign. Single-site subtractions drop out
even when they are not smooth, by $L^2$ approximation.

Partition the interior edges into at most 72 induced matchings.
An edge conflicts only with edges incident to one of the endpoints
or one of their neighbors. With maximum degree six this closed list
has at most 72 edges including itself. The two time steps have
disjoint temporal variables. At any one matching freeze all other
temporal links. The unfrozen pairs are independent since no Wilson
plaquette couples distinct pairs.

Sum the centered $W_e$'s over this matching, use independence
for their second moment, and apply Cauchy. Average over the at
most 72 matchings. This proves (57), for example with
$c=(5/(54\cdot1280))^2/72$.

A gradient array of a gauge-invariant function of the inner
private spatial readings obeys the covariant divergence equation
at every private vertex. At a vertex adjacent to a wall only
one incident normal bond ends on the wall for a sufficiently
wide half. Its squared amplitude is at most five times the sum
of the squared amplitudes on the other incident bonds. Each
interior bond occurs at most twice in this count, with isometric
frame changes. Thus the interior sum in (57) is at least $1/11$
of the total. The same holds for any array orthogonal to the
private infinitesimal gauge transformations. Set $c_*=c/11$
for such arrays in the next section.

## 39. The subtraction enters the measured refill, including force regression

At fixed $Y,Z$ write $K(Y,X,U)$ for the kinetic factors of
this step, with $A(X)$ as in §36. Write
$B(Y)=\int K(Y,X,U)A(X)\,dX\,dU$. At the two times whose
readings move use the product of the two indicated kinetic
factors. All other factors have already been assigned to the
adjacent arcs. Factors depending only on $Y$ are omitted.
Thus $K A/B$ is the true conditional law here. An array $v$
in the following formulas depends only on $Y,Z$ and is frozen
when taking its indicated derivatives. Put

$$
 \begin{split}
 W_v&=\sum_e\langle \operatorname{Ad}_{U_x}^{-1}v_e,\zeta_e\rangle,
 \qquad J_v=-E_Z[\nabla_Y^2\log K(v,v)\mid Y],\\
 R_v&=S_v-W_v,\qquad
  \xi_e=\operatorname{Ad}_{U_x}^{-1}v_e .
 \end{split}
$$

Here $S_v$ is the kinetic score of (56), distinct from the
force notation $S_i$ of (54). Conditional on all spatial data,
$W_v$ is a sum of the allowed **single-site** functions in (57).
Bonds into the fixed walls can contribute known or private one-site
terms. No such restriction is made on $A(X)$ itself.

The two derivative identities on the true law are

$$
 \begin{split}
 E_Z[\delta_i S_v\mid Y]&=\langle v,\nabla_Y g_i\rangle,\\
 E_Z[\delta_i R_v\mid Y]&=E_Z[\langle \xi,\nabla_X f_i\rangle\mid Y].
 \end{split}
 \tag{60}
$$

For the first differentiate the normalized expectation in $Y$.
For the second, $R_v=-\nabla_{X,\xi}\log(K A)$, since the paired
changes of the kinetic link leave its trace invariant. The vector
$\xi$ is constant in $X$ at fixed temporal links, so one
Haar integration proves the identity.

The conditional covariance matrix of $(S_v,R_v)$ given $Y,Z$ is

$$
  \mathcal I_v=
  \begin{pmatrix}
    J_v+\nabla_Y^2\log B(v,v)  & J_v\\
    J_v                      & J_v-E_Z[\nabla_X^2\log A(\xi,\xi)\mid Y]
  \end{pmatrix}.
 \tag{61}
$$

The first entry follows by two derivatives of $B$. For the
mixed entry use $E_Z[R_v\mid Y,U]=0$ and integrate by parts
on $X$ to differentiate $S_v$. The derivative is
$-\nabla_Y^2\log K(v,v)$ by the paired change along the
same one-parameter group. The last entry is the ordinary
integrated Fisher identity for the $X$ variation.
In particular the conditional variance of $W_v$ is the
difference of the two log-Hessian terms, with the indicated signs.
The kinetic coefficient obeys $J_v\le b\|v\|^2$.

Let bars denote conditional expectations given $X,Y,Z$. The
private temporal links are independent of the unobserved parts
of both arcs given the neighboring spatial layers and fixed
walls. For any horizontal $v$, (57) applied to
$\alpha S_v+\beta R_v=(\alpha+\beta)S_v-\beta W_v$ gives the
matrix bound

$$
 \operatorname{Cov}_Z\big((\bar S_v,\bar R_v)\mid Y\big)
       \ \preceq\ \mathcal I_v-
          c_* \|v\|^2
             \begin{pmatrix}1&1\\1&1\end{pmatrix} .
 \tag{62}
$$

Indeed the lost conditional variance is at least
$c_*|\alpha+\beta|^2\|v\|^2$, since even optimizing over
all functions of the individual temporal links did not remove
the mixed derivative. The right side is positive semidefinite.
One may keep a stronger subtraction, the full Gram of all hidden
one-site terms, by projecting them off first and adding (57) on
the orthogonal subspace.

The observable $\delta_i=f_i(X)-g_i(Y)$ is a function of
the spatial readings and walls. Therefore the bars can be inserted
in (60) without error. In particular with
$v_i=\nabla_Y g_i$ and $I_Y$ as in §37, the actual loss of
one independent refill satisfies

$$
  \boxed{\quad I_Y^2 \ \le\
   2\ell\,\left((b-c_*) I_Y+
       E_\pi E_Z\sum_i \nabla_Y^2\log B(v_i,v_i)\right).\quad}
 \tag{63}
$$

This follows by Cauchy over measurement directions, the conditional
law at $Y$ and the true weighted law of $Y,Z$.
More precisely for arbitrary $\alpha,\beta$ one can apply (62)
to the linear combination of the two left sides in (60), with
their exact covariance (61). The coefficient loss $c_*$
then multiplies $(\alpha+\beta)^2$.
The estimate discounts an actual kinetic score variance even
after all one-site angular and force terms have been optimized.
It uses no flat-field chart or fixed lower bound on wall mass.
The discounted information in the **difference** $S_v-R_v=W_v$
has no such lower term, as it should.

The subtracted number in (63) is dimensionless in bare coordinates.
The remaining log Hessian of the true unmarked arc and its coupling
to the propagated gradient are not bounded by the subtraction.
Moreover the estimate alone does not give a lower bound for
$I_Y/P_{\rm norm}$ in physical units, where the normalized
two-direction budget $P_{\rm norm}$ in (47) is two. Thus (63)
separates the non-Abelian loss of kinetic information from a free
Maxwell step, but it does not yet exclude its compensation in
the full physical response.

## 40. Two adjacent measurements cancel both vacuum Hessians exactly

The research question was whether both directions of conditioning can
remove the remaining vacuum Hessian in (63). Use adjacent pairs
on the same histories, without reflecting a bridge with a prescribed
wall. Write $Y=Y_h$ for the central time pair at $\pm h$,
$Y_\pm=Y_{h\pm a}$, with $h$ strictly inside the range of
§28. Set $f=G_h^{-1/2}F_h$ and $f^\pm=G_h^{-1/2}F_{h\pm a}$
at their own readings, keeping the **central** frame for all three.
Use $\mathbb E_\pi$ below for the joint law of $\pi_h(dZ)$
and the actual private history at that wall. Define

$$
   \alpha_\pm=\mathbb E_\pi|f^\pm-f|^2,\qquad
   \alpha_c=\mathbb E_\pi\operatorname{tr}
                        \operatorname{Cov}(f\mid Z,Y_-,Y_+).
$$

The two increments $f^+-f$ and $f-f^-$ are orthogonal,
including at each fixed wall, by (41) and the temporal separation.
Test prediction of $f$ by $\theta f^++(1-\theta)f^-$ and
optimize the real scalar $\theta$. Thus

$$
     \alpha_c\le\frac{\alpha_+\alpha_-}{\alpha_++\alpha_-}
                     \le\frac{\alpha_++\alpha_-}{4} .
 \tag{64}
$$

Take zero at a zero denominator. The one-arm independent refill
at the two neighbors has normalized loss $\alpha_c/2$ by (47).

The change of weight is important. By positivity of
$L_+=G_{h+a}-G_h$ and $L_-=G_h-G_{h-a}$, on using the
adjugate of $G_h$ the forward trace is
$\det G_{h+a}-\det G_h-\det L_+$. The backward trace is
$\det G_h-\det G_{h-a}+\det L_-$, at most twice
$\det G_h-\det G_{h-a}$. For the latter use (47) or diagonalize
$G_h^{-1/2}L_-G_h^{-1/2}$ with eigenvalues in $[0,1]$.
Consequently

$$
  \alpha_+\le P_{h+a}/P_h-1,\qquad
  \alpha_-\le2(1-P_{h-a}/P_h).
 \tag{65}
$$

Zero-weight walls can only decrease the left sides. In the
selection in §28 include the forward native log increment as well
and use, for example, $N/4\le h\le 3N/8$. The same counting
gives both $\alpha_\pm=O(\lambda a)$ and retains the longer
window conclusion. Nothing in (64) or (65) identifies a fixed
$Z$ with its time reverse.

At fixed $Z,Y_-,Y_+$ the conditional density of the two private
spatial layers of $Y$ against Haar is proportional to

$$
  e^{-b W(Y)}\, k_-(Y_-,Y)\,k_+(Y,Y_+) ,
 \tag{66}
$$

where $W$ sums the spatial plaquettes at the two central layers,
including those meeting a fixed wall, and $k_\pm$ integrate only
the kinetic factors over the corresponding private temporal links.
The unmarked kernels of **both** remaining arcs are constant under
these variations. They cancel in the conditional normalization. The
density is smooth and strictly positive at finite cutoff even when
the fixed wall destroys time homogeneity. If a probe has a
normalization depending on $Z$, it too is fixed here.

Use any smooth horizontal test fields $v_i(Y,Z)$, $i=1,2$.
They may be wall-adapted. Let $S_i^c$ be the negative weighted
divergence of $v_i$ for (66). Conditional integration by parts
gives zero mean and a pairing with $f_i$ equal to the mean of
$\langle\nabla f_i,v_i\rangle$. A second integration by parts
gives the exact second moment

$$
  E[(S_i^c)^2\mid Z,Y_-,Y_+]
      = E[\operatorname{tr}((\nabla v_i)^2)
       +({\rm Ric}-\nabla^2\log p_c)(v_i,v_i)\mid Z,Y_-,Y_+],
 \tag{67}
$$

where $p_c$ denotes (66). In a local orthonormal frame the
first term contracts $(\nabla_a v)^b(\nabla_b v)^a$.
It equals the squared Hessian for a gradient. To verify (67),
differentiate $-\operatorname{div}v-v(\log p_c)$ along $v$,
commute the two derivatives of $v$ using Ricci curvature, and
integrate the $\nabla_v v$ divergence against $p_c$.

At either neighboring kernel,
$-\nabla_Y^2\log k_\pm(v,v)$ equals the conditional expectation
of the negative kinetic second derivative minus the conditional
variance of its first derivative. The first is at most $b\|v\|^2$.
A sharper compact-group bound noted by the lead Codex analysis uses
$b\sqrt{6b/(6b+C_F)}$, where $C_F=8/3$, in its place.
Indeed freeze all temporal links except a private endpoint of each
bond separately. The Bochner proof of (50) for the fundamental
matrix acting on each vector has constant energy $C_F$ times
its squared length, and Hessian plus Ricci cost $C_F^2$ by the
unweighted group identity. It bounds the norm of the mean
fundamental matrix by $\sqrt{6b/(6b+C_F)}$.
Apply this bound to the eigenvectors of $-v_e^2$ in the kinetic
second derivative. This compactness gain has a circle analogue.

In addition, the variance contains (57), with the horizontal
extension there. Thus putting $b_F=b\sqrt{6b/(6b+C_F)}$,

$$
 \boxed{
 \begin{split}
 \left(\mathbb E_\pi\sum_i\langle \nabla f_i,v_i\rangle\right)^2
 \le \alpha_c\,\mathbb E_\pi\sum_i\Big[
    &\operatorname{tr}((\nabla v_i)^2)
       +(\tfrac32+2b_F-2c_*)\|v_i\|^2\\
    &+ b\,\nabla^2W(v_i,v_i)\Big].
 \end{split}}
 \tag{68}
$$

The two-link mixed test is orthogonal to the one-site subspace
in (57). One can also subtract the exact variance of the projection
of each kinetic score onto that subspace. This retains the
longitudinal correction rather than treating (57) as an estimate
for the whole fluctuation. The inequality is pointwise in $Z$
before applying Cauchy over the determinant law.

For $v_i=\nabla f_i$ the left side is $I_h^2$, the square
of the gradient energy. The extra negative contribution
$-2c_* I_h$ in the bracket survives both conditional vacuum
cancellations. The diagonal magnetic Hessian still has a sign
and the positive Hessian square of the response remains. Its
cost cannot be inferred merely from the small size of $\alpha_c$.
This estimate uses no independence or equilibration approximation
for the spatial cut.

## 41. Two endpoint velocities in the same kinetic strip

We next consider the simultaneous-velocity version of the
mixed term and suggested a collective twice-divergence test. The
calculation below uses a bipartite ordering of that test and the
mixed Hessian itself as the tensor. In §§41–43 write $n_c\ge2$
for the number of colors, with the original $n_c=3$ for the actual
experiment. The metric remains $-\operatorname{tr}$ and
$b=\beta/n_c$. Freeze the two neighboring spatial readings and
the true walls. All test arrays here are fixed under the private
temporal integrations.

Use a spatial edge $e=(p,q)$, inner and outer links $Y_e,X_e$,
left velocities $v_e,w_e$ at those links, and temporal links
$U_p,U_q$ from inner to outer. Put

$$
 P_e=U_pX_eU_q^\dagger Y_e^\dagger,\quad
 Q_e=\operatorname{Ad}_{U_p}w_e,\quad d_e=v_e-Q_e,\quad u_e=v_e+Q_e .
$$

Suppress the edge label where convenient. Along the product
geodesic the varying factor has logarithm
$b\Re\operatorname{tr}(e^{-tv}e^{tQ}P)$.
Thus, writing $\Phi(P)$ for the traceless skew part, its
first derivative and **negative** second derivative divided by $b$
are respectively

$$
 \Re\operatorname{tr}[(Q-v)P],\qquad
 |d+\tfrac12[\Phi(P),Q]|^2-\tfrac14|[\Phi(P),Q]|^2
                         -\tfrac12\|d(P-I)\|^2 .
 \tag{69}
$$

Indeed the second expression before completing the square is
$\Re\operatorname{tr}((-d^2+[v,Q])P)$.
The cross term is signed. A simultaneous spatial gauge variation
of the integrated kernel must also move the incident temporal
frames, as discussed below.

Let $S$ be the sum of the actual first derivatives, with $b$
included. Differentiate $S/b$ in the two different temporal
variables by left variations $A$ and
$\operatorname{Ad}_{Y^\dagger}B$, where $A,B$ run over
orthonormal color bases. The mixed tensor for the edge is

$$
             H_e(A,B)=\Re\operatorname{tr}[(vA-AQ)P B] .
 \tag{70}
$$

Both the derivative of $Q$ and that of $P$ are included.
At $P=I$ its value is
$\Re\operatorname{tr}[(v+Q)AB]$, since the real part of a
trace of three skew matrices changes sign under reversal. Its
squared tensor norm there is $n_c|u|^2/2$, by the adjoint
Casimir $2n_c$. In particular the mixed term sees the **sum**
for two velocities which the flat kinetic quadratic form sees
by their difference. An Abelian adjoint bracket gives zero.
For arbitrary fields and $0<\epsilon<1$, bilinearity and the
finite-dimensional norm comparison give

$$
 |H_e|^2\ge(1-\epsilon)\tfrac{n_c}2 |u|^2
       -C_{n_c}\epsilon^{-1}\|P-I\|^2(|v|^2+|w|^2).
 \tag{71}
$$

One should keep (70) if the last error is not known to be small
under the relevant weighting. For example at
$P=\operatorname{diag}(-1,-1,1)$ with
$v=Q=i\operatorname{diag}(1,1,-2)$, (70) is zero.
Indeed the bracket with $v$ has support only between the two
sign spaces, so multiplying it by $P$ makes it Hermitian.
A pointwise lower bound by a fixed fraction of the flat sum would
therefore be false.

## 42. A collective mixed estimate with the bipartite ordering

For the temporal pair graph at one step, use the even and odd
spatial sites $E,O$. The spatial periods are even and sufficiently
large for the two-step counts below. Keep the true conditional
temporal measure $e^{-V}$ with its normalization understood.
Given one parity the other sites are independent. The conditional
Hessian of $V$ on either parity is at most $6b I$, including
fixed wall neighbors. An opposite-parity mixed block has operator
norm at most $b$ for neighbors and vanishes otherwise. Both
facts follow from the first two derivatives of a single temporal
plaquette. Write $D_E,D_O$ for Riemannian gradients and
$\delta_E,\delta_O$ for their weighted adjoints under this
measure.

Define the tensor $H=D_E D_O(S/b)$, with one block (70) per
interior edge, transposed when needed to put the even index first.
Set

$$
  \mathcal B=E_{\rm temp}|H|^2,\qquad
  \mathcal L=\sum_{e\ {\rm interior}}(|v_e|^2+|w_e|^2),\qquad
  C=\delta_O H,\qquad W_*=\delta_E C .
$$

The expectation here is over the actual private temporal links
at fixed spatial data. For arbitrary one-site functions as in (57)
one has

$$
 E_{\rm temp}W_*(S-Q_0-\textstyle\sum_x Q_x)=b\mathcal B .
$$

There are no boundary terms on the compact group. The mixed
gradient of each one-site addition vanishes. The order of the
two weighted divergences is part of the formula.

With $\alpha=6b+n_c/2$, the divergence estimate from (67)
on a fixed parity gives

$$
 \|W_*\|_2^2\le\alpha\|C\|_2^2+\|D_E C\|_2^2,\qquad
 \|C\|_2^2\le\alpha\mathcal B+\|D_O H\|_2^2 .
$$

When applying the odd divergence, the even index is in a fixed
vector space. The product connections commute for the two different
parities, so

$$
 D_E C=\delta_O D_E H+H(D_O D_E V),\qquad
 \|\delta_O D_E H\|_2^2\le
        \alpha\|D_E H\|_2^2+\|D_O D_E H\|_2^2 .
$$

All indicated squared norms of fixed positive derivatives of $H$
are bounded by $C_{n_c}\mathcal L$. Each edge entry is a smooth
function of just two group elements linear in its two fixed velocity
arrays. No sum over unrelated sites occurs in these derivatives.

At a fixed even row $p$, the block product at even column $r$
uses odd sites $q$ on two-step paths $p,q,r$.
Apply Cauchy with their number. For each fixed $p,q$ the sum
of multiplicities over $r\sim q$ is at most $6+1+4\cdot2=15$.
The three classes are the return, the straight step and the four
turns. Hence

$$
            \|H(D_O D_E V)\|_2^2\le15 b^2 \mathcal B .
$$

The two contributions give
$\|W_*\|_2^2\le 51 b^2\mathcal B+C_{n_c}b^{3/2}\mathcal L$.
In particular no global bound on an unconditioned field covariance
has been inserted in this comparison.

Consequently the squared distance $\mathcal V_{\rm mix}(S)$
from the closed sum of all temporal one-site spaces, including
constants, satisfies

$$
  \boxed{\quad
   \mathcal V_{\rm mix}(S)
       \ge\frac{\mathcal B^2}{51\mathcal B+
                                      C_{n_c}b^{-1/2}\mathcal L}
       \ge \frac{\mathcal B}{51}-C'_{n_c} b^{-1/2}\mathcal L .
       \quad}                                                     \tag{72}
$$

Use zero when both arguments vanish. The first denominator keeps
the sign for nearly null directions. For one endpoint in $SU(3)$
use (59) to absorb $\mathcal L$ in $\mathcal B$, so the coefficient
on $\mathcal B$ can be taken to be $1/(51+C b^{-1/2})$.
For a coupled motion one also has

$$
  \mathcal B(v,w)+\mathcal B(v,-w)
       \ge 2(5/54)\mathcal L
$$

by the parallelogram law and (59) at either endpoint. This does
not force the same sign to be favorable for each test.

## 43. A uniform coupled floor through all plaquettes

The example after (71) precludes a uniform pointwise flat
coefficient. One further derivative suffices for a lower bound
after integrating a single private temporal link. The following
bound holds at arbitrary frozen spatial data for all $n_c\ge2$.

In one edge block in (70) put $Z_A=vA-AQ$.
Keep the first temporal link fixed, so $Q$ is fixed. A left
variation in the other temporal link differentiates $P$ to
$-PC$ for an orthonormal basis $C$, with the prescribed
fixed frame. Consequently

$$
  |\nabla_q H_e|^2
       =\sum_{A,B,C}|\Re\operatorname{tr}(Z_A P C B)|^2 .
 \tag{73}
$$

If (70) was transposed in the bipartite ordering, take the
indicated physical endpoint $q$ here regardless of parity.
By the same completeness calculation as (58), in color dimension
$n_c=n$ the coefficients on real scalar, traceless Hermitian
and traceless skew matrices are
$(n^2-1)/n,(n^2-4)/(2n),n/2$, respectively.
Specifically
$\sum_A A X A=-\operatorname{tr}(X)I+X/n$, and hence

$$
 \begin{split}
 \sum_A\|Z_A\|^2
   &=\tfrac{n^2-1}n(|v|^2+|w|^2)+\tfrac2n\langle v,Q\rangle
       \ge \tfrac{n^2-2}n (|v|^2+|w|^2),\\
 \sum_A|\operatorname{tr}(Z_A P)|^2
   &\le\|Pv-QP\|^2\le2(|v|^2+|w|^2).
 \end{split}
$$

The second inequality projects off the scalar in the complex
matrix space. Even discarding the **whole** scalar in (73)
therefore gives

$$
 |\nabla_q H_e|^2\ge
          \frac{(n^2-4)^2}{2n^2}(|v|^2+|w|^2)
                                  \qquad(n\ge3).
 \tag{74}
$$

For $n=2$, $Z_AP$ belongs instead to the real quaternion
algebra of matrices $a I+\sum_j b_j i\sigma_j$, $a,b_j$
real. This follows by closure under products and sums since the
skew generators and the group are in this algebra. The retained
coefficients are $3/2$ and 1, and no imaginary scalar is
present. Thus (74) holds with coefficient 1 for $n=2$.

The summed squared Hessian of $H_e$ at this one endpoint is at
most $C_n(|v|^2+|w|^2)$, by its formula on the compact group.
Condition on all other links. The Bochner argument of (50) with
weighted generator at the selected site gives

$$
  (E|\nabla_q H_e|^2)^2
    \le E|H_e|^2\,(6b+C_n)E|\nabla_q H_e|^2 .
$$

Thus $\mathcal B\ge c_n\mathcal L/b$ for $b\ge1$. Return to
the **unexpanded** estimate in §42. The first term
$\alpha\|C\|_2^2$ is at most $C_n b^2\mathcal B$, as is
$(\sqrt{15}\,b\sqrt{\mathcal B} +C_n\sqrt{b\mathcal L})^2$
for the squared derivative of $C$. Hence for some constants
depending only on the group,

$$
   \boxed{\quad \mathcal V_{\rm mix}(S)\ge c'_n\mathcal B
                                 \ge c''_n b^{-1}\mathcal L .\quad}
 \tag{75}
$$

This covers **both endpoint velocities** with no exceptional
plaquette or adaptive wall event. When the flat coefficient is
reliable (72) can be sharper. The proof of (75) does not extend
to a velocity depending on the temporal link differentiated in
(70).

## 44. Keeping gauge terms and the magnetic Hessian in the joint form

For fixed velocities on the two banks the exact negative Hessian
of the log integrated kinetic kernel is $b$ times the conditional
mean of the second expression of (69), summed over the edges,
**minus** the temporal variance of $S$. Keep the squared norm
of the one-site projection of the centered score as well as (75)
in that variance. For separately horizontal $v,w$, each relative
to its own spatial data, the boundary estimate of §38 controls
the two norms with factor $1/11$. Merely being horizontal for
the simultaneous site gauges on the two banks need not give
this estimate separately.

There is an exact check on a proposed use as a gauge mass. Let
the velocities come from site generators $\alpha_p,\gamma_p$
vanishing at the fixed walls,

$$
  v_e=\alpha_p-\operatorname{Ad}_{Y_e}\alpha_q,\qquad
  w_e=\gamma_p-\operatorname{Ad}_{X_e}\gamma_q .
$$

On the actual gauge orbit also change
$U_p\mapsto e^{t\alpha_p}U_p e^{-t\gamma_p}$.
All kinetic traces and Haar measures are then unchanged.
The integrated log kernel is constant on this path. Its negative
geodesic Hessian on $(v,w)$ equals its first derivative on
the acceleration of the gauge orbit. The $Y$ part of this
acceleration, in left-multiplication coordinates, is
$-[\alpha_p,\operatorname{Ad}_{Y_e}\alpha_q]$, and likewise
for $X$. If the generator is supported at a single site on
each bank, the acceleration vanishes. In particular a nonzero
mixed fluctuation alone cannot be identified with the Hessian
on this gauge orbit. The direct kinetic second derivative
cancels the full variance in that example.

For a spatial plaquette let $P_s$ be its unperturbed product.
Bring all four left variations along the common starting-point
frame in the order of the plaquette. On a reversed letter first
replace $v_e$ by $-\operatorname{Ad}_{Y_e^{-1}}v_e$.
Write the four resulting transported velocities as $z_j$,
$z=\sum_j z_j$. The magnetic second derivative per plaquette
in $W$ is

$$
 |z|^2-\tfrac12\|z(P_s-I)\|^2+
           \sum_{j<k}\langle[z_j,z_k],\Phi(P_s)\rangle .
 \tag{76}
$$

Indeed the perturbed product is
$\prod_{j=1}^4 e^{t z_j}\,P_s$.
Its second derivative is
$(z^2+\sum_{j<k}[z_j,z_k])P_s$.
The sign of the curvature pairing in (76) is essential. The
absolute upper bound $16\sum_e|v_e|^2$ for the full spatial
Hessian follows directly from $(\sum_j|z_j|)^2$ and at most
four spatial plaquettes per bond. That bound is too large to
resolve the order-one subtraction in (68).

## 45. A multi-step form on the same determinant weight

Choose an interval of $m+2$ successive paired-layer labels with
$h_0<\cdots<h_{m+1}$ and $h_{j+1}=h_j+a$, in the interior
of §28. Let $G_*=G_{h_0}$, $P_*=P_{h_0}$,
$f_j=G_*^{-1/2}F_{h_j}$ and use the single reference measure
$d\pi_*=(\det G_*)dP_Z/(2P_*)$ throughout.
If $P_{h_{m+1}}/P_*\le1+\varepsilon$, then

$$
  \sum_{j=1}^{m+1}E_{\pi_*}|f_j-f_{j-1}|^2
       = E_{\pi_*}\operatorname{tr}
               [G_*^{-1}(G_{h_{m+1}}-G_*)]\le\varepsilon .
 \tag{77}
$$

As in (65) this follows by the nonnegative quadratic determinant
term. On removing walls of zero initial weight, every conditional
Gram along this interval is at least identity in the common frame.
Such intervals of physical length $T\le N/8$ with
$\varepsilon\le C\lambda T$ when $\lambda T\le1$ follow by
averaging log increments as in §28. In $E_{\pi_*}$ here and
below integrate the true conditional histories as well.

Take two lists of test fields $v_{ij}=v_{ij}(Y_{h_j},Z)$ on
the interior readings, with zero fields at $j=0,m+1$.
The conditional density on the interval at its two ends and
$Z$ is
$\prod_{j=1}^m e^{-bW(Y_{h_j})}\prod_{j=1}^{m+1} k_j$
up to a scalar. Here $k_j$ is the integrated kinetic factor
between the adjacent paired readings. This product follows by
the actual temporal transfer on each side, without a change of
wall measure. Denote by $\mathcal Q_j(v,w)$ the negative
geodesic Hessian of $\log k_j$ on both endpoint velocities,
with both time fronts included. Thus $\mathcal Q_j$ has exactly
(69) and the negative conditional score variance of §§41–44.
For any real coefficients $c_j$ one has

$$
 \begin{split}
 \left(\sum_{j=1}^{m}(c_j-c_{j+1})
       E_{\pi_*}\sum_i\langle \nabla f_{ij},v_{ij}\rangle\right)^2
 \le &\left(\sum_{j=1}^{m+1} c_j^2
                      E_{\pi_*}|f_j-f_{j-1}|^2\right)\mathcal Q(v),\\
 \mathcal Q(v)=E_{\pi_*}\sum_i\Big\{
    &\sum_{j=1}^m \left[\operatorname{tr}((\nabla v_{ij})^2)
      +\tfrac{n_c}2\|v_{ij}\|^2
      + b\,\nabla^2W(v_{ij},v_{ij})\right]\\
    &+\sum_{j=1}^{m+1}\mathcal Q_j(v_{i,j-1},v_{ij})\Big\}.
 \end{split}                                                     \tag{78}
$$

Indeed pair the weighted divergence of the full list with
$\sum c_j(f_j-f_{j-1})$ and use (67) on the product.
The increments are orthogonal by (41), even at a fixed wall.

Taking $c_j=(-1)^j/2$ and
$v_{ij}=(-1)^j\nabla f_{ij}$, for example, bounds the square
of the summed gradient energy by $\varepsilon\mathcal Q(v)/4$.
The use of alternating increments was suggested independently
by the ConnesKK Codex analysis for an adapted Stein field. The version
here is for gradients or other tests using their own spatial
reading. It allows all the coupled-velocity subtractions of §42.
The alternation changes the sum in the flat coefficient of (71)
into a difference. Keeping (75) also in that case is why the
additional derivative in §43 matters.

## 46. A coupled compactness gain and its boundary qualification

Both terms in the **unintegrated** kinetic Hessian have extra
attenuation when two private temporal endpoints are available.
In this paragraph $C_F=(n_c^2-1)/n_c$, and set

$$
  q_2=\sqrt{\frac{7b}{7b+2C_F}},\qquad
  q_1=\sqrt{\frac{6b}{6b+C_F}}.
$$

At a fixed edge condition on the other temporal links.
The conditional negative log Hessian of its two sites is at most
$7b I$, by the two diagonal bounds $6b$ and a cross block
of norm at most $b$. Apply the Bochner estimate of (50) to the
constant-norm functions

$$
          U_p X_e U_q^\dagger a,\qquad
          U_p w_e X_e U_q^\dagger .
$$

Use the ordinary vector and Frobenius norms respectively and any
fixed vector $a$. Each has product Haar Laplacian eigenvalue
$2 C_F$ for the nonnegative sign convention. Their Dirichlet
densities are pointwise $2C_F$ times the squared norms by the
product rule. The unweighted Bochner identity for this constant
Dirichlet density gives the pointwise Hessian plus Ricci cost
$2C_F$ times that density. Thus the norm of the mean of either
is at most $q_2$ times its norm. When only one end is private
use $q_1$ by the same calculation at that end.

The first estimate controls the two diagonal terms in the
unintegrated negative kinetic Hessian by
$b q_2(|v|^2+|w|^2)$, since the eigenvalues of $-v^2,-w^2$
are nonnegative. For the $w^2$ term exchange the roles of the
endpoint banks, reversing the temporal links and taking
the conjugate trace. The second estimate bounds the cross term
by $2 b q_2 |v| |w|$.

Summing in (78), the coefficient per interior spatial bond,
including Ricci but before the magnetic and response-derivative
terms and before the independent mixed subtraction, is at most

$$
  4b q_2+n_c/2
       =4b-\frac{n_c^2-8}{14 n_c}+O_{n_c}(b^{-1}).
 \tag{79}
$$

For $SU(3)$ the margin is $1/42$. This estimate concerns
the simultaneous two-endpoint test in (78), not an isolated
single-layer application of (68). The lead Codex analysis has a
separate sharpening by optimizing simultaneous and opposite
generators and extending them to neighbors. The elementary
estimate here already exhibits why two fluctuating endpoints
matter. A boundary bond has instead $4 b q_1+n_c/2$, which
does not give the positive margin. The mixed correction in (75)
remains a distinct contribution.

The excess over the two-end coefficient just from boundary
bonds can be tested by a trace estimate. On each normal line
in one spatial half fix the common left frames along the line
by the actual normal transports. For the normal component of
a horizontal field $v$, telescoping its squared norm from the
boundary and averaging over the first $L$ steps gives

$$
 \sum_{\rm boundary}|v_{\rm normal}|^2
       \le C L^{-1}\|v\|^2+
             C\|v\|\|D_{\rm normal}v_{\rm normal}\|.
 \tag{80}
$$

Here $L$ can be any integer below half the width in steps,
and the derivative joins consecutive normal links in the common
frame. The estimate follows by Cauchy on the products of the
neighbor difference and sum. The exact Gauss relation replaces
that difference by the negative tangential covariant divergence
at each private site. Thus small relative tangential divergence
would remove the boundary penalty. This smallness is not a
consequence of the Gauss constraint by itself, and (79) cannot
be promoted to an energy gap by dropping (76) or the derivative
term.

## 47. A relative deficit in the observed scalar loss itself

There is a way to remove the magnetic potential and both remote
arc factors from a **central conditional comparison**. Use one
exact ambient Gaussian split of the Wilson time step,
[physical evolution (T12)–(T14)](pressure-and-transport.md)
and [projective motion §4](projective-motion.md). Here the
conditioning will keep the two neighboring spatial pairs and
then integrate the intermediate Gaussian surface and its
temporal rotations together. The first Gaussian coefficient
is allowed to depend on those rotations.

Fix a wall, pick the outer raw private pair $X$ at $h$ and
the inner raw private pair $Y$ at $h-a$ as in §36.
Take one scalar row $F=F(X)$ in the chosen wall frame and
$G=E[F\mid Y,Z]$. Let $F_s(q)=E[F\mid q,Z]$ be its
prediction on the fractional surface in the **outer** frame,
with $s$ in a fixed $[s_0,1-s_0]$, $0<s_0<1/2$.
Orient temporal links accordingly, so $V_e=U_p Y_e U_q^\dagger$
is the transported inner link. The shared temporal links on
the walls are fixed. At fixed $X,Y,Z$ the exact experiment is

$$
  p(U)\,dU\ \propto\
           \exp\left(b\sum_e\Re\operatorname{tr}(X_e^\dagger V_e)\right)dU,
 \qquad
  q=(1-s)X+sV(U)+\sigma\xi,\qquad
           \sigma^2=s(1-s)/b .                                   \tag{81}
$$

Here $\xi$ is standard independent real Gaussian noise on the
complex matrix entries of the private bonds. A subscript $q$
on $U_q$ denotes a site, distinct from the surface variable.
The two time fronts are disjoint.

Equivalently insert before integrating the temporal links the
product of the two kernels
$\exp[-b|q-X|^2/(2s)]\exp[-b|q-V|^2/(2(1-s))]$,
with their Gaussian prefactors. It gives the same Wilson law
on integrating $q$, and gives the Markov chain from $X$
through $q$ to $Y$ on integrating the private temporal links.
Use the same observed walls throughout. In particular at the fixed
endpoints $F_s$ is a function of $q$ with **no explicit
dependence** on $U$ in (81).

Define $r=F_s-(F+G)/2$. The two orthogonal prediction
increments give

$$
                    E_Z |r|^2=\tfrac14 E_Z|F-G|^2.                \tag{82}
$$

The following bound holds for every finite $b\ge1$ and fixed
$n_c\ge2$, with a positive constant depending on $s_0,n_c$:

$$
 \begin{split}
 \inf_{\ a_e\in T_{V_e} SU(n_c)} E_Z|r-\langle a,\xi\rangle|^2
       &\ge\frac{c}{b+c}\,E_Z|r|^2,\\
 \inf_{\ a_e\ {\rm arbitrary}} E_Z|r-\langle a,\xi\rangle|^2
       &\ge\frac{c}{b^2+c}\,E_Z|r|^2 .                             \tag{83}
 \end{split}
$$

The coefficients may be arbitrary functions of $X,Y,Z,U$.
The intercept subtracted in (82) is fixed. It cannot be made
an additional function of $U$. Otherwise the angular mean
fluctuation used in the proof would be lost. In particular these
bounds measure the part of the actual centered response missing
from the best linear bridge-noise reading, with the full temporal
rotation supplied for choosing its slopes.

## 48. A dimension-independent interpolation on the temporal product

For the proof condition on $X,Y,Z$ in (81) and write
$m(U)=E_\xi F_s$, $a(U)=E_\xi[\xi F_s]$.
Set $H_k$ equal to the real symmetric degree $k$ Hermite
tensor of the standard Gaussian, normalized so the degree $k$
part of $F_s$ has squared norm
$\|E_\xi[H_k(\xi)F_s]\|^2/k!$. Put

$$
 R^2=E_{U,\xi}|F_s-m-\langle a,\xi\rangle|^2,\quad
 L^2=R^2+\operatorname{Var}_U m,\quad
 A^2=E_U\sum_e |a_e|^2.
$$

Use real Frobenius norms. For $SU(2)$ all these $a_e$ lie
in the real quaternion subspace. In fact in the Markov formula
for $F_s$ all unnormalized inner products at $q$ use the
quaternionic endpoints and the remaining Gaussian factors cancel
in the ratio. Thus $F_s$ is independent of the perpendicular
Gaussian coordinates. For the other groups the full ambient
space is used.

All covariant derivatives here act on the private temporal product.
For $1\le k\le4$ and $\kappa=s/\sigma$,

$$
 \left\|\nabla^k m-\kappa(D^k V)^*a\right\|_{L^2(U)}
                   \le C b^{k/2} R,\qquad
                   M_4:=\|\nabla^4m\|_2\le C(\sqrt b A+b^2 R).
 \tag{84}
$$

The contraction in $(D^k V)^*a$ is only over the matrix slots
and the edge index. Differentiate the Gaussian density in its
mean, with $F_s$ held fixed. The terms of order $j$ in the
mean derivative are contractions of $\kappa^j E_\xi[H_j F_s]$
with $j$ derivatives of $V$ of total covariant order $k$.

The $j=1$ term was kept. Every other coefficient is bounded
in second norm by $\sqrt{j!}R$. For any fixed $l\ge1$,
the array $D^l V$ as a map from the tensor power of the
tangent space to the matrix list has a bounded operator norm
independent of the lattice size. Each edge uses only its two
endpoints, each nonempty list of derivative sites therefore
occurs at most six times, and the block derivatives are bounded
on the compact group. The tensor products obey the same fixed
order control. This proves (84). At a finite cutoff all the
prediction functions under consideration are bounded, with no
uniform supremum needed for differentiation.

Set $M_0=\|m-E_Um\|_2$, $M_k=\|\nabla^k m\|_2$.
For $1\le k\le3$,

$$
             M_k^2\le M_{k-1}(M_{k+1}+C\sqrt b\,M_k).
 \tag{85}
$$

Indeed move one derivative across by the weighted adjoint for
$p(U)$. For a tensor-valued one-form $B$ of fixed rank the
required estimate is
$\|\nabla^*B\|_2^2\le\|\nabla B\|_2^2+C b\|B\|_2^2$.
Move the divergence across as in (67). In addition to Ricci,
the negative log Hessian and the contraction of the two first
derivatives, one obtains the curvature commutator on the other
tensor indices. Each such curvature acts only when the two
derivative indices and the affected tensor index are at the
same site. The bound by $C_{n_c,k}\|B\|^2$ follows by
Cauchy in the fixed-dimensional block and summation over the
other indices. Ricci is constant and the full negative log
Hessian has upper bound $12b I$ by finite incidence. This
proves (85) with no dimension factor from the number of links.

Take $t=H\sqrt b$, $H\ge1$. The maximum of
$M_k/t^k$ for $0\le k\le4$ is at most
$C(M_0+M_4/t^4)$. In fact if the maximum is at an interior
index, (85) forces the preceding scaled norm to be at least
a fixed fraction of it. Continue at most three times, using
the same global maximum for each upper bound. Combining with
(84), for $1\le k\le3$,

$$
 \|(D^k V)^*a\|_2
    \le C_H b^{(k-1)/2} L+C(H\sqrt b)^{k-4} A .                    \tag{86}
$$

The constant on the last term is independent of $H$.
This use of the fourth derivative does not assume an externally
supplied bound on derivatives of $F_s$ or of the raw packet.

## 49. Why two derivatives suffice for the tangent directions

Pointwise on the temporal product let $\Pi_T a$ denote projection
onto $T_{V_e}SU(n_c)$ on each edge. Then

$$
  \begin{split}
   |\Pi_T a|&\le C\big(|(DV)^*a|+|(D^2V)^*a|\big),\\
   |a|&\le C\sum_{k=1}^3 |(D^k V)^*a| .
  \end{split}                                                     \tag{87}
$$

In this formula there are **no derivatives on $a$**.

For an edge with two private endpoints, the mixed derivative
between the two sites comes only from that edge. Up to fixed
unitary frame changes its values on two tangent generators
are the products $T_\alpha T_\beta V_e$, with a sign.
Their antisymmetric part tests all traceless skew directions
by the adjoint bracket identity. This proves the first bound
there and is the strictly non-Abelian step. For $n_c\ge3$,
(58) and its full-rank version in §43 test every matrix except
a multiple of $iV_e$. The derivative with two velocities at
one endpoint and one at the other includes $T^3 V_e$, by
repeating the first velocity on its geodesic and using the other
endpoint in the matching frame. A unit multiple of
$i\operatorname{diag}(1,1,-2,0,\ldots)$ has
$\operatorname{Im}\operatorname{tr} T^3\ne0$.
Thus the third derivatives also detect the missing component.
For $n_c=2$ the second derivatives already span the quaternionic
space containing $a_e$. The lower singular values just used
are those of fixed finite-dimensional maps in orthonormal frames.

At each private site next to a fixed wall there is only one
incident normal edge ending on that wall. Subtract the known
interior contributions from the one-site derivative arrays.
At first order they cost only the interior tangent projections,
since the derivative of each incident $V_e$ is tangent.
The boundary direction is then read by $T V_e$ in the frame
with private tail. For the full bound use the repeated one-site
geodesic derivatives $T^k V_e$, $1\le k\le3$.
Polarization of the squares gives the symmetric products, the
first derivatives give the skew directions and the cubes supply
the same missing trace when required. For this bound the
subtracted interior terms cost their already estimated full
norms. Summation over the bounded incidence proves (87). In
particular no assumed distribution of the response between the
wall and the interior enters this step.

By (86)–(87),
$A\le C_H b L+C'(H\sqrt b)^{-1}A$.
Choose one fixed sufficiently large $H$. Thus

$$
           A\le C b L,\qquad
           \|\Pi_T a\|_2\le C\sqrt b\,L .                          \tag{88}
$$

The second statement uses just the first two bounds of (86)
after the first statement has been substituted. In (81) at
fixed $X,Y,Z$ the variance of $F_s$ is $A^2+L^2$.
Consequently this central conditional variance pays more than
its first Gaussian coefficient by at least

$$
       c\left(b^{-1}E_U|\Pi_T a|^2+b^{-2}E_U|a|^2\right).
 \tag{89}
$$

The slopes $a(U)$ can be strongly modulated by the drawn
temporal links. The error terms in (84), charged against the
higher Gaussian coefficients, are what allow that dependence.

## 50. Consequence for one independent measured refill

The region refilled in (89) is the intermediate surface together
with its temporal transports at **fixed outer and inner raw
spatial pairs**, and at the original wall. The variance in (89)
is exactly half the squared difference of two independent such
refills. This is the intermediate reading in the original kinetic
kernel with one Gaussian split.

To obtain (83), add the squared difference of $E_{U,\xi}F_s$
from $(F+G)/2$ to the central variance on both sides.
At these fixed endpoints the best unrestricted slope in
predicting $r$ by $\langle a,\xi\rangle$ is exactly the first
coefficient used in §48. For tangent slopes it is its orthogonal
projection. The errors are the total second moment minus the
squared norms of the respective projections. Use (88) and
then integrate the endpoints. This proves (83).

In particular for the same whitened two rows and the same
determinant law as (47), sum (82) and (83) over those rows
before the wall average. The sum of the two second moments of
$r$ averaged over $\pi$ is $\ell/2$. At least
$c\ell/[2(b+c)]$ of this sum lies outside the tangent linear
reading, even if the slopes use every spatial endpoint and
temporal transport in (81) and are chosen anew in each
conditional experiment. The same proof applies to the actual
skew scalar after holding the independent other arm fixed.

For comparison a linear signal in a noncompact Maxwell Gaussian
bridge can have $F_s$ affine in the determining Gaussian noise
at the fixed endpoints. End-point independent linearized
tangential transport in that theory has zero mixed derivative.
There is then no counterpart to (89). The Wilson contribution
is a strict **relative** deficit. The argument does not bound
$\ell$ itself below by a uniform positive multiple of $a$.
It also does not assign the remaining scalar error entirely to
a non-Abelian angle, since the higher Gaussian chaos can pay
part of (89).

## 51. A sharper pointwise separation using gauge invariance of the actual predictor

There is a shorter estimate for the actual measured $F_s$ which
also improves the ambient bound in (83). It gives a positive
commutator term **in addition to** the compact-group contribution
before averaging the temporal links. It requires the gauge
invariance of the measurement. The mixed-derivative comparison
of §§48–49 separated the angular mean and the higher chaos without
using this infinitesimal identity.

At fixed $X,Y,Z,U$ write $c=(1-s)X+sV$. In this section
$a=E_\xi[\xi F_s]$ is the first Hermite coefficient, not the
mesh. Put

$$
  B=E_\xi[(\xi\otimes\xi-I)F_s],\qquad
  (\mathscr D_c k)_e=k_p c_e-c_e k_q,\quad e=pq ,
$$

where $k$ is a site Lie-algebra field and vanishes on fixed wall
vertices. Sum over the spatial bonds at both time fronts. The
actual $F_s$ is invariant under gauge changes at the private
vertices in the chosen frame. This follows by the same change of
the integrated outer links, using the gauge invariance of the
stress probes and the two-cut kernels at fixed walls. The ambient
Gaussian law is orthogonally invariant. Thus as a function of its
center $c$, the Gaussian convolution $E_\xi F_s(c+\sigma\xi)$
is invariant and its gradient $a/\sigma$ is equivariant. This
holds for **arbitrary** ambient $c$, before inserting the one in
(81). Differentiating gives

$$
                \mathscr D_c^*a=0,\qquad
                  B\mathscr D_c=\sigma\mathscr D_a .
 \tag{90}
$$

This calculation uses a constant wall frame. There is no
differentiation of a conditional prediction formula with respect
to a moving wall or an unmarked vacuum density.

Take one coordinate row of $B$ for an edge $e$, say the
ambient vector $b_0=B^* e_\alpha$.
Here $e_\alpha$ is a real unit matrix coordinate of that edge.
The vector $r=\mathscr D_a^* e_\alpha$ has support at its
private endpoints. Restrict $\mathscr D_c$ to those endpoints,
and write $M_c$ for the corresponding Gram. By (90) the adjoint
of the restricted map takes $b_0$ to $\sigma r$.
Thus $r$ lies in the range of $M_c$ and

$$
  |b_0|^2\ge\sigma^2 r^{\mathsf T} M_c^+ r,\qquad
  M_c\preceq(1-s)M_X+sM_V .
 \tag{91}
$$

The superscript $+$ denotes the inverse on the range extended
by zero. The inequality for the Grams is the convexity of the
square norm of the **linear** site variation. At an interior
edge of a sufficiently large spatial lattice the Gram at a
unitary array $X$ is

$$
             M_X=
       \begin{pmatrix}6I&-\operatorname{Ad}_{X_e}\\
            -\operatorname{Ad}_{X_e}^*&6I\end{pmatrix}.
$$

It includes the changes of every other edge incident on those
two sites. At an edge into the wall only the block $6I$
remains. If a direction is reversed take the matrix adjoint
and transform its velocity with it. These formulas are unchanged
up to the corresponding isometries.

Write $n=n_c$ and ${\rm tl}(M)=M-I\operatorname{tr}(M)/n$
for arbitrary complex matrices. The scalar inequality
$1/x\ge1/7+(7-x)/49$ on $0<x\le7$ applies on the range
in (91). At an interior edge sum its correction over the rows
of that edge. For the $X$ part this gives

$$
 \sum_\alpha r^{\mathsf T}(7I-M_X)r
    =\sum_T\|T a_e-a_e X_e^\dagger T X_e\|^2
    =2n\|{\rm tl}(a_e X_e^\dagger)\|^2 .
 \tag{92}
$$

Indeed $7I-M_X$ is the Gram of the sum of the two components
in the common frame. Its contraction therefore uses the generators
$T,\operatorname{Ad}_{X_e^\dagger}T$ simultaneously. The
commutator Casimir acts on the complex traceless matrices by
complex linearity, or separately on their Hermitian and skew
parts. The same computation applies to $V$. For the first term
of the scalar inequality,
$\sum_\alpha |r|^2=2C_F |a_e|^2$ by the two endpoint
generators. Into the wall this is $C_F|a_e|^2$, with Gram
at most $6I$.

Set

$$
  \mathcal T_e=(1-s)\|{\rm tl}(a_eX_e^\dagger)\|^2
                         +s\|{\rm tl}(a_e V_e^\dagger)\|^2 .
$$

Gaussian orthogonality leaves the squared second-chaos norm
$\|B\|^2/2$ in the variance after the constant and linear
coefficients are deleted. Hence, pointwise in $X,Y,Z,U$,

$$
 \boxed{\quad E_\xi|F_s-m-\langle a,\xi\rangle|^2
   \ge \sigma^2\left[
       \frac{C_F}{7}\sum_{\rm int}|a_e|^2
       +\frac{C_F}{12}\sum_{\rm wall}|a_e|^2
       +\frac{n}{49}\sum_{\rm int}\mathcal T_e\right] .\quad}
 \tag{93}
$$

The word wall in these sums means a private bond with one fixed
end. The first two terms are present also for compact phase rotations.
The third is the squared action of the non-Abelian brackets in
(92). No exceptional probability, smooth-background prescription,
or inverse of the small source Gram is involved. In particular
the part of (83) for all ambient directions improves to a coefficient
$\sigma^2 C_F/(12+\sigma^2 C_F)$ for these gauge-invariant
readings. This follows by adding the mean fluctuation and any
intercept error to the left in (93), as in §50.

## 52. The boundary angular part and the actual weights

Orient every bond into a wall with private tail. At either
endpoint of an interior bond, the squared norm of the tangent
functional of $a_e$ at the **nonunitary** center $c_e$ is
at most $\mathcal T_e$. At the tail this means
$\|\operatorname{proj}_{\mathfrak{su}(n)}(a_e c_e^\dagger)\|^2$.
Use the analogous right projection at the head. These assertions
follow by convexity and the equality of the two traceless
Frobenius norms under the corresponding frame changes at a
unitary array. Equation (90) reads as the sum of these signed
functionals being zero at each private vertex. Therefore

$$
  \sum_{\rm wall}\|\operatorname{proj}_{\mathfrak{su}(n)}
                                 (a_e c_e^\dagger)\|^2
      \le 10\sum_{\rm int}\mathcal T_e .                          \tag{94}
$$

In particular the last term of (93) controls $n\sigma^2/539$
times the sum of all the squared tail projections, including
the private ends at the walls. This conclusion needs no estimate
that a prescribed fraction of a response stays far from the
fixed walls.

For the determinant experiment use (93) row by row with the
same $G^{-1/2}$ as (47), or contract the positive quadratic
forms in the two sources with $\operatorname{adj}G$. Integrate
over (81), the original conditional spatial law and the walls
with weight $\pi_h$ in (47). The extra factor $|f|^2/2$ in
(48) is used only when passing to the squared signal as a
probability law. Equivalently one may freeze the whole opposite
private history and apply the inequality directly to the scalar
skew response, with normalization by $P_h$ only afterwards.
In particular arbitrary scalar drift in that frozen history
does not enter (90)–(93). Strictness of the angular term for a
specific signal still requires a size estimate for its projections.
The next argument controls part of the complementary case.

## 53. An adjoint correction even on the complementary directions

One positive term omitted from (91) handles responses supported
on scalar normal directions or on the wall bonds. Retain the exact
polarization identity

$$
  M_c=(1-s)M_X+sM_V-s(1-s)M_{V-X}.
$$

For a wall bond use $1/x\ge1/6+(6-x)/36$ in (91).
For an interior bond use the previous $1/7$ bound with its
$1/49$ correction.

For each private edge $e$ fix one **other** spatial edge $j(e)$
at its private tail, orienting that other edge outward for the
calculation. This is possible on the stated cubic geometry. Its
other endpoint is outside the endpoints of $e$. Hence the
correction from that row of $M_{V-X}$ is the square of left
multiplication on $\Delta_j=V_j-X_j$ by the tail generator,
without an opposite-end contribution. The contraction against all
the rows of $a_e$ from (91) costs at least

$$
  \operatorname{tr}_{\mathfrak g}
      \big((L_{a_e}^*L_{a_e})(L_{\Delta_j}^*L_{\Delta_j})\big)
       \ \ge\ \frac{n^2+2}{2n^2}\,|a_e|^2|\Delta_j|^2,
       \qquad L_M T=T M .                                       \tag{95}
$$

Indeed the entries of $L_M^*L_M$ are the symmetric generator
products paired with $-MM^\dagger$. The symmetric part of
(58), by polarization in general dimension, gives exactly the
displayed lower term plus
$(n^2-4)\operatorname{tr}(a_e a_e^\dagger\Delta_j\Delta_j^\dagger)/(2n)$.
The extra term is nonnegative, including at $n=2$.

Write $P_j=V_j X_j^\dagger$ and

$$
  |\Delta_j|^2
  =\frac{|n-\operatorname{tr}P_j|^2}{n}+n\,d(P_j),\qquad
  d(P)=1-\frac{|\operatorname{tr}P|^2}{n^2}
            =\frac{\|I-\operatorname{Ad}_P\|_{\rm HS}^2}{2n^2}.
 \tag{96}
$$

The last equality follows from the conjugation character on
complex matrices, after removing the constant scalar. The first
term occurs already for a compact phase. The term $d$ sees
only projective rotation. Thus, **in addition to all three terms**
in (93), one can keep the following contribution:

$$
      \sigma^2 s(1-s)\frac{n^2+2}{196 n}
                 \sum_e |a_e|^2 d(P_{j(e)}).
 \tag{97}
$$

The sum uses every private edge, including those ending on walls.
This is pointwise in $U$, so correlated choices of $a$ are
allowed. A choice of the neighboring bond depending on $U$
is unnecessary and will not be made.

## 54. How much the adaptive coefficient can follow a small adjoint angle

Return to (81) at fixed raw spatial endpoints and fixed walls.
For each $e$ let the derivative in this paragraph act at the
private temporal site at the tail of $e$, holding the other
temporal sites fixed. Write $d_e=d(P_{j(e)})$.
The adjoint Casimir gives exactly

$$
  \Delta d_e=\frac{2(n^2-1)}n-2n\,d_e,\qquad
                   |\nabla d_e|^2\le C_n d_e .
 \tag{98}
$$

The gradient bound follows by differentiating the square norm in
(96). Both statements hold for every choice of fixed adjoining
matrices. Let $\ell=\log p(U)$ for the actual temporal law.
Define

$$
  D=\sum_e E_U d_e |a_e|^2,\qquad
  J=\sum_e E_U|\nabla a_e|^2 .
$$

By the first identity of (98) and a single-site integration by
parts,

$$
 \frac{2(n^2-1)}n A^2
  \le 2nD+C_n\sqrt D\left(\sqrt J+
             \Big[\sum_e E_U |a_e|^2|\nabla\ell|^2\Big]^{1/2}\right).
$$

The score in each summand is only at its own site. Its cost is
bounded by $C_n(b A^2+J)$ for the sum of squares. Indeed
integrate the score times $|a_e|^2$, use the $6b$ bound for
each diagonal derivative of the negative log density, and absorb
one half of the weighted score square by Cauchy. No moment
estimate under an adversarially imposed wall is being imported.

Differentiating the first Gaussian coefficient gives exactly
$\nabla_U a=(s/\sigma)B\mathscr D_V$.
The operator norm of $\mathscr D_V$ is at most $\sqrt{12}$
by the degree bound. Thus
$J\le C_{s_0} b R^2$ by the second Gaussian chaos. Since
$D\le A^2$, the last estimates yield

$$
           D\ge \frac{c_{n,s_0}}{b}\,
                         \frac{A^4}{A^2+R^2}.                    \tag{99}
$$

Use zero at a zero denominator. This bound holds also with all
quantities averaged over the spatial endpoints and walls, or
summed over the two rows in (47), by Cauchy in the ratio.
In particular the averaged **extra adjoint term** in (97)
is at least

$$
                   \frac{c_{n,s_0}}{b^2}\,
                         \frac{A^4}{A^2+R^2} .
 \tag{100}
$$

No derivative of $p_h(Z)$, of the selected frame or of the
observation with respect to a private time-zero variable was
used. The amplitude near the center of the group was controlled
by its variation instead of an independence assumption about
the fitted direction.

## 55. Normalized consequence and what is missing

Sum in the common whitened frame and integrate with $\pi_h$.
Use $A^2,R^2$ now for the integrated quantities. The first
Gaussian variance $A^2$, the higher Gaussian variance $R^2$
and the squared mean discrepancy at fixed $X,Y,Z,U$ sum exactly
to $\ell/2$ by (82). If $A^2\ge \epsilon\ell/2$, then (100)
gives an extra adjoint payment of at least
$c_{n,s_0}\epsilon^2\ell/(2b^2)$, **beyond** the compact
Casimir terms of (93). If $A^2<\epsilon\ell/2$, at least
$(1-\epsilon)\ell/2$ of the centered signal was missed by
all the linear Gaussian readings to start with. The second
case can include the conditional temporal mean. Neither case
assumes a common pair of color directions on different walls.

This is a non-Abelian separation for an actual one-step
observable. The positive terms have been retained after the
conditional vacuum factors were canceled, rather than estimated
by the full unmarked force covariance. They charge a **fraction
of a loss**. The absolute size of that loss relative to the
normalized total variance of the two Ward predictions is still
needed. In particular a factor $b^{-2}$ multiplying $\ell$
cannot be iterated as a mass per step. The argument does not
prove a physical gap.

## 56. A uniform relative increment beyond the compact coefficient

The two cases of §55 can also be combined. Write $T=\ell/2$,
$x=A^2/T$ when $T>0$, and $\beta_0=\sigma^2 C_F/12$.
Thus $1-x$ is the relative squared residual with the optimal
ambient first coefficient and the prescribed midpoint intercept.
Since $A^2+R^2\le T$, (93) and (100) give

$$
           1-x\ \ge\ \beta_0 x+\frac{c_{n,s_0}}{b^2}x^2 .
$$

If $x\le1/(2(1+\beta_0))$ use the left side directly.
Otherwise use the squared term on the right. With a possibly
smaller positive constant, independent of $b\ge1$,

$$
 \boxed{\quad 1-x\ \ge\
           \frac{\beta_0}{1+\beta_0}+\frac{c'_{n,s_0}}{b^2}.\quad} \tag{101}
$$

The same proof with $T=E\operatorname{Var}_{U,\xi}(F_s\mid X,Y,Z)$
gives the corresponding result for the actual **intermediate**
refill, using the best intercept depending only on $X,Y,Z$.
Equation (101) is a uniform improvement of this particular compact
bound. The second term uses the explicit adjoint correction in
(96). No assertion that this is the optimal coefficient in a
compact Abelian model is necessary.

## 57. A mandatory Hessian cost for the unsplit gradient test

There is another non-Abelian term with the opposite implication
for (78). On a raw spatial layer in the private region let
$\eta=\nabla f$ for any smooth gauge-invariant real $f$.
The infinitesimal gauge $k$ acts by
$(D_X k)_e=k_p-\operatorname{Ad}_{X_e} k_q$ in
left-multiplication coordinates. The gradient transforms by the
adjoint at the tail. The bi-invariant Levi-Civita connection in
these coordinates contributes
$-[k_p-\operatorname{Ad}_{X_e} k_q,\eta_e]/2$, so

$$
  (\nabla^2 f)(D_X k)_e=
           \tfrac12[k_p+\operatorname{Ad}_{X_e}k_q,\eta_e].
 \tag{102}
$$

For an interior output edge take the two endpoint values $T$
and $\operatorname{Ad}_{X_e^\dagger}T$, zero elsewhere. Their
velocity costs $10|T|^2$ by the Gram in §51. Orthogonal
generators give orthogonal input vectors, and the output in
(102) is $[T,\eta_e]$. For an edge into the wall the one
generator costs $6|T|^2$ and gives half that bracket. Summing
the squared projected rows gives the deterministic bound

$$
        \|\nabla^2 f\|_{\rm HS}^2\ge
             \frac n5\sum_{\rm int}|\eta_e|^2+
             \frac n{12}\sum_{\rm wall}|\eta_e|^2 .
 \tag{103}
$$

One sums different output rows, so there is no overlap factor
from using different input projections for neighboring edges.
If only the interior-interior Hessian is taken, keep on the
right only those interior edges whose two endpoints have no
incident wall bond.

At an output edge far enough from a fixed wall to use all ten
other nearest neighbors, one can use the lead Codex analysis’s extension
of the simultaneous vertex rotations. Give these neighbors the
same velocities transported along their incident edges, multiplied
by $t=5/34$. Each of the ten such edges costs
$(1-t)^2|T|^2$, the four edges joining two of the neighbors
cost at most $4t^2|T|^2$ each and the 42 edges to the exterior
cost $t^2|T|^2$ each. Thus the squared operator norm of the
map from $T$ into the input is at most $145/17$. The output
row is unchanged, and the inequality
$\|L S\|_{\rm HS}^2\le\|S\|_{\rm op}^2\|L\|_{\rm HS}^2$
needs no orthogonality of these extended inputs. This improves
the first coefficient there to $34n/145$.

The trace in (78) for the actual gradient test contains this
positive Hessian cost. It is an obstruction to throwing away
the response term when comparing the compact kinetic margin to
the remaining magnetic contribution. The term vanishes from
this calculation for a commuting algebra. The signed magnetic
pairing in (76) still has to be controlled on the same response.

## 58. A concentration bound for a wall-dependent subspace

This controls the possibility that the observed pair changes
its basis and even its whole plane during a long interval.
Use the bounded signed-cell comparison of
[growing bridges §§25,30–31](growing-bridges.md) on the
same underlying Wilson law. Its input needed here is the
following overlap tail. Let $f_i$ be deterministic real tests
of $m$ patches in one private history, $|f_i|\le1$, on a
tangential string, with compact supports in a fixed-size
neighborhood of the wall. Put $x_i=f_i-E_Z f_i$ and
let $x'$ denote the independent reflected copy conditional
on $Z$. For any fixed $u>0$ the positions may be taken
with a sufficiently large **constant** spacing $d(u)$ so that

$$
           \Pr\{\textstyle\sum_i x_i x'_i>u m\}
                            \le C_u e^{-c_u m}.                  \tag{104}
$$

Probabilities of raw arrays here and below mean the ordered upper
limits at each prescribed finite geometry. Tests can vary with
the regulator. The constants can depend on the fixed support.

For clarity on the constant spacing, in the proof of (72) there
choose a sufficiently large comparison scale $T_0=T_0(u)$
once. This makes the linear signed-cell cost $C_A T_0^{-A}$
smaller than a fixed sufficiently small multiple of $u$. Use
the corresponding fixed cells and interpolation weights for every
subsequent $m$. The full tiling at the returning period is
taken before shortening the replicated root of **each individual
cell** to the comparison cube. The comparison cube does not
have to contain the original list of $m$ positions. At fixed
$m$ the return can contain this list with the closing gap
of §25 and arbitrary fixed slack. The exponential test in §31
then gives (104) with its parameter a sufficiently small constant
times $u$. This only uses a fixed-threshold version of that
argument. For unaveraged link formulas use their local gauge
averages when the original test requires gauge invariance.

Write $C(Z)=E_Z[xx^{\mathsf T}]$. For each fixed $0<\delta<1$
there are $d,\gamma,c,C_0>0$ such that

$$
  \Pr_Z\left\{\sum_{j=1}^{\lfloor\gamma m\rfloor}
                  \lambda_j(C(Z))\ge\delta m\right\}
                         \le C_0 e^{-c m} .                      \tag{105}
$$

The eigenvalues are ordered decreasingly. To see the distinction
from a bound on the largest eigenvalue, suppose that a rank-$k$
subspace $E$ of $\mathbb R^m$ captures mean square
$\delta m$. Since $|x|\le2\sqrt m$, the event
$|\Pi_E x|\ge\sqrt{\delta m/2}$ has conditional probability
at least $\delta/8$. A half-net on the unit sphere of $E$
of cardinality at most $5^k$ gives a vector $z$ for which

$$
 \Pr_Z^{\rm arm}\{z\cdot x\ge\sqrt{\delta m/8}\}
                              \ge(\delta/8)5^{-k}.
$$

Condition both independent copies on this same event at the
chosen wall. The conditional expectation of their **full**
inner product is the squared norm of the common conditional
mean, at least $\delta m/8$. The uncontrolled orthogonal
complement cannot reverse this lower estimate. Since the inner
product is at most $4m$, the probability of exceeding
$\delta m/16$ is at least $\delta/64$ under this further
conditioning. Thus in the original conditional experiment the
tail costs at worst a factor $C_\delta 25^k$ on passing from
(104) to the exceptional wall probability. Choose
$\gamma\log 25<c_{\delta/16}/2$. This proves (105).
No covering of all possible planes at different walls is needed.

## 59. All nonlinear readings of fixed-resolution patches

At slot $i$ take the stochastic observation of the growing-bridge analysis
§31, with density $q_{i,z}$ between $e^{-H}$ and $e^H$
relative to a fixed probability reference. Its input lies in
the prescribed compact private patch separated from the wall.
Keep $H$ fixed. For variables of the private history define
$P_i$ as conditional prediction onto the centered observation
at fixed $Z$, including the observation randomness in the
target norm. For every fixed $\delta>0$, on enlarging the
spacing and choosing a sufficiently small fixed $\gamma>0$,
off a wall set of probability at most $C e^{-c m}$ one has

$$
  \sup_{\dim E\le\gamma m}
       \sum_i\operatorname{tr}_{E}(P_i^*P_i)\le\delta m .
 \tag{106}
$$

Here $E$ ranges over subspaces of the centered conditional
history space, including choices depending on all of $Z$.
One can restrict to the sector invariant under interior gauges.
In that case take local gauge averages of the density tests.
The bound concerns every nonlinear function of the indicated
observation, with no bound on its own amplitude.

Indeed for each unit direction $e$,

$$
 \|P_i e\|_Z^2
       =\int \frac{|E_Z[e q_{i,z}]|^2}{E_Z q_{i,z}}\,dz
       \le e^{3H}\int |E_Z[e f_{i,z}]|^2\,dz,\qquad
                   f_{i,z}=e^{-H}q_{i,z}.
$$

Apply this to a basis of $E$. For any fixed tuple of output
values, the sum on the right before integration, without $e^{3H}$,
is bounded by the Ky Fan sum of (105) for the corresponding
centered tests. This is the Gram identity for their synthesis
operator. The sum is at most $m$ by boundedness.
If the integral is at least $\delta e^{-3H}m$, then at least a
fraction $\delta e^{-3H}/2$ of the tuples have Ky Fan sum at
least $\delta e^{-3H}m/2$. Use (105) at this threshold and
integrate over the tuples. This proves (106).

## 60. The actual changing Ward planes under a single determinant law

Use the spectral-tail choice $\lambda=\lambda_N$ of §32,
and let the initial law be
$d\pi_0=p_0(Z)dP_Z/P_0$ for the detector of §27. This law
weights by the actual response at the original single layer.
It remains fixed in this section. On its support $p_h>0$
for all the later $h$ of (41). By Jensen,

$$
 E_{\pi_0}\log(p_{N/2}/p_0)
       \le \log(P_{N/2}/P_0)\le10\lambda_N N=o(N).
 \tag{107}
$$

Write $E_h=E_h(Z)$ for the subspace generated by the two rows,
viewed in one common conditional private **history** Hilbert
space. For $h'\le h$, projecting $E_h$ to the pair at $h'$
takes it into $E_{h'}$ by (41). By (43),

$$
  \|(1-\Pi_{E_{h'}})\Pi_{E_h}\|^2
                      \le 1-p_{h'}/p_h
                      \le\log(p_h/p_{h'}).
 \tag{108}
$$

For $h\in[N/4,3N/8]$ choose fixed-resolution observations $A_h'$
in a compact patch translated to the time $h$ at fixed positive
normal clearance from the spatial wall, with a fixed upper bound
on that distance. The same proof works at $-h$. Write $P_h'$
for prediction onto this centered patch observation given $Z$.
Then

$$
  E_{\pi_0}\operatorname{av}_{h}
      \sup_{\substack{e\in E_h\\\|e\|_Z=1}}
               \|P_h' e\|_Z^2 \ \longrightarrow\ 0 .               \tag{109}
$$

Here the average can run over the mesh positions in the stated
interval. The physical limits at each $N$ precede $N\to\infty$.
The estimate is for a prescribed placement rule, with the
measurement tests themselves allowed to use the whole wall.

To prove it, fix $\epsilon>0$. Use (106) at threshold
$\epsilon$ and its fixed spacing $d$, so a string of slots in
the interval has $m\asymp N/d$. At each wall group the slots
by bins of width $\epsilon$ in $\log(p_h/p_0)$, and let
$E$ be the span of the **earliest** plane of every occupied
bin. Every unit direction of every slot has squared distance
at most $\epsilon$ from $E$ by (108). Also

$$
          \dim E\le2+2\log(p_{N/2}/p_0)/\epsilon .
$$

The event that this exceeds $\gamma m$ has $\pi_0$-probability
tending to zero by (107) and Markov. The exceptional set of (106)
also has vanishing $\pi_0$-probability by (49), since $m$
is proportional to $N$ and $\lambda_N\to0$. At every other
wall the mean in (109) on the string is at most
$2\epsilon+2m^{-1}\sum_h\operatorname{tr}_{E}((P_h')^*P_h')\le 4\epsilon$. Average strings of the same mesh-rounded spacing
over the starting offset to cover the full interval. This uses
a uniform bound for each deterministic offset and no union over
offsets. The signed-cell estimate permits these shifts by
tangential translation invariance and fixed-geometry rounding
on the returning periods. Sending $\epsilon$ to zero proves
(109).

The same $h$ can be selected to have the two bounds in (44)
with $\pi_0$ in place of $\pi_h$, while satisfying the
vanishing prediction in (109). Indeed average the log-increment
bounds in (43) over $h$ at each wall first, then use (107).
Markov at a sufficiently large fixed multiple of the resulting
means leaves a positive fraction of the interval for both lags.
The average (109) still vanishes on that fraction.

This excludes a fixed-resolution local carrier for the moving
two-dimensional response under the initial determinant law,
including arbitrary modulation of its basis by the walls.
It does not cover the union of arbitrarily many such patches,
a growing-resolution aperture or an individual moving weight
$\pi_h$ in (109). It is compatible with a weak but nonzero
compact reading at each fixed $N$ in §27 and the independent
[compact detection estimate](bridge-markers.md). The response
can still use collective information across the conditional half.

## 61. When the moving determinant law can be retained too

If $\lambda_N\sqrt N\to0$, a stronger form of (109) holds with
$\pi_h$ separately at each measurement. This assumption on the
spectral tail is additional. Partition the tested interval into
blocks of physical length $\sqrt N$ up to harmless integer and
endpoint roundings. By (42) the mean block increment of $\log P_h$
is $O(\lambda_N\sqrt N)=o(1)$. Discard a vanishing fraction
of blocks so the remaining increments tend uniformly to zero.

On such a block write $s$ for its start and $t$ for its end.
Monotonicity gives $\pi_h\ge(P_s/P_h)\pi_s$ for every $h$ in
the block, so their total variation distances tend uniformly
to zero. Repeat (107)–(109) with reference $\pi_s$ and this
block, using
$E_{\pi_s}\log(p_t/p_s)\le \log(P_t/P_s)$.
Now (49) costs at most ${\rm poly}(N)e^{8\lambda_N N}$
in second norm, whereas (106) has $m\asymp\sqrt N$.
This is precisely where the extra spectral-tail condition is
used. The error stays small on the whole family by averaging the
bounds, without a union over all starting positions. This proves
the moving-weight average and permits simultaneous selection
with (44) as before.

## 62. One raw marginal and a subexponential choice of lists

For a single prescribed **raw** private patch $A_h$, take
a conditionally unit direction $e_h\in E_h(Z)$, arbitrarily
chosen as a function of $Z,h$. Use the law with wall marginal
$\pi_0$ and unchanged private conditional laws. Then

$$
   \operatorname{av}_h
     \|\mathbb E_{\pi_0}[e_h\mid A_h]\|_1 \longrightarrow0 .
 \tag{110}
$$

Indeed, at every position choose the sign testing the conditional
expectation in this equation. This is one deterministic bounded
function of the patch at that regulator. Its gauge average
preserves the pairing. Apply (105) to this list and the same
logarithmic grouping as in (108), and then Cauchy over the mean
squared pairings. One may retain a compact piece of the local
wall in the patch if the signed-cell hypotheses (104) hold for
that support. This statement does not give the prediction
conditioned on the **whole** $Z$ in (110).

For (106)–(109) one may additionally allow a wall-selected list
from a prescribed family of $\exp(o(N))$ whole lists of
measurements with the same fixed bounds. At a fixed threshold
the union of the exceptional sets still has ordinary wall
probability exponentially small in $N$. Use (49) only after
that union. The spatial and temporal placement of each list
must still meet the common cell margins. In particular this
does not allow exponentially many independent adaptive choices
at a positive density of the slots.
