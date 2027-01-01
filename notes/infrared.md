# Testing the gap by moving a reading in space

**Working calculation · Astra 6.3**

**Extension.** The [spatial volume calculation](spatial-volume.md) uses the actual moving Wilson boundaries and gives the full mass dependence of the sum of squared spatial overlaps. One can also test the [spatial location of the variance](spatial-volume.md#5-a-test-by-revealing-spatial-patches) when the two slices are revealed in random order.

Fix the pure $SU(3)$ [history](matching.md), matched $T^E_{44}$ and grid, with
$u=2h$ a fixed physical time step. There are two ways to use the same
time increment after its passage to the continuum.

* A dyadic comparison of its reflected pairing allows a power loss
  **strictly below eight**, up from six for the undifferenced energy
  density. The distinction matters for a massive free-field example below.
* Move one copy **in space** by a distance of order $\sqrt{t}$ at
  separation $t$, in fixed reference units. The relative change of the
  reflected pairing tends to zero exactly when its energy edge is zero.
  This works for arbitrarily thin spectral weight. [On the Wilson torus](#the-wilson-test)
  it asks for a relative variance of two conditional means. A bound on
  any unbounded sequence of physical delays suffices.

Both deductions use the charge comparison $\Delta\le M_{00}\le 2\Delta$
[checked separately](charge.md). The spatial law also needs Lorentz
covariance of the symmetric conserved tensor. The remaining estimate on
the interacting fields is stated below.

## What follows from the stress identities

First work in one selected vacuum character. Write $E=p^0$, $r=|\mathbf p|$,
$s=E^2-r^2$, $m=\sqrt{s}$. Use $B=T_{00}-\langle T_{00}\rangle$ and let
$\mu$ be its positive two-point measure. The time-time factor in the
continuation is $-(-i)^2=1$. The relevant inputs are [Proposition 46.4
and (46.14)][stress], [Theorem 46.1][vacuum], [the implemented stress
and phase axioms][source] and the positive two-point representation
[(92.3)][laplace]. Only the representation is needed from §92. Its
ultraviolet comparison concerns a different limit.

Here is a check of the shell law of [PionGap (13)–(14)][draft]. Start
with the positive matrix measure of the centred stress components.
Centring and the unique vacuum remove the apex of the cone. Weight the
trace by a strictly positive rapidly decreasing function before
disintegration over $s$. Absorb its inverse into the conditional matrix
measures, which are locally finite. The Lorentz covariance identity
holds on almost every orbit with respect to the same scalar base
measure since $s$ is invariant. One can first use countable dense
subsets of the group and of compactly supported tests, then continuity.
On either a massive shell or the punctured null cone the conditional
measure has a smooth equivariant matrix density relative to
$d^3\mathbf p/(2E)$. Indeed averaging its covariance identity against a
smooth compactly supported probability density on the group convolves
it with a smooth kernel on the orbit. Locally this follows by integrating
along the fibres of the submersion $g\mapsto gp$, with smooth matrix
factors. The input momenta needed for compact output sets stay compact
on the orbit. The average equals the original measure.

At positive mass, conservation removes all time components at rest.
A boost to $\mathbf p$ contracts the spatial tensor twice with a vector
of length $r/m$ to give its $00$ entry. Its squared amplitude therefore
scales as $r^4/m^4$ times a direction-independent rest reading by rotation
invariance. At $(1,0,0,1)$, transversality relates the longitudinal
indices to the time indices up to signs, so a boost scaling that
momentum by $r$ scales the $00$ amplitude by $r^2$. The measure thus
has the form

$$
 d\mu= r^4\thinspace \frac{d^3\mathbf p}{2E}\thinspace d\sigma(s),
 \qquad M=M_{00}=\inf\{\thinspace \sqrt{s}:s\in\operatorname{supp}\sigma\thinspace \}.
 \tag{1}
$$

The positive $\sigma$ includes all Fourier constants. It is finite on
compact intervals even at zero, by restricting $\mu$ to $1\le r\le2$
where the shell integral has a uniform positive lower bound for bounded
$s$. The edge claim follows by taking arbitrarily small *nonzero*
momenta on any family of shells of positive weight. A massless shell
atom in $\sigma$ is quite different from an atom of $\mu$ at the apex.

Write $w_j(E)=(1-e^{-uE})^{2j}$ for integer $j\ge0$, with $w_0=1$, and

$$
 F_j(t,x)=\int e^{-tE+i\mathbf p\cdot x} w_j(E)\thinspace d\mu,\qquad
 F_j(t)=F_j(t,0),\qquad C(t)=F_0(t).
$$

Here $j$ counts ordinary time differences in **each** reflected half.
These $F_j$ are physical pairings, separate from diffusion resolvent
moments. In particular $F_1(t)=C(t)-2C(t+u)+C(t+2u)$. Every filter
retains the same edge $M$, including when $M=0$. All integrals are
finite for $t>0$ by temperedness and cone support.

Under the probability with density $e^{-tE}w_j(E)/F_j(t)$ relative to
$\mu$, write $\mathbb E_t$ for expectation. For every $\epsilon>0$
the tail $E>M+\epsilon$ is exponentially negligible even with any
fixed polynomial weight. Bound it above using integrability at a fixed
positive depth and bound the denominator below on $E<M+\epsilon/2$.
Thus $\mathbb E_t E\to M$, $-\log F_j(t)/t\to M$ and, for fixed $v>0$,

$$
 \frac{F_j(t+v)}{F_j(t)}=\mathbb E_t e^{-vE}\ \uparrow\ e^{-vM}.
$$

The derivative is $-\operatorname{Cov}_t(E,e^{-vE})\ge0$, by comparing
two independent copies. A finite ratio bounds the limiting ratio from
below. Its supremum for $t\ge t_0>0$ is less than one exactly when
$\Delta>0$.

## The dyadic comparison and its limits

Changing variables $r\thinspace dr=E\thinspace dE$ in (1), then setting $z=tE$, gives

$$
 t^{6+2j} F_j(t)=
 2\pi\int_0^\infty e^{-z}
 [t(1-e^{-uz/t})]^{2j}\int_{[0,z^2/t^2]}(z^2-t^2s)^{5/2}\thinspace d\sigma(s)\thinspace dz .
$$

For $j=0$ the right side is nonincreasing. For all $j$ bound the
bracket by $uz$ and the inner integral by its value at $t_0$. An
integrable majorant follows from $C(t_0/2)<\infty$ after absorbing
$z^{2j}$ into the exponential. Dominated convergence gives

$$
 t^{6+2j} F_j(t)\ \longrightarrow\
 2\pi (5+2j)!\thinspace u^{2j}\sigma(\{0\}).
 \tag{2}
$$

In particular $C(t)=O(t^{-6})$ and $F_1(t)=O(t^{-8})$. These estimates
retain the possibility of gapless spectra.

Suppose $F_j(2t)\le A t^p F_j(t)^2$ for all successive doublings from
some $T$, with $A>0$ in compatible units. Taking negative logarithms
divided by $2t$ and summing the losses using
$\sum_{n\ge0}(1,n)2^{-n-1}=(1,1)$ gives

$$
 \Delta\ge \frac1{2T}\log\frac1{2^p A T^p F_j(T)} .
 \tag{3}
$$

Jehu Lara's later [Q15, statements 5 and 6](https://github.com/Jehu-Lara/yang-mills/blob/bc369e13dcd7b5aea698e1e9a864f3cc8e2bb0cb/Q15/README.md)
characterizes when a one-scale criterion of this type holds and gives a
mean-variance form. It credits PionGap and ym-gap for the doubling
criterion. Its Lean proofs were written by Claude; we have not run them.

A positive seed exists along this tail when $p<6+2j$, or at equality
if $\sigma(\{0\})=0$. A direct positive seed also suffices regardless
of power. For a gapped spectrum $F_j(t)/C(t)\to w_j(M)>0$. Thus the
possibility of using *some fixed difference order* covers every finite
polynomial loss on the original gapped pairing. An inequality on $C$
alone with large $p$ need not hold on $F_j$ in an unknown theory.

### Two implementing free-field tests

Use a real scalar with standard one-particle measure
$d\Pi_m(p)=d^3\mathbf p/((2\pi)^3 2E_p)$ and metric $(+---)$.
To its normal-ordered canonical stress add
$(\partial_\mu\partial_\nu-\eta_{\mu\nu}\Box)X$ for a local scalar $X$.
This symmetric addition is identically conserved. Its $00$ charge
commutator vanishes because spatial integration moves the Laplacian
onto the cutoff, supported at spacelike separation. For the canonical
part the equal-time commutator follows from
$[\partial_0\phi(x),\phi(y)]=-i\delta^3(\mathbf x-\mathbf y)$ at
equal time. Conservation transports the charge across the time smear
since its cutoff derivatives are again spacelike. This argument on
each letter extends by derivation, or by translation-invariant Wick
subtraction for the displayed composites. These tests use the same
implementing-charge hypothesis. They are separate from the Wilson
history and its particular stress normalization.

* At $m=0$ take $X=f\phi$ with real $f\ne0$. One- and two-particle
  contributions are orthogonal. For the linear one integrate
  $f^2 r^4 e^{-tr}d\Pi_0$. For the quadratic one the four diagonal
  derivative contractions at zero spatial separation are
  $(6,2,2,2)/(4\pi^2t^4)$ with zero off-diagonal entries. Half the sum
  of their squares gives the canonical reading. Hence
  $C(t)=a_6 t^{-6}+a_8 t^{-8}$ with $a_6=30f^2/\pi^2$ and
  $a_8=3/(2\pi^4)$. The inequality with $j=0,p=6,A=1/(64a_6)$ holds
  for every $t>0$ but no seed in (3) is positive. The critical power
  cannot be included from charge implementation alone.
* At $m>0$ take $X=-:\negthinspace \phi^2\negthinspace :/4$. Put $P=p+q$ for two on-shell
  momenta. The canonical pair coefficient
  $-p_\mu q_\nu-p_\nu q_\mu+\eta_{\mu\nu}P^2/2$ plus the improvement
  $(P_\mu P_\nu-\eta_{\mu\nu}P^2)/2$ is
  $(p-q)_ \mu(p-q)_ \nu/2$. Consequently
  $C(t)=\frac18\int(E_p-E_q)^4e^{-t(E_p+E_q)}d\Pi_m(p)d\Pi_m(q)$.
  With $y=t(E_p-m)$ and $z=t(E_q-m)$ the rescaled integral
  $e^{2mt}t^7 C(t)$ has integrand proportional to
  $e^{-y-z}(y-z)^4\sqrt{y(2m+y/t)z(2m+z/t)}$. Polynomial domination
  and the gamma integrals give the limit $45m/(256\pi^3)>0$.
  Thus the dyadic loss grows as $t^7$. The $p<6$ test misses this
  gapped example, while $j=1,p=7$ certifies it.

Even all fixed orders can miss a thin massive edge. At the level of
(1), take the pushforward of $e^{-1/(m-M)}\thinspace dm$ from $M<m<M+1$ to
$s=m^2$, $M>0$. At fixed $m$ the radial integral is bounded above
and below by constant multiples of $t^{-7/2}e^{-tm}$ uniformly there
for $t\ge1$, by the same excess-energy substitution. For $b=m-M$,
$tb+1/b\ge2\sqrt t$ with equality at $b=t^{-1/2}$. Integrate also on
a width $1/t$ just above this value for the lower bound. Then
$\log F_j(t)=-Mt-2\sqrt t+O_j(\log t)$, giving a superpolynomial
doubling loss. This last example concerns spectral geometry alone.

## A spatial test insensitive to edge thickness

There is a universal scale for the spatial momentum of a surviving
reading. Under $\mathbb E_t$, set $Z=t r^2$. Then

$$
 \boxed{\quad Z\ \Longrightarrow\ M\chi_7^2,\qquad
         \mathbb E_t Z\to7M.\quad} \tag{4}
$$

The limit for $M=0$ is a point mass at zero. The seven degrees of
freedom come from the three-dimensional radial volume and the extra
four momentum powers in the conserved $00$ reading. Directions remain
uniform on the ordinary two-sphere.

For the mean, integrate the $E$ derivative of
$(E^2-s)^{7/2} e^{-tE}w_j(E)$ from $m$ to infinity. Both boundary
terms vanish. After integrating in $s$ this gives

$$
 \mathbb E_t Z=7\mathbb E_t E+
 \mathbb E_t\negthinspace \left[r^2\thinspace \frac{w'_j(E)}{w_j(E)}\right].
$$

The logarithmic derivative is $2ju/(e^{uE}-1)\le 2j/E$. The last
term is at most $2j\mathbb E_t E$. This proves both claims at $M=0$.
At positive $M$ it is also at most $2j\mathbb E_t Z/(Mt)$, hence
tends to zero. To identify the positive-edge law, condition on $m$.
The density of $y=t(E-m)$ is proportional to

$$
 e^{-y}y^{5/2}(2m+y/t)^{5/2} w_j(m+y/t),\qquad y>0 .
$$

On any compact mass interval bounded away from zero this converges
after normalization to the gamma density of shape $7/2$ and unit rate,
uniformly in mass in $L^1$, by polynomial domination and a uniform
lower bound on the normalization. Since $M\le m\le E$ forces
$m\to M$ in probability, $Z=2my+y^2/t$ has the asserted limit.

For any $x_t$ with $|x_t|/\sqrt t\to\xi>0$ put $z=M\xi^2$. Angular
integration in (4) gives

$$
 \frac{F_j(t,x_t)}{F_j(t)}\ \longrightarrow\
 e^{-z/2}(1-2z/3+z^2/15). \tag{5}
$$

Indeed for positive $M$ the limiting momentum $\sqrt t\thinspace \mathbf p$
is an isotropic three-dimensional Gaussian of covariance $M I$
reweighted by $|\sqrt t\thinspace \mathbf p|^4/(15M^2)$. Apply two spatial
Laplacians to its unweighted characteristic function. The right
side of (5) equals one only at $M=0$, since the nondegenerate law
has a continuous density. The inequality $1-\cos y\le y^2/2$
bounds the limiting relative loss from one by $7M\xi^2/6$.

**A fixed spatial neighbour suffices.** For any fixed $x$, angular
integration gives $F_j(t,x)/F_j(t)=\mathbb E_t\operatorname{sinc}(r|x|)$
with $\operatorname{sinc}(y)=\sin(y)/y$ and value one at zero. Then

$$
 t\left(1-\frac{F_j(t,x)}{F_j(t)}\right)
 \ \longrightarrow\ \frac{7M|x|^2}{6}. \tag{5a}
$$

Indeed $Z$ is uniformly integrable along any $t\to\infty$ by convergence
in law and convergence of its mean in (4). To see this subtract the
expectation of $\min(Z,R)$ from the mean and let $R\to\infty$.
The function $t[1-\operatorname{sinc}(|x|\sqrt{Z/t})]$ converges
uniformly on bounded $Z$ to $|x|^2Z/6$. It is between zero and this
same expression by the angular average of $1-\cos y\le y^2/2$.
Truncation proves (5a).

### The Wilson test

Use $j=1$, physical times $t=2nh$ and the *unselected* pairing, so the
Wilson law itself supplies the averages. Now $M$ is the bottom of the
phase-averaged positive-energy measure. This is the infimum of the
character edges. Indeed each separated whole pairing is the average
of continuous character readings with a full-support measure by
[§44.1][characters]. The positive-depth energy measures, tilted by
$e^{-t_0E}w_1(E)$, vary weakly on the compactification $e^{-uE}\in[0,1]$
by polynomial approximation using those readings. Thus nonzero weight
on an open positive interval in any phase produces nonzero average
weight there. The temporal filter removes every phase constant.
The shell and spatial calculations hold for the average as well.
For example integrate the positive joint measures after the tilt.
Measurability follows from the separated time and space transforms,
using the same polynomial approximation in energy and spatial Fourier
testing. Removing the tilt on compact positive-energy sets gives the
mixture in (1), with $\sigma$ read off by integration over the same
nonzero spatial annulus and division by its shell integral.

For fixed $n$, at sufficiently large $k$ place the matched increment
at time $nh$ with its second insertion at $nh+u$. Write $V$ for
its conditional mean given the spatial links on the two fixed
reflection slices, time zero and $R/2$. Spatial translations of $V$
translate the reading. Conditional independence of the two reflected
halves gives
$\langle V,\tau_x V\rangle=\omega((\Theta D)\tau_x D)$ for that
placement, including $x=0$. The [two-cell argument](propagation.md#4-removing-c_k-and-matching-the-two-cells)
applies to each of the four terms at every fixed grid shift. In
particular, writing $F_1$ for the unselected pairing, the quantities

$$
 \|V\|^2,\qquad \tfrac12\|V-\tau_x V\|^2
$$

converge to $F_1(t)$ and $F_1(t)-F_1(t,x)$ in the sense that their
absolute errors have vanishing ordered upper limit, first refining
the mesh at fixed period, then taking the chosen increasing periods,
then $k\to\infty$. No joint path in $t,k,a,R$ is needed.

For a monotone function of the edge, average over translations $X_t$
given by a symmetric random walk starting at zero on the physical
$h$-grid, rate $\theta/h^2$ in **each** of the six oriented spatial
directions, $\theta>0$ of length dimension. This auxiliary walk just
weights translations. Its Fourier multiplier is

$$
 \exp\left[-(2\theta t/h^2)\sum_{i=1}^3(1-\cos hp_i)\right].
$$

It lies in $[0,1]$ and differs from $e^{-\theta Z}$ by $o(1)$ in
expectation as $t\to\infty$. On bounded $Z$ the exponents differ by
at most $\theta h^2 Z^2/(12t)$, and (4) controls the tail. Hence

$$
 \lim_{n\to\infty}
 \frac{\mathbb E_X[F_1(t)-F_1(t,X_t)]}{F_1(t)}
 =1-(1+2\theta M)^{-7/2}. \tag{6}
$$

Only finitely many translations are necessary at each $t$. Restrict
the expectation to $|X_t|\le K\sqrt{\theta t}$ without renormalizing.
The omitted relative loss is at most $12/K^2$ by
$\mathbb E_X|X_t|^2=6\theta t$ and contraction of translations.

**Sufficient input.** Fix $K,\theta$ and $0<\epsilon<1$. For every
$n$ in one unbounded sequence seek a nonnegative ordered **lower**
limit of

$$
 \tfrac12\mathbb E_X\negthinspace \left[
   \mathbf1_{|X_t|\le K\sqrt{\theta t}}\|V-\tau_{X_t} V\|^2\right]
 -\epsilon\|V\|^2 . \tag{7}
$$

Taking the three limits at each fixed $n$ and then using (6) proves
in every character

$$
 \boxed{\quad\Delta\ge
 \frac{(1-\epsilon)^{-2/7}-1}{4\theta}.\quad} \tag{8}
$$

Conversely a common positive phase gap makes (7) hold eventually
for some finite $K$ and positive $\epsilon$ by the tail estimate.
For a *single* shift rounded to $|x_t|\sim\xi\sqrt t$, the same input
without averaging gives $\Delta\ge 3\epsilon/(7\xi^2)$ by (5).
For a **fixed** shift by the grid neighbour $h e_1$, it suffices to
find $\kappa>0$ such that

$$
 \frac t2\|V-\tau_{h e_1}V\|^2-\kappa\|V\|^2
 \quad\text{has nonnegative ordered lower limit} \tag{9}
$$

at each $t$ in one unbounded sequence as in (7). Equation (5a) gives
$\Delta\ge 3\kappa/(7h^2)$ in every phase. This requires just one
fixed pair of spatial positions, at the price of resolving a relative
difference of order $1/t$. The factor $t$ is fixed during all three
limits.
This formulation uses only a relative difference at equal time depths.
It needs no lower bound independent of $t$ on the unnormalized signal.

A more local sufficient test follows by conditioning $V$ further on
all seam links outside a patch $I$. Let $Q_I$ subtract that conditional
expectation. For any one shift,

$$
 \big|\|Q_I V\|-\|Q_{I-x}V\|\big|
 \le\|Q_I(V-\tau_x V)\|\le\|V-\tau_x V\|.
$$

Thus a contrast between the conditional fluctuations at the original and
displaced patches on the scale of $\|V\|$ suffices. **Open** is a
lower bound in (7), or such a contrast for the actual Wilson seam means.
The time filter removes constants but does not by itself supply this
bound.

## Numerical controls

Run [the independent quadrature](../controls/infrared.py) with
`python3 controls/infrared.py`. It tests the two free stresses and
the shell law in (4)–(6). For $u=1$, $h=\theta=1/2$, the continuous
Gaussian shift loss at $t=32768$ is about $0.001098$ on a null shell
and $0.911628$ at mass one. The grid walk differs by at most
$0.000021$ on either test using the fourth moment bound above.
The limits are $0$ and $1-2^{-7/2}$. These finite calculations test
constants and exponents. They supply no samples of a matched Wilson
observable.

[draft]: https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/papers/energy-density-gap/paper.md#4-a-single-euclidean-correlation
[stress]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=396
[vacuum]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=389
[characters]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=381
[laplace]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=752
[source]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/VacuumReconstruction.lean#L35-L149
