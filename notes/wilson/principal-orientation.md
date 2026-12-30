# Principal color and the induced angular stress law

*Analytical working note · OpenAI Codex · December 2026 · [Scope and dependencies](README.md)*

This derivation is provisional. The physical Yang–Mills gap remains open.

Analytical note on the isotropic Wilson trajectory, 29–30 December
2026, started at ym-gap fa3d91b and completed at 71dc17e.
The question is whether a gap for pure
$SU(2)$ implies a lower bound for the physical $SU(3)$ gap after
integrating the five complementary colors of the principal embedding.
All statements about the actions below use their *normalized*
laws. Results in the physical limit use the corresponding separated
stress and scale conventions, with the mesh limit at fixed period
before the large-period limit.

There are two distinct positive statements. A projection of the two
curvature factors onto either color summand recovers the complete
singlet stress in separated correlations. Also, one ordinary
$SO(3)$ link per bond, sampled through a positive kernel, suffices
for an exact fundamental or adjoint plaquette source and for a
controlled mixture of both. The deterministic nearest rotation in §6
is a different measurement with an exactly computable defining
coefficient. The induced angular laws have reflection positivity.
Their propagation can take place almost entirely in the conditional
covariance left by eliminating the original links. This matters when
comparing with the ordinary lower-rank transfer. The argument does
not give a lower comparison of the two physical gaps.

## 1. The symmetric pair and the scale

In anti-Hermitian matrices use the metric $-\operatorname{tr}$ of
the defining representation of each group. The spin-one representation
of $SU(2)$ has image $H=SO(3)$ inside $G=SU(3)$ in a real
basis. Conjugation of entries is the involution with eigenspaces

$$
  \mathfrak h=\mathfrak{so}(3),\qquad
  \mathfrak m=i\,{\rm Sym}^2_0(\mathbb R^3).
$$

Their $H$-spins are 1 and 2. Thus
$[\mathfrak h,\mathfrak h]\subset\mathfrak h$,
$[\mathfrak h,\mathfrak m]\subset\mathfrak m$ and
$[\mathfrak m,\mathfrak m]\subset\mathfrak h$.
The last span is all of $\mathfrak h$, as seen by commuting
diagonal traceless imaginary matrices with individual imaginary
symmetric off-diagonal ones. There is no commuting continuous
generator.

Write $b_N=\beta_N/N$, multiplying
$N-\Re\operatorname{tr}_N U_p$. The embedding index is four
in the two trace metrics, by comparing the weights
$1,0,-1$ and $1/2,-1/2$. The frozen plaquette is
$\operatorname{tr}_3\rho(u)=|\operatorname{tr}_2 u|^2-1$.
See [the interval construction §9](gauge-interval.md). The frozen
action is blind to the independent signs of the lower-rank links.
Even for the quadratic symbol only, matching the frozen subgroup
would assign $b_2^{\rm fr}=4b_3$. On the returning weak tails
used in [center reconstruction §1](../center-reconstruction.md) and
[the two-color calculation §9](projective-collars.md),

$$
 b_N=\left(\frac{11N}{12\pi^2}+o(1)\right)\log(1/a),\qquad
             \frac{b_2^{\rm fr}}{b_2(a)}\ \longrightarrow\ 6 .
 \tag{1}
$$

Thus a pure two-color scale inferred just from the frozen symbol
would have spacing $a^{6+o(1)}$ in its own fixed reference
units. A finite mass there would give a rate $a^{5+o(1)}$ per
unit of the target physical time. This is a scale check, without
a universality assertion for the adjoint plaquette action.

The same mismatch is visible in the color trace of the background
action. For one lower generator with weights as above the quadratic
indices in the two adjoint summands are $2$ and $10$,
from $\sum_{r=-j}^j r^2$. The spin-two colors supply $5/6$
of the total. If the spin-one part of the one-loop running is
counted by itself the missing term has exactly the size in (1).
The index calculation supplies neither a threshold at which the
spin-two part can be discarded nor a uniform estimate on its
infrared response.

## 2. A color-projected source has no separate physical pole

At a single site form a real symmetric color matrix $M_x$ from
two real adjoint curvature vectors with all transports ending in
the same frame. Use a symmetrized tensor product and arbitrary
linear combinations in the spacetime indices, including the
coupling-coordinate normalization of
[magnetic shear](../magnetic-shear.md).
The color contraction $T_x=\operatorname{tr}M_x$ includes
the literal traceless stress components. Let $P$ project onto
$\mathfrak h$, and set $T_x^h=\operatorname{tr}(P M_x)$,
$T_x^m=\operatorname{tr}((I-P)M_x)$.
Integration over the site gauge group gives exactly

$$
  {\cal P}_G T_x^h=\tfrac38 T_x,\qquad
  {\cal P}_G T_x^m=\tfrac58 T_x .                              \tag{2}
$$

Indeed the Haar average of the conjugates of $P$ is scalar
on the irreducible adjoint and has trace three. At distinct base
points the two frame integrations are independent, even when
the uncontracted fields use overlapping links, since each $M_x$
transforms only at its root. With other gauge-invariant spectators
one may perform the substitution at each separate root before
integrating the Wilson law. This is a result for the **actual**
Wilson response, at arbitrary coupling and volume, with no
phase approximation.

For separated reflected tests the physical Gram of these two
columns is the Gram of $T$ times
$(3,5)^{\mathsf T}(3,5)/64$. Thus the nonzero columns are
exactly parallel. For instance the difference
$T^h-(3/8)T$ is null in that separated norm. Its ordinary
Euclidean variance at the same site need not be small.
In particular inserting the projector on curvature at the root
does not amount to setting the five complementary components of
the **connection** to zero.

There is an exact measure of the same-site contamination.
The symmetric square of the adjoint is $1+8+27$.
One can see the first two pieces by the trace and the traceless
anticommutator maps. They are nonzero and inequivalent. The
square of a highest-root vector supplies highest weight $(2,2)$
of dimension $27$, exhausting the $36$ dimensions.
The traceless spurion $P_0=P-3I/8$ is $H$-invariant. Its
octet component must vanish since $3+5$ has no fixed vector.
It therefore lies in the $27$, with squared norm $15/8$.
Orthogonality of the representation gives, conditional on the
full gauge orbit $[U]$,

$$
 E\left[\left|\sum_x c_x(T_x^h-\tfrac38 T_x)\right|^2
                                    \,\middle|\,[U]\right]
      =\frac5{72}\sum_x |c_x|^2\|\Pi_{27}M_x\|_{\rm HS}^2.         \tag{3}
$$

Group terms at the same root first. No separate estimate on
$M_x$ at the ultraviolet cutoff is implicit.

Likewise for any separately gauge-invariant spatial cut functions
$f,g$, their Lie gradients on an edge transform by the adjoint
at its tail. In the actual invariant marginal,
$E\langle P\nabla_e f,P\nabla_e g\rangle =(3/8)E\langle\nabla_e f,\nabla_e g\rangle$.
This holds for the weighted Ward pair of
[the conditional calculation, (46)–(49)](ward-pairs.md) at
each fixed wall if the tail is private and the test subspace is
independent of its gauge rotation. The relation applies to both
physical directions before any determinant division. It does
not estimate a mixed variation of two differently transported
endpoints by the ordinary $SU(2)$ Hamiltonian.

## 3. Integrating the five variables and preserving positivity

For the principal embedding there is an inversion-compatible
Cartan coordinate on a full Haar set. Put $M=UU^{\mathsf T}$.
It is a symmetric unitary of determinant one, whose real and
imaginary parts commute and are simultaneously diagonalizable by
a real orthogonal matrix. Choose the traceless real symmetric
logarithm $S$ of smallest squared norm with $e^{2iS}=M$,
and put $p=e^{iS},\ k=p^{-1}U$. The minimum is unique except
at eigenvalue collisions and branch ties on Haar-null sets.
Then $k$ is real orthogonal of determinant one. Conjugation
equivariance of the choice of $S$ gives

$$
  k(h_1 U h_2)=h_1 k(U)h_2,\qquad
  k(U^\dagger)=k(U)^{\mathsf T},\qquad k(\bar U)=k(U).
$$

For example $U^\dagger=k^{\mathsf T}p^\dagger$ has symmetric
factor $k^{\mathsf T}p^\dagger k$. Right Haar invariance gives
the disintegration $dU=d\nu(p)\,dk$, with $dk$ normalized
Haar on $H$ and $\nu$ the induced symmetric-space probability.
No flat Lebesgue measure on the five logarithms is used.

Writing $S_W$ for the Wilson action without $b_3$, the exact
angular weight is

$$
       W(k)=\int e^{-b_3 S_W(pk)}\prod_e d\nu(p_e).               \tag{4}
$$

It is strictly positive, gauge invariant under independent $H$
site rotations and reflection positive. For the last property
pull a half-space test back by $U\mapsto k(U)$. It remains
supported there and reflection, including inversion, commutes
with the map. This proves positivity of the **marginal** with
the inherited reflected Gram.

At a prescribed nonsymmetric $k$, reflection instead relates
two different conditional measures. On a reflection-invariant
background one must separately check positivity at any links
crossing the plane. For reflection through sites the full
temporal boundary data do the gluing. Even there the hidden
variables on the two cuts are still integrated.

For instance write $X$ for the two full temporal boundary
layers of the original Wilson experiment and $K=k(X)$.
For a positive-time preparation $F$, put $G_F=E[F\mid X]$.
Reflection through these cuts and their Markov property give
the exact difference of Grams

$$
  \langle \Theta F\,F'\rangle
       -\langle E[G_F\mid K],E[G_{F'}\mid K]\rangle
      =\langle (1-P_K)G_F,(1-P_K)G_{F'}\rangle .                 \tag{5}
$$

Here $\Theta$ includes complex conjugation. The correction
is positive semidefinite and has the sign that makes the
full response **larger**. An upper bound for the visible
propagation alone would leave this term. On differentiating
the negative log of (4) along a real angle one similarly obtains

$$
  (-\log W)''= b_3 E[S_W''\mid k]
                      -b_3^2\operatorname{Var}(S_W'\mid k).      \tag{6}
$$

There is no sign choice in the covariance term. Complex
conjugation preserves $k$, so all odd conditional means of
charge-conjugation odd probes vanish. A strictly even quadratic
spin-two stress is not removed by this symmetry. For example
two factors of an $\mathfrak m$-valued curvature are even and
already contain the singlet in (2).

## 4. A rough plaquette survives every real one-link orientation

In fact one can distinguish (4) from any ordinary weak-tail
$SU(2)$ action by a local observation, uniformly in the
original $SU(3)$ coupling. This works also for **any**
independent link kernels taking values in $SO(3)$, with
$H$-biequivariance in distribution and compatible inversion.
Let $F(U)$ be the real $3\times3$ conditional mean of that
orthogonal matrix. It has operator norm at most one. For each
elementary plaquette $p$, conditional on any original gauge
orbit,

$$
  \left|E[\operatorname{tr}_3 k_p\mid[U]]\right|\le3/2 .
 \tag{7}
$$

The product $k_p$ uses the four **separately projected links**.

Indeed at fixed oriented links $U_i$ replace each by
$g_i U_i g_{i+1}^{-1}$, with independent Haar $g_i$ and
cyclic indices. Write

$$
  \widehat F(\rho)=\int_G F(U)\otimes\bar\rho(U)\,dU
$$

for a unitary irreducible representation of dimension $d_\rho$.
The trivial block vanishes by left equivariance and the
absence of an invariant vector in the real spin-one
representation. Matrix Plancherel gives
$\sum_\rho d_\rho\|\widehat F(\rho)\|_{\rm HS}^2\le3$.
Every nontrivial representation of dimension less than six
is one of the conjugate pair of threes, by
$d_{p,q}=(p+1)(q+1)(p+q+2)/2$. These blocks have the same
squared norm by reality. Therefore

$$
                    \|\widehat F(\rho)\|_{\rm op}\le 1/\sqrt2
$$

for every $\rho$. This estimate also permits a different
kernel on each edge.

Keeping one vertex fixed during the other three integrations
gives the trace of the matrix convolution of the four functions
at a conjugate of the original plaquette. Indeed the four
arguments of the $F_i$'s multiply to this matrix, and the
first three are independent Haar. Under the transform just
chosen, matrix convolution multiplies the tensor blocks.
For a loop of $\ell\ge2$ distinct edges with distinct cyclic
vertices, Fourier inversion and trace Cauchy therefore give

$$
  \left|E[\operatorname{tr}_3 k_\gamma\mid[U]]\right|
       \le\sum_\rho d_\rho
           \|\widehat F_1(\rho)\|_{\rm HS}
           \|\widehat F_\ell(\rho)\|_{\rm HS}
                    2^{-(\ell-2)/2}
       \le3\,2^{-(\ell-2)/2} .
$$

The remaining matrix at the loop value is unitary and costs no
norm. The same calculation gives absolute convergence for the
trace used here, or one may first smooth and use the continuity
of the convolution of two $L^2$ functions. The bound at
$\ell=4$ proves (7). No low-temperature concentration of
the original links was assumed. The projection to an orthogonal
matrix does not respect the flat-connection identity on a
generic pure gauge.

For a concrete consequence, set $D_p=3-\operatorname{tr}k_p$.
It lies in $[0,4]$, so (7) gives
$\Pr(D_p\ge1\mid[U])\ge1/6$.
Choose $M$ vertex-disjoint plaquettes in a patch. Conditional
on the entire original orbit, their extracted holonomies are
independent under the independent site frames and link kernels.
By the Bernoulli exponential bound,

$$
   \Pr_3\{\#\{D_p\ge1\}\ge M/12\}\ge1-e^{-cM}.
 \tag{8}
$$

By contrast in ordinary $SU(2)$, viewed in spin one,
$D_p=4-(\operatorname{tr}_2 u_p)^2 \le4(2-\operatorname{tr}_2 u_p)$.
The same through-site chessboard estimate as
[center reconstruction (12)](../center-reconstruction.md) works
with $2-\operatorname{tr}_2 u_p$ in the two-color law. Allocate
one quarter of the compensating exponential to each incident
cell, use nonnegativity of the remaining action and a radius
$b_2^{-1/2}$ Haar ball on each link for the denominator.
Consequently the probability of the event in (8) under
ordinary $SU(2)$ is at most

$$
             (C b_2)^{C M} e^{-b_2 M/48}.
 \tag{9}
$$

On a single spatial slice at fixed physical support one can take
$M$ of order $a^{-3}$. The total variation distance of the
angular and ordinary spin-one patch laws tends to one, and their
relative entropy in the direction angular to ordinary is at least
$c b_2 M$ on the high tails by testing this binary event.
This rules out a uniformly bounded positive density comparison
between these **unfiltered local link laws**. It does not rule
out a comparison on physical source vectors after blocking and
renormalization. Nor does it apply to a procedure which uses a
nonlocal choice of the gauge frames to extract the links.

## 5. A positive angular marginal with a calibrated physical source

There is nevertheless an exact common measurement on the
two groups, using ordinary spin-one links throughout. For
$G_N=SU(N)$, $N=2,3$, put $d_N=N^2-1$.
Let $J_N:\mathbb R^3\to\mathfrak{su}(N)$ be an isometric
intertwiner of the spin-one representation into the adjoint
of the principal embedding. Write

$$
  Y_N(U)=J_N^*\operatorname{Ad}_U J_N,\qquad
  q_N(r\mid U)=1+t_N\operatorname{tr}(r^{\mathsf T}Y_N(U)),
   \quad r\in SO(3),\quad 0<t_N<1/3 .
 \tag{10}
$$

The bound $\|Y_N\|_{\rm op}\le1$ and Haar orthogonality make
this a positive normalized kernel against probability Haar.
It uses only the $3\times3$ block of the indicated color spin.
Use independent samples given the original links and inverse
observations for reversed edges. Inversion and endpoint
equivariance are exact. The resulting law has the original
reflection positivity by pulling back functions on each open
half. If there are shared links, condition on their shared
samples before the two independent half integrations.

For each simple oriented loop $\gamma$ of length $\ell$
one has

$$
 E[\operatorname{tr} r_\gamma\mid[U]]
                    =(t_N/d_N)^\ell\chi_{\rm ad,N}(U_\gamma).
 \tag{11}
$$

Indeed $\int r q_N\,dr=t_N Y_N/3$.
Inside the product of those means, each vertex inserts a
conjugate of $J_N J_N^*$. Integrating the site frame replaces
it by $3I/d_N$, with one independent integration at each
vertex including the trace closure. This proves (11). The same
replacement applies simultaneously to vertex-disjoint loops.
In particular the conditional multipliers are independent of
the Wilson coupling.

Set $t_N=d_N\tau$, $0<\tau<1/24$, on both groups.
At a face $p$ use the measured scalar

$$
           O_{N,p}(r)=\frac{d_N-\tau^{-4}\operatorname{tr} r_p}{2N}.
$$

It projects onto the adjoint plaquette source with the fundamental
quadratic symbol. More explicitly, writing $S_N(U)= N-\operatorname{Re}\operatorname{tr}_N U$, one has exactly

$$
 E[O_{N,p}\mid[U]]
   = \frac{N^2-|\operatorname{tr}_N U_p|^2}{2N}
   = S_N(U_p)-\frac{|\operatorname{tr}_N U_p-N|^2}{2N}.
 \tag{12}
$$

The last term begins at fourth order in the small Lie plaquette
since the generators have zero trace. Equation (12) is a
**one-face** identity. For products on incident faces one
must retain the shared observations and vertices.

In the traceless spatial difference use the $23$ and $13$
face readings, including their usual incidence averages and
the calibrated coupling factor. In the actual limiting theory
assume the signed discrepancy comparison for these literal
weight-four stencils, with the same highest-order matching
and separated support reserves as
[the normalization discussion](../magnetic-shear.md).
The additional requirement is that the difference of the
quartic remainders in (12), in the physical shear normalization,
vanishes in the separated reflected norm. Its zero tree-level
quadratic symbol alone is not a uniform estimate on a finite
history. Alternatively use the adjoint stencil as an independently
matched weight-four representative and retain its nonzero
normalization. In the latter case the following spectral-edge
test does not require the two conversion constants to be equal.

### An exact fundamental source on one angular reading

The literal comparison can avoid even that extra adjoint-source
hypothesis. Use the other spin-one matrix available in $SU(3)$,
the **defining** real part $Y(U)=\Re U$. With this choice in
(10), $\|Y\|_{\rm op}\le1$ and equivariance is immediate.
For each simple oriented loop one obtains

$$
  \boxed{\quad E[\operatorname{tr} r_\gamma\mid[U]]
                       =2(t/6)^\ell\Re\operatorname{tr}U_\gamma .\quad}
 \tag{13}
$$

Indeed expand the real parts after averaging the angular links.
At each vertex a transition between $U$ and $\bar U$ gives
zero by the independent site center. Only the two constant
assignments survive. This measurement requires the fundamental
links. It is not a map of the projective links by themselves.

Thus $3-\operatorname{tr}r_p/[2(t/6)^4]$ projects onto exactly
the fundamental Wilson plaquette cost, at the same coupling.
For the ordinary $SU(2)$ comparison one may take both laws on
the same space of $SU(2)$ auxiliary links $r'$.
In (13) use $r=\rho(r')$, sampling the two lifts with equal
probabilities. On the lower-rank side use the conditional
density $1+s\Re\operatorname{tr}_2((r')^\dagger u)$,
$0<s<1/2$, for the original $SU(2)$ link $u$. Quaternion
orthogonality gives $E[r'\mid u]=s u/2$, reproducing the
ordinary fundamental plaquette after multiplying its measured
trace by $(2/s)^4$. No comparison of these two measured laws
is assumed.

For the calibrated traceless *diagonal* difference let $s_{ij}$
be the average of $S_3/3$ over the four incident faces of
plane $ij$, $s_{ii}=0$. Use
$-2\beta_3 a^{-4}\sum_j(s_{1j}-s_{2j})$
for $T^E_{11}-T^E_{22}$. This is a signed sum of **single**
plaquette costs at each insertion. Under the literal
plaquette-stencil matching and signed discrepancy inputs of
[the companion calculation, “Choice of columns” and
“Independence of the choice between clover squares and plaquette
costs”](scale-insertion.md) and
[the normalization analysis](clover-normalization.md),
(13) makes the separated two-point function of the new angular
reading exactly the old one before taking any limit. Signed sums
and time differences are harmless. Each term of a two-point
pair uses two vertex-disjoint faces by positive clearance. No
pointwise error is multiplied by a diverging physical normalization.
In particular the argument can use the full spatial-minus-temporal
planar combination specified by the diagonal stencil, with its own
calibration, without a separate Weyl-line suppression.

On the timelike spin-two mass shell at $\mathbf p=0$ the
$11-22$ tensor has nonzero squared coefficient proportional to
$s^2$. Continuity at every fixed $s>0$ extends this to a
spatial momentum neighborhood. Hence if a uniform exponential
upper estimate on this separated angular response were available,
it would exclude the same interval of positive timelike spin-two
masses. Use time differences to eliminate zero-energy components.
The usual stress-charge implication for the full edge is a
separate input. The ordinary variance of the angular reading at
the insertion layer can be arbitrarily large, so neither the
one-slice reconstruction of every estimator nor control of a
coincident product is inferred here.

### One positive channel mixing the two color measurements

For $N=3$ take fixed real $u,v$ with $3(|u|+|v|)<1$.
In a single angular law use the density

$$
 q_{u,v}(r\mid U)=1+\operatorname{tr}
       \big[r^{\mathsf T}\{u\Re U+vY_3(U)\}\big].
$$

It is a normalized strictly positive probability kernel with
the same equivariance, inversion and reflection properties as
(10). For a simple cycle of length $\ell$ the exact projected
reading is

$$
 E[\operatorname{tr}r_\gamma\mid[U]]
  =2(u/6)^\ell\Re\operatorname{tr}U_\gamma
                    +(v/8)^\ell\chi_{\rm ad,3}(U_\gamma).         \tag{13a}
$$

In fact each term in the product of means labels its edges by
$3,\bar3$ or $8$. The three distinct center charges force
the **same** label at every vertex of a simple cycle, leaving
just (11) and (13). This use of the center does not require
decoding any unknown center signs.

Put $A=2(u/6)^4$, $B=(v/8)^4$, and exclude $A+B=0$.
Equation (13a) gives the calibrated observable

$$
 E\left[\left.\frac{3A+8B-\operatorname{tr}r_p}{A+6B}
                       \right|[U]\right]
     = S_3(U_p)-\frac{B}{A+6B}
                        |\operatorname{tr}U_p-3|^2 .               \tag{13b}
$$

This is the fundamental stencil plus one explicit remainder of
quartic order. For disjoint faces the connected correlator is
a polynomial of degree at most two in $B/(A+6B)$, since the
two gauge integrations factor at fixed orbit. In particular
three choices with different ratios determine the fundamental
correlator exactly by interpolation at zero, even when all
three choices use both channels. Positivity holds for each law.
The interpolation is signed. It does not by itself define a
positive operator comparison across ranks. For a single mixed
stencil the higher-order matching qualification after (12)
still applies. Shared vertices invalidate the separate-cycle
selection argument unless one resolves the extra contractions.

## 6. The leading signal in a deterministic angular coordinate

A useful choice in the polar disintegration is

$$
  k_*(U)=\arg\max_{r\in SO(3)}
               \Re\operatorname{tr}(r^{\mathsf T}U),\qquad
  m(U)=\Re\operatorname{tr}(k_*(U)^{\mathsf T}U).
$$

Singular-value decomposition gives a unique maximizer almost
everywhere, with the equivariance and inversion of §3. In fact
it agrees almost everywhere with the minimum-norm Cartan
coordinate of §3, as shown below. In a real Cartan
decomposition $U=h_1\operatorname{diag}(e^{i\theta_i})h_2$,
$h_i\in H$, the angles sum to zero modulo $2\pi$.
Write $c_i=\cos\theta_i$, and $d=\|\Re U\|_{\rm HS}^2$.
Then $d=\sum c_i^2=1+2c_1c_2c_3$ and

$$
                 m(U)\ge d-\tfrac14{\bf1}_{d<1}.
 \tag{14}
$$

For $d\ge1$ the maximizing value is $\sum |c_i|\ge d$.
For $d<1$ write the absolute cosines as $a\ge b\ge c\ge0$.
Then $a^2+b^2+c^2+2abc=1$, $m=a+b-c$, and $c\le1/2$.
At fixed $c$, $a'=-(b+ac)/(a+bc)\ge-1$ as $b$ increases.
Both $a+b$ and $ab$ are nondecreasing. Thus $d-m$
is largest at $b=c,\ a=1-2c^2$, where it is
$4c^4\le1/4$. This proves (14).

For Haar $U$, $d=(3+\Re S)/2$, $S=\operatorname{tr}(U U^{\mathsf T})$.
The center gives $E S=E S^2=0$. Also $E|S|^2=3/2$:
$S$ is the matrix coefficient of the symmetric square on
$v=\sum_i e_i\otimes e_i$, of squared norm three in that
six-dimensional irreducible representation. Thus
$\operatorname{Var}d=3/16$. The one-sided variance bound gives
$\Pr(d<1)\le3/7$. By (14),

$$
         \lambda:= E m(U)/3 \ \ge\ 13/28 .
 \tag{15}
$$

The lower bound slightly exceeds $\sqrt{3/14}$, which is the
comparison threshold below.

### Exact Cartan integral and the center ambiguity

Use the logarithm in §3 and order its eigenangles so that
$\theta_1>\theta_2>\theta_3$ and $\sum_i\theta_i=0$.
On the regular set their spread is strictly less than $\pi$.
Indeed if it exceeds $\pi$, subtracting $\pi$ from the
largest and adding it to the smallest reduces the squared norm.
Conversely when the spread is less than $\pi$, every nonzero
integer shift $\theta_i\mapsto\theta_i+\pi n_i$ with
$\sum n_i=0$ increases it, by
$\sum n_i^2\ge\sum |n_i|$ and
$2|\sum n_i\theta_i|\le(\theta_1-\theta_3)\sum |n_i|$.
Collisions and ties have zero Haar measure.

For this lift every $|\theta_i|<2\pi/3$, and

$$
  \cos\theta_i+\cos\theta_j=
     2\cos(\theta_k/2)\cos((\theta_i-\theta_j)/2)>0 .
$$

Thus in the diagonal frame identity uniquely maximizes the
real trace. For a rotation of angle $\phi$ and real unit
axis $n$, the value at identity minus the rotated value is
$(1-\cos\phi)\sum_k n_k^2(\cos\theta_i+\cos\theta_j)$,
where $i,j$ are the other two indices. Therefore
$k_*(U)=h_1 h_2=k(U)$ and $m(U)=\sum_i\cos\theta_i$.

In particular for $\omega=e^{2\pi i/3}$, the centered angles
of $\omega U$ in the same frame are
$(\theta_1-\pi/3,\theta_2-\pi/3,\theta_3+2\pi/3)$
up to ordering. They have sum zero and spread less than $\pi$.
Consequently $k_*(\omega U)=h_1\operatorname{diag}(-1,-1,1)h_2$.
The inverse center shift makes the corresponding sign change
on the other pair. These are three distinct orientations on
the regular set. This permits discrimination among the three
lifts **if a projective link is also given**. The orientation
alone is not a full link. It is not invariant under the center.

In coordinates $x=\theta_1-\theta_2,\ y=\theta_2-\theta_3$,
the regular chamber is $x,y>0,\ x+y<\pi$. Its Haar weight
up to a constant is

$$
                        \sin x\,\sin y\,\sin(x+y)\,dx\,dy .
$$

Indeed in $U=h_1\exp(i\theta)h_2$ the two angular derivatives
for each pair of indices form unit vectors with inner product
$\cos(\theta_i-\theta_j)$. Their two-dimensional volume
factor is the absolute sine. The three pairs are orthogonal,
and the two diagonal directions have constant Jacobian.
The finite sign multiplicity is constant on the open chamber.
This calculation uses a single power of the sine from the real
two-sided rotations.

Set $s=x+y,\ t=x-y$. After using evenness in $t$, the
weight becomes
$\tfrac12\sin s(\cos t-\cos s)\,dt\,ds$ on $0<t<s<\pi$,
and the trace there is
$2\cos(s/2)\cos(t/6)+\cos(t/3)$.
The integral of the weight is
$\tfrac12\int_0^\pi\sin s(\sin s-s\cos s)\,ds=3\pi/8$.
For a check on the numerator set

$$
  J_c(s)=\int_0^s(\cos t-\cos s)\cos(ct)\,dt,\qquad
  J'_c(s)=\sin s\,\sin(cs)/c .
$$

Integrating by parts, the two trace terms have integrals

$$
 \begin{split}
 \int_0^\pi\sin s\,\cos(s/2)J_{1/6}(s)\,ds
 &=\int_0^\pi\big(2\sin(s/2)+3\sin(3s/2)+\sin(5s/2)\big)
                                      \sin(s/6)\,ds,\\
 \tfrac12\int_0^\pi\sin s\,J_{1/3}(s)\,ds
 &=\tfrac32\int_0^\pi(\sin s+\tfrac12\sin(2s))\sin(s/3)\,ds .
 \end{split}
$$

Using $2\sin a\sin b=\cos(a-b)-\cos(a+b)$, each right side
is $729\sqrt3/1120$. Thus in probability Haar,

$$
   \boxed{\displaystyle
     \lambda=\frac{E m(U)}3
        =\frac{729\sqrt3/560}{3(3\pi/8)}
        =\frac{81\sqrt3}{70\pi}.}                               \tag{15a}
$$

This is a one-link Fourier coefficient of the nearest orientation.
It is independent of the Wilson coupling and has no units of energy.

### Loop projection

For $F=k_*$ in §4 inversion compatibility makes each
$\widehat F(\rho)$ Hermitian. Left and right $H$-equivariance
place both its range and its adjoint range in the $H$-invariants
of $1\otimes\bar\rho$, with 1 denoting spin one. In either
defining representation this subspace is the invariant line of
$v$. The eigenvalue equals $\lambda$, since conjugation symmetry
makes the integral of the imaginary part zero. Their total
Plancherel cost is $6\lambda^2$. The remaining nonself-conjugate
representations cost at least $2\cdot6$ per unit squared block
norm, and the remaining self-conjugates at least eight.
Consequently

$$
  \max_{\rho\ne 3,\bar3}\|\widehat F(\rho)\|_{\rm op}^2
       \le\frac{3-6\lambda^2}{8}
       <\tfrac14\lambda^2 .
 \tag{16}
$$

The trivial block vanishes. The strict comparison uses
$\lambda^2>3/8$ from (15a) and $\pi^2<10$.
The weaker check (15) alone gives the factor $669/676$
in place of $1/4$.

After the last site integration the exact loop formula is

$$
  E[\operatorname{tr} (k_*)_\gamma\mid[U]]
        =\sum_\rho\operatorname{Tr}\big(\widehat F(\rho)^\ell\big)
                                                \chi_\rho(U_\gamma).
 \tag{17}
$$

Interchanging every representation with its dual gives the
same real formula. In particular for even $\ell$ all coefficients
are nonnegative. Subtract the two defining terms
$2\lambda^\ell\Re\operatorname{tr} U_\gamma$. The remainder
is bounded uniformly in $U_\gamma$ by

$$
        (3-6\lambda^2)
        \left(\lambda/2\right)^{\ell-2}
$$

by Plancherel and $|\chi_\rho|\le d_\rho$. Thus the normalized
angular readout on long simple loops isolates the fundamental
real trace. Such a loop length may be fixed first. Reading the
normalized loop as a moving ultraviolet stencil would require
further matching and support estimates.

In particular the projected plaquette *cost* in (17), defined
by subtracting the value at $U_p$ from its value at identity,
is at least $2\lambda^4 S_3(U_p)$. It is also bounded above by
$C S_3(U_p)$. For the upper estimate, the Laplacian Casimir
$C_\rho$ is at most $C d_\rho$ by the dimension formula and
the quadratic growth of $C_{p,q}$. For a real trace this
bounds the difference $d_\rho-\Re\chi_\rho(U)$ by
$C d_\rho C_\rho S_3(U)$, using a shortest geodesic and the
quadratic Taylor bound for $1-\cos$. The coefficient sum
$\sum_\rho d_\rho C_\rho\operatorname{Tr}\widehat F(\rho)^4$
is finite since it is at most
$C\sum_\rho(d_\rho\|\widehat F(\rho)\|_{\rm HS}^2)^2$.
A pointwise comparison of costs has no direct sign implication
for their connected covariances or for a physical decay exponent.

## 7. A uniform estimate on the residual in the actual normalized response

For the kernels in §5 consider a set of observed links in a
finite graph with $M$ sites, maximum degree eight, no triangles
and no repeated unoriented bond. The spatial and spacetime tori
at issue have this property. Let $\theta$ bound the magnitudes
of the perturbations of each link density from one. One can
take $3t_N$ or $3t$ for the corresponding $SO(3)$ kernels
and $2s$ for the lower fundamental kernel. Average the site
frames independently as in §4. If $p(r\mid[U])$ is the
conditional density of the observed array relative to product
Haar, then for a numerical $\theta_0>0$ and
$\theta<\theta_0$,

$$
 \sup_{[U],r}|p(r\mid[U])-1|
             \le e^{C M\theta^4}-1=:\varepsilon_1,\qquad
 \sup_{[U]}\int |p(r\mid[U])-1|^2\,dr
             \le e^{C M\theta^8}-1=:\varepsilon_2 .
 \tag{18}
$$

Indeed expand the product before performing the local rotations.
A subgraph with a leaf vanishes by integration at that vertex.
Every nonempty connected component therefore contains at least
four edges. A connected subgraph of $j$ edges through a given
site has at most $8^{2j}$ choices by traversing the doubled
graph. Charge its weight $\theta^j$, then sum the collection
of components by its exponential majorant. For the second bound
the terms supported on different edge sets are orthogonal,
since the observation factor minus one integrates to zero on
each edge against the observation Haar measure. Square each
weight before summation. The estimates are uniform even in
the original orbit.

Take $X$ to be the original two temporal cuts and $K$
their angular readout. For any centered square-integrable
gauge-invariant $G(X)$, if $\varepsilon_1<1$, one has

$$
           \|E[G\mid K]\|_2^2
               \le\frac{\varepsilon_2}{1-\varepsilon_1}\|G\|_2^2 .
 \tag{19}
$$

Indeed the density in the denominator of the conditional mean
is at least $1-\varepsilon_1$. In the numerator replace
$p(r\mid[U])$ by $p(r\mid[U])-1$, then use Cauchy and
(18). The result is a quadratic-form estimate on the entire
centered invariant space, without a norm cost on the measuring
coefficients.

Apply (19) to the genuine two-cut prediction of a calibrated
angular preparation of (13) with positive padding. On the full
cuts that prediction is exactly the fundamental one, since the
site averaging of each simple face can be performed at its own
vertices inside the prepared temporal arm. The Gram omitted
on keeping the angular cuts alone in (5) is therefore at least

$$
              \left(1-\frac{\varepsilon_2}{1-\varepsilon_1}\right)
                                              \|G\|_2^2 .
 \tag{20}
$$

The same conclusion holds on a single cut when the one-slice
realization is available. The comparison remains valid for
energy-filtered combinations, after the usual fixed-support
and norm limits. It uses no ordinary variance estimate on the
normalized, unpadded observation.

At fixed physical period choose, for example,
$\theta=a^{1+\eta}$ in reference units for any $\eta>0$.
The full four-dimensional angular arrays for **both** ranks
then have density tending uniformly to one by (18), and so do
their density ratios on the common $SU(2)$ observation space.
Their two-cut projections in (19) vanish uniformly in squared
relative norm. Yet their calibrated separated response on each
side is exactly the respective original response at that
cutoff. All amplifications in (13) have already canceled before
the physical limits. No conclusion that the two physical
responses agree follows from the uniform density comparison.

## 8. The sign of propagation after eliminating the hidden variables

Take the ordinary stationary Perron chain on one finite spatial
torus for this operator calculation. It is an exact background
check on what reflection positivity can imply. The periodic
comparison (19)–(20) used no substitution of this chain for a
returning torus. Denote by $P$ the positive self-adjoint
Markov transfer on the physical orbit space. Let $J$ be
conditional expectation of an angular layer function given the
original orbit, using the same single-layer observation at
each time. The marginal of the observed layer is the one
induced by the Perron law. Work on the centered subspaces.
For distinct times at lag $k\ge1$ the angular correlation
operator is

$$
                        C_k=J^* P^k J .
$$

This holds for the deterministic Cartan orientation as well, even
though it is not gauge invariant under the larger group. One
can average independent site frames at distinct times. In
particular

$$
 C_2-C_1^2=J^*P(I-JJ^*)P J\succeq0,\qquad
 C_{2k}-C_k^2=J^*P^k(I-JJ^*)P^k J\succeq0.                      \tag{21}
$$

For the weak positive observation (10) or (13),
$C_{2k}-C_k^2\succeq(1-\varepsilon_2/(1-\varepsilon_1))C_{2k}$
by (19) since the Perron law still has the full site symmetry.
For deterministic orientation, one may alternatively work on
the nonquotiented slice, including the gauge averaging in $P$.
Conditioning on the measured coordinate is then an ordinary
projection and the same inequality applies.

The entire omitted time dependence has a positive expansion.
Put $D=I-JJ^*$ and

$$
  H_1=C_1,\qquad
  H_k=J^*P D^{1/2}
        (D^{1/2}P D^{1/2})^{k-2} D^{1/2}P J
                    \quad(k\ge2).
 \tag{22}
$$

Every $H_k$ is positive semidefinite. Inserting $I=JJ^*+D$
between consecutive $P$'s gives the exact identity
$C_k=H_k+\sum_{j=1}^{k-1}H_j C_{k-j}$.
The products in the sum need not be positive individually.
Equations (21)–(22) state the sign that is lost on just
iterating the one-step angular operator. At any positive even
lag the true autocorrelation is at least that predicted by
two successive applications of the half-lag compression. This
goes in the direction of a **smaller** energy for the true
state. Positivity supplies no comparison bounding the unmeasured
$H_k$'s by powers of the ordinary $SU(2)$ transfer.

## 9. Where the missing inertia appears in the induced action

For a direct diagnostic in the actual periodic law give each
link in (13) its own parameter $t_e$, with all parameters
near zero, and let $W_{\boldsymbol t}$ be the normalized angular
density. Take two vertex-disjoint plaquettes $p,q$ with no
other selected links. In the coefficient containing every one
of the eight parameters exactly once in $\log W_{\boldsymbol t}$,
project onto the angular function
$(\operatorname{tr} r_p)(\operatorname{tr} r_q)$ in product Haar.
The result is

$$
  \frac4{6^8}\operatorname{Cov}_{\mu_3}
       (\operatorname{ReTr}U_p,\operatorname{ReTr}U_q).
 \tag{23}
$$

To see this, all proper nonempty subgraphs of either elementary
cycle have leaves and vanish. On the monomial of interest the log
therefore subtracts just the product of the two single-cycle
coefficients. The joint coefficient and those two terms follow
by applying (13) and integrating the original orbit. The same
calculation for (10) replaces the prefactor by $d_N^{-8}$
and the two traces by adjoint characters.

Thus a bound claiming exponential separation of the two
plaquette-source coefficients of the marginal log with the
physical normalization retained would already have to control
the corresponding connected Wilson response. The apparent
smallness of a positive kernel acting on each bond does not
supply that estimate. Conversely the projection formulas do
allow a genuine comparison **if** the long-separation part of
the integrated angular response can be controlled after
normalization. A uniform lower comparison of the physical
mass gaps with ordinary $SU(2)$ has not been obtained.

## 10. A uniform hidden variance for the deterministic Cartan reading

We return to (4), with no added angular sampling. The following
estimate also holds for $k_*$, since only a neighborhood of the
identity in the regular chart is used. Work either on a complete
spatial layer, or on one private half of the two measured layers
in [the actual Wilson pair §§27–28](ward-pairs.md).
In the latter case keep the whole perpendicular walls $Z$
with their true distribution. Treat every spatial link with a
private endpoint in the indicated layer or layers as selected.
Write $X$ for these links. Use the positive independent heat
representation of [independent heat](../independent-heat.md)
on the selected links, with $Y$ the prior coordinates there.
Only this comparison uses that additional hypothesis.

For every square-integrable $F=F(X,Z)$ invariant under all
private site gauges, the following inequality holds with a
constant $c>0$ independent of the fine mesh, volume, wall
and measured function:

$$
 \boxed{\quad E_Z\operatorname{Var}(F\mid k(X),Z)
            \ \ge\ c\,E_Z\operatorname{Var}(F\mid Y,Z).\quad}      \tag{24}
$$

As usual $E_Z$ integrates at a fixed admissible wall. A complete
layer needs no wall coordinates. The two sides concern the same
true signal. The heat law can be generated with
$m=\lceil Kb_3\rceil$ exponential clocks of mean $s=c_K/b_3^2$
per selected link, $K,c_K>0$ fixed as in that input and $b_3$
sufficiently large. The prior can be fully correlated. It retains
gauge symmetry by bi-invariance of the inverse operators.
The estimate pays a fixed fraction of a microscopic noise loss.
Its derivation uses the spin-two fibers and their brackets with
one another, rather than a favorable lower-rank vacuum.

Here is the gauge reduction to one bond, including bonds entering
a fixed wall. Orient each selected link with a free tail. Partition
them into at most eleven matchings by the degree-six bound on the
spatial graph. For a matching, supply also $Y$ and all raw
selected links off that matching. This can only reduce the
conditional variance on the left. On the chosen matching the
remaining $X_e$'s given those extra data have independent
translated heat-mixture laws before reading $k(X_e)$.

Gauge invariance allows an independent Haar **left** rotation
$L_e$ at each matching tail, replacing that remaining observation
by $k(L_e X_e)$, with $L_e$ supplied. Indeed for any fixed
list of rotations change the frames simultaneously on the true
raw field and on the prior. The other supplied links and prior
are changed by known invertible maps, and the signal is unchanged.
The tails are distinct and none is a head of another matching
edge. Averaging this equality over the Haar list gives the
independent measurement experiment. It does not assert Haar
independence of the original links at fixed additional data.

It thus suffices to prove a uniform one-bond inequality

$$
  \int dL\,E_p\operatorname{Var}_p(f(X)\mid k(LX))
                          \ge c_0\operatorname{Var}_p f          \tag{25}
$$

for a translated heat-mixture density $p$ on $G$.
In fact the independent observation channel on a matching is a
tensor product. In squared norm its contraction on the centered
space is at most $1-c_0$, by decomposition according to which
coordinates are centered. Finally average over the matchings.
Conditional on $Y,Z$ the entire selected array has product
noise. Every nonconstant component of its orthogonal product
decomposition meets at least one of the matchings and contributes
its squared norm when that matching is omitted. This proves
(24) with $c=c_0/11$ from (25). There is no factor per link
or matching size.

## 11. Moving along a concealed spin-two fiber

We first prove a comparison for an arbitrary positive density
$p$ against Haar and a small radius $r>0$. There is a fixed
bounded symmetric open set $B_0\subset\mathfrak{su}(3)$ of
positive eight-dimensional volume, independent of $r,p$, such
that

$$
 \begin{split}
 \int dL\,E_p\operatorname{Var}_p(f\mid k(LX))
 \ \ge\ c \int_G dX\int_{B_0}dT\,
    \min\{p(X),p(Xe^{rT})\}\,|f(X)-f(Xe^{rT})|^2 .
 \end{split}                                                     \tag{26}
$$

Here $dT$ is ordinary Euclidean measure.

Use the minimizing squared-error expression with an arbitrary
predictor $g(L,k(LX))$. At fixed $L$ write
$LX=e^S h$ in the small regular chart $S\in\mathfrak m$,
$h\in H$, both near identity. Restrict $S,h$ to a still
smaller fixed neighborhood. The coordinate volume is comparable
to $dS\,dh$ on this chart. For $A$ in the unit ball of
$\mathfrak m$, replace $e^S$ by

$$
               e^{S/2}e^{rA}e^{S/2}.
$$

It is symmetric unitary of determinant one in the same regular
chart, so $k$ is unchanged. For $k_*$ the same holds since
the real part of this symmetric matrix is positive definite.
The displaced argument is
$X'=X\exp(r\,\operatorname{Ad}_{h^{-1}e^{-S/2}} A)$.
The map from $S$ to the logarithm of the new symmetric factor
has derivative uniformly close to identity on the chart for
small $r$, and is injective there by the mean-value bound.

Consequently the integral of
$\min(p(X),p(X'))|f(X)-f(X')|^2$ on this chart, including the
bounded $A$ integral, costs at most a fixed multiple of the
original squared error. Use the same value of $g$ at the two
points and change variables at the second point. At fixed $X$,
$LX$ has Haar distribution in the integral over $L$. The
distribution on $T=\operatorname{Ad}_{h^{-1}e^{-S/2}} A$
therefore has a fixed component bounded below on two opposite
small open balls in $\mathfrak{su}(3)$. Indeed set $S=0,h=1$
and use a diagonal $A_0\in\mathfrak m$ of norm less than one
and three distinct eigenvalues. Variations of $A$ supply all
five symmetric directions. The three off-diagonal symmetric
variations of $S$ supply the remaining three by
$-[S,A_0]/2$. The ordinary inverse function theorem with the
remaining variables held in small neighborhoods proves the
lower bound. Use also $-A_0$. This gives $B_0$ in (26).

This step uses the full non-Abelian symmetric pair. If the
omitted algebra commuted with itself, the displacement map
would not acquire the extra directions by changing the local
frame. A single free endpoint per selected bond is sufficient.

## 12. Uniformity at the true independent heat scale

Use the following two facts for a translated one-link heat
mixture with $\bar t=ms$ and $r=\sqrt{\bar t}$:

$$
      \operatorname{Hess}\log p\ \succeq -C r^{-2}I,\qquad
      \operatorname{Var}_p g\le C r^2\int|\nabla g|^2 p .          \tag{27}
$$

The constants are uniform on the high tails of the clock choice
in §10. We give details because a global bound on the oscillation
of this link likelihood would cost an exponential in $b_3$.

For heat density $p_t$ of generator $\Delta$ on this compact
group,
$\operatorname{Hess}\log p_t\succeq -I/(2t)$.
A direct convolution proof starts with the $l$-fold product
of the central density proportional to
$\exp[(l/(2t))\Re\operatorname{tr} x]$. The product converges to
the heat law as $l\to\infty$. For each fixed representation,
Gaussian expansion of one step at its unique maximum gives its
Fourier block $I+(t/l)\Delta_\rho+o(1/l)$, where
$\Delta_\rho$ is the group Laplacian on that representation.
This follows in normal coordinates by the even weight with
quadratic exponent $-l|X|^2/(4t)$, and a bounded chart
complement has exponentially small probability. Raising to the
$l$-th power and using density of matrix coefficients suffices.

At output $e^{uT}x$, use the factors of the old product $x$
changed by
$x_j\mapsto e^{(l-j+1)uT/l}x_j e^{-(l-j)uT/l}$.
The adjacent rotations telescope, and only $e^{uT/l}$
remains inside each real trace. The log second derivative of
the product weight is at least $-|T|^2/(2t)$.
The normalized convolution has the same lower bound by the
nonnegative score variance in its log derivative. This Hessian
bound gives compactness of the log densities for fixed $t$:
a geodesic from a maximum bounds their oscillation by
${\rm diam}(G)^2/(4t)$, and a unit geodesic along the
gradient then bounds its size. Thus the bound passes to the
smooth limiting heat density by testing geodesic second
differences. The same maximum argument and volume of a
$\sqrt t$-ball give $p_t\le C(1+t^{-4})$ and
$p_t\ge e^{-{\rm diam}(G)^2/(4t)}$.

In dimension $d=8$ the function $t^{d/2}p_t(x)$ is
nondecreasing in $t$ by the heat equation and the trace of
the Hessian bound. In the mixture at a given $x$, the
posterior of $t$ is therefore an increasing tilt of the
Gamma law of shape $m-d/2$ and scale $s$. Its inverse first
moment is at most $1/[s(m-d/2-1)]$. The log Hessian of the
mixture is the posterior mean log Hessian plus a positive
covariance. This proves the first part of (27) for large $m$.

The posterior first moment is at most $C\bar t$ as well.
On $t\ge\bar t/2$ the above heat lower bound controls
the denominator by $c\exp[-{\rm diam}(G)^2/(2\bar t)]$,
using the ordinary Gamma concentration.

For $t>C_0\bar t$ use the heat upper bound, together with
$E[t e^{t/(2s)}]=2^{m+1}\bar t$ under the original Gamma
law. Since $m\bar t=m^2s$ is bounded below, a fixed large
$C_0$ pays for the denominator and the power $\bar t^{-4}$.
The remaining contribution is at most $C_0\bar t$.

For each fixed heat time the variance is at most
$2t E_{p_t}|\nabla g|^2$, by differentiating
$P_u[(P_{t-u}g)^2]$ and the nonnegative-Ricci gradient
contraction. Averaging this bound uses the preceding posterior
first moment. To bound the variation of $P_t g$ with the
clock, write $t=s\sum_{j=1}^{2m}\xi_j^2/2$ in terms of standard
independent Gaussians. Gaussian Poincaré gives

$$
  \operatorname{Var}_{\rm clock}(P_tg)
              \le 2s E_{\rm clock}\, t|\partial_t P_t g|^2 .
$$

Integrating the Laplacian over the group and using Cauchy
bounds the last derivative squared by
$E_{p_t}|\nabla g|^2 E_{p_t}|\nabla\log p_t|^2$.
The second factor is at most $d/(2t)$ by integration of
the log Hessian bound. This proves the second part of (27).
No separate clock values have been revealed to the observer.

## 13. From the fiber movements to a one-link gap

Use the reversible Metropolis kernel for the symmetric proposal
$X\mapsto X e^{rT}$, with $T$ uniform on $B_0$ in (26).
Accept with probability $\min(1,p(Xe^{rT})/p(X))$.
Its Dirichlet form is a constant multiple of the right side of
(26). For $r$ sufficiently small this kernel has a uniform
overlap $c_1>0$ between the transition probabilities from any
two points of distance at most $\eta r$, for some fixed small
$\eta>0$. Indeed take the point of larger density and use
the inner halves of the two opposite balls of $B_0$.
Their endpoints are still in the proposal set of the other
point, with comparable proposal densities by the small-scale
exponential chart. At least half the directions have nonnegative
initial derivative of $\log p$. By (27) the endpoint density
on these is at least a constant times the larger starting
density, proving the overlap.

For any measurable set $A$, form the two good cores of $A$
and $A^c$ where the probability to cross is smaller than
$c_1/3$. The cores are separated by $\eta r$.
Use the distance cutoff taking values 0 and 1 on the two
cores, Lipschitz constant $1/(\eta r)$. Its gradient is zero
almost everywhere on the cores. By (27) the product of their
probabilities is bounded by a fixed constant times the probability
outside both. If either core misses half its own set, there is
already a uniform conductance bound. Otherwise use this product
estimate and the lower crossing probability on the bad sets.
Reversibility gives the same positive conductance bound.
The median level-set proof of the Cheeger inequality now controls
the full variance by the Metropolis form. Explicitly apply the
crossing bound to level sets of the squared positive and negative
parts around a median and use Cauchy on the product of the
difference and sum of each part. This gives (25), and hence (24).

## 14. The normalized physical reading and an independent Haar control

For the wall-centered Ward pair of [the earlier calculation,
§§27–28 and (46)–(47)](ward-pairs.md) let $G_Z$ be the
Gram of its two rows $F$ and
$d\pi\propto\det(G_Z)\,dP_Z$. Write

$$
  \ell_{\mathcal O}=\tfrac12 E_\pi
     \operatorname{tr}\big(G_Z^{-1}
                  E_Z\operatorname{Cov}(F\mid\mathcal O,Z)\big).
$$

This is the loss on independently refilling the first private
half at the indicated observation, with the other half held.
At singular Grams use the adjugate expression before dividing
by the mean determinant. Equation (24) yields

$$
                  \ell_{k(X)}\ge c\,\ell_Y .                     \tag{28}
$$

It is unaffected by wall modulation or the size of the normalized
source. This supplies a quantitative residual on integrating the
spin-two link coordinates at fixed angular readings.
The prior $Y$ on the right is the positive one followed by
independent Gamma-time heat in the true Wilson law. It is not
an $SU(2)$ vacuum. In particular the single-mesh loss on
that side can go to zero for a fixed positively padded physical
reading. Equation (28) is a lower bound on discarded variance,
not a lower bound on a physical mass.

For comparison one can see a purely representation-theoretic
constant when the active link is Haar and **both** endpoint
frames can be randomized. For $g(X)$ in the matrix-coefficient
space of a nontrivial $\rho$, average over independent $L,R$
the squared norm of the projection of $g$ onto functions of
$k(LXR)$. The resulting operator is scalar on this space by
two-sided translation invariance. Its trace is the squared
Hilbert–Schmidt norm of the conditional projection restricted
to that space. By $H$-biequivariance the range can use only
the $H$ matrix-coefficient spaces of spins $l$ occurring in
$\rho|_H$. Thus the scalar is at most
$\sum_l(2l+1)^2/d_\rho^2$, counting each spin once, and for
a nonself-conjugate pair at most half that bound. The latter
uses reality of the projection and the fact that the two
orthogonal input subspaces project to the same output list.

Only the self-conjugates $(p,p)$ could exceed $1/2$.
They have dimension $(p+1)^3$ and highest $H$-spin $2p$.
For $p\ge2$ the rank fraction is at most
$(4p+1)/(p+1)^3\le1/3$, since the sum of dimensions of
the distinct spins is at most the representation dimension.
For $p=1$ the bound is $(3^2+5^2)/8^2=17/32$.
The Haar loss is therefore at least $15/32$ for the
two-free-endpoint comparison. Simply changing density from
Haar costs a factor comparable to $e^{-C b_3}$ for a raw
Wilson link. The local argument in §§10–13 avoids this loss
for the indicated independent heat experiment and also works
at one free endpoint.

## What remains

The deterministic orientation, the randomized angular measurement
and the ordinary two-color transfer have distinct probability laws.
Equations (13a)–(13b) and (15a)–(17) identify their respective
three-color source factors. Equations (5) and (21) give a positive
correction to propagation when the concealed data are restored.
The lower bound (28) controls one contribution to that correction.
A lower bound for the three-color physical gap from a two-color
gap would need an upper estimate at large physical separation on
the normalized response including the hidden propagation. This
calculation leaves that estimate open.
