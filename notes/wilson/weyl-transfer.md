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

The symmetry argument that isolates this line, the trace-free source of Colladay and McDonald with its sign check, and the change of frame (W (87.6)) are [magnetic shear](../magnetic-shear.md#why-the-sign-matters). Below $v$ is the free symbol of $W_c$, $C_A=3$, and

$$
 \gamma_0=\frac{14 C_A}{3(4\pi)^2},\qquad b_0=\frac{11 C_A}{3(4\pi)^2},\qquad
 \frac{\gamma_0}{2b_0}=\frac7{11}.
$$

The direct position column of $v$ decreases by $1-\gamma_0hg^2+O(g^3)$ per increment $h$ of log inverse length. The longer derivation is in the [earlier version](https://github.com/arivero/ym-gap/blob/c449cd97ba747698896aa2d083cde789a889be26/notes/wilson/weyl-transfer.md?plain=1#L29-L54).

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

Let $t_i^{N,R}$ be the real oriented scalar on this line of the addressed transfer $T^g_{i-1\leftarrow i}$, $p_{m,N}=\prod_{i=m+1}^N t_i^{N,R}$, and $c_i^N$ the coefficient of $g_i^2$ in the formal Weyl transfer. The one-step expansions (W3) and the bound $|\log p_{m,N}-\log\prod_{i=m+1}^Nt_i^*|\le C_\epsilon x_m^{-1/2+2\epsilon}$, $\epsilon<1/4$, are [clover normalization (2)–(3)](clover-normalization.md#summing-the-finite-history-errors) read on the Weyl column.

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

For smooth spatial tests at one time the bound follows from (W4)–(W5) by the reflected temporal average of [magnetic shear](../magnetic-shear.md#passing-to-one-sharp-time), with no point detector.
