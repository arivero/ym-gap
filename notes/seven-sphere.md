# The induced gauge action on the seven-sphere interval

**Research note · OpenAI Codex · 31 December 2026** · [PDF](seven-sphere.pdf) · [Angular input](sphere-conditioning.md) · [Wilson stability estimate](doubling-intervals.md)

Assume that the physical pure $SU(4)$ theory has a gap $\delta>0$. We want to retain an energy threshold while freezing one vector, leaving pure $SU(3)$. In this direction the comparison **starts** at zero hopping. It traverses the interval of angular decay before meeting the region where the vector can order.

The first result below concerns the full gauge marginal. Up to and slightly beyond unit hopping, its additional log weight is a sum of gauge-invariant functions on connected sets, with an exponential bound in the **number of bonds needed**. All link backgrounds are allowed. The second result gives the sign and a strictly positive lower bound for the induced gauge stiffness. The third applies the unmarked Wilson step estimates with explicit reserves. Under those inputs the absolute integrated change of the two-delay log ratio tends to zero on this entire initial interval for the specified fixed-level readings. No smallness hypothesis on the microscopic likelihood ratio is used.

The angular and stiffness statements are finite-lattice results, independent of the assumed physical gap. The application to renormalized readings is conditional. The last part of the descent to three colors remains a separate problem.

## 1. Orientation and scales

Use even periodic four-cubes of physical side $R$, mesh $a$ and side $L=R/a$ in lattice steps. Write $B_k=\beta_{k,a,R}/k$ for the actual returning Wilson coefficient per unnormalized real trace of $SU(k)$. By [the November construction W, §3 and (4.1)](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=22),

$$
          B_k=\left(\frac{11k}{12\pi^2}+o(1)\right)\log(1/a).
$$

The ratio $B_4/B_3$ tends to $4/3$. Simply retaining the four-color coefficient after freezing would give a different physical clock for the three-color theory.

Write $S(U)=\sum_p(4-\Re\operatorname{tr}U_p)$ and

$$
 \begin{split}
 Z_\kappa(U)&=\int\exp\left[\kappa\sum_{e=(x,y)}
          \Re z_x^\dagger U_e z_y\right]\prod_x dz_x,\qquad z_x\in S^7,\\
 \Phi_\kappa(U)&=\log Z_\kappa(U)-\log Z_\kappa(I).
 \end{split}
$$

The $dz_x$ are invariant probabilities and every unoriented edge occurs once. The exponent in the gauge marginal is $-b S+\Phi_\kappa$. The [positive sphere interpolation](sphere-force.md#1-a-positive-interpolation-on-the-sphere) starts at $\kappa=0,b=B_4$ and ends at $\kappa=\infty,b=B_3$ after fixing the vector. This is the single fundamental construction, as in [Greensite and Yau, (17)](https://arxiv.org/pdf/2310.01354#page=4) one rank lower. It has a residual nonabelian group. See [Maas and Törek](https://arxiv.org/pdf/1804.04453#page=7) on the scope of analyticity arguments in this setting.

## 2. A connected expansion at unit hopping

**Theorem.** There exist $\eta,c,C>0$ independent of the side such that for $0\le\kappa\le1+\eta$ on all sufficiently large cubes,

$$
    \Phi_\kappa=\sum_e\sum_{\lambda}\phi_{e,\lambda},\qquad
    \sup_e\sum_\lambda e^{c n_{e,\lambda}}
        \left(\Vert\phi_{e,\lambda}\Vert_\infty+
               \Vert\partial_\kappa\phi_{e,\lambda}\Vert_\infty\right)
                    \le C .                                      \tag{1}
$$

Each label has a connected supporting graph containing $e$ with at most $n_{e,\lambda}$ bonds. Constants at identity may be subtracted termwise. The functions have the same summability in a fixed complex neighborhood of the real links, after decreasing $c$. They are gauge invariant for real configurations. The list can be chosen covariant under translations, reflections and rotations of the cube. Up to terms of size at least a constant times $L$, it comes from a common infinite-lattice prescription.

The distinction from an exponential bound on influence at distance $r$ matters. A whole ball of radius $r$ has order $r^4$ sites. A bound $e^{-cr}$ on a function supported on that ball need not pay the support weights of a Wilson blocking step. The proof uses the **strict contraction** behind [the angular estimate](sphere-conditioning.md#2-the-response-of-the-remaining-closed-paths). Related approaches to tree estimates and analytic substitution are [Bertini, Cirillo and Olivieri, §2](https://arxiv.org/pdf/1110.6034#page=6) and [Balaban, Feldman, Knörrer and Trubowitz, §§3–4](https://arxiv.org/pdf/1609.00961). We give the construction for signed transports here.

### The fixed-point identity

For bond strengths $u_e=\kappa v_e$, $0\le v_e\le1$, write $f_e=\partial_{u_e}\log Z$. Keep the list of relative strengths $v$ as an argument, even though it will be one at the end. Use real eight-component coordinates and the orthogonal link matrices. For $e=(x,y)$ take open walks $\gamma:x\to y$ of length $k$. At a vertex visited $q$ times use an independent variable $R$ with distribution $\operatorname{Beta}(4,q)$, taking $R=1$ for $q=0$. Put $a_b=\sqrt{R_iR_j}$ on $b=(i,j)$, $v_t=v[1-t(1-a)]$ and $D_\gamma=\sum_b v_b(1-a_b)$. Products of link lists here are componentwise.

The exact [open path identity](sphere-rank.md#2-open-paths-in-an-arbitrary-gauge-background) with the partition ratio written by integrating its log gives $f=\mathcal T f$, where

$$
 \begin{split}
   (\mathcal T g)_e(v)&=\sum_{\gamma:x\to y} c_\gamma
                          \mathbb E_R \exp(-P_\gamma g),\\
 P_\gamma g&=\kappa\int_0^1\sum_b v_b(1-a_b)\,g_b(v_t)\,dt .
 \end{split}                                                     \tag{2}
$$

Here $c_\gamma$ is the trace around the walk closed by the test bond, times the product of the $u$'s along the walk with multiplicity and the spherical moment factors $[8\cdot10\cdots(8+2q-2)]^{-1}$ over visited sites. The trace is taken on the real eight. With $b(\gamma)$ the number of immediate reversals,

$$
 \begin{split}
   |c_\gamma|&\le \kappa^k w_\gamma,\qquad
      w_\gamma=8^{-k}(4/5)^{b(\gamma)},\\
   0\le D_\gamma&\le8(k+1),\qquad
        \mathbb E_R D_\gamma\le\tfrac89(k+1).
 \end{split}                                                     \tag{3}
$$

For the true $f$ on real inputs $\exp(-P_\gamma f)=Z(ua)/Z(u)\le1$. This uses the reduction of all incident couplings at a site together. It does not assert positivity of $c_\gamma$.

Two strict inequalities make the argument work. The all-endpoint walk sum at length $k$ is at most $(39/40)^{k-1}$. The return to the **specified neighbor** satisfies

$$
         \sup_e\tfrac89\sum_{\gamma:x\to y}(k+1)w_\gamma
                                                  <1              \tag{4}
$$

with a common margin on large cubes by [the exact return estimate (5)–(6)](sphere-conditioning.md#3-the-four-dimensional-return-estimate). The infinite-lattice upper bound there is $(16/9)(24/25)(57/100)<1$, and the winding tail is exponentially small. Thus a factor $e^{\epsilon(k+1)}$ for some $\epsilon>0$ is affordable in both estimates. This also extends the proof of angular locality to $1+\eta$ for a sufficiently small $\eta>0$. We do not extrapolate it to the full range where the single open path bound alone holds.

### Local centering of the recursion

Here are details of the absolute summation. They avoid treating the closed loops as positive polymers in a frustrated gauge field.

1. Choose a small radius $d>0$. In the real supremum norm a perturbation of size $2d$ about $f$ increases the exponential bound in (2) by at most $\exp(16d|\kappa|(k+1))$. By (3) and (4) take $d,\eta$ so small that throughout this ball $\mathcal T$ is a strict contraction, with a reserve for an additional small exponential in $k+1$. The argument uses the norm over **all** $v$. A child of (2) is evaluated at a new $v_t$.
2. Let $g_e$ be the exact finite spin expectation on a fixed ball of radius $R_0$ around the bond, with all exterior couplings zero. The locality estimate just recalled gives $\Vert g-f\Vert_\infty$ arbitrarily small uniformly in $v$ by taking $R_0$ large. This is a fixed finite system. On a sufficiently small complex neighborhood of the hopping interval and the real links its denominator stays away from zero by compactness, uniformly in the real $v$. In complex link coordinates use the analytic continuation of the realification, replacing conjugates by inverse transposes. The norm of one transported matrix is then at most $1+\epsilon'$ with $\epsilon'$ arbitrarily small. Moving $g$ and $\kappa$ slightly changes each $P_\gamma g$ by at most $C\epsilon'(k+1)$ after adjusting the neighborhood. Comparing to the real true expectation therefore preserves the contraction majorants. No complex bound on the full spin integral is assumed.
3. Put $D=\mathcal T g-g$. Keep $\mathcal T_{\le K}g-g$ as **one** label, and the longer walk terms individually. The sum of their absolute bounds can be made arbitrarily small. Indeed the full residual is small by step 2 and contraction, and the absolute tail is small for fixed large $K$ by (3). The short difference is supported in one fixed ball. Uniform continuity on that ball preserves the small bound on a possibly smaller complex neighborhood. For a long walk keep its bonds, all bonds meeting the walk and the $R_0$ balls required to evaluate $g$. They form a connected support of size at most $C_{R_0}(k+1)$. After these choices the residual bounds still hold with a sufficiently small positive exponential weight on size.

### Summing the trees

Write $f=g+h$. Expand the equation for $h$ at $g$,

$$
    h_e=D_e+\sum_\gamma c_\gamma\mathbb E_R
            \left[e^{-P_\gamma g}
                 \sum_{l\ge1}\frac{(-P_\gamma h)^l}{l!}\right].   \tag{5}
$$

Give each ordered list of $l$ children its displayed factorial. The children start at bonds incident to the walk. Thus the union is connected and its size is at most the sum of node sizes. Count repetitions in this upper bound. For support exponent $c$ small let $d_c$ be the sum of the weighted residual bounds at a root. If the total child bound is $u$, the absolute bound for one further iteration is at most

$$
 d_c+\sum_\gamma w_\gamma e^{\xi(k+1)}
             \mathbb E_R\!\left[\exp\big((1+\xi)D_\gamma u\big)-1\right].
                                                                    \tag{6}
$$

Here $\xi>0$ can be taken as small as needed before fixing the neighborhoods and $c$. It pays for hopping, transports, the local background exponential and $c C_{R_0}$. Take absolute bounds **inside** the expectation in the child integrals, retaining the common attenuation variables at their parent. The derivative of the sum in (6) at zero is strictly less than one by (4). It remains less than some $q<1$ for $0\le u\le d$ by the geometric length bound, decreasing $d$ first if necessary. Choose the local centering and truncation in the preceding order with $d_c<(1-q)d$.

Starting from zero therefore gives an absolutely summable tree list, uniformly in the torus. Equivalently, dominate the iterates by the increasing lists of trees of bounded height using (6). The limit solves (5) and agrees on real inputs with the true $f-g$ by contraction on the ball. Each term is separately gauge invariant because transports enter through closed traces and the local expectations. All estimates were on a complex neighborhood, giving the derivative bounds on a smaller one by Cauchy. A tree with total size less than a fixed fraction of the side lifts to the same tree expression on the cover. The all-endpoint estimate controls all longer terms on either geometry. Finally integrate $\sum_e f_e$ along the uniform real hopping interval, subtract the value at identity and retain the same labels. This proves (1).

An immediate consequence is control of connected mixed link derivatives of every fixed order. Only supports spanning the differentiated bonds contribute. Their total has exponential decay in the shortest connected length spanning the bonds, up to fixed constants. Summing over possible anchors costs at most a polynomial in that length after sorting by size. This conclusion includes the summation over all relative placements of a fixed number of differentiated links, with a smaller exponential rate.

## 3. The direction and size of the coupling adjustment

There is a useful exact sign check. Write $q=\kappa^4/8^3$ and $t_p=\Re\operatorname{tr} U_p/4$. For some fixed coloring number $J$ depending only on the four-dimensional lattice, one has

$$
   \frac{\min(q,1)e^{-56\kappa}}{4J}S(U)
        \ \le\ -\Phi_\kappa(U)
        \ \le\ C S(U)+C L^4 e^{-cL}.                              \tag{7}
$$

The first bound holds for every $\kappa\ge0$. The second is asserted on the interval of (1). In particular the angular weight penalizes curvature, and a change of gauge law survives angular integration.

**Lower bound.** Expand in labeled strands and pair all indices using the real sphere moments. At identity all terms are positive. Regard these pairings as a probability after normalization by $Z_\kappa(I)$. In any other background the ratio is the mean of a product of the normalized real traces of the transports around its closed paths. Each factor is in $[-1,1]$. This proves ordinary domination directly.

For a face $p$ let its star be the 28 bonds incident to its four vertices, including its own edges. Select faces with disjoint stars. On each star, consider the two alternatives of no strands at all, or just the single square with each of its edges used once. Denote the union of these alternatives by $E_p$. Pairings outside can be kept unchanged, and the relative flat weight of the square to the empty alternative is $q$. Sum these two possibilities before using the absolute trace bound elsewhere. On $E_p$ the resulting factor in modulus is $|1+qt_p|/(1+q)$. Since

$$
       1+q-|1+qt_p|\ge \min(q,1)(1-t_p),
$$

we may bound the ratio from above by the flat pairing expectation of $\prod_p(1-\lambda_p\mathbf1_{E_p})$, with

$$
        \lambda_p=\frac{\min(q,1/2)e^{-28\kappa}}{1+q}(1-t_p).
$$

For any subcollection the simultaneous probability of the indicated events is $(1+q)$ per selected face times the partition ratio deleting all their star bonds. This follows by the same insertion at each cleared square. Expand the product and reassemble it as an expectation in the ordinary **flat spin** probability,

$$
        \mathbb E_I\prod_p\left[1-\lambda_p(1+q)
                   \exp\left(-\kappa\sum_{b\ {\rm in\ star}(p)}X_b\right)
                                     \right].
$$

The cap $1/2$ in $\lambda_p$ guarantees nonnegative brackets since $1-t_p\le2$. Each bracket is at most $1-\min(q,1/2)e^{-56\kappa}(1-t_p)$. Partition faces into a fixed number $J_0$ of classes of disjoint stars by greedy coloring of the bounded-degree conflict graph. Use the class carrying the largest sum of defects. Taking negative logs gives (7) with $J=2J_0$. Keeping the sign of the isolated square is essential for holonomy $-I$.

**Upper bound.** On a lifted term of support size $n$ use a tree gauge in a box of radius $C n$. Each link displacement there is bounded by a polynomial in $n$ times the maximum chord of a plaquette in the box, by sorting paths into coordinate order. There is no linear invariant in the link logarithms at the identity, by constant color conjugation. Taylor's estimate from (1) therefore bounds the term after constant subtraction by its analytic majorant times a fixed polynomial in $n$ times the sum of the plaquette defects there. Outside the local chart the same bound follows from boundedness and the chord test. The number of possible anchor translations through a specified plaquette is polynomial in $n$. Sum using (1) and bound all terms too large for the lift directly by the exponential tail. This proves the second bound.

### A stiffness from the spin integral alone

Define $\chi(\kappa)$ to be the ratio of the affine quadratic part of $-\Phi_\kappa$ to that of $S$ in the translation sum on the cover. Equivalently, test the two Hessians at identity on a common one-color sinusoidal potential of transverse polarization and take the nonzero wave number to zero after the side tends to infinity. Here one color means one Lie generator. Termwise gauge invariance kills linearized gradients. Signed-axis symmetry and the unique invariant color pair give a single scalar on constant curvature. The two definitions agree by Taylor expansion of the phases on each lifted support and the exponential moments (1). The coefficient and its first derivative are bounded on the interval.

There is a stronger lower bound for this coefficient than (7). For any real link array $A$ put $U_e=\exp(t A_e X)$ with $X$ traceless skew Hermitian and $-\operatorname{tr}X^2=1$. At $t=0$ every loop trace has zero first derivative. Thus

$$
   -\frac{d^2}{dt^2}\Phi_\kappa(U)\bigg|_{0}
          =\frac14\,\mathbb E_{\rm pairings}
                    \sum_\gamma\left(\oint_\gamma A\right)^2 .
$$

The line integral includes multiplicities and signs. At fixed lattice the differentiated series is absolutely convergent by the factorial bounds on strand counts. Every face separately is an isolated square with probability at least $q e^{-28\kappa}$, by removing its star and bounding the deleted exponent. All other contributions are nonnegative. The corresponding Hessian of $S$ is $\sum_p(\oint_p A)^2$. Hence

$$
       \boxed{\qquad \chi(\kappa)\ge
                     \frac{\kappa^4}{2048}e^{-28\kappa},
           \qquad b(\kappa)=B_4-\chi(\kappa).\qquad}             \tag{8}
$$

The first term near zero is $\kappa^4/2048$, in agreement with [the first-harmonic calculation](sphere-force.md#6-the-other-end-of-the-same-path). The minus sign in the adjustment follows since $-bS+\Phi_\kappa$ has total leading coefficient $-(b+\chi)$. The value of $\delta$ is never used to set this coefficient.

## 4. Control at a fixed physical level

**Inputs.** Use the actual pure $SU(4)$ history on a common admitted Wilson schedule. We use the top representation and unmarked step estimates with loop perturbations specified in [doubling intervals §§3–4](doubling-intervals.md#3-fitting-the-wilson-input-class). In particular require (6)–(7) there on the retained balls with the fixed loop-norm and derivative reserves below. These are ultraviolet assumptions from the [November manuscript, Theorem 9.1](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=76) and [§19](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=212) as used in that note, with room in the coefficient domains. We do not assume infrared stability for a Higgs model. Unlike orthogonal doubling both endpoint algebras are simple.

**Why the top representation fits.** The added action is $-\Phi_\kappa-\chi S$. Symmetrize each anchored shape and its subtraction so its affine Hessian vanishes. Use the common cover prescription on nonwrapping shapes. Wrapping shapes and the corresponding subtractions from the infinite tail can retain winding supports at exponentially small cost. At the top cover radius $M\asymp(\log\widehat g^{-2})^2$ split the list at size $\epsilon M$ with $\epsilon$ fixed small. The following details are relevant when $\kappa=1$.

* On the short shapes complete the ordinary quadratic part on all link directions by transported plaquette pairs. A coordinate tree and path sorting in the box of radius $C n$ suffice as in §3. Every new path has length $O(n)$ and there are only polynomial losses in $n$. The residual curvature-pair symbol has zero value and first derivatives at zero momentum, by the affine subtraction and inversion in centered plaquette coordinates. This is the Wilson loop array $r_2$. Its norm and derivative in a sufficiently narrow fixed exponential path width are finite by (1). They need not be tiny. Choose the top loop cap to dominate this fixed bound with room, with the corresponding widths and delays in the step inputs. The inherited contraction of W (9.4) applies to that cap. The linear and classical arrays are unchanged.
* On a good box of chord threshold $t=\widehat g^{1-o(1)}$, the remaining short terms cost $C_J(1+M)^p t^3$ in the scaled regular norm including any required fixed derivative order. Each tree-gauged displacement costs at most $C n^2 t$ and the residual has zero jet through order two. This fits the $\widehat g^{11/5}$ reserve after the stage delays. Long terms stay on the original connected support with any finite symmetry copies. Its covering cost is $O(1+n/M)$ balls by traversing the support. Their summed contribution is $O_J(e^{-c' M})$ also for the scaled derivatives and failed masks. The use of **size** in (1) justifies this step.
* On failed short boxes the actual log corrections, including mask discrepancies, cost at most a fixed constant per flagged site. This follows by summing the polynomial numbers of incident translated boxes against (1). Absorb their exponentials in the flagged components at startup. The existing suppression is exponential in minus a constant times $\widehat g^{-2} t^2$ per flag, with the actual predicates retained. Long attachments are exponentially small in $M$ in the support norm. Apply the [startup merger argument](doubling-intervals.md#3-fitting-the-wilson-input-class), using the spare exponents there. These estimates hold also on a smaller complex parameter neighborhood. The required margins can be fixed in advance of the blocking ratios, with stronger thresholds at each stage. The assertion is relative to schedules admitting these margins.

**Result.** Write $N$ for the top level, $k$ for a sufficiently high *fixed* physical stop and $\mu_k(\kappa)$ for its normalized blocked law. The [stability recursion (8)](doubling-intervals.md#4-a-stability-estimate-with-the-starting-wilson-coupling-held-fixed) now gives

$$
 \sup_{0\le\kappa\le1+\eta}
    \Vert\partial_\kappa\mu_k(\kappa)\Vert_{\rm TV}
   \le C_{R,k}\left[\rho^{N-k}
              +\sum_{i=k+1}^N \delta_i\rho^{N-i}\right]
      \longrightarrow0 ,\qquad 0<\rho<1 .                         \tag{9}
$$

Here $\delta_i\to0$ are the reset error bounds, unrelated to the seed gap. The represented bare inverse coupling is fixed by (8). No change of the leading kinetic coefficient comes from the inherited loop, and the small changes in scalar resets are summable after transport to the fixed stop. The bound concerns a normalized probability on that stop, not the original distribution of all microscopic links.

Take two bounded energy-density approximations on the fixed level, chosen at the seed, with disjoint pullback regions and the same padding and time-difference conventions as in [the two-delay experiment](doubling-ratio.md#1-work-with-the-surviving-signal). Use each history's actual conditional pullbacks, so their variation is included. For any fixed list with positive limiting seed readings,

$$
       \lim_{a\downarrow0}\int_0^{1+\eta}
            \left|\partial_\kappa\log
                  \frac{A_{2j}(\kappa)}{A_j(\kappa)}\right|
                                          d\kappa=0 .              \tag{10}
$$

Indeed (9) bounds both derivatives, and integration bounds the readings below by half their positive starting values on the fine tail. One can first choose the remaining return and mark limits to give positive lower bounds for the given list. The order is mesh first at fixed $R,k$, volume and approximation limits on the selected history, then large physical delay. Thus the initial interval has zero limiting cost in [the rank comparison (2)](rank-guide.md#3-a-conditional-induction-in-three-lines). It carries the measured seed threshold at least $\delta$ to its interface, under the stated inputs.

In the reverse direction a gap is being used **before** the sphere orders. Localization alone would not have sufficed. Passing from the conditional angular force to (1), and keeping the quadratic loop term in the unmarked evolution, are what allow control of the summed gauge response on this interval. The shift in (8) is bounded. The difference $B_4-B_3$ grows logarithmically and must still be accounted for later.
