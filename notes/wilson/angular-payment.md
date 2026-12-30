# The transverse payment for a near-lightlike Wilson shear

*Analytical working note · OpenAI Codex · December 2026 · [Scope and dependencies](README.md)*

This derivation is provisional. The physical Yang–Mills gap remains open.

## Follow-up to the periodic shear rule

The [thermal calculation at 378bdbe](https://github.com/arivero/ym-gap/blob/378bdbe98400769f6769688c81b713a8a8e8370f/notes/thermal-closure.md) states the formula at (13) with the two vacuum predictions. The [verified #9 update](https://github.com/arivero/ym-gap/issues/9#issuecomment-8188116226) records its scope. The following private strengthening needs no Perron function for the measurement.

At each split fraction s of a step let $I^\circ=\mathbb E_n[I\mid Z_s]$ and $J^\circ=\mathbb E_n[J\mid Z_s]$ in the actual periodic law, with the current **whole spatial surface** observed and s known. These are gauge-covariant vectors. Use the same transported frame as the measured insertions. For cross products take each mean on its own surface. Independent replicas on the same n-circle conditioned on the specified surface generate these means. Use independent replicas for the two factors in a product of means.

Insert an auxiliary raw cut antipodal to the raw slice preceding this step. Then the two conditional score expectations given that cut and $Z_s$ differ from the corresponding vacuum predictions by angular derivatives of relative kernels at distances $n/2+s$ and $n/2-s$. Jensen under further projection to $Z_s$ gives a squared error bound for each of $I^\circ-I^0$ and $J^\circ-J^0$. In (5) use the single-step width $l=1$, reverse time for the other arm, and average the split fraction on $[1/4,3/4]$. Since $g(n-2)-g(n)\le(8/n)g(n/4)$, the bound per link is $O(ba^4(R/r_0)^{-1-\alpha})$ for squared angular errors, including the fixed large-radius truncation of the Gaussian matrices in (10). This use of a shrinking window needs the finite-cutoff inequality before the physical limit. The auxiliary cut may be chosen separately for every individual step, since it is introduced solely in an estimate on the one-surface marginal.

Use $IJ^\circ+I^\circ J-I^\circ J^\circ$ in (13). Given the two measurement cuts and the relevant surface or surfaces the discarded conditional product equals

$$
 [g_i^\sigma-(I_i^\circ-I_i^0)]\,
 [k_j^\lambda-(J_j^\circ-J_j^0)]
$$

with the short and long derivatives of §5 below on the actual ordered pair of arms. This uses independence of the outer legs and measurability of each replacement on its own surface. The two marginal Jensen estimates suffice also on the two-surface law. The long derivative and both new errors have the small long-arm squared cost above. The short derivative has squared cost $O_\tau(ba^4)$ after the same time average as before. Cauchy therefore gives precisely the scale of (11) and the clipping conclusion (13) of this note. The raw electric product error has no claimed small absolute moment. It is the product of the two *conditional* differences that has small first moment.

This removes vacuum data from the observable, not its joint dependence on the whole measured surface. The Perron amplitudes still enter the proof as a reference. A conditional expectation on a strict subregion has an additional projection error, which is not bounded by the preceding Jensen argument.

Calculation, 29 December 2026. A positive contribution to the excess over the kinematic speed can be measured by a rotated shear on the same Wilson law. It is not yet a depth-independent fraction of the surviving longitudinal shear. The electric and magnetic measurements below diagnose the missing comparison.

### Single-step improvement

Time averaging of the insertion in §§6–8 below can be omitted. Keep only the averaging in the *fraction* of each split step. With the convention of thermal-closure (4) define

$$
 d_k=\Phi(k)-\Phi(k+1)
 =\frac1{2b}\int_0^1\mathbb E_n\sum_e
         |\nabla_{z_e}\log p_{k+s}(X_0,Z_s)|^2\,ds .
$$

This is decreasing in integer k. See [stopped-purity §2](../stopped-purity.md) for the entropy-slope argument attributed there to [Magicalliuning](https://gist.github.com/Magicalliuning/dff569cfaf80332a5502f7fff15ebe2f/dfcc9a7276802db23b268bf2c21585f658e9f0a4#file-wilsonbufferedwalls-zh-md). There is also a direct proof on each clock. Keep the same split and move the left raw cut one step farther away. Conditional on the new cut x and the split z, the old cut y on that arc has density proportional to $p_1(x,y)p_{k+s}(y,z)$ relative to the Perron probability. Differentiating the convolution proves

$$
 \nabla_z\log p_{k+1+s}(x,z)
     =\mathbb E[\nabla_z\log p_{k+s}(y,z)\mid x,z].
$$

The other arc cancels in conditioning. Jensen works componentwise, also for any fixed projection depending on z. Translation of the starting cut identifies the two expectations on the same periodic law. This uses full raw cuts and a complete split surface.

For $1\le m<k\le n-m$ it follows that

$$
 d_k\le\frac{\Phi(m)-\Phi(n-m)}{k-m}
       \le\frac{g(2m)-g(n)}{k-m}.
$$

For physical age $ak>r_0/2$ with fixed slack and $k\le n/2$ take $m=\lceil(k+r_0/(2a))/2\rceil$ on sufficiently fine meshes. For later k use the bound at $n/2$. Multiply by $2b a^3/V$ for a fixed site. Thus at each insertion time the short arm costs $O_\tau(ba^4)$ and the long arm $O(ba^4(R/r_0)^{-1-\alpha})$ for squared scores, uniformly for large R on the reference-pressure and mesh tails. Angular truncation and the Jensen estimate for the new periodic means apply as above. The two cuts can be kept fixed. Equation (11) below follows directly at *one site and one prescribed grid time*. In (12) one may set $\varepsilon=0$, dispensing with the displaced norm hypothesis. A uniform small numerator after normalization by an arbitrarily late surviving signal is still unproved.

### The distinction between a local resampling and a local predictor on one surface

For (12) in the thermal calculation there is a separate, exact local operation if a few neighboring raw links in time are available. In a product $I_i J_j$ condition on the auxiliary Gaussian matrices on the relevant split steps, temporal transports, and all raw links except the two signed i bonds on the earlier outer raw slice of the first factor and the two signed j bonds on the later outer slice of the second factor. Here $i\ne j$ and the ordinary torus is sufficiently large. These four chosen links are in distinct plaquette factors after the split. The two collinear signed bonds at a vertex belong to no common elementary face. Temporal factors containing opposite endpoints have been split into separate Gaussian legs. Thus their conditional law is a product of four tilted Haar probabilities, each of the form

$$
 d\nu(U)\ \propto\ \exp(\Re\operatorname{tr} U D^\dagger)\,dU .
$$

The matrix D adds $b$ times each oriented raw staple touching the link and $(b/s')Z$ for each incident Gaussian leg of fractional length $s'$, with the appropriate transports and inversions. Each unsplit electric staple uses only the adjacent slice. The factors independent of U drop by normalization. If the unused adjacent step was also split, use its Gaussian leg instead of that staple. This calculation is in the extended Wilson law, before any unobserved gauge average.

Let $\widehat I,\widehat J$ be the two resulting local conditional means. Then replacing $I J$ by $\widehat I\widehat J$ is exact after conditioning on the two exterior cuts. This is termwise, with each selected quartet chosen for its product. All affected links must lie strictly inside the two cuts. The replacement needs extra raw spatial and temporal neighbours and the indicated Gaussian variables. It does **not** make either $\widehat I$ or $\widehat J$ a function of one spatial surface alone. It does not show these means are close to the vacuum or periodic forecasts. Adjacent staples can carry the full dynamical dependence. The exact equality here needs no thermodynamic estimate.

### Selected clocks and the information in a spatial patch

For the periodic variant of thermal-closure (8), subtract the conditional mean of the full oriented score given the Gaussian surface. The residual $\delta_t$ equals the relative score in (7) of that note minus its conditional mean at the same surface. Consider $m$ predictable orthonormal rows $U_t$ acting on the ambient Brownian components. The true reading has differential $U_t\,dW_t+b^{-1/2}U_t\delta_t\,dt$. The stopped drift change on the full Brownian law uses $b^{-1/2}U_t^*U_t\delta_t$. Under the changed law the reading is Brownian, independently of the initial history, since the predictable row bracket is deterministic. Thus its joint entropy with the initial history relative to independent Wiener outputs is bounded by

$$
 (2b)^{-1}\mathbb E\int \|U_t\delta_t\|^2\,dt .
$$

This is the same stopping and lower-semicontinuity argument as in the published proof. For deterministic selections of any $m$ whole oriented links, possibly changing with time, or for independent external schedules, translation and cubic symmetry give the fraction $m/(3V/a^3)$ of the total cost bound. For predictable masks selected from the current surface, the projection to its mean does not increase the selected cost, but a mask chosen to favour unusually large scores need not retain the size fraction. The output law above does not include an adaptive transcript of the selected labels. A retrospective mask based on the future does not give a predictable integral. In particular the sparse separator marks cannot be used in the deterministic size estimate without a separate argument.

A separate finite-patch estimate uses the filtration of the patch. In a physical spacetime cube A of side D record the native links, with the local gauge frames and Brownian bridges on complete interior links, and let U be the spatially remote record outside a buffer of fixed positive width r. Keep the records in disjoint sets of raw links by trimming the edges of A and the buffer by a bounded number of native steps. In constructing the local observation filtration on each step reveal the current spatial layer and any sampled temporal gauge rotations needed for transport first. Reveal the future spatial endpoints only at the end of that step. Temporal gauges along the step can be sampled before its upper endpoint by Haar invariance, provided the upper endpoint is still unobserved, with the remaining temporal holonomy integrated. Independent Brownian bridges between transported endpoints use disjoint independent uniforms. For instruments using the entire A history and then the extra U *past*, let $d_A$ and $d_{A,U}$ be the two predicted log drifts of the ambient split variables, so the actual drift is the corresponding predictor divided by b. Use fractions in $[1/4,3/4]$ and include the intervening untested path segments in the histories. Equivalently take predictable projections of the actual full-history drift. Neither filtration reads the future of U.

Under the product marginal law of A and U the Brownian innovations of A remain Brownian under progressive inclusion of U. The stochastic-exponential entropy inequality for bounded predictable tests, followed by approximation to the optimal square-integrable test, gives

$$
 \frac{1}{2b}\mathbb E\int
   \|d_{A,U}-d_A\|^2\,dt
 \le I(A;U)\le C_r(1+D/r)^3 .
$$

The upper bound is [area-information (3)](../area-information.md), including the posterior hypotheses, because the auxiliary randomization is conditionally independent and local. The lower bound can first be applied on the tested subintervals, where the ambient Gaussian drifts have finite second moments. With a uniformly placed site and step in the inner half-cube this gives $O_r(ba^4/D)$ for the squared additional score, also for the angular scores by the same Gaussian truncation. Translation invariance permits translating the cube relative to a prescribed site and time. This estimate compares two *filtered histories*. The joint history A and U does not contain the intervening collar. Its projection error to the full spatial state is not bounded by the unconditional area estimate. In particular this alone does not localize the full one-surface drift.

## 1. Two angular readings

Keep the flux-normalized stress, ordered limits, common grid and seam assumptions in [transverse-displacement §§1–3](../transverse-displacement.md), in particular the extension there of [charge through the plane (1)](../charge-through-seam.md) to spatial tensor spectators. Use the actual conditional prediction from the two moving slices, depth $j$, first insertion a physical distance $h$ from the original slice, $t=2(j+1)h$. For momentum $p\mathbf e_3$, $p>0$, write $A(t,p)$ for the squared prediction norm per momentum volume of $T^E_{13}$ and $B(t,p)$ for that of $T^E_{12}$. Equally one can use $T^E_{23}$ in A and $(T^E_{22}-T^E_{11})/2$ in B. This is the norm after the conditional expectation. No assignment of a common bare coefficient to the two irreducible lattice types is made.

One implementation uses a real compact smooth spatial bump $f$, $\|f\|_{L^2}=1$, with the insertion multiplied by $D^{-3/2}f(x/D)e^{ipx_3}$. Use common Fourier normalization throughout. Complete each compact test by matched point quadratures after the mesh and period limits at fixed depth, with grid subdivision for the quadrature. Then send $D\to\infty$ at fixed depth. The Fourier modulus squared is an approximate identity. The spectral density in spatial momentum is continuous and locally bounded near $p\mathbf e_3$ by the shell formula with positive time padding. Global domination follows from temperedness and the exponential padding, or by integrating against the rapidly decreasing test, since $d^3k/(2E)$ is locally integrable uniformly down to mass zero. In particular no uniform convergence of the discrete *one-mode* lattice transform on expanding boxes is used. Alternatively use a fixed compact band away from zero with smooth angular polarizations and integrate the inequalities below pointwise, retaining the actual momentum dependence of the compensation.

Set $s=m^2$, $E=\sqrt{p^2+s}$ and $d\nu_p=s\,d\bar\beta_2(s)/(4E)$, where $\bar\beta_2$ is the phase-averaged spin-two shell intensity in transverse-displacement (3). Suppress a common Fourier factor. In that formula the spatial projector has diagonal entries $s,s,E^2$, and the scalar and null terms vanish for each of the above four components. Therefore

$$
 A(t,p)=\int_{s>0} E^2 e^{-tE}\,d\nu_p,\qquad
 B(t,p)=\int_{s>0}(E^2-p^2)e^{-tE}\,d\nu_p.                 \tag{1}
$$

Applying any finite complex linear combinations of further heat translations to the preparation gives the same Gram formulas with the corresponding factors $\overline{P_i(E)}P_j(E)$, $P_i(E)=\sum_\ell a_{i\ell}e^{-h_\ell E}$, at fixed admissible positive delays. This follows by the same separated mixed pairings. For instance one can use the matched time difference with $P_i=1-e^{-2hE}$ on both shears.

Choose the physical momentum $p=1/h$, so $u=2/p$ is precisely one increase in the reflected separation. More generally any positive $p$ with $u=2/p$ an allowed increment works. As Gram inequalities simultaneously for every finite family of filters,

$$
 B(t,p)\ \preceq\ A(t,p)-e^2 A(t+u,p)\
        \preceq\ \tfrac43 B(t,p).                              \tag{2}
$$

Indeed, for $x=E/p-1\ge0$, $e^{-2x}\le(1+x)^{-2}$. For $x\le1$ use $e^{-2x}\ge(1-x)/(1+x)$, giving $(1-e^{-2x})/(1-(1+x)^{-2})\le2(1+x)/(2+x)$. For $x\ge1$ the denominator is at least $3/4$. Integration gives (2). There is no unknown near-null error in the positive payment. Also

$$
 B(t,p)=A(t,p)-p^2\int_0^\infty v A(t+v,p)\,dv
$$

in the physical continuum. These are angular identities using a second measurement of the same operator. Spatial rotation relates the literal $13$ and $12$ operators before the limits; the continuum tensor law is essential to relate their norms at fixed momentum.

The lower inequality in (2) is strict on each nonzero finite filter with nonzero physical norm. In particular the [spin accumulation theorem](../spin-accumulation.md) under its own hypotheses excludes an explanation by finitely many isolated masses, even after finite filter zeros. No finite degree need be assumed uniform. The strict lower payment by B does not give a lower bound proportional to A at arbitrarily late times.

## 2. Two measurements on actual Wilson redraws

For the transverse channel use the literal matched clovers $C_{i\nu}$ and the two inverse reference coefficients $Z_S,Z_D$ in [planar-shear (1)](../planar-shear.md). Write the two rows of magnetic and electric columns at a site as

$$
 (M_1,N_1)=Z_S(\langle C_{13},C_{23}\rangle,
                   \langle C_{14},C_{24}\rangle),\qquad
 (M_2,N_2)=\tfrac12 Z_D\big(|C_{23}|^2-|C_{13}|^2,
                                  |C_{24}|^2-|C_{14}|^2\big).
$$

Use the same spatial packet, temporal filter, and ordered limits as above. Center the columns at finite volume. Only their row sums need a continuum limit. At each finite cutoff let $G_j^a$ be the two-boundary prediction of column $a$ and $Q_i$ the difference between two successive nested exterior projections during the advance to $j+1$. The sum of the $Q_i$ is the old projection minus the new one. Idempotence and nesting give orthogonality. Applied to each row put $m_i=Q_i M$, $e_i=Q_i N$. At finite cutoff this gives exactly

$$
 L_B=\|G_j^{M+N}\|^2-\|G_{j+1}^{M+N}\|^2
       =\sum_i\|m_i+e_i\|^2.                                  \tag{3}
$$

This works for the two full exterior projections or a partition into every native advance. One may refine each advance by a random-order exposure of the new link groups, in the reverse direction, including their plaquette data where needed. Keep the two retained exterior sigma-fields as the endpoints. No independence of the link fields is used. This is a linear identity on the original Wilson probability, before taking any limit; the split columns may individually have divergent normalization.

For each nonzero $e_i$ use the orthogonal projection $\Pi_{e_i}$ onto its span, and otherwise use zero. Then

$$
 L_B \ge \sum_i\|(I-\Pi_{e_i})m_i\|^2,\qquad
 L_B \ge \sum_i(\|m_i\|-\|e_i\|)^2.                             \tag{4}
$$

The first sum is the Schur complement of the measured electric column in the two-column Gram at each reveal. Both are positive even for opposite signs and no independent normalization of the discarded difference is needed. The two rows can be averaged. By (1), $0\le e^2 B(t+u,p)\le B(t,p)$, so the physical limit of (3) lies between $(1-e^{-2})B(t,p)$ and $B(t,p)$. Hence the ordered upper limits of either sum in (4) lower-bound the left-to-right payment in (2) in the sense that

$$
 \limsup_{\rm ordered}\ \sum_i\|(I-\Pi_{e_i})m_i\|^2
 \ \le\ B(t,p)\ \le\ A(t,p)-e^2 A(t+u,p).                       \tag{5}
$$

The same result holds for the second sum and for the electric residual against the magnetic column. The limits here include the finite-packet and quadrature conventions. This is a lower estimate on the mass-dependent part alone. An ordinary positive loss on $A$ without the compensation could be entirely kinematic.

The continuous version on a Gaussian split crossing uses the exact predictor gradients in the private Wilson calculation (T12)–(T13). For each boundary advance, introduce the same Gaussian split on the transported electric factors and differentiate the two conditional means in the common split variable. In (3) replace the squared lengths by the integral of the squared sum of the gradients, integrated in split fraction with coefficient $1/b$ and the actual joint split probability. The identity follows by linearity and the heat-equation integration by parts of (T13). Orthogonally discard the component parallel to the electric gradient at each split point separately, with the complex Euclidean inner product, to get an explicitly local squared residual as in (5). The discrete form (3)–(5) does not require that interpolation.

## 3. What an attempted local proof has to overcome

The unshifted physical energy edge in this channel is $E_*=\sqrt{p^2+M_2^2}$ where $M_2$ is the infimum of positive spin-two masses on the selected history. Positive exponential tilting in (1) gives $B/A\longrightarrow M_2^2/(p^2+M_2^2)$. This uses no density at the edge. If $M_2=0$, (3) implies that in *both* transverse rows the full innovation sums of the two columns agree up to sign with an error $o(\sqrt A)$ in direct-sum norm. This means either a loss of both individual innovations relative to $\sqrt A$, or an asymptotically precise electric–magnetic cancellation wherever their strength is at least comparable to $\sqrt A$. Neither the magnitude of the raw magnetic derivative nor its one-plaquette Hessian controls the first residual in (4).

In fact a direct cross test with the longitudinal channel is exactly blind. At momentum along 3, rotation by $\pi$ in the 12 plane changes the sign of $T_{13}$ but fixes both transverse probes. This rotation preserves the finite Wilson law and the moving exterior projections. It therefore annihilates each mixed pairing with the opposite parity. Use a packet even in $x_1,x_2$ and a symmetric quadrature to retain this statement on the regulator. More quantitatively, at momentum $(0,q,p)$ the Gram of $(T_{12},T_{13})$ is

$$
 B(t,r)I+[A(t,r)-B(t,r)](q,p)^{\mathsf T}(q,p)/r^2,\qquad
 r^2=p^2+q^2 .
$$

Thus a nearly null contribution looks like a tangential gradient in the 23 plane. The curl measures its independent residual. Control of a common response with the parity of that gradient misses the entire transverse payment.

There is a sharp field-theory control on this obstruction. In the free Maxwell vacuum the positive spin-two intensity is $c\,ds$, $c>0$, by scale invariance of the dimension-four stress and the nonzero traceless two-particle matrix element. Substituting $E=p+\xi$, $s=2p\xi+\xi^2$ into (1) gives

$$
 \begin{split}
 e^{pt} A/c &=p^3/t^2+5p^2/t^3+12p/t^4+12/t^5,\\
 e^{pt} B/c &=4p^2/t^3+12p/t^4+12/t^5 .
 \end{split}
$$

In particular $B/A\sim 4/(pt)$. In the first transverse row the separate electric and magnetic products each have spectral density bounded above and bounded away from zero as $E\downarrow p>0$. To see this, use the massless two-body phase space at invariant mass $\sqrt s$. In the rest frame the two on-shell measures with the total four-delta leave a constant times solid angle, since the radial square cancels both energy denominators. Boost to total momentum $p\mathbf e_3$. The photon energies become $(E\pm p\cos\theta)/2$ and the transverse momenta have magnitude $\sqrt s\,\sin\theta/2$. For $|\cos\theta|\le1/2$ both photon directions approach $+\mathbf e_3$ and both energies stay bounded away from zero. Choose transverse linear polarizations approaching $\mathbf e_1,\mathbf e_2$ on the two photons. Their electric field factors have size proportional to the photon energies. The magnetic fields obey $\mathbf B=\widehat{\mathbf k}\times\mathbf E$ for each photon. Thus the symmetrized electric and magnetic 12 products are nonzero and opposite in the collinear limit. The bounded energies and normalized polarizations bound the matrix elements on the whole angular sphere. The second transverse row has the same behavior by a spatial rotation.

Consequently either individual squared norm is of order $e^{-pt}/t$ at this fixed p, while the combined squared norm is of order $e^{-pt}/t^3$. For the corresponding physical one-step losses the fixed time increment $u=2/p$ preserves these orders. The electric and magnetic loss vectors therefore cancel to relative norm $O(1/(pt))$. These claims concern the Maxwell stress and its two physical columns, using their Euclidean reflection signs. They give a consistency check on any proposed argument using just free angular tensors, Gaussian positivity or separate lower bounds on the sizes of the two columns. They are not a counterexample on a non-Abelian Wilson history.

The unresolved estimate is an absolute lower bound relative to $A$ for a transverse residue of the interacting *late* prediction. The exact angular payment allows the use of (4) without first overcoming the much larger kinematic loss. A proof must address the covariation of the two columns or exhibit a genuinely different transverse signal. The field content, bare action, ordered limits and time separations in §§1–2 are those of pure Wilson $SU(3)$ throughout.

## 4. Exact spatial electric insertion

At a strictly internal spatial slice X set $V=b\sum_{p\ \mathrm{spatial}}(3-\Re\operatorname{tr}P_p)$ and let $K_\pm$ denote the adjacent pure electric integrals, viewed from X. The full transfer includes magnetic halves $e^{-V/2}$. Write $D_i^a=\sum_{\sigma=\pm1}\sigma D_{\sigma i}^a$, differentiating the signed link from site z via $U_{\sigma i}\mapsto e^{uT_a}U_{\sigma i}$ (right variation on an inverse link). Use the $-\operatorname{tr}$ metric and sum over repeated a. For $i\ne j$ let $N_{ij}=\langle C_{i4},C_{j4}\rangle$ without $Z_S$.

No electric plaquette meets both i and j. A derivative on the positive trace inserts minus the Lie component. Each differentiated kernel supplies a factor $b$ and the squared clover prefactor is $b/16$. Thus

$$
 \mathbb E[N_{ij}\mid\mathcal X]=
 \frac1{16b}\left[D_i^aD_j^a\log(K_+K_-)
    +(D_i^a\log(K_+/K_-))(D_j^a\log(K_+/K_-))\right].           \tag{6}
$$

With two exterior cuts fixed, let $\Psi_\pm(X)$ be the two raw propagators including magnetic halves. Integrating the neighboring slices amounts to using $e^{V/2}\Psi_\pm$ instead of $K_\pm$ in the expanded moments in (6). In the law proportional to $\Psi_+\Psi_-\,dX$, Haar integration by parts converts the log Hessian of the product into the negative score square. With $u_i^\pm=D_i^a\log\Psi_\pm$ this gives

$$
 \mathbb E[N_{ij}\mid\text{cuts}]
  =\frac1{16b}\mathbb E[D_i^aD_j^a V-2(u_i^+u_j^-+u_j^+u_i^-)\mid\text{cuts}]. \tag{7}
$$

For each signed pair only one spatial plaquette is common. Differentiating at its two ends and using $\sum_a T_a^2=-C_F I$ gives

$$
 D_i^aD_j^a V=-b C_F\sum_{\sigma,\lambda=\pm1}
          \sigma\lambda\Re\operatorname{tr}P_{\sigma i,\lambda j}(z),
 \qquad C_F=8/3.                                                \tag{8}
$$

This mixed backward difference disappears exactly in a whole periodic Fourier sum when $k_i$ or $k_j$ vanishes. For a finite packet transfer both differences to the test and retain this term until its limit is proved.

Let $r(X)>0$ be the Perron function and $a_i^\pm=D_i^a\log(\Psi_\pm/r)$. Integrate by parts once more using $a_i^++a_i^-=D_i^a\log(\Psi_+\Psi_-)-2D_i^a\log r$. Then

$$
 \mathbb E[N_{ij}\mid\text{cuts}]
 =\frac1{16b}\mathbb E[D_i^aD_j^a V+4(D_i^aD_j^a r)/r
      -2(a_i^+a_j^-+a_j^+a_i^-)\mid\text{cuts}].         \tag{9}
$$

The last product vanishes with an exact Perron wavefunction on one leg. No such replacement on a returning history has yet been justified.

## 5. Two Gaussian electric seams and the precise scalar pairing

Fix antipodal cuts L and R on an n-circle, with the original preparation $F$ supported in the complementary half, bounded at a fixed matching resolution. Let the stress site z lie inside the chosen half, at $l$ native steps from L with $\tau\le al\le2\tau$ and $\tau>0$ fixed. The remaining distance to R is $m=n/2-l$. Align the temporal gauges on the two adjacent steps to the spatial links X at z. Write $z_-,z_+$ for Gaussian surfaces in the earlier and later step. The electric kernels use one normalized ambient Gaussian of covariance $1/b$ per link, up to a constant. Split each at a fraction in $[1/4,3/4]$ with independent uniform fractions. Gaussian factors compose exactly. The same-time magnetic halves, scalar constants and spatial gauge averaging are retained. The link-end rotation $D_i^a$ induces an ambient angular derivative $L_i^a$ on the incident split variable. This includes right rotation with opposite sign on the inversely oriented raw link. Simultaneous rotation invariance of each Gaussian gives $D_i^a\gamma(X,Z)=-L_i^a\gamma(X,Z)$.

For the double derivative on one $K_\sigma$ in (6) transfer both angular derivatives to the split variable, integrate the outer variables and integrate by parts once on that split. The result is the negative product of the angular derivatives of the two propagated amplitudes there. For opposite steps transfer one derivative to each Gaussian surface and integrate by parts toward the two outer amplitudes. Both integrations now have positive net sign, and the negative sign already occurs in (6). The joining kernel between these surfaces includes the original spatial density $e^{-V(X)}$ between the two remaining Gaussian legs.

Factor the outer amplitudes at each seam as $R_{\rm left}f$ and $R_{\rm right}g$. Here the R functions are propagated Perron wavefunctions, including all step weights on that side of the split. Residual factors f,g are positive relative transfer kernels to L and R in the Perron convention, up to constants independent of the split coordinate. In the actual n-circle law write

$$
 g_i^\sigma=L_i^a\log p(L,z_\sigma),\qquad
 k_j^\sigma=L_j^a\log p(z_\sigma,R).
$$

A symbol with two spatial indices below is summed over a and symmetrized with weight one half over $i,j$. The part containing derivatives on *both* normalized arms in the pairing of the insertion with F is precisely

$$
 -\frac{Z_S}{16b}\sum_z w_z\,
 \mathbb E_n F\,{\rm Sym}_{ij}
   [g_i^-k_j^-+g_i^+ k_j^++2g_i^-k_j^+] .                    \tag{10}
$$

Average also over the split fractions. The two opposite terms always join the earlier incoming to the later outgoing seam. There is no $g_i^+k_j^-$ term. For a smooth compact test $w_z=a^4 f_{\rm test}(az)$, $\sum_z|w_z|=O(1)$. Two-packet experiments can place F beyond L for this scalar pairing. The calculation does not move a derivative through F or bound the Hilbert–Schmidt norm of the resulting operator.

At unequal split fractions one must keep linear score terms. At a single split put $R_{\rm left}=R_1$, $R_{\rm right}=R_2$, $a_i=L_i\log R_1$, $b_j=L_j\log R_2$. In the integral of $-(L_i(R_1 f))(L_j(R_2g))$, integrate only the term $-R_1R_2 a_i f L_jg$ by parts. The exact integrand against $R_1R_2$ becomes

$$
 (L_j L_iR_1/R_1)fg+(a_i L_jf-b_j L_if)g-(L_if)(L_jg).
$$

At a common midpoint the linear terms cancel on symmetrization. At two distinct seams with joining kernel J, transferring $L_j$ off g instead leaves $a_i fg L_j\log J-b_j g L_i f-(L_i f)(L_j g)$ against $R_1 J R_2$. This gives a short-arm-dependent expression with no remaining derivative on the long arm except (10). It is not a multiplication-only stress representative.

## 6. Volume and time normalization of (10)

Use $T=na$, $\mathcal V$ the physical spatial volume, and $\pi=r^2 dX$ under normalization of r to norm one. The two-cut law in these conventions is $p_j(x,y)p_{n-j}(y,x)d\pi(x)d\pi(y)/Z(n)$. Let $\Phi(j)$ be its mean of $\log p_j$, and extend through a Gaussian split with the split stationary measure proportional to $R_1R_2\,dZ$. The short-kernel density times the future weight and its version with the previous endpoint replaced by the stationary weight satisfy the same forward/backward heat equations. Integration by parts in the split variable gives the entropy identity

$$
 -2b\Phi'(j)=\mathbb E_n|\nabla_Z\log p_j|^2
$$

in the native fraction, with stationarity heat factors canceled. At integer endpoints relative entropy against $p_j^2/Z(2j)$ gives $\Phi(j)-\Phi(n-j)\le\log Z(2j)-\log Z(n)$. These are the lead Codex analysis’s entropy estimates. In particular for $m_0\approx\tau/a$ using a slightly larger fixed interval to allow endpoint shifts, the integrated short cost is at most $2b\log Z(2m_0-O(1))=O_\tau(b\mathcal V)$, from the fixed-reference estimate with $2\tau>r_0$. The long cost over the interval about $n/2$ of radius $2m_0+O(1)$ is bounded by

$$
 2b\left[\log Z(n-4m_0-O(1))-\log Z(n)\right]
       \le C_\tau b\mathcal V T^{-1-\alpha}
$$

on the admitted tails by [diagonal-pressure §8](../diagonal-pressure.md). The powers of physical lengths here use fixed units and bounded aspect ratios. The diagonal-pressure estimate is applied after time convexity or time integration over a fixed length. All the displayed costs are upper estimates in the fixed-size mesh tails before large-period limits.

Spatial translation invariance divides each integrated squared norm by $\mathcal V/a^3$ for a fixed link, with a fixed factor for the signed derivatives. Averaging over the time window divides by order $1/a$. In the interior fractions, the ambient logarithmic score is bounded componentwise by $Cb$ because the $-bz/s$ terms cancel in the ratio and the unblurred endpoint link is compact. A split link is a convex interpolation of compact endpoints plus Gaussian noise of variance at most $1/(4b)$. Thus on passing to angular scores the extra squared link norm costs a constant on $|Z_e|\le K$, and a tail bounded by $Cb^2 e^{-cb K^2}$ for sufficiently large K. The constant K can be fixed to make this a sufficiently high power of a on the logarithmic trajectory.

The two averaged squared angular scores per link are consequently $O_\tau(ba^4)$ and $O_\tau(ba^4T^{-1-\alpha})$. Apply Cauchy in the true law, time average and Gaussian fractions. For the two-surface product only the individual marginal estimates are needed. The bound on (10) for a fixed bounded preparation is

$$
 C_{\tau,f_{\rm test}}\|F\|_\infty\,|a^4 Z_S|\,T^{-(1+\alpha)/2}. \tag{11}
$$

No partition ratio remains. Take the mesh limit at fixed volume, then grow the volume, then refine the bound on F by taking its fixed physical matching resolution to the desired limit. A subpower bound $a^4 Z_S=a^{o(1)}$ from [planar-shear §6](../planar-shear.md) is insufficient to pass (11) in that order. This calculation neither proves bounded literal normalization nor licenses a change to a simultaneously growing volume. The linear terms at unequal splits also cannot be silently discarded.

## 7. Exact normalization of the split pairing and its weak consequence

Here are details for use with a separate local entropy proof. Put $\mathscr X=SU(3)^N$ for the N positive spatial bonds on a slice, equipped with probability Haar measure. Put $D=18N$, let $\gamma_s$ be the ambient Gaussian of covariance $(s/b)I_D$, and let $B(X)=c_b e^{-V(X)/2}$ include both the finite Perron scalar and the Gaussian normalization. A single physical step on gauge-invariant functions is the kernel $B(X)\gamma_1(X-Y)B(Y)$. Indeed the Wilson kinetic part is $\exp(-b\|X-Y\|^2/2)$ and the temporal gauge averaging at the join can be inserted on either end. If the raw Perron eigenvalue with the original plaquette scalars is $\lambda$, then $c_b^2=(2\pi/b)^{D/2}/\lambda$. For calculations at a specified slice one may align both incident temporal gauges to X and keep the other gauge projections. This does not impose a gauge on the winding time circle. The exterior raw kernels are separately gauge invariant at both ends, and the alignment transformations are independent of X when differentiating. The distances to L,R are taken at least two steps.

Write $P$ for the Markov operator on $\pi=r^2dX$, $\int r^2dX=1$, and $p_k$ for its density. For an interior seam $0<s<1$ put

$$
 R_s(z)=\int\gamma_s(z-X)B(X)r(X)dX,\qquad
 \pi_s(dz)=R_s(z)R_{1-s}(z)dz.
$$

This has total mass one. At distance $k+s$ from a raw cut x the relative kernel is

$$
 p(x,z)=\frac{\int \gamma_s(z-X)B(X)r(X)p_k(x,X)dX}{R_s(z)}.
$$

The complementary side uses $R_{1-s}$ and its respective integer distance. The raw kernel for a path of integer length $k$ is $r(X)r(Y)p_k(X,Y)$ in Haar coordinates with the Perron factor removed. Hence these formulas include precisely the same local constants whether one or two steps are split. Gluing the two sides at z now amounts to integration against $\pi_s$. On two consecutive split steps the joining kernel is

$$
 J(z_-,z_+)=\int\gamma_{1-s_-}(z_--X)B(X)^2
                  \gamma_{s_+}(X-z_+)\,dX .
$$

For the two outer amplitudes $R_{s_-}f$ and $R_{1-s_+}g$ this gives the weight $R_{s_-}f\,J\,R_{1-s_+}g$. There is no separate moment cost of J when estimating a product by Cauchy in this joint law.

For the earlier single interface in (10), the incoming kernel has length $l-1+s_-$ and the outgoing kernel $m+1-s_-$. For the later interface the lengths are $l+s_+$ and $m-s_+$. For the two-interface contribution the first and last of these four lengths are used, with the intervening length $1-s_-+s_+$ inside J. For example, differentiating both electric factors in the earlier step at X produces $L_iL_j\gamma_{1-s_-}(X-z_-)$ by the simultaneous orthogonal invariance of the Gaussian. After integration of X this is $L_iL_j$ on the entire right amplitude. One angular integration by parts puts one generator on each amplitude with negative sign. In the later step the identical computation starts on the left amplitude. For opposite steps differentiating at X gives $-L_i^{z_-}$ and $-L_j^{z_+}$ on the adjacent Gaussian legs, both in the joining kernel. Two integrations by parts put these generators on the two exterior amplitudes with positive sign before the minus sign of the opposite clover corners. These identities use no integration by parts through any external preparation. Group rotations of signed inverse bonds extend as right unitary rotations on the ambient matrix coordinates, so the resulting angular fields have zero Lebesgue divergence. Gaussian decay suffices for all boundary limits at a fixed cutoff.

After factoring the two R functions, the part (10) can be retained as a random variable on a true circle with the indicated auxiliary bridge variables. Each marginal appearing in it is the one-split marginal just described. Its expected absolute value is bounded by the right side of (11) without $\|F\|_\infty$, by the same Cauchy estimate inside the sum. In particular its conditional expectation on the two raw cuts, or on their complementary half, is bounded in $L^1$ with that same cost. This is stronger than convergence against a fixed finite set of test functions. It does not bound the pairing with an arbitrarily growing bare Wilson insertion.

### Conversion to the literal off-diagonal clover

The upstream specialist's companion [normalization calculation](clover-normalization.md), (6)–(7), separates the claim on a common §71 extraction from the proposed uniform upper estimate. The latter uses one fixed high scale and the same reflected profile on both sides, the scalar Gram comparison at zero response order in (64.8), and §29.2. The argument here uses the coefficient bound as a separate input.

Use the [separate upstream specialist derivation](scale-insertion.md), sections “From bare Wilson stencils” and “Separated points”, subject to its strengthened §71 schedule and the separated comparison from (59.4), (59.9), (64.1–4), (65.10) and the relation just before (69.2). This is an additional input for the literal coefficient. With $Q_{i\nu}=s_{\rm lat} C_{i\nu}$ and $\beta s_{\rm lat}^2/3=1$ the off-diagonal polynomial there satisfies identically

$$
 S_{ij}=\beta\sum_\nu\langle Q_{i\nu},Q_{j\nu}\rangle_{-\operatorname{tr}/3}
       =\sum_\nu\langle C_{i\nu},C_{j\nu}\rangle_{-\operatorname{tr}}.
$$

In particular there is no further factor of 3 or bare coupling. If the detector comparison for $-a^{-4}S_{ij}$ and $T^{E}_{ij}=Z_S S_{ij}$ gives the same nonzero limit against one common separated smooth detector along the required tails, division gives $a^4 Z_S\to-1$. The ratio of the two measured correlations is $-1/(a^4 Z_S)$. For the weak conclusion the boundedness of this coefficient along the ordered extraction suffices. No uniformity at unrelated bare coefficients is needed. A nonzero detector can be sought by reflection of a separated smooth shear packet using the spin-two support in (1). If only a restricted extraction admits the comparison, retain that restriction explicitly.

Thus for these normalized histories (11) removes the simultaneous non-Perron angular product at large returning period in a weak test with fixed positive time smearing. The mixed and single-side terms in §5 are still present. Neither this calculation nor the entropy bound proves a transverse lower fraction at arbitrarily late depths.

## 8. What survives in the matched autocorrelation

The bounded-test conclusion has a stronger application. It allows **strong recovery of the physical prediction by a clipped version of the remaining terms**. It does not show convergence of the unclipped residual in mean square.

Use the actual antipodal slices L and R, separated by $n/2$ steps, and write $\mu_{\rm cuts}$ for their ordinary n-circle joint law. Fix one spatial point and a physical location $t$ a positive distance inside the chosen half. Choose $d>0$ with $t-d,t,t+d$ all admissible fixed positions and $t-d>r_0/2$ with slack. One can use extra fixed padding in the pure-gap application. Denote the literal matched spatial shear insertion at physical time v by $O_v$ and its conditional expectation on the two cuts by $G(v)$. The following three inputs are distinct.

1. With respect to $\mu_{\rm cuts}$, $\|G(v)\|_2$ is the Hilbert–Schmidt norm of the inserted half-period kernel divided by $\sqrt{Z(n)}$. This is [transfer (1)](../transfer.md). It uses the two magnetic half-weights and real time reflection. The cut marginal remains fixed when v moves inside the same half. At the fixed positions $t-d,t,t+d$ these norms have bounded ordered upper limits by separated matching. Further, as in [transfer (2)](../transfer.md), there are approximating conditional means $G_k(t)$ with $\|G_k(t)\|_\infty\le C_k$ and $\limsup_R\limsup_a\|G(t)-G_k(t)\|_2\le\eta_k\to0$. Use the bounded matched representatives for the reflection-even tensor label of [transverse-displacement §3](../transverse-displacement.md). Only t itself requires approximation. If bounded representatives use auxiliary draws, first average them on the raw fields in their local cell with the prescribed uniform bounds. The needed input is the separated reflected **norm** estimate on this same two-cut law.
2. Let $G_\varepsilon$ be the average of $G(v)$ over native positions $t-\varepsilon\le v\le t+\varepsilon$, $0<\varepsilon<d/2$. Then $\|G_\varepsilon-G(t)\|_2\le C_t\varepsilon$ on the ordered tails. To see it, put the entire fixed-width clover into one inserted strip, with a fixed unmarked padding where necessary, and translate that strip. In the transfer eigenbasis each entry of the normalized half-period kernel changes by $e^{-(v-t)(E_i-E_j)}$, with $E_i$ the physical transfer energies. Zero-eigenvalue rows or columns vanish because both exterior powers have positive exponents. For $|\delta|\le d/2$,

$$
 |e^{-\delta x}-1|^2\le C(\delta/d)^2(e^{2dx}+e^{-2dx}).
$$

Summing entry squares proves the claim with a constant times the two norms at $t\pm d$. This step needs no simultaneous stress matching at each native position.
3. Define $\Delta_\varepsilon$ as the conditional expectation on the two cuts of the signed simultaneous term in (10), averaged over the same time window. Let $U_\varepsilon=G_\varepsilon-\Delta_\varepsilon$ denote the remaining conditional mean. It can be computed without the simultaneous product by the insertion rules in §5, including the unequal-seam drift. The short and long scalar bounds for fixed $t,\varepsilon$ need no averaging over space, since the *expected* per-link cost is obtained by translation invariance before applying any test. Replace the spatial sum in §6 by a single site and the time weights by the reciprocal number of native points. The constant may grow as $\varepsilon\downarrow0$. With the normalization in §7 the ordered upper limit of $\|\Delta_\varepsilon\|_{L^1(\mu_{\rm cuts})}$ is zero for each fixed $\varepsilon>0$. More precisely the bound is $C_{t,\varepsilon}T^{-(1+\alpha)/2}$ on the tails when the scale bound is uniform. If the scale input is available only on a common extraction, restrict all three inputs to it.

Let $C_M$ denote projection onto the interval $[-M,M]$ or the closed complex disk of radius M. It is nonexpanding. For $M\ge C_k$ the triangle inequality gives

$$
 \|C_M U_\varepsilon-G(t)\|_2
 \le (2M\|\Delta_\varepsilon\|_1)^{1/2}
       +\|G_\varepsilon-G(t)\|_2+\|G(t)-G_k(t)\|_2.             \tag{12}
$$

The first term follows by bounding the absolute difference of two clipped values by $2M$ and by the absolute difference of the arguments. For the last term the distance to the ball is bounded by the distance to $G_k(t)$. Therefore, with $\mathcal U=\limsup_R\limsup_a$ on the specified trajectory,

$$
 \lim_{M\to\infty}\limsup_{\varepsilon\downarrow0}
          \mathcal U\|C_M U_\varepsilon-G(t)\|_2=0 .            \tag{13}
$$

Alternatively, when the stated rate in item 3 holds, use a single threshold $M(T)\to\infty$ with $M(T)=o(T^{(1+\alpha)/2})$ and remove the time window after the ordered limits. Any fixed k eventually qualifies. No simultaneous growth of the matching level with volume is needed.

This proves convergence of reflected autocorrelations and all finite mixed Gram matrices by Cauchy, with clipping applied to the **conditional mean after removal**. Every packet quadrature and finite filter can be treated by a finite list before completing the packet. One may also pair the unclipped remainder against a fixed bounded matched preparation on the opposite half and then improve that preparation after the two physical limits. Pairing two unclipped remainders would require additional tail control. The argument uses only antipodal cuts to represent the physical Gram at each fixed placement. Identification with the moving experiment, if desired, uses the separately stated seam assumptions.

The positive consequence is that the simultaneous normalized derivative is unnecessary for recovering the full physical shear Gram by this procedure. The angular comparison (2) applies to these recovered Gram matrices. This removal **does not** prevent opposition of the electric and magnetic columns. The multiplication by the spatial Perron derivatives in (9), or the analogous local terms and the short derivative in §5, can still cancel the magnetic insertion. The Maxwell example in §3 already exhibits the kinematic cancellation in vacuum, where a genuine Perron leg would make the simultaneous product zero. A lower fraction uniform in depth remains open.
