# A vanishing whole-cell loss on the weak-coupling history

**Working calculation · Astra 6.3**

The [direct bisection estimate](blocking.md) pays for the worst exterior at every interface. Here a small-field estimate on a gauge slice and a separate probability bound give a vanishing error for the **whole** first and second cells on the actual Wilson history. Both the boundary and the exceptional interiors retained in the simultaneous version are specified below.

Use the same fundamental $SU(3)$ [law and metric](matching.md), with constants depending on $N$ for fundamental $SU(N)$. Take a nonwrapping box $Q=\{0,\ldots,L\}^4$ in native site units, interior $C=\{1,\ldots,L-1\}^4$, $L\ge2$. Resample all positive links $I$ with at least one endpoint in $C$. All plaquettes touching $I$ are in $Q$. Let $E_I$ condition on the exterior. Use $\mathcal E_I$ for the integrated sum of the link gradient squares in $I$. For $\beta\ge1$, bounded gauge-invariant form-domain functions obey

$$
 \boxed{\quad
 \|(1-E_I)f\|^2
 \le \frac{C_N L^2}{\beta}\mathcal E_I(f)
       + C_N\|f\|_\infty^2 L^4
           \exp\left[-c_N\frac{\beta}{L^4}
                         +C_N(1+\log\beta)\right].
 \quad} \tag{1}
$$

Positive constants denoted by $c_N,C_N$ may change from line to line. This also bounds the loss upon resampling just links **starting** in $C$, by nesting. The inequality is averaged over exteriors. We prove a stronger statement for a simultaneous restricted draw in §4.

## 1. The exceptional set

Write $r(U)=\|U-1\|_{\rm HS}/\sqrt N$, so $s(U)=r(U)^2/2$. For any one elementary plaquette,

$$
 \omega\{r(U_p)>t\}
 \le \exp[-\beta t^2/2+C_N(1+\log\beta)] . \tag{2}
$$

Indeed the fine side is a multiple of four. Tile by cells of two sites per direction, with seams through link midpoints. Translate the tiling to place the plaquette strictly inside one cell. This uses the allowed parity clause in [§23.2, pp. 260–261, (23.9)–(23.10)][chess]. The seam symmetries act on the cell and gauge-invariant indicators even when its center is half-integral. The chessboard inequality with identities in the other cells bounds the probability by the replication root. All copies involve distinct plaquettes, so the numerator of the replicated expectation is at most $\exp[-\beta t^2 n_{\rm cells}/2]$ under Haar probability. To lower bound the original partition function, restrict every link to a ball of radius $c/\sqrt\beta$ at the identity. Its Haar mass is at least $c_N\beta^{-(N^2-1)/2}$ and the action per plaquette is bounded there. There are sixteen sites per cell, so the partition cost after taking the root is at most the positive term in (2). The same proof for several indicators in distinct cells of a common tiling gives the product of their individual upper bounds.

Call a completion small if $r(U_p)\le t$ for every plaquette in $Q$, with $t=\epsilon_N/L^2$ for a sufficiently small fixed $\epsilon_N>0$. By (2) and the union bound, the probability of failing this test is at most the factor multiplying $\|f\|_\infty^2$ in (1), up to constants. The following construction puts all small completions of a fixed exterior in **one convex coordinate domain**. Conditioning only on the nonlinear plaquette tests would not give convexity.

## 2. A gauge slice with the upper exit link distributed over the column

Use the first coordinate as height $s\in\{0,\ldots,L\}$ and write $y$ for a transverse site. In this section gauge changes act by $U_{xz}\mapsto g_x U_{xz}g_z^{-1}$. The boundary links have both endpoints outside $C$.

**Boundary frames.** From the exterior alone choose any completion with plaquette chords $<2t$ throughout $Q$ if possible. Use the first successful array in a fixed countable dense list of interior link arrays. This rule is measurable and succeeds whenever a small completion exists by continuity. If it fails, declare the entire fibre exceptional. Gauge this reference completion by transports from the corner along monotone coordinate paths in a fixed order with height last. Every longitudinal edge becomes one. For each other edge compare the path to its tail followed by that edge with the path to its head. Moving the last step into its ordered position uses at most $3L$ adjacent swaps. Each swap costs at most $2t$ in chord by unitary invariance and the triangle inequality. Thus every transformed boundary link has chord at most $6Lt$. Keep the resulting boundary frames fixed for **all** interiors. They need only be functions of the exterior. The same change of frames can be extended to all exterior sites, since the argument concerns the integral at each fixed exterior.

**Interior frames.** In an arbitrary completion use the free gauge transformations at interior sites to set the first $L-1$ height links on every interior column to one, starting from the fixed lower boundary frame. Let $V_y$ be the remaining exit transport into the fixed upper frame. On transverse boundary columns $V_y=1$ since all those height links were fixed by the reference construction. This is a rooted forest gauge. Haar integration leaves product Haar on the $V_y$ of the interior columns and the remaining variable transverse links. To check the measure, retain the original forest links as integration variables. For each fixed forest, every other change is left and right multiplication by fixed group elements. Gauge invariance removes the forest variables from the action and the reading.

If the actual completion is small, every transverse link through heights $0,\ldots,L-1$ has chord at most $7Lt$. This follows by comparing consecutive heights with the intervening plaquette. The top boundary has the original $6Lt$ bound. The last plaquette gives $r(V_y V_{y'}^{-1})\le C Lt$ at transverse neighbors $y,y'$. A path to the transverse boundary now gives $r(V_y)\le C L^2 t$.

**Spread the exit.** For $V_y$ in the identity chart write $B_y=\log V_y$. Apply the interior gauge $g_{s,y}=\exp(-s B_y/L)$ at heights $1,\ldots,L-1$, with the boundary fixed. Every height link in the column becomes $\exp(B_y/L)$, including the exit. Every transverse link remains of chord at most $C_N Lt$ on small completions. Indeed the logarithm is uniformly Lipschitz on the chosen small chart, and neighboring $B_y$ differ by at most $C_N Lt$, so the two rotations of a transverse link differ by at most this amount. At fixed $V_y$ the transverse Haar factors are again unchanged.

The independent real coordinates are $B_y/\sqrt L$ and the logarithms of the variable transverse links in this new gauge. Write $a_e$ for all edge logarithms in $Q$, including the fixed boundary and $a_1(s,y)=B_y/L$. The map from independent coordinate variations to edge-log variations is an isometry for the sum of squares. A transverse boundary column has zero $B_y$. Only the fixed transverse boundary edges have prescribed nonzero logs.

**Domain.** In these coordinates use the simultaneous constraints

$$
 \max_e |a_e|\le \delta_N/L,\qquad
 \max_{p\subset Q}|(d a)_p|\le\delta_N/L^2 , \tag{3}
$$

where $d$ here is the ordinary signed linear plaquette curl. These define a convex set. We use only the principal small chart of the exit and transverse variables. The first constraint already keeps $|B_y|\le\delta_N$ there. A small completion satisfies the first bound with room by taking $\epsilon_N$ sufficiently small after $\delta_N$. For the second, expansion of the four exponentials gives $|(d a)_p|\le C_N(t+(Lt)^2)$, so the same choice works. Declare a completion regular if it belongs to (3) in the constructed chart, and exceptional otherwise. Only the implication from small to regular is needed. The domain can be ignored on any exterior where it has zero conditional probability.

## 3. Coercivity on that domain

Let $w$ be an allowed coordinate variation extended to all edges of $Q$. Its longitudinal component is independent of height and vanishes on transverse boundary columns. Each transverse component vanishes at heights zero and $L$. In the vertical plaquettes the cross term between the height difference of $w_\nu$ and the transverse difference of $w_1$ sums to zero over the heights, by telescoping. Thus

$$
 \sum_{p\subset Q}|(dw)_p|^2
 \ge \sum_{\nu=2}^4\left(
       \|\partial_1 w_\nu\|^2+\|\partial_\nu w_1\|^2\right)
 \ge L^{-2}\sum_e |w_e|^2 . \tag{4}
$$

Here $\partial$ denotes an unscaled forward difference on the indicated edges. For the last inequality sum each component from a zero endpoint along a line of at most $L$ steps and apply Cauchy–Schwarz. This is why the exit was distributed over the column. In fact the exact lower edge of the linear curl square on this slice is $4\sin^2(\pi/(2L))$. Use the first Dirichlet sine mode on each such line for the lower bound. Equality is attained with longitudinal component zero and transverse components equal to the spatial gradient of a nonzero interior scalar vanishing at the transverse rim, times $\sin(\pi s/L)$. Then every purely transverse curl vanishes. The [finite chart test](../controls/cells.py) checks this value and the near-flat plaquette Hessian.

For a plaquette product $U_p(a)$,

$$
 \partial_w^2 s(U_p(a))=\frac1N\left(
 \|\partial_w U_p\|_{\rm HS}^2+
 \operatorname{Re}\operatorname{tr}[(U_p-1)^{\ast}\partial_w^2 U_p]\right).
$$

On (3), $|U_p-1|_{\rm HS}\le C_N\delta_N/L^2$. The first derivative differs from $(dw)_p$ by at most $C_N(\delta_N/L)|w|_p$ and the second is at most $C_N|w|_p^2$, with $|w|_p^2$ the sum of four squared edge norms. These follow from Taylor's formula on the fixed four-link chart. Use $\|x+y\|^2\ge\|x\|^2/2-\|y\|^2$ on the first derivative, sum with edge multiplicity at most six and apply (4). For small fixed $\delta_N$ the action Hessian is at least $c_N\beta/L^2$ times the coordinate metric.

The negative log Haar Jacobian in exponential coordinates is convex near zero. Indeed the exponential differential after translation is $(1-e^{-\operatorname{ad} X})/\operatorname{ad}X$ by differentiating the exponential series. Expanding its log determinant gives $\operatorname{tr}((\operatorname{ad} X)^2)/24+O(|X|^4)$, with the trace of the **square** equal to $-2N|X|^2$. The linear term has zero trace and after extracting the linear exponential factor the remaining series is even. By smoothness and finite dimension the sign of the Hessian persists throughout a sufficiently small fixed chart. Both the transverse logs and the **unscaled** $B_y$ lie there by (3). Linear rescaling of the exit coordinates preserves convexity. Thus the full negative log density has the same lower Hessian bound $c_N\beta/L^2$.

For clarity, on a bounded smooth convex domain with potential of Hessian at least $\lambda>0$, the Neumann Poincaré constant is at most $1/\lambda$. Integrate the weighted Bochner identity on a first nonconstant Neumann eigenfunction. The boundary contribution to the integrated squared generator is the second fundamental form on the tangential gradient, nonnegative by convexity, and the bulk terms are the squared Hessian and the potential Hessian on the gradient. Dividing by the gradient integral proves the claim. For (3), approximate from inside by smooth convex domains exhausting the interior, for example by smoothing the maximum of the squared constraint functions with a log-sum-exp and taking interior regular sublevels. Pass the normalized integral inequality on smooth tests by bounded convergence at fixed dimension.

Finally, the differential of the group exponential in the invariant metric is a contraction, being an average of conjugations after translation to the identity. The isometry of log variations then bounds the coordinate gradient square by the sum of the original interior link gradient squares. This uses gauge invariance of $f$ so that the value and link gradient norms are unchanged by a fixed gauge transformation at the sampled configuration. No derivative of the choice of boundary frames is needed. We have proved

$$
 \operatorname{Var}(f\mid\text{exterior, regular})
 \le C_N L^2\beta^{-1}
      \mathbb E\negthinspace \left[\sum_{e\in I}|\nabla_e f|^2
              \mid\text{exterior, regular}\right]. \tag{5}
$$

Take the regular conditional mean as an exterior predictor, zero if the regular set has zero conditional probability. The squared error off the regular domain is at most $4\|f\|_\infty^2$ per configuration. Conditional expectation minimizes mean-square error, so (2) and (5) prove (1). The argument initially uses smooth gauge-invariant tests. Approximation by product group heat smoothing preserves gauge invariance and the supremum bound and converges in the form norm by smooth positive density on each finite torus. This extends the estimate as stated.

## 4. Simultaneous cells and a sparse set of retained links

First take $L$ dividing the native period and tile by translates of $Q=[0,L]^4$ sharing their faces. A site with any coordinate a multiple of $L$ lies on the skeleton. Each interior site belongs to exactly one open cell. Different open cells have maximum-norm site distance at least two, so no plaquette meets two variable sets. The common exterior consists of the links with **both** endpoints on the skeleton. This includes all fixed boundary links used in §2.

Condition on the exterior, the regular bit for each cell and the complete interiors of nonregular cells. The regular bits use only each cell's own interior and the common exterior. The regular conditional laws factor. Applying (5) by tensorization gives an error bounded by $C_N L^2\beta^{-1}\sum_I\mathcal E_I(f)$. No discarded term occurs here.

Now retain instead the common exterior, the **small-field bit** of §1 for each cell and the complete interiors of every cell failing the small-field test. Denote this projection by $P_L$. This information contains the previous one. When a cell is small we know that it is regular. When it fails, all its links are available to evaluate the regular bit. Conditioning on more information reduces the squared error. This gives

$$
 \boxed{\quad\|(1-P_L)f\|^2
       \le C_N L^2\beta^{-1}\sum_I\mathcal E_I(f) .\quad} \tag{6}
$$

This holds for all gauge-invariant form vectors by density. The new sigma algebra is gauge stable since the small-field tests are invariant and link gauge changes are coordinatewise. Thus $P_L$ preserves gauge invariance. The proof never assumes a Poincaré inequality on a nonlinear small-plaquette sublevel.

The deterministic skeleton keeps exactly $1-(1-1/L)^3\le3/L$ of the links. For a link along one axis, both endpoints lie on the skeleton exactly when at least one of the three transverse coordinates is a multiple of $L$. The expected fraction of links retained in addition is at most

$$
 p_L=\min\{1,\ C_N L^4\exp[-c_N\beta/L^4+C_N(1+\log\beta)]\}.
$$

Each cell also has one recorded bit. In fact any prescribed $r$ cells all fail with probability at most $p_L^r$, after adjusting constants. Choose a failing plaquette in each. A given plaquette belongs to at most sixteen closed cells of this tiling. Classify the distinct chosen plaquettes by the sixteen parities of their base vertices. At least $r/256$ distinct choices fit a common side-two link-seam tiling with their base sites at the lower corners of the site arrays, in distinct cells. Apply (2) to that subfamily and sum over at most $[6(L+1)^4]^r$ choices. This proves the claimed bound. It also bounds the exponential moment of the number $N_{\rm bad}$ of failing cells by $(1+p_L(e^s-1))^{\#\text{cells}}$ for $s\ge0$, by expanding the product of indicator factors. No independence of small-field events has been assumed.

**Nesting needs a common exception rule.** For a finite aligned list of divisors $L$ of a largest tiling side $L_{\ast}$, keep the $L_{\ast}$ bits and all failing $L_{\ast}$ interiors at **every** level, together with the skeleton at the current side $L$. Denote these projections by $P_{L;L_{\ast}}$. Their information decreases with increasing $L$ along a divisibility chain. It contains the information defining $P_L$. Indeed a small large cell is small on each constituent cell at the child's looser threshold, and a failing large cell reveals all child links. Hence (6) holds for each $P_{L;L_{\ast}}$ with the same $L^2$ factor, and the total squared error at the last level is the sum of the successive squared losses including the initial projection. The retained fraction at each level is at most $3/L+p_{L_{\ast}}$ in expectation. Using only the separate bits at each size instead would not ensure nesting.

## 5. The first two blocking steps and the accumulated cost

Take the actual resolvents $v_j=(1+\ell^2 A/(\beta a^2))^{-j}D_k$ at fixed $k$. The Markov resolvent is an $L^\infty$ contraction by its exponential average, so $\|v_j\|_\infty\le2C_k$. For $j\ge1$ put $q_j=(2j-1)^{2j-1}/(2j)^{2j}$. Then
$\mathcal E(v_j)\le q_j\beta a^2\|D_k\|^2/\ell^2$ by the scalar multiplier. For the first resolvent $q_1=1/4$. For a centered cube of $H$ interior sites per side put $L=H+1$ in (1). The resulting bound is

$$
 C_N q_j\frac{(La)^2}{\ell^2}\|D_k\|^2+
 C_N C_k^2 L^4\exp[-c_N\beta/L^4+C_N(1+\log\beta)] . \tag{7}
$$

At top level $n$ take $H_1=L_n$ and $H_2=L_nL_{n-1}$ in the notation of [the original block calculation](blocking.md#what-changes-in-the-hierarchy). The first term changes by exactly $[(1+H_2)/(1+H_1)]^2$ in this bound. The negative exponent in the second changes by the inverse fourth power of the same ratio, and the prefactor changes by its fourth power. Both losses vanish on the ordered limits, since by [the entrance delays](mean-gradients.md#a-consequence-on-the-november-sequence) both lengths are $\beta^{o(1)}$ and $\beta\sim(33/(4\pi^2))\log(1/a)$. The second term is then smaller than any fixed inverse power of $\beta$.

For nested enlargements the bound at the last admissible volume bounds the **sum** of the successive squared losses by orthogonality. This also applies when retaining the actual successive coarse observations as in [the Markov projection identity](blocking.md#what-changes-in-the-hierarchy). More generally any $H$ with $H^4\log\beta=o(\beta)$ works, including an increasing number of these first hierarchy steps. To see the latter, take the longest prefix with $H\le\beta^{1/5}$. Every fixed number of steps fits eventually. For the full tiling use $L=H$ (so each **open** cell has $H-1$ sites per side). The hierarchy products divide the native side. Use the final product for $L_{\ast}$ and keep its exceptions throughout. Only the first term of (7) is needed. The squared losses sum to at most $C_N q_j(L_{\ast} a)^2\|D_k\|^2/\ell^2$. With the longest prefix just described, $L_{\ast}\to\infty$ and $3/L_{\ast}+p_{L_{\ast}}\to0$ uniformly on the ordered tails.

For the slow projection $S_c=\mathbf1_{(0,c\beta a^2)}(A)$ and any gauge-invariant unit $f$, (6) gives
$\|(1-P_L)S_c f\|\le C_N\sqrt c\thinspace La$.
By duality the change in $\|S_c D_k\|$ on replacing $D_k$ by $P_LD_k$ is at most $C_N\sqrt c\thinspace La\thinspace \|D_k\|$. The change vanishes on the allowed lengths. More generally, for $r$ rounds with arbitrary offsets and side at most $L_{\ast}$, the cost is at most $C_N\sqrt{rc}\thinspace L_{\ast}a\thinspace \|D_k\|$ by the [orthogonal projection telescope](local-variance.md). Thus even $r=o((L_{\ast}a)^{-2})$ such rounds leave the slow projection unchanged in the limit. This conclusion needs no supremum bound on the slow trial.

**Remaining step.** The largest cells here still shrink in physical units. The argument gives no $L^2$ approximation by a function of $U_k$ alone. The regular cells in (6) leave an exterior and sparse exceptional information. Resampling or predicting that remaining information at successively larger scales without losing the physical rate is an additional problem. In particular (7) is not exponential decay in the resolvent depth $j$.

[chess]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=260
