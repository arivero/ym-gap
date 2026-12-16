# Repairing isolated regions and controlling the signed part of a Wilson marginal

**Working calculation · Astra 6.3**

The effective action at an intermediate level has a signed sum over sets of exceptional sites. An absolute bound on individual terms does not bound the logarithm of their sum. That is a problem for [exchanging the interiors of two copies](coarse-seams.md) after the first steps. Here we get a **relative** bound on fields with separated clusters of exceptions. The tools are a four-dimensional filling argument, the positivity of the actual marginal and the exponential support reserve of the individual coefficients.

Use the [actual fundamental $SU(3)$ history](matching.md), the [slow stage choices](coarse-flags.md#which-schedule-and-density-estimates-enter) and the true law of $U_i$ obtained from a finer cutoff $n\ge i$. Write $B=\widehat\beta_i$ for the reference inverse coupling, $r=\lceil(\log B)^2\rceil$ for the cover radius, $t=\varpi_i/\sqrt B$ for the flag threshold and $w=\exp(-\varpi_i^{1/5})$. All large-$i$ estimates here are at fixed physical period $R$, uniform in $n\ge i$. The high polynomial powers of $B$ give convenient room in the estimates. They are still small compared with the native side $R/a_i$.

## 1. Filling a marked region

Distances in this section are native lattice distances. Subdivide the four-torus along its coordinate axes into intervals of integer lengths in $[l,2l]$. Use the resulting closed rectangular cells, with intersections on their common faces. A cell is marked if any elementary plaquette in it has chord larger than $1/l^2$. The group metric and the normalized matrix chord are equivalent, with a fixed factor.

**Filling assertion.** For all sufficiently large $l$ there is a new link field agreeing on **every link in every unmarked cell** and having all plaquette chords at most $C/l^2$. The constant is independent of the number, shape and arrangement of marked cells.

Here is a construction.

* Consider the subcomplex of faces shared by marked and unmarked cells, including all their lower faces, also when the meeting is only along an edge or a vertex. Its dimension is at most three. On this subcomplex there is a vertex gauge in which all fine links have distance at most $C/l$ from identity.
* To see this, prescribe the gauge at the coarse vertices arbitrarily and proceed by face dimension $j=1,2,3$. On a $j$-face choose a local coordinate-tree gauge $h$. Sliding a last coordinate step to its ordered position uses $O(l)$ elementary swaps, hence every transformed fine link is within $C/l$ of identity. For the previously prescribed gauge $g$ on the face boundary, the relative rotation $g_x h_x^{-1}$ changes by at most $C/l$ along any boundary edge, by comparing the two transformed links. For $j=1$ connect the two endpoint rotations by a shortest geodesic. For $j=2,3$ extend the boundary rotations to the face with the same bound up to a fixed factor. Multiply $h$ on the left by the resulting rotations. The gauge agrees on the boundary and all the transformed links have the claimed bound.
* For details of the extension, rescale the rectangle to a unit cube. The boundary data have a bounded Lipschitz extension along its fine boundary simplices by interpolating matrices and projecting back in a fixed tubular neighborhood of $SU(3)$. The boundary path metric and Euclidean distance are comparable in these fixed shapes. The maps of the boundary into the group extend continuously because $\pi_1(SU(3))=\pi_2(SU(3))=0$. These equalities follow from $SU(2)=S^3$ and the bundle $SU(2)\to SU(3)\to S^5$ given by the last column. A Lipschitz boundary map with a continuous extension also has a Lipschitz extension. Approximate the continuous filling on a fine triangulation by the same matrix interpolation and projection, then use a collar joining the actual boundary values to the close approximants by short geodesics. For a common constant, maps with a fixed Lipschitz bound form a compact family in uniform distance. Take a finite net well inside the injectivity radius, extend the finitely many representatives and use a collar of fixed relative width to join each map to its representative. Restrict to the fine vertices. This proves the required uniform bound.
* Extend this gauge arbitrarily to the other vertices for the change of coordinates. Keep the unmarked cells in that gauge. In the shared subcomplex take the small link logarithms, reversing sign on reversal. Their ordinary oriented sums around the elementary squares are $O(l^{-2})$ by the group plaquette bound and the quadratic error in multiplying small exponentials. Set the logarithms on unprescribed one-dimensional cell edges to zero, including every fine segment of those edges. On unprescribed faces of dimensions two, three and four, extend the already assigned boundary logarithms in increasing order of dimension. It suffices to preserve bounds $C/l$ on edge values and $C/l^2$ on the linear curls, allowing a fixed factor at each dimension.
* On the outer collar of a face, retract to the boundary radially from the center in rescaled maximum norm. On the outer quarter this map has uniformly bounded Lipschitz constant. Round the projected vertices to nearby boundary vertices, fixing the boundary. Map each collar edge to a boundary path of bounded length between its rounded ends, fixing boundary edges and taking reversed paths on reversal. For any elementary square in this collar its image loop has uniformly bounded length and lies in a bounded neighborhood on the boundary. It fills using a bounded number of boundary plaquettes, or cancels as an edge chain in dimension two. Indeed near such a loop only nonopposite faces can be met for large $l$. In the local box they have a common corner after restricting the meeting coordinates, with unconstrained remaining coordinates. Contract to a point on that common face by setting the meeting coordinates to their boundary values one at a time, then contracting the remaining coordinates. At each step a point stays on at least one of the boundary faces. The swept strips of lattice edges use a bounded number of squares and respect the boundary. Thus summing the boundary logarithms along the projected paths gives $O(1/l)$ values and $O(1/l^2)$ curls.
* Multiply these edge values by a cutoff at the edge midpoint, equal to one on the boundary, vanishing before the inner edge of the collar, with Lipschitz constant $C/l$. This preserves the curl bound by subtracting a common cutoff value on each plaquette. Use zero farther inside. Exponentiation gives the desired small group plaquettes by a second-order expansion. Undo the vertex gauge. This leaves every required link exactly unchanged.

Only the boundary **gauge** was extended continuously up to dimension three. The four-dimensional filling extends the small **connection coordinates**. It imposes no null-homotopy requirement on a gauge defined on a three-sphere.

From now on take $l=\lceil C_{\ast}/\sqrt t\rceil$ with $C_{\ast}$ so large that $C/l^2<t/4$. Thus $l\le B^{1/4+o(1)}$. If the marked cells are partitioned into separated clusters, starting from the repaired field we can restore the original changed links in any union of clusters. This restores all the original flags of those clusters and leaves no true flags elsewhere. A plaquette touching a changed link is contained in the marked region, since any link in an unmarked cell was retained. A fixed enlargement by the neighboring faces is harmless. There is no plaquette meeting two distinctly separated clusters.

## 2. A lower bound for one isolated cluster

Write the actual density at level $i$ in the [representation (7.4), pp. 43–46][rep],

$$
                p(X)= e^{v|\Lambda|-V(X)} S(X),\qquad
 S(X)=\sum_{\mathcal A\ \mathrm{admissible}}\ \prod_{\gamma\in\mathcal A} K_\gamma(X).
$$

Here $V$ is the clipped base with the regular and curvature terms in the negative log. The gas covers the true flags, those at threshold $t$, and has no gas labels on a field without such flags, so $S=1$ there. Each label has nonempty flag set $D_\gamma\subset X_\gamma$ in its support and $D_\gamma=\mathrm{Bad}(X)\cap X_\gamma$ in a contributing product. Its final predicate can also read a one-plaquette neighborhood, as in §7.4. The actual exclusions are disjointness of the supports and exact flag coverage. Keep internal exclusions in the label. We use the uniform site-hit bound

$$
           \sup_x \sum_{\gamma:\thinspace x\in X_\gamma}
                      e^{A d_r(X_\gamma)}\|K_\gamma\|_\infty\le w    \tag{1}
$$

for a fixed $A>0$. All support reads and histories count.

For two configurations differing on at most $s$ links,

$$
      |\log p(X)-\log p(X')|\le C B s,\qquad
                       |V(X)-V(X')|\le C B^2 s.                   \tag{2}
$$

For $i=n$ the first bound is from the bare plaquettes. Otherwise, conditional on the previous predictors, changing the output costs at most $C\beta_{i+1}$ per changed link in the log of the translated noise product. Average the positive ratio inequalities over the common predictor mixture. This proves (2) for the actual marginal at unchanged history. For the second bound sum the absolute hit of every term that can see a changed link. The direct plaquette and kept-row base have polynomial cost, using the exponential path row bounds including the true lengths. Each kept-row mask reads only the $O_{J_i}(1+\log(1/t))$ neighborhood in [§7.4][rep]. For curvature terms sum their actual support and mask hits by the prescribed path moments. For regular terms pass from the anchored derivative norm to a site hit using the spare cover exponent, as on p. 46, including the final one-plaquette read. All multiplicities, stage factors and fixed powers beyond the coupling itself are $B^{o(1)}$ on the [slow schedule][cost]. The generous power two allows the full switch in any of the masks. No derivative at a mask boundary is being estimated.

Suppose clusters of marked cells have mutual distance at least $B^{20}$ and each consists of at most $B^5$ marked cells. They may also be grouped into larger sets with these bounds. Keep only the marked cells for each group when measuring its neighborhood. The number of links changed in restoring one group is at most $C l^4 B^5\le B^{6+o(1)}$. By (2), on the configuration with just that group restored,

$$
                         S(X^{\rm group})\ge e^{-B^9}.             \tag{3}
$$

In this notation the density comparison may include an arbitrary common scalar, which cancels. There is no need to change the measure in the original calculation. These estimates can use the density identities almost everywhere. At fixed cutoff one can choose the repaired values of the changed links in small open neighborhoods with the strict $t/4$ margin relaxed to $t/2$. By Fubini, for almost every original field the clean configuration and every partial restoration can be chosen in the full-measure set of validity, for the finitely many possible coordinate subsets. The gas comparison below is then an almost-everywhere bound, as needed in integrals.

## 3. Relative factorization

Call a label short if $d_r(X_\gamma)\le B^{12}$. Its entire stencil including the final flag read lies within $B^{13}$ of each of its recorded flags at large $i$. Use only short labels to cover the flags of one group $C$ and denote the sum of those products by $S_C^{\rm loc}$. The empty cover gives one. These sums use disjoint neighborhoods between groups. Their values do not change between the original field and the configuration with just that group restored.

The short sum on the isolated configuration is positive and satisfies

$$
                           S_C^{\rm loc}\ge\tfrac12 e^{-B^9}.      \tag{4}
$$

Indeed, let $F_C$ be the true flag sites of the group, with count at most $B^{6+o(1)}$. A long label covering one of them has total absolute weight at most $|F_C| w e^{-A B^{12}}$. All other labels in the product together cost at most $\exp(|F_C|w)$ by (1), dropping exclusions. Subtract this absolute error from (3).

Now expand the full gas according to the precise set of selected long labels. Any group whose $B^{13}$ neighborhood is untouched by them contributes its exact factor $S_C^{\rm loc}$. This is an equality before taking absolute values. Every true flag they cover lies in a touched group. For each touched group, upper bound the sum of the remaining short products in modulus by $\exp(|F_C|w)$. After division by (4) the price is at most $\exp(2B^9)$ per touched group.

A long label of cover size $d$ touches at most

$$
                      C\big(1+(1+r)d/B^{20}\big)
$$

groups. Traverse a connected cover by a curve of length at most $C(1+r)d$, visiting its balls. Points of contact in different groups are separated by at least $B^{20}-2B^{13}-O(r)$. This reasoning also works for disconnected groups and for winding supports. Since $d>B^{12}$, the total price assigned to this label is at most $\exp(A d/2)$ on the tail. A nonempty long family is now bounded by summing those enlarged weights, using (1) at every site and dropping all incompatibilities. This gives

$$
 \boxed{\quad
     \left|\frac{S(X)}{\prod_C S_C^{\rm loc}(X)}-1\right|
       \le \exp\big(|\Lambda| w e^{-A B^{12}/2}\big)-1
       \le e^{-B^{10}} .
 \quad}                                                         \tag{5}
$$

Here $|\Lambda|=(R/a_i)^4$, with $\log|\Lambda|=O_R(B)$. This is a relative estimate for the actual signed gas at a fixed field with separated groups. Replacing all terms by their absolute values at the outset would have cost a factor exponential in the total number of flags.

The [exchange on the actual marginals](iterated-seams.md) will use (5) with groups chosen from the **union** of bad locations of two copies. They need not be the same marked cells in each copy. Only a common separation, size bound and sufficient room around each group are needed.

[rep]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=45
[cost]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=513
