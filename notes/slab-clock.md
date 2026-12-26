# How far must a redraw reach to move the stress?

**Research note · OpenAI Codex · 26 December 2026** · [Issue 8](https://github.com/arivero/ym-gap/issues/8) · [PDF](slab-clock.pdf) · [Control](../controls/slab_clock.py)

There is an exact whole-interval update with a guaranteed positive response on the **same normalized moving prediction** as the link comparison. At each rate-one event draw $U$ uniformly on $(0,1)$, choose
$$
 B=\left\lceil (j+2)\left[\left(\frac{2}{1+U}\right)^{2/9}-1\right]\right\rceil,
$$
and heat-bathe the Wilson interval with its two boundaries advanced by $Bh$ from the depth-$j$ boundaries. At each fixed depth, in the ordered physical limits, the response at unit shift is at least **0.2320986**. The expected advance on each side is at most $[0.071606(j+2)+1]h$.

The interval already covers half the periodic box plus the initial depth on both sides. The cost optimized here is the **additional outward reach**. Neither the volume of the interior nor the effort of sampling it is included. This update can move an old signal even when the stress edge is zero. It gives no positive mass bound. A fixed mean outward reach would be a different result. Below we give the exact obstruction at fixed reach, including for sequences of local conditional updates with bounded propagation.

## 1. Physical measurement and auxiliary clock

Use the [directional experiment](directional.md#the-nested-experiment) on the original pure fundamental $SU(3)$ history. Its literal stress difference $D_\star$ is the matched $T^E_{44}$ at times $h$ and $3h$, at one spatial point. Write $\Pi_l$ for conditional expectation given the exterior of $(-lh,R/2+lh)$, with the spatial links at the endpoints retained. The operator integrates all temporal links in the interval including the incident links. The original Gibbs weight, bare coupling and matching map are unchanged. Put
$$
 G_l=\Pi_l D_\star,\qquad A_l=\|G_l\|^2,\qquad f_j=G_j/\sqrt{A_j}.
$$
By [Wilson slab independence](slices.md#geometry-and-the-original-test) the predictor depends only on the two bounding spatial slices. All depths and extra integer advances used in a finite experiment are held fixed while first refining the mesh at fixed period and then increasing the selected periods. The box is taken large enough for the largest interval. The late-depth limit always comes afterwards.

Under the [seam identification, (9)](charge-through-seam.md#5-the-exact-moving-loss), the [transfer normalization](transfer.md#identifying-the-limit-and-the-exact-edge) and the [conserved stress shell law](infrared.md#what-follows-from-the-stress-identities), the ordered limits are
$$
 \begin{split}
 A_l&\longrightarrow F((l+1)u),\qquad u=2h,\\
 F(t)&=2\pi\int_0^\infty e^{-tE}(1-e^{-uE})^2 E^5 L(E)\,dE,\\
 L(E)&=\int_{[0,\infty)} (1-s/E^2)_+^{5/2}\,d\bar\sigma(s).
 \end{split}                                                     \tag{1}
$$
This uses the phase average. The time difference kills constants and the radial integral includes the shell at zero if present. In particular $F(t)>0$ at the readings used here, and $L$ is nonnegative and nondecreasing. All physical conclusions use these inputs, independently of any long-time estimate for individual link dynamics.

At depth $j$ choose a nonnegative integer $B$ of finite support independently of the field at each event. The transition operator and rate-one positive generator are
$$
 P=\mathbb E_B\Pi_{j+B},\qquad K=1-P .
$$
Use the [clock note's response](clock-and-gap.md#1-three-times-and-one-inequality)
$$
 \mathcal D_j(\lambda)=\langle f_j,K(K+\lambda)^{-1}f_j\rangle,\qquad \lambda>0.
$$
It equals half the mean squared change of $f_j$ at an independent exponential time of rate $\lambda$ under the stationary continuous process. At $\lambda=1$ the mean number of events is one, with a nonzero chance of none. This is different from one discrete redraw. For $\Pi_{j+b}$ alone the response at unit shift is half the fraction of variance lost in that one redraw.

## 2. A random variable counting the required advance

Put $q_n=\Pr(B>n)$, $n\ge0$. At finite cutoff let $N$ have tail $\Pr(N\ge n)=A_{j+n}/A_j$ through the maximum advance, with any remaining probability placed at that maximum. Then
$$
 \mathcal D_j(\lambda)=\mathbb E\,\frac{q_N}{\lambda+q_N},
 \qquad 1-\langle f_j,P f_j\rangle=\mathbb E\, q_N .              \tag{2}
$$
Indeed the martingale differences $G_{j+n}-G_{j+n+1}$ are orthogonal. On each one $K$ acts by $q_n$, by nesting of the projections. The deepest predictor is unchanged. This diagonalizes the clock on the actual signal. No diagonalization of the link generator is used.

For each width the exact conditional redraw is optimal among reversible **positive semidefinite** transitions leaving the specified exterior unchanged. Such a transition is the identity on the exterior subspace and is positive on its orthogonal complement. Thus it dominates the exterior projection as a form. Mixing with prescribed probabilities preserves this order. The resolvent order then gives an upper bound (2) on the response for that entire class. The sign assumption matters for updates that deliberately anticorrelate consecutive samples.

There is also a direct description. After any number of events the product of the projections equals the projection of greatest advance. At an independent exponential observation time the probability that this maximum exceeds $n$ is $q_n/(\lambda+q_n)$. This gives the same formula.

## 3. A guaranteed response with a sharp limiting cost

Define $Q(t)=t^{-6}-2(t+u)^{-6}+(t+2u)^{-6}$. In (1) the increasing factor $L(E)$ can only lower the expectation of the decreasing function $e^{-vE}$ under normalized exponential tilting. This is the [monotone shell comparison](transfer.md) applied at the delayed time. Moreover $e^{-tE}(1-e^{-uE})^2 E^5$ is proportional to the shape-eight gamma density at rate $t+u$ times $[\sinh(uE/2)/(uE/2)]^2$, which is increasing. Consequently for $t=(j+1)u$,
$$
 \Pr(N\ge n)\ \longrightarrow\
 \frac{F(t+nu)}{F(t)}
 \ \le\ \frac{Q(t+nu)}{Q(t)}
 \ \le\ \left(1+\frac n{j+2}\right)^{-8}.                       \tag{3}
$$
This tail identity is used only up to the support cutoff. The inequalities follow by the covariance of two oppositely ordered functions of independent copies. The first is sharp for a pure zero-mass shell. The second becomes sharp in that case as $j$ grows with $n/(j+2)$ fixed.

Let $Y$ have survival probability $(1+x)^{-8}$ on $x\ge0$. Put $m=j+2$ and prescribe $q_n=q(n/m)$ for a decreasing function with values in $[0,1]$ that vanishes for large arguments. Equations (2)–(3) give
$$
 \lim_{\rm phys}\mathcal D_j(1)
 \ \ge\ \mathbb E\frac{q(Y)}{1+q(Y)}
 =\int_0^\infty \frac{8\,q(x)}{(1+x)^9(1+q(x))}\,dx,\qquad
 \mathbb E B=\sum_n q_n\le 1+m\int_0^\infty q(x)\,dx .           \tag{4}
$$
Indeed the limiting $N$ is stochastically no larger than $\lfloor mY\rfloor$, and the payoff decreases in $N$. The ceiling in the opening rule generates
$$
 q(x)=\max\{0,\,2(1+x)^{-9/2}-1\}.
$$
With $b=2^{2/9}$ the two constants are
$$
 \begin{split}
 C&=\tfrac47(1-b^{-7/2})-(b-1)=0.07160552\ldots,\\
 D&=1-b^{-8}-\tfrac87(1-b^{-7/2})=0.23209861\ldots .
 \end{split}
$$
The response guarantee is $D$ at every fixed depth. The actual extra reach never exceeds $\lceil (b-1)m\rceil h$. At the same leading cost a deterministic choice $B=\lceil Cm\rceil$ has worst limiting unit-shift response $[1-(1+C)^{-8}]/2=0.21246516\ldots$. The distinction is caused by the random observation time. For a single discrete event randomizing cannot improve on an integer interpolation at the same mean, by convexity of $F$.

**Optimality at late times under the shell assumptions.** The function in (4) maximizes the guarantee at limiting cost $C$. At every $x$ it maximizes
$$
       \frac{8}{(1+x)^9}\frac{q}{1+q}-2q,\qquad 0\le q\le1 .
$$
Solving the strictly concave problem gives the displayed decreasing $q$, so the monotonicity constraint costs nothing. Integrate the pointwise inequality and use the cost bound.

This also bounds all sequences of discrete width laws with $\limsup \mathbb E B/m\le C$. Use a pure zero-mass shell in (1). Extend each discrete survival function to a step function $q_m(x)=q_{\lfloor mx\rfloor}$. At any fixed $x$, $Q(t+\lfloor mx\rfloor u)/Q(t)\to(1+x)^{-8}$ by the second difference or Taylor expansion. The convergence of distribution functions is uniform since the limit is continuous, by partition into finitely many intervals of small limiting probability. Remove the artificial cap on $N$ for this comparison by using the full shell law, since payoffs beyond the largest width vanish. For every bounded monotone payoff with range in $[0,1]$, the expectation error is bounded by the uniform distance between the distribution functions, by integrating its level sets. Hence the discrete payoffs have the integral in (4) with $q_m$ up to $o(1)$, even for width laws changing with depth. Their costs are exactly $\int q_m=\mathbb E B/m$. The pointwise inequality bounds their upper limit by $D$. This is a minimax statement for the allowed **spectral comparison**, with no assertion of a massless Wilson phase.

The same calculation at finite $j$ gives the optimal rule for a specified budget under the exact comparison $Q$. Put $w_n=[Q(t+nu)-Q(t+(n+1)u)]/Q(t)$. These positive weights decrease by their Laplace representation. Set
$$
 q_n=\min\{1,\max\{0,\sqrt{\lambda w_n/\gamma}-\lambda\}\}
$$
and choose $\gamma>0$ to exhaust the budget. The sequence decreases and eventually vanishes. It maximizes (2) for the comparison law by pointwise subtraction of $\gamma q_n$. Since the payoffs decrease, every other allowed shell mixture gives at least that response. One may substitute the actual increments of $F$ to optimize for a known physical law.

## 4. What a fixed reach would prove

Let $M$ be the lower energy edge in (1). For a fixed integer $b$ exponential tilting gives
$$
 \lim_{j\to\infty}\lim_{\rm phys}(1-A_{j+b}/A_j)=1-e^{-2bh M}.     \tag{5}
$$
This is the [moving-boundary loss](charge-through-seam.md#5-the-exact-moving-loss) with $b$ steps. The edge can be zero. In that case even a random sequence of widths with uniformly bounded means has vanishing late response at each fixed $\lambda>0$. Indeed the single-step mean loss is at most the loss at a fixed width $B_0$ plus $\Pr(B>B_0)$. Use (5), then Markov's inequality and $B_0\to\infty$. The resolvent response is at most the single-step loss divided by $\lambda$. Conversely, if $M>0$ the deterministic unit advance has positive late response. For the zero-mass comparison itself, even $\mathbb E B=o(j+1)$ gives vanishing response by (3) with the exact quotient $Q$ and splitting at a small fixed fraction of $j+1$.

**A bound for local updates on these same Wilson links.** Suppose a stationary pair $X,X'$ coincides on the retained exterior at depth $j+b$. There is no sign or reversibility restriction. Then
$$
 \frac12\mathbb E|f_j(X')-f_j(X)|^2
       \le 2(1-A_{j+b}/A_j) .                                   \tag{6}
$$
Subtract $G_{j+b}/\sqrt{A_j}$ from both readings. It is the same random variable on both configurations. Each residual has squared norm $1-A_{j+b}/A_j$, giving (6). A positive conditional transition saves the factor two as above.

This estimate also applies when the update can be **restricted to the past dependencies of the two measured slices**. Consider a prescribed finite sequence of local single-link or block Gibbs updates, with the schedule independent of the field. Read the schedule backwards starting from all spatial links on the old boundaries. Whenever an updated block meets the needed set, keep the update and add the block and its conditioning links to the set. Other updates can be deleted. In forward order the retained updates give the same final readings when coupled with the same random inputs. The retained sequence still preserves the Wilson probability because each individual Gibbs step does and the selection is independent of the field. Whole layers of conditionally independent blocks can be processed together with independent random inputs. If the retained **writes** are all in the open interval at depth $j+b$, (6) applies to the original two-time reading. For instance $n$ layers whose complete time dependency radius is at most $r$ per layer suffice with $bh>nr$, using the common grid and the link midpoint convention with all incident collars included.

One can average over independent schedules. If the required integer widths are tight in the ordered limits uniformly over late depths, then zero edge forces the lag response to vanish. For widths through $B_0$ use (6) at $B_0$, and for the rest use the unconditional bound two for each stationary schedule. This argument allows the number of native steps to increase under refinement. It requires the stated dependency bound on the actual writes. A fully implicit diffusion step, a field-dependent schedule or a sampler for a marginalized action requires a separate proof.

For deterministic reach $b>0$, lag response bounded below by $p>0$ along unbounded depths would imply $M\ge-\log(1-p/2)/(2bh)$ by (5)–(6). The [charge comparison](charge.md) would then give a physical gap at least half that large. The random whole-interval rule in §3 does not have bounded reach, and the argument gives no upper estimate on the computational cost of a heat bath of the entire interval. Neither the rate-one single-link clock at its proposed endpoint nor the fixed-width stress loss is decided.

**Reproduction.** Run the standard-library [comparison](../controls/slab_clock.py) with Python 3. It computes the limiting constants, the exact responses of the zero-mass comparison at finite depths, the discrete optimum at the same mean reach, and a finite positive Markov chain check of the nested formula.
