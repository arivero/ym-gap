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

**Closed route: additive reconstruction of the odd slit as a gap test.** Free Maxwell is gapless in spin two and satisfies [touching halves (14)](touching-halves.md) on any fixed window of positive mass, with a constant that depends on the window $W$, so the same estimate for Wilson would not give a gap. It follows from the next bound for the two-photon stress, valid also with $J=\mathbb E[F\mid Z]$ in place of $F$ on the left ([proof](https://github.com/arivero/ym-gap/blob/c449cd97ba747698896aa2d083cde789a889be26/notes/wilson/ward-pairs.md?plain=1#L194-L350)).

$$
 \boxed{\quad\sum_{Q=2^j\ge2}
       \frac{\|\Pi_{W,Q} F\|^2}{\log Q}
                   \le C_W D(F).\quad}
 \tag{10}
$$

For the isotropic Wilson law, complete-wall conditioning gives the deficit in §3. What is missing is the two-slot control (4) together with an angular projection at fixed positive mass.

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

## 8–17. Two earlier arguments and the inputs kept from them

Two earlier operator arguments for non-additivity without the walls (§§8–17: commuting phases; fourth moments with $D>17$) are superseded by §§21–26; they, the $L^4$ bound (21) and the phase identity (22)–(24) remain in the [earlier version](https://github.com/arivero/ym-gap/blob/c449cd97ba747698896aa2d083cde789a889be26/notes/wilson/ward-pairs.md?plain=1#L421-L1163). Kept inputs: two-cut space (12), cuts $X,Y$ at $0,R/2$; local translation charge and stress projectors of [transverse displacement](../transverse-displacement.md); spacelike locality. Equation (23), cited in what remains, is there too.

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

* Use the exact local spatial-translation charge commutator on the word
  domain, locality at spacelike separation, and the spectral stress
  projectors of [transverse displacement](../transverse-displacement.md).
  The charge is normalized so the commutator with a field translated
  along axis 2 is $\pm i\partial_2$ of that field.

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

The joint two-endpoint Hessian is [projective transport (13)–(16)](../projective-transport.md), with a better margin at every $N\ge2$ ($n_c=N$ below). For fixed endpoint velocities the variance left after all one-site subtractions is at least $c_Nb^{-1}(|v|^2+|w|^2)$; on a single-site gauge orbit the kinetic term cancels the whole variance, so it is no gauge mass. Proofs in the [earlier version](https://github.com/arivero/ym-gap/blob/c449cd97ba747698896aa2d083cde789a889be26/notes/wilson/ward-pairs.md?plain=1#L2965-L3265). Equation (72), cited in what remains, is there too.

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

The test over consecutive layers on the reference weight $d\pi_*=(\det G_*)dP_Z/(2P_*)$, alternating or with general coefficients $c_j$, is [projective transport (17)](../projective-transport.md) with the margin of its (16). If $P_{h_{m+1}}/P_*\le1+\varepsilon$ the summed squared increments there are at most $\varepsilon$. Equation (78), cited in what remains, is in the [earlier version](https://github.com/arivero/ym-gap/blob/c449cd97ba747698896aa2d083cde789a889be26/notes/wilson/ward-pairs.md?plain=1#L3291-L3441).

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

For gauge-invariant rows (93) gives both lines of (83): the part of $r$ missed by any linear bridge-noise reading is at least $\sigma^2C_F/(12+\sigma^2C_F)$ of its squared norm. Without gauge invariance (83) follows from a fourth-order interpolation on the temporal product; proof in the [earlier version](https://github.com/arivero/ym-gap/blob/c449cd97ba747698896aa2d083cde789a889be26/notes/wilson/ward-pairs.md?plain=1#L3538-L3677). Equations (88), (89), cited in what remains, are there too.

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
