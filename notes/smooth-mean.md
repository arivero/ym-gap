# Differentiating the retained mean without a seam term

**Working calculation · Astra 6.3**

The hard tests in [the joint variance estimate](joint-blocks.md) give an orthogonal projection, but the list of retained links jumps when a test changes. Here we construct a randomized version and differentiate **after averaging the tests**. The mixed-derivative and probability estimates are on the joint law of the actual block fields. No derivative through a sampled predictor branch is asserted.

Use exactly [the same history and reading](matching.md), the prefix $n\to m$, $D=\prod_{i=m+1}^n d_i$, $W=U_m$, non-tree variables $Z$, and $\delta=D^{-80}$ of [the joint calculation](joint-blocks.md#1-independent-integration-coordinates-on-the-joint-law). Let $\nabla_{\rm joint}$ use the sum metric $-\operatorname{tr}(XY)$ on the independent group coordinates $(W,Z)$ after the simultaneous tree choice. The fine energy $\mathcal E$ uses the original Wilson links.

For a real gauge-invariant form vector $f$ there is a positive, constant-preserving linear averaging operation $f\mapsto H_f(W,Z)$ satisfying

$$
 \boxed{\quad
 \|H_f-f\|_{\rm joint}^2\le C D^{30}\beta^{-1}\mathcal E(f),
 \qquad
 \mathbb E|\nabla_{\rm joint}H_f|^2
       \le C(D^{100}+D^{190}/\beta)\mathcal E(f).
 \quad} \tag{1}
$$

In the first norm evaluate $f$ at the fine field in this joint law. At each point $H_f$ uses $W$ and only the $Z$ coordinates in neighborhoods of exceptional tests as made precise below. The constants are independent of volume. For $r(1+\log\log\widehat\beta_n)^2=o(\log\widehat\beta_n)$ the energy loss factor is $\beta^{o(1)}$. This is an upper bound on the cost of the whole prefix. It gives no constant uniform in the total length of a history reaching a fixed physical scale.

## The random record

Use a separate coin for each relative edge test and bottom plaquette test, independent given $(W,Z)$. For a size $l$ (the small log norm of the relative edge, or the bottom chord) the probability of passing is $p=\cos^2\theta(l/\delta)$ where

$$
 \theta(y)=\begin{cases}
 0&y\le1/2,\\
 2\pi(y-1/2)^2&1/2<y<1,\\
 \pi/2&y\ge1 .
 \end{cases}
$$

For relative links outside the chart take $p=0$. The probability, including the zero extension, is $C^1$. The log of the pass probability is concave in the active Euclidean log ball. Indeed $-2\log\cos$ is increasing and convex on $[0,\pi/2)$ and $\theta(|a|/\delta)$ is convex on the open ball. Its divergence at the boundary creates no difficulty for the convex-domain inequality, by exhaustion with smaller balls.

For an outcome $\sigma$ retain $W$, the failed locations and the same $10D$ buffer of relative links as in the joint calculation. Write $y$ for these continuous retained coordinates and $x$ for the active logs. Let $H_\sigma(y)$ be the expectation of $f$ given this information. Every active relative edge test has passed. Its pass probability is a factor of the conditional density. Other coin factors depend only on $y$ and cancel in the conditional expectation. We have precisely the same active product domain and the same Hessian lower bound as in [joint (5)](joint-blocks.md#3-coercivity-from-the-fine-curls-and-the-measured-discrepancies), with added convex one-variable costs. Consequently for
$K=C D^{30}/\beta$,

$$
 \operatorname{Var}_\sigma(f\mid y)\le K\thinspace \mathbb E_\sigma[|\nabla_{\rm fine} f|^2\mid y].
 \tag{2}
$$

The gradient on the right is the original link gradient. The probability bound for ever needing a coordinate remains of the form [joint (2)](joint-blocks.md), since in the rarity proof $CD^7 D^{-100}<\delta/2$. This applies also to the **union of possible buffers** at given fields. Indeed a failure is possible only for a test larger than $\delta/2$. The set of such locations, including a fixed additional neighborhood to read their tests, suffices to evaluate every outcome of positive probability. The algorithm still has to locate those failures.

## Derivative at a fixed pattern

First take $f$ smooth. In a neighborhood of compatible $y$ write the active log density as $-\mathcal V(x,y)$ up to a scalar depending on $y$. Keep only terms in the action involving active variables, the active Haar factors and active pass factors. All other terms, including any irregular sampling likelihoods, are independent of $x$ and cancel. Every row involving $x$ has its complete potential stencil on the analytic branch, even for the active logs in the closed balls. This is the reason for the buffer. For the normalized active integral the same formula extends smoothly in $y$ a little beyond these constraints at fixed $\sigma$, using the small-chart margins there. Only $C^1$ regularity in $y$ is needed.

For a unit direction $v$ of the retained product metric,

$$
 \partial_v H_\sigma=\mathbb E_\sigma[\partial_v f\mid y]
                 -\operatorname{Cov}_\sigma(f,\partial_v\mathcal V\mid y).
$$

Two bounds control the entire differential.

* At fixed active logs, each fine variable is a relative link times at most one copy of a bottom bond. A given bottom bond has at most $(\prod L_i)^3$ fine crossing copies. Left and right translations are isometries. Thus $|\nabla_y f|^2\le C D^4|\nabla_{\rm fine}f|^2$.
* The mixed derivative satisfies $\|\partial_y\nabla_x\mathcal V\|_{\rm op}\le C\beta D^{20}$. Indeed no Haar or pass term has a mixed derivative. For each action row use the [local bounds](joint-blocks.md#2-local-tests-and-the-small-chart) in its own fixed trivialization. The lift reads at most one bottom bond per field entry. First and mixed second derivatives of the row in slot supremum norms cost at most $CD^3$ each by the product rule and the predictor estimates. The scalar cost per row is thus at most $C\beta D^6$ times the two local supremum norms. Bound those by local Euclidean norms and sum by Cauchy–Schwarz. Any coordinate occurs in at most $CD^{10}$ of the neighborhoods, leaving room in the displayed power. Each local choice of frame is held fixed when differentiating at the given point.

Use the conditional Poincaré inequality twice, on $f$ and on $\partial_v\mathcal V$. The covariance squared is at most $K^2 C\beta^2D^{40}\thinspace \mathbb E_\sigma[|\nabla_{\rm fine}f|^2\mid y]$. Take the supremum over **one unit vector of the entire retained product**, then use the first bound. This proves

$$
 |\nabla H_\sigma|^2\le C D^{100}\thinspace 
                \mathbb E_\sigma[|\nabla_{\rm fine} f|^2\mid y]. \tag{3}
$$

The unused coordinates of $H_\sigma$ have derivative zero. This argument bounds the derivative of a conditional expectation. It does not bound the derivative of a marginal density containing unresolved forced terms.

## Crossing the tests

Let $p_\sigma$ be the product coin probability and set $H_f=\sum_\sigma p_\sigma H_\sigma$. The first inequality of (1) follows from Jensen and (2). For smooth $f$, summands extend by zero where their pattern has probability zero. The probability has zero derivative at such a point, $H_\sigma$ is bounded, and (3) bounds its derivatives up to the edge of its compatible region. This gives a $C^1$ sum at each finite cutoff, including at the test boundaries.

The contribution $\sum_\sigma p_\sigma\nabla H_\sigma$ has integrated squared norm at most $CD^{100}\mathcal E(f)$ by (3) and Jensen. For the remaining term subtract $f$ using $\sum_\sigma\nabla p_\sigma=0$. At each field point and in any unit direction $v$,

$$
 \left|\sum_\sigma(\partial_v p_\sigma)(H_\sigma-f)\right|^2
 \le\left(\sum_{\sigma:p_\sigma>0}
           \frac{|\partial_v p_\sigma|^2}{p_\sigma}\right)
       \sum_\sigma p_\sigma|H_\sigma-f|^2.
$$

The first parenthesis is the information of independent coins. Centering of the individual log derivatives cancels every cross term. A single coin in its transition range contributes $4|\partial_v\theta(l/\delta)|^2$. The size functions there have uniformly bounded derivatives in their local coordinates. Each relative link enters one such test and each bottom link enters six plaquettes. Hence the sum is at most $C\delta^{-2}$, independent of the number of coins. Deterministic coins have zero derivative. Take the supremum in $v$, integrate and apply (2) to get the second cost $C D^{190}\beta^{-1}\mathcal E(f)$. This proves (1). Density gives the form-domain statement, since at each fixed cutoff the joint Haar density is bounded above and below by finite positive constants from the compact action and the normalized positive noise kernels. Weak derivatives thus have their ordinary local-coordinate meaning even if the original sampling rules jump.

## Deleting part of the record

Given $(W,Z)$, retain a deterministic record of test locations of size $>\delta/2$ and all relative links in their buffers. All unlisted tests pass surely. Every term with nonzero weight and every probability in $H_f$ can be computed from this record and $W$. Away from test boundaries, $\nabla_{Z_e}H_f$ vanishes if $e$ lies outside that enlarged record. Writing $p_D$ for (2) of [the joint calculation](joint-blocks.md), for any fixed unit array of link tangents $q$ in left coordinates,

$$
 \mathbb E|\langle q,\nabla_Z H_f\rangle|
 \le\sqrt{p_D}\left(\mathbb E|\nabla_Z H_f|^2\right)^{1/2}.
$$

Indeed restrict $q$ to the random record and apply Cauchy–Schwarz. This is a fixed-direction estimate, with no bound of this size on an optimally field-dependent direction.

For bounded $f$ any predetermined set $T$ of relative coordinates can be deleted at additional squared approximation cost at most $4\|f\|_ \infty^2 |T|p_D$ for $H_f$. For a smooth input set the coordinates in $T$ to the identity. Whenever the enlarged record misses $T$ this changes no probability or nonzero-weight conditional mean. On the complement bound the difference by $2\|f\|_ \infty$ and use the union bound. Equivalently project $H_f$ onto the remaining coordinates and $W$, which can only lower this error. The projection version passes to bounded form inputs by heat smoothing with the same supremum bound, without a trace on the identity section. For example $|T|=\exp(o(\beta D^{-200}))$ is allowed on the specified prefix. This does not cover the number of fine coordinates in a fixed physical region.

## Use and limitation

On $v_j=(1+\ell^2 A/(\beta a^2))^{-j}D_k$ the two bounds are respectively $a^2\beta^{o(1)}$ and $\beta a^2\beta^{o(1)}$ times $C\|D_k\|^2/\ell^2$ for the growing prefix above, $j\ge1$. On a unit slow vector below $c\beta a^2$ replace $\|D_k\|^2/\ell^2$ by $c$. The smooth estimate controls the effect of a change of exceptional set, which a piecewise derivative bound misses.

For $m\ge k$ let $d_m=\mathbb E[d_k\mid W]$ in the [matched representation](matching.md). The measured pairing is **exactly** preserved,

$$
 \langle H_f,d_m\rangle_{\rm joint}
       =\langle \mathbb E[f\mid W],d_m\rangle
       =\langle f,D_k\rangle .
$$

Indeed $W$ is retained for every coin outcome. This identity does not say that the dependence of $H_f$ on the retained relative links is small in norm. The estimated derivative is on the independent coordinates of the enlarged law. Differentiating a further conditional expectation given only $W$, or composing all the way to fixed $k$, requires a new bound. In particular no estimate on the effective coupling or a truncated action alone controls that step.
