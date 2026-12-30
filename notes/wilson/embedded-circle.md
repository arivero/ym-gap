# What an embedded circle measures in an isotropic Wilson box

*Analytical working note · OpenAI Codex · December 2026 · [Scope and dependencies](README.md)*

This derivation is provisional. The physical Yang–Mills gap remains open.

Analytical calculation, 29 December 2026. Use $G=SU(N)$, $n=N-1$, $N=3,4$ in the two subgroup steps. Fix the bare coefficient $b=\beta_{a,R}/N$ of the actual returning Wilson cube and probability Haar measure. When varying a box or inserting a twist keep this coefficient. Statements about $SU(4)$ are comparisons for that rank with the stated assumptions. They do not identify an $SU(4)$ sequence with the existing $SU(3)$ calibration.

There are three distinct energies in this question. The link quotient has a projective kinetic eigenvalue. An irreducible magnetic twist has a finite-size momentum floor for adjoint fluctuations. The physical scalar gap concerns the full neutral transfer including the plaquette potential and Gauss projection. The calculation below obtains quantitative angular screening, including in the neutral trace. The residue at a center element is a genuine flux observable. The smooth central peak of a bare angular probe has the same leading coefficient in the ground state and every bounded-energy state at a fixed physical size under the trace hypothesis. This last distinction is decisive for trying to infer a mass.

### Map of the calculation

* **Subgroup and conserved charges.** Equations (3)–(10) give the transfer matrix and the branching weights. Equation (48) compares the true subgroup flux to the parent angular measurement on the same box.
* **Sheet law.** Equations (11)–(19) give the cutoff-width Gaussian peak with its full center residue. Its quantitative error is in (43). The coherent-frame variation is (20)–(22).
* **Surviving scalar.** Equations (24)–(26) use all the embedded Cartan directions at a kinetic midpoint to recover the exact scalar electric plaquette insertion. Equations (37)–(42) calculate a nonvanishing connected response and the separation range where the leading result is controlled. The two placements of the angular insertion have different Gaussian widths.
* **After the temporal links have been integrated.** Equations (44)–(47) give a conditional bound on the score covariance and its contribution to the measured Hessian, addressing the ConnesKK Codex analysis’s question about the gauge projection.

The claims below are analytical deductions. The rank-$N$ local arguments need the stated large-native-side and large-$b$ conditions. Passing to bounded physical energy subspaces requires the separate fixed-volume pressure bound. Throughout, limits of native plaquette data and limits of renormalized observables at a positive physical separation are distinguished.

## 1. The subgroup, the step, and the actual amplitudes

Use the embedding

$$
 A\in U(n)\longmapsto {\rm diag}(A,\det A^{-1}),\qquad
 h(t)=\exp(itQ),\qquad Q={\rm diag}(1_n,-n).
$$

Here $H=U(n)=(SU(n)\times U(1))/\mathbb Z_n$, with a lift $A=e^{it}S$. The off-diagonal column and row of the complexified Lie algebra have charges $N$ and $-N$ and give $2n$ real directions. The center of $G$ is $h(2\pi\mathbb Z/N)$. In the metric $\operatorname{tr}(XY)$ for Hermitian generators one has $\|Q\|^2=nN$. For an orthonormal basis the quadratic Casimir $c_\lambda$ is normalized by $c_{\rm fund}=(N^2-1)/N$, $c_{\rm ad}=2N$.

For a **separate** $H$ action obtained by restricting one plaquette of the same $G$ action, the weight of the lifted plaquette $(S,t)$ is

$$
 \begin{split}
 w_H(S,t)&=\exp\{b[\Re(e^{it}\operatorname{tr} S)+\cos(nt)-N]\}\\
 &=e^{-bN}\sum_{u,v\ge0,\ j\in\mathbb Z}
       \frac{(b/2)^{u+v} I_j(b)}{u!v!}
       e^{i(u-v+nj)t}(\operatorname{tr}S)^u
                                   (\overline{\operatorname{tr}S})^v .
 \end{split}
 \tag{1}
$$

This follows by the power and circle Fourier series, with $I_j$ the modified Bessel function. The integer charge is locked modulo $n$ to the center character of the $SU(n)$ tensor. A uniform circle multiplication on a noncontractible cut leaves every $H$ plaquette invariant, so this theory has genuine integer electric sectors. It mixes the two factors within each plaquette. A direct-product action with independent coefficients would be another comparison. See [the ConnesKK calculation §§5–6](interval-and-lifts.md#5-the-two-circles-and-the-metric-reduction) for the corresponding intervals and matching issue.

For the actual $G$ theory use positive spatial links, physical Hilbert space $\mathcal H=P_{\rm g}L^2(G^{E})$ with site gauge average $P_{\rm g}$, and the real symmetric one-step transfer

$$
 \mathcal T=P_{\rm g}B\, C_b^{\otimes E} B P_{\rm g},
 \qquad B(X)=\exp\left[-\frac b2\sum_{p\subset {\rm slice}}
                       (N-\Re\operatorname{tr}X_p)\right].
 \tag{2}
$$

The temporal-link integral gives the gauge average. Equivalently one can work with temporal gauge on an open segment and integrate the closing transformation. The single-link convolution uses $w(g)=e^{b(\Re\operatorname{tr}g-N)}$. For each irrep of dimension $d_\lambda$ its eigenvalue is

$$
   a_\lambda(b)=d_\lambda^{-1}\int_G w(g)\overline{\chi_\lambda(g)}\,dg>0
                    \qquad(b>0).
$$

Indeed expand the two fundamental traces in the exponential and decompose their tensor powers. The coefficients are nonnegative and each irrep occurs. For the simultaneous Peter–Weyl projections $\mathcal P_{\boldsymbol\lambda}$ on the links, restricted to the physical intertwiners, the matrix between any two allowed label lists is exactly

$$
 \mathcal P_{\boldsymbol\lambda}\mathcal T\mathcal P_{\boldsymbol\nu}
   =\sum_{\boldsymbol\kappa}
      \left(\prod_e a_{\kappa_e}(b)\right)
       \mathcal P_{\boldsymbol\lambda}B\mathcal P_{\boldsymbol\kappa}
                                 B\mathcal P_{\boldsymbol\nu}.
 \tag{3}
$$

The sums are operator spectral sums at finite cutoff. The coefficients of $B$ are the genuine magnetic overlaps of the spin networks. A subgroup branching rule alone does not diagonalize (3).

Represent a highest weight by $\lambda_1\ge\cdots\ge\lambda_N=0$, a partition. Restrict its polynomial unitary representation to the first $n$ coordinates and the final one. The rows $\mu$ with $\lambda_i\ge\mu_i\ge\lambda_{i+1}$ occur once with last-coordinate power $|\lambda|-|\mu|$. This follows by stripping all entries $N$ from a semistandard tableau. Those entries form a horizontal strip, and replacing that strip reconstructs the tableau. Thus the $H$ row has highest weight $\mu-(|\lambda|-|\mu|)1_n$ and the character on the indicated circle is

$$
 \frac{\chi_\lambda(h(t))}{d_\lambda}
       =\sum_{\mu\prec\lambda}\frac{d_\mu}{d_\lambda}
                              e^{it q_{\lambda\mu}},\qquad
 q_{\lambda\mu}=N|\mu|-n|\lambda|\equiv|\lambda|\pmod N .
 \tag{4}
$$

For the branching rule see [Gel'fand–Tsetlin (3)](https://www.math.ucdavis.edu/~deloera/MISC/LA-BIBLIO/trunk/Gelfand/Gelfand7.pdf#page=3) and [Molev Theorem 2.1](https://arxiv.org/pdf/math/0211289#page=10). The same $\lambda$ has only one kinetic eigenvalue in (3). All its $\mu$ amplitudes, including their degeneracies, must be retained. At $N=4$ the four-dimensional fundamental restricts as $\mathbf3_1+\mathbf1_{-3}$ and the adjoint as $\mathbf8_0+\mathbf1_0+\mathbf3_4+\overline{\mathbf3}_{-4}$. At $N=3$ these are $\mathbf2_1+\mathbf1_{-2}$ and $\mathbf3_0+\mathbf1_0+\mathbf2_3+\overline{\mathbf2}_{-3}$.

## 2. Two quantitative one-link bounds

**Projective motion.** For $G/SU(n)$ the invariant $SU(n)$ row in (4) has $\mu=(v,\ldots,v)$ and $\lambda=(u+v,v,\ldots,v,0)$, so $q=n(v-u)$. Requiring $H$ invariance leaves $u=v=l$. The quadratic Casimir of this last highest weight $l(e_1-e_N)$ is $2l(l+N-1)$ by the weight formula $c_\lambda=(\lambda,\lambda+2\rho)$ with root length squared two. This agrees with the projective harmonic normalization in [the ConnesKK comparison](interval-and-lifts.md#5-the-two-circles-and-the-metric-reduction). The ratio in the first nonconstant mode of the **isolated convolution** on $G/H$ is exactly

$$
     \frac{a_{\rm ad}}{a_0}=
       \frac{\int w(g)(|\operatorname{tr}g|^2-1)\,dg}
                     {(N^2-1)\int w(g)\,dg}
         =1-\frac{N}{b}+o(b^{-1}).
 \tag{5}
$$

In a fixed irrep the expansion is $1-c_\lambda/(2b)+o(b^{-1})$. This is ordinary Gaussian rescaling of $g=\exp(iX/\sqrt b)$ in the single-link integral. The Hessian at the unique maximum is the identity in this metric, and the linear term in the character vanishes. The complement of a fixed chart is exponentially suppressed. To see the first mode is really the second eigenvalue for large $b$, the one-staple version of [conditional pair (5)](conditional-pair-angular.md#3-uniform-color-transport-at-arbitrary-fixed-staples) gives $|a_\lambda/a_0|^2\le b/(b+c_\lambda)$. Its proof uses the log Hessian bound $b$ for this one staple. In detail the Casimir identity gives $c\,\mathbb E v=\mathbb E T_v\nabla\log w$ for $v=D(g)v_0$ and $T_v X=dD(X)v$. By Haar integration by parts $\mathbb E\|T_v\nabla\log w\|^2\le bc$. The divergence of $T_v^*T_v$ vanishes by skewness and the Casimir identity. Project the testing unit vector off $v$ before Cauchy and use the square of its mean overlap as a lower bound on its mean squared overlap. This gives the stated bound. All $l\ge2$ then lie strictly below (5) for sufficiently large $b$. The ratio in (5) applies before the two $B$ factors and the joint gauge projection in (2).

**Sharp zero-weight fraction.** Write $V_q$ for the charge space of $Q$ in any nontrivial irrep. On a vector $v\in V_0$ the two column maps

$$
             v\mapsto(E_{iN}v)_{i=1}^n,\qquad
             v\mapsto(E_{Ni}v)_{i=1}^n
$$

are each injective. The matrix units act through the complexified representation, $E_{iN}^*=E_{Ni}$, and the difference of the two squared norms, in the order second minus first, is $\langle v,Qv\rangle=0$. A vector killed by one whole collection is therefore killed by both. Their commutators generate the remaining traceless algebra. Such a vector is zero in a nontrivial irreducible representation. Thus

$$
       \dim V_N,\dim V_{-N}\ \ge\ \dim V_0/n,\qquad
       \boxed{\quad\frac{\dim V_0}{d_\lambda}\le\frac{n}{n+2}.\quad}
 \tag{6}
$$

The adjoint saturates this. The fractions are $1/2$ at $SU(3)$ and $3/5$ at $SU(4)$. More off-block directions with increasing $N$ do not improve this worst-case neutral fraction. The statement concerns an isotropic average on the representation, not an arbitrary vector chosen to lie in $V_0$.

For a noncentral angle a useful stronger bound is

$$
 \frac{|\chi_\lambda(h(t))|}{d_\lambda}
       \le 1-c_N\min\{1,c_\lambda\sin^2(Nt/2)\}.
 \tag{7}
$$

To derive it, take the root $SU(2)$ on coordinates $1,N$ with generators $J_a$ of fundamental norm squared $1/2$. Then $Q=NJ_3+Y$ where $Y$ commutes with this $SU(2)$. In each spin $j$ the modulus of the normalized character is at most the Dirichlet ratio $|\sin(lNt/2)/(l\sin(Nt/2))|$, $l=2j+1$, since $Y$ acts on the multiplicity space. Put $D=N^2-1$. The dimension-weighted mean of $j(j+1)$ is $3 c_\lambda/(2D)$ by adjoint invariance, and $j(j+1)\le c_\lambda/2$ by positivity of the other generators' squares. Thus at least a fraction $3/(2D)$ has $j(j+1)\ge3c_\lambda/(4D)$.

For $l\ge2$, with $x=Nt$ reduced to $[-\pi,\pi]$, a ratio $R_l$ of that form has $1-|R_l|\ge c\min(1,l^2\sin^2(x/2))$. For $l|\sin(x/2)|\ge2$ the modulus is at most $1/2$. Otherwise $|x|\le2\pi/l$, by $\arcsin u\le\pi u/2$. Use

$$
 1-|R_l|^2=2l^{-2}\sum_{r=1}^{l-1}(l-r)(1-\cos(rx))
$$

and keep $r\le l/2$, for which $1-\cos(rx)\ge2r^2x^2/\pi^2$. The spin fraction just found proves (7). The estimate is uniform over all irreps, even those growing with the mesh.

## 3. An actual cut and its residue

Let $\Sigma$ be a full sheet of $M$ positively oriented links in spatial direction 1 at fixed coordinate 1, all at the same time. Define $L(t)f(X)=f(h(t)X_\Sigma,X_{\Sigma^c})$ on the unprojected slice and $D(t)=P_{\rm g}L(t)P_{\rm g}|_{\mathcal H}$. The cut direction and this sign fix all residues below. Gauge changes at the distinct initial vertices conjugate the left multipliers independently. Averaging a matrix over conjugates gives its character divided by dimension on each irrep. Consequently

$$
 D(t)=\sum_{\boldsymbol\lambda}\mathcal P_{\boldsymbol\lambda}
                   \prod_{e\in\Sigma}\frac{\chi_{\lambda_e}(h(t))}{d_{\lambda_e}} .
 \tag{8}
$$

This operation is distinct from parallel transport of one common orientation, discussed in §7. At a fixed representation list the Fourier distribution of (8) is the sum of independent integer charges with laws (4). The distribution of the list itself is given by the actual state. For instance, for $\rho=\mathcal T^{L_0}/\operatorname{Tr}\mathcal T^{L_0}$ one uses the positive probabilities $\operatorname{Tr}(\rho\mathcal P_{\boldsymbol\lambda})$. Nothing requires independence of the spin-network labels. With spatial center flux projector $P_e$ for all three axes and a magnetic sheet $m$ the identity is

$$
  \operatorname{Tr}(\mathcal T_m^{L_0} P_e D(t))
   =\sum_{\boldsymbol\lambda:\ {\rm flux}=e}
     \operatorname{Tr}(\mathcal T_m^{L_0}\mathcal P_{\boldsymbol\lambda})
                   \prod_{u\in\Sigma}\frac{\chi_{\lambda_u}(h(t))}{d_{\lambda_u}}.
 \tag{9}
$$

Here $\mathcal T_m$ changes the magnetic half-weights only. A complete Fourier coefficient $M_q=\int e^{-iqt}D(t)\,dt/(2\pi)$ is a positive effect with $\sum_q M_q=I$. These effects typically fail to be projections or to commute with $\mathcal T$. At $t=2\pi k/N$, $D(t)$ is the unitary $U_k$ of the genuine center cut. By (4),

$$
       \sum_{q=r\bmod N}M_q
          =\frac1N\sum_{k=0}^{N-1}e^{-2\pi i k r/N}U_k=:P^{(1)}_r .
 \tag{10}
$$

Thus the protected flux of this cut is the residue modulo $N$. The full electric decomposition is the three commuting copies of (10). For the symmetry and sign conventions see [twisted purity §1](../twisted-purity.md#1-put-a-symmetry-on-just-one-join) and [neutral bridge §1](../neutral-bridge.md#1-twist-sheets-on-the-actual-finite-lattice). Reversing the convention for the acted-on link reverses the label $e$.

In the actual Wilson magnetic potential a plaquette across the sheet is changed by a noncentral $h(t)$, since the two occurrences are separated by a tangential link. Already multiplication by a fundamental plaquette creates from the trivial spin network a pair of conjugate link representations on that cut. The angular charge law of the pair is

$$
       \frac{n^2+1}{N^2}\delta_0+\frac{n}{N^2}(\delta_{N}+\delta_{-N}),
$$

while its center residue is exactly zero. Hence the independent-integer decomposition of (1) is lost under the actual plaquette multiplication. No retuning of $b$ changes this selection rule. For comparison, conjugacy-class disorder operators have a different role in [two-dimensional heat-kernel Yang–Mills](https://arxiv.org/pdf/2104.01824).

## 4. Exponential attenuation on a bare sheet

For the unmodified thermal trace take all four native sides $L_\mu$ divisible by four with $\min L_\mu/(\log b)^2\to\infty$ and $b\to\infty$. These conditions allow positive fixed physical sizes on the usual returning meshes. They also allow the aspect ratio $(T,2T,2T,2T)$ when the sides are admissible. Use the same shot on each comparison box. Put $\mathbb E_\rho$ for averaging the list in (9) with $m=0$ and all $e$ combined. There are constants depending only on the group on the high tails such that

$$
 \boxed{\quad
   \mathbb E_\rho\left|\prod_{e\in\Sigma}
                 \frac{\chi_{\lambda_e}(h(t))}{d_{\lambda_e}}\right|
   \le e^{-c M\min(1,b\sin^2(Nt/2))}+e^{-c' M} .
 \quad}
 \tag{11}
$$

The absolute value inside the average is useful for arbitrary states inside a low band.

By [local Wilson limit §§1–2](../local-wilson-limit.md#1-the-energy-per-plaquette), the moment $\mathbb E \exp[(b/2)\sum_{j=1}^k s(U_{p_j})]\le C^k$ for plaquettes in distinct cells of a common side-two link-seam tiling, where $s(U)=N-\Re\operatorname{tr}U$. The proof works in fixed rank with $D=N^2-1$ Lie directions, and in rectangles by partitioning each side into intervals of lengths between $l=\lceil(\log b)^2\rceil$ and $2l$. The pressure comparison per site for $b$ and $\lambda b$ has limit $-(3D/2)\log\lambda$. For the exponential moment each replicated plaquette removes at most half its action, and the original chessboard inequality bounds each occupied cell at its replication root. This argument concerns the positive unmodified law.

Take one fourth of the sheet links by the two tangential parities. For each of these links $e$ choose the positive $(1,2)$ plaquette starting there. The cells can be anchored at the same parity corners with these plaquettes strictly inside. Each plaquette uses only its own chosen link from the selected collection. Let $S$ be any $k$ of those links and let $P_S$ project on $c_{\lambda_e}\le\epsilon b$ on each of them. The rank of the unrestricted single-link low projection on $L^2(G)$ is at most $C_N(1+\sqrt{\epsilon b})^D$. Indeed the number of highest weights in the Casimir ball is $O((1+\sqrt{\epsilon b})^{N-1})$ and the squared dimension polynomial costs at most the power $N(N-1)$. The diagonal of the projection kernel is this same rank, by Haar translation.

For any slice wavefunction $\psi$ use Cauchy with $W=(b/2)\sum_{e\in S}s(U_{p_e})$ and keep the other links fixed. The squared norm of $P_S e^{-W/2}$ is at most its squared Hilbert–Schmidt norm in those $k$ link variables. Integrating their weighted diagonals gives

$$
  \|P_S\psi\|^2
       \le [C_N(1+\sqrt{\epsilon b})^D b^{-D/2}]^k
                            \int e^W|\psi|^2 .
$$

Each Haar integral of $e^{-b s/2}$ costs $C_N b^{-D/2}$ by the nondegenerate maximum. Average this inequality over a spectral mixture for $\rho$, whose raw diagonal is the ordinary Wilson slice law. Taking $\epsilon>0$ small and then the fine tail gives $\operatorname{Tr}(\rho P_S)\le(1/16)^k$. By a union bound, except on probability $e^{-c'M}$, at least $M/8$ sheet links have $c_{\lambda_e}>\epsilon b$. Apply (7) to those links. This proves (11).

There is a matching scale on the original neutral trace. Set $Z(k)=\operatorname{Tr}(\mathcal T^{L_0}U_{\mathbf k})$ for a three-axis center operation. These traces are positive Wilson integrals. Inserting $D(t)$ additionally at the join gives another positive integral. Its log integrand as a function of $t$ has second derivative bounded below by $-C_N b M$, since only the kinetic plaquettes at the join and the spatial half-weights touching the sheet change. Each affected plaquette has at most two changed letters and each such letter has fixed generator norm. Averaging the log Hessian adds a nonnegative variance. The first derivative at zero vanishes by tracelessness in (4), also after the center insertion. Therefore the twisted ratio for each $\mathbf k$ is at least $e^{-C_N b M t^2}$. The zero-flux projector averages all these positive traces. Its unmodified trace is at least $N^{-3}\operatorname{Tr}\mathcal T^{L_0}$, so for $\rho_0=\rho P_0/\operatorname{Tr}(\rho P_0)$,

$$
 e^{-C_N b M t^2}\le\operatorname{Tr}(\rho_0 D(t))
       \le N^3\left[e^{-c M\min(1,b\sin^2(Nt/2))}+e^{-c'M}\right].
 \tag{12}
$$

For the lower bound near any center point use periodicity of the neutral sector. If $\log b=o(M)$, integration on one central period gives $\operatorname{Tr}(\rho_0 M_0)\asymp_N (bM)^{-1/2}$. The probability to see integer zero thus vanishes even though the entire measurement is already in the true neutral sector.

## 5. The actual scalar on the central peak

Let $p_\mu=2\sin(k_\mu/2)$ and use normalized Lebesgue measure on $[-\pi,\pi]^4$. Define

$$
 \nu_N=nN\left[\frac32-
       \int \cos^2(k_0/2)\frac{p_0^2+p_1^2}{\sum_\mu p_\mu^2}
                   \frac{d^4k}{(2\pi)^4}\right].
 \tag{13}
$$

In particular $nN<\nu_N<3nN/2$. This coefficient is not a gluon mass. It is the variance per link and per unit of $b$ at a measured cut. I obtain in the actual untwisted state, for every fixed real $t$,

$$
  \operatorname{Tr}\rho
   \left|D\!\left(t/\sqrt{bM}\right)-e^{-\nu_N t^2/2}I\right|^2
                 \ \longrightarrow\ 0 .
 \tag{14}
$$

### Local real-space inputs

Use the native plaquette calculation [local Wilson limit §§1–4](../local-wilson-limit.md). For clarity about its scope the following are the slight extensions needed here. In an open box with side lengths in $[l,2l]$ the number of nontree links is $3V_{\rm box}+O(l^3)$. Each has $D$ real directions, so the common Gaussian determinant cancels in the ratio of couplings with exponent $(3D/2)$ per site. The lower bound fixing the boundary gauges and the upper bound deleting crossing faces cost $O((1+\log b)/l)$ per site, valid for rectangular tilings as well. These comparisons are analytic bounds on the **same** coupling's plaquette moments, not a change of trajectory. Convex secants give

$$
             b\,\mathbb E\sum_{\mu<\nu}s(U_{\mu\nu}(x))
                      \longrightarrow 3D/2.
$$

Write $F_p=\sqrt b\, k(U_p)$ in an ordered local transport frame, with $k$ the traceless skew part. By the moment comparison its limiting sum of squared lengths over the six plaquettes is $3D$. The integration by parts of that reference gives the standard Gaussian law on the additive curl tests and the projection covariance $\mathcal P=d\Delta^{-1}d^*$. For each elementary face and each orthonormal Lie coordinate, the curl projection accounts for variance $1/2$. Consequently the lower bounds from these six times $D$ orthogonal scalar tests exhaust the **sum**, even without permutation symmetry between the unequal sides. More explicitly approximate $\mathcal P v$ by finitely supported curls $d f$ for each coordinate vector $v$. The squared residual is $\mathbb E |F(v)|^2-2(v,df)+\|df\|^2$ in the moment limit. Its nonnegativity forces each diagonal to be at least $1/2$, and the sum forces equality. The residual tends to zero as the approximation is improved.

Two fixed patches at diverging native distance have independent Maxwell limits for their local gauge-invariant readings. Indeed choose disjoint bounded transport paths in each enlarged patch separately, with the two sets of curl tests kept fixed first. The same integration by parts in one patch differentiates no variable in the other, giving the joint Gaussian moments on the two curl spaces with zero cross block. The variance exhaustion holds in each marginal. Hölder and the uniform plaquette moments pass to all fixed polynomial products. This yields factorization on every such subsequence, without a uniform assertion about growing test supports or a gauge transport between the two patches.

### Measuring Casimirs without a ground-state wavefunction

Let $v_\lambda$ be the variance of the charge in (4). The mean is zero by tracelessness and

$$
            v_\lambda=\frac{nN}{D} c_\lambda .
$$

For the random list in (8) I claim

$$
            \frac1{bM}\sum_{e\in\Sigma}v_{\lambda_e}
                   \longrightarrow \nu_N \quad\text{in }L^2 .
 \tag{15}
$$

Apply an independent angle at one sheet link. In the closed Wilson integral its derivative acts at one endpoint of the transfer kernel. Denote by $K_\pm$ the log weights of the two temporal plaquettes at this spatial link and by $W$ the sum of the four spatial log weights there. Use primes for derivatives under the left $iQ$ rotation at this link with all others held fixed. The changed endpoint contributes the full kinetic weight on one side and half the magnetic weight. Thus putting $L=K_++W/2$, one has

$$
 \mathbb E_\rho v_{\lambda_e}=\mathbb E_\omega Y_e,
             \qquad Y_e=-L''-(L')^2.
 \tag{16}
$$

The branch of the endpoint convention could select the opposite temporal side, giving the same average. Mixed second derivatives at two distinct links use (8) with separate angles. When the two plaquette stars are disjoint this gives $\mathbb E_\rho[v_{\lambda_e}v_{\lambda_f}]=\mathbb E_\omega[Y_eY_f]$. Average the generator directions independently over the initial vertex gauges if a scalar formula is wanted. This leaves the expectations unchanged and gives local invariant readings.

The fourth derivative at one endpoint bounds the averaged fourth charge moment by $C_N b^2$. In fact $L'$ is $O(\sqrt b)$ in every fixed $L^p$ by the scaled curvature moments. Derivatives from order two to four are bounded by $C_N b$. Differentiate the exponential four times and take absolute values. Fourier differentiation can be justified directly at finite cutoff by the smooth integrated kernels or by the nonnegative Fourier coefficients and the centered fourth difference. In particular $\mathbb E_\rho v_{\lambda_e}^2\le C_N b^2$.

Let $\mathcal L=K_++K_-+W$. In the genuine law the link score satisfies $\mathbb E(\mathcal L')^2=-\mathbb E\mathcal L''$. Reversal about this slice exchanges the two kinetic terms. Therefore

$$
 \mathbb E Y_e
      =-\tfrac14\mathbb E\mathcal L''
                -\tfrac14\mathbb E(K_+'-K_-')^2 .
 \tag{17}
$$

The first summand divided by $b$ tends to $6\|Q\|^2/4$. The two time plaquettes use the common spatial link in opposite orientations. The second difference divided by $\sqrt b$ before squaring thus tends, up to a common sign, to the $Q$-component of the **sum** of the two neighboring $01$ curvatures. In the Maxwell covariance the sum multiplies the $01$ symbol by $|1+e^{ik_0}|^2$. This gives exactly (13). Higher derivatives retained above do not enter this mean.

The two-patch statement then shows that $\mathbb E_\omega Y_eY_f/b^2\to\nu_N^2$ for every sequence of diverging native separations. There are only $O(M)$ pairs at any bounded native distance, with bounded scaled second moments. Splitting the variance of the average into these two classes, or taking a random pair of sites, proves (15).

### Conditional central limit

Given the label list, let $q_e$ be the independent signed integers in (4). In addition to (15),

$$
 \mathbb E_\rho \sum_e
          \frac{\mathbb E[|q_e|^4\mid\boldsymbol\lambda]}{(bM)^2}
                         \le C_N/M .
$$

Along every subsequence take a further almost sure extraction of these two facts for the lists. Taylor expansion of the conditional characteristic functions and multiplication give the ordinary triangular-array Gaussian limit, since the total scaled fourth moment vanishes and the total scaled variance tends to (13). For example the sum of absolute cubics is at most the square root of the product of those two sums. The characteristic functions have modulus at most one, so convergence in probability implies the weighted square convergence in (14). No independence of the link representations themselves has been used.

## 6. The whole integer law in a physical energy band

Use $\Pi_E$ for the spectral projection of the Perron-normalized physical transfer to excitation energies $0\le E_i\le E$, where $E_i=-a^{-1}\log(\Lambda_i/\Lambda_0)$. Take the mesh limit at a fixed physical time length $T=aL_0$ and fixed spatial sides. Assume $\log\operatorname{Tr}(\mathcal T/\Lambda_0)^{L_0}\le C_T$ in fine upper limit at those sides. For the $SU(3)$ boxes this is the reference-pressure input of [diagonal pressure §3](../diagonal-pressure.md#3-comparing-finite-periods-before-taking-any-limit). On a different rank it is a separate hypothesis. The high-thermal normalization is used only to pass to an operator estimate. For a bounded $A$,

$$
            \|A\Pi_E\|^2
             \le e^{TE+C_T}\operatorname{Tr}\rho A^*A .
 \tag{18}
$$

This follows by summing the squared column norms in the energy basis. The constant may be large at large volume. Only its finiteness at each fixed geometry is needed.

Set $\sigma=\sqrt{bM}$ and $\phi_\nu(x)=(2\pi\nu)^{-1/2}\exp(-x^2/(2\nu))$. Under the stated hypotheses,

$$
 \boxed{\quad
   \sup_{q\in\mathbb Z}
       \big\|[\sigma M_q - N\phi_{\nu_N}(q/\sigma)
                    P^{(1)}_{q\bmod N}]\Pi_E\big\|\to0 .
       \quad}
 \tag{19}
$$

For the trace-weighted square norm the proof does not need the trace bound. To see the normalization, split the $2\pi$ interval into $N$ copies of the central interval of width $2\pi/N$. The shift by $2\pi j/N$ in (8) multiplies that expression by $U_j$. Thus

$$
 \sigma M_q=\frac N{2\pi}P^{(1)}_{q\bmod N}
       \int_{-\pi\sigma/N}^{\pi\sigma/N}
           e^{-itq/\sigma}D(t/\sigma)\,dt .
$$

On every bounded interval use (14) and (18). On the rest, (11) gives the upper envelope $C_{T,E}(e^{-c_N t^2}+e^{-c_N M})$ for the norm of $D(t/\sigma)\Pi_E$, after decreasing the constants in the exponents. Indeed $|D|^2\le |D|$ and $\sin(Nt/(2\sigma))$ has a linear lower bound there in absolute value. Since $\log b=o(M)$ the second term integrates to zero. This proves (19) uniformly in $q$, with no Fourier interpolation near an uncomputed saddle.

For an arbitrary unit state inside that band with a prescribed electric residue, the measured integer law approaches the displayed Gaussian masses on the lattice of that residue in total variation. On $|q|\le K\sigma$ sum the uniform local error over $O_K(\sigma)$ terms. The Gaussian Riemann sum on that residue tends to its continuum integral. The complement follows from the mass one of the true effects and then $K\to\infty$. This remains true for a neutral state, including the Perron vector. In particular

$$
          \sigma\,\Pi_E M_0\Pi_E=
             \frac{N}{\sqrt{2\pi\nu_N}}\Pi_E P^{(1)}_0+o(1).
$$

Thus the rescaled bare circle projection counts **all** low-lying states with that residue at leading order. It does not single out the ground state. For an angular insertion on each of two separated joins, (14) and (18) also show that between bounded-energy states both scaled insertions act as the same scalar at their respective arguments. With a fixed strictly positive heat gap one can remove the intervening energy cutoff by an exponentially small spectral tail. The disconnected piece therefore exhausts this probe at leading order, with no inference about the gap of the remaining scalar response.

## 7. A coherent orientation transported along the sheet

One can keep one color frame instead of averaging an independent conjugation at each site. At every sheet link $u_x$ let

$$
          u_x\longmapsto g_x(t)u_x,\qquad
          g_x(t)=a_x h(t)a_x^{-1}
 \tag{20}
$$

where the $a_x$ are determined by the unshifted tangential links. This is a Haar-preserving map and the same frames work throughout the rotation. An important choice is a tree of parallel transports from one root, with the convention $a_x\mapsto k_x a_x k_o^{-1}$ under vertex gauges. Gauge compression then averages a **single** simultaneous conjugation in the root frame. At given tangential links the generators act through the tensor product of the sheet representations transported to the root. Its decomposition into total irreps, followed by (4) in each total irrep, replaces the product in (8). This follows by the frozen Haar change $u_x\mapsto a_x^{-1}u_x$ and Schur averaging at the root. With the convention in (8) one may equivalently use the conjugate representation for an inverse action. In particular a total color singlet in the tensor product can survive although no selected link is trivial. Applying the independent-link estimate (11) to this rotation would be unjustified.

Let $\mathscr L(t)$ denote the full slice pullback in (20). The following estimate is for arbitrary such frames, even if they depend on all tangential data. Write $\eta=|\sin(Nt/2)|$. Suppose that the two tangential native lengths have an even-cell tiling of common width $w=b^{1/400+o(1)}$, the normal and time lengths are divisible by four, and the shortest native side is much larger than $b^{1/100}$. Then, on the high tails, for $\eta\ge b^{-1/800}$,

$$
 \boxed{\quad
     |\operatorname{Tr}\rho\,\mathscr L(t)|\le C_N e^{-c_N M\eta^2},
   \qquad
     \|\Pi_E\mathscr L(t)\Pi_E\|
                \le C_N e^{TE+C_T}e^{-c_N M\eta^2}.
        \quad}
 \tag{21}
$$

The second claim uses the trace input of §6. The projections are understood inside the full Haar space. The mild divisibility assumption holds for returning cubes on an odd-block hierarchy with side a multiple of four in reference units and the slow neighboring gates. Take twice the product of the finest block ratios until reaching $b^{1/400}$. Each last factor on this stretch is $b^{o(1)}$, since only $O(\log b)$ levels are required and their reference inverse couplings are comparable with $b$. The calculation does not assume this arithmetic on every comparison rectangle. With arbitrary lengths a fixed-angle vanishing conclusion on the untwisted divisible-by-four family also follows from the one-patch argument below by taking its width large last.

### A measured orientation in one time slice

Use coordinates $2,3$ on the tangential sheet. In a $w\times w$ tile compare the tangential plaquettes on the two adjacent parallel planes at the ends of the crossing links. Transport the rescaled skew plaquettes $\sqrt b\, k(U_p)$ to a common corner within **each** plane separately by specified coordinate paths. Write the two families $A_z,B_z$ and denote by $u$ the one normal link joining the two corners. Define the real matrix in the first frame

$$
                 H=\frac1{(w-1)^2}\sum_z A_z\otimes
                                      \operatorname{Ad}_u B_z .
$$

Each sum uses all interior elementary squares with the corresponding orientation. The frame construction for this kind of comparison is in [local Wilson limit §5](../local-wilson-limit.md#5-a-local-inverse-useful-for-the-noisy-measurements) and [temporal spin](../temporal-spin.md). For a separate use of parallel transported plaquettes to compare color directions see [Properties of SU(2) Center Vortex Structure, Fig. 3](https://www.mdpi.com/2571-712X/4/1/11).

The one-step Maxwell covariance between these two faces is $c_* I_D$, where

$$
 c_*=\int\frac{\cos(k_1)(p_2^2+p_3^2)}{\sum_\mu p_\mu^2}
                   \frac{d^4k}{(2\pi)^4}>0 .
$$

For fixed other components the denominator is $A-2\cos k_1$, $A>2$ almost everywhere. Integrating $\cos k_1/(A-2\cos k_1)$ yields a positive number by its geometric series. The integrand of the original integral is bounded.

Under (20) the matrix becomes $H\operatorname{Ad}_{g_x(t)}^*$, exactly. In every frame

$$
             \|\operatorname{Ad}_{g_x(t)}-I\|_{\rm HS}^2
                       =8n\sin^2(Nt/2)
$$

by the $2n$ charged directions. Therefore the original and rotated matrix cannot both lie within distance $\epsilon=c_*\sqrt{8n}\,\eta/3$ of $c_* I_D$. Call the complementary event bad. This test of the original configuration is gauge invariant. It depends only on the indicated tile and its two planes. For fixed $w$ the local limit of §5 gives the corresponding Gaussian matrix, whose mean-square fluctuation is $O_N(w^{-2})$ by Gaussian contraction and $\|\mathcal P\|\le1$. Hence for a fixed noncentral angle the probability of simultaneous typicality of a field and its rotation goes to zero by choosing $w$ large after that limit. This already supplies the nonquantitative version of (21). To obtain a rate in the area one needs the simultaneous bound on bad events.

### Replication of failures on the true Wilson law

Tile in all four axes by link-seam cells of native sides $2,2,w,w$, ordering time and normal first. The corner and its two spatial planes are inside one cell. Use the spatial sheet anchored at the prescribed time, with its $M/w^2$ disjoint tangent tiles. For this geometry the Wilson chessboard inequality gives for any specified $q$ of those tiles

$$
        \Pr(\text{all specified tiles are bad})
                       \le \exp(-c_N q\,w^2\eta^2).
 \tag{22}
$$

Here and below the small positive constant may decrease. We detail the uniform estimate since the original action is interacting.

In the fully reflected array there are $V/(4w^2)$ cells on a four-torus of $V$ sites. Partition the torus into open boxes of lengths between $l=\lfloor b^{1/100}\rfloor$ and $2l$ in each direction. Drop the plaquette weights across these boxes for an upper bound and retain only tests in cells fully inside their boxes. For a lower bound on the ordinary denominator use the boundary restriction of [local Wilson limit §1](../local-wilson-limit.md#1-the-energy-per-plaquette). The argument there remains valid for this choice of $l$. In the tree chart $\max_e\|X_e\|\le l^{10}$ with links $\exp(X_e/\sqrt b)$, the total Taylor error in an open box is bounded by

$$
              C l^4(b^{-1/2}l^{30}+b^{-1}l^{20})=o(1).
$$

The additive tree curl square has spectrum in $[c l^{-8},C]$ by the coordinate tree contraction. Outside the chart the action is at least $c l^{16}$ by the multiplicative tree bound, and the corresponding Gaussian tail is bounded by $C l^4 e^{-c l^{12}}$. Relative errors from these tails remain negligible even with a loss $\exp(C l^4\log b)$ from a crude normalization. Boundary gauges, boundary nontree coordinates and crossing links cost at most $\exp[C V(1+\log b)/l]$ in the denominator comparison. The Gaussian boundary-coordinate restriction costs $O(l^3(1+\log l))$ per box by the inverse eigenvalue bound, included in that estimate.

Inside the chart each transported scaled plaquette differs from the additive curl in the box frame by $O(b^{-1/2}l^{21})$, since each transport uses $O(l)$ edges. Its size is $O(l^{10})$. Hence the matrix error is $O(b^{-1/2}l^{31})=o(\eta)$ uniformly, including the corner link. Conjugating both sides into the box gauge preserves the distance defining badness. A reflected cell may swap the two planes, reverse the two face orientations together, or change the paths. These operations preserve the limiting mean $c_* I_D$ and the estimates.

The Gaussian covariance of the linear curls on the open box is the orthogonal projection $P_{\rm box}$ onto all additive curls. Compare it with the compression of the infinite curl projection $\mathcal P$ to the same plaquettes. This compression is a positive contraction with range in the open curls, so the difference from $P_{\rm box}$ is positive. Its trace is $O_N(l^3)$, since the rank of the open curls is $D[3V_{\rm box}+O(l^3)]$ and the infinite covariance has diagonal $1/2$ per scalar face. For any collection of the disjoint face pairs in the box the sum of absolute covariance discrepancies is therefore $O_N(l^3)$. Use $|S_{ij}|\le(S_{ii}+S_{jj})/2$ on the difference. This estimate also permits arbitrary signs and a prescribed component pair per tile.

There are $\asymp l^4/w^2$ whole cells in each open box, using disjoint pairs, with a total of order $l^4$ face pairs. If all the tests fail, one real matrix entry per cell with one of its two signs witnesses a discrepancy $\ge c_N\eta$. The signed sum over the pairs is then at least $c_N\eta l^4$ away from its Gaussian mean, since $l^3=o(\eta l^4)$. For any fixed choice of the witnesses this sum is a quadratic form in a Gaussian of covariance a projection. The symmetric matrix has bounded operator norm and squared Hilbert–Schmidt norm $O(l^4)$, since the pairs are disjoint. Compressing by the projection preserves these bounds. Diagonalizing and using $-x-\log(1-x)\le Cx^2$ for $|x|\le1/2$ bounds the centered exponential moment at argument $u$ by $\exp(Cu^2 l^4)$ for small $|u|$. Choose $u$ a small multiple of $\eta$. The witness count costs only $\exp(C_N l^4/w^2)$, absorbed since $w^2\eta^2\to\infty$.

This gives probability at most $\exp(-c_N\eta^2 l^4)$ per open box relative to its Gaussian normalization. The chart and boundary errors above are absorbed because $(1+\log b)/l=o(\eta^2)$. The entire replicated probability is at most $\exp(-c_N\eta^2V)$. Taking the replication root and then the $q$-fold chessboard estimate proves (22).

### From a measurable mismatch to operator overlap

Except on a set $E$ of ordinary slice probability at most $C_N e^{-c_N M\eta^2}$, a strict majority of tiles pass the unrotated test. This follows by summing (22) over subsets of half the tiles. The good majority cannot hold for both a slice and its image under (20). Let $p(X)$ be the raw diagonal of $\rho$ on that slice. Positivity of the transfer kernel as a quadratic form gives

$$
          |\rho(X,X')|\le\sqrt{p(X)p(X')}.
$$

The integral of this upper bound at $X'=g X$ is at most $2\sqrt{\Pr(E)}$, by splitting on $E$ and using Haar preservation. This proves the trace assertion. For any unit vector $\psi$ of the bounded-energy space, the spectral decomposition gives $|\psi(X)|^2\le e^{TE+C_T}p(X)$ pointwise almost everywhere. Use this estimate on both vectors of a matrix element to obtain (21). This version covers all superpositions in that band. Its content would be lost by assuming independent color frames in (20).

Between these states a Fourier projection onto one prescribed coherent integer thus has matrix elements bounded by $O_{T,E}(b^{-1/800})+O_{T,E}(\exp[-c M b^{-1/400}])$, by deleting the shrinking neighborhoods of the $N$ center angles. In particular a **bounded list** of integers captures no fixed part of a low-energy state. At a center angle the operation (20) is still exactly the electric twist. No local limit for the shape of the coherent central peak is claimed.

## 8. The finite torus with an irreducible twist

At vanishing background action on the untwisted torus, the four period holonomies commute. The family of commuting holonomies modulo simultaneous conjugation is continuous. In particular putting $h(t)$ on the wrapping links of one coordinate and identity elsewhere costs zero classical action. This flat coordinate is often called a toron. Global conjugation changes its axis while preserving its eigenvalues. The loss of a chosen charged color frame in §7 does not imply a potential for the gauge-invariant eigenvalue coordinate.

For a primitive magnetic twist in directions 1 and 2 choose a clock $D_0$ and a shift $S_0$ as period matrices, corrected by scalar phases for determinant one. They obey

$$
           D_0 S_0= e^{2\pi i k/N} S_0D_0,\qquad \gcd(k,N)=1 .
$$

For the construction and coprimality rule see [González-Arroyo §4.2 (29)–(33)](https://arxiv.org/pdf/hep-th/9807108#page=12). The two matrices generate the full matrix algebra, so no nonzero invariant traceless vector remains. In particular a pair of matrices preserving the line of $H$ cannot realize this projective relation. Restricting the two matrices to the line would give the same scalar product in both orders.

The adjoint holonomies commute, and the basis $D_0^a S_0^b$ excluding $(0,0)$ gives phases $(k b,-k a)/N$ modulo integers. On a spatial cubic torus of physical side $S$ and native side $L=S/a_{\rm mesh}$, with other holonomies scalar, the smallest eigenvalue of the covariant scalar Laplacian in the adjoint is

$$
          \frac4{a_{\rm mesh}^2}\sin^2\!\frac{\pi}{NL}
                  \longrightarrow \left(\frac{2\pi}{NS}\right)^2 .
 \tag{23}
$$

This is also the least surviving positive transverse curl-square eigenvalue around that flat connection. On one-forms at nonzero momentum the longitudinal gradient is removed. For $SU(4)$ a twist $k=2$ permits a reducible solution built from a two-dimensional clock pair tensored with identity on a multiplicity space of dimension two. Its adjoint retains a nonzero commutant. The primitive twist $k=1$ avoids this issue.

All these statements about the magnetic twist refer to the quadratic theory about a specified classical zero. Equation (23) goes to zero when $S$ grows. The operator $\mathcal T_m$ for this magnetic sector and the original $\mathcal T_0$ have different spatial half-weights. Even the exact resolution of the integer charges in (9) does not identify their eigenvalues. The [flat Wilson calculation](../flat-wilson.md) computes the distinct $SU(3)$ fixed-lattice weak-coupling powers. In particular the untwisted neutral purity can tend to zero in that order of limits. That order is different from the shot continuum limit.

## 9. What remains of the proposed recursion

The passage $SU(n)\to U(n)$ introduces an integer charge with the congruence in (1). The inclusion into the next simple group gives the exact branches (4) and the charged root directions of (6). A projection of the link kinetic operator to the corresponding projective space costs (5). In the unmodified Wilson transfer, however, (19) shows that the leading normalized bare angular observable acts as the **same scalar** throughout the bounded-energy part of the zero-flux sector. Even following a common frame through the slice, (21) removes all the noncentral angles outside a shrinking set in that measurement. Neither computation makes the neutral thermal excess small. An exact neutral scalar gap would require an energy-dependent difference after the common scalar and the center residues have been removed.

One concrete outstanding comparison can be stated without any angular normalization ambiguity. For the genuine $SU(3)$ slices let $N_0(T)=\operatorname{Tr}(\mathcal T_0^{T/a}P_0)$, and for $p=\pm1$ consider $N_0(T)+\sum_{m\ne0}\operatorname{Tr}(\mathcal T_m^{T/a} P_{-pm})$. This is precisely the positive electric–magnetic sum of [neutral bridge (1)](../neutral-bridge.md#2-a-positive-trace-in-every-time-orientation), with the original shot and $2T$ spatial sides. The neutral deficit $1-N_0(2T)/N_0(T)^2$ and the matched-flux excess divided by $N_0(T)$ would suffice at $1/100$ and $1/50$ together, under the stated matching and support hypotheses. The angular peak in (19) has leading weight one after normalization on every eigenstate entering $N_0$. Removing it from the measurement leaves that deficit to be controlled. No such inequality is obtained here. In particular no gap for the four-dimensional interacting $SU(3)$ or $SU(4)$ theory is being inferred from the number of off-block directions.

## 10. A split where the residual scalar can actually be measured

There is a use for the full recursive chain beyond testing the center. Keep $C=C_b^{\otimes E}$ from (2) on the gauge-invariant Hilbert space, and put $A=B C^{1/2}$. The transfer $\mathcal T=AA^*$ and the kinetic midpoint transfer

$$
                 \mathcal T'=A^*A=C^{1/2}B^2 C^{1/2}
$$

have identical nonzero spectra, sector by sector. No pointwise positivity of $C^{1/2}$ is needed. The square root is spectral. A compressed angle at the midpoint commutes with $C$. Its insertion on an ordinary step is exactly $B C^{1/2}D(t)C^{1/2}B$ on the physical space. Thus we can do all integrations with genuine unsplit plaquettes.

For $1\le j<N$ put $Q_j={\rm diag}(1_j,-j,0,\ldots,0)$. These are the traceless circle generators for the successive embedded groups, including the first Cartan of $SU(2)$. They span the traceless diagonal algebra. Their integer period directions may cover the maximal torus more than once, which is immaterial for normalized Haar integration. At one chosen link $e$ write $D_e(g)=P_{\rm g}L_e(g)P_{\rm g}$ for a single left multiplication compressed as in (8). Then

$$
 D_e(g)=\sum_\lambda\frac{\chi_\lambda(g)}{d_\lambda}\mathcal P_{\lambda,e},
 \qquad
 \mathcal P_{\lambda,e}=d_\lambda\int_G
                      \overline{\chi_\lambda(g)}D_e(g)\,dg .
 \tag{24}
$$

Character orthogonality proves the identity. The integral is one over the successive angles with the normalized Weyl density, since the compressed integrand is central. Equivalently diagonalize $g$ and use the square Vandermonde factor divided by $N!$ against probability torus Haar. This distinguishes irreps even when the integer spectra of just the final circle overlap.

The actual electric plaquette at that step is $b s(U_p)$ in the conventions of §4. Let $f$ denote the fundamental representation. On the kinetic midpoint its exact scalar multiplier is

$$
 \boxed{\quad
   \mathcal E(\lambda)=-b\,\partial_b\log a_\lambda
       =bN-\frac b{2d_\lambda a_\lambda}
           \sum_{\mu\subset\lambda\otimes(f\oplus\bar f)}
                         m_\mu d_\mu a_\mu .
             \quad}
 \tag{25}
$$

Here $m_\mu$ is the tensor multiplicity, computable by addition or removal of a fundamental box with determinant columns reduced. Differentiate the one-link weight inside its character integral. Its multiplier $\Re\operatorname{tr}g$ is $(\chi_f+\chi_{\bar f})/2$, and the two tensor products give (25). The derivative changes the coefficient of **this plaquette alone** with all other terms fixed at the actual shot. It is an insertion formula. It does not differentiate the selected trajectory or use an independently calibrated $U(n)$ action.

For two such plaquettes separated by $l$ full steps, on the same spatial links or different ones, the uncentered pairing is

$$
 \omega[b s(U_p)b s(U_{p'})]
   =\frac{\operatorname{Tr}\big[(\mathcal T')^l
          \mathcal E_e(\mathcal T')^{L_0-l}\mathcal E_{e'}\big]}
                 {\operatorname{Tr}(\mathcal T')^{L_0}} .
 \tag{26}
$$

Insert $B C^{1/2}\mathcal E_e C^{1/2} B$ in each marked step and rotate the product. If an unsandwiched multiplier is unbounded, (26) means this sandwiched expression, or finite representation cutoffs followed by convergence. At fixed cutoff the differentiated central kernels are smooth with summable character amplitudes. The diagonal operators by themselves need not be bounded, and $b s(U_p)\ge0$ pointwise does not require each multiplier in (25) to be positive.

For comparison, the infinitesimal rotation of the final embedded circle gives a Casimir multiplier $-(\partial_t^2D_e)(0)=nN\,c_\lambda/D$. Its kinetic plaquette insertion after division by $b$ is

$$
              \frac{nN}{D}
               \left(c_{\rm fund}\Re\operatorname{tr}U_p
                                - b\|k(U_p)\|^2\right),
 \tag{27}
$$

since the radial Laplacian acts on $w$ by the score square and the trace Hessian. In all fixed native moments (27) differs from $(nN/D)(D-2 b s(U_p))$ by $O_N(b^{-1})$ using the bounds of §5. This is insufficient after a factor $a^{-4}$. Formula (25) avoids that local error entirely. Reading a renormalized stress still requires the actual clover combinations, their matching and spatial terms. A single energy plaquette is not that tensor.

## 11. An isolated kinetic angle and its quantitative Gaussian limit

In the thermal trace of $\mathcal T'$ a single $D_e(g)$ in (24) multiplies the weight of the corresponding time-space plaquette by

$$
          \mathcal R_g(U_p)=\exp\{b\Re\operatorname{tr}[(g-I)U_p]\}.
 \tag{28}
$$

This follows by writing $C^{1/2}D_e(g)C^{1/2}=P_{\rm g}L_e(g) C P_{\rm g}$ between physical states. Leave the gauge average on the second endpoint to integrate the temporal link variables. Choose the orientation of $U_p$ for the left variable accordingly. Changing the inverse convention replaces $g$ by $g^{-1}$. The formula applies simultaneously on several isolated steps, keeping unmarked gaps for the original gauge averages. The posterior twisting variables are not sampled from a new ensemble.

**A quantitative envelope.** For any $g$ the elementary three-cube through the marked plaquette gives

$$
       s(U_p)\le5\sum_{p'\ne p}s(U_{p'}),\qquad
       s(g)\le 2s(gU_p)+2s(U_p).
$$

The sum uses the other five faces. The first inequality is the non-Abelian cube identity, expressing the sixth plaquette by five transported factors on the boundary, followed by chord Cauchy. The second is triangle Cauchy for $\|I-U\|^2=2s(U)$. Hence for example

$$
       s(gU_p)+\tfrac12\sum_{p'\ne p}s(U_{p'})
                          \ge s(g)/40+s(U_p)/20 .
$$

For $k$ marked plaquettes, each with a separate elementary cube strictly inside a distinct side-two reflection cell of a common tiling, this gives

$$
     0<\mathbb E_\omega\prod_{j=1}^k\mathcal R_{g_j}(U_{p_j})
          \le C_N^k\exp\left[-\frac b{40}\sum_j s(g_j)\right].
 \tag{29}
$$

Indeed dominate the remaining positive factors on each cube by $\exp[(19b/20)\sum_{p'\ {\rm on\ cube}}s(U_{p'})]$. Apply the chessboard estimate to those factors, using the pressure ratio at $b/20$ and $b$ as in §4. The same bound with a smaller exponent holds with a fixed power $1+\epsilon$ on each ratio, choosing for example $\epsilon=1/100$ so the remaining coefficient of $b s(U_p)$ in the exponential moment is still less than one. This proves uniform integrability on every indicated fixed list. For the two copies of one probe separated by $L_0/2$ steps, divisibility by four gives precisely the required placement. The isolation condition is essential. On a complete sheet of center twists the other faces used here would no longer be untouched.

**The matrix element estimate.** Put $g=\exp(iX/\sqrt b)$ for a fixed traceless Hermitian $X$ and write $F_p=\sqrt b\, k(U_p)$ in the local root frame. Taylor expansion gives

$$
        \log\mathcal R_g(U_p)=-\tfrac12\|X\|^2
                                    -\langle iX,F_p\rangle+o(1)
$$

in probability, where the skew metric on the last pairing is $-\operatorname{tr}$. By §5 the scalar on the right fluctuates with limiting variance $\|X\|^2/2$. By (29),

$$
      \frac{\operatorname{Tr}[(\mathcal T')^{L_0}D_e(g)]}
                   {\operatorname{Tr}(\mathcal T')^{L_0}}
                       \longrightarrow e^{-\|X\|^2/4}=:c_X .
 \tag{30}
$$

For two opposite insertions $D_e(g)$ and $D_e(g)^*=D_e(g^{-1})$ the corresponding normalized trace tends to $c_X^2$. The two-patch argument uses their separate local root frames. In (28) each plaquette may be based on its own first vertex, with independent residual gauge conjugation there. The common orientation of the fixed matrix is harmless.

Let $P'=\mathcal T'/\Lambda_0$ and $\Pi_E'$ be its energy projection. Subtract $c_X I$ from the angle insertion in the two opposite positions. The resulting trace equals

$$
 \frac{\|(P')^{L_0/4}(D_e(g)-c_X I)(P')^{L_0/4}\|_{\rm HS}^2}
                   {\operatorname{Tr}(P')^{L_0}}
                             \longrightarrow 0 .
$$

The trace bound in §6 implies $\|\Pi_E'(D_e(g)-c_X I)\Pi_E'\|\to0$. This is a **two-sided energy compression**. One angle on one isolated link can still take a low-energy state out of the low band. For arbitrary $g$, (29) applied at the two opposite positions yields the operator estimate

$$
         \|\Pi_E'D_e(g)\Pi_E'\|\le C_{E,T}\exp[-b s(g)/40].
 \tag{31}
$$

This includes center elements other than identity, since this is an isolated link.

Write $M_{q,e}$ for the Fourier effect of $h(t)$ on this one link. Since $s(h(t))=n(1-\cos t)+1-\cos(nt)$ has its sole zero in $[-\pi,\pi]$ at zero, (30)–(31) give by dominated Fourier inversion

$$
    \boxed{\quad
       \sup_{q\in\mathbb Z}
       \left\|\Pi_E'\big[\sqrt b\,M_{q,e}
             -\phi_{nN/2}(q/\sqrt b) I\big]\Pi_E'\right\|\longrightarrow0 .
         \quad}
 \tag{32}
$$

There is **no residue restriction** on a single link, unlike (19). Formula (31) also implies
$\|\Pi_E' \mathcal P_{\lambda,e}\Pi_E'\|\le C_{E,T} d_\lambda^2 b^{-D/2}$ by (24) and one group Gaussian integral. The central limit variance is different from (13) because the angular rotation here cuts only the kinetic factor. This supplies a diagnostic of the placement dependence of the measured angular stiffness.

## 12. Resolving the complete recursive Cartan record

One can sharpen (32). Even measuring the entire single-link representation at this midpoint loses its dependence on the bounded-energy state at leading order. For an arbitrary unit $\psi$ in $\Pi_E'$ let $p_\psi(\lambda)=\langle\psi,\mathcal P_{\lambda,e}\psi\rangle$. Put

$$
          \pi_b(\lambda)=
          \frac{d_\lambda^2 e^{-c_\lambda/b}}
                       {\sum_\mu d_\mu^2 e^{-c_\mu/b}} .
$$

Then

$$
    \boxed{\quad
       \sup_{\psi\in\Pi_E',\ \|\psi\|=1}
                \sum_\lambda |p_\psi(\lambda)-\pi_b(\lambda)|
                            \ \longrightarrow\ 0 .
           \quad}
 \tag{33}
$$

This is a distribution of measurements at one link. Replacing the complete Wilson transfer by a heat-kernel action would require much more.

Here are the Fourier details. Let $\rho_{\rm W}$ denote the Weyl vector, $\mu=\lambda+\rho_{\rm W}$ in traceless diagonal coordinates, and $c_G$ probability Haar density at zero in the orthonormal Lie chart. For Hermitian traceless $X$ define

$$
 \mathcal C_{\lambda,b}(X)=
     \frac{\chi_\lambda(\exp(iX/\sqrt b))}{d_\lambda}
           \prod_{\alpha>0}\operatorname{sinc}
              \left(\frac{\alpha(X)}{2\sqrt b}\right),
          \qquad\operatorname{sinc}(x)=\frac{\sin x}{x}.
$$

The roots are evaluated on the eigenvalues. The product is invariant under permutations. This function has modulus at most one, and for $X$ in a fixed bounded set differs from the normalized character by $O(\|X\|^2/b)$ uniformly in $\lambda$. Its normalized Gaussian average of component variance $v$ is exactly

$$
                  \exp[-v\|\mu\|^2/(2b)] .
 \tag{34}
$$

Indeed diagonalize $X$ with the squared Vandermonde density. In the Weyl determinant formula the sine denominator cancels against the sinc numerators. One remaining Vandermonde $\Delta(X)$ multiplies the alternating sum of plane waves at the permutations of $\mu/\sqrt b$, with coefficient proportional to $1/\Delta(\mu/\sqrt b)$. The polynomial $\Delta$ is harmonic on the trace-zero diagonal space. Applying its Laplacian would give an alternating polynomial of degree lower than the minimum alternating degree. Thus its Fourier transform times a Gaussian gives the same Vandermonde in frequency times the transformed Gaussian, as follows also by differentiating the Gaussian and deleting all lower trace contractions. Every permutation contributes equally. The frequency Vandermonde cancels, leaving (34) up to a constant depending only on the group. Scaling $X$ by $\sqrt v$ removes any other dependence on the variance. Take $\lambda=0$ and $b\to\infty$ to fix the constant at one.

By (24), (30) with two-sided compression and (31), local rescaling $g=\exp(iX/\sqrt b)$ now gives

$$
 \Pi_E'\mathcal P_{\lambda,e}\Pi_E'
   =d_\lambda^2 b^{-D/2}
        \left[c_G(4\pi)^{D/2} e^{-\|\mu\|^2/b}\Pi_E'
                                      +o_{\rm op}(1)\right].
 \tag{35}
$$

The error inside the bracket is uniform over $\lambda$. To justify it, first bound the integrated operator error by the integral of the operator-norm error, using $|\chi_\lambda|/d_\lambda\le1$. The outside-chart part is exponentially small by (31). In the chart restrict to any fixed scaled ball, apply (30) to the compression as proved below that formula, then remove the ball by the same Gaussian majorant. Replacing the normalized character by $\mathcal C_{\lambda,b}$ is harmless by the uniform estimate just given. Equation (34) at $v=2$ completes the calculation.

On $c_\lambda\le K b$ the errors in (35) sum to $o_K(1)$ by the dimension count of §4. On the complement use (27) to bound the actual thermal expectation of the one-link Casimir by $C_N b$. This follows also by differentiating the smooth characteristic at zero, using its nonnegative Fourier coefficients. The bound (18) for the isospectral transfer then bounds the tail of $p_\psi$ by $C_{T,E}/K$ uniformly. The leading weights of (35) have exponentially small tails in $K$ by the same dimension count on dyadic shells. Since $p_\psi$ sums to one and $\|\mu\|^2=c_\lambda+\|\rho_{\rm W}\|^2$, their total normalizer tends to one. This proves (33).

The energy multiplier (25) shows which scalar is hidden inside this law. For $c_\lambda\le K b$,

$$
             \mathcal E(\lambda)=
                   \frac D2-\frac{c_\lambda}{2b}+o_K(1) .
 \tag{36}
$$

For the denominator use the same local Fourier argument with $w(g)$, giving $a_\lambda=c_G(2\pi)^{D/2}b^{-D/2}(e^{-\|\mu\|^2/(2b)}+o(1))$. For the numerator insert $b s(g)\to\|X\|^2/2$ under the Gaussian. Differentiate the finite Gaussian identity (34) in its variance at $v=1$, including the derivative of its normalizer. This gives the ratio in (36) since the denominator on this set stays bounded away from zero after the common scalar is removed. Neither this approximation nor (33) can be multiplied by a diverging renormalization factor without another error estimate.

## 13. The first neutral response that survives the angular average

The fixed-physical-lag leading scalar of (30) has a computable **connected** correction at a different scale. Take two kinetic midpoint insertions on the same spatial bond, separated by $l\ge2$ fixed native steps, with angles $u/\sqrt b$ and $v/\sqrt b$ for real $u,v$. Their time-space plaquettes are parallel and have distinct base vertices. Let $G_l(u,v)$ denote the limiting normalized trace of the two insertions, taking the fine limit first at fixed $l$ and either of the physical sizes of §4. Write

$$
      c_l=\int \cos(lk_0)\frac{p_0^2+p_1^2}{\sum_\mu p_\mu^2}
                              \frac{d^4k}{(2\pi)^4}.
$$

Then the full answer is

$$
 \boxed{\quad
   G_l(u,v)=e^{-nN(u^2+v^2)/4}\,
       n\int_0^1(1-y)^{n-1}e^{c_l uv(N^2 y-N)}\,dy .
       \quad}
 \tag{37}
$$

In particular the connected part at $u=v\ne0$ is strictly positive.

To see this, use the two plaquette ratios (28) under the original probability. Independent site gauge changes at the two bases **separately conjugate** the two fixed $Q$ matrices in these ratios. Thus one may first use local transports to a common root for both plaquettes, and then choose two independent uniform orientations there. This is valid for field-dependent transports since the two conjugacy averages are invariant for each realized configuration. There is no assumption of independence of the physical plaquettes. Uniform integrability at fixed $u,v$ follows from the one-plaquette exponential moments and the chord bound on the linear terms, or from (29) when the placements fit. In the common frame the joint Maxwell covariance has diagonal $1/2$ and cross entry $c_l$ in each color. Its Gaussian moment generating function leaves the cross factor $\exp(c_l uv\,\operatorname{tr}(Q g Q g^{-1}))$ for one Haar relative rotation $g$. Using $Q=I-N e_N e_N^*$ gives $\operatorname{tr}(Q g Q g^{-1})=N^2|g_{NN}|^2-N$. The last column is uniform on the complex unit sphere, equivalently normalized independent standard complex Gaussians. The squared last component therefore has density $n(1-y)^{n-1}$, proving (37).

That variable $N^2y-N$ has mean zero and variance $(nN)^2/D$. Strict Jensen gives the sign once $c_l\ne0$. At small $c_l$ the connected part is

$$
 G_l(u,v)-G_l(u,0)G_l(0,v)
   =e^{-nN(u^2+v^2)/4}
       \left[\frac{(nN)^2}{2D}u^2v^2c_l^2+O_{N,u,v}(|c_l|^3)\right].
 \tag{38}
$$

It is the **square** of a propagating correlation that first remains after the gauge average. Equivalently, using the exact energy identity (26) and Gaussian fourth moments, the connected trace with the scalar multipliers (25) on the two links tends to $D c_l^2/2$ in this same limit. The calculation of that energy moment does not require differentiating a nonuniform remainder in (36).

For completeness put $\omega(\mathbf k)=2\operatorname{arsinh}(|\mathbf p|/2)$. At $l>0$ the constant term in the Fourier multiplier drops out, and the elementary one-dimensional Green function gives

$$
          c_l=-\int
             \frac{p_2^2+p_3^2}{2\sinh\omega(\mathbf k)}
                            e^{-l\omega(\mathbf k)}\,
                                 \frac{d^3\mathbf k}{(2\pi)^3}<0 .
$$

The Fourier denominator is $2(\cosh\omega-\cos k_0)$. At small spatial momentum the radial average of the prefactor is $|\mathbf k|/3+O(|\mathbf k|^3)$. Since $\omega=|\mathbf k|+O(|\mathbf k|^3)$ and is bounded away from zero outside a fixed small ball, rescaling gives $c_l\sim-1/(\pi^2 l^4)$ as $l\to\infty$ **after** the native limit. Thus (38) has a nonzero $l^{-8}$ leading term when $uv\ne0$. For $SU(3)$ its coefficient is $(9/4)u^2v^2 e^{-3(u^2+v^2)/2}/\pi^4$, and for $SU(4)$ it is $(24/5)u^2v^2 e^{-3(u^2+v^2)}/\pi^4$. These are unnormalized angular intensities in the chosen generator convention. At equal generator norm the dimension factor remaining in (38) is $1/(2D)$.

The result gives an actual neutral readout after subtracting the common angular scalar. A spatially local angle insertion commutes with the three center operations. The two-insertion formula is a thermal trace summed over the parent sectors, with a neutral transfer of charge between its two insertions. It is not a vacuum pole calculation. At every fixed $l$ the physical lag $la$ tends to zero. The iterated power law therefore neither proves nor refutes a positive mass at fixed nonzero physical lag. Recovering a small invariant-mass edge would require the subtracted and matched amplitude at $l$ of order $1/a$ and then at unbounded physical lags.

## 14. Quantitative raw scalar bound on the same trajectory

The leading calculation can be made uniform in the separation of two parallel temporal plaquettes. Assume the divisible-by-four family of §4 and $\min L_\mu\gg b^{1/100}$, as on the original shot. For any fixed $0<\gamma<1/400$,

$$
 \boxed{\quad
 \sup_{1\le l\le L_0/2}
 \left|\operatorname{Cov}_{\omega}\big(b s(U_{01}(0)),b s(U_{01}(l\hat0))\big)
                           -\frac D2 c_l^2\right|
                           \le C_{N,\gamma} b^{-\gamma}.
 \quad}
 \tag{39}
$$

This is also the connected kinetic multiplier measurement (26). The coarse power here keeps slack for the finite open-box comparison. It is not a proposed optimal ultraviolet exponent.

### Quantitative variance exhaustion

Put $r=\lfloor b^{1/100}\rfloor$. The open-box proof in §7 gives, uniformly for $1/2\le u\le2$,

$$
        V^{-1}\log\frac{Z(ub)}{Z(b)}
             =-\frac{3D}2\log u+O_N((1+\log b)/r).
$$

Indeed use the same boxes, trees and Gaussian determinants in both integrals. In the indicated chart the error $O(r^{34}/\sqrt b+r^{24}/b)$ is bounded per box and hence costs $O(r^{-4})$ per site. The cotree counts differ from $3V$ by $O(V/r)$ and the boundary lower comparison is the larger error. Two convex secants about $u=1$ of width $\sqrt{(1+\log b)/r}$ thus control the energy. The uniform fourth moments of the scaled curvature and the expansion of $k$ give

$$
      \sum_{\mu<\nu}\mathbb E\|F_{\mu\nu}(x)\|^2
                      =3D+O_N\big(\sqrt{(1+\log b)/r}\big).
 \tag{40}
$$

Translation invariance in the ordinary torus is sufficient for this sum.

Here is an estimate on one single scalar face coordinate $v$, in a frame with that face at the origin. On the infinite lattice use the positive Laplacian $\Delta$ and the lazy walk $P=I-\Delta/16$ componentwise. Let

$$
        G_r=\tfrac1{16}\sum_{l=0}^{r-1} P^l,\quad
          u_r=d^*G_r v,\quad w_r=d u_r=\mathcal P (I-P^r)v .
$$

The last equality follows at nonzero frequency by the curl projection. Both $u_r,w_r$ have support within $r+2$ of the origin and $\ell^1$ norm at most $Cr$ simply by positivity of the walk. Moreover $\|w_r-\mathcal P v\|_2\le C/r$ from the Fourier norm of $P^r v$ in dimension four. These stencils fit in the actual torus with slack. Here and below counting norms refer to deterministic test coefficients. Write $F(v)$ for the measured component in the common color frame.

The local derivative and score estimates [local Wilson limit (5)](../local-wilson-limit.md#3-local-score-and-bianchi-identities) have error $C_p(1+r)/\sqrt b$ per incidence in $L^p$ on this box. The proof uses the additive incidence in the leading derivative, and compares adjacent transports by $O(r)$ elementary plaquette swaps. Apply the corresponding Haar integration by parts with $u_r$ to a component $F(v')$ in the same patch. This gives

$$
 \mathbb E F(w_r) F(v')=\langle w_r,v'\rangle+O_N(r^2/\sqrt b)
$$

uniformly when $v'$ is one face coordinate within $3r$ of the origin. Applying it instead to $F(w_r)$ costs at most $O_N(r^3/\sqrt b)$ by the $\ell^1$ bounds on both tests. There is no sum over lattice sites outside these stencils. Thus

$$
 \mathbb E|F(v)-F(w_r)|^2
    =\mathbb E F(v)^2-\tfrac12+
                          O_N(r^{-2}+r^3/\sqrt b).
$$

In this formula $\| \mathcal P v\|^2=1/2$, and the linear error in $w_r-\mathcal P v$ cancels since $w_r$ belongs to the curl space. Summing the nonnegative left sides over the six faces and all colors and using (40) gives the individual bounds

$$
       \|F(v)-F(w_r)\|_{L^2}
         \le C_N\left(((1+\log b)/r)^{1/4}+r^{-1}
                                      +r^{3/2}b^{-1/4}\right)
         \le C_{N,\gamma} b^{-\gamma}.
 \tag{41}
$$

The same estimate holds in any ordered common frame within distance $3r$, using the same tested incidence bounds and the equality of individual diagonal color moments by gauge invariance at the root.

### Uniform two-patch use

For a fixed-degree product of individual face coordinates, replace **only the factor being integrated by parts** by $F(w_r)$ at its position. The error is $O(b^{-\gamma})$ by (41), Cauchy and the bounded moments of a fixed number of the other factors. Haar integration by parts contracts this factor with each of the others in the same frame at cost $O(r^2/\sqrt b)$ in the remainder. The deterministic pairing differs from the desired Maxwell contraction by $O(1/r)$ since $\|w_r-\mathcal P v\|_2\le C/r$. This gives the Gaussian recurrence with error $O(b^{-\gamma})$ at each fixed degree. The other coordinates remain individual plaquette readings through the induction.

When the centers are within $3r$ use the same ordered frame on an enlarged box of fixed multiple of $r$, with the harmless corresponding constant. For centers farther apart use two disjoint frames for their own fixed neighborhoods. The vector field used at one of them does not differentiate the other. The omitted infinite-volume cross contractions are $O(1/r)$ by the same finite-range approximation of $\mathcal P v$. This last argument applies to two *locally gauge-invariant* polynomials, whose values agree in those two separate frames. Replacing $b s(U_p)$ by $\|F_p\|^2/2$ costs $O(b^{-1})$ in each fixed moment, including products. Wick contraction now gives (39) in both cases. The estimate also applies to products of the local generator-averaged quantities $Y_e/b$ in (16), since those are polynomials in the finitely many transported curvatures with errors $O(b^{-1/2})$ in fixed moments by expanding the second derivatives at identity.

### Two scale consequences

For $l\to\infty$ with $l^8 b^{-\gamma}\to0$ the connected scalar measurement on the actual finite sequence is therefore

$$
      \frac{D}{2\pi^4 l^8}\,(1+o(1)).
$$

The leading loss between $l$ and $l+1$ is $8/l+o(1/l)$ if $l^9 b^{-\gamma}\to0$. For the latter use the same small-momentum integral in §13, now with the extra factor $1-e^{-\omega}$ to estimate $c_l-c_{l+1}$. These growing native lags still have shrinking physical length on the shot.

At the antipode $l=L_0/2$, (39) bounds the connected trace by $C b^{-\gamma}$. By positivity in the two opposite insertions and the finite trace input of §6,

$$
 \left\|\Pi_E'\left(\mathcal E_e-
                      \omega[b s(U_p)]I\right)\Pi_E'\right\|
                \le C_{N,T,E,\gamma} b^{-\gamma/2} .
 \tag{42}
$$

To justify the use with the multiplier (25), truncate to finite link labels first. The sandwiched operator $C^{1/2}\mathcal E_e C^{1/2}$ is the derivative kernel and the truncated versions converge, since its link Fourier amplitudes are absolutely summable with their dimensions. The complete finite-power traces converge as in (26), and restrictions to a bounded-energy band have a well-defined form limit by the positive heat factors on those energies. Equivalently a nonzero eigenvector of $\mathcal T'$ lies in the range of $C^{1/2}$ by its eigen-equation, so (25) defines the same quadratic form on that band. This proves (42) without assuming a bounded multiplier on all of Haar space. The estimate suppresses the bare scalar response. A power of $b^{-1}$ does not compensate its physical stress normalization.

## 15. Rate for the compressed sheet law

The same estimates give a speed for the principal angular comparison. Take a fixed physical box with the trace bound of §6, and the growth of the shot, in particular $M$ larger than every fixed power of $b$. For any $0<\xi<1/800$ the error in (19) is

$$
          \sup_q\big\|[\sigma M_q-N\phi_{\nu_N}(q/\sigma)
                    P^{(1)}_{q\bmod N}]\Pi_E\big\|
                             \le C_{N,T,E,\xi}\,b^{-\xi}.
 \tag{43}
$$

This rate is uniform in the integer label but is for the specified fixed physical geometry. Its constant need not be uniform in a thermodynamic limit.

Indeed put $v_*=(bM)^{-1}\sum_{e\in\Sigma}v_{\lambda_e}$. For any $0<\gamma<1/400$ the quantitative two-patch argument following (41) gives

$$
       \mathbb E_\rho|v_*-\nu_N|^2
                 \le C_{N,\gamma}(b^{-\gamma}+r^2/M),
                   \qquad r=\lfloor b^{1/100}\rfloor .
$$

For pairs farther than $3r$ the local rotation averages of $Y_e/b$ and $Y_f/b$ have product error $O(b^{-\gamma})$ and the same mean error. For the other pairs use the fourth charge bound and the $O(r^2)$ neighborhood count in the two-dimensional sheet.

At one link the mean sixth angular moment is at most $C_N b^3$ by differentiating the same positive endpoint weight six times as in (16). Equivalently use the sixth centered difference on the nonnegative Fourier measure. For each label list compare its product of characteristic functions at $u=t/\sigma$ with $\exp(-t^2 v_*/2)$. The one-link error relative to $\exp(-u^2v_\lambda/2)$ is at most $C |u|^3\mathbb E[|q_e|^3\mid\lambda]$ by Taylor and the mean-zero property. Each of the factors in the product has modulus at most one. Sum the errors in $L^2(\rho)$, using the sixth moments, and apply (18). With the variance bound just obtained this gives

$$
   \big\|\big[D(t/\sigma)-e^{-\nu_N t^2/2}\big]\Pi_E\big\|
        \le C_{N,T,E,\gamma}
                 \left(|t|^3 M^{-1/2}
                        + t^2(b^{-\gamma/2}+r/\sqrt M)\right).
$$

Integrate first on $|t|\le A\sqrt{\log b}$, then use (11) in the remaining central interval as in §6. Choose $\gamma>2\xi$ and $A$ sufficiently large. This proves (43). Summing on $|q|\le A'\sigma\sqrt{\log b}$ and using mass one plus the Gaussian tail gives the same range of powers for the total variation comparison in §6, starting with a slightly larger exponent. The Gaussian grid normalization differs from one by at most $O_N(1/\sigma)$ by the integrable derivative of the Gaussian.

Equations (39), (42) and (43) are three separate bounds. The rate in (39) measures a real connected neutral correlation through a short but growing native interval. Equation (42) controls its bare multiplier in a fixed physical band. Equation (43) controls a full angular charge law that includes the ground state. None establishes a positive mass for the renormalized neutral scalar.

## 16. A conditional mixed-Hessian estimate after site gauge projection

We ask which angular estimate survives integration over the temporal links. The following bound keeps arbitrary fixed endpoint configurations, including those outside a weak-field chart. Use skew matrices now with the real metric $-\operatorname{tr}$. For a one-step spatial bond $e:x\to y$ let $X_e,Y_e$ be the two endpoint values and $V_x,V_y$ the temporal transports. Put

$$
   R_e=X_e V_y Y_e^{-1} V_x^{-1},\qquad
   \ell=b\sum_e\Re\operatorname{tr} R_e,\qquad
   K(X,Y)=\int e^\ell\,dV .
$$

The constant in the weight is immaterial here. On a private half, keep the wall temporal links fixed and integrate all private $V_x$. Each free site has at most six kinetic staples. Use a simple spatial graph, with no self or parallel bonds. For endpoint variations $X_e\mapsto e^{tA_e}X_e$ and $Y_e\mapsto e^{tB_e}Y_e$ define the score

$$
       S(A,B)=b\sum_e\Re\operatorname{tr}
                ( A_e X_e V_yY_e^{-1}V_x^{-1}
                         -X_eV_yY_e^{-1}B_eV_x^{-1}).
$$

All expectations in this section are conditional on the endpoints and fixed wall and exterior data. Let $I_{\rm int}$ denote the sum of $\|A_e\|^2+\|B_e\|^2$ over bonds with both vertices free. For $b\ge1$ and $N\ge3$,

$$
       \boxed{\quad
       \operatorname{Var}_{V\mid X,Y} S(A,B)
                       \ \ge\ \frac{c_N}{b}\, I_{\rm int}.
              \quad}
 \tag{44}
$$

This is the positive term in the Hessian of the **logarithm** of the projected kernel. Its sign reverses for the negative log. The estimate holds for every endpoint direction, including those selected by the given data.

### Isolating a single bond

First freeze every temporal link except a pair at neighboring free vertices. Up to single-variable terms and a constant the score divided by $b$ is

$$
 F(V_x,V_y)=\Re\operatorname{tr}
           \left[X_e(C V_y-V_y D')Y_e^{-1}V_x^{-1}\right],
 \qquad C=X_e^{-1}A_eX_e,\quad D'=Y_e^{-1}B_eY_e .
$$

Let $R^2=\|C\|^2+\|D'\|^2$ just in this calculation. Write $T_a$ for an orthonormal skew Lie basis and use left multiplication derivatives on $V_x,V_y$. Use the collection of derivatives $D_\zeta$ consisting of one derivative at $y$ and either one or two ordered derivatives at $x$. All kill every single-variable term. I obtain the pointwise inequality

$$
 \sum_\zeta|D_\zeta F|^2
       \ge c_{\rm alg} R^2,\qquad
 c_{\rm alg}=\min\!\left(1,\frac{N^2-4}{2N}\right)
                                       \frac{N^2-4}{N}.
 \tag{45}
$$

To see this consider first the real Frobenius frame on complex matrices at $V_x$ consisting of $T_b V_x,T_bT_c V_x$. Its squared response to any matrix dominates $\min(1,(N^2-4)/(2N))$ times the squared projection off the single unit vector $iV_x/\sqrt N$. Right multiply by $V_x^{-1}$. The first derivatives give precisely the traceless skew part. In the second derivatives symmetrize $b,c$ at no increase of the sum of squares. Put $H_a=-iT_a$. For the Hermitian part $W$ the remaining response is

$$
 \sum_{b,c}\left(\operatorname{tr} W\{H_b,H_c\}/2\right)^2
   =\frac{N^2-4}{2N}\operatorname{tr}W^2+
                    \left(\frac12+\frac1{N^2}\right)(\operatorname{tr}W)^2 .
$$

Indeed expand using
$\sum_a H_a ZH_a=(\operatorname{tr}Z)I-Z/N$ and
$\sum_a(\operatorname{tr}H_a Z)^2=\operatorname{tr} Z^2-(\operatorname{tr}Z)^2/N$.
Both follow by adding the normalized identity matrix to complete an orthonormal Hermitian basis.

The $y$ derivatives, with the fixed outer unitaries stripped off, give
$M_a=C T_a-T_a D''$, $D''=V_y D' V_y^{-1}$. The same completeness identities imply

$$
       \sum_a\|M_a\|^2=c_{\rm fund}R^2+
          \frac2N\langle C,D''\rangle
              \ge \frac{N^2-2}{N}R^2 .
$$

After the unitary changes the omitted direction is of the form $iU/\sqrt N$ with $U$ unitary. The total squared loss on this direction is at most
$\|C^* iU-iU(D'')^*\|^2/N\le2R^2/N$
by Bessel on the $T_a$. The ordered double derivatives give the entire product list, regardless of which order is named first. This proves (45). If a genuine central direction were admitted, the map $V_y\mapsto C V_y-V_y D'$ would vanish for equal scalar $C,D'$. The traceless condition is essential.

### Conditional integration by parts and simultaneous directions

Under the conditional two-site probability the adjoint of a left derivative $D_a$ is $-D_a-D_a\ell$. For every unit basis derivative $|D_a^2\ell|\le6b$. Haar integration by parts on powers of the score gives

$$
 \mathbb E |D_a\ell|^{2j}\le(2j-1)6b\,
                         \mathbb E |D_a\ell|^{2j-2} .
$$

In particular $\|D_a\ell\|_6\le4\sqrt b$. Every ordered derivative of $\ell$ of orders two and three on the tested sites is bounded in absolute value by $6b$, since at most six staples enter and the trace of a product with at least two unit basis matrices is at most one by Frobenius Cauchy. All derivatives of $F$ used after $D_\zeta$ have absolute value at most $\sqrt2 R$ by the same argument. The expansion of the at most three weighted adjoints gives at most $2\cdot3\cdot4=24$ terms. Products of score derivatives of total order at most three have $L^2$ norm at most $(4\sqrt b)^3$ for $b\ge1$, by Hölder. Thus

$$
             \|D_\zeta^*D_\zeta F\|_2\le 2200\, b^{3/2}R .
$$

There are $D^2(1+D)$ derivative lists, $D=N^2-1$. Since $D_\zeta S=bD_\zeta F$, (45) and adjoint integration give

$$
 b c_{\rm alg} R^2
    \le \mathbb E[(S-\mathbb E S)\sum_\zeta D_\zeta^*D_\zeta F]
    \le 2200 D^2(1+D)b^{3/2}R \sqrt{\operatorname{Var} S}.
$$

The right hand side uses the complete score including arbitrary single-site contributions in the two-site conditioning.

Partition the interior bonds into at most 85 classes of induced matchings. A bond conflicts with bonds touching either endpoint or a neighbor of either endpoint, hence there are at most $2(1+6)6$ candidates including itself. Greedy coloring suffices. For each class freeze the other temporal links. Distinct free pairs have independent conditional distributions since no kinetic plaquette couples them. The score is a constant plus a sum of the pair terms with their one-site terms. Its conditional variance is additive. Average over what was frozen and use total variance for each class. Averaging the class bounds proves (44), for example with

$$
               c_N=\frac1{85}
                      \left[\frac{c_{\rm alg}}{2200D^2(1+D)}\right]^2.
$$

This simultaneous estimate pays only the finite coloring, regardless of any dependence of the endpoint gradients on each other.

### The mixed block and the actual squared prediction loss

Write $\mathcal H_{XY}=\nabla_X\nabla_Y\log K$, and analogously for the pure blocks. The exact Hessian is the mean of the integrand log Hessian plus the score covariance matrix. The direct mixed part is

$$
       J_{XY}(A,B)=-b\,\mathbb E\sum_e
                 \Re\operatorname{tr}(A_e X_e V_y Y_e^{-1} B_e V_x^{-1}).
$$

On every bond with a free endpoint the direct part has absolute value at most $b\theta_f\|A_e\|\|B_e\|$, with
$\theta_f=\sqrt{6b/(6b+c_{\rm fund})}$.
In fact condition on the other temporal links. The displayed product is linear in one fundamental transport or its inverse, so [conditional pair (5)](conditional-pair-angular.md#3-uniform-color-transport-at-arbitrary-fixed-staples) applies. Likewise both direct pure blocks are bounded below by $-b\theta_f I$ on these bonds. Every private spatial bond has at least one free endpoint. Put $\mathcal P_{\rm int}$ for restriction to the interior bonds. By (44) and a positive block matrix Cauchy inequality one obtains

$$
 \begin{split}
 R_X&=\mathcal H_{XX}+b\theta_f I-(c_N/b)\mathcal P_{\rm int},
       \qquad R_Y=\mathcal H_{YY}+b\theta_f I-(c_N/b)\mathcal P_{\rm int},\\
   |(\mathcal H_{XY}-J_{XY})(A,B)|^2
                       &\le R_X(A,A)\,R_Y(B,B).
 \end{split}
 \tag{46}
$$

Here $\mathcal P_{\rm int}$ in a quadratic form means the orthogonal indicator of those bonds. The direct Hessian estimate is diagonal in the bond indices before the score term is added. Only the covariance has created cross-bond terms.

A value estimate follows in the original law for two adjacent private spatial layers. Condition on the remaining data leaving free the two layers and their intervening temporal links. Include both spatial walls with all their time links and the entire other arm among the pins if desired. After integration of the intervening links the density is $w_X(X)K(X,Y)w_Y(Y)$ up to a constant. Each $w$ contains one full spatial action and the exterior temporal staples of the indicated face. The absolute Hessian upper price for the negative log of each $w$ is $17b$ by the link count of [the ConnesKK comparison (K5)](interval-and-lifts.md#4-a-value-estimate-for-the-measured-pair), before multiplying by two. Require enough temporal length that the two exterior staples are distinct from the joining ones.

Let $\Phi=f(X)-g(Y)$ for scalar functions allowed to use the fixed data. Put $I=\mathbb E(\|\nabla f\|^2+\|\nabla g\|^2)$, $H=\mathbb E(\|\nabla^2 f\|^2_{\rm HS}+\|\nabla^2 g\|^2_{\rm HS})$ and $I_{\rm int}$ for the expected interior portion of $I$. For smooth functions the weighted Bochner identity on this product of link groups gives

$$
 \boxed{\quad
 I^2\le \mathbb E|\Phi|^2\,
       \left[H+(17b+2b\theta_f+N/2)I-(c_N/b) I_{\rm int}\right].
       \quad}
 \tag{47}
$$

Indeed use Cauchy on the weighted Laplacian of $\Phi$ and its integrated square formula. The Ricci coefficient in this metric is $N/2$. The full direct kinetic log Hessian is bounded below by $-2b\theta_f I$ using the two pure blocks and the mixed estimate. The covariance in (44) improves the bound in the indicated sign. One can average (47) over pins, with arbitrary nonnegative weight measurable on the pinned data, by Cauchy before the final integration. For a conditional predictor $f(X)=\mathbb E[g(Y)\mid X,\text{prescribed pins}]$ use the same functions in the subsequent finer conditioning. The cost on the right is then the prediction loss on that prescribed observation.

Equation (47) concerns the two **separate** endpoint gradients, whereas (K5) concerns their transported difference. In particular (47) retains a strictly positive non-Abelian subtraction in the integrated one-step calculation, even in a direction picked after the allowed pins. It does not force the gradient norm of the actual neutral observable, or control its Hessian relative to the norm. These are still needed to lower-bound the fraction of physical energy that must be lost at late times.

## 17. A direct comparison with the actual Abelian flux of the subgroup

One can quantify what changed between the two actions without any isolated-link interpretation. Use the same bare coefficient $b$ and the same finite torus. In the $H$ integral (1) let $Z_H(t)$ be the temporal join by $h(t)$ across the entire direction-1 sheet. Now the operation commutes with the transfer. With the convention of §3,

$$
       \frac{Z_H(t)}{Z_H(0)}
                 =\sum_{q\in\mathbb Z} p_H(q)e^{iqt},\qquad
       p_H(q)=\frac{\operatorname{Tr}\mathcal T_H^{L_0} P_q^H}{Z_H(0)}
$$

for **conserved** electric projections $P_q^H$. The ratio is real positive by the actual twisted integral.

Because $h$ is central in $H$, its plaquette angle can be spread uniformly over all $L_0L_1$ positions on the $01$ torus. More explicitly the difference between the original single-sheet angle field and the constant $t/(L_0L_1)$ has zero sum on that two-torus. It is the discrete curl of a periodic real one-cochain. One can first remove the zero-mean part in coordinate 0 by periodic summation in that coordinate, then remove the remaining zero-mean function of coordinate 1 by periodic summation there. Extend the cochain unchanged to the two spectator axes and multiply the corresponding links by these central angles. This Haar change of variables affects no other orientation. The total log weight in the uniform prescription has second derivative in $t$ bounded below by
$-b\,\operatorname{tr}Q^2\,L_2L_3/(L_0L_1)$,
using unitarity at each plaquette. The first derivative of the partition ratio vanishes at zero by reversal, and the log partition Hessian has a further nonnegative score variance. Thus

$$
 \boxed{\quad
   \frac{Z_H(t)}{Z_H(0)}\ \ge\
   \exp\left[-\frac{b nN M}{2L_0L_1}
                 {\rm dist}(t,2\pi\mathbb Z)^2\right],
    \qquad
           \operatorname{Var}_{p_H}q\le \frac{b nN M}{L_0L_1}.
       \quad}
 \tag{48}
$$

This is a nonperturbative finite-volume statement for the mixed $H$ action, including its quotient identification. No hypothesis about the infrared phase of a standalone compact $U(1)$ theory enters.

By (15), the corresponding variance of the measured integer for the full bare $G$ sheet is $\nu_N b M(1+o(1))$. At fixed aspect ratio and $t=u/\sqrt b$ with $u\ne0$, (48) gives a strictly positive lower bound independent of the mesh. The $G$ characteristic in (11) then vanishes at least exponentially in $M$. For a fixed angle off the center, (21) also makes the coherent $G$ overlap divided by the $H$ ratio tend to zero when $M/b\to\infty$ at fixed shape. These comparisons concern the two **actual integrals** at the same $b$. They demonstrate the loss of a spreadable continuous flux. In the parent theory an attempt to move the sheet by that same Abelian one-cochain rotates off-block link components and changes other plaquettes. The only exact common protected operation in this family is the discrete center. A global gauge rotation with identical action on an entire physical state is yet another operation.

The change in variance is consequently a measurement of charge conversion and short-distance noise. It is not a transfer eigenvalue comparison between the two theories. In particular neither the sharp fraction (6), the true twist comparison (48), nor the positive missing-information term (44) gives an explicit positive physical gap in the common scalar sector.
