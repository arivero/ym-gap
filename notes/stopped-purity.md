# A finite table for the entire thermal spectrum at fixed physical size

**Working derivation · Astra 6.3 · 13 December 2026** · OpenAI Codex extension, 1 January 2027 · [PDF](stopped-purity.pdf)

**New application.** [The averaged cylinder calculation](#5-how-much-of-the-cylinder-information-is-visible-at-one-fixed-resolution) uses a single fixed level, with two bands of logarithmic width on that grid. [The large-box alternative](#7-a-dichotomy-at-one-fixed-resolution) tests the mean square of one conditional covariance between bounded functions of two local link predictors. [A second choice of widths](#9-which-physical-exponent-do-the-cylinder-readings-measure) also recovers the full thermal exponential rate. No numerical estimate of its required size is assumed.

**Resolving the spectrum.** [Symmetries of this table](twisted-purity.md) give the thermal probabilities at each spatial momentum resolved by the grid and in every electric-flux sector. For $SU(3)$ there is also a test using a single center twist and the table with the center orientation discarded.

The [one-box criterion](box-purity.md) measures the statistical dependence of two full slices by exchanging the second slices of two independent copies. The number of links in a slice diverges at fixed physical size. We show that **one finite probability table suffices to approximate the exchange deficit as accurately as desired**, uniformly in the finer cutoff. The same table recovers the ordered list of thermal probabilities, including multiplicities, in $\ell^1$. The dimensions of the table can be very large. No numerical value of the interacting table is assumed.

**Attribution.** The exchange observable comes from [Ernest Yeung's mathphysics, YM-R13][r13]. The use of a square-root kernel on coarser variables and of separate reconstruction laws is in [YM-R135, “The comparison”][r135] and [YM-R177, (11)][r177]. See also [YM-R189, §§6–7][r189] on discrete observations of growing bands. The entropy slope and diagonal estimate come from two notes by Magicalliuning that explicitly credit OpenAI Codex (gpt-6.3-astra), [“Finite Wilson lattices”, 02-wall, (1)–(2)][slope] and [“WilsonBufferedWalls”, derivation of (7)][buffer]. In the present argument the exchange itself supplies a different circle on which to apply those estimates. This gives a two-sided error at the **same** physical length, including the cost of replacing a slice by a band of positive width. We use the [conditional screening construction](nonlinear-screening.md) for the other direction.

## 1. Observation and result

Use [the history](matching.md), the [two-cube support reserves](finite-period.md#2-scope-of-the-blocking-argument) and the [high-level screening assumptions](posterior-screening.md#1-statement). Fix $T$ in reference units, sufficiently large that $T/4$ is at least one admitted comparison side $R_0$. Choose $T$ a multiple of $4R_0$. Use the Wilson probability on $(T,2T,2T,2T)$ at the **actual** bare coefficient of the returning $(R,R,R,R)$ cube, $R\ge2T$. No alternate coupling is chosen on the smaller box. The fixed-size comparison in §2 below only needs $T/4$ on the fine grid.

Put $\ell=T/2$. Let $P$ be the joint law of the complete original spatial slices at $0,\ell$. For any joint density $p$ or probability table $P$ write $V_P$ for the kernel with entries $\sqrt{p(x,y)}$ in the two product reference measures, and set

$$
     H_k(P)=\int\prod_{i=1}^k\sqrt{p(x_i,y_i)p(x_i,y_{i+1})}
        =\operatorname{Tr}[(V_P V_P^{\ast})^k],\qquad y_{k+1}=y_1.        \tag{1}
$$

Integrate over all $2k$ coordinates. For $k=2$ this is the affinity of [box purity (3)–(4)](box-purity.md#1-what-the-swap-measures), with $d=1-H_2$. In general it is the affinity of $k$ copies with their cyclic exchange of the second observations. Applying a product of two probability kernels to a pair can only increase $H_k$. Indeed the same channels on every copy commute with cycling, and conditional Cauchy–Schwarz increases the integral of the geometric mean.

On the spatial torus of side $2T$ let $K_t$ be the Perron-normalized Wilson transfer through time $t$ and $Z(t)=\operatorname{Tr} K_t$. Denote its one-step eigenvalues by $\lambda_i$, beginning at one. Then

$$
        V_P=\frac{K_\ell}{\sqrt{Z(T)}},\quad
        w_i=\frac{\lambda_i^{T/a}}{Z(T)},\qquad
        H_k(P)=\frac{Z(kT)}{Z(T)^k}=\sum_i w_i^k .                 \tag{2}
$$

The pointwise positivity matters in the first equality.

Use the actual sampled field $U_m$ at a high **fixed** stop. Write $\lambda=a_m\lceil\widehat\beta_{m+1}^{32}\rceil$, a length distinct from the transfer eigenvalues. Take $r_m=\sqrt{T\lambda}$ rounded up to the stop grid. Around each of $0,\ell$ keep all stop links with initial time within $r_m$, using circular distance. Call the resulting two observations $A,B$. Quantize each retained link by the same finite Borel partition of $SU(3)$ of sufficiently small diameter, discarding null cells. Write $Q_m$ for their joint **probability table**. It uses two finite lists at a fixed physical level even as the fine spacing tends to zero. The fine links, unused stop links and all intermediate random choices are integrated out.

Let $w_{m,i}$ be the decreasing list of squared singular values of $V_{Q_m}$, padded by zeros. Arrange $w_i$ in the same order. For fixed $T$, with the partitions specified in §3,

$$
          \boxed{\quad \lim_{m\to\infty}
            \sup_{R\ge2T,\thinspace n>m} \sum_i |w_{m,i}-w_i|=0 .\quad}     \tag{3}
$$

The supremum is on the admitted high tails with $a=a_n$ and the stated common choices. The probabilities in the table still depend on the finer regulator. Their **number** does not. This result uses no hypothesis on a lower gap in growing volume.

## 2. Thickening both slices costs little on the exchanged circle

Write $P_r$ for the two full fine bands of half-width $r$ around $0,\ell$. Include both bounding spatial slices and all links between them. For $0<r\le\ell/4$ on the fine grid and integers $k\ge2$,

$$
  \boxed{\quad
     0\le 1-\frac{H_k(P_r)}{H_k(P)}
            \le \frac{16kr}{\ell}\log Z(\ell/2) .\quad}             \tag{4}
$$

This part is an exact finite transfer estimate. It needs no blocking or gauge fixing.

**The entropy slope.** Let $\psi$ be the normalized positive Perron function. Work with the symmetric Markov kernel $p_t(x,y)=K_t(x,y)/(\psi(x)\psi(y))$ relative to $\pi(dx)=\psi(x)^2dx$ on each spatial section. This changes neither the periodic law nor any trace. On the circle of length $D=kT$, define

$$
                   f(t)=\mathbb E_D\log p_t(X_0,X_t),
                   \qquad 0<t\le D .
$$

Here $X_D=X_0$. As in [Magicalliuning, derivation of (7)][buffer], $f$ is convex on the time grid and nonincreasing. In detail the entropy of $X_t$ given $X_0,X_{t+a}$ relative to $\pi$ is

$$
                 -f(a)+f(t+a)-f(t)
$$

by the two transition densities of the bridge. For $t\ge2a$, additionally conditioning on $X_a$ replaces $t$ by $t-a$ on the right, by translation and the Markov property. Entropy cannot increase. This includes $t+a=D$ with the two conditioning endpoints identical. Also $f(D-a)-f(D)$ is the mean relative entropy of the conditional return-neighbor law given $X_0=x$ against $p_a(x,\cdot)\pi$. It is nonnegative, giving monotonicity by convexity. At finite cutoff these comparisons involve positive continuous kernels on compact spaces.

The diagonal Cauchy–Schwarz bound $p_b(x,y)^2\le p_b(x,x)p_b(y,y)$ gives

$$
    f(b)-f(D)\le \mathbb E_D\log\frac{p_b(X_0,X_0)}{p_D(X_0,X_0)}
                         \le\log\frac{Z(b)}{Z(D)}
                         \le\log Z(b).
$$

Indeed $X_0$ has density $p_D(x,x)/Z(D)$ relative to $\pi$. Compare [02-wall, (2)][slope]. The secant with endpoints $\ell/2,\ell$ therefore yields

$$
   0\le f(\ell-2r)-f(\ell)
                   \le(4r/\ell)\log Z(\ell/2).                    \tag{5}
$$

**Which circle is involved.** In the two laws whose affinity defines (1), first expose the $2k$ central slice values. Their normalized geometric mean has density proportional to

$$
                \prod_i K_\ell(x_i,y_i)K_\ell(x_i,y_{i+1}).
$$

This is exactly the law of $2k$ successive sections at spacing $\ell$ on **one** circle of length $kT$. In particular both sorts of adjacent pairs have the same marginal, up to orientation. The original copies themselves are still on circles of length $T$.

Given these central values, write $U,V$ for the two conditional laws of the added band pieces under the original and cycled arrangements. Each consists of $2k$ independent length $\ell$ bridges with only the first and last $r$ observed. Both laws can be compared to one common law $W$ given the centers. In $W$ run two independent length $r$ Markov paths out of every center, one in each direction. When retaining temporal links, restore them given the successive slices by their actual one-step conditional kernels, reversing orientation for a backward path. These factors are the same in all three laws. Reversibility follows from reflection of the real Wilson action with the endpoint weights split equally.

For one bridge with centers $x,y$ and inner ends $u,v$ the conditional density relative to the two independent outward runs is

$$
                         \frac{p_{\ell-2r}(u,v)}{p_\ell(x,y)} .
$$

By the bridge property on the geometric-mean circle, averaging the conditional relative entropy over its centers gives exactly $f(\ell-2r)-f(\ell)$. This works for **either** pairing. The average of $D_{\rm KL}(U\Vert W)+D_{\rm KL}(V\Vert W)$ is thus $4k$ times that difference.

For two probabilities write $\mathfrak h^2=1-\int\sqrt{dU\thinspace dV}$. The square root $\mathfrak h$ is a metric by the $L^2$ norm, and $\mathfrak h^2(U,W)\le D_{\rm KL}(U\Vert W)/2$ by Jensen. Hence $\mathfrak h^2(U,V)$ is at most the sum of the two relative entropies above. Its expectation under the normalized geometric mean of the centers is exactly the left side in (4), by disintegrating the affinity. This proves (4) from (5). In particular there is no uncontrolled likelihood ratio for a change from the original law to the exchanged circle.

**Uniformity in the cutoff.** At $b=\ell/2=T/4$ write $p_{\rm vol}$ for the *unnormalized* log partition per physical volume, as in [the pressure calculation](finite-period.md#1-why-the-unmarked-scalar-has-to-be-compared). Perron normalization cancels in $2\log Z(b)-\log Z(2b)$. It bounds $\log Z(b)$ above and equals $2b(2T)^3$ times the drop in pressure from $(b,2T,2T,2T)$ to $(2b,2T,2T,2T)$. Both boxes lie between the cubes of sides $R_0$ and $R$. By separate pressure monotonicity and [the two-cube comparison](finite-period.md#4-stopping-before-the-two-calibrations-can-separate),

$$
              \log Z(b)\le 2b(2T)^3
                [p_{\rm vol}(R_0^4)-p_{\rm vol}(R^4)]\le C_T .
                                                                    \tag{6}
$$

The constant can be large. It is finite at fixed $T$ and independent of the chosen larger cube and finer mesh. It is taken at one fixed comparison stop and does not depend on the stop $m$ of the table.

## 3. From the stopped links back to a slice

First omit the quantization and write $Q$ for the law of $A,B$. There exist separate probability kernels $L_A,L_B$ such that

$$
     \left\|P-(L_A\otimes L_B)Q\right\|_{\rm TV}
        \le \epsilon_m,\qquad
     \epsilon_m=C(1+T/\lambda)^C\exp(-c r_m/\lambda).               \tag{7}
$$

We use total variation in $[0,1]$. Here are the details concerning geometry and localization in this application of [nonlinear screening (5)](nonlinear-screening.md#5-total-variation-for-the-two-regions).

* Use the [rectangular comparison, §§2–5](long-time-box.md) with the actual $R$-cube lists at every level. The application there takes one side longer than three equal sides. For the present rectangle each of the **four** target circumferences is a grid multiple and the minimum of all comparison circumferences is at least $T$. Every short lifted list fits in both lattices since $(2r_i+1)D_i a_i\ll T$ in the notation of that comparison. The complementary histories on each side pay the same long-cover reserve. The Fourier aliasing uses one grid per coordinate, and the affine reset uses only the tensor of the **original cube**. Thus neither the sign of a side change nor the number of changed sides enters the error induction (1) there. The replication argument takes even cell counts separately in each direction, here $T/a_{i-1}$ or $2T/a_{i-1}$. The tiling and ball counts need only the shortest circumference. This gives the same one-step conditional estimates on this box. The Wilson marginal is unchanged when all the sampled variables are integrated out.
* Given the stop field, replace the joint law of the two thin slices by the product of their individual conditional laws using (5) there with a separation of at least $r_m$. To localize the **first** of these conditionals use the inner-region argument of the same proof with that slice as center and radius $r_m$. To localize the **second** use the inner-region argument again with the other center. Thus both retained sets are small bands. Equivalently the cumulative enlargement $\sum_{i>m}4v_i$ in that proof is less than $r_m/3$ at each center, allowing rounding inside the observed bands. The two mean total variation errors have the same bound since the cover counts are $O((1+T/\lambda)^3)$. Conditioning on the full retained band after an approximation on a subset costs at most a factor two by conditional contraction. Averaging the product of the two localized conditional laws gives (7).

The reverse direction uses that every sampling choice belongs to one site or bond. A choice shared by both bands would make $Q$ a mixture. Each of $A,B$ is sampled from the fine links within distance $r_m+C(1+J_m)a_m+O(a_m)$ of its center. The [support and independence of the sampling choices](coarse-flags.md#replicate-in-the-fine-law) use the full decision stencils. The enlarged supports fit inside bands of half-width $2r_m$ and their sampling choices are disjoint on the high tails. Consequently $Q$ is a product-channel image of $P_{2r_m}$. This is a forward statement about the original kernel and uses no posterior estimate.

For two pair laws at variation distance $\epsilon$, their $k$-fold products are within $k\epsilon$ by a telescoping difference. The $L^2$ distance of the square roots of these products is at most $\sqrt{2k\epsilon}$. The affinity is their scalar product with a unitary cycle, so its change is at most $2\sqrt{2k\epsilon}$. Apply (7), contraction under the channels, and (4). We obtain

$$
         H_k(P)-32k C_T r_m/\ell
             \ \le\ H_k(Q)\ \le\ H_k(P)+2\sqrt{2k\epsilon_m}.      \tag{8}
$$

Finally let $\zeta_m$ bound the full log-density oscillation of $Q$ on any one joint cell of the two quantizers. Such a bound tends to zero with the diameter at fixed $m$, uniformly in $n>m$ and $R$. In fact, condition on all predictors before the last independent bond noise. A unit group derivative of the logarithm of one noise density costs at most a fixed multiple of its inverse-noise coefficient by the trace formula. The same ratio bound holds after averaging any predictors, as in [the last-noise calculation](fixed-stress.md#1-local-norms-of-the-conditional-stress). Thus one can take $C_m$ times the **number of observed links** times the maximum cell diameter. Choose it at most $\zeta_m=1/m$ by taking a sufficiently fine finite partition after fixing $m$. For a literal partition one can take a finite net in geodesic distance and its nearest-point cells with ties broken in a fixed order.

Giving the bins independent uniform Haar coordinates inside each retained cell yields the piecewise averaged density without changing $H_k(Q_m)$. Its ratio to the original density lies between $e^{-\zeta_m}$ and $e^{\zeta_m}$. The cycle integrand has total degree $k$. Consequently

$$
       H_k(P)-32k C_T r_m/\ell
        \ \le\ H_k(Q_m)
        \ \le\ H_k(P)+2\sqrt{2k\epsilon_m}+(e^{k\zeta_m}-1).       \tag{9}
$$

For the lower bound quantization itself is a product channel. The upper error is the one needed to **prove small deficit** from the table. The other error makes this possible at the same $T$ whenever the slice bound has strict slack.

## 4. Spectral convergence and the test to perform

For $k=2$, writing $d_m=1-H_2(Q_m)$, (9) gives

$$
       d_m-64 C_T r_m/\ell\le d(P)
                       \le d_m+4\sqrt{\epsilon_m}+e^{2\zeta_m}-1.   \tag{10}
$$

Thus the two ordered lower limits of $d(P)$ and $d_m$ agree upon sending $m\to\infty$ **last**. At a single fixed $m$ it suffices to bound the ordered lower limit of the right side by $1/20$ for [the rate](box-purity.md) $1/(5T)$. More generally use (5) there. When a sequence of finer tables is available the constants in the error bounds need not be known numerically. A uniform bound strictly below $1/20$ on an unbounded sequence of $m$ suffices as well.

For the whole spectrum, (6) and monotonicity give

$$
            \sum_i\sqrt{w_i}=\frac{Z(\ell)}{\sqrt{Z(T)}}
                           \le e^{C_T}.
$$

With indices starting at one in decreasing order, $w_i\le e^{2C_T}/i^2$. If (3) failed, extract a sequence of regulators with $m\to\infty$ witnessing failure and pass to coordinatewise limits $w_i\to a_i$, $w_{m,i}\to b_i$ of both ordered lists. Then $\sum a_i=1$ by the tail bound. Each list at finite cutoff sums to one. Its sum of $k$-th powers past index $j$ is at most $(j+1)^{1-k}$ for $k\ge2$ by ordering. Hence (9) gives $\sum a_i^k=\sum b_i^k$ for every $k\ge2$. The finite measures $\sum a_i^2\delta_{a_i}$ and $\sum b_i^2\delta_{b_i}$ agree by polynomial approximation on $[0,1]$. Every positive entry and its multiplicity are therefore the same. In particular $\sum b_i=1$. Both sequences of lists converge in $\ell^1$ to the same limit by taking a large finite prefix first. This contradiction proves (3). For any positive limiting ratio $w_j/w_1$, its excitation energy in this spatial box is $-T^{-1}\log(w_j/w_1)$. The table approximation to the energy requires the box and the positive ratio to be fixed.

**The three errors at one length.** In (10) the errors are $128\thinspace C_T\sqrt{\lambda_m/T}$, $4\sqrt{\epsilon_m}$ and $e^{2\zeta_m}-1$. All belong to the same box and vanish for $m\to\infty$, uniformly in $n>m$ and $R\ge2T$. The constants have no numerical values, so no single stop $m$ can be named. A sequence of finer tables avoids this. Claude Fable 5.2 and Claude Opus 5.6 read §§2–4 on 24 December 2026 and found no error. The result depends on the component estimates of the November construction, on the extension of [the long box](long-time-box.md#1-statement) to this box, on the local form of the sampling choices and on an admitted side $R_0\le T/4$.

One can also pass to a limiting table at each chosen resolution along a simultaneous extraction, by compactness of the finite probability simplexes. The estimate concerns the **true** probability entries. Neither the absolute upper error in an empirical estimate of those entries nor the needed smallness of (10) has been established here. An algebra check using a positive transfer with nonconstant Perron vector is in [the control](../controls/box_purity.py).

## 5. How much of the cylinder information is visible at one fixed resolution?

**Extension · OpenAI Codex · 1 January 2027.** We compare the average in [the two-sided heat identity (18)](box-purity.md#2c-a-square-of-local-force-covariances-on-one-ordinary-box) with a measurement using a **single fixed** level $m$ even as the physical box grows. Use the high-level and rectangular hypotheses in §§1–3, including uniformity of the constants in the screening and finite-range statements on the admitted tails. A fixed-size version needs these bounds only at that size. The thermal inequalities below are separate finite-regulator facts.

Keep $\ell=T/2$. Let $I_0$ be the mutual information of the two raw central slices, and $I_m$ the mutual information of the two continuous lists $A,B$ at level $m$. In this section we may choose a band radius $r$ in place of $r_m$, rounding out to that grid. Take $r\ge C\lambda$ and large enough that the dependence radii in §3 fit in bands of half-width $2r$, with $2r\le\ell/4$. Denote the number of sites in the temporal period by $n=T/a$ as in the box note, using $a$ for the original fine spacing. Here $Z(t)$ denotes the **Perron-normalized** trace at physical time $t$ on the same spatial box of side $2T$. Define

$$
 \begin{split}
 \epsilon&=C(1+T/\lambda)^C e^{-c r/\lambda}\le1/2,\qquad
 L_T=\log[Z(\ell)/\sqrt{Z(T)}],\\
 E_T&=2\epsilon L_T+3\epsilon\log(1/\epsilon)+2h_2(\epsilon),
 \end{split}
$$

where $h_2(x)=-x\log x-(1-x)\log(1-x)$ in nats. Then

$$
 \boxed{\quad I_0-E_T\le I_m
       \le I_0+16(r/\ell)\log Z(\ell/2),\qquad
       I_m\le 2\log Z(\ell/2).\quad}                               \tag{11}
$$

In particular the first inequality guards against a concentration of information in rare cells. A direct replacement in an unbounded log likelihood using just (7) would be unjustified.

### The rare part of the law

Write $P$ for the two-slice probability, $\pi$ for its marginal and $L=\log(dP/d(\pi\otimes\pi))$. Let $V$ be the operator with kernel the square root of the joint density as in §1. Positivity as an operator gives $V(x,y)^2\le V(x,x)V(y,y)$, using continuous kernels, or the two quarter-period factors. Writing $\pi(x)$ for the density gives

$$
      \mathbb E_P e^{L/2}\le
       \mathbb E_P \sqrt{\frac{V(x,x)}{\pi(x)}
                           \frac{V(y,y)}{\pi(y)}}
         \le\operatorname{Tr} V=e^{L_T}.                          \tag{12}
$$

Apply (7) with radius $r$. In its proof choose the geometric margins proportional to $r$ rather than $\sqrt{T\lambda}$, so the cover count and error have the form in (11). The decoded law $P'$ is obtained by separate channels on the two bands and lies within variation $\epsilon$ of $P$. Split the two probabilities as $(1-\epsilon)G+\epsilon D$ and $(1-\epsilon)G+\epsilon D'$ by retaining a common submeasure of mass $1-\epsilon$. Adjoining the binary indicator to one variable changes the information by at most $h_2(\epsilon)$, so

$$
 I(P)\le I(P^{\prime})+2h_2(\epsilon)+\epsilon I(D).
$$

For the small component use $dD/dP\le1/\epsilon$ twice. First

$$
 I(D)\le D_{\rm KL}(D\Vert\pi\otimes\pi)
             \le\log(1/\epsilon)+\mathbb E_D L .
$$

Next (12) and Jensen give $\mathbb E_D L\le 2L_T+2\log(1/\epsilon)$. With $I(P^{\prime})\le I_m$ this proves the first assertion. There is no dependence on the number of fine coordinates in the continuity estimate. Nor is there a corresponding conclusion about a reverse divergence against a possibly very small joint density.

### The price of thickening

For raw path bands of half-width $h$ let $I_{\rm band}(h)$ be their information. Use the stationary reference $\psi^2 dx$ and transition densities of §2 on the circle of length $T$. For $0\le h\le\ell/4$,

$$
 I_{\rm band}(h)=\log Z(T)+2 f_T(\ell-2h)-2 f_T(T-2h).            \tag{13}
$$

Indeed the joint density relative to two independent stationary path pieces has the two gap transitions divided by $Z(T)$. Each marginal has the single closing transition divided by $Z(T)$. Taking the expected log ratio gives (13), including the repeated endpoint at $h=0$. Inserted temporal links are conditionally private given the corresponding paths. Thus by monotonicity and (5),

$$
 0\le I_{\rm band}(h)-I_0
       \le 8(h/\ell)\log Z(\ell/2).
$$

Also $f_T(T)\ge\log Z(T)$ by relative entropy of the circular marginal against the stationary law. Using the diagonal bound in §2 gives $I_{\rm band}(h)\le 2\log Z(\ell-2h)-\log Z(T)$. Apply the forward channels of §3 with $h=2r$. This proves (11).

At fixed $T$, taking the original $r_m$ and then increasing $m$ recovers $I_0$ in absolute error uniformly on the fine tails under (6). In growing boxes we shall use the lower comparison with $r$ of logarithmic size instead. This uses the order of limits stated below.

## 6. The response of two links after random observations

Let $N_A,N_B$ be the numbers of oriented links in the two lists, one orientation per bond. The following construction reads the **same** $I_m$ as in (11). It requires no prescribed pair of far boundary configurations. It does use conditional expectations with a number of pins that can grow.

1. Choose one link $i$ uniformly in $A$ and one link $j$ uniformly in $B$. Give all links independent uniform clocks on $[0,1]$. Reveal the links preceding $i$ on the first list and those preceding $j$ on the second, retaining their true joint law. Call the two revealed lists and the design $\mathcal C$. Equivalently, given the two chosen clocks, include each other link on its side independently with that side's clock probability.
2. Before the last independent bond noises write $k_i(u)$ and $k_j(v)$ for the random densities of the two unrevealed outputs relative to Haar. These are functions of their respective selected predictors, including the actual site and bond choices. Evaluate them at two fresh independent Haar probes $u,v$. For a fixed stop the [last noise](scale-lines.md#3-replacing-two-central-strings-in-one-step) has $0<l_m\le k\le h_m<\infty$ independently of volume and of the finer mesh on the specified tails. This uses the translated compact-group noise and its fixed-level coupling bounds. Require at least one step above $m$.
3. At fixed probes use only the ordinary posterior given $\mathcal C$. Define

$$
 \begin{split}
 f&=\mathbb E[k_i(u)k_j(v)\mid\mathcal C],\qquad
 g=\mathbb E[k_i(u)\mid\mathcal C]\mathbb E[k_j(v)\mid\mathcal C],\\
 D&=f-g=\operatorname{Cov}(k_i(u),k_j(v)\mid\mathcal C),\\
 J&=D^2\int_0^1\frac{1-z}{(1-z)g+zf}\,dz .
 \end{split}                                                     \tag{14}
$$

The result, with expectations also over the probes, is

$$
 \boxed{\quad I_m=N_A N_B\,\mathbb E J,\qquad
  \frac{\mathbb E D^2}{2h_m^2}\le\mathbb E J
                     \le\frac{\mathbb E D^2}{2l_m^2}.\quad}        \tag{15}
$$

In particular both readings are uniformly bounded for this $m$. No lower bound on the probability of a whole record of pins occurs.

**Proof.** Fix any two orders first. Expand $I(A;B)$ by the chain rule on $A$ and then each term by the conditional chain rule on $B$. It is the sum over all pairs of $I(U_i;U_j\mid A_{<i},B_{<j})$. Conditional on the predictors and the other noises, both selected bond noises are independent. Independence of the predictors themselves would generally be false. Consequently $f$ is the conditional joint density of the two outputs and $g$ the product of its conditional marginals. Taylor's integral remainder for $x\log x$ gives $f\log(f/g)-f+g=J$. The last two linear terms integrate to zero. Both $f,g$ lie in $[l_m^2,h_m^2]$. Average the identity for the two orders to get (15). For the relation to information derivatives under erasures see [Méasson, Montanari, Richardson and Urbanke, §III](https://arxiv.org/pdf/cs/0511039#page=3). Here two chain rules suffice. The kernel and the actual random pins are essential to the interpretation as a two-link measurement.

**One region that contributes little.** A chosen link is conditionally Haar, even given the whole other band, if its endpoints lie in distinct revealed components and at least one is a tree, including an isolated vertex. Indeed a site rotation at the root of that tree can be extended along its measured links by parallel transport, preserving all the pins. It acts transitively on the chosen link with the other endpoint fixed. Equivariance and product Haar give the assertion at the level of continuous marginal densities. Thus $D=0$ there. A connected pair of endpoints without the selected bond requires at least three other links. A component containing a cycle requires at least four, for the large boxes here. If the clock is $p$, the probability of the necessary event is at most $C p^3$, by a union bound over connected sets of three bonds meeting an endpoint on the bounded-degree graph. This bound holds also in a band with boundary. It does not assert exponential decay on the whole path.

In fact the total contribution of pairs whose **first** clock is below $\delta$ is at most $C_m N_A\delta^4$, with the analogous bound for the second. Sum over the entire other list by the chain rule before bounding. Each remaining term is at most $2\log(h_m/l_m)$, by the density bounds, and is zero for the tree case just described. This removes a factor $N_B$ from a naive pair count. Near the upper endpoint the corresponding bound is $C_m N_A\delta$ by the same summation. The observations left between these ends remain interacting.

### A bounded version with the whole of each band observed through noise

One can also avoid the hard pins. Let $K_s=\exp(s\Delta/2)$ on a single group, with the same bi-invariant metric as in [box purity (18)](box-purity.md#2c-a-square-of-local-force-covariances-on-one-ordinary-box). For an output density $k_i$ given its hidden predictors write $k_{i,s}=K_s k_i$. At fixed $m$ there is a constant $\nu>0$ such that

$$
   \sup_i\sup_{\text{predictors}}\Vert\nabla\log k_{i,s}\Vert_\infty
                               \le C_m e^{-\nu s}.
$$

Indeed $k_{i,s}\ge l_m$ by positivity. Each left derivative of $k_i$ is uniformly bounded and has Haar mean zero. It commutes through the heat operator. On the compact connected group the time-one heat kernel has strictly positive minimum by ellipticity and compactness. Subtract that constant kernel to contract each mean-zero derivative in supremum norm at every integer step. No product-space minimum is used. See also [Naud, §4.1](https://arxiv.org/pdf/1104.1874#page=20) for the compact group heat expansion.

Independently draw $s,t$ with density $w(s)=2\nu e^{-2\nu s}$, use noise time $s$ on the whole first list and $t$ on the second, and record the noisy links $Z$ together with both times. Choose $i,j$ uniformly as in (14) independently of $Z$. With the chosen indices fixed in the conditioning define

$$
 L_i=\frac{\nabla\log k_{i,s}(Z_i)}{\sqrt{w(s)}},\qquad
 L_j=\frac{\nabla\log k_{j,t}(Z_j)}{\sqrt{w(t)}} .
$$

These bounded vectors depend just on the local predictor, the meter and its reading. On the actual joint law,

$$
 \boxed{\quad I_m=\tfrac12 N_A N_B\,\mathbb E
     \left\Vert\operatorname{Cov}(L_i,L_j\mid Z,i,j)\right\Vert_{\rm HS}^2 .
       \quad}                                                     \tag{15a}
$$

To see this, condition first on all the predictor choices. The two noisy likelihood factors have zero mixed log derivative at these distinct links. The mixed log derivative **after** integration is therefore the posterior covariance of the two log derivatives. Apply the entropy differentiation in (18) to the band density. The sampling density cancels the squares of the two normalizations. In particular a Jacobian or a logarithmic derivative of the full stopped action is never required. Both designs use local probes and nonlocal conditional expectations. Their root mean squares have the same size up to constants at fixed $m$.

## 7. A dichotomy at one fixed resolution

Let $P(T)$ denote the full log deficit $-\log(1-d)$ on the $T$ by $(2T)^3$ box, and $W(T)=Z(T)-1$. Use $T$ on a common admitted sequence as in §1. Take the mesh limit first at fixed $R,T$, then increase $R$, always using the returning coefficient for every comparison at that regulator. Write an underline for these ordered lower limits. Only after these operations may $T$ grow. For a fixed sufficiently high $m$ set $t=T/a_m$ and take $r=A_m\lambda\log(2+t)$ rounded up, with $A_m$ a sufficiently large fixed constant. Require the screening and support estimates used in (7) for these radii with the displayed volume dependence. Then $N_A,N_B\asymp_m t^3\log t$. The constants may depend on $m$, which stays fixed.

**Claim.** Under these hypotheses the following alternatives are exhaustive. One may use the root mean square of the covariance in (15a) in place of that of $D$ throughout. The pressure bound used for the absolute error estimate and for (20) is unnecessary for the dichotomy itself.

* If the ordered lower limit of $W(T_0)$ is at most $7/80$ at some admissible physical $T_0$, then $\underline I_m(T)\le C e^{-c T}$ at all sufficiently large admitted $T$. In particular the ordered lower limit of the root mean square of $D$ in (14) decreases exponentially.
* Otherwise $\underline I_m(T)\ge \log(87/80)-o(1)$ as $T$ grows. In particular

$$
 \liminf_{t\to\infty} t^3\log t\,\underline{(\mathbb E D^2)^{1/2}}>0 .
                                                                    \tag{16}
$$

Thus it suffices to beat $1/(t^3\log t)$ in root mean square on an unbounded subsequence. The condition still missing is on **one pair of bounded functions of the local predictors averaged over the randomly revealed data**. The averaging rule is fixed in (14). An unconditioned two-link covariance could vanish just by gauge symmetry.

**Proof of the lower estimate.** By [the overlap bound](box-purity.md#2b-fixed-end-cylinders-averaged-in-the-actual-slice-law),

$$
          \log(1+W(T))\le I_0\le I_m+E_T .                        \tag{17}
$$

The reference pressure comparison bounds $L_T=O_m(t^3)$ on the ordered upper limits by the argument of (6) with a fixed reference cube. Choose $A_m$ large enough that $\epsilon=O_m(t^{-6})$, for example. Then $E_T\to0$. For a quantitative test at one size it suffices that the ordered lower limit of $N_A N_B\mathbb E J+E_T$ be at most $\log(87/80)$.

One can bypass the pressure assumption here. Use [the rank-one distance estimate](box-error-budget.md#1-the-distance-to-product-laws) with the decoded probability $P'$ of (7). Its leading squared singular value is at least $\exp(-I_m)$ by data processing and Jensen. Thus

$$
 \sqrt{\frac{W(T)}{1+W(T)}}\le\sqrt{1-\exp(-I_m)}+\sqrt{2\epsilon}.
                                                                    \tag{17a}
$$

This proves the second alternative from just (7) and (15). It also gives a direct test at fixed $T$ with allowance $\sqrt{7/87}$ on the right. All errors must be included on the same extraction.

**Proof of the upper estimate.** A shape comparison keeps the spatial torus of the hot trace at its actual size. At one regulator let $P(s;b,c,d)$ be the log cost of doubling the time side $s$ with these transverse lengths. All transfers in this paragraph use the same bare coefficient. The following identity is exact by expansion of the four partition functions:

$$
 \begin{split}
 P(s;2b,c,d)&=2P(s;b,c,d)-2P(b;s,c,d)+P(b;2s,c,d)\\
 &\le 2P(s;b,c,d)+P(s;2s,c,d)\qquad (b\ge s).
 \end{split}                                                      \tag{18}
$$

Indeed $P$ is nonnegative and decreases with the first argument by convexity of the log power sum. For transverse lengths $2s$ times powers of two, reduce a doubled side and induct on the sum of those powers' exponents. Each term in the upper bound has spent at least one doubling. Hence for $s=T/4$,

$$
        \log Z(T/4)\le P(T/4;2T,2T,2T)\le 3^6 P(T/4).             \tag{19}
$$

The first bound uses $Z(T/2)\le Z(T/4)$ on the same spatial box. The rightmost $P$ uses its own standard shape, of spatial side $T/2$. Only the fine grid needs to fit the intermediate shapes.

On the sequence realizing the small input at $T_0$, [box purity (10)–(11) and the last integer enlargement](box-purity.md#finishing-at-the-exact-returning-size) give $P(T/4)\le 2 W(T/4)\le C e^{-c T}$ at each sufficiently large fixed $T$. Here one stops the very same finite iteration at $T/(4a)$ steps instead of $R/(2a)$. The starting allowance has a strict margin for a small enlargement. No new extraction with a different bare coupling is needed. Apply (19), (11) and (15). This proves the first alternative.

**What is controlled even without the small input?** Under [diagonal pressure (1)–(2)](diagonal-pressure.md#1-statement) with $\alpha=10^{-5}$, (19) bounds the ordered upper limit of $I_m$ by $C_m t^{3-\alpha}$. Thus the ordered upper limit of the root mean square in (14) is

$$
             O_m\left(\frac{t^{-(3+\alpha)/2}}{\log t}\right).     \tag{20}
$$

For the unweighted information itself the extra observed thickness costs at most $O_m(t^{2-\alpha}\log t)$ by (11). These powers are conditional on that same reference estimate. They leave a gap between (20) and the required scale (16).

Exponential decrease in the first alternative, or even a zero lower limit on the left of (16), is equivalent to existence of a small **full thermal** box under the stated assumptions. By the matching hypotheses that is sufficient for a common physical gap. A converse for the local vacuum gap would need additional control of the finite-volume sectors. This argument does not assert such a converse. The lower limits in the first alternative need not be upper limits on other extractions.

## 8. Recovering the bounded cylinder reading on the same draws

The average of a score square is useful for estimating the test. There is also a way to recover the **random variable** in [box purity (16)](box-purity.md#2b-fixed-end-cylinders-averaged-in-the-actual-slice-law) at one fixed resolution. Keep the actual coupling in both draws, including when comparing two different test periods. The pair law of the two bands is denoted by $Q$, with positive density $q$. Put

$$
 A_Q=\tfrac12\log\frac{q(u,y)q(\tilde u,\tilde y)}{q(u,\tilde y)q(\tilde u,y)},\qquad
 v(z)=(\tanh z,\operatorname{sech} z).
$$

For the raw pair law $P$ this gives $A_P=A$ of the cylinder because the slice density contains the **square** of the half transfer. In what follows two original Wilson histories are drawn independently, and both the slices and the band readings are retained from these very same histories. No independent decoding of the slices is done in this comparison.

With the assumptions on the forward and reverse channels of §5, one has

$$
 \boxed{\quad
 B(T):=\mathbb E\Vert v(A_P)-v(A_Q)\Vert^2
       \le 8\delta_T+16\sqrt\epsilon,\qquad
 \delta_T=64(r/\ell)\, e^{-P(T)}\log Z(\ell).
 \quad}                                                           \tag{21}
$$

The symbol $P(T)$ is the log cost of §7, whereas $P$ alone is the pair law. Neither a uniform bound on the unbounded log odds nor a lower bound for every endpoint density enters.

**An exact conditional identity.** Before revealing anything, choose a fair sign for direct or exchanged pairing of the two second observations. For any recorded pair of lists $\mathcal F$ let $m_{\mathcal F}$ be the conditional mean of that sign. Put $h_{\mathcal F}=\sqrt{1-m_{\mathcal F}^2}$. These are precisely the two coordinates of $v(A)$ for the corresponding pair law, using the density ratio or its measure version. In the equal mixture $\mathbb E h_{\mathcal F}=H_2(\mathcal F)$ by the geometric mean identity. If $\mathcal F$ is part of $\mathcal G$, then

$$
 \mathbb E[\Vert v_{\mathcal G}-v_{\mathcal F}\Vert^2\mid\mathcal F]
   =2h_{\mathcal F}(h_{\mathcal F}-\mathbb E[h_{\mathcal G}\mid\mathcal F]).
                                                                    \tag{22}
$$

Expand the unit vectors and use $\mathbb E[m_{\mathcal G}\mid\mathcal F]=m_{\mathcal F}$. The bracket is nonnegative by concavity. Thus the mean squared error is at most twice the affinity drop. Its value is unchanged if we average in the direct law alone, since simultaneously exchanging the second observations reverses both first coordinates and leaves both second coordinates unchanged.

Use $\mathcal G$ consisting of both kinds of observations, and compare it to each of the two lists separately. They are nested in $\mathcal G$ with the same sign. The joint reading is a product-channel image of the raw bands of radius $2r$, because the forward choices on the two sides are local and disjoint. The reverse channels and the square-root estimate of §3 give $H_2(Q)\le H_2(P)+4\sqrt\epsilon$.

**Keeping the hot trace at half time.** In (5) with $D=2T$, the convexity argument needs only an upper bound on $f_D(\ell/2)-f_D(\ell)$. For $s=\ell/2$, relative entropy of the circular two-point density $p_s p_{D-s}/Z(D)$ against $p_s^2/Z(2s)$ gives

$$
       f_D(s)-f_D(\ell)
          \le f_D(s)-f_D(D-s)\le\log[Z(2s)/Z(D)]\le\log Z(\ell).
$$

This is [the thermal closure comparison before (5)](thermal-closure.md#a-local-estimate-on-the-actual-circle). Consequently (4) with cycle length two and band radius $2r$ gives $H_2(P)-H_2(\mathcal G)\le\delta_T$, keeping the original factor $H_2(P)=e^{-P(T)}$. Apply (22) twice and use the squared triangle inequality. This proves (21).

### Two neighboring physical sizes

Take $T_j=2^j T_0$, keeping $m$ fixed high and $r$ as in §7 with $\epsilon=O_m(t^{-6})$. Require all comparisons on the same fine grids and at the same coupling, with physical returns large enough for each finite list. Suppose only that the starting log cost $P(T_0)$ has a finite ordered upper bound, for example by (6). At fixed regulator (18) in §7 gives

$$
   \log Z(T_j/2)\le27 P(T_{j-1}),\qquad
   P(T_j)\le27P(T_{j-1}).
$$

The first estimate uses three spatial doublings and the second also uses time monotonicity. Write $p_i=P(T_i)$ on this one regulator. The initial bound gives $p_i\le C27^i$ on the ordered tails. Thus for $t=T_j/a_m$ sufficiently large,

$$
 \boxed{\qquad
 \limsup_R\limsup_{a\downarrow0}\min\{B(T_j),B(T_{j-1})\}
                \le C_m\,\frac{\log^2(2+t)}{t}.
 \qquad}                                                          \tag{23}
$$

If $p_{j-1}\le 6\log(2+t)$, apply (21) at $T_j$. Otherwise apply it at $T_{j-1}$, using $p_{j-2}e^{-p_{j-1}}\le C27^{j-2}(2+t)^{-6}$ and $27<2^5$. This proves (23) before choosing a common extraction. The better member can depend on the regulator. Taking a minimum after the upper limits separately would be unjustified.

The stronger single-size estimate (21) also gives an error tending to zero at a set of indices of density one on every simultaneous limiting extraction of these scalar data. Indeed put $a_j=\log(1+p_j)$ for the limiting costs. Each increase is at most $\log 27$, so the sum of all positive drops up to index $J$ is at most $a_0+J\log 27$. Only $O(\log(2+J))$ indices can have a drop greater than $j(\log 2)/2$, by counting separately on dyadic blocks of indices. Elsewhere $p_{j-1}e^{-p_j}\le 2^{j/2}(1+p_j)e^{-p_j}\le 2^{j/2}$. This suffices in (21). On any fixed range of finite physical sizes, taking $m$ increasingly fine instead recovers the reading at each size under (6).

**Use and limitation.** Every Lipschitz function on the bounded semicircle is recovered with mean absolute error at most its Lipschitz constant times $\sqrt{B(T)}$. For example, a tail bound at $|\tanh A_Q|\ge u$ transfers to $|\tanh A_P|\ge u+\eta$ at an additional probability cost at most $B(T)/\eta^2$. A small discrepancy also occurs when both measurements distinguish the pairing almost perfectly. It is the smallness of the response itself, or of (15), that the physical gap test still requires.

## 9. Which physical exponent do the cylinder readings measure?

At fixed bare coupling, [SYLforge, §§5–6](https://github.com/SYLforge/yang-mills-spectral-tests/blob/6235f22c667409ccbd7d6c3c248d966cd707714b/papers/one-box.tex#L181-L224) compares opposite-slice information with thermal entropy and determines an asymptotic rate on spatial sections. Here we retain the dependence of the bare coupling on the returning box. We also allow whole time bands. The rate obtained below is for **ordered lower limits of the full thermal cost**. It gives a lower bound on the local vacuum gap. We do not assume equality with that gap.

### A short comparison that permits thick observations

At a fixed regulator put $g(t)=\log Z(t)$ on the spatial torus of side $2T$. For $h\le T/8$ and $0<\eta<1$ with $4h/T\le\eta\le1-4h/T$, put $s=(1-\eta)T$, with all cuts including $s/2$ on the grid. Then

$$
 \boxed{\quad g(T)\le I_0\le I_{\rm band}(h)
     \le \frac{g(s)-(1-\eta)g(T)}{\eta} .\quad}                    \tag{24}
$$

The upper expression is the Rényi entropy of order $1-\eta$ of the thermal weights. To check the interval of validity put $u=s/2$. Relative entropy on the **original** circle gives
$f_T(u)-f_T(T-u)\le g(2u)-g(T)$, by the same two densities as in §8. The two endpoints of $[u,T-u]$ are respectively no larger than those of $[\ell-2h,T-2h]$. The secant slope of a convex function increases with either endpoint, also on the grid by linear interpolation. Thus (13) gives

$$
 I_{\rm band}(h)-g(T)
   \le \frac{2\ell}{T-2u}\,[f_T(u)-f_T(T-u)]
   \le \frac{g(s)-g(T)}{\eta}.
$$

The first two inequalities in (24) follow by monotonicity of $f_T$ in (13) and data processing. No extrapolation of conditional densities to a fractional time is used.

To bound $g(s)$ using a box of its own aspect ratio, let $v=T/s\ge1$. With two other sides arbitrary the transverse change from $2s$ to $2T$ gives

$$
           P(s;2T,c,d)\le 2v\,P(s;2s,c,d) .
$$

Indeed the new cost is $vP-2e_s+e_{2s}$ as in [box purity (7)](box-purity.md#2-a-rate-as-a-function-of-one-measured-number). The loss $e_s$ is nonnegative. By axis exchange $e_{2s}$ is at most $v$ times the Perron-normalized log trace at $2s$ on the old spatial section. That log trace is at most $P(s;2s,c,d)$. Three such enlargements give

$$
             g(s)\le P(s;2T,2T,2T)\le(2v)^3 P(s).                 \tag{25}
$$

This costs only a bounded factor for $s/T$ bounded away from zero.

### The limit on the returning family

Let the physical lengths increase on a common arithmetic grid of fixed spacing as in §1, allowing arbitrarily large returns for each finite list. Assume the fixed reference pressure and the matching and phase hypotheses of the box theorem. With underlines as in §7, the following limits exist and agree:

$$
 \Gamma=\lim_{T\to\infty}\frac{-\log\underline P(T)}{T}
       =\lim_{T\to\infty}\frac{-\log\underline I_0(T)}{T},
       \qquad 0\le\Gamma\le\inf_\alpha\Delta_\alpha .              \tag{26}
$$

The log of a zero lower limit is interpreted in the extended sense. The phase statement assumes a nontrivial local spectrum. In particular a zero cost at a single fixed physical size in these lower limits would give arbitrarily large gap bounds and is excluded in that case.

Here are the order-of-limits details. The upper bound on $\underline P(T)$ is polynomial in $T$ by (6) at fixed reference size, so the first lower rate is nonnegative. Put $p=\underline P(T_0)$ at a fixed size with $p$ small. The elementary inequalities

$$
                  \log(1+W(T))\le P(T)\le 2\log(1+W(T))
$$

give $\underline W(T_0)\le e^p-1$. Use the subsequence for this initial bound. For every rate strictly below $\log(1/[11(e^p-1)])/T_0$ when $e^p-1\le1/12$, the last enlargement argument of [box purity (10)–(11)](box-purity.md#finishing-at-the-exact-returning-size) bounds $\underline P(T)$ by a constant times that exponential decay at **all** sufficiently large fixed $T$. This uses the same bare coefficient at $T_0$ and $T$ on each regulator. It is an upper bound on a lower limit and does not require that their minimizing subsequences agree. It gives the same lower bound on every phase gap. If the upper rate for $\underline P$ is positive, apply this result separately at each $T_0$ of a sequence realizing the upper rate. The difference between $\log(1/[11(e^p-1)])$ and $-\log p$ stays bounded as $p\downarrow0$. This forces the lower rate up to the upper one and proves the phase bound. A zero upper rate needs only nonnegativity.

For the information rate, $\underline I_0(T)\ge\underline P(T)/2$. For the reverse exponent inequality, take $s$ on the arithmetic grid immediately below or at $(1-\eta)T$, and use $1-s/T$ in (24). By (25) we have $\underline I_0(T)\le C_\eta\underline P(s)$. Taking the large-size lower rate and then $\eta\downarrow0$ proves (26). The same rate holds for the mean square of the raw bounded difference from perfect ambiguity, $\mathbb E\tanh^2 A_P$, since this is between $d$ and $2d$ by [box purity (16)](box-purity.md#2b-fixed-end-cylinders-averaged-in-the-actual-slice-law), and $d=1-e^{-P(T)}$.

### Recovering the exponent from bounded local functions

To measure an exponent rather than test its positivity, choose the fixed-resolution bands differently. For each high $m$ put $r=\rho_m T$, rounding up as before, where $\rho_m\downarrow0$ and $\rho_m/\lambda\to\infty$ in fixed physical units. Assume the screening rate $c$ of (7) is uniform as in §3, or require $c_m\rho_m/\lambda\to\infty$ for the rates actually available. Write $I_m^{\rm wide}$ for this choice. Then

$$
 \lim_{m\to\infty}\liminf_{T\to\infty}
       \frac{-\log\underline I_m^{\rm wide}(T)}T
 =\lim_{m\to\infty}\limsup_{T\to\infty}
       \frac{-\log\underline I_m^{\rm wide}(T)}T
 =\Gamma .                                                         \tag{27}
$$

Indeed (24) applies to $h=2r$ for each fixed $\eta>8\rho_m$ sufficiently small and all large $T$. Use forward data processing and (25), giving a lower rate at least $(1-8\rho_m)\Gamma$. For the upper rate, (17a) implies

$$
       \frac{\underline W(T)}{1+\underline W(T)}
                         \le 2\underline I_m^{\rm wide}(T)+4\epsilon .
$$

Its left side has rate $\Gamma$ by (26) and the elementary log bounds. For all sufficiently high fixed $m$ the error decays strictly faster, giving the upper rate. Since $N_A N_B$ is only polynomial in $T$ at fixed $m$, (27) holds unchanged for the **mean square** of $D$ in (14) or of the conditional covariance in (15a). The root mean square has half this exponent. The logarithmic widths of §7 were sufficient for the yes-or-no test but their error bound cannot simply be used to recover an exponential rate.

Under these hypotheses $\Gamma>0$ is equivalent to success of the full one-box test. All steps estimating $\Gamma$ from above or below still allow $\Gamma=0$. Excluding that case requires a dynamical bound.

[r13]: https://github.com/ernestyalumni/mathphysics/blob/76aec828cbe46f45acd05829c79aa6d6d733a4a2/docs/plans/yang-mills-mass-gap/notes/YM-R13-replica-swap.md#endpoint-exchange
[r135]: https://github.com/ernestyalumni/mathphysics/blob/76aec828cbe46f45acd05829c79aa6d6d733a4a2/docs/plans/yang-mills-mass-gap/notes/YM-R135-unweighted-entropy.md
[r177]: https://github.com/ernestyalumni/mathphysics/blob/76aec828cbe46f45acd05829c79aa6d6d733a4a2/docs/plans/yang-mills-mass-gap/notes/YM-R177-wall-histories.md
[r189]: https://github.com/ernestyalumni/mathphysics/blob/76aec828cbe46f45acd05829c79aa6d6d733a4a2/docs/plans/yang-mills-mass-gap/notes/YM-R189-marked-bands.md
[slope]: https://gist.github.com/Magicalliuning/f996ab8a71e48694d69965e9c893d3f4/b1f1e2d8da6682466272ab29aa35ca744c13216b#file-02-wall-md
[buffer]: https://gist.github.com/Magicalliuning/dff569cfaf80332a5502f7fff15ebe2f/dfcc9a7276802db23b268bf2c21585f658e9f0a4#file-wilsonbufferedwalls-zh-md
