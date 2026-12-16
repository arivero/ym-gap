# How large are the actual losses at late depths?

**Working calculation · Astra 6.3**

**Update.** The [ordinary arithmetic calculation](ordinary-loss.md) now uses the Wilson translated Gram matrices to control the unweighted average as well, under [a lower-weight condition near a positive edge](half-derivative.md). The binomial result below and the [equal-weight window test](window-loss.md) have no such condition.

Use the [moving-boundary experiment](directional.md), including the **unshifted** Wilson history, the literal local stress difference and the two physical limits in that order. Write

$$
 A_j=\|G_j\|^2,\qquad
 \ell_j=1-A_{j+1}/A_j,\qquad
 r_j=\langle \widehat G_j,A(A+\tau)^{-1}\widehat G_j\rangle .
$$

Here $A$ without an index is the full diffusion generator or the rate-one link generator with the corresponding $\tau$. The actual fractional loss $\ell_j$ comes from redrawing an interior. We have $0\le r_j\le\ell_j\le1$. Use zero at zero input. Fixed finite lists are eventually free of zeros by [directional (3)](directional.md#exact-rate-in-both-ordered-limits). The convention for a depth limit in this note is to take **both** ordered asymptotic values at each fixed list, then send the depth to infinity.

There are three results for this experiment.

1. The accumulated actual logarithmic loss grows at least as $8\log J-O(1)$. Even the sum of the actual fractional losses diverges.
2. There is a bounded weighted **arithmetic** average of the actual fractional losses with exact limit $1-e^{-2hM_{\ast}}$. Its weights are explicit. It also gives an alternative sufficient resolvent test.
3. On any nonzero spatial band the corresponding weighted average is strictly positive even at zero mass. A spatial translation filter lets us calculate and separate this kinematic contribution. The criterion at the end uses the actual moving means.

## Unweighted lower bounds

Let

$$
 b_j=(j+1)^{-6}-2(j+2)^{-6}+(j+3)^{-6},\qquad
 L_j=-\log(e_j/e_0).
$$

By [the monotone shell factor](transfer.md#an-eighth-power-bound-on-the-actual-two-slice-overlap),

$$
 \frac{e_{j+m}}{e_j}\le\frac{b_{j+m}}{b_j}.
$$

Indeed tilt the weight $z^5e^{-(j+1)z}(1-e^{-z})^2$ by the increasing spectral factor and take the expectation of the decreasing $e^{-mz}$. Its expectation before tilting is the ratio on the right. Thus

$$
 \mathcal L\sum_{j<J}-\log(1-\ell_j)\ge L_J
 \ge\log(b_0/b_J)=8\log(J+1)-O(1).                         \tag{1}
$$

This uses the antipodal upper bound on $A_J$ and $A_0\to e_0$. Here and below $\mathcal L=\liminf_R\liminf_a$ and $\mathcal U=\limsup_R\limsup_a$ on the prescribed sequence. The termwise ratio bound above is for $e_j$, with no termwise ratio comparison assumed for $A_j$.

For an actual one-sided loss at every depth, let $H_j$ be the antipodal conditional mean given the slices at $-jh,R/2-jh$. Move just the left end out by $h$, obtaining $K_j$ at $-(j+1)h,R/2-jh$. Its interior contains each of the interiors for $H_j,H_{j+1}$. Thus

$$
 \|H_j-K_j\|^2-\|H_{j+1}-K_j\|^2
       =\|H_j\|^2-\|H_{j+1}\|^2\ \longrightarrow\ e_j-e_{j+1}.
$$

The fractional loss on moving the left end out is at least $1-b_{j+1}/b_j$ in ordered lower limit, asymptotic to $8/j$ for the bound. The restoration from shifting the other end back is displayed explicitly.

For the original two-ended experiment there exists a finite constant $C$ such that at every $j$,

$$
 L_j\le \mathcal L\log(A_0/A_j)\le\mathcal U\log(A_0/A_j)
       \le C(1+L_j).                                           \tag{2}
$$

Indeed $\sqrt{e_{2n}}/e_n\le e_0^{-1/2}\exp(L_n/2)$ by monotonicity. In [directional (3)](directional.md#exact-rate-in-both-ordered-limits) take a matching level with $s_l$ just above a sufficiently large multiple of $1+L_n$. The matching errors decay exponentially in $s_l$, $\log C_l=O(s_l)$ and consecutive $s_l$ have bounded ratios. This proves (2) for $2n$. For $2n-1$ use nesting and $L_n\le L_{2n-1}$.

Now $L_j$ is increasing, concave on the grid by log convexity of $e_j$, and unbounded. Take the first crossing of each threshold $D^k$ for fixed $D>2C+2$. Overshoots are bounded by $L_1$. By (2) the ratio of terminal to initial $A$ on each complete block between successive crossings is at most $\exp(-D^k/2)$ in ordered upper limit for all sufficiently large $k$. The elementary inequality $\sum\ell_j\ge1-\prod(1-\ell_j)$ on each such block proves

$$
            \mathcal L\sum_{j<J}\ell_j
               \ge c\log(1+L_J)-C'\ \ge c\log\log(J+2)-C'' .    \tag{3}
$$

The physical limits are applied only to finitely many blocks for each $J$. Neither (1) nor (3) supplies a positive density of losses.

## A bounded arithmetic average with an exact limit

Fix $0<p<1$ and put $b_{nj}=\binom nj p^j(1-p)^{n-j}$. In this section let $a_j$ stand for any of the positive squared norms specified below. Define

$$
 S_n=\sum_{j=0}^n b_{nj}a_j,\qquad
 \theta_{nj}=b_{nj}a_j/S_n .
$$

If the ordered depth limits of $a_j^{1/j}$ both equal $q>0$ and all fixed entries have strictly positive finite ordered bounds, then

$$
 \sum_{j=0}^n\theta_{nj}\left(1-\frac{a_{j+1}}{a_j}\right)
                 \ \longrightarrow\ 1-q .                        \tag{4}
$$

In fact the weights concentrate exponentially at $j/n=pq/(1-p+pq)$. To check this, at every fixed finite list on the ordered tails squeeze its entries between $C_\epsilon^{-1}(qe^{-\epsilon})^j$ and $C_\epsilon(qe^\epsilon)^j$. The constant can be chosen independently of the length by the ordered root limits, absorbing the finitely many initial entries. For the upper tail relative to the center plus a fixed margin, multiply the numerator by the exponential of $s$ times the excess of $j$ over the threshold, $s>0$. The exponential rate bound uses
$\log(1-p+pqe^{\epsilon+s})-\log(1-p+pqe^{-\epsilon})$
minus $s$ times the threshold fraction. It is negative for small $s>0$ and then small enough $\epsilon$ by differentiation at zero. Reverse the sign for the other tail. Consequently

$$
 (1-p)S_n/S_{n+1}
  =\sum_j\theta_{n+1,j}(1-j/(n+1))\ \longrightarrow\ \frac{1-p}{1-p+pq}.
$$

Pascal's identity gives $\sum\theta_{nj}a_{j+1}/a_j=[S_{n+1}/S_n-(1-p)]/p$, proving (4). No pointwise ratio limit was needed.

For $a_j=A_j$ the root is $q=e^{-2h M_{\ast}}$ by [directional (4)](directional.md#exact-rate-in-both-ordered-limits). We obtain

$$
 \boxed{\quad
   \sum_{j=0}^n\theta_{nj}\ell_j\longrightarrow 1-e^{-2hM_{\ast}},
 \qquad
   \Delta_\alpha\ge\frac{-\log(1-\rho_p)}{4h},\qquad
   \rho_p=\limsup_n\mathcal U\sum_{j=0}^n\theta_{nj}r_j .
 \quad}                                                         \tag{5}
$$

In particular this test on a single late binomial window uses a positive sum of **unnormalized** quadratic forms divided by the same sum of squared norms. The gap conclusion uses $r_j\le\ell_j$ and [PionGap's charge comparison](charge.md). The window depends on the surviving norm. A lower bound on $\rho_p$ would not automatically be a lower bound for the uniform arithmetic average in [the first target](../NEXT_STEPS.md#1-measure-the-loss-as-the-boundaries-move).

For example take $A_j=\exp(-\lfloor\sqrt j\rfloor^2)$. This can be realized by nested projections of the vector with coordinates $\sqrt{A_j-A_{j+1}}$ on the coordinate tails in $\ell^2$. The loss is nonzero only just before squares. Its uniform arithmetic average tends to zero and (4) tends to $1-e^{-1}$. This example tests what follows from nesting and rates alone.

## Resolving the moving mean by spatial momentum

Use the three spatial translations through $h$, with phases $x=h\mathbf p\bmod 2\pi$. Write $P_B$ for their joint spectral projection on a nonempty open set $B$ of the phase torus with Lebesgue-null boundary. Use the representative distance to zero in $[-\pi,\pi]^3$, and set $p_B=h^{-1}\inf_{x\in B}|x|$. Then

$$
 \boxed{\quad
 \lim_{j\to\infty}\frac{-\log\|P_B\widehat G_j\|^2}{2jh}
 =\sqrt{M_{\ast}^2+p_B^2}-M_{\ast} .
 \quad}                                                         \tag{6}
$$

In particular all fixed neighborhoods of zero asymptotically carry the entire norm. This holds even with a strictly positive gap.

Indeed restrict [the physical increment measure](interior.md#how-the-spatial-momentum-is-read-on-a-torus)
$d\Pi=e^{-2hE}(1-e^{-2hE})^2|\mathbf p|^4\thinspace d^3\mathbf p\thinspace d\bar\sigma(s)/(2E)$,
$E=\sqrt{s+|\mathbf p|^2}$, to phases in $B$. Its moments
$e_j^B=\int_B e^{-2jhE}d\Pi$ are positive and have rate $E_B=\sqrt{M_{\ast}^2+p_B^2}$. Every neighborhood of the mass edge has positive shell weight and the boundary of $B$ has zero weight. At each fixed delay convergence on these bands follows from convergence of the spatial Fourier coefficients of the positive antipodal pairing measures and compactness of the phase torus. This accounts for all aliases.

Spatial projections commute with conditioning on the indicated full slices or exteriors by invariance of their sigma algebras and of the law. The upper comparison with the shifted antipodes therefore gives $\mathcal U\|P_B G_j\|^2\le e_j^B$. For $j=2n$, pair $P_B G_{2n}$ with $P_B F_{l,n}$ where $F_{l,n}=\Theta\tau_{nu}D_l$ is the exterior test of [directional (3)](directional.md#exact-rate-in-both-ordered-limits). Its norm remains at most $2C_l$. The pairing equals $\langle F_{l,n},P_B D_\star\rangle$. Put the entire time delay on the right. The left discrepancy at level $l$ costs $2\eta_l$ in reflected norm and the right projected vector has limiting reflected squared norm $e_{2n}^B$. This gives

$$
 \sqrt{\mathcal L\|P_B G_{2n}\|^2}
 \ \ge\ \frac{[e_n^B-2\eta_l\sqrt{e_{2n}^B}]_+}{2C_l}.
$$

Since $\log(\sqrt{e_{2n}^B}/e_n^B)=o(n)$, the same scheduled choice $s_l=o(n)$ as in directional (3) makes the numerator at least $e_n^B/2$ and the denominator subexponential in $n$. Nesting persists after spatial projection. Squeeze the odd depths and divide by the unprojected norm to obtain (6).

Apply (4) with $a_j=\|P_B G_j\|^2$. The weighted average of the **actual fractional losses on the band** is exactly $1-e^{-2h E_B}$ in the limit. It is at least $1-e^{-2h p_B}$, unconditionally positive when $p_B>0$. The part beyond that bound would certify a common gap. Equivalently, if the relative leakage rate in (6) is at most $b$ with $0<b<p_B$, then $\Delta_\alpha\ge(p_B^2-b^2)/(4b)$ in every phase.

## Separating the kinematic cost with a spatial filter

A second use of (6) gives an arithmetic test with **zero** massless baseline and an adjustable sensitivity. Let $U$ translate by $h$ in one spatial direction. Fix $0<v<1$ and define $W_v$ by the multiplier $e^{v(|x|-\pi)}$ in its phase $x\in[-\pi,\pi]$. This is a contraction. Its real Fourier coefficients are

$$
      c_k=\frac{v((-1)^k-e^{-\pi v})}{\pi(v^2+k^2)},\qquad k\in\mathbb Z .
$$

They have absolute sum one by evaluating at $\pi$. At finite period the coefficients can be summed in each residue class, or the multiplier applied on the finite cyclic group. At $v=0$ set $W_0=1$.

Write $Z_j=W_v^j G_j$, $V_j=Z_j/\|Z_j\|$ and $a_j=\|Z_j\|^2$. In this case the momentum law in $V_j$ concentrates exponentially at first-coordinate absolute phase $x_v$ and transverse phase zero, where

$$
 s=h M_{\ast},\qquad
 x_v=\min\{\pi,vs/\sqrt{1-v^2}\},\qquad
 D_v=\sqrt{x_v^2+s^2}.
$$

Indeed, the rate for $\|Z_j\|^2$ is the minimum over the phase torus of

$$
                   2\sqrt{|x|^2+s^2}+2v(\pi-|x_1|).
$$

For the upper bound on the integral cover the torus by finitely many small open boxes, using the supremum of the filter on each and the unnormalized version of (6). For the lower bound use a single box around a minimizer, with its filter infimum. Shrink the boxes after the rates are taken. Minimization in $|x_1|$ gives the displayed formula, including $s=0$. Any closed set away from the minimizers has strictly greater rate. The same concentration holds on the normalized $W_v^jG_{j+1}$ since $j/(j+1)\to1$. Consequently

$$
       \tfrac12\|V_j-U V_j\|^2\ \longrightarrow\ 1-\cos x_v.        \tag{7}
$$

In particular letting $v\uparrow1$ **after** the depth limit gives zero if $M_{\ast}=0$ and two for every $M_{\ast}>0$.

For the temporal test take $\theta_{nj}$ with the new $a_j$, and put $\ell_j(v)=1-\|\mathbb E[V_j\mid\mathcal F_{j+1}]\|^2$. Exactly

$$
 \frac{a_{j+1}}{a_j}
   =(1-\ell_j(v))\thinspace 
     \frac{\|W_v^{j+1}G_{j+1}\|^2}{\|W_v^jG_{j+1}\|^2}.
$$

The last ratio tends to $e^{2v(x_v-\pi)}$ by concentration. Since $q=e^{-2D_v+2v(x_v-\pi)}$, (4) and concentration of the depths give

$$
 \boxed{\qquad
        \sum_{j=0}^n\theta_{nj}\ell_j(v)\ \longrightarrow\
        1-e^{-2D_v} .
 \qquad}                                                        \tag{8}
$$

Here $D_v=0$ if $s=0$. For fixed $s>0$ the limit rises to $1-e^{-2\sqrt{\pi^2+s^2}}$ as $v\uparrow1$. At each fixed $v<1$, $D_v\le s/\sqrt{1-v^2}$. Since the filter preserves time support, [directional (5)](directional.md#turning-1-into-a-single-resolvent-estimate) applies directly to $V_j$. A lower bound $r>0$ for the ordered upper asymptotic window average of its resolvent losses would imply
$\Delta_\alpha\ge-\sqrt{1-v^2}\log(1-r)/(4h)$.

The amplification costs precision. The squared signal has rate $2D_v+2v(\pi-x_v)$ even at zero mass, where it is $2\pi v$. A fixed absolute accuracy or results at one depth cannot distinguish the two limits. This construction separates a positive kinematic loss on a band from the desired strict loss. It gives no lower bound for $r_j$ from $\ell_j$.
