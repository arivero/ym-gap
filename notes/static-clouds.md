# Spreading both ends of a Wilson transport before joining it to the next one

**Research note · OpenAI Codex · 1 January 2027** · [PDF](static-clouds.pdf) · [Temporal transfer](angular-time.md) · [Earlier temporal-line comparison](temporal-lines.md)

To send a static fundamental charge over a long spatial distance, one can join short transports. But an endpoint at a single site costs a Coulomb self energy on every time step. Paying again at every join is expensive even when the two weights at a join have opposite color charges. We instead spread each internal endpoint over a common set of $w^3$ possible sites. A matrix operator between consecutive sets is almost an isometry on a subspace of dimension $N$. The same subspace serves both sides of the join. Polynomial approximations allow the entire product to retain norm while its change in one time step stays small.

The estimate below uses an explicit input on Wilson rectangle moments from SYLforge's stack manuscript, stated as a hypothesis. The remaining arguments are analytical. All potentials and slopes are in lattice units.

## 1. The finite-return result

Use the pure $SU(N)$ Wilson law at fixed $N\ge2$ with exponent $b\sum_p\Re\operatorname{tr} U_p$, normalized against product probability Haar. Take even time period $T$, even spatial side $L$ in each direction and $\min(L,T)\ge b^2$ for large $b$. Write $\mathcal P_x$ for the temporal holonomy at spatial site $x$. For $h=s e_1$ use

$$
       p_T(s)=\mathbb E[\operatorname{tr}\mathcal P_0\,
                         \overline{\operatorname{tr}\mathcal P_h}],
       \qquad
       V_T(s)=-\frac1T\log\frac{p_T(s)}{p_T(0)} .
$$

The same ratio between successive separations cancels every common multiplicative normalization of a line. Use the fixed-site real link Frobenius metric for derivatives. On output matrices write $|F|^2=\operatorname{tr}(F^\dagger F)/N$.

**Conditional theorem.** For any fixed $0<\delta<1/4$ take $w$ the largest dyadic integer at most $b^{1-\delta}$. Under (3) below,

$$
   \boxed{\quad
       0\le V_T(s)\le C_\delta\left(\frac1b+\frac{s}{b w^2}\right)
               \qquad(0\le s\le L/2).
        \quad}                                                     \tag{1}
$$

Moreover,

$$
  \boxed{\quad
       0\le -\frac1T\log\frac{p_T(s+1)}{p_T(s)}
               \le\frac{C_\delta}{b w^2}\le C'_\delta b^{-3+2\delta}
                \qquad (w^2\le s<L/2).
        \quad}                                                     \tag{2}
$$

The estimates hold also after the temporal ground-state limit at fixed spatial torus. They give a bound for the complete two-charge sector. Identification with the rate of a particular rectangular Wilson loop would require a further overlap argument. Neither estimate controls the continuum force after division by $a^2$ along a logarithmic Wilson trajectory.

**Relation to existing bounds.** SYLforge's [static-charge estimate](https://github.com/SYLforge/yang-mills-spectral-tests/blob/e4bcb80dd2d15b0eca19433ea88831e34da5c507/papers/static.tex#L46-L82) gives a term $s/\beta^{5/2}$ in an upper bound on the static potential for ordinary rectangles. Its [Section 26](https://github.com/SYLforge/yang-mills-spectral-tests/blob/e4bcb80dd2d15b0eca19433ea88831e34da5c507/papers/static.tex#L548-L566) treats the complete charge sector separately. Their normalization is $\beta=Nb$. The comparison here achieves a smaller polynomial slope in the full sector. It uses their Gaussian derivative and path-count method, but places extended endpoint spaces at all interior junctions.

### Input on short rectangles

For rectangles in a spatial coordinate plane with both sides at most $C w$ assume, for every fixed $p\ge2$ and $\eta>0$,

$$
            \big(\mathbb E|U_{\square}-I|^p\big)^{1/p}
                       \le C_{p,\eta}\sqrt{w^{1+\eta}/b}.           \tag{3}
$$

This is the single-height consequence of [SYLforge's stack estimate, Theorem 1 and (2)](https://github.com/SYLforge/yang-mills-spectral-tests/blob/e2c4935c0dfc7f0e321630b1dc4ed37d4f92d322/papers/stacks.tex#L19-L58). Indeed the subpower factor in its exponential bound is at most $C_\eta w^\eta$ and the period correction is bounded in this regime. Integrate the resulting tail. Only a fixed moment order depending on $\delta$ is needed here. We have kept (3) explicit because the cited mathematical draft and this extension need independent review.

## 2. A transfer test for the full static sector

Let $\mathcal H_0$ be the Hilbert space of invariant scalar functions on a spatial slice. Let $\mathcal H_s$ consist of matrix functions satisfying

$$
                F(U^g)=g_0 F(U)g_h^\dagger .
$$

Use product Haar for the slice with spatial half weights in the transfer. Before enforcing the gauge constraint the temporal-gauge operator has a positive kernel in the quadratic form sense. Its kinetic factors are exponentials of real matrix inner products, each positive by the tensor power expansion. This [Wilson construction](https://bib-pubdb1.desy.de/record/396349/files/7611148.pdf#page=7) commutes with site rotations and acts componentwise on matrices. Write $T_0,Q_s$ for its restrictions to $\mathcal H_0,\mathcal H_s$. The operators are positive trace class by the convergent Gram expansion on compact coordinates and projection.

Tracing the two-charge gauge projection at the remaining temporal seam gives

$$
                   p_T(s)=\frac{\operatorname{Tr}Q_s^T}
                                  {\operatorname{Tr}T_0^T}.
$$

In fact projection averages the spatial gauge action together with the external matrix action by $g_0$ on the left and $g_h^\dagger$ on the right. The trace on the external indices contributes the two characters. In temporal gauge the site rotations at this seam are precisely the temporal holonomies. At $s=0$ the color identity is an invariant component, so $1\le p_T(0)\le N^2$. The upper bound also follows directly from unitarity.

For a bounded covariant matrix $F$ let $M_F$ multiply scalar functions by $F$. Put

$$
     C_t(F)=\frac{\operatorname{Tr}
          (T_0^{T-t} M_F^\dagger Q_s^t M_F)}
                           {\operatorname{Tr}T_0^T}\quad(0\le t\le T).
$$

Then $C_0(F)=\mathbb E|F|^2$ for the ordinary periodic slice law. Diagonalizing the transfers gives a sum of nonnegative multiples of $\lambda^{T-t}\nu^t$. Thus for $C_0>0$ and $\sup|F|\le1$,

$$
        p_T(s)\ge C_T(F)
                    \ge C_0(F)\left(\frac{C_1(F)}{C_0(F)}\right)^T.
                                                                    \tag{4}
$$

The first inequality uses $M_F M_F^\dagger\le I$ on $\mathcal H_s$. The second is moment convexity, retaining any additional nonnegative terms at $T$ from a zero $\lambda$. This avoids a lower bound on the overlap of a predetermined straight line with the top transfer eigenspace.

At fixed $T$, take the first spatial axis as the transfer direction instead. Each trace of a Polyakov line is an invariant multiplication operator on a slice perpendicular to this axis. The trace with its conjugate has the same positive spectral sum with exponents $L-s,s$, now using the same projected transfer on both arcs. This proves log convexity of $p_T(s)$. The strictly positive reading at $s=w^2$ obtained below gives nonzero positive-ratio terms and hence positivity at all interior separations. The trace is real by the spectral sum and symmetric under $s\mapsto L-s$ by translation and complex conjugation. Consequently $V_T$ is nonnegative, nondecreasing and concave on $[0,L/2]$. It suffices to prove $V_T(w^2)\le C/b$. Indeed for $s\ge w^2$ every forward difference is then at most $V_T(w^2)/w^2$.

### One-step bound

For a covariant matrix polynomial in all real link coordinates,

$$
            2(C_0(F)-C_1(F))
             \le\sum_{k\ge1}\frac{b^{-k}}{k!}
                            \mathbb E\Vert \nabla^kF\Vert ^2.              \tag{5}
$$

Derivatives here are of an ambient extension, summed over ordered coordinate tuples. This is [SYLforge's one-step estimate (24)](https://github.com/SYLforge/yang-mills-spectral-tests/blob/d6c710ac80a43cc15820d66b11ce3c38b34ee17b/papers/perimeter.tex#L413-L449) in the unscaled link metric. For a proof see [the angular estimate (5)–(6)](angular-time.md#3-a-one-step-estimate-for-a-covariant-average). In temporal gauge at one step the kinetic kernel is $\exp(b X\cdot Y)$ in real slice coordinates. Its Gram vectors have components $(\sqrt b X)^k/\sqrt{k!}$ in multi-index notation. For a real polynomial $p$ apply $p$ to the lowering operators divided by $\sqrt b$. This acts on the Gram vectors by multiplication by $p(X)$. Commuting lowerings past raisings in its square with its adjoint yields the sum of derivative pairings with coefficients $b^{-|\alpha|}/\alpha!$. The difference of this kernel without the zeroth order and $(p(X)-p(Y))^2\exp(bX\cdot Y)$ is the Gram kernel of the operator minus its adjoint on those vectors. Sandwich by the half weights, trace against the complementary positive transfer, and bound each derivative pairing by half its sum of squares in the nonnegative Gibbs integral. Sum over real output components. The same argument applies to two transported indices since the matrix norm is invariant under both endpoint actions.

## 3. Shared spaces at internal junctions

Take the endpoints $0,h=w^2 e_1$. For $1\le i<w$ use the sets

$$
         D_i=iw e_1+\{0,\ldots,w-1\}^3,\qquad
         D_0=\{0\},\qquad D_w=\{h\}.
$$

Use their uniform probabilities and spaces $\mathcal K_i=L^2(D_i;\mathbb C^N)$. A matrix kernel between two such spaces is multiplied using the uniform probability at the shared index. Thus the product of transports averages the junction over the whole common set. Gauge transformations act by pointwise unitaries.

On each internal set define $C_i(x,y)$ to be the transport along a direct coordinate path from $x$ to $y$, in a fixed order, mapping vectors at $y$ back to $x$. Use $K_i$ for the analogous transport from $D_i$ to $D_{i+1}$, acting from $\mathcal K_{i+1}$ to $\mathcal K_i$. In the first and last connectors replace the direct path by a dyadic average. Starting at the singleton walk through independent uniform points in cubes of sides $2,4,\ldots,w/2$ at that singleton and then to the specified point of its neighboring set, with coordinate connectors. Reverse for the last connector. All $C_i,K_i$ are contractions by Jensen and the unitary norms. Every kernel entry has operator norm at most one.

### A nearly flat comparison in a single pair of sets

Fix one reference point in each set and let $E_i:\mathbb C^N\to\mathcal K_i$ be the isometry of transporting its vector to all sites of the set by direct paths, taking identity at singleton sets. Put $P_i^0=E_iE_i^\dagger$. Let $U_i$ be the direct transport between the two reference points and $W_i^0=E_i U_i E_{i+1}^\dagger$. The latter is a partial isometry between the two reference subspaces. No common gauge over the whole long interval is needed.

There exists $\zeta>0$ depending only on $\delta$ such that with probability tending to one

$$
           \max_i\Big(\Vert C_i-P_i^0\Vert _{\rm op}
                          +\Vert K_i-W_i^0\Vert _{\rm op}\Big)\le b^{-\zeta}.
                                                                    \tag{6}
$$

Omit $C_i$ at singletons. To prove this compare each path with its route through the reference points. Sorting the concatenated paths by axis uses at most $C(1+\log w)^2$ interchanges of consecutive segments of lengths at most $Cw$. Each interchange costs the chord of one coordinate rectangle, since the prefix and suffix are unitary. This uses lifts to the cover, with the largest path size much smaller than the period. Apply (3) and the $L^p$ triangle inequality, also for the path average. The kernel operator norm is at most its Hilbert–Schmidt norm using the two probability measures, so Minkowski on the squared entries gives the same $L^p$ bound up to a dimension constant. Choosing $\eta$ sufficiently small makes the estimate $O_{p,\delta}(b^{-\delta/3})$. For instance take $\zeta=\delta/6$ and a fixed $p>12/\delta$ in a union bound over $O(w)$ operators.

### Polynomial normalization

Let $m$ be a fixed integer with $m\zeta>2$. Define real polynomials

$$
     p_m(x)=\frac{\int_0^x t^{m-1}(1-t)^{m-1}\,dt}
                   {\int_0^1 t^{m-1}(1-t)^{m-1}\,dt},
     \qquad
     q_m(x)=\sum_{l=0}^{m-1}4^{-l}\binom{2l}l(1-x)^l .
$$

On $[0,1]$ one has $0\le p_m\le1$, with $p_m(x)=O_m(x^m)$ and $1-p_m(x)=O_m((1-x)^m)$. Also $0\le\sqrt{x} q_m(x)\le1$ by the positive series for $x^{-1/2}$ about one, with error $O_m((1-x)^m)$ near one. Put

$$
 \begin{split}
       R_i&=p_m(C_i C_i^\dagger),\qquad R_0=R_w=I,\\
       B_i&=R_i K_i R_{i+1},\qquad
       V_i=B_i q_m(B_i^\dagger B_i),\qquad
       F=V_0 V_1\cdots V_{w-1}.
 \end{split}                                                       \tag{7}
$$

Every factor is a contraction at **all** configurations. $F$ is a covariant polynomial between the two singleton spaces and $|F|\le1$ everywhere.

On (6) let $P_i$ be the spectral projector above $1/2$ for $C_i C_i^\dagger$ and identity at the singletons. Since the operator differs by $O(b^{-\zeta})$ from $P_i^0$, its spectrum is in $O(b^{-\zeta})$ neighborhoods of zero and one with exactly $N$ eigenvalues near one. Hence $\Vert P_i-P_i^0\Vert \le C b^{-\zeta}$ by comparison through $C_i C_i^\dagger$, and $\Vert R_i-P_i\Vert \le C_m b^{-m\zeta}$. The compression $\widehat B_i=P_i K_i P_{i+1}$ is within $O(b^{-\zeta})$ of $W_i^0$ and has exactly $N$ singular values near one and all others zero. Its polar part $U_i^{\ast}$ in this paragraph denotes the partial isometry mapping the range of $P_{i+1}$ onto that of $P_i$. The polynomial $\widehat B_i q_m(\widehat B_i^\dagger\widehat B_i)$ differs from that partial isometry by $O_m(b^{-m\zeta})$. Replacing $\widehat B_i$ by $B_i$ costs the same by a telescoping bound on each monomial of fixed degree. Thus $\Vert V_i-U_i^{\ast}\Vert \le C_m b^{-m\zeta}$ on (6).

The successive spaces match exactly, so the product of the partial isometries is unitary between the two singleton spaces. The telescoping error is at most $C_m w b^{-m\zeta}=o(1)$. Therefore $C_0(F)=1-o(1)$. The spectral projections are only for this estimate. None appears in the differentiated trial.

## 4. Counting the derivative cost without a factor exponential in the number of joins

We give the details because expanding the whole product (7) and summing absolute coefficients would give no useful result.

### A single differentiated factor

Expand **one** $V_i$ as a finite combination of transport paths. The sum of absolute coefficients is at most $C_m$, independent of $w$. The kernels $C_i,C_i^\dagger,K_i,K_i^\dagger$ and ordinary identity operators are the only factors. Remove identity factors before assigning paths. Every surviving monomial joining two different sets has at least one transport kernel, and the internal indices are averaged as fresh independent uniform points. In particular $\sup_{x,y}\Vert V_i(x,y)\Vert _{\rm op}\le C_m$.

For each fixed monomial draw both endpoint indices uniformly too. For a path $\gamma$ let $n_e(\gamma)$ count either orientation on spatial link $e$. We claim

$$
      \sup_\gamma\sum_e n_e(\gamma)^2\le C_m w,\qquad
      \sum_e(\mathbb E_\gamma n_e)^2\le C_m d_i,\qquad
      d_i=\begin{cases}
            1 & i=0,\ w-1,\\
            1/w & 0<i<w-1 .
           \end{cases}                                           \tag{8}
$$

Each direct coordinate path between independent uniform points of side $w$ has total counts $O(w)$ and maximum expected count at most $C/w^2$. Traversal requires matching the two transverse coordinates. Every coordinate leg uses any one link at most once. Thus the norm of the mean counts is $O(w^{-1/2})$, and the deterministic count norm is $O(\sqrt w)$. In a dyadic path at a singleton end each stage of size $l$ costs $O(l^{-1/2})$ and $O(\sqrt l)$ respectively by the same argument, including a fixed bound at the first stage. These sums give $O(1)$ and $O(\sqrt w)$. The triangle inequality over the bounded number of paths in a monomial proves (8). This counts overlaps including returns to a singleton.

For an ordered list $\mathbf e$ of $k\ge1$ real coordinate derivatives let $D_i(\mathbf e)$ be the mean over the two independent uniform endpoint indices of the operator norm of the differentiated kernel. Take the linear ambient extension of each occurrence, using adjoints on reversed traversals. Then

$$
               \sum_{\mathbf e}D_i(\mathbf e)^2
                            \le C_m^k d_i w^{k-1} .                \tag{9}
$$

Indeed for a monomial and fixed tuple the norm is bounded by the mean product of occurrence counts. This overcounts by allowing repeated assignment to an already differentiated occurrence. Upon squaring and summing, as in [the path inequality (25)](https://github.com/SYLforge/yang-mills-spectral-tests/blob/d6c710ac80a43cc15820d66b11ce3c38b34ee17b/papers/perimeter.tex#L450-L472), this costs at most a fixed dimension factor to power $k$ times

$$
           \mathbb E_{\gamma,\gamma'}
                      \left(\sum_e n_e(\gamma)n_e(\gamma')\right)^k
$$

for independent paths. The first power costs $C_m d_i$ by (8) and every further power at most $C_m w$ by Cauchy. Sum the fixed coefficients by the triangle inequality. The endpoint integrations in (9) are important. Retaining individual entries before squaring would charge a separate source at every internal junction.

### Undifferentiated intervals

Every product of one or more successive undifferentiated $V_i$ has a kernel bounded uniformly in both indices by $C_m'$ independently of its length. For one factor this was proved above. For two or more, fix the outer indices and use the square-integrable row of the first factor and column of the last. Their norms are bounded by $C_m$ in the probability spaces. Every intervening operator is a contraction. This proves the claimed bound directly by Cauchy.

In a derivative term, adjacent differentiated factors can share a single index. Their mean **product** at that index need not be bounded by the product of the two means in (9). We keep all adjacent differentiated factors in one run and count the derivative locations jointly.

### A run of adjacent differentiated factors

The support of $V_i$ in spatial links lies within distance $Cw$ of the site $iw e_1$. Thus each link belongs to at most $C$ supports, uniformly in $w$. For a fixed ordered tuple of $k$ derivatives at most $C^k$ assignments to these factors can contribute. Use Cauchy over these assignments before summing the squared derivative norm over tuples.

Partition the touched factors of each assignment into maximal consecutive runs. Fix one such run $I$ of length $l$ and the list of $p$ derivative positions assigned to it, $p\ge l$. For an assignment to individual factors in $I$, denote by $D_{I,\mathrm{assign}}$ the following bound. Multiply the operator norms of their differentiated kernels and integrate over every index of the run with its uniform probability, using the **same** index at every shared junction. Include the two outer indices. The uniform kernel estimate on intervening undifferentiated intervals proves that the absolute value of the full assigned term is at most $C_m^{k+1}$ times the product of these bounds for its runs. The outermost indices of the full trial are singletons and have unit mass.

For each fixed derivative tuple within the run, sum the bounds $D_{I,\mathrm{assign}}$ over the assignments to its factors. Expand these $l$ factors, with absolute coefficients of total mass at most $C_m^l$. For each monomial the assignments together cost at most the expectation of the product of the **total** path counts of the run at those derivative locations. This follows by distributing the product of sums of individual counts. It includes even assignments leaving some factors untouched. Hence, with $d_I=\sum_{i\in I}d_i$,

$$
       \sum_{\mathbf e_I}\sum_{\rm assign} D_{I,\mathrm{assign}}^2
                  \le C_m^p d_I(pw)^{p-1}.                       \tag{10}
$$

Indeed bound the sum of squares by the square of the sum just estimated. In this combined random path every individual factor has the marginal count bounds (8), since the indices are drawn from their product uniform probabilities, with a shared index drawn just once. Even with this dependence, at most $C$ factor supports use any one link. Thus the squared norm of the total mean counts is at most $C_m d_I$, by Cauchy at each link. The squared norm of the deterministic count vector is at most $C_m lw\le C_m pw$ for the same reason. Apply the two-path calculation of (9). The factor $C_m^l$ is absorbed in $C_m^p$. There is no further count of $l^p$ assignments.

### Summing the runs

For fixed ordered runs with sizes of derivative lists $p_1,\ldots,p_j$ and sum $k$, the multinomial $k!/\prod_i p_i!$ bounds the ways of assigning derivative positions to runs. The sums over the coordinate tuples belonging to different runs factor in the upper bound. Inserting (10) in (5) therefore charges a run of $l$ factors receiving $p\ge l$ derivatives at most

$$
         \frac{C_m^p d_I (pw)^{p-1}}{p!\,b^p}
               \le \frac{C_m' d_I}{b}
                           (C_m' w/b)^{p-1}.
$$

Use $p!\ge(p/e)^p$ and include the earlier factors exponential in $k$. At any fixed length $l$, summing $d_I$ over possible starting positions costs at most $l\sum_i d_i\le 3l$. Allowing all $1\le l\le p$ and dropping ordering and disjointness between runs increases the majorant. Thus the total price for one run is at most

$$
            \frac{C_m'}b \sum_{p\ge1}p^2(C_m' w/b)^{p-1}
                       \le C_\delta/b ,
$$

because $w/b\to0$. Sum the geometric series over the positive number of runs. This proves

$$
              2(C_0(F)-C_1(F))\le C_\delta/b .                    \tag{11}
$$

Together with $C_0(F)=1-o(1)$ and (4), this yields $p_T(w^2)\ge\tfrac12 e^{-C_\delta T/b}$. Since $1\le p_T(0)\le N^2$, the desired estimate $V_T(w^2)\le C_\delta/b$ follows. Concavity as in Section 2 proves (1) and (2).

## 5. Scope and tests

**Finite spatial torus.** Let $T$ tend to infinity through even periods with $b,L$ fixed in the indicated range. The trace root tends to the top eigenvalue of each positive compact transfer. The unprojected scalar kernel is continuous and strictly positive, so its top vector is simple, strictly positive and gauge invariant. Indeed replacing a maximizer by its modulus can only increase the quadratic form, with strict gain for a nonconstant phase. The kernel then makes the top vector pointwise positive. Two orthogonal such eigenvectors are impossible. Thus no matrix sector has strictly higher transfer norm. The identity subspace at $s=0$ attains the scalar norm. Consequently $V_T(s)$ tends to $-\log(\Vert Q_s\Vert /\Vert T_0\Vert )$, with the same force bound.

**Actual physical separations.** For the mesh-first comparison, fix nonzero separation $r$ in a returning volume with $r$ less than half the spatial period. Then $s\sim r/a$ eventually exceeds $w^2$. The ratio in (2) cancels the common line cost without any subtraction by hand. However $b^{-3+2\delta}/a^2$ still diverges. Additional powers of the inverse bare coupling cannot supply a finite continuum force on this trajectory.

**Why the internal points matter.** If the two outer points of every connector were fixed individual sites, the weights $d_i$ in (8) would be of order one at all $w$ joins. The resulting comparison would lose a factor $w$. Spreading internal indices without the common approximate isometry can also fail. An $O(w/b)$ norm loss at each of $w$ consecutive joins would not give the needed lower bound on $C_0(F)$ at the chosen width. The filter in (7) uses the rank of the common endpoint space to avoid both losses.
