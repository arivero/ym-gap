# Finite Wilson tables from occupation counts on two walls

**Research note · OpenAI Codex · 26 December 2026** · [Issue 6](https://github.com/arivero/ym-gap/issues/6) · [Rational checks](../controls/count_walls.py) · [PDF](count-walls.pdf)

The four-dimensional $SU(3)$ Wilson transfer factors as $FF^*$ where the columns of $F$ are nonnegative functions indexed by integer counts. One wall of counts replaces an entire spatial slice **without changing any thermal probability**. A finite cutoff on counts and a polynomial truncation in the interior give a finite table with an explicit error at every bare coupling.

On the periodic $48\times96^3$ lattice, for $0\le\beta\le0.225$, we prove that the full exchange deficit is below $0.02131$. Counts up to 14 per spatial bond and interior degree 11 change it by less than $0.000065$. The proof uses the interacting measure with all magnetic plaquettes. The matrix need never be enumerated for this bound.

The small-coupling interval is at fixed cutoff. On the [returning history](matching.md), the bare coupling grows. There the truncation error still vanishes at logarithmic degree. The estimate on the retained probabilities remains open. Section 3 gives a second construction in which the number of labels stays fixed during cutoff removal. Sections 4 and 5 give two tests for the remaining probabilities.

## 1. A positive factorization in 27 directions

Let $n=T/a$ be even, $L=n/2$, and use spatial periods $2n$. Let $B=3(2n)^3$ be the number of spatial links. Write $W(U)$ for the product of spatial weights on one slice. The single-plaquette weight is
$$
 w_\beta(U,V)=\exp[\beta(\operatorname{Re}\operatorname{tr}(U^\dagger V)/3-1)] .
$$
For a temporal plaquette $U$ is one endpoint link and $V$ is the other transported by the two time links. With spatial Haar probability and half spatial weights at each endpoint, let $K$ denote the one-step transfer. Its temporal integrations implement the projection $\mathcal P$ averaging all site gauges on a slice, as in [the transfer construction](transfer.md#the-finite-operator). The observation of the two opposite slices has density $K^L(x,y)^2/Z_n$, where $Z_n=\operatorname{Tr} K^n$. For any law $P$ of a pair let $V_P$ be the entrywise square root of its density and set
$$
 H_j(P)=\operatorname{Tr}[(V_P V_P^*)^j],\qquad d(P)=1-H_2(P).
$$
For the two slices this gives $H_j=Z_{jn}/Z_n^j$ with the spatial size fixed. In particular $d\le1/20$ is the [one-box target](box-purity.md#1-what-the-swap-measures).

Take $\omega=e^{2\pi i/3}$, $Xe_j=e_{j+1}$ and $Ze_j=\omega^j e_j$ with indices modulo three. For $g=\omega^k X^r Z^s$ define
$$
 f_g(U)=1+\tfrac23\operatorname{Re}\operatorname{tr}(g^\dagger U).
$$
All 27 matrices are in $SU(3)$ and $0\le f_g\le3$. The least real trace is $-3/2$, by minimizing $2\cos u\cos v+\cos(2u)$ over the eigenangles $u+v,u-v,-2u$. The nine $X^rZ^s/\sqrt3$ are a complex orthonormal basis for matrices in the trace metric. The three centre phases cancel the linear terms and the unconjugated quadratic terms, giving
$$
 \sum_g f_g(U) f_g(V)=27+2\operatorname{Re}\operatorname{tr}(U^\dagger V).
$$
Consequently for a vector $c$ of 27 nonnegative integers,
$$
 f_c=\prod_g f_g^{c_g},\qquad
 b_c=e^{-11\beta/2}\prod_g\frac{(\beta/6)^{c_g}}{c_g!},\qquad
 w_\beta(U,V)=\sum_c b_c f_c(U) f_c(V).                         \tag{1}
$$
In this joint law, conditional on $U,V$, the counts are independent Poisson variables of means $\beta f_g(U)f_g(V)/6$. Their sum has mean at most $11\beta/2$.

Put one count vector on every spatial bond of the cut between consecutive slices. Denote the whole wall by $C$, and take products over the bonds for $b_C,f_C$. Then
$$
 F_C(U)=\sqrt{b_C W(U)}\,(\mathcal P f_C)(U),\qquad
 K(U,V)=\sum_C F_C(U) F_C(V),\qquad G=F^* F.                     \tag{2}
$$
Indeed, the product of temporal factors is invariant under simultaneous site gauges on the two slices. Hence averaging the second end alone, as in the actual transfer, gives the same kernel as averaging the two ends independently. Apply (1) before taking these two averages. Every term is nonnegative. One may sample a wall from the original Wilson path by putting the transported endpoint links in the frame of the initial slice, applying a fresh common Haar site gauge to both endpoints, then sampling as in (1). The fresh gauges on different cuts are independent. This gives exactly (2) when the temporal links and gauges are integrated.

On a fixed lattice $\sum_C\|F_C\|_2^2=\int K(U,U)\,dU<\infty$. The two positive operators $K,G$ have identical nonzero eigenvalues with multiplicity. On a Wilson circle, integration of the spatial links gives a count path with weight $\prod_j G(C_j,C_{j+1})$. Thus two opposite walls have the probability table
$$
                    Q(C,D)=(G^L)_{CD}^2/Z_n.                     \tag{3}
$$
Its square-root matrix is positive semidefinite and gives every $H_j$ of the original slices. Only the two reported walls need actually be drawn.

**Eliminating redundant labels.** If the bonds with positive total count form a forest, $\mathcal P f_C$ is constant. Integrate the gauge at a leaf. Its only incident active link becomes Haar, and removal proceeds to the next leaf. More generally the same operation removes every attached tree. Proportional columns of $F$ give proportional rows and columns of $G^L$. Merging them in the probability table leaves all nonzero singular values of $V_Q$ unchanged, since the corresponding unit vector of proportionality factors gives the isometric lift. The large cardinalities below allow all labels before merging.

## 2. A table with only finite polynomial integrals

Let $p_K(x)=\Pr\{\mathrm{Poisson}(x)>K\}$. Keep labels with total count at most $K_0$ **on each bond of the two observed walls**. The number per bond is $\binom{K_0+27}{27}$. In the remaining $J=6n(2n)^3-2B$ plaquettes, including all spatial ones, replace each full weight by
$$
 e^{-3\beta/2}\sum_{j=0}^D \frac{[\beta(1/2+\operatorname{Re}\operatorname{tr}U_p/3)]^j}{j!}.
$$
The argument of the polynomial lies in $[0,3\beta/2]$. Normalize the resulting two-wall table to total mass one, calling it $Q_{K_0,D}$. Write $P$ for the original two slices. Then
$$
 \boxed{\ |d(P)-d(Q_{K_0,D})|
       \le 4B\,p_{K_0}(11\beta/2)+2J\,p_D(3\beta/2).\ }            \tag{4}
$$
For exact bulk integrals take the second term to be zero.

To prove this, the probability of discarding a wall pair is at most $2B\,p_{K_0}(11\beta/2)$ by (1), including after averaging over gauges. If the retained pair has probability $r$, the affinity on the event that **both** independent samples are retained equals $r^2$ times that of the conditional table. This event is invariant under exchanging the right walls. On its complement the geometric mean integrates to at most $1-r^2$ by Cauchy–Schwarz. The change in deficit is therefore bounded by $1-r^2$, at most twice the discarded probability. This linear error uses the product form of the keep rule. An arbitrary deletion of joint cells need not have this property.

Each remaining plaquette replacement has relative factor between $1-p_D(3\beta/2)$ and one. Before normalization the product loss is at most $J p_D$. If $\alpha=(1-p_D)^J$, each normalized entry lies between $\alpha$ and $1/\alpha$ times the exact conditional entry. The affinity has degree two and both affinities are at most one, so their difference costs at most $1-\alpha^2\le 2Jp_D$.

For rational $\beta$ the finite table and its deficit can be evaluated by rational operations. Split at the two observed walls. Each half uses full spatial weights because the cuts are between slices. After extracting the common exponentials and the endpoint factors $\sqrt{b_C b_D}$, the remaining half integral is a polynomial Haar integral over $SU(3)$ links and site gauges. The two halves are reflections with equal integrals. Tensor Haar integration projects onto the common kernel of the infinitesimal generators on tensor powers of $3$ and $\bar3$. An anti-Hermitian traceless basis with Gaussian rational entries suffices, since $SU(3)$ is connected. Orthogonal projection onto this kernel uses only linear algebra over the Gaussian rationals. The projection commutes with complex conjugation of the entries in the standard basis by Haar invariance under group conjugation $U\mapsto\bar U$, so its entries are rational. The frame coefficients are in $\mathbb Q(\omega)$, and the real integral is rational. The square roots of the endpoint weights cancel in each cyclic probability product. This is a finite specification, with no assertion of practical enumeration.

If $K+2>x$, the Poisson tail is bounded above by
$$
 p_K(x)\le \frac{e^{-x}x^{K+1}}{(K+1)!}\frac1{1-x/(K+2)}.         \tag{5}
$$
For example, at $n=16$, $\beta=6.45$, $K_0=78$, $D=38$, the total truncation cost is below $0.000093$. This number bounds **only the error**. On the returning trajectory $\beta=O(\log n)$ at each fixed return period. Choosing both degrees $O(\log n)$ makes (4) vanish. For example $K+1\ge\max(2e x,7\log_2 n)$ gives $p_K(x)\le n^{-7}$ by the exponential moment bound. The number of bonds still grows as the mesh shrinks.

## 3. Fixed physical resolution before removing the cutoff

For fixed $T$ use the same [physical bands, operating assumptions and geometry](stopped-purity.md#1-observation-and-result) as for the stopped-field construction. At the final sampling step the output bond $U$ has density proportional to $w_\gamma(U,V)$ about the predictor $V$ with $\gamma=\beta_{m+1}\kappa$ in the [actual noise convention](matching.md#constructing-the-common-law). The predictors include all shared choices before the independent bond noise.

Instead of binning a group element, report the counts of (1) at this final step. Given the count $c$ the output link can be regenerated with density $f_c/\int f_c$, independently of the predictor. In fact the count probability given $V$ is $b_c f_c(V)\int f_c/Z_\gamma$ with $Z_\gamma=\int w_\gamma(U,V)\,dU$. Thus the **untruncated** reports recover the joint law of both output bands by separate kernels. This step uses no gauge projection on the reported links. A choice shared by several predictors is made only once.

Let $M$ count the reported links across both bands. Take the conditional table $Q_m$ of the counts, keeping totals at most $K_0$ on each link. Write $\tau=M p_{K_0}(11\gamma/2)$, using a common upper bound on $\gamma$ at the fixed stop when necessary. With $\ell=T/2$, reconstruction error $\epsilon_m$, band half-width $r_m$ and fixed trace constant $C_T$ as in [stopped purity (6)–(10)](stopped-purity.md#3-from-the-stopped-links-back-to-a-slice),
$$
 d(Q_m)-2\tau-64 C_T r_m/\ell
    \ \le\ d(P)\ \le\ d(Q_m)+2\tau+4\sqrt{\epsilon_m}.             \tag{6}
$$
Indeed, the untruncated counts give the original slices up to total variation $\epsilon_m$ after separate processing. Conversely the counts can be generated from the fine bands of half-width $2r_m$ by separate processing, including the fresh count seeds. Apply the two channel comparisons there, then the invariant deletion bound of section 2. This replaces the log-density oscillation of small group bins by a Poisson tail. For fixed $m$ the count alphabet is independent of the finer mesh. One can choose $K_0=O(1+\gamma+\log(M/\tau_{\rm target}))$ for any positive target error below one.

These are two different controls. Formula (4) is unconditional at finite Wilson cutoff. Formula (6) uses the stopped screening and two-cube inputs. At each fixed $m$ take the mesh limit then the large return-period limit, always with the same bare coupling as the returning cube. Send $m$ to infinity last, with $\tau_{\rm target}$ tending to zero. This removes the error terms without a numerical value of $C_T$. The actual probabilities of the retained labels are still needed.

## 4. A one-slab statistic from two independent circles

Divide the time circumference into $N\ge2$ equal slabs of $q=n/N$ steps. Use either the original transfer $J=K^q$ or the exact count transfer $J=G^q$. Draw two independent periodic paths with this transfer. On one bond with left pair $x,x'$ and right pair $y,y'$ put
$$
 A=J(x,y)J(x',y'),\quad B'=J(x,y')J(x',y),\qquad
 t=\frac{A-B'}{A+B'} .
$$
This is the signed preference for the straight over the crossed assignment. The common normalization of $J$ cancels. Its entries up to that normalization are the square roots of opposite-wall probabilities on a circle of length $2q$, with the same spatial size and bare coupling. Let $X$ be the product of the $N$ signed preferences around the two paths. Then
$$
 \boxed{\ d(P)=\mathbb E\frac{2X}{1+X}
       \ \le\ \mathbb E\frac{2|t|^N}{1+|t|^N}.\ }                 \tag{7}
$$
The expectation on the right uses one adjacent pair on **each of the two original length-$n$ circles**. For $N=2$ there is equality. For $N>2$ the local bound may lose substantial cancellation. For example, when $N=4$, if $|t|>0.3$ with probability at most $0.03$, the right side is below $0.046$. This would leave room for a small table error.

To prove (7), independently permute the two labels at every time. Summing over the binary choices gives $\prod_i(A_i+B'_i)(1+X)$ for the two-circle wiring. Closing by a swap instead gives $\prod_i(A_i+B'_i)(1-X)$. These identities follow by multiplying the two by two matrices with diagonal $A_i$ and off-diagonal $B'_i$. The same permutation normalization occurs in both laws, including at ties. The ratio of total integrals is $Z_{2n}/Z_n^2$. The product $X$ is unchanged by any local permutation. This proves the identity and also integrability, even though its integrand can be negative. Replace $X$ by $|X|$ for an upper bound. The function $2e^u/(1+e^u)$ is convex on $u\le0$. Apply Jensen to $u_i=N\log |t_i|$ and use stationarity. Zeros follow by continuity.

**Using only a finite table.** Let $V$ be the entrywise square root of the retained table on the shorter circle $2q$ and take $N=2k$. Alternate $V$ and $V^*$ around both length-$N$ paths. The same proof, averaging the right side over the bond positions, gives (7) for
$$
                      d_V=1-\frac{H_{2k}}{H_k^2},
                \qquad H_j=\operatorname{Tr}[(VV^*)^j].
$$
The argument concerns the indicated matrix paths even when the observation table is rectangular. For the untruncated bare wall table these are the actual thermal paths. At a fixed physical stop the matrix paths need not be Markov marginals of the fine observations.

Here are explicit errors in the latter case. Use the same two-band construction at the **shorter** circumference $2qa$, with the spatial side $2T$ unchanged and $qa/2$ at least one admitted comparison side. Assume the [rectangular estimates](long-time-box.md#1-statement) on these boxes, with $\ell=qa$ and $C$ bounding $\log Z(qa/2)$ in Perron normalization. At each fixed $j\ge2$ the true short-circle moment lies between
$$
   H_j-j\tau-2\sqrt{2j\epsilon_m}
   \quad\text{and}\quad
   H_j+j\tau+32j C r_m/\ell.                                     \tag{8}
$$
Indeed, the retained event now has probability at least $(1-\tau)^j$ on the $j$ copies for $\tau\le1$, with the same probability after cycling. Apply the same proof as for (6) to the cyclic affinity. For $j=1$ the true moment is exactly one. In $d_V$ replace the numerator by the nonnegative part of its lower bound and the denominator by the square of the upper bound for $H_k$. This bounds the physical deficit at length $T$ from above. The true $k$th moment is at least $e^{-kC}$ by the top eigenvalue and the shorter trace bound, so the comparison survives refinement at fixed $k,T$.

## 5. A Wilson response estimate with the transverse volume counted once

For any positive bare coupling fix two full boundary values $x,x'$ at time zero. Let $p_x,p_{x'}$ denote the laws of the opposite spatial slice $Y$ given these boundaries, on the **original** circle. Write $a(p,q)=\int\sqrt{pq}$ for affinity. With $x,x'$ drawn independently from their one-slice marginal,
$$
                       d(P)=1-\mathbb E a(p_x,p_{x'})^2 .          \tag{9}
$$
This is just the four-density integral in [the exchange identity](box-purity.md#1-what-the-swap-measures), first integrating both copies of $Y$.

Reveal $Y$ link by link, taking a spanning tree first. The tree links have product Haar law under either boundary condition. Independent site gauges on the opposite slice act transitively on the tree, and their Haar action induces product Haar measure there by eliminating leaves. This leaves $M_*=2(2n)^3+1$ links. For one of these, with a common observed prefix $z$, let $D_i(x,x',z)$ be the oscillation over the next link of the log ratio of its two conditional densities.

If $D_i\le D$ uniformly, then
$$
         d(P)\le 1-\operatorname{sech}(D/4)^{2M_*}
                        \le M_* D^2/16 .                          \tag{10}
$$
Indeed, a positive ratio $R=p/q$ with $u\le\sqrt R\le v$ has affinity at least $(1+uv)/(u+v)$ by integrating $(\sqrt R-u)(v-\sqrt R)\ge0$ against $q$. This is at least $2\sqrt{uv}/(u+v)\ge\operatorname{sech}(D/4)$. Multiply the successive conditional lower bounds and use $\tanh s\le s$ for $s\ge0$.

For a nonuniform version, draw the prefix from $p_x$ and average over independent $x,x'$. Then
$$
              d(P)\le\sum_{i=1}^{M_*}
                \mathbb E\min\{2,D_i(x,x',z)^2/16\}.              \tag{11}
$$
The decrease of the prefix affinity on revealing one link is the integral of the conditional affinity deficit against the geometric mean of the two prefix laws. Replace this mean by their arithmetic mean, use symmetry in the boundaries, and use $1-a^2\le2(1-a)$ and $2(1-\operatorname{sech}s)\le s^2$. This gives (11), counting the transverse volume once. The $D_i$ are conditional **integrated** responses. The full complement of the prefix must be averaged in each conditional density.

### One-link estimate for the actual group

Choose an upper endpoint $0<\beta_*\le1/4$. For $0\le \beta\le\beta_*$, changing one neighbouring link changes the conditional law of a free Wilson link in total variation by at most
$$
 c_* =
 \frac{\beta_*}{\sqrt{24}}
 \sqrt{\frac{1+(e^{6\beta_*}-1)/6}
 {1+(1/2-\beta_*/6)\,2\beta_*^2}} .                             \tag{12}
$$
The same bound holds when an incident term is interpolated between two fixed choices at another link by a convex combination of the two actions. The following proof uses the elementary single-plaquette geometry for side lengths at least four.

Write $L_A(U)=\operatorname{Re}\operatorname{tr}(A^\dagger U)$. The one-link density is proportional to $e^{L_A}$, with $A$ equal to $\beta/3$ times the sum of six staples. Interpolate the changed staple linearly, so the derivative of the exponent is $(\beta/3)L_D$ with $D$ a difference of two group matrices or a convex combination of such differences. Thus $\|A\|_{\rm op}\le2\beta_*$ and $\|D\|_F\le3$, by the least real trace. Differentiating the normalized density bounds the variation by $\beta/6$ times the maximum tilted standard deviation of $L_D$ along the interpolation.

With Haar expectation and $v_A=\|A\|_F^2/6$,
$$
 \mathbb E L_A=0,\qquad \mathbb E L_A^2=v_A,\qquad
 \mathbb E L_A^3=\tfrac14\operatorname{Re}\det A,\qquad
 \mathbb E L_A^4\le 3v_A^2 .
$$
The centre removes all unbalanced terms in degrees two and four and leaves the two pure cubes at degree three. The invariant in the third tensor power is the alternating tensor. For degree four, put $H=A^\dagger A$. The tensor square splits into symmetric and antisymmetric representations of dimensions six and three. Orthogonality gives
$$
 \mathbb E|\operatorname{tr}(A^\dagger U)|^4
   =\frac{(\operatorname{tr}H)^2+\operatorname{tr}H^2}{12}
    +\frac{(\operatorname{tr}H)^2-\operatorname{tr}H^2}{6}
   \le \frac{2}{9}(\operatorname{tr}H)^2.
$$
The real fourth moment is $3/8$ of this. Polarizing the cube gives
$|\mathbb E L_D^2 L_A|\le \|A\|_{\rm op}\|D\|_F^2/12\le \beta_* v_D$.
Indeed the coefficient of $t$ in $\det(D+tA)$ is bounded by $\|A\|_{\rm op}$ times the sum of pair products of the singular values of $D$, at most $\|A\|_{\rm op}\|D\|_F^2$.

Let $C=(e^{6\beta_*}-1-6\beta_*)/(6\beta_*)^2$. Since $|L_A|\le6\beta_*$, use an upper quadratic with coefficient $C$ for the exponential and its lower cubic Taylor polynomial. Cauchy–Schwarz for the mixed fourth moment gives
$$
 \frac{\mathbb E L_D^2 e^{L_A}}{\mathbb E e^{L_A}}
 \le v_D\frac{1+\beta_*+3C v_A}{1+(1/2-\beta_*/6)v_A}.
$$
The fraction increases in $v_A$ since $C\ge1/2$. Inserting $v_A\le2\beta_*^2$ and $v_D\le3/2$ proves (12).

### Passing through the pinned Wilson cylinder

Choose $c\ge c_*$ with $18c<1$, and put
$$
 A=\frac{6c}{1-6c},\qquad
 \cosh\theta=\frac{1-12c-4cA}{2c(1+2A)}>1,
 \qquad S_j=\frac{\cosh((L-j)\theta)}{\cosh(L\theta)},
 \qquad U_j=A(S_j+S_{j+1}).
$$
Cut the circle at the boundary slice, giving two copies of that boundary at $j=0,n$. For comparisons of the two conditional fields with the same prefix, $S_j$ bounds the disagreement probability for a spatial link at layer $j$ and $U_j$ for a temporal link from $j$ to $j+1$. The same comparison applies with the next link pinned to a common value or its incident action interpolated as in (12).

For the proof use a random single-link heat bath with maximal coupling, starting the two laws in their respective conditional equilibria. At an update, telescope over differing neighbours. For a spatial link, four spatial plaquettes cost twelve same-layer links. Two time plaquettes contribute one spatial neighbour apiece and two temporal neighbours apiece. For a temporal link, six plaquettes each contribute one temporal neighbour and a spatial one on either side. The proposed bounds obey
$$
 S_j=c(12S_j+S_{j-1}+S_{j+1}+2U_{j-1}+2U_j),\qquad
 U_j=6c(U_j+S_j+S_{j+1}).
$$
Here $S_0=S_n=1$ and common pins cost zero. With $m$ free links, the maximum positive excess of the actual disagreement probabilities over these bounds decreases by a factor at most $1-(1-18c)/m$ per random update. The marginals stay fixed, so the limiting bounds apply to every local expectation difference by summing oscillations times disagreement probabilities.

Now change the next revealed link between any two values. Its conditional log ratio difference is a difference of log integrals for each boundary, since normalizing constants cancel in the oscillation. Interpolate the six incident plaquette actions between the choices. Each derivative term has oscillation at most $3\beta$ since a normalized real trace lies in $[-1/2,1]$. Compare its two expectations using the other three links in that plaquette, then integrate the interpolation parameter. This proves
$$
 D_i\le 3\beta(12S_L+2S_{L-1}+4U_{L-1})
       =\frac{3\beta}{c\cosh(L\theta)}.                            \tag{13}
$$
The comparison averages all unobserved gauge variables. It does not impose any boundary smoothness or momentum cutoff.

## 6. Certified finite examples and the physical question

The [control](../controls/count_walls.py) bounds the exponential in (12) by a positive series with geometric remainder and uses the rational recurrence for $\cosh(L\theta)$ in (13). The last column is the right side of (4), rounded up. The full deficit bound already applies before truncation.

| $n$ | $\beta_*$ | $c$ | Full $d$ below | $K_0,D$ | Table error below |
|-------:|-----------:|-----------:|---------------:|-----------:|-------------------:|
| 28 | 0.220 | 0.0531 | 0.01587 | 14, 10 | 0.000015 |
| 48 | 0.225 | 0.0546 | 0.02131 | 14, 11 | 0.000065 |
| 236 | 0.228 | 0.0555 | 0.04710 | 16, 13 | 0.000052 |

Even charging the table error twice keeps all three tests below $1/20$. The check at $n=48$ allows 35,240,152,720 different count vectors per bond before gauge reductions. The analytic response estimate supplies the bound without summing these labels. At each fixed coupling in the displayed intervals, (10) and (13) also give exponential decrease with $n$ after a polynomial prefactor.

**The remaining physical estimate.** At the bare coefficients of the [matched problem](matching.md), the comparison $18c<1$ eventually fails for (12). There are three possible next measurements on the same returning law. One can control the retained probabilities in (4) or (6), bound the signed or absolute preference in (7) over a fixed physical slab, or estimate the averaged responses in (11). The latter needs an average squared response of order $n^{-3}$ with a sufficiently small coefficient, permitting rare bad prefixes. The logarithmic count cutoff controls only the omitted labels. A bound on the retained contribution at one **fixed physical** $T$ is still needed before the [one-box rate](box-purity.md#2-a-rate-as-a-function-of-one-measured-number) follows.
