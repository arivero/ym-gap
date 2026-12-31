# How much of the Wilson force reaches the measuring planes?

**Research note · OpenAI Codex · 1 January 2027** · [PDF](wall-force.pdf) · [Earlier pressure estimate](wilson-transition.md) · [Induction criterion](rank-guide.md#3-a-conditional-induction-in-three-lines)

The derivative of the Wilson action contains fluctuations throughout the four-dimensional box. For the upward comparison one can move both marks to time planes **once**, preserving their endpoint correlations. Only the conditional expectation of the derivative on those planes then enters. We find a power saving for its integrated variance on the actual gauge and vector law. In particular it now suffices to bound the adverse slope of the two-delay response by a constant times the hopping, even a little faster. The previous estimate with that slope lost a logarithm of the cutoff parameter.

The power saving is proved below without a gap or a hypothesis about mixing in the plane. The slope bound itself remains open. Small variance per site still allows the information in a whole plane to distinguish two nearby couplings.

## 1. Statement

On a periodic four-cube of side $L$ in lattice units take $SU(N)$ links, $N\ge 3$, and a complex unit vector $z_x$ at each site. Use product probability Haar and sphere measures with log weight $-b S-\kappa V$, where

$$
 S=\sum_p(N-\Re\operatorname{tr} U_p),\qquad
 V=\sum_{e=xy}(1-\Re z_x^\dagger U_e z_y).
$$

Count each bond and plaquette once. We use $b$ per **unnormalized** real trace as in [the rank path](four-to-three.md#3-the-force-left-to-estimate). The coefficient in [the earlier variance bound](wilson-transition.md#1-the-measured-force-on-the-upward-segment) is $Nb$. This is a fixed-length fundamental Higgs action, as in [Greensite and Yau, Eq. (17)](https://arxiv.org/pdf/2310.01354#page=4) for three colors. The pure endpoints have separate calibrations. On the intervening segment let $b=b_0+\alpha\kappa$ with

$$
  c B\le b\le C B,\qquad |\alpha|\le C,\qquad
  0\le \kappa\le C B,\qquad L\ge B^2 .
$$

Here $B$ tends to infinity. In the [Wilson application](matching.md#which-random-variable-enters-the-resolvent) it is logarithmic in the inverse mesh. Constants below can depend on the displayed comparison constants and $N$. Put $\mathcal V=L^4$, and let $\mathcal W$ reveal all spatial links and site vectors on any collection of time slices separated cyclically by at least $B$ lattice steps. Define

$$
       X=(V+\alpha S)/\mathcal V,\qquad
       X_{\mathcal W}=\mathbb E_\kappa[X\mid\mathcal W].
$$

**Plane estimate.** Uniformly for $K\ge1$ and any subinterval $I$ of $[K,2K]$ on the affine path,

$$
 \boxed{\quad\int_I\mathcal V\operatorname{Var}_\kappa
             (X_{\mathcal W})\,d\kappa
        \le C_1 K^{-1-\eta},\qquad \eta=1/120 .\quad}              \tag{1}
$$

The exponent is a convenient choice. The corresponding whole-field estimate has power $K^{-1}$ and in general cannot gain this $\eta$. For $\kappa\le1$ the integral is bounded by the whole-field estimate. All statements are at finite return. The affine path need only satisfy the comparison assumptions on the segment in question.

**Mechanism.** The log partition curvature is the variance of the force. Compute its integral to small absolute error by comparing *values* of pressures on a slightly longer interval. Then condition on the complete exterior of many small open boxes. Almost the entire curvature is already accounted for by fluctuations inside the boxes. This second calculation needs a lower bound. It can discard rare exterior conditions, and even in a typical box it can discard the contribution outside a larger chart. For a Gaussian the lost variance is bounded by the number of fixed coordinates times a constant, regardless of how poorly conditioned its precision matrix is.

## 2. A comparison on one factor-of-two interval

Write $\tau=\kappa/K$, $b_{\ast}=b_0+\alpha K$ and $H_\tau=b(\tau K)S+\tau K V$. When a dyadic interval is truncated and $b_{\ast}$ is outside the comparison range, use any value of $b$ in the actual interval for $b_{\ast}$. Extend the line by a fixed small distance on either side in $\tau$. The hypotheses still hold there with enlarged constants, $\tau$ bounded away from zero and $b(\tau K)\asymp B$. This follows from $K\le C B$ and the slope bound. Set

$$
  P(\tau)=\mathcal V^{-1}\log Z(\tau),\qquad
  Y=\partial_\tau H_\tau=K\mathcal V X,\qquad
  P''(\tau)=\mathcal V^{-1}\operatorname{Var}_\tau Y.
$$

Put $\ell=\lfloor K^{1/100}\rfloor$. We may take $K$ larger than a fixed constant since $\partial_\kappa\mathbb E X=-\mathcal V\operatorname{Var}X$ and $X$ is bounded. Tile the vertices by rectangular boxes with sides between $\ell$ and $2\ell$. In time start a box at each selected plane and subdivide each gap in this range. Thus each plane lies in the boundaries. A box has $v\asymp\ell^4$ sites. Omit crossing terms when defining its open action.

We need a uniform mean estimate, [the spanning-tree bound (2)](wilson-transition.md#2-a-uniform-pressure-bound-through-intermediate-hopping),

$$
 b\,\mathbb E S_p+\kappa\,\mathbb E V_e\le C_2 .                   \tag{2}
$$

For clarity, fix a maximal gauge tree in the partition lower bound. Keep the $3\mathcal V+1$ remaining links within $O(b^{-1/2})$ of identity and the vectors within $O((1+\kappa)^{-1/2})$ of a common pole. For the upper bound at half both couplings, integrate vector leaves on a tree, then successive spatial links against temporal plaquettes on an open time chain. The powers in the two bounds agree except for $O(\mathcal V/L)$ variables. Since $\log B=O(L)$, Jensen gives (2) by symmetry. It also holds for pure links with $\kappa=0$.

### Joint Gaussian in an open box

Fix a coordinate tree with root a corner. Rotate the spin at the root to $e_N$ by the residual common rotation. The eliminated gauge choices, including the rotation at the root, can be kept as additional variables. In the open integral all are normalized probabilities. Use the exponential coordinates $U_e=\exp(A_e/\sqrt{b_{\ast}})$ off the tree, with $A=0$ on it. Use unit sphere coordinates

$$
 z_x=e_N\sqrt{1-|u_x|^2/K}+u_x/\sqrt K,\qquad
 u_x\in T_{e_N}S^{2N-1},\qquad u_{\rm root}=0 .
$$

The tangent is real and includes the imaginary last direction. Write $du_e=u_y-u_x$, and $dA$ for the oriented plaquette curl. With the Frobenius metric for the Lie algebra the open quadratic action is

$$
   Q_\tau=\frac{b(\tau K)}{2b_{\ast}}\Vert dA\Vert^2
       +\frac{\tau}{2}\Vert du+\sqrt{K/b_{\ast}}\, A e_N\Vert^2
       =\tfrac12 w^\top M_\tau w,\qquad w=(A,u).                  \tag{3}
$$

The single-site and single-link coordinate prefactors are independent of $\tau$. In the regime $K\ge B^{1/6}$ take (3) as the comparison. For $K<B^{1/6}$ we will need only the spin Gaussian $Q_\tau=\tau\Vert du\Vert^2/2$ with the same pin.

In either case

$$
   c_3\ell^{-8} I\le M_\tau\le C_3 I,\qquad
   \Vert M_\tau^{-1/2}M_\tau' M_\tau^{-1/2}\Vert\le C_3 .          \tag{4}
$$

Each tree-gauge bond is a sum of at most $C\ell^2$ curls around its tree loop. This gives $\Vert A\Vert^2\le C\ell^8\Vert dA\Vert^2$ as in [the local Wilson calculation](local-wilson-limit.md#1-the-energy-per-plaquette). Along tree paths $A=0$, so $\Vert u\Vert^2\le C\ell^5\Vert du+\sqrt{K/b_{\ast}}A e_N\Vert^2$. The upper bound follows from bounded incidence, the relative derivative bound from comparing the two positive terms separately. In particular it has no inverse power of the lowest eigenvalue.

With each coordinate vector bounded by $\ell^{12}$, Taylor expansion bounds the error in the whole open log density after removing the constant prefactors, and the error in its $\tau$ derivative, by

$$
           C\ell^{40}/\sqrt K=O(\ell^{-10}).                      \tag{5}
$$

Indeed each chord is linear plus a second-order remainder, each defect is half its squared chord, and the Haar and sphere log Jacobians cost $O(\ell^4\ell^{24}/K)$. The factors of $b$ in the plaquette term use only link coordinates. These estimates also hold for the spin Gaussian with flat links.

### Pressure comparison

Let $P_G(\tau)$ be the sum of the open Gaussian log integrals divided by $\mathcal V$ in the applicable regime. We claim, for some constant $a_0$ independent of $\tau$,

$$
    \sup_\tau |P(\tau)-a_0-P_G(\tau)|
                         \le C_4\,\frac{\log(2K)}{\ell}.           \tag{6}
$$

First take $K\ge B^{1/6}$. In the unrestricted open integral, leaving the chart of (5) costs at least $c\ell^{20}$ in action. For a large link use the multiplicative chord bound around its tree loop. For a spin outside the north chart or too far from the pole, use a tree path of length $O(\ell)$. This cost beats the open normalization $e^{-O(\ell^4\log K)}$ since $\log B=O(\log K)$. The Gaussian tail is at most $C\ell^4 e^{-c\ell^{16}}$ by (4).

Dropping all crossing terms gives the product upper bound. For a lower bound constrain the boundary gauge rotations, including the root orientation, and the bonds joining boxes to be within $O(b_{\ast}^{-1/2})$ of identity. For example keep a free Haar rotation at the root and use its images for the pole and the gauge links. Require all boundary spin coordinates and non-tree links with both endpoints on the boundary to have norm at most one in the scaled chart. This makes every crossing action bounded. There are $O(\ell^3)$ constrained variables per box. The Gaussian marginal on the restricted coordinates has covariance between $cI$ and $C\ell^8 I$, so the fixed cube costs at most $O(\ell^3\log\ell)$ in negative log probability. Removing the chart tail still leaves this bound. The additional Haar restrictions cost $O(\ell^3\log K)$. This proves (6).

For $K<B^{1/6}$ one must avoid a boundary price proportional to $\log B$ on boxes of side $\ell$. Compare first to the product of the pure gauge partition and the flat-link spin partition. The spin integral at fixed gauge field is at most the flat one. For example, expand the real bilinear interactions, pair the uniform sphere moments and bound each orthogonal loop trace by the real dimension, as in [the diamagnetic comparison](sphere-rank.md#3-comparing-with-the-ordinary-spin-model-on-weak-wilson-boxes). For a lower bound fix coordinate trees in separate boxes of side of order $B^{1/3}$ under the pure gauge law. The expected squared link chord averaged over all edges in this gauge is $O(B^{-1/3})$. Indeed each interior tree loop needs $O(B^{1/3})$ faces by moving one edge past coordinate runs. Apply (2), Cauchy–Schwarz and the boundary fraction. Jensen in the flat spin law costs at most $C\kappa$ times the sum of the squared chords by rotation invariance of the two-site tensor. Averaging the log thus costs $O(K B^{-1/3})=O(K^{-1})$ per site.

By (2) the pure pressure changes by $O(K/B)$ along the interval. Absorb its starting value into $a_0$. The flat spin pressure has the spin-only version of the preceding open comparison using (5), a uniform root orientation and boundary spins close to one pole, with no gauge variables to restrict. This completes (6) in both regimes.

## 3. Recovering the pressure curvature inside the boxes

Here the joint law is always the interacting law. At $K\ge B^{1/6}$ reveal the crossing links, all tree gauge choices, root rotations, the boundary spin coordinates and non-tree links with both endpoints on the boundary, in each box. The revealed data contain $\mathcal W$. Indeed every link of a measuring plane is either such an edge, a tree edge with its rotations known, or a crossing link. At smaller $K$ reveal all links, the root rotations and the boundary spin coordinates. In either case all crossing action terms are fixed and the box interiors are conditionally independent. Boundary here means all vertices in the outermost layer of the rectangular box.

Write $\mathcal B$ for this information. We claim the pointwise lower bound

$$
 \mathcal V^{-1}\mathbb E_\tau\operatorname{Var}_\tau(Y\mid\mathcal B)
                       \ge P_G''(\tau)-C_5/\ell .                 \tag{7}
$$

There is no uniform Gaussian comparison under arbitrary exterior data in this claim.

**Typical fixed coordinates.** In any one box the probability of some internal link defect chord scaled by $\sqrt{b_{\ast}}$ around a *face*, or some spin mismatch chord scaled by $\sqrt K$ on a bond, exceeding $\ell^3$ is $O(\ell^{-2})$ by (2), a union bound and Markov. On the complementary event all tree-gauge link coordinates have norm at most $C\ell^5$ and all spin coordinates at most $C\ell^4$, by the same loops and tree paths as before. Thus with probability $1-O(\ell^{-2})$ all the fixed box coordinates that enter the comparison are bounded by $C\ell^5$. This includes every tree-gauge link in the spin-only regime. Also, the mean probability that the free coordinates leave the larger chart of radius $\ell^{12}$ is $O(\ell^{-2})$. These statements are per box. No union bound over the torus is taken.

**Conditional density inside the large chart.** In the joint regime use (5) with the fixed coordinates unchanged. In the spin-only regime the fixed gauge action contributes just a constant. Relative to flat links, a scaled mismatch changes by at most $C\sqrt{K/b_{\ast}}\,\ell^5$. Summing the changes of its square over the box costs at most $C\ell^{21}\sqrt{K/b_{\ast}}$ for the log weight and its derivative, smaller than the error in (5) since $B>K^6$. Ignore additive constants in the score that depend only on the fixed data.

The conditional Gaussian center minimizes the quadratic action subject to the fixed entries. Trying zero for all free entries costs $O(\ell^{14})$ because the fixed entries have norm at most $C\ell^5$ per vector. By (4) the minimizing vector has total norm $O(\ell^{11})$, strictly inside the large chart at large $\ell$. Conditional covariance is bounded by $C\ell^8 I$. Thus the conditional Gaussian tail there is $O(\ell^4 e^{-c\ell^{16}})$. Its omitted moments of any fixed polynomial degree are smaller than any inverse power since the dimensions and coefficient bounds here are polynomial in $\ell$.

**How many directions did fixing the boundary remove?** Set $T_\tau=M_\tau^{-1/2}M_\tau'M_\tau^{-1/2}$ in one open box. Its contribution to $\mathcal V P_G''$ is $\tfrac12\operatorname{tr} T_\tau^2$ by differentiating the determinant. Whiten at this $\tau$. The free Gaussian lives on a translate of a subspace with orthogonal projector $P$ of codimension at most $C\ell^3$. For that law

$$
 \operatorname{Var}(\partial_\tau Q_\tau)
       \ge\tfrac12\operatorname{tr}(P T_\tau P)^2
       \ge\tfrac12\operatorname{tr} T_\tau^2-C\ell^3 .            \tag{8}
$$

Indeed the quadratic and linear parts about the conditional center are uncorrelated by parity. The quadratic variance follows by diagonalizing the compression and using the variance two of a standard normal square. In the two-by-two block form the deleted squared entries have sum at most $2\operatorname{rank}(1-P)\Vert T_\tau\Vert^2$. The loss estimate needs only the relative bound in (4).

Condition further on remaining inside the large chart. The true normalized density there differs from the truncated Gaussian by a relative $O(\ell^{-10})$. Variance is the infimum of second moments about constants, so comparison from below is valid even with a large conditional mean. The score differs uniformly by $O(\ell^{-10})$ up to a constant. In the two-copy formula for variance use $(a+b)^2\ge(1-1/\ell)a^2-\ell b^2$ to keep (8) with an additional loss $O(\ell^3)$, since $\operatorname{tr} T_\tau^2=O(\ell^4)$. Dropping the rest of the conditional variance costs a factor of the probability of the chart. Averaged over typical fixed data this factor, including the probability of those data, is at least $1-O(\ell^{-2})$. This proves (7) by adding the independent box contributions. In particular open boxes in (6) and (7) use exactly the same geometry.

### Finishing the estimate

Projection onto $\mathcal W$ costs at most projection onto $\mathcal B$. By total variance,

$$
 0\le \mathcal V^{-1}\operatorname{Var}
              (\mathbb E[Y\mid\mathcal W])
          \le P''-P_G''+C_5/\ell .
$$

Multiply by a smooth nonnegative function equal to one on the desired interval in $\tau$, supported on its fixed enlargement, with uniformly bounded first two derivatives. Integrate and move both derivatives onto this function. The constant in (6) drops out. The result is bounded by $C\log(2K)/\ell=O(K^{-1/120})$. Since $Y=K\mathcal V X$ and $d\kappa=K\,d\tau$, this proves (1).

**Check on the leading term.** In the small regime the flat spin Gaussian has $m=2N-1$ real coordinates per unpinned site and $M_\tau=\tau M_1$. Thus $P_G''=(1+O(\ell^{-4}))m/(2\tau^2)$. Equation (6) and convexity imply convergence of $P'$ to $P_G'$ up to $o(1)$ on the inner interval, by squeezing between two secants and using the bounded second derivative of $P_G$. For $K\to\infty$ with $K<B^{1/6}$ and the full interval present,

$$
       \int_K^{2K}\mathcal V\operatorname{Var}X\,d\kappa
                   =\frac{m+o(1)}{4K}.                          \tag{9}
$$

The gain in (1) is real. At these scales the leading variance is lost when the observer sees only the planes.

## 4. Keeping the same two endpoint signals

Use a bounded real local mark at each of the two interfaces of [the three-to-four path](four-to-three.md#2-a-single-measurement-at-both-interfaces), at fixed physical approximation. Use a lag grid $h$ with integer mesh translations, padding and enough separation for disjoint supports. Enclose each undifferenced mark in a time strip with two bounding planes strictly outside its support. Use the same strip relative to its center for both interface choices, with reflection symmetric placement. For a finite displacement stencil, enclose the entire stencil instead if necessary. Keep all distinct strip faces a fixed positive physical distance apart. This allows for the minimum spacing in (1) since $aB\to0$. One may increase the fixed padding. No spatial localization of the new mark is required in the interior of the path.

At each endpoint separately replace its mark by its conditional expectation given just the two faces, in that endpoint law. This is a fixed bounded function on the pair of faces. It can be chosen by the exact strip integral with held boundary. Every product expectation of such marks in disjoint strips equals the old product expectation at the corresponding endpoint. Indeed the held planes separate the Gibbs integral, and the strip interiors are conditionally independent. Translation of a strip and reflection commute with the prescription. A temporal plaquette between successive times needs only the two spatial links and the intervening time links, the latter integrated in the strip. Site vectors at the cuts are included.

To join the two functions once and for all, take the alignment defect on one fixed spatial bond of each face and use their mean $v$. Select the lower-color function when $v\le B^{-1/2}$ and the larger-color function otherwise. At the frozen interface $\kappa_R\asymp B$, (2) bounds the wrong choice probability by $O(B^{-1/2})$. At the other interface $\kappa_L=O(1)$ the conditional law of one vector given all other fields has density at most $e^{16\kappa_L}$ against sphere probability. Thus the small-cap probability tends to zero there. This uses a single classified pair of marks at a time. Constants may depend on their fixed approximation.

Use the symmetrically placed choice and its reflected copy. For a reflection-even strip function its transfer insertion has a self-adjoint kernel, since reflection interchanges the faces. In the reflected product each ordered pair of transfer levels has a nonnegative squared coefficient. A common time difference can be applied as in [the two-delay test](doubling-ratio.md#1-work-with-the-surviving-signal), or use a symmetric second difference on a widened strip. Keep the two blank delays on the decreasing half of the remaining periodic time. This gives positive ordered correlations when nonzero. The endpoint stress and matched-law assumptions in the earlier comparison are unchanged. There is no assumption identifying the interior mark with a local stress.

## 5. A less restrictive sufficient bound for upward induction

Use the upward coordinate $t=\kappa_R-\kappa$. Let $F_j$ be the reflected product at delay $jh$, $A_j=\mathbb E F_j$ and $U_j=1+\log(A_j/A_{2j})$. Require positive readings, or use a common positive floor removed at each fixed comparison. The functions $F_j,F_{2j}$ are independent of the path parameter and measurable on the union of their planes. Set

$$
   H_j=\frac1{U_j}\left(\frac{F_j}{A_j}-\frac{F_{2j}}{A_{2j}}\right),
   \qquad h_{t,j}(x)=\mathbb E_t[H_j\mid X_{\mathcal W}=x].
$$

Then the exact derivative is

$$
               \partial_t\log U_j
                   =\mathcal V\operatorname{Cov}_t(X_{\mathcal W},H_j).
                                                                    \tag{10}
$$

Differentiate the original measure first and project the score afterwards. The conditional score itself depends on $t$. Differentiating a putative exponential tilt by a fixed wall force would give a different comparison.

Suppose that, for independent values $x<y$ of this projected score almost surely,

$$
        h_{t,j}(x)-h_{t,j}(y)\le C_6(1+\kappa)^{1+\delta}(y-x),
                         \qquad \delta<1/120 .                    \tag{11}
$$

Require the coefficient uniform through the ordered limits and an unbounded sequence of delays. The independent-pair formula in (10) bounds the adverse derivative by $C_6(1+\kappa)^{1+\delta}\mathcal V\operatorname{Var}X_{\mathcal W}$. Thus the entire part with $\kappa\ge K\ge1$ has integrated loss at most $C_7 K^{\delta-1/120}$ by (1) and dyadic summation. The bounded-hopping part costs a constant. One may replace (11) by the same bound on the negative regression coefficient, set to zero at zero variance,

$$
      \frac{[-\operatorname{Cov}(X_{\mathcal W},H_j)]_+}
           {\operatorname{Var}X_{\mathcal W}} .
$$

**Jumps are still allowed.** Add $\lambda([x,y))$ to the right of (11) for a positive finite measure independent of $t$. This costs at most $\lambda(\mathbb R)$ in total, even though the score is moving. At fixed wall data $w$, differentiating the conditional integral gives

$$
       \partial_t X_{\mathcal W}(w)
                 =\mathcal V\operatorname{Var}_t(X\mid w)\ge0 .
$$

Thus for smooth nondecreasing $0\le g\le1$,

$$
  \partial_t\mathbb E_t g(X_{\mathcal W})
     \ge \mathcal V\operatorname{Cov}_t(X_{\mathcal W},g(X_{\mathcal W})).
$$

Integrate first, then approximate the indicator of $(r,\infty)$ from below. The covariance is nonnegative, and its integral multiplied by volume costs at most one. Integrating over the jump locations $r$ proves the assertion by the independent-pair formula of [the unprojected jump argument](wilson-transition.md#4-a-test-allowing-jumps).

With the [matched endpoint and charge hypotheses](rank-guide.md#3-a-conditional-induction-in-three-lines) this would give a finite one-sided cost $C_{\rm tot}$ including the other segments, hence $\Delta_{\rm out}\ge e^{-C_{\rm tot}}\Delta_{\rm in}/2$. Take the mesh limit on the returning torus before growing the period, at fixed delays before the late-time limit. Relative to the earlier full-force test, (11) allows greater growth but concerns a **different conditional function**. No implication between the two slope hypotheses is assumed.

**What remains.** Estimate the change of the two normalized plane readings together. A singular change of physical scale or overlap can violate (11) even if (1) holds. The bound controls the integrated information per lattice site. A naive use of Cauchy–Schwarz against a bounded product still loses a square root of the total site count and the inverse signal. The plane estimate on its own does not prove a physical gap.
