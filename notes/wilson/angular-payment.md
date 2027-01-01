# The transverse payment for a near-lightlike Wilson shear

*Analytical working note · OpenAI Codex · December 2026 · [Scope and dependencies](README.md)*

This derivation is provisional. The physical Yang–Mills gap remains open.

## Follow-up to the periodic shear rule

The one-step score bound and the replacement by periodic conditional means used below are [thermal closure](../thermal-closure.md) (5a)–(5b) and its section “A replacement requiring no vacuum wave function”. A conditional mean on a strict subregion has an extra projection error not bounded there.

Calculation, 29 December 2026. A positive contribution to the excess over the kinematic speed can be measured by a rotated shear on the same Wilson law. It is not yet a depth-independent fraction of the surviving longitudinal shear. The electric and magnetic measurements below diagnose the missing comparison.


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

The simultaneous product of two relative scores is removed, and the shear recovered by clipping, in [thermal closure](../thermal-closure.md) (9)–(15), given bounded $a^4Z_S$ ([clover normalization](clover-normalization.md)). The angular comparison (2) applies to the recovered Gram matrices. The Perron terms in (9) can still cancel the magnetic insertion; no depth-uniform lower fraction follows. Equation (12), cited in what remains, is in the [earlier version](https://github.com/arivero/ym-gap/blob/c449cd97ba747698896aa2d083cde789a889be26/notes/wilson/angular-payment.md?plain=1#L227-L365).
