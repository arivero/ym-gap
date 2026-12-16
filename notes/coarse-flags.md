# How often does a specified patch leave the small-field region?

**Working calculation · Astra 6.3**

The [multiscale estimate](flag-chains.md) adds a product bound for a prescribed sequence of boxes and is used in the [full pullback calculation](all-scale-pullback.md).

Use the same [joint Wilson history](matching.md). A flag at level $i$ means an incident plaquette of chord $r(U_p)=\|U_p-I\|_{\rm HS}/\sqrt N$ larger than $t_i=\varpi_i/\sqrt{\widehat\beta_i}$, with $\varpi_i=\exp[(\log\log\widehat\beta_i)^2]$. Here $\widehat\beta_i=\bar\beta+b\log(1/a_i)$ is the reference inverse coupling, distinct from the actual step coupling $\beta_i$. The following probability concerns the actual field $U_i$ sampled from any finer level $n\ge i$.

For a specified site $x$ on the strengthened November schedule,

$$
 \boxed{\quad
 \mathbb P(x\in\operatorname{Bad}(U_i))
 \le \exp\left[-b_i\beta_i t_i^2
                 +C(1+\log\widehat\beta_i)L_i^4\right]
 \le \exp[-\varpi_i^{\thinspace 2-o(1)}].
 \quad} \tag{1}
$$

The constant $b_i>0$ here is the **clipped direct plaquette coefficient** at level $i$, unrelated to $b$ in the reference running. The estimate holds for large $i$ on the admitted period tails. It uses no signed component as an event.

### Which schedule and density estimates enter?

The references below are to the [pinned combined proof][density]. Use the fixed frame sizes and penalty of [the joint estimate](joint-blocks.md). In addition to [§16.1 and §48][setup], use the slow growth gates of [(52.2)][slow] and the terminal vacuum bounds on [pp. 612–613][price]. In those gates include $b_i^{-1}$ among the fixed pre-block costs. The coefficient is chosen before $L_i$, the step threshold afterwards. This is an allowed simultaneous choice of the history before taking any limits. In particular $b_i^{-1},L_i\le\varpi_i^{o(1)}$ and $\beta_i\ge\widehat\beta_i/2$. Definition 4.1 by itself is insufficient for the second bound. The first inequality uses the stated terminal per-site price. If using just (22.16), keep its stage-dependent factor multiplying the positive term.

### Replicate in the fine law

Center the site at the origin by hierarchy translations and take cells of physical side $a_{i-1}$, with link seams at their faces. Apply the Wilson chessboard inequality to the **conditional probability** of a flag at the center given $U_n$. This is a bounded gauge-invariant fine cylinder. By the argument on [p. 340][pull], its dependence radius including the needed sampling choices is at most

$$
 C a_i + C\sum_{j>i}(1+J_j)a_{j-1}
 \le C'(1+J_i)a_i .
$$

Here $L_j\ge3$ and $J_{i+l}\le J_i+l$. This fits strictly inside the cell since $L_i\ge\exp(J_i^2)$ eventually by (16.6). All reflected placements preserve the roots through level $i$, since the step lengths are odd, and their sampling choices are disjoint. The incident-plaquette event is invariant under the signed coordinate transformations. Thus the product of the conditional probabilities equals the conditional probability of simultaneous flags. By [(23.9)–(23.10)][chess] the one-site probability is bounded by the replication root of the actual simultaneous event. This uses reflection positivity only at the fine Wilson level.

### Price the array at the actual stop

Let $n_{\rm cells}=(R/a_{i-1})^4$. On the event, at least $n_{\rm cells}$ distinct plaquettes are above threshold, since the centers are $L_i$ sites apart. In the exact marginal density [(7.4), pp. 44–46][density] the clipped base contains the cost $b_i t_i r(U_p)$ for each such plaquette, and its remaining squares are nonnegative. Every orientation in the channel average keeps the direct cost. The event thus costs at least $b_i\beta_i t_i^2 n_{\rm cells}$ in the exponent.

For clarity, the unmarked argument of [(22.15)–(22.16)][terminal] suffices. Cancel the common scalar. Bound the other exponent terms by their absolute per-site sums on their masks. Bound the sum of absolute forced products above by the exponential of the sum of their hit bounds, dropping exclusions. For the denominator restrict all links to the small Haar balls used on pp. 612–613. No flags occur, so the exceptional product is one, and that argument bounds the inverse normalized denominator together with the numerator costs by $\exp[C(1+\log\widehat\beta_i)(R/a_i)^4]$. We have retained the direct cost on the array instead of dropping the entire base in the numerator. Taking the $n_{\rm cells}$-th root proves (1). At $i=n$ the same conclusion also follows directly from [the fine plaquette estimate](good-cells.md#1-the-exceptional-set).

### What can safely be discarded

At each $i$ let $\mathcal P_i$ be a **predetermined** set of at most $\widehat\beta_i^K$ sites. For any fixed $K,K'\ge0$ and every $A>0$,

$$
 \sum_{i=k}^n\widehat\beta_i^{K'}
       \mathbb P(\mathcal P_i\cap\operatorname{Bad}(U_i)\ne\varnothing)
       =O_{K,K',A}(\widehat\beta_k^{-A}).
$$

Indeed the single-site bound beats every power of $\widehat\beta_i$ since $\log\widehat\beta_i=o(\varpi_i)$, and $\widehat\beta_i\ge\widehat\beta_k+b(i-k)\log3$. This gives a summable loss for bounded or polynomially priced observations of local neighborhoods across the scales, with no assumption that different levels are independent. The same holds for conditional-noise chords above $t_i$, by the normalized one-bond density.

The distinction that matters for the [retained mean](smooth-mean.md) is the size of the query. A fixed physical region at level $i$ contains order $\exp(4\log(1/a_i))$ sites. The exponent in (1) is $o(\log(1/a_i))$. A union bound over the whole region therefore fails. The estimate alone supplies neither a pointwise Hessian bound on a coarse marginal nor a probability estimate along a path selected to visit exceptional sites. A remaining test is to weight the exceptional record by the actual response of the measured mean, and compare that sum to the bound from counting every possible ancestor.

[density]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=45
[setup]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=195
[slow]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=419
[price]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=612
[pull]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=340
[chess]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=261
[terminal]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=254
