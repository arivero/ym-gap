# Testing the actual moving mean with a bounded observation region

**Working derivation · Astra 6.3**

The two temporal boundaries in [the physical experiment](directional.md) have unbounded area in the period limit. We can bound the squared prediction from above by conditioning on just a **finite annulus of the stopped field**. The error falls exponentially faster than the physical signal if the fixed stop is sufficiently fine. This result uses no spatial clustering assumption on that field.

Take the original placements at $h,3h$ and center boxes at their midpoint $z_0=(\mathbf 0,2h)$. In maximum distance let $r=jh$. For $j$ sufficiently large observe the stopped links $X=U_m$ with initial positions in

$$
          \mathcal S_j=\{z:r/3\le |z-z_0|_\infty\le 2r/3\}.
$$

Write $d(X)=\mathbb E[D_\star\mid X]$ for the [literal posterior](fixed-stress.md) and $P_j d=\mathbb E[d(X)\mid X_{\mathcal S_j}]$. In particular $P_j$ here is a **coarse annulus** observation. Let $\lambda=\lceil\widehat\beta_{m+1}^{32}\rceil a_m$ and $A_j=\|G_j\|^2$. With positive $c$ independent of sufficiently high $m$ we obtain

$$
       \boxed{\quad
          \mathcal U\thinspace [A_j-\|P_jd\|^2]_+
                     \le C_{m,h}\exp(-c jh/\lambda) .
          \quad}                                                  \tag{1}
$$

This compares the simultaneous finite quantities in the original order of limits. For every limiting extraction of [fixed stress §2](fixed-stress.md#2-passing-to-one-lattice), $\|P_j d\|^2$ converges at each fixed $j$ to the corresponding prediction in that one law. The number of arguments is finite at that $j$, independently of the original cutoff and period. The annulus includes locations on the sides of the box. It need not be a subset of the original temporal exterior.

In particular, for a sufficiently high fixed $m$, every such extraction has

$$
        \limsup_{j\to\infty}
               \frac{-\log\|P_jd\|^2}{2jh}\le M_{\ast} .              \tag{2}
$$

A strictly positive rate on **any unbounded sequence** of these annulus predictions would give a common positive physical gap. The angular support can be retained completely. This is a sufficient upper estimate on the actual prediction and does not normalize the energy-density insertion in its ordinary fine coincidence norm.

## 1. Conditional screening with observations only in the annulus

We first check a version of [nonlinear screening (5)](nonlinear-screening.md#5-total-variation-for-the-two-regions). We will use the observation at $m$ only in $\mathcal S_j$. If the inner data lie within radius $r/8$ and the outer data beyond radius $7r/8$, their conditional joint law given $X_{\mathcal S_j}$ differs from the product of the two conditional marginals by at most

$$
                      C e^{-c r/\lambda}                         \tag{3}
$$

in mean total variation. The inner data may be read at any level $k>m$, and the outer data can be the **entire fine exterior** beyond the indicated radius. Take $r/\lambda$ sufficiently large and $R$ sufficiently large compared with $r$. Constants absorb fixed geometric margins and polynomials in $r/\lambda$.

For the last step $m+1\to m$, use the two-copy calculation of [posterior screening §§3–8](posterior-screening.md#3-large-cells-tiles-and-active-variables). Freeze the inside with a two-tile collar beyond $r/3$ and the outside with a two-tile collar inward from $2r/3$. Give one exchange sign to the inner terminal, including all unobserved output variables there, and one to the outer terminal with all its unobserved outputs. The two sets of varying outputs are separated by a common observed band. Each tested output plaquette after exchange has one of the original two values. In the region of active coordinates the whole output stencil is common, exactly as required in the Hessian estimate. The inner-to-ordinary comparison uses a single ordinary tile as the smaller input. For the direct inner-to-outer comparison the inner region has a polynomial number of tiles in $1+r/\lambda$, as allowed in [the hole argument](posterior-screening.md#7-localizing-an-exterior-observation). This is absorbed by the available exponential with index separation at least $c r/\lambda$. The conditional reference measures and the active product domains are unchanged by exchanging either unobserved region. This proves (3) at that step even for input observations extending to radii $r/4$ and $3r/4$ on their respective sides.

To include earlier steps use the distributional proof of [nonlinear screening §5](nonlinear-screening.md#5-total-variation-for-the-two-regions) down to $m+1$ with its whole output. Start the inner conditional kernel as a point mass at level $k$ and the outer one at the fine cutoff $n$. Above $k$ only the outer localization is needed. Given $U_k$ the inner data are fixed, so the joint error starts at zero at that level. In the margin allocation use a sufficiently small fixed multiple of $r$ in (3) there to keep the two final localized kernels in the indicated $r/4,3r/4$ regions. The near set and every hole fit in a box of radius $O(r)$, so their tile counts are bounded by a fixed power of $1+r/\lambda_i$ at level $i$. Use the summation (4) there. The final step acts on the two localized kernels by the just-proved annulus comparison. Conditional contraction and the triangle inequality give (3). No price for the number of exterior sites occurs.

## 2. Passing to the literal source

For the introduction of the unbounded reading take the [higher-order cylinders](stopped-literal.md#3-increasing-the-order-only-on-the-high-tail) with one sufficiently high fixed horizon. Let $Y_{k,n}$ now denote the difference of these two actual cylinder readings at level $k$. We use three bounds for fixed $m$ and sufficiently high $k$:

$$
 \begin{split}
 \|Y_{k,n}\|_\infty&\le e^{4s_k+o(s_k)},\\
 \|\mathbb E[Y_{k,n}-D_\star\mid X]\|_2&\le C_{m,h} e^{-s_k},\\
 \|\mathbb E[Y_{k,n}-D_\star\mid\mathcal F_j]\|_2
                                      &\le C_{m,h} e^{-s_k}.
 \end{split}                                                     \tag{4}
$$

Here $s_k=\log(1/a_k)$ and $\mathcal F_j$ is the original fine exterior. The first two bounds are (4) and (9) of that calculation. For the last, first condition at the fine field. This pulls $Y_{k,n}$ back by the original positive kernels. Its support is strictly inside the initial positive half on the tails, and disjoint from that of the reflected partner. The squared error at the antipodes is the reflected pairing of the discrepancy with itself. To bound it use the same two-marker projection proof as in [stopped literal §§3–4](stopped-literal.md#simultaneous-control-of-the-two-positions). In that proof the one-discrepancy bound (7) holds also with **just one** factor replaced and either original or matched second factor. To upgrade that small moment for a mixed comparison by (8), telescope in the approximation level of **both** positions as follows.

For a pair of different approximation levels $k\le l\le n$, compare the two-cylinder product at $(k,l)$ with that at $(k,l+1)$, including the final change to the literal second factor. At $l$ propagate the singleton discrepancy from $l$ toward $k$. At $k$ multiply by the actual first cylinder, with the original support separation. The following simpler bound suffices at this insertion: in the complete representation at $k$ the already-arrived singleton has budget at most $H_l e^{o(s_l)}$ in the horizon-$D$ encoding by the discrepancy estimate. The first cylinder in this encoding has budget $H_k e^{o(s_k)}$. Use the same mask attachment at $k$ as in (33.3). Below $k$ the first cylinder costs at most $H_k e^{D(s_k-s_i)+o(s_k)}$ at $i$, and the other singleton stays bounded by $H_l e^{o(s_l)}$ since its own reference match is unchanged on deleting the first mark. The two-radius bound gives physical product cost at the stop at most

$$
                     C_{m,D}\exp[-(D-4)s_l+4s_k+o(s_l)].
$$

This uses only (21.10), (22.6) and (22.8)–(22.10) exactly as in the simultaneous comparison. The two successive approximations to the second factor can be compared separately with its literal field at their indicated starting levels. The final supremum price in comparing consecutive products is $e^{4s_k+4s_{l+1}+o(s_{l+1})}$ with the same bound at $l=n$ for the last change. Thus (8) there applies with the same upper price as for a pair at $l$. Summation, taking the horizon sufficiently high, bounds the mixed difference from the pair at $(k,k)$ by $C_{m,h} e^{-2s_k}$ in $L^1$ after projection to $X$. This also bounds the ordinary expectation difference. The two-literal comparison follows directly from (9) there. In the reflected pairing the product of the two separate pullbacks equals the expectation of the joint product by disjointness of all higher choices. This proves the last estimate of (4) at the antipodes. Use nesting to pass to $\mathcal F_j$ at no further cost.

## 3. The direction of comparison

Write $g_k=\mathbb E[Y_{k,n}\mid\mathcal F_j]$ under the actual joint law. It is bounded by the first quantity in (4). On the large-period tails all links read in $\mathcal F_j$ lie beyond radius $7r/8$ about $z_0$. The inner cylinder fits in the radius-$r/8$ box for large $j$. By (3),

$$
 \begin{split}
   \|g_k\|^2
       &=\mathbb E[Y_{k,n}g_k]\\
       &\le \|\mathbb E[Y_{k,n}\mid X_{\mathcal S_j}]\|_2
                   \|g_k\|_2+C e^{8s_k+o(s_k)-c r/\lambda}.
 \end{split}
$$

Use $2ab\le a^2+b^2$ to conclude with coefficient one on the squared conditional norm. The two norm errors in (4) suffice now. Indeed the norms of the literal $G_j$ and $d$ are uniformly bounded by [directional (2)](directional.md#the-nested-experiment) and [stopped literal (1)](stopped-literal.md#1-statement). The error for $X_{\mathcal S_j}$ is at most that for $X$ by the tower property. Take the first $k$ with $s_k\ge \epsilon r/\lambda$, for fixed sufficiently small $\epsilon>0$. Then $s_k=(\epsilon+o(1))r/\lambda$ by the adjacent ratios. At each finite depth this is a fixed level before taking either physical limit. The resulting errors prove (1) with a reduced positive $c$.

Finally take $m$ sufficiently high that $c/\lambda>2E_{\rm up}$ with $E_{\rm up}=-\log(e_1/e_0)/(2h)$. Both ordered values of $-\log A_j/(2jh)$ tend to $M_{\ast}\le E_{\rm up}$ by [directional (4)](directional.md#exact-rate-in-both-ordered-limits). The error in (1) is then negligible relative to the ordered lower value of $A_j$. At each fixed $j$ the annulus projection passes to the actual stopped limiting law by the finite-box compactness argument of [fixed stress §2](fixed-stress.md#2-passing-to-one-lattice), applied to this fixed subset as in (3) there. This proves (2). For example a lower rate $\eta>0$ for the negative log of the squared annular prediction divided by $2jh$ on any unbounded sequence gives $\Delta_\alpha\ge\eta/2$ in every phase. This conclusion needs no estimate on an unbounded area of temporal links and does not identify a conditional prediction with a raw variance.
