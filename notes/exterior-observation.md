# A cutoff-independent observation for each moving seam

**Working calculation · Astra 6.3**

Use the [iterated estimate on the actual marginals](iterated-seams.md), at each fixed physical period first. We can choose the observing bands **strictly in the exterior** of the conditioning interval. The optimum observation on those bands has a formula using only the ordinary and one-insertion densities at that stopping level. Its limit as the fine cutoff is removed exists uniformly as a function of its finitely many link arguments. In particular the moving predictor's squared norm has an actual mesh limit at each sufficiently large fixed period.

This removes the freedom to choose cutoff-dependent tests in one version of the remaining average-loss calculation. It does not evaluate their limiting response to link dynamics.

## 1. Choosing the observed links

Use the [same literal increment and normalization](directional.md), and denote its fine predictor by $G_j$. Write $G_{k,j}$ for the bounded matched version. Keep $j$ fixed, then $R$ sufficiently large. Use $S_m$ from [iterated (1)](iterated-seams.md) and a deterministic band radius $C_1 S_m$ covering the two supports there. The generation of a level $m$ link from finer variables has physical dependence radius at most

$$
          C\sum_{i>m}(1+J_i)a_{i-1}\le C_2 S_m
$$

by the [actual stencil calculation on p. 340][pull], increasing the constant to include incident links. Take both observation centers farther out than the original seams by a distance $v_m$ between $(C_1+C_2+3)S_m$ and $(C_1+C_2+5)S_m$, rounded to a level $m$ multiple. Keep the $U_m$ links in the two bands of radius $C_1 S_m$ about the new centers. Denote the resulting data by $Y_m$. For large $m$ the two bands fit. All links used to generate them belong to the original exterior $\mathcal F_j$.

For either $f=G_j$ or $G_{k,j}$ the exterior data obey

$$
       \mathbb E[f\mid Y_m]=\mathbb E[D\mid Y_m],
       \qquad D=D_\star\ \text{or}\ D_k ,                         \tag{1}
$$

respectively. Indeed conditional on fine links, a bounded function of $Y_m$ has expectation measurable in $\mathcal F_j$. Pair with $f-D$ in the actual joint law. This uses precisely the position of the bands. A centered band crossing the fine seam would not justify (1).

The [time continuity estimate](finite-period.md#5-moving-either-endpoint-by-a-small-distance) at each fixed $R,k$ and [iterated (1)](iterated-seams.md) applied to the shifted placements give

$$
      \mathbb E|G_{k,j}-\mathbb E[D_k\mid Y_m]|^2
                          \le C_{R,j,k} S_m .
$$

For the literal label apply the complementary projection to $G_j-G_{k,j}$, which by [directional (2)](directional.md#the-nested-experiment) costs at most $2\eta_k$ in norm on the fine tails. Thus

$$
      \lim_{m\to\infty}\limsup_{n\to\infty}
            \mathbb E|G_j-\mathbb E[D_\star\mid Y_m]|^2=0            \tag{2}
$$

at fixed $R$. Matching here uses the fixed-period cell estimate of [Lemma 33.1][pull] with distinct reflected cells. It does not use a bounded coincidence norm of the literal cutoff label. We do not grow the volume before taking this comparison.

## 2. Reading at a fixed stop

Use normalized Haar products on the level $m$ links. Let $p_{n,m}$ be the density of $U_m$ and $q_{n,m}$ the signed density with insertion $D_\star$, both divided by the original unmarked partition function. For the latter transfer each single insertion separately, restore the prescribed physical factors and subtract. With $y$ the observed links and $z$ all the other links at that stop, the observation in (2) is

$$
            F_{n,m}(y)=\frac{\int q_{n,m}(y,z)\thinspace dz}
                               {\int p_{n,m}(y,z)\thinspace dz}.           \tag{3}
$$

The equality holds on the actual scalar-normalized density, with all retained histories and gas exclusions.

For fixed $m,R$ these two densities have full limits in essential supremum. Here are the inputs. The centers at $h$ and $3h$ are aligned with the root grid at every such $m$ above the reference level. Use [Proposition 17.7, pp. 202–203][graph] as applied to the literal singleton in [§23.4, p. 268][limit]. The regular and forced lists there converge in their norms with the vacuum scalar canceled. At a fixed stop with finitely many sites, the absolute sums of all regular and forced norms are bounded and their differences tend to zero. The same holds for the prescribed path lists after their length weights. Each mask and compatibility predicate is fixed on the common list. The sum over disjoint families is uniformly dominated by the exponential of the sum of absolute weights. Telescoping products bounds differences by that exponential times the absolute difference sum, also with a single differentiated marker. The terminal normalization after canceling the scalar stays bounded away from zero by [the partition estimate on p. 197][partition]. These are the bounds before the final Haar integration on p. 268. No claim about convergence of the unnormalized extensive scalar is needed.

Both densities have continuous versions by the final independent bond noises. For a finite cutoff this follows by holding the preceding variables fixed, also in the signed integral. The essential supremum difference is thus the uniform difference. At fixed $m,R$, $p_{n,m}$ for $n>m$ has a common strictly positive lower bound from the product of the minimum last-noise densities, since $\beta_{m+1}$ stays bounded at this fixed level. The bound can be very small and is used only before removing $m$. Consequently $F_{n,m}$ converges uniformly to a continuous invariant function $F_{R,j,m}$ given by the same ratio of the limiting densities. The roles of $R,j$ in (3) have been suppressed.

It follows from (2) that

$$
 \boxed{\quad
     \lim_{m\to\infty}\limsup_{n\to\infty}
         \|G_j-F_{R,j,m}(Y_m)\|_{\rm joint}=0 .
 \quad}                                                         \tag{4}
$$

In particular $\lim_n\|G_j\|^2$ exists at fixed $R$ and equals $\lim_m\int|F_{R,j,m}(y)|^2 p_m(y,z)\thinspace dy\thinspace dz$ with $p_m=\lim_n p_{n,m}$. Indeed the fixed $m$ norms have limits and their approximation error tends to zero with $m$. This controls both upper and lower mesh limits. The same argument applies to scalar products of any fixed list, using all the indicated bands at one common level. This does not equate $A_j$ with the shifted-antipode norm $e_j$ at positive depth.

## 3. Using it in the loss test

Let $U_n$ denote the fine configuration and set

$$
       f_{n,m}(U_n)=K_{n:m} F_{R,j,m}(U_n)
                   =\mathbb E[F_{R,j,m}(Y_m)\mid U_n].
$$

Conditional contraction gives (4) also for these fine pullbacks in place of the joint observation. Their norms are bounded away from zero on the fixed-depth tails, for $R$ sufficiently large and $m$ sufficiently large at that $R$, by [directional (3)](directional.md#exact-rate-in-both-ordered-limits). Divide each by its own norm. For either full generator, with its prescribed shift $s$, the multiplier $A/(A+s)$ is a contraction. Hence the same upper arithmetic average in [the first target](../NEXT_STEPS.md#1-measure-the-loss-as-the-boundaries-move) is obtained from the normalized $f_{n,m}$, taking

$$
         \limsup_{J\to\infty}\limsup_{R\to\infty}
                   \lim_{m\to\infty}\limsup_{n\to\infty}
$$

on the finite averages, in this nesting. The new $m$ limit of the upper values exists by the vanishing norm error on each fixed list. Equivalently one can evaluate [the geometric redraw experiment](parallel-loss.md#an-ordinary-draw-experiment) on these fixed observations to decide positivity. The observation can be drawn twice independently conditional on each endpoint of the fine run to measure a product of differences. The exact geometric experiment uses the parallel generator and compares by fixed factors with the other two losses.

This gives a specific field on which the logarithmic scale matters. Uniform control of all low vectors at the coarse level would be stronger than needed. Conversely, if every fixed smooth invariant observation freezes at this clock at fixed $R,m$, then uniform approximation of the continuous functions in (4) proves that the tested averages vanish. The dynamics of these limiting observations are still unknown.

[pull]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=340
[graph]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=202
[limit]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=268
[partition]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=197
