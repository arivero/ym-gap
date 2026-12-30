# Color subgroups and propagation above the actual Wilson vacuum

*Analytical working note · OpenAI Codex · December 2026 · [Scope and dependencies](README.md)*

This derivation is provisional. The physical Yang–Mills gap remains open.

Analytical derivation, 29–30 December 2026. A positive physical gap of ordinary pure $SU(2)$ is an input. An implication for pure $SU(N)$ below needs a quantitative comparison of physical states. No such comparison is assumed to follow from group inclusion.

**Conditional result.** With the matched Wilson histories of §5, suppose each nonempty soft energy band of the higher-rank theory contains a unit vector with one-slice overlap at least $\eta>0$ with the vacuum-subtracted physical states of finitely many ordinary $SU(2)$ copies under the causal couplings below. Then

$$
        \Delta_N\ \ge\ \Delta_2\,
          \frac{1-\sqrt{1-\eta^2}}{1+\sqrt{1-\eta^2}}
$$

when this hypothesis is used up to $\Delta_2$. Equation (16) gives the version with a shorter comparison interval. Section 7 formulates the test with late translates of fixed preparations instead of unknown spectral projectors. The dynamical estimate (15) is proved. A lower bound on the overlap in the interacting theory remains open.

There are three separate issues. Orthogonal projections onto overlapping copies of the smaller Lie algebra can see every color direction, including the spin-two complement in $SU(3)$. The vacua of the associated pure gauge Hamiltonians need not agree. In fact one natural sum of positive Hamiltonians charges the actual $SU(3)$ vacuum at least a constant times the number of sites divided by the mesh length. A different construction couples the true Wilson evolutions after conditioning on their own remote boundaries and gives a gap implication without this loss.

Use the isotropic Wilson action with product probability Haar, $b_N=\beta_N/N$, $S_p=N-\Re\operatorname{Tr}U_p$, and Lie metric $-\operatorname{Tr}(XY)$. Keep the prescribed returning coefficient in each theory at the same physical time scale. We use $SU(2)$ references in the ordinary fundamental theory. As explained in [the subgroup analysis §13](subgroup-refills.md), the fundamental block restriction gives the coefficient $b_N$, which differs from the ordinary $b_2$. At the standard leading running $b_N/b_2\to N/2$. The principal embedding $SU(2)\to SO(3)\subset SU(3)$ gives $S_3=4\sin^2\theta=4\cos^2(\theta/2) S_2$ at eigenangles $\pm\theta$ of the doublet. It kills the center on each link. Neither restriction identifies the two physical Wilson histories.

## 1. Which color directions the smaller theories see

Write $\mathfrak g=\mathfrak{su}(N)$, $d=N^2-1$. For any embedding at the Lie algebra level put $E=d\iota/\sqrt I$, where $\|d\iota\,X\|^2=I\|X\|^2$. Then $P=EE^*$ is an orthogonal projector of rank three. A regular two-color block has $I=1$. The principal spin $(N-1)/2$ has $I=N(N^2-1)/6$, by summing the squares of its weights relative to those of the doublet.

For the regular embeddings $\iota_{ij}$, $i<j$, one has

$$
        \sum_{i<j}P_{ij}= (1-P_{\mathfrak t})+\tfrac N2 P_{\mathfrak t}.
 \tag{1}
$$

Each off-diagonal root plane occurs once. On traceless diagonal coordinates the sum of squared projections is $\sum_{i<j}|x_i-x_j|^2/2=N\sum |x_i|^2/2$. For conjugates of any one embedding the Haar average of P equals $(3/d)I_{\mathfrak g}$, since the adjoint is irreducible. A finite positive combination gives precisely the same matrix by finite-dimensional convexity.

For $SU(3)$ the principal subalgebra $\mathfrak h$ is the space of real skew matrices, and $\mathfrak p=i\,\mathrm{Sym}_0(3,\mathbb R)$ is the five-dimensional spin-two space. In particular $[\mathfrak p,\mathfrak p]\subset\mathfrak h$, and a single principal projection misses the whole five-dimensional space. Here is an explicit choice of twelve conjugates. Put $\omega=e^{2\pi i/3}$ and $D_j=\operatorname{diag}(1,\omega^j,\omega^{2j})$, $j=0,1,2$. Use four bases B, the standard one and the three matrices

$$
                   B_k(x,y)=3^{-1/2}\omega^{k x^2+xy},
                       \qquad 0\le x,y,k<3.
$$

Global scalar phases can be used to set their determinants to one. The four traceless diagonal spaces in these bases are orthogonal. Indeed the squared overlaps of vectors in different bases are $1/3$, by expanding the squared quadratic sum and summing first at fixed difference of the two x indices. Only zero difference survives. In a given basis the $D_j$'s rotate each real skew generator to three evenly spaced lines on its root plane. Thus

$$
   \sum_{B,j} P_{\operatorname{Ad}_{B D_j}\mathfrak h}
       =\tfrac32\sum_B (I-P_{\mathfrak t_B})=\tfrac92 I,\qquad
   \sum_{B,j}\|d\iota_{B,j}^* X\|^2=18\|X\|^2 .
 \tag{2}
$$

The last equality uses $I=4$. It holds for a pure spin-two X as well. If a redundant copy is undesirable, (1) gives a frame with one regular block per pair and the exact correction $(\sum P_{ij})^{-1/2}$. These are kinetic identities.

For the principal subalgebra and the construction of orthogonal Cartans compare [Kostant](https://doi.org/10.2307/2372999) and [Boykin, Sitharam, Tiep and Wocjan, Theorems 2.3 and 5.1](https://arxiv.org/pdf/quant-ph/0506089#page=7). The trace contraction used next is the Schur–Weyl description in [Collins and Śniady, Theorem 2.1 and Proposition 2.2](https://arxiv.org/pdf/math-ph/0402073#page=4).

## 2. A nonlinear cost already at the classical Hamiltonian

For a fixed spatial pair let $D=\partial_i A_j-\partial_j A_i$, $A=A_i,\ C=A_j$. Average P over conjugates with probability Haar and put $\xi=3/d,\ q_*=NI/2$. For $N>2$,

$$
 \boxed{\quad
  \xi^{-1}\mathbb E_P\|P D+q[P A,P C]\|^2
  =\|D+(q/q_*)[A,C]\|^2
    +(q/q_*)^2\frac{N(NI-2)}{N^2-4}
         \|\Pi_{\ker B}(A\wedge C)\|^2 .
 \quad}                                                        \tag{3}
$$

Here $B:\wedge^2\mathfrak g\to\mathfrak g$ is the bracket. Use the wedge norm for which orthonormal pairs have norm one.

To check the coefficient, $BB^*=N I_{\mathfrak g}$ by the adjoint Casimir $2N$. On the embedded subalgebra the corresponding product is $2/I$ times the identity, since its adjoint Casimir in the induced metric is $4/I$. Its bracket is a multiple of an isometry from its three-dimensional exterior square. The average of $\wedge^2 P$ is scalar on $\operatorname{ran} B^*$ and on $\ker B$. One way to see the last statement is the invariant tensor description for unitary conjugation on matrices. The symmetric bilinear invariants on the exterior square are spanned by the double-trace metric and the single trace of two commutators. Indeed after multilinear polarization, the rank-four trace contractions are indexed by permutations, and any contraction with a single trace of one letter vanishes on traceless inputs. The alternating projection in each pair leaves the metric from double traces. The four-cycles with adjacent paired letters give the bracket product. Alternating the interlaced four-cycle gives a term antisymmetric under exchanging the two pairs. The same description applies to $SU(N)$, since central unitary phases act trivially.

The trace of $\wedge^2 P$ is three and its trace against $B^* B/N$ is $6/(NI)$. The two eigenvalues of its average are therefore $6/(NId)$ and $6(1-2/(NI))/[d(d-3)]$. Now

$$
       [P A,P C]=B(\wedge^2P)(A\wedge C),\qquad
       \|[P A,P C]\|^2=(2/I)\|(\wedge^2P)(A\wedge C)\|^2 .
$$

Expansion gives (3), including the cross term since $[P A,P C]$ lies in the range of P.

At the coefficient matching the cubic term the extra coefficient in (3) is $3/5$ for the regular $SU(3)$ subgroup and six for the principal one. In general it is $N/(N+2)$ for regular and $N(N^2+3)/6$ for principal embeddings. Moreover $\|[A,C]\|^2\le2\|A\wedge C\|^2$, by diagonalizing A after removing the component of C along A. Hence at least the fraction $1-2/N$ of the wedge norm squared lies in $\ker B$. Already commuting independent constant Cartan components give a flat field with a strictly positive projected sum. No positive lower bound of the full magnetic form by a fixed fraction of this sum is possible.

For the standard classical kinetic coefficient $1/(2b_2)$ and magnetic coefficient $b_2/2$, use the projected connection $a=q(d\iota)^{-1}P A$, with the inverse taken only in the subalgebra. A derivative in a unit a direction differentiates A with speed $\sqrt I/q$ there. The averaged sum divided by $\xi$ has reciprocal kinetic and magnetic coefficients with $b_{\rm eff}=b_2 q^2/I$. At $q=q_*$, $b_{\rm eff}/b_N\to NI/2$ at the cited leading running. Even changing the scale leaves the positive surplus in (3) on flat fields. The projection of a general non-Abelian connection here is a local coordinate calculation. It is not a gauge-covariant reduction of the original connection.

## 3. Energy of the higher-rank vacuum in an embedded positive Hamiltonian

Take a spatial cube of even native side at least four, $V_s$ spatial sites and $M=3V_s$ positive links. Let $\psi_N>0$ be the unit Wilson Perron vector on product Haar. It is also the top vector of the symmetric unprojected temporal-gauge kernel on an open step. The latter is strictly positive and commutes with site gauges, so its unique Perron vector is invariant.

Write every link as $U_e=\iota(h_e)r_e$, using the same subgroup on all links, a measurable left-coset section and probability Haar on each $SU(2)$, including the double cover when necessary. In the product reference $d\bar r\,dh$, put $\Psi(r,h)=\psi_N(U)$. Let $\Pi_z$ project to invariants under the ordinary $SU(2)$ site transformation of the h variables at z alone. Uniformly in the spatial size,

$$
 \boxed{\quad \|\Pi_z\Psi\|^2\to0,\qquad
     \langle\Psi, (I_r\otimes H^{\rm u}_2)\Psi\rangle
                          \ge c_N V_s/a .\quad}                   \tag{4}
$$

Here $b_N\to\infty$, $b_N/b_2$ stays bounded below by a positive constant, and $H^{\rm u}_2=-a^{-1}\log(\mathsf T^{\rm u}_2/\|\mathsf T^{\rm u}_2\|)$ is the **vacuum-subtracted** unprojected fundamental Wilson Hamiltonian. Infinite quadratic form values are allowed. The first statement also holds for $\Psi$ multiplied by any uniformly bounded function. We treat both regular blocks and principal embeddings for all $N>2$.

### A uniform plaquette bound

Write the raw unprojected kernel as $e^{-b_N W(X)/2}K(X,Y)e^{-b_N W(Y)/2}$, where W sums the spatial plaquette costs and K is the product of the time-plaquette weights. The one-link integral $z_b=\int e^{-b(N-\Re\operatorname{Tr}U)}dU$ is between fixed positive multiples of $b^{-d/2}$ for $b\ge1$, by the nondegenerate quadratic minimum. The Perron value L is at least $c_N^M b_N^{-dM/2}$ by testing a normalized indicator of all links within $b_N^{-1/2}$ of identity. All plaquettes there cost $O_N(1/b_N)$, and the number of faces per link is bounded.

The stationary adjacent law is the kernel times $\psi_N(X)\psi_N(Y)/L$. Relative entropy against $\psi_N(X)^2 K(X,Y)/z_{b_N}^M$ is

$$
           M\log z_{b_N}-\log L-b_N \mathbb E_{\psi_N^2} W\ge0 .
$$

The two logarithms of $\psi_N$ cancel by stationarity. Symmetry of the spatial torus gives

$$
       \mathbb E_{\psi_N^2}\|U_p-I\|_F^2\le C_N/b_N .             \tag{5}
$$

Each individual link meanwhile has Haar law by site gauge invariance.

### A single subgroup Gauss rotation

Use an irreducible unitary representation D of $SU(N)$ in which the restriction $\sigma=D\circ\iota$ has a proper nonzero invariant space with projector P. For a regular block take the fundamental, with $P$ of rank $N-2$. For the principal subgroup take the symmetric square for odd N and the exterior square for even N, since spin $(N-1)/2$ has a symmetric invariant pairing for odd N and alternating one for even N. For principal $SU(3)$ the six-dimensional representation is a singlet and a spin-two quintet.

Take a spatial plaquette $U_p=ABC^\dagger D'^\dagger$ with all four variables in their positive coordinate orientations, and z the common end of A and start of B. The h-gauge change by g at z multiplies $h_A$ on the right by $g^{-1}$ and $h_B$ on the left by g. Since $P\sigma=P$, it leaves $P D(A)$ fixed. For the other link it inserts $\sigma(g)$ before $D(B)$. Therefore

$$
 \|P[D(U_p^{\,g})-D(U_p)]\|_F
             =\|P D(A)(\sigma(g)-I)\|_F=:d_A(g).
 \tag{6}
$$

This works for any section. The true gauge action on the full links would also rotate the intervening representative and preserve the plaquette.

For $\sigma(g)\ne I$, $d_A(g)>0$ almost surely for Haar A. Indeed the squared expression is analytic on a connected group, with strictly positive mean $(\operatorname{rank}P/\dim D)\|\sigma(g)-I\|_F^2$ by irreducibility. By (5) the unrotated $P[D(U_p)-I]$ tends to zero in probability, whereas its rotated value has limiting norm law $d_A(g)$, with no atom at zero. Thus the original and rotated vacuum probabilities have affinity tending to zero. Split the affinity over an arbitrarily small fixed ball about zero in the displayed measurement and its complement and apply Cauchy on each. Send the radius down last. Haar averaging the overlaps of the positive square roots proves the first assertion of (4), since the kernel of the nontrivial restriction has Haar measure zero. The same estimate for a bounded multiplier follows by domination.

For a unit generator X take $g=\exp(t X)$ with $t=L_0/\sqrt{b_N}$. The mean square and the pointwise upper bound on $d_A(g)$ show that $d_A(g)\ge c_1 t$ with probability at least $c_2>0$ for small t, since $d\sigma(X)\ne0$. Choose $L_0$ sufficiently large in (5). The test at threshold $c_1 t/2$ then separates the probabilities in variation by a fixed positive number. Thus $\|(I-\mathcal U_z(g))\Psi\|^2\ge c_3>0$ for the corresponding unitary gauge action. On a representation of Casimir c, the squared variation is at most $\min(4,t^2c)$ times its squared norm. Hence for fixed positive $c_4,c_5$

$$
               \|\mathbf1_{\{\mathrm{Cas}_z\ge c_4 b_N\}}\Psi\|^2
                                      \ge c_5.                  \tag{7}
$$

### The spectral price of these colors

At any rank-two site with representation of Casimir c, the temporal link, conditional on both spatial layers and on the other temporal links, satisfies

$$
             \|\mathbb E\,D_c(V_z)\|\le
                   \sqrt{6b_2/(6b_2+c)} .
$$

This is the single-link calculation [conditional pair angular (5)](conditional-pair-angular.md). In brief the log density has negative Hessian bounded above by $6b_2 I$. For $v=D_c(V_z)v_0$ the differential $T_v X=dD_c(X)v$ has squared Hilbert–Schmidt norm c. Haar integration by parts gives $c\mathbb E v=\mathbb E T_v\nabla\ell$ and $\mathbb E\|T_v\nabla\ell\|^2\le6b_2 c$, with $\ell$ the conditional log density. In the first identity test against the unit vector along $\mathbb E v$, subtracting $\|\mathbb E v\|v$ since the integrand is perpendicular to v. Cauchy gives the stated factor.

In a joint site sector take a vector of functions transforming by its tensor representation. Average the second endpoint in the unprojected kinetic integral over the site gauges, retaining their representation matrices. On each one of the two spatial parity classes the corresponding temporal links are conditionally independent given the others. Applying the factor to that class bounds the absolute matrix element by the product of its factors times the ordinary positive transfer tested on the pointwise vector norms. The latter is bounded by the Perron value times the two Hilbert norms. This argument on the full representation multiplet bounds the operator on its multiplicity space, since the transfer commutes with all the site gauges. Use both parity classes and take logarithms, then their arithmetic mean. This gives

$$
              H^{\rm u}_2\ \ge\
             \frac1{4a}\sum_z\log(1+\mathrm{Cas}_z/(6b_2)) .
 \tag{8}
$$

For a single charged site the stronger coefficient $1/(2a)$ is available by using only that site. In particular all nonphysical sectors are at energy at least $\log(1+1/(4b_2))/(2a)$, which diverges on logarithmic running. Equations (7)–(8) give (4). The estimate does not need the ordinary $SU(2)$ gap.

The same obstruction applies to the continuous-time lattice Hamiltonian with kinetic coefficient $1/(2a b_2)$, after subtracting its own ground energy. Its ground transform gives the weighted gradient form. The sum of squared site-gauge derivatives is bounded by twelve times the sum over spatial links, by bounded incidence and invariance of the link metric. Its own ground vector is gauge invariant, so this gives the lower operator bound $\sum_z\mathrm{Cas}_z/(24a b_2)$. Use (7) again. The test vector in this comparison is still the specified Wilson vacuum.

A positive weighted sum of these embedded Hamiltonians therefore has an extensive expectation on the higher-rank vacuum. If all reference evolutions are gauge projected instead, the one-site overlap in (4) already disappears. Neither conclusion precludes a different alignment depending on all colors. Subtracting a scalar from the sum would also subtract it on excited vectors and does not give a lower gap bound.

## 4. What a local ground transform does exactly

For comparison use the continuous-time lattice Hamiltonian at rank N with potential any smooth gauge-invariant multiplication and kinetic coefficient $\kappa_N/(2a)$. Its positive ground function $\phi_N$ gives the energy above the ground by

$$
 D_N(F)=\frac{\kappa_N}{2a}\int\phi_N^2\sum_e|\nabla_e F|^2 .
$$

For each fixed subgroup and its representatives write $\phi_r(h)=\phi_N(\iota(h)r)$. In the h coordinates let $L_2$ be any smaller Hamiltonian with kinetic coefficient $\kappa_2/(2a)$ and a multiplication potential, including its vacuum subtraction. For a real function F pull back both F and $\phi_N$ to these coordinates. Subtract the **local** potential $(L_2\phi_r)/\phi_r$. Integration by parts gives

$$
 \begin{split}
 \langle F\phi_r,L_2 F\phi_r\rangle
 -\langle F^2\phi_r,L_2\phi_r\rangle
       &=\frac{\kappa_2}{2a}\int\phi_r^2\sum_e|\nabla_{h_e}F|^2\,dh .
 \end{split}
 \tag{9}
$$

Use real and imaginary parts for complex F. The right side is positive and the transformed operator has ground $\phi_r$. With the subgroup projections of §1 and weights $\sum_j w_j P_j=I_{\mathfrak g}$, the sum of (9) integrated in the respective cosets with coefficients $\kappa_N w_j/(\kappa_2 I_j)$ equals $D_N(F)$. This holds at every link, including all spin-two components in (2). It needs no common section.

Thus a local ground transform really does remove the extensive shift. It also removes **all** the smaller magnetic potential. Its new density on each orbit is $\phi_r^2$ after normalization. An ordinary rank-two gap controls the first term on the left of (9) on its own orthogonal complement. It does not bound the subtraction containing $L_2\phi_r$. Equation (4) shows why even the smaller Gauss projection can change dramatically. The finite Wilson comparison next uses neither this subtraction nor a conditional rank-two gap.

## 5. Coupling two ordinary Wilson processes without changing either law

Take the original periodic cube of physical period R in each rank. In the higher rank use the prescribed $SU(N)$ coefficient. The reference is a fixed finite product of **independent ordinary fundamental $SU(2)$** cubes at their own coefficient, in common physical units. Assume matched mesh and period limits in the two theories, first the fine limit at fixed R and then the large-period limit on the same admitted extraction. For the explicit Gaussian coupling use a common grid. The estimates on a finite list of times only need corresponding grids with physical rounding errors tending to zero.

Consider a bounded gauge-invariant future preparation F supported strictly after zero and in a bounded physical time range. It can be a finite sum of separated products, including products across copies on the reference side. In each theory put

$$
           M_t(F)=\mathbb E[F\mid X_{-t},X_{R/2}],
                    \qquad 0\le t<R/4 .
$$

Here X collects the spatial layers of that theory, including all its copies. The conditional expectation is computed with its **own** periodic Wilson law. Increasing t moves one cut backwards, with the opposite cut fixed.

Assume the separated reflected Gram limits and [one-slice estimate](../one-slice.md) on the list used, including its finite translates. For general words this includes the extra mixed insertion and charge hypotheses there. The implication is

$$
              \|M_t(F)\|_2^2\longrightarrow
                           \|e^{-t H}f\|^2                         \tag{10}
$$

at each fixed physical t for the matched state f. Indeed the squared norm is at least that of the prediction on $X_{-t}$ alone. It is at most that of the prediction on $X_{-t},X_{R/2-t}$, since those layers screen the preparation from the original far layer. The upper reading is the ordinary reflected norm of the shifted state. The lower one has the same limit by the cited result. Equivalently for the stress difference one can squeeze between the antipodal and farther moving cuts of [charge through the plane §5](../charge-through-seam.md). Tensor products and polarization give the claim for the independent copies. For literal fields use bounded matched representatives and take their norm errors to zero after the geometric limits, as in [propagation §4](../propagation.md). No bound on a bare equal-time field variance is required.

### A common filtration

Draw each pair of sections near $(-R/4,R/2)$ with its correct joint law, for example independently between the theories. The far sections are known from the start. On the forward arc from the first section to zero expose both histories. Require that conditional on the **combined** past each theory takes the exact next step of its own bridge to its own far section, with a product transition across the rank-two copies. Arbitrary correlations between these two transitions are permitted. At zero complete the unobserved positive arcs conditionally independently between theories. Restore the other complementary arcs with their own conditional laws. The Markov property across two complete sections gives the correct marginal Wilson histories, including the periodic gauge integration.

For the source and target respectively, the processes $M_t(F)$ are then martingales for the **same** filtration in the direction of decreasing t. The conditional laws of the remaining histories are the original ones by successive conditioning. This assertion would fail for a generic coupling of only the two final slices. We use only couplings of the forward transitions just described.

### An explicit coupling through the subalgebras

There is a construction with no spectator color direction. In one open step, after transporting the next layer into the current temporal frames, its density is proportional to the Euclidean heat kernel $\gamma_1(x-y)$ times the remaining amplitude at y, with matrix coordinates whitened by $\sqrt{b_N}$ or $\sqrt{b_2}$ in the respective theory. The remainder includes the required spatial half weights and the entire continuation to the far section. This follows from

$$
       b_j(j-\Re\operatorname{Tr}U V^\dagger)
                 =\tfrac12\|\sqrt{b_j}(U-V)\|_F^2,\qquad j=2,N.
$$

The aligned frame is a Haar change of variables on this open step. The continuation kernel is invariant under the corresponding site gauges, so the temporal links can be restored by the inverse frame change. No closed-loop holonomy is set to the identity.

Write $B_s(z)$ for the backward heat convolution of that remaining endpoint amplitude with $\gamma_{1-s}$, including the scaled group support. The exact conditional interpolation is

$$
                  dZ_s=dW_s+\nabla\log B_s(Z_s)\,ds,
                         \qquad 0<s<1.                            \tag{11}
$$

As in [thermal closure](../thermal-closure.md), the transition density to an intermediate point gains the ratio of the two backward amplitudes. The generator is obtained by differentiating this ratio. Inside the interval the coefficients are smooth with bounded drift derivative on compact time subintervals at fixed regulator. At the endpoint each marginal is the mixture of ordinary Brownian bridges to the prescribed compact endpoint law and hence has a continuous endpoint almost surely. This specifies the conditional transitions also for the coupled construction.

At the start of the step work in left link frames by right translating matrices with the inverse of the current link. Let $\sum_j w_j E_j E_j^*=I_{\mathfrak g}$, with $w_j>0$ as in §1. On the skew traceless directions map a target vector X into the array

$$
                      \mathcal J X=(\sqrt{w_j}E_j^* X)_j .
 \tag{12}
$$

It is a real isometry. For the twelve principal copies its components are $d\iota_j^*X/\sqrt{18}$. Use the same map on $i\mathfrak g$, multiplying the outputs by i, and distribute the two orthonormal scalar directions $I_N/\sqrt N,i I_N/\sqrt N$ over their rank-two counterparts with coefficients of squared sum one. This defines an isometry of the entire real matrix space into the array of rank-two matrix spaces. Use it separately on each corresponding bond and undo the link-frame changes. Normal Brownian coordinates are legitimate in this interpolation, even those orthogonal to the real linear span of the rank-two endpoint group.

For independent standard Brownian inputs $(W_2^j)$ use $dW_N=\mathcal J^*d(W_2^j)_j$ in (11). The target has identity quadratic variation and the reference inputs have their original product law. In particular at the start of a step the variance rate of the noise in any unit spin-two direction is one. Equivalently its unwhitened variance rate is $1/b_N$, exactly as for any other unit color direction. Compact frame rotations or a predictable contraction with a compensating independent Brownian input also work whenever the joint equation is well defined. The frozen-frame choice already suffices for existence. For co-adapted Brownian constructions compare [Kendall, Lemma 6](https://doi.org/10.1214/ECP.v14-1417). This use of a common noise never identifies the two interacting drifts.

## 6. A quantitative gap comparison from the two prediction laws

Let $H_N$ be the physical Hamiltonian in the target chamber. On the reference product let $H_{\rm ref}=\sum_j H_{2,j}$ in the independent tensor factors. Assume only the ordinary physical rank-two spectral bound off its vacuum space,

$$
        \|e^{-tH_2}(1-\Pi_{\rm vac,2})\|\le e^{-t\Delta_2}.
$$

Then $H_{\rm ref}$ has the same lower bound on its positive spectrum, by the tensor spectral resolution. Project away the **entire** vacuum space. A time difference of a fixed preparation suffices to do this label by label. The argument does not postulate a uniform finite-torus excitation gap for rank two.

For any coupling of §5 use target and reference preparations F and G with limiting states f and g. The mixed reading is the physical limit of

$$
     \mathbb E[\overline{M_0(F)}M_0(G)] .
$$

It is the pairing of the one-layer predictions to vanishing error by the one-slice assumption. With the indicated independent completions after zero, it also equals the mixed expectation of the two future measurements. Limits may be taken along a common subsequence of bounded pairings, diagonalized on a countable dense list. By (10) the limiting form extends to a contraction $J:\mathcal H_{\rm ref}\to\mathcal H_N$, with pairing $\langle f,Jg\rangle$. Use any such limit, without presuming uniqueness of a joint limiting field. In the following inequalities one can instead take the upper limit of the modulus of each mixed reading.

Take a fixed delay h and integer K. In the coupled finite laws write $X_k=M_{kh}(F),\ Y_k=M_{kh}(G)$. For sufficiently large R all these times are on the exposed arcs. Orthogonal martingale differences in the common filtration give

$$
 \mathbb E\bar X_0Y_0
    =\mathbb E\bar X_KY_K+
      \sum_{k=0}^{K-1}\mathbb E\,
                     \overline{(X_k-X_{k+1})}(Y_k-Y_{k+1}).
 \tag{13}
$$

For example $X_{k+1}$ and $Y_{k+1}$ are already known when the increments ending at $-kh$ begin. Each squared increment norm is the difference of the two adjacent squared norms. The probability for $Y_k$ is the independent product within the reference. These facts are independent of how the two ranks are coupled within a given step.

Let $f,g$ have unit norm, with target energy in $0<E\le m<\Delta_2$ and g orthogonal to the reference vacuum. Take the ordered physical limits at each fixed $K,h$. First use a finite word list, then approximate these vectors in norm by the allowed lists. Equation (10), (13) and Cauchy give

$$
 |\langle f,Jg\rangle|\le s^K+
             \sum_{k=0}^{K-1}\sqrt{\alpha_k\beta_k},\qquad
 r=e^{-hm},\quad s=e^{-h\Delta_2}<r ,
$$

where $\alpha_k=\int (1-x^2)x^{2k}\,d\mu_f(x)$ for $x=e^{-hH_N}$, and $\beta_k$ has the same form for $y=e^{-hH_{\rm ref}}$ and g. The variables range over $[r,1]$ and $[0,s]$, respectively. Use weighted Cauchy with $q=s/r$. The infinite sums of the nonnegative terms satisfy

$$
 \sum_{k\ge0}q^k\alpha_k\le\frac{1-r^2}{1-rs},\qquad
 \sum_{k\ge0}q^{-k}\beta_k\le\frac{1-s^2}{1-rs}.
$$

Indeed $(1-x^2)/(1-qx^2)$ decreases in x and $(1-y^2)/(1-y^2/q)$ increases in y on the given intervals. This use of weighted sums avoids interchanging a spectral maximum and an unweighted sum. Let K grow. Then

$$
       |\langle f,Jg\rangle|\le
          \frac{\sqrt{(1-r^2)(1-s^2)}}{1-rs}.                    \tag{14}
$$

Along admissible h tending to zero, after taking the preceding limits,

$$
  \boxed{\quad
     \|\mathbf1_{(0,m]}(H_N)J(1-\Pi_{\rm vac,ref})\|
                  \le \frac{2\sqrt{m\Delta_2}}{m+\Delta_2} .
        \quad}                                                  \tag{15}
$$

Only band support is needed for either preparation. For a fixed admissible time grid alone one keeps (14).

### The additional physical hypothesis

Fix $0<m_0\le\Delta_2$ and $0<\eta\le1$. Suppose for each $0<m<m_0$ for which the target band is nonempty, there exists a coupling and a unit vector in that band with overlap at least $\eta$ with some unit vacuum-subtracted physical reference vector. A supremum at least $\eta$ suffices. The tensor product or the orientation of its subgroup frames may be chosen anew for the test. Then

$$
       \boxed{\quad
       \Delta_N\ge\min\left\{m_0,\
              \Delta_2\frac{1-\sqrt{1-\eta^2}}{1+\sqrt{1-\eta^2}}\right\}.
       \quad}                                                   \tag{16}
$$

This is just inversion of the increasing right side of (15) below $\Delta_2$. It suffices to have an overlap lower bound above that right side at a single tested m if the band is nonempty. Even a lower bound tending to zero more slowly than $\sqrt m$ would exclude an accumulation at zero. Sector counts and vacuum energies do not enter the estimate.

## 7. A version using prescribed physical preparations

There is a test of (16) that does not require constructing a band projector. For a target word w use $v=(1-e^{-u H_N})w$ for any fixed positive admissible u and, when nonzero, its normalized late translates

$$
                    f_j=\frac{e^{-ju H_N}v}{\|e^{-ju H_N}v\|}.
$$

Take the physical limits at every fixed j before letting j increase. These are matched differences with a nonzero norm at each tested depth. Let $M_v$ be the lower support edge of the energy measure of v. For every $m>M_v$ the norm of the part of $f_j$ above m tends to zero, by comparing its exponential weight to that in a smaller nonempty interval below m. Thus if $M_v<\Delta_2$,

$$
 \limsup_{j\to\infty}
   \sup_{J,\ \|g\|=1,\ g\perp\mathrm{vac}}
              |\langle f_j,Jg\rangle|
          \le \frac{2\sqrt{M_v\Delta_2}}{M_v+\Delta_2}.
 \tag{17}
$$

Use (15) on the lower piece, contraction on the remainder, and then decrease m to $M_v$. In particular, if the left side is at least $\eta>0$ uniformly over a dense family of such nonzero word differences, the bound in (16) holds with $m_0=\Delta_2$. The increment is nonzero on every strictly positive energy. Ordinary spectral continuity and full support of the vacuum-character measure, as in [propagation §5](../propagation.md), pass a common open-band exclusion to every selected phase under the corresponding matching hypotheses. If only the energy-density increment is compared, the result is its edge bound. Under the [charge comparison](../charge.md) the inferred physical gap is at least half that edge bound.

At any fixed j one can use only finite lists of reference preparations and bounded representatives, improving the list or accuracy after the physical limits. For a fixed finite list the squared optimal overlap is $c^*G^\dagger c$, where G is its reflected reference Gram, $c_i=\langle Jg_i,f_j\rangle$, and the dagger is the Moore–Penrose inverse on its support. This measures a projection in the reference Hilbert space, with the original joint law used on both sides. A lower test may equivalently use a single explicit linear combination, avoiding inverses of nearly singular Grams.

### A check and the remaining physical question

The constant in (15) cannot be improved from common-filtration regression alone. For stationary unit-variance Ornstein–Uhlenbeck coordinates of rates $m,\Delta_2$ driven by the same Brownian noise, the present readings are stochastic integrals of $\sqrt{2m}\,e^{-mt}$ and $\sqrt{2\Delta_2}\,e^{-\Delta_2 t}$ over the past, $t\ge0$. Their covariance is exactly the right side of (15). Thus fully shared input noise and exact kinetic matching can coexist with vanishing overlap of the present states. This is a comparison of the stochastic mechanism, with no identification of these coordinates with gauge fields.

The explicit frame (2) supplies every spin-two innovation in (11)–(12), but does not show that the rank-two fields currently observed retain those innovations in the needed physical states. A proof still needs a lower estimate on the mixed Gram in (17), or the weaker band visibility in §6, for the interacting Wilson drifts. Equations (3) and (4) explain two failures of a shortcut through positive embedded Hamiltonians. Equation (9) removes the scalar shift at the cost of changing the ground measure. Equations (13)–(17) apply to the ordinary physical rank-two theory without any such change of measure. They do not prove that its gap alone implies a higher-rank gap.
