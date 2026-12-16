# PionGap's local-smear strategy cuts the Wilson variance exponent in half

**Working calculation · Astra 6.3**

[PionGap's compact-spin Theorem 3 and (20)][spin] keep a physical smear **inside** the estimate before removing a cutoff. A point reading can have much larger ordinary variance than the smeared reading. The spin proof uses correlation inequalities for the ferromagnet and two angular planes. Here reflection in a coordinate plane bounds the Wilson pair costs, and the forward cone preserves the measured edge. The [energy-density theorem][energy] supplies the last factor two. No identification with a pion field is used.

Keep the [fixed stress reading](matching.md), $d=h$, $u=2h$, and $s_k=\log(1/a_k)$. For diffusion or single-link draws, let $\gamma$ be the [link rate](wave-window.md) at the chosen threshold and $w_k$ the ordered upper limit of the squared slow norm on $D_k$. Then

$$
 \boxed{\quad w_k\le e^{-\delta s_k+o(s_k)}\quad
 \Longrightarrow\quad
 M_{\ast}\ge\frac{\gamma\delta}{4+\delta},\qquad
 \Delta_\alpha\ge\frac{\gamma\delta}{2(4+\delta)}.\quad} \tag{1}
$$

It suffices to have $\delta>0$ on an unbounded subsequence. Here $M_{\ast}$ is [the common measured edge](matching-cost.md) and $\alpha$ denotes any phase. This improves the denominator $8+\delta$ from the direct point cost. A small-window lower obstruction also improves. For $M_{\ast}<b<\gamma$ and all sufficiently large $k$,

$$
 w_k\ \ge\ \exp[-(4b/(\gamma-b))s_k-o(s_k)] . \tag{2}
$$

## The physical average

Take a smooth nonnegative density $g$ of integral one supported in the four-dimensional cube of radius $r<h/8$ about zero, even in time. Later we choose $r$ small enough to preserve a specified energy window. Use an intermediate grid of side $a_l$, $l=l(k)<k$, with

$$
 s_l/s_k\to1,\qquad
 a_l/a_k\ge C_{\ast} (1+J_k+M_k^2).
$$

Here $J_k$ is the kernel smoothing order, $M_k$ the localization radius in [§16.1][schedule], and $C_{\ast}$ is a sufficiently large fixed constant. Take the largest admissible such $l$. The right side has logarithm $o(s_k)$, and the log jump $\log L_{l+1}=o(s_l)$ by Definition 4.1. Thus this choice works. At fixed $k$ put

$$
 P_k^g=\sum_{y\in a_l\mathbb Z^4} p_y\tau_y P_k,\qquad
 p_y=\frac{g(y)}{\sum_z g(z)},\qquad D_k^g=(1-\tau_u)P_k^g .
$$

Each sum is finite and $\max_y p_y=O_g(a_l^4)$. Every placement is on the fine torus. This only uses literal translations of **the same** matched cylinder, including its coefficients and blocking offset translated as a whole. It does not rematch a new label on a varying hierarchy. Translation invariance of each link generator gives $\|S D_k^g\|\le\|S D_k\|$ for its slow projection $S$.

## Controlling the ordinary pairings

Here are the scale details needed in using [the November construction][grid]. Use a centered link-seam tiling and its replication seminorm $z_{a_i}$, (23.9). At each $m_0\le i\le l$ and for the finitely many needed reflections we have, uniformly on the ordered tails at fixed $k$,

$$
            z_{a_i}(P_k)\le a_i^{-4}\exp(o(s_k)). \tag{3}
$$

Only the centered version is needed. To check the dependence on $i$:

1. By p. 340 the support and choice radius is at most $C(1+J_k)a_k$, using the geometric sum of finer lengths. It fits strictly inside the centered $a_i$ cell, with radius at most $a_i/4$ by the choice of $C_{\ast}$. The copied choices are disjoint, so the replication of the separate pullbacks is the joint expectation of the corresponding level-$k$ cylinders.
2. Use the first admitted stop $j\ge i$ with $a_i/a_j\ge c_1 M_j^2$ in [(23.13)][cells]. Then $j\le k$. The copies are aligned through $j$ and satisfy the separation requirements there and at all finer levels. Their singleton coordinates have the same bounds as the translated origin columns through this stop. Matching was imposed at the coarser $m_0$ for the isolated origin column. A joint transfer past $j$ is unnecessary, as specified for (23.15) on p. 264.
3. For example subtract the literal representative. Use the joint initialization (33.3) and its signed restriction on pp. 338–340. Its $e^{o(s_k)}$ cost uses the fixed weight, stencils, site multiplicities and the terminal coordinate bound at $m_0$. The marker separation needed for the new replication is exactly the one just checked. By (22.6) and Theorem 22.4 the per-copy envelope at $j$ costs at most $e^{o(s_k)}e^{-\zeta(s_k-s_j)}$ for the scheduled discrepancy exponent $\zeta>0$. The alignment needed for the isolated estimates follows by translation to the center of each copied array through $j$, using the common hierarchy-preserving offsets there.
4. Instead of treating the fixed-stop constant in (23.15) as uniform, use the actual terminal price [(22.15)–(22.16)][terminal]. After the replication root it costs $a_j^{-4}$, subexponential marker factors and

   $$
   \exp[C_{J_j,L_j}(1+\log\widehat\beta_j)(a_i/a_j)^4].
   $$

   By minimality of $j$, $a_i/a_j\le C L_j M_j^2$ for large $i$. The delay and log-length comparisons in (23.14) give $o(s_j)$ in this exponent and $s_j-s_i=o(s_j)$. This is uniform as $o(s_k)$ over the indicated range, splitting off finitely many small $i$. Dropping the discrepancy gain and adding the literal term from Lemma 23.2 proves (3). At a **fixed** side $h$ keep the discrepancy gain, giving $z_h(P_k-O)\le\eta_k\to0$ for the literal cutoff $O$.

For a pair of different translates at maximum-coordinate separation $d_0$, take an axis attaining it. Reflect across the normal midpoint plane. Either a site or a link seam is available and the supports fit on the large-period tails. Cauchy–Schwarz bounds the absolute expectation by the two reflected self norms, removing all transverse displacements. In detail let
$B_F(t)=\omega((\Theta_0 F)\tau_t F)$
on this axis, with the shape $F$ centered at zero. If $a_i\le d_0<a_{i-1}$, the values of $B_F$ are nonnegative and log convex on the fine steps from $a_i$ through $R-a_i$. Indeed put the two centers at distances $(t-a)/2$ and $(t+a)/2$ on the same side of a common seam. The off-diagonal pairing is $B_F(t)$ and the two diagonals are $B_F(t-a)$ and $B_F(t+a)$. This bounds the sequence by its two endpoint values even when there are zeros. At both endpoints the centers are on distinct centered $a_i$ cells, so (23.10) gives the square of the bound (3). Use the reflected shape as necessary on the left. The use of both seam parities and of gauge-invariant functions is essential here.

For the ordinary norm of $P_k^g$, all nonzero separations are at least $a_l$ and less than $h$. The above estimate and $\log L_i=o(s_k)$ uniformly over this range give an absolute pair cost at most $e^{o(s_k)}d_0^{-8}$. The diagonal costs $C_k^2\le e^{8s_k+o(s_k)}$. Summing at fixed first point and using $\sum_{z\in\mathbb Z^4\setminus\{0\}}|z|_\infty^{-8}<\infty$ gives

$$
 \mathcal U\|D_k^g\|^2
 \le 4\mathcal U\|P_k^g\|^2
 \le C_g e^{o(s_k)}(a_l^4 e^{8s_k}+a_l^{-4})
 \le e^{4s_k+o(s_k)}. \tag{4}
$$

This remains a divergent upper bound. PionGap's uniform smear moment hypothesis for compact spins is stronger.

## Preserving the physical edge

For reflected pairings of $P_k^g$ at any fixed delay, every pair of individual centers has temporal separation at least $2h-2r>h$. The same midpoint and endpoint argument at fixed side $h$ applies with **different** shapes on the two sides. Telescope the two replacements with the literal field, giving a vanishing error by the last part of (3) and Lemma 23.2. The weights sum to one. At fixed $k$ take the ordered limits for the finite list of literal pairs using [point convergence](propagation.md#4-removing-c_k-and-matching-the-two-cells). Then let $k\to\infty$ to take an ordinary Riemann sum on a compact separated set. Thus the averaged increment measure in [the transfer calculation](transfer.md) picks up just the multiplier

$$
 \left|\int g(y)\exp[-E y_4+i\mathbf p\cdot\mathbf y]\thinspace d^4 y\right|^2.
$$

This also follows by applying translations to the padded physical vectors. With $B=-u^{-1}\log(e_1/e_0)$ from [the two point readings](matching-cost.md#results), take $r$ so small that $\sqrt3\thinspace r(B+1/h)<\pi/2$. The transform has strictly positive real part for $E\le B+1/h$, by $|\mathbf p|\le E$. Since $M_{\ast}\le B$, the infimum of the measured support is unchanged. This argument uses no positivity of unsmeared spatial stress correlations.

The fixed-$k$ smeared readings still give the two positive Hankel tests. Their supports have a fixed padding margin. Apply [the positive spectral mass comparison](matching-cost.md#use-positivity-before-comparing-late-times) with the cost (4) and the same edge $M_{\ast}$. This proves (1)–(2). For translated block draws, a corresponding result holds with the slow-weight hypothesis on the **smeared** vector itself, if the tiling step divides $u$ and the smear is even in time. Fine translations of the original vector need not commute with that generator.

## A second use of the pion result

[PionGap (17)–(18)][tilt] now apply directly to the positive limiting smeared increment moments $e_n^g=\int x^n\thinspace d\sigma_g(x)$, $x=e^{-uE}$. In particular the susceptibility
$\chi=e_0^g+2\sum_{n\ge1}e_n^g$
is finite since $(1-x)^2$ is already in the measure and the time support has a positive margin. Define

$$
 dP=\chi^{-1}\frac{1+x}{1-x}\thinspace d\sigma_g,\qquad
 b_j=\int\left(\frac{u^2 x}{(1-x)^2}\right)^j dP .
$$

Summing the two geometric series gives the normalized two-sided Fourier transform at angle $\theta$ as the average of $[1+4x\sin^2(\theta/2)/(1-x)^2]^{-1}$ under $P$. The exact identity from the pion test is

$$
 \sup_j b_{j+1}/b_j=\frac{u^2}{4\sinh^2(u M_{\ast}/2)} .
$$

Interpret a divergent moment or a zero edge as infinity. Log convexity and the root test prove the formula. Equivalently a positive exponential tilt of the time sum exists exactly at positive edge. Unlike the ferromagnetic cylinder argument of [PionGap §5][spinward], ordinary finite susceptibility alone here is automatic. The missing estimate is a **common** ratio bound or one of the slow-weight bounds above.

[spin]: https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/lattice/pion-spin/gap.md#8-the-gap-of-the-limiting-field-from-one-local-pion
[energy]: https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/papers/energy-density-gap/paper.md
[tilt]: https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/lattice/pion-spin/gap.md#one-tilted-susceptibility-at-fixed-physical-scale
[spinward]: https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/lattice/pion-spin/gap.md#5-a-direct-lower-bound-and-an-equivalence-with-susceptibility
[grid]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=336
[cells]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=262
[terminal]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=254
[schedule]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=195
