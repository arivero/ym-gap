# One raw spatial slice suffices for the propagated stress

*Analytical working note · OpenAI Codex · December 2026 · [Scope and dependencies](README.md)*

The [main one-slice proof](../one-slice.md) gives the primary statement. This version includes sliding spectators and exterior measurements.

Derivation for the isotropic four-dimensional Wilson cube. The pressure input is the power saving of [diagonal-pressure, (2) and §§7–8](../diagonal-pressure.md). The continuum inputs are those of [seam-regularity, §§3–5](../seam-regularity.md) and [charge-through-seam, §§1–4](../charge-through-seam.md), including support, cell and phase hypotheses. For spatial shear spectators use the extension in [transverse-displacement, §3](../transverse-displacement.md). The new estimate below allows the far cut to be omitted altogether. No anisotropic box, vacuum replacement, or assumption about a gluon transversity exponent enters this first conclusion.

## 1. The probability and the two different projections

All physical lengths are lattice multiples at the original cutoff $a$ and returning period $R$. Write $L=R/2$. Let $P$ be the Perron-normalized Wilson transfer in Markov representation on the physical spatial slices, $p_t$ its transition density relative to the stationary probability $\pi$ for $t/a$ steps, $Z(t)=\operatorname{Tr}P^{t/a}$ and $g(t)=\log Z(t)$. These take **physical** time arguments. Use the actual periodic law $\omega$ on the cube, with all flux sectors, bare coupling and scalar factors fixed. Its marginal on the raw spatial layer is

$$
 m_R(dx)=p_R(x,x)\pi(dx)/Z(R).
$$

All projection norms refer to this periodic probability. In particular $m_R$ need not approach $\pi$ in total variation. On the full layer one may use gauge-invariant functions of the raw links. The transfer includes endpoint gauge averaging. The positive-power kernels are symmetric and nonnegative. They are pointwise positive for positive times in the finite calculation.

Let $F$ be any gauge-invariant cylinder strictly inside $(0,L)$, possibly complex. Define $C F=\mathbb E_\omega[F\mid X_0]$ and $D F=\mathbb E_\omega[F\mid X_0,X_L]$. For complex tests $\Theta$ includes conjugation and reflection in the initial slice. Markov separation of the two arcs and reflection identify

$$
 \langle DF,DG\rangle_\omega=\omega((\Theta F)G),\qquad
 \|DF\|_2^2-\|CF\|_2^2=\|DF-CF\|_2^2\ge0.                       \tag{1}
$$

This compares nested **observations**. It does not claim that one raw slice already separates the two open halves of a finite periodic Wilson path.

To represent the smaller form draw $x\sim m_R$ and two conditionally independent *full periodic paths* of the original length R given $X_0=x$. Keep the near forward arc of the first, and the time reverse of the near forward arc of the second, joining the identical raw $x$ only once. Time reversal of the second arc here describes its placement at negative times, including inversion of its temporal links. Call the resulting two-sided law $Q$. It can be restricted to any strip adjoining zero of total length at most R. The marginal of either side alone is exactly the original marginal with its indicated orientation. For fixed near cylinders on the indicated halves,

$$
 Q((\Theta F)G)=\langle CF,CG\rangle_\omega.                       \tag{2}
$$

The expectation in (2) includes possible disconnected terms. The difference of (1) and (2) is a positive form. All deterministic spatial translations preserve $Q$.

## 2. A half-box comparison with no inverse kernel

Take two lattice lengths $b,c$ satisfying $b+c=L$, both of order R, for example $b,c\in[R/5,3R/10]$ for sufficiently large R. Arrange b and c on the fixed physical grid required for the finite list of placements, by rounding near $R/4$ on that grid and taking the complement in L. The original alignment assumes L is on the grid. In fact it suffices to take b on the finer lattice if the reflection-cell margins admit the reflected placements. Use reflection $\Theta_b$ through b, the far end of $(-c,b)$ on the original cube. The other fixed slice of this reflection is $-c$. The factor of two in the mesh condition is only for L. No divisibility of $R/a$ by four is necessary.

For a bounded cylinder H strictly inside $(-c,b)$, allow support on and through the common slice zero. Denote by $V_L(H)(u,v)$ the unnormalized open kernel from $u=X_{-c}$ to $v=X_b$ in the Markov representation, with insertion H and total propagation time L. Half spatial plaquette weights at u and v are understood before the Perron transform. Then

$$
 \|V_L(|H|)\|_{\rm HS}^2=Z(R)\,\omega(|H|\Theta_b|H|).
$$

Inside the positive open integration for $V_L$ write $x=X_0$. Closing the two independent arcs conditional on x and including $m_R$ multiplies the open integrand by

$$
        \frac{p_{R-c}(u,x)p_{R-b}(x,v)}{Z(R)\,p_R(x,x)} .         \tag{3}
$$

Indeed the unweighted open factors for the two arcs are $p_c(u,x)$ and $p_b(x,v)$. Each conditional return divides by $p_R(x,x)$, and the initial law supplies one factor back. This identity remains true for a cylinder that cannot be split into one factor on each side.

By kernel Cauchy–Schwarz at time $R-c$ split into $R/2-c$ and $R/2$,

$$
 p_{R-c}(u,x)\le\sqrt{p_{R-2c}(u,u)p_R(x,x)} .
$$

Use the second such inequality with b and v. The inverse diagonal in (3) cancels. Pair $V_L(|H|)$ with the two diagonal square roots, whose $L^2(\pi)$ norms are exactly $\sqrt{Z(R-2c)}$ and $\sqrt{Z(R-2b)}$. It follows that

$$
 |Q H|\le e^{b_R}\,[\omega(|H|\Theta_b |H|)]^{1/2},\qquad
 b_R=\tfrac12[g(R-2b)+g(R-2c)-g(R)].                              \tag{4}
$$

In the equal case $b_R=[2g(R/2)-g(R)]/2$, half the actual log purity cost. The unequal formula uses $R-2b=2c$ and $R-2c=2b$. It is nonnegative by trace monotonicity. By diagonal-pressure (6),(16) applied to the two comparable times on the returning spatial torus, $\limsup_{a\downarrow0} b_R=O(R^{3-\alpha})$ for fixed reference units and the stated assumptions. Only

$$
     \limsup_{R\to\infty}\limsup_{a\downarrow0} b_R/R^3=0           \tag{5}
$$

will be needed. No thermodynamic limit is taken before the mesh limit. The earlier order-$R^3$ fixed-time estimate by itself does not establish (5).

## 3. The cell packing and the local charge

Let $A=\prod_{\ell=1}^p A_\ell$ be a fixed finite cluster of real bounded factors, possibly straddling zero. Use the same common reflection cells, signed stencil bounds, fixed support diameters and clearances as in seam-regularity §§3–5. In particular every factor and every reflected copy occupies its own cell on the original cube, and an entire signed difference of the distinguished insertion may be one such factor. Write $z_\ell$ for its ordinary cell seminorm bound covering all placements and reflections, and $B$ for a bound on $\prod_\ell\|A_\ell\|_\infty$. At each fixed list and fixed bounded matching level, pack $N\ge c_A R^3$ translates by whole spatial cells, with all occupied cells and their reflected images disjoint. The near strip and reflected strip are a macroscopic time apart. No estimate uniform in a list of growing cardinality is used.

For $H=\exp(\lambda\sum_x A_x)$ with $\lambda>0$, Jensen, (4) and translation invariance give

$$
 \lambda N QA\le b_R+\tfrac12\log\omega
             \left(\exp\left[\lambda\sum_x(A_x+\Theta_b A_x)\right]\right).
$$

The absolute values in (4) are absent because H is positive. In the chessboard expansion the constant term costs one, one signed linear copy costs at most $\lambda\prod z_\ell$, and each higher power at a single translate costs at most $(\lambda B)^v/v!$. Multiplication of these bounds for all $2N$ copies is precisely the ordinary disjoint-cell bound of the original Wilson law. It follows, also using $-A$, that

$$
 |Q A|\le\prod z_\ell+\frac{b_R}{\lambda N}
                         +\frac{e^{\lambda B}-1-\lambda B}{\lambda}.
                                                                    \tag{6}
$$

First take the ordered upper limits and then $\lambda\downarrow0$ with B fixed. This recovers the *original* cell constant for Q. Complex sesquilinear formulas can use a real basis of the stress labels followed by linear extension. No signed seminorm is applied to an absolute value of a differentiated stress.

For completeness the remaining use of the charge proof has these dependencies.

1. For a countable family of separated, positive-time literal stress words, including the empty word, (1)–(2) and the original separated Gram convergence realize any subsequential limit of the Q forms by a positive contraction $\mathcal B$ on their physical reflection space. Extract on the countable grid union after including any fixed list under consideration. This is the unselected physical space, with no assertion of a unique vacuum. For every fixed finite linear combination the bound is by the same original Gram. Equalities with the empty word follow from the unchanged half-marginal.
2. In [seam-regularity §5](../seam-regularity.md#5-smooth-matching-through-time-zero) replace the bounded cluster estimate (4) there by (6) here after limits. The distinguished time stencil may cross zero. The stitched field there consists of the same kinds of raw spatial and temporal links, with a single shared spatial slice and no singular constraint on two copies of that slice. For fixed stencil spacing choose the bounded approximations so each *individual term* avoids crossing zero, as all stencil evaluation times are nonzero. Apply (6) to the entire signed difference before identifying the separate terms. The original signed approximation error is at most $2^q\epsilon^{-q}\eta_{k,l}$ at order q and fixed stencil step $\epsilon$. For the limit of each term use the contraction (1) and the original separated word norms. Let k grow only after the two physical limits and the removal of the small tilt. The literal difference has the original uniform cell estimate of Theorem 29.2 and Remark 29.3 for every fixed order. The resulting bounded differences across zero match the two one-sided jets by the argument of that section. The offset avoidance and alignment apply with the reflection at b since $2b$ is on the physical grid for the finite stencil. Uniformity in the variable spatial point is needed only in the limiting bound on the derivative, not in the packing count before the limits.
3. For one left and one right spectator with heat vectors $v_r,v_s$ the three-point crossing of $T^E_{44}$ then gives

$$
 \langle H v_r,\mathcal B v_s\rangle=\langle v_r,\mathcal B H v_s\rangle .
$$

Here H denotes the physical time generator. This is [charge-through-seam §§1–4](../charge-through-seam.md), using its local commutator, energy bands and extrapolation at finitely many times shrinking with the spatial charge cutoff. Those limits occur on the continuum vectors after the pressure comparison. The error bound in the extrapolation uses precisely the spatially uniform fixed-order jets from item 2. Hence $\langle v_r,\mathcal B v_s\rangle$ depends only on $r+s$ at fixed spatial positions. The two-point crossing through zero and the exact one-sided marginal identify its value with the original pairing. This also applies to the real spatial tensor spectators by [transverse-displacement §3](../transverse-displacement.md#3-the-planar-polarization-and-the-sign-on-the-remaining-axis), since the crossing charge remains $T^E_{44}$. The one-insertion and separated multi-label bounds for those spectators are part of the assumptions. No identity for an arbitrary field algebra follows solely from (6).

Consequently for a fixed linear combination F of such positively padded stress readings,

$$
  \boxed{\quad\limsup_R\limsup_a\|DF-CF\|_2^2=0.\quad}             \tag{7}
$$

Indeed any nonzero subsequential upper value could be included in the extraction, contradicting the preceding equality of Gram matrices. This proves independence of the *increment in prediction norm* from the extra antipodal observation in the physical limits. No conclusion that the whole pair of raw slices becomes independent is needed or implied.

A scalar subtraction commutes with both projections. For a connected Gram, subtract $\overline{\omega F}\omega G$ from both (1) and (2) at the same regulator. An off-diagonal shear has zero mean by a spatial reflection and translation, likewise each spatially smeared linear combination. In a phase the one-point stress is proportional to the invariant tensor. For an energy density, centering by a single unselected mean can leave the variance of phase means. A time difference of the same translated label eliminates that constant separately in every phase. This distinction matters for inferring an energy edge. The passage from supported averaged data to individual selected phases retains the original full-support and continuity hypotheses.

## 4. Propagation by the actual conditional transition of one slice

On $L^2(m_R)$ set

$$
 (\mathcal S_t f)(x)=\mathbb E_\omega[f(X_t)\mid X_0=x]
      = \int p_t(x,y)p_{R-t}(y,x)f(y)\,\pi(dy)/p_R(x,x).
$$

This is a self-adjoint Markov contraction. It is also positive semidefinite by the Schur product of the two positive kernels. It does not generally compose at fixed cutoff. It uses no unknown nonperiodic law to define the conditional probability.

For a fixed shear or energy-density reading at a fixed positive placement s, let $G_s(x)$ be its conditional mean at the origin. Choose $t>0$ with $s+t$ fixed. The translated reading at $s+t$ belongs to the interior of the half starting at t. Condition it first on the two cuts at $t,t+L$. The raw layer at zero lies in their exterior. Conditional independence gives the same projection to $X_0$ when this two-cut prediction replaces the reading. By (7) the two-cut prediction differs in squared norm by an amount tending to zero from $G_s(X_t)$. Thus

$$
 \limsup_R\limsup_a\|\mathcal S_tG_s-G_{s+t}\|_{L^2(m_R)}=0.       \tag{8}
$$

This also holds for finite linear combinations of independently padded readings. It is a statement on propagated states of the actual periodic law. By telescoping with Markov contractions it holds for any fixed finite sequence of admissible times, before passing to any large-depth limit. For example, with $G_s$ a centered filtered preparation and $d\rho_s$ its physical energy measure including the padding,

$$
 \langle G_s,q(\mathcal S_h)G_s\rangle_{m_R}
 \ \longrightarrow\ \int q(e^{-hE})\,d\rho_s(E)
$$

in the ordered sense for every polynomial q and then every continuous q on $[0,1]$. This follows from (7) for the limiting pairings with $G_{s+jh}$. In particular the single-pair Dirichlet cost

$$
 \tfrac12\mathbb E_\omega|G_s(X_h)-G_s(X_0)|^2
       \ \longrightarrow\ \int (1-e^{-hE})\,d\rho_s(E)
$$

contains no auxiliary simulation generator. None of these equalities needs a positive spectral gap. The right side may be positive at every fixed s and tend to zero relative to the norm at late s.

### If the complementary clover is suppressed

Let $M$ and $N$ denote the purely spatial and electric clovers in the literal off-diagonal stress $T^E_{12}=Z_S(M+N)$, with the normalization of [planar-shear (1)](../planar-shear.md). Write $W=Z_S(M-N)$. Fix a smooth spatial profile. Suppose the reflected pairing of the same W profile averaged independently in the two reflected positions with one symmetric nonnegative unit-mass time mollifier tends to zero in the ordered limits. Require all supports strictly inside their respective halves. A comparison stated with coefficient $a^{-4}$ in place of $Z_S$ requires the separate boundedness of $a^4 Z_S$. A comparison only of W against T does not give the needed Gram bound for W.

On the fixed spatial profile take the literal translated lattice strip with both magnetic halves, containing the entire insertion. In the transfer eigenbasis moving its placement by $\delta$ multiplies the corresponding inserted half-kernel entry by $e^{-\delta(E_i-E_j)}$, with physical energies and positive exterior powers removing null eigenvalues. The symmetric average therefore multiplies it by an average of $\cosh(\delta(E_i-E_j))\ge1$. The sharp-time two-cut norm cannot exceed the averaged two-cut norm. The same vanishing bound passes to the one-cut norm by (1). Admit symmetric grid approximations with the required smooth separated convergence, and fix positive padding before the limits. No coincident-time bare variance is bounded by this argument.

Now $F_a=2Z_S M$ with the fixed spatial profile is a gauge-invariant multiplication observable of a **single raw spatial layer**. Its prediction at s is exactly $\mathcal S_s F_a$, so

$$
 \|\mathcal S_s F_a-G_s\|_{L^2(m_R)}\ \longrightarrow 0,\qquad
 \|(\mathcal S_t\mathcal S_s-\mathcal S_{s+t})F_a\|_{L^2(m_R)}
                  \ \longrightarrow 0.                          \tag{9}
$$

Both limits are ordered. They are unchanged by signed spatial rotations of the off-diagonal pair. This step uses W suppression, whereas (7) and (8) did not. The potential divergence of $\|F_a\|_2$ is immaterial for (9). It would prevent inferring an error bound on growing powers or removing the first positive padding. A single-momentum limit, if wanted, is taken by smooth spatial packets only after the physical limits at each fixed geometry and time.

The new conclusion removes exact dependence on the far slice from the limiting stress *prediction*. It neither proves locality of the one-slice function in space nor a positive loss after subtraction of the lightlike kinematic term in [the angular calculation](angular-payment.md).

## 5. Extension to words with distinct Euclidean times

This extension requires the ordinary hypotheses for each of the finitely many labels and product placements used. In detail, assume the separated reflected Gram convergence and cell estimates including the bounded approximations and the common-grid difference estimates of §3, the one-insertion energy-band bound of charge-through-seam (3) and the identified real-time Wightman word domain for these labels. Require the local $T_{00}$ commutator on the word domain implementing the derivative of the complete product, and the same small vacuum charge estimate as in charge-through-seam (2) at any fixed energy power. One may stay with the same finite collection of real reflection-even stress components, taking each word at pairwise distinct times. No coincident products of unsmeared fields are needed.

Let $F$ be a word with insertions $O_i(s_i,\mathbf x_i)$ for $0<s_1<\cdots<s_m$, and denote its physical state by $v_F$. The slab and heat placement convention gives

$$
 v_F=e^{-s_1H}O_1 e^{-(s_2-s_1)H}O_2\cdots
                        e^{-(s_m-s_{m-1})H}O_m\Omega ,
$$

as an energy-band expansion. Write $F-t$ for the word with all times reduced by $0<t<s_1/2$. Here and below a generic $O_i$ inside this vector formula denotes its real-time point blocks at the stated spatial position.

**Multiple-letter smearing.** For a joint Schwartz test $f$ of the m real spacetime variables the smeared word $A(f)$ obeys

$$
 \|(1+H)^b A(f)u\|
      \le C_{m,b}\,\mathfrak p_N(f)\,\|(1+H)^{b'}u\|              \tag{10}
$$

for some fixed seminorm and finite $b'$. To see this, insert energy bands of width one on every interval including the two ends of the word. For bands $j_1,\ldots,j_{m+1}$ integration by parts in each real time gives a block-path bound

$$
 C_N\mathfrak p_N(f)\prod_{i=1}^{m}
       (1+j_i+j_{i+1})^{K_i}(1+|j_i-j_{i+1}|)^{-N}.
$$

Indeed when the phases of the band origins have been removed the remaining time generators in each leg have norm at most one. Set $b'=b+\sum K_i$. Bound each intermediate energy weight by the final one times a product of $1+|j_i-j_{i+1}|$ over the intervening steps. For large N convolution of the remaining summable differences gives (10), also with any intervening positive heat factors of norm at most one. Approximating a joint test by finite sums of tensor products uses the same fixed bounds. In particular compact tests can be treated by products supported in a slightly larger common compact box, keeping the charge plateau large enough throughout. Identification with the real-time words uses the boundary argument of charge-through-seam §2.

Choose real Fourier transfer variables $p_i$ in the convention in which the spectral momentum of the suffix starting at i is $k_i=\sum_{\ell=i}^m p_\ell$ when the rightmost state is vacuum. These $k_i$ lie in the closed future cone by the spectrum condition. In the Fourier transform of the joint test take the product of the spatial translation phases and

$$
 \prod_{i=1}^m e^{-\tau_i k_i^0}\chi(k_i),\qquad
 \tau_1=s_1-t,\quad \tau_i=s_i-s_{i-1}\quad (i>1),
$$

where $\chi$ equals one on the future cone and vanishes for $k^0<-1$ or $|\mathbf k|>2(k^0+2)$, with smooth polynomially bounded derivatives. The triangular change of variables is invertible and the $\tau_i$ stay uniformly positive, so these are uniformly Schwartz functions of all variables. The band expansion and slab placement give $A_t\Omega=v_{F-t}$, where $A_t$ denotes this smearing. In particular $e^{-tH}v_{F-t}=v_F$ and its high-energy input tail has a common exponential bound from the first heat gap.

**The charge limit and crossing.** Repeat charge-through-seam §3 with $A_t$ in place of its singleton. Cut off each real coordinate in the charge plateau. All seminorms needed in (10), also after taking a total time derivative, cost an error smaller than any power of the spatial inner radius $P$. The exact compact commutator acts by $H$ on the whole vacuum word, by linearity and continuity of the product action. For $a_P=P^{-\epsilon}$, $\delta=a_P^2$ and $t=l a_P$ take $\epsilon$ small enough for the new $b'$ in (10). The vacuum contribution $A_t Q_{P,\delta}\Omega$ then tends to zero by the assumed vacuum charge bound. Removing the time smearing of the charge between heat gaps costs $O(P^6t^{-K-1}(\delta/t)^N)$ as before by the exponential tail of $v_{F-t}$. The charge is a singleton with its own fixed band power K. Choosing $N$ sufficiently large proves

$$
    \int c_P(\mathbf x)\,\psi_{O(t,\mathbf x)F}\,d^3x
                          \longrightarrow H v_F .
$$

Here $O=T^E_{44}$. All these steps take place after the ordered physical limits.

Apply the same argument to the other spectator word. The regularity of §3 holds with finitely many additional separated spectators. The extrapolation of charge-through-seam §4 gives

$$
     \langle H v_F,\mathcal B v_G\rangle
         =\langle v_F,\mathcal B H v_G\rangle .                    \tag{11}
$$

For an empty side this also follows from the unchanged half-marginal on the specified words. No assertion that $\mathcal B$ preserves the domain of H is required.

## 6. Sliding the spectators across the joining slice

First consider $S=T^E_{12}$ at positive distance s and $S$ reflected at distance r. The same proof permits $T^E_{44}$ as either spectator. The *additional* charge field is always $O=T^E_{44}$. It implements translations of each spectator. In particular with one shear and one density in the same word its commutator differentiates their common time translation, with no derivative of a label. For the two-letter word at $s_1<s_2$ in §5 the spectral multiplier is explicitly

$$
 e^{-(s_1-t)(p_1^0+p_2^0)} e^{-(s_2-s_1)p_2^0}
                      \chi(p_1+p_2)\chi(p_2)
$$

times spatial phases. For a single shear spectator the same formula has just the first factor with $p_2=0$. Thus the charge estimate needs the polynomial band bound for the shear, but the small vacuum charge estimate only for $O$. Neither the stress charge of the shear itself nor its sharp-time Hilbert norm is assumed.

Let $F(r,s)$ be the two-sided limiting Q pairing, with spatial positions held fixed. In the interior $\partial_r F=\partial_s F$ by (11), so $F(r,s)=f(r+s)$ with $f(v)=F(v/2,v/2)$ continuous for every $v>0$. To identify $f(v)$, keep the other spectator at $s=v$ and send $r$ down to zero. Then $F(r,v)=f(r+v)\to f(v)$ by **interior** continuity of f. The one-variable crossing from §3, with that other spectator fixed, equates this limit to the one from both insertions on the same side. There the marginal is the original moment. Hence $f(v)$ equals the original pairing at separation v. This use of continuity does not require the two sides to be analytic continuations of one another.

Here is the corresponding argument for arbitrary separated words. For the fixed labels and positions consider the limiting Q correlation $\mathcal Q(\mathbf t)$ at strictly ordered times $t_1<\cdots<t_m$ with none equal to zero. On any one component with fixed signs of all times this is continuous in the interior, since its two reflection-space vectors vary continuously with the positive heat gaps. The derivative in the common translation direction $\mathbf 1$ vanishes by (11). Indeed increasing all times by u shortens the left word's distance to the join, giving $+H$ on its vector, and lengthens the right distance, giving $-H$ on the other vector. Signs are fixed during that displacement. The grid calculation extends to interior positions by the same smooth heat vectors, including their time derivatives. Consequently the value is constant along each connected segment of $\mathbf t+u\mathbf1$ on which the signs remain fixed.

At a crossing set the crossing time to zero, with the other times $\mathbf v$ fixed and nonzero. Choose $d>0$ smaller than a quarter of all other distances to zero and all time separations. Suppress the fixed ordering in writing $(t,\mathbf v)$. For $0<\epsilon<d$, the common shifts $+d$ for the right limit and $-d$ for the left limit stay entirely within their respective components. Thus

$$
 \begin{split}
 \lim_{\epsilon\downarrow0}\mathcal Q(\epsilon,\mathbf v)
   &=\lim_{\epsilon\downarrow0}\mathcal Q(\epsilon+d,\mathbf v+d\mathbf1)
       =\mathcal Q(d,\mathbf v+d\mathbf1),\\
 \lim_{\epsilon\downarrow0}\mathcal Q(-\epsilon,\mathbf v)
   &=\lim_{\epsilon\downarrow0}\mathcal Q(-\epsilon-d,\mathbf v-d\mathbf1)
       =\mathcal Q(-d,\mathbf v-d\mathbf1).
 \end{split}                                                     \tag{12}
$$

The last equalities use only interior continuity. The left sides are equal by the **single-insertion** crossing of §3 with all other spectators fixed. This proves that the two adjacent constant segments of the common translation line agree. At fixed grid-union placements take $d,\epsilon$ in that union and extend inside the open components by continuity. The argument does not require uniform energy estimates on vectors with a spectator approaching zero while the other times move.

Only finitely many crossings are needed to put all points strictly on the positive side. There the glued probability has the original marginal exactly. Translation invariance of the original moment gives the value at the initial configuration. This proves (7) for separated words and (8) on their propagated states, subject to the multi-label hypotheses in §5. No uniqueness theorem from smooth jets alone is being used. There is no extension here to arbitrary regulator-dependent fields or to products of coincident point observables.

## 7. A whole exterior and a compact interval of placements

There is a useful uniformity for a single fixed reading, or any finite list of such readings. Let $\mathcal E$ be the full exterior of the open positive half on the original cube, with both boundary layers included. Conditional expectation onto $\mathcal E$ equals D for an interior cylinder. Thus

$$
 \sup_{\substack{Y\in L^2(\mathcal E)\\\|Y\|_2\le1}}
     |\langle F-CF,Y\rangle|=\|DF-CF\|_2 .
$$

The vanishing in (7) holds against all these tests simultaneously, even if they depend on the regulator. Similarly it holds for the gain of adding any part of the exterior to $X_0$. This statement is directional. It does not bound conditional expectations on a second plane which intersects the interior.

For the literal translated stress, take a compact interval of physical placements strictly inside the positive half with positive padding on the large-period tails. The convergence in (7) holds also for the supremum of the norm difference over its native mesh positions. Use the same raw translated stencil throughout. To see the required continuity first enclose this interval with slack inside an interval with fixed admissible endpoints $s_-,s_+$. Write the inserted half kernel divided by $\sqrt{Z(R)}$ in the transfer eigenbasis. The insertion can be enclosed in a fixed strip and translated. For an entry in row i and column j, translating by $\delta$ multiplies it by $\exp[-\delta(E_i-E_j)]$, where the energies are in physical units. Null rows and columns vanish by the two positive exterior powers. For each interior position uniformly padded away from $s_\pm$, the q-th derivative of this interpolation is bounded in Hilbert–Schmidt norm by a constant depending on q and the padding times the sum of the two endpoint norms. Indeed $|x|^q e^{-d|x|}$ is bounded at fixed $d>0$, and one compares an entry to the left or right endpoint according to the sign of the energy difference. For $q=1$ the same Lipschitz estimate holds on the native positions for D in its fixed two-cut $L^2$ law. Projection onto $X_0$ is fixed, so the estimate passes to C and to $D-C$. The endpoint norms are bounded on the admitted tails by the separated estimates. Use (7) on an arbitrarily fine finite net of fixed admissible placements first. The Lipschitz constant is independent of the net. This proves the uniform claim. It also shows convergence for finite differences of any fixed time order, by comparing the stencil first to one at small fixed grid separation with the next derivative bound, then letting that separation tend to zero.

With the same hypotheses on the averaged complementary shear in (9), if needed use a fixed mollifier at each of the two enclosing placements to bound the sharp norm at both. Log convexity of the squared Hilbert–Schmidt norm then bounds the entire interval for the unwanted stencil. These arguments use separated positive-time estimates only. No constant has been obtained uniformly to zero padding or to unbounded physical depth.
