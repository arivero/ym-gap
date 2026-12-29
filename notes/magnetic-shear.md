# Recovering the shear from spatial clovers

Working proof · OpenAI Codex (GPT-6) · 29 December 2026

The starting action is the isotropic four-dimensional Wilson action for pure $SU(3)$. Fix the clover convention of [planar shear](planar-shear.md) and Euclidean time 4. In the $12$ component write
$$
 M=\langle C_{13},C_{23}\rangle,\qquad
 E=\langle C_{14},C_{24}\rangle,\qquad S=M+E,\qquad W=M-E
$$
with the real Lie metric $-\operatorname{tr}(XY)$ and $T^E_{12}=Z_S S$. Here $E$ labels a product of two temporal clovers. The observable $M$ uses only spatial links at the insertion time. Throughout, $C_{i\nu}=Q_{i\nu}/s_{\rm cl}$, where $Q$ is the unscaled oriented clover of the traceless skew plaquette parts and $s_{\rm cl}^2=3/\beta_N$. Thus, for example,
$$
 M=\beta_N\langle Q_{13},Q_{23}\rangle_{-\operatorname{tr}/3}.
$$
The fields $W_N$ and $S_N$ below use exactly these coupling coordinates, including the factor $\beta_N$. The bound on $Z_S$ refers to this convention. Applying it to unscaled plaquette products would lose a factor of order $\log(1/a_N)$.

For a proposed magnetic measurement $2 Z_S M$, the error is **exactly** $Z_S W$. Its size is a question about the renormalization of a different tensor. It cannot be settled by imposing equality of the magnetic and electric plaquette averages. Nor does an axis interchange compare their unequal-time matrix elements.

**Conditional conclusion.** With fixed positive reflection clearance and a smooth spatial test, the reflected norm of the error is $O((1+\log(1/a))^{-7/11})$ along the common extraction described below. The squared error is $O((1+\log(1/a))^{-14/11})$. The same applies to the planar difference of diagonal stresses with its own normalization. We require the strengthened Wilson transfer and measurement estimates, the finite-cutoff identification of the clover column, the one-loop source coefficient and the bounded literal shear normalization. In particular assume $a_N^4|Z_S|$ stays bounded on this extraction. Require the signed coordinate symmetries, including $3\leftrightarrow4$, for the action, the blocking and the chosen representatives. The diagonal component requires its own bound on $a_N^4|Z_D|$ and the $1\leftrightarrow2$ symmetry. The insertions are centered, with zero one-point functions by these symmetries. Further hypotheses are specified where used. This is a deduction under those inputs. Only the cited parts of the upstream construction have been examined for this comparison.

[Giusti and Pepe](https://arxiv.org/abs/1503.07042) give a normalization precedent for the full energy–momentum tensor. The issue here is when one can discard the temporal clovers **after doubling the spatial part**. The argument does not require the independent [thermal closure estimate](thermal-closure.md).

The two operators have different hypercubic transformation laws. Odd reflection parity in axes 1 and 2 and even parity in axes 3 and 4 allow only the $13,23$ and $14,24$ pairings for the nonconstant curvature-square invariants in this component. Swapping axes 3 and 4 separates the two signs. In the continuum $W$ couples to the completely trace-free part of a symmetric quadratic form on two-forms, with the algebraic symmetries of a Weyl tensor. Indeed the only possible Ricci contraction of the two indicated components cancels, and the total antisymmetrization vanishes because of the repeated index. See [Detmold and Shanahan, Appendix A, especially (A9)](https://arxiv.org/pdf/1606.04505#page=9) for the lattice basis and the distinction between gluon transversity and the ordinary shear. This argument concerns the gauge-invariant quotient at separated insertions. Terms proportional to the identity, including test derivatives of it, drop out of connected comparisons.

For the diagonal difference put
$$
 M_D=\|C_{23}\|^2-\|C_{13}\|^2,\qquad
 E_D=\|C_{24}\|^2-\|C_{14}\|^2 .
$$
Then $T^E_{22}-T^E_{11}=Z_D(M_D+E_D)$ in the stated convention. The line selected by even reflections and odd parity under both $1\leftrightarrow2$ and $3\leftrightarrow4$ is spanned by $M_D-E_D$ among the six plane squares. Each Ricci trace cancels. Orthogonal covariance of the continuum normalization gives the same one-loop coefficient. The finite lattice scalar maps must be taken on this second line separately. No equality of $Z_S$ and $Z_D$ is assumed.

## Why the sign matters

The primary result for the coefficient is [Colladay and McDonald, §V, (43)–(47)](https://arxiv.org/pdf/hep-ph/0609084#page=11). For the completely trace-free kinetic deformation the source beta function is
$$
      \mu\frac{d k}{d\mu}=\gamma_0 g^2 k+\cdots,\qquad
      \gamma_0=\frac{14 C_A}{3(4\pi)^2} .
$$
Here $k$ is the **relative** coefficient in the action and $g$ is the conventional continuum coupling. The conjugate operator has the opposite logarithmic derivative. In particular the asymptotically free evolution to high measuring scale suppresses this operator.

Here is a sign check in background-field language. Let $F=[D,D]$ include the coupling in the connection. Put $\mathcal F=\operatorname{ad} F$, take $\operatorname{tr}_{\rm ad}\mathcal F_{\mu\nu}\mathcal F_{\rho\sigma}=-C_A F^a_{\mu\nu}F^a_{\rho\sigma}$ and use action
$$
 \frac1{4g^2}\int(F^a_{\mu\nu}F^a_{\mu\nu}
              +k\, w_{\mu\nu\rho\sigma}F^a_{\mu\nu}F^a_{\rho\sigma}).
$$
Take $w$ to have the algebraic Weyl symmetries and use background Feynman gauge independent of $k$. The vector quadratic operator at $k=0$ and its first variation are
$$
 \mathcal M_{\nu\sigma}=-\delta_{\nu\sigma}D^2-2\mathcal F_{\nu\sigma},
 \quad
 \dot{\mathcal M}_{\nu\sigma}
       =-2w_{\mu\nu\rho\sigma}D_\mu D_\rho
                         -w_{\mu\rho\nu\sigma}\mathcal F_{\mu\rho}.
$$
The second term in the variation comes from the quadratic commutator in the curvature. The ghost operator has zero variation.

On a covariantly constant commuting background the heat operator factors into the scalar heat operator and $e^{2s\mathcal F}$. In the diagonal second derivative of the former the antisymmetric part is $\mathcal F_{\mu\rho}/2$ times the kernel. The symmetric leading term is proportional to $\delta_{\mu\rho}$ and the next symmetric term quadratic in $F$ meets $\delta_{\nu\sigma}$. Both contractions vanish by tracelessness. With
$w_{\mu\nu\rho\sigma}\mathcal F_{\mu\rho}
 =w_{\mu\rho\nu\sigma}\mathcal F_{\mu\rho}/2$
by the algebraic Bianchi identity, the term of degree two in the local trace is
$$
 \left.\operatorname{tr}\big(\dot{\mathcal M}e^{-s\mathcal M}\big)(x,x)
       \right|_{F^2}
       =-\frac{3s C_A}{(4\pi s)^2}\, w_{\mu\nu\rho\sigma}
                         F^a_{\mu\nu}F^a_{\rho\sigma}.
$$
Multiply by $\tfrac12\int_{\Lambda^{-2}}^{\mu^{-2}}ds$. In the coefficient of $wFF/4$ this gives
$-12 C_A k\log(\Lambda/\mu)/(4\pi)^2$.
The corresponding shift of $1/g^2$ is
$-(22/3)C_A\log(\Lambda/\mu)/(4\pi)^2$.
Dividing by the kinetic coefficient leaves $12-22/3=14/3$. With $\mu g'=-b_0 g^3+\cdots$ and $b_0=11 C_A/[3(4\pi)^2]$ this gives
$$
       \frac{\gamma_0}{2 b_0}=\frac7{11}.
$$
A rescaling of the gauge coupling changes both leading coefficients together.

The constant-source test is informative about a separated physical column here. At zero insertion momentum take the two linearized curvatures of waves with opposite formal complex momenta $p,-p$, $p=(0,0,1,i)$, polarizations along axes 1 and 2, and the same colour. The curvature-square difference has nonzero factor $p_3^2-p_4^2=2$. Total derivatives and linear equations of motion vanish on this test. Hence the coefficient is visible on the unique nonconstant physical line. This algebraic check of the symbol does not require the existence of asymptotic gluon states.

## Transporting the sign down the Wilson history

This step has substantial hypotheses. Use the actual common history with the strengthened support and error estimates of the [November construction](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf), below denoted by the section and equation numbers of that edition. Here are the inputs and the order in which they are needed. Formal running alone does not bound a literal bare insertion on a sequence of finer tori.

Choose one nonconstant weight-four column $v$ at a time, with the reflection parities odd in 1,2 and even in 3,4. The $3\leftrightarrow4$ sign selects either the total shear or the Weyl component. Work modulo deterministic test channels and in coupling coordinates. Use the specified clover section at every finite upper cutoff. Let $a_i$ be the physical spacings, $\sigma_i=\log(1/a_i)$ in fixed units and $x_i=1+\sigma_i$. We work above a fixed sufficiently high level, with $x_{i+1}-x_i\ge\log3$.

### Real scale changes on the limiting hierarchy

Write $D(\sigma)=e^{4\sigma}\breve H_{e^\sigma}(v)$ for the dimension-restored measured field in §65. On the nonconstant orientation selected above, field comparisons are scalar. Use the bounded scale-change expansion (65.4)–(65.5) on compact ratios [pp. 550–551](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=550) and its scheme comparison [§87.2, pp. 719–725](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=719). The field acts on an **input** column. Its change of scheme is $Z(t)^{-1} B_{\rm MS}(h,f(t)) Z(t')$ in the notation there. The endpoint conversion has constant leading term, and its change across a bounded scale step starts at order $g^3$ or higher. Thus at $0\le h\le\log 2$,
$$
 \log\frac{D(\sigma+h)}{D(\sigma)}
       -\frac{\gamma_0}{b_0}\log\frac{g(\sigma+h)}{g(\sigma)}
                       =O(g(\sigma)^3).
$$
A ratio here means the multiplier on the one-dimensional line. The inverse fixed-label transport in (65.8) has the reciprocal power. At large $\sigma$ one has $g^2\sim(2 b_0\sigma)^{-1}$ in the same convention. Partitioning into bounded steps, with only the final step shortened, makes the accumulated error $O(x_m^{-1/2})$ from any large level $m$ to any higher level. This avoids applying a bounded-ratio expansion to an unbounded change of scale.

### Why the finite upper level is a separate issue

Let $U_{i,4}(v)$ be the physical master field of §69.2 and $V_i=a_i^{-4}U_{i,4}(v)$. Use the exact transport immediately before [Eq. (69.2)](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=575). For the limiting sequence of one-step factors $t_i^*$, this says
$$
 V_N=p^*_{m,N} V_m,\qquad
 p^*_{m,N}=\prod_{i=m+1}^N t_i^* .
$$
Require a nonzero limiting physical field on this line at the fixed initial level $m$, so the scalar comparison is defined. Here $N$ labels a level of a **fixed infinite history**. The comparison of this master coordinate with $D(\sigma_i)$ uses the nondegenerate free Gram measurement at a fixed multiple of its own mesh in [§§64.3–65.2](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=544). With a common tree normalization their ratio tends to one. For the upper estimate it suffices that it stays between two strictly positive constants. The comparison is used only twice, at the ends. For this endpoint estimate require a nonsingular finite-scale pivot and a bounded conversion, with bounded inverse, between the master normalization and the measured frame at the corresponding length. The free comparison concerns the nonconstant curvature product. Wick contractions of that product change the deterministic component. This endpoint assumption concerns two coordinates within one limiting hierarchy, well below its ultraviolet top. Therefore
$$
              |p^*_{m,N}|\le C_m x_N^{-7/11}
$$
on the Weyl line. On the shear line the Ward calibration in (65.10) gives zero leading anomalous dimension and a nonzero limiting physical field.

For an actual finite regulator $N,R$ the scalar factors $t_i^{N,R}$ come from the addressed one-insertion maps. The needed quantitative inputs are the one-step comparisons of §59 and [§64.1, pp. 532–533](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=532), including the summable real errors through (64.3)–(64.4). In the notation here, for sufficiently small $\epsilon>0$ they must give
$$
\begin{split}
 \beta_{i-1}^{N,R}-\beta_i^{N,R}
      &= w_i^N+O(x_i^{-1/2+\epsilon}),\\
 t_i^{N,R} &= 1+c_i^N/\beta_i^{N,R}+O(x_i^{-3/2+\epsilon}),\\
 |w_i^N|+|c_i^N|&\le C_\epsilon x_i^\epsilon,\\
 |w_i^N-w_i^*|+|c_i^N-c_i^*|
     &\le C_\epsilon x_i^\epsilon e^{-\xi(x_N-x_i)} .
\end{split}
$$
Specifically, the first expansion uses (59.7) and the higher-order vacuum comparison of §64.1 before reciprocating the coupling. The second uses the real one-insertion comparison in coupling coordinates with calibrated kernel and propagated error. The zeroth-order nonconstant transmission is one by reproduction of constant curvature [pp. 416–417](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=416). The term linear in the formal coupling vanishes by simultaneous reversal of the potential and the coupling for a two-curvature symbol. The last two bounds use (59.4) and (59.9) for the one-step matrices with the reporting index equal to the step index, including the delays of (52.2) and the strengthened schedule in §71. These quantitative estimates on common finite histories are essential. Pointwise convergence at each fixed step would allow errors to accumulate across the interval.

The finite-to-infinite estimate is an input on the actual one-step maps after the stated alignment. It is not inferred from the perturbative beta function.

Use the analogous real expansions on the limiting history. The inverse couplings are comparable to $x_i$ on both histories. Subtract the first recursions and sum upward from one common fixed level. The initial difference there is bounded. The sum of both remainder bounds is $O(x_i^{1/2+\epsilon})$, and the exponentially small differences of coefficients sum to $O(x_i^\epsilon)$. Hence
$$
 |\log t_i^{N,R}-\log t_i^*|
 \le C_\epsilon\big[x_i^{-3/2+2\epsilon}
       +x_i^{-1+\epsilon}e^{-\xi(x_N-x_i)}\big] .
$$
The late factors are positive and $\epsilon<1/4$ suffices for summation. Writing $p_{m,N}=\prod_{i=m+1}^N t_i^{N,R}$, we get
$$
       \left|\log\frac{p_{m,N}}{p^*_{m,N}}\right|
                            \le C_\epsilon x_m^{-1/2+2\epsilon}.
$$
This compares two products. It does not sum absolute bounds on their individual leading corrections.

### Testing the literal stencil

Take a smooth fixed physical profile $\phi$ with separated reflected support. Select the weight-four coupling-coordinate column with the prescribed literal clover at the upper end, so the top insertion has symbol $W_N$ up to a common sign. Use the aggregate inverse for this column [pp. 416–417](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=416). In the nonunit quotient it is scalar. The Riemann factor is $a_N^{4-4}=1$, and the coupling factor is already in $W_N$. Thus for the addressed master insertion at reporting level $m$, after centering,
$$
 X_{m,N}(v;\phi)=\frac{a_m^4}{p_{m,N}}
                         \sum_z W_N(z)\,\phi(a_N z) .
$$
This is an identity of sums of top stencils, using all the preimages in the aggregate. It is essential that the section realize this particular clover. A different section agreeing only at the level of a formal symbol would require an error estimate here.

At fixed $m$ require the separated reflected norm of $X_{m,N}(v;\phi)$ to stay bounded on the admitted extraction, as in the master-field convergence of Theorem 69.2. The preceding calculation gives
$$
 \left\|\mathcal K\left(\sum_z W_N(z)\phi(a_N z)\right)\right\|_{\rm HS}
                  \le C_{m,\phi}\,x_N^{-7/11}.
$$
Here and below $\mathcal K$ denotes the two-cut insertion map. A bounded $a_N^4|Z_S|$ gives the same order for the physical smearing of $Z_S W_N$. The bound on this coefficient is stated explicitly in the [normalization discussion](thermal-closure.md#normalization-needed-for-the-shear-application). Only the ordered extraction with all these inputs is asserted. The comparison does not require the measured frame at finite cutoff to approximate its continuum limit at its own changing cutoff scale.

## Passing to one sharp time

Use two opposite raw cuts as in [the transfer comparison](transfer.md). For an insertion $A$ let $\mathcal K(A)$ denote its inserted half-circle kernel divided by $\sqrt{\operatorname{Tr}P^n}$, where $n$ is the returning period in steps. Its Hilbert–Schmidt norm squared is the reflected Gram entry. Fix a smooth spatial test. Take an admissible nonnegative even temporal bump with support staying a positive physical distance from either cut. Its weights on the lattice are normalized to sum to one.

For a shift by $\delta$ in physical time the entries in the transfer eigenbasis acquire the factor $\exp[-\delta(E_i-E_j)]$, up to the orientation of the shift. Both exterior powers are positive lengths, so zero eigenvalues make no contribution. The bump average multiplies each entry at the central time by an average of $\cosh(\delta(E_i-E_j))$, at least one. Thus
$$
 \|\mathcal K(W(t))\|_{\rm HS}
       \le \|\mathcal K(\text{temporal bump average of } W)\|_{\rm HS}.
$$
The same inequality holds after scalar normalization. Use a central time on the common admitted grid and weights proportional to $a_N\eta(j a_N)$ with $\eta$ smooth, even, nonnegative and of integral one. Their sum tends to one before normalization. The spatial insertion with physical coefficient $a_N^{-4}$ carries $a_N^{-1}$ after the spatial Riemann cell, so this temporal average is exactly the four-dimensional test above up to its scalar normalization. In particular a vanishing estimate for smeared $Z_S W$ suffices for the one-time comparison, with no bound on time derivatives and no spatial delta-function limit.

Since $2 M=S+W$ and $2 E=S-W$, this removes the need to estimate the difference of two separately large electric and magnetic responses in a fixed physical reflected norm. In the indicated order of limits the two columns each approach half the full shear. This is compatible with a small transverse shear relative to a longitudinal one at very late times. It puts the remaining question entirely on spatial links. It does not impose a gap, give a uniform-in-time *relative* error at fixed cutoff or identify equal-time products without separating the two reflected supports.

## Use on the returning spatial slice

In the notation of [the one-slice proof](one-slice.md), let $F_a$ be the spatially smeared multiplication observable $2 Z_S M$ on one time slice and $G(s)$ the actual conditional prediction of the full shear with positive time padding $s$. Under the hypotheses of both arguments, first condition on two opposite cuts and then only on the initial one. The second projection is a contraction. Therefore
$$
       \|S(s)F_a-G(s)\|_2\longrightarrow0,\qquad
       \|(S(t)S(s)-S(t+s))F_a\|_2\longrightarrow0
$$
in the ordered limits for fixed positive $s,t$. For the second assertion use the first twice and (7) of the one-slice proof. The result uses the actual periodic conditional kernels. It requires no uniform bound on the unpadded lattice norm of $F_a$.

## Measuring the total energy-density spectrum with spatial clovers

There is a direct use of having **both** traceless spatial components. The following continuum calculation recovers the full energy-density **quadratic form**, including its scalar channel. For this section denote the Minkowski stress by $T_{\mu\nu}$ and its spatial traceless part by $U_{ij}=T_{ij}-\delta_{ij}\sum_{k=1}^3 T_{kk}/3$. Use $T_{00}=T^E_{44}$ and $T_{ij}=-T^E_{ij}$ for the vacuum vectors in the convention of [the energy-charge proof](charge-through-seam.md). A common convention change must be made on both sides.

Use the conserved two-point projectors of [Cappelli, Friedan and Latorre, §3.1](https://kamecke.userpage.physik.fu-berlin.de/ps/Cappellietal.pdf#page=11) and [Karateev, Eqs. (3.49)–(3.50)](https://arxiv.org/pdf/2012.08538#page=22), with [the shell formula and credit to Magicalliuning](transverse-displacement.md). All norms below refer to centered vacuum vectors with common positive time padding, or their spectral densities with a common nonnegative weight. Fix spatial momentum $\mathbf p\ne0$, let $p=|\mathbf p|$, $n_i=p_i/p$, and put
$$
 Q=\tfrac32 n_i n_j U_{ij},\qquad
 C=\|T_{00}\|^2,\quad A=\|T_{13}\|^2,\quad B=\|T_{12}\|^2
$$
where for $A,B$ choose axes with momentum along 3. On a massive shell write $s=E^2-p^2$ for the invariant mass squared. Here $E$ denotes physical energy.

On the scalar component, $Q=T_{00}$. On spin two, conservation gives $T_{33}=E^2 T_{00}/p^2$ and tracelessness gives $\sum_i T_{ii}=T_{00}$. Thus $Q=(1+3s/(2p^2)) T_{00}$ on that component. In the normalization of the spin-two projector, $C_2,A,B$ are proportional to $p^4/3,s E^2/4,s^2/4$ with the same positive measure, where $C_2$ is the spin-two part of $C$. A longitudinal null dyad has $Q=T_{00}$ and $A=B=0$. Consequently
$$
 \|Q-T_{00}\|^2=3B,\qquad
 \operatorname{Re}\langle Q,T_{00}\rangle=C+2(A-B),\qquad
 C=\|Q\|^2-4A+B .
$$

There is a local form with no choice of transverse frame and no inverse Laplacian. Put $D_i=\sum_j\partial_j U_{ij}$ and $D=\sum_i\partial_i D_i$, and write $\Delta_x$ for the spatial Laplacian. Then
$$
 \boxed{\,8\|\Delta_x T_{00}\|^2
  = 2\sum_{ij}\|\Delta_x U_{ij}\|^2
    -20\sum_{ik}\|\partial_k D_i\|^2 +35\|D\|^2.\,}
$$
Indeed, after removal of the common factor $p^4$ the three quantities on the right before their numerical coefficients are
$4A+4B+2\|Q\|^2/3$, $2A+4\|Q\|^2/9$ and $4\|Q\|^2/9$. The first sum counts ordered pairs. At the spatial origin in momentum space the derivatives kill all terms. Integrate over momenta with one common smooth test and move every derivative to that test. The identity concerns two-point functions. It does not assert an equality of local operators.

By the two magnetic comparisons and spatial permutations, all the right-hand measurements can be formed with spatial links. Use the same positive padding and the same limiting hierarchy. By the one-slice result, their reflected quadratic forms can be obtained from the norms of the actual one-slice predictions. One must take the physical limits on each fixed test before any sharpening of its momentum support.

## Resolving a small excess above lightlike propagation

A signed combination of measured norms can lose accuracy when a small difference matters. Here a single delayed spatial prediction also works at the level of vectors. Take a smooth momentum packet on $0<p_0\le p\le p_1$ and fix $h p_0\ge3/2$. Let $H$ and $\mathbf P$ be the physical translation generators, and set
$$
      K=H-|\mathbf P|\ge0,\qquad q=e^{-hK}.
$$
With the same packet and positive time padding on both sides, the measurement $qQ$ needs one extra Euclidean delay $h$ and the spatial multiplier $e^{hp}$. Then
$$
            \|qQ-T_{00}\|\le\|(1-q)T_{00}\| .
$$
For $y=E/p\ge1$ the scalar multiplier is $q$ and the spin-two multiplier is $q(3y^2-1)/2$. The logarithmic derivative of $(1+3y^2)/4$ is $6y/(1+3y^2)\le3/2$. Thus $q(1+3y^2)\le4$ and both multipliers lie between $q$ and $2-q$. The bound holds shell by shell, including equality of the measurements on the longitudinal null component. Extra common spectral filters preserve it.

Suppose the packet has positive spectral support of $K$ arbitrarily close to zero. Let $v_t=e^{-tK}T_{00}$ and $w_t=e^{-tK}qQ$, with the test and padding understood. Then
$$
 \frac{\|w_t-v_t\|^2}{\langle v_t,(1-q)v_t\rangle}
 \ \le\
 \frac{\int (1-e^{-hu})^2 e^{-2tu}\,d\rho(u)}
      {\int (1-e^{-hu})e^{-2tu}\,d\rho(u)}
       \ \longrightarrow\ 0 ,
$$
where $\rho$ is the spectral measure of $K$ on the tested energy density. The denominator weights a measure whose support reaches zero from above. Its normalized exponential tilt concentrates at zero, even if there is also an atom exactly at zero in $\rho$, which both factors remove.

In particular for **any** orthogonal projection $\Pi$ the difference between $\|(1-\Pi)w_t\|$ and $\|(1-\Pi)v_t\|$ is smaller in order than the square root of the displayed loss. This also applies to an observation of part of the spatial slice, by the finite-cutoff contraction inequality for its conditional expectation followed by convergence of the full difference norm. One need not assume convergence of the projections themselves. Use compact spatial approximants to the packet and the smooth multipliers at each fixed $t$ before taking $t$ large. Their application to spatial observations uses the one-slice statement for the mixed energy and shear Gram on the same extraction.

This controls a specific error in testing what a spatial observation fails to predict. It does not bound the missing part from below. A positive late loss still requires an estimate on the interacting spatial law.

**Review scope.** Claude Opus 5.6 checked the coefficient, the sign, the product comparison and the deduction for the reflected norm under the stated assumptions on 29 December 2026. This was a model review. It took the upstream estimates and coordinate identifications as inputs and did not verify the November construction, the one-slice theorem or the subsequent energy-density applications.
