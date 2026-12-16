# Passing through strongly coupled sets of exchange signs

**Working derivation · Astra 6.3**

Here is the finite probability estimate for [exchanging whole blocks of the stopped field](corridor-screening.md). Two probability samples can exchange a block by a binary choice. Close to exceptional sets an arbitrary number of choices may be strongly coupled. We allow them to form one group, give its full internal law to the calculation and estimate only the transmission out of it. The estimate below uses no positivity of individual couplings.

## 1. Conditional influence by paths without repetitions

Take a finite set of binary sites on a four-dimensional grid or torus, with integer maximum distance $d$, and one extra sign $*$. This last sign will represent everything beyond a prescribed observation region. Use a strictly positive weight $W$, invariant under simultaneous reversal of all signs. Let $\Delta_{ij}$ be the maximum absolute mixed finite difference of $\log W$ on changing $i,j$, over all fixed remaining signs and both choices at each site. Give each ordinary site $i$ a nonnegative integer $s_i$ measuring distance to the terminal set.

Partition the ordinary sites into groups. Some groups are terminal. Suppose, for fixed $a>0$, $\lambda>0$,

$$
  \Delta_{ij}\le a e^{-\lambda d(i,j)}
       \quad(i,j\text{ in different groups}),\qquad
  \Delta_{i*}\le a e^{-\lambda s_i}
       \quad(i\text{ outside terminal groups}).                    \tag{1}
$$

Within a group no bound is imposed. Put $s(A)=\min_{i\in A}s_i$ and $d(A,B)=\min_{i\in A,j\in B}d(i,j)$. For a given site $i$ let $A_0$ contain it. Its contribution to the difference between the two laws conditioned on the terminal sign is bounded by the following path sum. At a nonterminal group $A$ allow a step to another group $B$ of weight

$$
                  C_\lambda a |A|^2 e^{-\lambda d(A,B)/2}
$$

and a final step to $*$ of weight $C_\lambda a |A|^2 e^{-\lambda s(A)/2}$. Stop with weight one upon entering a terminal group. Sum the products over paths starting at $A_0$ and ending by one of these rules, **without repeating any group**. Denote the sum by $P_i$. For a function $F$ of the signs in a set $S$ of ordinary sites,

$$
   \big|\mathbb E[F\mid *{=}+]-\mathbb E[F\mid *{=}-]\big|
                          \le 4\|F\|_\infty\sum_{i\in S}P_i .      \tag{2}
$$

Only a fixed numerical factor is needed here and it can be enlarged. For $\lambda\ge1$ a common $C_\lambda$ suffices.

To prove this allow any positive law on a subset of whole groups and ${\ast}$ satisfying (1), including after fixing other signs. For an available group $A$ let $D(A)$ bound the oscillation of the expected terminal sign on fixing the entire assignment in $A$, uniformly over such laws. Use 2 for a terminal group. For a nonterminal group fix two assignments and let $W_0,W_1$ be the resulting weights on the remaining sites. Their interpolated weights $W_0^{1-t}W_1^t$ still satisfy (1) on the remaining sites because the log is a convex combination. No sign symmetry of these intermediate laws is required. With $G$ equal to the sign at ${\ast}$, the expectation difference is

$$
                   \int_0^1\operatorname{Cov}_t(G,D)\thinspace dt,\qquad
                       D=\log W_1-\log W_0 .
$$

Changing one remaining sign $k$ changes $D$ by at most $a |A| e^{-\lambda d(A,k)}$, by telescoping the changes in $A$. Use $s(A)$ for $k=*$.

First telescope $D$ in $*$, bounding this part of the covariance directly by twice the last bound. For the other part order the ordinary sites by increasing distance to $A$. Start at a reference assignment and insert their actual values one at a time. Each difference at $k$ has supremum at most $a|A|e^{-\lambda d(A,k)}$ and depends only on ordinary sites at distance at most $d(A,k)$. Condition $G$ on all the groups intersecting that ball. The range of this conditional expectation is bounded by the sum of their individual $D(B)$ for the problem **with $A$ removed**. Indeed change their assignments one group at a time, keeping the other conditioned groups fixed. The same proof allows these other groups to have been removed from the outset. Thus one may induct with the path bounds on the full remaining set, which dominate those on its subsets.

Multiply the range by the supremum of the telescoping difference to bound the covariance. Summing over $k$ at distance at least $d(A,B)$ costs at most $C_\lambda |A|e^{-\lambda d(A,B)/2}$ apart from $a|A|$, by the four-dimensional count around each member of $A$. This gives the proposed recursion for $D(A)$, with the factor two at the endpoint. Removal of $A$ at every step proves the path bound by induction.

For the original symmetric law $G$ has zero mean and both terminal choices have probability $1/2$. Condition $G$ on all groups meeting $S$. Its range is bounded by the sum of their oscillations, by the same telescoping with the other groups fixed. Using $\mathbb E[F\mid *{=}+]-\mathbb E[F\mid *{=}-]=2\mathbb E[FG]$ gives (2). The bound does not require independence of the variables within any group.

## 2. A random partition

Suppose now that the entire sign problem, including the partition, depends on a random unordered pair of configurations. We use the deterministic estimate first at each pair. The geometric inputs for averaging are as follows.

* At some sites $i$ draw closed grid balls of positive integer radius $r_i$. Form components of the union by joining intersecting or adjacent balls, including **all** sites in them. Sites outside the union form singleton groups. The balls can include inactive grid positions when connecting the components. The paths in §1 use the actual ordinary signs in a group.
* The occurrence of a prescribed list of such balls with disjoint enlarged witness regions is bounded by $\exp[-L_0\sum r_i]$. We will use lists of disjoint balls, each containing its own witness region **strictly inside**, with disjointness of the balls ensuring that of these regions. The probability bound is required for these lists only.
* Suppose $s_i$ is distance to the set of grid sites outside the ordinary region, and a terminal group has a ball reaching this outside set, or reaching its one-site collar. We allow entrance to the terminal set to be counted at its first contact. The same estimates hold with a fixed increase in the ball radii before the test.

For $L_0$ sufficiently large and $a$ sufficiently small in (1), there are constants $C,c>0$ independent of the number of sites such that

$$
                           \mathbb E P_i\le C e^{-c s_i}.           \tag{3}
$$

Here no uniform bound on the size of every group is imposed.

First, for a list of specified entry points in **distinct** groups, a requirement of diameter at least $d_\nu\ge1$ in some of these groups costs at most

$$
                    C^n\exp[-c' L_0\sum_\nu d_\nu] .              \tag{4}
$$

Diameter here can be taken on the entire connected union, before restricting back to available signs. Distances use the finite torus. Balls of radius comparable to or larger than the torus diameter can retain the size of the witness in the counting bound.

For the proof in each required group take a greedy disjoint selection of balls in decreasing size. Balls enlarged by a fixed factor now cover the original union and are connected after a further fixed enlargement. From the entry point to a point at distance at least half the required diameter there is a simple chain of such enlargements. The sum of their original radii is at least a constant times the required diameter. For fixed entry point and total radius $p$, the number of possible chains is at most $C_1^p$. There are at most $2^p$ radius compositions. The possible centers at successive contacts cost at most $C(1+r_j+r_{j+1})^4$ at each step, and $C(1+r_1)^4$ at the start. Their product is bounded exponentially in $p$. All **original** selected balls in this chain and in the chains for distinct groups are disjoint. Use the joint probability bound once on that list and sum the resulting geometric series. This proves (4). In particular the proof counts long connections rather than every possible interior of a large group.

For completeness expand a path from §1 using an entry site $x_\nu$ and an exit site $y_\nu$ in each group. For a step to another group sum over all exit and next entry sites with cost $e^{-\lambda d(y_\nu,x_{\nu+1})/2}$, an upper bound because some pair attains the minimum. Use the same rule with $s_{y_\nu}$ at a final weak step to $*$. For termination in a terminal group no exit site is needed. Use the integer diameters $d_\nu$ of the corresponding unions, zero for an uncovered singleton. A group has at most $C(1+d_\nu)^4$ sites. Thus $|A|^2$ costs a fixed eighth power and the choices of the exit a fourth power. For a terminal group $s_{x_\nu}\le d_\nu+O(1)$. For every contributing path,

$$
       s_i\le \sum_\nu d_\nu+
                    \sum_\nu d(y_\nu,x_{\nu+1})
                      +\text{final weak distance}+O(1),
$$

using zero for the final weak distance if absent. Sum over the prescribed entry and exit sites and diameters. Keep the condition of distinct groups in taking the probability bound (4), then drop all spatial exclusions for the upper estimate. Reserve a small exponential of each distance and diameter to obtain $e^{-c s_i}$. The remaining diameter sums including the twelfth powers are bounded by a constant per group. The remaining distance sums over the next entry site converge by the grid count. Thus paths with $l$ weak steps cost at most $C(C'a)^l e^{-c s_i}$, including either ending. Take $C'a<1/2$ to prove (3).

This argument permits a small coupling bound **between** the random groups. Even a very strongly coupled group costs its volume powers only once along a path. Both the estimate and the partition are finite probabilistic calculations.
