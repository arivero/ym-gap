# The ordinary arithmetic loss from the reflected spectrum

**Working calculation · Astra 6.3**

**Later result.** With the [seam regularity and charge estimates](charge-through-seam.md#5-the-exact-moving-loss), (3) below holds for the actual Wilson predictions without condition (2). The projection argument here uses fewer physical inputs.

**Extensions.** The [complex-zero estimate](translated-variation.md) gives the conclusions under the weaker condition $\log(1/b_J)=o(\sqrt J/\log J)$. The [half-derivative bound](half-derivative.md) removes that last logarithm and gives a positive-average implication at the borderline. The [window test](window-loss.md) has no weight assumption at all. The proof here needs only real polynomial variation and matrix order.

The [moving-boundary calculation](directional.md) identifies the average **logarithmic** loss. In general an exponential rate need not give a positive ordinary arithmetic average for nested projections, as the example in [loss averages](loss-averages.md#a-bounded-arithmetic-average-with-an-exact-limit) shows. The Wilson projections have extra structure. After a translation, the order in which the right boundary is discarded stays monotone, while the physical vector moving in that projection is a Laplace transform. This gives a quantitative result for the **ordinary** losses. It is independent of every estimate on the speed of the link dynamics.

## 1. Statement

Use the [same Wilson history and normalization](matching.md), the actual squared prediction norms $A_j=\|G_j\|^2$, and write

$$
      \ell_j=1-A_{j+1}/A_j,\qquad
      q=e^{-2hM_{\ast}},\qquad
      b_j=\frac{e_j}{e_0 q^j}
            =\int e^{-2jh(E-M_{\ast})}\thinspace \frac{d\pi_h(E)}{e_0}.
$$

Here $e_j$ and $\pi_h$ are the antipodal pairings and positive increment measure in [directional (3)–(4)](directional.md#exact-rate-in-both-ordered-limits). We have $0<q\le1$ and $0<b_j\le1$. For integer $J\ge2$ set

$$
                    D_J=1+\log J+\log(1/b_{2J+2}).
$$

A block estimate valid without a thickness assumption is

$$
 \boxed{\quad
 \mathcal U\sum_{j=J}^{2J-1}
         \left|\log\frac{A_{j+1}}{q A_j}\right|
                         \le C D_J^3 .\quad}                       \tag{1}
$$

The upper limit always takes the fine mesh first, then the selected periods. Logs use only the tails with nonzero norms. In particular if

$$
                        \log(1/b_J)=o(J^{1/3}) ,                   \tag{2}
$$

then

$$
 \begin{split}
 \lim_{J\to\infty}\mathcal U\thinspace \frac1J\sum_{j<J}
                 |\ell_j-(1-e^{-2hM_{\ast}})| &=0,\\
 \lim_{J\to\infty}\mathcal U\thinspace \frac1J\sum_{j<J}
                |-\log(1-\ell_j)-2h M_{\ast}| &=0 .
 \end{split}                                                     \tag{3}
$$

If the positive edge has a power lower bound on its nearby spectral weight, the **sum** in (1) is only $O((1+\log J)^3)$. For example, an atom of the invariant mass measure at the lowest mass suffices, and so does a power onset of continuous weight. At a zero edge (3) holds without any assumption beyond the original directional estimates.

This is a statement about the original physical predictions. It does not assert that the squared norms at fixed depths equal the reflected norms, that $M_{\ast}>0$, or that a link resolvent supplies this loss.

## 2. Separate translation from conditioning

Let $L=R/2$. Let $\mathcal E_j$ be the exterior of the open arc $(0,L+2jh)$ with the spatial endpoints retained, and let $P_j$ be its conditional projection. These projections are decreasing with $j$. For any fixed nonnegative integer $s$ put

$$
        H_s=\mathbb E[\tau_{sh}D_\star\mid\mathcal E_0],\qquad
        v_s=e_0^{-1/2}q^{-s/2}H_s .
$$

For large enough periods each shifted source fits. The original prediction translated forward through $jh$ equals $P_j H_j$. In particular

$$
               \frac{A_j}{e_0 q^j}=\langle v_j,P_j v_j\rangle .
                                                                    \tag{4}
$$

The equality uses the tower property. No comparison of conditional kernels belonging to different lattice spacings is made.

By [antipodal reflection](transfer.md#the-finite-operator) and convergence of the separated readings,

$$
        \langle v_s,v_t\rangle\longrightarrow
        \int e^{-(s+t)h(E-M_{\ast})}\thinspace \frac{d\pi_h(E)}{e_0} .
$$

This holds for odd $s+t$ too, since the reflected grid separation then differs by a single $h$. On any finite list we can therefore work with

$$
            f_s(E)=e^{-s h(E-M_{\ast})},\qquad
            \mathscr H=L^2(d\pi_h/e_0).
$$

More precisely, along any ordered limiting extraction of that list the matrices with entries $\langle v_s,P_j v_t\rangle$ have a further simultaneous limit, bounded between zero and the limiting Gram matrix and decreasing in $j$. The bounds pass to the quotient by its kernel. Thus these matrices are represented on the span of the $f_s$ by positive contractions $B_j$ with $B_{j+1}\le B_j$. Extend by zero on the orthogonal complement. We have

$$
                 a_j:=\lim A_j/(e_0 q^j)=\langle f_j,B_j f_j\rangle .
$$

One can choose a mesh subsequence for each period first and then a period subsequence. The construction is needed only for a finite block and can include all indices through $2J+2$. We never assert strong convergence of the projections or that $B_j$ itself is a projection.

For $J\le j\le2J$ there is a uniform lower bound

$$
                         e^{-C_1 D_J}\le a_j\le1 .                 \tag{5}
$$

For even $j=2n$, [directional (3)](directional.md#exact-rate-in-both-ordered-limits) yields

$$
            \sqrt{a_{2n}}\ge
             \frac{(\sqrt{e_0}\thinspace b_n-2\eta_l\sqrt{b_{2n}})_+}{2C_l}.
$$

Choose a matching level with $s_l=\log(1/a_l^{\rm mesh})$ just above a sufficiently large multiple of $D_J$. The [scheduled estimates](matching-cost.md#what-the-actual-construction-costs) give $2\eta_l\le\sqrt{e_0}\thinspace b_{2J+2}/2$ and $\log(2C_l)=O(D_J)$. This uses the bounded successive ratios of $s_l$ and the exponentially decreasing matching error. Use $b_n\ge b_{2J+2}$ and $b_{2n}\le1$. For odd $j$, nesting gives $a_j\ge q a_{j+1}$. The upper bound follows from (4). The level used for this comparison stays fixed through the two physical limits for each $J$.

## 3. A finite polynomial with a decreasing matrix

Write $y=h(E-M_{\ast})\ge0$, $x_j=j/J-3/2$. For $|x|\le1/2$ use the Taylor polynomial

$$
        p(x)=\sum_{l=0}^m w_l x^l,\qquad
        w_l(E)= e^{-3Jy/2}\frac{(-Jy)^l}{l!}.
$$

Each $\|w_l\|\le1$ since $e^{-Jy}(Jy)^l/l!\le1$. The error in $f_j=p(x_j)+\text{error}$ has norm at most $2^{-m}$. Put $d=m+1$, let $V:\mathbb C^d\to\mathscr H$ have columns $w_l$, and put $r(x)=(1,x,\ldots,x^m)^\mathsf T$. For $\epsilon=2^{-m}$ form

$$
         M_j=V^{\ast} B_j V+\epsilon I,\qquad
         p_j(x)=r(x)^{\ast} M_j r(x).
$$

Then $\epsilon I\le M_{j+1}\le M_j\le(d+1)I$, and the $p_j$ are positive real polynomials of degree at most $2m$ on the real axis. On the interval in use,

$$
          \epsilon\le p_j(x)\le 2(d+1),\qquad
                       |p_j(x_j)-a_j|\le 6\epsilon .
$$

The second bound uses contractivity of $B_j$ and $\|r(x)\|^2\le4/3$. By (5) take $m=O(D_J)$ large enough to have $|\log p_j(x_j)-\log a_j|\le J^{-2}$ throughout the block. The price of this relative precision is logarithmic in the inverse spectral weight.

The issue is that the matrix in the polynomial changes at every step. For each consecutive pair set

$$
          g_j(x)=\log p_j(x)-\log p_{j+1}(x),\qquad
          c_j=\log\det M_j-\log\det M_{j+1}.
$$

We have $0\le g_j\le c_j$. Indeed all eigenvalues of $M_{j+1}^{-1/2}M_jM_{j+1}^{-1/2}$ are at least one, so their product bounds every Rayleigh quotient. Hence

$$
                        \sum_{j=J}^{2J-1} c_j
                                   \le d\log((d+1)/\epsilon).
$$

Write $\operatorname{Var}_ {x}$ for total variation on $[-1/2,1/2]$. Between the zeros of $p_j'p_{j+1}-p_j p_{j+1}'$ the function $g_j$ is monotone. If the numerator is identically zero the variation is zero. Counting the other zeros gives

$$
      \operatorname{Var}_{x}g_j\le(4m+1)c_j,\qquad
      \operatorname{Var}_{x}\log p_J
                  \le(2m+1)\log(2(d+1)/\epsilon).
$$

In the second estimate use the derivative of the first polynomial alone.

Now write $\log p_j=\log p_J-\sum_{i=J}^{j-1}g_i$. Over the consecutive intervals $[x_j,x_{j+1}]$, the sum of absolute changes with the current matrix fixed is at most the initial variation plus the sum of the variations of the $g_i$. Changing the matrix at $x_{j+1}$ costs at most $c_j$. Consequently

$$
 \sum_{j=J}^{2J-1}|\log p_{j+1}(x_{j+1})-\log p_j(x_j)|
       \le \operatorname{Var}_x\log p_J
                  +\sum_{j=J}^{2J-1}(\operatorname{Var}_x g_j+c_j)
       \le C D_J^3 .
$$

Return to the $a_j$ with total error at most $2/J$. This proves (1) for every ordered limiting extraction. The absolute variation is essential. The signed sum would only repeat the known exponential rate.

## 4. The mass assumption and what it buys

Under (2), (1) is $o(J)$ on every such block. Add dyadic blocks and bound a partial block by the complete block of nonnegative costs. Divide by the total number of depths. This proves the second line of (3). For $0<x,q\le1$ one has $|x-q|\le|\log x-\log q|$. This proves the first line. If $M_{\ast}=0$ the terms of the second line are already nonnegative without the absolute value. Their average tends to zero by [directional (4)](directional.md#exact-rate-in-both-ordered-limits) and telescoping, so no regularity of the zero edge is needed.

For $M_{\ast}>0$ suppose $\pi_h([M_{\ast},M_{\ast}+r])\ge c r^p$ for all sufficiently small $r>0$. Use $r=1/(hJ)$ to get $b_J\ge c'J^{-p}$. This covers an atom of the invariant mass measure $d\bar\sigma(s)$ at $M_{\ast}^2$. Indeed for $|\mathbf p|\le c_0\sqrt r$ the energy excess on that shell is at most $r$. In [the stress measure](infrared.md#what-follows-from-the-stress-identities) the radial integral of $|\mathbf p|^4\thinspace d^3\mathbf p$ then contributes a multiple of $r^{7/2}$, and the tilt, difference and $1/(2E)$ are bounded below. More generally a power lower bound on $\bar\sigma([M_{\ast}^2,M_{\ast}^2+r])$ gives a power lower bound on the energy measure by the same restriction with smaller constants. The phase average is the measure in these statements. A property proved in just one character of zero weight need not supply such a bound.

The weaker (2) also follows if

$$
       -\log\big(\pi_h([M_{\ast},M_{\ast}+r])/e_0\big)=o(r^{-1/2}) .
$$

In fact take $r=\delta J^{-2/3}$ in fixed units. The logarithmic cost is at most $2h\delta J^{1/3}+o_\delta(J^{1/3})$ and then $\delta\downarrow0$. Local finiteness and knowledge of the support alone do not ensure this. An invariant mass density proportional near a positive edge to $\exp[-1/(s-M_{\ast}^2)]$ has the same support edge and can give $\log(1/b_J)$ of order $\sqrt J$. For instance restrict this density to $0<s-M_{\ast}^2<1$. The exponent from the tilt and density is bounded below by $c J (s-M_{\ast}^2)+1/(s-M_{\ast}^2)$ at small momenta, and the opposite bound follows by taking $s-M_{\ast}^2$ of order $J^{-1/2}$ and $|\mathbf p|\le J^{-1/2}$. The extra powers of $J$ change only logarithms. This is a shell example, with no assertion of a Wilson realization.

When (2) holds the arithmetic losses are therefore determined in mean absolute error by the **physical** edge. In particular a positive average here would give a common gap by [PionGap's charge comparison](charge.md). The same statement about the sufficient link losses is neither used nor implied.
