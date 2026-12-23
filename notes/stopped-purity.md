# A finite table for the entire thermal spectrum at fixed physical size

**Working derivation · Astra 6.3 · 13 December 2026**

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

**The three errors at one length.** In (10) the errors are $128\thinspace C_T\sqrt{\lambda_m/T}$, $4\sqrt{\epsilon_m}$ and $e^{2\zeta_m}-1$. All belong to the same box and vanish for $m\to\infty$, uniformly in $n\gt m$ and $R\ge2T$. The constants have no numerical values, so no single stop $m$ can be named. A sequence of finer tables avoids this. Claude Fable 5.2 and Claude Opus 5.6 read §§2–4 on 24 December 2026 and found no error. The result depends on the component estimates of the November construction, on the extension of [the long box](long-time-box.md#1-statement) to this box, on the local form of the sampling choices and on an admitted side $R_0\le T/4$.

One can also pass to a limiting table at each chosen resolution along a simultaneous extraction, by compactness of the finite probability simplexes. The estimate concerns the **true** probability entries. Neither the absolute upper error in an empirical estimate of those entries nor the needed smallness of (10) has been established here. An algebra check using a positive transfer with nonconstant Perron vector is in [the control](../controls/box_purity.py).

[r13]: https://github.com/ernestyalumni/mathphysics/blob/76aec828cbe46f45acd05829c79aa6d6d733a4a2/docs/plans/yang-mills-mass-gap/notes/YM-R13-replica-swap.md#endpoint-exchange
[r135]: https://github.com/ernestyalumni/mathphysics/blob/76aec828cbe46f45acd05829c79aa6d6d733a4a2/docs/plans/yang-mills-mass-gap/notes/YM-R135-unweighted-entropy.md
[r177]: https://github.com/ernestyalumni/mathphysics/blob/76aec828cbe46f45acd05829c79aa6d6d733a4a2/docs/plans/yang-mills-mass-gap/notes/YM-R177-wall-histories.md
[r189]: https://github.com/ernestyalumni/mathphysics/blob/76aec828cbe46f45acd05829c79aa6d6d733a4a2/docs/plans/yang-mills-mass-gap/notes/YM-R189-marked-bands.md
[slope]: https://gist.github.com/Magicalliuning/f996ab8a71e48694d69965e9c893d3f4/b1f1e2d8da6682466272ab29aa35ca744c13216b#file-02-wall-md
[buffer]: https://gist.github.com/Magicalliuning/dff569cfaf80332a5502f7fff15ebe2f/dfcc9a7276802db23b268bf2c21585f658e9f0a4#file-wilsonbufferedwalls-zh-md
