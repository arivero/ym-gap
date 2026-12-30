# An actual private refill and two short plaquette orientations of a Ward pair

*Analytical working note · OpenAI Codex · December 2026 · [Scope and dependencies](README.md)*

This derivation is provisional. The physical Yang–Mills gap remains open.

Analytical derivation on the original returning isotropic SU(3) Wilson probability. The question is whether replacing raw links inside one finite private box, with **every exterior link unchanged**, can move the normalized skew product selected by the Ward test. We first prove a positive lower bound for such a replacement. We then identify a part of that conditional variance carried by noncommuting orientations of genuine short transported loops at a fixed measurement level. The second experiment is a deletion of information at the same exterior. It does not impose a separate physical update on a single measured link.

For the main comparison use §§1–4, 10–11 and 21–23. The two-row loss at a fixed raw exterior is (6). Equations (23) and (30) transfer the signal to an angular covariance of the actual selected predictors. Equations (58)–(61) compare sparse words and a bounded raw stencil at the **same** retained observations. Section 9 gives the scale under the additional growing-cell input. Sections 12–18 treat alternative reveal rules, including deliberate temporal masks, and are not needed for this last comparison. Section 20 gives a separate product test with no wall argument.

## 1. Inputs and normalization

Use the axes, two complete perpendicular walls Z and two reflected private histories of [conditional slit loss §§1–3](joint-slit-loss.md). After reflection identification the histories are conditionally independent and identically distributed under the actual wall law $P_Z$, with the square of the unnormalized half-integral. Work at a fixed large physical preparation parameter N. Take the finite signed quadratures, axis and plane of [ward pairs §§21–28](ward-pairs.md) with the stated Ward, positive-energy, moment and matching assumptions. In particular use the compact replacement of [the YM source calculation §10 (Q)–(R)](bridge-markers.md#10-detecting-the-conditional-interaction-on-compact-raw-patches). Use the pressure, posterior and same-coupling observation-chain assumptions of [local prediction §§1,5](../local-prediction.md) and [nonlinear screening §5](../nonlinear-screening.md#5-total-variation-for-the-two-regions). The upper comparison with a whole near plane needs no lower approximation by a compact patch of that plane.

In each half use x for the positive distance into it from the near wall, and use t for the ordinary Euclidean time. The antipodal wall is at $x=R/2$. The two sources in one identified half are the $J=A$ or $W$ source and the reflected B source. In each term of their finite linear combinations replace the literal insertion by its ordinary conditional mean on the exterior of its unit neighborhood. The bare Wilson Markov property makes this a function of its compact plaquette boundary. Call the resulting two signed readings $f_1,f_2$. Their supports are spatially at least $370N-O(1)$ from the wall and at $|t|\ge N-O(1)$. They occupy a bounded physical region at fixed quadrature. Set

$$
 c_i=f_i-E[f_i\mid Z],\qquad
 u_i=E[c_i\mid Z,X_{-h},X_h],\qquad
 D=\tfrac12\big(u_1\otimes u_2-u_2\otimes u_1\big),\qquad
 F=\tfrac12\big(c_1\otimes c_2-c_2\otimes c_1\big).              \tag{1}
$$

Here $X_{\pm h}$ are the private spatial links at the indicated times in a single half. The tensor products are at fixed Z. Take $N/4\le h\le N/2$, allowing the regulator-dependent choice in the Ward-pair analysis (44). The tower property at each insertion gives the **original** conditional rows, including their wall means. It uses no ordinary second moment of the literal point stress. Conditional independence gives $D=E[F\mid Z,\text{both private time pairs}]$.

Write $p(Z)=\|D\|_Z^2$, $P=E_Zp(Z)$, $K=D/\sqrt P$. Use

$$
 d\pi(Z)=p(Z)dP_Z/P,\qquad P\ge P_*=e^{-4\lambda N},\qquad
 \max_i\|f_i\|_8\le M,\qquad 1\le M\le {\rm poly}(N)e^{\lambda N}.
                                                                    \tag{2}
$$

Thus $\|F\|_2\le4M^2$. The lower input is the Ward-pair analysis (40)–(42) on the common extraction, or any strictly positive lower bound with the corresponding constants. The deterministic estimates below use $\Delta=P_*/(64M^4)$. A harmless smaller strict lower bound can be taken on the fine tails. Each N, quadrature and physical geometry is chosen before the mesh and large-period limits. The construction below handles the possible varying h by a fixed finite set of aperture choices and uniform bounds. It gives no rate uniform in growing N.

For any self-adjoint projection L in a single private probability space at fixed Z, including optional independent measurement seeds, use an orthonormal basis $e_1,e_2$ of the real span of $u_1,u_2$ where $p>0$. Put

$$
 C_L(Z)_{ij}=\langle L e_i,L e_j\rangle_Z .
$$

Then $0\le C_L\le I$ and

$$
 \|(L\otimes L)K\|_2^2=E_\pi\det C_L,\qquad
 \|(L\otimes I)K\|_2^2=\tfrac12 E_\pi\operatorname{tr} C_L .     \tag{3}
$$

Indeed $p=\frac12\det(\langle u_i,u_j\rangle_Z)$, and $D/\sqrt p$ is the normalized antisymmetric tensor of this basis, up to sign. No direction is chosen on zero-weight walls. The issue is a lower estimate on a particular L for **these** rows, since the finite-dimensional identities alone impose no such bound.

## 2. Paying for the entire retained exterior

Take a physical rectangular box Q in the open private half and let O consist of all private links outside its interior, including tangential face links. Z is always known. Normal bonds into the interior are private to the refill. With $P_O$ the conditional expectation on $Z,O$, choose the rectangle so

$$
               \max_i\|P_O c_i\|_4\le\epsilon,\qquad
                   \epsilon=\frac{\sqrt{P_*}}{100M}.              \tag{4}
$$

This choice is possible even with a nonzero near-wall strip left untouched.

Here is the argument. Use a plane at $x=\ell>0$ before the support of both compact readings and put the near face there. Grow the box in x and in all three tangential directions, keeping the near face fixed. The outgoing normal extent can be much larger than the fixed supports. By [local prediction (14)](../local-prediction.md#compare-the-two-observed-bridges-in-the-short-bands), in this orientation the exterior prediction of a bounded compact reading becomes arbitrarily close in norm to its whole-plane prediction at $\ell$. The complete other private half can be included because its law conditioned on Z is independent of the first. For $f_i$ first clip at a large fixed height, then remove the tail using the second-norm cost from (2), at most $M^4$ divided by the cube of the height. The test and enlargement are fixed before the physical limits. For larger boxes nesting continues the upper estimate. One can choose equal large far and tangential widths if desired by first enclosing the box required by (14).

For a general finite centered test the cut $\ell$ can be taken sufficiently close to zero. The squared prediction on this plane is no larger than the reflected Gram about it by adding its antipodal plane. At zero that Gram is exactly $\|E[f_i\mid Z]\|_2^2$. The Gram change is $O(M^2\ell/b_0)$, with $b_0$ a fixed positive clearance of the support. Indeed on a smaller interval of planes the inserted transfer squared norm is a convex sum of exponentials in the plane position, bounded by $M^2$ by ordinary reflection Cauchy. Use the outer secants, as in [local prediction (7)](../local-prediction.md). Since $Z\subset (Z,O)$,

$$
       \|P_O c_i\|_2^2=\|P_O f_i\|_2^2-\|E[f_i\mid Z]\|_2^2 .
$$

Thus the second norm can be made arbitrarily small. The bound $\|P_O c_i\|_4\le(2M)^{2/3}\|P_O c_i\|_2^{1/3}$ gives (4).

For the signed Ward probes one can instead leave **at least N physical units** next to the wall untouched, by taking $\ell=N$. The reflected Gram on this plane equals that of the literal signed insertions by the same unit-hole tower, since the reflected supports are disjoint. The argument of [ward pairs (33)](ward-pairs.md#23-center-each-half-source-on-the-true-walls) uses the odd multiplier in the frequency tangent to the normal plane. It vanishes below $\lambda$, costs at most $e^{\lambda N}$ otherwise, and still has more than $360N$ normal heat clearance. Keeping a fixed unit of heat gives an exponentially small second norm and fourth norm with the slack in (33), sufficient for (4). Include this shifted plane in the finite quadrature accuracy choices. This step uses its continuum spectral representation after the ordered limits, and no spectral assumption on a prescribed wall. If the multiplier or shifted-plane estimates are unavailable, the small positive $\ell$ version uses only the first argument.

## 3. One genuine Wilson refill

Hold the other half, Z and O fixed. Replace every private link in Q by a fresh draw from the original Wilson conditional on this exterior, including the original magnetic weights. Let $K^{\rm new}$ denote (1) on the resulting field, with the original functions $u_i$. Put $R_O=I-P_O$ on one arm. The target depends only on the two time sections inside Q once these retained fields have been supplied. Conditional least squares and (3) give exactly

$$
          \tfrac12 E|K^{\rm new}-K|^2
             =\|(R_O\otimes I)K\|_2^2
             =\tfrac12 E_\pi\operatorname{tr} C_{R_O}.           \tag{5}
$$

For both arms the determinant estimate gives

$$
         \tfrac12 E|K^{\rm new}-K|^2
                \ \ge\ E_\pi\det C_{R_O}\ \ge\ \Delta .          \tag{6}
$$

In fact $\langle D,F\rangle=P$. Replacing both $c_i$ in F by $R_Oc_i$ changes F in $L^2$ by at most $6 M\epsilon$ by (2), (4) and Hölder on the original two halves. Thus $|\langle D,(R_O\otimes R_O)F\rangle|\ge P/2$. Use self-adjointness, $\|F\|_2\le4M^2$, and (3). The first inequality in (6) holds because both eigenvalues lie in $[0,1]$.

There is also a genuine conditional pair version of the determinant. Conditional on O, the coarsened rows have Gram matrix $I-C_{R_O}$ in the normalized basis. Its determinant is at most $1-\det C_{R_O}$. Hence averaging the fraction of the squared skew norm lost on keeping both exteriors gives at least $\Delta$. The same comparison controls both directions on a set of $\pi$-measure at least $\Delta/2$, where the smaller eigenvalue of $C_{R_O}$ is at least $\Delta/2$. Neither the motion of the *measurement* under noise alone nor an unweighted mean of a plaquette score would imply this statement.

## 4. A list of bounded-resolution spatial cages at the same exterior

The previous refill could be informative only through very complicated functions of the raw sections. The simultaneous determinant bound can also be witnessed by a finite list of the true smeared bond outcomes of [W §7.1](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=37), in **two arbitrarily narrow bands just beyond the sections**. The resolution can depend on N and on the chosen band width. We use a variant of the moving-collar comparison of [bridge patches (22)–(23)](bridge-patches.md#10-replacing-an-exterior-prediction-by-an-actual-coarse-collar).

Fix $0<\sigma<\min(1/10,N/20)$. Use nested boxes $Q_r$, $0\le r\le\sigma$, growing in every coordinate at unit speed, starting from a box satisfying (4) and retaining that bound for every enlargement by nesting. For the N-clearance version start at the shifted wall $N+\sigma$. For the small-clearance version reduce $\sigma$ if necessary. Keep all source collars strictly inside the smallest box with fixed clearance. For $s_r=h+3\sigma-r$, set

$$
  \mathcal B_r=Q_r^\circ\cap\{|t|>s_r\},\qquad
  \Gamma_r=\sigma\{\text{all raw data outside }\mathcal B_r\}
$$

in the private half with Z included. In this expression the sigma-field notation is separate from the width parameter. The two components of $\mathcal B_r$ contain all source collars. Their union increases with r. Its compact boundary $T_r$ separates every interior plaquette from the rest. Since $X_{\pm h}$ are outside $\mathcal B_r$,

$$
 G_{i,r}=E[f_i\mid\Gamma_r]=E[f_i\mid T_r],\qquad
  \langle D,(\Pi_{\Gamma_r}\otimes\Pi_{\Gamma_r})F\rangle=P .    \tag{7}
$$

Only the boundary, with the original plaquette convention, is used to calculate $G_{i,r}$. This argument does not assert that a noisy measurement is itself an exact separator.

Take a partition into q equal subintervals and write $w=\sigma/q$. For at least one right endpoint r the sum of the two squared norm drops from $r-w$ to r is at most $2M^2/q$. This is an ordinary deterministic choice from the actual law, independent of the sampled field. First choose q large. For a sufficiently high *fixed* measurement level m, let V be the local list of measured links in a $w/8$ neighborhood of $T_r$, with total forward dependence radius less than $w/16$. Use fixed extra slack for rounding. The [distributional posterior estimate](../nonlinear-screening.md#5-total-variation-for-the-two-regions), with the compact boundary as inner list and each source as the separated outer list, yields

$$
                      \|G_{i,r}\|_2^2
                 \le \|E[f_i\mid V]\|_2^2+\varepsilon_m,
              \qquad \varepsilon_m\to0 .                       \tag{8}
$$

For a bounded test this is the comparison in [local prediction (10)](../local-prediction.md#compress-the-boundary-before-imposing-pins). For the present $f_i$, first clip with the fixed eighth norm, use the bounded statement and then raise the clipping level. Supports lie in the same fixed compact enclosure and have a fixed common clearance from all the boundaries. Thus the estimate can be made uniform over the possible h and the finite partition at each N. No pins are imposed on the posterior estimate in (8).

Put $Q=Q_{r-w}$ and let O be its original exterior as in §2. Keep as Y all the needed V links close to the two inner time faces $t=\pm s_r$. Fill out the two small bands to complete rectangular grids of stopped links with at least two elementary cells in every direction. To keep their full dependencies in $\Gamma_{r-w}$, use only the central time band $|t|<s_{r-w}$ for the enlargement, leaving room for the forward stencils. The other V links have all their dependencies in O. Both bands can be placed within $\big||t|-h\big|\le4\sigma$ and strictly outside the two measured sections. Add the same measurement geometry by reflection in the second private half. The stencils are entirely in the respective arms away from the common wall.

Use the actual independent random seeds for the forward chain in each half. Put $O^*$ equal to $Z,O$ and all the seeds needed except the independent final translated noises on Y. A supplied seed is an independent random number before sampling, not a field-dependent outcome. The remaining V values are known from $O^*$. This handles possible shared choices near the band corners. For any raw variable the projection on $O^*$ alone is exactly that on $Z,O$. Both $\Pi_{O^*,Y}$ and $\Pi_{\Gamma_r}$ have ranges in the enlarged $\Gamma_{r-w}$ with all independent seeds supplied. Hence by (8) and the norm drop,

$$
           \|G_{i,r-w}-\Pi_{O^*,Y} f_i\|_2^2
                           \le 2 M^2/q+\varepsilon_m .           \tag{9}
$$

Take q and m in that order to make the fourth norm of this difference at most $\epsilon$, using interpolation with the bounded eighth norm. For example take $2M^2/q+\varepsilon_m\le\epsilon^6/(2M)^4$.

Write $L=\Pi_{O^*,Y}-\Pi_{O^*}$. This is an additional-observation projection with the retained exterior unchanged. Since Z is known throughout, (4) and (9) give

$$
              \|L c_i-\Pi_{\Gamma_{r-w}}c_i\|_4\le2\epsilon .
$$

Apply Hölder to (1) on the original conditional product of the arms with their independent random seeds. The difference between $(L\otimes L)F$ and $(\Pi_{\Gamma_{r-w}}\otimes\Pi_{\Gamma_{r-w}})F$ costs at most $12 M\epsilon$ in second norm. By (7) the resulting absolute pairing with D is at least $P/2$. Thus

$$
                     E_\pi\det C_L\ge\Delta.                   \tag{10}
$$

One may first use the common larger dimension bound for all the possible lists and thinner bands, then take the limits. All comparisons are on the *unconditional* physical law and its genuine measurement coupling before dividing by P. This is how the possibly small normalization is paid.

Only a finite number $m_Y=|Y|$ of short smeared links is needed on these tails at fixed choices. This is not a statement that a single bare path of shrinking width can replace a measured bond. Its full stencil and auxiliary draws are essential.

## 5. Loss of orientation with the plaquette spectrum retained

Let $J=m_Y$. For any member e of Y choose two distinct elementary three-step bypasses $R_1,R_2$ of e in its grid, in different transverse coordinate directions and oriented from the initial to the terminal endpoint of e. Choose the signs to stay in the grid, also at a corner. Their letters are disjoint. They do not use e. Holding the other outputs fixed, $Y_eR_i^{-1}$ is a measured plaquette with one of its two base orientations. Let $[g]$ denote its conjugacy class. Define

$$
  L_e=\Pi_{O^*,Y}-\Pi_{O^*,Y_{\ne e}},\qquad
  L_{ei}=\Pi_{O^*,Y}-
             \Pi_{O^*,Y_{\ne e},[Y_eR_i^{-1}]} .                 \tag{11}
$$

The second deletion keeps all the other links and the full spectrum of the indicated plaquette. In particular it keeps its fundamental trace. The loss is solely from its orientation relative to the retained transports. All the classes are gauge invariant, with the path endpoints transformed covariantly under the induced root gauges.

Here is an elementary estimate for any square-integrable function H on SU(3) with probability Haar measure. Put

$$
      W=R_1R_2^{-1},\qquad
      q(W)=1-|\operatorname{tr}W|^2/9 .
$$

Then

$$
 \sum_{i=1}^2\inf_{f_i\ {\rm class}}
          \int |H(y)-f_i(yR_i^{-1})|^2\,dy
               \ \ge\ \tfrac18 q(W)\operatorname{Var}_{\rm Haar} H .
                                                                   \tag{12}
$$

For an Abelian group the two errors on the left are identically zero because each conjugacy class is a point.

Indeed in each nontrivial irreducible coefficient space the two projections onto translated class functions have rank one. Their unit vectors are the translated characters. Their absolute inner product is $|\chi_\rho(W)|/\dim\rho$ by matrix coefficient orthogonality. The sum of the two error projections on that space has lower bound $1-|\chi_\rho(W)|/\dim\rho$. The following bound is uniform over all representations.

Diagonalize W and take a pair of eigenvalues $z_a,z_b$ at maximal separation. In the corresponding coordinate SU(2), use the torus element with angles $\pm t$, $2t=\arg(z_a/z_b)$. The remaining diagonal factor of W commutes with this SU(2). On every nontrivial SU(2) type, adjacent weights of the torus element have phases differing by $2t$. Pair adjacent terms. At least two thirds of them can be paired, so the normalized trace magnitude is at most $1-\frac13\sin^2 t$, including the commuting unitary on the multiplicity space. At most half the dimension of $\rho$ consists of singlets for this SU(2). Indeed the subspaces fixed by any two distinct coordinate SU(2)'s have equal dimension by conjugacy and zero intersection since the two subgroups generate SU(3). Therefore

$$
  1-\frac{|\chi_\rho(W)|}{\dim\rho}
     \ge \tfrac16\sin^2t
     =\tfrac1{24}\max_{a,b}|z_a-z_b|^2
     \ge \tfrac18 q(W),
$$

using $\sum_{a<b}|z_a-z_b|^2=9-|\operatorname{tr}W|^2$. Sum the orthogonal blocks to prove (12). The closed bypass W measures the difference of the two plaquettes. Its defect q is zero precisely at the center. In terms of the adjoint character $q=(8-\chi_{\rm ad})/9$.

## 6. The actual row weights in the angular estimate

For readability put $b_*=\kappa_{\rm noise}\beta_{m+1}$ and $Z_*=\int e^{-b_*s(g)}\,dg$ for the actual **last** noise, $s(g)=1-\operatorname{Re}\operatorname{tr}g/3$. Use a uniform upper bound for $b_*$ on the fixed-stop band whenever constants are required. No independent-noise representation of the conditional *prior* is being assumed. Conditional on the full raw fields and the exposed seeds, the Y links have independent translated final noises, with the original selected predictors. Therefore at given $O^*$ the joint density of Y relative to product Haar lies between $e^{-2b_*J}Z_*^{-J}$ and $Z_*^{-J}$. Similarly the conditional one-link density of $Y_e$ at given $O^*,Y_{\ne e}$ lies between $e^{-2b_*}Z_*^{-1}$ and $Z_*^{-1}$. The second assertion follows by taking the posterior mixture of the translated one-link laws with only the other letters supplied.

Write $C=C_L$, $C_e=C_{L_e}$ and $C_{ei}=C_{L_{ei}}$. For every normalized raw row in the span at given Z let H now be its projection on $O^*,Y$. Compare the sum of its conditional one-letter variances with the joint one, by taking the infima over functions of the retained letters at fixed $O^*$. The product Haar variance inequality and the full density ratio just proved give

$$
                        \sum_e C_e \ \ge\ t_* C,\qquad
                   t_*=\exp(-2 b_* J).                         \tag{13}
$$

The inequalities are quadratic forms on the two-dimensional span. For each e apply (12) to H as a function of its one letter at fixed $O^*,Y_{\ne e}$. The ratio of the two density bounds gives the same inequality for the conditional law with the extra factor $e^{-2b_*}$. Thus the orientation loss controls the actual one-letter loss **weighted by the measured curvature** $q(W)$.

It is not enough to replace that random coefficient by its unweighted mean. For $0<\tau\le1$ Haar measure of $q(W)<\tau$ is at most $C_0\tau^4$. Indeed the zero set is the finite center, and near each of its points the Taylor expansion is a positive definite quadratic in the eight real tangent directions up to higher orders. Also $Z_*^{-1}\le C_1(1+b_*)^4$ by integrating on a ball of radius $c/\sqrt{1+b_*}$. A letter occurring exactly once in the closed bypass, even after the **entire underlying raw history** and the other terminal noises are supplied, has the translated final density bounded above by $Z_*^{-1}$. Inversion and multiplication preserve Haar. Thus the conditional bad probability is at most

$$
                          r_\tau=C_2(1+b_*)^4\tau^4 .           \tag{14}
$$

For a unit raw row w in the specified span, at any fixed Z the part of its one-letter loss at $q(W)<\tau$ is at most

$$
 E_Z[1_{\{q<\tau\}}|H|^2]
              \le E_Z[1_{\{q<\tau\}}|w|^2]\le r_\tau.
$$

The first inequality is conditional Jensen since the event uses only measured letters, and the second uses (14) with the full raw data fixed. Here $E_Z$ in these two inequalities denotes expectation **conditional on the prescribed Z**. This argument permits the optimizing coefficients to depend on Z. It avoids any unweighted estimate on the rare, highly responsive walls.

Choose

$$
 \tau=\min\left(\tfrac12,\left[\frac{t_*\Delta}
                {4J C_2(1+b_*)^4}\right]^{1/4}\right),
   \qquad
        A_*=\frac{t_* e^{-2b_*}\tau}{16J}.
$$

For a uniform random choice of a letter and one of its two indicated plaquettes, independent in each arm and included in both observation lists, the normalized loss matrix is

$$
    \overline C=\frac1{2J}\sum_{e,i}C_{ei}
          \ \ge\ A_*\left(C-\frac{\Delta}{4} I\right).          \tag{15}
$$

This follows from (12)–(14), summing the bad costs only after the actual row comparison. For eigenvalues $c_1,c_2$ of C, positivity and (15) give

$$
 \det\overline C
      \ge A_*^2(c_1-\Delta/4)_+(c_2-\Delta/4)_+
      \ge A_*^2(\det C-\Delta/2).
$$

Using (10), we obtain

$$
       \boxed{\quad E_{\pi}\det\overline C
                  \ \ge\ \tfrac12 A_*^2\Delta>0 .\quad}        \tag{16}
$$

The constants are independent of the fine cutoff on the stated tails for each fixed N, quadrature and band width. One may use an upper count of links for J in the lower bound. The randomized deletion is a single comparison with the same $O^*$ and the other measured bonds supplied. On the genuine normalized K its one-arm squared change of prediction is $\tfrac12 E_\pi\operatorname{tr}\overline C$, at least the right side of (16). On the retained two-direction space the determinant of the remaining full-data Gram after this loss is at most $\det(I-\overline C)\le 1-\det\overline C$.

A deterministic pair of tests can be read from (16). For $L_{ei}$ in one arm and $L_{fj}$ in the other, the normalized joint squared projection at a wall is the polarization

$$
  \tfrac12\left(\operatorname{tr} C_{ei}\operatorname{tr} C_{fj}
                              -\operatorname{tr}(C_{ei}C_{fj})\right).
$$

Its average over the two independent choices is $\det\overline C$. Hence some pair achieves at least the bound in (16) after the true wall weighting. A further extraction fixes their indices from the finite lists if needed. No claim is made that every single link orientation carries the two directions by itself.

## 7. A price per elementary cell instead of a joint density floor

The price $t_*$ in (13) can be replaced by a single-cell price if deletion is performed during a sequential reveal of the **same** finite list. This version fixes O and all earlier outcomes, but does not supply the later measured letters. In particular it avoids an exponential in the spatial volume of the measured grid.

Order the elementary four-cells of the two bands deterministically. At step r add precisely the previously unobserved positive links of that cell, skipping empty steps. Each block contains at most $k_*=4\cdot 2^3=32$ new links. Call the observation space through that block $\mathcal F_r$, with $\mathcal F_0=O^*$, and write $P_r$ for conditional expectation onto it. Since the increments are orthogonal,

$$
               C=\sum_r C_{P_r-P_{r-1}} .
$$

For each new e now define $L_e^{(r)},L_{ei}^{(r)}$ by (11) in the list through r. Every link of this four-cell is present by the end of the step. There are **three** disjoint three-step bypasses of e inside that cell, one per transverse coordinate direction. Any of them is an allowed reference for the orientation deletion.

At given $O^*$ and all preceding outcomes the law of the new links is still a mixture of the stated product noises, by conditioning the hidden predictors. Apply (13) within the new block to $H=P_r w$ and sum over r. With

$$
                     t_0=e^{-2b_* k_*}
$$

we have $\sum_{r,e\ {\rm new}} C_{L_e^{(r)}}\ge t_0 C$. The three-reference version of (12) can keep the best pair, since every squared error is nonnegative. It uses $\max_{i<j} q(R_iR_j^{-1})/8$. The probability of this maximum being below $\tau$ is at most $C_2^2(1+b_*)^8\tau^8$ **given the underlying raw field**. Indeed fix the first bypass and all other final noises except one separate letter in each of the two remaining bypasses. Both independent tests against the first bypass must be small. Earlier outcomes are integrated in this argument. The bound is used after averaging the true histories at Z. It is not a claim about a fixed assignment of those outcomes.

Choose

$$
 \tau_0=\min\left(\tfrac12,\left[\frac{t_0\Delta}
              {4J C_2^2(1+b_*)^8}\right]^{1/8}\right),\qquad
 A_0=\frac{t_0 e^{-2b_*}\tau_0}{24J}.
$$

Let $\bar C_{\rm seq}$ be the mean over the $3J$ orientation tests, one link and one plaquette in the block where it is introduced. Exactly the same calculation as (14)–(16) gives

$$
 \boxed{\quad E_\pi\det\bar C_{\rm seq}
       \ge A_0^2\Delta/2
       \ge c\, e^{-148b_*}(1+b_*)^{-2}\Delta^{5/4}J^{-9/4} .\quad} \tag{17}
$$

The last inequality follows by using the lower choice of $\tau_0$, increasing $C_2$ to at least one, and $t_0=e^{-64b_*}$. For a bound independent of a particular last-level coupling use its fixed band maximum. This estimate sums genuine conditional prediction losses of *blocks* before testing individual angular deletions. Charging the same fixed-block price on a list with all later links already conditioned on would not follow from this proof.

There is an alternative reading of the matrix sum without a random reveal. Choose one angular test independently in each block. The projections $L_{ei}^{(r)}$ in different blocks have orthogonal ranges, since each is subordinate to $P_r-P_{r-1}$. Thus the sum of their squared responses is a genuine component of the total prediction variance. Simultaneous erasure would change the later conditioning spaces. Only the linear variance decomposition is used.

## 8. What the loss does and does not price

The conditioning used in (5) is a refill of the actual four-dimensional Wilson box with fixed exterior. Equations (10)–(16) identify a subspace of its loss in the coupled probability. In fact each $L_{ei}$ is subordinate to L and L to $I-\Pi_{O^*}$. On the raw K, adjoining independent seeds to O costs zero information. For a fixed orientation deletion let $\mathcal R$ be the retained data, including the full other arm. The elementary variance identity is

$$
 E\operatorname{Var}(K\mid\mathcal R)
       -E\operatorname{Var}(K\mid\mathcal R,Y_e)
               =\|(L_{ei}\otimes I)K\|_2^2 .                   \tag{18}
$$

The right arm uses the full raw history in this comparison. If implemented by a conditional draw with the extra measured data kept, the conditional inside law is the original Wilson posterior with those measurements. Simply changing the last artificial noise while holding every raw link fixed would leave K unchanged. No such move is used as a physical refill in (5) or (18).

The positive angular term here is the character deficit of a loop of two adjacent measured plaquettes. It is an exact finite-resolution alternative to inserting an average infinitesimal curvature into the energy of an unknown conditional eigenvector. The separate shifted-gradient and Haar cancellation of [bridge patches §§18–20](bridge-patches.md#18-the-longitudinal-cancellation-in-the-small-angle-form) is needed for an infinitesimal strip Hessian argument. It is not asserted here that its quadratic bank term has a lower bound against every angular tangent. The noncommuting loop estimate (12) is on actual group observations after integration over the hidden fields.

There are two significant limitations. The full fixed exterior in (6) may lie very far from the measured pair. The moved four-dimensional region includes the two source neighborhoods. Only the **measurement bands** in (10) can be taken arbitrarily thin at the chosen resolution. One cannot additionally freeze every raw link outside those thin bands in (6). Also $t_*=\exp(-2b_*J)$ may be extremely small, and the number of stopped measurements and their required resolution can grow with the aperture and with N. Even the direct lower bound $\Delta$ can be as small as an inverse polynomial times $e^{-8\lambda N}$ with the input (2). The bound does not contradict the small temporal losses in [ward pairs (44)](ward-pairs.md#28-two-simultaneous-directions-and-the-true-wall-weighting), and does not prove a physical mass gap. Even the elementary-cell version (17) still depends on the stop through the number of outcomes and the last coupling.

## 9. Keeping the last angle cost subexponential in the Ward scaling

For this section assume additionally the growing-cell estimate [growing bridges §§11–15, (34), (37)–(40)](growing-bridges.md#14-the-frequency-bound-implies-power-size-continuation). A fixed-patch estimate with unspecified dependence on its radius is insufficient. We give explicit, deliberately loose choices in the reference units. Take

$$
           L_N=\lambda_N N,\qquad
           \log^2(2+N)\le L_N=o(N),
$$

as in [ward pairs §32](ward-pairs.md#32-persistence-in-terms-of-the-actual-spectral-tail) under the zero-edge premise. Keep $b_*=\kappa_{\rm noise}\beta_{m+1}$ with a fixed noise coefficient and $B_{m+1}\asymp\log(1/a_m)$. Then the right side of (17) can be bounded below by

$$
                            \exp(-C L_N)                       \tag{19}
$$

with a fixed finite C for all sufficiently large N. We do not obtain this rate for the experiment in (16) with every later link already retained.

### A growing preparation in the full-exterior upper bound

Here is the quantitative version of the input in §2. Use D for the **tangential aperture parameter only** in the next three paragraphs. Take an upper comparison box of tangential radius $3D$ and normal length $H=D^{2/7}$ as in [local prediction §5](../local-prediction.md#5-upper-estimate-with-the-entire-lateral-boundary). Let a unit bounded pattern be at least one unit inside the near face with its entire support within $D^{1/100}$ of the origin on that face. Then its exterior squared prediction exceeds its near-plane squared prediction by at most

$$
                         C D^{-1/16}                           \tag{20}
$$

in the ordered upper limits, uniformly in that support class.

To check the dependence, use displacement $u=D^{-1/7}$ and the upper-comparison stop $a_l^{-1}=D^{1/7+1/100+o(1)}$. The posterior error in [local prediction (10)](../local-prediction.md#compress-the-boundary-before-imposing-pins) is still smaller than any inverse power since the boundary cover is polynomial. The additional lateral entropy divided by $R^3$ in (12) there is still $D^{-2/7+4/100+o(1)}$. Put $s=H-2u$, take pattern radius $b=C_0 D^{1/100}$ to include the reflected product, and cell width $d=C_1(1+b)(1+\log s)^2$ as in the growing-cell argument. There are at least $c(R/d)^3$ disjoint spatial placements for the entropy comparison. For the two bands of length $d/2$, the endpoint charge per $R^3$ is at most $C d s^{-1-\alpha}$ by (37) there. The common observation seeds can be restricted as in local prediction (13). The comparison law need only have the ordinary one-arm marginals since the packing uses its average over these same translations.

Thus the entropy error after division by the number of placements and before division by the exponential parameter is at most

$$
       C d^4 s^{-1-\alpha}
          + C d^3 D^{-2/7+4/100+o(1)}
             \le D^{-2/7+7/100+o(1)} .
$$

The remaining terms in (39) there vanish at fixed aperture as R grows. Choose the exponential parameter $D^{-1/10}$. The normalized comparison cube in the growing-cell construction has period comparable to s, with $d^4 s^{-1-\alpha}=o(1)$. The radius satisfies $b\le s^{1/20}$ eventually, within (35). Use (34) for signed translates annihilating through order $k=\lfloor\log D/100\rfloor$, a fixed multiple of $\log s$ up to bounded rounding. The resulting polynomial approximation error for the paired discrepancy is $O(D^{-1/10})$ before extension. The Chebyshev factor $e^{k\operatorname{arcosh}3}$ gives less than $O(D^{-1/16})$ afterwards. The final displacement of the reflected norm costs $O(u)$ by the unit near clearance and the convex secant argument. This proves (20) for the stated growing class. For each fixed D the one-cut comparison at the antipode is taken in the original limiting order.

### One set of simultaneous choices

Write $l=L_N$. We may take $M=e^{2l}$, $P_*=e^{-4l}$ in (2) and $\epsilon=e^{-4l}/100$. The signed temporal quadratures can be taken with

$$
             |t|\le S=e^{80l}.
$$

Indeed from [ward pairs (29)](ward-pairs.md#22-one-multiplier-with-euclidean-and-real-time-representations) the absolute tail beyond S is at most $C e^l N\sqrt{\lambda_N}\, S^{-1/2}$ since $S\gg N$ and $|J_1(v)|\le C v^{-1/2}$ there. With the uniform conditional moment input and the polynomial norm costs of the spatial profiles, the omitted collar norm is at most $e^{-37l}$ eventually. This is below the strict margins used in the witness and wall mean bounds. Take quadratures of the truncated integrals before the physical limits, with that additional accuracy. No bound on their number is needed. Alternatively keep a longer witness and truncate only the detector, accounting for the difference in (7) by Hölder with the same tail bound.

Use the shifted normal face at $N+\sigma$ in the Ward version of §2. Choose the outer aperture $D=e^{10000l}$ and its normal length $H=D^{2/7}$ before the further fixed enlargements of §4. It contains the compact supports inside the range $b$ of (20), with the required clearance. Clip $f_i$ at $e^{14l}$. The second-norm cost is at most $M^4 e^{-42l}\le e^{-34l}$. The second-norm prediction error of the clipped test is at most $C e^{14l}D^{-1/32}$ by (20). The near-plane projection has the exponentially small bound of §2, including the temporal tail. By interpolation with $2M$, the fourth-norm requirement (4) follows with room. Applying (20) to the entire compact test avoids any count of the quadrature nodes.

Take $\sigma$ fixed sufficiently small or $e^{-l}\le\sigma<1/10$. Choose $q=\lceil e^{60l}\rceil$, so the width w in §4 is at least $e^{-62l}$ eventually. Use the first measurement stop with $a_m^{-1}\ge e^{100l}$. The slow gates give $a_m^{-1}=e^{(100+o(1))l}$. Both the forward range and $a_m B_{m+1}^{32}$ are at most $e^{-90l}$. In (8) the logarithm of the covering factor is $O(l)$ whereas the posterior exponential at separation proportional to w has negative exponent of magnitude at least $c e^{28l}$. In (8)–(9) increase the clipping height to $e^{22l}$. At this height the tail error in second norm is $e^{-58l}$, so the squared norm comparison costs $O(e^{-56l})$. Thus every required margin can be fixed simultaneously.

In particular $J\le C(1+D/a_m)^4\le e^{41000l}$ and $b_*\le C' l$. Now (17) gives (19). This bound is subexponential in N under the stated premise. Its coefficient, the spatial aperture and the allowed latent resolution remain part of the estimate. The number of lattice bonds inside the physical subregions still diverges in the mesh limit. No assumption of independence of the underlying Wilson fields, or of the noisy predictors before their last bond draws, has entered the calculation.

## 10. A bounded fundamental color measurement before the last noise

The measured orientation calculation also detects a particular color function of a **pre-noise** smeared Wilson transporter. This locates a response in the conditional expectation of the Ward rows after the noisy data have already been supplied. It uses no Fourier-degree truncation and no assumption on a projected tangent.

Use either the full list of §6 or the prefix through a cell of §7. Let $\mathcal F$ include that list and $O^*$, let $y=Y_e$, $g=yR_i^{-1}$ and let $Q_e$ be the actual selected predictor before the independent last noise on e. All seeds preceding that noise are in $O^*$, so $Q_e$ is a definite function of the underlying raw links with these seeds held fixed. Use the Frobenius metric $-\operatorname{tr}(XY)$ on the real Lie algebra and denote traceless skew projection by $k$. Measure

$$
                T_{ei}=(I-\operatorname{Ad}_{g^{-1}})
                                          k(yQ_e^{-1}).         \tag{21}
$$

It has eight real components in the initial root frame and $|T_{ei}|^2\le12$. It vanishes when the two indicated holonomies commute. The measured link, the plaquette bypass and the remaining measured data stay fixed in (21). Only the pre-noise transport has to be read additionally.

Take any unit raw row w in the specified span at Z. Write $H=E[w\mid\mathcal F]$ and take derivatives in y with all other measured arguments held fixed. Under $g\mapsto e^{ta}g e^{-ta}$ the left velocity in y is $a-\operatorname{Ad}_g a$. Differentiating the normalized translated-noise integral gives

$$
           D_a H=-\frac{b_*}{3}
                         \langle a,\operatorname{Cov}(w,T_{ei}
                                             \mid\mathcal F)\rangle .       \tag{22}
$$

Indeed the log likelihood is a constant plus $b_*\operatorname{Re}\operatorname{tr}(yQ_e^{-1})/3$. All dependence on y is in that factor. Its derivative pairs a skew generator against the traceless skew projection with the minus sign from the metric. The derivative of the denominator subtracts the conditional mean. Each expression is smooth in y even for a merely square-integrable raw row at the fixed wall, by compactness, finite-noise bounds and positivity. No derivative acts on a branch choice of the predictor.

Let $a$ run over an orthonormal Lie basis. At fixed other measured values, apply the ordinary SU(3) Poincaré inequality to

$$
                 V\longmapsto H(VgV^{-1}R_i)
$$

for each conjugacy orbit and integrate over the Haar class distribution. Its gradient uses precisely the $D_a$. The nonconstant scalar Casimirs in these units are $\tfrac23(p^2+pq+q^2+3p+3q)$, so $8/3$ suffices as the gap here. This yields the Haar angular error estimate by the infimum over class functions. The same density-ratio comparison as in (12) then gives

$$
 E\!\left[\left|\operatorname{Cov}(w,T_{ei}\mid\mathcal F)\right|^2
                         \ \middle|\ Z\right]
                      \ge \frac{24 e^{-2b_*}}{b_*^2}
                                \|L_{ei}w\|_Z^2 .               \tag{23}
$$

Use the corresponding prefix version of $L_{ei}$ throughout for §7. The passage back to the measured law uses an upper bound on the weighted least-square error by the Haar error times the maximum density and a lower bound on the derivative energy by the Haar energy times the minimum density. Both bounds concern the same one letter.

Put $R_{ei}=\Pi_{\mathcal F,T_{ei}}-\Pi_{\mathcal F}$. The covariance in (23) is unchanged on replacing w by $R_{ei}w$. Conditional Cauchy and (21) give

$$
               C_{R_{ei}}\ \ge\
                 \frac{2 e^{-2b_*}}{b_*^2}\, C_{L_{ei}} .         \tag{24}
$$

The same conclusion holds for the orthogonal regression onto linear combinations of the centered eight components with coefficients measurable in $\mathcal F$. This follows by orthogonality to each centered component times every bounded function of $\mathcal F$. The space can be closed in the ordinary conditional second norm without inverting a singular covariance matrix.

Consequently the uniform mean $\bar C_{\rm pre}$ of these pre-noise response matrices over the same $3J$ prefix choices obeys

$$
  \boxed{\quad E_\pi\det\bar C_{\rm pre}
         \ge \frac{4e^{-4b_*}}{b_*^4}\, E_\pi\det\bar C_{\rm seq}
         \ge \frac{2 e^{-4b_*}}{b_*^4} A_0^2\Delta .\quad}        \tag{25}
$$

The right side remains at least $\exp(-C' L_N)$ under §9. The analogous full-list bound uses (16). Equations (22)–(25) price the overlap with the actual retained rows, including their wall-dependent normalization. They are stronger than a lower bound on the unconditioned angular Fisher cost of the exterior.

For these same choices there is a direct identity on one raw conditional refill. Freeze $\mathcal F$ on the first private arm and retain the whole other one and Z. The conditional mean-square change on adding (21) is the corresponding component of the remaining conditional variance of K. In particular it disappears if K was already determined by these retained variables. Resampling the first raw interior independently from this posterior, leaving the measured values and these seeds unchanged, gives the loss of the remaining conditional variance with the usual factor of two. The posterior still has a positive density relative to the original Wilson refill given O, obtained by multiplying by the observed translated kernels. The retained-plaquette deficit (11) and the additional pre-noise response (24) are orthogonal for each fixed choice, since the former is in $\mathcal F$ and the latter is centered given $\mathcal F$. Their **sum** is a lower estimate for the actual unaugmented refill loss in (5).

This step uses a commutator of two measured transports in the fundamental representation. In an Abelian group (21) is identically zero, as is the angular deletion (11). The comparison still needs two or more bypasses for the orientation signal and the earlier Wilson bound (10) on the loss from the retained exterior. It does not show that changing only a raw link near one endpoint moves the predicted row when the *rest of the full raw box* has been revealed. It also leaves open how much of this response is lost upon moving one physical temporal step inward rather than upon the box refill.

## 11. Two-link uncertainty removes the exceptional curvature set

The near-central loss in (14) can be removed entirely for the cell sequence by using the frequency of one orientation as well as the position of its neighbor. This yields a uniform inequality on a **pair** of measured links without imposing any lower curvature threshold. The proof uses the reciprocal dependence of two bypasses around a common plaquette.

### A character estimate uniform in frequency

In an irreducible SU(3) representation $\rho=(p,q)$ write $j=p+q\ge1$. There is a numerical $c>0$ such that, with $q(W)$ as in §5,

$$
           1-\frac{|\chi_\rho(W)|}{\dim\rho}
                   \ \ge\ c\min(1,j^2 q(W)).                   \tag{26}
$$

To distinguish the defect from a highest weight we always include its argument. Use the same maximal eigenangle pair as in (12). In the restriction to their SU(2), every highest weight m satisfies $m\le j$, since $\rho$ occurs in a tensor of p fundamental and q dual copies, each restricting to the doublet plus a singlet. In Frobenius units the SU(2) Casimir on highest weight m is $m(m+2)/2$. Its dimension-weighted mean over the restriction is exactly $3/8$ of the SU(3) Casimir. Indeed the trace of the product of two derived generators is an invariant bilinear form, so the three orthonormal directions account for three of the eight identical contributions. The full Casimir in §10 is at least $j^2/2$. Since $m(m+2)/2\le3j^2/2$, a fixed fraction of the dimension must have $m\ge c_0 j$, for a sufficiently small fixed $c_0>0$. For example $m<j/16$ contributes at most $(1/512+1/16)j^2$ per dimension.

For $m\ge1$ set $n=m+1$. The normalized trace in that SU(2) factor is a mean of n phases spaced by $2t$. If $n|\sin t|\ge2$ its magnitude is at most $1/2$ by the geometric series. Otherwise replace t by its distance to $\pi\mathbb Z$. This preserves the magnitude and gives $0\le nt\le\pi$. For the mean z of these phases,

$$
            1-|z|^2=\frac4{n^2}\sum_{l=1}^{n-1}
                                       (n-l)\sin^2(lt).
$$

For $1\le l\le\lfloor n/2\rfloor$ use $\sin(lt)\ge 2lt/\pi$. This gives $1-|z|\ge c_1 n^2\sin^2 t$ in the second case. The commuting unitary on the multiplicity space costs at most its dimension in trace. Summing over the positive fraction with $m\ge c_0j$ and using the maximal eigenvalue separation in §5 proves (26).

### The pair estimate

Let x and y be the values of two links e and f in a common elementary square. Hold all the other links fixed. For e take the bypass through f around that square and a bypass in a different coordinate plane avoiding f. For f take the bypass through e and a second one avoiding e. Let $D_x(H)$ be the sum of the two squared errors on deleting the orientation of x given y, under **product Haar**, with each corresponding class retained. Define $D_y(H)$ by reversing the roles. Then, uniformly in the fixed other letters,

$$
        \operatorname{Var}_{x,y} H \le C\big(D_x(H)+D_y(H)\big). \tag{27}
$$

Indeed the two-bypass comparison matrix for x has $W_x=A y^{\pm1}B$ for fixed A and B. In particular its small-defect volume is bounded as in (14) with Haar in y. The corresponding $W_y$ has the same property in x. Denote by $P_j^x$ the full matrix coefficient projection in x for all representations of total weight j, and similarly in y. By the rank-one calculation and (26),

$$
 D_x(H)\ge c\sum_{j\ge1}\int
            \min(1,j^2 q(W_x))\,\|P_j^x H(\cdot,y)\|_{L^2_x}^2\,dy .
                                                               \tag{28}
$$

The representation projections are independent of y although the one-dimensional class lines inside them depend on y.

Take $m=2^k$, $k\ge0$, $H_m=\sum_{m\le j<2m}P_j^x H$ and let $Q_m^y$ project onto the y frequencies $0\le j<2m$. Its kernel has constant diagonal equal to its dimension, at most $C m^8$, since there are $j+1$ representations of weight j with dimension at most $C(1+j)^3$. On the set $B_m=\{q(W_x)<\delta^2/m^2\}$ the Hilbert–Schmidt norm squared of the y-operator $Q_m^y 1_{B_m}$ is at most $C m^8 |B_m|\le C'\delta^8$, for $0<\delta<1$. Its operator bound extends to functions with values in $L^2_x$. Therefore

$$
  \sum_m \|Q_m^y H_m\|_2^2
       \le 2C'\delta^8\sum_m\|H_m\|_2^2+
                        \frac{2}{c\delta^2}D_x(H).              \tag{29}
$$

On the complement of $B_m$ we used (28). The left side contains every joint frequency with $j_x\ge j_y,\ j_x>0$. The reverse comparison contains all remaining nonconstant joint frequencies. Add both inequalities and choose a numerical $\delta$ so $4C'\delta^8<1/2$. This proves (27). No independence of the *observed* curvatures, and no small-field choice of gauge, is needed.

### A sweep with a free partner at every step

Order the cells of each rectangular measured band lexicographically by lower vertex. The new links of a cell always include the four edges incident to its upper corner. More generally a positive j-directed edge of this cell is new precisely when no transverse coordinate is on a lower face with a predecessor cell in that coordinate. To see this, a cell containing the edge must have that same j interval, and for each transverse endpoint it may use either of the two neighboring intervals if present. The earliest cell uses the preceding interval wherever possible.

For any new e take its endpoint at the upper j coordinate and choose an edge f of this cell there in a different coordinate direction. The same criterion makes f new, even in the bottom boundary cells. These two edges lie together in a square and have the alternate bypasses required by (27). For Haar on the new letters, bound the variance by the sum of individual conditional variances. Each such term is no larger than the variance after freeing also the chosen partner. Use (27) on that pair and sum. There are at most 32 new links, so with an absolute constant

$$
           \operatorname{Var}_{\rm Haar,block} H
                \le C\sum_{e\ {\rm new}}\sum_{i=1}^3
                   \inf_{G}\|H-G(Y_{\ne e},[Y_eR_i^{-1}])\|_2^2 .
$$

Here the infima retain every other new letter and the earlier outcomes. The block posterior comparison of §7 is used **once**, after this Haar proof. Uniformly at fixed earlier observations its minimum-to-maximum density ratio is at least $e^{-64 b_*}$. Consequently, as quadratic forms at every wall and with the original signal,

$$
   \sum_r\sum_{e\ {\rm new}}\sum_{i=1}^3 C_{L_{ei}^{(r)}}
               \ \ge\ c e^{-64 b_*}\, C,\qquad
   E_\pi\det\bar C_{\rm seq}\ \ge\
                     c' e^{-128 b_*}\Delta/J^2 .               \tag{30}
$$

The superscript r uses the complete prefix through the current cell. Equation (30) improves (17) and avoids the curvature cutoff even on exceptional wall backgrounds. It is an estimate on spectra of full noncommuting loop products with the other outcomes retained. Replacing them by a count of the powers of small plaquettes would not yield (27).

## 12. One coupled reveal of all the orientation losses

The following procedure uses the subgroup comparison's proposal to keep common random numbers for the first part of each conditional draw and redraw the second. It realizes the *sum* of the block losses in (30), with no division by the total number of detector links. This is a different observation convention from (11), where actual later values can be held fixed.

At each cell r, given $O^*$ and the true prefix, select a new e and one of its three bypasses with equal probabilities. Draw all other new links and $[Y_eR_i^{-1}]$ by their true conditional law, then draw the missing orientation according to its conditional law. The first draw and the choice use an independent seed $B_r$, the second an independent seed $A_r$. Such maps exist at finite cutoff by disintegration on standard Borel spaces. The maps preserve the original joint law even at lower-dimensional conjugacy orbits, up to usual null-set choices. After all measurements are drawn, draw the private raw interior from its actual conditional law given $O^*,Y$. Each complete arm has exactly the original Wilson marginal with its prescribed stochastic measurements. The independent random numbers here sample the *conditional* list. They are separate from the seeds of the original forward kernel in $O^*$.

Let $\mathcal B$ give $O^*$ and all the $B_r$, and define $D_{\rm seed}=I-\Pi_{\mathcal B}$ in this probability space. For a raw unit row w, write $H_r=P_r w$ using only the actual prefix and $O^*$. Given all seeds through step r, the mean of w is precisely $H_r$, since the continuation couples to the past only through its actual outputs and $O^*$. Put

$$
  d_r=H_r-E[H_r\mid \text{seeds through }r-1,\ O^*, B_r].
$$

The conditional expectation on the right is the class-retaining projection for the chosen letter and bypass. Each $d_r$ is orthogonal to $\mathcal B$ by independence of later first-draw seeds. They are mutually orthogonal and $\langle w,d_r\rangle_Z=\|d_r\|_Z^2$. The raw posterior residual $w-P_{\rm last}w$ is orthogonal to every seed as well. Hence, denoting by $n_r\le32$ the count of new links in the cell, the conditional Gram obeys

$$
 \begin{split}
 C_{D_{\rm seed}}
    &\ge C_{I-P_{\rm last}}+
            \sum_r\frac1{3 n_r}
                     \sum_{e\ {\rm new}}\sum_i C_{L_{ei}^{(r)}}\\
    &\ge c_0 e^{-64 b_*}\, C_{I-\Pi_{O^*}},\\
              E_\pi\det C_{D_{\rm seed}}
    &\ge c_0^2 e^{-128 b_*}\Delta .                            \tag{31}
 \end{split}
$$

Use the block inequality before summing in the second line, and $C_{I-\Pi_{O^*}}=C_{I-P_{\rm last}}+C$. In fact even the middle sum of the first line alone has determinant expectation at least $c_0^2 e^{-128 b_*}\Delta$ by (10), (30).

Draw a second realization given the same raw exterior, $O^*$ and all $B_r$, resampling the angular seeds and then drawing the raw interior again. The two conditional samples are independent by construction. Thus the left side in the last line of (31) is bounded above by the genuine normalized one-arm variance loss under this procedure by (3). The retained random numbers do **not** make every later plaquette spectrum equal on the two histories. Those later spectra are obtained from the same random numbers at their respective actual prefixes. If the experiment must hold all other measured values and one plaquette spectrum fixed pointwise, use (11)–(16). For a single orientation at its prefix use (30). None of these comparisons divides a singular value of the Ward pair out of an unconditional estimate.

## 13. A bounded-noise experiment with no price in the detector size or coupling

If repeated observations of a fixed group-valued predictor are allowed, there is a further distinction between a modification of the *measurement* and a modification of the Wilson probability. The following finite additional experiment bounds the angular fraction in terms of $\Delta$ alone. It uses no different gauge action or returning coupling. It does use more detector outcomes and the common-seed convention of §12. It is not a bound for one bare plaquette held in an arbitrary exterior.

### A weak readout and reconstruction of the strong channel

Keep exactly the true predictors $Q_e$ at the previously chosen stop, before the independent last noises. Given the raw field and the preceding seeds, attach n independent copies of a weak group readout at every selected edge using the probability

$$
         k(z\mid Q_e)\,dz=\left(1+\tfrac16
               \operatorname{Re}\operatorname{tr}(zQ_e^{-1})\right)dz .
                                                                  \tag{32}
$$

Use independent randomness on different edges. This is a normalized probability between $1/2$ and $3/2$ times Haar. It is covariant at both endpoints. It can also be implemented by separate draws from the true last-noise kernel around the same $Q_e$, followed by an independent weakening. In fact if $Y=Q_e N$ with the actual last noise, then $E[N]=r_*I$ with $r_*\to1$ on the high-stop tail by symmetry and concentration at the strict minimum of the chord. The second kernel $1+(6r_*)^{-1}\operatorname{Re}\operatorname{tr}(zY^{-1})$ is nonnegative for $r_*\ge1/2$ and gives (32) after integration. These additional noises are always unobserved before taking the readout.

Haar matrix coefficient orthogonality in the fundamental representation gives $E[z\mid Q_e]=Q_e/36$. The unbarred quadratic integral vanishes since the tensor square of the fundamental has no singlet. Multiply the empirical mean by 36 and project to a nearest SU(3) matrix in Frobenius norm to obtain $\widehat Q_e$. A measurable choice suffices. For $r_e=\|\widehat Q_e-Q_e\|_{\rm HS}$ the projection costs at most twice the error of the original estimate. The real and imaginary entries are bounded independent random variables after conditioning on the predictor. Consequently

$$
             \Pr(r_e>u\mid Q)\le C e^{-c n u^2}                 \tag{33}
$$

with absolute constants. This follows by the exponential moment bound for bounded centered variables and a finite union over the entries.

Given these weak outputs, draw a simulated strong Y from the original translated last-noise laws at $\widehat Q$. The pointwise log density difference from the product at the true Q is bounded by $C b_*\sum_e r_e$. For any $0<\delta<1/2$, if

$$
                n\ge C (1+b_*)^2 J^2/\delta^2,
$$

the density $\widetilde p(y\mid Q)$ after integrating the weak outputs satisfies

$$
             \left|\widetilde p(y\mid Q)/p(y\mid Q)-1\right|
                                  \le\delta                    \tag{34}
$$

for every Q and y. To verify the bound, use convexity to dominate $e^{C b_*\sum r_e}-1$ by the mean of $e^{C b_*J r_e}-1$. Its expectation is $O(b_*J/\sqrt n)$ by integration of (33) when $b_*J/\sqrt n$ is small. This avoids multiplying a total variation estimate by an inverse density in dimension J.

At every Z and any unit raw row w use $H=E[w\mid O^*,Y]$ from the **original** strong channel. The variational test $2wH-H^2$ has first norm at most three. Equation (34) applies at fixed raw data and seeds. The original prediction norm squared is therefore attained within $3\delta$ in the simulated channel, without an essential supremum for w. The latter is a postprocessing of the weak array. Subtract the common exterior squared prediction. The gain matrix $C_{\rm weak}$ of the full weak list above $O^*$ satisfies

$$
          C_{\rm weak}\ge C-3\delta I,\qquad
          E_\pi\det C_{\rm weak}\ge\Delta-6\delta .              \tag{35}
$$

Choose $\delta=\Delta/12$. All simulations in this paragraph serve only to compare norms. The final angular experiment uses the real weak readouts of (32), without the simulated Y.

### The two-angle cost and a regression on the actual transport

Sweep the n copies successively, with the cell order of §11 inside each copy. Use the same $Q_e$ at all repetitions of a particular link. At each block, even with results of all earlier repetitions known, the conditional density is a posterior mixture of products of (32). Its minimum-to-maximum bound is at least $3^{-32}$. Denote by $B_r$ the mean loss matrix of the single orientation choices in the r-th block of this longer sweep, with the previous outcomes supplied. The independent-seed argument (31) now gives

$$
   \sum_r B_r\ge c_1 C_{\rm weak},\qquad
        E_\pi\det\left(\sum_r B_r\right)\ge c_1^2\Delta/2 ,
             \qquad c_1>0\ \text{numerical}.                    \tag{36}
$$

The block subspaces are orthogonal, so the sum represents variance in the measurements themselves. In particular it excludes the interpretation that the seed refill moved only an unmeasured part of the raw posterior. The sum is dominated by the one-arm loss of §12 for the simultaneous orientation experiment. This statement has no $e^{-C b_*}$ or inverse list-size factor. It should not be read as a lower bound of this size for a **single** random orientation when other measured values are fixed.

There is also a bounded regression for each of the summands in (36). At a step of this sweep let z be the weak letter, $g=z R_i^{-1}$ its measured plaquette using the current copy, and define

$$
    \widetilde T_{ei}=\frac{(I-\operatorname{Ad}_{g^{-1}})\,k(zQ_e^{-1})}
                    {1+\tfrac16\operatorname{Re}\operatorname{tr}
                                              (zQ_e^{-1})}.    \tag{37}
$$

In this formula $k(\cdot)$ means the traceless skew projection of (21). The conditional conjugation derivative of the row mean is minus one sixth of the covariance with this vector by (32). Its squared norm as a vector is bounded by 48. Apply the same orbit inequality with density ratio $1/3$. The squared norm of the conditional linear regression on the eight centered components is at least

$$
                   \frac{36(8/3)}{3\cdot48}=\frac23
$$

times the orientation-only squared loss at that step, as a form on the two rows. In particular the determinant of the **sum of the regression Gram matrices** has $\pi$-mean at least $(2/3)^2 c_1^2\Delta/2$, with the same averaging over choices in each block. The regressions need not be orthogonal between steps. This last assertion is about their summed response, not an independent decomposition of the raw variance.

For the choices of §9 one may take $n=\exp(O(L_N))$, since $b_*=O(L_N)$, $\log J=O(L_N)$ and $\log(1/\Delta)=O(L_N)$. Increasing the number of weak detectors changes neither the true $\pi$ law nor the fixed physical box. The remaining small factor in (36) compares the source witness with the measured skew norm. Control of that factor at bounded physical refill depth is still needed for a positive late-time rate.

## 14. Direct angular tests on the original raw spatial pair

There is a separate application of (27) which needs **no auxiliary measurement mesh**. The cost then involves the bare coupling $b=\beta/3$. Take the actual private box Q of §2 containing the two measured time sections in its temporal range. With O fixed it suffices to reveal the private spatial links on those sections inside Q. Their tangential boundary links are already known. The signal in (1) is a function of precisely these readings and the known data in the two arms. There is no need to observe a single additional temporal link in this experiment.

Reveal one section at a time. In the rectangular spatial region order its interior vertices lexicographically in the three coordinates. At v add all bonds from v to its already visited neighbors **or to any boundary vertex**, with the orientation of a bond always reversible. These are precisely the new bonds at this star. In particular every negative coordinate direction is available, and a positive one can occur when the indicated neighbor is at the upper face. There are between three and six new bonds, and each unobserved bond is eventually included. For two distinct nonopposite new spokes choose the square completing them. Its other two links are already known. For two negative spokes their opposite corner is earlier or on the boundary. For a spoke to an upper face the corresponding parallel link is either already exposed from the earlier vertex or tangential to a boundary face. The same holds for two different upper faces.

For any new e take a partner f in one transverse direction and use the square just described for the reciprocal pair in (27). Both e and f have an alternative square using a negative spoke in the third direction. Thus each one-letter error in (27) retains the class of an actual elementary spatial Wilson plaquette. Multiple uses of a spoke cost only an absolute factor. Apply the Haar variance bound first to the whole star of at most six letters, by freeing one letter at a time and then its partner as in §11.

At fixed unobserved remainder, the ratio of the maximum to minimum of the unnormalized density as this star varies is at most $\exp(108b)$. Every affected plaquette passes through v, hence there are at most $4\binom42=24$ of them including temporal ones. The cost range per plaquette is $9b/2$ since the minimum of $\operatorname{Re}\operatorname{tr}$ is $-3/2$, from minimizing $2\cos((s+t)/2)\cos((s-t)/2)+\cos(s+t)$ over the two eigenangles $s,t$. The same ratio bound holds after integrating all as yet unobserved links, by positivity. Therefore the conditional angular losses of each star with the **actual** prior control its variance with coefficient $c e^{-108b}$, uniformly in the earlier outcomes and the prescribed exterior.

Let $B_v^{\rm raw}$ be the mean Gram matrix of a randomly chosen one-letter orientation loss in this star, with every earlier star value and all the other new spokes retained, using the indicated two or more transverse alternatives. These comparisons are on the original links. As before the block increments are orthogonal, and

$$
  \sum_v B_v^{\rm raw}\ \ge\ c_2 e^{-108 b}\, C_{I-P_O},\qquad
  E_\pi\det\!\left(\sum_v B_v^{\rm raw}\right)
                 \ \ge\ c_2^2 e^{-216 b}\Delta .                \tag{38}
$$

The seed convention of §12 realizes a simultaneous refill preserving the raw exterior exactly and these retained drawing seeds. With a deterministic prefix, a single loss is the difference of the two conditional variances for the same unaltered prefix and the same retained plaquette class. This version applies at each sufficiently fine cutoff on the selected tails. It includes a real non-Abelian spatial plaquette statistic and no factor for the number of stars, but $e^{-216 b}$ tends to zero with the bare mesh. The stronger fixed-resolution estimate (36) uses the explicitly enlarged observation experiment. The two strengths cannot be combined as if (38) had a cutoff-independent density ratio.

## 15. Splitting the physical plaquettes with actual temporal paths

There is a raw comparison with a uniform lower bound if the observed class labels may be chosen on **products** of short spatial plaquettes and additional thin temporal loops. This builds on [subgroup refills's proposal](subgroup-refills.md) of splitting a transporter into serial factors and keeping subgroup data. Here the factors instead have prescribed conjugacy classes. In this application the extra factors can all be obtained from **actual unobserved temporal links inside Q**, with no added field in the measure. The construction is deliberately a masking experiment. It does not improve the raw single-plaquette constant of (38).

### Spatial coordinates at the two times

In the two spatial rectangles of §14 expose first a forest $\mathcal T$, with one spoke from each interior vertex v to $v-\hat 1$. Paths lead to the lower boundary face. Interior site gauges act transitively and freely on these forest links, fixing every exterior link and Z. Hence at fixed $Z,O$ the forest is product Haar and independent of gauge-invariant rows. In particular supplying $\mathcal T$ does not change $P_O u_i$. These assertions use invariance under the internal gauge changes of the original conditional predictions, a consequence of the invariant insertions and averaging with the true Wilson law. No invariance of an individual open transporter is claimed.

For every new nonforest spoke e at v in the ordering of §14, use an elementary spatial plaquette $P_e$ based at v. For a spoke transverse to the forest, use the negative first spoke as the return partner. For a positive first spoke to the upper boundary, use the already recovered negative second spoke. Its other two sides are known as in §14. Thus $\mathcal T,O$ and the **matrices** $P_e$ determine all the spatial links at the two cuts by induction. Write m for the number of these plaquettes on a half, so $m\le C_Q(1+a^{-1})^3$ in this section with a the fine spacing. There are at most five labels per interior vertex per cut. Winding transporters are unnecessary. Matrices can equivalently be compared in the forest frames transported to the known boundary. The class observations below require no choice of frame.

### A uniform class channel

For a fixed $P\in SU(3)$, first suppose $H_1,\ldots,H_{l-1}$ are independent Haar matrices and set $H_0=1,H_l=P$. Observe the l conjugacy classes

$$
           c_i=[H_{i-1}^{-1}H_i],\qquad 1\le i\le l .           \tag{39}
$$

If all factors themselves are supplied their ordered product is exactly P. Write $\nu$ for the Haar class distribution. If P is temporarily Haar and independent, the factors are independent Haar by triangular multiplication. Given their classes, the product has central convolution density $k_c(P)$ whose Fourier coefficient on an irreducible $\rho$ is the scalar $\prod_i\chi_\rho(c_i)/\dim(\rho)^l$, up to the transform conjugation convention. For $l\ge6$,

$$
 \int \|k_c-1\|_\infty\,d\nu^{\otimes l}(c)
 \le \sum_{\rho\ne1}\dim(\rho)^{2-l}\le C\,3^{-(l-6)}.            \tag{40}
$$

Use the trace bound on each matrix character in the inversion and $E_{\rm Haar}|\chi_\rho|\le1$ by orthogonality on the other l factors. For the last bound, $\dim(p,q)\ge(p+1)(q+1)$ and the smallest nontrivial dimension is three. This also proves absolute uniform convergence for almost every class list. The likelihood of the class list at a prescribed P is $k_c(P)$ relative to $\nu^{\otimes l}$. The identity extends from almost every P to every P by testing continuous functions of the classes, using (40) for dominated convergence and the continuity of the direct sampling in (39). Thus the subprobability

$$
               \inf_{P} k_c(P)\ d\nu^{\otimes l}(c)
$$

is a common lower part of mass at least $1-C\,3^{-(l-6)}$, independent of the hidden P.

This group effect contrasts with retaining all the factors on an Abelian group, where the conjugacy classes determine the product exactly. It is the noncommuting orientation of successive closed words in (39) that makes their product unavailable once only the spectra are supplied.

### An implementation with thin temporal rectangles

For each e allocate $l-1$ different temporal segments on the column at its base vertex v. On the even spatial sublattice take the segments in the positive temporal direction from the cut and on the odd sublattice in the negative direction. For a given vertex the consecutive segments have disjoint letters. Take their common length to be $L=d_0 k$ in fine steps, $d_0=\lceil 16\pi^2 b\rceil$ with $b=\beta/3$, and use $k,l$ below. One may increase $d_0$ to at least one. The two cuts of a pair have disjoint reserved time collars since $h\ge N/4$. For all sufficiently fine meshes these columns lie inside Q. No plaquette contains two selected letters, by the parity choice, including the first time step in either direction.

For each selected segment form a loop using that segment, the two transverse steps to a fixed neighboring column, and the oppositely oriented return segment there. Use $v-\hat 1$ for the neighbor. Transport the loop to the basepoint of $P_e$ using this neighboring column and the transverse step at the original time. This uses only unselected letters outside the active segment. The neighbor is either on the boundary or is on the other parity, using its selected time segments on the opposite side of the cut. The shared connecting paths and fixed return paths may be used arbitrarily often.

Given the spatial data, unselected temporal links, all Z and the other half, the selected temporal letters are conditionally independent Wilson draws. A product of $d_0$ consecutive letters has a Haar component of weight at least $e^{-1/2}$ in **every** such conditioning. Indeed the prefix interpolation of [overlapping paths §2](overlapping-paths.md#2-a-nontrivial-example-with-no-private-bond) distributes a product displacement equally among the letters by a measure-preserving change of prefix frames. The log-density second derivative of the marginal product is at least $-6b/d_0$ per unit squared speed, by the staple Hessian bound and the nonnegative score variance. Use the group diameter squared bound $8\pi^2/3$ from a maximum. Equivalently a larger numerical $d_0/b$ may be used with any fixed diameter bound. Consecutive independent segments retain a Haar product as soon as one component refreshes. Thus for each loop matrix $H_i$ the conditional law dominates Haar with weight $1-(1-e^{-1/2})^k$. The deterministic outside multipliers do not affect that inequality.

Use these actual loops for (39) separately at each $P_e$. All the factors are closed Wilson words based together. They have spatial diameter of a bounded number of fine steps and temporal extent at most $C l d_0 k$ steps. Conditional on the entire indicated raw data before the selected temporal links are drawn, the joint list of their classes dominates a common subprobability of mass at least

$$
             \omega=
        [1-(1-e^{-1/2})^k]^{m(l-1)}
                  [1-C\,3^{-(l-6)}]^m .                       \tag{41}
$$

Choose l and k sufficiently large that the bracketed terms are positive and the two losses together total at most $\delta$, for any fixed $0<\delta<1$. For example take $C m 3^{-(l-6)}\le\delta/2$ and $m(l-1)(1-e^{-1/2})^k\le\delta/2$. Both l and k need only grow logarithmically in $(2+m)/\delta$. For fixed $\delta$, the physical read thickness tends to zero like $O_Q(a b(1+\log(1/a))^2)$. The uniform bound (41) allows any weighting by the actual spatial readings and walls. In particular K does not depend on the selected temporal links.

Let $\mathcal R$ now retain O, Z, $\mathcal T$ and all the classes (39), but **not** the unselected raw interior of Q. The extra freezing of the unselected letters above was used only to establish the common probability component. Applying a squared-error infimum for a raw row w at each Z and then discarding the residual measure in (41) gives

$$
 \|(I-\Pi_{\mathcal R}) w\|_Z^2
       \ge\omega \|(I-\Pi_{Z,O,\mathcal T})w\|_Z^2
       =\omega\|(I-P_O)w\|_Z^2 .
$$

Indeed on the common part the class data can be integrated using their fixed law, independently of all spatial signal data, after conditioning on the forest and O. It follows that

$$
  \boxed{\quad E_\pi\det C_{I-\Pi_{\mathcal R}}
                     \ge (1-\delta)^2\Delta .\quad}              \tag{42}
$$

The normalized one-arm conditional refill with these actual class labels fixed has half mean-square change at least $(1-\delta)\Delta$ by (3), (6). The conditional draw here means the regular conditional probability of the original physical field given the retained raw data. Singular observations are handled by ordinary disintegration. With matrices instead of classes, the hidden spatial array can be reconstructed and the corresponding variance is zero. This demonstrates the importance of relative orientations **in this particular observation protocol**. The strong bound uses additional temporal loop segments specifically selected to hide the original short products. It does not assert a similar estimate for bare elementary plaquette classes alone.

## 16. One calibrated elementary temporal plaquette per factor

There is a shorter version when the labels may use smooth functions of the local staples as well as holonomies. Use exactly the parity and time allocation of §15 with **one** temporal link per desired $H_i$. Take the elementary temporal plaquette of that link with the same neighboring column. Express its loop G at the initial point of the selected oriented temporal link. Given all unselected links, its density p on SU(3) relative to probability Haar is positive and smooth. Concretely it is the normalized exponential of the sum of its Wilson staples, after a known left or right multiplication and inversion if needed. No other selected link occurs in those staples. Under changes of the local frame p transforms by the corresponding conjugation of G.

Here is an explicit conditional probability transform. Use the bi-invariant metric, write $\Delta_G=\operatorname{div}\nabla$, and solve

$$
           \Delta_G u=p-1,\qquad \int u\,dG=0 .
$$

This solution exists and is unique by inversion of the nonconstant scalar Laplace eigenvalues on the compact group. The smooth positive inputs and compactness give smooth solutions and measurable dependence on the conditioning staples, also directly by the group Fourier expansion. For $0\le t\le1$ set

$$
        p_t=(1-t)p+t,\qquad V_t=\nabla u/p_t .
$$

The time-one flow of $V_t$ sends $p\,dG$ to Haar. Indeed $\partial_t p_t+\operatorname{div}(p_tV_t)=0$, and the smooth flow on the compact group transports its initial density by this equation. Its covariance under conjugation follows from uniqueness of the mean-zero solution and the invariant metric. This t is an interpolation parameter for a deterministic function of one measured link, with no change made to physical time.

Take the calibrated loop value at the selected point and transport it back to the base vertex of the corresponding $P_e$ as in §15. Given every unselected link, the resulting $H_i$'s are exactly independent Haar. They use the actual measured plaquette, its neighboring staples, the indicated transport to the common base and the known coupling. There is no independent auxiliary random number in the definition of these labels. With (39), the first factor in (41) can now be replaced by one. The second factor and the physical loss (42) are unchanged, with read thickness $O_Q(a(1+\log(1/a)))$ for fixed $\delta$. For any finite cutoff all formulas are identities on the original field. There is no limit of the calibrating diffeomorphism being taken.

These are calibrated cage readings. The output factors in (39) are now products of **transformed** plaquette matrices. The version of §15 is available if only literal path products are allowed. The extra entropy in the orientations comes from physical temporal fluctuations independent of the chosen spatial row before observing the labels. This verifies a genuine loss at fixed raw exterior with an explicit design of what is observed. In particular it does not prove that the curvature term of a one-step dynamical Hessian is positive in the Ward direction.

## 17. On the same weighted walls

The pointwise minimum argument of the ym-gap Codex analysis in [conditional pair §§9–10](conditional-pair-angular.md#9-a-nonzero-fractional-loss-for-a-full-one-arm-box-refill) strengthens the estimate for the actual measured list, not just for the full-box complement. Write $p_F(Z)=\|F\|_Z^2$, $P_F=E_Zp_F\le16M^4$ for the unprojected source wedge of (1). Keep $P_*$ for the lower bound in (2), distinct from $P_F$. For a required fixed $0<\xi<1$, tighten the fourth-norm tolerances in (4), (9) so that

$$
  \|(L\otimes L-\Pi_{\Gamma_{r-w}}\otimes\Pi_{\Gamma_{r-w}})F\|_2
                             \le \xi\sqrt P/4 .                 \tag{43}
$$

The same proof permits this by taking the small positive wall displacement, apertures and accuracy in that order. In the N-clearance version take sufficiently large N for the prescribed $\xi$. The slack in §9 permits any fixed $\xi$ there. The projections act on each actual arm, including the fixed Z. Equation (7) holds also before averaging over Z, since D is already measurable in the indicated data and (1) is a conditional projection.

For $C=C_L$ let $t_Z=\operatorname{tr}C/2$ and let $e_Z$ be $\sqrt p$ times the conditional norm inside (43). Then

$$
    p-e_Z\le\sqrt{p\,p_F\det C},\qquad E_Ze_Z\le \xi P/4 .
$$

Use $\sqrt{\det C}\le t_Z$ and
$\min(p,t_Z\sqrt{p p_F})\le (t_Z p)^{2/3} p_F^{1/3}$. Hölder gives

$$
     E_\pi t_Z\ge (1-\xi/4)^{3/2}\sqrt{P/P_F}.
$$

On the event $\lambda_{\min}(C)\le t$, integrate the first inequality and use $\det C\le t$. For the $\pi$-probability x of this event,
$x\le \xi/4+\sqrt{x t P_F/P}$, so

$$
     \pi\{\lambda_{\min}(C)\le t\}\le\xi/2+t P_F/P .              \tag{44}
$$

In particular on at least $1-\xi$ of the actual weighted walls both measured row directions respond by at least $t=\xi P/(2P_F)$. One may replace t by the smaller deterministic $\xi P_*/(32M^4)$. The comparison of (30) is a matrix inequality **on each such wall**. For (35) take $3\delta\le t/2$ as well as the earlier restriction. Then the sum of the actual angular detail matrices in (36) has smaller eigenvalue at least $c_1t/2$ on this same set. All these estimates precede any choice of a more responsive basis.

For a fixed $\xi$, the one-arm squared loss in the coupled weak-angle experiment therefore has a lower bound of order $\sqrt{P/P_F}$, by the first inequality and (35) with sufficiently small $\delta$. This gives an inverse polynomial in N times $e^{-4\lambda_N N}$ at the natural input sizes (2). The bound on a single common two-plane on most weighted walls costs the square of this scale. Neither estimate uses finite rank of an unrestricted exterior prediction.

## 18. Fewer class factors in the raw implementation

A second-moment argument suggested by the subgroup comparison shortens the serial construction. For this class channel, character orthogonality in all l variables gives

$$
  \int |k_c(P)-1|^2\,d\nu^{\otimes l}(c)
      =\sum_{\rho\ne1}\dim(\rho)^{2-2l}|\chi_\rho(P)|^2
      \le \tau_l:=\sum_{\rho\ne1}\dim(\rho)^{4-2l}
      \le C\,9^{-(l-4)},\qquad l\ge4 .                         \tag{45}
$$

Even at these shorter lengths the series defines the class likelihood for every P. Its sum converges uniformly in P in the second norm over the classes. To verify the identification first use Fourier inversion in the weak sense against finite character polynomials of the product, with Haar P. Then use continuity against bounded continuous class tests, as in §15. This argument does not require the stronger absolute convergence of (40).

For two possible products $P,P'$, the square-root affinity of their class laws is at least $1-2\tau_l$, by the triangle inequality through the constant function one and $|\sqrt z-1|\le |z-1|$ for $z\ge0$. For m products the reference affinity is at least $(1-2\tau_l)^m$, taking $2\tau_l<1$. With the raw temporal loops let $\omega_H=[1-(1-e^{-1/2})^k]^{m(l-1)}$. The actual class channel dominates the reference channel times $\omega_H$ even after all unselected fields have been supplied. Hence its affinity is at least $\omega_H(1-2\tau_l)^m$. For the calibrated version $\omega_H=1$.

At the fixed exterior and forest let q be the conditional law of the unselected raw data, x its variable and $p_x(c)$ the likelihood of the whole class list. Write $\bar p(c)=\int p_x(c)dq(x)$. The density of two independent posterior draws given the common classes, averaged over those classes, relative to $q\otimes q$, is

$$
  \int \frac{p_x(c)p_{x'}(c)}{\bar p(c)}d\nu^{\otimes ml}(c)
        \ge\left(\int\sqrt{p_x(c)p_{x'}(c)}
                         \,d\nu^{\otimes ml}(c)\right)^2 .
$$

This follows by Cauchy with $\sqrt{\bar p}$, omitting zero sets of the mixture. The rows use only those unselected data. The conditional variance identity for a pair of draws therefore permits

$$
                      \omega=\omega_H^2(1-2\tau_l)^{2m}          \tag{46}
$$

in place of (41). In particular $l=4+\lceil\log_9(C'm/\delta)\rceil$ suffices for the class step at fixed accuracy with a sufficiently large numerical $C'$. The sharper affinity cost affects only the count of hidden orientations, leaving the support and physical limitations of §§15–16 unchanged.

## 19. One bounded test of the determinant, without whitening in the readout

For clarity one can extract a single scalar correlation from the prefix experiment. This uses the genuine measured links of §§7 and 10. Only the specified pre-noise angular vector in each arm is added to the retained data. The coefficient below is selected from the retained data alone.

Use independent uniform link and bypass choices on the two arms as in (30), with their respective actual prefixes $\mathcal F,\mathcal F'$, and include both choices in the conditioning. Let $T,T'$ denote (21) in these two arms and set $T^\circ=T-E[T\mid\mathcal F]$, with the corresponding definition for $T'$. Put

$$
           M=E[K\,T^\circ\otimes T'{}^\circ\mid
                            \mathcal F,\mathcal F',\text{choices}] .
$$

In this section M is a real color matrix. Write $M_{\rm src}$ for the numerical eighth-norm bound called M in (2). For each Z let C be the Gram matrix on the two-dimensional normalized row span of the map

$$
            w\longmapsto \operatorname{Cov}(w,T\mid\mathcal F),
$$

with expectation also over the uniform link and bypass choice. This is the matrix of the actual covariances, **before** any inverse of the covariance matrix of the color measurement. By conditional independence and contraction of the two skew terms,

$$
   E\|M\|_{\rm HS}^2=E_\pi\det C
          \ \ge\ c\, b_*^{-4}e^{-132 b_*}\Delta/J^2=:V_* .     \tag{47}
$$

Indeed at the fixed wall the normalized skew vector has coefficients $1/\sqrt2,-1/\sqrt2$ in the two row slots. Replacing the two entries independently by their vector-valued conditional covariances gives their exterior-square norm. The bound is (23) and (30). There is no sum over products of separately optimized wall weights.

Now $|T^\circ|,|T'{}^\circ|\le2\sqrt{12}$, so

$$
 \left(E\|M\|_{\rm HS}^4\right)^{1/4}
       \le 48\|K\|_4\le 192 M_{\rm src}^2/\sqrt P .
$$

Use the coefficient $A=M/\|M\|_{\rm HS}$ when nonzero and zero otherwise. The real scalar test

$$
      B=\tfrac1{48}\langle A,T^\circ\otimes T'{}^\circ\rangle_{\rm HS}
$$

has absolute value at most one. Its correlation satisfies

$$
     E[K B]=\tfrac1{48} E\|M\|_{\rm HS}
        \ \ge\ \frac{P V_*^{3/2}}{48\cdot192^2 M_{\rm src}^4}.    \tag{48}
$$

The lower bound follows by interpolation of the first and fourth norms. Some deterministic pair of link and bypass choices has at least this pairing, using the associated coefficient evaluated at those choices. With the scales in §9 the right side is at least $\exp(-C L_N)$. Equivalently the squared moment in (47) is measured by multiplying the two centered color products times K in two independent posterior histories given the retained observations, then contracting the color indices. This latter version never chooses the normalized matrix A.

All previously retained outcomes and exterior links may enter the coefficient A, including the walls. In particular (48) is a test of the information *added* by two short color readings at that exterior. It would be stronger to delete the coefficient's access to the order-dependent history, or to freeze the complete earlier time pair as well. Neither restriction is implicit here.

## 20. A product of two compact angular tests with no wall as an input

One can remove access of the coefficients in §19 to the whole wall, to the raw exterior and to measurements in the other arm. The price is an additional power of the signal, still within $\exp(-C L_N)$ in §9. Retain the Ward version of the shifted-plane estimate in §2, so the **uncentered** first-arm predictions $P_O f_i$ are small in fourth norm. The small-shift argument for a generic centered test would not give that assertion.

### Prepare two genuine increments with compact support

Keep the measured Y of §4 in the near-pair bands. Write A for just those other outcomes in V of (8) which have not been included in Y. They lie on the compact outer faces with their entire forward stencils in O. Both A and Y consist of the original measured links. Include no raw exterior or seed in the observation now. In a single arm put

$$
       a_i=E[f_i\mid A,Y]-E[f_i\mid A] .                        \tag{49}
$$

The two arms use identical detector conventions after reflection. All pitches, locations and formulas are fixed by the law, with no choice depending on an observed wall. Use independent measurement seeds in the two disjoint neighborhoods.

By (8), $\|E[f_i\mid A,Y]\|_2^2\ge\|G_{i,r}\|_2^2-\varepsilon_m$. All observations in $A,Y$ use only $\Gamma_{r-w}$ and independent seeds. Thus (9) holds again, with $\Pi_{A,Y}$ in place of $\Pi_{O^*,Y}$. The smaller prediction $E[f_i\mid A]$ has fourth norm at most $\|P_O f_i\|_4$ by forward locality and conditional contraction. Tighten this to at most $\epsilon$ as in §9. We conclude

$$
         \|a_i-G_{i,r-w}\|_4\le 2\epsilon,\qquad
                  \|a_i\|_8\le2M ,
$$

using M again for the source moment bound. In the pairing against K the uncentered product of $G_{i,r-w}$ gives the same answer as the centered product, since K kills either one-arm term with arbitrary Z dependence. In fact (1), (7) and skewness give $E[K\,G_{1,r-w}\otimes G_{2,r-w}]=\sqrt P$. By Hölder,

$$
                     |E[K\,a_1\otimes a_2]|\ge\sqrt P/2.        \tag{50}
$$

Here (7) is used with the same full-source quadrature on both sides. A truncation only of the detector is also allowed with the spare error of §9.

Clip $a_2$ at $B_0=C M^3/\sqrt{P_*}$, subtract the conditional mean of the clipped version given its A, and divide by $2 B_0$. Denote the resulting unit bounded private reading by $\beta_2$. The fourth norm of $a_2-2B_0\beta_2$ is at most $2(2M)^2/B_0$ by its eighth norm and (49). Thus for a sufficiently large numerical C,

$$
    |E[K\,a_1\otimes\beta_2]|\ge\sqrt P/(8B_0),\qquad
                       E[\beta_2\mid A]=0.                      \tag{51}
$$

Centering after clipping is essential for the second application below.

### An angular replacement in just one arm

Let w be any real square-integrable target, possibly using the opposite private history, Z and the opposite apparatus. Require independence of the final noises of the tested arm from w conditional on its underlying field, prior seeds and other data determining w. This holds for $K\beta_2$ in the first application below. Let

$$
            \eta_w=\|(\Pi_{A,Y}-\Pi_A)w\|_2^2,\qquad
                   \|w\|_4\le U.
$$

Use the cell sweep of §11 on Y with A supplied from the start. Give **only** the actual outcomes of the prefix and A to the conditional expectations. The posterior still has exactly the product-mixture ratios used in (30), since the hidden predictors use no final bond noise of the tested list. The argument works without supplying their seeds. For each tested link and bypass let $\mathcal F_e$ be that measured prefix, including the present cell. Put $T^\circ=T_{ei}-E[T_{ei}\mid\mathcal F_e]$ as in §10. The scalar versions of (23) and (30), in the full law after integrating even the walls, give for at least one choice

$$
        E\big|E[w T^\circ\mid\mathcal F_e]\big|^2
               \ge c\, b_*^{-2} e^{-66b_*}\eta_w/J
               =:V(\eta_w).                                     \tag{52}
$$

Indeed (22) differentiates only the present final likelihood given all hidden data. Integrating over additional conditioning data before differentiating changes neither that likelihood nor its derivative. The orthogonal increments in (30) sum now to precisely $\eta_w$. Every conditional integral in (52) has a version as a function of its compact prefix alone.

For this chosen test put $m_e=E[w T^\circ\mid\mathcal F_e]$. The scalar

$$
       B=\frac{\langle m_e/|m_e|, T^\circ\rangle}{2\sqrt{12}}
$$

with zero coefficient at zero has magnitude at most one. Since $\|m_e\|_4\le2\sqrt{12}\,U$, interpolation as in (48) gives

$$
                 E[w B]\ \ge\
           \frac{V(\eta_w)^{3/2}}{(2\sqrt{12})^3 U^2}
                      =:\Psi(\eta_w,U).                         \tag{53}
$$

In particular B requires the indicated single pre-noise transporter and the compact list, but no other input used by w. Its angular response is centered with respect to the actual observations of that list. Its formula may depend on the probability law and the target being tested.

### Applying the replacement twice

First take $w=K\beta_2$ and use only the first apparatus in (52). The increment $a_1$ belongs to its difference space above A. By (51) and $\|a_1\|_2\le2M$, $\eta_w\ge\eta_1=P_*/(256 B_0^2 M^2)$. Take $U=4M^2/\sqrt{P_*}$ for both applications. Equation (53) gives a bounded first reading $B_1$ with

$$
                  E[K B_1\beta_2]\ge\Psi(\eta_1,U).
$$

Its deterministic local coefficient now uses only first-arm outcomes. Hence $w'=K B_1$ is independent of the second apparatus's own final noises conditional on the raw fields and its earlier choices. The centered $\beta_2$ is a unit bounded element of the second difference space, so $\eta_{w'}\ge\Psi(\eta_1,U)^2$. Use (53) on just that second apparatus to obtain

$$
        \boxed{\quad E[K B_1 B_2]\ \ge\
                 \Psi\big(\Psi(\eta_1,U)^2,U\big)>0 .\quad}        \tag{54}
$$

In the setting of §9 this is at least $\exp(-C L_N)$, since all the inverse costs in (51)–(53) are bounded by exponentials of fixed multiples of $L_N$. Both indices can be selected before drawing any sample. Neither estimator takes the entire wall or any variable of the opposite arm as an argument.

One may average each $B_i$ over its independent auxiliary draws at fixed raw data. The resulting two deterministic bounded functions have the same product pairing by disjointness of the forward neighborhoods. They can also be averaged over the local gauge actions in their respective private supports. The raw K is invariant under those actions. The resulting raw arrays are compact, with strict positive wall clearance. What is controlled is one angular covariate **per arm** beyond the measured prefix. The prefix still uses the local outer faces as well as a portion of the near-pair bands. It would be stronger to erase that prefix too. The scalar estimate neither assumes nor establishes an unconditional lower bound on the physical time-step loss.

## 21. Separating the short response from sparse raw transport at the same exterior

The extra pre-noise response in (25) can be compared with the earlier sparse-path erasure **with the same retained observations on both sides**. A complication is that the stochastic prefix can read the very same raw links as the paths. The original proof with independent heat increments does not allow simply imposing that prefix as an external observation. We use [the physical grid estimate (1)](grid-selector.md#1-physical-setup-and-inputs) on its actual likelihood and [the exterior comparison (1)](sparse-exterior.md#1-statements) on the remaining junctions. This section additionally assumes their singleton, flag-chain and all-scale pullback inputs.

### Which data are retained

Use $O,Z$ and the full opposite private history as before. For the stopped observations take the **orbit** of the whole revealed list consisting of A and the current measured prefix on Y as in §20. There is one common site gauge per incident measured vertex, with all relative loop orientations still available. This convention does not identify a coarse endpoint frame with an additionally supplied raw frame. It can be implemented by simultaneous independent Haar changes at the vertices of the measured list, transforming the pre-noise predictors in those same frames. Supply the resulting list, leaving the random frame choices and all other auxiliary seeds unobserved. Write a sharp superscript $\#$ for the randomized representatives.

For a gauge-invariant source $f_i$, the prediction from V in (8) is already a function of its orbit. Indeed the joint law is invariant under the induced root gauge actions and all measured root changes lift to fine gauge changes. Thus (8) still holds with $V^\#$. Also

$$
           E[f_i\mid Z,O,A^\#]=P_O f_i ,
$$

since the A outputs use only O and independent randomness. The larger conditioning $Z,O,A^\#,Y^\#$ contains the entire required $V^\#$ and uses data of $\Gamma_{r-w}$ and independent seeds. Thus (9)–(10) hold with $O^*$ replaced by $Z,O,A^\#$. For the angle sweep, the last noisy bonds still have their product densities given all hidden data including the new gauges. This follows by the bi-invariance of Haar and the centrality of the noise about each prescribed predictor. Conditional ratios after averaging the hidden gauges and the earlier stages remain the same bounds. The measured class labels and the adjoint pairings have the same transformation rules. The two arms use disjoint detector neighborhoods with independent seeds at fixed Z.

For the resulting link e and bypass i in §10 put

$$
 \mathcal R=\sigma(Z,O,\text{full other private history},
                    A^\#,Y^\#_{\rm through\ cell}).
$$

The complete measured prefix is retained here, including the noisy e itself. The additional variable $T^\#_{ei}$ in (21) reads the pre-noise letter in the same frame. Equations (3), (24) and (30), with the trace bound on the mean matrix, give a choice from this finite list such that

$$
             \|(\Pi_{\mathcal R,T^\#_{ei}}-\Pi_\mathcal R)K\|_2^2
                         \ \ge\ c_N>0 .                         \tag{55}
$$

For example one may take $c_N=c e^{-66b_*}\Delta/(b_*^2 J)$ with a sufficiently small numerical c. Indeed the average covariance form dominates $c e^{-66 b_*}C/(b_*^2J)$, and $\operatorname{tr}C/2\ge\det C$. The choice may be made deterministically from the law before sampling. The other-arm contraction in (3) uses exactly the unmodified raw second arm. The score derivative in this version integrates over the earlier seeds. No seed of an overlapped measurement has been frozen.

### A grid avoiding the selected letters

Let S denote a raw transport dictionary in the first private arm supported in a fixed compact region with positive physical clearance from the two raw time sections, the two spatial walls and the exterior O. Overlap with the **forward dependencies** of the measured prefix is allowed. Take any fixed power of the logarithmic coupling in the number of deterministic directed families of [overlapping paths §§3–4](overlapping-paths.md#4-what-survives-a-general-directed-switching-network), with uniformly bounded family size and disjoint selected letters as there. Allow in addition a fixed power of microscopic contacts which do not disclose the selected increments. One may include any bounded joint function of this entire dictionary. Direct observations of an unbounded sequence of intermediate traversals in the same word are not among its inputs.

Write E for the raw observations $Z,O$, the full opposite arm, and the two private time sections determining K. Write V for the **retained randomized prefix** in this paragraph. At each fixed N, quadrature and stop, the conditional density $p_v(U_n)$ of V at v given the fine field has a bounded, compact, gauge-invariant one-level representation. To see it, hold $U_{m+1}$ and integrate the shared choices and the random frame rotations of the finite list against the product likelihood at v. This is a bounded function $g_v(U_{m+1})$ with supremum at most $\exp(2b_*|V|)$ in probability Haar coordinates. It is gauge invariant on its input by the output frame averaging, and includes every actual stencil. The function $p_v$ is the pullback of $g_v$ along the original higher chain. The bound can be large but is independent of the fine cutoff and period at the choices already made. No assumption about smoothness in the sampled high-level branches enters this argument.

At a fixed small physical grid spacing d, let G consist of the raw face links of a grid covering the support of these pullbacks with a fixed enlargement. Replacing the complete density by its average $\widetilde p_v=E[p_v\mid G]$ costs in joint variation at most

$$
                \tfrac12\int E|p_v-\widetilde p_v|\,dv
            \le C_{N,m} \exp[-c(\log(1/d))^{1/7}]                \tag{56}
$$

on the ordered upper limits by [the grid estimate](grid-selector.md), using Cauchy and reducing c. Use the actual conditional distribution of the prefix given G for the common measurable kernel. This replacement leaves the entire original fine marginal unchanged. In particular closure of the conditional law in the presence of the original overlapping prefix is not an assumption.

The construction in [overlapping paths §4](overlapping-paths.md#4-what-survives-a-general-directed-switching-network) needs only polynomially many active raw letters in the inverse coupling, including the junctions. For each long product retain only the prescribed polynomial number of separating rounds in §3, and only the bounded number of witness positions in each round. The other letters in that product can be frozen at arbitrary transports during the refresh bound. The threshold may be increased by a fixed power to make the sum of deficiencies vanish for all the indicated lists. For a single long word one may analogously reserve just a sufficiently long polynomial sublist. The positions depend on the deterministic geometry alone.

Set $B=\widehat\beta_n$, $L_b=\exp((\log B)^{70})$ in native units. Translate the d grid so every active letter and every retained junction has distance greater than $2L_b$ from its faces. Indeed the fraction of excluded translations for a polynomial number $B^K$ of positions is at most $C B^K a_n(1+L_b)/d=o(1)$. Grid side lengths may vary between d and $2d$ up to rounding. Equation (56) is uniform for those deterministic placements.

In the resulting comparison law the new V reads only G and independent randomness. Apply the genuine independent-heat minorization to the moving letters conditional on the remaining raw letters and latent fields. The refreshed word products can be replaced by the corresponding independent Haar labels at a vanishing cost for the **whole** joint law. A label shared between words in the reduced network is used repeatedly as prescribed. No observation in E or G sees a selected moving letter. After the replacement, dependence on the original raw fields in S is confined to the polynomially many junctions and contacts. Their distance from $G,E$ is at least $L_b$. By [the unconditional exterior estimate (1)](sparse-exterior.md#1-statements) their whole joint law can be made independent of $G,E$ at vanishing variation cost. The argument does not assert independence between the individual junctions. Integrate the reduced dictionary and the measured-prefix kernel. Undo (56) and then let d decrease. This proves

$$
   \|\mathcal L(S,V,E)-\mathcal L(S)\otimes\mathcal L(V,E)\|_{\rm TV}
                             \longrightarrow0 .                \tag{57}
$$

If a dictionary touches the exterior O, this proof requires its moving and residual letters to have the indicated separation. It cannot cover a raw key to the independently averaged endpoint frames. Equally, a number of measured-prefix links growing in the final mesh limit cannot be inserted into (56) without a new estimate.

### Comparison at precisely that prefix

The target K is a function of E, with a bounded fourth norm on the fixed Ward tails by (2). For bounded K, (57) makes the first norm of the additional prediction on S given $\mathcal R$ vanish by testing against arbitrary bounded functions of $\mathcal R,S$ after subtracting the $\mathcal R$-conditional mean. Its second norm then vanishes by boundedness. Clip K and use contraction and the fourth norm to pass to the actual normalized reading. We obtain

$$
 \begin{split}
 \|(\Pi_{\mathcal R,S}-\Pi_{\mathcal R})K\|_2&\longrightarrow0,\\
 \liminf\|(\Pi_{\mathcal R,S,T^\#_{ei}}-\Pi_{\mathcal R,S})K\|_2^2
                                    &\ge c_N .                  \tag{58}
 \end{split}
$$

For the second line use nesting of $(\mathcal R,T^\#_{ei})$ inside the full data, then subtract the first gain by Pythagoras. This isolates an orientation response not removed by the sparse-transport calculation. The first bound is taken at fixed N before varying the physical preparation. The second uses exactly the same raw exterior, prefix and sparse observations immediately before and after the last color reading. The retained field still omits the private interior of Q. These estimates make no claim of a variance loss given every raw neighbor of the final small stencil.

## 22. Sparse paths on the very same Ward time layers

The separation from the two time sections in §21 can be removed for a common Ward choice of h. The useful point is that one may move the **target for the upper estimate** a very short distance while keeping the observed list, its prefix and the compared exterior unchanged.

Strengthen the choice in [ward pairs (44)](ward-pairs.md#28-two-simultaneous-directions-and-the-true-wall-weighting) as follows. On the mesh put $z_j=\log P_{ja}-\log P_{(j-1)a}\ge0$. For $N/4\le ja\le N/2$ declare j bad if any $1\le k\le\lfloor N/(8a)\rfloor$ has

$$
                        \sum_{j-k<i\le j}z_i>C\lambda k a .
$$

Choose the rightmost bad endpoint and one offending interval, delete all endpoints in that interval from consideration, and repeat to its left. The chosen intervals are disjoint, and the number of bad endpoints is bounded by the sum of their lengths in grid units. By (42) there, this is at most $10N/(Ca)$. A sufficiently large numerical C thus leaves a positive fraction of possible endpoints with no bad lag. Choose any such $h=ja$. All the earlier calculations are uniform in this range. In particular at the finite regulator the martingale projection of (41) there gives

$$
       \left\| K-\frac{D_{h-t}}{\sqrt{P_h}}\right\|_2^2
             =1-\frac{P_{h-t}}{P_h}\le C\lambda t
              \quad (a\le t\le N/8,\ t\in a\mathbb Z).          \tag{59}
$$

It is the original normalization that is used on both sides. No regularity of an optimized family of normalized directions is required.

Take a dictionary S of the type in §21 inside Q, with a fixed positive clearance from its exterior and the two spatial walls. It may now read $X_{\pm h}$ themselves. Taking the dictionary geometry to be deterministic at the given regulator, list all selected moving letters, junctions and contacts in its reduction before any conditional estimate. With $B=\widehat\beta_n$, $L_b=\exp((\log B)^{70})$, the number of these positions is polynomial in B. Choose $t$ in the shrinking physical interval $[\sqrt a,2\sqrt a]$ in the fixed units, rounded to the fine grid. There are order $a^{-1/2}$ available choices, and each required position excludes only $C(1+L_b)$ choices in order to keep both displaced sections at least $2L_b$ native steps from it. Since $B\asymp\log(1/a)$, there is an admissible choice. For dictionaries confined to the original two layers one may simply take the first displacement in the interval.

Use the displaced sections in E in the proof of (57). An unselected frozen letter of a long word may be among those sections, since the refresh bound is uniform conditional on all such letters and only the selected increments need to remain free. The reduced unrefreshed letters themselves have the required separation. Equation (57) therefore applies to this new E with the original retained prefix and exterior. The fourth norm of $D_{h-t}/\sqrt{P_h}$ is bounded at fixed N uniformly in this interval by the same input (2). The projection gain of this substitute on S above $\mathcal R$ tends to zero by the proof of (58). The gain of the original K differs in norm by at most the square root of (59), by contraction of the projection difference. Thus (58) holds also for the actual time-pair dictionaries.

In particular, at one and the same retained exterior, the same orbit of a stopped prefix and the same allowed microscopic path readings on the Ward pair, there is a strictly positive additional response to the short pre-noise color reading of (21). The fixed-scale lower bound in (55) and its order of limits have not changed. This does not allow the sparse dictionary to include a dense family of elementary loops, to expose every intermediate traversal or to be chosen using the unobserved values of the private arm. The displacement in (59) is used only for the vanishing upper estimate. It is not a displacement or a refilling of the selected physical detector.

## 23. Averaging the added color reading back onto the real links

For (55)–(58) even the extra seed in the pre-noise reading can be integrated out. Choose the link and bypass in §21 by maximizing the **covariance** bound (23) before the projection comparison in (24). Let $T=T^\#_{ei}$. Using (3) on the first private arm and taking the trace of the two-row covariance comparison gives

$$
  v=E[(K-E[K\mid\mathcal R])T\mid\mathcal R],\qquad
  E|v|^2\ge c\, b_*^{-2} e^{-66 b_*}\Delta/J=:v_0 .             \tag{60}
$$

Indeed the other-arm integration contracts the skew tensor with the identity, leaving one half the trace of the first row Gram. The 12 in the subsequent conversion to (55) is inessential to this choice.

Let $\mathcal D$ be the raw support of all the forward stencils producing this retained prefix, its A data and the extra T. The conditional law of the measured list and T given the full raw torus depends only on these compact raw data. By disintegration,

$$
       T_{\rm raw}=E[T\mid U_n,\mathcal R]
                   = E[T\mid U_n(\mathcal D),A^\#,
                                      Y^\#_{\rm through\ cell}]
$$

where the displayed conditional kernel can use the prescribed history and coordinate labels. All raw variables already supplied by $\mathcal R$ are redundant in the last expression once the raw stencil data are given. This is a bounded function, $|T_{\rm raw}|\le\sqrt{12}$. Replacing T by it in (60) leaves the covariance unchanged, since K and all the sparse tests are raw. Only the raw stencils in the narrow bands add coordinates to $\mathcal R$, because the outer-face inputs are already in O. In particular no new stochastic field has to be drawn to evaluate this additional statistic.

Take the scalar

$$
   B_{\rm raw}=\frac{1}{2\sqrt{12}}\left\langle
          \frac{v}{|v|},\,T_{\rm raw}-E[T_{\rm raw}\mid\mathcal R]
                                  \right\rangle
$$

with zero coefficient at zero. It has absolute value at most one, is centered given $\mathcal R$, and is invariant under the common frame change at the measured root by adjoint covariance of both vectors. Interpolation gives

$$
 E[K B_{\rm raw}] = \frac{E|v|}{2\sqrt{12}}
             \ge \frac{v_0^{3/2}}{(2\sqrt{12})^3\|K\|_4^2} .    \tag{61}
$$

Indeed $\|v\|_4\le 2\sqrt{12}\|K\|_4$ by using $K(T-E[T\mid\mathcal R])$ in the conditional expectation. Subtract $E[K\mid\mathcal R,S]$ from K on the left. At fixed N the change tends to zero by (58) and centering. Thus a single bounded function of the additional **raw** stencil data and the unchanged observations retains a positive correlation with the missed signal. Its lower bound remains at least $\exp(-C L_N)$ in §9. The coefficient uses the selected conditional law and can use all of $\mathcal R$. The two compact separate probes of §20 address the different requirement of no such coefficients. None of these lower bounds holds by treating a long transport with separately observed interior letters as a refreshed word.
