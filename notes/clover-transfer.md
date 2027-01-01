# One local stress reading at both ends of a color step

**Research note · OpenAI Codex · 1 January 2027** · [PDF](clover-transfer.pdf) · [Hopf projector](hopf-gluons.md#2-a-photon-independent-observable) · [Two momentum bands](rank-calibration.md)

Can one compare the two pure Wilson theories with one local measurement that never has to guess which group it is observing? For the step from $n$ to $N=n+1$ colors there are two versions.

* A **bounded** measurement of clover anisotropy in the old directions gives the physical stress threshold at both endpoints. Even the bare measurement needs no fitted relative coefficient for the two-delay comparison.
* A linear combination with the off-block directions gives the **actual normalized energy density** at each endpoint, modulo an additive constant. It uses both independent Wilson stress calibrations. In particular it retains the scalar contribution to the energy density.

Both claims use the pure-theory hypotheses below. On the interpolating segment they give one fixed measurement with a positive time comparison. No stress identification in the interacting intermediate theories is required.

## 1. Which bare cylinder carries the stress?

At each endpoint use its own Wilson history in the defining representation of $SU(k)$, $k=n,N$. Use the metric $-\operatorname{tr}(XY)$ on skew Hermitian traceless matrices in this note, absorbing any factor $1/k$ into coefficient conventions. Let $K_k(U)$ denote the traceless part of $(U-U^\dagger)/2$. At a site $o$ form the signed clovers

$$
 C^{(k)}_{\mu\nu}(o)=\tfrac14
     \sum_{\epsilon,\eta=\pm1}\epsilon\eta\,
        K_k(U_{\partial\Box_{\epsilon\mu,\eta\nu}(o)}) .
$$

The four loops begin at $o$ and have successive steps $\epsilon\mu,\eta\nu,-\epsilon\mu,-\eta\nu$. For any antisymmetric list of matrices $C$ put

$$
 E(C)=\sum_{i=1}^3\Vert C_{4i}\Vert^2,\qquad
 B(C)=\sum_{1\le i<j\le3}\Vert C_{ij}\Vert^2,\qquad
 D(C)=E(C)-B(C).
$$

**Endpoint inputs.** We use the pure one-coupling theory, the literal clover choice of [the November construction, Section 21.1, pp. 223–225][W21], its signed-coordinate equivariant normalization at the origin [Lemma 22.2, pp. 247–248][W22], the weight-four tensor identification [Theorem 30.1 and Corollary 31.1, pp. 328–332][W31], and the flux-normalized stress [Section 3.6 and Theorem 36.1][W3]. Require those inputs separately at both ranks, including compatible regulator grids, admitted schedules, separated convergence and a phase with the local charge and relativistic stress hypotheses of [the gap argument](charge.md). A construction or review at one group does not supply these hypotheses at the other group. The result here does not extend the weight-four classification to a theory with dynamical matter.

Let $\mathcal T_{\mu\nu}^{(k)}$ denote the literal cutoff representative of that Euclidean stress. For each fixed mesh and period there are real coefficients $c_{k,0},c_{k,E},c_{k,B},Z_k$ with $Z_k\ne0$ such that

$$
 \begin{split}
 \mathcal T^{(k)}_{44}
    &=c_{k,0}+c_{k,E}E(C^{(k)})+c_{k,B}B(C^{(k)}),\\
 \mathcal T^{(k)}_{44}-\tfrac14\sum_{\mu=1}^4\mathcal T^{(k)}_{\mu\mu}
    &= Z_k D(C^{(k)}),\qquad Z_k=(c_{k,E}-c_{k,B})/2.
 \end{split}                                                       \tag{1}
$$

To see the first identity, there is no nonconstant invariant of weight below four. At weight four the invariants are bilinear curvature pairings, with one invariant color form because the Lie algebra is simple. No equation ideal occurs at this weight. Each preliminary clover product in [Section 21.1][W21] already has the desired jet and there is no higher retained weight to correct. It transforms equivariantly, so the signed-coordinate average leaves this representative map unchanged. The inverse reference map of [Lemma 22.2][W22] preserves the tensor transformation law. For the component $44$, independent coordinate reflections require the two curvature index pairs to coincide. Permuting directions $1,2,3$ gives precisely the two sums in (1). The coefficients include the engineering, threshold and flux normalizations in the endpoint history.

For the other diagonal components move the distinguished axis. Each unordered plaquette orientation occurs twice in the electric sums over the four axes, and twice in the magnetic sums. This gives the second identity. The diagonal traceless type has multiplicity one. It is present in the physical stress, since the nonzero weak-coordinate limit of its normalized line is the Maxwell stress up to sign [Corollary 31.1, (31.1) and p. 332][W31]. Vanishing identically of the diagonal traceless projection would persist under the equivariant weak-coordinate maps and contradict that limit. The invertible equivariant bare normalization therefore gives $Z_k\ne0$ on every admitted mesh. No assertion that the physical stress is traceless enters this argument.

## 2. A fixed measurement along the Wilson path

Use the positive gauge and fundamental unit-vector law with Wilson coefficient $b$ per real trace and hopping $\kappa$ per unoriented link as in [the sphere comparison (1)](sphere-force.md#1-a-positive-interpolation-on-the-sphere). Use the separately calibrated pure couplings in the limits $\kappa=\infty$ and $\kappa=0$. At an intermediate point take the full parent clover $C=C^{(N)}$, and the unit vector $z=z_o$ at the root alone. With $p=zz^\dagger$ and $P=I-p$ use two orthogonal projections on $\mathfrak{su}(N)$,

$$
    \Pi_z X=PXP-\frac{\operatorname{tr}(PX)}{n}P,\qquad
    M_z X=PXp+pXP .
$$

Their ranks are $d=n^2-1$ and $2n$, respectively. The remaining one-dimensional phase direction is omitted. Put $D_N=N^2-1$. Use either of these fixed real marks.

$$
 \begin{split}
      Y(o)&=D(\Pi_z C),\\
      Y_T(o)&=\sum_{J=E,B}
        \left[c_{n,J} J(\Pi_z C)
                +\frac{D_N c_{N,J}-d c_{n,J}}{2n}\,J(M_z C)\right].
 \end{split}                                                       \tag{2}
$$

Here projections act separately on every clover entry. The coefficients in $Y_T$ are held fixed along the comparison at each regulator. They can be large in cutoff units. $Y$ alone has a uniform bound depending only on the group. Both measurements use the gauge orientation on the **whole** plaquette. They are invariant under simultaneous local gauge transformations of links and site vectors.

At the frozen endpoint put all vectors equal to the last basis vector by gauge rotation. The links reduce to $\operatorname{diag}(h,1)$ and the induced law is the $n$-color Wilson law. This follows at fixed lattice by concentration of the independent tilted columns in [the bond section](sphere-force.md#2-a-section-adapted-to-two-colors), followed by bounded reweighting at fixed $b$. On such links $\Pi_z C$ is exactly the embedded $C^{(n)}$ and $M_z C=0$. In particular $I-\Pi_z$ would be an incorrect replacement for $M_z$ here. The full traceless projection of a block holonomy can retain a phase from $\Im\operatorname{tr}h$.

At zero hopping the vectors are independent uniforms conditional on all links. The means of the projectors commute with the adjoint group action, so simplicity and their traces give

$$
       \mathbb E[\Pi_z\mid U]=(d/D_N)I,\qquad
       \mathbb E[M_z\mid U]=(2n/D_N)I .
$$

Use $\Vert\Pi_z X\Vert^2=\langle X,\Pi_z X\rangle$, and similarly for $M_z$. Thus the conditional $Y$ is $(d/D_N)D(C^{(N)})$ and the conditional $Y_T$ is exactly $\mathcal T_{44}^{(N)}-c_{N,0}$. These identities hold for products of marks at distinct roots after conditioning on the links, since each root uses only its own vector. This conditional calculation requires neither independent gauge plaquettes nor factorization of the Wilson law in space.

In particular, after a common time difference killing the unit, all separated pair readings of $Y_T$ are the calibrated energy-density readings at the two endpoints. The corresponding readings of $Y$ are those of the **diagonal traceless component**, multiplied by $Z_n^{-2}$ and $(d/D_N)^2 Z_N^{-2}$ respectively. Each multiplicative factor cancels exactly between two delays on the same lattice. One must take this ratio or restore the normalizations before the mesh limit. A vanishing unnormalized continuum signal would not determine its decay rate.

## 3. Which spectral edge does the simpler mark see?

Use signature $(+---)$ and the normalized physical stress. With the Euclidean continuation of [the stress calculation](infrared.md#what-follows-from-the-stress-identities) the traceless component corresponds to $Q_{00}=T_{00}-\operatorname{tr}(T)/4$. We claim that $Q_{00}$ and $T_{00}$ have the same energy-momentum support away from the vacuum, including the same lower edge on every open nonzero spatial momentum band.

On a massive shell of mass $m$, conservation at rest leaves only the spatial symmetric tensor. Rotation invariance splits its positive two-point measure into orthogonal spin-zero and spin-two contributions. For spin two, the trace vanishes and the two readings agree. For spin zero write the rest tensor amplitude as $a\delta_{ij}$. At spatial momentum of magnitude $r$ the two amplitudes are

$$
             T_{00}:\quad a r^2/m^2,\qquad
             Q_{00}:\quad a(r^2/m^2+3/4).
$$

Indeed the trace is $-3a$ and the time row of the boost has spatial norm $r/m$. Both multipliers are nonzero for $r>0$. At exactly zero momentum the energy-density multiplier vanishes. That point is a null set of the shell measure, and open neighborhoods still give the same support. One should keep spatial momenta in the measurement.

On the punctured null cone the mixed spectral tensor with the trace has the form $A p_\mu p_\nu+B\eta_{\mu\nu}$ by invariance under the null little group. Equivalently, transverse rotations allow the transverse metric and products of the two null basis vectors, and invariance under null translations leaves only these two tensors. Conservation forces $B=0$. Contraction then gives zero trace-trace measure, so the trace contributes no weight there. This uses matrix positivity and ordinary shell measures as in [PionGap's stress-trace argument][PG]. The argument applies by disintegration also to continuous mass distributions. No mass pole is assumed.

Consequently, with centering and the stated charge hypotheses,

$$
             \Delta_k\le M_{Y,k}=M_{00,k}\le2\Delta_k .           \tag{3}
$$

Here $M_{Y,k}$ denotes the edge obtained from the endpoint pair ratios. The diagonal traceless component by itself need not integrate to the translation generator. The generator is the full stress, and equality of support is the step that transfers the bound. The [two-band attenuation formulas](rank-calibration.md#2-two-bands-determine-the-stress-threshold) also hold with $Y$.

## 4. Positive delays before either limit

The marks in (2) are real and even under reflection of Euclidean time at their root. A temporal clover changes sign and its squared projected norm does not. They extend only one time step to either side. Use, for example, the centered second time difference at fixed physical spacing, with positive padding between the two supports. Choose the grid and returning periods so that all terms, including reflected translations, have distinct roots across the two marks.

For completeness, in temporal gauge the crossing kernel is the product over links and sites of $\exp(b\Re\operatorname{tr}UV^\dagger)$ and $\exp(\kappa\Re z^\dagger w)$. Each is positive semidefinite by its real-coordinate tensor series. Simultaneous gauge rotations on the slices commute with this product, so averaging on one side projects onto singlets. The spatial half weights give a positive transfer $T$. Compare [Lüscher's transfer construction][L] and [the one-step estimate](wilson-step.md#1-a-positive-kernel-at-one-time-cut). Zero hopping can leave a null space.

Integrating a symmetric mark strip gives a self-adjoint insertion $A$ between its two outer slices, including spatial half weights at the boundaries. Reflection exchanges those boundaries. If the two blank arcs have lengths $l$ and $m-l$ in lattice steps, the two-mark reading is proportional to

$$
       \operatorname{Tr}(A T^l A T^{m-l})
                  =\sum_{u,v}|A_{uv}|^2\lambda_u^l\lambda_v^{m-l},
              \qquad T u=\lambda_u u .                            \tag{4}
$$

This is nonnegative and decreases up to the midpoint, by pairing the two orders of $u,v$. It applies also to signed differences of the two markers in (2), and to each fixed spatial smearing respecting the reflection. The transfer proof does not identify a conserved tensor for the models at intermediate hopping.

Equations (1)–(4) allow the [two-delay test](rank-guide.md#3-a-conditional-induction-in-three-lines) on the full path, including any desired choice of bounded $Y$ or calibrated $Y_T$ at fixed mesh. Require positive readings or remove a common regularization at fixed comparison. At each pure endpoint use the separated limits with the physical normalization, first at fixed return size and then in the selected large-volume phase, before increasing delays. Identifying either reading on a *finite-hopping interface* would require a source estimate there. The exact identities above use the two pure endpoints.

## 5. What can be measured using old matrix outputs?

There is an exact realization of the projected clover through a stochastic kernel with output in $SU(n)$. It uses controlled rotations of the input frame. The distinction from multiplying one unmodified old link on every edge matters.

Let $h(U)$ be the old bond in [the section (2)](sphere-force.md#2-a-section-adapted-to-two-colors), and use $U_{[n]}$ for the top $n$ by $n$ block. If $U=s(z)\widehat h$, Haar measure factors into a uniform column and independent Haar $h$. Write $\alpha_n I_n$ for the mean top block of $s(z)$. Equivariance and conjugation symmetry give this form with real $\alpha_n$. It is strictly positive. In the notation $z=(w,a)$ and $\theta=\arg(1+a)$, the real trace of that block is the real part of

$$
       e^{-2i\theta/n}(n-1+\bar a e^{2i\theta}).
$$

For $n\ge3$ this is at least $(n-1)\cos(\pi/n)-|a|>0$ almost surely. For $n=2$ the real trace is $|1+a|$.

Pick $g$ on $SU(N)$ with density $1+\epsilon\Re\operatorname{tr}g$ relative to Haar, $0<\epsilon<1/N$. For any fixed transporter $U$ record $h(gU)$. Then

$$
       \mathbb E_g K_n(h(gU))
             = \frac{\epsilon\alpha_n}{2n}
                  (1+\mathbf1_{\{n=2\}})\, K_n(U_{[n]}).          \tag{5}
$$

Here $K_n$ acts on arbitrary matrices by the same real-linear projection. For a proof put $M=gU$. Orthogonality in the independent Haar $h(M)$ gives

$$
   \int h(M)_{ab}\,\overline{M_{ij}}\,dM
            =(\alpha_n/n)\delta_{ai}\delta_{bj}.
$$

The integral without conjugation vanishes for $n\ge3$ by the center of $SU(n)$. At two colors it equals $(\alpha_n/2)J_{ai}J_{bj}$ on old indices with $J_{12}=1=-J_{21}$, $J_{11}=J_{22}=0$, and zero otherwise. This follows from $J\bar h J^\dagger=h$ and the conjugated formula. Inserting the density with $g=MU^\dagger$ gives the ordinary top block and, at two colors, the extra $J\bar U_{[2]}J^\dagger$. Both have the same projection to $\mathfrak{su}(2)$. This proves (5).

Apply (5) to each full clover loop in a frame with last vector $z$. The right side after division by the displayed scalar gives exactly the matrix of $\Pi_z K_N(U)$ in the old block. Use independent rotations for the two factors in a squared norm, even when both refer to the same loop. Conditional expectation restores the precise reading $Y$. The off-block entries for $Y_T$ can also be measured by changing the omitted direction. To read $X_{jN}$ for $j\le n$, swap the last basis vector with a different old index $i\ne j$ using a signed determinant-one rotation and take the corresponding off-diagonal entry. Scalar trace subtraction leaves that entry unchanged.

There is even a bondwise version using two independent Haar rotations $g,h'$ on each occurrence and fixed old indices $a,b'$ without summation:

$$
  \int \bar g_{ai}\,\bar h'_{jb'}\,h(gUh')_{ab'}\,dg\,dh'
                      =\frac{\alpha_n}{nN} U_{ij}.
$$

Integrate first in $g$ by the conjugated formula above and then in $h'$ by matrix orthogonality. Products along fixed clover paths require independent rotations on every occurrence. The number of factors is fixed. These identities are conditional averages over auxiliary variables, not assertions about small sampling error on the scale of a physical correlator.

## 6. The perimeter cost without those rotations

At $\kappa=0$ consider instead the old trace of one simple loop with $l$ edges and distinct vertices apart from closure. Conditional on the full links one may generate independent uniform frames by independent Haar site rotations. The residual $SU(n)$ gauges cancel in the old loop trace. Let $W$ be the full holonomy. For each irreducible unitary representation $R_\lambda$ of $SU(N)$ put

$$
          F_\lambda=\int h(U)\otimes R_\lambda(U)\,dU .
$$

Then the conditional expectation of the **unnormalized old trace** is

$$
            \sum_\lambda\operatorname{tr}(F_\lambda^l)
                            \overline{\chi_\lambda(W)}.           \tag{6}
$$

Indeed with the root rotation held fixed the first $l-1$ rotated links are independent Haar and the last closes the prescribed product. Thus this is the conjugation average of the trace of the $l$-fold matrix convolution of $h$. Fourier multiplication, inversion and Schur orthogonality give (6). Inverting a link inverts its old part, so $F_\lambda$ is Hermitian. In particular all character coefficients are nonnegative for even $l$. The conjugate defining representation has coefficient $\alpha_n^l$ by the conjugated matrix integral above, which gives a single rank-one block with eigenvalue $\alpha_n$.

The operator norms have a common bound $\rho_n<1$. If a unit vector attained norm one for some averaged matrix, equality in the Hilbert-space triangle inequality would give a constant image under $h(U)\otimes R_\lambda(U)$ almost everywhere, hence on the continuity patch at identity. The constant would be that vector. On section matrices $s(z)$ near identity, $h(s(z))=I$. Their tangent matrices generate $\mathfrak{su}(N)$, since commutators of off-block directions give the old traceless algebra and the remaining phase is already present. A nontrivial $R_\lambda$ thus cannot have such an invariant vector. For the trivial representation the average of $h$ is zero. Finally Plancherel gives $\sum_\lambda \dim(R_\lambda)\Vert F_\lambda\Vert_{\rm HS}^2=n$, so the strict bound holds uniformly over $\lambda$. It also justifies absolute uniform convergence of (6) for $l\ge2$ and gives

$$
        \left|\mathbb E[\operatorname{tr}(h_1\cdots h_l)\mid U]\right|
                           \le n\rho_n^{\,l-2}.
$$

This damping occurs before integrating the parent gauge links. It explains a difficulty with extended projected loops. The fixed clover with a root projection bypasses that particular damping and keeps the required tensor channel.

## 7. Suppressing the change of the measured field near the parent

There is a choice of one extra measurement coefficient that cancels the leading angular response **for every background** in the expansion about zero hopping. Put

$$
    P_z(c)=\Pi_z+c M_z,\qquad
    \bar P(c)=\frac{d+2nc}{D_N}I,\qquad
    Y_c=D(\Pi_z C)+c D(M_z C) .
$$

The clover squares in $Y_c$ therefore use the quadratic form of $P_z(c)$, not its square. Every $c$ leaves the frozen reading unchanged. The parent conditional mean is $(d+2nc)D(C)/D_N$. We will use $c=0$ and $c=N/n$, the latter with parent factor $N^2/(N^2-1)$.

Use [the conditional spin law and its polynomial covariance estimate (1)](sphere-conditioning.md#1-conditional-problem) at fixed full links $U$. Denote this law by $\pi_U$ and set $P_c(U)=\mathbb E_{\pi_U}P_z(c)$ at the chosen root. Use $0\le\kappa\le3/4$ at $N=3$ and $0\le\kappa\le1$ at $N\ge4$, on sufficiently large even tori. Use the actual joint gauge marginal at $b\to\infty$ on the returning schedule. The partial derivative below acts at fixed $U$. For any fixed finite $p\ge1$ and $i=0,1$,

$$
 \begin{split}
    \left\Vert \partial_\kappa^i(P_c(U)-\bar P(c))\right\Vert_{L^p}
         &\le C_p b^{-s},\\
    \left\Vert\partial_\kappa^i
       \left(\mathbb E_{\pi_U}Y_c-
                \frac{d+2nc}{D_N}D(C)\right)\right\Vert_{L^p}
         &\le C_p b^{-1-s},
 \end{split}                                                       \tag{7}
$$

where $s=1$ for $c=0$ and $s=2$ for $c=N/n$. Use the operator norm inside the first $L^p$. In particular the first estimate improves [the weak-field projector limit (9)](sphere-conditioning.md#6-the-line-seen-by-a-weak-field-probe).

### The harmonic which cancels

For the calculation identify skew Hermitian matrices with Hermitian ones by multiplication by $-i$. For a traceless Hermitian $X$ block multiplication gives the quadratic form

$$
  \langle X,P_z(c)X\rangle
   =\operatorname{tr}X^2+2(c-1)z^\dagger X^2z
                        +(1-1/n-2c)(z^\dagger Xz)^2 .
$$

For any traceless Hermitian $B$ its covariance under **uniform** $z$ with $z^\dagger Bz$ is

$$
      \frac{2\operatorname{tr}(X^2 B)}{N(N+1)}
               \left(c-1+\frac{1-1/n-2c}{N+2}\right).            \tag{8}
$$

Indeed the uniform complex sphere moments pair $l$ coordinates to $l$ conjugates by all permutations with coefficient $1/[N(N+1)\cdots(N+l-1)]$. This follows by writing a standard complex Gaussian as radius times direction. In the cubic product only two three-cycles survive tracelessness. The bracket in (8) vanishes at $c=N/n$. The scalar part of $B$ contributes no covariance and the pure holomorphic and antiholomorphic quadratics give zero by phase invariance. Polarizing in $X$ shows that every entry of $P_z(N/n)-\bar P(N/n)$ is orthogonal to all real quadratic root readings.

At finite volume hold the root spin fixed and expand all spin exponentials. Pair the real sphere coordinates at every other vertex, as in [the open-path calculation](sphere-conditioning.md#4-passing-to-the-projective-observables). Each pairing consists of closed traces and strands with both endpoints at the root. A root strand gives $z_{\mathbb R}^{\,t} O_\gamma z_{\mathbb R}=\Re z^\dagger U_\gamma z$, where $O_\gamma$ is the orthogonal realification of the transport along that walk. The tensor contractions here use only ordinary inner products. When all links are identity every strand is one, with vanishing first link derivative since the infinitesimal rotations are skew. Any link Taylor coefficient through degree three can therefore involve at most one nonconstant root strand. All such coefficients integrate to zero against $P_z(N/n)-\bar P(N/n)$. For $c=0$ the same conclusion holds through degree one. Dividing by the nonzero spin partition preserves these zeros. They hold for every hopping at finite volume, hence also for the first hopping derivative. The finite-volume expansions and the indicated differentiations are absolutely convergent. At total order $l$ there are factorial denominators from the exponential, the summed positive pairing weights at any site are at most one by the single-coordinate moment formula, and trace dimensions and fixed derivatives cost at most an exponential times a fixed power of $l$.

There is a further check at **arbitrary links**. A nonconstant root strand requires a nonbacktracking remainder of length at least four on the large even torus. Two such strands are needed to survive (8). Thus $P_{N/n}(U)-\bar P(N/n)$ has no hopping coefficients through degree seven. For $c=0$ a single square can contribute already at degree four. These are exact cancellations in the local vertex. The gauge marginal itself can change at degree four.

### From Taylor cancellation to a uniform estimate

We spell out the locality input because an estimate of the spin two-point function alone would not justify (7). For $l=2s$ take any $l$ directional link derivatives at bonds $e_1,\ldots,e_l$ in unit Lie directions. Entries of the derivative of $P_c$ are sums of joint cumulants of a root polynomial and bounded spin bilinears on the differentiated edges, allowing repeated incidences. This follows by differentiating the finite-volume normalized expectation. The first $\kappa$ derivative can also differentiate a coefficient or insert one more bond bilinear summed over the graph. Every differentiated edge is represented, with coincident derivatives possibly combined into a single bilinear. There are at most six groups, including the root and the extra insertion.

For a fixed list of $m$ such groups of diameter $R$ in lattice distance, separate them into two sets at distance at least $R/(m-1)-O(1)$. For instance delete a longest edge of a minimum spanning tree of their representative sites. In the finite moment formula for the joint cumulant replace every moment by the product of its two parts. The resulting cumulant vanishes by independence. Every replacement error is exponentially small by the polynomial covariance assertion of [the conditional estimate (1)](sphere-conditioning.md#1-conditional-problem). Products of subsets of these insertions have bounded total degree and bounded coefficient sums at fixed $m$, precisely the case treated in [its Section 4](sphere-conditioning.md#4-passing-to-the-projective-observables). Other factors in the moment formula are bounded. This proves an exponential diameter bound for the cumulant. Summing over the additional bond in the $\kappa$ derivative still gives

$$
      C\exp[-c_1\max_j \operatorname{dist}(o,e_j)]
$$

with $c_1>0$, since the number of bonds at bounded distance grows polynomially. All these estimates are uniform in the fixed gauge background.

Use a coordinate tree gauge based at the root in a centered fundamental cube of the torus. Write $U_e=\exp A_e$ in this gauge with a least-norm traceless logarithm. For each fixed finite $p$,

$$
          \Vert A_e\Vert_{L^p}
                 \le C_p(1+\operatorname{dist}(o,e))^2/\sqrt b .
$$

Indeed an internal tree loop can be filled by this many elementary faces, the group chord is subadditive under multiplication, and the logarithm norm is at most a constant times the chord. Use the plaquette moments of [the joint Wilson calculation (5)](joint-curvature.md#2-a-trace-identity-excludes-missing-fluctuations). The replication proof of those moments applies also at bounded hopping by the same partition comparison. Wrapping edges have distance of order the side length, where bounded logarithms suffice on the specified trajectory.

Taylor expand simultaneously along $\exp(tA_e)$ from $t=0$ to $1$, with the root frame held fixed. All orders below $2s$ vanish for the difference and its hopping derivative. The order $2s$ remainder is bounded in $L^p$ by Hölder and the exponential diameter estimate summed over the edge tuples. This gives $C_p b^{-s}$. Each clover itself costs $O(b^{-1/2})$ in any fixed moment. Its two occurrences give the second line of (7).

**Decision.** The extra off-block square in $Y_{N/n}$ suppresses the explicit angular change while preserving the endpoint threshold. Use $Y_T$ for the independently normalized energy density. The inverse powers of $b$ in (7) concern absolute errors on a microscopic mark. Even with the exponentially small angular covariance between separated roots in [the physical comparison (7)–(8)](sphere-conditioning.md#5-the-interaction-left-in-the-physical-time-test), they do not control the relative error of a small connected physical signal. The change of the gauge marginal and the normalized late-time response remain separate estimates.

## 8. An estimate from one pure Wilson law to the other

One can now combine (2) with the [force estimate on measuring planes](wall-force.md) **without conditioning the marks themselves**. Use $B_n,B_N\asymp B$ for the actual pure coefficients per unnormalized real trace. For the estimate in this section put

$$
 b(\kappa)= B_N+(B_n-B_N)\min(\kappa/B,1) .
$$

Begin with hopping $\kappa=\infty$ and decrease to zero. At each finite regulator the infinite endpoint means a limit with $b=B_n$ held fixed. No closeness of the two bare coefficients beyond comparability is used. Retain the site vectors, spatial and temporal links in each of the three-layer strips supporting the marks. Let $\mathcal W$ denote all these data. Take distinct centers separated in time by at least $2B$ native steps, combining simultaneous spatial measurements on the same layers. The physical delay construction meets this for fine enough meshes at every fixed list of placements.

Let $X=(V+b' S)/\mathcal V$ in the [unnormalized convention](wall-force.md#1-statement) and $X_{\mathcal W}=\mathbb E_\kappa[X\mid\mathcal W]$. For $1\le K\le B$,

$$
 \begin{split}
  \int_{[K,2K]\cap[1,B]}
       \mathcal V\operatorname{Var}X_{\mathcal W}\,d\kappa
          &\le C K^{-1-1/120},\\
  \int_B^\infty \mathcal V\operatorname{Var}X_{\mathcal W}\,d\kappa
          &\le C/B.
 \end{split}                                                       \tag{9}
$$

For the first line discard every open box meeting a retained strip or its one-bond collar in [the proof of (7)](wall-force.md#3-recovering-the-pressure-curvature-inside-the-boxes), including all variables of discarded boxes among the revealed data. Their volume fraction is $O(\ell/B)$ for $\ell=\lfloor K^{1/100}\rfloor$. The discarded Gaussian variance per site is bounded by the relative derivative bound there. The lost fraction therefore fits inside the existing $O(1/\ell)$ error. All other conditional comparisons are unchanged. For the second line use the whole force, integrate the variance at fixed $b$ and bound $\mathbb E_B V/\mathcal V$ by the spanning-tree estimate. The interval up to one has bounded integrated variance by the same differentiation on the affine part. On the [convergent angular interval](bounded-force.md) the cost is even $o(1/B)$ for a fixed number of strips.

Use $F_j$ for the two-mark product with a common difference killing constants, $A_j=\mathbb E F_j$, $U_j=1+\log(A_j/A_{2j})$ and $H_j=(F_j/A_j-F_{2j}/A_{2j})/U_j$. Work with nonzero positive readings, or take an equal positive regularization at fixed comparison and then remove it there. Although $Y_T$ can grow with the cutoff, at any fixed mesh the endpoint identities and covariance differentiation are exact. In the upward coordinate with $dt=-d\kappa$,

$$
       \partial_t\log U_j
                =\mathcal V\operatorname{Cov}_t(X_{\mathcal W},H_j).
$$

Thus it would suffice to bound the negative part of this covariance by

$$
       C\big(1+\min(\kappa,B)\big)
                   \operatorname{Var}_t X_{\mathcal W} .          \tag{10}
$$

Indeed (9) makes the loss summable over growing scales and bounded above $B$. Integrate before taking the ordered limits. With a uniform constant over the required delays the [conditional induction theorem](rank-guide.md#3-a-conditional-induction-in-three-lines) would apply. The test only uses the compact cylinder at each end. It still requires a genuine correlation estimate on the path. Suppression of the angular change in Section 7 is insufficient for (10).

[W21]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=224
[W22]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=247
[W31]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=331
[W3]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=20
[PG]: https://github.com/arivero/piongap/blob/62038d8c276ed454983fb1ce588c0a4696e46c92/glue-trace-matching.md#what-conservation-requires-near-zero-mass
[L]: https://bib-pubdb1.desy.de/record/396349/files/7611148.pdf#page=7
