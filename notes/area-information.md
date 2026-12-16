# How much information crosses a fixed physical gap?

**Working derivation · Astra 6.3**

The [boundary overlap tests](box-variance.md) involve probability laws on sets of links of diverging size. Here we bound an information integral on the **actual Wilson law** across a physical separation, uniformly as the fine spacing goes to zero. The bound is linear in the number of spatial surface patches. One can use the entire exterior as the second observation. We also obtain an exponentially small error for computing the information at a fixed physical resolution.

Write $I(A;B)$ for mutual information of the indicated random variables, in natural logarithms, using relative entropy from the product of their marginals. Conditional information includes averaging over the conditioning variables. Use $U_i$ on the unmodified Wilson measurement chain and the high-level hypotheses of [posterior screening](posterior-screening.md). All the underlying observations and joint laws are positive.

## 1. Statement

Let $S$ be a set in physical coordinates on the original cube. Take $U$ to be the fine links in $S$, $V$ any fine links outside the distance $r$ neighborhood of $S$, and $N$ a cover count of $S$ by cubes of side $r$. Use maximum distance on the torus. Assign links by initial sites, allowing harmless fixed reductions of the separation to include endpoints. Let

$$
     B_i=\widehat\beta_i,\quad D_i=\lceil B_i^{32}\rceil,\quad
     \lambda_i=a_{i-1}D_i,\qquad \lambda=\lambda_{m+1}.
$$

For $m$ sufficiently high, $n\ge m$ and $r\ge C_0\lambda$, use the actual stopped field $X=U_m$. Denote by $X_A$ the links within $r/3$ of $S$, and by $X_B$ the links outside its $2r/3$ neighborhood. Then

$$
       \boxed{\quad I(U;V)\le I(X_A;X_B)+
                         C N B_{m+1}^C e^{-c r/\lambda} .\quad}    \tag{1}
$$

In particular

$$
             I(U;V)\le C N B_m(1+r/a_m)^4+
                         C N B_{m+1}^C e^{-c r/\lambda}.          \tag{2}
$$

The constants are independent of the period and cutoff on the admitted tails. For any fixed $r>0$ these bounds are finite per initial covering cube. There is no cost for the number of fine coordinates revealed outside the gap.

For example, consider **all** links inside a cube of physical side $s$ and all links outside its radius $r$ enlargement. The fine links in a one-plaquette inner collar separate the inside from the outside by the Wilson action. By the chain rule one can take just this inner collar as $S$ in (1). Thus

$$
             \boxed{\quad I(\text{inside};\text{outside})
                             \le C_r(1+s/r)^3 .\quad}              \tag{3}
$$

The same power holds for one full spatial section of side $s=R$ with a time buffer, or for a whole slab with its two boundary collars. This is a classical mutual information estimate in the Wilson probability. We do not identify it with the entropy of a quantum reduced state.

## 2. A pinned one-step estimate

Use $Y=U_i$, $W=U_{i-1}$. Fix a deterministic tree in each projection block. Use the independent Haar gauges and tree-fixed non-tree link variables of [the joint coordinate change](joint-blocks.md#1-independent-integration-coordinates-on-the-joint-law). Denote the latter group coordinates by $y_e$, **before** dividing by the lift of $W$. Their law with $W$ is independent of the internal gauges. Indeed both the incoming marginal and the root-covariant joint density are invariant under the internal gauge changes. The auxiliary choice of trees is not an output observation.

Fix one coordinate $y_e$. Keep an arbitrary collection $\mathcal A$ of $W$ links containing all those within $d$ output sites of its projected position, with $d\ge C D_i$. Keep also a list $\mathcal P$ of other tree-fixed input coordinates, with their corresponding lifted $W$ links in $\mathcal A$ whenever the lift is not identity. Take $\mathcal V$ to be any unobserved $W$ variables and any tree-fixed input coordinates at projected distance at least $2d$ from $e$. Then

$$
         I(y_e;\mathcal V\mid W_\mathcal A,y_\mathcal P)
                            \le C B_i^C e^{-c d/D_i}.             \tag{4}
$$

No uniformity over imposed values of the pins is required.

For total variation use the [one-step two-copy proof, §§2–8](posterior-screening.md#2-failure-pattern-in-two-copies) with the following changes.

* The pinned input coordinates give **equal relative group coordinates** on the two lines, because the required lift is common. Keep them fixed in all exchanges. Enlarging the common $W$ data beyond the required collar is allowed. All free $W$ still move as one outside sign. Every paired bottom plaquette retains an original value.
* In the active domains delete the pinned coordinates. If a pinned value fails a chart test, count the failure and its surrounding ball just as before. Otherwise it is a fixed small argument in every active stencil in which it participates. The active Hessian is the principal restriction of the same Hessian on the product of relative log balls. The lower bound, absolute row bounds and the weighted perturbation bound of [§§4–5](posterior-screening.md#4-the-actual-density-on-the-active-domain) persist. A pinned relative group variable outside these balls is already behind the failure collar. All mixed changes between frozen signs are on subsets of the original tiles, with no change to the common marking or the contact distances.
* The conditional pair has the original single-line marginals after averaging the pins and observed $W$. Thus [the simultaneous failure estimate](posterior-screening.md#2-failure-pattern-in-two-copies) still holds on their union by the same Cauchy–Schwarz argument. All permutations preserve the free product reference law with common pins. One may restore independent internal Haar rotations when using a full-measure representation, as in [the proof for raw links](posterior-screening.md#8-uniformity-over-tests-of-the-joint-data). The conditioning and the exchanges in the argument itself are in the tree-fixed coordinates. An input read in the remote terminal may use the corresponding free $W$ values as well, since these belong to that same sign.

The inner terminal contains just a fixed number of tiles. The result is a mean conditional total variation bound $C e^{-c d/D_i}$ for the conditional law of $y_e$ with and without $\mathcal V$. This proof would not allow an unobserved varying lift on an intervening pinned coordinate. The placements in §3 ensure the common-lift condition.

To go from this bound to (4), the conditional density of $y_e$ with or without the extra data has log oscillation at most $C B_i^C$. To see this first fix all other coordinates and $W$. The true input density changes in log by at most $C B_i$ per link by [last-noise positivity](patch-repair.md#2-a-lower-bound-for-one-isolated-cluster), or by the bare action. Changing one tree-fixed non-tree link changes one input link when the internal gauges are held fixed. In the actual observation kernel use independent reference random numbers to produce the physical shared choices. Only a fixed stencil of output predictors can change, with at most $C(1+J_i+L_i)^C$ possible rows. Each affected translated product noise density changes by a factor at most $\exp(C B_i)$, regardless of which branches were chosen. The remaining factors coincide pointwise in the common random numbers. Integrating gives the stated ratio bound even if individual discrete tables have zero entries. Marginalizing any subset of the other variables preserves the ratio inequality by positivity.

After normalization each of these one-coordinate densities relative to Haar is between $\exp(-C B_i^C)$ and $\exp(C B_i^C)$. If they are $p,q$, then

$$
         D_{\rm KL}(p\Vert q)
           \le\int(p-q)\log(p/q)\le C' B_i^C\|p-q\|_{\rm TV}.
$$

Average over all the conditioning data. This proves (4). It avoids the large logarithmic price of bounding a whole slice density at once.

## 3. Adding one coordinate at a time

At level $i$ suppose the inner and outer inputs lie within $u_i$ and beyond $r-u_i$ of $S$ respectively, with $u_n=0$. Assign

$$
          v_i=\frac r{100}(3/4)^{i-m-1},\qquad u_{i-1}=u_i+4v_i .
$$

The total enlargement is less than $r/3$. As in [nonlinear screening (3)](nonlinear-screening.md#2-paying-for-the-support-just-once-at-each-step), on the high tail

$$
               \frac{v_i}{\lambda_i}\ge
                    \frac{r}{100\lambda}(3/2)^{i-m-1}.
$$

Use the large constant $C_0$ in §1 for all rounding and margin conditions.

At this step replace the two input lists by the tree-fixed coordinates in all blocks needed for their links and endpoint gauges. This can only increase the mutual information by data processing. The two sets of internal Haar gauges are disjoint, independent of each other and of the other coordinates, so can be deleted in this upper bound. Call the resulting group lists $A,B$. The enlargement costs $O(a_{i-1})$. Let $A',B'$ be the $W$ lists within $u_{i-1}$ and beyond $r-u_{i-1}$ of $S$. They include every lift in their corresponding input list. The chain rule gives

$$
 \begin{split}
       I(A;B)&\le I((A,A');(B,B'))\\
             &= I(A';B')+I(A;B,B'\mid A')+I(B;A'\mid B').
 \end{split}                                                     \tag{5}
$$

This is an inequality on the true joint probability. Each step retains the first term on the last line with coefficient one.

Expand the second term there by revealing $A$ one coordinate at a time. Use (4) with common observations $A'$ and all preceding coordinates of $A$ as pins. The distance $d$ can be taken as $v_i/a_{i-1}$ with a fixed factor for rounding. There are at most $C N(1+r/a_i)^4$ such coordinates. All the unobserved $B'$ and the remote $B$ are allowed in (4).

Expand the third term by revealing $B$ one coordinate at a time with $B'$ common. Again every earlier pin has common lift. Now for a position at distance $s$ from $S$ one can use

$$
           d\ge c \left(v_i+(s-r)_+\right)/a_{i-1}
$$

after rounding. Indeed all unobserved $W$ positions lie within $r-u_{i-1}$ of $S$, while the input list starts beyond $r-u_i-O(a_{i-1})$. Thus one can sum the exponentials in (4) without paying for the whole exterior. The number of positions within $r+(j+1)\lambda_i$ of $S$ is at most $C N(1+(r+(j+1)\lambda_i)/a_i)^4$. Use the above bound for the first such band and sum $e^{-c j}$ times these counts for the successive bands. The torus can only decrease the covering count.

Together the two terms in (5) besides $I(A';B')$ are at most

$$
               C N B_i^C (1+r/\lambda_i)^4 e^{-c v_i/\lambda_i},
$$

using $\lambda_i/a_i=L_i D_i$ and the slow schedule. Put $j=i-m-1$. Then $B_i\le 2^j B_{m+1}$ and $r/\lambda_i=100(4/3)^j v_i/\lambda_i$. The exponential absorbs the powers of $v_i/\lambda_i$ and the remaining exponential in $j$, by the lower bound above. Sum through $n$ and enlarge the final $A',B'$ to the regions in §1. This proves (1).

At the stopped field there are at most $C N(1+r/a_m)^4$ links in $X_A$. The last-noise bound on log oscillation per link is $C B_m$ for the actual unconditioned marginal, including at a bare stop. Thus given any $X_B$ its conditional density on $X_A$ relative to Haar is at most $\exp(C B_m |A|)$. Its mean relative entropy against Haar bounds the mutual information by the chain rule, proving (2).

## 4. A quantitative width bound and a variance consequence

For $r\downarrow0$ one may take

$$
                        C_r\le C(1+\log(1/r))^{129+o(1)}
                                                                    \tag{6}
$$

in (3) on sufficiently fine tails. Indeed use the first high $m$ with $r\ge K\lambda_{m+1}\log B_{m+1}$, with $K$ fixed sufficiently large for the polynomial in (1). By minimality, $r/a_m\le C L_m B_m^{32}\log B_m$ and $L_m=B_m^{o(1)}$. Thus $\log(1/a_m)\sim\log(1/r)$ and the first term of (2) costs at most $C N B_m^{129+o(1)}$. This large logarithmic power is only a consequence of the convenient tile choices. For a fixed gap there is no logarithm of the **cutoff**.

For the comparison with the [variance recursion](box-variance.md), one immediate consequence is an averaged bound for the unpinned center. For any bounded $F$ of $U$, Pinsker's inequality conditional on $V$ gives

$$
       \operatorname{Var}(\mathbb E[F\mid V])
                              \le 2\|F\|_\infty^2 I(U;V).
$$

The contribution lost in one step can be bounded directly from (4). For every normalized bounded one-coordinate read $|F(y_e)|\le1$, revealing the remote list in addition to the stated observations and pins increases its mean squared prediction by at most $C B_i^C e^{-c d/D_i}$. This is a bound with pins on the actual trajectory. The entropy estimate also deals with the complete original input lists at a fixed positive distance. It proves finiteness. The small ratio required in the box test remains open for the retained fields.
