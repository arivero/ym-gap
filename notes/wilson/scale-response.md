# The Wilson scale response and conditional plaquette predictions

*Analytical working note · OpenAI Codex · December 2026 · [Scope and dependencies](README.md)*

This derivation is provisional. The physical Yang–Mills gap remains open.

Analytical calculation, 29 December 2026. The physical gap remains open.

**The direct one-box calculation is in §§9–12.** Section 12 removes
the initial-layer comparison altogether. Sample two independent
initial slices of the shorter circle. The cost of joining the
different slices instead of the equal ones is nonnegative for each
pair. It can be measured by conditional plaquette predictions inside
a strip with prescribed ends. The initial temporal transport has
exponentially small entropy cost uniformly in both ends.

For the periodic calculation use a common ordering
of links and its lift to the time double. After a forest and four long
transports on each sheet, each successive link completes a plaquette
with three known sides. A comparison of its conditional distribution with an
explicit single-plaquette law gives both the full cost and its signed
bare response. The initial entropy of the long transports vanishes by
the independent heat estimate. The individual logarithmic errors of
prediction have uniform exponential tails. Their summed difference
between periods is still uncontrolled. In the ordering below, once
the two initial layers have been read on the double, every subsequent
pair of lifted predictions factors conditionally. Only those boundary
layers, the current step and the temporal join data are needed.

On the full pure four-dimensional $SU(3)$ Wilson torus, the derivative of
the logarithmic purity cost can be inferred, up to a vanishing error at
fixed physical size, from a difference of two mean square prediction
errors. The **same** predictor is used at the two periods. It sees one
Gaussian surface and is not told which period generated it. Only the
error on one link is needed. It can still read the entire surface.

The sign needed for a physical seed would follow if the shorter circle
made the prediction sufficiently more accurate, in the integrated sense
of §6. I have no such bound on the returning law. Section 7 gives a
separate test by an upper bound along a fixed finite mesh, without a
scale Ward identity.

## 1. The two measurements

Write $\beta=3b$ and use the plaquette action
$\beta(1-\operatorname{ReTr}U_p/3)$ with Haar probabilities. The
spatial sizes are $(2n)^3$ in lattice units and $m=n,2n$ is the temporal
period, at the same coupling. Take $n\ge 12$. Let $\mathfrak Z_m$ be the
raw integral, $P$ the physical transfer divided by its Perron value and
$g(m)=\log\operatorname{Tr}P^m$. Set

$$
 \kappa=2\log\mathfrak Z_n-\log\mathfrak Z_{2n}=2g(n)-g(2n).
$$

Write $\Delta d=d_n-d_{2n}$ throughout. With $A$ the sum of the
plaquette actions without $\beta$, the fixed-mesh derivative is

$$
 \kappa'=\langle A\rangle_{2n}-2\langle A\rangle_n .
 \tag{1}
$$

This is the [integral method](../box-thermal.md#1-the-identity).
The derivative here does not move a lattice boundary.

Take a temporal step in the original periodic law. Use a common temporal
frame for its two raw spatial slices $X,Y$, retaining the gauge projection
at a remote seam. Write $e$ for one oriented spatial link. At fraction
$0<s<1$, put

$$
 c=s(1-s),\qquad W=(1-s)X+sY,\qquad
 Z=W+\sqrt{c/b}\,G .
$$

Here $G$ is an independent standard real Gaussian in all $D=18N$ matrix
coordinates, $N=3(2n)^3$ the number of spatial links. Write $q_{m,s}$ for
the density of $Z$ and use the squared Frobenius norm. Define

$$
 f_m(z)=\mathbb E_m[W\mid Z=z],\qquad
 f_*(z)=\frac{q_{n,s}(z) f_n(z)+q_{2n,s}(z) f_{2n}(z)}
                   {q_{n,s}(z)+q_{2n,s}(z)} .
$$

Dependence on $s$ is suppressed. For a common predictor $f$ that
respects translations and the cubic symmetries set

$$
 R_m(f)=\mathbb E_m\|W_e-f_e(Z)\|^2,\qquad
 Q(f)=4n^4\int_0^1\frac{R_{2n}(f)-R_n(f)}{c^2}\,ds .
 \tag{2}
$$

The difference is taken before removing endpoint cutoffs. With $f_m$
used in its own law we write $Q_{\rm opt}$. For the errors put

$$
 k_m=\lfloor(m-1)/2\rfloor,\quad j_m=\lfloor m/4\rfloor,\quad
 L_m=\frac{g(2j_m)-g(m)}{k_m-j_m},\qquad
 E=\frac{2n}{3b}(L_n+L_{2n}).
$$

Then the following signed comparisons hold at finite cutoff.

$$
 \boxed{\quad Q(f_{2n})-E\ \le\ \kappa'\ \le\ Q(f_n)+E,\qquad
 |\kappa'-Q_{\rm opt}|\le E,\qquad |\kappa'-Q(f_*)|\le 3E .\quad}
 \tag{3}
$$

Under the [fixed reference pressure bound (2)](../diagonal-pressure.md)
and $\beta\to\infty$, $E\to0$ at any fixed $T=an>2r_0$ in the
admitted range. Indeed $g(2j_m)$ is bounded there by the fixed-time
pressure comparison at the same returning coupling, uniformly for large
returning periods. The statement extends to compact intervals inside
that range. No derivative of the returning coupling is required for (3).

## 2. Why the spatial plaquettes disappear

The starting observation from the spectral analysis was to split the kinetic kernel
at its Gaussian midpoint and to separate the Fisher information of the
midpoint law from the remaining gradients. Here the split is varied
through the entire step. Its endpoint term supplies the spatial
insertion with the coefficient needed for (1).

First distinguish $\beta_t=3b$ and $\beta_s$. Write $V(X)$ for the sum of
$1-\operatorname{ReTr}U_p/3$ on spatial plaquettes of one slice. With
$\gamma_s$ the Gaussian density of covariance $(s/b)I$, use the
factorization of [thermal closure (3)](../thermal-closure.md).
The unprojected Perron-normalized kernel is
$B(X)\gamma_1(X-Y)B(Y)$, with

$$
 B(X)=(2\pi/b)^{D/4}\exp[-\beta_s V(X)/2]/\sqrt{\lambda_0}.
$$

The endpoint gauge projection commutes with the transfer. Its Perron
function $r$ is invariant and $P r=r$. Here $\lambda_0$ is the raw
Perron value. All factors appearing below are evaluated at the coupling
at which the derivative is taken.

For $k=k_m$, $l=m-k-1$, split the two arms from a distant raw cut $x$
through $Z$,

$$
 A_s(x,z)=\int P^k(x,X)B(X)\gamma_s(X-z)\,dX,\qquad
 D_{1-s}(z,x)=\int\gamma_{1-s}(z-Y) B(Y)P^l(Y,x)\,dY.
$$

The joint density of $(x,Z)$ is $e^{-g(m)} A_sD_{1-s}$ against raw
Haar and Lebesgue measure. The factorization is conditional on the cut.
It need not hold for the marginal of $Z$ alone. The projected arms give
the correct law after averaging the frame at $x$. Define

$$
 a_s=\nabla_z\log A_s,\quad d_s=\nabla_z\log D_{1-s},\quad
 K_m=\mathbb E_m(a_s\cdot d_s),\quad
 J_m(s)=\mathbb E_m\log(A_s/D_{1-s}).
$$

Integration by parts in $z$ puts the two differentiated Gaussians on a
single kernel $-\Delta_z\gamma_1$. Thus $K_m$ is independent of $s$.
Since $\partial_b\gamma_1=-\Delta_z\gamma_1/(2b^2)$, varying the
**raw** step gives

$$
 \frac1m\partial_b\log\mathfrak Z_m=-\frac D{2b}+\frac{K_m}{2b^2},
 \qquad
 \frac1m\partial_{\beta_s}\log\mathfrak Z_m=-\langle V\rangle_m .
$$

The constant comes from the Gaussian normalization. On the isotropic
line this gives

$$
 \kappa'=\frac{n}{3b^2}\big[\Delta K-6b^2\Delta\langle V\rangle\big].
 \tag{4}
$$

The forward and backward heat equations give the exact identity

$$
 K_m=\tfrac12\mathbb E_m\|a_s+d_s\|^2+b J_m'(s).
 \tag{5}
$$

In fact, differentiating the logarithm in $bJ_m'$ contributes $-K_m$
by integration by parts. Differentiating the density contributes
$-\tfrac12\mathbb E_m\|a_s-d_s\|^2$. Expanding proves (5). All
interior operations have Gaussian tails at fixed lattice size.

Use the raw two-point law at mesh separation $h$ on the $m$-circle,
with density $e^{-g(m)}P^h(x,X)P^{m-h}(X,x)$. Put

$$
 \Phi_m(h)=\mathbb E_m\log\frac{P^h(x,X)}{r(x)r(X)},\qquad
 d_m(h)=\Phi_m(h)-\Phi_m(h+1).
$$

Subtracting endpoints between the two circles gives

$$
 \lim_{\epsilon\downarrow0}\Delta[J(1-\epsilon)-J(\epsilon)]
 = 2\beta_s\Delta\langle V\rangle
     -\Delta[d_m(k_m)+d_m(m-k_m-1)] .
 \tag{6}
$$

For clarity, as $s\downarrow0$, the nonconstant terms of $J_m(s)$
are the means of

$$
 2\log B(X)+\log[P^k(x,X)/P^{m-k}(X,x)] .
$$

At $s\uparrow1$ they are the means of
$-2\log B(Y)+\log[P^{k+1}(x,Y)/P^{m-k-1}(Y,x)]$.
The $\log r$ terms in the ratios cancel. The scalar in $\log B$
is common to the periods. This accounts for both endpoint half-actions.

To justify the endpoint limits, the raw manifold
$M=SU(3)^N$ is compact of dimension $8N$ in $\mathbb R^D$. Haar
probability is a constant multiple of induced volume. For any positive
smooth weight $w$ on $M$, at
$Z=(1-s)X+sY+\sqrt{c/b}\,G$ one has

$$
 \log[(w\,dX)*\gamma_s](Z)
 =-\tfrac12(D-8N)\log(2\pi s/b)+C_M+\log w(X)
   -\tfrac12\|\Pi^\perp_XG\|^2+o_{L^1}(1) .
$$

Use tangent coordinates of scale $\sqrt{s/b}$ at $X$ on bounded
Gaussian sets. For domination, the uniform ball-volume upper estimate
on the compact manifold bounds the scaled convolution from above by a
constant. Integrating just a ball of radius $\sqrt{s/b}$ bounds its log
from below by $-C(1+\|G\|^2)$. The positive smooth weights here have
uniform bounds at this fixed cutoff, also in $x$. The normal square has
constant mean $D-8N$. The other arm converges to $P^{m-k}(X,x)/B(X)$
by the transfer equation and has the same type of log domination.
Reverse the step at the other end. This argument takes the endpoint
limits before changing the lattice.

## 3. The Fisher term and the controlled error

Let $I(q)=\int q\|\nabla\log q\|^2$. The conditional mean of $a_s+d_s$
given $Z$ is $\nabla\log q_{m,s}$. With

$$
 H_m=\tfrac12\int_0^1\mathbb E_m
       \operatorname{Var}(a_s+d_s\mid Z)\,ds
       -b[d_m(k)+d_m(l)]
$$

where vector variance means the sum of coordinate variances, (4)–(6)
at $\beta_s=3b$ give

$$
 \boxed{\displaystyle
 \kappa'=\frac{n}{6b^2}\int_0^1
      [I(q_{n,s})-I(q_{2n,s})]\,ds+\frac{n}{3b^2}\Delta H .}
 \tag{7}
$$

The separate Fisher integrals contain a normal divergence. Equation
(6) cancels it in the displayed difference. The remaining endpoint
term $2b\beta_s\Delta\langle V\rangle$ has cancelled the entire spatial
term of (4).

For the size of the error, let
$R_s(z)=\int r(X) B(X)\gamma_s(X-z)\,dX$. The score differences
$G_s=a_s-\nabla\log R_s$ and $U_s=d_s-\nabla\log R_{1-s}$
satisfy, by [thermal closure (4), (5a)](../thermal-closure.md),

$$
 \int_0^1\mathbb E_m\|G_s\|^2\,ds=2b\,d_m(k),\qquad
 \int_0^1\mathbb E_m\|U_s\|^2\,ds=2b\,d_m(l),\qquad
 0\le d_m(k),d_m(l)\le L_m .
$$

The reversed arm uses the same law. Subtract the two functions of $Z$
inside the variance in $H_m$. Its integrated half is between zero and
$2b[d_m(k)+d_m(l)]$. Therefore

$$
 |H_m|\le b[d_m(k)+d_m(l)]\le 2b L_m .
 \tag{8}
$$

This estimate uses the distance to the extra raw cut. It does not impose
a small Fisher information on the surface itself.

## 4. A common prediction under the two laws

For the Gaussian observation in §1, differentiation gives
$f_m(Z)=Z+(c/b)\nabla\log q_{m,s}(Z)$. Orthogonal projection of $W-Z$
onto functions of $Z$ gives

$$
 N R_m(f_m)=D c/b-(c/b)^2 I(q_{m,s}).
$$

These are the Gaussian posterior mean and
[Brown identities](https://www.princeton.edu/~adytso/papers/EFI.pdf#page=3).
In (7) the common term $D c/b$ cancels and $nN/6=4n^4$.
Using $f_n$ on both laws increases the error on the longer circle only.
Using $f_{2n}$ on both increases the error on the shorter one only.
This proves the first two comparisons in (3). At each fixed mesh the
law of $(X,Y)$ on one step has a strictly positive continuous density
at either period. The two densities have bounded ratios, also after
adding the common Gaussian. This justifies the endpoint integrability
of the crossed excess risks using the square estimate below. No uniform
bound on these ratios is needed.

For $\pi_s=R_sR_{1-s}$ the vacuum predictor is
$f_{\rm v}=Z+(c/b)\nabla\log\pi_s$. Then

$$
 b^2\int_0^1\frac{\mathbb E_m\|f_m-f_{\rm v}\|^2}{c^2}\,ds
 =\int_0^1\mathbb E_m\|\mathbb E_m[G_s+U_s\mid Z]\|^2\,ds
 \le 8b L_m .
$$

These norms include every spatial link. At each $s$, $f_*$ minimizes
the sum of the two squared discrepancies to $f_m$, each under its own
law. Hence the same bound after summation holds with $f_*$ in place of
$f_{\rm v}$. The error in $Q$ is at most
$8n(L_n+L_{2n})/(6b)=2E$. Together with (7)–(8) this proves (3).
The vacuum function is absent from both measurements in (2).

## 5. A second signed estimate using only the two raw layers

There is a shorter alternative with Shannon information. Let $K$ be
the unprojected Perron-normalized one-step kernel of §2. Keep the two
adjacent raw layers $X,Y$ in the common temporal frame, with density

$$
 p_m(x,y)=e^{-g(m)}K(x,y)P^{m-1}(y,x).
$$

Its equal marginals have density $q_m(x)=e^{-g(m)}P^m(x,x)$ against
Haar probability. Write $h_m$ for the conditional entropy of $Y$ given
$X$ in this law, relative to product Haar probability on the output
slice. In particular $h_m\le0$. Define

$$
 D_m=\mathbb E_{q_m}D_{\rm KL}\big(p_m(dy\mid x)\,\big\|\,
                              K(x,y)r(y)\,dy/r(x)\big).
$$

Stationarity cancels the two $\log r$ terms. If $U(X,Y)$ denotes the
temporal action of the step without $\beta$, we get

$$
 h_m+D_m=-\mathbb E_m\log K(X,Y)
         =\log\lambda_0+\beta\langle U+V\rangle_m .
$$

In particular there is **no** infinite-volume vacuum subtraction.
At this same spatial volume the Perron scalar cancels in

$$
 \kappa'=\frac{2n}{\beta}(h_{2n}-h_n+D_{2n}-D_n).
 \tag{9}
$$

A direct bound is

$$
 0\le D_m\le g(m-1)-g(m)
 \le\frac{g(j)-g(m)}{m-j}\qquad (1\le j<m)
 \tag{10}
$$

where powers in the traces must be trace class. Indeed $D_m$ is the
mean of $\log[P^{m-1}(Y,X)/P^m(X,X)]$. Positive semidefiniteness bounds
$P^{m-1}(Y,X)$ by the geometric mean of the corresponding diagonal
entries. Equal marginals and Jensen now give the first upper bound.
The second is convexity of the spectral log trace. This is also the
last conditional entropy decrement in the notation of §2.

To turn $h_m$ into a one-link information reading, order the $N$ output
links uniformly at random, independently of the gauge field. For a fixed
link $e$, let $A_e$ be the set preceding it. Set

$$
 {\cal I}_m=\mathbb E_{\rm order}\, I_m(Y_e\,;\,X,Y_{A_e}).
$$

The marginal of $Y_e$ is Haar by the site gauges. The entropy chain rule,
translation invariance and cubic symmetry give $h_m=-N{\cal I}_m$.
Thus, writing $\delta_m=g(m-1)-g(m)$,

$$
 \boxed{\quad
 -\frac{2n}\beta\delta_n
 \ \le\ \kappa'-\frac{48n^4}\beta({\cal I}_n-{\cal I}_{2n})
 \ \le\ \frac{2n}\beta\delta_{2n} .\quad}
 \tag{11}
$$

At fixed physical size the errors vanish by (10) with
$j=\lfloor m/2\rfloor$ and the reference pressure bound. An effect on
the conditional information of order $n^{-4}$ alone is too small.
A positive order-one bare slope needs a change of order
$\beta n^{-4}$ with the indicated sign. The observer retains all of
$X$ and an extensive random subset of $Y$. Gauge invariance of the
one-link marginal does not make that observer local.

## 6. Physical dilation and the finite-volume term

Two operations must be distinguished. The transfer derivative at fixed
spatial site counts, for a differentiable positive eigenvalue branch,
is the [Meyer formula (9)–(10)](https://bib-pubdb1.desy.de/record/80608/files/hmeyer1.pdf#page=3).
In his normalization $\widehat E_i=-\log(\lambda_i/\lambda_0)$,

$$
 \partial_\beta\widehat E_i=
 \langle P_s\rangle_i-\langle P_s\rangle_0
 +e^{\widehat E_i}\langle P_t\rangle_i-\langle P_t\rangle_0 .
$$

The factor multiplying the electric insertion compensates its Perron
normalization. In the relation to dilation,
[his (23)](https://bib-pubdb1.desy.de/record/80608/files/hmeyer1.pdf#page=5)
retains the additional size derivative. In physical notation the
quantity to match is $E_i+\sum_j L_j\partial_{L_j} E_i$ on a spatial
torus. A level proportional to $1/L$ at fixed shape contributes zero.
Replacing this expression by $E_i$ would assume precisely a property
of the large box that needs proof.

The full shape response can be written without following eigenvalue
branches. For a raw log integral $F$ let $S_i=F-L_i\partial_{L_i}F$,
the Shannon entropy of the normalized spectral weights in direction
$i$. A common term proportional to four-volume has zero contribution.
For $B=(T,2T,2T,2T)$ and $C=(2T)^4$, use $S_t^B,S_s^B$ for the short
and any long direction, and $S^C$ for any direction of the cube. Then

$$
 -\frac{d\kappa(T)}{d\log T}
    =2S_t^B+6S_s^B-4S^C-4\kappa(T)
    =2T(\langle E\rangle_T-\langle E\rangle_{2T})
       -3(\kappa(T)+S^C-2S_s^B).
 \tag{12}
$$

In the last expression energies are above the Perron energy on the
same spatial torus of side $2T$. The first term is nonnegative by
thermal cooling. The second includes **all three** transverse length
changes. Formula (12) follows by summing $L_i\partial_i F=F-S_i$ for
each shape. The spatial change includes the finite-volume pressure,
even if the bulk vacuum scalar has been removed.

One justification of (12) on common extracted limits is as follows.
On compact subintervals of physical lengths $>2r_0$ subtract the same
reference pressure times four-volume on all rectangles. The monotonicity
and reference bound of [diagonal pressure §3](../diagonal-pressure.md)
bound the subtracted raw logs there. Take the returning size large
enough to leave slack around the compact set. With all other lengths
on the mesh, interpolate a single length $L$ by real spectral powers.
The second derivative is the variance of the excitation energy.
It is bounded uniformly in the fine tail by the earlier trace at $L/2$,
since $E^2 e^{-LE}\le C L^{-2} e^{-LE/2}$ and the normalized denominator
is at least one. Bound the first derivative by exterior secants. These
estimates on coordinate lines yield subsequential locally uniform
limits by interpolation, taking the fine limit first at fixed return
size, then increasing that size. The coordinate derivatives at grid
points converge on such extractions. Indeed their difference from a
fixed small secant is bounded by a constant times its length, uniformly,
and the secants converge to continuous functions. This proves continuous
partial derivatives in the limit. No differentiability in the bare
coefficient of the extracted theory follows from this argument.

For an explicit **conditional** implication let $\kappa_0=\log(20/19)$.
Choose $T_0>2r_0$ and use the pressure bound to set
$M=(2T_0)^4 C_*$, an upper bound on $\kappa(T_0)$. Fix $T_1>T_0$.
Suppose on this finite interval that a scale matching identifies

$$
 \kappa(T_0)-\kappa(T_1)
   =\lim \int_{T_0}^{T_1}\rho_{a,R}(T)\,\kappa'_{n(T)}\,d\log T,
 \qquad 0<\rho_{a,R}(T)\le C .
 \tag{13}
$$

Here $n(T)$ is an admissible rounding of $T/a$, all derivatives are at
the same returning coupling, and the limits follow the chosen ordered
extraction. A calibrated $\rho$ would use $-d\beta/d\log a$. The leading
logarithmic asymptotic for $\beta$ alone does not establish (13).
Neither does the infinite-volume form of the level sum rule.

By (3), $Q(f_*)$ may replace $\kappa'$ in (13). Equivalently, by (11)
one may use $48n^4({\cal I}_n-{\cal I}_{2n})/\beta$. A lower bound
strictly greater than $M-\kappa_0$ for the integrated reading suffices
for a seed. In particular if its integrand is uniformly bounded below
by $c_0>0$ whenever no seed has occurred, it suffices to take
$c_0\log(T_1/T_0)>M-\kappa_0$. With the matching and phase hypotheses
of [box purity (1)–(5)](../box-purity.md) the consequence at
the successful size $T$ is $\Delta_\alpha\ge 1/(5T)$.

This identifies the size and sign of a dynamical response that would
separate the case from a scale-independent thermal cost. A
scale-independent cost gives zero on the left of (13) while the
positive cooling term in (12) can survive. No such lower bound on
the actual $SU(3)$ law is proved here.

## 7. A fixed-size alternative without scale matching

At fixed $n$, vary only the integration variable $u$ in the common
isotropic coefficient on both boxes. At $u=0$ the Haar integrals are
one. Thus the finite-mesh upper estimate in (3) gives

$$
 \kappa_n(\beta_{a,R})
 \le \int_0^{\beta_{a,R}} [Q_u(f_{n,u})+E_u]\,du .
 \tag{14}
$$

All periods inside the integrand use the same $u$. This integral is
just a device to bound the actual endpoint. It demands no assumption
that a retuned box is a new returning trajectory. The integral at zero
can be read as an improper one. At fixed lattice size the transfer is
an $O(u)$ perturbation in Hilbert–Schmidt norm of the constant kernel.
After removing its simple Perron part $g(2j)=O(u^{2j})$. The two
step-pair densities have bounded ratios uniformly near zero at this
fixed cutoff. The square bounds in §4 therefore control the crossed
excess risk there, with an integrable $O(u^{2j_n-1})$ bound.

An ordered lower limit of the right side at most $\kappa_0$ at one
admitted $T=na$ suffices for the same box implication. One may replace
$E_u$ by the signed $n\Delta H/(3b^2)$ of (7) when using the hot
predictor. There is no estimate on the integrated error from the
reference pressure at the endpoint alone. In particular pointwise
vanishing of $E$ at the returning coefficient does not allow dropping
it in (14).

## 8. A random set of raw links and a signed integral from either end

One can avoid supplying even a complete initial slice. In each thermal
torus choose a uniform positively oriented link $e$. Draw $p$ uniformly
from $[0,1]$ and expose each other link independently with probability
$p$. Denote the exposed set by $A_e$. With the mask fixed inside the
mutual information put

$$
 {\cal J}_m(\beta)=\mathbb E_{e,p,A_e} I_\beta(U_e\,;\,U_{A_e}).
$$

This is the set of earlier links in a uniform random ordering. Every
individual link has Haar marginal, so the entropy chain rule for the
**whole** Wilson density relative to product Haar gives

$$
 {\cal H}_m=\log\mathfrak Z_m+\beta\langle A\rangle_m
            =-4m(2n)^3\,{\cal J}_m .
$$

In particular there is an exact signed formula without the auxiliary
trace error of (11),

$$
 \boxed{\quad \beta\kappa'-\kappa=64n^4({\cal J}_n-{\cal J}_{2n}) .\quad}
 \tag{15}
$$

At a returning endpoint $\kappa/\beta\to0$ under the same pressure
bound at fixed physical size. Thus (13) could also use
$64n^4({\cal J}_n-{\cal J}_{2n})/\beta$. The exposed information is
that of the actual interacting law.

**Gauge constraint on disconnected observations.** If the endpoints
of $e$ are disconnected in $A_e$ and the component of either endpoint
is a tree, site gauges along the tree realize arbitrary rotations at
that endpoint while leaving every observed edge fixed. This forces
the conditional Haar law. If both components have cycles the same
argument permits only rotations centralizing their respective based
holonomies. Center rotations still kill the conditional fundamental
mean. Information can concern the relative color frames of the cycles
even with no observed connecting path. If the endpoints are connected,
one may multiply by a known return path to read the conditional entropy
of a closed holonomy instead.

There is a useful exact sign check specific to the fixed-size Wilson
asymptotic. For each fixed four-dimensional lattice with $v$ vertices,
[flat Wilson §2](../flat-wilson.md) gives
$\mathfrak Z\sim C\beta^{-12v+4}$ in the untwisted $SU(3)$ law.
Convexity of $\log\mathfrak Z$ justifies the differentiated leading
coefficient. Sandwich its derivative between the two secants to
$\beta/r$ and $r\beta$ for fixed $r>1$, multiply by $\beta$, take the
large-$\beta$ limit and then let $r\downarrow1$. Consequently

$$
 \kappa=4\log\beta+C_n+o(1),\qquad \beta\kappa'\longrightarrow4 .
$$

In particular $\mathcal J_n-\mathcal J_{2n}$ is **negative** for all
sufficiently large $\beta$ at fixed $n$, while $\kappa'$ is positive
there. Near zero, $\kappa$ is real analytic, nonnegative, vanishes
together with its first derivative and cannot vanish identically by
the large-coupling asymptotic. Its first nonzero coefficient is
positive and has degree at least two. Thus the information difference
is **positive** near zero.

Both endpoint limits of $\kappa/\beta$ vanish on this finite lattice.
Integrating (15) gives the two one-size tests

$$
 \kappa_n(\beta)=64n^4\beta
    \int_0^\beta\frac{{\cal J}_n(u)-{\cal J}_{2n}(u)}{u^2}\,du
 =64n^4\beta
    \int_\beta^\infty\frac{{\cal J}_{2n}(u)-{\cal J}_n(u)}{u^2}\,du .
 \tag{16}
$$

The second integral uses only couplings at or above the returning
coefficient when evaluated there. No response or derivative of the
calibration enters. A bound by $\kappa_0$ in the ordered lower limits
for either expression would suffice. The fixed-$n$ expansion controls
neither the crossover nor the cancellation of the two signs at
$n=T/a\to\infty$.

## 9. A common order on the short box and its double

The large single-link information in §8 can be removed before taking
the difference. There is also a way to test the cost directly at its
actual coupling. Denote the two shapes by $B,C$ as in §6, now in mesh
units. Put

$$
 v=n(2n)^3,\quad k=3v-3,\quad \alpha=\frac{k}{6v},\quad
 s(U)=1-\operatorname{ReTr}U/3,\quad z(u)=\int e^{-u s(U)}\,dU .
$$

Here $s(U)$ is a plaquette cost, distinct from the interpolation
parameter of §§1–4. For fixed $\xi>0$ the prediction reference is the
probability law

$$
 d\nu_u(U)=z(u)^{-1}e^{-u s(U)}\,dU,\qquad
 u=\xi\beta/\alpha .
 \tag{17}
$$

This is a reference for one observation. The Wilson measure continues
to use $\beta$ everywhere.

### The ordering

Choose an origin and order the four coordinate axes. The following
construction on $B$ gives a spanning tree, four further links completing
the straight coordinate circles from the origin, and $k$ remaining
links. Each remaining link completes a plaquette with three edges
already known. Read the tree and then the four additional links first.
For the other links read their completing plaquettes in order.

Here is the induction in dimension $d$. In direction one take all
nonwrapping links, and in the slice with first coordinate zero take
the tree for dimension $d-1$. These form a spanning tree. The one
dimensional tree omits just its closing link. Take the coordinate
closing links as specified above. Complete the transverse slice at
zero by induction. Transport the transverse links into successive
slices using the plaquettes with the two known longitudinal edges.
Finally propagate the wrapping direction-one link from the transverse
origin along the transverse tree, using the now known transverse edges
on the first and last slices. Every step solves for a single new link
by group multiplication or inversion. No face is used twice. Thus the
change to the indicated variables preserves product Haar measure.

Use the two lifts of this same ordering on $C$, the ordinary degree-two
time cover. The lifted forest has two trees. The two lifted temporal
closing links connect opposite roots after transport in the forest.
They must both be retained. Read the lifted pair of each subsequent
plaquette jointly. The same triangular change of variables applies
because the other edges of each lift already belong to earlier pairs.
This gives $2k$ selected plaquettes on $C$.

**A choice keeping time first.** Put $S=(2n)^3$. Keep the temporal
tree first in every ordering. Complete the initial spatial layer by
the above three-dimensional rule. At each of the $n-1$ subsequent
layers choose between the following two ways to proceed.

* Complete all $3S$ links by the temporal plaquettes from the preceding
  layer.
* Complete just the $S-1$ links of a spatial spanning tree and the
  three spatial closing links by temporal plaquettes. The
  three-dimensional rule completes the remaining $2S-2$ links by
  spatial plaquettes on the new layer.

The final wrapping tree uses $S-1$ temporal faces in either case.
Thus all choices of the first type select $3v-2S-1$ temporal
plaquettes, and all of the second type select $v+2n-3$. Choose the
first type at each step with probability

$$
 p=\frac{k/2-(v+2n-3)}{(3v-2S-1)-(v+2n-3)}\in(0,1).
$$

The expected number of temporal faces is $k/2$. Average additionally
over a uniform translation and uniform spatial permutations. Every
plaquette on $B$ now has selection probability $\alpha$. Since every
selected face is lifted twice, its lifts have this same probability
on $C$.

**Conditional independence after the initial layer.** Fix the two
lifted trees to one by site gauges leaving their roots fixed. There
are $n$ spatial layers in each of two slabs. The temporal links
between successive layers inside each slab are now identity. Denote
by $G^\eta$ the temporal join links at the far end of slab
$\eta\in\{0,1\}$. They enter only in plaquettes using that slab's
last layer and the other slab's initial layer. The value at the
transverse origin of each $G^\eta$ has already been read.

Given the two complete initial layers and the two indicated values,
the remaining density factors into the two slab integrals. Indeed
each spatial plaquette belongs to one layer and every temporal
plaquette either joins its own adjacent layers or belongs to the
specified far join. The remaining Haar measures also factor. Each
later revealed pair of plaquettes is a function separately of the
two slab fields with these boundary data fixed. The same factorization
therefore holds after conditioning on any such preceding pairs.
Within one slab all earlier completed layers except the initial and
most recent layers can be dropped, by the nearest-layer action. At
the final join only the two adjoining layers and the already read
join links are required. The same argument on $B$ leaves its own
initial layer at the far end. Tree gauges lose no information here
because the original forest links are retained and can be restored.

### An exact cancellation of all one-plaquette scalars

For a fixed ordering $\sigma$, take product Haar on the initial links
of the forest and the extra closing links, and the product of (17) on
the selected plaquettes. Pull this probability back to the original
link coordinates. Its density is $z(u)^{-k_m}\exp[-u\sum_{p\in\sigma}s(U_p)]$,
where $k_B=k,\ k_C=2k$. Write $\Gamma_m(\xi)$ for the relative entropy
of the **actual** Wilson law with respect to this reference, averaged
over the above choice of ordering. Writing $F_m=\log\mathfrak Z_m$ gives

$$
 \Gamma_m(\xi)=k_m\log z(u)-F_m+(\xi-1)\beta\langle A\rangle_m,
 \qquad
 \boxed{\quad\Gamma_C(\xi)-2\Gamma_B(\xi)
              =\kappa+(\xi-1)\beta\kappa'.\quad}
 \tag{18}
$$

This uses only the common inclusion probability. The choice $\xi=1$
reads the full cost at this single coefficient. The choice $\xi=2$
divided by $\beta$ reads the bare derivative with additive term
$\kappa/\beta$, which vanishes under the fixed reference bound at fixed
physical size. Both choices keep every physical sector.

For an actual conditional measurement let $d_{B,i}$ be the mean
relative entropy of selected plaquette $i$, conditioned on the entire
preceding list in $B$, against $\nu_u$. Define $d_{C,i}$ for the lifted
pair conditioned on its preceding list in $C$, against $\nu_u^{\otimes2}$.
Set

$$
 M_\xi=\mathbb E_\sigma\sum_{i=1}^{k}(d_{C,i}-2d_{B,i}).
$$

The chain rule gives

$$
 \kappa+(\xi-1)\beta\kappa'=M_\xi+\gamma_C-2\gamma_B ,
 \tag{19}
$$

where $\gamma_m$ is the initial links' mean entropy relative to Haar.
There is a nonnegative contribution in $d_{C,i}$, namely the mutual
information of the two lifts given the preceding list. It vanishes
exactly after the $2S-2$ predictions completing the initial spatial
layers by the factorization above. The other
part is the sum of the two single-lift conditional relative entropies.
They are computed with the actual prior on $C$. Nothing in the
argument identifies them with $d_{B,i}$.

### The initial transports

Change the initial closing links to the transports on their straight
based paths. Site gauges fixed at the roots act transitively on the
forest links and leave these transports unchanged. The forest law is
therefore product Haar independent of the transports. The four paths
on $B$ or eight paths on $C$ are edge disjoint and each has length at
least $n$. The lifted temporal paths are open between roots.

By [independent heat](../independent-heat.md) at $b=\beta/3\ge1$,
all their links can be generated from a correlated prior with independent
central increments of operator $(1-\epsilon\Delta)^{-h}$, where
$h=\lceil Kb\rceil,\ \epsilon=c(K)/b^2$ for a fixed $K\ge2$.
Conditional on the prior the transports are independent translations of
the increment laws with exponents $h$ times the path lengths. Conjugations
of increments by prior matrices do not affect these central laws.
For the positive nonzero eigenvalues $\lambda_j$ of $-\Delta$ on the
compact group, repeated with multiplicity, the squared $L^2$ distance
of such a density from one is at most

$$
 \sum_{j\ge1}(1+\epsilon\lambda_j)^{-2hn}
 \le (1+\epsilon\lambda_1)^{-hn}
       \sum_{j\ge1}(1+\epsilon\lambda_j)^{-hn}.
$$

The last sum is uniformly bounded once $hn\epsilon\ge 6$, with
$hn\ge 12$. Indeed the binomial theorem gives
$(1+\epsilon\lambda)^{hn}\ge c(1+\lambda)^6$ in this range, and
the trace of $(1-\Delta)^{-6}$ is finite in dimension eight.
Relative entropy is bounded above by squared $L^2$ distance here.
Add over the paths and use convexity under the prior mixture. Thus

$$
 0\le\gamma_B,\gamma_C\le C e^{-c' n/b}
 \tag{20}
$$

on the returning tail. The conclusion uses $n/b\to\infty$. At fixed
mesh and arbitrarily large coupling one cannot discard these terms.
This removes their **initial entropy** only. The prediction of each
subsequent plaquette still conditions on them.

## 10. Size of the remaining prediction errors

For each conditional prediction in §9, let $L$ be the log of its
actual conditional density relative to (17) evaluated at the observed
plaquette, or relative to the product reference for a pair. For fixed
$\xi>0$ there are constants $a_*,C_\xi>0$ such that

$$
 \mathbb E e^{a_* |L|}\le C_\xi
 \tag{21}
$$

uniformly in the order and position on the returning tail. The
expectation includes the preceding list. This bound permits large
values at exceptional histories.

**A one-plaquette exponential moment.** On either shape, with $w$ sites,
write $F(\beta)$ for its raw logarithm. For $\beta\ge2$,

$$
 F(\beta)\ge -(12w+4)\log\beta-C w,\qquad
 F(\beta/2)\le -(12w-12)\log\beta+C w .
$$

For the first inequality gauge a spanning tree to one and restrict
each of the $3w+1$ remaining links to a ball of radius $\beta^{-1/2}$.
The Haar mass per ball is bounded below by $c\beta^{-4}$ and every
plaquette costs $O(\beta^{-1})$. For the second, discard all but the
$3w-3$ selected plaquettes of the single-box construction on that
shape. Their integral is $z(\beta/2)^{3w-3}$. The upper bound
$z(t)\le C t^{-4}$ for $t\ge1$ follows from the unique nondegenerate
minimum at the identity.

For any one plaquette $p$, successive trace Hölder inequalities give

$$
 \mathbb E_\beta e^{\beta s(U_p)/2}
 \le \exp\big([F(\beta/2)-F(\beta)]/w\big)
 \le \exp(C+16\log\beta/w).
 \tag{22}
$$

Here are the details of dissemination. Halve the coefficient on $p$.
In an axis belonging to the face this changes one transfer step from
$T$ to $M$. The step remains positive semidefinite by the positive
Wilson character coefficients at each changed kinetic plaquette.
For an axis transverse to the face the change is a positive slice
multiplier $D$, so use $M=T^{1/2}D T^{1/2}$. In either case

$$
 \operatorname{Tr}(T^{l-1}M)\le
   (\operatorname{Tr}T^l)^{1-1/l}(\operatorname{Tr}M^l)^{1/l}
$$

for length $l$ in that axis. In the last lattice all translates along
the axis have been changed. Repeat in the other three axes. At each
step the changed plaquettes before replication lie in one slab or on
one slice of the next axis. At the end the changed orientation fills
the torus, and decreasing every other coefficient to $\beta/2$ can
only increase the integral. The ratio $\log\beta/w$ is bounded on the
physical tail.

**Conditional density.** Given all other links, a single link has a
Wilson density with log Hessian bounded in norm by $C\beta$, since
only six plaquettes enter. A ball of radius $\beta^{-1/2}$ about a
maximizer therefore bounds the maximum of the normalized density by
$C\beta^4$. For a pair of lifts use the product bound, since the links
share no plaquette. Conditioning only on preceding links takes a
mixture of these densities. Changing each new link to its completing
plaquette preserves Haar and uses only preceding links. Consequently

$$
 L\le C_\xi+u\sum_{\rm new\ faces}s(U_p)
$$

by $z(u)\le C u^{-4}$. The upper tail follows by (22) and Cauchy
for two faces. The lower tail satisfies $\Pr(L<-t)\le e^{-t}$ by
the likelihood ratio itself. This proves (21).

**The remaining estimate.** Equations (19)–(21) make the following
one-size upper bound sufficient, in the same ordered lower limits
as [box purity](../box-purity.md),

$$
                     M_1\le\log(20/19).
 \tag{23}
$$

Each conditional score can even be clipped at $D_0\log n$ for fixed
sufficiently large $D_0$ with a vanishing total error, by (21) and
$k=O(n^4)$. An estimate on the signed **sum** is missing. In
particular neither the uniform integrability of each summand nor
the disappearance of the initial entropy supplies the required
$O(n^{-4})$ control of the mean difference. The alternative response
$M_2/\beta$ can replace $\kappa'$ in (13) with the same limitations.

## 11. The bounded prediction on just one step

For the slope one can combine §§5 and 10 and avoid a long preceding
list in spacetime. This version has an explicit finite-volume
correction. On either shape $m=B,C$, write $w_m$ for its site count.
Choose any direction $d$, of length $l_d$ in lattice steps, and take
two adjacent layers $X,Y$ in its temporal frame as in §5. For this
section use $u=2\xi\beta$. Given $X$, the reference predicts the
$3w_m/l_d$ matrices $Y_e X_e^{-1}$ by independent copies of $\nu_u$.
Let $J_{m,d}(\xi)$ be the mean conditional relative entropy for the
entire new layer against this reference. By the chain rule, it is the
sum of one-link conditional relative entropies with $X$ and the earlier
part of $Y$ supplied. Each log density ratio has the tail (21). To
see the conditional density bound in this frame, condition first on
the other raw links including the temporal transports of this step.
Rotation by those transports preserves Haar and the Hessian estimate.
Then take the mixture given just the predicted history.

Write $A_d$ for all plaquettes involving $d$, $g_{m,d}$ for the
normalized log trace along $d$ and $D_{m,d}$ for (9)'s one-step
relative entropy with respect to the corresponding Perron transition.
Applying (9)'s single-period computation before taking any difference,

$$
 l_d J_{m,d}(\xi)=3 w_m \log z(u)+
 u\langle A_d\rangle_m-\beta\langle A\rangle_m-F_m+
 g_{m,d}(l_d)+l_d D_{m,d}.
$$

The raw vacuum term here uses $l_d\log\lambda_{0,d}=F_m-g_{m,d}(l_d)$.
Define

$$
 \overline J_m=\tfrac14\sum_d l_d J_{m,d},\quad
 C_m=\tfrac14\sum_d[g_{m,d}(l_d)+l_d D_{m,d}],\qquad
 N_\xi=\overline J_C(\xi)-2\overline J_B(\xi).
$$

Each plaquette enters exactly two $A_d$'s. Hence

$$
 N_\xi=\kappa+(\xi-1)\beta\kappa'+C_C-2C_B.
 \tag{24}
$$

For

$$
 C_m^+=\tfrac14\sum_d
   [g_{m,d}(l_d)+l_d(g_{m,d}(l_d-1)-g_{m,d}(l_d))],
 \qquad C_m^-=\tfrac14\sum_d g_{m,d}(l_d),
$$

we have $C_m^-\le C_m\le C_m^+$ by (10). In particular

$$
 \frac{N_2-\kappa-C_C^++2C_B^-}{\beta}
 \le\kappa'\le
 \frac{N_2-\kappa-C_C^-+2C_B^+}{\beta}.
 \tag{25}
$$

These errors are $O(1/\beta)$ at fixed physical size in the presence
of the reference bound. The average over four directions matters on
the short torus. Omitting it leaves an anisotropic plaquette insertion.

There is a signed dilation identity using these same experiments without
the scale assumption (13). Let $\overline S_m$ be the average of the
four directional spectral entropies at the mesh lengths and put
$R_m=\overline S_m-C_m$. The lower bound on $R_m$ is $-o(1)$ as the
mesh is removed on compact physical intervals. Indeed the secant in
$C_m^+$ times $l_d$ differs from the negative log-length derivative
of $g_{m,d}$ by $O(a)$ using the physical variance bound in §6.
Also $R_m\le\overline S_m-C_m^-$. Equations (12) and (24) now give

$$
 -\frac{d\kappa}{d\log T}
       =4\lim[\,2R_B-R_C-N_1\,].
 \tag{26}
$$

Only the combination needs to converge. For example
$R_C\le 2[g(n)-g(2n)]$ by the cube's axis symmetry and convexity.
A positive lower bound for $2R_B-R_C-N_1$ on a sufficiently long
interval with no previous seed would suffice by integration as in §6.
This keeps the possible transverse cancellation explicit. Positivity
of one-step relative entropy does not yield this bound. Equations
(23), (25) and (26) give tests with different conditioning and
different corrections. No sign of their required thermal comparison
has been obtained on the returning family.

## 12. Comparing equal and unequal ends at fixed boundary fields

There is a positive comparison which does not require the entropy of
the initial layers. Use only the shorter circle for sampling them.
Let $K_n(x,y)$ be the kernel of the **raw** physical transfer to power
$n$ on the same spatial box. Set

$$
 d\pi_n(x)=K_n(x,x)\,dx/\mathfrak Z_n,\qquad
 V_n(x,y)=\log\frac{K_n(x,x)K_n(y,y)}{K_n(x,y)^2}\ge0 .
$$

Positivity follows from the kernel Gram inequality. The trace gives

$$
 1-e^{-\kappa}
  =\mathbb E_{x,y\ {\rm iid}\ \pi_n}[1-e^{-V_n(x,y)}].
 \tag{27}
$$

The kernel ratio itself is the usual normalized transfer overlap.
The following realization of $V_n$ uses local predictions on the
three actual Wilson strips with ends $(x,y),(x,x),(y,y)$.

Use $S=(2n)^3$ as above. Strip out the two spatial half-actions,
writing $A_{\rm in}$ for the sum without $\beta$ of all temporal
plaquettes and the spatial plaquettes of the $n-1$ interior layers.
In temporal gauge anchored at $x$ all interior time links can be set
to one. Leave the last join links $G_z$ to $y$ free. Haar invariance
gives the strip normalization

$$
 B_n(x,y)=\int e^{-\beta A_{\rm in}}
 =e^{\beta[V(x)+V(y)]/2} K_n(x,y).
$$

The missing integration symbols denote product Haar on the interior
spatial links and final join links. This is the ordinary conditional
Wilson bridge, including the join projection. No boundary value is
optimized.

Read $G_o$ at one spatial origin first. For each interior layer use
the two choices in §9, now choosing all temporal faces with probability

$$
 p_0=\frac{3S/2-(S+2)}{2S-2}.
$$

Randomly translate and permute the spatial template at each layer.
Thus each incident incoming temporal face and each spatial face on
this layer is selected with probability $1/2$. For the last join
choose a uniformly translated and axis-permuted spatial spanning tree,
root it at the already chosen $o$, and propagate $G$ along this tree.
All faces in the final temporal step have selection probability
$(S-1)/(3S)$. The tree itself can be chosen independently of $o$.

As reference take Haar for $G_o$, and independent single-plaquette
laws (17) with coefficient $2\beta$ for interior predictions and
$u_f=3S\beta/(S-1)$ for the last join. Their normalizing product is

$$
 Z_* = z(2\beta)^{3S(n-1)} z(u_f)^{S-1}.
$$

All three strips use the same reference rule. At every fixed
configuration the mean selected action **with** its coefficients
equals $\beta A_{\rm in}$. The change to these variables is triangular
and Haar preserving. Consequently the mean relative entropy
$D(x,y)$ of the true conditional law against the reference, averaging
the choice of ordering after taking the entropy, obeys

$$
 D(x,y)=\log Z_*-\log B_n(x,y),\qquad
 V_n(x,y)=2D(x,y)-D(x,x)-D(y,y).
 \tag{28}
$$

Both spatial half-actions cancel in this combination. A single
interior coefficient also used for the last join would have left a
boundary action.

Write $D(x,y)=d_o(x,y)+\sum_i d_i(x,y)$ by the entropy chain rule.
Here $d_o$ measures only $G_o$ against Haar and $d_i$ is the expected
conditional relative entropy of one successive plaquette against
its reference, averaged over the order. The conditional law for a
new link needs only the current layer, the revealed part of the next
one, $G_o$ and the distant end $y$. At the final join the preceding
join links are supplied. This follows by integrating the future of
the nearest-layer Wilson action, as in §9.

The estimate $0\le d_o(x,y)\le C e^{-c n/b}$ is uniform in $x,y$.
Before temporal gauge fixing, $G_o$ is the product along a straight
line of $n$ temporal links. Apply the positive inverse estimate of
[independent heat](../independent-heat.md) to just those
links. The proof works with arbitrary exterior fixed, since every
selected link still belongs to six plaquettes and the derivative
bounds in (1) there are uniform in the exterior. In particular it
works for the strip with fixed endpoint layers. Conditional on the
prior, centrality gives the same product estimate as in (20).
Convexity of relative entropy then removes the prior and the rest of
the exterior. This does not discard the observation $G_o$ in any of
the conditional predictions.

Define the signed sum

$$
 W_n(x,y)=\sum_i[2d_i(x,y)-d_i(x,x)-d_i(y,y)] .
$$

The estimate just proved implies $|W_n-V_n|\le 4 C e^{-c n/b}$
for **every** pair. The map $z\mapsto1-e^{-\max(0,z)}$ is
one-Lipschitz. Thus

$$
 \boxed{\quad
 \left|1-e^{-\kappa}
  -\mathbb E_{\pi_n\otimes\pi_n}[1-e^{-\max(0,W_n)}]\right|
              \le 4 C e^{-c n/b} .\quad}
 \tag{29}
$$

This is a fixed-size sufficient test with right side $1/20$ on the
ordered lower limit of the expectation. For instance it would be
enough to have $W_n\le 1/40$ except on a set of independent endpoint
pairs of probability at most $1/40$ in the ordered upper limits.
Since $1-e^{-1/40}<1/40$ there is slack. The exponential moment
estimate (21) was for the periodic histories. It is not assumed to
hold for these independently sampled endpoints.

This comparison isolates the required dynamical estimate. The
whole signed sum is nonnegative up to an exponentially small error,
but the summands need not have this sign. The heat estimate controls
the initial transport. It gives no upper bound of the required size
on the effect of replacing a constrained return by the other random
endpoint throughout the subsequent conditional predictions.

## 13. Signed response at prescribed ends and a variational upper bound

Multiply both reference coefficients of §12 by $\xi>0$. Denote the
resulting sums by $D_\xi(x,y)$ and $W_{n,\xi}(x,y)$, so that
$W_{n,1}=W_n$. At fixed endpoint matrices the same calculation gives

$$
 D_\xi(x,y)=\log Z_*(\xi)-\log B_n(x,y)
              +(\xi-1)\beta\mathbb E_{xy}A_{\rm in}.
$$

The initial term $d_o$ does not change with $\xi$. Hence

$$
 W_{n,2}(x,y)-W_{n,1}(x,y)=\beta\partial_\beta V_n(x,y)
 \tag{30}
$$

**exactly**. For the response of the full cost the endpoint law must
also vary. Write $d\eta=e^{\kappa-V_n}d\pi_n(x)d\pi_n(y)$, the two
cut law of the longer circle, and
$a(x)=V(x)+\mathbb E_{xx} A_{\rm in}$. Since
$\partial_\beta\log\pi_n(x)=-a(x)+\mathbb E_{\pi_n}a$,

$$
 \beta\kappa'=\mathbb E_\eta[W_{n,2}-W_{n,1}]
       +2\beta[\mathbb E_{\pi_{2n}}a-\mathbb E_{\pi_n}a] .
 \tag{31}
$$

The first marginal of $\eta$ is $\pi_{2n}$. A sign for the conditional
response alone would not settle (31).

For an upper estimate on the seed there is no need to evaluate the
true conditional law with different endpoints. Denote the open
strip law at $(x,y)$ by $\mu_{xy}$. In the entropy calculation for
$D_1(x,y)$ one may replace it by any trial $\nu_{xy}$ common to the
different orderings. The resulting average of the relative entropies
against the prediction references is

$$
                  D_1(x,y)+D_{\rm KL}(\nu_{xy}\|\mu_{xy}).
$$

Indeed averaging the log reference first leaves
$-\log Z_*-\beta A_{\rm in}$ at every configuration. Equivalently,
for two strips let $\mu=\mu_{xx}\otimes\mu_{yy}$, and write $A_{=}$
and $A_\times$ for the sums of interior actions with equal and
exchanged ends respectively. For any joint trial $\nu$ on the same
interior variables, with $\mathcal H$ its entropy relative to Haar,

$$
 V_n(x,y)\le
 \beta[\mathbb E_\nu A_\times-\mathbb E_\mu A_{=}]
            +{\cal H}(\mu)-{\cal H}(\nu) .
 \tag{32}
$$

The excess is precisely
$D_{\rm KL}(\nu\|\mu_{xy}\otimes\mu_{yx})$. A Haar-preserving
random channel on the two interiors applied to $\mu$ can only
increase $\mathcal H$, by entropy contraction against Haar. In that case
the action difference alone suffices on the right of (32).

The simplest last-step exchange performs poorly. Keep all raw
interior links and change the final endpoint assignment only, in the
common temporal frame. Average over independent $x,y\sim\pi_n$ and the
two return histories. Each new final temporal plaquette has expected
action one without $\beta$, by independence and the Haar marginal
of the opposite endpoint link. The old final plaquette has expected
action $O(1/\beta)$ by (22) on the original periodic circle. Thus the
mean upper estimate is $6S\beta[1-O(1/\beta)]$. A small result would
require a transport of the interiors or a trial with compensating
entropy.

**Optimal rearrangement at fixed Haar volume.** One can solve the
optimization of the action-only bound over *all* Haar-preserving
channels analytically, including nonlocal channels. Let $a_{=}(r)$
and $a_\times(r)$ be the increasing quantiles of $A_{=}$ and
$A_\times$ under product Haar on the two interiors, for fixed $x,y$.
Set

$$
 w(r)=\frac{e^{-\beta a_{=}(r)}}{\int_0^1e^{-\beta a_{=}(s)}\,ds}.
$$

Then the best such upper bound is

$$
 0\le V_n(x,y)\le
     \beta\int_0^1 w(r)[a_\times(r)-a_{=}(r)]\,dr .
 \tag{33}
$$

To realize it, read the rank of the input action under Haar and draw
the output from Haar conditional on the crossed action at the same
rank. Ties can be broken uniformly in their rank interval. This
preserves Haar and under the input return law the rank density is
$w$. For optimality, any Haar-preserving channel couples two uniform
ranks. The integral of the decreasing weight $w$ times the increasing
output cost is minimized by taking the ranks equal. This follows by
integrating the intersections of an initial interval and a terminal
interval. Equal ranks attain the minimum overlap for each such pair.
The output law has the same density values relative to Haar as the
input, and the same entropy.

There is a useful sufficient criterion insensitive to the extreme
tail of $a_\times-a_{=}$. For fixed $x,y$ let $F_{=},F_\times$ be
the corresponding Haar sublevel volumes. Suppose

$$
 F_\times(a_{=}(r)+\epsilon/\beta)\ \ge\ r
$$

except on ranks of $w$-probability at most $\delta$. Then
$e^{-V_n}\ge(1-\delta)e^{-\epsilon}$, directly by taking the ratio
of the two Laplace integrals in rank coordinates. For instance, if
this holds with $\epsilon=\delta=1/60$ outside a set of independent
endpoint pairs of probability at most $1/60$, (27) gives the seed.
No sublevel comparison at those low actions is proved here. The
ordering of quantiles merely solves the trial optimization. It does
not assert that changing the ends raises every quantile.

## 14. Which Haar moment first distinguishes the two joins?

There is an exact signed check on this proposed comparison in the
opposite, small-$\beta$ regime. For each fixed $n$, fixed endpoint
fields $x,y$, and $p$ ranging over the $3S$ elementary spatial faces
in one positive orientation, put $\chi_p(x)=\operatorname{Tr}U_p(x)$.
Then

$$
 V_n(x,y)=2(\beta/18)^{4n}
        \sum_p|\chi_p(x)-\chi_p(y)|^2+O_n(\beta^{4n+1}) .
 \tag{34}
$$

The remainder is uniform in the endpoints at fixed mesh.
Consequently, under product Haar on the two interiors,

$$
 \mathbb E A_{=}^{j}=\mathbb E A_\times^j\quad(0\le j<4n),\qquad
 \mathbb E A_{=}^{4n}-\mathbb E A_\times^{4n}
   =\frac{2(4n)!}{18^{4n}}\sum_p|\chi_p(x)-\chi_p(y)|^2.
 \tag{35}
$$

Indeed the difference of the two Laplace integrals is
$B_n(x,x)B_n(y,y)(1-e^{-V_n})$, with the prefactor one at zero.
For pairs with a nonzero squared difference in (35), neither action
can dominate the other at all Haar quantiles. Their first moments
coincide, whereas their distributions differ. This is why the
sublevel test following (33) distinguishes the thermal ranks.

For (34) take one raw transfer step and leave its two spatial
half-actions as endpoint factors. In the kinetic kernel expand
$\exp[(\beta/6)(\operatorname{Tr}U+\overline{\operatorname{Tr}U})]$
at each temporal face, retaining the common scalar separately.
If the spatial edges used form a forest, the independent site Haar
integrations make that term independent of both endpoints. In fact
the link fields at the two ends can be gauged separately to one on
the forest. Through degree four the only other possibility is four
distinct edges forming one elementary square. At its degree-two
vertices, the center of $SU(3)$ selects the two coherent orientations.
In each orientation the four fundamental Haar contractions contribute
$3^{-4}$. Thus apart from a constant the leading kernel is

$$
 (\beta/18)^4\sum_p
  [\chi_p(x)\overline{\chi_p(y)}
   +\overline{\chi_p(x)}\chi_p(y)] .
$$

The functions $\chi_p,\bar\chi_p$ are centered orthonormal in raw Haar
measure. For different faces integrate an unpaired link. On the same
face use the fundamental character norm and center charge.

Take the exterior square of the one-step operator. Its leading term
is $(\beta/18)^4$ times the orthogonal projection onto the wedges of
the unit constant with these characters. Both half-actions are
$1+O_n(\beta)$ and do not alter this coefficient. The remainder is
$O_n(\beta^5)$ in continuous kernel norm by compactness. Taking the
$n$-th power of this exterior square preserves the projection and
raises the leading coefficient to power $n$. On the diagonal of the
ordered endpoint pair, the two-by-two determinant is twice the
diagonal of the antisymmetric kernel in product Haar coordinates.
Each normalized wedge contributes
$|\chi_p(x)-\chi_p(y)|^2/2$ there. Dividing by $K_n(x,x)K_n(y,y)$
and expanding the logarithm proves (34).

Finally the independent hot endpoint law tends to product Haar at
zero, and analyticity at fixed $n$ permits differentiation of the
series. Thus

$$
 \kappa=12S(\beta/18)^{4n}+O_n(\beta^{4n+1}),\qquad
 \beta\kappa'=48nS(\beta/18)^{4n}+O_n(\beta^{4n+1}).
 \tag{36}
$$

The selected square and the two orientations are features of the
compact Wilson theory. Matching a growing list of Haar moments does
not by itself control the rare low-action ranks under $w$ in (33).
In particular (36) cannot be used at $\beta_{a,R}\to\infty$.

**Source scope.** The transfer and entropy slope inputs are those
linked above. For the heat-product and entropy background see
[Léonard, Proposition 2.3 and Theorem 3.4](https://arxiv.org/pdf/1308.0215)
and [Conforti, Lemma 3.5](https://arxiv.org/pdf/1704.04821#page=20).
Sol checked the Meyer passages and identified these reference points.
The endpoint calculation, the signed comparisons and the conditional
implications here are working deductions, without an external review.
