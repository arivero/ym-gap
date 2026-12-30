# Subgroup directions and transverse colour transport on a Wilson half-slice

*Analytical working note · OpenAI Codex · December 2026 · [Scope and dependencies](README.md)*

This derivation is provisional. The physical Yang–Mills gap remains open.

Analytical calculation, 29 December 2026. We vary the internal
colour direction, keeping the Wilson action, its link coefficient
$b=\beta/N$, and the two complete walls of
[the conditional pair](conditional-pair-angular.md) fixed. The observable
in §§1–3 is the part of the endpoint mismatch (8) left after optimizing
over gauge changes. The physical observable still to be controlled is the
loss of the two measured Ward directions in
[ward pairs (41)–(44)](ward-pairs.md). Throughout, $N=n+1$, the Lie
metric is $-\operatorname{Tr}$, and $d$ counts temporal links.

## 1. Point capacity with the outgoing bonds deleted

Use the whole three-dimensional spatial half-slice
$\Lambda=[0,L]\times(\mathbb Z/2L)^2$ in lattice units. Both boundary
planes are held fixed. Include the bonds joining the interior to **both**
boundaries, oriented in the positive coordinate directions. Tangential
wall bonds make no contribution to a Dirichlet variation. Given any
spatial connection $U$, put

$$
 (D\chi)_e=\chi_x-\operatorname{Ad}_{U_e}\chi_y,\quad
 \chi|_{\partial\Lambda}=0,\qquad
 \Pi=I-D(D^*D)^{-1}D^* .
$$

The inverse exists by the path to the boundary. All norms in this section
are sums of squares in the link or site metric. Write $S_x$ for the at
most three positive bonds starting at an interior vertex $x$.

**Lemma.** For every array $w$ supported on $S_x$ there is an absolute
constant $\kappa>0$, independent of $x,L,U$, with

$$
             \|\Pi w\|^2=\inf_\chi\|w-D\chi\|^2
                         \ge \kappa\|w\|^2 .                    \tag{K1}
$$

The same statement holds on reversing all orientations and for any
orthogonal colour representation.

**Proof.** Route one unit from $x$ to the plane at coordinate zero,
avoiding $S_x$. Write $q=x_1$ and choose two parameters
$\alpha,\gamma$ uniformly and independently in $[0,1)$. At level
$t=0,\ldots,q-1$ start at

$$
 (q-t,\ x_2-\lfloor t\alpha\rfloor,\ x_3-\lfloor t\gamma\rfloor).
$$

Step once in direction $-1$. If the plane has not been reached, take
zero or one negative step first in coordinate 2 and then in coordinate 3
to reach the displayed position for $t+1$. At $t\ge1$ each possible
normal bond receives mass at most $t^{-2}$. For each of the two
tangential substeps the start has maximal point mass at most $t^{-2}$
as well, by independence of the slopes. Each substep carries total mass
at most one. Different levels and directions use disjoint bonds. The
unit flow $j$ therefore has squared norm at most
$C_0=3(1+\sum_{t\ge1}t^{-2})$. No tangential wrap identifies distinct
positions of a level since $q<L$.

Apply the flow to $|\chi|$, using orthogonality of parallel transport.
For $E=\sum_{f\notin S_x}|(D\chi)_f|^2$ this gives

$$
       |\chi_x|^2\le C_0 E .
$$

For $y=x+\hat\mu$ use the detour
$x,x-\hat j,y-\hat j,y$, where $j=2$ or $3$ differs from $\mu$.
It avoids $S_x$, hence $|\chi_y|\le|\chi_x|+\sqrt{3E}$
for an interior $y$. On a wall $\chi_y=0$ already. Thus
$\|D\chi\|_{S_x}\le C_1\sqrt E$ for
$C_1=\sqrt3(2\sqrt{C_0}+\sqrt3)$.
Since $w$ vanishes off the star,
$\|w\|\le\|w-D\chi\|_{S_x}+C_1\sqrt E$. Cauchy gives
$\kappa=(1+C_1^2)^{-1}$. Reflection gives the reversed statement.
This proof uses no lower bound for a covariant Laplacian in a weighted
ensemble. In two dimensions the corresponding flow cost grows
logarithmically.

## 2. Simultaneous conditional loss at one native step

For all positive spatial bonds starting in the interior set

$$
       Z_e=A_e-\operatorname{Ad}_{V_x}B_e,\qquad e\in S_x .
$$

Here $V_x$ is the product along a proper straight temporal interval
of $d\ge1$ links from the second frame to the first. On the other
bonds one may use fixed data, zero, or the prescribed wall transport.
The spatial data, walls, opposite arm and any other noncolumn
observations may determine $U,A,B$ and an arbitrary nonnegative weight
$W$. They may be nonlinear and spatially nonlocal. The draws of the
reserved temporal links must stay free given these data, with their
true Wilson conditional law. The gauge adjustment in the infimum
may use **all** the draws.

**Proposition.** With the full spatial bond norm above,

$$
 \begin{split}
 E\, W\inf_{\chi|_{\partial\Lambda}=0}\|Z-D\chi\|^2
 &\ge {\kappa\over2}
 \left[1-\left({6b\over6b+2N}\right)^d\right]\,
 E\,W\sum_{x\ {\rm interior}}\sum_{e\in S_x}|B_e|^2 .
                                                               \tag{K2}
 \end{split}
$$

For a selected subset of starting sites one may retain only its terms
on the right if all other bonds are fixed when those columns are drawn.

**Proof.** Take one parity of the interior spatial lattice. Condition
on everything except the $d$ temporal links of each column of that
parity. Each Wilson plaquette contains at most one free link. The
columns, and the links within a column, are conditionally independent.
By the lead Codex analysis’s link score bound, in the representation form of
[conditional pair (5)–(6)](conditional-pair-angular.md),

$$
  \|E_{\rm free}\operatorname{Ad}_{V_x}\|_{\rm op}
        \le (6b/(6b+2N))^{d/2}.
$$

At this conditioning $\Pi$ is fixed. Write $w_x$ for the centered
random contribution to $Z$ on the star $S_x$, extended by zero.
The projected arrays need not have disjoint support. Independence and
centering still give

$$
 E_{\rm free}\|\Pi Z\|^2
 =\|\Pi E_{\rm free} Z\|^2+\sum_x E_{\rm free}\|\Pi w_x\|^2
 \ge \kappa\sum_x E_{\rm free}\|w_x\|^2 .
$$

The variance on each bond is
$|B_e|^2-|E_{\rm free}\operatorname{Ad}_{V_x}B_e|^2$.
Multiply by $W$, average, repeat with the opposite parity and take
the mean of the two bounds. This proves (K2). For an odd tangential
period use a bounded proper colouring and divide by its number of
classes. The lemma also gives the reversed-orientation version when
the corresponding endpoint columns are used consistently.

At $d=1$ the bracket is $2N/(6b+2N)$. At fixed positive physical
lag $ad$ and $b\asymp\log(1/a)$ it tends to one. In particular
$W=p_h(Z_{\rm walls})/P_h$ is allowed, and the two row gradients
may be selected using the complete walls. The estimate uses the
actual wall marginal, including the square of the private integral.
It retains no colour-centralizer fraction. It needs the **full**
Dirichlet arm norm, including the incoming bonds from the lower wall.
If those bonds are dropped the capacity proof has to be changed.

For $SU(n)\times U(1)$ with separate Yang–Mills and Maxwell actions
the same estimate acts on the simple block with its own coefficient.
The adjoint action on the central block is the identity. Its column
variance is zero. In $SU(n+1)$ the generator proportional to
$i\,{\rm diag}(1,\ldots,1,-n)$ is rotated by the off-block links
and receives the full bracket in (K2).

## 3. Local colour projections on a trail

When only the plaquettes of [conditional pair §4](conditional-pair-angular.md)
can be charged to the norm, the following second-derivative estimate
supplies a weaker bound at every lag. Let $V$ be an ordered product
with $d$ distinct free Wilson links, each appearing once, in either
orientation, possibly with fixed links interspersed. Hold the remaining
links fixed. Put $m=N^2-1$, let $P$ be any fixed rank-$r$
orthogonal projection in $\mathfrak{su}(N)$, and let $B$ be fixed.
Then with $Y=\operatorname{Ad}_V B$,

$$
       E |P(Y-EY)|^2
       \ \ge\ {r\,|B|^2\over 25m^4(1+s)^2},\qquad
       s={24b\over d}.
                                                               \tag{K3}
$$

One can take $s=6b/d$ when no plaquette meets two free links.
In particular (K3) supplies an additional lower bound in (7) of the
conditional pair note with $s=6b/d$, including at $d=1$.
In its (10) the same replacement is made before division by 64.

**Proof.** Work in the oriented variables, inverting links if necessary.
For $A\in\mathfrak{su}(N)$ lift left multiplication at $V$ to
the product of free links by the vector field $D_A$ with left
multiplication coefficient $\operatorname{Ad}_{Q_i^{-1}} A/d$
at letter $i$, where $Q_i$ is the prefix preceding that letter.
The coefficient is independent of the letter, so this field is Haar
divergence free. We have

$$
   D_A V=AV,\qquad D_A Q_i={(i-1)\over d} A Q_i .
$$

Write $\ell$ for the conditional Wilson log density and $S_A=D_A\ell$.
The absolute operator norm of the product-metric Hessian of $\ell$
is at most $24b$. Indeed the second variation of each real trace
along the product geodesic is bounded by the square of the sum of
the letter speeds, using unitarity, the trace norm of $-X^2$, and
Hilbert–Schmidt Cauchy. There are at most four letters per face and
six faces per link. With a single free letter per face the bound is
$6b$. For unit $A$, the lift has squared speed $1/d$ and its
own frame coefficients stay constant along its flow. Consequently

$$
 |D_A S_A|\le s,\quad E S_A^2=-E D_A S_A\le s,\quad
 E S_A^4=-3E S_A^2 D_A S_A\le3s^2 .
$$

For unit $A,B'$, the mixed derivative $D_A S_{B'}$ is a product
Hessian term bounded by $s$ plus the score of the field with
coefficients $(i-1/2)\operatorname{Ad}_{Q_i^{-1}}[B',A]/d^2$.
Differentiating the prefix gives $i-1$ and the product connection
adds $1/2$ in these units. This latter field
is again divergence free and geodesic along its own flow, with
squared speed at most $2/d$ by $|[B',A]|\le\sqrt2$. Thus

$$
       \|D_A S_{B'}\|_2\le s+\sqrt{2s}.
$$

The commutator sign here uses the right-invariant frame $XU$ for
left multiplication on a link.

Normalize $|B|=|W|=1$ and put $F=\langle W,Y\rangle$. Denote
the lifted derivatives in an orthonormal basis $T_a$ by $D_a$.
At every configuration,

$$
 \begin{split}
 \sum_{a,c}|D_cD_a F|^2
 &=\sum_{a,c}|\langle W,[T_a,[T_c,Y]]\rangle|^2\\
 &=\operatorname{Tr}_{\mathfrak g}
   (\operatorname{ad}_W^*\operatorname{ad}_W
    \operatorname{ad}_Y^*\operatorname{ad}_Y)\\
 &=2N\operatorname{Tr}(W^2Y^2)+2|W|^2|Y|^2+4\langle W,Y\rangle^2
 \ \ge\ 2 .                                                    \tag{K4}
 \end{split}
$$

For the trace identity expand the two squared commutators as left
minus right multiplication, on complex matrices. The scalar summand
is killed and the mixed terms containing a single trace of $W$ or
$Y$ vanish. The first trace equals $\|WY\|_{\rm HS}^2$.

Weighted adjoints satisfy $D_a^*=-D_a-S_a$. Any iterated derivative
of $F$ of order $j$ is bounded by $2^{j/2}$, by the nested
bracket formula. For $q=D_cD_a F$, expansion and the score estimates
give

$$
  \|D_a^*D_c^* q\|_2
  \le 4+6\sqrt{2s}+(2+2\sqrt3)s\le10(1+s).
$$

Integrate (K4) twice against the Wilson density and use
$E q^2=E[(F-EF)D_a^*D_c^*q]$.
It follows that $2\le10m^2(1+s)\sqrt{\operatorname{Var} F}$.
Sum the resulting bound over an orthonormal basis of the range of
$P$ and restore the norm of $B$. This proves (K3).

The order $b^{-2}$ in a single fixed projection can really occur.
For aligned identity staples and $W=B$, the first derivative of
$\langle B,\operatorname{Ad}_V B\rangle$ vanishes at the unique
one-link maximum $V=I$. The local score has a nondegenerate quadratic
maximum there. Its fourth displacement moment is $O(b^{-2})$ by
rescaling in exponential coordinates and the exponentially small
complement of any fixed neighborhood. Squaring the second-order
variation gives the asserted upper estimate. The full Dirichlet norm
in (K2) avoids this particular loss of one power.

## 4. A value estimate for the measured pair

Take the single-arm conditional projection in
[conditional pair (1)](conditional-pair-angular.md). Use one private
arm for both moving readings $X$ at $(-h',h')$ and $Y$ at
$(-h,h)$, $0<h'<h$, with disjoint raw layers. Keep the entire
other private arm and both walls. Call these pins $Q$. Use

$$
 g(Y;Q)=D_h,\qquad f(X;Q)=E[g\mid X,Q],\qquad \Phi=f-g .
$$

The two-arm prediction onto the earlier pair is a further projection,
so $E|\Phi|^2\le P_h-P_{h'}$. This follows because the second
earlier pair belongs to the pinned arm. These formulas can also be
used at fixed walls with an orthonormal basis of the measured plane
and its $p_h$ weight. Freeze every link except the two sets of
private spatial endpoint links **after** defining these functions.
Only the integration by parts below uses this further conditioning.

Choose the temporal transports $T_e=\operatorname{Ad}_{V_{x(e)}}$
from $Y$ to $X$, using one common orientation convention on both
faces. Consider the diagonal rotations

$$
 (X_e,Y_e)\longmapsto
 (k_e X_e,\ (V_{x(e)}^{-1}k_e V_{x(e)})Y_e)
$$

on all private spatial bonds. The product group of the $k_e$ has
the product $-\operatorname{Tr}$ metric. Use its intrinsic gradient
and Hessian $\nabla_\parallel,\nabla_\parallel^2$, with the other
links held fixed. In left multiplication coordinates put

$$
 \begin{split}
 M&=\nabla_\parallel\Phi=\nabla f-T\nabla g,\qquad I=E\|M\|^2,\\
 H&=E\|\nabla_\parallel^2\Phi\|_{\rm HS}^2
   =E\|\nabla^2 f-T\nabla^2g\,T^*\|_{\rm HS}^2 .
 \end{split}
$$

Both endpoint functions use the original conditional predictions.
The Hessian is the **difference** of the two transported Hessians.
For any additional weight depending only on $Q$, the same estimates
hold with all expectations weighted, and with $E|\Phi|^2$ used as
the loss.

**Proposition.** At finite cutoff,

$$
             I^2\le (P_h-P_{h'})\,[H+(48b+N/2)I] .             \tag{K5}
$$

For $d=(h-h')/a=1$ the $48b$ term can be reduced to $34b$.
In particular (K2) applies to $E\|\Pi_X M\|^2\le I$, simultaneously
on the two faces, with $B=\nabla g$. No derivative of the inverse
covariant Laplacian is needed.

**Proof.** Disintegrate product Haar into the diagonal orbits and their
invariant relative coordinates. On each orbit and in each exterior
use the true conditional Wilson potential $S$. Its Hessian is
bounded above by $48b$, since a unit vector on the diagonal lifts
to squared speed two in the product and each orbit geodesic lifts
to a product geodesic. At one step the kinetic plaquette joining
corresponding endpoints is invariant. Each varied copy then meets at
most four spatial plaquettes with at most four varied letters and
one other temporal plaquette with one varied letter. This gives
$2(4\cdot4+1)b=34b$ whenever the two other temporal neighbors lie
outside the varied layers. Use $48b$ without this last separation.

For $\mathcal L=\nabla_\parallel^*\nabla_\parallel$ in the orbit
density, integration by parts and the weighted Bochner identity give

$$
 I=E[\Phi\mathcal L\Phi],\qquad
 E|\mathcal L\Phi|^2
 =H+E[(\operatorname{Ric}+\nabla_\parallel^2 S)(M,M)].
$$

Here the product Ricci coefficient is $2N/4$. Cauchy gives (K5).
The compact-group identities hold first for smooth rows, as for
separated finite Wilson insertions at finite cutoff, and then by
graph approximation when the displayed energies are finite.

There is a useful exact separation at $d=1$. In the invariant orbit
coordinates the kinetic weight of the intervening time plaquettes
is constant. The remaining forces in (K5) are magnetic and from the
two outer temporal sides. Dropping these forces or attributing a
Wilson law to a blocked variable would change the comparison. For
the normalized skew pair, (K5) and the Ward-pair analysis (44) bound
$I^2/\{P_h[H+(48b+N/2)I]\}$ by $C\lambda a$ at the selected
one-step location whenever the denominator is positive. Proving a
uniform lower bound of order $a$ here would test that branch.
Control of the directional Hessian and of the size of the gradient
relative to the measured norm is missing. In particular (K2) and
(K3) by themselves give no lower bound for a scalar singlet.

## 5. The two circles and the metric reduction

For $G=SU(N)$, $N=n+1$, we have $G/SU(n)=S^{2N-1}$ and
$G/H=\mathbb{CP}^{N-1}$, $H=S(U(n)\times U(1))\simeq U(n)$.
The first quotient remembers a unit vector, the second its line.
The map $(h,e^{it})\mapsto{\rm diag}(e^{it}h,e^{-int})$
has kernel $\mathbb Z_n$. The stabilizer of the line contains
$Y=i\,{\rm diag}(1_n,-n)$. Its bracket with the upper off-block
column multiplies by $iN$, so
$-\operatorname{Tr}_{\mathfrak g}\operatorname{ad}_Y^2=2nN^2=2N|Y|^2$.
The central phase $z\mapsto e^{i\alpha}z$ on the sphere commutes
with $G$. The right $H/SU(n)$ action gives this Hopf circle.
A left $Y$ rotation agrees with a phase on the distinguished fibre
but acts on the base as well.

The product $SU(n)\times U(1)$ with additive action, independent
measures and no correlated global sector has tensor-product transfer.
If the Maxwell factor is gapless, the full gap vanishes. The closed
subspace of the first factor tensored with the photon vacuum retains
exactly the first factor's spectrum. This is conditional on the
non-Abelian gap and the specified product. The quotient $H$ and
mixed lattice actions require separate checks.

For a unit vector $v$, $P_v=vv^\dagger-I/N$ is the traceless
projective coordinate. With normalized $w$,

$$
 |\langle w,Vv\rangle|^2-\frac1N
        =\operatorname{Tr}(P_w V P_v V^\dagger).
$$

The column bound of (K2) bounds the absolute conditional mean here by
$(1-1/N)(6b/(6b+2N))^{d/2}$. The frames may depend on all frozen
data. A colour singlet of two coincident transports is transmitted
exactly by $V\otimes\bar V$. The additive variance argument in
(K2) uses independent columns and the linearity of the **orthogonal
projection**. Arbitrary nonlinear decoding does not obey that proof.

### Metric vectors in ConnesKK

For radius $R$ and Hopf length ratio $\eta>0$, the sphere metric
is $R^2(g_{\rm hor}+\eta^2\theta^2)$. The Einstein-term computation
of [ConnesKK lemma 47.1](https://github.com/arivero/conneskk/blob/13a635eeaeaf8aaffc5c10bd1d05df90e883e3c9/lemmas/47_berger_sphere_coupling_normalization.md)
extends to traceless Hermitian generators $T,T'$ as

$$
 \int g(K_T,K_{T'})\,d{\rm vol}
   ={\rm Vol}\, R^2\,{N+\eta^2\over N(N+1)}
        \operatorname{Tr}(TT'),\qquad K_T=iTz.                 \tag{K6}
$$

Indeed the round term averages to $\operatorname{Tr}(TT')/N$.
The vertical correction uses
$E[(z^\dagger Tz)(z^\dagger T'z)]=\operatorname{Tr}(TT')/[N(N+1)]$,
by the normalized symmetric-square projector. The central generator
$icz$ has norm integral ${\rm Vol}\,R^2\eta^2c^2$ and zero mixed
integral. Additional fields supporting the metric can contribute to
these tree kinetic coefficients.

The connected isometry of the Fubini–Study base is $PSU(N)$.
The Berger sphere has $U(N)$ for $\eta\ne1$ and the round sphere
has $SO(2N)$. At $N=3$ the round enhancement happens to be
$\mathfrak{so}(6)=\mathfrak{su}(4)$. In general the charged
part under $U(N)$ is a complex exterior square and its conjugate,
of total real dimension $N(N-1)$, whereas $SU(N+1)/U(N)$ has
dimension $2N$. The coincidence at $N=3$ cannot be iterated
with round spheres.

The scalar harmonics of bidegree $(p,q)$ on the sphere have

$$
 \lambda_{p,q}=R^{-2}
 \big[(p+q)(p+q+2N-2)+(\eta^{-2}-1)(p-q)^2\big].
$$

The round part follows by separating the Euclidean radial Laplacian
on harmonic polynomials, and the change is the vertical Laplacian
on charge $p-q$. The first nonconstant neutral eigenvalue is
$4N/R^2$. The one-link quotient with metric $2\operatorname{Tr}$
on Hermitian generators has $R^2=4,\ \eta^2=N/[2(N-1)]$ in
group units. The least norm lift of a horizontal displacement $w$
has two off-diagonal blocks of squared norm $|w|^2$ each. The
least norm lift of a unit phase has diagonal $(-1/n,\ldots,-1/n,1)$.
This reproduces the first projective Casimir $N$ in Craig's
normalization, or $2N$ in the metric of (K2). A bare electric
Hamiltonian multiplies the first convention by $g_0^2/(2a)$.
The magnetic term and the physical ground-state measure still enter
the Wilson transfer problem.

For metric vectors one must vary the full background. A Killing
generator preserving the background and admitting an unbroken lift
has vanishing symmetry-breaking variation. For example the electric
flux contraction vanishes in
[the $M^{111}$ solution](https://github.com/arivero/conneskk/blob/13a635eeaeaf8aaffc5c10bd1d05df90e883e3c9/paper/seven_m_theory.tex#L171-L190).
The explicit test of the exceptional $SO(6)$ enhancement is
[94.5](https://github.com/arivero/conneskk/blob/13a635eeaeaf8aaffc5c10bd1d05df90e883e3c9/results/94_spin_hopf_trajectory_and_its_charge_lift.md).
With $\ell=8/B^2$ in that note's radius convention, its broken
metric and form vector mass matrix is

$$
     \begin{pmatrix}\ell+f_S^2/I_3&-\ell\\-\ell&\ell\end{pmatrix}.
$$

At zero breaking stiffness the diagonal combination is massless in
spite of $\ell>0$. For positive stiffness its determinant is
$\ell f_S^2/I_3$. The unbroken gluons stay in the zero sector.
[99.2](https://github.com/arivero/conneskk/blob/13a635eeaeaf8aaffc5c10bd1d05df90e883e3c9/results/99_nonround_hopf_colour_gap_and_level_crossing.md)
orders the first *additional* coloured vectors for an explicitly
projected action. That projection and its stabilizing terms are
inputs. An isometry alone provides no proof of consistent nonlinear
truncation to pure Yang–Mills. Already a fixed internal metric can
receive a source quadratic in the gauge curvatures with profile
$g(K_a,K_b)$, generally nonconstant over the internal space.

## 6. A pure gauge interval and its exact lattice limit

Here is a compactification in which the subgroup step is a boundary
condition and the surviving fields admit a consistent classical
truncation. Use pure five-dimensional $G$ Yang–Mills on a fixed
flat interval of length $L_5$, with vector reflection given by
conjugation by ${\rm diag}(1_n,-1)$ at zero and the identity at
$L_5$. The normal component has opposite parity. This specializes
the general [interval boundary conditions of Hebecker and March-Russell §4.1](https://arxiv.org/pdf/hep-ph/0107039#page=12)
and the gauge part of [Kawamura's two-block example, Table I](https://arxiv.org/pdf/hep-ph/0012125#page=4).
A scalar phase on the conjugating matrix puts it in $G$ without
altering the involution of the algebra. The tangent fields have
Neumann conditions at both ends in $\mathfrak h$, and Dirichlet
then Neumann on the off-block generators. The respective tree
momenta are $j\pi/L_5$ and $(j+1/2)\pi/L_5$, $j\ge0$.
The normal component has no zero mode. The choice with two full
ends gives all of $\mathfrak g$ at zero momentum. With either
choice, fields independent of the extra coordinate in the surviving
algebra with $A_5=0$ solve the classical equations precisely when
their four-dimensional fields do. The algebra is closed and
$F_{5\mu}=0$. The simple block has tree matching
$g_4^{-2}=L_5/g_5^2$ in the fundamental trace and without boundary
kinetic terms. Quantum matching permits independent boundary
coefficients and KK thresholds, as in
[Choi, Kim and Song (48), (55), (60)](https://arxiv.org/pdf/hep-ph/0307365#page=11).

### A uniform comparison at finite regulator

For a pure gauge lattice precedent see
[Irges and Knechtli §4](https://arxiv.org/pdf/hep-lat/0411018#page=13).
Their choice has the same twist at both ends. We use the asymmetric
interval above. At fixed four-dimensional lattice with oriented
positive bonds $\mathcal E$, put $J+1$ parallel copies with
plaquette coefficients $b_j\ge0$ multiplying the real fundamental
trace, and use mixed plaquette coefficient $\kappa_5>0$. At zero
use $H$ links $h_e$, at all other levels and in vertical bonds
use $G$. For the two-full-end case replace $H$ by $G$.
There are no other fields. A gauge choice starting at the identity
on the zero boundary sets the vertical links to the identity, since
all higher sites including the other endpoint have full gauge group.
Haar invariance makes the integration over those frames a constant.

Before adding horizontal plaquettes, the law conditional on $h$ is

$$
 U_{e,j}=R_{e,j}U_{e,j-1},\quad U_{e,0}=h_e,\qquad
 d\nu(R)\propto \exp[\kappa_5\operatorname{ReTr} R]\,dR
$$

with independent increments. Put $B=\sum b_j$. Write $\mu_0$
for the normalized $h$ marginal after inclusion of all plaquettes,
and $\mu_{H,B}$ for the four-dimensional $H$ law with coefficient
$B$ and trace restricted from $G$. Then for
$\kappa_5\ge C_N(1+B^2+JB)$,

$$
 \left\|\log{d\mu_0\over d\mu_{H,B}}\right\|_\infty
      \le C_N\, {J|\mathcal E|(B^2+JB)\over\kappa_5} .          \tag{K7}
$$

The same bound holds with two full ends and $\mu_{G,B}$.

**Proof.** Write $R=e^X$ using least-length Lie logarithms, which
are unique almost everywhere. Inversion corresponds to $X\to-X$.
Compactness and a nonsingular maximum at identity give
$N-\operatorname{ReTr} R\ge c_N|X|^2$ globally and the reverse
inequality locally. Integration on a ball of radius
$\kappa_5^{-1/2}$ bounds the normalizing integral with the
maximum removed below by $c_N\kappa_5^{-m/2}$.
Integrating the quadratic upper envelope of the density near identity
and using exponential decay on the complement gives
$E[|X|^2 e^{c_N\kappa_5 |X|^2/2}]\le C_N/\kappa_5$, decreasing
$c_N$ if needed. Consequently
$\log E e^{v|X|^2}\le C_N v/\kappa_5$ for
$0\le v\le c_N\kappa_5/2$.

Let $\Delta$ be the horizontal log weight minus its value at all
$R=I$. On replacing every $X$ by $tX$ and expanding to first
order at zero,

$$
 \Delta=\sum_i\langle \ell_i,X_i\rangle+E_2,\qquad
 |\ell_i|\le C_N B,\qquad
 |E_2|\le C_N JB\sum_i|X_i|^2 ,
$$

where $i$ runs over $J|\mathcal E|$ increments. Indeed every
plaquette contains at most $4J$ such factors. Its absolute second
derivative is at most the square of the sum of their speeds, and
any bond meets at most six horizontal plaquettes per level. For the
upper bound on $E e^\Delta$, use the absolute remainder and
independent sign symmetry on the linear terms, with
$\cosh u\le e^{u^2/2}$. The preceding moment estimate gives the
right scale in (K7). For the lower bound apply Jensen to $\Delta$
and use the zero linear mean. The estimates are uniform in $h$,
so normalization costs at most a factor two in the log bound.

At fixed cutoff one may first take $\kappa_5\to\infty$, or require
the right side of (K7) to vanish in a joint limit. This freezes a
finite stack. It does not construct an interacting five-dimensional
continuum theory. With two full ends the result is precisely the
original $G$ Wilson law when $B=b(a)$. With the restricted end,
the plaquette trace on a lift to $SU(n)\times U(1)$ is

$$
       \operatorname{Re}(e^{it_p}\operatorname{Tr}h_p^{(n)})
                       +\cos(nt_p).
$$

Its quadratic expansion splits because the simple generator is
traceless. The full lattice weight mixes the two factors. An
exact tensor-product argument requires a separate additive action
on the cover. At finite KK scale one must also check local operators
coupling the two field strengths after elimination of heavy modes.

### Running and the order of limits

Even a comparison that identified the two bare simple-block couplings
would still require scale matching. At one loop define
$\Lambda_r^{(1)}=M\exp[-1/(2b_{0,r}g_r^2(M))]$ for a pure
$SU(r)$ branch, with
$b_{0,r}=11r/(48\pi^2)$ in
$\mu\,dg_r/d\mu=-b_{0,r}g_r^3+\cdots$
([Gross and Wilczek](https://doi.org/10.1103/PhysRevLett.30.1343)).
If $g_n^{-2}(M)=g_N^{-2}(M)+\delta(M)$, then

$$
 {\Lambda_n^{(1)}\over M}
 =e^{-\delta(M)/(2b_{0,n})}
       \left({\Lambda_N^{(1)}\over M}\right)^{N/n}.
                                                               \tag{K8}
$$

For bounded $\delta$ and fixed $\Lambda_N^{(1)}$, the lower-rank
scale tends to zero as $M\to\infty$. This leading-log comparison
does not determine the nonperturbative mass or the matching shift.
A fixed physical KK threshold, a boundary counterterm, and removing
the KK scale at equal bare coupling are different experiments.

The Wilson estimates (K1)–(K5) use the original isotropic ensemble,
without a compact extra dimension or a subgroup restriction. Take
the fine mesh at fixed physical period first, then the large period,
then vary the preparation and spectral scales. To inherit a physical
gap one must compare the neutral measured states across the two
boundary conditions, or directly lower-bound their prediction loss
on the full $G$ law. Neither a positive extra KK eigenvalue nor
(K7), which compares within each boundary condition, supplies that
step. The current direct test is (K5) at the moving pair of §4.

## 7. A telescope for the normalized measured pair on the full circle

There is a way to remove the unknown log Hessian of the unmarked
arc from the telescope. The cost is a vector field on the actual
returning Wilson history. We give the construction and the precise
size which a soft branch would force. All differentiations below
are on **spatial** links with the temporal links held fixed.

Take a temporal circle of $2R$ steps and group the spatial layers
by $j=0,\ldots,R$ in order $0,\{-1,1\},\ldots,\{R\}$. Denote
the resulting readings of the first arm by $X_j$, its private
temporal links by $\mathcal V$, and the fixed walls and the whole
opposite arm by $Q$. Each time plaquette containing spatial links
in different layers joins adjacent groups. The spatial walls have
the actual squared-arm weight of [conditional pair §1](conditional-pair-angular.md).
For the measured $m=h/a<R$, set

$$
  f_m=D_h/\sqrt{P_h},\qquad f_j=E[f_m\mid Q,X_j]\quad (j<m),
  \qquad p_j=E f_j^2,\quad p_m=1 .
$$

These $p_j$'s are unconditional one-arm norms. Conditional on $Q$,
the folded chain is Markov before any temporal links are fixed.
The predictions $f_j$ therefore form a martingale for the increasing
spatial history up to $m$. They are centered given $Q$. Projection
of the other arm onto the earlier pair is a further projection, so
for $k<m$,

$$
 \epsilon=1-p_k\le 1-P_{ak}/P_h.
$$

At the measured location of the Ward-pair analysis (44) we may take
$a(m-k)=T$ and $\epsilon\le C\lambda T$. The normalization
automatically includes the determinant weighting there. The same
argument works for a single centered normalized row with a fixed
wall weight, provided it has the stated martingale property.

### Temporal frames on the circle

The full conditional mean $r=E[f_m\mid\mathcal V,Q]$ obeys

$$
                    \|r\|_2\le\eta_a,\qquad
              \eta_a=o(a^s)\quad\text{for every fixed }s>0.    \tag{K9}
$$

Here and below the mesh limit is at fixed physical period, with
$b\asymp\log(1/a)$. This estimate uses gauge invariance under
private site transformations. For a fixed $Q$, transform along
each temporal column starting with identity at time zero. All
temporal frames then equal identity except for one closing link
carrying the based holonomy. Thus $r$ depends on $\mathcal V$
only through the vector of based holonomies.

For clarity, condition on all raw spatial layers and on the temporal
links in the opposite spatial parity. Each private column of the
remaining parity is a product of $2R$ independent conditional
links. Use [the representation score bound (5)](conditional-pair-angular.md)
on the entire product. Its density relative to Haar differs from
one uniformly by at most

$$
  \sum_{\lambda\ne0}(\dim\lambda)^2
                  (1+c_\lambda/(6b))^{-R}
          \le C_{N,l} b^l e^{-c_N R/b}.
$$

Indeed, reserve half the exponent for the smallest positive
Casimir, and use $l>(N^2-1)/2$ of the remaining powers for
summability. In highest-weight coordinates the Casimir grows
quadratically and the dimension grows at most as a polynomial of
degree $N(N-1)/2$ in $N-1$ nonnegative integer labels. This
also justifies absolute Peter–Weyl inversion for sufficiently large
$R$. Multiplying over independent columns costs only a polynomial
number of sites at fixed period. Integrate the conditional estimate
over the actual opposite parity. Its own marginal obeys the same
bound by freezing the first parity. Equivalently first condition
one parity on the other parity's holonomies alone and then use the
opposite marginal bound. The joint density of **all** the private
holonomies given the spatial layers and $Q$ is $1+O(\eta_a)$
uniformly relative to product Haar. This calculation never requires
independence between neighboring columns.

The conditional expectation of $f_m$ against the constant part of
this density vanishes given $Q$. Divide by the marginal holonomy
density, bounded below by $1-O(\eta_a)$, and use conditional Cauchy
and $E f_m^2=1$. This gives (K9) after adjusting $\eta_a$.
The estimate applies to a normalized observable even if its raw
support grows. It does not erase the spatial layers themselves.

### A divergence with no missing endpoints

A field $J=(v_0,\ldots,v_R)$ is called adapted here if $v_j$
uses $Q,\mathcal V$ and only the spatial groups $X_0,\ldots,X_j$.
Let $d^*$ be the positive-gradient adjoint in the conditional
spatial law given $\mathcal V,Q$, so
$E[F d^*J]=E\langle dF,J\rangle$. There exists an adapted field
such that

$$
 d^*J=f_m-r,\qquad
       v_j=\nabla_{X_j}\phi_j(X_0,\ldots,X_j,\mathcal V,Q).
                                                               \tag{K10}
$$

Use the smooth separated finite-cutoff predictions. Let $\mu_j$
be the marginal on the first $j+1$ groups at the fixed frames and
pins. Inductively require the divergence of $v_0,\ldots,v_j$
in $\mu_j$ to equal $E[f_m-r\mid Q,\mathcal V,X_{\le j}]$.
After subtracting the divergence of the earlier fields in $\mu_j$
the residual has zero mean at fixed past. Indeed integrating that
divergence in the last coordinate gives its divergence in
$\mu_{j-1}$, and at the initial step the needed centering is
exactly the subtraction of $r$. Solve for $\phi_j$ by inverting
the weighted scalar Laplacian of the current conditional group
on its centered functions. At each finite cutoff these are positive
smooth densities on compact connected products. The mean-zero
solution is unique and varies smoothly with the parameters.
Continue through the antipodal layer even after $m$. This
constructs (K10) without any uniform elliptic estimate.

The construction is equivariant under private gauge changes. Indeed
the product metric, the marginalization, and each unique centered
solution transform under the corresponding isometries. In particular
$v_j$ is unchanged by varying the future temporal frames through
a gauge transformation that is identity on the first $j+1$
groups. The future spatial links can be changed back arbitrarily
after this transformation, since $v_j$ does not use them. This is
why a temporal-link estimate below is still available for an adapted
field.

### Alternating the increments

For a private bond $e$ on a temporal step between groups $j,j+1$
orient the bond with a private tail $x$. Write $X,Y$ for its
successive spatial copies in the outward direction, and $U_x,U_y$
for the corresponding temporal links. Its kinetic log weight is
$\ell_e=b\operatorname{ReTr}(X^\dagger U_x Y U_y^\dagger)$.
Use the physical link orientations or their inverses consistently.
Define

$$
 K=\sum_{e,\ {\rm steps}} E\,\nabla_X\nabla_Y\ell_e(v_X,v_Y),
 \qquad A=\sum_j E|v_j|^2,\quad M=m-k .
$$

The mixed derivatives freeze the indicated vectors. Every original
temporal plaquette with a varied spatial bond occurs once.

For any interval of steps $[k,m)$ let $K_{[k,m)}$ be the
corresponding part of the sum, and set
$A_{[k,m]}=\sum_{j=k}^m E|v_j|^2$.

**Proposition.** Put $\sigma_j=(-1)^j$ for $k\le j\le m$
and extend the signs constantly beyond the two ends of this interval.
The adapted lift satisfies

$$
 \begin{split}
 \|d^*(\sigma J)\|_2^2&=1-\|r\|_2^2+4K_{[k,m)},\\
 4M^2(1-\epsilon-\eta_a)_+^2
             &\le \epsilon\, [1-\|r\|_2^2+4K_{[k,m)}] .        \tag{K11}
 \end{split}
$$

**Proof.** The weighted vector-field integration by parts on the
full product gives

$$
  \|d^*J\|_2^2
  = E\operatorname{tr}[(\nabla J)^2]
       +E(\operatorname{Ric}+\nabla^2 S)(J,J),
$$

where $S$ is the original conditional Wilson action. This follows
by integrating one derivative of the divergence and commuting the
remaining two derivatives, giving Ricci. The trace is the trace of
the **square**. Since the derivative matrix is block triangular and
its diagonal blocks are Hessians, the trace equals
$\sum_j E\|\nabla_{X_j}v_j\|_{\rm HS}^2$ after expectation.
It is unchanged by the signs. The only cross terms in the action
are the adjacent kinetic Hessians. Across the sign changes their
contribution changes from $-2K_{[k,m)}$ to $2K_{[k,m)}$.
Use (K10) to obtain the first identity.

Now $F_j=E\langle df_j,v_j\rangle=E[f_j(f_m-r)]$
is at least $p_j-\eta_a$. The variable
$\sum_{j=k}^{m-1}\sigma_j(f_j-f_{j+1})$ has squared norm
$\epsilon$ by martingale orthogonality under the **original**
conditional prediction law. Pairing it with $d^*(\sigma J)$ gives
$\sum_{j=k}^{m-1}(F_j+F_{j+1})$. Cauchy proves (K11).
No assertion of a martingale at fixed temporal links has been used.

### The mixed kinetic deficit with the incoming frame available

Let $c_F=(N^2-1)/N$ and define $\rho_b=(1+z_b)^{-1/2}$
where $z_b>0$ is the positive root

$$
           N c_F z_b^2+N(12b+N/2)z_b=1 .
$$

Then

$$
       |K_{[k,m)}|\le b\rho_b A_{[k,m]},\quad |K|\le b\rho_b A,\quad
       2b(1-\rho_b)\longrightarrow {1\over12N}.                \tag{K12}
$$

This permits $v_Y$ to depend on the entering temporal frame.
A bound on the mean transport would require more independence.

Fix a spatial tail $x$ on the step from group $j$ to group
$j+1$. Freeze all spatial links and all temporal links except
the two at $x$ going outward from $j$, one on each time branch.
Also fix the based holonomy at $x$. Either unfrozen oriented
link $U=U_x$ is now free, with the other determined by $U$
and fixed left and right multipliers, possibly with inversion.
The conditional Haar factor is Haar in $U$. This variation of
frames is obtained by a gauge change supported strictly beyond
group $j$ on that column. To see it, transport the change at the
first new site along the untouched intervening links. The constraint
on the second outgoing link is precisely the closing condition.
This includes the two steps meeting at the antipode. By the
equivariance and adaptedness of (K10), $v_X$ is fixed in this
conditioning. Each link has at most six plaquettes and the pair is
at two different time steps. The conditional negative log Hessian
is bounded above by $12b$ in the group metric.

In left multiplication coordinates the mixed derivative is
$-b\operatorname{ReTr}(Y U_y^\dagger X^\dagger v_X U\, v_Y)$.
Let $D=Y U_y^\dagger X^\dagger v_X U$, $F=\operatorname{ReTr}D$,
and let $P$ denote real orthogonal projection of matrices onto
$\mathfrak{su}(N)$. Right variations of $U$ give

$$
 |\nabla F|^2=|PD|^2,\quad |D|^2=|v_X|^2,\quad
 F^2\le N(|D|^2-|PD|^2),\quad
 \|\nabla^2 F\|_{\rm HS}^2\le c_F(|D|^2-|PD|^2).
$$

For the last bound only the Hermitian part $D_H$ contributes
to the symmetrized products $(T_aT_c+T_cT_a)/2$. The squared
sum of the unsymmetrized real traces is at most
$\sum_a\|D_H T_a\|_{\rm HS}^2=c_F\|D_H\|_{\rm HS}^2$
by orthogonal projection in the other index.

With $u=E_{\rm free}|PD|^2/|v_X|^2$ for nonzero $v_X$,
conditional integration by parts and the one-link Bochner formula
as in (K5) give

$$
        u^2\le N(1-u)[c_F(1-u)+(12b+N/2)u].
$$

This follows from pairing $F$ with its weighted Laplacian
without subtracting its mean. Thus $u\le \rho_b^2$.
Use Cauchy with the actual $v_Y$, then sum over all bonds and
time steps. Every spatial copy occurs at two temporal incidences,
so the arithmetic mean bound on the products gives (K12).

### The signed compensation and the remaining physical size

Let $\mathcal H=\sum_j E\|\nabla_{X_j}v_j\|_{\rm HS}^2$.
Let $S_{\rm mag}$ contain the spatial plaquettes. Write
$\mathcal D$ for the defect of the sum of the **diagonal**
temporal Hessians from $2b A$. More explicitly, on each incidence
use the plaquette $P_e$ based at the varied tail and oriented
to begin with the varied spatial link, and add

$$
  b\,E\operatorname{Tr}\big[(-v_e^2)
                  (I-(P_e+P_e^\dagger)/2)\big]\ \ge\ 0 .
$$

The exact unswitched Bochner identity and (K12) imply

$$
 \begin{split}
 \mathcal D-E\nabla^2 S_{\rm mag}(J,J)
   &=\mathcal H+(N/2+2b)A-2K-1+\|r\|_2^2\\
   &\ge\mathcal H+[N/2+2b(1-\rho_b)]A-1 .                    \tag{K13}
 \end{split}
$$

All fields in this identity are from the true measured prediction
and actual raw action. The strict positive mixed deficit survives
at every fixed rank. The sign of the entire left side remains
essential.

For $0<\epsilon<1-\eta_a$, (K11)–(K12) also give

$$
       a^2 b A_{[k,m]}\ \ge\
       {T^2(1-\epsilon-\eta_a)^2\over \rho_b\epsilon}
                        -{a^2\over4\rho_b},\qquad T=aM.         \tag{K14}
$$

In particular a normalized soft Ward branch at fixed physical
$T>0$, $\epsilon\le C\lambda T\ll1$, requires a cost
$a^2 b A$ at least of order $T/\lambda$ on the ordered limits.
This bounds the size of the field solving (K10) from below.
A size bound independent of the preparation, the period and
$\lambda$ at a single fixed physical $T$ would suffice to
lower-bound the physical loss here. The lift is constructed at
finite cutoff. Its values on the measured layers are determined
by their successive marginal equations. No bound on the field
beyond the final measured layer is needed for (K14). Even a branch with
fixed loss strictly between zero and one forces $A$ large at fine
mesh, so an order-one comparison of the two terms in (K13) cannot
by itself distinguish the soft branch. The remaining rate in units
of $A$ is of order $a^2 b$ or smaller.

In fact, taking a single sign change after $j$ and testing with
$f_j-f_{j+1}$ gives

$$
  (p_j+p_{j+1}-2\eta_a)_+^2
       \le (p_{j+1}-p_j)[1-\|r\|_2^2+4K_{[j,j+1)}] .           \tag{K15}
$$

This holds throughout the measured subinterval for **the same**
field solving (K10). On steps strictly away from both the center and
antipode the upper bound on this last kinetic term is
$K_{[j,j+1)}\le b\rho_b\|v_j\|_2\|v_{j+1}\|_2$.
Thus the large norm cannot be assigned solely to a distant endpoint
of the history.

## 8. Exact time form of the adapted divergence

The kinetic coefficient above has an intrinsic interpretation as
a nonnegative response of the **measured** source. This also permits
a localization with arbitrary weights. Set

$$
 K_j=K_{[j,j+1)},\qquad B_i=d_i^* v_i,\qquad P_*=1-\|r\|_2^2 .
$$

Here $d_i^*$ takes the divergence against the full raw conditional
density, varying the spatial group $i$ only. Use zero coefficients
for nonexistent steps. For deterministic real weights $w_i$,

$$
 \boxed{\quad
   \left\|\sum_i w_i B_i\right\|_2^2
       = P_* w_m^2+\sum_{j=0}^{R-1} K_j(w_j-w_{j+1})^2 .
       \quad}                                                  \tag{K16}
$$

Indeed the derivative trace in the Bochner form is block triangular,
so that only its diagonal contributes, even with arbitrary weights.
Consequently $E B_i B_l=0$ for distinct nonneighbors and
$E B_j B_{j+1}=-K_j$. The sum of row $i$ is
$E[B_i(f_m-r)]$, zero unless $i=m$, since neither $f_m$
nor $r$ uses the other spatial groups. The sum at $m$ must
then be $P_*$. This proves (K16) and shows $K_j\ge0$ by
putting weight one on the side of the cut excluding $m$.
In particular $\sum_{i\le j} B_i$ for $j<m$ are mutually
orthogonal and have squared norms $K_j$.

For a second derivation before the terminal layer, now use the
martingale **with** fixed temporal frames

$$
 g_i=E[f_m-r\mid Q,\mathcal V,X_{\le i}],\qquad q_i=E g_i^2.
$$

At $i\le m$ this depends on just $X_i$ and the pins and frames,
by the nearest-neighbor structure of the folded law. Write
$p(X_{j+1}\mid X_j,Q,\mathcal V)$ for its transition density.
Define the score in the direction of the lift by

$$
 L_j=\langle v_j,\nabla_{X_j}\log p(X_{j+1}\mid X_j,Q,\mathcal V)
          \rangle .
$$

The divergence of the prefix in its own marginal is $g_j$.
On restoring the next layer it changes by $-L_j$, giving
$\sum_{i\le j} B_i=g_j-L_j$. The score is centered at fixed past.
Differentiating the conditional expectation of $g_{j+1}$ and
using (K10) gives, for $j<m$,

$$
 \begin{split}
 K_j&=q_j+E L_j^2,\qquad
 E[(g_{j+1}-g_j)L_j]=E\langle \nabla g_j,v_j\rangle=q_j,\\
 {1\over K_j}&\le {1\over q_j}-{1\over q_{j+1}}\qquad(q_j>0).
                                                               \tag{K17}
 \end{split}
$$

The derivative of the conditional mean acts only on the density
since $g_{j+1}$ has no explicit dependence on the past. The last
inequality is Cauchy. The partial sums in (K16) use all original
conditional links, so these Fisher terms contain the full response
of the next spatial layer. Conditioning on the frames can increase
the reading norm. In fact $q_j\ge p_j-\|r\|_2^2$ by nested
projection before subtracting $r$, and $q_m=P_*$. Consequently

$$
    \sum_{j=k}^{m-1}{1\over K_j}
       \le {1\over p_k-\|r\|_2^2}-{1\over P_*}                 \tag{K18}
$$

whenever the first denominator is positive. This avoids an additive
frame error on each single step.

The corresponding localized version of (K13) is exact. If
$\mathcal H_w,A_w,\mathcal D_w$ use the field $wJ$, the left side
of (K13) for this field is

$$
 \mathcal H_w+(N/2+2b)A_w-2\sum_j K_j w_j w_{j+1}
                   -P_*w_m^2-\sum_j K_j(w_j-w_{j+1})^2 .
                                                               \tag{K19}
$$

The cross sum is bounded above by $b\rho_b A_w$ using (K12)
with weights. Thus localization costs an explicit kinetic term.
At a single interval of fixed physical length and a smooth time
cutoff, the last sum is bounded by $C a^2 b$ times the lifted
norm on the changing part of the cutoff. This is precisely where a
physical estimate must go beyond the strict bare coefficient.
The unresolved comparison can be stated without any inverse
marginal Hessian. An upper bound for
$a^2\sum_{j=k}^{m-1} K_j$, uniform at a fixed physical $T$
on the measured branch, would contradict (K18) as
$\epsilon\downarrow0$ by Cauchy. The sign of the individual
kinetic responses and the positivity of their time form do not
provide such a bound.

## 9. Removing the unobserved temporal part of a prefix

Here $1\le j<m<R-1$. Each step from group $j$ to $j+1$
uses two separate branches. Set

$$
 R_j=\sum_{i\le j} B_i,\qquad
 C_j=E\sum_{e,\ {\rm step}\ j}
          |P(Y U_y^\dagger X^\dagger v_X U_x)|^2,\qquad
 A_j=E|v_j|^2 .
$$

The projection $P$ and orientations are those of (K12).
The following estimate uses the mixed-derivative idea of
[ward pairs §§38–39](ward-pairs.md) with the actual adapted field.
The estimate is on the part of the mixed derivative that can enter
$K_j$, which avoids an odd-rank hypothesis. For $b\ge1$ and a
positive $c_N$ independent of cutoff,

$$
 \begin{split}
 E\operatorname{Var}(R_j\mid Q,\text{all spatial layers})
      &\ge c_N C_j,\qquad K_j^2\le b^2 C_j A_{j+1},\\
 (p_j-\eta_a)_+^2
      &\le (p_{j+1}-p_j)(K_j-c_N C_j).                         \tag{K20}
 \end{split}
$$

### Local derivatives of conditional Wilson functions

We use a simple finite-dimensional estimate. For a real function
$F$ affine in the matrix entries of one unitary link and their
conjugates, a conditional density with negative log Hessian at most
$12b$ satisfies

$$
 E|\nabla_U F|^2\le C_N b\, E F^2 .
$$

For a function separately of this form in two links, iteration gives
$E|\nabla_U\nabla_{U'} F|^2\le C_N b^2 E F^2$. These estimates
also allow a constant subtraction in $F$.
To prove the first, take a fixed spanning list of normalized
rank-two generators with nonzero eigenvalues $\pm i/\sqrt2$
(the real and imaginary off-diagonals and diagonal differences).
Along a rotation $Ue^{tT}$, the function is a linear combination
of $1,\sin(t/\sqrt2),\cos(t/\sqrt2)$. On either interval from
zero to $\pm b^{-1/2}$, the squared derivative at zero is at most
$C b$ times the mean square there. Indeed after scaling to
$s\in[0,1]$, use
$1,\sin(\omega s)/\omega,(1-\cos(\omega s))/\omega^2$
with $\omega=(2b)^{-1/2}$. Their Gram matrix remains nonsingular
at zero by the limiting quadratic polynomial basis and is positive
throughout the compact frequency range. At each starting link take
the sign on which the initial log-density derivative is nonnegative.
Over that interval the density falls by at most a factor $e^6$.
Integrate over the starting link, use both signs as an upper bound
and change variables by Haar translation. The two-link version
follows by conditioning on each variable in turn, including when
the two links interact.

### The reserved temporal directions

On one branch reserve at each private $x$ the temporal link $U_x$
of step $j$ and the next link along that column. Fix their product,
all other temporal links, all spatial links and the pins. Varying
$U_x$ with the next link compensating is a gauge change of the
frames strictly beyond $j$. The conditional law in the $U_x$'s
has only nearest-neighbor interactions and each link has negative
log Hessian at most $12b$. In the expression $R_j=g_j-L_j$,
$g_j,v_j$, and the normalization terms of $L_j$ are unchanged.
In fact the future integration giving the transition normalization
is invariant under this frame change, even after differentiating in
$X_j$. Hence up to a constant and overall sign the varying part
is the sum over that branch of

$$
       S_e=-b\operatorname{ReTr}(X^\dagger v_X U_x Y U_y^\dagger).
$$

The two causes of dependence on the incoming frames are thereby
separated. $v_{j+1}$ is unrestricted, and $v_j$ is fixed on
the actual constrained draw just described.

Write $D=Y U_y^\dagger X^\dagger v_X U_x$ on a bond with two
private endpoints. Right derivatives of $S_e$ at either endpoint
have norm $b|PD|$. For the second endpoint the matrix is
conjugated by $Y$ up to sign. In the mixed derivative, after a
basis change by $Y$, the entries divided by $b$ are
$\operatorname{ReTr}(D T_a T_c)$ up to an overall sign. Their
antisymmetric part has squared sum

$$
       \tfrac14\sum_{a,c}|\operatorname{ReTr}(D[T_a,T_c])|^2
                   ={N\over2}|PD|^2 .
$$

This follows from the adjoint Casimir. Even if a matrix is purely
imaginary scalar it has zero contribution to the proposed $C_j$.

Partition interior bonds into a bounded number of induced matchings.
For one matching freeze all unfixed $U$'s except its endpoint
pairs. The pairs are conditionally independent and $R_j$ is a
sum of functions of the individual pairs plus a constant. For each
pair the mixed derivative sees only that bond. Apply the two-link
estimate to the centered contribution of the pair and sum its
variance over the matching. Average and sum over matchings, using
that each conditional variance is bounded in expectation by the
one with just the spatial data and pins. This proves the first
bound of (K20) on interior bonds.

At a private vertex adjacent to a wall only one incident edge ends
on the wall for a sufficiently wide half. The squared norm of
$PD$ on that edge is bounded by

$$
      2 b^{-2}|\nabla_{U_x}R_j|^2
              +10\!\!\sum_{e\ {\rm interior\ at}\ x}|PD_e|^2 .
$$

To bound the first term in the sum over vertices, take one parity
of those sites at a time. At fixed complement the sites are
independent and the reading is additive over them. Apply the
one-link estimate to each centered contribution. The resulting
variance cost has an extra $1/b$ and $b\ge1$. Sum the two
branches separately. This proves the assertion including wall
incidences, without imposing horizontality on the adapted lift.

Finally the mixed coefficient paired with $v_Y$ uses only $PD$,
which proves the Cauchy bound for $K_j$. The spatial reading
$f_j-f_{j+1}$ pairs with $R_j$ to give $E[f_j(f_m-r)]$
by integration by parts. Its squared norm is $p_{j+1}-p_j$.
It can only see the spatial projection of $R_j$, whose squared
norm is at most $K_j-c_N C_j$. This proves (K20).

## 10. Normal components of the kinetic matrix

On steps with $a(R-j)$ bounded below by a fixed positive length
a larger coefficient is available in (K12). In the notation of
(K20), let $\ell_N=c_F-N/2=(N^2-2)/(2N)$. At fixed rank and
on the ordered mesh limit one has

$$
      C_j\le\left(1-{\ell_N\over 6 b}+O_N(b^{-2})\right) A_j,
      \qquad
      K_j\le\left(b-{\ell_N\over12}+O_N(b^{-1})\right)
                      \sqrt{A_j A_{j+1}} .                     \tag{K21}
$$

To see this, condition at a single site on the entire complement
of the future temporal segment joining its two group-$j$ copies,
on the spatial readings, and on the total based holonomy. Before
conditioning on that last product, all letters in the segment
are independent given their neighbors off the column. The product
of the letters other than the chosen first one has density uniformly
$1+O(\eta_a)$ by the same representation sum as in (K9). Thus
the conditional first letter has density within relative
$O(\eta_a)$ of the original one-link law with bound $6b$.
The fixed $v_X$ is invariant under every such frame change,
since the total product and earlier frames do not change.

Work initially under the single-link law. Normalize $|v_X|=1$
and use the entire normal vector $F=(I-P)D$. Put
$u=E|PD|^2$, $z=1-u$ and $L=E|\nabla F|^2$.
For $Z\in\mathfrak{su}(N)$,
$\sum_a|P Z T_a|^2=\sum_a|[Z,T_a]|^2/4=N|Z|^2/2$.
When computing the projected energy for $D$ the skew and Hermitian
parts have no cross term. The trace array on the two generators
is antisymmetric for the skew part and symmetric for the Hermitian
part. An imaginary scalar has zero projected array.
Since $\sum_a|D T_a|^2=c_F|D|^2$,

$$
         \ell_N u\le L\le \ell_N u+c_F z.
$$

Also $\|\nabla^2 F\|_{\rm HS}^2\le c_F^2$, by bounding the
symmetrized second products by the squared sum of the ordered
products. Componentwise Bochner and Cauchy therefore give

$$
             L^2\le z\,[c_F^2+(6b+N/2)L] .
$$

When $u\ge1/2$ this implies
$1-u\ge \ell_N u/(6b+N/2+2c_F^2/\ell_N)$. For $u<1/2$
the claimed large-$b$ estimate is automatic. Restore the actual
conditional density and scale, and sum over sites. This proves
(K21). The same proof with $12b$ works up to the antipode by
the paired compensation used in (K12).

Combining the two subtractions on the original arc, for any
$\theta_b^2=1-\ell_N/(6b)+O_N(b^{-2})$ giving the upper bound
in (K21), we get at sufficiently large $b$

$$
 \begin{split}
 K_j-c_N C_j
 &\le \left({b\over2\theta_b}-c_N\right) C_j
                                +{b\theta_b\over2}A_{j+1}\\
 &\le \left({b\theta_b\over2}-c_N\theta_b^2\right) A_j
                                +{b\theta_b\over2}A_{j+1}.
 \end{split}                                                    \tag{K22}
$$

The two losses have different origins. The matrix normal to the
algebra cannot act on the next field, and part of the tangent
response cannot be read from the spatial layers. Both survive at
fixed rank. Neither controls the size of the adapted field in (K14).

### Extension to a bounded set of temporal sites

The two-end kinetic score construction in
[projective motion (18)](projective-motion.md) applies to the earlier
adapted field on the actual measured window. The needed observation
is that the future-letter comparison preceding (K21) holds jointly
on any bounded set of columns. To see it, hold the exterior, all
spatial readings and the first letters fixed. The remaining products
are uniformly close to independent Haar by the two-parity argument
of (K9) on this set, even if neighboring columns interact. Therefore
imposing the prescribed total products changes the **joint** density
of the first letters by $1+O(\eta_a)$. All the earlier field
coefficients stay fixed under the corresponding future frame changes.

Here is an explicit choice of extension. Put $P_e=U_xYU_y^\dagger X^\dagger$ and use right multiplication generators

$$
 W_x=\tfrac12\operatorname{Ad}_{U_x^\dagger}T,\qquad
 W_y=-\operatorname{Ad}_{Y^\dagger}W_x .
$$

On each private neighbor $z\ne y$ of $x$ put
$W_z=s\operatorname{Ad}_{Y_{xz}^\dagger}W_x$, and similarly
on the private neighbors of $y$ other than $x$, using its own
$W_y$. Use zero elsewhere. These two lists are disjoint on the
cubic lattice of sufficiently large period. The source variation
is a constant left multiplication. All other coefficients are
independent of their own links, giving Haar divergence zero.
Along its own flow $\operatorname{Ad}_{U_x^\dagger}T$ stays
constant, so the lifted curves are product geodesics. The chosen
plaquette moves by $e^{tT}P_e$. On each extended spoke the two
generators transported through its $Y$ are proportional so the
speed in its trace is $(1-s)/2$ for unit $T$.

If $d_*$ of the ten remaining spokes have private endpoints,
the cost of the negative log Hessian is at most $b h$, where

$$
 h\le {7\over2}-{d_*\over2}s+
                       \left({3d_*\over2}+2\right)s^2 .
$$

In fact the $d_*$ extended neighbors have five further incidences
each, of basic cost $s^2/4$ per incidence. At most four connecting
edges require the additional $s^2/2$ from squaring the sum of
the two speeds. Thus $h=213/68$ suffices for ten private
neighbors at $s=5/34$, and $h=45/14$ suffices uniformly for
$d_*\ge8$ at $s=1/7$. For a bond into the wall take the full
generator at the private end. Its five other neighbors are private
on a sufficiently wide arm. The same count gives
$h=1+5(1-s)^2+25s^2=31/6$ at $s=1/6$.
The estimate is an upper bound and does not assume optimality
of these choices.

For completeness let $D_a$ denote these lifted derivatives,
$\sigma_a=D_a\log p$ their scores under the first-letter Wilson
law, and $F=(I-P)(P_e v_X)$, $|v_X|=1$. This choice has the
same projected and normal norms as in (K21) by unitary conjugation.
Write $L=E\sum_a|D_aF|^2$ and $z=E|F|^2$. The normal estimate
above also holds for left multiplication, so $L\ge\ell_N(1-z)$.
As $\sum D_a^2 F=-c_F F$,

$$
 L\le c_F z+
           \sqrt{z E|\textstyle\sum_a (D_aF)\sigma_a|^2},
 \qquad
 E|\textstyle\sum_a (D_aF)\sigma_a|^2
                      \le h b L+C_N .
$$

Indeed write $G_{ac}=\langle D_aF,D_cF\rangle$.
Integrating the score product by parts twice gives

$$
 E\sum G_{ac}\sigma_a\sigma_c
      =-E\sum G_{ac} D_a\sigma_c+E\sum D_cD_a G_{ac}.
$$

The symmetric score derivative is bounded below by $-hb I$
by the geodesic calculation, and the last sum is bounded by
the finite derivatives on $P_e$ at fixed rank. For $z<1/2$
one has $L\ge\ell_N/2$, and the last two displays give
$z\ge\ell_N/(hb)-O_N(b^{-2})$. For $z\ge1/2$ this is automatic.
Thus one can replace the $6$ in (K21) by the corresponding
$h$ in the estimate of $C_j$, and the $12$ by $2h$ in
the estimate of $K_j$, on each indicated set of incidences.
The temporal scale in (K14) is unchanged.

Finally the mixed derivative estimate of §9 can allow arbitrary
additive one-site subtractions on an interior bond. On a
one-sided rectangle of the two rank-two rotations, represent
the derivative at zero in each variable by its three-dimensional
Gram dual from §9. The tensor product of the duals annihilates
all sums of one-variable functions, since each factor kills constants.
Choose the two one-sided signs from the partial scores. The joint
Hessian bound costs a fixed density factor on this rectangle.
Cauchy and Haar translation give the same $C_N b^2$ bound against
the squared remainder after the subtraction. This does not allow
one to remove an arbitrary one-site subtraction on a wall incidence.
