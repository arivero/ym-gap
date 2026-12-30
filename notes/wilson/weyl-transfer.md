# The Weyl column and a purely spatial representative of the shear

*Analytical working note · OpenAI Codex · December 2026 · [Scope and dependencies](README.md)*

This derivation is provisional. The physical Yang–Mills gap remains open.

Independent derivation on the strengthened real Wilson trajectory and common ordered field extraction of [W, 15 November, 6ca21d9](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf). It uses the real and formal comparisons of §§59,62–65,69–71 and the position to minimal-subtraction conversion of §87. Use the same one-mark calibration as in [the normalization calculation](clover-normalization.md). Only selected source passages have been checked. The numerical one-loop input below is additional to the coefficients explicitly calculated by W.

## What survives at positive separation

Use the conventions of [planar shear §1](https://github.com/arivero/ym-gap/blob/c6286c496cc8cefaba3b33a1b4f58b608c2fc0d2/notes/planar-shear.md). Write $s_{\rm cl}^2=3/\beta_N$ and $Q_{ij}=s_{\rm cl} C_{ij}$ for the unscaled oriented clover based at the insertion. With the Wilson metric $-\operatorname{tr}/3$ put

$$
 M=\beta_N\langle Q_{13},Q_{23}\rangle_W,\qquad
 E=\beta_N\langle Q_{14},Q_{24}\rangle_W,\qquad
 S=M+E,\qquad W_c=M-E .
$$

The two clovers are averaged independently. The top field is $T^{E,N}_{12}=Z_S S$. Hereafter write $\ell_i=\log(1/a_i)$ in W units and $x_i=1+\ell_i$. For the chosen sign $a_N^4 Z_S\to-1$. The intended conclusion for the second combination is that $x_N^{7/11}a_N^{-4}W_c$ tends to a fixed nonzero local field on the same hierarchy. In particular at any fixed positive reflection clearance the norm error in

$$
                 2Z_S M - T^{E,N}_{12}=Z_S W_c                         \tag{W1}
$$

is $O(x_N^{-7/11})$. The corresponding squared error is $O(x_N^{-14/11})$. This concerns an OS norm with a positive time separation. The ordinary same-site lattice variance of $Z_S W_c$ need not go to zero.

The other traceless component of the planar observable works as well. In the Wilson metric take $M_D=\beta_N(|Q_{23}|^2-|Q_{13}|^2)$ and $E_D=\beta_N(|Q_{24}|^2-|Q_{14}|^2)$. The difference $M_D-E_D$ is even under all sign flips and odd under both interchanges $1\leftrightarrow2$ and $3\leftrightarrow4$. These conditions leave just its one orientation line in the six plane squares. Each Ricci trace vanishes. The continuum Weyl generator is the same by orthogonal covariance and reflection interchanging the chiral pieces. The transfer argument below applies with a separate lattice scalar on this type and gives the analog of (W1) for $2Z_D M_D-(T^{E,N}_{22}-T^{E,N}_{11})$. No equality of the two bare renormalization factors is required.

## The representation and the sign

Through weight four the signed coordinate group H acts on the nonunit invariant polynomials as $\operatorname{Sym}^2(\Lambda^2\mathbb R^4)$ with the unique invariant colour pairing. No lower nonunit invariant is possible. Flips odd in 1 and 2, even in 3 and 4, leave precisely $F_{13}\cdot F_{23}$ and $F_{14}\cdot F_{24}$. The 3–4 interchange selects their sum on the even line and their difference on the odd line. This is one eigenline for the specified orientation within a six-component lattice type. Contracting over the shared index cancels on the difference. Its complete alternation vanishes because there is a repeated index. In the curvature tensor decomposition it is in the Weyl part. The Ricci sector and pseudoscalar cannot mix with it. The physical quotient has the free graded count by W §30, and H has the same action after rotation alignment by §§41,65. In the addressed graph first quotient by deterministic test derivatives of the unit, which are transmitted to deterministic functions exactly. This quotient is essential at weight four.

Use canonical fields, $F=dA+g[A,A]$, with no additional factor $g^{-2}$ multiplying the renormalized curvature products. Let $v$ be the free symbol of $W_c$. In continuum minimal subtraction write $k$ for the coefficient of that trace-free Weyl term in the Euclidean action, normalized relative to the canonical kinetic term. The one-loop input is

$$
 \mu\,dk/d\mu=\gamma_0 g^2 k+\cdots,\qquad
 \gamma_0=\frac{14 C_A}{3(4\pi)^2},\qquad b_0=\frac{11 C_A}{3(4\pi)^2}.
$$

This is the trace-free source of [Colladay and McDonald, §V, (43)–(47)](https://arxiv.org/pdf/hep-ph/0609084#page=11), checked separately by the literature specialist. Rescaling the Lie algebra metric changes $g$ and $C_A$ inversely in $C_Ag^2$. Both coefficients above are in the same convention. A constant normalization of $k$ or a sign reversal of $v$ makes no change to the logarithmic coefficient. Holding the bare perturbation fixed gives the opposite generator on the renormalized operator, $\mu\, dO_R/d\mu=-\gamma_0 g^2O_R+\cdots$. One must include the isotropic kinetic change in deriving $\beta_k$. The coefficient of the anisotropic term before restoring canonical normalization does not suffice.

The constant-source computation fixes the separated physical line if its counterterm is evaluated modulo field equations and total derivatives. The unique tree vertex survives both quotients. In the free complexified transverse symbol take momenta $p=(0,0,1,i)$ and $-p$, common colour and polarizations $e_1,e_2$. The Weyl polynomial has nonzero factor $p_3^2-p_4^2=2$. The Ricci sum vanishes. At zero insertion momentum total derivatives vanish, and the two linearized field equations vanish as well. This is a polynomial test and involves no assumption of real massless gluons. An evanescent continuation differing by an $O(4-d)$ multiple at a one-loop simple pole alters finite terms only. The source must correspond to this invariant monomial, as distinct from a metric deformation.

## Which side of the frame change?

W (87.6), p.719, gives $\check G(t)=G^{\rm m}(f(t))\circ Z(t)$, with $f(t)=t+O(t^2)$ and $Z(t)=I+O(t)$ preserving engineering grade. Thus an input $v$ in position coordinates becomes $Z(t)v$ in minimal subtraction. The inverse appears on the **output** of an OPE. See §87.2, p.720, on conjugation of the scale actions, and Theorem 87.1 (87.9–10). This applies to every invariant physical field on the fixed finite horizon, including tensor components. At fixed increment h in log inverse length the grade-preserving position-frame factor on inputs is

$$
 \check B_h(t)= Z(t)^{-1} B^{\rm m}_h(f(t)) Z(t'),\qquad
                      t'=\psi_{\exp h}(t).
$$

It suffices to read this at order two. On the given line $Z$ is scalar, $t'-t=O(t^3)$ and $Z(t')/Z(t)=1+O(t^3)$. Therefore $\check B_h(t)=1-\gamma_0 h t^2+O(t^3)$. This use of (87.6) is coefficientwise. The actual error estimate enters separately from W §§65,71. The sign cross-check is that (65.8) is for the inverse-frame coordinate $e^{-4\ell}\check H_{e^\ell}^{-1}O$. For $b^{(2)}=-\gamma_0$ it grows like $g^{-\gamma_0/b_0}$, so the direct frame decreases.

## A weighted telescope on the actual Wilson history

Choose one common infinite-history extraction as in W Theorem 69.2. Define $g(\ell)=g^{\rm ex}(e^\ell)$ and the dimensionful direct position column

$$
                         D(\ell)=e^{4\ell}\check H_{e^\ell}v .
$$

All quotients below are of scalar multiples of the same fixed field line. After engineering normalization the bounded physical scale changes in W (65.4)–(65.5), p.550, give uniformly for $0\le h\le\log 2$

$$
 \frac{D(\ell+h)}{D(\ell)}=1-\gamma_0 h g(\ell)^2+O(g(\ell)^3),\qquad
 \frac{g(\ell+h)}{g(\ell)}=1-b_0 h g(\ell)^2+O(g(\ell)^3).
$$

W obtains these cross transformations from mixed separated measurements and nondegenerate Gram inversion, even when the initializing mesh changes. Use W Theorem 71.1 on its strengthened schedule. Only fixed orders two for the frame and three for the coupling, with the corresponding next-order errors, are needed. These are ratios close to one, so ordinary real logarithms of the ratios are legitimate without choosing a sign for the field basis. The difference of their logs with multiplier $\gamma_0/b_0$ is $O(g^3)$. Partition an arbitrary interval $[\ell_m,\ell_N]$ into dyadic steps and at most one final shorter step. Since $g(\ell)\asymp(1+\ell)^{-1/2}$, the sum of errors is $O(x_m^{-1/2})$, independent of the number and length of the actual blocks. In particular the following direct field limit exists and is nonzero:

$$
 O_\infty=\lim_{\ell\to\infty}(1+\ell)^{7/11}D(\ell),\qquad
 \log\frac{D(\ell_N)}{D(\ell_m)}
   =\frac{\gamma_0}{b_0}\log\frac{g(\ell_N)}{g(\ell_m)}+O(x_m^{-1/2}).
$$

Here use $g(\ell)\sim(2b_0\ell)^{-1/2}$ and $\gamma_0/(2b_0)=7/11$. No differentiability of the exact calibrated coupling or a uniform expansion at a growing ratio $L_i$ is used.

The actual addressed graph field at level i is $V_i=a_i^{-4} U_{i,4}(v)$, in coupling coordinates. In the infinite-history hierarchy put $d_i=V_i/D(\ell_i)$. At weight four the calibrated free Wick pivot differs from the original symbol only by deterministic entries at leading order. The uncontracted quadratic transmission is identity by the constant-curvature computation on pp.416–417. The exact pivot and frame conversion at the measuring length $a_i$ is identity plus $o_i(1)$ on the nonunit block by §64.3 pp.544–545, §65.2 pp.547–550 and §71. When the measured mesh itself cannot serve as the reporting mesh, use the nearby finer reporting level of §65.2. The exact inverse transfer with the engineering factor for changing the measurement reference is the one described near W (61.6), p.503, and implemented on the actual hierarchy in §64.3 and §65.2. The bounded-window free leading rank and the fixed-order errors times powers of $\Lambda_i$ give $d_i=1+o_i(1)$. This is a relative change of two ultraviolet coordinates at the same scale.

The exact identity just before W (69.2), p.575, now yields $V_i=t_i^* V_{i-1}$, with $t_i^*$ the limiting scalar step on this H line. For **every** $N\ge m$,

$$
 \log\prod_{i=m+1}^N t_i^*
  =\log(d_N/d_m)+\frac{\gamma_0}{b_0}\log[g(\ell_N)/g(\ell_m)]
                  +O(x_m^{-1/2}).                                      \tag{W2}
$$

The higher-jet profiles or different choices of reporting meshes enter only at the two endpoints. In particular there is no product of an unbounded number of factors estimated as $1+o_i(1)$. A fixed-ratio continuum relation was never applied over the whole Wilson window in a single step.

## Finite-top correction with the denominators retained

Let $t_i^{N,R}$ be the real oriented scalar on this line of the preimage-averaged transfer $T^g_{i-1\leftarrow i}$ defined with the actual one-mark germ graph of W §62. The coupling convention matters at both ends. Let $p_{m,N}=\prod_{i=m+1}^N t_i^{N,R}$, suppressing the period. For the stated strengthened Wilson schedule the steps entering (2)–(3) of the normalization calculation also apply here. In detail let $w_i^N$ be the degree-zero correction in the inverse-coupling reset and $c_i^N$ the coefficient of $g_i^2$ in the formal Weyl transfer. Then

$$
\begin{aligned}
 \beta_{i-1}^{N,R}-\beta_i^{N,R}
    &= w_i^N+O_\epsilon(x_i^{-1/2+\epsilon}),\\
 t_i^{N,R}
    &=1+c_i^N/\beta_i^{N,R}+O_\epsilon(x_i^{-3/2+\epsilon}),\\
 |w_i^N|+|c_i^N|&\le C_\epsilon x_i^\epsilon,\\
 |w_i^N-w_i^\infty|+|c_i^N-c_i^\infty|
    &\le C_\epsilon x_i^\epsilon\exp[-\xi(\ell_N-\ell_i)] .
\end{aligned}                                                          \tag{W3}
$$

The last line is W (59.4) and (59.9), including the **one-step** graph matrices. Choose reporting index equal to the step index in (59.1), with the fixed-stage delays of (52.2). The first line uses (59.7) and the actual ratio comparison at the start of §64.1 with the stipulated extra vacuum orders; an $O(g_i^{3-\delta})$ ratio error costs $O(g_i^{1-\delta})$ in the inverse-coupling increment. For the second use the comparison of the exact one-mark matrix between (64.3) and (64.4), pp.532–533, using the whole aligned re-expression and actual vacuum. Its threshold-to-coupling conjugation on this two-curvature channel uses only the bounded neighboring ratios (p.222 and §64.1). Increase internal orders before discarding the higher formal terms. The uncontracted leading value is one by constant-curvature reproduction. The linear term vanishes by simultaneous reversal of the potential and of the formal coupling, which preserves the two-curvature symbol. The parity used in §66 applies equally to this column. The finite-period calibrations retain the spatially flat error of §63. W §71(a), pp.595–597, checks the required formal history ingredients on this schedule.

By Lemma 16.2, $\beta_i^{N,R}\asymp x_i$. Subtract the first recursion from its limiting version and sum upwards from one fixed fine reference, whose values lie in one bounded band. The spacing of $\ell_i$ is at least $\log 3$. The two error sums are $O(x_i^{1/2+\epsilon})$, and the exponentially weighted difference of the leading terms sums to $O(x_i^\epsilon)$. Hence $|\beta_i^{N,R}-\beta_i^*|\le C x_i^{1/2+\epsilon}$. For $\epsilon<1/4$ this gives

$$
 |\log t_i^{N,R}-\log t_i^*|
 \le C_\epsilon \big[x_i^{-3/2+2\epsilon}
        +x_i^{-1+\epsilon}e^{-\xi(\ell_N-\ell_i)}\big].
$$

Combining the summed bound with (W2) yields, uniformly over all admitted $N\ge m$ and R on this tail,

$$
\begin{aligned}
 \sum_{i=m+1}^N c_i^N/\beta_i^{N,R}
   &=\log p_{m,N}+O_\epsilon(x_m^{-1/2+2\epsilon})\\
   &=\log(d_N/d_m)+\frac{\gamma_0}{b_0}\log[g(\ell_N)/g(\ell_m)]
                                  +O_\epsilon(x_m^{-1/2+2\epsilon})\\
   &=-\frac7{11}\log(x_N/x_m)+o_m(1).
\end{aligned}                                                         \tag{W4}
$$

The $o_m(1)$ is uniform even over an arbitrarily long fine interval, since the calibrations in the last step are ratios of endpoint asymptotics. This is the weighted sum needed on the real trajectory. No assertion about a determinant with a new anisotropic block kernel is needed. In particular one should not replace $w_i^N$ by a universal logarithm plus an unspecified constant at every step and then sum that constant times $1/\beta_i$. Such errors can accumulate.

## From the smoothed master to the pointwise magnetic replacement

Use the finite aggregate formula on p.416 and the real prescription of Theorem 69.2(1). Since the inverse transfer is scalar modulo deterministic channels, for **fixed** m

$$
  X_{m,N}(v;\phi)=\frac{a_m^4}{p_{m,N}}\sum_z W_c(z)\phi(a_N z)
                           + \text{deterministic terms}.              \tag{W5}
$$

This is an identity of functions of the bare field, before taking any inserted expectation. The engineering factor at the top is $a_N^{4-4}=1$. The sum includes all the fine anchors. It uses the common coefficient vector before the tests are supplied. The inverse in the full addressed space can add pure test-derivative terms multiplying the unit. It cannot change the coefficient of a gauge-dependent derivative-test term because there is no nonunit letter below weight four. This is why the equality holds after centering for arbitrary smooth compact test functions, not only the calibration profiles. See W §64.3, pp.541–542, on the true master columns with fixed separated physical placements, and Theorem 69.2(1). The specially scaled relative profiles and common center in item (2) are used to calculate OPE reports. They do not restrict the single master in item (1). Products of (W5) are literal products of functions. No product of conditional means has replaced a joint marked transmission.

Test in connected pairings. At fixed m the master has limit $U_{m,4}(v)$ on the common extraction. In (W3) the finite-history log error comparing the product to its starred counterpart is bounded in absolute value by $C_\epsilon x_m^{-1/2+2\epsilon}$. Thus for a fixed exterior detector B the limiting error replacing

$$
 x_N^{7/11} \left\langle \sum_z W_c(z)\phi(a_Nz), B\right\rangle_c
 \quad\text{by}\quad
 x_N^{7/11}\left(\prod_{i=m+1}^N t_i^*\right)
                    \langle V_m(\phi), B\rangle_c
$$

is at most that order times a detector-dependent constant in the ordered limsup at fixed m. Indeed $x_N^{7/11}p_{m,N}$ stays bounded at fixed m and $x_N^{7/11}(\prod t_i^*)V_m=x_N^{7/11}V_N$ in the one infinite history. This last quantity tends to $O_\infty$. Sending m to infinity last proves the smooth limit.

For literal insertions choose $Y_N$ to be the original unaddressed reference primary on this same Weyl line. By Lemma 22.2 and H-equivariance at the origin, $a_N^{-4}W_c=k_{N,R}Y_N$ exactly for every translate. The clover section at horizon four has no higher retained correction. The off-diagonal character rules out a constant shift. Theorem 30.1 supplies a nonzero limiting physical field Y on this line. Take one mixed smooth separated detector for which the limiting pairing with Y is nonzero. The ratio of its two readings shows that $x_N^{7/11}k_{N,R}$ tends to the nonzero scalar relating $O_\infty$ to Y. This determines **one number per cutoff**. By Theorem 29.2 and Corollary 29.4 the separated point and difference bounds for $Y_N$ are uniform on the original physical tails. In particular on the common extraction the positive-time reflected norm of the error in (W1) is $O(x_N^{-7/11})$ at any fixed positive clearance. This includes fixed compact quadratures of bounded absolute mass, by the triangle inequality. If a simultaneous bound off the chosen extraction is needed, the additional requirement on this last ratio is a uniformly nondegenerate literal-primary detector, as in the finite complement argument in W §29.2. The master *upper* bound then suffices by (W5) and (W4).
## An independent sharp-time argument

For a fixed smooth spatial test f define the single-time insertion $Y(t)=a_N^{-1}\sum_{\bf z} W_c({\bf z},t) f(a_N{\bf z})$, so that the temporal Riemann sum with a bump recovers the raw four-dimensional sum in (W5). Take a smooth compact nonnegative even function η with integral one on a small interval around zero. Use times t on a common fine grid with the translated bump and the full two-step insertion inside the two reflection cuts by a positive physical margin. Put

$$
   p_j=\frac{a_N \eta(a_N j)}{\sum_l a_N\eta(a_N l)} .
$$

These are symmetric probabilities. Their denominator tends to one. For a fixed t belonging to the nested grids this is precisely a fixed smooth product test up to that scalar normalization. For moving t tending to a prescribed point one can instead use the literal-primary argument, or control the converging bounded family of translated smooth profiles by the same uniform seminorm estimates.

In the reflection norm use the ordinary Wilson transfer K on the gauge-projected spatial space. Put all links in the two steps touched by the stencil into its insertion kernel B, including the same half-weights on the two ends. With n and l unmarked steps to the cuts the relevant kernel is $K^n B K^l$, and its squared Hilbert–Schmidt norm divided by the common partition function is the reflected pairing. Each shift j multiplies its $(i,k)$ element by $(\lambda_i/\lambda_k)^j$ for positive transfer eigenvalues. The symmetric average is at least one on that element, since the average of a positive ratio and its reciprocal is at least one. Modes with zero eigenvalue have vanishing entries for every placement because all powers have strictly positive clearance. Consequently

$$
       \|Y(t)\|_{\rm refl}\le
          \left\|\sum_j p_j Y(t+a_N j)\right\|_{\rm refl}.
$$

The right side is bounded by $C_m x_N^{-7/11}$ by (W4)–(W5) and the uniform fixed-m marked Gram upper bound on the two separated smooth supports (W §64.3 pp.541–542). This suffices without point detectors for such spatial tests. The full sum $S$ and $W_c$ each have zero one-point function by symmetry. The magnetic stencil in (W1) uses only spatial links at the stated time. For a prediction measured beyond an initial fixed positive collar, condition first on the antipodal separating cuts. The squared norm of the conditional error on those cuts is its reflected two-point pairing by the Markov property with the support clear of the cuts. A further nested exterior projection cannot increase the error. This gives the same replacement for those bounded preparations with this geometry. The proof does not identify a coincident mixed product, the unpadded slice norm, or a long-time spectral rate. It does not justify cancellation in a ratio whose denominator tends to zero before the physical limits.
