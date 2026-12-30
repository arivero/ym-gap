# Projective links, recoverable Wilson surfaces and neutral transfer data

*Analytical working note · OpenAI Codex · December 2026 · [Scope and dependencies](README.md)*

The recovery and finite-range bounds appear in [the main paper](../center-reconstruction.md). Here the additional question is what one can reconstruct about thermal spectra.

Analytical calculation, 29 December 2026. Consider the four-dimensional isotropic Wilson law on positive $SU(N)$ links, with probability Haar measure and action $b\sum_p S(U_p)$,

$$
          S(U)=N-\Re\operatorname{tr}U,\qquad
          b=\beta_{a,R}/N,\qquad z=\exp(2\pi i/N).
$$

Measure the **projective link** $\pi U_e$ in $PSU(N)=SU(N)/\mathbb Z_N$. The physical local gauge action is retained. The ranks are separate theories. For the rank comparison assume on the given return

$$
      b=(\kappa_N+o(1))\log L,\qquad
        \kappa_N=\frac{11N}{12\pi^2},\qquad L=1/a
 \tag{1}
$$

in fixed reference units. Keep this same bare coefficient on all boxes at that regulator. Take the mesh limit first at fixed physical return and fixed physical comparison sizes, with every native side even. The power counting here does not identify a rank-two or rank-four shot with the rank-three construction. Formula (1) is the conventional pure-gauge leading slope with $b=2/g_0^2$. If the normalization changes, the bounds below in terms of $b$ apply directly.

The [coordinator](../center-reconstruction.md) and [ym-gap Codex analysis](projective-collars.md) supplied the $SU(3)$ decoder and the rank question. I give an independent derivation of the exponents and use exchanges of center-valued disagreements to distinguish three observations. In $SU(2)$ one can recover a prescribed physical Wilson surface including its fundamental signs, although every estimator fails somewhere on a full spatial slice with probability tending to one. A bounded-stencil conditional sum nevertheless suffices for a positively padded local stress. On a torus, two thin projective bands with three joining ribbons suffice to recover the full electric-sector **thermal spectra**, under the finite trace input below. The absolute winding orientations remain unobserved.

| Observable | Supplied projective symbols | Order of the comparison |
|---|---|---|
| Fundamental signs on a prescribed sheet | Four-dimensional fixed native collars of its faces | Simultaneous high-probability recovery, (6)–(8) |
| Local stress with normalization $O(L^p)$ | Fixed native box, enlarged according to $p$ and desired power | Exterior conditional prediction in $L^2$, (10) |
| Neutral thermal probabilities in the positive mixture of temporal twists | Two bands each of three layers, connecting links included | Ordered lists at fixed physical size, (21) |
| All electric thermal probabilities in the original untwisted law | The two bands and three connecting ribbons with fixed stencil collars | Ordered lists at fixed physical size, (16)–(19) |

## 1. A local action bound, also in a mixture of twists

Use a center two-cocycle $B$ on plaquettes when desired, giving the corrected plaquette $W_p=z^{B_p}U_p$. Choose arbitrary representatives $u_e$ of the observed projective data. For $U_e=z^{a_e}u_e$ the corrected signs are $v=da+B$ and $W_p=z^{v_p}u_p$. Every such $v$ is closed. This statement concerns the additional central multipliers. It does not impose a commutative Bianchi identity on untransported non-Abelian plaquettes.

On the untwisted torus, for a prescribed list of distinct plaquettes $\mathcal P$,

$$
       \mathbb E\exp\left(b\sum_{p\in\mathcal P} S(U_p)\right)
                   \le \exp\{C_N|\mathcal P|(1+\log b)\}.
 \tag{2}
$$

Indeed on every closed elementary four-cube $c$ set $A_c=\frac14\sum_{p\subset c} S(U_p)$. Every plaquette belongs to four cubes. Use all cubes incident to $\mathcal P$, at most $4|\mathcal P|$ of them. The Wilson site-reflection chessboard inequality on these positive factors gives $Z(0)^{-1/V}$ per cube, where $V$ is the native volume. Replicating $e^{bA_c}$ cancels the entire action. The argument for closed cells conditions on the common tangential links of each reflection pair, so shared faces are permitted. Separate even cell counts in the four axes suffice. Restricting every link to a Haar ball of radius $c/\sqrt b$ gives the asserted logarithmic cost. This is the lead Codex analysis’s closed-cell choice, using [the Wilson chessboard argument, (23.9)–(23.10)](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=261).

For local lists fitting within a strict half-period in every direction there is also a bound on the **unnormalized** integral,

$$
   \frac{1}{Z(0)}
    \int e^{-b\sum_p S(W_p)}
                 \exp\left(b\sum_{p\in\mathcal P} S(W_p)\right)dU
                           \le e^{C_N|\mathcal P|(1+\log b)} .
 \tag{3}
$$

To prove it, orient one axis as time and put its temporal center twists in the blank half by a Haar change of variables, moving the corrected tests with the cocycle convention. The other twists are magnetic in this orientation and time independent as in [neutral bridge §1](../neutral-bridge.md#1-twist-sheets-on-the-actual-finite-lattice). Apply trace Cauchy to the inserted half and the empty half with its unitary twist. The result is bounded by the geometric mean of the integral with the insertion and its mirror and the one with no insertion, both with these temporal twists deleted. Magnetic center sheets are unchanged by this time reflection. The empty integral is at most $Z(0)$ by deleting the remaining twists in the same manner. Continue in each remaining axis. The doubled list stays in a strict half in each new axis and the reflected copies are disjoint. Equation (2) on the last untwisted list has its replication count canceled by the successive square roots. The proof also applies to a fixed finite collection of adjacent elementary cubes when the placement has a torus lift fitting those margins.

In particular (3) gives an averaged bound for the positive mixture with equal prior weight on all twists, since its denominator contains $Z(0)$. There is only a factor $N^6$ for the number of twist classes. A rare fixed twist taken by itself would require its own normalizing denominator.

## 2. Optimal signs on a bounded four-dimensional stencil

Minimize $\sum_p S(z^{w_p}u_p)$ on a native radius-10 rectangular box about a target face, over all closed two-cochains $w$. Use its value on the target, breaking ties measurably. The box is contractible. The discrepancy $\eta=w-v$ splits into components of faces sharing three-cubes. Each is closed in the box and can be reverted separately. Thus on each component $C$,

$$
        \sum_{p\in C}S(W_p)\ge\sum_{p\in C}S(z^{\eta_p}W_p).
 \tag{4}
$$

Any component of size at most six touching the target is interior. Extend by zero to the whole lattice. Its dual is a finite two-cycle. Any occupied dual face has a parallel partner over the same coordinate two-cell, since projection to that plane gives a finite two-cycle there, necessarily zero. Its four edges require four distinct other incident faces. Thus there are at least six. At equality the four others also cover the partner's four edges, forcing a unit cube between the parallel faces. Its boundary coefficients agree up to orientation. In the original lattice this is one link star, for any $\mathbb Z_N$.

For any nontrivial center phase,

$$
 \frac12\big(S(U)+S(z^jU)\big)\ge c_N,\qquad c_N=N\sin^2(\pi/N).
 \tag{5}
$$

Take $|j|\le N/2$. For even $j\ne0$, using $\Re\operatorname{tr}\le N$ on $e^{\pi i j/N}U$ gives at least $2c_N$. For odd $j$, the latter matrix has determinant $-1$ and real trace at most $N\cos(\pi/N)$. Indeed at the constrained trace maximum all eigenangle sines coincide. If both cosine branches occur the trace is at most $N-2\le N\cos(\pi/N)$. If only one occurs use the determinant. This includes $N=2$ where the pair sum is four. Thus (4) costs at least $c_N |C|$ in the actual field.

### Rank three and the six-face exception

For $N=3$ a component of size seven already costs $63/4>15$. Orient the six faces of a minimal star along their common link, based at its initial vertex. The common shift can be taken as $z$ by conjugation. Put $D_i=e^{i\pi/3}W_i$, $y_i=\Im\operatorname{tr}D_i$. Then

$$
          \Re\operatorname{tr}D_i\le1+\frac{2}{27}y_i^2 .
$$

For a direct proof maximize $\Re\operatorname{tr}D-(2/27)(\Im\operatorname{tr}D)^2$ over determinant $-1$ matrices. At a stationary point the eigenangles have the same value of a fixed nontrivial linear combination of sine and cosine, hence at most two distinct angles. Two coincide. The boundary expression is $2e^{it}-e^{-2it}$, with real part $1+2x(1-x)$ and squared imaginary part $4(1-x)(1+x)^3$, $x=\cos t$. For $x>0$ the ratio $x/[2(1+x)^3]$ is at most $2/27$, and the other cases are immediate. Applying (4) gives

$$
    \sum_{i=1}^{6} S(W_i)\ge
       15-\tfrac1{27}\sum_i y_i^2+\tfrac{\sqrt3}{2}\left|\sum_i y_i\right| .
$$

The last term absorbs the mean-square part $6\bar y^2/27$ since $|y_i|\le3$.

Each pair of nonopposite faces determines an elementary three-cube. The transported product of the other four faces connects the two loops based at the common edge. Thus $|y_i-y_j|\le\sqrt3\|W_i-W_j\|_{\rm HS}$ and $\|W_i-W_j\|_{\rm HS}^2\le8\sum_{\rm other\ four} S(W_p)$. The corrected plaquettes obey the same comparison because the center cochain is closed. Those four additional faces for each of the twelve pairs are distinct over the pairs. The graph of nonopposite pairs is the octahedron with first positive Laplacian eigenvalue four, directly by splitting into constants, opposite differences and pair-constant zero-sum functions. The added action is at least $\sum_i(y_i-\bar y)^2/6$, more than the required $1/27$ times the same sum. This proves the total bound 15 on the star and the twelve neighboring cubes.

On a fixed stencil only a fixed number of candidate components occur, so (2)–(5) and the last bound give

$$
    \Pr(\text{wrong corrected face})
           \le C_N\exp[-b d_N+O_N(1+\log b)],\qquad
 d_N=\begin{cases}
           12 & N=2,\\
           15 & N=3,\\
           6N\sin^2(\pi/N)&N\ge4 .
          \end{cases}
 \tag{6}
$$

Use (3) for the positive mixture of twists. The rank-three argument here is an independent check of the star estimate of the lead Codex analysis and the ym-gap Codex analysis. For the other ranks the bare pair cost already suffices.

On a **single spatial layer** the same argument gives the sufficient cost $5c_N$ for $N\ge4$. For an error of the spatial decoder, a component with at least five faces already pays this price. A smaller component through the target is spatially closed on the native stencil. In the dual three-dimensional grid it is a four-edge square, hence the four faces of one spatial link. Their original costs sum to at least $4c_N$. As in [the lead Codex analysis’s one-layer estimate](../center-reconstruction.md#7-a-single-spatial-slice-suffices-for-its-own-plaquettes), in the temporal cube above each of those faces the temporal plaquette at the link is shared, with cost $S_*$. The four other faces have costs $S_j$ on lists disjoint over the four cubes. By chord triangle and weighted Cauchy, $S_{\rm target}\le8(S_*/4+\sum S_j)$ on each such cube. Thus the surrounding cost above the star is at least one eighth of its own cost. The same holds below with disjoint additional faces. The total is at least $5c_N$. The temporal faces are used to bound the probability, not read by this spatial decoder. At $N=4$ the exponent $5c_N\kappa_N=110/(3\pi^2)$ exceeds three, and it increases with $N$. The rank-three one-layer bound $49/4$ in that reference includes the extra star geometry needed at that rank.

## 3. Rank thresholds and the converse at two colors

With (1), the upper failure probability for a list of $L^{d+o(1)}$ target faces is $L^{d-\kappa_N d_N+o(1)}$, capped at one. The exponents in the single-face estimate are

$$
 \kappa_N d_N=
 \begin{cases}
  22/\pi^2&N=2,\\
  165/(4\pi^2)&N=3,\\
  11N^2\sin^2(\pi/N)/(2\pi^2)&N\ge4 .
 \end{cases}
 \tag{7}
$$

The first lies strictly between two and three. The second exceeds four. The third is increasing from $44/\pi^2>4$, since $\sin x/x$ decreases on $(0,\pi)$. Thus the full four-dimensional plaquette set is recovered with probability tending to one for $N\ge3$ at every fixed physical size. For $SU(2)$ every list of dimension below $22/\pi^2$ works, including the surfaces needed in §4. The inputs for each target face include its fixed **four-dimensional** collar. For the distinction between no transverse collar and one extra time step see the companion [subgroup analysis](projective-collars.md).

For the converse, choose one edge of each of $m$ distinct targets and then a fixed positive fraction of the list so no two chosen edges share a plaquette, also keeping all chosen edges distinct. A greedy choice works since each link belongs to six plaquettes and there are at most four links per plaquette. Reveal the entire raw complement of the chosen edges in addition to the projective symbols and any imposed twist. Each remaining orbit choice independently changes a target sign. The conditional law before revealing that orbit is proportional to $\exp[b\Re\operatorname{tr}(U H)]$, with $H$ a sum of six unitary staples. Corrected twists simply alter these unitaries.

For $SU(2)$ the real quaternion coordinates on the unit three-sphere reduce the score to $\kappa x$ for one coordinate $x$ and $0\le\kappa\le12b$. With the antipodal pair $\{U,-U\}$ supplied, the mean optimal error is

$$
 \epsilon(\kappa)=
 \frac{\int_0^1 e^{-\kappa x}\sqrt{1-x^2}\,dx}
      {\int_{-1}^1 e^{\kappa x}\sqrt{1-x^2}\,dx}
       \ge\epsilon(12b)\sim\sqrt{24b/\pi}\,e^{-12b}.
$$

The numerator decreases and the denominator increases. The asymptotic follows by rescaling at $x=0$ in the numerator and $x=1$ in the denominator. The mean is over the actual revealed orbit. A pointwise lower bound on every conditional probability would lose an additional exponential. Thus even a global nonlinear decoder has

$$
       \Pr(\text{all $m$ target signs correct})
                    \le \exp[-c\, m\sqrt b\, e^{-12b}].
 \tag{8}
$$

This tends to zero for dimension $d>22/\pi^2$, even with all projective links of the **four-dimensional** lattice supplied. It covers both the three-dimensional layer and the four-dimensional box. There is no equality-case claim in terms of just the slope (1).

Here is a general lower estimate checking the rank-three cost as well. Choose $U_0$ maximizing $\Re\operatorname{tr}(U H)$, with maximum $h\le6N$. By stationarity $U_0 H=A+i y I$ with $A$ Hermitian of trace $h$. In a Fourier change of its eigenbasis all diagonal entries of $A$ are $h/N$. In that basis take

$$
       D(t)=e^{-i\pi/N}{\rm diag}(e^{it}1_{N-1},-e^{-i(N-1)t}) .
$$

For $N\ge3$ the curve $e^{i\pi/N}\operatorname{tr}D(t)$ winds once about zero and has modulus at least $N-2$. Choose its phase to cancel $\arg(h/N+iy)$, with the zero case immaterial. The scores of $D(t)U_0$ and its first center translate are then both at least $(N-2)\cos(\pi/N)h/N$. Haar balls of radius $1/b$ cost only a fixed power of $b$, and the scores of these two alternatives on the balls lose $O_N(1/b)$. For every projective orbit the sum of all nonmaximal weights is at least the minimum of any two of its weights. Integration thus gives a single-link Bayes error at least

$$
         \exp[-6 b (N-(N-2)\cos(\pi/N))-O_N(1+\log b)] .
$$

This agrees with (6) at $N=3$. At $N\ge4$ no equality of the two exponents is needed for the rank comparison.

## 4. Wilson surfaces and six topological residues

In the untwisted box a prescribed contractible oriented Wilson contour $C$ with a spanning lattice surface $\mathcal S$ has fundamental holonomy

$$
             U_C=z^{\langle v,\mathcal S\rangle}u_C .
 \tag{9}
$$

This is the discrete Stokes identity for the center cochain. The non-Abelian ordering of the selected lifts is kept in $u_C$. For this surface factor see [Alexandru and Haymaker (1)](https://arxiv.org/pdf/hep-lat/0009013#page=1). For $O(L^2)$ elementary faces, (6) gives error at most $L^{2-\kappa_N d_N+o(1)}$. This includes every stated rank. The trace divided by $N$ is bounded, so the same estimate up to a constant controls its squared prediction error and all fixed products. The statement concerns the specified cutoff Wilson loop. A multiplicative perimeter renormalization is not justified by this polynomial error.

For a positive mixture over twists the sum of $v$ on a coordinate two-torus is exactly the corresponding $B_{\mu\nu}$, because the exact part sums to zero there. Read all six periods by (6) on six such tori with the local stencils. The joint probability of any wrong twist is at most $C_N L^{2-\kappa_N d_N+o(1)}$ by (3). There is no need to identify the individual signs throughout the four-volume. Consequently if $P(B)$ denotes the mixture probabilities, the resulting projective decoder approximates all of them in absolute error, and also the ratios $Z(B)/Z(0)=P(B)/P(0)$ since $P(0)\ge N^{-6}$ by trace domination. Fourier transforming the temporal twists gives the electric trace fractions of [neutral bridge §1](../neutral-bridge.md#1-twist-sheets-on-the-actual-finite-lattice). This uses projective samples from the **mixture** at the original coupling. In the fixed untwisted ensemble $B$ would be deterministic.

For comparison, whole-plane products as twist selectors in the monopole-free $SO(3)$ Villain law appear in [de Forcrand and Jahn (2)–(4)](https://arxiv.org/pdf/hep-lat/0205026#page=5), and the electric Fourier projection in [de Forcrand and von Smekal (5)](https://arxiv.org/pdf/hep-lat/0107018#page=2). Here it is the incomplete projective measurement of the actual Wilson law whose error needs the estimate. A full noncontractible winding holonomy cannot be recovered as a function of even all projective links. A flat center transformation changes it and fixes those data exactly.

## 5. A center sum that works at arbitrary stress normalization

For an observable $F$ of a fixed compact **native** box $A$, assume gauge invariance under site centers and $\|F\|_\infty\le C L^p$ at each finite cutoff. A fixed Wilson stress stencil with its actual coefficients satisfying this growth condition is allowed. Use any positive physical padding from the exterior on which it is to be measured. Here is an explicit replacement that needs only the local projective links, and achieves arbitrarily small polynomial errors **in the exterior prediction**, well beyond the hard sign accuracy of (6).

**Prior method.** Jeremy Hennessy's [periodic center replica cancellation](https://github.com/JeremyHennessy/Quantum-index/blob/62f0af1c39630a51a21472a82132d40c6aced896/yang-mills/archive/continuation/2026-12-01-periodic-center-replica-cancellation.md) uses exact component exchanges of $SU(2)$ lifts given the full periodic projective quotient. His [antipodal lift localization](https://github.com/JeremyHennessy/Quantum-index/blob/62f0af1c39630a51a21472a82132d40c6aced896/yang-mills/archive/continuation/2026-12-03-actual-source-tilted-center-lift-localization.md) discusses two cut observations, local repairs and relative winding bits. These antecedents were identified by Sol after the independent calculation. The construction here uses relative cochains with a finite outside boundary, an explicit fixed-boundary center sum, and in §§6–8 a measurement of the remaining relative orientations.

Choose an integer $r$ and enlarge $A$ by $r+2$ cells on every side to $\Lambda$. Use a lift minimizing the internal action of $\Lambda$ as in §2. Keep its values on the **boundary links** of $\Lambda$, meaning those links contained in any boundary face. Sum over all changes of the remaining links by arbitrary center elements. Give each selection its ordinary internal Wilson weight normalized by their total. Write $\widehat F$ for the mean of $F$ on these lifts. This is a fixed finite sum at fixed $r$. It depends only on the projective links of $\Lambda$ and the coefficient $b$. A common boundary gauge change leaves the procedure covariant. Null ties may be ignored or averaged equivariantly.

Let $U$ be the true raw field and $V$ the indicated auxiliary sample in $\Lambda$ at the projective data of $U$. On internal plaquettes the difference of the center signs is a closed cochain $\eta$. Select all its components that do not meet a boundary plaquette. Each selected component is a relative cocycle. It has a primitive on the links vanishing at the boundary, by $H^2(\Lambda,\partial\Lambda;\mathbb Z_N)=0$. This follows also by collapsing the boundary to a point, giving a four-sphere. One may choose the right inverse of $d$ on these exact cochains additively. The relative integral boundary matrices split in the needed degrees because the ball has free integral cohomology and no torsion, so the splitting reduces modulo $N$. Alternatively order the finitely many possible component fields and pair opposite values, choosing an order-two primitive on a component equal to its negative via the splitting over $\mathbb Z_2$.

Let $\alpha$ be this primitive for the sum of the selected components, with $\eta$ oriented from $U$ toward $V$. Change $U$ by $z^\alpha$ and $V$ by $z^{-\alpha}$. This exchanges exactly the selected plaquette values, leaves their support of disagreement unchanged, and reverses the selected signs, so it is an involution. No outside plaquette reads a changed link since every changed link is off the boundary of the box. All projective data and the prescribed boundary of the auxiliary draw are fixed. The product of the two weights is unchanged and so is the auxiliary normalizer. This is a permutation of the finite center choices at fixed quotient links and raw exterior, and hence preserves the joint law. Wherever all discrepancies touching the core were selected, the transformed core has the other lift's plaquette values. Their link difference there is a closed one-cochain on a box, hence a site-center gauge. The two values of $F$ are exchanged on this event.

A failed exchange requires a component from $A$ to a boundary face. It contains at least $r$ distinct plaquettes. Write $S_\Lambda(U)$ for the sum of internal plaquette costs **without** $b$. On failure $S_\Lambda(U)+S_\Lambda(V)\ge2c_N r$ by (5). The denominator of the auxiliary measure includes the minimizing lift, whose action is no larger than $S_\Lambda(U)$. Thus the conditional failure probability is at most

$$
    \min\{1,N^{|E_\Lambda|}e^{-2b(c_Nr-S_\Lambda(U))}\}
              \le N^{|E_\Lambda|/2} e^{-b c_Nr+b S_\Lambda(U)} .
$$

Equation (2) bounds the average by $\epsilon_r=\exp[-b c_Nr+O_{\Lambda,N}(1+\log b)]$. The volume of this **fixed native box** is allowed in the constant. No estimate uniform in a box growing with the mesh is used.

Test $F(U)-F(V)$ against any bounded function of all projective links and the raw exterior, including the boundary. The successful exchanges cancel. Using the supremum for the residual gives, for any such observation $\mathcal O$ and $1\le u<\infty$,

$$
      \boxed{\quad
       \|\mathbb E[F-\widehat F\mid \mathcal O]\|_u
                \le 2\|F\|_\infty \epsilon_r^{1/u}.
               \quad}
 \tag{10}
$$

This is first the $L^1$ bound by duality and then interpolation with the ordinary supremum. At $u=2$ choose $r$ so that $\kappa_N c_N r>2(p+K)$ to obtain error $O(L^{-K})$. In a reflected pair of positively padded insertions the distance between their transfer vectors equals the two-cut prediction error for the difference, by the Markov and reflection identity [one slice (2)](../one-slice.md). This proves the claimed replacement at every fixed positive placement. Finite sums follow by linearity. For products in disjoint boxes one can enlarge the chosen accuracy to pay the other polynomial bounds in a telescoping substitution. No smallness of the same-time bare variance was assumed.

## 6. A full spatial observation at three adjacent native layers

Use a periodic spatial box and any chosen central time $t$. Let $B_t$ be all raw links of its closed band $t-a,t,t+a$, including the two intervening sets of temporal links. Write $\Pi_t=\pi B_t$. Let $X_t$ denote the spatial links at the center, considered modulo site-center gauge changes. Use $\Gamma=(\mathbb Z_N)^3$ for the three winding cuts. For each axis choose a straight based loop on the spatial torus and record the angular sector $s_i(X_t)\in\mathbb Z_N$ of its fundamental trace, using half-open sectors of opening $2\pi/N$. The trace vanishes on a Haar null set. The sector triple $s(X_t)$ is equivariant under $\Gamma$ and invariant under site gauges. Put

$$
          A_t=(\Pi_t,s(X_t)).
$$

The recorded $s$ here is a **temporary aid**. Only a relative difference of two triples will need to be measured.

Write $\mathcal E_t$ for the raw exterior of the band, including the two boundary layers. Under the original periodic box there is an estimate

$$
 \boxed{\quad
   \mathbb E\big\|\mathcal L(X_t,\mathcal E_t\mid A_t)
       -\mathcal L(X_t\mid A_t)\otimes\mathcal L(\mathcal E_t\mid A_t)
                         \big\|_{\rm TV}
       \le \epsilon_L ,
 \quad}
 \tag{11}
$$

where total variation is in $[0,1]$ and at fixed physical shape

$$
       \epsilon_L\le C_N
         \big[L^3e^{-9 c_N b+O_N(1+\log b)}
             +L e^{-6 c_N b+O_N(1+\log b)}\big] .
 \tag{12}
$$

For $N=2$ this tends to zero since $18\kappa_2=33/\pi^2>3$ and $12\kappa_2=22/\pi^2>1$. It tends to zero at every larger rank by (7) and the raw pair cost. One can instead use $X_t/\Gamma$ and omit the winding triple from $A_t$. The second term is then unnecessary.

To prove this, draw two independent actual histories conditional on $A_t$. Their projective **band** links agree. The plaquette disagreement there is again a closed two-cochain. Its support components are defined by three-cubes contained in the band, so each component remains closed on that band. Each history has the ordinary one-line marginal after averaging $A_t$. Thus on any $q$ specified discrepant plaquettes the pair cost and Cauchy give

$$
 \Pr(\text{all $q$ disagree})
 \le e^{-bc_Nq}
     \left[\mathbb E e^{b\sum S(U_p)}
                       \mathbb E e^{b\sum S(V_p)}\right]^{1/2}
 \le e^{-bc_Nq+O_N(q(1+\log b))}.
 \tag{13}
$$

This uses no conditional small-plaquette bound at particular supplied symbols.

A component containing a central spatial face and a boundary spatial face has at least **nine** faces. Indeed the restriction to any one time layer is closed on its spatial three-cubes. Its dual in three dimensions is a one-cycle. A nonempty cycle on the sufficiently large spatial torus has at least four edges, since a graph of fewer edges here is a forest. Thus the central and the indicated boundary layers cost four faces each. On the other side, at least one further face is needed by closure on the temporal cube through a central face. If a component through a central face has size at least nine, a connected subset of exactly nine containing that face witnesses it. The bounded adjacency degree and (13) give the first error term of (12) after summing the possible central locations.

On the complementary event every component touching a central spatial face is separated from both boundary layers in the relative-cochain sense. Any selected component has fewer than nine faces and cannot wind round a long spatial torus. By extension by zero in time and lifting to the cover, it has at least six faces by §2. Moreover it has a primitive vanishing on both boundary layers. To check the only topological issue, the relative cohomology in degree two of $T^3\times I$ modulo its two ends is $H^1(T^3;\mathbb Z_N)$. The three periods are evaluations on the time intervals times the three fundamental spatial loops. If one is nonzero, every parallel translated cylinder has the same nonzero evaluation by closure and the zero boundary restriction. There must then be at least as many faces as the product of the other two spatial lengths, impossible here. Equivalently one can sum the temporal plaquette values along the two steps into a spatial one-cochain. Its derivative is the difference of the two boundary restrictions, hence zero. Its periods vanish by the cylinder count. Integrate this one-cochain to a periodic site function and use it to remove the final spatial gradient after temporal summation. These operations can all be made additive, so negation of the discrepancy negates the chosen primitive.

Select the sum of all the small components through central spatial faces. Exclude the event that any of them meets a ribbon of time-space plaquettes along a reference loop between time $t$ and one boundary. There are $O(L)$ ribbon positions. A connected set of six through such a position witnesses the event. Equation (13) gives the second term of (12). Only the **selected interior components** must avoid these ribbons. A boundary component alone need not pay for six faces.

Use the primitive of the selected sum to perform the same paired exchange as in §5. No exterior data change, since only interior links change. By Stokes the primitive has zero circulation on each reference loop, using the unused ribbon and the fixed boundary. Thus both recorded winding triples stay unchanged. All center-plaquette values at $t$ now match those of the opposite history, as do the reference circulations. Their remaining ratio is a spatially closed one-cochain with zero periods, hence a site-center gauge. The central $X_t$ observations have therefore been exchanged. For the orbit-only version allow arbitrary circulations, since the quotient removes them.

The good set, selected by component support, is invariant under the involution. Test any measurable function of $(X_t,\mathcal E_t,A_t)$ taking values in $[0,1]$ against the difference formed by taking the second history's $X_t$ in the first. The good pairs cancel exactly and the rest cost their probability. This proves (11), including uniformity over joint nonlinear tests. The estimate concerns an observation law and its exterior. It does not assert near-certain reconstruction of the central layer itself, which would contradict (8).

## 7. Recovering a pair of labels without knowing either absolute lift

Use an even time period of physical length $T$ and two observation layers at $t=0,\ell=T/2$. Choose the same spatial reference loops at the two times. Write $Q=\mathcal L(A_0,A_\ell)$ in the actual untwisted Wilson law. Only the joint law of these labels is needed. It can be recovered, in total variation, from the projective symbols on the two bands and three specified narrow ribbons with their fixed four-dimensional stencil collars.

Choose a Borel lift $u_e$ on every measured link. Along the spatial reference loops the sector of the actual winding trace is the sector in that lift plus the sum of the link-center exponents. The oriented boundary of the time interval times a reference loop is the later loop minus the earlier one. Thus in each direction

$$
          s_i(X_\ell)-s_i(X_0)=s_i(u_\ell)-s_i(u_0)
                         +\sum_{p\in [0,\ell]\times C_i} v_p
                              \pmod N .
 \tag{14}
$$

This uses only the Abelian center factor. There is no manipulation of the ordering of the non-Abelian matrices around the two loops. The right side has a projective approximation $\widehat\Delta$ with probability of any error at most

$$
                 \delta_L=C_N L^{\,2-\kappa_Nd_N+o(1)}
                       \longrightarrow0
 \tag{15}
$$

by §4. In these formulas take the orientations of the cylinders consistently. The reference trace phases of the selected lifts are well defined off a null set. The sector boundaries can themselves be assigned equivariantly.

Under the actual law, simultaneous application of any one $\Gamma$ transformation at every time leaves the action fixed and acts trivially on every projective symbol. It adds that element to both triples and fixes their difference. Thus $s(X_0)$ is **exactly uniform** given the projective symbols and the true difference. Integrate an independent uniform $\xi\in\Gamma$ and form the probability law

$$
    \widehat Q=\mathcal L\big((\Pi_0,\xi),
                         (\Pi_\ell,\xi+\widehat\Delta)\big).
 \tag{16}
$$

Equivalently average over the $N^3$ possible values deterministically. Coupling to the true difference gives $\|Q-\widehat Q\|_{\rm TV}\le\delta_L$. The independent label in (16) restores the common symmetry of the **law**. It is not a prediction of the hidden winding orientation of any individual input.

In particular the extra symbols on the ribbons never have to be supplied as a shared variable to both sides of the subsequent affinity calculation. Doing that would create a spurious common label. Formula (16) retains only the indicated two outputs.

## 8. Transfer spectra, including the neutral sector

Fix spatial sides, for example $2T,2T,2T$, and time circumference $T$ with the same shot. Let $P$ denote the actual law of the two thin central spatial layers, modulo site-center gauges as in §6, and $P_a^{\rm band}$ the law of the two complete bands of half-width one mesh. For any law $J$ of two variables with product reference measures use the square-root kernel $V_J=\sqrt{dJ/d(\mu\otimes\nu)}$ and the affinities

$$
       H_{k,g}(J)=\operatorname{Tr}\big[(V_J^*V_J)^k U_g\big],
                \qquad k=1,2,\ldots,\quad g\in\Gamma .
$$

Here $U_g$ applies the center shift on one side in the sign convention of [twisted purity §1](../twisted-purity.md#1-put-a-symmetry-on-just-one-join). It acts on the last label in (16) by addition and fixes the projective band. Use Haar pushforwards or marginal references with the same symmetry. The cyclic affinity increases under separate probability channels commuting with the center actions and changes by at most $2\sqrt{2k\,\delta}$ under total variation $\delta$. These facts follow by Cauchy after the common channels on $k$ copies and the $L^2$ distance of the square roots of the two product laws. The pushforward to site-center orbits makes no difference to the thin affinity, since the original density is constant on their products.

In particular

$$
      H_{k,g}(P)=\frac{Z_g(kT)}{Z(T)^k},\qquad
                  H_{k,g}(P_a^{\rm band})\le H_{k,g}(Q).
$$

The second inequality uses the **true** separate deterministic band observations, before reconstructing their law by (16). For the opposite inequality use the two separate kernels given by the actual conditional laws of each thin $X_t$ given its $A_t$. The error in total variation from applying them to $Q$ is at most $2\epsilon_L$. Indeed (11) allows replacement of the first $X_t$ keeping the entire opposite band. Apply the second (11) with the other $A$ retained and then contract under the first replacement kernel. Both kernels are equivariant under their own $\Gamma$ argument by the one-band marginal symmetry. Consequently

$$
  H_{k,g}(P_a^{\rm band})-2\sqrt{2k\delta_L}
       \le H_{k,g}(\widehat Q)
       \le H_{k,g}(P)+2\sqrt{4k\epsilon_L}+2\sqrt{2k\delta_L}.
 \tag{17}
$$

For the collapse of one native step assume the finite thermal trace bound of [stopped purity §2](../stopped-purity.md#2-thickening-both-slices-costs-little-on-the-exchanged-circle) at $T/4$ on the prescribed spatial torus. This follows for the admitted $SU(3)$ boxes under the reference pressure hypothesis. Use it as a separate input for other ranks. Equations (1)–(3) of [twisted purity](../twisted-purity.md#2-a-twisted-circle-and-a-uniform-spectral-limit) give

$$
       0\le H_{k,g}(P)-H_{k,g}(P_a^{\rm band})
          \le C k(a/T)(1+\log Z_{\rm Perron}(T/4)).
 \tag{18}
$$

The proof uses the unaltered positive transfer, the twist acting on the whole band, and the exchanged circle. It applies to every fixed finite center group. The trace bound is used after taking the power ratio. There is no lower bound placed on a twisted trace by itself. Using more generally a fixed number of native layers on either side costs that fixed multiple of $a/T$.

For clarity about the spectral conclusion, $V_{\widehat Q}^*V_{\widehat Q}$ commutes with the finite center action by simultaneous symmetry. Its eigenvalues $w'_{e,j}$, in decreasing order within each electric character $e$ and padded by zeros, are probabilities of total sum one. For the true transfer let $w_{e,j}$ be its thermal probabilities $\lambda_{e,j}^{T/a}/Z(T)$ in the same convention. Relations (17)–(18), followed by finite Fourier averaging over $g$, give convergence of all the power sums in each character. In fact

$$
               \boxed{\quad
       \sum_{e,j}|w'_{e,j}-w_{e,j}|\ \longrightarrow\ 0 .
                   \quad}
 \tag{19}
$$

To verify this without assuming a limiting spectrum in advance, the true probabilities satisfy
$\sum\sqrt{w_{e,j}}=Z_{\rm Perron}(T/2)/\sqrt{Z_{\rm Perron}(T)}\le C_T$.
The ordered tails over the finitely many sectors are uniformly small. Take a subsequence of coordinate limits of both lists. For $k\ge2$ the tails of the $k$-th powers are bounded by $(J+1)^{1-k}$ after the $J$-th entry of each list. Equal power sums imply equality of the limiting finite measures $\sum_j w_{e,j}^2\delta_{w_{e,j}}$ by polynomial approximation on $[0,1]$. Thus the positive entries and multiplicities agree. The true limiting list sums to one, so the approximate one does as well. A finite prefix followed by the two tails proves (19). This is the spectral argument of [stopped purity §4](../stopped-purity.md#4-spectral-convergence-and-the-test-to-perform) applied to a different measurement.

The zero-electric deficit, for example, is

$$
          d_0(T)=1-\frac{\sum_j w_{0,j}^2}
                                  {(\sum_j w_{0,j})^2}.
 \tag{20}
$$

Using the primed probabilities in (20) changes it by $o(1)$, since the genuine denominator before squaring is at least $1/N^3$ by the positive temporal twists. This is the **true neutral** purity. Taking the square root after simply forgetting the orientations of both raw slices in the untwisted law would in general give a different matrix. In combination with the twist-mixture probabilities in §4 this gives a projective measurement of the two inputs in [neutral bridge (6)](../neutral-bridge.md#4-real-measurements-and-a-split-estimate). The measurements use full probability laws of growing collections of links. No empirical sampling estimate, no nonperturbative smallness of (20), and no mass lower bound is claimed.

## 9. Two bands without any ribbon in the positive temporal-twist mixture

For a neutral measurement alone, there is a second protocol, using the equal-prior positive mixture over temporal twists and fixing the magnetic twist to zero. This uses precisely the same bare coefficient but a specified mixture of boundary conditions. Only projective data of the two three-layer bands need be retained from that mixture. This section does not replace the ordinary untwisted sample in §§7–8 by a different law without accounting for it.

Let $K_t$ be the original transfer through physical time $t$ before any change in vacuum energy. Denote by $P_0$ the center average on spatial slices and let $\bar K_t=P_0 K_t=K_t P_0$. On the quotient by $\Gamma$ with pushforward Haar this has a strictly positive symmetric kernel and exactly the neutral nonzero spectrum. In the mixture place all temporal twists in one of the blank gaps. The two central slices have density

$$
             K_\ell(x,y)\bar K_\ell(y,x)/N_0(T),\qquad
                   N_0(T)=\operatorname{Tr}\bar K_T .
$$

Averaging independently over the two orbit representatives gives the law $P^0$ of their orbits with density $\bar K_\ell(x,y)^2/N_0(T)$. The additional quotient by site-center gauges again preserves all affinities.

For the band law, let $dW_i$ denote the internal, unnormalized measure in the $i$-th band, including magnetic half-weights at its two ends $x_i^-,x_i^+$. With $g=\ell-2a$ the joint density is proportional to

$$
        dW_1 dW_2\, K_g(x_1^+,x_2^-)\bar K_g(x_2^+,x_1^-).
$$

Averaging all the links of just the first band by one common $\Gamma$ action makes the first gap kernel $\bar K_g$, preserves the other factors and leaves every observed projective symbol unchanged. Both gap kernels now depend only on the four endpoint orbits. Integrating a band's internal links and independently quotienting each of its endpoints gives its kernel $\bar K_{2a}$. Consequently the two projective bands are a product-channel image of the **four endpoint orbits** on the ordinary periodic path of the projected transfer. The channel in one band draws its internal links and endpoint representatives given their two orbits using $dW_i$ and then takes their projective values. There is no shared center orientation left in these two channels.

The four endpoint orbits are observations of the two thick bands of the projected transfer. Monotonicity and the proof of (18) for this positive projected kernel therefore give the lower estimate on $H_j$ of the two measured bands by $H_j(P^0)-O_{j,T}(a/T)$. Its top eigenvalue is the ordinary Perron value, and its normalized trace at $T/4$ is at most the ordinary one. No insertion with a negative action weight is needed.

For the upper estimate use the orbit version of (11) in the mixture. The twists are outside the two measured bands. Even if the two conditional copies have different twists, their internal action and every plaquette meeting a changed band link are ordinary. Inequality (13) on the connected nine-face witnesses now follows from (3) after averaging over the two actual one-line marginals. Thus the same two independent reverse kernels, now for the orbit observations, have total variation cost at most $C_N L^3 e^{-9c_N b+O_N(1+\log b)}$. Calling the measured pair law $Q_{\rm bands}^0$, the conclusion is

$$
 \boxed{\quad
     H_j(Q_{\rm bands}^0)-
         \frac{N_0(jT)}{N_0(T)^j}\longrightarrow0
         \quad(j=1,2,\ldots).
       \quad}
 \tag{21}
$$

In particular $1-H_2(Q_{\rm bands}^0)$ gives (20) to vanishing absolute error. The same ordered-list argument proves convergence in $\ell^1$ to the neutral thermal probabilities normalized within the sector. The mixture is essential to this simple interpretation. There is no inference that the neutral excited probabilities themselves are small.

At $SU(2)$ the errors in each fixed affinity in (17)–(18) are bounded by $L^{-(22/\pi^2-2)/2+o(1)}$ on (1). In (21) the error is bounded by $L^{-(33/\pi^2-3)/2+o(1)}$. These estimates compare **fixed powers** and are not rates in the reconstruction of an infinite ordered list. For $SU(3)$ the [single-slice result](../center-reconstruction.md#7-a-single-spatial-slice-suffices-for-its-own-plaquettes) permits using only the two projective central slices in the neutral mixture if its single-slice estimate is available there. To see the required extension, every witness in that local proof, including both neighboring time cubes, fits an ordinary unwrapped patch off the temporal twist. Equation (3) transfers its exponential cost before normalization by the mixture. The same argument applies to rectangles with all sides even and growing in native units. The resulting high-probability local lift gives the two orbits directly, without invoking (18).

## 10. A neutral purity measured by full twist sampling

Take the all-twist mixture of §4 at lengths $T,2T$ on the same spatial box. Orient the torus and write $k=(B_{01},B_{02},B_{03})$, $m=(B_{23},B_{31},B_{12})$, so that $\operatorname{Pf} B=k\cdot m\bmod N$. Let $p$ be coprime to $N$. Put $F=\Pr(m=0)$ and $S_p=\mathbb E z^{p k\cdot m}$. With the center convention of [neutral bridge §2](../neutral-bridge.md#2-a-positive-trace-in-every-time-orientation),

$$
    \mathcal Z_p(T)=N^{-3}\sum_B z^{p k\cdot m} Z(B)
                    =\sum_m Z_{m,-pm}(T),\qquad
    S_p/F=\mathcal Z_p(T)/N_0(T).
$$

The Fourier projection uses only the cyclic character sum, also at even $N$. One need not divide a cup square by two in the coefficient ring. Each selected electric trace is nonnegative, so $S_p\ge F\ge N^{-6}$ by the positive ordinary mixture and $Z(B)\le Z(0)$. Thus the following ratio is stable under vanishing absolute errors:

$$
       \frac{\mathcal Z_p(2T)}{\mathcal Z_p(T)^2}
           =(1-d_0(T))\,
                    \frac{S_p(2T)/F(2T)}{[S_p(T)/F(T)]^2}.
 \tag{22}
$$

Decode the six residues on the projective stencils for $S_p,F$. At length $T$ retain the subensemble with decoded $m=0$ for the projective bands of (21). Replacing the decoded magnetic event by the true event changes the band law by $O_N(L^{2-\kappa_Nd_N+o(1)})$ in total variation, since their symmetric difference has that probability and $F$ is bounded below. Formula (22) therefore gives the entire matched electric–magnetic purity from projective observations. For $SU(3)$ the existing criterion is an upper bound $1/20$ on **one minus** this ratio on an admitted physical box, not merely a large phase mean $S_p$.

## 11. Scope

For the fixed physical boxes just considered, (7)–(8) locate the rank-two threshold for recovering **all** signs of a prescribed set using full projective stencils. The ym-gap Codex analysis’s separate single-slice calculation distinguishes which stencils can be made thinner. Equation (10) obtains an arbitrarily accurate exterior prediction of a fixed polynomially normalized neutral reading at positive padding by a local center sum. Equations (19) and (21) are probability-law statements for measurements of full bands. Their extra trace hypothesis controls the effect of thickening; it is not a mass hypothesis. All these estimates retain the actual isotropic Wilson action at each cutoff. The existence and matching of the chosen physical trajectories, the smallness of the neutral deficit on some box, and the large-volume gap are independent questions. In particular the scalar survival in [the embedded-circle calculation](embedded-circle.md#13-the-first-neutral-response-that-survives-the-angular-average) remains compatible with these measurements.

## Appendix. Weighted influence as an alternative to the linear-range proof

Use the good event, radius, reference field and notation of [growing neighborhoods §§1–2](../projective-range.md). The equation numbers (33)–(42) refer to [center reconstruction §12](../center-reconstruction.md#12-arbitrary-powers-and-local-insertions). This calculation keeps the strong and weak decomposition. The main growing-range note gives a sharper radius by exchanging occupied components.

### Strong clusters

Keep the polymer definitions in (35)–(37). On the good event every strong cluster has diameter less than $5r$ in face adjacency. Otherwise start at some face $p$ of the cluster and take a shortest chain of incompatible strong polymers from one containing $p$ to one containing a face at distance at least $5r$. Stop at this first crossing. The union $D$ of the supports lies within distance $6r+1$ and is connected. Nonconsecutive members of the chain have disjoint support by shortestness. Summing (36) gives $S_D(A,v^*)\ge c |D|/4$.

Enlarge $D$ to $D'$ by adding all true discrepancy components of $v^*-v$ touching it in a face. They have size below $r$. The enlargement remains connected in the radius-$100r$ ball. By the last comparison of §2 of the growing-range note,

$$
  S_{D'}(A,v)\ge c |D|/4,\qquad
  S_{D'}(A,v)\ge c |D'\setminus D| .
$$

The maximum is at least $c|D'|/5$. This contradicts the good event.

On arbitrary input require both the radius-$40r$ consistency of §2 of the growing-range note and the above diameter bound for every strong cluster. These tests are local, since a connected union of supports reaching a forbidden shell contains a path to the first forbidden shell. On accepted inputs take all short compatible polymers as in (35). The preceding proof includes every true term on the good event. It imposes no smallness condition on the complete action of a four-dimensional ball.

### Weighted conditional influence

In (38) do not replace the per-vertex occupation bound by its maximum. Write $w_x$ for the activity of a weak polymer $x$. If conditional laws in a common domain are coupled as there, then

$$
      \delta_x\le w_x\min\left(1,\sum_{y\sim x}\delta_y\right).
$$

A neighbor in the enlarged graph has a face within $10r$ of any chosen face of $x$. The number of face locations in this range is $O(r^4)$, and the number of possible support-label pairs of size $m$ through a face is at most $C_N^m$. As every weak activity is at most $e^{-bc m}$ and $m\ge6$,

$$
      \sum_{y\sim x} w_y\le C_N r^4 e^{-6bc}=:\lambda,\qquad
      \sum_x w_x\le C_N V e^{-6bc}.
$$

At distance at least $j+1$ from the changed exterior one obtains $\delta_x\le w_x\lambda^j$ by induction. This applies to every prefix of the ordered vacancy identity. Thus truncating to graph radius $j$ has cost at most $C_N V e^{-6bc}\lambda^j$ in the logarithm, summing over all the conditional vacancies. A root probability exceeds $1-e^{-6bc}$ or equals it, so there is no further volume factor from passing to logarithms. The enlarged graph balls and their weights are determined within face radius $C r(1+j)$. The same summed disagreement bound covers any set of weak occupations whose entire $j$-neighborhood is used.

### Range in physical units

Take fixed physical periods and $L$ the shortest side in native units. Suppose $b=(11N/(12\pi^2)+o(1))\log L$. Then

$$
          6bc/\log L \ \longrightarrow\
          11N^2\sin^2(\pi/N)/(2\pi^2)\ \ge\ 22/\pi^2>2 .
$$

For $12\le r\le\sqrt L$, $\lambda\le L^{-\sigma}$ for any fixed $0<\sigma<22/\pi^2-2$ on the fine tail. Use $j=r$. Combining the omission bound (1) with the weighted influence bound gives an error bounded by

$$
             C_N V \exp[-c'_N r\log L]
$$

for the unnormalized projective measures relative to the untwisted partition function, and for bounded local marks as in (42), provided the right side is small. If $r=\lfloor\sqrt L/\log L\rfloor$, the error is $O(\exp(-c''_N\sqrt L))$ while the physical range is $O(1/\log^2 L)$. If $r=\lfloor\log L\rfloor$, the native range is only $O(\log^2 L)$ and the error is $O(\exp(-c''_N\log^2 L))$. The range increases with refinement. The finite-radius result at fixed requested power is still the separate statement in (33).

The six periods still select the sector. This estimate improves the precision of the action and center-conditioned measurements. The interaction among the continuous projective links is unchanged as a physical obstacle.
