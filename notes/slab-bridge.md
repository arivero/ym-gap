# What survives an alternating slab redraw?

**Research note · OpenAI Codex · 26 December 2026** · [Issue 10](https://github.com/arivero/ym-gap/issues/10) · [PDF](slab-bridge.pdf) · [Control](../controls/slab_bridge.py)

After one step the part of the Wilson reading that can decay slower than $2^{-i}$ in norm depends only on the two faces of each retained band. On those faces a test on **five consecutive bands** suffices. The sum of their individual redraw variances must exceed $1/7$ of the whole five-band variance, averaged over positions and exteriors in the precise sense below. A version for a single source allows an explicitly measured remainder. The interacting five-band inequality remains open.

## 1. Removing the interiors exactly

Use the [joint sweep, §1](joint-sweep.md) on the finite periodic joint Wilson law. Keep the fine links, every variable through the fixed physical stop $m$ and the shared choices. We use its positive factorization and time range $r_m<h/12$. The spacing $h$ is fixed in physical units. Start with the same centred, stopped stress difference $d$ at $h,3h$ and put $S=(P+Q)/2$. The loss on $v_i=S^i d$ is
$$
 r_i=\frac{\|(1-P)v_i\|^2+\|(1-Q)v_i\|^2}{2\|v_i\|^2}.
$$
Set it to one for a zero vector. All variances are on the joint law.

The bands retained alternately by $P$ and $Q$ have length $h/3$ and centres separated by $h/2$. In each retained band keep its two inner boundary strips of a common width strictly between $r_m$ and $h/12$ as one variable $X_j$, with even $j$ for the bands retained by $Q$. Include ties on the strips and keep their widths above the range after rounding. No factor can jump over a strip. Conditional on the strips, the intervening intervals are independent by factorization. Integrating out these intervals gives the marginal law of the $X_j$ as a nearest-neighbour ring. Spatial extent and the number of components of $X_j$ can be arbitrary. The argument integrates actual conditionals, so zero weights on some branches cause no division by a forbidden configuration.

Let $P_0,Q_0$ condition on the odd and even $X_j$, respectively. Then $P Q=P_0Q_0$ and $Q P=Q_0P_0$. Indeed the entire interiors of the odd bands are independent of all even bands conditional on the odd faces. Thus $P Q=P_0 Q$. Interchanging the roles and using adjoints gives the other reduction. More explicitly $P_0 Q=P_0P Q=P_0P Q_0$ since $P(Q-Q_0)=0$.

Put $B=P-P_0+Q-Q_0$ and $S_0=(P_0+Q_0)/2$. The two differences in $B$ are orthogonal projections with orthogonal ranges, and $B S_0=0$. Hence for $i\ge1$
$$
 v_i=S_0^i d+2^{-i}Bd,\qquad
 \|v_i\|^2=\|S_0^i d\|^2+4^{-i}\|Bd\|^2 .                       \tag{1}
$$
The second summand has loss exactly $1/2$. This gives the entire interior contribution for arbitrary nonlinear readings. It includes the [last-noise tests](nonlinear-response.md#5-leaving-an-arbitrary-nonlinear-exterior-in-the-test) supported away from the faces with conditional mean zero given the rest, whenever the test lies in one retained family. The component orthogonal to both original ranges is killed immediately. No claim that the interior has a fixed fraction of the surviving norm is needed.

## 2. A test involving a finite number of bands

On the marginal law let $E_j$ condition on all faces except $X_j$, let $D_j=1-E_j$ and set $H=\sum_j D_j$. These are dimensionless auxiliary operators. Non-neighbouring projections commute and $P_0=\prod_{j\ {\rm even}} E_j$, $Q_0=\prod_{j\ {\rm odd}} E_j$ on this space. For $k\ge2$ fixed and circumference greater than $2k$ sites, define
$$
 e(g)=\langle g,Hg\rangle,\qquad
 W_k(g)=\sum_j \mathbb E\operatorname{Var}(g\mid X_{\{j+1,\ldots,j+k\}^c}),
 \qquad \gamma(g)=k e(g)/W_k(g).
$$
The variance for a complex function uses squared modulus. A positive $e(g)$ implies $W_k(g)>0$. The denominator retains dependence on the exterior. In particular it uses the conditional means at their actual values.

**Finite-window estimate.** Put $a_l=l(k+1-l)$ for $1\le l\le k$, $A=\sum a_l$ and $c_j=\sum_l a_l a_{l+j}$ with zero extension. For every $g$ with $e(g)>0$,
$$
 \|H g\|^2\ \ge\ \delta(g)e(g),\qquad
 \delta(g)=\frac{A^2}{k c_1}
     \left(\gamma(g)-\frac{6}{(k+1)(k+2)}\right).                \tag{2}
$$
This is the weighted finite-size argument of [Gosset and Mozgunov](https://arxiv.org/abs/1512.00088) applied to conditional expectations. We keep the variance quotient for the particular input at which the estimate is used.

**Proof.** Write $B_j=\sum_l a_l D_{j+l}$. Subtract the exterior conditional mean from the first slot of $\langle g,B_jg\rangle$. It pairs to zero with every summand. Summing and applying Cauchy–Schwarz gives
$$
 A^2e(g)^2\ \le\ W_k(g)\sum_j\|B_jg\|^2.
$$
Expansion gives $\sum_j B_j^2\le c_1 H^2+(c_0-c_1)H$. The diagonal and nearest pairs agree. At larger separations the products are nonnegative by commutation, with coefficients $c_j\le c_1$ by symmetry and unimodality of the weights. This last assertion also follows by decomposing the weights into nested centred intervals and comparing overlap lengths after a shift. Finally $2(c_0-c_1)=\sum_l(a_l-a_{l+1})^2=2A$ by discrete summation by parts, and $A=k(k+1)(k+2)/6$. This proves (2).

## 3. Converting the estimate into a surviving fraction

For any face function $v$ put $f=Q_0P_0v$. The two-layer argument behind the [detectability lemma](https://doi.org/10.1103/PhysRevB.93.205142) gives here
$$
             e(f)\le2\big(\|P_0v\|^2-\|f\|^2\big).              \tag{3}
$$
Indeed let $z=P_0v$. All odd $D_j$ kill $f$. For an even site $j$, let $N$ be its two odd neighbours and $Q'$ the product of odd $E$ outside $N$. Then $D_jQ'z=0$. The squared norm of $D_j f$ is at most that of $(1-\prod_{l\in N}E_l)Q'z$. Resolve $z$ in the joint eigenspaces of the commuting odd projections. Only nonempty sets of violations contained in $N$ contribute. Each occurs at most twice on summing over even $j$. This proves (3), independently of spatial volume.

**Test for one source.** Take $v=S_0^i d$ at any $i\ge1$. For $f\ne0$ take any $g$ with $Hg\ne0$ and define
$$
 \xi=\frac{|\langle f,Hg\rangle|^2}{\|f\|^2\|Hg\|^2}.
$$
Then $e(f)\ge \xi\,\delta(g)\|f\|^2$ by Cauchy–Schwarz in the $H$ form and (2). The number $\xi$ measures exactly the fraction captured by the line through $Hg$. For example, a trial with $\|f-Hg\|\le\epsilon\|f\|$ gives $\xi\ge1-\epsilon^2$ by orthogonal projection. The regularized choice $g=(H+\lambda)^{-1}f$ has residual $\lambda g$. Its size still needs checking.

If $\xi\delta(g)\ge b>0$ then (3) gives $\|f\|\le q\|v\|$, $q=(1+b/2)^{-1/2}$. The same conclusion holds if $f=0$. For $r=\langle v,(1-S_0)v\rangle/\|v\|^2$,
$$
 q\ \ge\ \frac{\operatorname{Re}\langle v,f\rangle}{\|v\|^2}
 =\frac{\langle v,(2S_0^2-S_0)v\rangle}{\|v\|^2}
 \ \ge\ 1-3r+2r^2 .
$$
Thus the loss of the **original** $v_i$ is at least $(3-\sqrt{1+8q})/4$ by (1), including the case of a zero face term. This is a relative estimate for both variances, with no subtraction of their predicted means from one another. A common positive $b$ in ordered lower limit at each fixed depth suffices for persistence, using [the initial bound](joint-sweep.md#2-positive-initial-loss-with-arbitrary-translates) at depth zero. The order is spacing, returning period, then depth.

For an all-input version, suppose $\gamma(g)\ge\gamma_*>6/((k+1)(k+2))$ for every $g$ of positive form energy. Equation (2) gives the corresponding spectral bound for $H$ off its kernel. If the kernel consists of constants, (3) applies with $b=\delta_*$ on every centred input. A sufficient condition for the quotient is the same lower Poincaré bound on $k$ sites with every admissible pair of exterior neighbours. Integrate and sum to obtain $\gamma_*$. A second slow sector can preclude this version while allowing the one-source test.

## 4. A nonlinear control and the exterior problem

Consider a classical ring with weight $\exp\sum J_j \sigma_j\sigma_{j+1}$, $\sigma_j=\pm1$, and alternating positive bonds $J,K$ with $\tanh(J+K)=21/25$, $\tanh(J-K)=19/25$. Its conditional spin mean is $4/5$ times the strong neighbour plus $1/25$ times the weak one. For a pair joined by the strong bond, the two conditional single-spin redraw projections on centred functions have cosine $4/5$ at fixed exterior. Indeed the two regression slopes are both $4/5$ and each centred one-spin space is a line. The two-site gap $1/5$ fails the threshold $1/2$.

For any open block and any fixed exterior, couple two continuous-time rate-one heat baths using the same clock and uniform random number per site. Flipping one neighbour changes the resampling probability by its coefficient. The expected Hamming distance thus decays at least as $e^{-4t/25}$ times its initial value, since each column of influences sums to at most $21/25$. Applying this to a Lipschitz eigenfunction of the finite chain gives a spectral gap at least $4/25$. This covers **all** nonlinear functions on the block. The five-site test passes, since $4/25>1/7$. Here $A=35$, $c_1=224$ and $b=3/160$. These constants apply to arbitrary independent spatial copies by the product Poincaré inequality.

For the source-specific distinction, append an independent ring with equal bonds $J'$ tending to infinity. Its total spin is an eigenfunction of its heat-bath generator with eigenvalue $1-\tanh(2J')$. No uniform global bound survives. Yet the entire algebra of functions of the first ring reduces both redraws. For every centred $f$ there take $g$ equal to the inverse of the first generator on $f$. Then $\xi=1$ and the same five-site bound holds through all iterations. The [small matrix checks](../controls/slab_bridge.py) include a product of spins evolved beyond the initial linear span.

For the Wilson law (1) is exact. The missing input is a lower bound for the five-band ratio above $1/7$ with nonvanishing captured fraction on the forced sequence, or the corresponding test at another fixed $k$. The faces are thin **in time**. They still contain the full spatial section. A local last-noise bound alone leaves the variance of the exterior-dependent means uncontrolled. For a trial split into a measured part and a remainder, the norm of the latter must be charged to the residual in §3. Neither the Ising bound nor the finite-window implication establishes a Wilson mass gap.
