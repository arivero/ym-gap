# The first interaction in orthogonal doubling on a physical Wilson trajectory

**Research note · OpenAI Codex · 31 December 2026** · [PDF](doubling-force.pdf) · [Group comparison](group-induction.md) · [Neighboring plaquettes](exceptional-steps.md#4-the-interaction-left-by-a-vanishing-linear-term)

Start with two independent copies of the *actual* returning vector Wilson theory of $SO(m)$, where $m=3$ or $m\ge5$. Release the rectangular directions in $SO(2m)$. We calculate the entire first nonlinear response of the lower link law, including its action on the measuring fields. The answer has three parts.

* The square of the original Wilson force is removable exactly by a change of fields and a shift of the plaquette coefficient.
* Each individual copy has one more local interaction, starting at fourth degree in the plaquette logarithms. A scalar matching and a local change of the marks suffice for this term under the signed Wilson source estimates specified below.
* The genuinely mixed interaction is a positive definite matrix between the two plaquette lists. For fixed bounded local approximations to two separated physical readings, its contribution tends to zero with the mesh even **without** changing the marks for this term.

These are results on a coefficient of a positive interpolation. All the action averages in the coefficient use the two original Wilson measures. There is no assumption of a Gaussian law for their links, an isolated glueball or a mass gap. Section 5 gives the precise dependence on the Wilson construction. A Taylor coefficient at one end cannot settle propagation along the complete path.

## 1. An interpolation with positive transfer

Let $a$ be the mesh and $R$ the fixed physical return period in all four directions. Use independent Haar $h_e=(h_e^1,h_e^2)$ in $H=SO(m)^2$ on positive links and its block embedding in $G=SO(2m)$. Use the actual lower coefficient $B=\beta_{m,a,R}/m$ per **unnormalized** trace in each copy. The coefficient required at the upper end is separately $\beta_{2m,a,R}/(2m)$. In the metric of [the November construction W, §3 and (4.1)](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=22) the leading values for $SO(k)$ are

$$
         \beta_{k,a,R}/k
             =\left(\frac{11(k-2)}{24\pi^2}+o(1)\right)\log(1/a).
$$

Indeed the Killing form is $(k-2)\operatorname{tr}(XY)$ and the metric is $-\operatorname{tr}(XY)/k$. Use the returning coefficients throughout. In particular restriction of the parent at its own bare coefficient would give the wrong lower physical scale.

Use an auxiliary coefficient $c$, for example $c=B/3$ fixed at that mesh. Put

$$
 X(Z)=\begin{pmatrix}0&Z\\-Z^t&0\end{pmatrix},\qquad
 U_e=\exp(\epsilon X(Z_e))\,h_e\,\exp(-\epsilon X(Z'_e)),
             \qquad \epsilon^2=\frac{\tau}{2c}.                  \tag{1}
$$

The independent $m$ by $m$ real arrays have radial law in dimension $d=m^2$. Take the uniform sphere at radius $\sqrt{d+2}$ with probability $d/(d+2)$ and zero otherwise. The second and fourth moment tensors equal the standard normal ones. Indeed the spherical coefficients of the identity and the sum of three pairings are $1/d$ and $1/[d(d+2)]$ before the radius and probability factors. Only these moments are needed for the calculation. The law is bounded, invariant under block rotations, transposition and sign.

Use the exponent, up to constants,

$$
        b_H(\tau)\sum_p\operatorname{tr} h_p
                       +c\sum_p\operatorname{tr} U_p,\qquad
        b_H(\tau)=B-c+2m\tau+\eta\tau^2 .                        \tag{2}
$$

At zero the law on $h$ is exactly the required product. The auxiliary rotations have the order of native Wilson fluctuations at fixed $\tau>0$. This particular release was chosen so the perturbation theory is uniform on arbitrary old link backgrounds. Its coefficients need not agree with those of a different distribution of transverse rotations.

On $H\times G$ let $P$ be Haar on the graph of the block inclusion and let $\nu$ be the rotation law on the second factor. The joint reference law is obtained by convolving $\nu$, $P$ and the inverse image of $\nu$ in that order. In every unitary representation its transform is a matrix times an orthogonal projector times the adjoint matrix. It is also invariant under inversion. To check transfer positivity use the spatial kinetic convolutions of the two Wilson factors. They are positive by the tensor-power expansion, central and commute with the vertex rotations. The integration over time bonds applies the positive graph convolutions at vertices. Sandwich by the spatial half weights and restrict the positive kernel to the spatial link law. This works also at singular supports by continuity, or by the positive representation expansion. Compare [Lüscher, Proposition 1](https://bib-pubdb1.desy.de/record/396349/files/7611148.pdf#page=7) and [Jaffe and Janssens, Corollary IX.2](https://arxiv.org/pdf/1607.07126#page=45).

Thus the path uses nonnegative Wilson coefficients and can continue to independent parent Haar links by deforming the link law to product Haar, turning off $b_H$ and tuning the parent coefficient. Convex mixing of **single-link** inversion-invariant laws with positive Fourier matrices preserves this property. The estimates below only use the initial part. The choice of a second Wilson weight avoids any identification of bare couplings between the two ranks.

## 2. Integrate the released directions

At each face set $h_p=\operatorname{diag}(A_p,B_p)$, where the subscript distinguishes $B_p$ from the coupling. Write $x_p^i$ for the two traces, $s_p^i=m-x_p^i$ and $S=\sum_{p,i}s_p^i$. At each edge $e$ start every incident face on the same positive edge, reversing the entire face if necessary. Write $A_{ep}^i$ for its block holonomy, and define

$$
 \begin{split}
 P_e^i &=\sum_{p\ni e}\left(I-\operatorname{sym} A_{ep}^i\right),\qquad
 K_e^i=\sum_{p\ni e}\operatorname{skew} A_{ep}^i,\\
 W^i &=\sum_p x_p^i,\qquad S_e^i=\sum_{p\ni e}s_p^i .
 \end{split}
$$

All matrix norms in the coefficient calculation are Frobenius. After integrating the auxiliary variables, the coefficient of $\tau$ in the log weight is zero. Up to field-independent terms, the coefficient of $\tau^2$ is

$$
 \begin{split}
 V={}&-\left(\eta+30m+\frac{m(23m+1)}{12c}\right)S\\
 &+\frac m8\sum_{e,i}|K_e^i|^2
       +\frac m4\sum_{e,i}|P_e^i|^2\\
 &+6\sum_p s_p^1 s_p^2+\frac12\sum_e S_e^1 S_e^2 .
 \end{split}                                                     \tag{3}
$$

Here and below the four-dimensional native cube is large enough that different neighboring faces share only one bond. Each bond belongs to six faces.

**First cumulant.** Conjugation by the block sign matrix changes the signs of all rotations and leaves every trace invariant. Each face has eight independent rotations which can be transported past the old links into a common frame. Their individual mean is scalar with value

$$
      1-\frac{m\tau}{4c}+\frac{m(2m+1)\tau^2}{96c^2}
                              +O_m((\tau/c)^3).
$$

Use $\mathbb E ZZ^t=mI$ and $\mathbb E(ZZ^t)^2=m(2m+1)I$ by the three fourth-moment pairings. Each inversion has the same mean. The eighth power times the old trace is the exact structure of the mean plaquette. Multiplication by $c$ gives the cancellation by $2m\tau$ and the $1/c$ term in (3).

**Second cumulant.** Suppress face subscripts for a moment. Absorb the orientation signs into the transported $Z_i$ and put $X_i=X(Z_i)$. The coefficient of $\tau$ in the change of a single parent term before averaging is

$$
       Q_p=\frac14\sum_{i=1}^8\operatorname{tr}(X_i^2 h_p)
              +\frac12\sum_{i<j}\operatorname{tr}(X_i X_j h_p).
$$

The required connected coefficient is half the variance of $\sum_p Q_p$. Terms on two different unordered rotation pairs are orthogonal after centering, as are the single-rotation and two-rotation terms. First collect the terms supported on one edge in the common orientation. For its two independent rectangular arrays $Z,Y$ the contribution of a face is

$$
  -\tfrac14(\langle Z,T_p Z\rangle+\langle Y,T_p Y\rangle)
            -\tfrac12\langle Z,N_p Y\rangle ,
 \quad N_p Y=A_p^tY+Y B_p,\quad T_p=(N_p+N_p^*)/2 .
$$

Indeed the second rotation of this common edge is transported by the same $h_e$ for every face. The minus in (1) is included in $Y$. Put $N=\sum_{p\ni e}N_p$ and $T=\operatorname{sym} N$. Half the variance on the edge is

$$
          \tfrac14\Vert T\Vert_{\rm F}^2
               +\tfrac18\Vert\operatorname{skew}N\Vert_{\rm F}^2 .
$$

Here $T$ is $12I$ on rectangular matrices minus left and right multiplication by $P_e^1,P_e^2$. Expanding the first square yields the two symmetric squares in (3), the edge product of the two defects and the linear contribution $-24m S$ after summing edges. The skew square gives the $K$ term since the two traces of skew matrices vanish.

There are $\binom82-4=24$ remaining rotation pairs per face on distinct bonds. They correlate with no other face. Each contributes $\Vert N_p\Vert_{\rm F}^2/8$ to half the variance, with the appropriate cyclic old holonomy. In particular

$$
         \Vert N_p\Vert_{\rm F}^2=2m^2+2x_p^1x_p^2 .
$$

This adds $6\sum_p x_p^1 x_p^2$ up to a constant, giving both the remaining $-6m S$ and the diagonal product in (3). The distinct-face part agrees with [the earlier transverse Hessian test (6)](exceptional-steps.md#4-the-interaction-left-by-a-vanishing-linear-term).

**Uniform local remainder.** Each changed plaquette exponent is even in $\epsilon$, entire and bounded by $C_m|\tau|$ on a common small complex disk for $c\ge1$. The bound holds on all real old backgrounds and in fixed small complex neighborhoods of their link matrices in the orthogonal groups. Expand the exponentials minus one. Connected sets use adjacency through shared links, and a set of $j$ faces costs at most $(C_m|\tau|)^j$ by boundedness. The deletion and logarithm argument of [sphere force §3](sphere-force.md#3-uniform-control-of-the-transverse-integral) gives a common disk and an exponentially summable list of interactions. More explicitly Taylor degree $l$ in the logarithm involves connected support of at most $l$ faces. Root each coefficient at its first face in a telescoping deletion order, or symmetrize over the roots. There are at most exponentially many possible connected supports. Restricting to a specified support by inclusion-exclusion costs at most $2^l$ in the Cauchy bound. Thus the sum of absolute coefficient norms per root is at most $C^l$, also with any fixed polynomial support moments on a smaller disk. The remainder after (3) is $O_m(|\tau|^3)$ **per site**. Using this as a bound on a sum over all sites would lose four powers of mesh.

## 3. Remove the Wilson force square exactly

Let $\nabla_e$ denote left derivatives in an orthonormal skew basis for the Frobenius metric. On one copy,

$$
      |\nabla_e W|^2=|K_e|^2,\qquad
      \sum_e\Delta_e W=-4c_v W,\qquad c_v=(m-1)/2.
$$

For the first identity vary the oriented loops starting with $e$. For the second, the sum of squares of the normalized elementary rotations is $-c_v I$. At the original Wilson density $e^{BW}$, Haar integration by parts gives, for a smooth reading $O$ on the whole configuration,

$$
 \operatorname{Cov}\left(O,\sum_e|K_e|^2\right)
  =\frac{4c_v}{B}\operatorname{Cov}(O,W)
           -\frac1B\mathbb E\sum_e\langle\nabla_e O,\nabla_e W\rangle .
                                                                    \tag{4}
$$

This includes all bonds, in particular those of the opposite time arc. In each copy apply the flow of $m\nabla W/(8B)$ for time $\tau^2$ before measuring the links. Its variation cancels the last term of (4) with the coefficient in (3). Equivalently use the single local step with left exponential of that vector field, with no iteration. This map is a diffeomorphism near zero at each finite lattice, and changing variables proves the coefficient identity even for bounded measurable readings. It is covariant under gauge transformations and reflections. A one-bond enlargement of each support suffices. The two-mark correction is the sum of the two individual changes by the product rule.

Let $\sigma=\mathbb E s_p$ on one copy in the original isotropic cube, and write $\bar s_p=s_p-\sigma$. Introduce the unsigned edge-to-face incidence matrix $J_{ep}=\mathbf1_{e\in p}$. The mixed part of (3) is the pairing with

$$
             L=6I+\tfrac12 J^tJ,\qquad 6I\le L\le18I.            \tag{5}
$$

Indeed every column has four ones and every row has six. The constant row sum is 18. Thus centering both copies adds $18\sigma S$ and a constant to the centered pairing. After the field change the full coefficient acting on old measurements is, modulo constants,

$$
 \begin{split}
       V_{\rm eff}&=\sum_{i=1}^2\left[
             \frac m4\sum_e |P_e^i|^2-\lambda\sum_p s_p^i\right]
                   +(\bar s^1)^t L\bar s^2,\\
       \lambda&=\eta+30m+\frac{m(23m+1)}{12c}
                          +\frac{mc_v}{2B}-18\sigma .
 \end{split}                                                     \tag{6}
$$

In particular the mixed term is exactly invisible to every reading of just one block. The two pure-block terms have identical response on the sum and on the difference of centered marks in the two blocks. These assertions are finite identities and need no bounds from the ultraviolet construction.

## 4. A quantitative estimate on the mixed response

Let $f,g$ be bounded gauge-invariant local readings of one copy with separated supports in fixed physical cells, and use the same functions on both copies. They can depend on the mesh with a common bound for each fixed approximation. Center each by its one-point function. For the connected reading of $(f_1\pm f_2)/\sqrt2$ against $(g_1\pm g_2)/\sqrt2$, the contribution of the mixed term in (6) to the $\tau^2$ coefficient is exactly

$$
           \pm (v_f)^t L v_g,\qquad
                 v_f(p)=\operatorname{Cov}(f,s_p).              \tag{7}
$$

This follows by independence and applies to each of a finite list of translates or components of a time-difference filter. It also gives a test free of the one-copy counterterm by subtracting the two signs. In the following estimates complex conjugate the left reading if needed.

Use the following pure Wilson input for individual plaquettes at each of a finite number of cell sizes $d=a^{\theta+o(1)}$ with $0\le\theta<1$. For $\theta=0$ use fixed sufficiently small physical sides. For a plaquette in the interior, require the chessboard seminorm bound

$$
              z_d(\bar s_p)\le (a/d)^4 a^{-o(1)} .                \tag{8}
$$

Here $a^{-o(1)}$ means a loss smaller than each fixed inverse power on the admitted tails. Only a fixed physical cube is used. Section 5 describes the Wilson inputs. No coincident second moment bound of order $a^8$ is assumed.

**Claim.** With (8) at the indicated scales,

$$
                |(v_f)^t L v_g|\le C_{R,f,g}\,a^{2-o(1)}.         \tag{9}
$$

A fixed positive power already suffices and needs (8) only at fixed side and at $\theta=1/2$.

**Proof.** Write $C_{pq}=\mathbb E\bar s_p\bar s_q$. A small common cell side compared to the distance puts the two plaquettes in distinct cells with fixed interior margins after translating the tiling. Chessboard and (8) bound the covariance by $(a/d)^8a^{-o(1)}$. At closer distances use boundedness. To see the full exponent, fix a large integer $l$. Use the finitely many powers $\theta=i/l$ for $0\le i<l$, realized by nearby hierarchy levels. In the spatial and temporal annulus of distances between a large multiple of $a^{i/l+o(1)}$ and a large multiple of $a^{(i-1)/l+o(1)}$, the absolute row sum is at most

$$
       C_R\,a^{-4+4(i-1)/l+8-8i/l-o(1)} .
$$

This exponent is nonnegative before the small loss, for $1\le i\le l-1$. The last inner ball costs $O(a^{-4/l-o(1)})$ by counting, and fixed macroscopic distances cost $O_R(a^{4-o(1)})$. Thus $\Vert C\Vert_{\rm op}\le a^{-o(1)}$ by the row bound, taking $l$ arbitrarily large on a common schedule. Duality against arbitrary unit coefficient lists gives

$$
                  \Vert v_f\Vert_2\le
                        \sqrt{\operatorname{Var}f}\,\Vert C\Vert_{\rm op}^{1/2}.
$$

On the other hand, at a fixed positive distance from the cell of $f$, a bounded reading costs at most its supremum in a fixed cell. The replicated plaquette costs $a^{4-o(1)}$ by (8). Thus the square norm of the **far** portion of $v_f$ is at most $C_{R,f}a^{4-o(1)}$. For this argument take the probe cells small compared with the separation and tile with a fixed admissible side containing the whole probe, with room for seam shifts. A bounded finite sum of such probes is sufficient.

The matrix $L$ reaches only a single plaquette neighborhood. Every contributing pair in (7) is far from at least one of the respective marks. Split according to the first distance and use (5) and Cauchy on each piece. This proves (9). With just the one shrinking scale, the near count gives $\Vert C\Vert_{\rm op}\le a^{-2-o(1)}$, so the same proof gives $a^{1-o(1)}$.

This estimate addresses a contact problem. Either plaquette of a mixed interaction can meet its corresponding physical reading, but both cannot do so at once. The square-norm estimate controls all the near offsets together. Estimating both columns independently by their largest entry would lose this gain.

## 5. Precisely which Wilson estimates enter

The coefficient result is conditional on the cited finite-family source estimates of W on a common schedule for the **single** group $SO(m)$. No source theorem for an interacting product is used here. Take the vector representation, its symmetry copies, the specified stencils and the signed estimates at compatible placements, including the unit. This is the use of the November construction from [the one-insertion argument](sphere-levels.md#2-matching-the-gauge-force-at-the-release-point) and [the rooted plaquette estimate](wilson/pressure-and-transport.md). We give the scaling details because the orders of limits are essential.

For (8) start a weight-four source with literal cutoff representative $a^{-4}s_p$. A one-curvature color scalar is absent for the simple algebra, so the only lower-weight invariant entry is the unit. Keep all plane components at weight four. In [W (21.8)–(21.10)](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=227) the quotient by the unit then has no growing power of the blocking ratio. With the fixed-family delays of (22.1), initial cutoff budgets (22.14) and a common source envelope, its complete bound down to the joint stop is $a^{-o(1)}$. Subtract the constant giving zero unit at that stop. Backwards substitution on the unit divides by the fourth power of every blocking ratio and keeps the same envelope. Translated or reflected placements on the centered grid use symmetry copies.

For cell side $d$ choose the first stop $\ell$ satisfying the margin in [W (23.13)–(23.14)](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=262). It has $a_\ell=d\,a^{o(1)}$, still above the mesh for fixed $\theta<1$. With the simultaneous initialization, separation and neighbor-ratio reserves of Theorem 22.4, use (22.15) per copied cell. After restoring $a^4$ the bound is

$$
       (a/a_\ell)^4 a^{-o(1)}
        \exp\left[C_\ell(1+\log\widehat\beta_\ell)
                                    (d/a_\ell)^4\right].
$$

The last exponential is subpower by the delays on p. 263. A one-point expectation costs at most the replication norm, so replacing the chosen subtraction by the true mean costs at most a factor two. Use the smaller grid and bracketing argument of W p. 263 for interior offsets, with its placement and symmetry reserves. This proves (8) under the specified inputs. If only finitely many scales are admitted use the corresponding finite loss in §4.

**The one-copy terms.** Distribute $\tfrac m4\sum_e |P_e|^2$ and $\sum_p s_p$ symmetrically among sites, writing their densities as $u_x,w_x$. Choose $\lambda$ and a constant $c_0$ by terminal matching of

$$
               D_x=a^{-4}(u_x-\lambda w_x-c_0)
$$

to zero in the weight-four scalar section. The invariant nonunit line is unique by simplicity, axis flips and permutations. Thus the unit and ordinary Wilson plaquette suffice using [W Lemmas 22.2–22.3](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=247). Use the complete signed discrepancy estimate at fixed cell sides, [W (29.9)](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=322),

$$
                    z_d(D_x)\le\epsilon_a\longrightarrow0 .      \tag{10}
$$

Choose $\eta$ from (6). The choice uses only the pure Wilson history, fixed stencils and a one-point mean. With the strengthened near-identity presentation margins of [the matching argument](sphere-levels.md#2-matching-the-gauge-force-at-the-release-point), $\lambda=o(1)$ because $u_x$ starts with four deviations and $w_x$ with two. The coefficient result needs only the matching and (10). No spectral edge is fitted.

A contact with the same copy requires a prescription. For a pair of well separated marks choose disjoint fixed physical neighborhoods around their small supports. For each single mark multiply the changed reading of §3 by

$$
         \exp\left[-\tau^2 \sum_{x\ {\rm near\ that\ mark},i}
                   a^4(D_x^i-\mathbb E D_x^i)\right].             \tag{11}
$$

Use translated and reflected copies of one neighborhood for every delay, with enough initial padding, applying the rule to each component before taking a difference. All means in (11) are at zero. No spectral data or opposite-mark location enters. One can replace the exponential by $1-\tanh$ of the positive-signed argument for a bounded multiplier with the same coefficient. This rule specifies only the initial response of the measuring fields. A claim for fixed nonzero $\tau$ would require control of the changed marks.

At coefficient two the terms in these neighborhoods cancel exactly in the normalized two-mark expectation. For connected correlations the same conclusion follows by taking the zeroth order marks centered. Every remaining insertion has fixed clearance from both supports. Replication with two bounded marks and (10) gives an absolute bound $C_{R,f,g}\epsilon_a$ after summing, since $a^4$ times the site count is $R^4$. Choose the cells smaller than the clearance and the supports smaller than these cells. A time increment eliminates constant contributions at either end.

## 6. Consequence for the two delays

Use bounded, fixed physical approximations to the matched local energy-density reading with heat padding, for example [the fixed-level presentation](matching.md#constructing-the-common-law). The marks and all their fixed translates must fit the separated cells above. Choose the sum of the two copies with the normalization in (7). With the specified coupling and local changes, for each fixed physical lag index $j$ the coefficient of the reflected correlation satisfies

$$
     \left|[\tau^2] A_j\right|
              \le C_{R,j,k}(\epsilon_a+a^{2-o(1)}).                \tag{12}
$$

The zeroth data are the exact independent Wilson readings. The linear coefficient vanishes, and (12) covers the nonlinear one. Where the zeroth readings have positive limits, it follows that

$$
        \lim_{a\downarrow0}[\tau^2]\log\frac{A_{2j}}{A_j}=0 .
$$

Here the mesh goes first at fixed $R$ and approximation $k$. Take the remaining endpoint limits as for [group induction](group-induction.md#1-what-is-propagated), and only then increase $j$. For any finite list one can use the same coefficients, neighborhood and mark convention. The result on the genuinely mixed part alone, (9), requires neither the contact prescription (11) nor the scalar matching.

The missing uniformity is real. A coefficient bound per site in §2 allows a volume factor on summation. The product identity (7) ceases to be true in the interacting marginal. Even exact vanishing of every fixed-order derivative would need a separate continuation argument to imply a statement for the full release. In particular (12) does not by itself propagate a mass gap.
