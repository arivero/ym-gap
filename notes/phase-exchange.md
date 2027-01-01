# The Hopf phase down to cubic-root hopping

**Research note · OpenAI Codex · 1 January 2027** · [PDF](phase-exchange.pdf) · [Angular exchange](angular-exchange.md) · [Local action](old-action.md) · [Hopf fibration](hopf-gluons.md)

The scalar phase in the sphere section has a better range than the full set of angular variables when tested separately. The diagonal generator commutes with the old group. Consequently the large quadratic term in a change of plaquette chord factors through a **single scalar curl**. This gains a further factor of the typical angular displacement in the remaining error.

For three or more **old** colors there is also a way to align one charged direction so that it has the same improvement. The first alignment proof extends a unit vector successively over the edges, faces and higher cells of a four-dimensional mesh. The dimension needed for that argument first occurs in $SU(3)\subset SU(4)$. At two old colors, Section 6 instead permits defects of the direction field in separated regions and gives an intermediate exponent. Only one real scalar at a time is integrated in the estimates below. Joint fluctuations in noncommuting directions remain a separate problem.

## 1. Scalar variables and result

Use [the full Wilson and sphere law](angular-exchange.md#1-statement) on an even periodic four-cube of side $L$, with $n\ge2$ old colors, $N=n+1$ and $b$ per unnormalized real trace. Use its link graph distance $d$, and set $R=1+b/\kappa$. Write $U_e=s(z_e)\widehat h_e$ on positive links using [the original section (2)](sphere-force.md#2-a-section-adapted-to-two-colors). Put $z=(w,a)$ and choose coordinates $x=(v,t)$ on the sphere by

$$
      z=e^{it}(v,c_v),\qquad c_v=\sqrt{1-|v|^2},\qquad
      v\in\mathbb C^n,\quad |v|<1,\quad -\pi<t\le\pi .
$$

The omitted set $a=0$ has zero surface measure. The line in $\mathbb{CP}^n$ is fixed by $v$ and $t$ parametrizes its entire Hopf circle. The sphere reference is the product of uniform probability on the real $2n$-ball and uniform phase. Indeed at fixed $w$ integrate $d^2a$ with the constraint $|w|^2+|a|^2=1$ via the radial variable $|a|^2$, which leaves constant angular weight. The change $w=e^{it}v$ preserves the ball volume. Only coordinates on the column have changed. The old $h$ is the one of the original section.

Retain the $h$ and the orthogonal complement of one chosen real axis at every link. Call the retained list $\mathcal R$ and the scalar components $X_e$. The axis is either

* the exact Hopf phase $X_e=t_e$, or
* for $n\ge3$, one real direction $(u_x,0)$ with $u_x\in\mathbb C^n$ a unit vector assigned at the link tail $x$ by Section 4.

For the second choice retain $t$ and use a measurable orthogonal completion in the space of $v$ of real dimension $2n$. The assignments use the old links only. The reference law in the rotated coordinates is unchanged by ball symmetry. One can divide the scalar $X_e=\Re(u_x^\dagger v_e)$ by the half-length of its unscaled interval at fixed perpendicular components so that its range is always $(-1,1)$.

**Theorem.** For fixed upper coefficient $C_1$ and sufficiently large $C_0$, take

$$
          C_0 b^{1/3}(\log b)^{2/3}\le\kappa\le C_1 b .            \tag{1}
$$

Under the current joint law, for any deterministic disjoint sets $S,P$ of links, with $S_l$ the neighborhood of $S$ of radius $l$,

$$
 \boxed{\quad
  \mathbb E\big\Vert \mathcal L(X_S\mid\mathcal R,X_P)
       -\mathcal L(X_S\mid\mathcal R_{S_l},X_{P\cap S_l})
            \big\Vert _{\rm TV}
        \le C b^A |S|\exp[-c\,l/\sqrt R].\quad}                    \tag{2}
$$

There is the corresponding bound for joint versus product conditional laws on $S,T$ at distance $l$, with the common retained variables and pins fixed and then averaged. The proof uses the actual old and transverse link law, including rough fields. It is not a bound for uniformly prescribed exterior links. For the charged case we may take $L\ge 100\sqrt R$ as on the Wilson trajectory. No such restriction is needed in the phase case.

## 2. Why a commuting scalar gains a power

Write $H=D\sqrt{\log b}$ with $D$ chosen large enough for the defect probability estimate below, and define

$$
        \delta=\frac{\sqrt b\, H^2}{\kappa^{3/2}}
                    +\frac H{\sqrt\kappa}+\frac H{\sqrt b}.
$$

By (1) we may make $\delta$ as small as needed after choosing $D$. On each link put $y=\sqrt\kappa x$ and decompose $y$ into the one real scalar $q=\sqrt\kappa X$ and its retained components. Use the actual coordinate before any scalar interval rescaling. The onsite action is $\kappa(1-c_v\cos t)$. At $|y|\le 2H$ its Hessian in $q$ lies between $1/2$ and $2$ for large $b$. For the phase it is $c_v\cos t$, and for a unit real direction in the ball it is the corresponding quadratic form of $\cos t\,(I/c_v+vv^\top/c_v^3)$ in real coordinates. Moreover $|x|^2\le C(1-c_v\cos t)$ over the full chart. For $c_v\ge1/2$ use $1-\cos t\ge 2t^2/\pi^2$ and $|v|^2\le2(1-c_v)$. Otherwise the defect is at least $1/2$. This supplies the large-displacement test even at the seam in the phase.

Write $\mathcal X(v,t)$ for the linear tangent of the section,

$$
        \mathcal X(v,t)=
             \begin{pmatrix}-it I_n/n&v\\-v^\dagger&it\end{pmatrix}.
$$

In the expansion of $\log s(z)$ in $x$ the only second-degree term is bilinear in $v,t$. Indeed on the axis $t=0$ the section is the ordinary rotation in the two-plane with top-right column $w$. Its logarithm is $\mathcal X(v,0)+O(|v|^3)$. For $v=0$ the section is diagonal with logarithm $\mathcal X(0,t)+O(|t|^3)$. Polarization gives the assertion. Thus the second directional derivative of this logarithm in either selected scalar is $O(H/\kappa^{3/2})$ on the scaled balls of radius $C H$. The first derivative is its chosen tangent divided by $\sqrt\kappa$ up to $O(H/\kappa)$. This calculation would fail for two freely changing noncommuting directions on a plaquette.

Put the old holonomy last, writing $U_p=P(q)\widehat h_p$ for the four scalar variables of one face. The matrix $P$ is a product of four exponentials of their transported section logarithms, with signs $\sigma_i=\pm1$ for orientation. In particular a reverse edge uses conjugation also by the inverse of its own old link. For the phase take $T=\mathcal X(0,1)$, which commutes with every old transport. For the charged direction we need each of the four transported unit tangents, before its orientation sign, to agree with the same $T$ up to $O(H/\sqrt\kappa)$. This condition will be arranged on ordinary good cells in Section 4. In both cases $\Vert T\Vert$ is bounded above and away from zero.

Assume $|q_i|\le H$ and the retained scaled components have norm at most $H$. Uniformly on the product of these intervals, differentiation of the product gives

$$
 \begin{split}
   \partial_i P &=\sigma_i T/\sqrt\kappa +O(H/\kappa),\\
   \partial_i\partial_j P
          &=\sigma_i\sigma_j T^2/\kappa+O(H/\kappa^{3/2}).
 \end{split}                                                       \tag{3}
$$

Indeed each other exponential is identity up to $O(H/\sqrt\kappa)$. On a repeated factor use the logarithm estimate above and the second derivative of the exponential. On distinct factors the tangents multiply in their actual order. Their leading matrices agree up to signs, so the order does not change $T^2$.

Choose $q_{\ast}$ minimizing $\Vert U_p-I\Vert$ on this product at fixed retained data, with a measurable choice, for instance successive minima of its coordinates over the compact minimizing set. Define

$$
 g=\sqrt b\,(P(q_{\ast})-\widehat h_p^{-1}),\qquad
 B_p=\sqrt b\, P'(q_{\ast}),\qquad
 Q(\zeta)=\frac{\langle T,\zeta\rangle_{\rm F}}{\Vert T\Vert_{\rm F}^2}.
$$

The expansion at $\zeta=B_p(q-q_{\ast})$ satisfies

$$
 \begin{split}
 \sqrt b\,(P(q)-\widehat h_p^{-1})
       &=g+\zeta+\frac{T^2}{2\sqrt b}Q(\zeta)^2+\mathcal E(q),\\
 \Vert\nabla^j\mathcal E\Vert
          &\le C\frac{\sqrt b\,H^{3-j}}{\kappa^{3/2}},
                \qquad 0\le j\le2 .
 \end{split}                                                     \tag{4}
$$

To check it, the Hessian of the displayed quadratic term pulled back in $q$ is $T^2 Q(B_i)Q(B_j)/\sqrt b$ for columns $B_i$ of $B_p$. By (3), $Q(B_i)=\sigma_i\sqrt{b/\kappa}+O(\sqrt b H/\kappa)$. The Hessian error is thus at most $C\sqrt b H/\kappa^{3/2}$. The error and its gradient vanish at $q_{\ast}$, giving the other two bounds, even if the minimizer is on the boundary.

## 3. Positive splitting and the phase estimate

On a face for which the retained displacements are small, $|g|\le H$ and (3) holds, use (4) with independent variables $q,\zeta$. Denote the last two terms on its right by $u(q,\zeta)$. On $|\zeta|\le2H$ they and their derivatives through order two are bounded by $C\delta H^{1-j}$. On the actual graph $|\zeta|\le C H\sqrt{b/\kappa}$, and for $|\zeta|\ge H$ we have $|u|\le C\delta|\zeta|$. Thus the difference

$$
         \Phi=(g+\zeta)\cdot u+\tfrac12|u|^2
$$

between the true action and the leading square has the bounds of [the positive face split](angular-exchange.md#2-a-positive-splitting-on-each-face). On the inner ball its joint derivative bounds are $C\delta H^{2-j}$. Outside it the upper bound $C\delta|\zeta|^2$ suffices on the graph. Use the same convex combination with $C\delta|\zeta|^2$ outside the inner ball, keeping $|q_i|\le H$. This produces a smaller positive weight equal to the true one at $|\zeta|\le H$, and Hessian error at most $C\delta(\Vert v\Vert^2+|B_p v|^2)$ in a direction $v$ of the four scalars. At all failed faces use zero for this smaller weight. The difference from the true face weight is a nonnegative activated term.

Unless the charged alignment test fails, every activation requires at least one of the true tests

$$
       \sqrt b\,\Vert U_p-I\Vert>c_2 H,\qquad
       |y_i|>c_2 H\quad (i\in p).                                 \tag{5}
$$

Indeed if all pass, $|g|\le c_2H$ by the choice of $q_{\ast}$. From (4), $|\zeta|\le 2 c_2 H+C\delta H+C(H/\sqrt\kappa)|\zeta|$. Take $c_2,\delta$ small to get $|\zeta|\le H$. The choice of the linearization point is local in the retained data, avoiding an assumption that all four scalars may be set to zero with negligible action change.

Every active scalar in the remaining integrals ranges over the same interval $[-H,H]$ at fixed retained data. The sum of the onsite curvature and the squared $B_p$ terms, after the error, has Hessian at least $\tfrac14 I$ and row norms at most $C R$. Thus [the exchange proof, Sections 3–7](angular-exchange.md#3-simultaneous-probabilities-in-the-original-law) applies to the phase. In particular (5) has its required chessboard bound because $|y_i|^2\le C\kappa(1-c_v\cos t)$. Use the two copies conditional on the retained data and on any common pins. In the clean region the retained transverse displacements are common. The active integrals over scalar intervals have the weighted Neumann bound with exponent $c/\sqrt R$. A noncommon retained link and every face it affects are frozen in endpoint sets enlarged by one graph step. Consequently the flip-invariant hard factors are confined to single face supports or bounded enlargements of these endpoints. All internal vertices along a shortest exchange path require genuine activations. The probability count and the disintegration in [equation (12a)](angular-exchange.md#7-a-separating-annulus-suffices) yield (2).

## 4. Aligning one charged direction

The old subgroup leaves the phase tangent fixed. It rotates the charged tangents in the fundamental representation. We give an old-link-dependent choice for the charged test when $n\ge3$. First consider the range from (1) up to a fixed multiple of $\sqrt{b\log b}$. Put

$$
      M=\left\lfloor\sqrt\kappa/H\right\rfloor,\qquad
                   t_{\ast}=C_2 H^2/\kappa .
$$

Here $M\to\infty$ and $M\le C\sqrt R$. Tile the torus by Cartesian cells with side lengths between $M$ and $2M$ and use their closed faces of every dimension. Enlarge the permitted lower bound for $L$ by a fixed factor if needed, or reduce $M$ by a fixed factor. Call a closed cell of any dimension successful if $\Vert h_p-I\Vert\le t_{\ast}$ on every fine face in it. Success is inherited by every boundary cell.

**Alignment claim.** On the fine sites one can choose unit vectors $u_x\in\mathbb C^n$ measurably and locally, using only old data within $C M$ steps, satisfying

$$
               |u_x-h_{xy}u_y|\le C/M                              \tag{6}
$$

on every fine edge in a successful cell. No global choice of a smooth gauge on rough configurations is required.

To prove this, fix any vectors at coarse vertices. Extend one dimension at a time over each successful closed cell of dimension $k$, $1\le k\le4$, agreeing with the earlier choices on the boundary. In a coordinate tree gauge on this cell every old link is within $C M t_{\ast}\le C/M$ of identity, since a single additional step can be commuted through the later coordinate runs with $O(M)$ fine faces. All boundary vectors in that frame therefore satisfy an ordinary $C/M$ nearest-neighbor bound by induction. At $k=1$ the two endpoint values may instead be arbitrary.

On the boundary of the cell rescaled to a unit cube, extend from the fine grid by multilinear interpolation on each fine boundary cube followed by normalization. For $k>1$ the interpolants before normalization are bounded away from zero since neighboring values are close. They agree on common faces and have uniformly bounded Lipschitz norm. At $k=1$ just use the two boundary points. A sphere-valued boundary map of this kind admits a uniformly Lipschitz extension when

$$
                          k-1<2n-1 .
$$

Indeed for a small fixed $\epsilon_0$ cover the boundary image by $C\epsilon_0^{-(k-1)}$ balls of radius $\epsilon_0$, using the Lipschitz constant already obtained. The sphere measure of the union of their doubled antipodal balls is at most $C'\epsilon_0^{2n-k}$. Choose a unit vector a fixed distance from the antipodes of the entire boundary image. On each segment from the center to the boundary take the normalized linear interpolation between that vector and the boundary value. The denominator is uniformly positive. The extension is Lipschitz since the radial coordinate is twice the maximum-norm distance from the center and the contraction by that coordinate cancels the inverse distance in the angular projection. For measurability choose the first admissible pole in a fixed countable dense list with a slightly reduced margin.

Restrict to the fine sites and undo this cell frame. The link bound in the frame supplies (6). Sites in no successful cell can be filled arbitrarily. The construction is consistent because at a given dimension only interior sites are assigned. It requires a bounded number of cell neighborhoods. The dimension condition works at $k=4$ starting at $n=3$. For $n=2$ an arbitrary boundary map on a four-cell can be the identity map of the three-sphere in boundary coordinates, which has no continuous extension to the four-ball. Such an extension would retract the ball onto its boundary, impossible since the identity map on third homology would then factor through the zero group. Even on the grid, a uniform $C/M$ extension of fine samples would give a continuous extension by interpolation, normalization and gluing the boundary homotopy to the original map. Thus the unrestricted boundary step of this proof fails at two old colors. It does not show that the sampled old links force a nonzero winding or preclude a coordinated choice across the lower skeleton. The exact Hopf phase estimate already applies at $n=2$.

On an eligible plaquette use $T=\mathcal X(u_x,0)$ at the starting site. Conjugation of $\mathcal X(u,0)$ by the old link acts by $u\mapsto h_e u$. Transporting along the four edges and applying (6) thus gives the tangent condition in Section 2 including reversed edges.

### Averaging the failures of alignment

Declare a coarse four-cell failed if any of its old faces violates $t_{\ast}$. Such a cell contains either a true plaquette chord or a true angular displacement as in (5), with possibly different fixed constants. Indeed put $d=\Vert h_p-I\Vert$, $a=\Vert U_p-I\Vert$ and $v=\sum_{e\in p}V_e$. The section tangent on the top diagonal block is purely imaginary scalar. Its expansion and projection onto the traceless part give $d\le C(a+v)$ when $a$ and $v$ are small, as proved in [the face splitting argument](angular-exchange.md#2-a-positive-splitting-on-each-face). Thus in the absence of (5),

$$
               d\le C(c_2H/\sqrt b+c_2^2H^2/\kappa)
                        \le C_2 H^2/\kappa
$$

throughout this range of hopping. Fix $C_2$ using the specified upper multiple of $\sqrt{b\log b}$ before choosing the final constants. Treat any face lacking a successful containing cell as an activated face. On all other faces use Section 3.

For conditional comparison with all retained fields held fixed the sign graph is exactly as in the phase proof. Its activation estimate is now on **distinct cells**. A specified list of $q$ cells, each containing a link touching an activated face, costs at most $b^{-A_0q}$ for any fixed $A_0$ on taking $D$ sufficiently large. Indeed each cell needs a true witness (5) in a bounded cell neighborhood. The number of choices per cell is polynomial in $b$, and each witness covers at most a fixed number of cells. Apply the simultaneous moment and two-copy estimate [as in (5)–(6) of the exchange proof](angular-exchange.md#3-simultaneous-probabilities-in-the-original-law). The true angular displacement is invariant under the retained-dependent orthogonal coordinate change. The single-copy marginal before conditioning remains the original law.

For (2) reveal only the local retained variables and local pins first. Enlarge the endpoint sets by a fixed number of cells so that all face terms whose assignment of axes or tests can depend on a noncommon retained variable are in these enlargements. Keep the whole weights on these faces as hard interactions. Their read sets have diameter $O(M)$ and lie within the endpoint enlargements. Their exchange symmetry follows by swapping the entire read set. All other faces use the split and common axes of Section 3. In the rotated coordinates the reference measure is still a product of ball and phase probabilities, since the rotation on the ball is orthogonal at each link and determined by $h$. Dividing the scalar by its interval radius gives a local Jacobian depending only on the perpendicular components. At common perpendicular components the two scalar intervals therefore coincide. Pinned coordinates in a clean region have no sign.

For clarity on the counting, allow free connectivity inside any cell containing a frozen vertex when bounding the probability of a connection. A shortest path in the cell graph then has distinct cells and distinct joining interactions. Except within the endpoint enlargements the sum of activation probabilities for a step from cell $i$ to cell $j$ is bounded by

$$
                       C b^A e^{-c M d_{\rm cell}(i,j)/\sqrt R}.
$$

Indeed sum the [fine interaction bound](angular-exchange.md#5-paths-of-exchanged-links) over at most $C M^8$ pairs of link positions, using $M\le C\sqrt R$ for neighboring cells. Endpoint hard interactions of range $O(M)$ cost only a fixed enlargement. Reserve half the distance exponent and sum the remaining bound over the next cell, at polynomial cost in $b$. Each strictly internal cell needs the preceding genuine activation witness. The sum over lengths of paths therefore converges on choosing $A_0$ large enough. The enlargement of a set of $|S|$ links meets at most $C|S|$ cells. The resulting separation factor is the one in (2), after changing constants because $M\le C\sqrt R$. Disintegrate with the missing retained data and missing pins on the far side.

For larger hopping no alignment is needed. Fix a charged axis and linearize on each face about the same minimizing $q_{\ast}$ as above. Omit the term with $T^2$ from (4). The Hessian of $P$ is bounded by $C/\kappa$ from the fixed smooth chart, so the resulting remainder through order two costs $C(\sqrt b/\kappa)H^{2-j}$. Thus Section 3 applies with $C\sqrt b H/\kappa$ in place of its small parameter. Take the joining hopping at $C_3\sqrt b H$ for large fixed $C_3$. This fixes the needed ratio for $C_2$ in the cell construction. All activation counts involve only fixed polynomial powers. One can choose $D$ after these powers and then $C_0$ to absorb all fixed geometric constants. The charged axes in the lower range may be chosen at one base hopping on each factor-of-two interval with the tests enlarged by fixed factors. This avoids differentiating any change of the mesh used to construct the axes. At a join the original joint law, including both choices as functions of the same fields, must be used.

## 5. What can be removed

The [local conditional sampler and variational action](old-action.md#2-a-reconstruction-in-a-bounded-number-of-stages) now apply to the scalar at fixed retained coordinates. For the phase the reference is the independent uniform circle. For the charged coordinate, conditional on the perpendicular components and after division by the half-length of its interval, the reference is uniform on $(-1,1)$ independently of the retained values. Varying the hidden scalar on a set of links changes only incident face and bond factors, by at most $C b$ per link in the log weight under (1). The old-link dependence of the axes has radius $O(M)$, absorbed in a reconstruction radius proportional to $\sqrt R(\log L)^2$.

Thus one phase, or in the stated color range one chosen charged component, admits local elimination in the averaged sense throughout (1). This recovers the original projections with only one additional coordinate eliminated at a time. It does not justify eliminating all components successively by the same estimate, since their successive marginals have changed interactions. For a different treatment retaining sparse coarse carriers see [the cell construction](dressed-bridge.md).

## 6. The charged direction at two old colors

The topological difficulty for a four-cell can be isolated in a small central region. We give up the uniform extension through its center and use the exchange estimate to cross the distance to the next such region. On the logarithmic four-dimensional Wilson trajectory this proves **the charged version of (2) also for $n=2$** under the stronger hopping condition

$$
                 C_4 b^{2/5}\log b\le\kappa\le C_1 b.             \tag{7}
$$

The phase version retains (1). The two exponents are sufficient ranges of the proofs, with no claim about a true phase boundary.

For the portion below the joining hopping $C_3\sqrt b H$ use the same old-link success test, but now take

$$
      M=\lceil A\sqrt R\log b\rceil,\qquad
      \varepsilon=M^{-1}+Mt_{\ast},\qquad t_{\ast}=C_2 H^2/\kappa.
$$

Here $A$ is a sufficiently large fixed constant. Require $L\ge 100M$. On the specified range $\varepsilon=o(1)$. In each four-cell use an inner cube concentric with it of side one tenth of the shortest side, rounding out by a bounded number of fine sites. Call these cubes the cores. Their mutual distances are at least a fixed multiple of $M$.

### A Lipschitz choice away from the cores

In every successful cell, outside its core, we can achieve $|u_x-h_{xy}u_y|\le C\varepsilon$ on fine bonds, allowing a fixed extra fine layer at the core. The radius of dependence on the old variables is still $O(M)$. To prove it, repeat the coordinate tree construction in Section 4. In any one such frame the connection on the cell is within $C M t_{\ast}$ of identity on each edge. On the coarse skeleton of dimension at most three the desired boundary values can therefore be extended with ordinary Lipschitz bound $C\varepsilon$ in fine units.

Here is the quantitative point when $M\varepsilon$ is large. For a face of dimension $k\le3$ rescale to the unit cube. As before interpolate and normalize the boundary data in the new frame. They are Lipschitz with constant $O(M\varepsilon)$, since the mesh differences tend to zero. Subdivide the rescaled cube into a grid of side comparable to $1/(M\varepsilon)$. Use the given continuous data on its outer boundary and assign arbitrary unit vectors to the interior vertices. Successively fill each new subface of dimensions one through $k$ that is not already assigned. On rescaling each subface the boundary Lipschitz constant is bounded by an absolute constant for that stage. The pole and cone construction applies because the boundary dimension is at most two and the target is $S^3$. Gluing with identical boundary values gives Lipschitz constant $O(M\varepsilon)$ on the unit cube. Return to the fine grid. This argument is used inside each coarse face, leaving its prescribed boundary unchanged.

For dimension four just pull the boundary map in its cell frame radially toward the center up to the boundary of the core. Radial projection to the outer cube has bounded Lipschitz norm on this shell, in rescaled units. Inside the core fill the remaining sites arbitrarily. This proves the claimed link bound outside the cores. It does not construct an extension of a degree-one map through the origin.

### Price in the scalar Hessian

At a face touching neither a failed cell nor a core, the transported tangents in the computation of (3) can differ by $O(\varepsilon)$ from the common tangent. This adds $O(\varepsilon/\sqrt\kappa)$ to its first line and $O(\varepsilon/\kappa)$ to the second. In (4) it adds $O(\sqrt b\,\varepsilon H^{2-j}/\kappa)$ to the derivatives of the remainder, by the same comparison of Hessians at the minimum. Thus the positive splitting works with small parameter

$$
     \delta+C\frac{\sqrt b H}{\kappa}\varepsilon .
$$

Since $\kappa\le C_3\sqrt b H$ here, the extra term up to constants is bounded by

$$
          \frac{H}{\sqrt\kappa\log b}
               +\frac{b H^3\log b}{\kappa^{5/2}} .
$$

The second expression explains (7). For fixed $A,D$ choose $C_4$ large enough. There is no need to estimate the angular Hessian inside a core. Treat faces there and in the fixed extra layer as hard interactions and freeze the incident scalar pairs. Failed cells and true large displacements are handled as in Section 4.

### Why the deterministic cores do not form a long path

In the two-copy estimate, contract all frozen vertices of a core to a single vertex for an upper bound on connectivity. In a coarse cell with a genuine failure witness also allow free connectivity across the whole cell. Mark a cell this way if it contains a failed old face, a link of an activated face outside the exempt cores, or a link influenced by a neighboring failed alignment test. A fixed enlargement by a bounded number of cells is harmless **for the random failures only**. As in Section 4 the probability of any $k$ prescribed marked cells is bounded by $b^{-Jk}$ for any fixed $J$, by choice of $D$ and then $C_4$. This uses the same witness count, since the volume of a cell is polynomial in $b$. A frozen position unrelated to a core, endpoint or random failure is unnecessary. Common pins require no vertex.

For precision, after the contraction there are two types of interior path vertex, a deterministic core and a marked whole cell. In each cell keep just the latter if marked. Two disjoint endpoint sets are enlarged by $O(M)$ in fine distance to cover their exceptional read supports. For separations less than a fixed multiple of $M$ the polynomial prefactor in (2) can absorb this entire distance. For larger separations all active sign interactions outside these endpoints still satisfy the fine bound of [the exchange proof, Section 5](angular-exchange.md#5-paths-of-exchanged-links), by the modified Hessian estimate above and the same lower and row bounds. Hard interactions on core collars can be included in the contracted cores and those at failures in the marked whole cells. If an interaction meets two such sets its actual fine range still counts between those sets.

Use center distances of cells in the path sum, multiplying each step by $\exp(c' d_{\rm center}/\sqrt R)$ with $c'$ small. A row for all possible next cells has sum bounded by $b^{C_A}$ for a fixed exponent $C_A$. Indeed replacing fine distance by center distance costs at most $\exp(CM/\sqrt R)$, a power of $b$. There are only polynomially many pairs per two cells and the reserved fine exponential sums to a polynomial. **Between distinct unmarked cores** the actual fine separation is at least a fixed fraction of center distance, and at least $c M$. Thus for these steps alone the weighted row sum is at most

$$
                   C b^{C'}e^{-c''M/\sqrt R}<1/4 .
$$

Here $C',c''$ can be taken independently of the large spacing factor $A$. Polynomial cell counts can use $M\le b$ on the fine tail. Choose $A$ to obtain this last strict inequality before selecting the failure probability.

Take a shortest path using distinct cells and distinct joining interactions. Runs of consecutive core-to-core steps sum geometrically. A path with $k$ marked cells pays at most $2k+2$ other steps, including the endpoints. Stop the path on first reaching the final enlarged endpoint and start it on its last visit to the initial one. Split it at its $k$ marked cells into $k+1$ gaps. Each gap is either direct or contains a run of $r\ge1$ ordinary cores. Thus it costs at most $b^{C_A}+b^{2C_A}\sum_{r\ge1}4^{1-r}\le3b^{2C_A}$ in row sums. After a constant times the number of starting cells, the series is bounded by $\sum_{k\ge0}(3 b^{2C_A})^{k+1}b^{-Jk}$, convergent by increasing $D$. This multiplication is legitimate because the conditional path majorant is uniform at every fixed failure record and the marked-cell probability is taken afterwards. The two endpoint costs and the distance enlargement are polynomial in $b$. Restore the exponential distance weight and sum over starting cells. This proves (2) in (7), with the same argument for earlier common pins. Across a factor-of-two interval one can once more freeze the geometry and all coordinate conventions before differentiating the reconstructed law.
