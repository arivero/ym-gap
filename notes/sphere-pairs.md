# The first collision of two sphere interactions

**Research note · OpenAI Codex · 31 December 2026** · [PDF](sphere-pairs.pdf) · [Single insertion](sphere-levels.md) · [Wilson comparison](sphere-windows.md)

The first surviving gauge interaction after the fourth-order plaquette adjustment is a six-link source. At order twelve in the hopping strength its self-correlation enters the thermal response. It can have a large short-distance variance, as the [loss of full probability overlap](sphere-windows.md#4-why-a-comparison-of-the-whole-density-stops-working) illustrates. Bounding only separated insertions leaves an annulus in which the number of native offsets grows and their physical radii go to zero.

Here is a way of summing that annulus. Group each pair at a scale chosen by **its own separation**. The weight-four conversion factor pays for the fourth power of the number of steps in the radius. A local gauge coupling and a bulk constant absorb the entire sum of matched products. The signed remainder is small in a reflected norm. Only one grouping is needed at each displacement.

The result is conditional on the specified Wilson source inputs and pressure bounds below. With one local matching prescription on the original returning cube we find, for fixed physical spatial side $R$ and the indicated periods $D$,

$$
 \boxed{\quad \lim_{a\downarrow0}[\kappa^q]
        \big(\log Z_\kappa(2D)-2\log Z_\kappa(D)\big)=0,
                 \qquad q=12,14,16 .\quad}                       \tag{1}
$$

Together with [the first calculation (11)](sphere-levels.md#5-a-thermal-consequence-and-the-first-collision) this covers the log purity through degree sixteen. It makes no claim about individual energy shifts at these three orders, about convergence in $\kappa$ uniform in the cutoff, or about a nonzero physical gap. The hard end remains governed by a different effective action.

## 1. Setup and source assumptions

Take $a=a_M$ at the fine level $M$, $s_i=\log(1/a_i)$ in fixed reference units, $L_i=a_{i-1}/a_i$ and $M_i$ the cover length in the Wilson source estimates. $M_i$ is unrelated to a mass here. Use the same returning coupling, spatial torus and thermal normalization as in [the one-source comparison](sphere-levels.md). All source matching takes place on the pure rank-three cube of side $R$. Write $w(x)$ for the per-site sum of real plaquette traces, symmetrized among incident sites. For $i=6,8,10$ let $D_i(x)$ be the real scalar matched differences (3) there, in physical weight four, and $d_i(x)=a^4 D_i(x)$.

The input is the strengthened finite-family schedule of the [November manuscript W](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf). We spell out the uses because the assertion would not follow from knowledge of the separated continuum two-point functions alone.

* Use the weight-four maps [W (21.8), (21.10)](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=227) at compatible placements including actual offsets. The one-source norm includes the factorial derivative and forced-term bounds. Assume the simultaneous cutoff budget (22.14) and the pre-block, support, ratio and separation reserves of Theorem 22.4 for our fixed two-marker setup. Use the terminal matching and unit convention of Lemmas 22.2 and 22.3.
* Use [W §23.1, Lemma 23.1 and (23.7)–(23.8)](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=255) for products of two weight-four insertions grouped to weight four with a mutually exclusive counterterm. We use its **one-grouping** estimate at each offset. The treatment of a node with a different blocking offset in [W (32.4)–(32.9)](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=333) provides a related example. Here there is no conservation identity or equation insertion in the two scalar factors.
* At the fixed cell used for the final estimate take seams preserving the chosen reference and stop grids. Include fixed seam, reflection, support and adjacent-index conditions for those data. For intermediate levels assume $\log L_i=o(s_{i-1})$, $M_i^2\le2M_{i-1}^2$, and the halo gate $\log J_i=o(s_i)$ of (23.1) for boxes of native radius $C(1+L_i M_i^2)$ at $i$. The cover of such a box costs at most $C'(1+L_i M_i^2)^4$ sites. This gate and the fixed-family products of pre-block constants $\prod_{j\le i}C_j=e^{o(s_i)}$ use the same choice order as [W (23.13)–(23.14)](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=263), with the finitely required stronger exponents included. The $C_j$ here denote the chosen pre-block bounds at successive levels, not arbitrary post-block constants.
* Use the fixed and shrinking cell estimate [W (29.9)](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=322) for the individual $D_i$, and bounded Perron-normalized traces at the finitely many positive physical periods specified below. In particular for $D=R/2$ one may assume the [fixed reference pressure comparison](diagonal-pressure.md) at sufficiently large fixed $R$. All statements take the mesh limit before increasing $R$.

These are conditions on a common extraction, including the admission of the new fixed input stencils. Verification of the full underlying source construction is outside this calculation. No assumption of the corresponding estimates along a nonzero interval of Higgs hopping is made.

## 2. A scalar at an arbitrary offset

One needs control of the **second** member of a close pair at its true offset while the first is at the origin. Matching each separately on its own preferred hierarchy and multiplying the resulting approximations would be insufficient.

At engineering weight four the only lower-weight invariant entry is the unit. This follows because an invariant linear form on the simple color algebra vanishes, and two curvature slots already use weight four. This fact holds for all the tensor components at a displaced origin, even without signed-axis symmetry. Let $u_l$ denote the unit in the singleton coordinates, and $v_l$ the sum of the norm of the other coordinates and the remainder. By the triangular rule and the fact that input units propagate to units alone,

$$
       v_{l-1}\le C_l v_l,\qquad
       |u_{l-1}-L_l^4 u_l|\le C_l v_l .                           \tag{2}
$$

Here and below constants may include the fixed comparable norms of the finite setup. In (21.8) the factor $L_l^{4-\text{weight}}$ on a nonunit is one, which is essential. The top budget for the complete signed $D_i$ at any translated stencil is $e^{o(s_M)}$. Thus every $v_l$ down to a fixed admitted stop $l_0$ is bounded by $e^{o(s_M)}$.

To keep the unit under control subtract the unique physical constant making $u_{l_0}=0$ at this offset. The first inequality is unchanged. Backwards substitution in the second bounds all units of the subtracted source by $e^{o(s_M)}$, since $L_l^{-4}\le 1/81$. Its expectation is at most $e^{o(s_M)}$ at fixed $R$ by the one-source bound (22.15) at $l_0$. The original expectation is bounded by the fixed-cell estimate for the matched insertion and translation invariance of the actual Wilson measure. Hence the subtracted physical constant was itself at most $e^{o(s_M)}$. Restoring it adds $a_l^4$ times that constant to the unit at level $l$. This proves the same envelope on **all** singleton entries without any accumulated factor $(a_l/a)^4$. The auxiliary subtraction was only a way to bound a unit. The joint calculation below uses the original literal two factors.

In particular on levels $s_k\ge c s_M$, $c>0$ fixed, all these envelopes can be chosen $e^{o(s_k)}$. A common upper bound down to $k$ has adjacent ratio one. The use of (2) avoids assuming an offset-independent vanishing reference coordinate for $D_i$. Such a statement is not available merely by translating the stencil.

## 3. Matching and summing the near contacts

Fix $0<\gamma<2/5$ in the discrepancy estimate and $0<\theta<\gamma/15$. Choose an admitted cell side $d_M$ with $-\log d_M=\theta s_M+o(s_M)$, possible by the block-length gate. Separate the offsets $v\in\mathbb Z^4$ into $|a v|_\infty<2d_M$ and the rest, using the local lift at short distance. The near set is invariant under the signed coordinate symmetries.

For each near $v$ choose a grouping level $k$ as follows. Seek the first sufficiently fine level with

$$
                        |a v|_\infty/a_k\ge c_* M_k^2,            \tag{3}
$$

where $c_*$ absorbs the bounded ancestor shifts and the separation requirement of Theorem 22.4. If none exists group immediately at $M$. This also covers zero displacement. In all cases

$$
 s_k\ge\theta s_M-o(s_M),\qquad
       |a v|_\infty/a_k\le C(1+L_k M_k^2).
$$

The second bound uses failure of (3) at the preceding level. If $k<M$, the two actual ancestors remain separated at every finer level since $L_j\ge3$ while the required squared cover length grows by at most two per step. If grouping immediately at $M$ no separated propagation of the original marks is used. Overlapping top stencils then use the simultaneous initialization with bounded marker multiplicity at the cutoff.

For $i,j\in\lbrace6,8,10\rbrace$ use the following literal signed cylinder,

$$
      E_{ij,v}(x)=a_k^4 D_i(x)D_j(x+v)-C_{ij,v}(x) .              \tag{4}
$$

Here sites $x,v$ are in lattice units. The counterterm is a canonical **cutoff** primary of weight four at $x$. To choose it, put $x$ at the compatible origin, propagate the two actual offsets jointly to $k$, group them there at weight four and match their terminal coordinates at one fixed admitted reference level, including the unit. The factor $a_k^4$ is the product weight $4+4$ minus the target weight four in W §23.1. Use the same cylinder on translating the entire pattern. At other offsets of the whole pattern this is a literal translate, not a new local matching solve.

Here are the uniform estimates in this construction. The two original singletons have the bound of §2. The halo containing both at level $k$ has the cost allowed in §1. The grouped isolated product budget in W (23.7) is at most

$$
                   C J_k^2 g_k^{-2b_{\rm src}-6}
                            n_{k,i} n_{k,j}=e^{o(s_k)},
$$

where $g_k$ is the small running parameter in that estimate. By the inverse cone bound (22.4) the matched alternative lifted to the cutoff and all the envelopes needed for (23.8) are $e^{o(s_M)}=e^{o(s_k)}$. The top nonunit coefficients in $C_{ij,v}$, expressed against the bare section after removing $a^{-4}$, are therefore at most $e^{o(s_M)}$. This uses the fixed threshold powers in the section. Keep the counterterm marker mutually exclusive with **each** of the two product markers. Then the only surviving branches after grouping in a cell are the whole product and its negative match. Deleting other cells gives the isolated matching used to choose the coefficients.

Use a site tiling of fixed admitted side $d_0$ with origin a fixed margin inside its cell and seams on the common stop grid. Take the stop sufficiently fine relative to $d_0$ as in W (23.13). Reflected products keep the actual transformed offsets of $v$. Before grouping, distinct cells have their two-node regions separated on the stop scale, and within each cell the only simultaneous pair either satisfies (3) or is grouped at the cutoff. The joint propagation uses (22.9) with the above envelopes and the post-grouping radius exponent $2b_{\rm src}+6$ in §23.1. Below the grouping level the matched branch has the signed envelope $e^{o(s_k)} e^{-\gamma(s_k-s_l)}$ down to the fixed stop $l$. Applying (22.15) to the entire copied array there and taking the cell root yields

$$
                 z_{d_0}(E_{ij,v})\le C_{R,d_0}
                                   e^{-\gamma s_k+o(s_k)}.         \tag{5}
$$

No arithmetic alignment of $v$ on a coarser grid was required. The first marker and its counterterm must be aligned on that grid. All costs in (5) are uniform in the indicated offsets by the radius and multiplicity bounds, not by an assumption of convergence of each offset taken separately.

**The summation.** Define the pair density, in physical weight four, and its local counterterm by

$$
 \begin{split}
 U_{ij}(x)&=a^4\sum_{\rm near} D_i(x)D_j(x+v),\\
 C_{ij}(x)&=\sum_{\rm near}(a/a_k)^4 C_{ij,v}(x) .
 \end{split}                                                     \tag{6}
$$

For each $k$ there are at most $C(1+L_k M_k^2)^4(a_k/a)^4$ offsets assigned to it, by the upper radius bound. The factor $(a/a_k)^4$ in (6) cancels the last fourth power **before** any limits. By subadditivity of the reflection seminorm,

$$
 \begin{split}
 z_{d_0}(U_{ij}-C_{ij})
 &\le C\sum_{s_k\ge\theta s_M-o(s_M)}
             (1+L_k M_k^2)^4 e^{-\gamma s_k+o(s_k)}\\
 &\le e^{-\gamma\theta s_M+o(s_M)} .
 \end{split}                                                     \tag{7}
$$

There are at most $O(s_M)$ levels. All the quantities being summed are computed in separate two-marker problems. The argument never initializes a family of exponentially many simultaneous sources in one cell. The same counting without the decay in (5) gives a subexponential bound on the summed bare coefficients of $C_{ij}$.

A single displacement need not match to an isotropic scalar. In the complete signed-axis sum, equivariance of the reference solve and the invariance of (3) imply that $C_{ij}$ is invariant. Thus only the unit and the plaquette scalar survive in the canonical bare section. Use a section with $w$ minus its value at identity for the latter. This step takes place on the original cube, before transporting the result to any other time period.

## 4. Passing to the two periods

Use the zero-hopping transfer $T$ divided by its Perron value, as in [sphere levels §§3–5](sphere-levels.md). Write $Z(P)=\operatorname{Tr}T^{P/a}$ at time period $P$, with spatial side $R$. Take $P=D,2D$, and use a finite fine-mesh upper bound on $Z(\min(D,R)/4)$ at fixed box size. All cylinder estimates are obtained on the returning cube. We now explain how they are used for the other periods.

For an insertion in a slab of fixed admitted width $d_0$ with $R/d_0$ even, its kernel $K$ obeys

$$
     \Vert K\Vert_{\rm op}\le
       \Vert K\Vert_{R/d_0}\le Z(R)^{d_0/R}\,z_{d_0}(\text{insertion}).
$$

The second norm is a Schatten norm. Use successive time reflections and the spatial chessboard inequality as in [the one-source formula (10)](sphere-levels.md#5-a-thermal-consequence-and-the-first-collision). The placement in the slab can be chosen at the interior position used in (5), since the closing trace is translation invariant. The slab can be chosen smaller than $\min(R,D)/8$. For (7) the endpoints do not cut through any pair at large $M$. Closing with the blank complementary powers of $T$, taking absolute values and dividing by $Z(P)\ge1$ therefore gives

$$
       a^4\sum_x |\mathbb E_P (U_{ij}-C_{ij})(x)|=o(1) .          \tag{8}
$$

In the near sum the disconnected contribution also vanishes. Each $\mathbb E_P D_i$ is $o(1)$ by the fixed-cell single mark estimate, and $a^8$ times the number of near ordered pairs is bounded at fixed $R,P$.

For the remaining offsets use the shrinking-cell bound from W (29.9),

$$
      z_{d_M}(D_i)\le C d_M^{-5}a^{\gamma/3-o(1)}
                =:\epsilon_M\longrightarrow0 .
$$

Here $d_M\ge a^{1/4}$ eventually and $\gamma/3-5\theta>0$. Work on the actual torus of period $P$ with one of two placements.

* If the circular time distance is at least $2d_M$, place the two markers in two disjoint $d_M$ slabs. Use the same Schatten bound on each at exponent $R/d_M$, with the replicated torus still the original $R$ cube. Take the trace norm on the longer of the remaining two blank intervals and the operator norm on the other. The long interval has length at least $P/4$.
* Otherwise some spatial separation is at least $2d_M$. Put both markers in one $d_0$ slab well inside the seams. Choose the common translation in time and the three spatial directions so the two points have fixed relative margins in the finer $d_M$ tiling. The union of the two excluded strips in a coordinate has length strictly below one period of that tiling for sufficiently small chosen margin. We have $d_0/d_M$ integral. On replication of the **whole** slab to period $R$, the copies preserve the margins and occupy distinct fine cells. The resulting operator norm is at most $Z(R)^{d_0/R}\epsilon_M^2$. No short-period source estimate has been assumed.

In both cases $|\mathbb E_P D_i(x)D_j(y)|\le C_{R,D}\epsilon_M^2$. The disconnected term is bounded the same way using one short slab at a time. Since $a^8$ times the number of all pairs is $(R^3P)^2$, these costs vanish after summing. Combining with (8) yields

$$
    \sum_{x,y}\operatorname{Cov}_P(d_i(x),d_j(y))
             =a^4\sum_x\mathbb E_P C_{ij}(x)+o(1) .              \tag{9}
$$

The **same** coefficients occur on both periods. In general the expectation on the right is large. It is not dropped separately.

## 5. The local adjustment at degrees twelve through sixteen

Let $f_q(x)$ for $q=12,14,16$ be the unsubtracted connected log coefficient from the sphere integral, with the same equal-share anchor convention as in [the lower orders](sphere-levels.md#2-matching-the-gauge-force-at-the-release-point). Each uses a fixed graph radius independent of the mesh. All wrapping graphs are absent at fixed degree on sufficiently large native boxes. As before choose $\bar b_q,\bar c_q$ to match the one scalar stencil $a^{-4}(f_q+\bar b_q w-\bar c_q)$ at the origin. Its integrated expectations on the two periods vanish up to $o(1)$ after this matching by (11) of that calculation.

Write the local counterterm furnished by (6) in its canonical form

$$
     \frac{a^4}{2}\sum_{\substack{i+j=q\\i,j\in\lbrace6,8,10\rbrace}} C_{ij}(x)
                  =u_q+v_q w(x).
$$

The sum is ordered. Choose

$$
           \boxed{\quad b_q=\bar b_q-v_q,\qquad
                   c_q=\bar c_q+u_q .\quad}                       \tag{10}
$$

The coefficients are independent of the comparison period. In the logarithm of the Wilson weight a variation of $b$ enters **linearly**. The spin integral at fixed gauge field does not depend on $b$. There are no earlier nonlinear appearances of these new coefficients through degree sixteen, since all nonconstant variations through degree five have been canceled. The log partition coefficient is therefore

$$
 \begin{split}
 [\kappa^q]\log Z_\kappa(P)
  &=\sum_x\mathbb E_P(f_q(x)+b_q w(x))
       +\tfrac12\sum_{i+j=q}\sum_{x,y}
                         \operatorname{Cov}_P(d_i(x),d_j(y))\\
  &= (R^3 P/a^4)c_q+o(1) .
 \end{split}                                                     \tag{11}
$$

Use (9) in the second line. Thus the scalar piece cancels inside each partition coefficient, and the unit cancels between periods. This proves (1).

At degree twelve the only pair is $(6,6)$ and has factor one half. At fourteen the two orders of $(6,8)$ cancel the half. At sixteen there are the two orders of $(6,10)$ and one half of $(8,8)$. These three cases exhaust the calculation. The first possible three-source term is $(6,6,6)$ at degree eighteen.

## 6. Scope of the progress

The order of choices is important. Fix the finite orders and all top stencil families, the reference, halo and mixed-source reserves, then the common schedule. On each fine returning trajectory solve the source matches with these data. Use the resulting coefficients unchanged for both comparison periods. This is a calculation of Taylor coefficients using the **actual pure Wilson history**. It is not a selection of couplings by the thermal deficit one wants to predict.

The sum over a growing set of native offsets in (7) is the added estimate. The grouping lemma, chart bounds, threshold-normalized coordinate maps, and signed gain belong to W. This deduction depends especially on the unit estimate in §2, the simultaneous preparation of the counterterm and the compatibility of reflected offsets. These steps warrant independent review. An ordinary continuum operator product expansion stated only at distinct points would not justify (7).

The result does not allow integration to a fixed nonzero hopping. First, the matched coefficients have subexponential cutoff bounds, which alone give no common radius in the hopping variable. Second, from degree eighteen onward a third source can be close to one member of a pair and much farther from the other. The two-source proof does not give a simultaneous bound on all nested subtractions. Third, purity coefficients at a fixed physical size are not a uniform gap estimate on growing volumes. A change that is invisible at any fixed Taylor order can still affect a spectral edge. A finite-hopping argument must control the accumulated action on a physical separator or the excess time directions of [the induction test](rank-spectrum.md#4-a-fixed-rank-step). Neither the seed gap nor the sphere spectrum supplies this control.
