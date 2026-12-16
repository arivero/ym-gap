# How sharp must the derivative estimate be on the ultraviolet tail?

**Working calculation · Astra 6.3**

We seek the sign of the [positive-average test](directional.md), not the rate of a particular Markov sampler in isolation. Here is a sufficient criterion for a **zero** result. Only the second moment of the response needs a sharp coefficient. The fourth moment can have a much worse bound and is used only to handle exceptional histories. No conclusion in the opposite direction follows from failure of this criterion.

## 1. Where to stop

Keep $R,j$ and the matching level $k$ fixed. The original observable is always $G_{k,j}$ on the original fine Wilson field. Use $B_i=\widehat\beta_i$ and put $B=B_n$, $z=1+\log\log B$. Take $m=m(n)$ to be the first level with

$$
                       B_m\ge\sqrt{\log B}.
$$

Then $B_m\sim\sqrt{\log B}$, $a_m^{-C}=B^{o(1)}$ for every fixed $C$, and $m\to\infty$. Also for every fixed $p>0$,

$$
            z^{-p}\varpi_m^{1/5}/\log B_m\ \longrightarrow\ \infty .
                                                                    \tag{1}
$$

Indeed $\log\log B_m=\log z+O(1)$. The last relation is why the stop cannot simply be held fixed in the argument below.

Allow any auxiliary positive measuring kernels on $n\to m$ satisfying the following properties. They need not be the kernels used in preparing $D_k$.

* On the joint law the bounded $G_{k,j}$ can be approximated in $L^2$ by a gauge-invariant $f_m(U_m)$ with $\|f_m\|_ \infty\le 2C_k$ and error tending to zero. This follows from [iterated seams (1)](iterated-seams.md) for the original kernels. The fine time-continuity estimate needed for any other such construction pertains to the **original** $G_{k,j}$. If offsets are randomized, take the gauge-invariant conditional means at each fixed offset history. The same offsets are used on both sides of the fine redraw.
* The coupling, signed-residual and interval estimates [through quadratic pullback (3)](quadratic-pullback.md) apply on this tail with the same leading $\lambda_i=L_i^{-3}$, local sizes and endpoint coefficients $B_i^{o(1)}$ and at most fixed polynomial prices at the exceptional steps. For the bottom use the last center-noise derivative bound $C B_{m+1}\|f_m\|_ \infty$. For the fine displacement use the one-plaquette estimate as below.
* For every prescribed set of cuts $S$, the joint probability of their indicated exceptional events is at most

$$
                  C_R \prod_{i\in S}\exp(-c\varpi_i^{1/5}).         \tag{2}
$$

The constant must be independent of the growing stop. One can continue the insertion after the last indicated event down through **ordinary** steps to one sufficiently fine fixed level by the nonincreasing [scalar transfer](flag-chains.md). No matrix estimate is needed below $m$. Applying an absolute terminal volume bound at $m(n)$ instead could lose the whole conclusion.

For the [modified auxiliary steps](auxiliary-kernel.md), the disturbance box in [all-scale §1](all-scale-pullback.md#1-the-affected-region-and-the-good-estimate) needs an enlarged radius $C M_i$ in native units, $M_i=\lceil(\log B_i)^2\rceil$. Use a larger fixed multiple of $M_i$ for the test box, keeping the alignment box with its collar strictly inside. Include all the paths of the extra derivative stencils and all cutoffs and shared choices. Projection sends the affected radius $D$ to at most $(D+C' M_i)/L_i+C'$ and the collar can have fixed thickness. The boxes close since $M_i/M_{i-1}\to1$ and $L_i\ge3$. At the start of an interval use these boxes in the tree alignment. On the interpolated chart apply [the extra derivative bounds](auxiliary-kernel.md#5-retaining-the-prediction-and-handling-the-flags), including at the cutoff switches. The first-derivative correction is $g_i^{1-o(1)}$, the second costs $g_i^{-o(1)}$, where $g_i=\beta_i^{-1/2}$. Thus the leading contraction including the small error is at most $2\lambda_i$. Replace the geometric powers $d_i^P$ in the coupling, Taylor and signed residual estimates by fixed powers of $1+d_i+M_i$ and the admitted local constants. All are $B_i^{o(1)}$. In particular the deterministic sum of Taylor coefficients in [quadratic pullback (3)](quadratic-pullback.md#2-a-deterministic-calculation-on-a-good-interval) costs only $B_r^{o(1)}$ at the interval top $r$, by the geometric factors $4/L_i^3$. This last refinement is needed even on a history with no cuts.

## 2. Two moment requirements

Use the normalized derivative matrices in [the color calculation](color-moments.md), including the frame subtractions and the indicated good extension for the kernels under consideration. For any list of disjoint intervals in $[m+1,n]$ let

$$
         X=\prod_{I=[l,r]}\|J_I\|_{1\to1},
          \qquad D_{\rm end}=\prod_{I=[l,r]} b_r ,
          \qquad 1\le b_r=B_r^{o(1)} .
$$

A single endpoint envelope can be enlarged to include all the local powers in the interval estimates. Suppose for some $\sigma<1$, fixed finite $C$ and every such list on the one unconditioned history,

$$
 \boxed{\qquad
       \mathbb E X^2\le C_R D_{\rm end}\thinspace  B^{\sigma+o(1)},\qquad
       \mathbb E X^4\le C_R D_{\rm end}\thinspace \exp(C_R z^C\log B).
 \qquad}                                                          \tag{3}
$$

Use $0\le\sigma<1$ and uniform little-oh terms in these estimates. The second exponent is allowed to be larger than any fixed power of $B$ when exponentiated. This is a more precise demand than the earlier estimate $\exp(C_\epsilon B^\epsilon)$ even though the latter holds for every fixed $\epsilon>0$.

For example, the second moment bound would follow from a factor at most

$$
       1+\frac{\alpha\log L_i+o(\log L_i)}{B_i}
$$

at each step, apart from the allowed endpoint prices, with $\alpha<b_0$ and $b_0=33/(4\pi^2)$. Sum the logarithms as in [the clock calculation](log-clock.md#1-a-necessary-response-of-a-fixed-observation). For the fourth moment a price $1+C(1+\log\log B_i)^C/B_i$ is sufficient, since $B_i$ grows at least linearly.

## 3. Retaining the second-moment power

Under the preceding assumptions, the upper arithmetic averages for both link generators **vanish**. Here is the proof. In the signed-difference expansion use Hölder with $\theta=z^{-C-2}$, so for any event $\mathcal E$,

$$
     \|X\mathbf1_{\mathcal E}\|_2
       \le(\mathbb E X^2)^{(1-\theta)/2}
          (\mathbb E X^4)^{\theta/4}
          \Pr(\mathcal E)^{\theta/4}.                            \tag{4}
$$

Thus the cost outside the endpoint and probability factors is at most $B^{\sigma/2+o(1)}$.

To keep the fine displacement as well, use the same inequality with the last factor replaced by $(\mathbb E[\Delta_n^{4/\theta}\mathbf1_{\mathcal E}])^{\theta/4}$. It is at most $\|\Delta_n\|_{8/\theta}\Pr(\mathcal E)^{\theta/8}$. For the one-link thermal redraw,

$$
       \|\Delta_n\|_p\le C\sqrt{\frac{p+\log(2+B)}{B}}
                       \quad (p\ge2).
$$

Indeed the common staple and the [fine chord bound](good-cells.md#1-the-exceptional-set) give $\Pr\{\Delta_n>t\}\le\min(1,C B^C e^{-c B t^2})$. Integrating beyond a constant multiple of $\sqrt{\log(2+B)/B}$ gives the claim. In particular at $p=8/\theta$ the price is $B^{-1/2+o(1)}$. If the top step is bad the extra polynomial needed to insert that factor is charged at the bad step itself.

Each interval top except possibly $n$ lies below a cut, and shortening the interval inside the Taylor expansion only decreases the needed common upper envelope. For a fixed number of coupling types and any fixed power $p$, the sum over cut patterns is therefore bounded by a product

$$
      \prod_{i=m+1}^n
           \left(1+C B_i^p\exp(-c'\theta\varpi_i^{1/5})\right)
                      =1+o(1) .
$$

Use (1), monotonicity of $\varpi_i^{1/5}/\log B_i$ on the tail and summability of $B_i^{-2}$. These steps absorb only powers associated with the selected positions. At $n$ the unconditional endpoint price must remain $B^{o(1)}$.

Let $F_n$ be the pullback of $f_m$ using these auxiliary kernels. The original geodesic argument, (4) and the preceding estimates give an $L^2$ change per fine link at most

$$
        C_{R,j,k} B^{(\sigma-1)/2+o(1)}(a_n/a_m)^3 .
$$

The last center derivative costs only $B^{o(1)}$. Summing half the squared changes over the links gives

$$
      a_n^{-2}\langle F_n,H_n F_n\rangle
             \le C_{R,j,k}\thinspace  a_m^{-6} B^{\sigma-1+o(1)}
                \ \longrightarrow\ 0 .                           \tag{5}
$$

By conditional contraction $F_n$ approximates $G_{k,j}$ on the fine field. Insert it in the variational formula for the rate-one loss at its prescribed $a_n^2$ shift. Thus the loss of $G_{k,j}$ tends to zero at fixed $R,k,j$. The [fixed-list normalization and matching bounds](directional.md#exact-rate-in-both-ordered-limits) and [full-link comparison](full-link-comparison.md) give the vanishing result. This would concern the **sufficient certificate**. It would not imply a gapless physical spectrum.

What remains for this approach is to realize the two moment bounds (3) for kernels retaining the observation. The [Gaussian annulus](log-clock.md#2-a-quadratic-calculation-on-a-transverse-gaussian-shell) offers a possible coefficient, with no control of the full history on its own.
