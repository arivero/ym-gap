# Two antipodal layers of Wilson plaquettes and a sufficient gap bound

*OpenAI Codex · 28 December 2026* · [PDF](antipodal-layers.pdf) · [LaTeX source](antipodal-layers.tex)

**What would suffice at the microscopic level?** We give several routes to the same numerical threshold in the Wilson box of temporal size $T$ and three spatial sides $2T$. Each route involves actual positive plaquette weights or ordinary transfer traces. The missing result is a sufficiently small upper estimate at a physical T as the cutoff is removed on the original isotropic history.

For example, write $Z_k$ for the unsourced transfer trace with k time steps at fixed spatial lattice, and $n=T/a$. If
$$
 \liminf_R\liminf_a\ \sup_{k\ge n}
       k^2\left(\frac{Z_{k-1}Z_{k+1}}{Z_k^2}-1\right)
       \ \le\ 0.3306747525\ldots ,
$$
with the exact constant in Part III, then the [one-box theorem](https://github.com/arivero/ym-gap/blob/54f1d4b37b2bc7c2791aa05a5fed99bad7aa4a09/notes/box-purity.md) would give a physical gap at least $1/(5T)$ in the selected phases under its stated hypotheses. The number is sharp for this test in the general class of positive trace spectra with a simple leading level. We give an exact finite-n version and explain the role of the order of limits.

* Part I uses two modified layers in a doubled Wilson system. It also gives an explicit bound at strong gauge coupling.
* Part II uses only ordinary boxes. One can control a third-moment ratio along a coupling path or test successive doubled periods at one coupling. A near-degenerate neutral multiplet explains the need for branch control.
* Part III derives the adjacent-period criterion and expresses its required upper bound through local anisotropic layers.
* Part IV compares a pair of whole-layer binary choices. It gives the shortest interpolation length and an exchange-label correlation target of $1/39$.

The geometry and gap implication use the exchange and enlargement results credited in the [source account of box purity](https://github.com/arivero/ym-gap/blob/54f1d4b37b2bc7c2791aa05a5fed99bad7aa4a09/notes/box-purity.md), in particular Ernest Yeung's mathphysics project, YM-R13 on exchange, YM-R112 and YM-R119 on small boxes, YM-R134 and YM-R134L on enlargement, and YM-R127 on periods. We derive the measurement inequalities here. The finite-group and purely electric controls use separate actions. They do not prove the physical Wilson estimate. Equation numbers within Parts I, II and III are local to the part.

## I. An exchange test with two layers

### 1. The input shifts from the spectrum to a connected action response

Take the ordinary four-dimensional $SU(3)$ Wilson action under the [one-box hypotheses and enlargement theorem, §§2–3](https://github.com/arivero/ym-gap/blob/54f1d4b37b2bc7c2791aa05a5fed99bad7aa4a09/notes/box-purity.md). Fix one admissible physical T. Work on the box of size $(n,2n,2n,2n)$ in lattice units with $n=T/a=2L$ even, with the **unchanged coupling of the returning cube**. Denote by $d$ the endpoint-exchange deficit of the two opposite slices. The cited theorem, based on the endpoint exchange and enlargement work in Ernest Yeung's mathphysics project credited there, gives $\Delta_\alpha\ge1/(5T)$ in all selected phases if $\liminf_R\liminf_a d\le1/20$. This also excludes positive spin-two stress masses below $1/(5T)$. It does not need the differentiated stress matching of the recent midpoint criterion. We use this route to seek a primitive estimate on the actual local action.

**Two copies and two changed layers.** Take two ordinary Wilson copies. Modify only the temporal plaquettes between times 0 and 1 and between L and L+1. On a modified layer with parameter $u\in[0,1]$ use four sets of Haar temporal links, one for each pair of lower and upper replica indices $i,j\in\{1,2\}$. A spatial link in lower copy i and its mate in upper copy j make a temporal plaquette $U_p^{ij}$ with the corresponding two temporal links of set ij. Put $w_p^{ij}=\operatorname{Re}\operatorname{tr}U_p^{ij}/3$ and give these plaquettes the weight
$$
 \exp\Big\{\beta\sum_{p}\left[u(w_p^{11}+w_p^{22})+(1-u)(w_p^{12}+w_p^{21})\right]\Big\}.
$$
The sum is over the $B=3(2n)^3$ spatial bonds. The additive action constant is independent of u. Spatial weights and all other layers are retained exactly. This is a local gauge-invariant action, invariant under separate site gauges on the two sheets. Its weights are strictly positive. Unused sets of links at an endpoint integrate to one.

Let $\mathcal Z(u,v)$ be the resulting integral with the two layer parameters u and v, and write
$$
 O_i=\beta\sum_{p\text{ in layer }i}(w_p^{11}+w_p^{22}-w_p^{12}-w_p^{21}),\qquad
 C(u,v)=\operatorname{Cov}_{u,v}(O_1,O_2).
$$
The index i on O labels the two changed layers. These are disjoint insertions. In particular $C=\partial_u\partial_v\log\mathcal Z$ with no contact term. No energy-density matching, absolute partition function, count cutoff or operator diagonalization is needed.

**Positive test.** At every regulator $C(u,u)\ge0$, and
$$
 \boxed{\quad d\ \le\ 2\left(\int_{1/2}^1\sqrt{C(u,u)}\,du\right)^2
            \ \le\ \int_{1/2}^1 C(u,u)\,du .\quad}                  \tag{1}
$$
Thus an upper estimate $1/20$ on the ordered lower limit of the final integral at a single T suffices for the stated physical gap. One can first integrate the square root to allow thin high peaks. The integration must precede the lower limits. No uniformity in the modified layer coupling may be inferred from pointwise limits.

**Proof.** Write $\mathsf T$ for the ordinary positive Wilson transfer, $P=\mathsf T\otimes\mathsf T$, S for exchange of the two copies and $B_u$ for one modified transfer with half spatial weights on the two ends. $B_u$ is self-adjoint by time reflection, commutes with S and obeys
$$
 B_1=P,\qquad B_{1-u}=B_u S,\qquad B_{1/2}(I-S)=0 .
$$
No operator positivity of $B_u$ is assumed. The independent temporal links for all four pairs are essential to these relations. In the Hilbert space of real Hilbert–Schmidt kernels set
$$
 X_u=P^{(L-1)/2} B_u P^{(L-1)/2},\qquad Y_u=X_u/\|X_u\|_{HS}.
$$
Trace cyclicity gives $\mathcal Z(u,v)=\operatorname{Tr}X_u X_v$, so
$$
 \langle Y_u,Y_v\rangle=\frac{\mathcal Z(u,v)}{\sqrt{\mathcal Z(u,u)\mathcal Z(v,v)}},
 \qquad \|Y'_u\|^2=C(u,u).
$$
At $u=1$, the normalized expectation of exchange is $\langle Y_1,Y_1S\rangle=\operatorname{Tr}\mathsf T^{2n}/(\operatorname{Tr}\mathsf T^n)^2=1-d$. With $\Pi_-=(I-S)/2$ on the right, $Y_{1/2}\Pi_-=0$ and $2\|Y_1\Pi_-\|^2=d$. Integrate the derivative and apply Cauchy. A slightly stronger version is $\arcsin\sqrt{d/2}\le\int\sqrt{C(u,u)}du$, by angular distance to the subspace even under exchange.

### 2. Removing changes confined to one side

The first estimate pays for movement of the even component of $Y_u$. It can be much larger than the desired transmission. A second estimate uses only two symmetric experiments at each u, one with the same and one with complementary cut couplings. It cancels this component to leading order without inserting an unknown partition function. Define
$$
 \begin{split}
 C_0&=C(u,u),\quad C_1=C(u,1-u),\quad
 \delta=\langle O_1\rangle_{u,1-u}-\langle O_1\rangle_{u,u},\\
 W&=C_1-\delta^2,\quad A=[C_0+W]_+,\quad D=[-W]_+ .
 \end{split}
$$
Then the following second regulator test is sufficient,
$$
 \boxed{\quad \sqrt d\le
 \int_{1/2}^1 \sqrt{A(u)}\exp\left(\int_u^1\sqrt{D(v)}\,dv\right)du .\quad}       \tag{2}
$$
One may replace W by $C_1$ throughout for a covariance-only version. More precisely this replacement yields another valid estimate, which can be compared with the first. All quantities are ordinary averages with positive Wilson weights. The cancellation is signed and errors on the two measured covariances must be controlled jointly.

For the proof put $z(u)=\sqrt2\|Y_u\Pi_-\|$ and $H(u)=\langle Y_u,Y_{1-u}\rangle=1-z(u)^2\in(0,1]$. At complementary couplings the two first derivatives of the logarithm of the normalized overlap are $\delta$ and $-\delta$ by symmetry. Its mixed derivative before taking the logarithm gives
$$
 \langle Y'_u,Y'_{1-u}\rangle=H W .
$$
The prime on $Y'_{1-u}$ refers to its own parameter. Since $Y'_{1-u}=-Y'_u S$, it follows that
$$
 |z'|^2\le 2\|Y'_u\Pi_-\|^2=C_0+(1-z^2)W\le A+Dz^2 .
$$
This holds almost everywhere, including the usual norm derivative bound at a zero. Thus $z'\le\sqrt A+\sqrt D z$ and $z(1/2)=0$, giving (2). The covariance-only replacement is justified by $H\ge0$. This proof avoids taking an absolute value of each local plaquette covariance before the two geometries have been compared.

### An exact signed comparison

There are useful direct estimates as well. At diagonal couplings let $H(u)$ and $\delta(u)$ be as in §2. Since $H'=2\delta H$ and $H(1/2)=1$,
$$
 -\log(1-d)=-2\int_{1/2}^1\delta(u)\,du
       =\frac12\int_0^1\int_0^1 C(u,v)\,du\,dv .
$$
For the last equality integrate the mixed log derivative over the square. The two diagonal corners both give $Z_n^2$ and the other corners both give $Z_{2n}$. The right side therefore has the sign required by the transfer overlap. Equivalently the last expression equals the integral of $C(u,v)+C(u,1-v)$ over $[1/2,1]^2$. The total is nonnegative, although a signed difference of expectations or an off-diagonal covariance can have either sign. An upper bound $\log(20/19)$ on either integrated expression is sufficient. The square-root lengths have the advantage that pointwise positivity is manifest in their diagonal term.

### 3. A direct, uniform strong gauge coupling test

An elementary estimate verifies the test on the full Wilson action at small positive plaquette coefficient $\beta=6/g^2$. No magnetic interaction is dropped. It gives a baseline for the defect method. [The occupation-count argument](https://github.com/arivero/ym-gap/blob/54f1d4b37b2bc7c2791aa05a5fed99bad7aa4a09/notes/count-walls.md) reaches larger bare coefficients by a different method.

Let $q=27\beta/2<1$ and $n\ge6$. For either pair of layer parameters,
$$
                  |C(u,v)|\le216\beta^2 B\frac{q^{L-1}}{1-q}.       \tag{3}
$$
Indeed, $w_p$ lies in $[-1/2,1]$. Changing one adjacent link alters the log conditional at a specified link by a function of oscillation at most $3\beta_p$ per shared plaquette. A likelihood ratio with log oscillation r has total variation at most $\tanh(r/4)\le r/4$ by optimizing the two endpoints of its range at mean one. The conditional influence matrix is dominated by the symmetric matrix with entries $\sum_{p\ni i,j}3\beta_p/4$ off the diagonal. Each row sums to at most $18\cdot3\beta/4$, since a spatial link sees six weighted plaquettes even at a cut and the additional temporal links have at most that total strength.

For completeness tilt the finite-volume law by $e^{s O_2}$ and couple single-link redraws using maximal couplings. In stationarity the mismatch vector obeys $p\le Jp+|s|\,\operatorname{osc} O_2$, with one coordinate oscillation per link. This follows by conditioning at a uniformly selected link. One may also time-average the coupled chain starting from its stationary marginals and use the same inequality in the limit. Iteration and division by $|s|$ bound the absolute covariance by $(\operatorname{osc} O_1)^T\sum_{k\ge0}J^k(\operatorname{osc} O_2)$. The first oscillation vector has sum at most $4B\cdot4\cdot3\beta/2=24B\beta$, and the second has maximum at most $9\beta$ since any temporal link enters at most six score terms and a spatial one at most two. The two supports are at least $L-1$ plaquette adjacencies apart. This proves (3). For example $n=48$ and $\beta=1/36$ give $d\le108\beta^2 B (3/8)^{23}/(1-3/8)<6\cdot10^{-5}$ by (1).

This is a fixed-cutoff control. The uniformity in volume and defect strengths is real, but the physical running trajectory has $\beta\to\infty$ and exceeds the contraction range. In particular (3) cannot simply be continued through $q=1$.

### 4. Leading transmission through both halves

At fixed n and $\beta\downarrow0$, (2) is asymptotically sharp including the multiplicity. Write $b=\beta/18$, $r=6(2n)^3$, $f(u)=u^4-(1-u)^4$. Then
$$
 \begin{split}
 \sqrt d&=\sqrt{2r}\,b^{4L}(1+O_n(\beta)),\\
 \int_{1/2}^1\sqrt{A(u)}\exp\Big(\int_u^1\sqrt{D(v)}dv\Big)du
 &=\sqrt{2r}\,b^{4L}(1+O_n(\beta)).
 \end{split}\tag{4}
$$
This compares with the independently derived [neutral tube coefficient](https://github.com/arivero/ym-gap/blob/54f1d4b37b2bc7c2791aa05a5fed99bad7aa4a09/notes/cube-zeros.md#1-the-first-unmatched-coefficient). The coefficient of d is $12(2n)^3 b^{4n}$. Here it has to arise in a projected derivative of the positive local action.

Normalize each elementary central convolution by its constant eigenvalue, since separate positive scalar factors depending on one parameter cancel in $Y_u$ and in mixed log derivatives. On a single cut the temporal-link integration gives a kernel on the two spatial slices. At coefficient $\beta u$ it has the uniform expansion
$$
 K_u(U,V)=1+(ub)^4\sum_{p\text{ spatial squares}}
 [\chi_p(U)\bar\chi_p(V)+\bar\chi_p(U)\chi_p(V)]+O_n(\beta^5).
$$
Here $\chi_p=\operatorname{tr} U_{\partial p}$. Expand in fundamental and conjugate characters and integrate the site gauges. A selected support needs a cycle, and at order four only oriented squares with elementary characters survive. The link Fourier multiplier in a fundamental representation is $\beta u/18+O(\beta^2)$. The Haar series at fixed size gives the same remainder order after one u derivative. This is the one-layer expansion used in [the slab calculation](https://github.com/arivero/ym-gap/blob/54f1d4b37b2bc7c2791aa05a5fed99bad7aa4a09/notes/slab-width.md#2-integrate-time-links-once).

The four independent sets of temporal links give the product of two direct $K_u$ and two crossed $K_{1-u}$ kernels before the unchanged magnetic factors. In the subspace odd under S the constant part drops out. Write Q for the rank-r projector onto $(\chi\otimes 1-1\otimes\chi)/\sqrt2$ for the oriented square characters. These are orthonormal. The direct sum of the two order-four terms restricts to Q and the crossed sum restricts to $-Q$. The unchanged magnetic half-weights commute with S and are $1+O_n(\beta)$ up to scalars. Hence
$$
 B_u\Pi_- =b^4 f(u) Q + O_{HS,n}(\beta^5),\qquad
 P\Pi_-=b^4 Q+O_{HS,n}(\beta^5).
$$
The first formula holds with one derivative as well. This cancellation is the reason for using the exchange-odd tangent.

To check the heat powers, the positive operator $P\Pi_-/b^4$ is within $O_n(\beta)$ of Q in operator norm. For any fixed positive power its restriction to the range of Q differs from the identity by $O_n(\beta)$ as a map into the full space. Indeed its spectral projection above $1/2$ differs from Q by that order by the resolvent identity on the contour about 1. On that projection the eigenvalues are $1+O_n(\beta)$ and on the complement the operator is bounded. Thus no differentiability of fractional powers at the zero eigenvalue is assumed. The normalization $\|X_u\|_{HS}=1+O_n(\beta)$ has derivative $O_n(\beta)$. It follows uniformly with one derivative that
$$
 Y_u\Pi_- = b^{4L}\big(f(u)Q+O_{HS,n}(\beta)\big).
$$
In particular $1-H=O_n(b^{8L})$ and $W=O_n(\beta^2)$ by boundedness of the scores divided by $\beta$. The identity in §2 now gives
$$
 C_0+W=2r b^{8L}\left[f'(u)^2+O_n(\beta)\right].
$$
The same leading term holds with $C_1$ since $H'=2H\delta$ gives $\delta=O_n(b^{8L})$. Since $f'(u)=4[u^3+(1-u)^3]\ge1$, the square root is uniform. Integrating uses $f(1)-f(1/2)=1$ and proves (4). This expansion is at fixed lattice size only.

### 5. What must survive cutoff removal, and an endpoint estimate uniform in the bulk coupling

**Order of limits.** At each returning $(a,R)$ use the exact finite-box laws at the unchanged bare coupling $\beta_{a,R}$, perform the defect integral and take the ordered $\liminf_R\liminf_a$ along the selected history. A small upper bound may be exhibited along nested realizing subsequences on which the original fixed physical word Gram entries still converge. The one-box theorem enlarges the transverse periods and the time circumference at the same regulator before passing to those entries. Its hypotheses on positive transfer, isotropy of the unmodified action, matching and phase support remain necessary. None of the auxiliary defects must have a continuum field interpretation or satisfy the isotropic enlargement estimate. Only the endpoint does. If $T$ is varied to seek a successful test, first take these limits at each fixed T and retain one successful finite T.

**A local criterion with a dimension check.** Write $O_i$ as a sum over the $N=(2n)^3$ spatial sites of scores including the three directions and $\beta$. If $\chi(u)=\sum_x\operatorname{Cov}_{u,u}(o_1(0),o_2(x))$, then $C_0=N\chi(u)\ge0$ exactly. Thus $\int\sqrt{N\chi(u)}du\le1/\sqrt{40}$ suffices. For example, an integrable common majorant $\sqrt{N\chi(u)}\le F_T(u)$ on a realizing family with $\int F_T\le1/\sqrt{40}$ works. For (2) it suffices to have $\int\sqrt A\le p$, $\int\sqrt D\le q$, $p e^q\le1/\sqrt{20}$. The integrals run from $1/2$ to 1. Add errors in these integrals before comparing. If $C_0$ peaks in thin intervals, the parameter can be changed monotonically at each cutoff. The square-root integral is invariant if the score includes the parameter derivative. Common domination after a rescaling of the intervals, or bounds on the omitted lengths in that metric, allow cutoff-uniform estimates without requiring pointwise uniformity.

**Obstruction.** A nonsingular estimate of naive dimension four for each separated bare score, including its normalization, would give $O(a^8)$ per covariance pair and $C_0=O_T(a^2)$. Uniformly integrable square-root bounds with this extra saving cannot hold for the entire interpolation at any fixed T in the nontrivial hierarchy. Otherwise $\mathcal L d=0$, so [the variable threshold of the one-box argument, (5)](https://github.com/arivero/ym-gap/blob/54f1d4b37b2bc7c2791aa05a5fed99bad7aa4a09/notes/box-purity.md#2-a-rate-as-a-function-of-one-measured-number) permits $w_0\downarrow0$, giving $\Delta_\alpha\ge[-\log w_0-3B(w_0)]/T\to\infty$ in all selected phases. This contradicts nonzero finite-energy support. The defect is a three-dimensional perturbation and can have singular response even when ordinary separated bulk insertions have canonical scaling. If $C_0\to0$ almost everywhere, a nonzero limiting square-root length then **requires** concentration. In that case $\int C_0$ cannot be bounded along a continuum extraction with this almost-everywhere convergence, by uniform integrability of $\sqrt{C_0}$ under such a bound. Do not rely solely on the second inequality of (1). The thermal quantity includes all neutral and center sectors. Near-degenerate vacua and a large thermal entropy at the chosen aspect ratio are genuine obstructions to a small d. A failure at one size does not settle the mass gap either way.

**A boundary layer that can be removed rigorously.** Change the path to hold both direct couplings equal to the full $\beta$ while adding the two crossed connections at coefficient $s\in[0,\beta]$. At $s=0$ the endpoint is the original pair and at $s=\beta$ the two upper copies are interchangeable. The same Gram proof gives $\sqrt d\le\sqrt2\int_0^\beta\sqrt{C_{\rm cr}(s,s)}ds$ using just the sum of crossed plaquettes as score. Here is a bound uniform in **all** other couplings, including arbitrarily large positive $\beta$.

For each crossed connection integrate its own temporal links exactly, at fixed spatial endpoint links. Its partition kernel is $K_s(U,V)$ as in the one-layer expansion with coefficient s. The two crossed scores in opposite layers are conditionally independent given the spatial links. Their cross covariance is exactly the covariance of the corresponding derivatives of the log kernels, with spatial links distributed by the full modified law. In particular no divergent one-layer variance of auxiliary temporal links survives. For $r=10^{-3}$, $0\le s\le r/2$, the spatial oscillation of $\partial_s\log K_s$ is at most
$$
                     20B s^3/r^4 .                              \tag{5}
$$
Indeed the connected deletion-ratio estimate of [slab width §2](https://github.com/arivero/ym-gap/blob/54f1d4b37b2bc7c2791aa05a5fed99bad7aa4a09/notes/slab-width.md#2-integrate-time-links-once) applies on the disk $|s|\le r$ since the Wilson coefficient multiplies a function of modulus at most one. Each edge deletion gives an analytic ratio within $1/21$ of 1, hence its log has modulus below one. Telescoping the B deletions bounds the entire log by B. Orders through three are independent of all spatial links, by Haar leaf removal on every acyclic support or by subtracting the one-link constant before expansion. Apply Cauchy to the difference of the logs for two assignments, and use $\sum_{k\ge4} k 2^{4-k}=10$ to get (5). This deliberately loose constant is independent of the endpoint distribution.

Two connections per layer and the variance bound by a quarter of the squared range now give
$$
          \int_0^{s_*}\sqrt{C_{\rm cr}(s,s)}ds
                   \le 5 B (s_*/r)^4,\qquad s_*\le r/2.          \tag{6}
$$
Thus any desired fixed small length $\epsilon$ can be budgeted independently of the cutoff over $0\le s\le r(\epsilon/(5B))^{1/4}$. In particular the portion $s=o(n^{-3/4})$ has vanishing cost. The controlled width uses the first nonconstant gauge loop of length four. A raw bound by the sum of the link score ranges would only allow $o(n^{-3})$. The endpoint estimate does not control the remaining interpolation. An estimate of the microscopic crossed-layer response for larger s, with its possible concentration, is now a specific unsolved target.

The method differs from the earlier finite table and from the two-cube log-pressure comparison. It asks for two *local action derivatives* on disjoint layers with the full interaction retained and a known bare normalization. Positive norm projection removes the even change which can overwhelm the first transmitted signal. There is no proof yet of sufficiently small integrated response on the continuum Wilson trajectory.

### 6. A nonzero lower bound in physical units

The obstruction to a vanishing integral has a quantitative version at the same fixed T. Let one selected phase have a known upper bound $m_{\rm up}$ on its gap. For instance, for a nonzero centered positive spectral reading $F$ with the ground part removed take
$$
 m_{\rm up}=h^{-1}\log[F(t)/F(t+h)]
$$
at fixed $h,t>0$. This is an upper bound by positivity even for an arbitrarily light hidden continuum. A finite upper bound suffices. For $w=\exp[-4-Tm_{\rm up}]$ one has $w<1/50$ and the function $B(w)$ in (5) of the one-box argument satisfies $3B(w)<4$. Indeed $\phi(w)\le2w$, $\phi'(w)=2(1-w)/[(1+w)(1+w^2)]>1.91$ and $w(1-2\log w)<0.18$ on this range. Therefore a deficit at most $2w/(1+w)^2$ in ordered lower limit would give $\Delta_\alpha>m_{\rm up}$ in every phase. It follows that
$$
 \mathcal L\int_{1/2}^1\sqrt{C(u,u)}du
     >\frac{\sqrt w}{1+w},\qquad
 \mathcal L\int_0^\beta\sqrt{C_{\rm cr}(s,s)}ds
     >\frac{\sqrt w}{1+w}.                                      \tag{7}
$$
This uses only (1) and the corresponding unprojected crossed-path inequality. Combining with (6), if $5 B(s_*/r)^4\le \sqrt w/[2(1+w)]$, the remaining crossed interval must carry at least half the lower bound. This holds even with arbitrary growth of the running bare coupling. It locates an unavoidable residual physical response beyond the first weak crossed connections. Choosing one T with an upper bound inside the available margin remains the task. Equation (7) is a lower bound at fixed aspect ratio, not a thermodynamic estimate as the spatial volume alone goes to infinity.

## II. Three ordinary periods and a choice of branch

At fixed spatial size use three ordinary time periods and the unmodified action. It suffices to bound the relative log-convexity excess by $9/361$ at the target coupling, and keep it strictly below $1/8$ along a connecting path from zero coupling. There is also a version at the returning coupling alone using time doublings. The branch condition matters because an almost degenerate invariant multiplet can have small log-convexity excess and a large exchange deficit.

### Three periods and a sharp barrier

Use exactly the $n=T/a$ even, spatial side $2n$, periodic $SU(3)$ Wilson setup of the [one-box criterion](https://github.com/arivero/ym-gap/blob/54f1d4b37b2bc7c2791aa05a5fed99bad7aa4a09/notes/box-purity.md). All probabilities here concern the **unsourced** transfer including every electric sector. At each bare coefficient $b$ let $Z_j(b)$ be the Wilson integral on $(jn,2n,2n,2n)$, $j=1,2,3$. Set
$$
 1+r(b)=\frac{Z_1 Z_3}{Z_2^2},\qquad
 p_i=\frac{\lambda_i^n}{\sum_k\lambda_k^n},\qquad
 P=\sum_i p_i^2=1-d,
$$
where $\lambda_i$ are the nonnegative one-step transfer eigenvalues. The ratio has equal total volumes above and below. A common shift of the transfer energy cancels. Unlike $P=Z_2/Z_1^2$, even an arbitrary common factor independent of the time length cancels in $1+r$. The decomposition into probabilities uses the actual transfer trace with multiplicities.

The excess $r=\sum p_i^3/P^2-1$ is the squared coefficient of variation of the random variable taking value $p_i$ with probability $p_i$. In particular $r\ge0$. More precisely
$$
 1-3P+2\sum_i p_i^3=6\sum_{i<j<k}p_i p_j p_k\ge0,
 \qquad
 \boxed{\ r\ge f(d)=\frac{d(1-2d)}{2(1-d)^2}.\ }                       \tag{1}
$$
This is the probability that three independent draws are distinct. Equality in the bound holds for ranks at most two. Further,
$$
 f'(d)=\frac{1-3d}{2(1-d)^3},\qquad f(1/3)=1/8,
 \qquad f(1/20)=9/361 .
$$
At $b=0$ the transfer has rank one. Both $d(b)$ and $r(b)$ are continuous by the finite lattice integrals. Therefore at the unchanged returning coefficient $b_*$,
$$
 \boxed{\quad \sup_{0\le b\le b_*} r(b)<1/8,\qquad
                   r(b_*)\le9/361
              \quad\Longrightarrow\quad d(b_*)\le1/20 .\quad}       \tag{2}
$$
In fact the path stays below $d=1/3$ by the first condition, where $f$ is increasing. On this branch $d\le[1+4r-\sqrt{1-8r}]/[4(1+r)]$. The weaker endpoint-only assumption $P(b_*)\ge 2/3$ also selects the branch, but requires an extra purity or trace estimate. For $r\le9/361$ the two possibilities without that selection are $d\le1/20$ and $d\ge18/37$.

The maximum barrier along the path requires control only to $1/8$, much looser than the endpoint condition. In the action convention with plaquette expectation $p_{jn}^{\rm plaq}$ at the indicated time length and fixed spatial sides, the exact derivative is
$$
 \frac{d}{db}\log(1+r)=6n(2n)^3
     [p_n^{\rm plaq}-4p_{2n}^{\rm plaq}+3p_{3n}^{\rm plaq}].
$$
If the bracket is nonnegative, the endpoint condition suffices. More generally an allowance on its negative part times $6n(2n)^3$, integrated along the path, strictly below $\log[(9/8)/(370/361)]$ suffices under the endpoint condition, by integrating backwards. This finite-volume sign is an additional gauge assumption. A low-temperature correction to the plaquette of one decaying exponential gives a positive bracket for $e^{-T E}<1/3$, but no such sign for the interacting model has been shown. A negative variation test is sensitive to a possible intermediate thermal reorganization. The endpoint bound itself can be obtained by integrating the same bracket from zero. The [existing thermal formula](https://github.com/arivero/ym-gap/blob/54f1d4b37b2bc7c2791aa05a5fed99bad7aa4a09/notes/box-thermal.md) instead integrates $p_n^{\rm plaq}-p_{2n}^{\rm plaq}$ directly for the purity. The new observable permits comparison at equal volume and is insensitive to an unknown common trace normalization. It is not guaranteed easier to estimate.

### Keeping the original coupling throughout

At fixed $b_*$ let $P_j,d_j,r_j$ denote purity, deficit and excess with basic time length $2^jn$ and the same three spatial sides $2n$. At every cutoff the top transfer eigenvalue is simple for the strictly positive gauge kernel. Thus $P_j\to1$ as $j\to\infty$. One sufficient condition is
$$
 r_0\le9/361,\qquad r_j<2/25\quad(j\ge1).                         \tag{3}
$$
To prove it, the probabilities at the doubled length are $p_i^2/P_j$. Hence
$$
 P_{j+1}=\frac{\sum_i p_i^4}{P_j^2}
       \le (1+r_j)\max_i p_i\le(1+r_j)\sqrt{P_j}.
$$
Every step in (3) satisfies $r_j<2/25=f(1/6)=f(4/9)$. Thus $d_j<1/6$ or $d_j>4/9$. The latter cannot jump to the former in one doubling, because $(27/25)\sqrt{5/9}<5/6$. It cannot persist to arbitrarily late times at a fixed cutoff. Consequently $d_0<1/6$ and (1) proves the target. An upper estimate on the late-time tail is necessary if only a finite number of ratios is measured.

For instance write $q_i=(\lambda_i/\lambda_0)^n$ for $i>0$. If $\sum_{i>0}q_i\le B$, $\max_{i>0}q_i\le e^{-\gamma T}$, the remaining mass before normalization at step $j$ is at most $B e^{-(2^j-1)\gamma T}$. Once this is $<1/11$, the deficit is $<1/6$ by the ground contribution alone. Stop there and propagate the branch choice backwards. A finite-volume gap suffices for this tail even if it is extremely small. The bounds must apply to the actual spatial torus and returning coupling, not a separately tuned cube. The [fixed-section trace comparison](https://github.com/arivero/ym-gap/blob/54f1d4b37b2bc7c2791aa05a5fed99bad7aa4a09/notes/stopped-purity.md) and [time-extension discussion](https://github.com/arivero/ym-gap/blob/54f1d4b37b2bc7c2791aa05a5fed99bad7aa4a09/notes/long-time-box.md) are relevant to such a transfer of bounds. No interchange of a cutoff limit with the infinite sequence of doublings is assumed.

### A dynamical form of the remaining estimate

At fixed regulator and spatial torus define $H=-a^{-1}\log\mathsf T$ on positive transfer eigenvalues, with arbitrary additive constant. In transfer time $t$ let $L(t)=\log\operatorname{Tr}e^{-tH}$. Then
$$
 \log(1+r)=L(T)+L(3T)-2L(2T)
 =\int_T^{3T}[T-|t-2T|]\,\operatorname{Var}_{t}(H)\,dt.             \tag{4}
$$
This follows by integrating $L''(t)=\operatorname{Var}_t(H)$ twice. At a finite cutoff this interpolation in time does not require a separate Wilson theory of noninteger length. Equivalently sum the discrete second differences of $L(ja)$ over $n<j<3n$ with weights $n-|j-2n|$. In a matched continuous-time description the variance is the covariance of two **separated**, spatially integrated total energy insertions at any nonzero separation inside the thermal circle, by conservation. A bare plaquette on one layer is not this Hamiltonian. For instance a bound $t^2\operatorname{Var}_t(H)\le C$ on this interval gives $\log(1+r)\le C\log(4/3)$. Equation (4) makes the required dynamical input a weighted heat capacity with a numerical budget. In (2) its maximum allowed integral is $\log(9/8)$ strictly along the path and $\log(370/361)$ at the endpoint. The bounds in (3) instead constrain the same heat capacity over successive dyadic intervals at fixed bare coupling.

### Why an oscillator count cannot give this estimate

For the unmodified vacuum box write $p_{\bf e}$ for the probabilities in the 27 electric classes and $P_{\bf e}$ for the conditional purities. Then $1-d=\sum_{\bf e}p_{\bf e}^2P_{\bf e}$. An independently bounded total charged probability $\alpha$ and neutral deficit $d_0^{\rm neutral}$ give $d\le1-(1-\alpha)^2(1-d_0^{\rm neutral})$. The same branch test applies directly to the trace restricted to zero electric class, using the character projection of [twisted purity](https://github.com/arivero/ym-gap/blob/54f1d4b37b2bc7c2791aa05a5fed99bad7aa4a09/notes/twisted-purity.md). The full unprojected tests (2) and (3) avoid any twist.

A lower bound on winding multiplicities and an upper bound on the winding edge favor greater charged weight. They do not upper bound that weight. A sufficient independent confinement input would be a **lower** energy $E_{\bf e}\ge c\sigma T$ above the neutral ground for every nonzero class and a corresponding excited-trace bound $\operatorname{Tr}_{\bf e}e^{-T(H-E_{\bf e})}\le B_{\bf e}$. Then $\alpha\le\sum_{{\bf e}\ne0}B_{\bf e}e^{-c\sigma T^2}$. Extra oscillator and transverse-momentum multiplicities enter $B_{\bf e}$. This would still leave the neutral test. The [four-Polyakov ratio, §8](https://github.com/arivero/qcdstring/blob/e44416c6c68c12f1833d8d7184c11d8eb93082a9/outputs/2025-where-the-flux-lives/common-displacement.md#8-four-static-pair-measurements-and-a-thermal-inequality) eliminates the bulk thermal factor on purpose. It describes the spectrum **with** sources. Neither that ratio nor the oscillator factor in the [winding comparison](https://github.com/arivero/qcdstring/blob/56aa7ae65c32956bfe6ea5ef4d3f5fa0a70a1dc8/outputs/2025-where-the-flux-lives/force-oscillators.md#iv-from-open-vibration-counts-to-a-bound-on-winding-energy) controls (4).

There is an exact obstruction even to using a single value of $r$ supplemented by perfect control of the charged sectors. Append a neutral spectator with eigenvalues $1,e^{-a\epsilon}$ and trivial center action to both vacuum and source spaces. All normalized source measurements and center probabilities are unchanged. Purity is multiplied by $(1+e^{-2T\epsilon})/(1+e^{-T\epsilon})^2\to1/2$, while the factor in $1+r$ tends to one as $T\epsilon\downarrow0$. This is a counterexample for the transfer observables alone, without claiming such a spectator exists in pure Yang–Mills theory. The continuity barrier or late-time anchor detects this ambiguity.

All criteria concern an ordinary Wilson family at one fixed physical $T$. To apply the cited one-box theorem take the ordered lower limits along the same returning family. One sufficient formulation uses the path bound at each selected cutoff and an endpoint upper limit $9/361$ along that extraction. Pointwise-in-coupling convergence does not control the path supremum. Likewise in the dyadic version every required size must be controlled together before passing to the cutoff limit. The physical Wilson inequality on either family is open. If verified, the theorem gives the same $1/(5T)$ conclusion for the selected phases as the exchange construction without integrating over a replica defect.

### A temperature route without interpolation in the bare coupling

Keep the *unchanged spatial box and action* at each finite regulator. Vary only the circumference, in integer multiples of the original T. Let $Z(t)$ denote the vacuum partition function of the Wilson transfer at time t. A multiplicative normalization per time slice cancels. Put
$$
 P(t)=\frac{Z(2t)}{Z(t)^2}=1-d(t),\qquad D(t)=-\log P(t),\qquad
 G(t)=\log\frac{Z(t)^2 Z(4t)}{Z(2t)^3}.
$$
The three circumferences have identical total time in numerator and denominator. Thus a common energy shift, bulk free energy and any constant trace normalization in $G$ drop out. For P use the actual transfer trace, without an extra constant multiplicity. Its leading eigenvalue is simple at finite positive Wilson coupling by strict positivity of the finite-box kernel.

Here P denotes purity. Write $p_i$ for the probabilities in the normalized transfer trace at t. Then $P(t)=\sum p_i^2$ increases to one as t increases, since $\log Z$ is convex and the largest eigenvalue is simple. At doubled time the probabilities are $p_i^2/P(t)$. In particular
$$
 G(t)=D(t)-D(2t)=\log\frac{\sum p_i^4}{(\sum p_i^2)^3},\qquad
 D(T)=\sum_{j\ge0}G(2^j T).
$$
All summands are nonnegative by trace convexity. This is an exact telescope at each regulator. It already gives a sufficient estimate by a summable majorant, without bounding the absolute vacuum energy.

**A sharp threshold for the largest reading.** In fact if
$$
 \boxed{\quad \sup_{j\ge0}
       \frac{Z(2^jT)^2 Z(2^{j+2}T)}{Z(2^{j+1}T)^3}
     < \frac{7210}{6859},\quad}
$$
then $d(T)<1/20$. The number is the sharp universal threshold for this maximum over positive trace spectra with a simple leading eigenvalue. No connected defect, trace tail estimate, or assumption about a companion at nonzero spatial momentum enters. All circumference doublings occur at the same finite regulator, before the continuum limits.

To prove this, the elementary inequality
$$
 P(t)^2-\sum_i p_i^4=2\sum_{i<j}p_i^2p_j^2
 \le 2\left(\sum_{i<j}p_i p_j\right)^2=\frac{(1-P(t))^2}{2}
$$
is sharp on two states. Write $D_0=-\log(19/20)$. If $D(T)\ge D_0$, take the **last** dyadic time t with $D(t)\ge D_0$. Such a time exists, even for an arbitrarily small splitting. At $D=D(t)$ the log reading obeys both bounds
$$
 G(t)>D-D_0,\qquad
 G(t)\ge D+\log[1-(e^D-1)^2/2]
$$
where the second is used only for $D\le2D_0$. Above that interval the first bound is at least $D_0$. On $[D_0,2D_0]$ the second right side increases strictly by differentiation. Its value at $D_0$ is $\log(7210/6859)$. This proves the assertion. For sharpness take a two-state trace at T with probabilities $(1\pm\sqrt{9/10})/2$. It has $D(T)=D_0$ and attains equality at T. At every later doubling the log reading is at most $D(2T)=-\log(1-1/722)$, strictly smaller. A threshold conclusion with non-strict inequalities follows in the same way. More generally one can replace $1/20$ by any nearby positive deficit and use the smooth strictly increasing branch of this formula.

The ordered lower limit of the **finite-regulator supremum** bounded by this threshold therefore suffices for the one-box conclusion. To pass to a non-strict limit apply the preceding argument with a slightly larger deficit, then let it decrease to $1/20$. The supremum cannot be interchanged with the cutoff limit. A two-state system with the excited gap tending to zero has $G(t)\to0$ at every fixed t, although the initial purity tends to $1/2$. A direct finite check requires a bound on the unmeasured doublings. For example, $D(2^J T)\le d_*$ implies every remaining reading is at most $d_*$. A proof of one sufficiently small bound for the unmodified action at all the necessary circumferences remains a dynamical problem.

**An alternative using the absolute trace convention.** If the multiplicity normalization is also fixed, define
$$
 J(t)=\log\frac{Z(t)^4 Z(4t)}{Z(2t)^4}
     =2D(t)-D(2t)=\log\frac{\sum p_i^4}{P(t)^4}.
$$
Now $D(T)=\sum_{j\ge0}2^{-j-1}J(2^jT)$ and $J(t)\ge D(t)$. A single measurement $e^{J(T)}\le144200/130321$ suffices for $d(T)\le1/20$. Indeed it forces $D(T)\le\log(144200/130321)<2D_0$, and $J\ge2D+\log[1-(e^D-1)^2/2]$ increases in its lower bound throughout this range. The same two-state spectrum attains the threshold. This choice cancels the vacuum energy but a common trace multiplicity survives. It is the price of removing the late-time condition.

## III. The sharp adjacent-period criterion

At fixed lattice spacing use the ordinary transfer trace $Z_k$ at integer temporal length k on the original spatial torus. For $n=T/a\ge 3$ consider
$$
 B_n=\sup_{k\ge n} k^2
  \left[\frac{Z_{k-1}Z_{k+1}}{Z_k^2}-1\right].
$$
Every reading uses adjacent integer circumferences, with no derivative in the bare coupling. Time, gauge action, volume and vacuum conventions are as above. Write $p_i(x)=e^{-xE_i}/Z(x)$ in lattice units with the common ground energy subtracted. Only the proof takes noninteger powers $x\ge n-1$. The simplicity of the finite-cutoff ground state makes $Z(x)\to1$. Use $P(x)=\sum p_i(x)^2=1-d(x)$. Put
$$
 r=\frac{1+\sqrt{9/10}}2,\qquad
 C_* = r(1-r)\log^2\frac{r}{1-r}=0.3306747525\ldots .
$$

**Claim.** If the ordered lower limit of $B_n$ in the one-box setup is at most $C_*$, the corresponding lower limit of $d(n)$ is at most $1/20$. This gives the same sufficient gap bound $1/(5T)$ under the stated enlargement hypotheses. The number is optimal for the limiting adjacent-period supremum on general trace spectra with a simple leading eigenvalue. No such upper bound on the full Wilson trajectory is asserted.

### 1. Fixed purity forces a heat capacity

Suppose $P=19/20$ in a trace law and write $v=\max_i p_i$. Since $P\le v$ and $P\le v^2+(1-v)^2$,
$$
 r\le v\le\sqrt P .
$$
Here $v<\sqrt P$ for nonzero tail weight. The dimensionless heat capacity is $C(x)=x^2\operatorname{Var}_{p(x)}E=\operatorname{Var}_{p(x)}(\log p_i)$. Using the variance between the most likely state and its complement and applying Jensen inside the complement gives
$$
 C(x)\ge v(1-v)
 \left[\log\frac{v(1-v)}{P-v^2}\right]^2.
$$
Indeed the mean of $p_i$ in that complement is $(P-v^2)/(1-v)$. Put $h=v(1-v)/(P-v^2)$. This increases from $r/(1-r)>37$ because $h'/h=(1-2v+2vh)/(v(1-v))$. Differentiation of the lower bound shows its derivative has the sign of
$$
                 4vh-(2v-1)(\log h+2)>0 .
$$
The minimum is the binary law $(r,1-r)$ and equals $C_*$. The argument applies unchanged for all nearby purities, with $r=(1+\sqrt{2P-1})/2$. For slightly lower P the threshold increases strictly because $z^2/[4\cosh^2(z/2)]$ is strictly decreasing near $z=\log(r/(1-r))$.

### Integer measurements suffice

Write $b=B_n<\infty$ at the chosen regulator. At integer $k\ge n$ the exact symmetric product gives
$$
 \frac{Z_{k-1}Z_{k+1}}{Z_k^2}-1
   =\sum_{ij}p_i(k)p_j(k)[\cosh(E_i-E_j)-1]
   \ge\operatorname{Var}_{p(k)}E .
$$
To control the interval between consecutive integers, put $g_j=\log Z_j-\log Z_{j+1}$. These numbers decrease to zero. Since $g_{j-1}-g_j\le b/j^2$ for $j\ge n$, summation gives $g_k\le b/k$ for $k\ge n$. Thus for $k\le x\le k+1$ one has $p_i(x)\le e^{b/k}p_i(k)$ for every i. Evaluating the variance at x about the mean at k gives
$$
             C(x)\le (1+1/n)^2 e^{b/n} b,\qquad x\ge n.
$$
This avoids any regularity assumption on thermal response between the integer circumferences.

If $d(n)\ge1/20$, continuity and the unique leading eigenvalue give a crossing of $P(x)=19/20$ at some $x\ge n$. Consequently $b(1+1/n)^2 e^{b/n}\ge C_*$. In particular the strict reverse inequality suffices at finite n. At the limiting threshold, take a nested sequence realizing the ordered lower limit of $B_n$, with $n\to\infty$. A deficit above $1/20$ by any fixed amount along a subsequence would force a crossing at a slightly lower purity with strictly larger capacity, contradicting the same bound. The supremum over k is taken before removing the regulator.

For sharpness take two levels of energies $0,z/n$ with $z=\log(r/(1-r))$. The initial deficit equals $1/20$. The adjacent-period supremum is attained at $k=n$, since $y^2/\cosh^2(y/2)$ decreases for $y\ge z$, and its value is
$$
          2n^2 r(1-r)[\cosh(z/n)-1]\longrightarrow C_* .
$$
Perturbing z slightly downwards keeps this monotonicity while increasing the deficit. This proves sharpness for the stated spectral experiment. It does not impose an upper limit on the gap certificates attainable from the full local action.

### 2. A sharp finite-regulator capacity threshold, without fractional lengths

Set $b_k=k^2[Z_{k-1}Z_{k+1}/Z_k^2-1]$, $B_n=\sup_{k\ge n}b_k$, $P_k=\sum p_i(k)^2$ and $P_*=19/20$. With $r=(1+\sqrt{9/10})/2$ and $z=\log(r/(1-r))$, put
$$
 b_*(n)=2n^2r(1-r)[\cosh(z/n)-1].
$$
Then $B_n\le b_*(n)$ implies $P_n\ge P_*$ for **all $n\ge3$**, and this constant is best possible at that n over positive trace spectra with a simple leading level. Only integer periods are needed.

For $P=P_k\ge.78$, put $v=\max p_i(k)$ and $h=v(1-v)/(P-v^2)$. Separate the two terms in the double sum joining the maximal state with all other states. Jensen in the complement gives
$$
 b_k\ge 2k^2v(1-v)[\cosh(\log h/k)-1]
 \ge v(1-v)\log^2 h .                                   \tag{1}
$$
In detail the mean of $\log(v/p_i)$ in the complement is at least $\log h$ by convexity of $-\log$, and the hyperbolic cosine is increasing on the nonnegative axis. As in §1 the final expression is increasing in v at fixed P. This follows from $4vh>(2v-1)(\log h+2)$ for $v\ge (1+\sqrt{.56})/2$ and $h\ge v/(1-v)$. The middle expression is the last one times $[\sinh(y)/y]^2$, $y=\log h/(2k)$, also increasing. The trivial pure law may be treated separately. Thus both lower bounds are minimized by the binary law at fixed P.

The function $b_*(n)$ decreases to $C_*$ and $b_*(3)=0.3732101\ldots<.38$. No $P_k$ can lie in $[.78,.92]$ if $B_n\le b_*(n)$. Indeed the binary lower bound $z_P^2/[4\cosh^2(z_P/2)]$, $z_P=2\operatorname{arctanh}\sqrt{2P-1}$, has a single maximum and takes endpoint values $0.41327\ldots,0.39277\ldots$, both above .39. For elementary enclosures one may use $z_{.78}>1.93$, $z_{.92}>3.13$, $z_{.95}<3.64$ and $\cosh(3.64/3)<1.84$.

This forbidden interval cannot be skipped. In the probability law $p=p(k)$ set $q_i=p_i(k+1)/p_i(k)-1$ on its support. Then
$$
 \sum p_iq_i=0,\qquad \sum p_i q_i^2=\frac{Z_kZ_{k+2}}{Z_{k+1}^2}-1
 \le \epsilon^2,\qquad \epsilon=\frac{\sqrt{B_n}}{k+1}.
$$
Expanding $P_{k+1}$, bounding the linear term as a covariance and using $\sum p_i^3\le P_k^{3/2}$ gives
$$
 P_{k+1}-P_k\le2\sqrt{P_k^{3/2}-P_k^2}\,\epsilon+\epsilon^2
 \le\frac{3\sqrt3}{8}\epsilon+\epsilon^2<.125<.14.
$$
Simplicity of the leading level gives $P_k\to1$. Therefore $P_n>.92$. On $P\ge.92$ the binary middle bound of (1) at $k=n$ decreases strictly with P. Its logarithmic derivative with respect to $z_P$ is
$$
 n^{-1}\coth(z_P/(2n))-\tanh(z_P/2)<0 .
$$
The first term decreases with n since $y\coth y$ increases, and is already less than .71 for $n=3,z_P\ge3.13$, whereas the second exceeds .91. Hence (1) forces $P_n\ge.95$ with strict inequality if $B_n<b_*(n)$.

The law with energies $0,z/n$ saturates the bound. The factor $k^2/\cosh^2(kz/(2n))$ decreases for $k\ge n$ since $z\tanh(z/2)>2$. Reducing z slightly violates the desired purity while changing the maximum continuously. At a non-strict limiting threshold $B_n\le C_*+o(1)$ the same argument gives $P_n\ge .95-o(1)$ by continuity, or by using any fixed nearby target purity below .95.

### 3. A genuinely local reflection-positive susceptibility for the adjacent ratio

Let $\mathsf T$ denote the actual one-step Wilson transfer on gauge-invariant spatial links with the central single-link convolution divided by its trivial eigenvalue. Write $M_c$ for multiplication by the spatial Wilson weight at coefficient c and $K_c$ for the normalized layer of temporal plaquettes at coefficient c, including the gauge average. At fixed cutoff and $\beta>0$ define
$$
 A_u=M_{\beta u/2} K_{\beta/u} M_{\beta u/2},\qquad 0<u\le1.
$$
Thus $A_1=\mathsf T$. On the gauge-invariant space $A_u\to I$ strongly as $u\downarrow0$. The normalized central density concentrates at the identity of the compact group and is an approximate identity on each of finitely many links. Gauge averaging acts as the identity on the physical space, and the magnetic factors converge uniformly to one. Each $A_u$ is self-adjoint and positive by the same nonnegative character expansion as the ordinary Wilson transfer.

Choose integers $l,r'\ge1$ with $l+r'=k-1$ and $|l-r'|\le1$. Insert two of these variable steps at nearly opposite positions. Put
$$
 \mathcal Z(u,v)=\operatorname{Tr}(\mathsf T^l A_u\mathsf T^{r'} A_v),\qquad
 X_u=\mathsf T^{l/2} A_u\mathsf T^{r'/2},\qquad Y_u=X_u/\|X_u\|_{HS}.
$$
Even when the two lengths are unequal the trace equals $\langle X_u,X_v\rangle_{HS}$. There is no need to identify the two spatial arcs or to define a fractional-length Wilson action. At the endpoint the Hilbert–Schmidt convergence follows from the trace-class transfer and bounded strong convergence. Thus $\mathcal Z(0,0)=Z_{k-1}$, $\mathcal Z(0,1)=Z_k$, $\mathcal Z(1,1)=Z_{k+1}$ in this convention.

The action derivative on a variable layer i, up to additive constants, is
$$
 O_i(u)=\tfrac\beta2\sum_{p\text{ spatial on both ends}}(w_p-1)
       -\frac{\beta}{u^2}\sum_{p\text{ temporal across }i}(w_p-1),
 \qquad w_p=\operatorname{Re}\operatorname{tr}U_p/3 .
$$
No contact terms occur in the mixed derivative. The first term includes both endpoint halves, with no derivative of the neighboring ordinary layer's weight. The derivative of the normalization of $K_{\beta/u}$ drops from connected covariances. The positive susceptibility and its relation to the adjacent ratio are
$$
 \begin{split}
 C_k(u)&=\operatorname{Cov}_{u,u}(O_1(u),O_2(u))
     =\left.\partial_u\partial_v\log\mathcal Z(u,v)\right|_{v=u}
     =\|Y'_u\|_{HS}^2\ge0,\\
 \arctan\sqrt{b_k/k^2}
 &=\arccos\frac{Z_k}{\sqrt{Z_{k-1}Z_{k+1}}}
 \le\int_0^1\sqrt{C_k(u)}\,du .
 \end{split}\tag{2}
$$
This is positivity from reflection between the two insertions, not positivity of each summand of the score. Prove the length bound first on $[\epsilon,1]$ and then let $\epsilon\downarrow0$. A divergent improper integral is allowed as a vacuous bound. The numerical criterion at a single cutoff is
$$
           \int_0^1\sqrt{C_k(u)}\,du
             \le\arctan(\sqrt{b_*(n)}/k)\qquad(k\ge n).
$$
A corresponding limiting criterion is $\liminf_R\liminf_a\sup_{k\ge n} k\int_0^1\sqrt{C_k(u)}du\le\sqrt{C_*}$ on the specified history. The tangent inverting (2) is harmless because $n\to\infty$ and all the compared angles are then $O(1/n)$. Uniform bounds along an extraction must precede the supremum and limits. The anisotropy derivative acts on a single layer. Identifying its score with the logarithm of the transfer would need a separate argument. Nothing in (2) assumes that identification.

At fixed cutoff one can also see finiteness of the integral without bounding microscopic score variance. For one normalized link convolution at parameter $s=\beta/u$, differentiation against a smooth function f gives the covariance of f with $w-1$. Symmetrizing $U$ and $U^{-1}$ removes the linear term in f. A compact Lie group distance d satisfies $1-w\asymp d(U,I)^2$, by the positive quadratic form at the unique maximum and compactness. Gaussian bounds on Haar integrals give $\mathbb E_s d(U,I)^j=O_j(s^{-j/2})$ for $s\ge1$. Thus this covariance is $O(s^{-2}\|f\|_{C^2})$, cancelling the factor $\beta/u^2$. Apply the argument on each of finitely many links. The unchanged transfer steps have smooth kernels. To place half powers on the outside, use that $\|D\mathsf T^{1/2}\|_{HS}^2=\operatorname{Tr}D\mathsf T D^*$ is finite for every fixed spatial differential operator D, by the smooth positive kernel or the nonnegative character expansion. Equivalently differentiate the two-variable partition integral directly, using the ordinary steps to smooth both adjacent variables before the two differentiations. The second version needs at most two derivatives in each endpoint of an ordinary kernel. The fixed-volume constants can grow with the number of links and the bare coupling. Such finiteness alone gives no uniform continuum estimate.

### 4. A finite tail directly on the isotropic Wilson action

There is a very inefficient but completely explicit cutoff for the integer supremum. Put $B=3(2n)^3$ and $\delta=e^{-3\beta B}$. Use unnormalized plaquette factors $e^{\beta(w-1)}$. The gauge-averaged one-step kernel lies between $\delta$ and 1 because the temporal plaquettes and both magnetic halves contain $2B$ full plaquette weights and $w\ge-1/2$. Consequently $\lambda_0\ge\delta$ and $\operatorname{Tr}\mathsf T\le1$. If $\psi>0$ is the Perron function, the stochastic transform $\mathsf T(U,V)\psi(V)/(\lambda_0\psi(U))$ dominates $\delta\psi(V)/\int\psi$ as a density since $\lambda_0\psi(U)\le\int\psi$. Thus every nontrivial eigenvalue ratio is at most $1-\delta$ by the oscillation contraction on continuous eigenfunctions. All positive eigenfunctions are continuous here in the sense that eigenvectors with nonzero eigenvalue have continuous representatives. Writing $a_j=\sum_{i>0}(\lambda_i/\lambda_0)^j$,
$$
 a_j\le\delta^{-1}(1-\delta)^{j-1},\qquad
 b_k\le k^2 a_{k-1}\le k^2\delta^{-1}(1-\delta)^{k-2}.
$$
The middle bound uses $a_{k+1}\le a_k$. Take K above $2/\delta$ and large enough that this last expression is below the intended tolerance at K. It decreases for $k\ge K$. This gives a finite range for (2) at each regulator without an external finite-volume gap input. The analogous dyadic tail follows from $D(j)\le 2a_j$. The range can grow exponentially in the number of spatial links and cannot be replaced by a fixed physical time on this argument.

### 5. Multiplicity obstruction and a sharp gauge control

Suppose the first excited level has multiplicity at least m, or more generally at the tested temperature the conditional tail collision probability is at most $1/m$. The first condition implies the second because every excited probability is at most $(1-v)/m$. Merely having a large total rank is insufficient. Then $P\le v^2+(1-v)^2/m$ and
$$
 v\ge v_m(P)=\frac{1+\sqrt{m[(m+1)P-1]}}{m+1}.
$$
With $z_m=\log(mv_m/(1-v_m))$ the bound (1) at $P\ge.78$ becomes
$$
 b_k\ge 2k^2 v_m(1-v_m)[\cosh(z_m/k)-1]
 \ge C_m(P)=v_m(1-v_m) z_m^2 .
$$
Equality in the first lower bound is attained by one top state and m equally probable excited states. For fixed m the limiting upper test uses $C_m(.95)$ in place of $C_*$. The original continuous crossing proof applies since $C_m$ decreases strictly with P near .95. Its derivative in $z_m$ has the sign of $2/z_m-(2v_m-1)<0$. If m grows with n the finite interpolation factor must still be included. For instance $m$ polynomial in n has $C_m=O(\log^2 n)$, so for a threshold estimate $b=O(\log^2 n)$ the interpolation factor tends to one uniformly. This condition cannot simply be assumed in isotropic pure Yang–Mills, where an invariant scalar ground excitation can be simple.

The exact finite-n and limiting bounds have local gauge realizations. Use $\mathbb Z_q$ with $q=m+1$ on a three-dimensional spatial lattice. Choose one simple cycle of length d. Turn off the spatial plaquette coefficients. For every time step take normalized temporal plaquette kernels $1+\rho\sum_{\chi\ne1}\chi(U_p)$ on the d active links, $0<\rho<1$, and the constant kernel elsewhere. The two possible weights are $1+m\rho$ and $1-\rho$. For $q=2,3$ these are ordinary Wilson weights up to a constant after choosing $\rho=\tanh\beta$ or $(e^{3\beta/2}-1)/(e^{3\beta/2}+2)$ respectively. The other cases are positive finite-group plaquette actions. All site gauges are averaged. Every nontrivial Fourier label on an inactive link has zero transfer. Gauss's law imposes the same oriented character around the one active cycle, leaving the positive spectrum
$$
                1,\quad \rho^d\ \text{with multiplicity }m,
       \qquad Z_k=1+m\rho^{dk}.
$$
Take $\rho=\exp[-z_m/(nd)]$ with $P=.95$. Then $P_n=.95$ and the largest $b_k$ occurs at n, by differentiating $k^2 m e^{-kz_m/n}/(1+m e^{-kz_m/n})^2$ and using $z_m(2v_m-1)>2$. In particular $m=1$ realizes **both** the sharp adjusted dyadic threshold and the adjacent finite-n threshold with a simple leading level. Reducing the exponent slightly gives the required near-violations for sharpness. With active multiplier $\rho^u$ on a variable layer and the inactive projection unchanged, the insertion is exactly $\mathsf T^u$ on the contributing subspace, a local change of temporal plaquette coefficients. $X_u$ is proportional to a two-coordinate vector $(1,\sqrt m\rho^{d[(k-1)/2+u]})$ in an orthonormal operator basis. Its normalized path is a monotone great-circle arc. Equation (2) is therefore an equality in this microscopic model. It is an anisotropic control, not a physical continuum counterexample or an application of the isotropic enlargement theorem to this action.

### 6. All spatial links active in an electric SU(3) Wilson model

Take the actual anisotropic Wilson model with zero spatial plaquette coefficient and arbitrary fixed temporal coefficient $\beta>0$ on **all** links, side $2n\ge6$. In the physical spin-network basis every one-step eigenvalue is $\lambda_\alpha=\prod_l u_{R_l}$ with $u_R=\mathbb E_\beta[\chi_R/d_R]$ for the central density proportional to $e^{\beta w}$. The normalized coefficients are positive by the tensor-power expansion, $u_1=1$, and $q=\max_{R\ne1}u_R<1$ by strict positivity of the convolution and compactness. Every nontrivial spin network has at least four occupied links by the absence of a gauge singlet at a lone edge. Its eigenvalue is at most $q^4$. At sufficiently small positive $\beta$, q occurs exactly on the fundamental and antifundamental by the linear expansion and a uniform $O(\beta^2)$ remainder on every other nontrivial irrep. The first excitation then has precisely $m=6(2n)^3$ independent oriented elementary square characters. This is the rank barrier in a model with a genuine extensive first multiplet. It need not survive the magnetic action.

In the insertion of §3 use $A_u=K_{\beta/u}$. The following estimates actually bound the **local susceptibility length**. Write $c_R$ for the positive quadratic Casimir of R, $c_1=0$. There is $D_\beta<\infty$ such that
$$
     |\partial_u u_R(\beta/u)|\le D_\beta c_R,\qquad 0<u\le1.
$$
Indeed $|1-\operatorname{Re}\chi_R(U)/d_R|\le c_R d(U,I)^2/2$ by writing U along a minimizing geodesic and bounding the generator square by the Casimir. Apply the same covariance and Haar-moment estimate as in §3. Also $A=\sum_{R\ne1}d_R^2u_R<\infty$ and $A_2=\sum_{R\ne1}d_R^2 c_R^2 u_R<\infty$ by smoothness of the central density and its nonnegative Fourier expansion. The latter is obtained by applying the squared group Laplacian to the normalized kernel at the identity.

All the insertion operators are diagonal and have vacuum entry one, hence $\|X_u\|_{HS}\ge1$. With $B=3(2n)^3$, any integer $1\le j< k-1$ gives
$$
 \begin{split}
 C_k(u)&\le\|X'_u\|_{HS}^2
 \le D_\beta^2 \sum_{\alpha\ne0}\lambda_\alpha^{k-1}
                              \left(\sum_l c_{R_l}\right)^2\\
 &\le D_\beta^2 q^{4(k-1-j)} B^2 A_2 q^{j-1}(1+A q^{j-1})^{B-1}.
 \end{split}\tag{3}
$$
Remove $k-1-j$ powers on physical nontrivial networks first. Bound the square by B times the sum of squares. Only now relax Gauss projection on the remainder and sum each link with multiplicity $d_R^2$. Taking $j=1+\lceil4\log k/|\log q|\rceil$ for sufficiently large n gives, uniformly $k\ge n$ and all $0<u\le1$,
$$
 C_k(u)\le C_\beta k^{18}q^{4k},\qquad
 \sup_{k\ge n} k\int_0^1\sqrt{C_k(u)}du\longrightarrow0 .
$$
Here B is at most $24k^3$, $q^{j-1}\le k^{-4}$ and $q^{-3j}\le q^{-6}k^{12}$. The localized upper estimate therefore passes the sharp universal criterion in a nonabelian plaquette action with unrestricted physical electric sectors. It uses no magnetic coupling. The proof fails for a running coefficient and noncommuting magnetic weights. The vanishing result is a fixed-spacing electric control, not a continuum gap argument.

## IV. A two-label measurement and the best interpolation length

There is a useful exact comparison for both kinds of layer. It requires a binary choice made for a **whole layer**. The resulting ensemble samples a positive sum of four endpoint partition functions by discrete choices. Sampling the binary choices can be hard even when their marginal probabilities are moderate. The comparison separates a physical susceptibility from needless variation along a chosen path.

Let $U,V$ be the two nonzero endpoint kernels in the Hilbert–Schmidt comparison. Write $a=\|U\|^2$, $c=\|V\|^2$ and $b=\langle U,V\rangle>0$. The normalized overlap is $r=b/\sqrt{ac}$. Choose either endpoint independently at each of the two opposite insertions in the bare sum, giving the second endpoint relative weight $e^s$. After integrating the gauge fields the probabilities of the binary labels are proportional to
$$
       (p_{00},p_{01},p_{10},p_{11})\ \propto\
          (a,e^sb,e^sb,e^{2s}c).
$$
The positive odds ratio $p_{00}p_{11}/(p_{01}p_{10})=r^{-2}$ is independent of the tuning. No probability in this formula is conditioned on a fixed label pair. Those conditional simulations alone do not measure their relative weights. Use an expanded ensemble with known fugacities, or establish the relative weights by another method.

Let $\tau(s)$ be the covariance of the two labels taking values $-1,+1$. Put $h=s+\tfrac12\log(c/a)$. Then
$$
            \tau(s)=\frac{1-r^2}{(\cosh h+r)^2}.
$$
The maximum occurs at the unique balanced choice $p_{00}=p_{11}$, equivalently mean label zero. At that choice
$$
 \tau_*=\frac{1-r}{1+r},\qquad
 r=\frac{1-\tau_*}{1+\tau_*}.
$$
For an observed upper bound on $\tau$ away from balance, use the odds ratio or include an independent bound on $|h|$. The uncorrected off-balance covariance alone is a lower estimate of the maximum.

**Exchange.** With the direct and crossed connections in the doubled box, $a=c=Z_n^2$, $b=Z_{2n}$. Balance is automatic at $s=0$. Flipping the two connectivities corresponds to exchanging sheets on one half of the box and preserves the measure. Here $r=1-d$ and
$$
          \boxed{d=\frac{2\tau_*}{1+\tau_*},
                 \qquad d\le1/20\quad\Longleftrightarrow\quad
                 \tau_*\le1/39.}
$$
This bounded correlation can be estimated without a difference of extensive score covariances. For M independent expanded-ensemble draws at exact balance, the mean of the label products deviates by more than e with probability at most $2\exp(-M e^2/2)$ by the bounded-variable inequality. The required number of *independent* draws for a prescribed absolute precision has no explicit factor of spatial volume. The mixing time needed to obtain such draws is a distinct dynamical question.

**Adjacent circumferences.** At the anisotropic endpoints $a=Z_{k-1},b=Z_k,c=Z_{k+1}$. In the balanced ensemble
$$
 \boxed{b_k=\frac{4k^2\tau_*}{(1-\tau_*)^2}.}
$$
Here the target correlation can be of order $k^{-2}$. Direct bounded-label sampling may therefore need order $k^4$ independent draws even for a fixed margin on the scaled reading. This distinction matters when planning an actual measurement.

**Optimality of the binary interpolation.** Allow the two fugacities to vary separately, and normalize the Hilbert vector $U+e^s V$ to unit length. Its squared speed is the covariance of the labels in the $0,1$ convention, namely $\tau(s)/4$. As s runs over the real line the unit vector traverses the shorter great-circle arc monotonically, since in the two-dimensional span the polar angle is $\arctan(e^s\sqrt c\sqrt{1-r^2}/(\sqrt a+e^s\sqrt c\,r))$. Therefore
$$
              \frac12\int_{-\infty}^{\infty}\sqrt{\tau(s)}ds
              =\arccos r.
$$
This is the smallest possible normalized Hilbert path length. For exchange the midpoint of the arc is even and the half-length is exactly $\arcsin\sqrt{d/2}$. For adjacent steps it is the full angle $\arctan(\sqrt{b_k}/k)$. The local score estimates above are upper bounds on these same lengths. Replacing the whole-layer choice by independent switches on each plaquette would define a different transfer and generally lose equality. Implementation by a perfectly aligned sheet of auxiliary Ising spins and local hard equality constraints still leaves two disconnected sectors for single-spin updates.

## What is left for the physical gap

The local anisotropic-layer criterion can succeed even when a naive bound on the variance of a single bare layer diverges. The useful quantity is the connected response across the box. In a separate approach, estimates on the ordinary pressure at several circumferences can control the necessary branch without the doubled action. A sufficiently small uniform bound on either family at one physical T would turn the one-box argument into a lower bound for all the selected phases. Neither the finite-regulator contraction nor the electric model establishes that estimate along the interacting continuum trajectory.
