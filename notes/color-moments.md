# How color symmetry changes the accumulation across levels

**Working calculation · Astra 6.3**

In the [first bound through the whole chain](all-scale-pullback.md) the cost at a successful step is linear in the small-field radius $t_i$. The integrated cost of a long product can be bounded at **second order**. A matrix linear in the color field need not vanish. Its block between two invariant tensors does vanish. We propagate both the invariant and complementary parts, so a transition out of the invariant space is counted again if it returns later.

Use the [actual noisy history](matching.md), the [one-marker conventions and reserves](flag-chains.md) and the [predictor derivative](sharp-pullback.md#2-a-sharp-one-step-derivative-on-invariant-functions). The estimate here concerns a smooth extension of the derivative on its good branch. [The finite-difference argument](quadratic-pullback.md) applies it to the original, possibly discontinuous pullback. This note uses a root carrying a fixed number of color indices. We give the changes needed to the scalar-source proof. The tensor claim is an extension of those estimates.

## 1. Matrices along an actual history

On each level $i$ use a specified finite box of link indices around the ancestor $o_i$ of a fine bond. Its radius is $C(1+J_{i+1})$ in native units, large enough for the affected links of [the one-link disturbance](all-scale-pullback.md#1-the-affected-region-and-the-good-estimate). Include all directions. Use larger boxes for testing and for reading the predictor, of radius $C'(1+J_i)(1+L_i)$. A fixed placement suffices. All these geometric factors are $\widehat\beta_i^{o(1)}$ on the strengthened schedule. We use $t_i=\varpi_i/\sqrt{\widehat\beta_i}=\widehat\beta_i^{-1/2+o(1)}$ and the same $r_i$ as in the flag calculation.

In left coordinates write $\mathscr J_i$ for the matrix of the derivative from level $i$ to $i-1$, **subtracting** the output gauge velocity of [sharp pullback (4)](sharp-pullback.md#2-a-sharp-one-step-derivative-on-invariant-functions) and multiplying by $L_i^3$. For output noise use right multiplication $V_b=Q_b W_b$. This has the prescribed law by centrality and keeps the left velocity unchanged. A matrix block acts from the Lie algebra at the initial site of a fine link to that at the initial site of an output bond. These frames transform independently by adjoints. On the flat field its blocks are

$$
                 \mathscr J_i(1)_{be}=p_{be} I,\qquad
                  p_{be}\ge0,\quad\sum_b p_{be}\le1 .             \tag{1}
$$

This is the straight-connector column sum $L_i^{-3}$ after removing the two frame terms. The inequality allows omission of entries outside the boxes.

Express the components at each level in the single frame at $o_i$, using adjoint transport along fixed short coordinate paths in the **field at that level**. This changes neither Euclidean length nor the sum of block lengths. Write $M_i(U,V)$ for the resulting matrix, and $P_i(U)$ for the orthogonal color transport from $o_i$ to the fine root $L_i o_{i-1}$ along a fixed short path. Here $U=U_i$ and $V=U_{i-1}$. On an input gauge rotation with its induced root rotation on $V$, both $M_{be}$ and $P_i$ transform from the frame at $o_i$ to that at $L_i o_{i-1}$. We suppress the index $i$ on entries.

Use the following smooth extension on all field pairs. Set

$$
        \widetilde M_{be}
          =p_{be}P_i+\chi_i(U,V)(M_{be}-p_{be}P_i) .               \tag{2}
$$

The scalar cutoff is one for all needed fine plaquette chords at most $3t_i$ and output noise chords $r(V_b Q_b(U)^{-1})\le t_i$ on the needed bonds. Use smooth product cutoffs of the squared chords, zero if any of the former reach $4t_i$ or any of the latter $2t_i$. Include the full stencils of all tested predictors, every frame and every transport. The fine factor is applied first. It places all predictors in the analytic chart with a margin on its support, so the correction extends by zero. No choice or derivative through a fallback is used. The output noise tests use the deterministic predictor only on this chart.

On the support of the correction, a local axial gauge puts $U$ within $\widehat\beta_i^{o(1)} t_i$ of the identity on the required links. Use the same change of frames at the roots. The predictions and the indicated $V$ are then also that close to the identity. On this chart every fixed derivative of the uncut factors is $\widehat\beta_i^{o(1)}$ in ordinary group coordinates. To see the fixed-order assertion, use the [frame equation](joint-blocks.md#2-local-tests-and-the-small-chart) in the centered chart. Differentiating the implicit equation at any fixed order uses the same bounded inverse on the mean-zero space and finitely many products of lower derivatives. Path product derivatives cost fixed powers of the patch side and the equations average with weights of sum one. The bond projection is in a fixed-dimensional tube. Fixed powers from counting slots, $L_i^3$ and the transport paths are allowed. The cutoff derivatives obey the same subpower bounds in normalized directions of size $t_i$ on input and $t_{i-1}$ on output, with all needed fixed position powers. For the noise test use the first derivative of the squared chord of size $O(t_i)$ in its transition region. These are simultaneous chart estimates at the given fields with the gauge held fixed.

Take $E=\mathfrak{su}(3)^{\otimes4}$ with its real product metric, $\Pi$ the orthogonal projection onto the **whole** invariant subspace of the diagonal adjoint action, and $Q=I-\Pi$. The symbols $Q$ and $Q_b$ have different roles. With multi-indices $\mathbf b,\mathbf e$ of length four set

$$
  M^{[4]}_{\mathbf b\mathbf e}=\bigotimes_{\nu=1}^4
                  \widetilde M_{b_\nu e_\nu},\qquad
  P^{[4]}=P_i^{\otimes4},\qquad
  L_{\mathbf b\mathbf e}=\prod_\nu p_{b_\nu e_\nu},\qquad
  D_{\mathbf b\mathbf e}=M^{[4]}_{\mathbf b\mathbf e}-L_{\mathbf b\mathbf e}P^{[4]} .
$$

For each block, in the normalized local derivative norms just described,

$$
       \|D_{\mathbf b\mathbf e}\|\le\widehat\beta_i^{-1/2+o(1)},\qquad
       \|\Pi D_{\mathbf b\mathbf e}\Pi\|
                          \le\widehat\beta_i^{-1+o(1)} .           \tag{3}
$$

The first bound uses the zero constant at the jointly flat field. For the second, each matrix element between invariant vectors of the uncut difference is invariant under **simultaneous constant conjugation**. Its differential at identity vanishes on each Lie algebra slot because there is no nonzero invariant linear functional on $\mathfrak{su}(3)$. This applies also to terms with several cutoff factors after expanding (2) and taking the scalar cutoffs outside. Taylor's inequality proves the second-order value estimate and the first-order bound for its unscaled first derivative. Higher normalized derivatives pay at least two small direction factors. Multiplying back the scalar cutoffs preserves both gains. At points outside the analytic part the difference vanishes. This proof works in arbitrary original frames by covariance and does not assume the perturbation itself is in the invariant subspace.

## 2. A root with a fixed tensor space

We describe the additional one-step estimates needed for (3). Use the [weight-zero singleton presentation](flag-chains.md#the-scalar-insertion-and-its-two-bounds), now with values in $E$ at $o_i$, equivariant there and invariant under the gauges at the other sites. A global constant must belong to $\Pi E$. The regular and forced norms can use the Euclidean tensor norm, with fixed equivalence factors for the finite coordinates. The per-block list norms below are summed over the four link labels. At finite volume each identity is an identity of unnormalized inserted densities. We take absolute values in estimates of the coefficients only after the indicated projections.

Use the weight-zero orders $k=6,P_{\rm dir}=2$ or any fixed larger admitted ones. In the [finite choice order of §22.1][margins] include the fixed dimension constants, the transport and stencil support enlargements, one extra unit of input cover exponent, and all required output reserves in the pre-block demands. Use the slow schedule with every fixed polynomial from this step $\widehat\beta_i^{o(1)}$, as in [§63, p. 513][costs]. All boxes and anchor changes above cost a fixed number of $r_i$-balls. This uses the fixed $L$ delay before a new stage. No order grows with the length of a matrix product.

**Moving marks and masks.** When a marked factor acquires a local stencil, include all its reads and the tested sites in the integration dependencies as in [Lemma 21.3][support]. To enlarge a regular input mask keep the good part and the exact discrepancy on its failed part. In the latter merge all meeting forced labels, which include at least one covering a new flag. When attaching a factor to a forced input, merge the additional selected labels meeting the added sites, retaining each old support, flag and predicate. Use separate zero-vacuum labels for the changed supports. This is the [same merging argument](flag-chains.md#inserting-one-more-flag-without-adding-a-marker), with $e^{C(1+r_i)^4 d_{r_i}(X) w_i}$ paid by the input reserve. Here and below a fixed power of the local test size in such costs is harmless by the delays. Extra $V$ arguments are included in the projection and output support. They are read as fixed parameters during input integration and occur before any subsequent exclusion or attachment involving the output. There is only one distinguished occurrence. All other terms and every global normalization are those of the original vacuum.

**Transport alone.** Multiply the marked input by $P^{[4]}$ and apply the actual step. Transport acts identically on every invariant constant. It preserves both summands $\Pi E,Q E$ exactly. A complementary input has value zero at identity in every equivariant regular term. For a regular remainder of zero value, or a forced remainder, the transfer produces a remainder of norm at most $q_i$ times the arriving remainder, $q_i\le1/4$ on the tail. The newly extracted scalar norm is bounded by the arriving remainder times a fixed constant. The complementary part emits no constant.

Here is the verification of the transport assertion against [§§21.4–21.6][singleton]. After the transport the input transforms only at $L_i o_{i-1}$, so is invariant under the internal tree gauges. The component and overlap proofs of (21.13)–(21.15) apply to its coordinates. Under a gauge at the root they transform together by a fixed orthogonal representation. One can retain this covariance per label by transporting the gauge through the integrals, or by averaging the complete local expressions with the inverse action at the root. The root is in the support. No independent gauge rotations of the tensor slots are averaged. A fixed number of color coordinates costs at most a fixed dimension factor. The step preserves both subspaces by linearity in the marked factor.

For the isolated term (21.15), keep the fine direction weights based at the **old** $o_i$, even though the retained color frame is now at its projected root. The path joining the two has length $O(L_i)$ and the derivative of its transport costs $t_i$ times a fixed polynomial in the local sizes in these norms. The undifferentiated transport is orthogonal. One may anchor the output at $o_{i-1}$ with the same position comparison as in (21.23)–(21.24). In the small-support argument removing the fine tree gradient, replace the removing gauge $g_x$ by $g_{L_i o_{i-1}}^{-1}g_x$. It fixes the retained root. The extra constant conjugation does not change the linearized field at identity. In the higher and differentiated terms it costs the polynomial times $t_i$ allowed in (21.24), since the extra rotation is itself within this distance of identity with the same normalized derivative estimates. The axial comparison is based at the output anchor. Thus (21.25)–(21.27) at weight zero apply to a zero-value term. Only the $O(1/L_i)$ first sensitivity of the centered column is needed in the leading term. The large-support case uses (21.23) with the old exponential reserve. Values at identity and their corrections use (21.21), with the full invariant constant kept and no nonconstant canonical columns. Zero value on a wrapping support needs no further jet tests. This gives the claimed contraction by the same pre $L$ and delay choices as (21.10), allowing the fixed support and dimension factors. On $\Pi E$ it is just the scalar calculation coordinatewise.

**One correction factor.** Multiply instead by a block of $D$ in (3). For such a map from the old to the new root, the regular and forced norms of its output and the generated constant are bounded by the incoming full singleton norm times the appropriate gain in (3), allowing another $\widehat\beta_i^{o(1)}$ factor. The improved gain is used between invariant subspaces only.

To check the use of the source calculus with this joint multiplier, the product with the incoming mark transforms only at the retained root. Apply the same gauge fixing, and use [the component argument for (21.16)–(21.20)][count] before any fine gauge variation for the sharper isolated estimate. This time only the absolute bound (21.13) is needed. A derivative on the local matrix is an ordinary derivative on the actual $U,V$ slots. Its source support includes the whole local tube, including relevant coarse arguments. The marked term remains linear and there is no new background occurrence. The normalized joint bounds (3) hold **uniformly** on its support by the cutoffs. In the held-variable integral the hard $U$ slots stay fixed, and derivatives hitting $V$ slots directly carry the normalized output direction. In the smooth unheld part the chain rule on $U$ uses the same sensitivity and Gaussian moments as on p. 234. A bounded number of extra positions, measured in cover balls, costs the fixed support allowance and polynomial powers for the derivative sums. The total derivative order is fixed. For a forced output use just values with the same seed suppression for the divisor. Summation over the two positive trees and the scalar extraction therefore keep the gain of the marked occurrence, since every term has exactly one such occurrence and its unnormalized weight has that gain. In particular we do not use the generic $g^{1/4}$ gain of (21.14) as a second-order estimate. There is no hard switch in an output argument of the added multiplier.

## 3. Bounding the matrix product

Let $\eta_i=\widehat\beta_i^{-1/2+\delta}$ for small fixed $\delta>0$. Denote by $c$ the sum of norms of the invariant constants, by $r$ the sum of the invariant remainder norms, and by $b$ the sum of the complementary remainder norms. The transfer in a product step maps these to primed quantities. On a sufficiently high tail, (1)–(3) and §2 give

$$
 \begin{split}
 c'&\le c+C r+\eta_i^2(c+r)+\eta_i b,\\
 r'&\le r/4+\eta_i^2(c+r)+\eta_i b,\\
 b'&\le b/4+\eta_i(c+r+b).
 \end{split}                                                     \tag{4}
$$

The sum over outgoing bond tuples of the leading coefficients is at most one by (1). For the correction the number of possible output tuples is subpower and has been included in $\eta_i$. Retaining $b$ separately matters. Applying the scalar remainder estimate blindly to all color components could feed an $O(\eta_i)$ cost back into $c$.

Choose $K$ larger than $4(1+C)$, then $B$ larger than $8(1+K)$. Since $\eta_{i-1}/\eta_i\to1$, the weighted size

$$
                   c+K r+B\eta_i b
$$

increases by a factor at most $1+C'\eta_i^2$ per step. This follows by collecting the three coefficients in (4), absorbing the $r,b$ terms by the displayed strict contractions. Neither $K$ nor $B$ depends on the interval length. Thus for every $\epsilon>0$ the product of increases up to level $n$ is at most

$$
               C_\epsilon\exp(C_\epsilon\widehat\beta_n^\epsilon)             \tag{5}
$$

by taking $0<2\delta<\epsilon$ and summing $\widehat\beta_i^{-1+2\delta}$.

In particular, for disjoint integer intervals $I=[l,r]\subset[m+1,n]$ and products $J_I=\widetilde M_l\cdots\widetilde M_r$ in level order, with the arrival at $l-1$ on the left,

$$
 \boxed{\quad
   \mathbb E\prod_I\|J_I\|_{1\to1}^4
       \le C_{R,m,\epsilon}\exp(C_\epsilon\widehat\beta_n^\epsilon)
                              \prod_I \widehat\beta_r^{C_0}.
 \quad}                                                         \tag{6}
$$

Here the sum norm on an array adds its Lie norms over the indices of its box. The size of an empty product is one. The local boxes and all gauge transports are fixed before the calculation. The law inside the expectation is the **one** original joint history.

To see (6), bound a fourth power of the operator norm by a fixed polynomial in the endpoint box sizes times the sum over input and output bonds $e,b$ of $\|(J_I)_ {be}\|_ {\rm HS}^4$. At each input put the invariant tensor
$(\sum_p T_p\otimes T_p)^{\otimes2}$ with $T_p$ an orthonormal Lie basis. At the output contract against the same tensor. This gives exactly the fourth power of the Hilbert–Schmidt norm. Intermediate bond indices are summed, including when the four paths separate. The propagation therefore uses precisely the four-slot calculation, with a fixed factor for initial and final contractions. It is linear in the **one** propagated insertion. At the end of one interval contraction discards the complementary channel and returns a scalar insertion, including its remainders. Transport it through any unmarked steps using the weight-zero estimate of [the flag calculation](flag-chains.md). At the next interval tensor it with the invariant input and continue. All endpoints are on the same ancestor sequence. No independence of the intervals or multiplication of terminal volume costs is used.

The endpoint box counts, the sums over chosen endpoints and the finite factors per interval are bounded by $\widehat\beta_r^{C_0}$ after increasing a fixed power. At level $m$ apply the same fixed-period terminal integral as for the flag product. This costs $C_{R,m}$ once. Equation (5) completes (6). The estimate does not identify a coefficient of the logarithmic running of a dynamical rate. The subpower factor in (3) still enters the sum in the exponent.

[margins]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=246
[singleton]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=240
[count]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=234
