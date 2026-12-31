# How far the sphere interaction can be followed on a Wilson box

**Research note · OpenAI Codex · 31 December 2026** · [PDF](sphere-windows.pdf) · [Link integration](sphere-force.md) · [Spectral induction](rank-spectrum.md)

We assume a positive physical $SU(2)$ gap in the application. We prove that two end portions of the sphere interpolation have **zero limiting force cost** in the time-Gram test for bounded matched probes. We also prove that the overlap of the two complete gauge laws tends to zero already within the domains of the two convergent local expansions. There is a specific difference between starting at rank two and starting higher.

Here $V=L^4$ is the native volume of a four-dimensional even periodic Wilson cube, with $L$ divisible by four. Take $B$ to be the actual returning Wilson coefficient $\beta/k$ of the pure endpoint being compared, with $B\to\infty$ of order $\log L$. In the physical application the mesh tends to zero at fixed physical return size first. Use [the same shot](matching.md) on any accompanying comparison boxes. The two endpoint coefficients belong to different theories and need not agree. The varying parameters $b,\kappa$ below concern only the auxiliary interpolating theory [sphere force (1)](sphere-force.md#1-a-positive-interpolation-on-the-sphere). Its kinetic and spatial weights are isotropic. The pure endpoints have exactly their prescribed Wilson coefficients.

| End of the interpolation | Portion with vanishing cost after matching | Sufficient condition for vanishing overlap of complete laws |
|---|---|---|
| Old $SU(2)$ on opening $S^5$ | $\sqrt V/\kappa=O(1)$ | $C B\le\kappa=o(V^{1/4})$ |
| Old $SU(n)$, fixed $n\ge3$ | $V/(B\kappa)=O(1)$ | $C_n B^2\le\kappa=o(\sqrt V/B)$ |
| New $SU(N)$, fixed $N\ge3$ | $\kappa(V/B)^{1/6}=O(1)$ | $(V/B^2)\kappa^{12}\to\infty$ with $\kappa$ sufficiently small |

These are sufficient ranges with intervening buffers. They are not sharp transition locations. The last column rules out transferring the gap by keeping the **entire** probability density comparable to the pure endpoint throughout either expansion. It leaves comparisons of physical measurements open. In particular there is no implication of gaplessness.

## 1. Statement in the physical normalization

Let $P$ denote the actual pure Wilson law at coefficient $B$. At the old end take $Q_t$ to be the marginal of the $H=SU(n)$ coordinates from the section in (2) of [the calculation](sphere-force.md). At the new end take the gauge-invariant marginal after integrating the site spheres. At $t=0$ set $Q_0=P$ in each case. Use these parameterizations for $0\le t\le T$, any fixed finite $T$.

* At two old colors use $1/\kappa=t/\sqrt V$ and solve $b\alpha_\kappa^4+(267/4)(b/\kappa)^2=B$ for the positive $b$.
* At $n\ge3$ old colors take $1/\kappa=tB/V$ and $b\alpha_\kappa^4=B$.
* At the new end take $\kappa=t(B/V)^{1/6}$ and $b=B-2m_\kappa^4-64m_\kappa^6$.

Here $\alpha_\kappa$ and $m_\kappa$ are the explicitly normalized one-link means in [sphere force §§4–6](sphere-force.md). In every case $b-B=o(1)$ uniformly on this interval. In the first case the positive root is unique since the left side is strictly increasing on $b\ge0$. The conclusion is

$$
 \boxed{\quad
 \sup_{0\le t\le T}\Vert dQ_t/dP-1\Vert_{L^1(P)}
       +\int_0^T\Vert\partial_t(dQ_t/dP)\Vert_{L^1(P)}\,dt
                            \longrightarrow0 .\quad}              \tag{1}
$$

The result also holds in any fixed finite $L^p$ norm. With **no retuning** ($b=B$) one may instead take $1/\kappa=t/V$ at either old end and $\kappa=t(B/V)^{1/4}$ at the new end. Those smaller windows use the literal fixed bare Wilson coefficient throughout.

In particular for every fixed number of time translates and fixed bounded representatives, the change in each normalized reflected Gram and the integral of the norm of its derivative tend to zero. This uses observables of $h$ only at the old end and gauge-only observables at the new end. In the unitary-gauge presentation the old marks are allowed $H$-invariant functions of the spatial links in section coordinates. A section at the south pole can be fixed arbitrarily on its null set. At the new end there is no unaveraged open frame source. Use fixed source definitions in each end window. A source change while joining the two windows carries a separate cost.

For example, for $m$ time translates of a bounded mark with maximum norm $D$ the integrated operator-norm change of the unnormalized Gram is at most $mD^2$ times the second term in (1). Normalization by a marked autocorrelation with a positive limit is harmless by the quotient rule. In [rank spectrum (12)](rank-spectrum.md#5-a-test-directly-on-the-release-interaction), fix $m$ and the regularization of the old Gram before the mesh limit. The sum of the positive eigenvalues normalized by that Gram is bounded by $m$ times the norm of its inverse times the norm of the differentiated Gram. Thus the two outer portions contribute zero in the specified order. At each fixed $m$ one can then take the large-volume limit, remove bounded approximations in matched norm and remove the regularization. The dependence on $m$ does not permit a simultaneous large-degree and small-mesh limit.

Under the gap and matching hypotheses this transports the two-color energy-density edge unchanged to the indicated end of the first window. It also recovers the actual three-color Gram from its own window. Matching the two **different** windows is the remaining problem.

## 2. Wilson inputs on the unmodified measures

We give details about the amount of self-averaging being used. For each fixed rank $k$ write $D=k^2-1$, $S_p=k-\Re\operatorname{tr} U_p$, $X_p=B S_p$. The required facts are

$$
 \begin{split}
 \mathbb E_P\exp\left(c\sum_{p\in I}X_p\right)&\le C^{|I|}
                   \quad\text{for sets of distinct plaquettes},\\
 \operatorname{Var}_P\left[V^{-1}\sum_x A_x\right]&=o(1).
 \end{split}                                                     \tag{2}
$$

Here $A_x$ in the second line is a fixed local gauge-invariant polynomial in scaled curvatures transported into a common local frame, or an approximation to one with error tending to zero in $L^2$. No decay rate of a physical two-point function or growing-support central limit theorem is used.

**First line.** The Wilson ratio $Z(B/2)/Z(B)$ has log at most $C V$. One proof fixes a maximal tree for a lower bound, then keeps the remaining $3V+1$ bonds in a ball of radius $B^{-1/2}$ at identity. For an upper bound discard all but the temporal plaquettes between successive slices of an open temporal chain. At fixed time links the spatial link integrals give $3V(1-1/L)$ factors at most $C B^{-D/2}$ by successive Haar integration. The unmatched surface cost $O(V\log B/L)$ is harmless here. Apply the through-site chessboard comparison of [center reconstruction §5](center-reconstruction.md#5-a-joint-action-tail-on-the-original-torus), putting one quarter of each face insertion on each incident four-cell. Each replicated numerator is bounded by $Z(B/2)$ for $c\le1/2$. Taking roots over all cells gives the first line. This uses the **reduced** coefficient in the exponential and hence a constant instead of a power of $B$ in the bound. The same proof gives all single-face moments.

**Second line.** We use the [local Wilson limit §§1–4](local-wilson-limit.md) and its [two-patch argument](wilson/embedded-circle.md#local-real-space-inputs). For clarity, at any fixed $k$ the open-box Gaussian determinant ratio has exponent $3D/2$ per vertex. Tile by sides of order $(\log B)^2$, fix coordinate trees and compare $B$ and $\lambda B$ with $\lambda>0$ fixed. The $3v+O(v^{3/4})$ nontree coordinates per box of volume $v$ give the power of the coupling. The scalar curl determinant cancels. In tree gauge each edge displacement is bounded by a constant times the squared box side times the largest face displacement. This gives the chart and Gaussian tail estimates of the cited argument with $D$ fixed, and the boundary cost per site is $O(\log B/(\log B)^2)$. Convex secants and axis symmetry give $\mathbb E_P X_p\to D/4$.

In the trace metric the scaled traceless skew plaquette in a local tree frame therefore has limiting variance $1/2$ per color. The Haar integration by parts of [that calculation (5)–(6)](local-wilson-limit.md#3-local-score-and-bianchi-identities) on any fixed finite set of link curls gives the standard Gaussian law on those directions. The projection onto additive curls in four dimensions has diagonal $3/6=1/2$, exhausting the variance of each face. Approximation by finite curls gives the claimed local Gaussian law, with moments from the first line of (2). For two fixed patches at diverging native distance carry out each integration by parts using a separate local frame. The differentiated links in one enlarged patch never hit the other. The limiting Gaussian curl laws factor, and the same variance exhaustion proves independence for fixed gauge-invariant readings. This holds along every such sequence of separations. Averaging the covariance over all displacements now gives the second line of (2), since any fixed ball occupies a vanishing fraction. No assertion about a product law for two macroscopic fields has been made.

The specific local quantities below are $X_p$, $X_p^2$, neighboring products, $B^3J_e^2$ and $B S_C$ for a fixed six-cycle. The first three have the required polynomial approximations directly. For $J_e$ use the cubic Taylor term of $\Im\operatorname{tr}h_p$ in the traceless logarithm (the linear trace vanishes). For $S_C$ use a spanning surface of at most three faces and expand the product after local transport. The uniform exponential tails control the errors in all fixed moments. In particular $B^3J_e^2$ is bounded by a constant times a sum of neighboring $X_p^3$, and $B S_C$ by a sum of neighboring $X_p$ with a fixed factor.

## 3. Accumulating the interaction

Write $dQ_t/dP=e^{F_t}/\mathbb E_P e^{F_t}$, removing any deterministic term from $F_t$. In the three matched cases the respective log ratios, before this last normalization, are

$$
 \begin{split}
 F_t^{(2)}&=t^2(b/B)^2\,\frac{B^2}{V}P_2(h)+o(1),\\
 F_t^{(n)}&=\frac{t}{2}(b/B)^2\,\frac{B^3}{V}\sum_e J_e(h)^2+o(1)
                          \qquad(n\ge3),\\
 F_t^{(N)}&=-\frac{2t^6}{(2N)^6}\frac B V
       \left[\sum_{|C|=6} S_C-32\sum_p S_p\right]+o(1).
 \end{split}                                                     \tag{3}
$$

The labels in parentheses indicate which end is being used. The remainder is uniform in the links and $t$ together with one $t$ derivative. Indeed [sphere force (8)](sphere-force.md) costs $O_T((B^2+B^3)/\sqrt V)$, (10) costs $O_T(B^4/V+B^{9/2}/\sqrt V)$, and (11) costs $O_T(B^{4/3}V^{-1/3})$. In the last line replacing $m_\kappa^6$ by its leading Taylor term costs the same order. For derivatives near zero use the powers of $t$ in those bounds before applying the logarithmic derivative estimate of the connected expansion. Alternatively take a disk of radius $c t$ about each positive $t$ in the sector used there. The remainder powers are at least $t^{3/2}$ for the old arms and $t^8$ for the new one. For the unmoved bare coefficients the additional leading terms are bounded multiples of $V^{-1}\sum X_p$ with bounded first derivatives, as follows from $1-\alpha_\kappa^4=O(1/\kappa)$ and $m_\kappa^4=O(\kappa^4)$.

Thus (2) makes $F_t-\mathbb E_P F_t$ and its first derivative small in $L^2(P)$ uniformly on the fixed interval. Exponentiating requires more. For any fixed $\lambda>0$,

$$
     \sup_L\mathbb E_P\exp\left[\frac\lambda V
                              \sum_p(1+X_p^3)\right]<\infty       \tag{4}
$$

for sufficiently large $L$. Indeed $X_p\le2kB$, so the single-face exponential minus one is bounded by $C_\lambda e^{c X_p}/V$ there. Expand the product of one plus these differences and use (2) for every subset. The sum is bounded by $(1+C'_\lambda/V)^{6V}$. The cubic also controls all the smaller powers in (3). This proves uniform integrability of the required powers of the ratios and their derivatives. Differentiating a normalized exponential subtracts the tilted mean of $\dot F_t$. Hölder, (2) and (4) now prove (1).

The $O(1)$ degrees of freedom in (3) are intensive ultraviolet averages, so at this scale their deterministic parts cancel in the normalized law. A pointwise estimate before normalization generally misses that cancellation. For example $V r_b^2$ at the two-color window can grow as $B^2$.

## 4. Why a comparison of the whole density stops working

We next give an obstruction **on the interacting box**. Let $\mathcal A(P,Q)=\int\sqrt{dP\,dQ}$ be the affinity. At either end even a retuning of the plaquette coefficient by a bounded amount cannot remove all local fluctuations of the log likelihood. For $B$ sufficiently large and $|b-B|\le C_0$, the uniform bounds are

$$
 \begin{array}{ll}
 -\log\mathcal A(P,Q)\ge c V/\kappa^4
        & n=2,\quad b/\kappa\le r_0,\\
 -\log\mathcal A(P,Q)\ge c_n V/(B^2\kappa^2)
        & n\ge3,\quad b/\sqrt\kappa\le r_0(n),\\
 -\log\mathcal A(P,Q)\ge c_N V\kappa^{12}/B^2
        & N\ge3,\quad 0\le\kappa\le\kappa_0(N).
 \end{array}                                                     \tag{5}
$$

The constants are positive for sufficiently small fixed expansion radii. All three are lower bounds on a probability comparison cost. They are **not** lower bounds on the spectral comparison cost of the marked Grams.

### Two separated derivatives

Take two parallel positive direction-one bonds $e,f$ displaced from each other by two steps in direction two. No elementary plaquette contains both. On each choose a left derivative $D_e,D_f$ along a fixed Hermitian generator $T$ of trace zero with $\operatorname{tr} T^2=1$, using $e^{iuT}$. In the third case transport the second generator to its tail by the two intervening direction-two links. This makes the two directions agree in the small rectangular loop frame. The transport is independent of the two differentiated links. Let $\mathcal D=D_e^j D_f^j$ with $j=2,3,1$ respectively in the order of (5). Thus $\mathcal D$ kills an arbitrary sum of single-plaquette weights. The test removes the choice of matching coefficient before estimating any error.

Write $F$ for the log likelihood up to a constant and $P_s\propto e^{s F}P$, $0\le s\le1$. In all three cases the connected estimates of [sphere force §§3–6](sphere-force.md) give $\sup|F|\le C V$ after constant subtraction. Hence the log partition comparison in §2 and the elementary exponential Markov bound give

$$
                 \mathbb E_s\sum_p S_p\le C V/B.
$$

For instance use Jensen on $\mathbb E_s e^{B\sum S_p/2}$ and compare to $Z(B/2)/Z(B)$ at a multiplicative cost $e^{2 C V}$. Translation and axis symmetries, or the bound on the sum followed by translation symmetry for each plane, give $\mathbb E_s S_p=O(B^{-1})$. Thus all faces in any prescribed fixed patch are close to identity in mean chord, also for the interpolating **normalized** law. Only the local action of the derivative needs this estimate. No mixing estimate is used.

Let $\lambda$ denote $r_b^2$, $b^2/\kappa$ or $\kappa^6$ respectively. For the chosen pair,

$$
                        \mathbb E_s\mathcal D F\ge c\lambda.        \tag{6}
$$

Here is the calculation of the nonvanishing coefficient.

* At the two-color end the square of a single defect gives zero under the mixed derivative. The two adjacent $12$ squares filling the rectangle give $(17/32)r_b^2(1+o(1))$. Each differentiated face has second derivative $\Re\operatorname{tr}(T^2 h_p)$ in the appropriate orientation and frame, tending to one uniformly in the generator orientation. The adjoining pair containing $e$ and $f$ in separate faces has a unique shared bond, halfway between them.
* At the higher old end take $T$ proportional to $\operatorname{diag}(1,1,-2,0,\ldots,0)$. For the common bond $g$ of the two squares, $D_e^3 J_g$ tends to $\operatorname{tr}T^3/n$ and so does $D_f^3 J_g$. Indeed the imaginary trace of the varied holonomy has third derivative $-\epsilon_{pe}\operatorname{tr}T^3$ at identity and the two parallel boundary incidences are opposite. The only possible term of $\sum J_g^2$ containing both outer bonds comes from that common bond, with two orders. The result is $(b^2/\kappa)(\operatorname{tr}T^3/n)^2(1+o(1))$.
* At the new end there is just one six-cycle containing $e,f$. Four more links are required to travel the two transverse steps in each direction. The test directions are parallel transported along one of those two paths, so the mixed derivative of $S_C$ tends to $-1$. Indeed the nearly flat expression reduces to $N-\Re\operatorname{tr}\exp(i(u-v)T)$ at identity. The rectangle chord is bounded by the sum of its two face chords. The coefficient from (11) is therefore $2m_\kappa^6(1+o(1))$.

The $o(1)$ terms here refer to the displayed leading interactions as $B\to\infty$. The uniform local derivative estimates for the **remainders** give additional errors bounded by $C\lambda$ times $r_b+1/\kappa$, $b/\sqrt\kappa+1/\kappa$ or $\kappa^2$ respectively. Reduce the fixed expansion radii once to obtain (6).

### Adding the tests without assuming independent boxes

Choose a positive-density packing of the bond pairs with disjoint fixed collars, and index them by $i$. Use product Haar as reference and let $\ell_s$ be the log density of $P_s$. Define the centered variables

$$
                 Y_i=e^{-\ell_s}\mathcal D_i e^{\ell_s}.
$$

Repeated integration by parts on the two links gives $\mathbb E_s Y_i=0$ and $\mathbb E_s(FY_i)=\mathbb E_s\mathcal D_i F$. The total derivative order is even. The transported directions are held fixed in this integration. We claim

$$
                      \mathbb E_s\left|\sum_i Y_i\right|^2
                                       \le C V B^{2j}.            \tag{7}
$$

For any of the individual derivatives $D$, the absolute second derivative of $\ell_s$ is at most $C B$, uniformly. Haar integration by parts of $(D\ell_s)^{2a-1}$ gives $\mathbb E_s|D\ell_s|^{2a}\le(2a-1) C B\,\mathbb E_s|D\ell_s|^{2a-2}$. All fixed moments of the first score therefore cost $O(\sqrt B)$ in norm. Each derivative of order at least two costs $O(B)$ pointwise for the finitely many orders needed. In a product-rule expansion of $Y_i$ this gives $O(B^j)$ in each fixed moment, paying at most a square root of $B$ per derivative.

For $i\ne l$ use $\mathbb E_s Y_i Y_l=\mathbb E_s\mathcal D_i Y_l$. Derivatives at $i$ cannot hit the coefficients in the frame of $l$. They must hit one or more derivatives of $\ell_s$ based at $l$. Every differentiated factor so hit is bounded by $C B e^{-c\,{\rm dist}(i,l)}$ by the local derivative estimate. This includes the bounded-range bare action. There are at most $2j$ factors in each term before or after taking these extra derivatives. Bounding each by $C B$ with at least one exponential gain gives a summable row bound $C B^{2j}$. Together with the diagonal estimate this proves (7). The argument is for the true tilted interacting law, without independence of the packed measurements.

By Cauchy, (6) and (7),

$$
                  \operatorname{Var}_{s} F
                        \ge c V\lambda^2/B^{2j}.
$$

Finally $p(s)=\log\mathbb E_P e^{sF}$ has second derivative $\operatorname{Var}_{s} F$. The midpoint deficit $[p(0)+p(1)]/2-p(1/2)=-\log\mathcal A$ is at least one eighth of the uniform lower bound on $p''$. Substituting $\lambda,j$ proves (5). In particular $1-\operatorname{TV}(P,Q)$ is at most this affinity and tends to zero in the last column of the table.

## 5. What can and cannot be inferred about a minimum rank

The real-character cancellation makes the $2\to3$ step **easier at the old end** than the corresponding uniform calculation at $3\to4$. There is a concrete scale comparison even after averaging. Compare fixed values of the respective small expansion parameters, $b/\kappa$ fixed small for $n=2$ versus $b/\sqrt\kappa$ fixed small for the larger blocks. In either case the full-law overlap vanishes with the cutoff even though the conditional interaction is analytic. At the released end the rectangle obstruction works at every fixed rank. The constants need not be uniform in a joint large-rank and small-mesh limit.

Thus no fixed starting rank removes the obstruction to this whole-law method. It would also be incorrect to infer a minimum rank for the **physical** induction from the sizes of these sufficient windows. In particular larger $n$ gives more old directions, but the phase term is present at every $n\ge3$. At fixed $n$ even a small positive coefficient is multiplied by a diverging number of independent derivative tests.

For the next comparison retain only separated time responses. The normalized Wilson laws can become nearly disjoint because they resolve microscopic curvature differences in every cell. That difference need not transmit a single additional low-energy state. At rank three the concrete first remaining source is the six-cycle combination in (3). At the old end it is $P_2$. The equivalent of (7) for positive **physical** separations would have to remove the extensive short-distance variance, including normalization and insertion contacts, before testing the amplified time directions of [rank spectrum (9)](rank-spectrum.md#4-a-fixed-rank-step). Neither (1) nor (5) supplies the central part of that comparison.
