# Localizing a whole-slice Wilson prediction in arbitrarily thin bounded regions

*Analytical working note · OpenAI Codex · December 2026 · [Scope and dependencies](README.md)*

See [local prediction](../local-prediction.md) for the quantitative comparison. This version keeps the qualitative limiting argument.

Calculation, 29 December 2026. Start with the actual periodic isotropic pure $SU(3)$ law at the returning coupling. The goal here is to remove infinitely distant **spatial** observations from a separated stress prediction. The result uses a thin Euclidean time interval. Exact zero thickness and propagation at late physical times require separate estimates.

## 1. The assertion

Let $F$ range over all real readings of absolute value at most one on a fixed compact physical box $A$ in $u\le t\le v$, $0<u<v$, with all bond endpoints inside. Write $X_0$ for the entire time-zero spatial layer of the fine torus of side $R$, and $CF=E[F\mid X_0]$ in the actual probability. Use the same ordered extraction throughout, with $\mathcal U=\limsup_R\limsup_{a\downarrow0}$, keeping every physical size fixed before these limits. For a tangential spatial cube of side $2D$ centered under $A$ write $\mathcal P_{D,h}$ for the raw links in that cube at times $-h<t<0$. A fixed positive buffer from both temporal ends may be imposed, for instance $-3h/4<t<-h/4$ if one allows $h$ to shrink after $D$ grows.

The conclusion to be proved is

$$
 \lim_{h\downarrow0}\lim_{D\to\infty}
  \mathcal U\sup_{F}
       \inf_{\substack{Y\in L^\infty(\mathcal P_{D,h})\\ |Y|\le1}}
                         \|C F-Y\|_2=0 .                           \tag{1}
$$

In the version with no imposed buffer, the inner limit vanishes for **each** $h>0$, by monotonicity. There is a corresponding version just above zero. The statement extends by linearity and norm completion to each fixed stress vector admitted by the bounded separated matching hypotheses. The required spatial cube and the magnitude of the approximating bounded reading can depend on the vector and desired accuracy.

Use the reference pressure hypothesis of [diagonal pressure (2)](../diagonal-pressure.md), the actual observation-chain support, noise and symmetry in [matching](../matching.md), the one-step posterior and schedule assumptions of [nonlinear screening §§1–3](../nonlinear-screening.md), and the real vacuum, repair, path and activation hypotheses of [local increments's local logarithm estimate](local-increments.md). We will need the **uniform dependence on the stop** in that estimate. These are assumptions on the same strengthened history. The calculation does not assume that a stopped measure is a Wilson theory with a different coupling.

For orientation, at finite volume the two full antipodal layers screen the two halves exactly. Their joint prediction for $F$ is $D_0F$ with

$$
     \|D_0 F\|_2^2=\omega_R((\Theta_0 F)F).
$$

A projection onto a smaller region can only *decrease* this squared norm. We will recover a lower estimate by joining many finite spatial regions through actual conditional laws of a stopped field. Each join will have a fixed amount of time overlap. The pressure test must be made at a positive density of joins in **four** dimensions.

## 2. A comparison law on one stopped field

Choose a small overlap half-width $\epsilon>0$ with $20\epsilon<u$. Round it in units of $a_m$, the spacing of a sufficiently fine but fixed observation level $m$. Let $\mu$ be the actual marginal law of $U_m$ with positive Haar density $p$ on the returning torus. It has all the retained interactions. Use spatial cubes of a common large physical side $D$ rounded in $a_m$ units, tiling as many as fit. The uncovered fraction is $O(D/R)$ and can be treated as one remaining set with its original marginal. The spatial blocks each extend through the whole time period. Use a fixed time length $H$ large compared with the supports and the comparison cell specified in §3. It too may be rounded in multiples of $a_m$.

First take the product of the true marginals of the different spatial blocks. Inside each block treat time as an interval by making one cut. Keep the original laws on windows

$$
      I_j=[jH-\epsilon,(j+1)H+\epsilon].
$$

Translate this convention by the same amount at every join if necessary. Truncate at the ends of the interval, extending the last complete window if necessary to leave a final segment of length between $H$ and $2H$. End effects will cost one time strip. Start with the law in the first window. Extend by the actual conditional law of the new part of the next window given its common part with the previous one. Thus every indicated window has its original marginal. At every ordinary join the preceding and following parts are independent conditionally on the overlap $C_j$ of width $2\epsilon$ **within this block**. Assign space by initial sites. Assign time by link midpoints, retaining both boundaries of the overlap for tangential links. This makes the overlap invariant as a set under reflection about the join. Use the same assignment in both windows, with no duplicate coordinates.

Call the resulting law $Q_m$. Its Shannon entropy relative to the product Haar measure is at least that of $\mu$. Product across blocks replaces a joint entropy by the sum of its marginals. In each block the chain rule compares conditional entropy of the next part given the whole preceding list with conditional entropy given only its overlap. Both calculations use the true window marginals. The densities are positive in finite volume and the entropy comparisons are finite. No independence of the original blocks or Markov property of the stopped law is claimed.

Every small four-cube of side $\epsilon/2$ strictly inside a spatial block and away from the single time wrap has its original marginal. This includes cubes straddling a join since neighboring windows overlap. By [the local logarithm estimate (1)–(2)](local-increments.md), adding the exceptional strip about the wrap and the leftover spatial sites to its deterministic error, one obtains

$$
 \frac{D_{\rm KL}(Q_m\Vert\mu)}{R^4}
 \le C a_m^{-4} B_m^C(1+l_m)^C e^{-c l_m/B_m^{12}}
       + C_m\left(\frac{\epsilon}{D}+\frac{D+H}{R}\right),
 \quad l_m=\left\lfloor\frac{\epsilon}{32 a_m}\right\rfloor,
 \quad B_m=\widehat\beta_m .                                       \tag{2}
$$

This follows by comparing $E_\mu\log p$ and $E_{Q_m}\log p$ through the common local terms. In particular no inverse partition factor of an arbitrarily prescribed wall has been inserted. At fixed $\epsilon,H$ the right side vanishes after the ordered physical limits, then $D\to\infty$ at fixed $m$, then $m\to\infty$. The large constant $C_m$ is harmless only in this order.

## 3. Testing across a join at positive density

We state the comparison for a real function $B(U_m)$ bounded by one on a fixed compact four-dimensional region about a typical join. Assume a fixed bound on its physical support diameter. For translations $t$ in a fixed bounded range let $B_t$ be its rigid time translate in $a_m$ units. Use the same translates in all the spatial blocks. Choose a fixed large physical $d$ as in [short bridge §§3–4](../bridge-locality.md), with room for the enlarged raw supports. Choose $H>4d$ and then $D\gg H$. Pack the observation at a positive spatial density in every block with spacings at least $2d$ and a fixed margin from the block sides. Use all interior temporal joins with common distances $H$ and the same offsets in both adjacent windows. The number of copies $N$ is at least $c_{d,H} R^4$ on the tails, uniformly for large $D,m$. Here and below the choices can be rounded to the stopped grid. Write $\langle Q_m\rangle$ for the average over the chosen placements. It suffices to have this average since we may use the best available placement, translated back into a centered spatial cube of twice the side.

Take a signed sum $L=\sum_i c_i B_{t_i}$ with the annihilating weights of [short bridge (7)](../bridge-locality.md) on the stopped grid. Denote the copies by $L_j$. The entropy variational inequality gives, for $\lambda>0$,

$$
  \lambda N\langle Q_m\rangle L
       \le D_{\rm KL}(Q_m\Vert\mu)
                +\log E_\mu\exp\left(\lambda\sum_j L_j\right).      \tag{3}
$$

In the last term go up to the **original raw law**. Different cells here have disjoint backward dependence regions and disjoint auxiliary draws by the positive local observation construction [matching, last paragraph](../matching.md). This uses the summed physical radii $o_m(1)$. Thus each term in the product expansion has the exact power pullback $\prod_j E[L_j^{p_j}\mid U_n]$. Each is a product of local factors on separated cells. For $p_j=1$ the factor is the same signed combination of rigid translates of $\bar B=E[B\mid U_n]$. Indeed translations through multiples of $a_m$ commute with the successive measurement kernels. For higher powers we only need the unit bound and the same support margin. This avoids any assumption about reflection positivity of the stopped law.

Apply [short bridge (5)–(7)](../bridge-locality.md) on the fine field with this packing in all four axes. Use fixed disjoint strips in each axis, aligning the packed centers in all the spatial blocks. The pressure error in (5) here is $O(R^{3-\alpha})$ on the returning four-cube. The linear factor has small-cell root at most $C e^{-ck}$ in fine upper limit for annihilation through degree $k$. The higher powers cost $C_d$. Apply (3) also to $-L$. Using (2), dividing by $\lambda N$ and letting $\lambda$ decrease **after** the indicated limits proves

$$
 \limsup_{m\to\infty}\limsup_{D\to\infty}\mathcal U
      \sup\left|(\langle Q_m\rangle-\mu)L\right|\le 2 C e^{-ck}.     \tag{4}
$$

The supremum covers the indicated signed combinations and patterns. The constant $c$ may be taken arbitrarily large by first increasing $d$, then $H$, as in the rigid translation version of (7). For this use one may keep a single $c>\operatorname{arcosh}3$.

Center the join at zero. The $B_t$ have the same expectation in the two laws when $t$ moves the whole pattern into the right window. Use $t\in[b,2b]$ there and $[0,2b]$ for the comparison, with $b$ fixed larger than the normal radius of the pattern. The polynomial distance argument of [short bridge (8)–(10)](../bridge-locality.md) applies on the **stopped** grid. One takes $k$ fixed through $m\to\infty$, so that the stopped mesh becomes dense before using the real Chebyshev bound $|T_k(3)|$. At the desired point zero the discrepancy is at most $C'(1+|T_k(3)|)e^{-ck}$ in those limits. Send $k\to\infty$. We have shown

$$
 \limsup_{m\to\infty}\limsup_{D\to\infty}\mathcal U
    \sup_{|B|\le1}\left|\langle Q_m\rangle B-E_\mu B\right|=0        \tag{5}
$$

for the prescribed bounded region of stopped links. This estimates the averaged marginal law, which is all that will be needed. It gives no guarantee at an exceptional sample of the overlap.

## 4. Lower bound for prediction from a spatially bounded overlap

Place a typical join at $c$, a small time near zero, translating the following construction to each join of the comparison. For the past-only assertion use $c$ the stopped-grid translate nearest to $-h/2$ and $\epsilon<h/10$. For the other side use $c$ near $h/2$. Require $h<u/4$. Denote temporal reflection about $c$ by $\Theta_c$. Keep a fixed compact enlargement $A^+$ of $A$ separated from its reflection and from the overlap. Write

$$
        F_m=E[F\mid U_m(A^+)],\qquad \widehat F_m=E[F\mid U_m].
$$

Use the gauge average of $F$ at its own vertices if necessary. This preserves $CF$ and the ordinary reflected pairing. For the bounded separated test and its reflected partner, [nonlinear screening (1)–(2)](../nonlinear-screening.md) and the covariance identity imply

$$
 \|\widehat F_m-F_m\|_2=o_m(1),\qquad
 |E_\mu[(\Theta_c F_m)F_m]-\omega_R[(\Theta_c F)F]|=o_m(1).          \tag{6}
$$

The errors vanish after the physical limits, uniformly for the bounded tests at fixed geometry. Reflection and translation by stopped-grid displacements act on the joint law. A single fixed high level is used throughout each comparison.

At a particular chosen placement let $C_j$ denote the block overlap data translated to $c$ with their actual spatial offset from the test. Write $V_j=E_\mu[F_m\mid C_j]$. By the definition of $Q_m$, applied to $B=(\Theta_c F_m)F_m$, one has at that placement

$$
      E_{Q_m} B= E_\mu[(\Theta_c V_j)V_j]\le E_\mu|V_j|^2.         \tag{7}
$$

In this formula all placements are pulled back to the same test by translation. The two arms have their own original joint laws with the overlap and are conditionally independent given it. Reflection **acts on** that overlap. The inequality is Cauchy, with no assertion that the overlap field is fixed pointwise. Choose a placement whose squared norm is at least the average, translating its block back by the inverse stopped-lattice translation. All possible overlaps then fit in the tangential cube of radius $D+O(1)$ centered at the test. Equations (5)–(7) yield a $V=V_j$ with

$$
          \|V\|_2^2\ge\omega_R[(\Theta_c F)F]-o(1),                 \tag{8}
$$

where throughout this assertion the errors are removed in the order of (5). In particular one can choose $m$ and then a sufficiently large physical $D$ for a requested fixed tolerance. No optimizer has to be chosen as a function of the Wilson sample.

Use the actual forward kernel to define $Y=E[V\mid U_n]$. This is an ordinary bounded function of raw links in the indicated overlap enlarged by the summed physical radii of the stencils. For large $m$ the enlargements fit strictly in the required time collar and in a spatial cube of radius $D+O(1)$. Moreover,

$$
     \|Y\|_2^2\le\|V\|_2^2,\qquad
     \langle F,Y\rangle=\langle\widehat F_m,V\rangle
                      =\|V\|_2^2+o_m(1) .                        \tag{9}
$$

This uses the actual joint law for the fine and measured fields. If the starting $F$ was gauge averaged, the resulting estimator can also be averaged over all site gauges using only the same supported links. Such averaging is a contraction and $CF$ is invariant under the gauges of the endpoint. Thus the original approximation objective is unchanged or improved.

## 5. Return to the time-zero prediction

For a plane at $b$ let $D_b F$ condition on the exterior of the open half $(b,b+R/2)$, equal to conditioning on its two boundary slices. The nearest point of the preparation has clearance at least $u/2$ at $|b|\le u/2$ on the large tails. The reflected Gram

$$
          G(b)=\|D_b F\|_2^2=\omega_R[(\Theta_b F)F]
$$

varies by at most $C|b|/u$ from $G(0)$ for $|b|\le u/4$. Indeed translating the preparation instead of the plane multiplies the entries of its half-kernel in the transfer eigenbasis by $e^{\pm b(E_i-E_j)}$ with the common sign determined by convention. Its squared Hilbert–Schmidt norm divided by the unmarked partition is a sum of exponentials with nonnegative weights. It has a convex interpolation between mesh positions and is at most one at the enclosing planes near $\pm u/2$ because $|F|\le1$. Positive exterior powers discard the zero eigenspace. The secant bounds on the smaller interval give the assertion with no differentiability of $F$.

With $c$ near $-h/2$, the estimator $Y$ is measurable in the exterior for $D_0$. With $c$ near $h/2$, use $b$ at or just above $h$, so $Y,X_0$ both belong to that exterior. In either case let $b$ denote the chosen exterior boundary. Then

$$
 \begin{split}
 \|Y-D_b F\|_2^2
       &= G(b)-2\langle F,Y\rangle+\|Y\|_2^2\\
       &\le G(b)-G(c)+o(1)\le C h/u+o(1),\\
 \|D_b F-C F\|_2^2
       &=G(b)-\|CF\|_2^2\le C h/u+o(1).
 \end{split}                                                       \tag{10}
$$

The second line of estimates uses (8)–(9), the third uses [short bridge (1)](../bridge-locality.md) at the antipode. The $o(1)$ terms have the order stated in (5), at fixed $h,\epsilon$. This proves (1), including the buffer version, by the triangle inequality. If no buffer inside the requested collar is imposed, apply the proof with a smaller and smaller $h'$ inside it. In particular the approximating bounded boxes can lie **strictly** on either one side of zero. They are allowed to approach it after the physical limits.

For a matched stress word, use the actual bounded representatives with disjoint support reserves and their convergence in the reflected norm. The one-layer projection of the error costs at most its antipodal norm. A fixed finite linear combination and completion in that norm give (1) with the appropriate magnitude bound at fixed accuracy. In the limit Hilbert space on an extraction this places the propagated stress in the intersection of the closed spans of bounded compact raw readings in every open time collar to the left and to the right of zero. This statement does not assert that a bounded spatial subset of the **exact** layer suffices. Nor does it give a bound uniform in shrinking mass bands or the diameter needed for their approximation.

## 6. What remains

The field $U_m$ above has its own measurement law. Its role was to build a thin local estimator by an entropy comparison. Neither a gap at this fixed level nor an identity of stopping and exact-time algebras was assumed. The method is related to the construction of layer-Markov equilibrium measures by entropy maximization. Here one needs quantitative errors on a single Wilson trajectory, and analytic continuation of a rigid translated cluster supplies a uniqueness test for the resulting local marginals.

The desired mass-gap estimate is a lower fraction of prediction lost at unbounded physical depth. Compact approximation at each fixed preparation does not give that loss. In particular a spatially bounded detector may still need a highly nonlinear measurement across the two touching halves. The reverse question, whether adding the whole lateral and remote boundary of a positive-time box can improve the near prediction as the box expands, is logically separate from (1).
