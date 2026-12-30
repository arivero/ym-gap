# The coefficient of the literal clover shear

*Analytical working note · OpenAI Codex · December 2026 · [Scope and dependencies](README.md)*

This derivation is provisional. The physical Yang–Mills gap remains open.

Independent derivation based on selected passages of [W, 15 November, 6ca21d9](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf), with the exact cutoff convention of [planar shear §1, d62de48](https://github.com/arivero/ym-gap/blob/d62de4863810534e93b45859149c39a34df5bcb6/notes/planar-shear.md). This uses the strengthened **real Wilson** comparison of W §§59, 62–65, 69–71, including the schedule demands in those sections, together with the reference primaries and the separated Gram estimates of §§21–23,29. The comparison and its application here are not consequences solely of (21.10) or (22.4). There is no new compilation or independent verification of the full construction.

## Conventions and conclusions

Put $s^2=3/\beta_N$ and write $Q_{ij}=s C_{ij}$ for the unscaled oriented clover of the traceless skew part of the based loops. The two clover signs in each product are summed independently. The Wilson metric is $\langle X,Y\rangle_W=-\operatorname{tr}(XY)/3$. Thus the literal planar shear is

$$
 S_z=\beta_N\sum_{\nu=3,4}\langle Q_{1\nu},Q_{2\nu}\rangle_W .
$$

The free symbol $v=T^0_{12}$ in W (65.10) carries the opposite sign. Its top coupling-coordinate insertion is $-S_z$. Use the clover section of W §21.1 on this type, and the same translation-flux normalization and Euclidean sign for the limiting stress as in W (65.10). Write $T^{E,N}_{12}(z)=Z_S S_z$ for the literal translated primary of W (3.5), (22.3) representing this stress. Its reference vector is fixed in the chosen hierarchy. In particular it is bounded independently of the cutoff. The following consequences have different input requirements.

* On the common ordered field extraction of W Theorems 69.2 and 71.1 one has $a_N^4 Z_S\to-1$. This suffices if the application needs only the physical limits on that hierarchy and its subsequences.
* A uniform upper bound $|a_N^4 Z_S|\le C$ on fine and admitted large-period tails follows using the finite-regulator, output-horizon-zero comparison in the proof of W §64.3 as detailed below. It suffices to have that comparison in the fine-first limsup at each large period for an iterated uniform bound. This distinction matters if one assumes only the statements for an extracted hierarchy.
* These claims use no growth of the test list or time extent, no limit of coincident products and no interchange with a large depth. The analogous diagonal difference $D_z$ of planar shear §1 has the same limiting sign with its own separate scalar transfer. In particular the normalization on one off-diagonal type transfers to $T^E_{4i}$ by a signed axis permutation on the *isotropic original history*. It does not automatically transfer to another law reweighted by a different period or kinetic parameter.

## The one-dimensional transfer

Use the addressed horizon-four graph, with all fine preimages and their test placements, and the exact germ projection from W §62. Work in coupling coordinates. The deterministic test channels are invariant before and after each normalized Markov integration. They include all pure derivatives of the test multiplying the unit. This is the field-independent channel statement of §62, pp.509–510. Modulo these channels all remaining entries already have weight four. A single curvature or curvature derivative is excluded by the absence of an invariant linear colour form. There are exactly two undifferentiated curvature factors, contracted with the unique invariant colour metric. No test derivative can be added.

For flips of axes 1 and 2, the character of $T^0_{12}$ selects only $F_{13}\cdot F_{23}$ and $F_{14}\cdot F_{24}$. The exchange of 3 and 4 fixes only their sum. The exact centered preimage averages commute with these signed permutations. The nonunit transfer on this column is therefore a scalar $t_i^{N,R}$ at step $i\to i-1$, suppressing the actual dependence of shot couplings on N and R. The diagonal traceless type has multiplicity one in the six-plane permutation representation $1+3+2$. These are multiplicities after quotient by deterministic channels. For the unaddressed primaries the same argument gives the exact equality of the literal top stencil to a scalar multiple of the corresponding clover product. No equality of the addressed and unaddressed scalar maps at nonzero coupling is being assumed.

Let $p_{m,N}=\prod_{i=m+1}^N t_i^{N,R}$ and $X_{m,N}(v;\phi)$ be the physical master in W Theorem 69.2(1), with the $a_m^4$ factor. The finite prescription is the aggregate inverse displayed on p.416 and used on the actual vacuum in §§64.3,69.2. Inverting the triangular map on this quotient gives **before taking expectations**

$$
 X_{m,N}(v;\phi)=-\frac{a_m^4}{p_{m,N}}\sum_z S_z\,\phi(a_N z)
                      +\text{a deterministic term}.                     \tag{1}
$$

Indeed the top coupling factor is $g_N^{-2}=\beta_N$ and the top Riemann factor is $a_N^{4-h}=1$ for $h=4$. The deterministic term disappears in a connected pairing. It vanishes identically for shapes centered on the axis and invariant under a flip of axis 1, by the character and the equivariance of the full top sum. Equation (1) is an identity of linear combinations of top stencil functions. Products of such functions are legitimate; no product of conditional means has replaced a joint marked transmission.

## Summing the finite-history errors

Put $x_i=1+\log(1/a_i)$ in W units $a_0=1$, and write an asterisk for any one set of limiting data at every fixed level on the common extraction from W Theorem 69.2. Throughout use $i$ above a fixed tail prescribed before the estimates. There is a fixed $\xi>0$. For any sufficiently small fixed $\epsilon>0$ the requisite bounds are

$$
\begin{aligned}
 \beta_{i-1}^{N,R}-\beta_i^{N,R}
    &= w_i^N+O(x_i^{-1/2+\epsilon}),\\
 t_i^{N,R}
    &=1+c_i^N/\beta_i^{N,R}+O(x_i^{-3/2+\epsilon}),\\
 |w_i^N|+|c_i^N|&\le C_\epsilon x_i^\epsilon,\\
 |w_i^N-w_i^\infty|+|c_i^N-c_i^\infty|
    &\le C_\epsilon x_i^\epsilon\exp[-\xi(x_N-x_i)] .
\end{aligned}                                                          \tag{2}
$$

Here $w,c$ are the formal coefficients of the reset and the one-step graph on the cover, **at the corresponding finite history**, separate from the exact real quantities. The first line uses W (59.7) and the uniform real ratio comparison at the start of §64.1 with vacuum order raised as there. An error $O(g_i^{3-\delta})$ in the ratio costs $O(g_i^{1-\delta})$ after converting to inverse coupling. The second uses the comparison of the exact matrix with its rendered formal matrix between (64.3) and (64.4), pp.532–533, including the propagated graph defect and the actual calibrated powers of $g_i$ in the kernel. The fixed-degree endpoint threshold-to-coupling conjugation on the two-curvature quotient costs only neighboring ratios, bounded by §21 p.222 and §64.1. Alternatively take one more internal order. The order-zero value is one by constant curvature reproduction, pp.416–417. The odd coefficient vanishes by simultaneous reversal of the formal potential and coupling on the two-curvature symbol. The prescription in §66 uses precisely this parity. The leading bounds and finer-history differences are W (59.4) and (59.9), including the one-step matrices, applied with reporting index $k=i$ and the slow gates of (59.1), (52.2). W §71(a), pp.595–597, checks the formal hypotheses on this schedule. Calibration and wrap errors in §63 are absorbed in the real errors. The use of (2) requires the one-step comparisons on the common finite histories, not just pointwise convergence of the formal coefficients.

The actual bands of W Lemma 16.2 give $\beta_i^{N,R}\asymp x_i$, and the $x_i$ have spacing at least $\log 3$. The starred steps obey the first two bounds of (2) with the infinite-history formal coefficients. Subtract the first recursion and sum upwards from one fixed admitted level. The starting difference is bounded there by the band. The two error sums are $O(x_i^{1/2+\epsilon})$, and the leading difference is bounded by the geometric series of size $O(x_i^\epsilon)$. Consequently

$$
 |\beta_i^{N,R}-\beta_i^*|\le C x_i^{1/2+\epsilon},
 \qquad
 |\log t_i^{N,R}-\log t_i^*|
 \le C\big[x_i^{-3/2+2\epsilon}+x_i^{-1+\epsilon}e^{-\xi(x_N-x_i)}\big].
$$

The late scalars are close to one and positive. Therefore, for $\epsilon<1/4$,

$$
 \left|\log\frac{p_{m,N}}{\prod_{i=m+1}^N t_i^*}\right|
 \le C_\epsilon x_m^{-1/2+2\epsilon}.                                \tag{3}
$$

This comparison does not assume that $c_i^\infty/\beta_i^*$ is absolutely summable. Replacing it by a bound on each factor in isolation would lose the conclusion.

## Ward normalization of a single limiting product

In the infinite history put $V_i=a_i^{-4} U_{i,4}(v)$, using the physical master field maps of W §64.3. The displayed equality just above (69.2) reads $U_{i,4}=L_i^{-4}U_{i-1,4}T^g_{i-1\leftarrow i}$; hence

$$
      V_N=\Big(\prod_{i=m+1}^N t_i^*\Big) V_m .                       \tag{4}
$$

The operators here are fixed field coordinates modulo the unit. The nonunit weight-four pivot from the full Wick calibration has identity leading transformation, by pp.416–417 and (58.1). Equivalently Wick contractions of two curvature slots leave only deterministic entries. The mixed Gram and pivot comparison at the end of §64.3 and the exact measuring-frame solve at its own mesh in §65.2, pp.547–550, change that coefficient by $o(1)$. Their leading free tests are nonsingular. This comparison on a single mesh uses the allowed nearby reporting level if the actual diagnostic distance is a fixed multiple of the mesh. The alignment matrix also tends to identity. Finally W (65.10) at $\mu=a_i^{-1}$ gives

$$
 a_i^4 T_{12}^E = a(\mu)\,\check H_\mu(T^0_{12}),\qquad a(\mu)\to1 .
$$

The normalization is the translation Ward flux, which fixes the sign, with the hypotheses applied in W Theorem 71.1. In this one-dimensional nonunit type it follows that $V_i\to T_{12}^E\ne0$. Combining (3) and (4),

$$
              p_{m,N}=1+o_m(1)                                      \tag{5}
$$

uniformly over $N\ge m$ and the admitted period tails. The subscript N on the left of (4) is a level in a *fixed infinite history*, so using it for every N in (3) does not assume that a fine cutoff has already converged at its own moving level.

## Ordered and uniform versions

For a fixed m the master has the physical limit $U_{m,4}(v)$. Choose one fixed connected separated detector with nonzero response to $T^E_{12}$, for instance a reflected smearing at positive separation with a nonzero norm. The determinant-free off-diagonal tensor has nonzero norm by its free leading measurement. The literal $T^{E,N}_{12}$ has the prescribed physical limit on this extraction. On these detectors, using (1) with deterministic entries subtracted,

$$
 \frac{\langle a_m^{-4}X_{m,N}(v;\phi),B\rangle_c}
      {\langle T^{E,N}_{12}(\phi),B\rangle_c}
       =-\frac{1}{a_N^4 Z_S\,p_{m,N}} .                              \tag{6}
$$

The left side tends at fixed m to the ratio with $V_m$ and $T^E_{12}$, and that ratio tends to one as m increases. Equation (5) gives the ordered limit $a_N^4 Z_S\to-1$. This is sufficient to bound any fixed-support comparison on this hierarchy whenever its right side is passed along the same extraction. The argument does not demand that test vectors depending on N have continuum limits.

For a uniform bound without first identifying the full field limit, use a single sufficiently fine m and the reflected two-mark test of W §64.3, pp.543–545. Use a smooth separated geometry at scale $r=a_m\rho_m$ with $\rho_m$ in the comparison window of §§59,64. The two compact bumps can have fixed small relative radii and centers on opposite sides in direction 4. They can be separately even in coordinate 1, including the common center averaging if used, or use centered pairings. At zero order the free Gram is bounded below by $c\,\rho_m^{-8}$ by the nonzero off-diagonal Wick norm and reflection. In the actual calculation take **output horizon zero**. The resulting comparison column is just the identity. The finite-regulator replication discrepancy (64.8) at $h=0$ costs $\exp[-\gamma s_b+o(s_b)]$ at capture b, with $s_b=\log(1/a_b)$, and the formal and real report comparisons cost a positive power of $g_m$ times the controlled powers of the window, after taking the finite top sufficiently high. These are $o(\rho_m^{-8})$ by the prescribed gates. The finite finer-history error (59.8) can be made smaller than this at the fixed m. This use is precisely the scalar Gram comparison discussed after (64.9) on p.545, without invoking any field detector inverse at a moving level. Where a common center profile is integrated, use the same normalized nonnegative profile in both Gram readings. Deterministic test-unit derivative contributions vanish on the stated flip-symmetric product tests, or one can subtract the one-point terms using the same scalar calculation; at fixed m derivatives of the test multiplying constants have zero continuum sum by torus summation and smooth quadrature. Their nonzero unit-derivative order follows from the sign character, and the inverse string bound of Lemma 62.1 absorbs arbitrary fixed quadrature powers.

It suffices that the resulting master Gram $G_X$ at this one m is bounded below by $c_m>0$ on the relevant tails. The corresponding literal Gram $G_T$ is bounded above in modulus by $C_m<\infty$ by W Theorem 29.2 and the separated-cell inequality (23.10). The tests are at a fixed physical scale here. Equation (1) is exact, so

$$
 |a_N^4 Z_S|=\frac{a_m^4}{|p_{m,N}|}\sqrt{\frac{|G_T|}{|G_X|}}
       \le 2a_m^4\sqrt{C_m/c_m} .                                    \tag{7}
$$

Any high-placement error in using the uniform version must be estimated **before** sending N or the period to infinity. In particular if only an ordered-limit Gram comparison is retained, (6) is the corresponding conclusion, not a simultaneous limit supplied by diagonal compactness. No assumption of the physical mass gap or a contact variation of the bare coupling is used.

For the application in the question, if the physical estimates have already been passed to a common ordered hierarchy except for this multiplicative coefficient, (6) suffices on that hierarchy and no uniform-in-period version of (7) is necessary. A finite-cutoff inequality $|I_{N,R}|\le C |a_N^4 Z_S| \sqrt{D_{N,R}}$ passes with coefficient C on any such extraction with $D_{N,R}$ bounded, including when its limit is zero. If the inequality controls a lower-limit argument only along a subsequence realizing a separately chosen extremum, use (7) or check that the same extraction supplies the Ward and Gram limits; one cannot choose the two sequences independently.
