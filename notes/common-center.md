# Two temporal samples agree modulo the same center at distant sites

**Working derivation · Astra 6.3**

Let $\mathcal X$ be all the spatial links of the Wilson cube. Draw the temporal links twice independently given $\mathcal X$, obtaining $V,V'$. As in [the local calculation](temporal-spin.md), put $s=\sqrt{3/\beta}$ and use native units, the fundamental $SU(3)$ law and the original high tails. The temporal layers are independent conditional on $\mathcal X$. This note concerns one of them.

For two sites $x,y$ in the layer the earlier [common-center result (5)](spin-precision.md#4-a-common-center-on-a-connected-patch) allows a patch of polynomial size in $1/s$. We obtain the following estimate with **no restriction on the distance**. Let $z_x$ be a nearest central element to $V'_x V_x^{-1}$ in matrix chord, breaking ties measurably. Then

$$
      \boxed{\quad \sup_{x,y}\Pr\{z_x\ne z_y\}\le C_A s^A
                                      \quad\text{for every }A>0 .\quad} \tag{1}
$$

This is uniform for predetermined sites. It does not say that the entire fine torus is free of defects. It permits comparison of fundamental lines at distinct fixed physical positions through [the temporal transport calculation](temporal-lines.md).

The proof uses the [two-slice magnetic estimate](temporal-spin.md#2-constructing-the-estimator) with a spatial average for coarse alignment. We need only a fixed accuracy in the center decision. The sharper scale of the fluctuation comes separately from [the one-site precision](spin-precision.md).

## 1. A local witness for a wrong adjoint frame

Choose the odd divisor $l=s^{-1/10+o(1)}$ of [spin patches](spin-patches.md). Tile the spatial layer by cubes $Q$ of side $l$. The number of cubes per axis $J=N/l$ grows faster than every power of $1/s$. Around each cube allow a fixed multiple of $l$ in all four directions. The choice below involves no data past this enlarged patch.

Let $M_x=c_{\ast}^{-1}a_x b_x^{\mathsf T}$ be the mixed fourth-difference reading of [temporal spin §2](temporal-spin.md#2-constructing-the-estimator), in the respective spatial frames. The constant $c_{\ast}>0$ is [local Wilson (9)](local-wilson-limit.md#5-a-local-inverse-useful-for-the-noisy-measurements). With $o$ the corner of $Q$, let $A_{ox},B_{ox}$ be corresponding ordered spatial path transports from the two corners. Define

$$
 \widehat M_Q=l^{-3}\sum_{x\in Q}
               \operatorname{Ad}_{A_{ox}} M_x\operatorname{Ad}_{B_{ox}}^{-1},
 \qquad
 Z_Q=l^{-3}\sum_{x\in Q}\operatorname{Ad}_{A_{ox}}
               (M_x R_x^{\mathsf T}-I)\operatorname{Ad}_{A_{ox}}^{-1},
                   \qquad R_x=\operatorname{Ad}_{V_x}.
$$

Only $\widehat M_Q$ is determined by $\mathcal X$. On an enlarged patch with all plaquette chords at most $s|\log s|$, sliding a time link down the path of length $O(l)$ gives

$$
    \|\operatorname{Ad}_{A_{ox}}R_x\operatorname{Ad}_{B_{ox}}^{-1}
                  -R_o\|\le C l s|\log s| .
$$

Each $M_x$ is bounded there by $C(1+|\log s|)^2$ since the local differences use fixed paths and scaled Lie projections. Hence

$$
             \|\widehat M_Q R_o^{\mathsf T}-I-Z_Q\|
                                 \le C l s(1+|\log s|)^3.          \tag{2}
$$

Require small chord as above and $\|Z_Q\|\le\delta$ on **both** lines for a small fixed $\delta>0$. Call failure a bad cube. If the cube is good, (2) puts $R'_o,R_o$ within $2\delta+o(1)$ of each other and the same holds throughout $Q$. By compactness and the kernel of the adjoint, for $\delta$ small each $V'_x V_x^{-1}$ is then in a small fixed neighborhood of a unique central element. Neighboring sites of good cubes have identical center labels. Indeed writing $g_x=V'_x V_x^{-1}$ gives

$$
               W'_{xy}=(A_{xy}g_y A_{xy}^{-1}) W_{xy}g_x^{-1}
$$

on the electric plaquette. Both chords are small and the center elements have a fixed positive separation. This includes bonds across a common face of two good cubes. It remains to control joint failures.

## 2. Simultaneous failures on separated patches

We prove, for any fixed $A>0$ on sufficiently fine tails and every specified set of $b$ distinct cubes,

$$
              \Pr\{\text{all }b\text{ bad}\}\le s^{Ab}.            \tag{3}
$$

The number $b$ can grow with the volume. An ordinary union bound on the torus would be insufficient.

First take disjoint enlarged patches on one Wilson line. Write

$$
     H_Q=1+\max_{p\ \mathrm{in\ patch}} r(U_p)/s .
$$

For each fixed $a>0,\epsilon>0$,

$$
                 \mathbb E\prod_Q H_Q^a\le(C_{a,\epsilon}s^{-\epsilon})^b .
                                                                    \tag{4}
$$

Indeed for a prescribed plaquette in each patch the joint exponential chord bound follows by [side-two replication](local-wilson-limit.md#2-uniform-moments). Use finitely many classes by orientation and coordinate parities for common tilings, then Hölder with the corresponding fixed loss in the exponential rate. To take the maxima raise the product to an arbitrarily high fixed integer power $p$, bound each maximum by a sum over $O(l^4)$ possible faces, use the joint moment just obtained and take the $p$-th root. The cost $l^{4/p}$ fits the claimed allowance. The same exponential bound with a union over witnesses gives a cost smaller than every prescribed power of $s$ per patch for the chord failures at $s|\log s|$.

For an entry $Z$ of $Z_Q$ the [local divergence identity (8)](local-wilson-limit.md#5-a-local-inverse-useful-for-the-noisy-measurements) and its proof give, on the full Wilson law,

$$
 \begin{split}
 Z&=d_\omega^{\ast} U+\mathcal R,\qquad
          |\mathcal R|\le C(s l+l^{-2})H_Q^C,\\
      \max_e |U_e|&\le C s l^{-3} H_Q^C,\qquad
          \sum_e |d_e Z|\le C(s^{-1}+l)H_Q^C .
 \end{split}                                                      \tag{5}
$$

We record why these are local pointwise estimates. Use walk truncation $l$ in (7)–(8) of that calculation and the time-first paths based at each $x$. The two transported entries there are $a_x,R_x b_x$. Their product divided by $c_{\ast}$ is $M_x R_x^{\mathsf T}$. The summable absolute envelope of the divergence coefficients costs $C s H_Q$ before spatial averaging. At each fixed link the sum of that envelope over the spatial roots is bounded by the full four-dimensional sum. Rotating both indices to $o$ adds a product-rule term bounded by $C s l H_Q$ per root, summed with the same volume divisor. In the score and curl remainders every adjacent path comparison uses $O(l)$ plaquettes. Each scaled curvature costs $C H_Q$, each such comparison costs $C l s H_Q$ and each differentiated transport costs at most its path length in the sum of derivative norms. The quadratic chord remainders divided by $s$ cost $C s H_Q^2$. The walk tail and the error in the deterministic contraction cost $C l^{-2}H_Q^2$ by (7) there. These bounds use group isometries and Taylor inequalities with constants extended by compactness, including off the small-chord event. Finally differentiate the original product defining $Z$ for the last bound, with two fixed scaled readings and the ordered paths. These observations give (5) with a fixed power of $H_Q$.

Let $W$ be any bounded nonnegative function supported in the other disjoint patches. For integer $p\ge1$ integrate $W Z^{2p-1}$ against (5). No derivative touches $W$ since the divergence has only interior link indices. The remainder and the derivative of the power of $Z$ are bounded respectively by the integrals of

$$
  C W |Z|^{2p-1}(s l+l^{-2})H_Q^C,\qquad
  C_p W |Z|^{2p-2} l^{-3}(1+s l)H_Q^C .
$$

Young's inequality and absorption yield

$$
     \mathbb E W |Z|^{2p}
          \le C_p (s l+l^{-2}+l^{-3/2})^{2p}
                                     \mathbb E W H_Q^{C_p}.        \tag{6}
$$

Conditioning on the untouched coordinates justifies these integrations for measurable $W$. Apply (6) to one failed entry at a time at a fixed positive tolerance, with all other tests and the envelopes already produced in $W$. Those envelopes are bounded at each fixed mesh. Iteration and (4) give arbitrarily high powers per failed patch since $s l+l^{-2}+l^{-3/2}=s^{3/20+o(1)}$.

For a mixed list first assign a type of failure and a line at each patch. Split the list by type and line and use Hölder a fixed number of times. Each single-line calculation has the original Wilson marginal. In particular no derivative is applied to the other line's conditional density. The number of assignments costs at most a fixed constant to the power $b$. For general specified cubes keep a disjoint enlarged sublist of size at least $b/C$ by greedy packing on the spatial grid. Increase the initial power allowance to absorb both fixed losses. This proves (3).

## 3. Connecting distant good cubes

Join good cubes by faces, and bad cubes also by edges and corners. A connected set of $p$ bad cubes containing a prescribed cube has probability at most $C^p s^{Ap}$ after summing over shapes, since a depth-first walk on a spanning tree needs at most $2p$ steps of bounded degree. If any bad component has size at least $J/10$, this argument at size $\lceil J/10\rceil$ costs $J^3(Cs^A)^{\lceil J/10\rceil}$, negligible at every order.

Otherwise lift periodically to $\mathbb Z^3$. All bad components there are finite with the same sizes as on the torus. A winding cycle would require at least $J$ steps in a simple cycle. There is at most one infinite face-connected good component, and every finite good component is enclosed in the coordinate hull of one connected bad component. Here is a proof.

Take any face-connected good component $U$ and a face-connected component $V$ of its complement. The complement of $V$ is face-connected, since every other component outside $U$ touches $U$. The cut edges from $V$ to its complement are connected through elementary squares. Indeed in a class connected through squares the number of edges on each square is even, since all the cut edges of that square belong to the same class. Every finite closed walk has even crossing number of each class by swapping successive coordinate steps and canceling backtracks. Any two cut edges can be joined on each side inside that side to form a closed walk using only those two cut edges. Thus they belong to the same class. Their $V$ endpoints are bad, as each faces $U$, and are connected using the enlarged bad adjacency. If $U$ and $V$ were both infinite the cut would be infinite since the outside of a large cube is connected. This excludes two infinite good components. For finite $U$ take the unbounded $V$. At each coordinate extremum of $U$ the next outward site lies in $V$ by the straight ray to infinity. Thus the hull of the bad boundary contains $U$.

Consequently any specified site outside the infinite good component is either bad or within distance $p+1$ of a bad component of size $p$. Summing the connected-set bound about at most $C(p+1)^3$ choices for a witness, and adding the large-component event, gives a negligible probability. This argument also covers the case when every good component is finite. Apply it at the two specified sites and use constancy of the center on the common good component. This proves (1).

In particular for any fixed number of predetermined positions, with no bound on their pairwise separations, the relative rotations are within $O(s)$ in every fixed moment of a **single** common center, by (1) and the [adjoint moment bound](spin-precision.md). Large excursions at other locations on the same pair of samples are allowed.
