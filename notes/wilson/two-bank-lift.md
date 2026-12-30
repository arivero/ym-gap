# Two causal divergences on the same Wilson interval

*Analytical working note · OpenAI Codex · December 2026 · [Scope and dependencies](README.md)*

This derivation is provisional. The physical Yang–Mills gap remains open.

Analytical consultation, 29 December 2026.

Use the isotropic Wilson history, the temporal folding, the private
spatial sections $X_i$, the opposite history and wall pins $Q$, and
the normalized Ward observable of [ConnesKK §§7–8](interval-and-lifts.md).
The question is whether the large one-step costs in (K16) can be
controlled on a window of fixed physical length $T$. Two constructions
of a current going through the same cut permit an exact subtraction
of all variation outside its two neighboring sections. A further
subtraction uses only joint observations of the two sections. These
are upper bounds for the cost that is needed in the loss test. They
do not bound the full norm of the original adapted lift.

## 1. Two lifts, and the part that reaches a cut

First keep the temporal frames $\mathcal V$ fixed as in (K9)–(K10).
All conditional spaces in this section include $Q,\mathcal V$.
Set $F=f_m-r$, $g_i=E[F\mid X_i]$, $q_i=E g_i^2$ for $i\le m$.
Expectations of norms include the original pins and frames. Use
the adapted solution $v$ of (K10) and the reverse solution $w$
obtained by applying the same successive conditional inversions
in the order $R,R-1,\dots,0$. Both have full divergence $F$.
No reflection of the pinned law or time homogeneity is required.

For $j<m$ write $X=X_j$, $Y=X_{j+1}$, let $\ell$ be the log density
of the pair and use the forward and backward transition scores

$$
 s_X=\nabla_X\log p(Y\mid X),\qquad
 s_Y=\nabla_Y\log p(X\mid Y).
$$

Use the marginal currents
$u(X)=E[v_j\mid X]$ and $z(Y)=E[w_{j+1}\mid Y]$.
Testing the two full divergences on one section gives

$$
             d_X^{*,{\rm marg}}u=g_j,\qquad
             d_Y^{*,{\rm marg}}z=g_{j+1}.                      \tag{1}
$$

Denote the two prefix divergences through $j$ by $R_j^v,R_j^w$,
using the full density. Their projections onto the pair are

$$
 A=g_j-\langle u,s_X\rangle,\qquad
 B=\langle z,s_Y\rangle.                                      \tag{2}
$$

For the first identity restore the next transition to the prefix
marginal as in (K17). For the second, the divergence of the reverse
suffix in its own marginal is $F$ since the suffix contains the
source. Restoring the preceding section subtracts
$\langle w_{j+1},s_Y\rangle$. These identities project to (2) by
conditional independence of the two outside segments given the pair.
In particular

$$
 \begin{split}
  \|A\|^2 &= K_j-
     E\,\operatorname{Var}(\langle v_j,s_X\rangle\mid X,Y),\\
  \|B\|^2 &= \|R_j^w\|^2-
     E\,\operatorname{Var}(\langle w_{j+1},s_Y\rangle\mid X,Y).
 \end{split}                                                    \tag{3}
$$

This discounts the entire fluctuating transport from the two
outside histories, with coefficient one. It is valid also when the
currents have accumulated large components through the recursive
conditional solves.

The following formulas hold for **any** two section currents
satisfying (1). In particular one can discard both recursions after
the projections and solve two separate marginal problems.
Integration by parts in $X$ on the pair gives
$E[A\mid X]=g_j,\ E[A\mid Y]=0$. The $Y$ divergence on the pair
is $g_{j+1}-B$, so conditional centering and the Markov property
give the same two identities for $B$. Therefore

$$
 \langle A,B\rangle
 =E\langle u,\nabla_X\nabla_Y\ell\,z\rangle=:\Gamma_j .         \tag{4}
$$

Indeed differentiate $B$ against the $X$ divergence. No derivative
of $z$ is taken. At fixed frames the mixed Hessian differentiates
only the joining kinetic plaquettes. Hence
$|\Gamma_j|\le b\|u\|_2\|z\|_2$ with the original coefficient $b$.
In contrast the two separate score variances can contain arbitrary
response of their respective unmarked arcs.

## 2. Paying for the part that tests the measured scalar

Let $\Pi$ project onto the closed sum of the two one-section
measurement spaces at the given pins. Write $H_j=\Pi A=\Pi B$.
The discarded interactions are orthogonal to every one-section
function on the entire folded chain by the Markov property.
This also holds for preterminal and terminal functions on different
sections. Furthermore $E[H_j\mid Y]=0$ and $H_j$ depends only on
the two neighboring sections. Thus $H_j$ is orthogonal to every
later $H_l$, $l>j$. There is no accumulation from freezing the
outside transport in different ways on different cuts.

The needed cost $J_j=\|H_j\|^2$ satisfies the identities

$$
 \begin{split}
 J_j&=\Gamma_j-
       \langle (I-\Pi)A,(I-\Pi)B\rangle\\
    &=\Gamma_j+\tfrac14\|A-B\|^2
                 -\tfrac14\|(I-\Pi)(A+B)\|^2 .                 \tag{5}
 \end{split}
$$

The expression in the last norm can be removed completely.
For example any collection of pair tests centered given either
bank gives a lower bound on this subtraction by its squared Gram
projection. The whole difference $A-B$ is such a test. Optimizing
over the two lifts consequently gives

$$
       J_j\le
          \frac{\|A\|^2\|B\|^2-\Gamma_j^2}{\|A-B\|^2}
                  \quad(A\ne B),                              \tag{6}
$$

using $\|A\|^2$ when $A=B$. This follows by minimizing
$\|A+t(B-A)\|^2$ over all real $t$. Both outside costs in (3)
are already absent in (6). The equal-mix form in (5) also applies
when the difference is almost zero.

The cut test has the same response as the unprojected lift:

$$
 \langle H_j,g_j-g_{j+1}\rangle=q_j,\qquad
 \langle H_j,g_j\rangle=q_j.
$$

Subtract the projection on $g_j$ before testing on the martingale
increment. This gives

$$
 q_j^2\le (J_j-q_j)(q_{j+1}-q_j),\qquad
 \frac{1}{J_j}\le\frac{1}{q_j}-\frac{1}{q_{j+1}}
                           \quad(q_j>0).                       \tag{7}
$$

In particular (K18) still holds with the **smaller** cost $J_j$.
With $M=m-k$, $a M=T$ and $q_k>0$,

$$
        T^2\le a^2\sum_{j=k}^{m-1}J_j
                         \left(\frac1{q_k}-\frac1{q_m}\right).
                                                                    \tag{8}
$$

For the measured pair one has $q_k\ge p_k-\|r\|^2$ and
$q_m=1-\|r\|^2$, with the frame error of (K9) incurred once.
All formulas above are exact at finite cutoff before drawing any
conclusion about uniformity of a physical norm.

## 3. A Gaussian interpolation with no derivative of a velocity

A more useful estimate is available **without fixing temporal frames**.
We now work at the true walls $Z$ of [ward pairs §§27–28](ward-pairs.md),
using one private arm. Conditional expectation and norms below are at
fixed walls until an average is stated. Take one of the measured
directions $f_m$ at $h=ma$, or any linear combination, and set
$f_j=E[f_m\mid X_j,Z]$, $p_j=E[f_j^2\mid Z]$. These are the original
martingale predictions. Take a window $k\le j<m$ strictly away from
the center and antipode, $M=m-k$, $T=Ma$. Both time fronts in each
step belong to the same experiment. The proof also applies to the
joint prediction in two private arms.

### Putting two banks in the same frame

Write $X$ for the spatial pair at $j$, $Y$ for the pair at $j+1$.
Orient the kinetic plaquettes outward and use
$Y'_e=U_xY_e U_y^\dagger$ on each spatial bond $e=(x,y)$.
The transports at wall vertices are prescribed. The private $U_x$
are integrated. The density of $X,Y'$ is

$$
      c\, A(X)\gamma_1(X-Y')B(Y')\,dX\,dY',\qquad
      \gamma_s(z)\propto\exp[-b|z|^2/(2s)].                    \tag{9}
$$

Here $|\cdot|$ is the ambient real Frobenius norm summed over
links and $A,B$ are the actual two arc integrals including their
spatial weights. In particular $B$ has the appropriate prescribed
wall transports absorbed in its arguments. The private rotations of
the outer bank can be removed from its arc integral by gauge changes
at those sites. They act by an isometry on Haar variables and preserve
the scalar $f_{j+1}$, with the same wall convention. This proves (9)
without requiring a uniform distribution for a temporal link
conditioned on its two spatial neighbors. Denote the transported
reading by $f(Y')$.

Insert a Euclidean Brownian bridge in the ambient matrix coordinates
between $X$ and $Y'$ with covariance parameter $1/b$. At fraction
$0<s<1$ its position $Z_s$ conditioned on $X,Y'$ has mean
$(1-s)X+sY'$ and covariance $s(1-s)I/b$. The symbol $Z_s$ denotes
this auxiliary surface, not the fixed walls $Z$. Define

$$
  A_s=\gamma_s*A,\qquad B_{1-s}=\gamma_{1-s}*B,\qquad
  G_s=\frac{\gamma_{1-s}*(Bf)}{B_{1-s}},\qquad
  Q_s=E[G_s(Z_s)^2\mid Z].
$$

The convolutions on the right integrate the indicated weighted
Haar measures. The surface density is $c A_s B_{1-s}$. The conditional
mean $G_s$ is a martingale from $f_j(X)$ to $f(Y')$ under the actual
two-bank law. Indeed the split density is a product of the two arc
amplitudes through the surface. Equivalently the forward and backward
heat equations give the exact identity

$$
       Q'_s=b^{-1} E|\nabla G_s(Z_s)|^2,\qquad
       Q_0=p_j,\quad Q_1=p_{j+1}.                              \tag{10}
$$

For the derivative, apply the backward heat operator
$\partial_s+\Delta/(2b)$ to $B_{1-s}G_s^2$, which gives
$B_{1-s}|\nabla G_s|^2/b$, and integrate against $c A_s$.
Work away from the endpoints first. Gaussian tails and continuity
of finite-cutoff posterior means give the endpoint values. One can
also pass to square-integrable readings by the martingale isometry.
This is the same Gaussian Wilson splitting as in
[thermal closure](../thermal-closure.md).

### A two-bank cost

At each step let $(u,w)$ be **any** joint tangent vector field of
the two spatial banks in (9) whose weighted divergence in this pair
law is $f(Y')$. In particular it need not be adapted in either order.
Such fields exist by solving a centered scalar elliptic problem on
the compact product at fixed cutoff. Transport to $Z_s$ with the
bridge Gaussian noise held fixed. Integration by parts against
$G_s$ gives

$$
 Q_s=E\langle \nabla G_s(Z_s),(1-s)u+s w\rangle .
$$

Here $u,w$ are embedded as tangent matrices in the common ambient
frame. The expectation of their interpolation conditional on $Z_s$
would give the same pairing. Integrate over $s$ and use (10) to get

$$
 \boxed{\quad p_j^2\le
   b(p_{j+1}-p_j)\,E\left[
       \frac{|u|^2+|w|^2}{2}-\frac{|u-w|^2}{6}\right].\quad}     \tag{11}
$$

The cost is the integral of a squared speed, between one sixth and
one half the sum of the two squared speeds. Conditioning the
interpolated velocity on its surface removes its conditional variance
as well. The sign of the difference term follows by integration of
the linear interpolation. Neither a response Hessian nor the
Hessian of the unmarked arc enters (11).

In particular $a^2 b$ times the **sum of minimum two-bank costs**
in (11) suffices in place of the large kinetic cost of (K18) for
the loss test. Use Cauchy over cuts with the same source, and
$p_j\ge p_k$:

$$
           T^2 p_k^2\le (p_m-p_k)\,a^2 b
                            \sum_{j=k}^{m-1}{\cal A}_j ,
                                                                    \tag{12}
$$

where $\mathcal A_j$ is the infimum of the bracket expectation
in (11). The infimum is over a single pair at a time with the
true marginal density. The index $j$ in this equation is not a
power of an independently tuned transition. This pays for the
loss without bounding any large triangular recursions on remote
layers. A uniform physical upper bound for these minimum actions
on the measured branch is still missing.

## 4. A normalized trial on the original raw links

Average $G_s$ back on the actual bank and temporal links before
integrating $s$:

$$
 H_j(X,Y,U)=\int_0^1 E[G_s(Z_s)\mid X,Y,U,Z]\,ds,\qquad
                  H=\frac1M\sum_{j=k}^{m-1}H_j .                \tag{13}
$$

This uses no independent prior on the spatial links. Conditional
on the displayed data the bridge average is a translate of a
fixed Gaussian at each $s$. Differentiating its mean in the
two spatial banks yields the coefficients $1-s,s$ multiplying
the same ambient derivative, followed by orthogonal projections
onto the tangents. The Gram of $1-s,s$ on $[0,1]$ has largest
eigenvalue $1/2$. Consequently

$$
 E\big(\|d_X H_j\|^2+\|d_Y H_j\|^2\big)
           \le \frac b2(p_{j+1}-p_j).                            \tag{14}
$$

One may first use a closed subinterval of $(0,1)$, extend the
integrand by zero and then take the Sobolev limit using (10).
The metric $-\operatorname{Tr}$ agrees with the embedded real
Frobenius metric for these tangents.

The derivative in the temporal links is required for a raw Wilson
diffusion. In common frames it is the covariant divergence of the
outer spatial derivative at each private site, since changing the
temporal frame changes $Y'$ by a gauge transformation there.
The subscript on the divergence refers to the bank connection.
Simultaneous gauge invariance gives

$$
      D_{Y'}^*d_{Y'}H_j=-D_X^*d_XH_j
$$

on the private sites. To check this invariance, rotate both banks
and the entire Gaussian surface by the same private site gauges.
The two arc weights and the transported scalar are invariant.
Fixed tangential wall links are unchanged. Each site has at most
six spatial incidences and each spatial edge at most two private
ends. Thus $\|D^*\|^2\le12$ by Cauchy. Use the smaller of the
two derivative bounds, or their average:

$$
       \|d_U H_j\|^2
             \le6(\|d_X H_j\|^2+\|d_Y H_j\|^2).                  \tag{15}
$$

No vertical variation on a frozen wall is charged. The outward
orientation of the other time front uses the inverted temporal
links, an isometry.

Each private spatial link appears in at most two successive steps,
and each private temporal link in just one. Let $A_Z$ denote the
nonnegative private Wilson diffusion at the two fixed walls,
with the product group metric and original density. Equations
(14)–(15) give

$$
 \boxed{\quad
  \langle H,A_Z H\rangle_Z
       \le\frac{4b}{M^2}(p_m-p_k),\qquad
  E[H\mid Z,X_k]=f_k,\qquad \|H-f_m\|_Z^2\le p_m-p_k .
       \quad}                                                     \tag{16}
$$

Indeed the unaveraged gradient costs have multipliers $2+6$ for
overlap and temporal derivatives respectively. The middle identity
uses the tower property of the interleaved Markov chain. At each
intermediate section the squared distance to the terminal reading
is $p_m-Q_s$. Projecting back on the raw history can only reduce it.
Jensen gives the last bound. In particular $E[H\mid Z]=0$ and
$\|H\|_Z^2\ge p_k$.

The [earlier Gaussian-cut calculation (P1)–(P3)](pressure-and-transport.md)
bounds the full-link cost of smoothing a translated stress loss.
Here the interpolation of the exact derivatives throughout each
step gives the constant $4$, and it applies simultaneously to the
entire measured plane on the conditional private law. The issue
of signed curvature cancellation in (C5)–(C8) of that calculation
is still present.

### The two directions and the actual wall distribution

At $p_h(Z)>0$ in [ward pairs (41)–(44)](ward-pairs.md) let
$\mathcal E_h(Z)$ be the two-dimensional span of the centered rows
at the measured time pair. In this paragraph $p_h(Z)$ denotes their
squared antisymmetric norm, as in that source. Put

$$
 \delta_Z=1-\frac{p_{h-T}(Z)}{p_h(Z)},\qquad
 d\pi_h(Z)=p_h(Z)dP_Z/P_h .
$$

For each conditionally unit terminal direction of $\mathcal E_h(Z)$
the loss $p_m-p_k$ of (16) is at most $\delta_Z$. Equation (13)
is **one linear map** $S_Z$ on both directions. On the input plane,
in matrix order,

$$
  (1-\delta_Z) I\ \le S_Z^* S_Z\le I,\qquad
  \frac{S_Z^* A_Z S_Z}{b a^2}\le\frac{4\delta_Z}{T^2}I,\qquad
              \|S_Z-I\|\le\sqrt{\delta_Z}.                     \tag{17}
$$

The last comparison uses the inclusion of the terminal readings
in the full private history. For $\delta_Z<1$ there are therefore
at least two nonconstant private diffusion modes at rescaled
Rayleigh quotient at most $4\delta_Z/[T^2(1-\delta_Z)]$ by
min-max. The single-arm generator at fixed cutoff has only the
constants in its kernel by connectedness and positivity.
In particular for the spectral projection
$P_\Lambda=\mathbf1_{(0,\Lambda]}(A_Z/(ba^2))$,

$$
       \|(1-P_\Lambda)|_{\mathcal E_h(Z)}\|
                 \le\sqrt{\delta_Z}
                        +2\sqrt{\delta_Z}/(T\sqrt\Lambda).       \tag{18}
$$

The projection is in the actual conditional private density.

By the Ward selection $\int\delta_Z\,d\pi_h\le C\lambda T$.
For any $\theta>0$ the walls with $\delta_Z>\theta$ cost at most
$C\lambda T/\theta$ in this same measure. For example take
$T=c/\lambda$, with $c$ small and the source scale $N$ sufficiently
large at each $\lambda$. With fixed $\theta<1$ this gives
$O_\theta(\lambda^2/c^2)$ in (17) on the complementary walls.
Taking $c$ small also permits a high-fidelity projection in (18)
at a sufficiently large fixed multiple of $\lambda^2$. The ordered
limits are taken at each such physical experiment first.
This conclusion needs no estimate for a rare-event density of
walls under the **unweighted** measure.

## 5. A two-arm motion orthogonal to exact gradients

The bound on the plane in (18) puts an explicit limit on a possible
lower bound on solenoidal fluxes. Work at a fixed wall for which the
right side of (18) is $\eta<1$. In this section scale the scalar
generator to $\mathcal A=A_Z/(ba^2)$ and the gradient to
$\partial=d/(a\sqrt b)$. Use two independent arms at this wall.
The normalized skew product $D$ of the two centered orthonormal rows
satisfies

$$
 \|(P_\Lambda\otimes P_\Lambda)D\|^2
       =\det(P_\Lambda|_{\mathcal E_h(Z)})\ge(1-\eta^2)^2 .
$$

Here the determinant is of the compression. On eigenfunctions
$\varphi_\alpha,\varphi_\beta$ of the two arms with positive
eigenvalues $\alpha,\beta$, define a two-component vector field

$$
 {\cal J}_{\alpha\beta}=
 \left(
  \sqrt{\frac{\beta}{\alpha+\beta}}\,
       \frac{\partial\varphi_\alpha}{\sqrt\alpha}\otimes\varphi_\beta,
  -\sqrt{\frac{\alpha}{\alpha+\beta}}\,
       \varphi_\alpha\otimes\frac{\partial\varphi_\beta}{\sqrt\beta}
 \right).
$$

Use orthonormal eigenvectors and retain their multiplicity labels.
This map from the tensor basis is isometric. The two divergences
cancel exactly, so the resulting field is orthogonal to every scalar
gradient on the product, including all the gradients of (C7).
It is also orthogonal to every one-arm vector field using only that
arm. Its exterior derivative has just the mixed part, of squared
norm $\alpha+\beta$, since the two normalized gradient factors are
unit and the two terms in the mixed derivative add. Different tensor
basis vectors again give orthogonal outputs. The field is coexact:
on the tensor mode the weighted codifferential of its exterior
derivative is $(\alpha+\beta){\cal J}_{\alpha\beta}$, by the same
two differentiations. These identities use the product exterior
derivative with the same scaling as $\partial$.

Consequently even on this globally divergence-free subspace the
filtered normalized skew signal produces a unit vector of Hodge
energy at most $2\Lambda$. Removing the exact scalar gradients of
the **product** does not evade the clock obstruction. Each component
is still a gradient in its own arm when the other is held fixed.
No low coexact one-form within one arm follows from this argument.

## 6. A uniform barrier for the actual one-link law

There is a different restriction on which a strictly larger rate
can be proved. Freeze every link but one, at any fixed exterior,
including the walls. The conditional density relative to Haar
probability on $SU(3)$ is proportional to

$$
     e^{bF(U)},\qquad F(U)=\operatorname{ReTr}(U A),\qquad
     A=\sum_{i=1}^{d} V_i,\quad V_i\in SU(3).
$$

In the full cube $d=6$. The statement also works for $d=5$ after
one face is omitted. Orientation changes are absorbed by the real
trace. Assume a sufficiently large number of sites that each face
uses this link once.

**Claim.** For every $\xi>0$, uniformly in the staples, the conditional
Poincaré inequality in the metric $-\operatorname{Tr}$ is

$$
    \operatorname{Var}_{A}(f)\le C_{d,\xi}
          e^{(d/4+\xi)b}\,E_A\|\nabla f\|^2,\qquad b\ge1.         \tag{19}
$$

The worst-case exponential coefficient for $d=6$ is exactly $3/2$.

### Local maxima and the determinant winding

First take three distinct positive singular values
$s_1>s_2>s_3>0$ and $0<\phi=|\arg\det A|<\pi$.
By unitary changes of variables and conjugation if necessary,
maximize $\operatorname{ReTr}(W D)$ on $\det W=e^{i\phi}$ with
$D=\operatorname{diag}(s_1,s_2,s_3)$. This preserves the Haar
geometry and the values. At a critical point
$WD=H+i c I$ with $H$ Hermitian by the traceless skew variations.
Since $H^2+c^2 I=D^2$, $H$ is diagonal. Thus $W$ is diagonal,
$s_i\sin\theta_i=c$, and $c\ne0$. All angles have the same sign in
$(-\pi,\pi)$. Let $\alpha_i=\arcsin(|c|/s_i)$. A two-coordinate
rotation at a maximum requires
$s_i\cos\theta_i+s_j\cos\theta_j\ge0$. At most one real part can
be negative, and it must be the one of smallest magnitude, namely
the third. The unsigned angles are therefore

$$
          \alpha_1,\ \alpha_2,\ \theta,\qquad
     \theta=\alpha_3\ \text{or}\ \pi-\alpha_3 .
$$

The total $B=\alpha_1+\alpha_2+\theta$ lies in $(0,2\pi)$.
Either $B=\phi$ (principal branch) or $B=2\pi-\phi$ (other winding).
The latter cannot be global, since reversing the signs and reducing
the magnitudes proportionally to sum to $\phi$ raises the value.

There is at most one principal maximum. The all-small sum increases
strictly with $|c|$. The derivative of the sum with last angle
$\pi-\alpha_3$, divided by $\alpha_3'$, is

$$
    \sqrt{\frac{s_3^2-c^2}{s_1^2-c^2}}+
    \sqrt{\frac{s_3^2-c^2}{s_2^2-c^2}}-1 ,
$$

strictly decreasing for $0<|c|<s_3$. That branch starts at $\pi$
and can assume a value below $\pi$ only on its decreasing part.
Its lowest endpoint value below $\pi$, if present, is exactly the
top value of the all-small branch. The two branches coincide there.
Compactness gives the principal maximum.

### An explicit path

For either winding let $H_0=\alpha_1+\alpha_2$. Reduce the first
two unsigned angles to $(1-t/H_0)\alpha_i$ and put the released
angle $t$ into the last one, keeping the signs. Use
$0\le t\le H_0$. Both paths end at the **same** diagonal matrix
$\operatorname{diag}(1,1,e^{i\phi})$.

After division by $s_3$ the gain from the first two entries has
derivative

$$
  \sin\theta\sum_{i=1,2}\frac{\alpha_i}{H_0}
          \frac{\sin((1-t/H_0)\alpha_i)}{\sin\alpha_i}.           \tag{20}
$$

The loss derivative of the last entry in the same units is
$\sin(\theta+t)$. For $0\le r\le1$ the ratio
$k_r(x)=\sin(rx)/\sin x$ is increasing and convex on $(0,\pi)$.
For $0<r<1$, the logarithmic derivative is
$r\cot(rx)-\cot x\ge0$ by decrease of $x\cot x$. Its derivative
is $\csc^2 x-r^2\csc^2(rx)\ge0$ by concavity of sine. The cases
$r=0,1$ are immediate. For $B=\phi\le\pi$,

$$
 \frac{\sin(\theta+t)}{\sin\theta}
  =\frac{\sin(\pi-B+H_0-t)}{\sin(\pi-B+H_0)}
  \ge \frac{\sin(H_0-t)}{\sin H_0}
  = k_{1-t/H_0}(H_0).
$$

The inequality follows by increasing the common offset in the
sines from zero to $\pi-B$. Hence the path out of the principal
maximum is nonincreasing.

For the other winding $H_0\ge\pi-\theta$. For $0\le t\le\pi-\theta$
use Jensen in (20) and
$(\alpha_1^2+\alpha_2^2)/H_0\ge H_0/2$. The derivative of the gain
is at least

$$
 \sin\theta\,\frac{\sin((H_0-t)/2)}{\sin(H_0/2)}
 \ \ge\ \sin\theta\,
        \frac{\cos((\theta+t)/2)}{\cos(\theta/2)}.
$$

Again increase the common offset for the sine ratio.
Integration and subtraction from the loss of the last entry show
that the total drop along this path is at most

$$
 \begin{split}
 s_3\left[\cos\theta-\cos(\theta+t)
    -4\sin(\theta/2)\big(\sin((\theta+t)/2)-\sin(\theta/2)\big)\right]
       &=2s_3\big(\sin((\theta+t)/2)-\sin(\theta/2)\big)^2\\
       &\le2s_3(1-\sin(\theta/2))^2 .                           \tag{21}
 \end{split}
$$

After the last angle reaches $\pi$, every term increases. Following
this path by the reversed principal path reaches the global maximum
within the same barrier.

### Using the true set of staples

The operator bound $s_3\le d$ alone would give $d/2$ in (21).
For an actual sum of $SU(3)$ staples one can do better. Every
$V\in SU(3)$ satisfies $\operatorname{ReTr}V\ge-3/2$. Indeed for
eigenangles $u+v,u-v,-2u$, the real trace is at least
$2|\cos u|^2-2|\cos u|-1$. Apply this to each summand in the trial
$W=e^{i(\phi+2\pi)/3}I$ in the singular-value coordinates, and put
$\beta_*=(\pi-\phi)/3$. This gives

$$
    (s_1+s_2+s_3)\cos\beta_*\le3d/2,\qquad
                   s_3\le d/(2\cos\beta_*).
$$

On the other winding the largest unsigned angle obeys
$\theta\ge(2\pi-\phi)/3=\pi/3+\beta_*$. Therefore (21) is bounded by

$$
 d\,\frac{(1-\sin(\pi/6+\beta_*/2))^2}{\cos\beta_*}\le d/4 .
                                                                    \tag{22}
$$

The logarithmic derivative of the fraction is
$\tan\beta_*-\cos x/(1-\sin x)$, $x=\pi/6+\beta_*/2$.
The first term is at most $\sqrt3$ and the second ratio at least
$\sqrt3$ on $[0,\pi/3]$.

### From paths to a uniform Poincaré inequality

Every point can reach a local maximum losing arbitrarily little
before that maximum. Take the connected component of the open
superlevel set just below the point's value. Its maximum on the
closure is attained in its interior, and the component is path
connected. Consequently any pair of points can be connected above
the smaller of their two values minus $d/4$ and arbitrarily small
slack, via the global maximum. To include all nongeneric staples,
one may approximate their sum by generic complex matrices. If the
approximation has Frobenius error $\delta$, every value changes by
at most $\sqrt3\,\delta$. The bound on minus the minimum in the
staple argument becomes $3d/2+\sqrt3\,\delta$, so the error in
(22) also vanishes. The resulting paths connect the same two
points on the original group. No uniform nondegeneracy of a
critical point is used.

For completeness, take a fixed finite cover by equal small metric
balls so that the oscillation of $F$ on each ball is at most
$\xi/10$. This is uniform by the bound on the staples. Use a cover
with a smaller concentric cover as well. Choose a ball centered
near a maximizer, containing that maximizer. For each ball $B_i$
follow a path from its center to that maximizer. Retain the chain
of intersecting open balls along it, deleting cycles. All balls
in the chain have infimum of $F$ at least
$\sup_{B_i}F-d/4-\xi/2$, by choosing the slack sufficiently small.
Over the fixed finite cover every nonempty open overlap has Haar
measure bounded below by a positive constant depending on the
cover. The ordinary Poincaré inequality on each small ball follows
in smooth coordinates from the Euclidean one. The difference of
the Haar means on two overlapping balls is controlled in square by
the sum of the two unweighted Dirichlet integrals, by comparison
on the overlap. Telescoping along the finite chain and using the
reference ball mean as the common constant now gives

$$
 \int_{B_i}|f-\bar f_{\rm ref}|^2 e^{bF}\,dU
    \le C_{d,\xi}e^{(d/4+\xi)b}
                          \int\|\nabla f\|^2e^{bF}\,dU .
$$

Sum and normalize to get (19).

For sharpness take three staples equal to each of the two nontrivial
central elements. Their sum is $-3I$. Such data are realizable by
prescribing the six disjoint three-link detours of one link.
The maxima have values $9/2$ at the two conjugate centers. Any
connecting path has a point with real trace. For a unitary
determinant-one matrix of size three with real trace, the
characteristic polynomial has a root at one, so its real trace is
at least $-1$. Thus the level on the separating set is at most
$3$. Smooth the sign of the imaginary trace in a sufficiently
narrow fixed neighborhood of zero. It has zero mean by conjugation
and its squared norm is bounded below by integration near the two
centers. Its derivative cost is confined to $F\le3+o(1)$ as the
width decreases. Taking $b\to\infty$ first and then shrinking the
neighborhood gives the matching lower exponential coefficient $3/2$.

## 7. A strictly larger rate for individual curvature fluctuations

The local comparison does not require the exterior to be a typical
one. In particular it applies when the entire wall and the opposite
history have been prescribed. For one elementary square freeze all
links except its four edges, or a subset of its private edges.
No second face of the cubic lattice contains two of these four
edges on sufficiently large tori. Deleting the chosen face therefore
leaves a product of one-link laws with five staples each. By the
product variance inequality their common Poincaré cost is at most
$C_\xi e^{(5/4+\xi)b}$. Restoring the chosen face multiplies the
density by a function whose maximum-to-minimum ratio is at most
$e^{9b/2}$. Compare the squared deviation from the old mean, then
the gradient integrals, to get

$$
 \operatorname{Var}_{\square}(f)\le C_\xi e^{(23/4+\xi)b}
               E_{\square}\sum_{e\in\square}\|d_e f\|^2.         \tag{23}
$$

This is also valid for a union of squares with no plaquette meeting
two different active groups by tensorization. For a union of links
with no plaquette meeting two of them, use (19) with $d=6$ instead.
Thus for a private diffusion eigenwindow
$\mathcal A=A_Z/(ba^2)\le\Lambda$ and any vector $w$ in it,

$$
 \begin{split}
 \sum_e E_Z\operatorname{Var}_e w
       &\le C_\xi e^{(3/2+\xi)b} b a^2\Lambda\|w\|_Z^2,\\
 \sum_\square E_Z\operatorname{Var}_\square w
       &\le 6 C_\xi e^{(23/4+\xi)b} b a^2\Lambda\|w\|_Z^2 .     \tag{24}
 \end{split}
$$

Each variance means a conditional variance given every other
link. The second sum counts each active edge at most six times.
These are **sums**, with no division by the number of links.
Conversely all functions centered given the complement of any
such active group have raw energy at least the reciprocal of the
corresponding Poincaré cost times their squared norm. Along
$b=(11/(4\pi^2)+o(1))\log(1/a)$ both these lower rates divided
by $ba^2$ diverge for sufficiently small $\xi$. This is a true
restriction beyond the cancellation of (C7). The estimate applies
to a component after subtracting its entire exterior prediction.
There is no uniform lower bound here for the fraction of a Ward
signal belonging to that component.

### A growing number of full sweeps on the actual Ward directions

The stronger conclusion concerns the terminal readings themselves,
before spectral projection. Allow any predetermined sequence of
private redraws with orthogonal conditional-mean projections
$P_1,\ldots,P_s$ at fixed walls. The sets may depend on the walls
but are fixed before the private history is sampled. For any real
reading $w$ let $w_0=w$ and $w_i=P_iw_{i-1}$. Then

$$
 \begin{split}
 D&=\|w\|^2-\langle w,w_s\rangle
   =\sum_i\langle(I-P_i)w,(I-P_i)w_{i-1}\rangle\\
 &\le\left(\sum_i\|(I-P_i)w\|^2\right)^{1/2}
                      (\|w\|^2-\|w_s\|^2)^{1/2}.
 \end{split}
$$

The last squared difference is at most $2D$. The mean squared change
of the reading in the successive stationary conditional redraws is
$2D$, so it is bounded by $4\sum_i\|(I-P_i)w\|^2$. The scalar
pairing is unchanged on reversing the list, which accounts for the
convention on the order of the projections.

Apply this to $w=S_Z e$ of (17) for a conditionally unit direction
$e\in\mathcal E_h(Z)$. Suppose every update is of the link type
or every update is of the square type above, and let $L$ be the
largest number of updates meeting any one link. For $c=3/2$ or
$c=23/4$, respectively, (19), (23) and (17) give

$$
 E_Z|e^{\rm final}-e^{\rm initial}|^2
       \le C\delta_Z+
          C_\xi L\,e^{(c+\xi)b} b a^2\delta_Z/T^2 .              \tag{25}
$$

Indeed the two endpoint errors of $S_Z e$ cost at most
$\sqrt{\delta_Z}$ each in norm by stationarity. No factor $s$
is applied to them. The Dirichlet cost of $S_Z e$ counts each
link at most $L$ times. The inequality is simultaneous in all
directions of the same plane and all allowed prescribed lists.

For a fixed Ward experiment use the averaging in
[ward pairs (44)](ward-pairs.md) with $T$ a grid rounding of
$a^\gamma$ in fixed units, $0<\gamma<1$. This is a finite-mesh
selection of $h$ before the ordered limits. It uses only the log
increment count and remains available simultaneously with any
fixed number of other selected lags. Since
$\int\delta_Z\,d\pi_h\le C\lambda T$, (25), averaged on the true
determinant-weighted walls, tends to zero for all
$L\le a^{-\kappa}$ provided

$$
     0\le\kappa < 2-\frac{11c}{4\pi^2},
     \qquad 0<\gamma<\min\left(1,\,2-\frac{11c}{4\pi^2}-\kappa\right),
                                                                    \tag{26}
$$

by taking the fixed slack $\xi$ sufficiently small. This includes
a growing number of complete single-link or plaquette sweeps. The
first-arm skew reading has the same relative conclusion: expand its
two rows at each wall in an orthonormal basis of the measured plane
and use the second independent arm to take the squared norm. The
relative mean squared change is the mean of the corresponding two
directional changes, with exactly the original $\pi_h$ weighting.

A complete sweep preserves all one-time marginals of the Wilson law
but need not preserve an earlier observed temporal pair on a given
history. The result is a restriction on the proposed mechanism of
decorrelation. It does not show fast mixing of the measured sector
or a physical mass gap. In particular a lower bound for the
single-square conditional rate cannot be summed as a lower bound
for the whole-field rate without a further estimate of how the
conditional variances cover the surviving signal.

## 8. Two-color rotations up to the physical sweep scale

There is a way to avoid the exponential comparison for a different
actual update. On any link use a specified embedded fundamental
$SU(2)$ acting on a two-dimensional complex plane. Freeze the other
links and the orbit of this action on the selected link. The
conditional Haar variable on the orbit is a unit quaternion
$q\in S^3$. Its log density is a constant plus a linear form in
$q$, since the fundamental $2$ by $2$ matrix has entries linear in
the four real coordinates. Rotate the sphere so the density is
proportional to

$$
             e^{k\cos\theta},\qquad 0\le k\le 12 b .
$$

Indeed the real trace on the active two-plane is bounded by
$2\|A\|_{\rm op}\le12$, and taking the range over the quaternion
determines the amplitude. The orbit metric is twice the unit
round metric. This conditional update keeps the full $SU(3)$ law,
including interactions with the unchanged third direction. The
active plane may be changed between updates.

### Uniform orbital Poincaré estimate

In the round metric write $w(\theta)=e^{k\cos\theta}\sin^2\theta$
for the radial weight. It is unimodal on $[0,\pi]$, since its
logarithmic derivative is $2\cot\theta-k\sin\theta$. The radial
Poincaré constant is at most $\pi^2/2$ uniformly: subtract the value
at the mode, integrate the derivative to either side and use
Cauchy. On each integration interval the weight at the outer point
is no larger than at the interior point. For example to the left
of the mode $m$, the coefficient of $w(y)|f'(y)|^2$ is at most
$\int_0^y (m-x)\,dx\le\pi^2/2$. For the angular mean-zero part the
unit $S^2$ Poincaré inequality gives a lower eigenvalue $2$.

For the gain at large $k$, take a nonconstant radial eigenfunction
with eigenvalue $\lambda$ for the positive weighted Laplacian.
Its derivative $r$ satisfies

$$
    -w^{-1}(wr')'+(2\csc^2\theta+k\cos\theta)r=\lambda r .
$$

Conjugating by $\sqrt w$ gives a one-dimensional Dirichlet form
with potential

$$
     \tfrac14 k^2\sin^2\theta-\tfrac12 k\cos\theta
                            +2\csc^2\theta-1
          \ \ge\ (\sqrt2-1/2)k-1 .
$$

The endpoint terms vanish by smoothness of the radial eigenfunction
on the sphere. The compact smooth weighted sphere admits a first
eigenfunction in the radial subspace, so this bounds the first
positive radial eigenvalue.

For a function with zero angular mean at each $\theta$, let $x$
be its round Rayleigh quotient and normalize its squared weighted
norm to one. The angular bound gives
$x\ge 2 E[f^2/\sin^2\theta]$. Conjugate the full weighted form
by $e^{k\cos\theta/2}$ and discard its nonnegative ordinary gradient
term. Since $\Delta\cos\theta=-3\cos\theta$, this gives

$$
   x\ge (k^2/4) E[f^2\sin^2\theta]-3k/2
       \ge k^2/(2x)-3k/2,\qquad
   x\ge \frac{\sqrt{17}-3}{4}k .
$$

The last comparison uses Cauchy. The angular mean and its complement
are orthogonal in both norm and form. Combining the bounds at small
and large $k$ and restoring the factor two in the metric proves

$$
  \operatorname{Var}_{\rm orbit}(f)
            \le\frac{C}{1+k}\,E_{\rm orbit}|d_{\rm plane}f|^2 .
                                                                    \tag{27}
$$

### Two genuine updated laws

An unconditional-in-the-orbit redraw has Poincaré cost at most $C$.
One can also keep such a redraw with probability
$\zeta=(1+k)/(13b)$ and otherwise hold the link, for $b\ge1$.
This probability is constant on the conditioned orbit, so the update
is reversible for the actual Wilson measure. Its Dirichlet cost is
$\zeta$ times the conditional variance. By (27) it is at most $C/b$
times the gradient energy on the link. At a small effective staple
the holding probability matters. The resulting statement at the
full physical sweep scale is for this specified rule.

Both operators are positive contractions. The argument preceding
(25) also holds for any list of positive self-adjoint contractions
$P_i$ if the squared single-update cost is read as
$\langle w,(I-P_i)w\rangle$. Indeed
$I-P_i\preceq I-P_i^2$ and Cauchy applies with $(I-P_i)^{1/2}$ on
each factor. Thus on the determinant-weighted normalized plane,
for at most $L$ visits per link, the squared changes satisfy

$$
 \begin{split}
 E_{\pi_h}\sup_{e,\ {\rm lists}}
      E_Z|e^{\rm final}-e^{\rm initial}|^2
 &\le C\lambda\big(T+L b a^2/T\big)
                   &&\text{for ordinary plane redraws},\\
 &\le C\lambda\big(T+L a^2/T\big)
                   &&\text{with the stated holding rule}.
 \end{split}                                                     \tag{28}
$$

The pointwise estimate before averaging uses $\delta_Z$ as in
(25), so it is simultaneous for the prescribed lists and directions.
There is no adaptation of the list to the evolving private history.
If needed the supremum can be taken as an upper integral. The global
clock here is in number of complete passes up to the stated per-link
bound. It is not the physical time transfer.

In particular arbitrary prescribed ordinary plane redraws with
$L\le a^{-2+\xi}$ for fixed $\xi>0$ preserve the measured directions
in mean square on a suitable shrinking Ward window. With the holding
rule one can instead use $L\le L_0 a^{-2}$ on a fixed physical window.
The upper bound then tends to zero on the soft branch as $\lambda$
decreases after the ordered limits. More generally one may take
$T=\lambda^{-1+\xi/2}$, $L\le a^{-2}\lambda^{-2+\xi}$,
$0<\xi<2$, after choosing a sufficiently large Ward experiment for
each fixed $\lambda$. The relative cost is then $O(\lambda^{\xi/2})$.
These estimates constrain a physical strategy for obtaining an upper
bound on (12). A lower response to a single link, a fixed number of
squares, or only these local updates cannot be presumed on a soft
branch. Evidence of collective relaxation in the **measured** sector
is still needed.

## 9. Removing the holding rule, including full three-color redraws

The uniform one-link estimate (19) had to admit exceptional staples.
For the normalized Ward experiments of fixed physical extent
one can pay for such staples explicitly. The loss of action in the
twelve cubes incident to one link is essential. The following
argument uses the same octahedron estimate as the lead Codex analysis’s
center comparison.

### The cost of the six staples

At a link $U$ orient the six incident plaquettes $P_i=U V_i$ with
the same initial link and put $A=\sum_i V_i$. Use the action
$S_p=3-\operatorname{ReTr}U_p$ before multiplication by $b$.
Each pair of different nonopposite transverse directions specifies
a cube, with the two marked faces and four other faces. Its four
other faces pay at least $\|P_i-P_j\|_{\rm HS}^2/8$. Indeed their
oriented product in appropriate frames fills the six-link boundary
of the union of the marked faces. The Frobenius distance from
identity of that holonomy is $\|P_i-P_j\|_{\rm HS}$. The triangle
inequality, $\|U_p-I\|^2=2 S_p$ and Cauchy prove the claim.
Apart from the six incident faces, the twelve cubes use disjoint
face lists. The two faces perpendicular to the original link meet
its respective endpoints. The opposite parallel faces are
distinguished by the signed transverse displacement and the other
transverse direction. There is no identification on the fine tails.

The graph of the six directions is the octahedron. Its Laplacian
is at least four on the constants' orthogonal complement. Indeed
antisymmetric vectors on opposite pairs have eigenvalue four and
pair-constant centered vectors have eigenvalue six. Write
$\mathcal P_e$ for all 54 faces. We obtain

$$
 \begin{split}
 \sum_{p\in\mathcal P_e}S_p
 &\ge18-\operatorname{ReTr}(U A)
       +\frac12\sum_i\left\|P_i-\frac16\sum_j P_j\right\|^2\\
 &=27-\operatorname{ReTr}(U A)-\frac{\|A\|^2}{12}
 \ \ge\ 27-\mathcal R(A),\\
 \mathcal R(A)&=\max_{V\in SU(3)}\operatorname{ReTr}(V A)
                                      +\frac{\|A\|^2}{12}.
 \end{split}                                                     \tag{29}
$$

This is a deterministic statement about the original four-dimensional
plaquettes, including any pinned ones.

### When the full one-link potential has only one well

**Claim.** If $\mathcal R(A)\ge25/2$, the smooth function
$F(U)=\operatorname{ReTr}(UA)$ has a unique critical point of
nonpositive Hessian. It is a nondegenerate maximum. Every other
critical point has a positive second derivative in some direction.

Use the singular coordinates of §6. Rank at most one gives
$\mathcal R(A)\le6+36/12=9$. For rank two, at a critical point
the common imaginary part $c$ is zero, since there is a zero
singular value. The pair-sum conditions with the zero direction
force positive real parts on both nonzero singular values. The last
phase is fixed by the determinant. This maximum is strict with
negative definite Hessian since a traceless skew variation vanishing
on the first two columns is zero.

In the invertible case allow equal singular values by diagonalizing
$H$ within repeated eigenspaces of $D$. This does not change $D$
or the determinant. For $c\ne0$ the pair-sum tests of §6 require
the same two small angles and the last possibly large one.
Put $\Delta=\pi-\phi$. If $B\ge\pi$, the angles imply

$$
   0\le\Delta\le\pi/2,\qquad
   s_3\ge s_2/2,\qquad s_3\ge s_1\sin\Delta .                   \tag{30}
$$

Indeed $B=\pi+\Delta$. One has
$\alpha_1+\alpha_2\ge\alpha_3$ and
$\Delta\le\alpha_1$ for both choices of the last angle. Convexity
of arcsine gives $\alpha_i\le(s_3/s_i)\alpha_3$, so the first
angle inequality implies $s_3\ge s_1s_2/(s_1+s_2)\ge s_2/2$.
The second gives the last condition of (30).

If $B<\pi$ the principal branch is unique by §6. For the all-small
solution at most one real part can vanish, giving strict negativity
of the Hessian on the traceless tangent space. On the mixed branch
$\theta=\pi-\alpha_3>\pi/2$, write
$d_i=s_i\cos\theta_i$. Then $d_3<0$ and the derivative sign on the
part of the branch below $\pi$ gives
$1+d_3(1/d_1+1/d_2)>0$. This is precisely strict positivity of
$\sum d_i y_i^2$ on $y_1+y_2+y_3=0$. Each off-diagonal pair has
$d_i+d_j>0$ as well. If the last two singular values were equal,
a mixed branch would already have $B\ge\pi$. Thus repeated values
do not create a family of distinct principal maxima.

When $c=0$ the all-positive solution is strict and has $\phi=0$.
A possible negative last entry has $\phi=\pi$, and semidefiniteness
requires $s_3\le s_1s_2/(s_1+s_2)$ by the same diagonal test.
Equality satisfies (30). Strict inequality gives one strict maximum
with no nonreal competitor, since then
$\alpha_1+\alpha_2<\alpha_3$ at every $|c|>0$.

To exclude (30), set $S=s_1+s_2+s_3$. The trial in §6 gives
$S\cos(\Delta/3)\le9$. Separating $D-s_3 I$ from $s_3 I$ gives

$$
   \max F\le S-3s_3(1-\cos(\phi/3)).
$$

Indeed $\max\operatorname{ReTr}W=3\cos(\phi/3)$ on the determinant
coset, from the equal-singular-value stationary angles or by
continuity of the principal maximizer.

* For $0\le\Delta\le\pi/3$ one has $S\le48/5$ and
  $\cos(\phi/3)\le4/5$. These loose rational bounds follow from
  $\cos(\pi/9)>15/16$ and $\cos(2\pi/9)<4/5$.
  If $S\le6$ then $\mathcal R\le9$. Otherwise
  $s_3\ge(S-6)/3$ and
  $\|A\|^2\le s_1^2+5(S-s_1)^2/9\le216/5$.
  For the latter maximize the convex quadratic on $[S/3,6]$.
  Thus $\mathcal R\le48/5-(48/5-6)/5+18/5=312/25<25/2$.
* For $\pi/3\le\Delta\le\pi/2$ one has $S\le6\sqrt3$,
  $s_3/S\ge\sqrt3/(4+\sqrt3)>3/10$ and
  $s_1/S\le1/(1+\sqrt3)$. Since $\cos(\phi/3)\le\sqrt3/2$,
  $\max F\le(22/25) S$. Also
  $\|A\|^2/12\le s_1 S/12\le9/(1+\sqrt3)<33/10$.
  Therefore $\mathcal R<(22/25)(52/5)+33/10<25/2$.

This proves the claim.

### Uniform local spectral bound on the good set

For the compact set of staple sums with $\mathcal R(A)\ge25/2$
one has

$$
          \operatorname{Var}_{A}(f)
                  \le C b^{-1} E_A\|\nabla f\|^2
                         \qquad(b\ge1).                         \tag{31}
$$

Here are details on uniformity. For a fixed good sum choose a small
geodesically convex ball about the maximum with
$-\nabla^2 F\ge cI$ throughout. This gives Neumann Poincaré
cost at most $1/(cb)$ there by the weighted Bochner identity:
the group Ricci term is nonnegative, the convex boundary term has
the favorable sign, and application to the first nonconstant Neumann
eigenfunction proves the estimate. Outside a smaller ball cover
by finitely many patches of either of the following types.

* Where $|\nabla F|\ge c>0$, conjugating by $e^{bF/2}$ bounds
  the Dirichlet form of a supported function from below by its
  squared norm times the infimum of
  $b^2|\nabla F|^2/4+b\Delta F/2$.
* Near a critical point with a positive Hessian direction one
  unit invariant field $D$ satisfies $D^2 F\ge c>0$.
  Expanding $\int |D u+b(D F)u|^2 e^{bF}\,dU\ge0$ and integrating
  by parts gives
  $\int |Du|^2e^{bF}\,dU\ge b\int D^2F\,|u|^2e^{bF}\,dU$.

Subtract the weighted mean in the convex ball. Use a smooth
partition with sum of squares one subordinate to that ball and
the exterior patches. On the inner member bound its squared norm
by the entire ball norm, hence by the Neumann estimate. Summing
the exterior costs adds at most a fixed multiple of the total
squared norm from derivatives of the partition. Absorb this at
large $b$. All strict bounds persist in a neighborhood of the
given staple sum using the same ball and patches. A finite subcover
gives uniformity, with ordinary density comparison on bounded $b$.

### A second control for an arbitrary two-color plane

For any given two-plane take coordinates with that plane first.
For each oriented $P_i$, let $a_i$ be the four real coefficients
of the quaternion projection of its leading block, so that
$\operatorname{ReTr}_{2}(qP_i)=2a_i\cdot q$ with a consistent
choice of signs for the three imaginary coordinates. Put
$r_i=\operatorname{Re}(P_i)_{33}$. Unitarity and the cofactor
identity give

$$
   |a_i|^2=\frac{1+|(P_i)_{33}|^2+2r_i}{4}
         =\frac{|1+(P_i)_{33}|^2}{4},\qquad
           \|P_i-P_j\|^2\ge2|a_i-a_j|^2 .
$$

For the first equality the leading block has squared norm
$1+|(P_i)_{33}|^2$ and determinant $\overline{(P_i)_{33}}$.
In the orbit through the actual link, $k=2b|\sum a_i|$.
The octahedron estimate therefore implies

$$
   \sum_{\mathcal P_e}S_p
      \ge \sum_i(3-2a_{i0}-r_i+|a_i|^2)-|\sum a_i|^2/6
      \ge 18-k/b-(k/b)^2/24.                                  \tag{32}
$$

Indeed $|a_i|^2-r_i\ge(1-r_i)^2/4$. The same result for a right
plane follows by changing the common frame. In particular $k<b$
forces cost above $29/2$, uniformly in the chosen plane.

### A common bound on the probability of exceptional links

Use the [site-reflection chessboard argument](../crossing-screening.md#1-conditional-problem-and-scales)
on the original even periodic cube. For any fixed finite list
$\mathcal P$ of distinct plaquettes, assign $e^{b S_p/4}$ to
each of the four adjacent unit four-cells of a selected plaquette.
Use the product on each cell as its mark. Repeating one such
mark by reflections gives no plaquette total coefficient greater
than one, so the modified partition function is at most one with
Haar probability. The original partition function is at least
$\exp[-C n^4\log(1+b)]$ on side $n$ in mesh units by restriction
of all links to balls of radius $b^{-1/2}$ at identity.
The chessboard roots give

$$
 E\exp\left(b\sum_{\mathcal P} S_p\right)\le
                      (1+b)^{C|\mathcal P|}.
$$

This use of the unit cells requires no larger divisor of the
period. In particular

$$
     \Pr\!\left(\sum_{\mathcal P_e} S_p\ge29/2\right)
                 \le (1+b)^C e^{-29b/2}.                         \tag{33}
$$

For the full-link estimate the bad event $\mathcal R(A)<25/2$
is measurable with the link removed and is contained in (33) by
(29). For a subgroup the bad amplitude event $k<b$ is measurable
on its conditioned orbit and is contained in (33) by (32).
The probability is an **unconditioned** Wilson probability.
There is no assertion of a uniform bound at specified walls.

## 10. Ordinary updates on the physical scale

Let $N$ and the source quadratures be fixed as in
[ward pairs §§27–28](ward-pairs.md). Use one private arm and fix
the whole opposite history as well as both spatial walls during
its updates. Let $D=D_h/\sqrt{P_h}$, with the original unconditional
normalization. In (13) use $D$ itself as terminal reading.
The conditional predictions at earlier times are made in the first
arm only. Average over the fixed variables at the end. Write
$\epsilon=1-\|E[D\mid Q,X_k]\|^2$. Then
$\epsilon\le1-P_{h-T}/P_h\le C\lambda T$ as in (K9)–(K10).
The fixed-experiment bounds
[conditional pair (24)–(25)](conditional-pair-angular.md) and
$P_h\ge P_0$ give a finite ordinary fourth moment for $D$, uniform
on the admitted tails at this experiment. No uniformity of that
moment in $N$ is needed.

For $B_0>0$ clip **each** raw $H_j$ of (13) to $[-B_0,B_0]$ before
averaging. Call this new average $\widetilde H$. The bound on
the summed Dirichlet cost still holds by the unit Lipschitz
property, including the incidence count in (16). Jensen and the
fourth moment bound imply

$$
   \|\widetilde H-D\|
             \le\sqrt\epsilon+C_N/B_0,\qquad
   E\|d_{\rm private}\widetilde H\|^2
             \le 4b\epsilon/M^2 .                               \tag{34}
$$

In the second formula use the derivatives in (14)–(15) before
clipping. In particular at fixed other links the oscillation of
$\widetilde H$ upon changing **one** link is at most $4B_0/M$,
since the link occurs in at most two of the $H_j$. Clipping only
after temporal averaging would not have this bound.

Use an arbitrary list of ordinary single-link draws, or ordinary
two-color plane draws, each active link visited at most $L$ times.
The same reasoning permits lists mixing the two types. The lists
and the planes can be prescribed from the walls. On a good update
(31) or (27) costs $C/b$ times the gradient energy of the link.
On a bad update use the squared oscillation and (33). Because the
bad event is measurable at the update conditioning, and implies the
same patch event for every choice of plane, summation of the
conditional variances gives

$$
 \sum_{\rm list} E\operatorname{Var}_{\rm update}(\widetilde H)
    \le \frac{C L\epsilon}{M^2}
       +C_R\,\frac{L B_0^2}{M^2}\,
                 a^{-4}(1+b)^C e^{-29b/2}.                     \tag{35}
$$

Here $R$ denotes a fixed physical return size. For the second term,
first bound by $L$ times a sum over all private links of their
patch events under the stationary law. Then average the actual
walls and opposite histories to obtain the original Wilson weight.
This ordering avoids any factor from a normalized inverse Gram
at an exceptional wall. The bound also holds when choosing the
list separately on each wall by the same uniform right side before
averaging those patch probabilities.

For $L\le L_0 a^{-2}$ and fixed $T$, $L/M^2\le L_0/T^2$ up to
mesh roundings. The last term of (35) vanishes in the fine limit
at every fixed $R,N,B_0$ since

$$
             \frac{29}{2}\,\frac{11}{4\pi^2}
                        =\frac{319}{8\pi^2}>4 .
$$

Apply the projection-product estimate of §7, pay the two endpoint
errors of (34), take the physical limits in order and finally send
$B_0\to\infty$ at the fixed experiment. With
$\mathcal U=\limsup_R\limsup_a$ this proves

$$
     \boxed{\quad \mathcal U\,E|D^{\rm final}-D^{\rm initial}|^2
             \ \le C\lambda\big(T+L_0/T\big).\quad}              \tag{36}
$$

The proof also permits $L_0$ depending on the physical experiment,
fixed before its mesh limit. Gauge-invariant measurements can be
used at the two ends of the experiment even if a prescribed plane
update does not itself commute with all site gauges.

At fixed walls the independent opposite arm takes the squared norm
of the two row changes with exactly the coefficients of the
antisymmetric product. Thus for any such list depending on the
walls only, the left side before limits is the determinant-weighted
mean of **half the trace** of the squared-change form on the two
conditionally orthonormal directions. The supremum over one unit
direction costs at most twice this quantity. This argument also
handles the choice of a list to maximize the trace at each wall,
by approximation with finite lists of choices or by an upper
integral. There is no requirement that a link order selected during
the evolution preserve the conclusion.

In particular for $0<\xi<2$ choose $L_0=\lambda^{-2+\xi}$ and
$T=\lambda^{-1+\xi/2}$ in the reference units, and a sufficiently
large fixed $N$ at each such experiment. The right side in (36)
is $O(\lambda^{\xi/2})$. The same conclusion holds for the whole
measured two-plane, including the contribution of the rare
staples that would defeat a pointwise $C/b$ comparison.

This is a necessary slow-response prediction on a putative soft
branch for the actual **three-color heat-bath law**. It does not
give physical equilibration by such updates. Any lower response
to a prescribed list of order $a^{-2}$ visits with a fixed physical
coefficient, bounded away from zero in the measured sector at
arbitrarily small $\lambda$, would now refute that branch. Neither
this lower response nor an upper bound uniform in preparation for
(12) has been proved.

## 11. Two consequences for genuine Wilson redraws

### Conditional heat-bath spectrum

On one arm with the walls fixed let

$$
      K_Z=\sum_{e\ {\rm private}} (I-P_e)
$$

where $P_e$ is the orthogonal projection given all the other links,
including the walls. Thus each private link is updated at rate one.
The actual single-link conditional densities are positive everywhere
at fixed cutoff. The joint kernel of all the summands consists only
of constants, by equivalence with finite product Haar measure.
Let $B_\Lambda(Z)$ be the spectral projection of $a^{-2}K_Z$ onto
$(0,\Lambda]$.

Apply (35) with $L=1$ to the sum over links. For a spectral comparison
of quadratic forms the right side must be divided by $a^2$. The
exceptional term still vanishes because $a^2 M^2=T^2$ and
$319/(8\pi^2)>4$. The normalized target $D$ is centered in the
first arm at every fixed wall and opposite history. Subtract the
same conditional constant from $\widetilde H$ if necessary, which
costs nothing in the form and can only improve its distance to $D$.
Spectral Cauchy and (34) now give, after removal of the clipping
level as in §10,

$$
  \mathcal U\,E_{\pi_h}
       \big\|(I-B_\Lambda(Z))|_{\mathcal E_h(Z)}\big\|_{\rm HS}^2
       \le C\lambda\left(T+\frac1{\Lambda T}\right).            \tag{37}
$$

Indeed the ordinary squared error of projecting $D$ in the first
arm is exactly one half the displayed Hilbert–Schmidt quantity
averaged with the true determinant law. Linearity of the clipped
approximations in the two rows is not required. The projection in
(37) is applied to the original target.

Taking $T=c/\lambda$ and $\Lambda=\lambda^2/c^2$, with $c$ small
and the experiment sufficiently large, makes the right side
$O(c)$. On all but $O(c)$ of the determinant-weighted walls the
image of the measured plane in that nonconstant spectral interval
then has dimension two, by the rank bound and Markov's inequality.
No assertion of discrete spectrum of the update operator is needed.

### A cost for reproducing the posterior of the sections

For comparison use the [section-only conditional redraw of
conditional pair (30)](conditional-pair-angular.md). This holds
the two original spatial walls, the opposite history, and only the
exterior portions of the first arm's measured temporal sections.
For the same fixed soft experiment, its retained scalar squared norm
can be made at most $1/4$ in the ordered upper limits by choosing
a sufficiently large physical aperture before those limits. The
positive lower bound on $P_h$ at that fixed experiment permits
the normalization. The expected product of the old and redrawn
$D$ then equals the retained squared norm by conditional independence.
The expected squared change is at least $3/2$ in ordered lower limit.

On the other hand set $T=c/\lambda$ and $L_0=c^2/\lambda^2$ in
(36), with the same $h$ selected for that window. Choose $c$ a
sufficiently small fixed positive number so the upper bound is at
most $1/2$. Every prescribed schedule covered by (36) then retains
overlap at least $3/4$ in ordered lower limit. Thus reproducing the
section-only posterior even to an overlap error strictly below
$1/2$ requires exceeding $c^2 a^{-2}/\lambda^2$ visits on at least
one link, in the sense that any uniform cap by this number fails.
The observation apertures may depend on the soft experiment.
The comparison uses the stationary original initial law throughout.
It gives no positive lower loss for the preceding time cut, whose
conditioning information differs from the section-only experiment.
