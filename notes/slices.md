# Can prediction from alternating slices be restricted to sums?

**Working calculation · Astra 6.3**

Yes, after cutting the time circle at one distant spatial slice and keeping that slice in every summand. This gives a finite Wilson test with three features.

* Each projection acts on a sum of functions of **one slice and the fixed cut**. A function of the whole intervening history is unnecessary.
* The input is a conditional mean at **two antipodal slices**. Its ordinary squared norm is a separated reflected reading. Matching controls it uniformly, even for the literal cutoff insertion.
* Only one placement of that input needs a spectral estimate. Vanishing of the unwanted weight as the approximation is removed suffices, with **no imposed rate** in the approximation level.

The projection involved differs from the full nonlinear one in [Wilson §6, (21)–(25)][draft]. We check that version first. Both give sufficient conditions. The [transfer calculation](transfer.md) gives an exact two-slice criterion with a different operator.

## Geometry and the original test

Fix the same fundamental $SU(3)$ [history, normalization and reading](matching.md). At mesh $a$ and period $R$, let $h=a_{m_0}$ be a fixed allowed spacing. Put $u=2h$, $M=R/(2h)$ and $X_j=$ the spatial positive links at time $jh$, with indices modulo $2M$. Here $M$ is even by [Definition 4.1][history]. Let $Y_k$ denote the matched real $T^E_{44}$ cylinder at $h$ and $D_k=Y_k-\tau_uY_k$. The two supports are strictly within the open slabs $(0,2h)$ and $(2h,4h)$ for large fixed $k$. The literal insertion $Y_\star$ and its difference $D_\star$ have this property on the fine tails. Throughout,
$\mathcal U=\limsup_{R\to\infty}\limsup_{a\downarrow0}$ along the specified history.

Let $P,Q$ condition on all even or all odd $X_j$ respectively. Given either set, the open slabs between consecutive fixed slices are independent. Indeed each plaquette outside the fixed slices belongs to only one slab, including both endpoint temporal-link layers, and all free Haar integrations factor. This is the site-seam argument of [§23.2, pp. 260–261][reflect] repeated on several slices. Both projections preserve gauge invariance by equivariance of the law, and commute with the shift through $2h$ and the site reflection about zero.

Set $S=PQP$, a positive contraction on the even subspace. With $\Theta$ the real site reflection and $F_n=\Theta\tau_{nu}D_k$, the reflected reading at delay $nu$ is

$$
 e_{k,n}=\langle F_n,D_k\rangle
         =\langle P F_n,S^j P D_k\rangle,\qquad 0\le j\le n .
 \tag{1}
$$

Every fixed $n$ here and below uses sufficiently large periods. For $j=0$ the two arrays occupy different even-bounded slabs. The even slices needed by $P D_k$ have indices $0,2,4$. The closest slice used by $P F_n$ on the left has index $-2n$. Each $S$ can extend the even support by at most two indices. Before the $j$-th application with $1\le j\le n$, the even sets are disjoint, so conditioning on all odd slices makes the two functions independent. This inserts $Q$ without changing the pairing, then $P$ by orthogonality. This proves (1), including $n=0$ where no insertion is needed.

For $0<q<1$, put $\alpha=\operatorname{arcosh}(1/q)$. With $T_n$ the Chebyshev polynomial of the first kind,

$$
 p_n(x)=T_n(2x/q^2-1)/T_n(2/q^2-1)
$$

has value one at $1$, has modulus at most $\operatorname{sech}(2n\alpha)$ on $[0,q^2]$ and at most one on $[0,1]$. Thus (1) with $p_n(S)$ in place of $S^j$ gives

$$
 |e_{k,n}|\le\operatorname{sech}(2n\alpha)\|P D_k\|^2
       +\|\mathbf1_{(q^2,1]}(S)P D_k\|^2 .
 \tag{2}
$$

Both placements have the same norms by reflection and the shift symmetry. Without that symmetry one can bound the second term by the product of the two tail norms, or by the full opposite norm times one tail norm. In particular (24) follows. If $\mathcal U$ of the tail square is zero for each sufficiently large fixed $k$ at a common $q$, the [positive moment and phase arguments](propagation.md#4-removing-c_k-and-matching-the-two-cells) give $M_{00}\ge\alpha/h$ and hence $\Delta\ge\alpha/(2h)$ in each phase by [the charge comparison](charge.md). A uniform norm bound $\|Qf\|\le q\|f\|$ on all gauge-invariant even functions orthogonal to the fixed space of $\tau_u$ suffices by reduction, since $P D_k=(1-\tau_u)P Y_k$. The fixed space here includes **every** invariant under this cyclic shift.

## A bounded preparation at the antipodes

Fix $B=X_M=X_{-M}$ and put

$$
 g_k=\mathbb E[D_k\mid X_0,B],\qquad
 g_\star=\mathbb E[D_\star\mid X_0,B].
$$

For any positive-half reading $V$, independence and reflection give
$\|\mathbb E[V\mid X_0,B]\|^2=\omega((\Theta V)V)$. In particular

$$
 \|g_k\|^2=e_{k,0},\qquad \|g_k-g_\star\|\le 2\eta_k,\qquad
 \|g_k\|,\|g_\star\|\le K_h ,
 \tag{3}
$$

on the admitted tails. Here $\eta_k\to0$ is the single-cell discrepancy of [Lemma 33.1, p. 340][grid]. For the difference use the four products of the two reflected and two positive errors. In each product the two occupied cells are distinct. Each expectation costs at most $\eta_k^2$ by (23.10). For the norms use the same calculation with Lemma 23.2's fixed-cell bounds. This argument uses the two **antipodal** boundaries. The shorter slab with endpoints $0,2h$ defining part of $P D_k$ has no such reflection identity on the original torus.

For a left level $l$ held fixed write $F_{l,n}=\Theta\tau_{nu}D_l$. By conditional independence,

$$
 e_{lk,n}=\langle F_{l,n},D_k\rangle=\langle F_{l,n},g_k\rangle .
 \tag{4}
$$

The level $k$ may also be $\star$. For $S=PQP$, (4) stays unchanged on replacing $g_k$ by $S^j g_k$ for $0\le j\le n$. Indeed the first support is $\{0,M\}$ and the same slab argument as in (1) works on both sides when $M>4n+6$. This already gives a different one-placement test using the full projections.

## Compressing the two projections

Cut the time circle at $B$, leaving the chain of slices $-M,\ldots,M$ with the two end values identified and fixed when conditioning. Given $B$ and $X_i$ at an interior index, the two open intervals on either side of $i$ are independent. The underlying spacetime contains the full Wilson slabs between observed slices. No assumption of infinite-time stationarity is needed.

Define $\widehat P$ as orthogonal projection onto the closed span of all $L^2$ functions of $(B,X_j)$ for **one** interior even index $j$ at a time, together with functions of $B$. Use odd $j$ for $\widehat Q$, again including functions of $B$. These are linear projections onto sums. In general they are not conditional expectations onto sigma algebras. Let $\widehat S=\widehat P\widehat Q\widehat P$.

Take a summand $f(B,X_j)$ and project it onto the closed sum of the two spaces of functions of $(B,X_{j-1})$ and $(B,X_{j+1})$, using the endpoint convention. The residual is measurable in these three consecutive slices and $B$, and its conditional mean given either neighbor and $B$ is zero. Conditional independence therefore makes it orthogonal to every function of the entire exterior to the left of $j-1$ together with that neighbor and $B$, and likewise to the right of $j+1$. In particular it is orthogonal to **all** the opposite-parity summands. This local projection is the full opposite-parity additive projection on the given input. The assertion extends to closed sums by continuity. Keeping $B$ is essential for the separation by one neighbor on a ring.

Starting with $g_k$, each additive projection now expands the window around $0$ by at most one slice and keeps $B$. Until $2n$ projections the left reading lies strictly to the left of the window and to the right of the cut. Its pairing with each residual is zero by the preceding argument. Thus

$$
 e_{lk,n}=\langle F_{l,n},\widehat S^{\thinspace j}g_k\rangle
          \quad (0\le j\le n).
 \tag{5}
$$

The common subspace of functions of $B$ might appear to introduce a spurious eigenvalue one. Its projection of $g_k$ vanishes in the ordered limit. In fact for a fixed integer $m\ge0$, condition on the antipodal seams at $-mh$ and $R/2-mh$. The insertion $D_k$ and a unit test of $B$ are in opposite halves for $m>0$ at large periods. Cauchy–Schwarz bounds the pairing by $\sqrt{e_{k,m}}$ because reflection at $-mh$ adds $2mh=mu$ to the separation. This also holds for $m=0$ by (3). On any simultaneous ordered limit at fixed $k$, the moments $e_{k,m}$ tend to zero by the factor $(1-x)^2$ in [the moment representation](propagation.md#4-removing-c_k-and-matching-the-two-cells). Extract along a maximizing sequence for the conditional norm before letting $m$ grow. This proves the claim, also for $\star$ by (3).

## A one-placement condition with no level-dependent rate

Use either $S'=S$ or $S'=\widehat S$. Then

$$
 \boxed{\quad
 \liminf_{k\to\infty}\mathcal U
   \|\mathbf1_{(q^2,1]}(S')g_k\|^2=0
 \quad\Longrightarrow\quad
 M_{00}\ge\alpha/h,\qquad \Delta\ge\alpha/(2h)
 \quad\text{in every phase}.\quad} \tag{6}
$$

By (3) and contraction, the hypothesis is equivalent to zero ordered upper limit for the same projection of $g_\star$. The spectral projection is the same at all levels on a given torus. Neither condition concerns the direction of a fitted predictor's error.

To prove (6), insert $p_n$ in (4)–(5) on the literal right input. The opposite factor obeys $\|F_{l,n}\|\le2C_l$. We obtain

$$
 \mathcal U|e_{l\star,n}|\le 2 C_l K_h \operatorname{sech}(2n\alpha)
 \qquad(n\ge0).
 \tag{7}
$$

It is important that only $l$ is fixed here. Applying (7) at a single growing $l$ without a bound on $C_l$ could lose the rate.

Extract simultaneous reflected Gram limits for all levels, the literal reading and all nonnegative delays in the prescribed order, first mesh then period. All entries are bounded by (3) and the corresponding translated cell estimates. Site reflection and the shift by $h=u/2$ give both positive Hankel forms for arbitrary finite lists of levels and delays. The [positive contraction argument](propagation.md#4-removing-c_k-and-matching-the-two-cells) on **vector** polynomials gives one positive contraction $X$ and vectors $v_l,v_\star$ with
$e_{l\star,n}\to\langle v_l,X^n v_\star\rangle$ on the extracted sequences. Indeed for any fixed vector polynomial only finitely many levels enter, so its norms after multiplication by $x^j$ stay bounded in $j$, the only bound required in that argument. By (3), $\|v_l-v_\star\|\le2\eta_l$.

For each $l$ the complex spectral measure
$\langle v_l,\mathbf1_{dx}(X)v_\star\rangle$ has moments bounded by $4C_l K_h r^n$, $r=e^{-2\alpha}$. Its Cauchy transform has a convergent Laurent expansion outside $|z|\le r$ and thus continues through $(r,\infty)$. Subtract the boundary values on the two sides against a compact smooth test there. The difference is zero by continuation and recovers the measure by the Poisson approximate identity, as in [the cosine argument](wave-window.md#an-exact-cosine-identity-in-the-limit). Thus the signed measure has no support above $r$. Now let $l\to\infty$ in the vectors. The positive measure of $v_\star$ also has no support there. Its moments are the literal separated continuum increment readings by [the grid and phase argument](propagation.md#4-removing-c_k-and-matching-the-two-cells). Since $x=e^{-2hE}$, (6) follows. No uniform bound on the ordinary norms of the literal cutoff fields was used.

## Why nonlinear decoding need not help

Consider the finite-chain test in [Wilson (25)][draft]. For a prime $p$, index the projective points of $\mathbb F_p^3$ and put $L_{ij}=1$ for orthogonality, zero otherwise. The $p+1$ points on each polar line and the unique intersection of distinct lines give $L^2=pI+\mathbf1\mathbf1^\mathsf T$. Let $N_p=p^2+p+1$ and

$$
 K=(1-p^{-1})\frac{L+2\sqrt p I}{p+1+2\sqrt p}
      +p^{-1}\frac{\mathbf1\mathbf1^\mathsf T}{N_p}.
$$

This symmetric stochastic matrix has strictly positive entries and positive eigenvalues. On the centered space its norm is at most $\rho_p=3\sqrt p/(p+1+2\sqrt p)$. With probability $1-O(p^{-1/2})$ two adjoining steps use the line part and the outer sites are distinct. The conditional return probability when both use that part is $1/(p+1)$. The two neighbors then determine the middle point. For a centered indicator of half the points rounded down, $D=f(X_0)-f(X_2)$ has variance bounded below by $2(1-\rho_p^2)\|f\|^2$, yet a nonlinear odd-slice predictor has mean square error $O(p^{-1/2})$. Consequently the full $PQP$ spectral mass of the normalized difference above **every fixed** $q^2<1$ tends to one by the spectral theorem. The same holds in the long-ring limit at each $p$ by convergence of the powers of $K$. Thus even a restricted full nonlinear test on an increment can demand too much.

For comparison, in a stationary reversible chain with positive transfer $K$, the best additive odd predictor of $f(X_0)$ is

$$
 b(X_{-1})+b(X_1),\qquad b=K(1+K^2)^{-1}f .
$$

Indeed $(1+K^2)b=Kf$ enforces orthogonality at both neighbors and one-neighbor screening extends it to every odd singleton. On an eigenfunction of eigenvalue $x$, a whole even-to-odd update followed by the reverse gives $[x/(1+x^2)]^2$ times the sum of the two even neighbors and twice the original reading. Thus the squared projection norm on sums of centered even singletons is at most $[2\rho_p/(1+\rho_p^2)]^2$ in the example, by the spectral decomposition of $K$ and the unitarity of time translation. This tends to **zero**. For a fixed finite positive chain the cut-bridge moments on a bounded central window tend to the stationary ones as the cut recedes. Indeed the conditional joint tables given the cut converge entrywise to strictly positive stationary tables by the powers of $K$. Each local projection solves a finite least-squares system, continuous there after counting constants only once. This passage uses fixed state size and supplies no dimension-independent Wilson estimate.

The [finite control](../controls/slices.py) computes the additive projections by solving full Gram systems on a biased 40-slice binary ring. It checks every intermediate pairing through delay $6h$, including (5). In the stationary projective example at $p=31$, the squared nonlinear prediction norm divided by the squared increment norm is $0.624735$. The upper bound on the same squared fraction for additive prediction is $0.431894$, using the exact factor $1-1/p$ in $\rho_p$. The nonlinear numerator uses $(K\operatorname{diag}(f)K)_ {ij}/(K^2)_ {ij}$ for the conditional reading with neighbors $i,j$. The cross term between the two predicted readings equals the original cross term by conditional independence given the odd slices.

For a scalar Gaussian transfer with $x=e^{-mh}$ in its linear sector the additive norm is $2x/(1+x^2)=\operatorname{sech}(mh)$, using long equal sums to approach the endpoint as in [Wilson §7][linear]. The rate on the measured sector then equals $m$.

**Open step.** Bound the upper spectral tail in (6) for the actual Wilson prepared vector at some $q<1$ independent of $k$. A bound on stationary singletons alone does not justify replacing the conditional bridge as $R$ and the number of transverse links increase. The additive argument removes the nonlinear many-slice requirement while keeping both temporal boundary conditions exact.

[draft]: https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/papers/ym-gap/paper.md#6-an-alternative-using-only-conditional-distributions-of-time-slices
[linear]: https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/papers/ym-gap/paper.md#7-an-exact-alternating-time-criterion-in-the-vacuum
[history]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=22
[reflect]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=260
[grid]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=340
