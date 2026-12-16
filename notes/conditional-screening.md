# Exponential screening of the discarded variables at a fixed Wilson level

**Working derivation · Astra 6.3**

We want a positive physical rate on the original Wilson measurements. Here is a rate for the part of their correlation arising **above a fixed physical level**. It is uniform in the period as well as the fine cutoff. The remaining correlation can be tested on that one level with exponentially localized insertions. This is a result on the actual unmodified measurement chain. It does not use any assumption about the speed of the link dynamics.

The issue in iterating this statement is normalization. In [the two-copy estimate](iterated-seams.md) the probability of a large exceptional group was bounded on the entire torus at fixed period. Here we retain all groups. We use a sum over two copies in which the unobserved, disconnected parts recombine into **positive marginal densities**. We only need a sparsity estimate along connected sets reaching the test distance.

## 1. Statement and inputs

Fix a sufficiently fine but **fixed** stop $m$ and write $X=U_m$. Take a finer cutoff $n\ge m$. A real bounded pair of observations $F,G$ on the joint chain, with anchors $x,y$ at level $m$, is admitted if the four unnormalized densities with insertions $1,F,G,FG$ at that stop have the common [source representation (22.7)–(22.8)][multiple] with the following bounds.

* Write $B=\widehat\beta_m$, $r=\lceil(\log B)^2\rceil$, $\varpi=\exp((\log\log B)^2)$, $t=\varpi/\sqrt B$, $w=\exp(-\varpi^{1/5})$. The vacuum forced terms obey the [site-hit bound (1)](patch-repair.md#2-a-lower-bound-for-one-isolated-cluster) with an arbitrarily large **fixed** exponent $A$ chosen below. Use the same real density and clipped bulk estimates as there. All constants, covers and charts use the slow schedule of [coarse flags](coarse-flags.md#which-schedule-and-density-estimates-enter).
* Each marked coefficient of the regular exponent and each marked alternative of a forced coefficient has a complete support $Z$ containing its marks' anchors. Keep the final one-plaquette reads of [§7.4][vacuum] as well. At each of the two marks the sum of absolute value bounds of the terms containing it, weighted by $\exp(A d_r(Z))$, is bounded by a fixed constant $D$. This constant can depend on the preparation and $m$, independently of the period, cutoff and separation on the tails. A scalar singleton in the exponent can use its own anchor as support. The norm is taken before the normalization by the observed marginal. Here $d_r$ is the minimum number of radius $r$ balls covering the support with nearest-neighbor connected union.
* The same singleton expression is used when the other marker is removed. The vacuum terms are unchanged on deleting all markers. These are precisely the consistency rules for the two square-zero markers of (22.7). The [application to the matched readings](coarse-rate.md) checks these inputs at a single stop for all sufficiently large fixed matching levels. The extra exponents are simultaneous finite demands in the pre-block choices of §§16.1 and 22.1.

Use native distances and put $b=\lceil B^{12}\rceil$. For a positive dimensional constant $c_0$ and a finite $C$ depending on the stop and observations,

$$
  \boxed{\quad
     \mathbb E|\operatorname{Cov}(F,G\mid X)|
                   \le C e^{-c_0 d(x,y)/b} .\quad}                \tag{1}
$$

With just the singleton hypotheses let $f(X)=\mathbb E[F\mid X]$. If $X_{x,L}$ denotes the observed links in a radius $L$ box, then

$$
     \boxed{\quad
        \|f-\mathbb E[F\mid X_{x,L}]\|_1
                          \le C e^{-c_0 L/b} .\quad}              \tag{2}
$$

For (2) use $L$ up to a quarter of the native period. Both constants may absorb bounded native distances at the fixed stop. The side can be assumed larger than $10b$. The law of $X$ may change with $n,R$ throughout. These estimates do not require a separate Gibbs expansion convergent on all configurations after conditioning.

## 2. Repairing a prescribed subset

Use the [filling construction](patch-repair.md#1-filling-a-marked-region) with $l=\lceil C_{\ast}/\sqrt t\rceil$, and small cells of sides between $l$ and $2l$ in native units. Mark a cell if it contains a plaquette with chord above $1/l^2$. For (1) use the configuration $X$ itself on both lines. For (2) use two fields $X,X'$ drawn independently from their conditional laws at the same observed box. Use the **union** of their markings. Each individual field has the correct marginal. We can repair the union in either field. The filling argument only requires that the unmarked cells be good.

Join marked cells that meet, including at a vertex. Write $\mathcal C$ for the resulting connected components, called groups, and $n_C$ for the number of marked cells in a group $C$. Distinct groups have distance at least $l$ between their closed cells for large $l$. A group can be large or wind around the torus. Let $X^S$ be the repaired field with original links restored in the groups $S\subseteq\mathcal C$. Then $X^{\mathcal C}=X$, and $\operatorname{Bad}(X^S)$ is exactly the union of the true flag sets $F_C$ of these groups in $X$. Indeed a changed link belongs to no unmarked cell and every plaquette it affects lies in the same group. All other plaquettes retain their status. The changes in two groups have disjoint domains of influence on plaquettes. Each $F_C$ may be empty. Use the analogous convention for $X'$.

Write the marginal density including its scalar as $p=e^V Z$, with $Z$ the sum of admissible forced products. For every $S$,

$$
     0<\frac{Z(X^{\mathcal C\setminus S})}{Z(X)}
                    \le \exp\left[B^4\sum_{C\in S} n_C\right].    \tag{3}
$$

In fact the two densities are positive by the actual last noise or the bare law. Changing at most $u$ links costs at most $C B u$ in $\log p$ and $C B^2 u$ in $V$, by [repair (2)](patch-repair.md#2-a-lower-bound-for-one-isolated-cluster). These are site-hit estimates independent of the volume. Now $u\le C l^4\sum n_C$ and $l^4\le B^{1+o(1)}$. This proves (3). There is **no factor per untouched group**.

The identities at partially repaired fields may use full-measure representatives. On each finite torus, for almost every original field, for every subset of links, almost all replacement values give a point of validity, by Fubini and equivalence to Haar. Use the strict filling margin to choose the repaired values in open neighborhoods on all replaceable links. All finitely many partial restorations can be made valid at once. For (2), when the incident cells of a group lie inside the box of agreement with their collars, use identical replacements there in the two copies. This is possible because the boundary data agree and no changed plaquette reaches another group. Use free product choices of replacement values with these coordinates shared. Each copy separately has the full replacement marginals needed for the Fubini argument. We only use pointwise bounds on the selected configurations. No change of integration variables by the repair map is made.

## 3. Expanding with the group choices retained

We detail the algebra allowing (3) to be used on **signed** terms. Omit the unmarked exponential $e^V$ at each field, so the four resulting expressions on the original field have coefficients

$$
   Z,\qquad Z\thinspace \mathbb E[F\mid X],\qquad
   Z\thinspace \mathbb E[G\mid X],\qquad Z\thinspace \mathbb E[FG\mid X].
$$

Write $Z_X(S;u,v)$ for the marked expression evaluated at $X^S$, with $u^2=v^2=0$. Its constant is $Z(X^S)$. The indices of the field arguments of all factors and their choices are unchanged. Keep all the old predicates.

Introduce a separate commuting square-zero variable $\lambda_z$ for every true flag of the full configuration. In the forced gas put $\lambda_{D_\alpha}=\prod_{z\in D_\alpha}\lambda_z$ on each label, including its marked alternatives. Drop the requirement of covering all flags temporarily, keeping all disjointness exclusions. Keep $D_\alpha=\operatorname{Bad}(X^S)\cap Z_\alpha$ as a predicate, with $Z_\alpha$ its original support. Thus a forced term always has at least one actual flag. To recover the desired polynomial take the coefficient of $\lambda_{\cup_{C\in S}F_C}$. There is no division by a forced coefficient.

Use the following finite difference for every occurrence weight $k$ including its predicates. This applies also to the regular marked terms including their masks. Let $I$ be the list of groups that could affect its reads, including final flag tests. For activated set $S$ write

$$
 k(X^S)=\sum_{A'\subseteq I\cap S}\Delta_{A'} k,\qquad
 \Delta_{A'} k=\sum_{J\subseteq A'}(-1)^{|A'|-|J|} k(X^J).
                                                                    \tag{4}
$$

The sum of the absolute bounds costs at most $3^{|I|}\|k\|_ \infty$. An $r$-ball with the one-plaquette enlargement touches at most one group since $l/r\to\infty$. Hence $|I|\le d_r(Z_\alpha)$ with a fixed factor allowed for the read convention. A forced occurrence can be nonzero only if $A'$ contains every group supplying one of its recorded flags. Each summand keeps $A'$ as a set of required activations. Several such requirements combine by **union**. In particular the coefficient attached to a chosen requirement is independent of which additional groups are active.

Take the log of the unconstrained disjoint gas with the flag and source variables. This has constant one before taking the log, since every forced label has a flag. Its connected terms are the usual overlapping tuples with weight

$$
    \frac1{q!}\sum_{\text{connected graphs on }1,\ldots,q}
                \prod_{\{i,j\}\ {\rm in\ graph}}
                     (-\mathbf1_{Z_i\cap Z_j\ne\varnothing}) .
$$

This follows by expanding the disjointness product over pairs and grouping connected components before exponentiation, with repeated labels treated as distinct occurrences. The finite nilpotent algebra bounds the number of nonzero factors by the number of flags. Add the regular marked exponent to this log. Call one term of the result an atom. It retains all its occurrences, the union of their activation sets, their flags and markers and the complete read positions. Its length $q_\nu$ is the sum of their cover numbers, at least one. For a regular term use its single cover number. Each atom's positions fit a connected union of at most $C q_\nu$ radius $r$ balls, including the final reads.

For later use fix a large numerical $D_0$. With the initial exponent sufficiently large, after a fixed rescaling of the two source amplitudes downwards the atom weights have

$$
     \sup_z\sum_{\nu:\ z\ {\rm in\ its\ original\ supports}}
                          e^{D_0 q_\nu}|k_\nu|\le \sqrt{w}.        \tag{5}
$$

Absolute values here can sum individual contributions to an atom, **after** the connected-graph cancellation for its fixed tuple. To see the bound, shrink the two marker radii so that their full weighted sums cost at most $w$ each. These scales are positive constants depending on $m,D$ only and will be restored at most once per marker. Use (4) and take $A$ larger than $D_0$ by the activation charge and two additional units. Then each original hit sum at $D_0+1$ is at most $Cw$. The absolute connected graph coefficient without $1/q!$ is at most the spanning-tree count by the breadth-first partition of [§12.2, p. 159][trees]. Summing a tree with one prescribed parent support $Z$ costs at most $\exp(Cr^4 d_r(Z)\sqrt w)$ for the child branches if their rooted hit already costs $\sqrt w$. Indeed $|Z|\le C r^4 d_r(Z)$ and the factorial for unordered children gives the exponential series. This factor fits in the unit exponent reserve. Induct in the tree height, first rooting at any occurrence through $z$. The choice of the root turns $1/q!$ into $1/(q-1)!$ in the ordered sum and gives the stated child factorials. This proves (5), including room for the regular marked terms. The construction is valid for countable lists by the absolute bounds.

## 4. Cancellation between the two copies

Exponentiate the atom sum. Each list has a factorial denominator or equivalently is an unordered collection with the exponential weights. Keep disjoint flag sets, disjoint marker sets, exact flag coverage and activation requirements contained in $S$. No other incompatibility remains **between atoms**. Original physical exclusions have already been expanded in the log. This is important for recombining the unused pieces exactly.

For (1) take the difference

$$
    Z_X(\mathcal C;uv) Z_X(\mathcal C;1)
                   - Z_X(\mathcal C;u) Z_X(\mathcal C;v).
$$

Here after the semicolon we indicate coefficient extraction, with $1$ the constant. This expression divided by $Z(X)^2$ is the conditional covariance. Join two atoms from either copy when their required activation sets have a common group. Put each mark at its atom. If the marks are disconnected, exchange between the copies the entire component of the second mark. All requirements, weights and flag coverage are preserved. Indeed any occurrence consuming a flag in a group must require that group by (4), and all occurrences touching a required group in this sense are exchanged together. This gives a sign-reversing involution. A mark with no activations is allowed, and a single atom containing both marks already joins them.

For the surviving connected component through the first mark, denote its union of required groups by $S_{\ast}$. The remaining atoms in both copies sum to

$$
                           Z(X^{\mathcal C\setminus S_{\ast}})^2 .
$$

All flags in $S_{\ast}$ are accounted for in each copy by the component and the remaining atoms require only the complementary groups. Conversely every remaining admissible expansion on those groups combines with the fixed component. The component split also splits the factorials by the binomial count of position assignments. This proves the claimed recombination even for groups with no true flags. Its normalized absolute cost is at most $\exp(2B^4\sum_{C\in S_{\ast}}n_C)$ by (3).

For (2) use the difference of the two singleton numerators times the opposite unmarked denominator, divided by $Z(X) Z(X')$. Take the connected component through the one mark in the same graph with common group indices. Every component for which the local formulas and activated evaluations coincide in the two fields cancels by the same exchange. In particular this holds if all its reads and all groups meeting them, with the necessary collars for equal repair values, are inside the box of agreement. A noncanceling component therefore reaches outside this box through a read or a group meeting a read. Include one such group in the geometric estimate even if its activation was not required in (4). It may influence a repaired value in a finite difference. The remaining factors recombine to $Z(X^{\mathcal C\setminus S_{\ast}})Z((X')^{\mathcal C\setminus S_{\ast}})$, where $S_{\ast}$ uses only the actual requirements. This costs the same upper bound. This argument uses the marginal ensembles of $X,X'$ and never needs independent flags after conditioning on their common box.

## 5. Sparsity along a connection

The following probabilities are for the observed field at the chosen fixed high level, with constants uniform in the torus size. For every prescribed list of $s$ distinct small cells the probability that they are all marked in the union is at most

$$
                             e^{-s\varpi^{\thinspace 2-o(1)}} .             \tag{6}
$$

Here the little-oh refers to increasing the fixed stop. Use the [simultaneous plaquette estimate in iterated seams](iterated-seams.md#the-two-copies-have-small-separated-groups-of-failures) at $1/l^2\asymp t$. In detail take a separated subfamily losing a fixed factor by the bounded aspect ratio. Assign witnesses among at most $C l^4$ plaquettes per cell, allocate each to one copy and use Cauchy–Schwarz on the two marginal events. On a given line take the most frequent residue of the plaquette origins modulo $L_m$ in every coordinate. The distinct chosen positions fit disjoint replication cells with this common residue. For each reflected orientation [the replication estimate](coarse-flags.md#replicate-in-the-fine-law) costs $\exp[-\varpi^{2-o(1)}]$. The loss $L_m^4=\varpi^{o(1)}$ and the witness counts fit in the exponent. On the bare level one can use the bare plaquette estimate. The use of $s$ here is arbitrary up to the number of small cells.

Tile with **larger** cells of native sides between $b$ and $2b$, joining cells at corners as well. For a prescribed root and distance $d\ge C b$ the following event has probability at least $1-C e^{-c d/b}$. Every connected set of $k\ge d/(C_{\ast} b)$ large cells containing the root cell meets at most $k$ marked small cells. Here $C_{\ast}$ is a sufficiently large dimensional constant. Indeed at each $k$ the number of rooted connected sets is at most $C_1^k$ by a spanning tree traversal. A given set meets at most $C_2 k b^4$ small cells. The number of choices of $k+1$ witnesses among them is at most $(C_3 b^4)^{k+1}$ by the binomial bound. Now use (6), $\varpi^{2-o(1)}\gg\log b$ and a geometric sum. These counts apply on the torus as well.

Consider a surviving component, with sum $q$ of its atom lengths and $u$ marked small cells in its required groups, including the possible extra group in (2). Take $d=d(x,y)$ or $d=L$ respectively. The support covers and these cells form a connected set reaching distance at least $d$ up to fixed collar losses. All the covering pieces have diameter at most $C l$ since $r\ll l$. Traverse a spanning tree on these pieces, joining centers at cost at most $C l$ per edge. This gives

$$
          d\le C l(q+u),\qquad
          k\le C(1+l(q+u)/b)
$$

for the connected set of large cells meeting the union. For the second estimate, split the traversal into successive portions of length at most $b$ with only the final portion shorter than $b$. Each portion with its $C l$ neighborhood meets a bounded number of large cells. Also $k\ge d/(C_{\ast} b)$ by the distance. Thus on the preceding event $u\le k$, and since $l/b\to0$,

$$
            u\le C(1+l q/b),\qquad q\ge c d/l .
$$

For $d\ge C b$ we have $q\gg B^4$ and $2B^4u\le q$ on the tail. This pays (3). It also gives $l^4 u\le C q$.

## 6. Summing the connected terms

Use one last tiling with sides between $r$ and $2r$. A radius $r$ ball with the read enlargement meets a bounded number of these tiles. Each marked small cell meets at most $C l^4$ tiles. Hence the connected union just constructed lies inside a connected set of at most $C_4 q$ tiles containing the root. The number of choices of such sets is at most $\exp(C_5 q)$ with constants independent of the level, by the same tree traversal. Here and in §5 the hierarchy is used only for the plaquette estimate. The three counting tilings need no arithmetic alignment with it.

For a prescribed tile set in this last count, the exponential-weighted sum of the available atom weights in either copy is at most $C q r^4\sqrt w$ by (5), using just one hit per atom. Drop all restrictions in summing their exponential products with both copies distinguished. The resulting factor is at most $\exp(2C q r^4\sqrt w)$. In doing this we are bounding the **one component** after all untouched components have been summed. We do not apply this absolute bound to the whole lattice. Each selected component uses its activation sets to specify its touched groups, so there is no further multiplicity for the choices of these groups. The optional extra group in the distance estimate need not be selected in the product. Restoring the fixed marker amplitudes costs one constant.

Take $D_0>C_5+5$ in (5), with all dimensional cover factors included before fixing the level. The total on the sparse event is bounded by

$$
       C\sum_{q\ge c d/l}
                  \exp[-D_0 q+C_5 q+q+2C q r^4\sqrt w]
                   \le C' e^{-c' d/l}.
$$

The exceptional event costs at most $C e^{-c d/b}$ times the original bounded-observation costs, since the conditional covariance is at most $2\|F\|_ \infty\|G\|_ \infty$ and a difference of conditional means at most $2\|F\|_ \infty$. This is where bounded **actual** inputs are useful. No uniform bound on the literal cutoff variance is being used. For the second estimate apply Jensen to the difference between the two conditional copies to obtain (2). Increasing the fixed constants for distances below $C b$ proves (1) and (2) as claimed.

The exponential rates here are for propagation after conditioning on $X$. Averaging over the remaining $X$ leaves the actual covariance of the two localized conditional means. The [next calculation](coarse-rate.md) keeps this contribution explicitly.

[vacuum]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=44
[multiple]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=250
[trees]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=159
