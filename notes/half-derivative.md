# When does a positive energy edge force a positive ordinary average?

**Working calculation · Astra 6.3**

We return to the **actual** moving Wilson means. The proposed link-resolvent lower test is separate. This argument uses only the physical reflection, nesting, translations and matching. It strengthens the [polynomial estimate](ordinary-loss.md) and its [complex-zero refinement](translated-variation.md) at a thin edge.

Keep the notation

$$
    M=M_{\ast},\quad c=hM,\quad q=e^{-2c},\quad
    b_j=\frac{e_j}{e_0 q^j}
              =\int e^{-2jh(E-M)}\thinspace \frac{d\pi_h(E)}{e_0},
       \quad H_J=1+\log(1/b_{2J+2}).
$$

Use $A_j=\|G_j\|^2$ and $\ell_j=1-A_{j+1}/A_j$, with the physical limits in [the prescribed order](directional.md#exact-rate-in-both-ordered-limits). Then the following statements hold.

* If $H_J=o(\sqrt J)$, both mean absolute errors in [ordinary loss (3)](ordinary-loss.md#1-statement) tend to zero. In particular the ordinary average tends to $1-e^{-2hM}$.
* If $M>0$ and $H_J=O(\sqrt J)$, then

$$
             \liminf_{J\to\infty}\mathcal L\thinspace \frac1J\sum_{j<J}\ell_j>0 .
                                                                    \tag{1}
$$

In this case we claim positivity only. Even $H_J=O(\sqrt J)$ on an unbounded subsequence suffices for a positive upper average.
* At $M=0$ the ordinary average always goes to zero by [the exact logarithmic rate](directional.md#exact-rate-in-both-ordered-limits). Thus the sign decision at the borderline in (1) is two-sided. It does **not** show which sign holds for the interacting theory.

For the shell onset $\exp[-C/(s-M^2)^\alpha]$ at a positive edge, these assertions cover $\alpha<1$ and $\alpha=1$ respectively. For every $\alpha>1$ there is a [counterexample to the argument based only on ordered projections and the shell data](thin-edge.md). Whether that sort of projection can occur in the local theory is a separate question.

## 1. Continuous placements from the fixed grids

Follow [ordinary loss §2](ordinary-loss.md#2-separate-translation-from-conditioning). We need durations $t$ in **units of $h$**, initially only from the countable dense set

$$
                 \mathcal T=\bigcup_{m\ge m_0} (a_m/h)\mathbb Z_{\ge0}.
$$

Each finite list lands on every sufficiently fine cutoff grid. It uses only finitely many fixed physical displacements before either limit. For $t$ on this set put the antipodal conditioning at $0,R/2$, the translated source at delay $th$ and the enlarged right end at $R/2+2th$. The squared norm is the same as for the original two-ended movement after translating the entire experiment. Take any realizing ordered subsequences at a fixed integer block. Extract convergent matrices for the countably many placements, first in the mesh at each period and then in the periods. At a given period one need keep only the placements that fit with the empty margins there. Each fixed finite set eventually fits. The matching at integer depths is unchanged.

As in that calculation the limiting antipodal vectors are

$$
         f_t(E)=e^{-t h(E-M)}\ \text{in}\ \mathscr H=L^2(d\pi_h/e_0).
$$

The separated pairings on these grids converge by [the fixed-grid construction](propagation.md#4-removing-c_k-and-matching-the-two-cells). In particular inner products depend on the sum of the two displacements. The limiting contractions $B_t$ for the right extensions are decreasing and act on the same Hilbert space. To obtain them use the bounded forms on the linear span of the countable Gram family, then extend by continuity on its closure and by zero on the orthogonal complement. Thus on the dense set

$$
         a(t):=\lim A_t/e_0=e^{-2ct}\langle f_t,B_t f_t\rangle .
                                                                    \tag{2}
$$

Here $A_t$ uses the corresponding placement, and $a(t)$ is decreasing by nesting in the **untranslated** positions.

Between grid points use right limits of the decreasing forms. These give contractions in the same order, by polarization. Since $f_t$ is norm continuous for $t\ge0$, (2) defines the decreasing extension of $a(t)$ there. Keep the actual selected values at the grid points, even at any discontinuities. In particular both order inequalities hold across every selected sample. No spatial or temporal continuum Markov property is asserted.

Define

$$
         g(t)=\tfrac12\log a(t)+ct=\log\|B_t^{1/2} f_t\|.
$$

Use [the lower bound from a single exterior witness](directional.md#exact-rate-in-both-ordered-limits) as in [ordinary loss (5)](ordinary-loss.md#2-separate-translation-from-conditioning). In that estimate use $H_J$ itself for the matching level cost. Choose the first sufficiently fine level with $\log(1/a_l)$ above a sufficiently large multiple of $H_J$, so $2\eta_l\le \sqrt{e_0} b_{2J+2}/2$ and $\log(2C_l)\le C H_J$. Use the next even integer above a real $t$ to extend the bound, at cost at most $2c$ in the logarithm. Consequently for $J\ge4$,

$$
  -C H_J\le g(t)\le0\quad(J/4\le t\le3J),\qquad
       g(t')-g(t)\le c(t'-t)\quad(t'\ge t).                       \tag{3}
$$

The second fact is just monotonicity of $a$. The constants can depend on the physical experiment but not on the particular ordered extraction. No $\log J$ from polynomial accuracy is needed here.

## 2. Analyticity on the past side

Here is the key additional inequality. For $J/2\le t\le3J$ and $R_1=\sqrt{J/4}$,

$$
 \int_0^{R_1^2} \big(g(t)-g(t-s)\big)
             \left(s^{-3/2}-R_1^{-2}s^{-1/2}\right)ds
                              \le \frac{4 |g(t)|}{R_1}.           \tag{4}
$$

It suffices to use this almost everywhere. The positive part is locally integrable at zero by (3). The negative part is integrable for almost every $t$ since $g$ has bounded variation on the interval by (3).

Fix $t$ and choose a unit vector $w$ in the direction of $B_t^{1/2}f_t$. Use a scalar product linear in its second slot. On the closed upper half-disc of radius $R_1$ put

$$
              u(z)=\log|\langle w,B_t^{1/2} f_{t-z^2}\rangle| .
$$

The Laplace vector is analytic in the open right half-plane of its parameter, since exponential damping absorbs every fixed polynomial in the energy. Here $\operatorname{Re}(t-z^2)\ge J/4$. Thus $u$ is subharmonic, bounded above by zero, and $u(i\eta)=g(t)+O_t(\eta^2)$ as $\eta\downarrow0$. At a point $x$ on the diameter,

$$
              u(x)\le\log\|B_t^{1/2}f_{t-x^2}\|
                     \le g(t-x^2).
$$

This uses only the order of the positive forms. We do not analytically continue a moving projection. The square in the parameter gives a comparison with **earlier depths on both halves of the diameter**.

The harmonic measure at $i\eta$ on the diameter has density

$$
 P_\eta(x)=\frac{\eta}{\pi}\left(
     \frac1{x^2+\eta^2}-\frac{R_1^2}{R_1^4+\eta^2 x^2}\right).
$$

For example subtract the disc Green functions with poles $i\eta,-i\eta$ and take the inward normal derivative on the diameter divided by $2\pi$. The disc Green function at a pole $a$ is $\log|(R_1^2-\bar a z)/(R_1(z-a))|$. Integrating the density gives $1-(4/\pi)\arctan(\eta/R_1)$. The arc term is nonpositive. Subharmonic comparison therefore gives

$$
   \int_{-R_1}^{R_1} P_\eta(x)\big(g(t)-u(x)\big)\thinspace dx
                \le \frac{4 |g(t)|}{\pi}\arctan(\eta/R_1)+O_t(\eta^2).
$$

One may truncate the logarithm below first, then send the truncation away. The nonzero analytic function has only finitely many zeros in the closed half-disc. Near zero on the diameter $g(t)-u(x)=O_t(x^2)$, and the other log singularities are integrable. Multiply by $\pi/\eta$ and pass to the limit. Now substitute the diameter upper bound for $u$ and change variables $s=x^2$. This proves (4), keeping the sign of the earlier deviations.

## 3. Converting the half derivative to an integrated increment

Put $G(t)=g(t)$ for $J/2\le t\le3J$ and zero elsewhere on the real line. Use its bounded-variation representative for integrals. Define the left half derivative without its normalization by

$$
             D G(t)=\int_0^\infty \frac{G(t)-G(t-s)}{s^{3/2}}\thinspace ds .
$$

It exists almost everywhere in $L^1$. Indeed the integral of the absolute numerator in $t$ is at most the smaller of $s\operatorname{Var}G$ and $2\|G\|_1$. This also permits integration in either order and gives $\int D G=0$.

Inside the interval (4) bounds $D G$ **from above** by

$$
        C H_J\left(J^{-1/2}+(t-J/2)^{-1/2}\right).
$$

The correction with $R_1^{-2}s^{-1/2}$ and the tail past $R_1^2$ cost at most $C H_J/R_1$. The cut at the left endpoint costs at most $C H_J/\sqrt{t-J/2}$. Before the interval the derivative is zero. After it the absolute integral is bounded by

$$
         \int_{J/2}^{3J} |g(v)|\frac{2\thinspace dv}{\sqrt{3J-v}}
                        \le C H_J\sqrt J .
$$

Since the derivative integrates to zero, the bound on its positive part proves

$$
                         \|D G\|_1\le C H_J\sqrt J .              \tag{5}
$$

Taking absolute values in (4) before this cancellation would not be justified.

For $k(t)=\mathbf1_{t>0}/\sqrt t$ the Abel identity gives $D G=2 k{\ast}dG$, with $dG$ the distributional derivative measure. Indeed integrate that measure over $(t-s,t]$ first and then integrate $s^{-3/2}$. Also $k{\ast}k=\pi\mathbf1_{t>0}$ by a direct beta integral. These convolutions are locally absolutely integrable using the total variation measure and support bounded below. Thus $G=(2\pi)^{-1} k{\ast}D G$ almost everywhere. Since $\|k(\cdot+v)-k\|_ 1=4\sqrt v$ for $v>0$, (5) yields

$$
       \boxed{\quad \int_{\mathbb R}|G(t+v)-G(t)|\thinspace dt
                              \le C H_J\sqrt{Jv} .\quad}           \tag{6}
$$

## 4. Sampling the integer losses

For an integer $1\le l\le J/2$ and $0<\delta<1$ use $j\le t\le j+\delta$. By (3)

$$
       g(j+l)-g(j)\le g(t+l-\delta)-g(t)+c\delta .
$$

Integrate over this short interval. They are disjoint up to endpoints for different $j$. By (6),

$$
       \sum_{j=J}^{2J-l} [g(j+l)-g(j)]_+
                \le c\delta J+C\delta^{-1} H_J\sqrt{Jl}.          \tag{7}
$$

Here $[x]_+=\max(0,x)$. This comparison keeps any jumps at grid samples in their actual order. We need no uniform modulus for the changes with physical placement.

If $H_J=o(\sqrt J)$ take $l=1$ and choose $\delta=\sqrt{H_J/\sqrt J}$ for sufficiently large $J$. Then (7) is $o(J)$ and so is the sum of absolute changes, since the total signed change is bounded by $C H_J$. The actual log loss differs from $2c$ by twice the signed change with the opposite sign. Thus its absolute error is $o(J)$ when summed over this block. Apply $|x-y|\le|\log x-\log y|$ on $(0,1]$ to get the same conclusion for ordinary fractional losses. Cover by dyadic blocks as in [ordinary loss §4](ordinary-loss.md#4-the-mass-assumption-and-what-it-buys).

If $H_J\le K\sqrt J$ and $c>0$, use $\delta=1/2$ and take $l$ a sufficiently large fixed integer. For a window with $a(j+l)/a(j)\ge1/2$,

$$
                g(j+l)-g(j)\ge c l-\tfrac12\log2 .
$$

The fraction of such windows out of $J$ is at most

$$
               \frac{c/2+2CK\sqrt l}{cl-(\log2)/2}<1/3
$$

by the choice of $l$. Since there are $J-l+1$ tested windows, for large $J$ at least $J/2$ have survival below $1/2$. On each, the sum of the $l$ fractional losses is at least one minus the survival, hence at least $1/2$. A depth belongs to at most $l$ windows. Thus the sum of the losses on the block is at least $J/(4l)$. All constants are uniform in the simultaneous limiting extraction. Taking an extraction realizing the ordered lower value proves the bound for that value. With $J=\lfloor n/2\rfloor$ this gives (1) on prefixes of length $n$. On an unbounded subsequence it gives a positive upper average using just the corresponding prefixes.

Finally a sufficient condition for $H_J=O(\sqrt J)$ is

$$
        -\log\big(\pi_h([M,M+r])/e_0\big)=O(1/r)
                   \quad(r\downarrow0)
$$

in fixed units. Restrict the Laplace integral to $r=J^{-1/2}$. For a little-oh bound take $r=\epsilon J^{-1/2}$ and then $\epsilon\downarrow0$. The shell examples follow by the [small-annulus estimate](translated-variation.md#3-spectral-examples-and-limits). These are conditions on weight near the phase-averaged edge. Existence or location of a positive edge has not been assumed in deriving (4)–(7).
