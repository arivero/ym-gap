# How far can a link change the stopped Wilson interaction?

**Working derivation · Astra 6.3**

Fix [the actual Wilson stop](coarse-rate.md) and write $\mu_m$ for its marginal and $p$ for the strictly positive density on its links. At fixed $m$ the normalization can vary with the fine cutoff and the period. We bound the response of the **full interaction** $-\log p$, including all exceptional terms. This supplies a locality estimate for physical-scale conditional updates. It is independent of the decay of the two measured observables that remains to be proved.

For different links $e,f$ at native distance $d$ between their initial sites, use $X^{a,b}$ to mean replacement of their values by $a,b\in SU(3)$. Define

$$
 \mathcal I_{ef}(X)=\sup_{a,a',b_1,b_2}
 \left|\log\frac{p(X^{a,b_1})p(X^{a',b_2})}
                  {p(X^{a,b_2})p(X^{a',b_1})}\right| .
$$

With $b=\lceil\widehat\beta_m^{12}\rceil$ and the same sufficiently high fixed stop and support assumptions as in [conditional screening](conditional-screening.md), we obtain

$$
        \boxed{\quad \mathbb E_{\mu_m}\mathcal I_{ef}(X)
                                   \le C_m e^{-c d/b} .\quad}      \tag{1}
$$

In particular this tests all possible values at the two links, with the other variables drawn from the actual law. The estimate is volume independent. We do not assume that $-\log p$ has a convergent expansion for all configurations.

## 1. Four assignments in one expansion

Use the notation of [screening §§2–5](conditional-screening.md#2-repairing-a-prescribed-subset). Mark also every small cell incident to either test link, so that the field away from the marked cells is common to the four assignments. Include all cells of every plaquette using a test link. This adds only a bounded number of small cells. If needed connect the cells at each test by adding the intervening incident cells. Denote the two corresponding groups by $C_e,C_f$. Set $B=\widehat\beta_m$. The sparse event in that calculation can now allow $2k$ marked cells in each connected set of $k$ large cells reaching the test distance. The same probability bound applies by absorbing the fixed extra count at $d\ge C b$. The geometric and cost estimates use $2k$ in place of $k$, changing only their fixed constants. In particular a connection through the marked groups alone from $e$ to $f$ is excluded on that event for such $d$.

The filling of the marked cells can be **the same** for all four configurations. The unmarked data coincide, each changed plaquette is in the marked region, and the repaired field depends only on the boundary data. Replace the test links as part of the filling. The restored choices affect only the links of their respective groups. It suffices to do this for almost every quadruple of choices for almost every common exterior, by Fubini as in [screening §2](conditional-screening.md#2-repairing-a-prescribed-subset). Smoothness of $p$ then gives the supremum in (1). The event used for the bound is common to all these assignments.

Split the density $p=e^V Z$. In $V$ the mixed difference uses only terms whose actual dependencies contain both links. These terms have total sup cost at most $C_m e^{-c d/b}$. For the regular part sum the cover hits at either link with the spare exponent and include the final flag reads. For curvature terms and transported row squares sum the true exponential path bounds at the hit. Include the logarithmic selector stencil, bounded at this fixed level. In terms reaching beyond twice that stencil a path or cover must make up the remaining distance. The inverse path rates and the selector lengths are $B^{o(1)}$ on the strengthened schedule. This proves the claimed bound for the bulk part, with no derivative of a hard test.

Write $Z_{ij}$ for the four forced sums at full activation using the two choices $i,j\in\{0,1\}$. Apply [the atom expansion](conditional-screening.md#3-expanding-with-the-group-choices-retained) to

$$
                        Z_{11} Z_{00}-Z_{10} Z_{01}.
$$

The activation polynomial is crucial. A term with a required group set $S$ can depend on the assignment at $e$ only if $C_e\in S$, since otherwise every field evaluated in its finite difference has $C_e$ repaired. Likewise for $f$. A recorded flag depending on the assignment belongs to that same group. Within the four expansions one may use formal flag variables at the union of possible sites, extracting the actual flags for each assignment.

Join the atoms of the two copies through their required groups. Treat the two test groups as additional vertices, even if they have no incident atom. When these vertices are disconnected, swap the entire component through $C_f$ between copies and interchange the $f$ assignments. This exchanges the two products. All weights and coverage requirements are preserved, including when a flag appears or disappears at $f$. Affected flag lists belong to $C_f$ and every occurrence supplying one of them is in that component. A group without atoms is also covered by this argument. The signs cancel.

For the connected component through both test groups, the unobserved products recombine exactly on their complement as in [screening §4](conditional-screening.md#4-cancellation-between-the-two-copies). For each of the two signs divide the absolute bound for its surviving terms by its **own** full positive unmarked product. The price of using the complement is at most $\exp(2 B^4 u)$ with $u$ the number of small cells in the touched groups. The traversal and sum in [screening §§5–6](conditional-screening.md#5-sparsity-along-a-connection) apply also with the root at $C_e$. Indeed the fixed testing position lies in that group, whose cells are counted. The extra forced cells at the ends cost at most fixed constants in the sparsity count. We obtain on the common sparse event

$$
                |Z_{11} Z_{00}-Z_{10} Z_{01}|
                   \le C_m e^{-c d/b}(Z_{11} Z_{00}+Z_{10} Z_{01}).
$$

For large $d$ use $|\log x|\le4|x-1|/(x+1)$ when the latter fraction before multiplication by four is at most $1/2$. This gives the logarithmic estimate for $Z$ on the event. Outside it the *total* log density has the deterministic one-link oscillation $C B$ from the last product noise, or from the original action at a bare stop. Its probability is bounded by $C e^{-c d/b}$. This proves (1).

## 2. Conditional response and the Hessian

Let $\pi_e$ be the conditional law of $X_e$ given all other links. For two exteriors differing only at $f$, the two conditional log densities differ by a function of $X_e$ with oscillation at most $\mathcal I_{ef}$. Normalization puts zero between its extreme values. Thus

$$
 \mathbb E_{\mu_m}\sup_{b_1,b_2}
          \|\pi_e(\cdot\mid X_f=b_1,\text{rest})-
            \pi_e(\cdot\mid X_f=b_2,\text{rest})\|_{\rm TV}
                                    \le C_m e^{-c d/b}.           \tag{2}
$$

One can use $\min(1,e^{\mathcal I_{ef}}-1)\le2\mathcal I_{ef}$ in this estimate.

For every fixed order the partial derivatives of $\log p$ in a prescribed list of link directions are bounded by $C_{m,\mathrm{order}}$, uniformly in the volume. Differentiate the last product noise inside the integral over the earlier fields and choices. Each derivative of the positive product divided by that product costs a fixed polynomial in the last noise parameter, even on a repeated link. The quotient rule and positivity then give the log derivatives. At a bare stop use the incident plaquettes directly.

In particular the mixed Hessian between the two normalized tangent spaces obeys

$$
  \mathbb E_{\mu_m}\sup_{a,b_1}
            \|(\nabla^2\log p)_{ef}(X^{a,b_1})\|
                                \le C_m e^{-c d/(3b)} .           \tag{3}
$$

Apply two forward differences with geodesic steps $\delta$ in the two slots. The quotient costs $\mathcal I_{ef}/\delta^2$ and the remainder $C_m\delta$ by the third derivative bound. Set $\delta=e^{-cd/(3b)}$. This proof takes differences of the **smooth total density**, so threshold or selector derivatives are unnecessary.

Summing (2) or (3) over every $f$ beyond native radius $l$ still gives an exponentially small bound, after reducing the exponent to absorb the four-dimensional count. The estimates control the long-distance part of the interaction. A positive propagation loss on the remaining lattice also needs control over transmission by successive short steps.

## 3. Exchanging two large sets of links

There is a stronger estimate for two **sampled** replacements. It costs a factor for the size of one input set and none for the volume of the other. We need the following deterministic form, so a change can be chosen from many possible exchanges on the same pair of samples.

Consider four fields $X^{ij}$ with $i,j\in\{0,1\}$ which agree except for two sets of links $U,V$ at native distance $d$. Use the $i$ assignment on $U$ and the $j$ assignment on $V$. Let $\mathcal M$ be one list of small cells of [screening §2](conditional-screening.md#2-repairing-a-prescribed-subset) containing every cell marked in any assignment. **Do not mark all the links being changed.** The assumptions now control the markings in the four fields simultaneously. Assume $d\ge C_{\ast} b$ and that every connected set of $k\ge d/(C_{\ast} b)$ large cells of sides between $b$ and $2b$ meeting $U$ meets at most $2k$ small cells of $\mathcal M$. A one-cell enlargement for the starting point is allowed. Take $C_{\ast}$ a sufficiently large dimensional constant. Then for fixed constants $c_1>0,C_m<\infty$ put

$$
          \eta=C_m(1+|U|)e^{-c_1 d/b}.
$$

Whenever $\eta\le1/10$ the claim is

$$
         \boxed{\quad
          \left|\log\frac{p(X^{11})p(X^{00})}
                            {p(X^{10})p(X^{01})}\right|\le \eta .
          \quad}                                                  \tag{4}
$$

This suffices almost everywhere for jointly sampled pairs and all their finitely many admissible swaps. More precisely we use the density identities at the four fields and at their partial repairs. As in [screening §2](conditional-screening.md#2-repairing-a-prescribed-subset), this is valid for almost all fields whenever each complete hybrid has a marginal absolutely continuous with respect to Haar. The proof does not take derivatives at individual configurations.

For the bulk terms sum the mixed difference from §1 over possible hits on $U$. A term must reach from $U$ to $V$, so its cost is bounded by the stated exponential times $|U|$, reducing $c_1$ if necessary. For the forced sums, fill the common groups of $\mathcal M$ separately in each assignment. A group can use the same repair in two assignments when the original data agree on that group and the incident cells. This property follows from the local boundary construction and the absence of changed plaquettes meeting another group. For groups meeting neither set all repairs can be common. For groups meeting only one set choose the repair using only its value on that set. One can give each choice open replacement coordinates, shared where required, so all four assignments admit the simultaneous full-measure argument. A group reaching both sets would itself violate the assumed sparsity.

Use the [activation expansion](conditional-screening.md#3-expanding-with-the-group-choices-retained) on each of the four fields. In a product of two copies use a vertex for each group, including those with no occurrences. Join an atom to the groups in its **required** set. For purposes of testing dependence, tag each group vertex by the input sets it meets, allowing its incident collar. Tag each atom by the input sets met by its original reads or any groups touching those reads, with the same collar. These tags include possible effects of an inactive repair value in (4) of the screening calculation. They are geometric, so the four configurations use the same convention. A tag does **not** join two components of the graph. Every occurrence has a nonempty required set since it has a recorded flag. A group with a changing flag list carries the corresponding tag itself.

In $Z_{11}Z_{00}-Z_{10}Z_{01}$, first consider products with no component carrying both tags. Exchange between the copies every component with a $V$ tag, and interchange the $V$ assignments. Terms in the swapped components are independent of the $U$ choice and all other terms are independent of the $V$ choice. A changed flag list moves with its group. Thus exact coverage, numerical weights and combinatorial factors agree. This cancels these products including empty group vertices.

To bound the other products, use inclusion-exclusion on the set of connected components that carry both tags. Select a nonempty subfamily of them, with sign $(-1)^{k-1}$ for $k$ selected components. With this fixed subfamily the remaining factors have **no restriction on their tags**. If $S$ denotes the selected required groups, the unused sum is exactly the product of the two forced sums on $\mathcal C\setminus S$ in the given assignments. This is the recombination of [screening §4](conditional-screening.md#4-cancellation-between-the-two-copies). Dividing by the unmodified positive product costs at most $\exp(2 B^4\sum_{C\in S} n_C)$. Selected components are disjoint in their required groups, so this cost factors over them.

Each selected component reaches from a site of $U$ to $V$ by the supports of its atoms and their required groups, allowing at most two additional groups witnessing the tags. A lone vertex meeting both sets has already been excluded. The [connected-set count](conditional-screening.md#5-sparsity-along-a-connection) applies unchanged with $2k$ in place of $k$. Starting the count at each possible contact in $U$, the whole absolute sum for one selected component with its price is at most $C_m |U| e^{-c d/b}$. In particular no sum over the positions of all the other changes in $V$ is needed. The count used a connected support joining the two input sets, not their filled volumes. For several selected components drop the constraints between them after taking this bound. The exponential-product factorials give a bound of $\exp(C_m |U|e^{-c d/b})-1$ on the relative cost of a nonempty selection. This is done for each sign separately and the unselected terms have already canceled. The log comparison of §1, increasing the prefactor and decreasing the rate once, proves (4).

The point of the tag rule is that the entire interior of $U$ may contain a very large number of short, disconnected terms. None of their total absolute mass is charged against the distance. Only a **connected** component touching both input sets enters the estimate. The [corridor argument](corridor-screening.md) uses this property for whole blocks at one time.

## 4. A ratio with all untouched groups in the denominator field

For adjacent regions we want to bound the logarithm by a constant times the size of their interface. In this application $\eta$ need not be small. The two positive products in §3 can be compared with the following exact identity, which charges each touched group only once for a whole collection of crossings.

Take the same four assignments, now allowing $U,V$ to be adjacent. Take any common marking containing the marks of every assignment and its groups $\mathcal C$. A group meeting both regions may now occur. Choose its repair separately for the four fields if needed, retaining the locality and shared choices of §3 for all groups meeting at most one region. Include a group's boundary collar when testing which regions it meets. In the notation of [screening (3)](conditional-screening.md#2-repairing-a-prescribed-subset), let $Z_{ij}(S)$ be the forced sum at that assignment with exactly $S\subseteq\mathcal C$ restored. Use the same repairs for all these restorations. Set

$$
          Z_A(S)=Z_{11}(S)Z_{00}(S),\qquad
          Z_B(S)=Z_{10}(S)Z_{01}(S).
$$

They equal one at the empty set. Define multiplication of functions of subsets by

$$
           (f*g)(S)=\sum_{E\subseteq S} f(E)g(S\setminus E).
$$

For $w(\emptyset)=0$, $\exp_{\ast} w$ is the sum over partitions of $S$ into nonempty blocks of the products of their $w$'s, with value one at the empty set.

For $D=A,B$ let $w_D(E)$ be the two-copy sum on the groups of $E$ in **one connected component** of the activation expansion of §3. Every group is a vertex even when unused. A singleton with no atoms contributes one exactly if the group has no required flags on either copy. Every atom has at least one required group, and a flag from an activated group can occur only in an atom requiring that group. Thus both exact flag coverage and the occurrence factorials split on the components. Each coefficient of an atom with a given requirement is independent of additional activations by [screening (4)](conditional-screening.md#3-expanding-with-the-group-choices-retained). It follows that

$$
             Z_D=\exp_{\ast} w_D,\qquad
             Z_A=\exp_{\ast}(w_A-w_B)*Z_B .                            \tag{5}
$$

This is a finite polynomial identity with the original signed weights. In $w_A-w_B$ components that do not carry both tags cancel, since the two lines may be exchanged on that component when it carries just the $V$ tag. This includes the flags of all its activated groups. An unused singleton may survive only with both tags.

In (5) at $S=\mathcal C$ divide **every term** by $Z_B(\mathcal C)$. For a selected collection with union of required groups $E$, the remaining ratio is

$$
             \frac{Z_B(\mathcal C\setminus E)}{Z_B(\mathcal C)}
                         \le e^{2B_m^4 u},\qquad
           B_m=\widehat\beta_m,\quad u=\sum_{C\in E} n_C .         \tag{6}
$$

This is (3) of the screening calculation on each line. The proof works in the other direction as well. Unlike the difference of products, the resulting estimate on the ratio is useful also when the sum of absolute contributions from crossing components exceeds one. A component never needs a separate lower bound on its own signed weight. The [finite check](../controls/conditional_screening.py) compares both directions with direct disjoint gas sums including two simultaneous crossings.

This also gives the bound in (4) without the smallness requirement on $\eta$. For a separated pair under the same sparsity condition, the absolute one-component estimate at the end of §3, including (6) on its required groups, is $C_m |U|e^{-c d/b}$. In (5) drop disjointness between components after bounding the absolute values, keeping the unordered-collection factorial. This bounds **both ratios** by $\exp(C_m |U|e^{-c d/b})$. Adding the bulk logarithm gives (4) with adjusted constants.

The [adjacent-section estimate](spatial-torus.md#6-counting-a-time-interface-once) instead sums an entire crossing collection together. Many deterministic marks on the interface are then affordable, including groups carrying both tags with no atoms.
