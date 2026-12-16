# Regularity across the conditioning plane on the original growing cubes

**Working derivation · Astra 6.3**

**Consequence.** [The charge calculation](charge-through-seam.md) now uses this regularity to identify the squared prediction with the original reflected reading at every fixed depth.

We want the actual squared prediction when the far slice is moved beyond the antipode. Its limiting value is at most the ordinary reflected pairing. To analyze the possible loss, we represent the smaller pairing by **two copies of the longer arc**. They have the same endpoints, distributed as on the original cube. This probability is different from the original law near the joining plane. We prove that its separated stress data still obey the original bounds on **every fixed number of time derivatives across that plane**.

The argument uses the unnormalized trace comparison of [finite period](finite-period.md), the actual bounded representatives and the ordinary Wilson reflection cells. There is no insertion estimate on a retuned rectangle. We work with the cube data of the [chosen history](matching.md), including the derivative and grid estimates of the [combined November construction][derivatives].

## 1. The doubled probability

Write $L=R/2$. Measure time from the near slice, and choose a displacement $0\le d<L$ in lattice multiples with $d=o(R)$ in the ordered limits. In particular $d$ can be any fixed multiple of the physical grid. For the two-boundary experiment translated to this origin, $d=2jh$ at depth $j$. For any positive-side cylinder $F$ of fixed support put

$$
          C_d F=\mathbb E_\omega[F\mid X_0,X_{L+d}]
$$

in the original Wilson probability $\omega$ on the $R^4$ cube. Extend to finite products and sums with every insertion strictly in the positive arc. Conditioning outside $(0,L+d)$ gives the same answer by Wilson slab independence. Therefore $\|C_d F\|\le\|C_0 F\|$.

Draw the two end slices $x,y$ with the original joint law and two independent bridges from $x$ to $y$ of length $L+d$ given those ends. Reflect the second to negative times. Write $Q_d$ for this probability on the circle of length $R+2d$. It is invariant under spatial translations and satisfies

$$
      Q_d((\Theta F)G)=\langle C_d F,C_d G\rangle_\omega,\qquad
             0\le Q_d((\Theta F)F)\le \omega((\Theta F)F).        \tag{1}
$$

In particular either one-sided marginal on a fixed strip is the original one with the prescribed reflection. The constructions and the estimates in this note are at finite cutoff before passing to the ordered limits.

With the [Perron normalization](finite-period.md) at the original spatial side, write $\nu_t$ for the **unnormalized** loop law at length $t$, of mass $Z(t)=\operatorname{Tr}K_t$. All $\nu_t$ use the same bare coefficient and same spatial side. The two endpoint weights in $\nu_{R+2d}$ are $K_{L+d}(x,y)^2$, while the desired ones are $K_{L+d}(x,y)K_{L-d}(x,y)/Z(R)$. Consequently

$$
         dQ_d=\frac{1}{Z(R)}
                  \frac{K_{L-d}(x,y)}{K_{L+d}(x,y)}\thinspace d\nu_{R+2d}.
$$

The denominator is positive. Its inverse will not be bounded pointwise.

## 2. A fourth moment comparison on the original law

For a real bounded cylinder $H$ supported within the open central half $(-R/4,R/4)$, let $\Theta'$ be reflection at $R/4$ on the **original cube**. Then

$$
 \boxed{\quad
     |Q_d H|\le e^{b_R}
              \big[\omega(H^2\thinspace \Theta' H^2)\big]^{1/4},
 \qquad
 b_R=\tfrac12\log Z(R-2d)+\tfrac14\log Z(R+4d)-\tfrac34\log Z(R).
 \quad}                                                         \tag{2}
$$

We use gauge-invariant tests, including any number of spatial translates inside the same time range. First apply Cauchy–Schwarz against $\nu_{R+2d}$. The square integral of the kernel ratio is exactly $Z(R-2d)$. For the other factor,

$$
  \int H^2\thinspace d\nu_{R+2d}
       =\operatorname{Tr}\big(V_{R/2}(H^2) K_{R/2+2d}\big)
       \le \big[Z(R)\omega(H^2\Theta' H^2) Z(R+4d)\big]^{1/2}.
$$

Here $V_{R/2}$ is the inserted transfer on the central half with the half spatial weights at both ends. The Hilbert–Schmidt norm formula places the reflected copy on the original cube. This proves (2).

The function $g(t)=\log Z(t)$ is decreasing and convex by positivity and Hölder on the eigenvalue list. Thus $b_R\ge0$. At an admitted fixed comparison length $R_0$, [far information (1)](far-information.md#1-a-fixed-time-trace-in-growing-spatial-volume) gives $g(R_0)\le C R^3$. Slope comparison from $R_0$ to $R-2d$ gives, on the tails,

$$
              0\le b_R\le \frac{d\thinspace g(R_0)}{R-2d-R_0}
                                       \le C d R^2=o(R^3).        \tag{3}
$$

For fixed $R$ this can be very large. Its role is in the logarithm of a test with order $R^3$ disjoint translates. Only the trace estimate on the **original transfer** is needed. In particular (2)–(3) do not require the extension of the blocking argument to [a long time box](long-time-box.md).

## 3. Recovering a cell bound with its original constant

Take a real product $A=\prod_{\alpha=1}^p A_\alpha$ of gauge-invariant cylinders located in distinct cells of a common reflection tiling of side $s$ on the original cube. Use also distinct cells for the reflected cluster $\Theta' A$, taking a common tiling on which every factor fits strictly. Supports and relative positions are fixed in physical units or bounded with fixed margins. Allow cutoff-dependent formulas with a common bound $\prod_\alpha\|A_\alpha\|_ \infty\le B$ on the tails. For each $\alpha$, let $z_\alpha$ bound its [replication seminorm (23.9)][chess] for the required placements and reflections. Include the reflected cluster when taking these bounds. Then

$$
              \boxed{\quad
                \mathcal U\left[|Q_d A|-\prod_\alpha z_\alpha\right]_+
                                         =0 .
                    \quad}                                      \tag{4}
$$

Here $\mathcal U=\limsup_R\limsup_{a\downarrow0}$, and one can also take any admissible diagonal sequence with the stated bounds. All sides $s$ used below are allowed fixed grid spacings. One may choose the tiling as needed for each finite list.

Choose $N\ge c_A R^3$ spatial translates by multiples of $s$ separated sufficiently that all occupied cells of all clusters are distinct. Their reflections are separated as well, and lie in a disjoint time band. This packing is needed only for a fixed pattern. Denote the translates by $A_x$ and use $H=\exp(\lambda\sum_x A_x)$ for $\lambda>0$. By Jensen and (2),

$$
       \lambda N Q_d A
            \le b_R+\tfrac14
                     \log\omega\left(
                    \exp\left[2\lambda\sum_x(A_x+\Theta' A_x)\right]\right).
$$

Expand each of these $2N$ exponential factors. The linear term costs $2\lambda\prod z_\alpha$ by the chessboard inequality. At order $v\ge2$ the product remains a product in distinct cells with one factor $A_\alpha^v$ per occupied cell, so its cost before the scalar coefficient is at most $B^v$. These bounds apply simultaneously to each choice of powers since the clusters occupy disjoint cells. Summing gives

$$
    \omega\left(\exp\left[2\lambda\sum_x(A_x+\Theta' A_x)\right]\right)
       \le \left(1+2\lambda\prod z_\alpha+
                           e^{2\lambda B}-1-2\lambda B\right)^{2N}.
$$

Use also $-A$ and $\log(1+x)\le x$ for $x\ge0$. This gives the explicit upper error

$$
             \frac{b_R}{\lambda N}
                      +\frac{e^{2\lambda B}-1-2\lambda B}{2\lambda}.
                                                                    \tag{5}
$$

Take the physical limits, then $\lambda\downarrow0$. This proves (4). The placement of $A$ can cross the joining plane. The chessboard inequality was used only on the ordinary Wilson cube. There is no assertion of reflection positivity for $Q_d$ in other directions.

One consequence of (4) is important for cutoff fields. Take **bounded** grid approximations first, passing through both physical limits for each fixed approximation level. At that stage $B$ may depend arbitrarily on the approximation. A small seminorm of the discrepancy then survives in (4) without multiplying it by that large $B$.

## 4. A limiting operator on physical vectors

It suffices here to use point words of the real reflection-even $O=T^E_{44}$ on the union of the fine physical grids, at distinct strictly positive times or at separated positions in the positive half. Use their actual literal cutoff representatives in (1). Products on a single side have an antipodal squared norm given by a separated reflection. The fixed-grid convergence of [Corollary 29.4][limits] and the selected period extraction identify their limiting Gram matrices with those of the physical reflection Hilbert space, **before phase selection**. The same holds for finite linear combinations.

Along any ordered extraction take a further simultaneous limit of the left Gram matrices in (1) on this countable family. They are bounded as forms by the right Gram matrices. Hence there is a positive contraction $B_d$ on the closed span such that

$$
               \lim Q_d((\Theta F)G)
                       =\langle\psi_F,B_d\psi_G\rangle .          \tag{6}
$$

Here $\psi_F$ is the usual positive-time vector. Extend the operator by zero off this span if necessary. The notation permits dependence on the extraction, including the choice of displacement. An extraction for any fixed list under study can always be included. Take the mesh subsequences at each period first, then the period subsequences. No interchange of physical limits is used.

On either open half all the vectors are smooth in separated positions by the original reflected Gram bounds. The question is whether the expression glues smoothly when an insertion passes **through zero** and changes sides in (6). A bound by the two Hilbert norms alone would be singular at this crossing. The next step uses (4).

## 5. Smooth matching through time zero

Keep zero, one or several other stress insertions fixed at mutually separated grid positions, all off the joining plane. Put one distinguished stress at $(\mathbf x,t)$ with $|t|\le t_{\ast}$, where the others have time distance at least $2t_{\ast}$ from zero. Call the resulting limiting function from (6) $u(t,\mathbf x)$, initially for $t\ne0$. With all the insertions on the same side, this is the original moment. Then

$$
   \boxed{\quad u(\cdot,\mathbf x)\ \text{extends smoothly through zero},
       \qquad
       \sup_{\mathbf x,\thinspace |t|\le t_{\ast}/2}
                    |\partial_t^q u(t,\mathbf x)|\le C_{q,t_{\ast},{\rm fixed}}
                           \quad(q=0,1,\ldots).\quad}             \tag{7}
$$

In the application only one- and two-spectator cases are required. The constants can depend on their fixed separations. They are independent of $\mathbf x$. We provide the steps involving the unbounded stress.

Choose a common cell side $s$ sufficiently small compared with the mutual separations and $t_{\ast}$, and fixed for the desired difference order $q$. Use the centered link-seam geometry, with a choice of offset avoiding the finitely many positions in both the cluster and its reflection at $R/4$. The relative margins can be fixed in terms of the number of positions. Indeed shift the cell centers in each coordinate over a full cell and exclude the intervals giving inadequate margins to each of the positions, including their reflections. Work first with a fixed translated time stencil of step $\epsilon$ on one of the nested grids. Require $q\epsilon$ much smaller than the available margin and no stencil point exactly at time zero. All the terms of this stencil for the distinguished insertion lie in a **single cell**. The spatial point $\mathbf x$ may be any fixed grid point. Fit all placements on the large-period tails.

Take a finer common grid $a_l$ containing the positions, with $a_l\mid s$ in lattice units, so fine that the offset can also be chosen with cell centers on this grid. Each occupied position is now a subcell center of the aligned $a_l$ tiling. The odd length ratios ensure this alignment also for every reflected copy. For a cylinder in such a subcell, its $s$-cell seminorm is at most the $a_l$-cell bound for its centered copies. Indeed one occupied subcell per replicated large cell and identities in all others give this inequality by (23.10) after taking the large-cell replication root. Keep $a_l$ fixed for this stencil.

Use the [actual bounded approximations of Lemma 33.1][match] on that grid, with matching level $k$ going to infinity **after** the two physical limits. At fixed $k$ the normalized difference at step $\epsilon$ of the bounded approximations is a bounded cylinder, as are all the spectators. By the signed estimate on [p. 340][pull], the $s$-cell error from replacing the literal difference is at most $2^q\epsilon^{-q}\eta_{k,l}$, with $\eta_{k,l}\to0$ for fixed $l$ and $\epsilon$. Every other replacement costs at most $\eta_{k,l}$. The triangle inequality here is in the cell seminorm on the original cube.

For the literal normalized difference the $s$-cell bound is independent of $\epsilon,l$ by [Theorem 29.2 and Remark 29.3][derivatives]. In detail, write a forward difference over $\epsilon$ as the average of translated one-mesh normalized differences and iterate $q$ times. The translates stay within the margin of the original cell. The compatible link-cell estimate (29.6) uses the bracketing by aligned offsets on pp. 322 and 325. Equivalently, refine the fixed cell once by a sufficiently fine **fixed** grid and bracket the whole one-mesh stencil by those centers using (23.11). A centered copy in that fixed subdivision then obeys (29.6) with constants depending on $q$ and the fixed margins only. The spectator bounds are the order-zero ones. These calculations are for the original cutoff cylinders, so a change of the offset of an insertion does not recalibrate its coefficients.

Apply (4) with the bounded difference as one factor and the bounded spectators as the other factors. To identify its left side with the finite difference of (6), expand this **fixed** difference on that side. At each nonzero stencil time, every word lies strictly on its own side once $k$ is large. Its approximation error in the original antipodal norm goes to zero by the same centered discrepancy bound, telescoping products in the separated reflected Gram calculation on a sufficiently fine fixed grid. By (1) the error also tends to zero for the $Q_d$ pairing. The displacement $\epsilon$ and all nonzero time margins are fixed in this passage. Thus

$$
               |\Delta_\epsilon^q u(t,\mathbf x)|\le C_q          \tag{8}
$$

for every sufficiently small such $\epsilon$ and every fitting stencil avoiding zero, **including stencils straddling zero**. Here $\Delta_\epsilon$ is divided by $\epsilon$. The constants on the right come only from the fixed cell bound. Neither the potentially tiny grid used to fit the stencil nor the large supremum in (5) remains. Density and one-sided continuity extend (8) to all fixed spatial points, times and small steps at which the finitely many times avoid zero.

On either open half the ordinary derivatives through every order are bounded up to zero by (8) and smoothness there. Each derivative has a one-sided limit by the bound on the next derivative. For order $j\ge0$, suppose the lower jets already agree. Apply (8) at order $j+1$ to the stencil starting at $-\epsilon/2$. Only the first value lies on the negative side. Subtract the Taylor polynomial of degree $j$ from the positive side, which has zero $(j+1)$-st difference. The remaining numerator is the order $j$ jump times $( -\epsilon/2)^j/j!$ up to sign and $O(\epsilon^{j+1})$. Estimate (8) forces the jump to vanish. Start with $j=0$. This proves (7) for every fixed order. No analyticity at the joining plane has been used.

This argument needs only bounded readings when applying the change of law. It provides regularity of the **limiting matrix elements** of (6). In particular it gives no bound on a literal stress squared at a coincidence in the modified law.

[derivatives]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=321
[limits]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=326
[chess]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=261
[match]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=336
[pull]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=340
