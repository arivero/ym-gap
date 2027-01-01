# Testing for vanishing response at the proposed clock

**Working argument · Astra 6.3 · independent external review needed**

**Extension.** The [optimized transverse correction](https://github.com/arivero/ym-gap/blob/c449cd97ba747698896aa2d083cde789a889be26/notes/optimized-clock.md) improves the range $0\le\nu<17/44$ of §§5–6 to $0\le\nu<13/22$ with the same argument and the extra stencil choices there. The simpler zero-transverse choice below suffices at the requested clock.

This argument concerns the [specific sufficient test](directional.md), not the Yang–Mills spectral gap itself. It gives a candidate **negative** answer to the positive-average question on a class of strengthened November schedules. The issue is the speed of the auxiliary link dynamics under refinement. The physical transfer can have a strictly positive energy edge even when a particular auxiliary clock detects zero.

We use the unmodified fundamental $SU(3)$ Wilson measure, the same time difference of the total local stress, and the prescribed order of the two physical limits. At cutoff $a=a_n$ write $H$ for the rate-one exact link generator and $A$ for the diffusion with metric $-\operatorname{tr}(XY)$. The conclusion of the argument is

$$
 \boxed{\quad
   \mathcal U\left\langle \widehat G_j,\frac{H}{H+c a^2}\widehat G_j\right\rangle
   =\mathcal U\left\langle \widehat G_j,
                     \frac{A}{A+c\beta a^2}\widehat G_j\right\rangle=0
                   \quad (c>0,\ j\text{ fixed}).\quad}             \tag{1}
$$

This would imply $\rho_H=\rho_D=0$. It would **not** imply that $A_{j+1}^{\rm obs}/A_j^{\rm obs}$ tends to one. The inequality relating the physical and auxiliary losses has only one direction.

## Hypotheses and scope

The proof uses the real local expansions, ordered estimates and fixed-order formal comparison of the [pinned November construction](../reference/README.md#inputs-from-the-november-yangmills-release). We need its detailed support and component estimates. The Wightman axioms or the asymptotic formula for the bare coupling alone are insufficient. Here is the schedule qualification.

1. Take the [two-support margins and common local choices](finite-period.md#2-scope-of-the-blocking-argument) so that time shifts of bounded preparations are controlled uniformly in cutoff at each fixed period.
2. Use the cover, derivative and slow-growth reserves of [the auxiliary measuring kernel](https://github.com/arivero/ym-gap/blob/c449cd97ba747698896aa2d083cde789a889be26/notes/auxiliary-kernel.md), including the real unmarked comparison through fixed order $p\ge10$ and the estimates with two or four tangent slots in [the two-jet calculation](https://github.com/arivero/ym-gap/blob/c449cd97ba747698896aa2d083cde789a889be26/notes/two-jet-transfer.md). The auxiliary step only constructs approximations to the original fine predictor. It changes no physical observable. Use the same choices at the two neighboring index transitions.
3. At each smoothing index $J$, collect the leading constants of [the stationary-wave bounds](https://github.com/arivero/ym-gap/blob/c449cd97ba747698896aa2d083cde789a889be26/notes/two-jet-transfer.md#3-checking-sizes-without-a-block-volume-loss), [the lattice shell](https://github.com/arivero/ym-gap/blob/c449cd97ba747698896aa2d083cde789a889be26/notes/lattice-shell.md) and the finite-dimensional inequalities below before choosing $L=L(J)$. We require $L$ sufficiently large for the absorptions below, including that the resulting fixed constant multiplying $\sqrt{1+\log L}$ be $o(\log L)$ as $J\to\infty$. Next choose the local inverse approximations of [the skew construction](https://github.com/arivero/ym-gap/blob/c449cd97ba747698896aa2d083cde789a889be26/notes/transverse-change.md#finite-local-implementation) at this fixed stage to meet the bounded error allowances. Finally delay the stage so all remaining fixed costs, including true path moments at the chosen orders, are bounded by a fixed polynomial in $1+\log\log\widehat\beta_i$ in the rough Taylor estimates, and the larger real-remainder allowances hold.

These are extra finite stage demands in the order of §§16.1 and 52. They can involve very large lengths and very late entry. They are imposed when fixing a history, before taking any limit. The calculation does not purport to apply retrospectively to every schedule satisfying only Definition 4.1. The extra arguments here, in particular the relative estimate on signed terms and the tensor propagation for the modified measurement, are not statements attributed to the November authors.

## How to read the proof

The following steps identify the roles of the separate estimates.

* [Exterior observation](exterior-observation.md) and [iterated seams](iterated-seams.md) explain why it is enough to keep fine predictors in a joint norm. In this application use the direct iteration (1) with the auxiliary kernels, keeping the matching level $k$ fixed. The [repair of the signed corrections](patch-repair.md) is needed for repeating the exchange on actual intermediate marginals.
* [The upper tail criterion](https://github.com/arivero/ym-gap/blob/c449cd97ba747698896aa2d083cde789a889be26/notes/tail-clock.md) sets the stop and bounds the energy of the resulting approximants by two response moments. It includes the effect of changes in the hard choices. Small probabilities on single scales would be inadequate. The [one-marker estimate](flag-chains.md) charges a prescribed set of scales.
* [The auxiliary kernel](https://github.com/arivero/ym-gap/blob/c449cd97ba747698896aa2d083cde789a889be26/notes/auxiliary-kernel.md) uses a weighted divergence in the measuring map. It keeps the unmarked conditional calculation through the required formal order, with the errors on real fields controlled separately. [The skew change](https://github.com/arivero/ym-gap/blob/c449cd97ba747698896aa2d083cde789a889be26/notes/transverse-change.md) gives the specific second derivative on the integrated-out directions without changing the classical stationary derivative.
* [The lattice calculation](https://github.com/arivero/ym-gap/blob/c449cd97ba747698896aa2d083cde789a889be26/notes/lattice-shell.md) evaluates the log coefficient of the scalar covariance. It includes the mixed longitudinal block, the cubic cross term, the gauge and frame conversions, and the aliases of all coarse momenta. Its answer for the chosen map is $(27/44)b_0$, where $b_0=33/(4\pi^2)$. The smaller formal optimum in [the simplified Gaussian model](https://github.com/arivero/ym-gap/blob/c449cd97ba747698896aa2d083cde789a889be26/notes/log-clock.md) is unnecessary.
* [The two-jet transfer](https://github.com/arivero/ym-gap/blob/c449cd97ba747698896aa2d083cde789a889be26/notes/two-jet-transfer.md) separates the first two nonconstant field terms, transports the other remainders in the actual density, and bounds the trace with the same coefficient plus a smaller error. We now sum its inequalities and check that all endpoint prices fit the moment requirements.

## 1. The second moment

Use the notation of [(1)–(7) of the marked calculation](https://github.com/arivero/ym-gap/blob/c449cd97ba747698896aa2d083cde789a889be26/notes/two-jet-transfer.md). In particular $C,C_{\ast},F_{\ast},G_{\ast}$ are sizes of the constant and field terms and $U,V$ the two remainder sizes. For this section put $T=\mathfrak t c$ on the two slots, the trace after summing each position index within its orientation. Use nonnegative covariance inputs as specified there. Thus $T\ge0$. At stage $J$ take a positive weighted sum

$$
              W=C+\delta_J C_{\ast}+\delta_J^2 F_{\ast}+\delta_J^3 G_{\ast} ,
                   \qquad 0<\delta_J<1 .
$$

Choose $\delta_J$ small enough before $L$ to absorb the strictly triangular leading constants in (4) and (7). For a transition to $J-1$, choose the weights in the output $W'$ with the larger pre-block constants for **both** possible incoming indices. More explicitly first choose the coefficient of $C_{\ast}'$ small compared to the inverse of the two constants feeding it from $C$. Choose the coefficient of $F_{\ast}'$ small compared to the two incoming weights of $C_{\ast}$ divided by the two constants feeding it. Choose the coefficient of $G_{\ast}'$ the same way using the incoming weights of $C_{\ast},F_{\ast}$. The weights can be chosen in these three passes, independently at each index, with bounded lookahead. Use this general positive weighted sum if neighboring indices require it. Let $D_J$ denote pre-block constants that may include the finitely many weights and their reciprocals.

Write $\ell_i=\log L_i$, $z_i=1+\log\log B_i$, $B_i=\widehat\beta_i$, $g=g_i$. Combining the estimates gives, with fixed $C_0$ and after the delays,

$$
 \begin{split}
 T'&\le(1+\tfrac{27}{44} b_0 g^2\ell_i)T+
      (D_J g^2\sqrt{1+\ell_i}+g^{3-o(1)}) W+
                         C_0 U+g^{1-o(1)}V,\\
 W'&\le4T+\tfrac12 W+g^{-o(1)} U+g^{1-o(1)}V,\\
 U'&\le\tfrac14 U+g^{1-o(1)}V+g^{3-o(1)}W,\\
 V'&\le\tfrac14 V+g^{1-o(1)}U+g^{2-o(1)}W .
 \end{split}                                                     \tag{2}
$$

In the second line the diagonal contractions containing $1/L_i$ absorb the ratios of the fixed weights. When applying the position weight of $C_{\ast}'$ to nonleading entries, even the largest position in the deterministic box costs only $g^{-o(1)}$. In particular the $g^2 z_i^{C_0}$ errors fit in the slack of the second line. In the first line the trace has no such position cost.

Take any fixed $\sigma_2$ with $27/44<\sigma_2<1$. Choose a small $\xi>0$ with $4\xi<(\sigma_2-27/44)b_0/2$. For a sufficiently large fixed $D_0$ use

$$
     N_i=T+\xi\frac{\ell_i}{B_i} W+D_0 U+B_i^{-1/4}V .
$$

Then on every sufficiently high step,

$$
            N_{i-1}\le\left(1+\sigma_2 b_0\ell_i/B_i\right) N_i .  \tag{3}
$$

To check the four coefficients, $\ell_{i-1}\le\ell_i$, $B_{i-1}/B_i\to1$ and $B_i g^2\to1$ uniformly. The $T$ coefficient is within budget by the choice of $\xi$. For $W$, choose $L$ so $D_J\sqrt{1+\ell_i}\ll\xi\ell_i$, then the first-line error plus the $1/2$ contribution and the two higher-order terms fit its weight. Take $D_0>4(C_0+1)$ for $U$. The remaining $g^{1-o(1)}$ terms fit inside the $B_i^{-1/4}$ weight of $V$ left by the last contraction. This checks also a change of smoothing index. The endpoint price does not use a reciprocal $\ell_i/B_i$. Indeed inside a consecutive interval $[l,r]$, the second line of (2) gives

$$
               W'\le\tfrac12 W+B_r^{o(1)}N_i .
$$

Thus the terminal $W$ costs at most a subpower of $B_r$ times the maximum comparison size from (3) and the starting $W$. Every fixed endpoint counting and position factor is likewise $B_r^{o(1)}$.

## 2. The fourth moment

On four slots use $T=C$ in the preceding construction. Flat propagation is nonexpanding in $C$ by the nonnegative column count, with no factor for the color dimension. Use [two-jet (3)](https://github.com/arivero/ym-gap/blob/c449cd97ba747698896aa2d083cde789a889be26/notes/two-jet-transfer.md#2-passing-a-real-insertion-and-identifying-its-first-two-grades) for the aggregate correction instead of the sharp trace. The new first inequality has the form

$$
          C'\le C+\frac{D z_i^D}{B_i} W+C_0 U+g^{1-o(1)}V
$$

for some fixed $D$. Here incorporate any fixed inverse weights by the stage delays. The other three lines of (2) hold with $T=C$ by the flat position count and the same triangular choices. Use

$$
                C+ D' z_i^{D+1} W/B_i+D_0 U+B_i^{-1/4}V.
$$

The same coefficient comparison, taking $D'$ large first, gives increase at most $1+D'' z_i^{D''}/B_i$ for a fixed $D''$. The same terminal bound for $W$ holds. The point of keeping the two Taylor terms in this calculation is that the rough constant uses only fixed-stage kernel moments. A factor $\varpi_i^C$ per unit of running could spoil the exceptional-step interpolation.

## 3. Products of intervals

For a fixed matrix product $J_I$ the sum norm on link arrays gives

$$
          \|J_I\|_{1\to1}^q
            \le C_q\thinspace (\#\text{output slots})^{q-1}
                           \sum_{b,e}\|(J_I)_{be}\|_{\rm HS}^q .
$$

For $q=2$ place an identity color tensor on the repeated input edge, and sum the diagonal color contraction at the chosen output edge. This gives the squared Hilbert–Schmidt norm. For $q=4$ take two copies of that pairing. In both cases each endpoint contraction produces a **nonnegative scalar** on the remaining field, and discards the complementary channel. These assertions are for the actual integrand or its conditional expectation, even though its representation includes signed entries.

Carry this scalar insertion through the gaps between consecutive intervals by the nonincreasing weight-zero estimate of [flag chains](flag-chains.md#the-scalar-insertion-and-its-two-bounds). At the next interval tensor it with the appropriate identity pairing. One can start the interval with the entire nonconstant scalar part as a regular and forced remainder. In particular at the preceding endpoint the regular polynomial terms have supported norms bounded by $B_r^{o(1)}W$ and vanish at identity. The endpoint sum, reanchoring and conversion factors are all bounded by $B_r^{o(1)}$ for an interval with top $r$. The same construction handles adjacent intervals. Only **one** marker is present, and no independence of different intervals is used. Below the moving stop continue with ordinary steps to one sufficiently fine **fixed** level and pay the terminal integral cost there once. The [trajectory comparison](https://github.com/arivero/ym-gap/blob/c449cd97ba747698896aa2d083cde789a889be26/notes/auxiliary-kernel.md#4-following-the-real-trajectory) holds also on this continuation.

As $B_i-B_{i-1}=b_0\ell_i$, the product of (3) over any selection of steps is at most $C B_n^{\sigma_2}$. The fourth-moment product is at most $\exp(C z_n^C\log B_n)$. This proves the two bounds [tail (3)](https://github.com/arivero/ym-gap/blob/c449cd97ba747698896aa2d083cde789a889be26/notes/tail-clock.md#2-two-moment-requirements) including the endpoint conventions. The expectations include the uniform block offsets. In the finite-difference estimate one may choose the approximating bounded observation separately for each offset history. The bound that starts the difference-quotient calculation uses only its supremum. All later absolute majorants apply to the unconditioned first history and can be averaged over offsets before Hölder. Equivalently include the independent discrete choices in the probability space of [tail (4)](https://github.com/arivero/ym-gap/blob/c449cd97ba747698896aa2d083cde789a889be26/notes/tail-clock.md#3-retaining-the-second-moment-power).

## 4. Returning to the original predictor

Write $F_n$ for the fine pullback of that bounded observation at the moving stop, averaging the offsets as well. Conditional contraction and (1) of [iterated seams](iterated-seams.md) give $\|F_n-G_{k,j}\|\to0$ at every fixed $R,j,k$ with the required room. Averaging cannot increase the quadratic form. The [tail estimate (5)](https://github.com/arivero/ym-gap/blob/c449cd97ba747698896aa2d083cde789a889be26/notes/tail-clock.md#3-retaining-the-second-moment-power) gives

$$
             \langle F_n,H F_n\rangle
                     \le C_{R,j,k} a_n^2 B_n^{\sigma_2-1+o(1)}
                       =o_{R,j,k}(a_n^2).
$$

Here $a_m^{-6}=B_n^{o(1)}$ for the prescribed moving stop, and $\sigma_2$ is fixed strictly below one. This is the scale-sensitive step. The trial is a function on the original fine measure, although its construction used extra observations and the modified auxiliary measurement.

For any $c>0$ the variational formula for $H/(H+c a^2)$ at $G_{k,j}$ now gives zero in the fixed-period mesh limit. Take the period upper limit at fixed $k$ and remove the matching error in [directional (2)](directional.md#the-nested-experiment). Division uses the fixed-depth lower bound (3) there. This yields (1) for $H$. For $A$ the lower direction of [the finite link comparison](rare-staples.md#4-which-resolvents-can-now-be-compared) suffices, with a constant depending on the ratio of the two shifts. The more delicate reverse direction is unnecessary for this implication. Positivity and subadditivity of the upper limits give zero for the average on each fixed finite list before its length grows.

The conclusion leaves the **actual** logarithmic boundary loss untouched. In particular the exact physical question remains whether $-\log\|G_J\|^2$ grows linearly with $J$ after the two physical limits. No negative answer to that question follows by optimizing over the link dynamics used here.

## 5. A rate before removing the label approximation

There is room to slow the test and still get zero. Set $B=B_n$, fix $0\le\nu<17/44$ and $c>0$, and put

$$
     \lambda=c a_n^2 B^{-\nu},\qquad \tau=\beta_{n,R}\lambda .
$$

The other notes pair the shifts by $\tau=\beta\lambda/3$. The constant $c$ absorbs the factor.

For each $0<d<(17/44-\nu)/6$ the argument gives, at fixed $R,j,k$,

$$
 \begin{split}
 \mathcal D(H,\lambda;G_{k,j})+\mathcal D(A,\tau;G_{k,j})
     &\le C_{R,j,k,c,d,\nu} B^{-d+o(1)},\\
 \mathcal D(K,t;f)&=\langle f,K(K+t)^{-1}f\rangle .
 \end{split}                                                     \tag{4}
$$

In fact choose $\sigma_2>27/44$ with $\sigma_2+\nu+6d<1$ and use the first stop $m$ with $B_m\ge b_0 d\log B$. Then $a_m=B^{-d+o(1)}$, since $\log L_m=o(B_m)$. The interpolation condition [tail (1)](https://github.com/arivero/ym-gap/blob/c449cd97ba747698896aa2d083cde789a889be26/notes/tail-clock.md#1-where-to-stop) still holds and $B_{m+1}=B^{o(1)}$. In the proof of [tail (5)](https://github.com/arivero/ym-gap/blob/c449cd97ba747698896aa2d083cde789a889be26/notes/tail-clock.md#3-retaining-the-second-moment-power) keep the factor $a_m^{-6}$ explicit.

For the bounded predictor use the localized version of [iterated seams (1)](iterated-seams.md), not an arbitrary observation on the whole coarse lattice. Both its squared error and the widths of its two bands cost at most $C_{R,j,k}S_m$ with $S_m=O(B_{m+1}^{40}a_m)$. The complete earlier stencils of any link in the bands extend them by at most $C S_m$, by the physical radius bound in [the modified step](https://github.com/arivero/ym-gap/blob/c449cd97ba747698896aa2d083cde789a889be26/notes/auxiliary-kernel.md#5-retaining-the-prediction-and-handling-the-flags). This holds for every offset sequence about the **original** physical seam locations. Only $O_R(S_m a_n^{-4})$ fine links can contribute to the sum of squared redraw differences. Consequently the matched variational bound for the draw generator is

$$
        C_{R,j,k,c}\left(S_m+
                  S_m a_m^{-6} B^{\sigma_2-1+\nu+o(1)}\right)
          \le C_{R,j,k,c,d,\nu} B^{-d+o(1)} .
$$

The first half of [rare staples (7)](rare-staples.md#4-which-resolvents-can-now-be-compared) is the same comparison at arbitrary $\lambda$ once the shift ratio is fixed. With $\tau=\beta\lambda$ it costs at most $\max(1+\lambda,6)$. This proves (4). In particular (1) holds at the new shifts. No power rate on the **literal** reading after the matching limit is inferred. Nor does an upper estimate at all $\nu<17/44$ identify the exact time scale for motion.

## 6. Consequence for PionGap's original test

For $K=H,A$ take $t=\lambda,\tau$ respectively as in §5 and write $S=\mathbf1_{(0,t)}(K)$. The argument implies the following stronger rejection of the proposed [one-label slow-band exclusion](../README.md#the-original-wilson-question) on the same strengthened histories.

$$
            \boxed{\quad
               \mathcal L\|S D_k\|^2
                 \ \ge\ (\sqrt{e_0}-2\eta_k)_+^2 .
            \quad}                                               \tag{5}
$$

Here $k$ is fixed, sufficiently large, and $\mathcal L$ uses the ordered lower limits. This is a lower bound for **every** $c>0$ with a common strictly positive right side for all large enough $k$.

Indeed set $f=G_{k,0}$. It is centered by translation invariance and $\langle f,D_k\rangle=\|f\|^2$. Both finite kernels have only constants in their null space. For diffusion use connectedness and the smooth positive density. For exact draws use the vanishing of every conditional variance and equivalence to product Haar. Thus

$$
       \|(1-S)f\|^2\le 2\mathcal D(K,t;f),\qquad
       \|f\|^2\le\|f\|\|S D_k\|+2C_k\|(1-S)f\|.
$$

Apply (4) at fixed period. Now use [directional (2)](directional.md#the-nested-experiment) and the limiting antipodal norm $\sqrt{e_0}$ for the lower bound. Equivalently $S f/\|S f\|$ is a unit slow witness whenever defined. This argument needs no commutation between the spectral and conditional projections. It does not bound the **entire** fast part of $D_k$ by that of $f$.

The same calculation works on each fixed nontrivial spatial band of [loss averages (6)](loss-averages.md#resolving-the-moving-mean-by-spatial-momentum). Replace $e_0$ by $e_0^B$ there and $D_k$ by $P_B D_k$. The spectral projection and conditioning each commute with $P_B$ and (4) only improves under the spatial projection. In particular failure need not be concentrated in a spatially constant mode. Shrinking bands require retaining the $k$-dependent right side.


For the **unaliased** annuli $I$ in [the momentum-window test](momentum-window.md), use a smooth radial multiplier $0\le \chi\le\mathbf1_I$ with compact support. Apply the proof of (5) to $\chi D_k$ and $\chi G_{k,0}$. These are Fourier multipliers of the fine spatial translation group. The reflected squared norm of $\chi G_0$ tends to

$$
     e_0^\chi=\int|\chi(\mathbf p)|^2
       e^{-2h E}(1-e^{-2hE})^2 |\mathbf p|^4
                    \frac{d^3\mathbf p}{2E}d\bar\sigma(s) .
$$

Use the periodized Schwartz kernels and the compact-then-tail argument of [the fixed annulus proof](momentum-window.md#fixed-annuli) directly at reflected separation, without averaging in time. Thus the lower bound for $\mathcal L\|S\Pi(I)D_k\|^2$ is $(\sqrt{e_0^\chi}-2\eta_k)_+^2$.

For $I_k=(\Lambda_k/2,\Lambda_k)$ take $\chi(\mathbf p/\Lambda_k)$ with a fixed nonzero interior bump in this same calculation at each $k$. The bounded-shell argument of [the shrinking annulus proof](momentum-window.md#shrinking-annuli) gives $e_0^\chi\ge c_0\Lambda_k^8$ in this notation. Indeed the radial power gives seven, and $(1-e^{-2hE})^2/E$ gives at least a constant times $\Lambda_k$ on a compact nonempty mass interval and the interior subannulus. Consequently

$$
              \mathcal L\|S\Pi(I_k)D_k\|^2\ge c_1\Lambda_k^8
                   \quad\text{if }\eta_k=o(\Lambda_k^4)             \tag{6}
$$

for large $k$. This rules out the power estimates used there to obtain a positive rate, including subpower shrinking. The restriction on the matching error matters. A vanishing absolute weight in a shrinking window would not by itself test the mass.
