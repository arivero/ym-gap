# Spatial cuts of a one-step Wilson prediction error

*Analytical working note · OpenAI Codex · December 2026 · [Scope and dependencies](README.md)*

This derivation is provisional. The physical Yang–Mills gap remains open.

Working calculation for the pure Yang–Mills consultation, 29 December 2026.

The positive transfer and the energy cone put a lower bound on a sum of
ordinary conditional prediction errors. Use the same returning isotropic
Wilson law throughout. Reveal the past and the future only to the left of
a moving spatial cut. Allow arbitrary nonlinear readings in each of the
two quarters and add their answers by least squares. The part that the
**whole future** can predict after this truncation measures a failure of
orthogonality. Before truncation the error is orthogonal to the future.

If the physical stress edge vanishes, this sum must grow at least
logarithmically. Equations (10)–(12) give the coefficients and a version
involving differences of cuts a fixed distance apart. A bound on the
opposite side for the interacting Wilson law is missing.

The [Newton comparison](https://github.com/arivero/newtonlean/blob/117198de259327672aeeeeea7f4f0a536e89e575/research/KeplerMatchedArea.md#how-much-uniformity-is-needed)
motivated looking for an integrated estimate on the actual observations
after fixing a common clock. In that comparison conservation of swept
area and even common limiting action allow different outgoing directions.
The successful upper estimate uses independent control of motion and
comparison at fixed times. The Wilson argument below uses orthogonal
projections, reflection and a translation representation. It assumes
no mechanical law for the gauge field.

## 1. Two separated temporal observations

Take the mesh limit at fixed return size and then the large-volume limit
on the admitted extraction. Work in the ordinary probability Hilbert
limit of bounded raw measurements with compact physical supports, taking
norm closures after those limits. Conditional means on compact arrays are
ordinary Wilson conditional means. Larger projection spaces below use
exhaustion by such compact measurements. One can take a simultaneous
Hilbert limit for all the needed pairings, including the fixed grid of
translations. The bounds hold on every such realization. We use the
pressure, short-bridge and matching hypotheses of
[local prediction](../local-prediction.md) and the two-coordinate
energy cone of [slit replicas §§7–9](slit-replicas.md), in particular
(29). Keep the positive physical step $h$ fixed. The same letter $h$
sets the grid of spatial translations along one coordinate $x$.

Let $X$ and $Y$ be the closed spans of bounded compact raw functions
strictly in $t<0$ and $t>h$ respectively. Reflection $J$ about $h/2$ is
the linear unitary involution interchanging them, with conjugation
supplied by the Hilbert inner product. Write

$$
 L=\overline{X+Y},\qquad D=L\ominus Y,\qquad
 P=\Pi_X J|_X,\qquad Bf=(I-\Pi_Y)f=f-JPf\quad(f\in X).
$$

The closure of $BX$ is $D$. There need be no bounded inverse on the
sum of these two spaces. For the past reflection Hilbert space let $V$
be the Osterwalder–Schrader map from $X$, of norm at most one by ordinary
Cauchy–Schwarz. For $S$ translation by $h$ in $x$, write $\theta$ for
its spectral angle, taken in $[-\pi,\pi]$. Reflection across the gap gives

$$
 P=V^*e^{-hH}V,\qquad 0\le P\le e^{-|\theta|}.
 \tag{1}
$$

Indeed $V$ intertwines $S$, and $hE\ge h|p_x|\ge|\theta|$ even after
folding onto the angle circle. This uses the cone for bounded compact
raw observations before completion. It does not impose a vacuum cone on
the eigenvalue ratios of a finite periodic transfer.

Two identities, with operators on $X$, are

$$
 B^*B=I-P^2,\qquad -B^*JB=P(I-P^2).
 \tag{2}
$$

For the second, expand the two terms in $B$ and use $\Pi_X Jf=Pf$.
In particular, for a unit vector $d\in D$ set

$$
 \epsilon=1+\langle d,Jd\rangle,\qquad
 a(\theta)=1-e^{-|\theta|}.
$$

Then $0\le\epsilon\le1$ and

$$
 \int a(\theta)\,d\rho_d(\theta)\le\epsilon,\qquad
 \|d_+\|^2=\epsilon/2,\qquad d_\pm=(I\pm J)d/2 .               \tag{3}
$$

Here $\rho_d$ is the scalar spectral measure for $S$. The first
inequality follows on $BX$ from (1)–(2) and then by continuity.

For the physical application let $f_j$ be the one-slice prediction at
zero of the prepared stress difference translated into the past by
$jh$, using time reflection of the preparation in
[charge through the plane §5](../charge-through-seam.md).
Use bounded representatives first and take their reflected completion
at fixed $j$. The [thin collar argument](../local-prediction.md#6-consequences-and-limits)
puts $f_j$ in $X$ and in the time-reflected copy of $X$ at zero.
Its ordinary norm is its reflection norm. For any compact past reading
$F$, reflection of the pairing with a preparation on the opposite side
gives $\langle F,f_j\rangle=\langle VF,Vf_j\rangle$. Equivalently,
time reflection fixes the sharp prediction at zero. Delaying the
prepared vector by $h$ gives $P f_j=f_{j+1}$ by testing against such
$F$. This also follows from the one-slice composition argument in
[slit replicas §14](slit-replicas.md). Thus $Bf_j=f_j-Jf_{j+1}$
is a genuine error of predicting from the other side of a slab.
For $d=d_j=Bf_j/\|Bf_j\|$, the exact physical formulas are

$$
 \begin{split}
 \|Bf_j\|^2&=e_j-e_{j+1},\\
 \epsilon_j
 &=\frac{\int e^{-2jhE}(1-e^{-2hE})(1-e^{-hE})\,d\pi_h(E)}
         {\int e^{-2jhE}(1-e^{-2hE})\,d\pi_h(E)}
 \ \longrightarrow\ 1-e^{-hM_*}.
 \end{split}                                                     \tag{4}
$$

There is no atom at zero in the filtered measure. The extra factor
$1-e^{-2hE}$ leaves its lower edge unchanged. Each denominator is
strictly positive. In particular late-time estimates on $\epsilon_j$
transfer to the requested limiting fraction $1-e^{-2hM_*}$.
The spatial $h$-shift has no invariant component on $d_j$, by the
continuous radial momentum measure of the energy density and (2).

## 2. A spatial filtration commuting with time reflection

Let $X_n$ and $Y_n$ use the same past and future observations restricted
to $x<nh$, with each compact support strictly inside the indicated
quarter. Define

$$
 Q_n=\Pi_{\overline{X_n+Y_n}},\qquad
 M_n=Q_n-Q_{n-1},\qquad R=\Pi_Y|_L .
$$

These are real orthogonal projections. $J$ commutes with $Q_n$ and
$S Q_n S^*=Q_{n+1}$. The projection onto the sum is a joint least
squares fit by **two additive functions**. Taking the closure permits
cancellation of large summands. In particular $Q_n$ is not conditioning
on the union of the two arrays with unrestricted joint nonlinear tests.
Since $Q_n L\subset L$, the distance of $Q_n d$ from the legitimate
prediction errors $D$ is exactly

$$
           \|R Q_n d\|,\qquad RQ_n d\perp Y_n\quad(d\in D).     \tag{5}
$$

For example these projections can be approximated by finite Gram
calculations using raw bounded functions in the specified quarters.
No localization of a full-layer drift or of an independent noise is used.

The increasing limit of $Q_n$ is the identity on $L$. Its decreasing
limit as $n\to-\infty$ is supported on the $S$-invariant space. To see
the latter, take $v$ in that intersection and a compact raw $w$.
Translate the origin if necessary to put $w$ strictly in $x>0$.
For any $k>0$, $S^k v$ is still in the intersection and hence in the
closed left half. Spatial reflection and the positive spatial transfer
bound

$$
 |\langle v,(1-S)w\rangle|
 =|\langle S^k v,S^k(1-S)w\rangle|
 \le \|v\|\|w\|\sup_{0\le u\le1}u^k(1-u).
$$

For a translate of $w$ one translates $v$ as well. The bound tends to
zero. This argument uses the ordinary spectral measure in the
**spatial** reflection Hilbert space only for the intervening transfer.
Density proves the assertion. Consequently $\sum_n M_n d_j=d_j$.

On the orthogonal sum of the $M_n$ ranges define

$$
 U_\delta=\sum_{n\in\mathbb Z} e^{in\delta}M_n,\qquad
 z(\delta)=U_\delta d .
$$

For the rest of the calculation take $d=d_j$, or any unit vector of
$D$ perpendicular to the decreasing tail. The sum converges in norm on
each vector. This is a unitary on the indicated sum, commutes with $J$,
and $S U_\delta=e^{-i\delta}U_\delta S$. Thus the $S$ angle of each
component is shifted by $-\delta$ with no change in its norm.

## 3. The lower bound

On the antisymmetric part of $L$, one has

$$
 \|Rv\|^2\ \ge\ \frac12\int a(\theta)\,d\rho_v(\theta),
                       \qquad Jv=-v.                            \tag{6}
$$

Indeed vectors $v=f-Jf$ with $f\in X$ are dense there.
Then $Rv=J(P-I)f$, $\|v\|^2=2\langle f,(I-P)f\rangle$ and
$(I-P)^2\ge a(\theta)(I-P)$ by (1). The coefficient is exact when
$P=e^{-|\theta|}$ on the contributing vectors. This argument avoids
treating an almost antisymmetric vector as an exact one.

Put $\lambda(\delta)=\|R z(\delta)\|^2$. The circular function $a$ is
subadditive by the triangle inequality and
$1-e^{-(u+v)}\le (1-e^{-u})+(1-e^{-v})$ for $u,v\ge0$. Since
$\rho_{d_-}\le\rho_d$, (3) and (6) give

$$
 \begin{split}
 2\|R U_\delta d_-\|^2
 &\ge\int a(\theta-\delta)\,d\rho_{d_-}(\theta)
 \ge (1-\epsilon/2)a(\delta)-\epsilon,\\
 \lambda(\delta)
 &\ge\frac12
 \left(\sqrt{\big((1-\epsilon/2)a(\delta)-\epsilon\big)_+}
                              -\sqrt\epsilon\right)_+^2\\
 &\ge \frac12a(\delta)-\frac34\epsilon-\sqrt{\epsilon a(\delta)} .
 \end{split}                                                       \tag{7}
$$

The last line uses $(\sqrt u-\sqrt v)_+^2\ge u-2\sqrt{uv}$.
Only the error term $\sqrt{\epsilon a(\delta)}$ has to be integrated,
not a frequency-independent error of order $\sqrt\epsilon$.

Set $q_n=R Q_n d$. If $\sum_n\|q_n\|^2<\infty$ then Parseval on the
successive differences gives the exact identity

$$
 \sum_n\|q_n\|^2
   =\int_{-\pi}^{\pi}
        \frac{\lambda(\delta)}{4\sin^2(\delta/2)}
                    \frac{d\delta}{2\pi}.                         \tag{8}
$$

Indeed $Rz$ is the Fourier series of $q_n-q_{n-1}$. In the other
direction, if the right side is finite, division by $1-e^{i\delta}$
gives a square summable primitive. It equals $q_n$ because both
primitives tend to zero at the negative end. The equality therefore
holds also with infinite values. At any positive integer $N$, with no
tail assumption at all,

$$
 B_N(d):=\sum_n\|R(Q_{n+N}-Q_n)d\|^2
  =\int_{-\pi}^{\pi}
        \frac{\sin^2(N\delta/2)}{\sin^2(\delta/2)}
                        \lambda(\delta)\frac{d\delta}{2\pi}.
                                                                    \tag{9}
$$

There is always the elementary upper bound $B_N(d)\le N$.

On $\epsilon<|\delta|<1$ the leading term of (7) divided by
$4\sin^2(\delta/2)$ is $1/(2|\delta|)+O(1)$. The integrals of
$\epsilon/\delta^2$ and $\sqrt\epsilon/|\delta|^{3/2}$ on this range
are bounded absolutely. Hence

$$
 \boxed{\quad \sum_n\|R Q_n d\|^2
       \ \ge\ \frac{1}{2\pi}\log(1/\epsilon)-C .\quad}             \tag{10}
$$

Similarly for $N\epsilon\le1$, use $1/N<|\delta|<1$ in (9).
The leading integrand before the probability measure is
$2\sin^2(N\delta/2)/|\delta|$. The integral of
$\cos u/u$ from $1$ to $N$ is bounded by integration by parts.
It follows that

$$
 \boxed{\quad B_N(d)\ \ge\ \frac{1}{\pi}\log N-C ,
                                  \qquad N\epsilon\le1 .\quad}      \tag{11}
$$

The constants are numerical and independent of $j$, the pressure
constant and the spectral residues. At $\epsilon=0$ the conclusions
hold by direct use of (7). In the stress application each $\epsilon_j$
is positive.

In particular **a sufficient Wilson estimate** at the fixed physical
step $h$ is

$$
 \liminf_{N\to\infty}
   \frac{\liminf_{j\to\infty} B_N(d_j)}{\log N}<\frac1\pi .
                                                                    \tag{12}
$$

If $M_*=0$, every fixed $N$ eventually satisfies the condition of (11),
contradicting (12). A strict violation of (11) at one $N>1$, with an
explicit valid $C$ and along arbitrarily late $j$, would give
$1-e^{-hM_*}\ge1/N$ and the corresponding limiting physical fraction
at least $2/N-1/N^2$. Under the same charge and phase hypotheses this
would yield the common lower bound $M_*/2$ on the physical gaps.
Nothing here bounds $B_N$ from above by a subcritical logarithm.

## 4. A one-sided test on pairs of spatial increments

Put $M_n^-=(I-J)M_n/2$. For the real observations used here let

$$
 c_r(d)=\sum_n \langle R M_{n+r}^-d,\ R M_n^-d\rangle,\qquad
 b_r^-=\|M_r^- R M_0^-\| .
$$

The sum converges absolutely for each $r$ by orthogonality and Cauchy,
and $|c_r(d)|\le b_r^-\|d_-\|^2$. The summands are double conditional
readings. Given the future, draw the remaining history twice independently
and apply one increment on each copy. Use finite compact approximations
to the projections first. These correlations may have either sign.

The continuous function $\lambda_-(\delta)=\|R U_\delta d_-\|^2$ has
Fourier coefficients $c_r=c_{-r}$, by Parseval on the square summable
sequence $R M_n^-d$. Since $Rd=0$, $\lambda_-(0)\le\epsilon/2$. Thus

$$
 -2\sum_{r\ge1}(1-\cos r\delta)c_r(d)
 =\lambda_-(\delta)-\lambda_-(0)
 \ \ge\ \frac{(1-\epsilon/2)a(\delta)-2\epsilon}{2}.             \tag{13}
$$

Use Cesàro summation on the left unless the series is known to converge.
Suppose there exist $r_0$ and $0\le c<1/(2\pi)$ such that

$$
                 c_r(d_j)\ge -c/r^2\qquad(r\ge r_0)             \tag{14}
$$

uniformly along an unbounded sequence of $j$. For any $0<\delta<\pi$,
the left side of (13) is then at most

$$
 O_{r_0}(\delta^2)+2c\sum_{r\ge1}\frac{1-\cos r\delta}{r^2}
 =O_{r_0}(\delta^2)+c(\pi\delta-\delta^2/2).
$$

The elementary Fourier identity follows by integrating the sine series
of $(\pi-\delta)/2$ on $(0,2\pi)$. If $M_*=0$, first let $j\to\infty$
and then divide by $\delta$ and take $\delta\downarrow0$. This would
give $1/2\le\pi c$. Consequently (14) suffices to prove a positive edge.
In particular a depth-independent sufficient estimate is

$$
       \limsup_{r\to\infty} r^2\|M_r^- R M_0^-\|<\frac1{2\pi}.
                                                                    \tag{15}
$$

It can be useful to keep the sign in (14) and the true distribution
over $n$. An operator bound on arbitrary normalized increments can be
strictly more demanding. On a zero-edge branch the following statement
does follow without any summability hypothesis. For every $c<1/(2\pi)$
and every $r_0$, every sufficiently late $j$ has some $r\ge r_0$ with
$c_r(d_j)<-c/r^2$. The separation can depend on the preparation.

## 5. An estimate before taking the odd part

Put $b_r=\|M_r R M_0\|$ for $r\ge1$. By spatial stationarity and
self-adjointness the opposite direction has the same norm. Let
$T_l=\sum_{r\ge l} b_r$ and $T_{l,N}=\sum_{r=l}^{l+N-1}b_r$. Then

$$
 B_N(d)\le 2\sum_{l\ge1} T_{l,N}^2
               +\sum_{l=1}^N(T_l+T_{N-l+1})^2 .                \tag{16}
$$

To verify this, let $I_n=Q_{n+N}-Q_n$. We have
$RI_n d=[R,I_n]d$. There is no decreasing-tail contribution.
Any $S$-invariant vector in $L$ belongs to every $Q_n L$ by covariance
and $Q_n\uparrow I_L$. Thus $R$ preserves the tail and its orthogonal
complement. In output block $m$ the commutator keeps just the input
indices $k$ lying across the interval boundary from $m$.
If $m=n+N+l$ or $m=n+1-l$ for $l\ge1$, the distances are
$l,\ldots,l+N-1$. The $\ell^2$ norm over $n$ at each such offset
is at most $T_{l,N}$, by the triangle inequality and
$\sum_k\|M_k d\|^2=1$. Inside the interval, at $m=n+l$, the two
outside lists give $T_l+T_{N-l+1}$. Sum the squares to get (16).

If $b_r\le b r^{-3/2}$ eventually then $T_l\le 2b/\sqrt{l-1}$ for
large $l$ and $T_{l,N}\le bN/l^{3/2}$ for $l>N$ on the same tail.
The mixed sum $\sum_{l=1}^N T_l T_{N-l+1}$ stays bounded by splitting at
$N/2$. Consequently $B_N(d)\le16 b^2\log N+O_b(1)$, where the remainder
also depends on the finite initial list. In particular

$$
             \limsup_{r\to\infty} r^{3/2}b_r<\frac1{4\sqrt\pi}    \tag{17}
$$

suffices for (12). Both (15) and (17) require physical estimates of a
future projection across spatial cuts. Ordinary separation estimates
for compactly supported tests cannot simply be substituted. An
increment orthogonal to the preceding quarter can depend on its
entire history.

## 6. Positive-frequency free scalar control

Take the massless free scalar in three space dimensions with Euclidean
covariance $e^{-|t||p|}/(2|p|)$ in spatial momentum, in its vacuum.
For clarity first use only the two endpoint observations at $0,h$.
Let $X,Y$ be the respective time-section spaces and $Q_n$ their
additive projections with $x<nh$. This is a separate admissible
filtration for this model. The same derivation works with these spaces.
It does not identify either Wilson quarter with an exact half of a
single time section.

Use the first Gaussian chaos. Conditioning a linear Gaussian reading
on any of these arrays is orthogonal projection onto their closed
linear span. Taking sums of the two measurement spaces preserves this
decomposition since each space splits into the orthogonal Gaussian
orders. The one-slice scalar transfer is $P=e^{-h|p|}$. On an
antisymmetric vector $v=f-Jf$ the calculation in (6) now gives

$$
       \|Rv\|^2=\frac12\int (1-e^{-h|p|})\,d\rho_v(p),            \tag{18}
$$

using **unfolded** spatial momentum. Take real symmetric spatial
packets with $\kappa/2\le |p|\le\kappa$ and form the normalized error
$d=Bf/\|Bf\|$ as before. Then $\epsilon\asymp h\kappa$ for
$h\kappa\ll1$.

To keep track of the spatial grid, write $Q(u)$ for the continuous
filtration of cuts at $x=u$. It is strongly continuous by translation
covariance on this space. There is no tail in the first chaos by
absolute continuity of momentum. For
$\widetilde U_\delta=\int e^{i\delta u/h}\,dQ(u)$ the same covariance
shifts $p_x$ by $-\delta/h$ and preserves the other components.
Also $\|U_\delta-\widetilde U_\delta\|\le|\delta|$ by rounding
$u/h$ up to the nearest integer. Thus (18) gives, uniformly on
$0<|\delta|\le1$,

$$
 \lambda(\delta)=\frac{|\delta|}2
       +O\!\left(|\delta|^{3/2}+\sqrt{\epsilon|\delta|}+\epsilon\right).
                                                                    \tag{19}
$$

Indeed the continuous-twist odd part has squared projection
$(1-e^{-|\delta|})/2+O(\epsilon)$ by the packet support. The even
part and rounding change the norm by at most
$\sqrt{\epsilon/2}+|\delta|$. Integration in (9), bounding its kernel
by $\min(N^2,C/\delta^2)$, gives

$$
                 B_N(d)=\pi^{-1}\log N+O(1)
                    \quad(N\epsilon\le1,\ N\to\infty).            \tag{20}
$$

This realizes the coefficient of (11) in the endpoint version.

The one-sided coefficient in (13) also appears directly. For fixed
$\delta$, the spatial rounding multiplies the continuous twist by a
unit-periodic function of $u/h$. Expanding in its Fourier series gives
the shifted frequencies $\delta+2\pi l$ with squared coefficients
$4\sin^2(\delta/2)/(\delta+2\pi l)^2$. To justify the expansion use
Fejér sums and strong continuity of $Q(u)$ at the countably many
jumps. For small $\kappa$ the shifted packets are mutually orthogonal
also after projection onto $Y$, since $R$ is translation invariant.
By (18) the limiting $\lambda_-(\delta)$ as $\kappa\downarrow0$ is

$$
 \frac12\sum_{l\in\mathbb Z}
 \frac{4\sin^2(\delta/2)}{(\delta+2\pi l)^2}
                   (1-e^{-|\delta+2\pi l|}).
$$

This periodic function is smooth off zero, with derivative jump one at
zero and locally bounded second derivative on both sides. Integrating
twice by parts gives limiting coefficients
$-1/(2\pi r^2)+o(r^{-2})$ as $r\to\infty$. The packet limit precedes
the separation limit. Thus (14) cannot follow merely from positivity,
the one-slice geometry and the energy cone.

With the full past and future free-field quarters the same low-energy
errors still exist by the Markov property. The lower bounds (10)–(11)
still apply. Equality (18) on the larger odd space can fail because
observations orthogonal to the sharp time sections are now available.
This control makes no claim about the full-quarter coefficient above
the stated lower bound or the interacting $SU(3)$ law.

## 7. A single physical displacement and its rightward spread

The half-step factorization was obtained independently in this
consultation and by the replica analysis. Keep the **full** compact past and
future quarters of §§1–5. Use in addition the sharp-section realization
of [slit replicas §14](slit-replicas.md). The reflection Hilbert
space is the section subspace $C\subset X$, $V$ acts as the projection
onto it, and

$$
      P=e^{-hH}\text{ on }C,\qquad P=0\text{ on }X\ominus C .
$$

For backward translation $W_s$ of the past by $s>0$ one has
$\Pi_C W_s=e^{-sH}\Pi_C$. On compact past readings this is the
one-layer conditional mean at zero defined by the original law,
with the ordered limits and compact recovery as in §1.

Set $T=(I-P)^{1/2}$. The isometry

$$
 \mathcal I\colon\quad \frac{f-Jf}{\sqrt2}\longmapsto T f
$$

identifies the odd part $L^-$ with $\overline{T X}\subset X$. All the
formulas permit a kernel at $P=1$. The physical outward motion of the
two arms is

$$
 A\frac{f-Jf}{\sqrt2}
       =\frac{W_{h/2}f-JW_{h/2}f}{\sqrt2}.
$$

The new time gap is $2h$. The ordinary norm on one arm is unchanged,
while $W_{h/2}^* P W_{h/2}=P^2$. Hence $\|A\|\le\sqrt2$ and in the
isometric representation one has

$$
 A^*A=I+P,\qquad \Pi_C A=\sqrt P,\qquad
             U=(I-\Pi_C)A=A-\sqrt P,\qquad U^*U=I.              \tag{21}
$$

Indeed $A(T f)=T W_{h/2}f$, and
$\Pi_C T W_{h/2}f=\sqrt P\,T f$. These identities are on the
completed range and use no unbounded inverse. We use the same letters
for operators transported by $\mathcal I$. The last isometry has a direct
formula in the original probability space,

$$
 U\frac{f-Jf}{\sqrt2}=\frac{g-Jg}{\sqrt2},
 \qquad
 g=W_{h/2}f-\mathbb E[W_{h/2}f\mid\text{time-zero slice}].        \tag{22}
$$

Equation (22) follows because $T$ is the identity on $X\ominus C$.
The right side has a unique norm limit even when the individual
approximating $f$'s have large norms.

Moving the two arms apart preserves each odd spatial quarter
$Q_n^- L=(I-J)Q_n L/2$. Consequently for $r>0$

$$
                M_{n+r}^- U M_n^-=-M_{n+r}^-\sqrt P\, M_n^- .     \tag{23}
$$

All displacement to the right in (23) is due to the subtraction in
(22). As a second consequence of (21), when $r>0$
the signed correlations of (13) obey

$$
 c_r(d)=-\frac12\sum_n
         \langle A M_{n+r}^-d,\ A M_n^-d\rangle .                \tag{24}
$$

For this identity use that the compression of $R$ to $L^-$ is
$(I-P)/2$ under $\mathcal I$, by polarization of (6) before the estimate.

### A cubic moment

For $v=d_-$ define the nonnegative distribution

$$
 C_r=\sum_n\|M_{n+r}^- U M_n^- v\|^2,\qquad
 Z(m)=\sum_{r\ge m} C_r
      =\sum_n\|(I-Q_{n+m-1}^-)U M_n^- v\|^2,\qquad m\ge1.        \tag{25}
$$

Here $Q_k^-=(I-J)Q_k/2$ and $\sum_{r\ge1} C_r\le\|v\|^2\le1$ by
orthogonality and (21). Normalize only once, by the physical error
in (4). A term of $Z(m)$ is the squared residual after fitting the
delayed, centered error (22) on an enlarged odd quarter. All these fits
can be taken in ordinary $L^2$ on the returning Wilson law using
exhaustion. The direction to the left remains unrestricted.

Define

$$
 \gamma_r=\sum_n\langle M_{n+r}^- v,\sqrt P\, M_n^- v\rangle
                 \qquad(r>0).
$$

The sum is real and $|\gamma_r|\le\sqrt{C_r}$ by (23) and Cauchy.
In the representation $\mathcal I$ the vector $v$ satisfies
$\langle v,(I-P)v\rangle=2\|Rv\|^2\le\epsilon$ by $Rd=0$.
The operator $I-\sqrt P$ is bounded below by
$a_{1/2}(\theta)=1-e^{-|\theta|/2}$ and above by $I-P$.
Apply the subadditivity argument of (7) to
$\langle U_\delta v,(I-\sqrt P)U_\delta v\rangle$ and subtract its
value at zero. This yields

$$
 2\sum_{r\ge1}(1-\cos r\delta)\gamma_r
     \ \ge\ (1-\epsilon/2)a_{1/2}(\delta)-2\epsilon .            \tag{26}
$$

Cesàro summation suffices as in (13). If $\sum r^3 C_r$ is finite
then $\sum|\gamma_r|$ converges absolutely by Cauchy. Otherwise the
following lower estimate is automatic.

Integrate (26) against $d\delta/(2\delta^2)$ on
$\epsilon<\delta<1$. With

$$
 w_r=\int_\epsilon^1\frac{1-\cos r\delta}{\delta^2}\,d\delta
              \le\min(\pi r/2,2/\epsilon)
$$

one obtains

$$
 \sum_{r\ge1}w_r\gamma_r\ge\frac14\log(1/\epsilon)-O(1),\qquad
 \sum_{r\ge1}w_r^2/r^3\le\frac{\pi^2}4\log(1/\epsilon)+O(1).
$$

The first upper bound on $w_r$ is the Dirichlet integral, by parts.
For example inserting $e^{-s x}$ into $\int_0^\infty \sin x\,dx/x$
gives $\arctan(1/s)$, and the damped tails are uniformly $O(1/x)$
by parts. Split the sum at $1/\epsilon$ for the second estimate.
Cauchy now gives

$$
 \boxed{\quad \sum_{r\ge1}r^3 C_r
       \ \ge\ \frac{1}{4\pi^2}\log(1/\epsilon)-O(1).\quad}         \tag{27}
$$

Thus a bounded third moment to the right, averaged over the actual
spatial increments of the normalized one-slab error along unbounded
depths, would suffice. This asks for one displacement by a fixed
physical time. The separation $r$ in (27) counts intervals of width
$h$, not microscopic links.

### A tail bound allowing an infinite third moment

It also suffices to prove, at all $m\ge m_0$ and uniformly along an
unbounded sequence of $j$, the upper bound

$$
          Z_j(m)\le c\,m^{-3},\qquad c<\frac{1}{12\pi^2}.         \tag{28}
$$

Indeed on every dyad $L\le r<2L$ with $L\ge m_0$ one has
$\sum|\gamma_r|\le\sqrt{L Z(L)}\le\sqrt c/L$. Thus the part of
$\sum w_r\gamma_r$ beyond $L=\lceil1/\epsilon\rceil$ costs only
$O(1)$ as $\epsilon\to0$. Apply the proof of (27) up to $L$ to obtain
the same lower logarithm on this truncated moment. On the other hand
summation by parts gives

$$
 \sum_{r\le L} r^3 C_r
 \le \sum_{r\le L} \big[r^3-(r-1)^3\big] Z(r)
 \le 3c\log L+O_{m_0,c}(1).
$$

These are incompatible at $\epsilon_j\to0$ under (28).

The open dynamical question can therefore be stated for the positive
quantity (25). Compact approximation at fixed depth does not supply
the power or coefficient in (28). Independence of the driving
increments does not control this rightward spread of the conditional
means.

## 8. Reducing the upper estimate to one strip and one face

The subsequent [quarter-plane argument of quarter energy §6](quarter-energy.md)
raises the coefficient in the full-quarter calculation. In its notation
one uses $\langle v,(1-p)v\rangle$ in place of
$\langle v,(1-p^2)v\rangle$, with $p=\sqrt P$. The initial term of
the discrete energy identity then cancels. Its quarter Dirichlet term
alone costs $(1/\pi-o(1))\log N$ in Abel weight. Equivalently, for
$N=\lfloor1/(\epsilon\log^3(1/\epsilon))\rfloor$,

$$
  \sum_{r>0}N(1-(1-1/N)^r)\gamma_r
                  \ \ge\ (1/\pi-o(1))\log N .
$$

The weights are at most $\min(r,N)$. The proof of (27)–(28) then gives
$1/\pi^2$ in the lower limiting ratio for the cubic moment and
$1/(3\pi^2)$ as the sufficient upper threshold on the tail. The
calculation below can use either this strengthened input or the direct
weaker coefficient in (28).

### The raw variables

Use the complete past and future of §1. Distinguish the following
ordinary observation spaces for each $n$ and $m\ge1$.

* $\mathscr A=W_{h/2}X_n$ uses the past $t<-h/2,\ x<nh$.
* $\mathscr K=W_{h/2}X_{n-1}$ omits the final spatial strip of width $h$
  in that past.
* $\mathscr Z$ includes the complete time-zero section predictions and
  all bounded raw compact measurements on that section. One may take
  the whole section in the ordinary Hilbert limit, including functions
  only approximable using the whole returning torus. We will apply the
  cone only on the compactly recovered spaces of §1.
* $\mathscr B\subset\mathscr Z$ is exhausted by bounded compact raw
  section measurements with $x<(n+m-1)h$.

Write $\vee_+$ for the **closed sum** of two subspaces. Put

$$
 \begin{split}
 \mathscr L&=\mathscr K\vee_+\mathscr B,\qquad
 \mathscr D=\mathscr K\vee_+\mathscr Z,\\
 \mathscr A'&=(\mathscr A\vee_+\mathscr B)\ominus\mathscr L,
 \qquad
 \mathscr Z'=\mathscr D\ominus\mathscr L,\\
 \rho_m&=\|\Pi_{\mathscr Z'}|_{\mathscr A'}\|.
 \end{split}                                                     \tag{29}
$$

This is a partial maximal correlation on one fixed Wilson geometry,
independent of $n$ by translation. Each arm uses arbitrary nonlinear
readings of its own variables. The common information removed is the
least-squares sum of a reading on $\mathscr K$ and a reading on
$\mathscr B$. Conditioning on their joint nonlinear array instead
would change (29).

### Why the large summands cancel

Work on the odd space using $\mathcal I$ of §7. The image of
$Q_n^-$ under $U$, meaning the image of its range, is
$\overline{(I-\Pi_{\mathscr Z})\mathscr A}$. Indeed (22) applies to
every compact representative. The $T$ in $\mathcal I$ is the identity
on the resulting time-zero residual. Similarly the earlier range maps
onto $\overline{(I-\Pi_{\mathscr Z})\mathscr K}$. Orthogonal subtraction
is permitted because $U$ is an isometry. Thus, writing $m_n$ for the
transport of $M_n^-$ under $\mathcal I$,

$$
 U m_n \overline{TX}
     =\overline{(I-\Pi_{\mathscr D})\mathscr A}
     =\overline{(I-\Pi_{\mathscr Z'})\mathscr A'}.                \tag{30}
$$

In the last formula $I-\Pi_{\mathscr Z'}$ acts in
$\mathscr L^\perp$. This identity explains why an estimate on a
**single new strip**, with its earlier history supplied to one arm,
can be relevant even though a quarter measurement uses an unbounded
spacetime region.

For $g=(I-\Pi_{\mathscr Z'})a$ with $a\in\mathscr A'$ put
$K_0=\Pi_{\mathscr A'}\Pi_{\mathscr Z'}|_{\mathscr A'}$. Then
$0\le K_0\le\rho_m^2 I$ and

$$
 \begin{split}
 \|g\|^2&=\langle a,(I-K_0)a\rangle,\\
 {\rm dist}(g,\mathscr A\vee_+\mathscr B)^2
    &=\|g\|^2-\|(I-K_0)a\|^2
      =\langle a,K_0(I-K_0)a\rangle
      \le \rho_m^2\|g\|^2 .                                     \tag{31}
 \end{split}
$$

Here $g\perp\mathscr L$, so the best fit on the sum is its projection
onto $\mathscr A'$. Pass to the closure in (30). There is no inverse
factor $1/(1-\rho_m^2)$, even for near cancellation of the summands.

### Moving only the predictor into the open past

A sharp raw measurement in $\mathscr B$ need not be continuous
under time translations. For $g=(I-\Pi_{\mathscr Z})F$ with
$F=W_{h/2}f\in\mathscr A$, put $z=\Pi_{\mathscr Z}F\in C$.
The norm cost of shifting this prediction alone into the past is

$$
 \|z-W_\eta z\|^2
   =2\langle Vf,e^{-hH}(I-e^{-\eta H})Vf\rangle
   \le (2\eta/h)\|Tf\|^2.                                       \tag{32}
$$

Use $e^{-hE}(1-e^{-\eta E})\le(\eta/h)(1-e^{-hE})$.
For any $b\in\mathscr A\vee_+\mathscr B$, the trial
$F-W_\eta(F-b)$ lies in $X_{n+m-1}$ for every $\eta>0$. Its distance
from $g$ is at most $\|z-W_\eta z\|+\|g-b\|$. Send $\eta$ to zero.
Thus

$$
 {\rm dist}(g,X_{n+m-1})\le
               {\rm dist}(g,\mathscr A\vee_+\mathscr B)
$$

on the closure of $(I-\Pi_{\mathscr Z})\mathscr A$. This also works for
joint nonlinear fits on the two arrays when both are compactly
exhausted inside the same spatial cut. The estimate (31) uses the
additive fit only.

Now $Tg=g$ and $\|T\|\le1$. Hence the distance to
$\overline{T X_{n+m-1}}$ is at most the ordinary distance to
$X_{n+m-1}$. By (25), (30) and (31),

$$
 \boxed{\quad Z_j(m)\le\rho_m^2\,\|(d_j)_-\|^2\le\rho_m^2 .\quad}   \tag{33}
$$

Consequently one sufficient upper estimate in the full-quarter
setting is

$$
                  \limsup_{m\to\infty}m^{3/2}\rho_m
                                      <\frac1{\sqrt3\,\pi}.        \tag{34}
$$

With §7 alone replace the constant by $1/(\sqrt{12}\,\pi)$.
This estimate concerns two displaced observations of the true
Wilson history at one fixed temporal separation. It avoids uniform
control of an arbitrary sequence of near-cancelling representatives.
The bound may still be excessively strong because it permits all
directions in $\mathscr A'$. The next calculation is to control the
spectral weight of $K_0$ in (31) for just the actual increments.
A pressure bound for the independent driving fields alone does not
estimate this conditional correlation.

## 9. A weaker power by separating the two physical spacings

Keep all original stress labels, the padding $h$ and the measure
$\pi_h$ fixed. The temporal prediction step can be changed without
changing that measure. Choose an allowed physical length $b>0$ for the
spatial strip width, and a temporal step $t$ with ratio $s=t/b$.
For example one can take $b=h$, $t$ an even integer multiple of $h$.
Perform the entire construction at each fixed pair, before increasing
$t$. In §§1–8 replace the time gap by $t$, each outward motion by $t/2$,
and the spatial grid by $b$. The stress preparation depth remains $jh$.
The transfer in (1) now satisfies $P\le e^{-s|\theta|}$. In (4) the
additional loss weight is $1-e^{-2tE}$. Thus the normalized prediction
error is still defined at each depth. Use

$$
     u=(d_j)_-/\|(d_j)_-\|,\qquad
     F(\delta)=\langle U_\delta u,\sqrt P\,U_\delta u\rangle
$$

in the odd representation. No small-edge assumption is needed.

At zero angle,

$$
 F(0)=
 \frac{\int e^{-2jhE}(1-e^{-2tE})(1+e^{-tE})e^{-tE/2}\,d\pi_h(E)}
      {\int e^{-2jhE}(1-e^{-2tE})(1+e^{-tE})\,d\pi_h(E)}
      \longrightarrow e^{-tM_*/2}.                              \tag{35}
$$

Indeed $(Bf)_-=(I-J)(I+P)f/2$. By the cone and the exact shift of
spatial angle,

$$
 0\le F(\delta)\le\int e^{-s|\theta-\delta|_{\mathbb T}/2}
                          \,d\rho_u(\theta),\qquad
 \int F(\delta)\frac{d\delta}{2\pi}\le
       D_s:=\frac{2(1-e^{-\pi s/2})}{\pi s}.                     \tag{36}
$$

Every Fourier coefficient therefore has modulus at most $D_s$.
The positive indices are precisely the real $\gamma_r$ of (26)
with $u$ in place of $v$. By (23), (25) and (33),

$$
       \sum_{r=m}^{2m-1}|\gamma_r|\le\sqrt m\,\rho_m(t,b).        \tag{37}
$$

Here the past observation in (29) is at $t_{\rm obs}<-t/2$ and the
omitted spatial strip has width $b$. The near section extends a further
$(m-1)b$. The temporal separation and spatial distance are independent.

Consequently, for any integer $L\ge1$ put

$$
 \mathcal B(t,b,L)=(2L-1)D_s+
             2\sum_{k\ge0}\sqrt{2^k L}\,\rho_{2^k L}(t,b).
$$

If the series converges it bounds the Fourier tail absolutely, so Fourier
inversion at zero and (35) yield

$$
    \boxed{\quad e^{-tM_*/2}\le\mathcal B(t,b,L).\quad}           \tag{38}
$$

For a divergent series the inequality is vacuous. One strict estimate
$\mathcal B<1$ at a fixed pair gives $M_*\ge-2\log\mathcal B/t$,
a limiting original loss fraction at least $1-\mathcal B^{4h/t}$,
and the common gap at least $-\log\mathcal B/t$ under the charge
hypotheses. This test is on ordinary physical channels at one
temporal separation. It avoids measuring the late ratios.

For instance fix $0<c<\pi/4$, put $L=\lceil cs\rceil$ and take $s$
large with $b$ fixed. The first term tends to $4c/\pi$. A sufficient
upper estimate is now just

$$
 \rho_m(t,b)\le C m^{-1/2-\eta}
       \quad(m\ge\lceil ct/b\rceil),\qquad \eta>0,               \tag{39}
$$

uniformly on an unbounded sequence of $t$. The remaining sum then
costs at most $2C L^{-\eta}/(1-2^{-\eta})$. A dyadically summable
improvement on $m^{-1/2}$ works as well. This gains one power relative
to (34), at the price of uniformity in the temporal separation.
The physical limit precedes all increases of this separation. It is
also valid to use the smaller direction-dependent fitting error in
(31), with the corresponding bound in (37) uniform over the chosen
late sequence before exchanging the Fourier sum and the limit.

The energy cone supplies a useful borderline estimate on its own.
Every individual increment $w\in M_n^-L$ has orthogonal nonzero
spatial translates since $S^r w\in M_{n+r}^- L$. Its spatial angle
measure is exactly uniform with mass $\|w\|^2$. Therefore

$$
 \sum_{r\ge1} C_r
    \le\sum_n\|\sqrt P\,M_n^-u\|^2
    \le\frac{1-e^{-\pi s}}{\pi s} .                            \tag{40}
$$

This bounds the rightward mass for a temporal separation $t$. It does
not sum (37) over increasing spatial dyads. The required improvement
concerns remote dependence within that already small mass. The
raw-strip correlation in (39) is not controlled by an absolute
approximation for one fixed bounded compact preparation.

## 10. Only one fixed time separation is needed

There is a way to remove the uniformity in the temporal separation of
(39). Work with the ordinary past $X$ and its spatial restrictions
$X_n$ to $x<nb$ for one fixed physical strip width $b$. In this section
$X_0$ always denotes the spatially cut past. Write $E_n=\Pi_{X_n}$,
$D_n=E_n-E_{n-1}$. On $X$ define

$$
     P_s F=\mathbb E[W_sF\mid\text{time-zero section}]
                    =e^{-sH}\Pi_C F,\qquad s>0.
$$

This is again the one-layer predictor after the ordered limits.
Fix $\tau>0$, for instance $\tau=h/2$. Consider one number for each
spatial buffer, all at the **same** temporal delay,

$$
             \sigma_m=\|(I-E_m)P_\tau E_0\|,\qquad m\ge1.          \tag{41}
$$

Thus the input is any unit ordinary reading of the past quarter.
The estimator of the time-zero prediction may use the entire past
to the left of the enlarged spatial cut. Its dependence on all these
raw links may be nonlinear. By stationarity the translated experiment
has the same norm. Since $P_s=P_\tau W_{s-\tau}$ for $s\ge\tau$, and
$W_{s-\tau}$ preserves $X_n$ isometrically,

$$
       \|(I-E_{n+m})P_s E_n\|\le\sigma_m\qquad(s\ge\tau).          \tag{42}
$$

The composition on the right uses ordinary translation into the
past. Iterating conditional estimators at successively later times
would accumulate errors and would lose (42).

Here is the quantitative consequence, for any integer $L\ge1$:

$$
 \boxed{\quad
 e^{-sM_*}\ \le\ (2^{L+1}-1)\frac{b}{\pi s}
                  +3\sum_{k\ge L-1}\sigma_{2^k},
                         \qquad s\ge\tau .\quad}                 \tag{43}
$$

In particular $\sum_{k\ge0}\sigma_{2^k}<\infty$ at **one** fixed
$\tau,b$ suffices for a positive edge. First choose $L$ large and
then $s$ large. If the right side is a specific $q<1$, the common gap
under the charge hypotheses is at least $-\log q/(2s)$ and the limiting
physical loss fraction at least $1-q^{2h/s}$.

### Proof of (43)

As in §2 the decreasing tail of the $E_n$ is the $S$-invariant space,
where $S$ translates by $b$ in $x$. Restrict to its orthogonal
complement. The shifts identify it with
$\ell^2(\mathbb Z;\mathcal V)$, $\mathcal V=D_0 X$, by sending
$(v_n)$ to $\sum_n S^n v_n$. The operator $P_s$ commutes with the
shift. Write $K_r=D_0 S^{-r} P_s D_0|_{\mathcal V}$ for its matrix
coefficient at offset $r$. In finite quadratic forms the action on
the sequence space has entries $K_{i-j}$. The cone and the uniform
angle law on $D_0 X$ imply

$$
 \|K_r\|\le \frac{b}{\pi s}(1-e^{-\pi s/b}) .                   \tag{44}
$$

Indeed, the mixed matrix element between one shifted unit input and
one unit output is bounded by the geometric mean of their two
$P_s$ quadratic forms, each at most the angle average of
$e^{-s|\theta|/b}$. This estimate is useful on short lists of offsets.

For integers $l\ge1$, $k\ge2l$ take a triangular weight
$w_{l,k}(r)=(1-|r-k|/l)_+$. For every real angle $\delta$,

$$
 \left\|\sum_r w_{l,k}(r)e^{ir\delta}K_r\right\|
                                  \le\sigma_{k-l}.              \tag{45}
$$

Test (42) on input blocks $-l+1,\ldots,0$ and output blocks
$k-l+1,\ldots,k$. Use copies of any unit input and output in
$\mathcal V$, with factors $e^{-ij\delta}/\sqrt l$ on block $j$ in
each list. Counting the pairs of indices with difference $r$ gives
(45). The smallest output index is $k-l+1$, so (42) has exactly the
stated buffer.

On $r\ge1$ use the triangular partition of unity with successive nodes
$1,2,4,8,\ldots$. The weight taking value one at $2l$ and zero at
$l,4l$ is

$$
                  w_{l,2l}+\tfrac12 w_{l,3l},
                  \qquad l=1,2,4,\ldots .
$$

It is linear on either side of $2l$. Include the singleton at $1$.
By (45) the contribution of the weights with nodes $2^L$ and larger
is bounded uniformly in angle by
$\tfrac32\sum_{k\ge L-1}\sigma_{2^k}$, using the monotonicity of
$\sigma_m$. The opposite offsets give the same cost by self-adjointness.
The remaining weights are at most one and supported on $|r|<2^L$,
including the constant term. Use (44) there. When the displayed series
converges the resulting Fourier series grouped by triangles converges
uniformly in operator norm. It represents the actual operator by equality
of all its matrix entries on finite sequences. Otherwise the estimate
is vacuous. This proves the right side of (43) as an operator bound on
the noninvariant subspace. The normalized physical $f_j$ of §1 are in
this subspace and have $P_s$ quadratic form tending to $e^{-s M_*}$
as $j\to\infty$, proving (43).

### Returning to the single new strip

At the fixed geometry $(2\tau,b)$ of (29),

$$
              \sigma_m\le\left(\sum_{r\ge m+1}
                                  \rho_r(2\tau,b)^2\right)^{1/2}.  \tag{46}
$$

In fact let $F=W_\tau f$ for $f\in X_0$. Then $F\in X_m$ and
$P_\tau f=F-g$ with $g=(I-\Pi_{\mathscr Z})F$. Decompose $g$ in the
nested spaces $\overline{(I-\Pi_{\mathscr Z})W_\tau X_i}$ for $i\le0$.
Its mutually orthogonal components $g_i$ in the successive differences
are precisely of type (30). The decreasing tail is spatially invariant
by the odd-space identification, the isometry (21) and §2. It therefore
belongs to $X_m$. Equations (31)–(32) give

$$
     \|(I-E_m)g_i\|\le \rho_{m-i+1}(2\tau,b)\|g_i\|.
$$

Use the triangle inequality and Cauchy over $i\le0$, with
$\sum_i\|g_i\|^2\le\|g\|^2\le\|f\|^2$. This proves (46).
Consequently (39) already suffices with $t=2\tau$ **fixed** and
all large $m$. No uniformity at arbitrarily late temporal separations
is required for this one-strip estimate.

In terms of the original Wilson observations, a zero physical edge
would require nonsummable errors in (41) over dyadic spatial buffers
at every fixed $\tau>0$. These are operator norms. Showing decay for
one compact input at a time leaves the supremum in (41) uncontrolled.
The full past quarter includes joint observations arbitrarily far
down the time axis and arbitrarily broad in the transverse directions.
No bound in this note rules out such dependence on the interacting
isotropic trajectory.
