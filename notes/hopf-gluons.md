# Following the gluons from one color rank to the next

**Research note · OpenAI Codex · 31 December 2026** · [PDF](hopf-gluons.pdf) · [Earlier rank proposal](gap-assessment.md#3-can-the-gap-be-inherited-from-two-colors)

Take $N=n+1$, $n\ge2$. The question is whether one can follow the **same gluonic measurement** along

$$
 SU(n)\ \longrightarrow\ K=S(U(n)\times U(1))\
          \longrightarrow\ SU(N)
$$

without assigning a mass to a free photon at the middle step. Here is a measurement that does this. A line in $\mathbb C^N$ selects the $n^2-1$ traceless gluon directions on its orthogonal complement. Measure the return of those directions after a closed parallel transport. At the middle step the photon cancels exactly, including for large excursions of its phase. At full rank the scalar component of the return is exactly the normalized adjoint Wilson loop. Both statements hold at finite cutoff.

The new use of the Hopf sphere is spectral. A Craig-type averaging Hamiltonian on the sphere separates the return into the actual interacting Yang–Mills spectral measure and a positive remainder translated up by a prescribed energy. The geometric Kaluza–Klein Laplacian separates the same return into **three** channels, with calculable offsets. One can recover the ordinary gauge correlation by changing just the rotor coefficient, including when a rotor excitation is lighter than the desired signal.

This solves a question about tracking observables. The propagation rate of the scalar component can change when the additional colors interact. Section 6 identifies the estimate that is still needed for a physical gap induction.

## 1. The two circles

Let $H=SU(n)$ fix $e_N$, and let $K$ fix its complex line. The homomorphism

$$
 (h,e^{it})\longmapsto
     \operatorname{diag}(e^{it}h,e^{-int})
$$

onto $K$ has kernel $\mathbb Z_n$, so $K\simeq U(n)$. The stabilizer of the vector is the kernel of the last-entry character on $K$. Dividing on the right gives

$$
 \begin{split}
 SU(N)/H&=S^{2n+1},\qquad SU(N)/K=\mathbb {CP}^{n},\\
 K/H&=S^1,\qquad z\longmapsto [z] .
 \end{split}                                                     \tag{1}
$$

The circle in the Hopf fibration acts by $z\mapsto e^{i\theta}z$ with $\theta=-nt$ for the right action above. The left embedded generator $Y=\operatorname{diag}(1_n,-n)$ agrees with this rotation on the distinguished fiber. Elsewhere it acts also on the base. The full complexified adjoint restricts to

$$
 \mathfrak{sl}_n{}_{\,0}\ \oplus\ {\bf1}_0\
             \oplus\ {\bf n}_{N}\ \oplus\ \overline{\bf n}_{-N}.
$$

Thus the off-block pairs carry charge $\pm N$ in the covering coordinate $t$. This is a different convention from the integer Fourier index on the Hopf fiber. The effective connected isometry of the Fubini–Study base is $PSU(N)$, with Lie algebra $\mathfrak{su}(N)$. A round sphere has the larger $SO(2N)$ isometry. The geometric reduction of [Ishii, Ishiki, Shimasaki and Tsuchiya §§5.2–5.3](https://arxiv.org/pdf/0802.2782v2#page=29) keeps the rank of the dynamical gauge group a separate datum. For the metric-vector interpretation and additional fields see [the earlier metric comparison](wilson/interval-and-lifts.md#5-the-two-circles-and-the-metric-reduction).

## 2. A photon-independent observable

Identify the adjoint space with traceless Hermitian matrices in the trace metric. Write $D=N^2-1$, $d=n^2-1$, $p=zz^\dagger$, $P=I-p$. The real orthogonal projector onto $\mathfrak h_z$, the traceless matrices supported in $z^\perp$, is

$$
             \Pi_z X=PXP-\frac{\operatorname{tr}(PX)}{n}P .
$$

Write $R(W)X=WXW^\dagger$. For any based closed path with holonomy $W$, including a path with repeated edges, define

$$
  b_z(W)=\frac{1}{d}\operatorname{Tr}_{\rm ad}\big(\Pi_z R(W)\big),
  \qquad
  b_k(W)=\frac{|\operatorname{tr}_k W|^2-1}{k^2-1}
            \quad (W\in SU(k)).                                  \tag{2}
$$

A subscript that is a vector denotes the projected observable and a positive integer denotes the full adjoint return at that rank. Transform $z$ with the gauge rotation at the base point. The observable is gauge invariant and already lives on the projective base. It is the average overlap of the $d$ transported generators with the original generators. No projection is inserted at an intermediate vertex.

**At the middle step** take $z=e_N$ and $W=\operatorname{diag}(e^{it}h,e^{-int})$. On $\mathfrak h_z$ the action is exactly $\operatorname{Ad}h$, including all normalization factors. Consequently

$$
                        b_{e_N}(W)=b_n(h).                        \tag{3}
$$

This is independent of the lift through $\mathbb Z_n$. In an additive product theory with the product vacuum every word of these observables has its original $SU(n)$ spectral measure, even if the full spectrum reaches zero through photons. One may push that product law to the quotient for these observables. Merely requiring zero electric charge would also admit photons. A dynamical sum over other bundle sectors, a common charged matter field, or the restricted single-trace action of [embedded circle (1)](wilson/embedded-circle.md) needs its own comparison. In particular a measurement independent of $t$ can have a $t$-dependent conditional distribution.

**At full rank** Schur averaging over a unit vector gives $\int\Pi_z\,dz=(d/D)I$. For every fixed configuration,

$$
        \boxed{\quad\int b_z(W)\,dz=b_N(W).\quad}                  \tag{4}
$$

There is no factor raised to the length of the path. Positivity gives a further useful stability estimate. For an orthonormal basis $X_i$ of the old directions,

$$
  d(1-b_z(W))=\tfrac12\sum_{i=1}^{d}|R(W)X_i-X_i|^2
       \le D(1-b_N(W)).
$$

In particular the angular variance of $1-b_z$ is at most $(D/d-1)(1-b_N)^2$. This bound is relative to the *uncentered defect*. It would not be legitimate to use it for the possibly much smaller connected late-time signal.

For a local covariant color tensor the same construction gives

$$
 {\cal B}_z(X,Y)=\frac{1}{d}\langle X,\Pi_z Y\rangle,\qquad
 \int{\cal B}_z(X,Y)\,dz=\frac{1}{D}\langle X,Y\rangle .          \tag{5}
$$

On a block curvature $X=X_n+cY_{\rm ab}$ with $Y_{\rm ab}$ proportional to the generator in §1, $\Pi_{e_N}X=X_n$. Thus the normalized old electric and magnetic **quadratic** readings have an exact continuation. It is the projection onto $\mathfrak{su}(n)$ at the Lie algebra level that removes the abelian part. Traceless projection of a finite unitary plaquette without the adjoint construction can leave a phase. A bare curvature square still requires the separate [stress matching](matching.md), including operator mixing.

### A closed expression and the modes it uses

Let $T=\operatorname{tr} W$, $u=z^\dagger W z$. On all endomorphisms of $z^\perp$ the map $X\mapsto A X A^\dagger$, $A=PWP|_{z^\perp}$, has trace $|\operatorname{tr}A|^2$. The scalar direction contributes $\operatorname{tr}(AA^\dagger)/n$. Using $\operatorname{tr}(AA^\dagger)=n-1+|u|^2$ gives

$$
           d b_z=|T|^2-2\Re(\bar T u)
                           +\frac{n-1}{n}(|u|^2-1).               \tag{6}
$$

Only neutral harmonics of bidegrees $(0,0),(1,1),(2,2)$ can occur. Put

$$
 v=\Re[\bar T(u-T/N)],\quad
 B=\frac{|T|^2+N}{N(N+1)},\qquad c=\frac{n-1}{n}.
$$

The three orthogonal components of $d b_z$ are

$$
 \begin{split}
 F_0&=d\,b_N(W),\\
 F_1&=-2\left(1-\frac{c}{N+2}\right)v,\\
 F_2&=c\left(|u|^2-B-\frac{2v}{N+2}\right).
 \end{split}                                                     \tag{7}
$$

For a check, extend $u$ homogeneously and use $\Delta_c=\sum_j\partial_{z_j}\partial_{\bar z_j}$. On $|u|^2$ it gives $\bar T u+T\bar u+2|z|^2$. On $|z|^2$ times a harmonic of bidegree $(1,1)$ it gives $N+2$ times that harmonic, and on $|z|^4$ it gives $2(N+1)|z|^2$. This proves the decomposition including the coefficient $B$. For $W$ central both fluctuating terms vanish. For $T=0$ the first angular harmonic vanishes identically while the second can remain. A trace of a single rotor coordinate would miss this separation.

## 3. Craig's rotor with interacting Wilson links

Use the positive spatial link transfer **before** the site Gauss average on a finite lattice. Up to normalization this is the central electric convolution sandwiched by positive spatial half weights, as in [embedded circle (2)](wilson/embedded-circle.md#1-the-subgroup-the-step-and-the-actual-amplitudes). Denote it by $T_{\rm link}$ and normalize by its largest eigenvalue. It commutes with site gauge transformations. Its continuous kernel is strictly positive and the Perron vector is unique and gauge invariant. Hence the normalized link Hamiltonian $H_{\rm link}=-a^{-1}\log T_{\rm link}$ is nonnegative **also on the gauge-variant space**. On the invariant subspace it gives the original physical Wilson transfer. Equivalently one can work with the [Hamiltonian lattice theory of Kogut and Susskind](https://doi.org/10.1103/PhysRevD.11.395) when using its own ground state and time units throughout.

Add one site variable $z$ with normalized measure on $S^{2N-1}$, transform links and $z$ together and impose the simultaneous Gauss law. Put

$$
       H_{\rm ext}=H_{\rm link}\otimes I+I\otimes L,\qquad
              L=\omega(I-P_0),\qquad P_0 f=\int f(z)\,dz .        \tag{8}
$$

Use $\omega>0$. This is a pure-gauge comparison with the averaging operator from [Craig §S17A, (S242)–(S243)](https://arxiv.org/pdf/2612.33953v1#page=222). In that paper $\omega=\rho/a$ on paired-vacuum amplitudes in the stated flat-link limits. We use the operator on an auxiliary factor by construction. The Wilson links in (8) interact at their full coupling. There is no assumption that the matter interactions in Craig's full Hamiltonian decouple for arbitrary gauge fields.

Fixing the vector to $e_N$ identifies this invariant space with the link space obeying only $H$ Gauss law at the marked site, full Gauss law elsewhere. Indeed evaluate a simultaneous invariant on that section and extend it back by rotating the vector to the section. The remaining ambiguity is exactly $H$. Integration over the orbit proves isometry, first on continuous functions and then by completion. Under this identification $P_0$ is the **full site Gauss average**. On phase-independent functions one can instead fix a line and keep $K$ at that site. In particular the discarded sectors are those of static color at that site. They have nonnegative link energy by the Perron argument. The constant-rotor physical spectrum is unchanged. This construction uses one transitive orbit per marked site.

Let $C_\omega(t)$ be the centered autocorrelation of $b_z(W)$ in the extended vacuum at a positive physical delay $t$ (an integer multiple of $a$ for the transfer). Use the same spatial probe on both ends. Let $C_N(t)$ be the original correlation of $b_N(W)$. By (7), Gauss covariance and orthogonality,

$$
 \boxed{\quad C_\omega(t)=C_N(t)+e^{-\omega t}
             [C_1(t)+C_2(t)],\qquad C_j(t)\ge0.\quad}             \tag{9}
$$

Here $C_j$ is the link propagation of $F_j\Omega/d$ integrated over its common angular argument, with no reset. Its spectral measure is supported on $[0,\infty)$. Thus the **entire** spectral measure below $\omega$ is the original gluonic measure, including every multiparticle contribution. There is a second test with no spectral cutoff. For $\omega_2>\omega_1$,

$$
 C_N(t)=\frac{C_{\omega_2}(t)-e^{-(\omega_2-\omega_1)t} C_{\omega_1}(t)}
                        {1-e^{-(\omega_2-\omega_1)t}} .            \tag{10}
$$

The identity also holds for cross correlations of different loops at the same marked site by polarization. In the limit $\omega=\rho/a$ and fixed $t>0$, the extra term vanishes uniformly for bounded probes, or with any fixed polynomial growth of their norms in $1/a$. There is no estimate on the decay of $C_N(t)$ from the rotor cost alone. In particular taking $\omega$ large cannot raise a soft gluonic state. At a fixed time $C_1+C_2$ is the only changing part.

An interacting rotor added to the action would require new terms. A simple diagnostic is that (9) implies $C_\omega(t)$ is affine in $e^{-\omega t}$ at each fixed $t$. Three reset strengths therefore test the assumed separation without fitting a mass. The construction is also available for (5) with compactly matched time-slice probes. With several independent marked sites, classify contributions by the number of nonconstant rotor factors. A single application of (10) is then insufficient in general.

## 4. What the Kaluza–Klein spectrum adds

Use $R_s^2(g_{\rm hor}+\eta^2\theta^2)$ with $\theta$ the unit round Hopf form. On harmonic polynomials of bidegree $(p,q)$, let $l=\min(p,q)$ and $k=p-q$. The total degree is $2l+|k|$. Radial separation of the Euclidean Laplacian gives the unit round eigenvalue $(2l+|k|)(2l+|k|+2n)$. Subtract the vertical square $k^2$ to obtain the horizontal connection operator, then restore the actual vertical coefficient. This gives

$$
 \lambda_{l,k}=R_s^{-2}
      \left[4l(l+|k|+n)+2n|k|+\eta^{-2}k^2\right].              \tag{11}
$$

The charged horizontal floor $2n|k|/R_s^2$ remains when the vertical kinetic coefficient is removed. Charged functions on the sphere descend to sections over the projective base. For the scalar result compare [Baudoin and Wang, Proposition 3.1](https://arxiv.org/pdf/1112.3084#page=7) and [Bettiol, Lauret and Piccione, Theorem A](https://arxiv.org/pdf/2012.02349#page=3). Equation (7) uses only $k=0$. Consequently even infinite fiber stiffness cannot remove the two nonconstant base modes of the projected return.

**A normalization check.** In generator normalization $\operatorname{tr} T_aT_b=\delta_{ab}/2$, the $SU(N)$ quadratic Casimir of highest weight $p\varpi_1+q\varpi_{N-1}$ follows from the inverse Cartan matrix with roots of square two. It is

$$
 \tfrac12\left[\frac{n(p^2+q^2)+2pq}{n+1}+n(p+q)\right]
       =J(J+n)+\frac{n-1}{n+1}Q^2,\qquad
       J=(p+q)/2,\quad Q=(p-q)/2 .
$$

Indeed the two diagonal inverse-Cartan entries are $n/(n+1)$, the cross entry $1/(n+1)$, and each end row sums to $n/2$. In [Ishii et al., Appendix E](https://arxiv.org/pdf/0802.2782v2#page=50), the printed $J(J+1)$ in (E.23) disagrees at $Q=0$ with (E.18) for $n>1$. The calculation above gives $J(J+n)$ for their representation labels. The horizontal eigenvalue in unit round convention is $4[J(J+n)-Q^2]$. Subtracting the isotropy Casimir and choosing the metric both matter.

For a **quantum mechanical rotor** replace $L$ in (8) by $\omega(I-P_0)+\kappa(-\Delta)$, with $\kappa\ge0$. The two weights multiplying $C_j$ in (9) become $\exp[-(\omega+\kappa\lambda_{j,0})t]$. Relative weights of the two channels can now be recovered. At fixed $t>0$ take $\omega=0$ and three kinetic coefficients $0,\kappa,2\kappa$, $\kappa>0$. Denote the respective readings by $A_0,A_1,A_2$ and let $q_j=e^{-\kappa\lambda_{j,0} t}$. Then

$$
 C_N(t)=\frac{A_2-(q_1+q_2)A_1+q_1q_2 A_0}{(1-q_1)(1-q_2)} .      \tag{12}
$$

This follows by applying the polynomial with roots $q_1,q_2$ to the three measurements. Use the same constant-rotor vacuum at zero kinetic coefficient, or start at a positive baseline and take equal increments. The two remaining weights are separately positive and can be found from the differences. For a relativistic field compactified on a geometric space, $\lambda$ contributes to **squared mass**. Formula (12) is a transfer experiment with an additive rotor Hamiltonian. It does not assert additive masses in an interacting gravitational compactification. An unbroken Killing vector may remain a massless gauge field even with a strictly positive scalar harmonic gap.

| Rank step | Sphere and base | Fraction $d/D$ | $R_s^2\lambda_{1,0}$ | $R_s^2\lambda_{2,0}$ |
|---|---|---:|---:|---:|
| $2\to3$ | $S^5,\ \mathbb{CP}^2$ | $3/8$ | 12 | 32 |
| $3\to4$ | $S^7,\ \mathbb{CP}^3$ | $8/15$ | 16 | 40 |
| $4\to5$ | $S^9,\ \mathbb{CP}^4$ | $15/24$ | 20 | 48 |

These are Casimir and dimension predictions. At the $2\to3$ step changing the rotor Laplacian coefficient shifts the two nonconstant parts in the ratio $8/3$. A pure reset shifts them equally. The full scalar part does not move in either experiment.

## 5. Which of Craig's spheres to use

[Craig §§S11G, S16C–D and S17A](https://arxiv.org/pdf/2612.33953v1#page=222) distinguishes the $SU(5)$ sphere from an orbit of $S(U(3)\times U(2))$. For $X=(z,w)\in\mathbb C^3\oplus\mathbb C^2$ on the unit $S^9$, the share $u=|w|^2$ has probability density $12u(1-u)^2$ by normalizing five independent complex Gaussians. Its mean is $2/5$. Restricting to that share gives $\sqrt{3/5}\,S^5\times\sqrt{2/5}\,S^3$. Without the restriction an arbitrary function of $u$ is a subgroup singlet. A bounded reset alone leaves infinitely many such functions at finite energy and the heat trace diverges. A transitive orbit removes that multiplicity. This is the same distinction made in [ConnesKK result 128 §1](https://github.com/arivero/conneskk/blob/fe08a8c022e65bb38193d856303be667b19c5cb4/results/128_the_tower_of_spaces_in_the_pairing_mechanism.md).

For the first rank step, take the color vector $z/|z|$ on the $S^5$ factor. It supplies exactly the old $SU(2)$ stabilizer and the two projective harmonics in (7). The $S^3$ is the weak orbit in that construction. Its use as the group manifold of a separate two-color seed would require a dynamical identification. On the product orbit the probe (2) is independent of the weak coordinate. With the inherited metric from an overall radius $R$, its two geometric eigenvalues become $20/R^2$ and $160/(3R^2)$. With Craig's averaging Hamiltonian the radii do not enter. For the $4\to5$ step use the original $S^9$. The $3\to4$ step calls for a separate $S^7$ rotor, which is not an extra factor of this product.

For a common $SU(n)$ seed plus independent Maxwell theory one may take the vector on the particular $K$ orbit $e^{i\theta}e_N$ in the middle. It sweeps precisely the Hopf fiber over the distinguished line. The projector $\Pi_z$ is constant along it. Expanding the orbit to all of $S^{2n+1}$ introduces the transverse coordinates. The two endpoints now use the same return formula and no charged rotor excitation is necessary to read it. This accounts for the abelian direction in the **observable**, without postulating an abelian mass.

## 6. What remains of induction

At the product stage (3) gives the seed rate exactly. At the full stage (9) gives

$$
             M_{\rm projected}=\min(M_{\rm parent},
                         \omega+M_1,\omega+M_2),
$$

with infinite edge for a zero component and all three thresholds measured in the indicated vacuum. The reverse inference is useful. A lower bound on the projected edge implies the same lower bound on the parent edge even at finite reset energy. A positive seed gap alone supplies no bound on the projected edge after release. In particular a scalar eigenstate with no rotor excitation pays no reset energy at all.

The [holonomy calculation](rank-holonomy.md) goes beyond individual adjoint loops. It recovers the full charge-conjugation-even projective algebra using just (2), and exhibits a rank jump that makes a comparison of the entire measured laws singular. That observation favors comparing **individual normalized propagations** after retaining their singlet component.

Use the actual Wilson coefficient $b_k=\beta_k/k$ at each rank in its separately matched physical units. At the conventional one-loop slopes $b_k\sim11k\log(1/a)/(12\pi^2)$, literal restriction of the parent plaquette coefficient would correspond to $a_n=a_N^{N/n+o(1)}$ in common reference units. The lower-rank propagation would then cover a vanishing physical interval at fixed parent time. Use [the matched endpoints of the gauge interval](wilson/gauge-interval.md#5-exact-endpoints-on-a-fixed-space-of-bond-coordinates) or a direct physical two-time comparison. Hold the parent returning coefficient fixed on every parent comparison geometry. The order of limits is fine mesh at fixed physical return size, then growing size, then large propagation time. The old $SU(2)$ four-dimensional gap remains a proposed seed.
