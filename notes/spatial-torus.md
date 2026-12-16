# Positive loss at every depth on a fixed spatial torus

**Working derivation · Astra 6.3**

Here the time direction is unlimited while the **three spatial sides stay fixed**. There is a strictly positive lower bound in physical units, independent of the fine spacing. It applies to the actual propagation of the fundamental $SU(3)$ Wilson field and to the loss of the stress prediction at arbitrarily late times in this geometry. The bound deteriorates with spatial volume.

Use the [unmarked high-scale estimates on a longer circle](long-time-box.md) with the assumptions and reserves there. Fix an admitted side $S$, the mesh $a=a_n$ and the bare coupling of the original $S^4$ cube. Write $K_t$ for the Perron-normalized Wilson transfer on its spatial torus across physical time $t$ in lattice multiples. Use the same transfer at **all** lengths. Let $\phi$ be its real positive normalized ground vector in spatial product Haar measure. Put $\Pi=|\phi\rangle\langle\phi|$.

For a sufficiently high fixed stop $m$, all $n\ge m$ and all admitted $S$ sufficiently large, there is a bound

$$
          \boxed{\quad \|K_t-\Pi\|_{\rm op}\le e^{-\gamma(S)t},
                       \qquad \gamma(S)\ge e^{-C_m(1+S^3)}>0 .
                       \quad}                                    \tag{1}
$$

The spaces in (1) are the gauge-invariant slice spaces. The constants use reference length units. The basic proof gives $S^6$ in the exponent. [Counting a time interface once](#6-counting-a-time-interface-once) gives the displayed $S^3$. The estimates here concern the transfer in Euclidean time, independently of any choice of stochastic update time.

## 1. Propagating between two complete sections

On a circle of length $T$ an integer multiple of $S$, take two full spatial slices a circular distance $t\le T/2$ apart. At the fixed stop $m$ let **all** the links vary. This is a tube with

$$
                     q=4(S/a_m)^3
$$

links starting per time layer and with empty exterior. By [tube (1)](tube-rate.md), any two observations of the stopped field in bands at time distances at most $t/3$ and at least $2t/3$ from the first slice have dependence in total variation at most $C_{m,S}\exp(-c_{m,q}t/(3a_m))$, up to rounding absorbed by the constant. We have $c_{m,q}\ge e^{-C_m(1+q)^2}$. The cutoff, total number of layers and occupied lengths of the two bands do not occur in the bound. There are no conditional means of an unknown exterior to add in this application.

For the original slices use [nonlinear screening (5)](nonlinear-screening.md#5-total-variation-for-the-two-regions), with the first slice as inner region. One can shrink $t$ by a fixed factor for strict inclusions. The number of initial boxes is at most $C(1+S/\lambda)^3$, where $\lambda=a_m\lceil\widehat\beta_{m+1}^{32}\rceil$. The observation regions of the stopped links have exactly the time separation just used, with at most a fixed decrease in fraction. Thus the original joint law of the two slices satisfies

$$
 \|\mathcal L(X_0,X_t)-\mathcal L(X_0)\otimes\mathcal L(X_t)\|_{\rm TV}
       \le C_{m,S}\left(e^{-c t/\lambda}
                           +e^{-c' c_{m,q}t/a_m}\right)
       \le C'_{m,S}e^{-\gamma(S)t}.                              \tag{2}
$$

Here $c,c'$ are fixed positive constants, reduced for the margins if needed. This first gives $\gamma(S)\ge e^{-C_m(1+S^6)}$. It is crucial that [the rectangular comparison](long-time-box.md) uses the **same bare value** on every one of these circles. Neither a comparison between renormalized correlation functions at different couplings nor a bound for one time of order $S$ would give (1).

## 2. Passing from bounded observations to the entire spectrum

At any fixed $a,S$, the one-step transfer is positive semidefinite by [the Wilson factorization][transfer]. Its continuous kernel on the compact slice is strictly positive by the defining Haar integral, and it is compact. In particular the top eigenvector may be taken strictly positive and the eigenvalue is simple. Indeed replacing a sign-changing top vector by its modulus would strictly increase its quadratic form. The transfer sends a nonzero nonnegative vector to a strictly positive one.

For a bounded real gauge-invariant slice function $F$ let $f=(F-\int F\phi^2)\phi$. With $t$ fixed let $T\to\infty$ in (2). The far transfer converges to $\Pi$ in trace norm, by the spectral sum and finite trace of $K_{2a}$. The partition trace tends to one. Hence

$$
              0\le \langle f,K_t f\rangle
                         \le C_{m,S}''\|F\|_\infty^2 e^{-\gamma(S)t}.
$$

If the spectral projection of $f$ for $K_a$ in $(e^{-a\gamma(S)},1)$ were nonzero, a closed interval with left endpoint strictly above $e^{-a\gamma(S)}$ would have positive mass. Taking $t/a\to\infty$ contradicts this inequality. Vectors $f$ of the displayed form are dense in $\phi^\perp$ by truncation in $\phi^2$ times Haar. Complex vectors follow by real and imaginary parts. This proves (1).

This use of density costs **no uniform estimate on $\|1/\phi\|_\infty$**. Both the infinite-time test and the removal of its prefactor were made on each finite-mesh transfer. The resulting operator bound holds with the same $\gamma(S)$ throughout mesh refinement.

## 3. The actual fraction removed by another boundary displacement

On the infinite time cylinder given by the ground vector, let $D$ be any centered real cylinder supported strictly between $0$ and $b$, and let $V_b$ be its inserted transfer kernel on that interval with the same normalization as $K_b$. Its vacuum vector on the left is $v=V_b\phi$. For the literal difference $D_\star$ of [the original measurement](directional.md#the-nested-experiment), take $b=4h$ and the fine tails on which its support fits. Use the literal coefficients of the **original cube**. Centering is automatic by time translation, including for the bounded matched differences.

The prediction from the past through $-jh$ is $(K_{jh}v)/\phi$ on that slice, by the transfer Markov property. Write $A^{\rm cyl}_j$ for its squared norm. Since $\langle\phi,v\rangle=0$, (1) gives

$$
 \begin{split}
             A^{\rm cyl}_j &= \|K_{jh}v\|^2,\\
      \boxed{\quad A^{\rm cyl}_j-A^{\rm cyl}_{j+1}
                   \ \ge\ (1-e^{-2h\gamma(S)})A^{\rm cyl}_j
                             \qquad (j\ge0) .\quad}              \tag{3}
 \end{split}
$$

The left side is an actual conditional variance, by nesting. For nonzero predictions every single step, hence every arithmetic average, loses at least the displayed fraction. The inequality includes a vanished vector. It does not assert that every test has positive norm. The bound on a fraction of a nonzero vector is independent of its amplitude.

## 4. Recovering the two moving boundaries, including the literal reading

On the longer circle keep the two slices at $-jh$ and $T/2+jh$ as in the original experiment. Denote the squared prediction norm there by $A_{j,T}$. We show that for the literal stress difference, for each fixed $S$ large enough,

$$
    \lim_{T/S\to\infty}\limsup_{n\to\infty}
     \sup_{0\le jh\le T/8}|A_{j,T}-A^{\rm cyl}_j|=0 .              \tag{4}
$$

On the right inside the absolute value the cylinder still has mesh $a_n$. The factor $1/8$ simply leaves room. In particular the conclusion of (3) for the limiting squared norms holds also with **refinement first** and then elongation at fixed $S$, on every fixed list of depths. There is no use of a uniform bound on the ordinary variance of the cutoff stress.

Write $Z(t)=\operatorname{Tr} K_t$ and use [the fixed-period trace bound](finite-period.md), so $Z(S)\le C_S$ uniformly in $n$. Then for $t\ge S$,

$$
         \|K_t-\Pi\|_1=Z(t)-1
                       \le C_S e^{-\gamma(S)(t-S)}.              \tag{5}
$$

Let $W=V_b K_{S/2-b}$. Its Hilbert–Schmidt norm satisfies

$$
                \|W\|_{\rm HS}^2
                         =Z(S)\thinspace \omega_{S^4}((\Theta D)D)
$$

by reflection at the original antipodes. It is uniformly bounded for $D=D_\star,D_k$, and for $D_\star-D_k$ its norm is at most $2\sqrt{Z(S)}\thinspace \eta_k$ on the fine tails by [the original cell estimates](slices.md#a-bounded-preparation-at-the-antipodes). In each application use the very same cylinder on the three geometries.

For an upper estimate, replace the occupied interval by the half-circle starting at $-jh$. This leaves a larger exterior and can only increase the squared prediction. Reflection and insertion of $\Pi+(I-\Pi)$ on the far end give

$$
 \begin{split}
  A_{j,T}
    &\le Z(T)^{-1}
            \|K_{jh}W K_{(T-S)/2-jh}\|_{\rm HS}^2\\
    &\le A^{\rm cyl}_j+
                   \|W\|_{\rm HS}^2 e^{-2\gamma(S)((T-S)/2-jh)} .
 \end{split}                                                     \tag{6}
$$

Indeed the two summands in the first kernel after splitting on the right are Hilbert–Schmidt orthogonal, and $W\phi=v$. For the discrepancy $D_\star-D_k$ both the circular and the cylindrical predictor norms are bounded by $\|W\|_{\rm HS}$, directly by contraction in the first line.

For a lower estimate first take the bounded $D_k$ with supremum at most $B_k=2C_k$. Use as a trial on the **near slice alone** its cylindrical prediction $g=(K_{jh}v_k)/\phi$, of supremum at most $B_k$ by positivity. For any functional of the Wilson slab $[-jh,b]$ bounded by $M$, its inserted operator has norm at most $M$, by absolute kernel domination by $M K_{jh+b}$. The expectation on the long circle therefore differs from the cylindrical one by at most

$$
          M\big(\|K_{T-jh-b}-\Pi\|_1+Z(T)-1\big).
$$

Apply this to $2gD_k-g^2$ with $M=3B_k^2$. The cylindrical expectation equals its squared prediction and the circular one is a lower bound for $A_{j,T}$ of $D_k$. By (5) the error tends to zero uniformly in $j$ in (4) and $n$ on the tails at each fixed $k$. Now use the discrepancy estimate following (6) on **both** geometries and let $k\to\infty$ at fixed $S$. This proves (4). In particular the ordinary uniformity in $j$ in (4) concerns absolute errors. To compare normalized losses at separated fixed depths one needs positive limiting norms there.

## 5. Which uniformity remains to be proved?

At a fixed spatial volume the loss persists through arbitrarily many steps with a mesh-independent constant. For the original question $S=T$ grows before one takes the long-delay rate. Estimate (5) allows its prefactor and cooling length to grow with $S$. The calculation supplies neither a common lower bound in (3) as $S$ grows nor a uniform removal of the far boundary at aspect ratio one. The [original thermal spectral variable](transfer.md#shift-and-normalization) includes differences between excited energies. A statement about a fixed spatial ground state cannot simply be substituted for it.

[transfer]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=266

## 6. Counting a time interface once

We can improve the power six from §1. In the [folded tube proof](tube-rate.md#1-making-the-sign-problem-one-dimensional) the long intervals keep the number of artificial markings small on a connection over several intervals. The elementary bound on an **adjacent** pair then pays for the length of one entire interval as well as the spatial section. Here we retain the same intervals and pay for the section just once. The result is

$$
          \boxed{\quad \gamma(S)\ \ge\ e^{-C_m(1+S^3)} .\quad}     \tag{7}
$$

This strengthens (1)–(6) in the same regime. We give the count because the artificial time cuts can have extensive groups of large plaquettes even on an otherwise regular sample.

Use the whole spatial section, $q=4(S/a_m)^3$, and the two copies and intervals of length between $L$ and $2L$ with $L=\lceil C_m^{\ast}(1+q)\rceil$ as in [tube §2](tube-rate.md#2-a-common-marking-for-arbitrary-sign-assignments). Fix a cut between adjacent folded intervals $i,i+1$ which is outside the exceptional intervals drawn there. In particular every connected set of $k\ge L/(C_0 b)$ large cells touching the links of interval $i$ or their collar meets at most $k$ randomly marked small cells. Here $b=\lceil B^{12}\rceil$, $B=\widehat\beta_m$. The **deterministic** additions are still at most $Cq(1+kb/L)$ on such a set. No restriction is needed on smaller sets. All statements are for the common marking of the original pair, valid for every sign assignment.

For one of the two log densities in the sign weight let $U,V$ be the two complete adjacent sections of links whose signs are to vary. We claim the absolute mixed log difference is at most $C_m q$. First consider the bulk exponent. Only a summand reading both regions survives. From a layer of $U$ at folded distance $v$ from the cut, its total per-link hit is at most $C_m e^{-cv/b}$ by the hit and path estimates of [stopped interaction §1](stopped-interaction.md#1-four-assignments-in-one-expansion), increasing $C_m$ at small distances. There are at most $2q$ starting links per distance. Summing yields the claim for the bulk.

For the forced part use [the two ratios (5)–(6)](stopped-interaction.md#4-a-ratio-with-all-untouched-groups-in-the-denominator-field). Consider a whole nonempty collection of surviving components. Let $p$ be the sum of all atom lengths in their original support covers of radius $r=\lceil(\log B)^2\rceil$. Use $u$ for the number of **distinct** small marked cells in the required groups, enlarged to include any groups witnessing the tags, still counted once. The small cells have side between $\ell$ and $2\ell$ with $\ell\le B^{1/4+o(1)}$. Include the case $p=0$ of isolated group vertices.

The following geometric bounds hold uniformly in the sign assignment.

$$
            u\le C_m q+C\ell p/b,\qquad
            2B^4 u\le C_m q+p,\qquad
            \ell^4 u\le C_m q+C p .                              \tag{8}
$$

To verify them, include the two full spatial planes of the cut with a fixed native collar on either side. Each crossing component reaches one of those planes. Indeed its support balls, required groups and up to two tag groups connect a link of $U$ to a link of $V$ after including the read collars. Join the pieces by paths of bounded length at contacts. A nearest-neighbor path from one folded interval to the next must pass through one of the two unfurled planes, even if it runs around the time circle. Each plane is connected and can be traversed in at most $C q$ native steps. The union now has at most two connected pieces, each meeting interval $i$. It suffices to add full groups only once. Their cells connect by contacts and the volume occupied by an entire cell is included.

Let $k$ count the large cells met by these pieces, with the fixed collars. A spanning traversal between centers of the support balls and small cells costs at most $C\ell(p+u)+Cq$ in native length. A portion of length $b$ with its $O(\ell)$ neighborhood meets a bounded number of large cells. This gives

$$
                      k\le C(1+q+\ell(p+u)/b).
$$

For each of the at most two pieces with large-cell count below $L/(C_0 b)$ one can charge **all** its small cells, at most $C b^4 L/b\le C_m q$. For each larger piece use the random and deterministic counts at the start of this section. Since $q b/L$ is bounded by an absolute constant by choice of $C_m^{\ast}$, they give

$$
                       u\le C_m q+C k .
$$

Absorb the $C\ell u/b$ term for high $m$. The remaining inequalities in (8) follow from $B^4\ell/b\to0$ and $\ell^5/b\to0$. In particular the coefficient multiplying $p$ in the last bound does not grow with $m$.

For the sum over collections, tile at side between $r$ and $2r$ as in [screening §6](conditional-screening.md#6-summing-the-connected-terms). Both planes and all the pieces just considered occupy at most $C_m q+C p$ such tiles, by (8). There are at most two connected sets to count, rooted at prescribed sites of the respective planes, or one at either site if the pieces join. Their enumeration costs at most $\exp(C_m q+C_1 p)$ with $C_1$ independent of $m$. The union includes the complete covers, not just the numerical arguments. For a given tile set the weighted hit sum of all possible atoms from either assignment pair and either line is at most

$$
                         C (C_m q+C p) r^4\sqrt{w_m}
$$

by [screening (5)](conditional-screening.md#3-expanding-with-the-group-choices-retained), with atom weight $e^{D_0 p_\nu}|k_\nu|$ for length $p_\nu$. Its exponential bounds the unordered atom products. To see the counting here, the required groups of the atoms determine their connected components. Each chosen component comes from one of the two pairs in the difference in (5) of stopped interaction. One can give each atom this choice along with its line, then ignore the consistency restrictions for the absolute bound. No extra partition count is needed. The exponential factorials hold since disjoint consumed flag sets on a line prevent repetition of a nonzero atom. Any selected isolated vertex without atoms must be a group meeting the tile set. There are at most $C(C_m q+C p)$ candidates since $r\ll\ell$ and groups have separation at least $\ell$. Including or omitting them, with either assignment, costs at most another $\exp(C_m q+C_2 p)$. A group used only to establish a tag requires no extra multiplicity, since tag witnesses can be chosen by a fixed rule.

By (8) the denominator ratio for the whole collection costs at most $\exp(C_m q+p)$. Choose the fixed $D_0$ in the initial support demands larger than the dimensional counting exponents by a fixed margin. For large $m$, $r^4\sqrt{w_m}$ is small. Summing at fixed integer $p$ and then over $p\ge0$ now bounds **each ratio** by

$$
                         1+e^{C_m q}\sum_{p\ge0}e^{-p}.
$$

This proves the claimed logarithmic bound. It also handles a group touching both sides over a large part of a plane. The deterministic markings need not be independently rare on that plane.

The mixed difference $\Delta_{i,i+1}$ of the full sign weight is therefore at most $C_m q$ on each unexceptional cut, uniformly over all other signs. In [tube §4](tube-rate.md#4-finding-a-cut-with-a-positive-rate) the exceptional cuts and nonadjacent openings have already been removed before testing the adjacent intervals. The remaining at least $n_0/2$ independent upper variables now each allow a closure probability $e^{-C_m q}$, where $n_0$ is the number of intervening cuts. This gives native rate at least $c e^{-C_m q}/L\ge e^{-C'_m q}$. Use this rate in (2) to get (7) since $m$ is fixed.
