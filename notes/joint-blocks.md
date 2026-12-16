# Conditional variance given the actual blocked field and sparse exceptions

**Working calculation · Astra 6.3**

Consider the [joint history used to read the stress increment](matching.md), with fine level $n$, $a=a_n$ and $\beta=\beta_n$. There is a second way to control the pieces lost during the first blockings. In place of the complete set of cell faces in [the cell bound](good-cells.md), retain the actual noisy block field and a record of exceptional patches. No density of an intermediate marginal is divided by a signed expansion.

The estimate applies for **a growing number of steps** on the indicated November schedule. It does not reach a fixed physical scale. In particular removing the sparse record is an additional problem.

## Statement and parameters

Use fundamental $SU(3)$ and the diffusion metric $-\operatorname{tr}(XY)$, or a fixed fundamental $SU(N)$ in the local bounds. Use the allowed frame side $(2J_i+6)L_i$ rounded up to odd, fixed positive block penalty $\kappa$ and the fixed minimizing-branch tests of [§7.1][kernel]. Use the same choices throughout the history. Put

$$
 m=n-r,\qquad d_i=C_0(1+J_i)(1+L_i),\qquad
 D=\prod_{i=m+1}^n d_i .
$$

Here $r\ge1$ and $C_0$ is a sufficiently large fixed constant depending on the group and the permanent kernel choices. $D$ in this note is a dimensionless size bound, distinct from $D_k$ the increment. Assume $\beta/2\le\beta_i\le 2\beta$ for the steps used and $R/a_m>100D$. We shall verify these restrictions on the tails below. The large integer exponents are deliberately loose.

Write $W=U_m$. There is information $\mathcal B$ consisting of $W$, locations of failed local tests, and relative links in a buffer about those locations, for which

$$
 \boxed{\quad
 \mathbb E\operatorname{Var}(f(U_n)\mid\mathcal B)
       \le \frac{C D^{30}}{\beta}\thinspace \mathcal E(f) .\quad} \tag{1}
$$

This holds for every gauge-invariant form vector. No supremum norm of $f$ occurs. At any coordinate in the intervening fields the probability of being recorded in the buffer is at most

$$
 p_D=\min\{1,\ C D^{12}
             \exp[-c\beta D^{-200}+C(1+\log\beta)]\}. \tag{2}
$$

Here and below $c,C$ depend only on the fixed group and kernel choices. The estimate concerns expected density. In a torus of growing volume it need not be likely that the record is empty.

## 1. Independent integration coordinates on the joint law

Include the actual sampled frame and bond choices in each step and use the normalized noise of §7.1. In a region where every predictor being varied is on its minimizing branch the negative log density, apart from terms independent of the variables being varied, is

$$
 \beta_n\sum_p s((U_n)_p)
 +\kappa\sum_{i=m+1}^n\beta_i\sum_b
       s\negthinspace \left((U_{i-1})_b Q_{i,b}(U_i)^{-1}\right),
 \qquad s(V)=\frac{\|V-I\|_{\rm HS}^2}{2N}. \tag{3}
$$

The first sum counts bare plaquettes once. Only rows involving moving variables will be needed. No extra Wilson action is placed on any $U_i$ with $i<n$.

In every step choose internal coordinate-order trees as on [p. 38][kernel]. Set their links to one, starting with the finest step. This works **simultaneously**. At step $i$ use vertex transformations equal to one on the roots and extend them to every finer level by constancy on the intervening blocks. They preserve the trees already set to one and do not touch $U_{i-1}$ or any coarser variables. The predictors and all their shared choices transform covariantly. To check the measure, hold the old tree variables fixed. Each other link undergoes fixed left and right translations, preserving Haar. Gauge invariance drops the old tree variables, whose Haar integrals are one. This proves the product Haar convention on the remaining links, including when a gauge-invariant fine observable is inserted. One may fix the tree orders for this change of variables, since they are integration choices.

Write $\mathscr L_i$ for the lift of a field at level $i-1$ that gives the identity inside each block and copies the corresponding coarse link on each crossing. Use

$$
 W^{(i)}=\mathscr L_i\cdots\mathscr L_{m+1} W,\qquad
 Z_{i,e}=(U_i)_e(W^{(i)}_e)^{-1}
$$

on non-tree edges at every $i>m$. Tree entries remain one. At fixed $W$ these coordinates are independent Haar integration variables **before** applying the density. Crucially all lifts use $W$ alone. The observable $f$ depends only on the top variables and $W$. Write $a_{i,e}=\log Z_{i,e}$ when in the small chart.

## 2. Local tests and the small chart

Project each vertex and row anchor down the hierarchy to its level $m$ block root. Use maximum-norm distances there. Set $\delta=D^{-80}$. Flag the projected position of any relative link outside the exponential ball $|a_{i,e}|\le\delta$, and of any bottom plaquette of chord $\gt \delta$, where chord means $\|V-I\|_ {\rm HS}/\sqrt N$. Record the failed tests and all $Z_{i,e}$ whose projected sites are within $10D$ of a flag. Together with $W$ this is $\mathcal B$. All other relative links are called active. Record which links fail, even when several share one projected position. Conditional on the record the active logs range independently over the product of balls $|a_{i,e}|\le\delta$ as a domain. Only the density couples them. The constraints on the active coordinates are exactly those balls. Boundary equalities have measure zero by absolute continuity in Haar coordinates.

We give some details on constants since a fixed loss at every step could change the limit.

* A row at step $i$ reads a patch of native side at most $C(1+J_i)(1+L_i)$, including every path on either branch and every site or bond test. The internal trees and the elementary curls fit the same bound. In the local estimates below a descent or ascent uses only a bounded number of such patches per traversed level. Projecting the combined patches to level $m$ gives radius at most $D$ by taking $C_0$ large. More explicitly each native displacement projects to at most its length plus two under the iterated nearest-root map, so a bound is a fixed multiple of $\sum_i(1+J_i)(1+L_i)$ plus the root rounding allowances. The composite of odd centered partitions has the product side. Conversely a bottom box of radius $O(D)$ contains at most $C D^{10}$ sites, edges or rows over all its lifted levels, since in each direction the largest lifting factor is $\prod L_i\le D$ and $r\le D$. These same counts bound overlap when summing a local estimate over all possible central edges.
* In such a neighborhood of an active coordinate, extend the bottom box to radius $2D$. All bottom plaquettes there are small. A coordinate tree from a corner puts its links at distance at most $CD\delta$ from the identity by sliding the last step along the ordered path. Extend this gauge constantly up the blocks. The relative logs transform by conjugation and consequently all required fields now lie within $CD\delta$ of one. This is a fixed change of frame for the local estimate. Different central edges may use different frames.
* For clarity about uniformity of the predictor calculus, put $l=(1+J_i)(1+L_i)$. In a logarithmic ball of radius $c/l$ every path of the predictor has length at most $Cl$ and is close to one. The first and second derivatives of a path product in link supremum norms cost at most $Cl$ and $Cl^2$, by the product rule. The minimizing tests then hold for sufficiently small $c$. The rooted minimizing frame and bond mean have the same derivative orders, with fixed group constants. To see the absence of a patch-volume factor, use the uniformly centered frame equation of [§8.7.2 and Lemma 9.2, (9.12)][frame]. On the mean-zero log space multiply the projected frame gradient by half the patch size. Its frame derivative is the identity at zero. Each row is an average over partners and orders, with the mean-zero projection of supremum norm at most two. Thus its first frame derivative changes by at most $C(\|\zeta\|_ \infty+l\|A\|_ \infty)$ for frame and input logs $\zeta,A$, and second derivatives with zero, one or two input slots cost respectively $C,Cl,Cl^2$. The inverse is bounded by two on a smaller ball. Implicit differentiation gives the claimed bounds, also after normalizing by the root frame. The bond equation has fixed dimension, a positive identity Hessian in normalized coordinates at coincident samples, and weights of sum one. The same differentiation applies. This argument uses the unscaled group chart and path lengths, without a uniformity claim about unrelated stage constants.

Consequently any row depending on an active variable lies entirely on deterministic minimizing branches, throughout the convex domain. This includes rows with active **output** and frozen input. A site choice shared with another row is either deterministic where varied, with its likelihood one, or it is fixed as a rule of the frozen data. Any remaining sums over nondeterministic shared outcomes and their likelihoods can therefore be integrated into an active-independent factor. This justifies (3) for the conditional density. No differentiation across the sampling thresholds is needed.

## 3. Coercivity from the fine curls and the measured discrepancies

First work at the identity. Write $w_i$ for variations of the independent logs, extended by zero to every inactive or tree coordinate. Set $w_m=0$. Let $R_i$ be the derivative of the **rooted** predictor at identity and $d$ the native linear curl on links. The derivative on gradients is the coarse gradient of the root values by gauge covariance, as also checked in [§8.7.2, p. 73][frame]. In the following local inequalities maxima on the right use only the enlarged patch just described. On tangent fields the lift copies on crossings and is zero internally. We have

$$
 \begin{split}
 |w_i(e)-(\mathscr L_i R_i w_i)(e)|
      &\le d_i^3 \max |d w_i|,\\
 |d R_i w_i|&\le d_i^3 \max |d w_i| .
 \end{split} \tag{4}
$$

For a proof subtract a gradient on a rectangular patch, obtained by summing $w_i$ along coordinate paths from a corner. The remainder is bounded in supremum norm by $Cl\max|d w_i|$, by the elementary step slide. On an internal edge, the gradient contribution is controlled by the remainder along the tree path joining its ends since the original field is zero on tree links. On a crossing edge use the path from root to root through the edge, of length at most $8L_i+1$. The sum of $w_i$ on that path is exactly $w_i(e)$. The predictor gives the identical difference of root values on the gradient. Its derivative costs at most $Cl$ on the remainder. For the second inequality take the four predictors on one common patch. The coarse gradient part has zero curl. This proves (4).

Denote the maximal size of the local flat rows

$$
 d w_n,\qquad R_i w_i-w_{i-1}\quad(m<i\le n)
$$

by $T$. Since $d w_{i-1}=d R_i w_i-d(R_i w_i-w_{i-1})$, all required intermediate curls are bounded by $D^4 T$ by iteration of (4), absorbing the four edge terms at each step. Next bound each edge by the value on its coarser crossing, if any, plus $(1+d_i^3D^4)T$. Iterating to $w_m=0$ gives $|w_i(e)|\le D^8 T$, since the step coefficients sum to at most $D^8$ for large $C_0$. Only the crossing chain is followed in this last iteration. The curl recursion can branch, but each branch traverses at most $r$ steps. Their domains lie inside the neighborhood of §2.

At a general point of the conditional domain let $H_\alpha$ be a plaquette product or a noise mismatch matrix in (3). In the local gauge of §2, the differential of each relevant row differs from its flat counterpart (up to the sign of a mismatch) by at most $C D^5\delta$ times the largest local variation. Also

$$
 |H_\alpha-I|_{\rm HS}\le C D^3\delta,\qquad
 |D^2 H_\alpha[w,w]|_{\rm HS}\le C D^3\max_{\rm local}|w|^2 .
$$

These loose powers follow from the first two predictor bounds and the product and chart rules, since all needed input logs and background lifts are $O(D\delta)$. The matrix norm of the actual differential is gauge invariant. Rows with no varying input have differential zero and are omitted, so the estimate never takes derivatives of a frozen branch. Apply the local flat bound at each active edge, then square and sum using the $CD^{10}$ overlap bound. It gives

$$
 \|w\|^2\le C D^{26}\sum_\alpha |D H_\alpha[w]|_{\rm HS}^2
               + C D^{36}\delta^2\|w\|^2 .
$$

The last coefficient is less than $1/2$ for the chosen constants. Differentiating $s$ as a squared chord now gives a lower potential Hessian bound

$$
 \beta\big(cD^{-26}-CD^{16}\delta\big)\|w\|^2
       \ge c'\beta D^{-30}\|w\|^2 . \tag{5}
$$

The second term uses the residual times the second derivative, the same overlap count, and the coupling bands. The log Haar factors add nonnegative curvature on these small balls by [the chart argument](good-cells.md#3-coercivity-on-that-domain). That argument's Neumann inequality on a convex domain proves (1) after integration. The coordinate gradient of a fine gauge-invariant $f$ costs at most its original link gradient because only the fine coordinates enter it, the exponential differential contracts and fixed changes of frame are isometries. Approximation by smooth gauge-invariant functions extends the inequality to the form domain.

## 4. How often the buffer is needed

Test a bottom neighborhood large enough to contain the $10D$ buffer around a specified position and every ancestor patch used to determine its flags. An additional $O(D)$ in bottom radius suffices. Suppose every bare plaquette there and every realized bond-noise matrix in the required layers has chord at most $t=D^{-100}$. We show no record is required at that position.

Choose an axial gauge on the fine box, whose side is at most $CD^2$. All its links then have chord at most $CD^2t$. Work on successively smaller patches with the margins of §2. If the input links have chord at most $v$, the predictor in this gauge is at most $Cl v$ from one by the small-chart bound, so the next field has chords at most $Cl v+t$. The gauge used at the next level is the inherited root gauge. Iteration costs at most $CD^4 t$ including the starting factor, within every small chart. When putting the trees to one, each extra change of frame is a product along a path of length at most $4L_i$. Its action on finer levels is constant per block. The changes from the successive tree operations therefore leave every required field within $CD^7 t$ of one, including $W$. In fact a level about to be tree fixed has not yet been changed by finer tree operations, and each later level contributes at most twice its maximal tree-path chord to an already fixed link. Comparison to the bottom lifts gives relative logs of order $CD^7t<\delta$. This calculation can be done in the preliminary axial gauge because the final tree-fixed relative links in different initial gauges are conjugate by bottom root transformations. Bottom plaquette chords are unchanged as well.

The bare plaquette tail is [the chessboard estimate (2)](good-cells.md#1-the-exceptional-set). For the noise, conditional on the predictor each bond has translated Haar density proportional to $e^{-\kappa\beta_i s}$. The normalization is bounded below by the mass of a ball of radius $c/\sqrt{\beta_i}$ times a fixed constant. This gives $C\exp[-c\beta t^2+C(1+\log\beta)]$ per test. Summing over the enlarged patch proves (2). The bound needs no independence between levels.

## 5. Error on the measured functions

The [plateau estimates](mean-gradients.md#a-consequence-on-the-november-sequence) imply $J_i^2\le\log L_i$ by (16.6) and $\log L_i=O((1+\log\log\widehat\beta_i)^2)$ by the entrance delays, for $\widehat\beta_i=\bar\beta+b\log(1/a_i)$. Thus for

$$
 r(1+\log\log\widehat\beta_n)^2=o(\log\widehat\beta_n)
$$

we have $D=\beta^{o(1)}$, the coupling comparisons by (4.1), and the box fits for large $n$ at each allowed $R$. For example take $r=\lfloor\sqrt{\log\widehat\beta_n}\rfloor$. The record probability is then at most $\exp[-\beta^{1-o(1)}]$. The number of links at the bottom relative to the fine count is $(a_n/a_m)^4$, tending to zero for this choice. The expected number of recorded relative links divided by the fine count also tends to zero, since the total number over all layers is bounded by a geometric series times the top count. Failed tests can be specified by their locations.

For $v_j=(1+\ell^2 A/(\beta a^2))^{-j}D_k$ and $j\ge1$, (1) yields

$$
 \|v_j-\mathbb E[v_j\mid\mathcal B]\|^2
 \le C D^{30}\frac{(2j-1)^{2j-1}}{(2j)^{2j}}
                    \frac{a^2}{\ell^2}\|D_k\|^2 .
$$

At two steps the displayed cost changes from $d_n^{30}$ to $d_n^{30}d_{n-1}^{30}$. The whole prefix pays only $\beta^{o(1)}a^2$ apart from the fixed reading and length factors. For an exact sum of consecutive squared losses fix the longest prefix first and keep its bottom and record throughout. Reveal in turn the intervening tree-fixed fields up to the fine level. These sigma algebras are nested and the last reveals the value of $v_j$. Orthogonality identifies the sum with the displayed squared loss. The separate records constructed for shorter prefixes need not be nested.

Write $P$ for conditioning on $\mathcal B$ in the joint space, and $\iota$ for embedding a scalar fine function there. For $S_c=\mathbf1_{(0,c\beta a^2)}(A)$ on gauge-invariant functions,

$$
 \|(1-P)\iota S_c\|\le C\sqrt c\thinspace  D^{15}a .
$$

By duality replacing $D_k$ with $\iota^{\ast}P\iota D_k$ costs at most $C\sqrt c\thinspace D^{15}a\|D_k\|$ on this projection. The adjoint averages given the fine field. A gauge average may be taken on return to fine functions. Thus this result is about the specific overlap as well as forced resolvents.

**Remaining limitation.** Keeping the record and $W$ is stronger conditioning than keeping $W$ alone. The density in (2) is small but the number of exceptions can grow with the torus. Also $a_m=a\prod L_i=a\thinspace \beta^{o(1)}$ on this prefix, still microscopic. The pointwise convex calculation does not justify restarting it with the marginal of $W$ treated as a Wilson action. One needs an estimate on how the remaining mean changes under further blocking, including the contribution carried by the exceptional information.

[kernel]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=37
[frame]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=71
