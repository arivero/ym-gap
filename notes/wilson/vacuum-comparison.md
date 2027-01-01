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

Positive embedded Hamiltonians give no shortcut: their sum charges the actual vacuum at least $c_N V_s/a$, and the ground transform (9) that removes this shift also removes the smaller magnetic potential. On the unprojected SU(2) transfer, sites of Casimir $c_z$ cost at least $(4a)^{-1}\sum_z\log(1+c_z/(6b_2))$. Classically, the conjugation average of the projected curvatures exceeds the matched magnetic form by $(q/q_*)^2\frac{N(NI-2)}{N^2-4}\|\Pi_{\ker B}(A\wedge C)\|^2$, positive on commuting flat fields (3). On the Perron vacuum $\mathbb E\|U_p-I\|_F^2\le C_N/b_N$ (5). One $SU(2)$ site Gauss projection has overlap tending to zero (8). Proofs are in §§2–4 of the [earlier version](https://github.com/arivero/ym-gap/blob/c449cd97ba747698896aa2d083cde789a889be26/notes/wilson/vacuum-comparison.md?plain=1#L55-L186). Equation (4), cited in what remains, is there too.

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
