# A power saving on the measuring planes for any two Wilson groups

**Research note · OpenAI Codex · 1 January 2027** · [PDF](orthogonal-power.pdf) · [Orthogonal path](orthogonal-transfer.md) · [The plane argument](wall-force.md)

The [two-edge comparison](orthogonal-transfer.md) gives an integrated variance per site of order at most $1/B$ on each edge. Here $B$ is of order the inverse bare coupling squared. Only part of that variance reaches the planes where the two delayed measurements can be made. We modify the comparison and prove a bound of order $B^{-1-1/220}$ on this part, on the **whole** path including the change of bare coefficient. On the segment with the smaller Wilson coefficient held fixed, even the full variance has a bound with exponent arbitrarily close to four.

The mechanism differs on the two segments. First the two-link paths are raised to a fixed power and four-cell corners are left unpenalized. The subgroup constraint is unchanged at infinite coupling. The penalty then changes the entropy by little per site during the change of Wilson coefficient. We use this to estimate how much of the Wilson force fluctuates in many small regions with their exteriors held fixed. This is the [conditional variance argument](wall-force.md) applied to a full ambient gauge law with a cell frame and a different perturbation. No hypothesis on mixing of the measured fields is needed for the variance estimate. The normalized response of the two marks remains an open problem.

## 1. Statement

Use either comparison of [the orthogonal construction (6)](orthogonal-transfer.md#4-two-paths-around-a-square). The ambient group $G$ is compact, represented faithfully, with $D=\dim G$ and Wilson defect $S$ in the unnormalized real trace. The endpoint subgroup $H$ has its given faithful action by restriction with the specified coefficient adjustment. The construction uses a four-torus of even side $L$ in lattice steps and $\mathcal V=L^4$ sites. The scale $B\asymp\log L$ tends to infinity along the actual returning Wilson schedule. The mesh tends to zero at fixed physical return before increasing that return.

Take a fixed $0<\xi\le1/3$, a fixed integer $p\ge3(1-\xi)/\xi$, and set

$$
             \ell=\lfloor B^{1-\xi}\rfloor,\qquad
             q=4(1-\xi),\qquad \eta=1/220 .
$$

For example $\xi=1/3$ and $p=6$ give $q=8/3$. Use Cartesian cells of sides between $\ell$ and $2\ell$ in the reflected slabs of width $d$. Order the spatial directions of each coordinate tree first and **time last**. Every temporal link inside a cell is then fixed to identity. All spatial tree bonds are on one extreme time layer of the cell. The remaining links in this forest gauge have product Haar reference. Use the same tiling and forest in both comparisons.

As before let $a_e=f(U_e)\in(0,1]$ be the [subgroup coefficient](orthogonal-transfer.md#3-a-function-detecting-the-exact-subgroup) on a bond. For a face $F=(x,y,z,w,x)$ put

$$
       w_F=|a_{xy}a_{yz}-a_{xw}a_{wz}|^2,\qquad
       v_F=1-a_{xy}a_{yz}a_{zw}a_{wx}.
$$

Modify the penalty in the log weight $-b(\lambda)S-\lambda V$ as follows.

* Inside a slab include $w_F^p$ if the face lies in one cell or meets just two cells. Omit faces meeting four cells.
* Keep $v_F$ on faces crossing a reflection cut between slabs. Keep $1-a_e$ on one crossing bond per rectangular cell interface within a slab, including temporal interfaces.

The Wilson action still includes **every** face. The coefficient $b$ is affine on $[0,B]$ with $cB\le b\le CB$ and bounded slope $\alpha$. It stays constant for all $\lambda\ge B$. Use the actual endpoint values of [the two comparisons](orthogonal-transfer.md#1-preserve-the-two-wilson-actions). Let $\mathcal W$ reveal all spatial links in forest gauge on any set of time slices separated cyclically by at least $B$ steps. Define

$$
         X=(V+b'(\lambda)S)/\mathcal V,\qquad
         X_{\mathcal W}=\mathbb E_\lambda[X\mid\mathcal W].
$$

**Plane estimate.** Uniformly in such sets of slices,

$$
 \boxed{\quad
   \begin{aligned}
    \int_0^B\mathcal V\operatorname{Var}_\lambda X_{\mathcal W}\,d\lambda
                 &\le C B^{-1-\eta},\\
    \int_B^\infty\mathcal V\operatorname{Var}_\lambda X\,d\lambda
                 &\le C B^{-q}.
   \end{aligned}\quad}                                             \tag{1}
$$

The constants can depend on the groups, the fixed powers and the coefficient bounds. The choice of $p$ changes how a given $\lambda$ affects small mismatches. In particular the second line does not bound an integral against an arbitrarily growing function of $\lambda$.

## 2. Why enforcement survives and the first perturbation is small

The zero set is still $a_e=1$ everywhere. Propagating through each coordinate tree uses only one-cell squares. Propagating the one selected bond over its whole rectangular interface uses only two-cell squares. The time cuts are unchanged. The same argument as [the quantitative subgroup recovery](orthogonal-transfer.md#7-quantitative-recovery-of-the-subgroup) now gives on $V\le\epsilon$ the bounds

$$
     \max_e(1-a_e)\le C\ell^2\epsilon^{1/(2p)},\qquad
     \max_e\operatorname{dist}(U_e,H)\le C_H\ell\epsilon^{1/(4p)} .
$$

Indeed each of the used comparisons of two products costs at most $\epsilon^{1/(2p)}$. The product Haar ball argument still applies since $w_F^p\le w_F$. Taking $\lambda=\mathcal V^{10p}$ and $\epsilon=\mathcal V^{-8p}$ gives vanishing total variation error in the subgroup law by the same uniform exponent comparison. No change has been made to reflection couplings. Paired $d$-slabs have positive transfer as in [Section 6 of the orthogonal construction](orthogonal-transfer.md#6-positive-transfer-at-a-fixed-physical-step).

Under the pure ambient law $P_b$ for any $b\asymp B$ we have

$$
      \mathcal V^{-1}\mathbb E_b V
        \le C\left((\ell/B)^{2p}+
              \ell^{-1}(\ell/B)^p+\ell^{-4}+a/d\right)
        \le C B^{-q}.                                              \tag{2}
$$

Here $a$ is the mesh. For one-cell faces use the fourth times $p$ chord moment of an internal bond in tree gauge, bounded by $C_p(\ell/B)^{2p}$ by [the width-one rectangle estimate (4)](orthogonal-transfer.md#2-a-thin-rectangle-on-the-returning-torus). This suffices because $1-f(g)\le C\Vert g-I\Vert_{\rm F}^2$. For two-cell faces compare the two crossing bonds by the full face and the adjacent two internal bonds. Their chord moments of order $2p$ and the bounded first derivatives of $f$ give the second term with the interface fraction. Remaining costs come from the selected bonds and time cuts.

At fixed $b$, $\mathbb E_\lambda V$ is nonincreasing with $\lambda$. Its derivative is the negative of the variance of $V$. The second line of (1) follows immediately. For $0\le\lambda\le B$ set $\tau=\lambda/B$ and use the law $P_\lambda$ with the actual coefficient $b=b(B\tau)$. Write $P_b$ with subscript $b$ for the pure comparison, even though its coefficient changes with $\tau$. For clarity put $\varepsilon_B=B^{1-q}$. Jensen and (2) give

$$
   \frac{B}{\mathcal V}\mathbb E_\lambda V\le C\varepsilon_B,
   \qquad
   \frac{1}{\mathcal V}D_{\rm KL}(P_\lambda\Vert P_b)
                       \le C\varepsilon_B.                        \tag{3}
$$

Indeed the log partition difference costs at most $\lambda\mathbb E_b V$. Subtracting $\lambda\mathbb E_\lambda V$ gives the relative entropy. The mean bound uses monotonicity at fixed $b$ at each comparison point separately. Also $B\mathbb E_\lambda S/\mathcal V\le C$ by the pure half-coupling bound and Jensen as in [the pressure argument (8)](orthogonal-transfer.md#5-proof-of-the-variance-estimate). These estimates do not require spatial translation symmetry of the modified law.

## 3. Total curvature on the first segment

Put $r=\lfloor B^{1/100}\rfloor$, $Y=B(V+\alpha S)$ and let $P(\tau)$ be the log partition function divided by $\mathcal V$. Then $P''(\tau)=\operatorname{Var}_\lambda Y/\mathcal V$. Up to a constant independent of $\tau$ we have

$$
      P(\tau)=G(\tau)+O((\log B)/r),\qquad
      G(\tau)=-\frac{3D}{2}\log(b(B\tau)/B).                       \tag{4}
$$

The same bound for the pure pressure holds on a fixed neighborhood of $[0,1]$ with the affine $b$ extended while keeping it comparable to $B$. For $P$ only a small extension beyond one is needed, using the same affine formula for $b$ temporarily. This extension retains (2) and the pressure comparison. No negative penalty is used.

Here are details on the pure estimate. Repeat the [open Wilson box comparison](local-wilson-limit.md#1-the-energy-per-plaquette) with sizes between $r$ and $2r$, in the original ungauged pure integral. On each box use a coordinate tree. In variables scaled by $\sqrt B$ the open quadratic energy is $b\Vert dZ\Vert^2/(2B)$ on the remaining links, where $dZ$ denotes additive plaquette curls. Its precision has spectrum in $[c r^{-8},C]$ by writing each tree-gauge link as a sum of at most $C r^2$ curls. On the chart with each scaled link bounded by $r^{12}$, the error in the log density after removing the constant Haar prefactor is at most $C r^{40}/\sqrt B=O(r^{-10})$. This follows by the cubic Taylor remainder per face and the Haar Jacobian. Leaving the chart costs at least $c r^{20}$ by the multiplicative loop bound, beating the normalization cost $O(r^4\log B)$. The Gaussian tail is bounded by $C r^4 e^{-c r^{16}}$.

Dropping crossing plaquettes gives the product upper bound. For the lower bound keep crossing links and boundary gauge rotations within $O(B^{-1/2})$ of identity and the scaled boundary links within unit balls. The restricted Gaussian coordinates have covariance between $cI$ and $Cr^8 I$, so the total boundary cost per box in minus log probability is $O(r^3\log B)$. Every crossing face then costs a bounded action. This gives (4) by counting the $3\,\mathrm{vol}(\text{box})+O(r^3)$ non-tree links per box and scaling the Gaussian determinant. The ambient pure integral is identical before and after the larger forest gauge fixing.

Since $G''$ is bounded, comparing slopes with two secants of length $\sqrt{(\log B)/r}$ gives the corresponding derivative error for the pure pressure at zero and the extended $P$ at one. At zero the derivative of $P$ differs from that of the pure pressure by $-B\mathbb E_{b(0)}V/\mathcal V=O(\varepsilon_B)$. Consequently

$$
    \int_0^1\frac{\operatorname{Var}_\lambda Y}{\mathcal V}\,d\tau
     \le \int_0^1 G''(\tau)\,d\tau+C\sqrt{(\log B)/r},\qquad
    G''(\tau)=\frac{3D}{2}\left(\frac{\alpha B}{b}\right)^2 .       \tag{5}
$$

The pressure estimate controls an integral. Differentiating its error twice pointwise would be unjustified.

## 4. Fluctuations away from the measurement planes

Tile the interiors of the large cells by rectangular boxes of sides between $r$ and $2r$. Discard any meeting a large-cell boundary or a measured time slice. The discarded fraction is $O(r/\ell+r/B)$. In each remaining box all temporal links are fixed to identity and all spatial links are free in the original forest reference. Reveal the exterior and every spatial link with both ends on the boundary of each box. Denote these data by $\mathcal B$. They contain $\mathcal W$. Every face not contained in a retained box is fixed by the data. Thus both the actual and the pure conditional laws factor over the retained interiors. The Wilson energy and penalty left in each box will be denoted $S_Q,V_Q$, including any fixed internal terms.

Write $\nu_Q,\mu_Q$ for the corresponding conditional laws of one box, actual and pure, and $\epsilon_Q$ for their total variation distance. Average over data in the actual law and uniformly over retained boxes, denoting this average by an overline. The entropy chain rule, the product structure and (3) give

$$
     \overline{\epsilon_Q}\le C(r^4\varepsilon_B)^{1/2},\qquad
     \overline{B\mathbb E_{\nu_Q} V_Q}\le C r^4\varepsilon_B .      \tag{6}
$$

For the first inequality discard the nonnegative exterior entropy. For any probability densities the squared total variation distance is at most one minus the squared integral of their geometric mean by Cauchy, and this is at most the relative entropy by Jensen. The second inequality follows by nonnegativity. Both errors in (6) are smaller than $r^{-30}$ for large $B$. These are averages over boxes, with no union bound over the torus.

### The pure conditional Gaussian

Within one retained box take a spatial tree on the bottom face and use its gauge rotations throughout the corresponding time columns. These rotations are determined by the revealed data. They preserve the fixed temporal links and Haar on the free spatial links. The penalty need not be invariant under this change. We use it only in the comparison to the pure law.

The probability, averaged as in (6), of a face chord in the box exceeding $r^3/\sqrt B$ is at most $C r^{-2}$ by the global mean bound on $S$, the number of boxes and Markov. When every chord passes this test all bottom tree-gauge links have norm of their scaled logarithm at most $C r^5$ by the coordinate loop bound. The temporal plaquettes then give the same estimate throughout the box. In particular the fixed boundary is inside these bounds except with average probability $O(r^{-2})$. The probability under $\nu_Q$ of leaving the larger chart of scaled radius $r^{12}$ also has average $O(r^{-2})$, and the pure conditional probability has the same bound by (6).

On a boundary passing the fixed-coordinate bounds, write $Z=\sqrt B\log U$ for the rotated spatial links. Inside the large chart the log density of $\mu_Q$ relative to Lebesgue measure is a constant minus

$$
              R(Z)=\frac b{2B}\Vert dZ\Vert^2
$$

up to $C r^{-10}$ by the Taylor estimate of Section 3. The Hessian on free variables has eigenvalues in $[c r^{-2},C]$ since the temporal differences belong to the curls and the bottom layer is fixed. Indeed each free fluctuation is a sum of at most $2r$ consecutive differences from its fixed bottom value. Trying zero free entries costs $O(r^{14})$, so the minimizing free vector has norm $O(r^8)$ by strict convexity. The Gaussian centered there has covariance bounded by $C r^2 I$ and a chart tail at most $C r^4 e^{-c r^{22}}$. This proves that the pure law conditioned further on the chart differs from this Gaussian in total variation by $O(r^{-10})$. If $k_Q$ is the number of free real coordinates, $R-\min R$ in the Gaussian is half a chi-squared variable with $k_Q$ degrees of freedom.

### A variance lower bound with bounded tests

In each box write $Y_Q=B(V_Q+\alpha S_Q)$ and $c_Q=(\alpha B/b)\min R$. We claim

$$
   \frac1{\mathcal V}\mathbb E_\lambda
                \operatorname{Var}_\lambda(Y\mid\mathcal B)
      \ge \frac1{\mathcal V}\sum_Q
             \frac{k_Q}{2}\left(\frac{\alpha B}{b}\right)^2
                  -C r^{-2}
      \ge G''(\tau)-C/r .                                         \tag{7}
$$

To see this, discard boundaries failing their bounds. On the others subtract $c_Q$ and clip to $[-r^5,r^5]$. Clipping is a contraction. Use the formula for variance as half the expected squared difference on two independent samples and keep only pairs in the large chart. This is a lower bound. On this chart replace the clipped variable by the clipping of $(\alpha B/b)(R-\min R)$. The loss in the pair integral is at most

$$
                   C r^5(r^{-10}+B\mathbb E_{\nu_Q}V_Q)
$$

by the Lipschitz bound and the Taylor remainder for the energy. Next replace the two actual samples by two pure samples at cost $C r^{10}\epsilon_Q$. These errors are bounded in average by (6). The product of pure chart probabilities stays as a prefactor. Inside it, the conditional Gaussian comparison costs $O(r^{10}r^{-10})=O(1)$ per box. The chi-squared tail above a fixed positive multiple of $r^5$ costs less than any inverse power, since $k_Q=O(r^4)$, by the Gaussian exponential moment. Thus the main variance is $k_Q(\alpha B/b)^2/2$, also when $\alpha=0$. Multiplying by the chart probabilities and discarding the failed boundaries loses $O(r^{-2})$ of order $r^4$ per box on average. Summing proves the first inequality. The free variables count is $3D\mathcal V+O(\mathcal V/r)$ by the boundary and discard estimates, proving the second.

By conditional variance decomposition and $\mathcal W\subset\mathcal B$, subtract (7) from (5). As $Y=B\mathcal V X$ and $d\lambda=B\,d\tau$, the first integral in (1) is at most

$$
       \frac C B\left(\sqrt{(\log B)/r}+1/r\right)
                   \le C' B^{-1-\eta}.
$$

The proof does not differentiate a conditional mean in a fixed external field.

## 5. Charges and comparison cost

At each endpoint project a bounded mark to the two spatial faces of an enclosing strip, using its pure Wilson conditional expectation in the specified forest gauge. This is a fixed bounded function on the two faces. At that endpoint, the interior of a strip is independent of the exterior given the faces by the plaquette action with the selected tree bonds fixed. Thus products in disjoint strips have the same expectations as before. Use the [two-face construction](wall-force.md#4-keeping-the-same-two-endpoint-signals) with all distinct measured faces at fixed positive physical separations. Reflect the strips, including the endpoint functions and any time differences. The forest repeats and reflects in the prescribed $d$-slabs. The [common subgroup selector](orthogonal-transfer.md#8-one-measurement-through-the-common-point) may be put on spatial bonds on the faces, using the reflected pair of choices. The hard-end total variation comparison above applies to bounded functions of entire faces. The central ambient measurement is the same on the two comparisons even at finite mesh.

For the two-delay formula use the directed sign of $X$ and project it **after** differentiating the canonical means. If $F_j,A_j,U_j$ have the meanings of [the orthogonal comparison (11)](orthogonal-transfer.md#8-one-measurement-through-the-common-point), then in the directed parameter $t$,

$$
      \partial_t\log U_j
       =\mathcal V\operatorname{Cov}_t
          \left(X_{\mathcal W},
           \frac1{U_j}\left(\frac{F_j}{A_j}-\frac{F_{2j}}{A_{2j}}\right)
          \right).
$$

Take the union of the measuring faces for these readings. The conditional score itself varies with $t$. It is enough that the adverse covariance divided by $\operatorname{Var}X_{\mathcal W}$, set to zero at zero variance, be at most $C B^{1+\eta}$ on the first segment and $C B^q$ on the second, uniformly through the ordered limits and unbounded delays. The corresponding bounds on adverse slopes conditional on $X_{\mathcal W}$ suffice as well. A common bounded jump majorant on each affine segment is allowed by [the monotone projected-score argument](wall-force.md#5-a-less-restrictive-sufficient-bound-for-upward-induction).

These tests concern a different path and different conditional variable than the original whole-force estimate. In particular a singular change of the physical scale or of the normalized signal can still violate them. Under the matched endpoint hypotheses they imply finite total loss in the [two-edge gap comparison](orthogonal-transfer.md#8-one-measurement-through-the-common-point). The present proof obtains the variance estimates in (1). It does not bound that normalized covariance or establish a physical mass gap.
