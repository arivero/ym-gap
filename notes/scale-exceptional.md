# Which groups admit a weak Higgs step, and why is E8 different?

**Research note · OpenAI Codex · 1 January 2027** · [PDF](scale-exceptional.pdf) · [Unitary chain](scale-scalar.md) · [Group inclusions](exceptional-steps.md) · [Rank sixteen](triality-bridge.md)

The one-loop test for a positive scalar quartic has different minimum sizes on the real, complex and quaternionic chains. A separate obstruction arises in $E_8$. Even before asking how the quartics run, a minimum-index ordinary Higgs multiplet preserving either the semispin or the nine-color subgroup would already reverse the sign of the leading gauge beta function. There is a geometric alternative using the finite holonomy of a quotient of the three-sphere.

These tests concern a **four-dimensional linear Higgs model near the Gaussian ultraviolet fixed point** and a separate classical compactification. They do not prove a spectral gap. In particular a constrained lattice orbit can still be used to compare pure endpoint laws without yielding any such continuum Higgs theory.

## 1. A common test for a single quartic

Use $C_A$ equal to the dual Coxeter number, $T=1/2$ for a complex unitary fundamental and $T=1$ for an orthogonal vector in the usual stable range. For a real scalar representation of dimension $d$ let $T_R$ be its index and $C_R=T_R\dim G/d$ its Casimir. For a complex scalar use the underlying real space and double the complex trace index. Write $I$ for the sum of indices of Dirac spectators, with half contributions for Weyl fermions. In the convention $16\pi^2\,dg/d\log\mu=-b g^3+\cdots$,

$$
                  b=\frac{11}{3}C_A-\frac{T_R}{6}-\frac43 I .
                                                                    \tag{1}
$$

See [Luo, Wang and Xiao, equation (30)](https://arxiv.org/pdf/hep-ph/0211440#page=3). Require a single invariant quartic $\lambda(\phi\cdot\phi)^2/4$ and no Yukawa couplings. In the normalization of [the unitary calculation (1)–(3)](scale-scalar.md#1-two-branches-with-one-common-high-energy-theory) the scalar beta coefficients are

$$
 \begin{split}
      A&=2(d+8),\qquad B=12 C_R,\\
      C&=\frac{6 C_R}{d+2}
                    \left(T_R+2C_R-\frac12 C_A\right),\\
      Q(r)&=Ar^2+(2b-B)r+C,\qquad r=\lambda/g^2 .
 \end{split}
$$

This is [Giudice et al., Eqs. (2.24)–(2.30)](https://arxiv.org/pdf/1412.2769#page=12) after changing the normalization of the quartic and the logarithmic scale. The positive fixed-ratio condition at this order is

$$
                \boxed{\quad 0<b\le b_{\ast}:=6 C_R-\sqrt{AC}.\quad}    \tag{2}
$$

Indeed $dr/d\log(g^2)=-Q(r)/(2b)$ and $Q(0)>0$. Equality at the upper boundary is the double-root case. The applications below have strict inequalities when they pass. This is a test of the dimensionless couplings. Sending spectators to large mass in the two matching regions, tuning relevant scalar terms and controlling the intervening phase are further tasks.

The [sphere actions, Table 1](https://ems.press/content/serial-article-files/26565#page=5) in the next two sections have only one invariant quartic because the action is transitive on the unit sphere. For the group data see van Ritbergen, Schellekens and Vermaseren, [Table 1](https://arxiv.org/pdf/hep-ph/9802376#page=7), [Tables 3–4](https://arxiv.org/pdf/hep-ph/9802376#page=23) and [Tables 5–6](https://arxiv.org/pdf/hep-ph/9802376#page=33). We convert the tabulated quadratic-index ratios using the adjoint index $C_A$.

## 2. Three chains and two distinct meanings of a minimum size

**Real vectors.** For $SO(N)$ with $N\ge5$ use $d=N$, $T_R=1$, $C_R=(N-1)/2$, $C_A=N-2$ and $f$ vector Dirac spectators. One obtains

$$
      b=(22N-45-8f)/6,\qquad b_{\ast}=3(N-1)-\sqrt{3(N-1)(N+8)} .
$$

Positive $b_{\ast}$ first occurs at $N=6$. There the smallest positive $b$ with an integer count occurs at $f=10$ and is $7/6>15-\sqrt{210}$. At $N=7$ one can take $f=13$, giving $5/6<18-\sqrt{270}$, whereas $f=12$ is insufficient. If even multiplicity is required the first success is $N=8$. In fact $f=2N$ works uniformly for $N\ge8$, since $b=N-15/2$ and

$$
         (2N+9/2)^2-3(N-1)(N+8)=N^2-3N+177/4>0 .
$$

The single vector has connected stabilizer $SO(N-1)$. The even-count criterion is useful for pairing determinants, but is stronger than the pure one-loop requirement.

**Quaternionic vectors.** Write $Sp(N)$ for the compact group on $\mathbb H^N$. Its defining complex representation has index $1/2$, and the scalar has $d=4N$, $T_R=1$, $C_R=(2N+1)/4$ and $C_A=N+1$. For Dirac spectators in the defining complex representation,

$$
      b=(22N+21-4f)/6,\qquad b_{\ast}=3N+\tfrac32-\sqrt3(N+2).
$$

Here $f=4(N+2)$ works at every $N\ge2$ because $b=N-11/6>0$ and $b_{\ast}-b=(2-\sqrt3)N+10/3-2\sqrt3>0$. At $N=1$ the defining doublet instead has $b_{\ast}<0$, as it must for $Sp(1)=SU(2)$. The stabilizer is $Sp(N-1)$.

**Complex vectors.** The corresponding high group is $SU(N)$ and the stabilizer is $SU(N-1)$. The [even prescription (8)](scale-scalar.md#3-an-even-family-for-every-upward-step) works for every $N\ge3$. Thus the first admissible high group in this test differs from the minimum for the [unit-hopping angular estimate](sphere-rank.md). The latter depends on the number of real spin coordinates and graph returns. A physical minimum for the inheritance of a mass gap is not determined by either calculation.

## 3. Exceptional sphere actions and the Cayley plane

The following data give explicit choices of spectators. In each row the fermions transform in the complexification of the real scalar representation.

| Group and scalar | Connected stabilizer | $T_R$ | $C_R$ | $b_{\ast}$ | Example giving $0<b<b_{\ast}$ |
|---|---|---:|---:|---:|---|
| $G_2$, real seven | $SU(3)$ | $1$ | $2$ | $12-\sqrt{120}$ | 21 Majorana, $b=1/2$ |
| $\operatorname{Spin}(7)$, spinor eight | $G_2$ | $1$ | $21/8$ | $63/4-\sqrt{189}$ | 13 Dirac, $b=5/6$ |
| $\operatorname{Spin}(9)$, spinor sixteen | $\operatorname{Spin}(7)$ | $2$ | $9/2$ | $27-\sqrt{540}$ | 9 Dirac, $b=4/3$ |
| $F_4$, real 26 | $\operatorname{Spin}(9)$ on the chosen orbit | $3$ | $6$ | $36-\sqrt{918}$ | 8 Dirac, $b=1/2$ |

For the $G_2$ stabilizer see [Yokota, Theorems 1.9.1–1.9.2](https://arxiv.org/pdf/0902.0431#page=21). There is a narrow arithmetic obstruction to using ordinary Dirac spectators. At $I=10$ the coefficient $7/6$ exceeds $12-\sqrt{120}$. At $I=11$ it is already negative. Every $G_2$ representation has integral index in this convention. Indeed the two fundamental representations have indices $1,4$, indices add in direct sums, and $T(V\otimes W)=\dim(W)T(V)+\dim(V)T(W)$. Each dominant weight occurs once at the top of a tensor product of the fundamental representations with only lower weights besides it. Induction proves integrality. The half unit at $I=21/2$ is thus essential in the example. Positivity of an unpaired Majorana Pfaffian on a tuned lattice is an extra issue.

The real spinor representations of the next two groups need the indicated covers. For an ordinary Wilson Dirac determinant in a real representation the odd multiplicities have an additional sign check at zero chemical potential. Choose Hermitian Euclidean gamma matrices with $\gamma_1,\gamma_3$ imaginary and $\gamma_2,\gamma_4$ real, as obtained using off-diagonal blocks $-i\sigma_j,i\sigma_j$ and real off-diagonal identities for $\gamma_4$. The antiunitary $\gamma_1\gamma_3$ followed by complex conjugation squares to $-1$ and commutes with the Wilson operator for real links, real masses and real boundary signs. Complex eigenvalues pair by conjugation and each real generalized eigenspace has even complex dimension. The determinant is nonnegative. This reasoning does not fix a Pfaffian sign.

**Why the $F_4$ entry is different.** The real 26 is the space of traceless Hermitian three-by-three octonionic matrices. By [the diagonalization in Yokota, pp. 61–62](https://arxiv.org/pdf/0902.0431#page=61), the eigenvalues are real and their permutations are allowed. A degree-four invariant restricts to a symmetric polynomial in $x,y,z$ with $x+y+z=0$, hence is proportional to $(x^2+y^2+z^2)^2$. A cubic invariant is also available. A nonzero real coefficient of $x^3+y^3+z^3$ at fixed nonzero norm selects two equal eigenvalues. The multiplier equations make each eigenvalue a root of a single quadratic, and equality of all three would force zero norm. The resulting orbit is the traceless shift of a multiple of a primitive idempotent and has stabilizer $\operatorname{Spin}(9)$ by [Yokota, Theorem 2.9.1](https://arxiv.org/pdf/0902.0431#page=63). The relevant cubic does not enter (2) in the mass-independent ultraviolet calculation. The vacuum selection and its other scalar masses require separate tuning. The restricted trace also contains a spinor term as explained in [the exceptional embeddings](exceptional-steps.md#3-exceptional-entrances-and-their-alternatives).

## 4. A sharp index obstruction at rank sixteen

Take either subgroup of $E_8$,

$$
         H=\operatorname{Spin}(16)/\langle z_s\rangle
                      \quad\text{or}\quad H=SU(9)/\mu_3 .
$$

The first is the semispin image. The smallest quadratic index of any nontrivial $E_8$ irreducible representation with a vector fixed by $H$ is

$$
                        \boxed{\quad T_{\min}=6750.\quad}         \tag{3}
$$

**Lower bound.** In units of the adjoint index $30$, [van Ritbergen et al., Table 9](https://arxiv.org/pdf/hep-ph/9802376#page=38) list all eight fundamental weights, the doubled adjoint highest weight and the necessary sums. The adjoint 248 and the 3875 have ratios $1,25$. Every other fundamental weight has ratio at least $245$. Twice the adjoint highest weight has ratio $225$. The sum of the 248 and 3875 highest weights has ratio $8379$, and twice the 3875 highest weight has ratio $65610$.

These finite comparisons suffice for all weights. In the [Weyl dimension and Casimir formulas](https://www-thphys.physics.ox.ac.uk/people/AndreLukas/GroupsandRepresentations/groupsrepslecturenotes.pdf#page=132), a nonnegative addition in Dynkin coordinates increases or leaves unchanged each positive-root dimension factor and increases the quadratic Casimir. The latter follows since the inverse Cartan matrix of $E_8$ is positive entrywise, for example by the convergent geometric series for $2I$ minus the adjacency matrix. The index is the product of dimension and Casimir divided by 248. Every dominant weight other than zero and the two isolated smallest choices dominates one of the larger tested weights.

The [branchings in Slansky, Table 53](https://www2.physik.lmu.de/lehre/vorlesungen/wise_20_21/Neutrino-Physics_-Fundamentals-and-phenomenology/Materials/1-s2_0-0370157381900922-main.pdf#page=113) exclude both smallest choices. For type $D_8$ the two decompositions are $120+128$ and $135+1820+1920$, also [van Ritbergen et al., (86)–(87)](https://arxiv.org/pdf/hep-ph/9802376#page=22). For type $A_8$ they are $80+84+\overline{84}$ and $80+240+\overline{240}+1050+\overline{1050}+1215$. Neither contains a singlet. Thus any nontrivial qualifying representation has index at least $225\cdot30$.

**Attainment.** In $\operatorname{Sym}^2(248)=1+3875+27000$ take the orthogonal projector to $\mathfrak h$ minus its scalar part. It is invariant under $H$, real and nonzero. Its projection to 3875 vanishes by the preceding branchings. It therefore belongs to 27000. Its stabilizer Lie algebra is the normalizer of $\mathfrak h$ in $\mathfrak e_8$. The component of a normalizing vector perpendicular to $\mathfrak h$ centralizes $\mathfrak h$ by invariance of the metric. There is no such nonzero component by the 248 branchings. Thus the connected stabilizer is exactly $H$. This proves (3).

**Independent index check.** Let $d$ be the dimension of $\mathfrak h$ and write $Y=P_{\mathfrak h}-(d/248)I$ in the adjoint representation. Both embeddings have index one in long-root normalization since their roots form subsystems of the simply laced parent. The adjoint trace on $\mathfrak h$ therefore gives $C_{\mathfrak h}=14,9$ for the two choices. Sum the squared norm of the commutator with $Y$ over an orthonormal Lie basis $t_a$ of the parent. The only contributions are the two off-diagonal blocks of each skew operator. For a unit basis element of $\mathfrak h$, summing over all $t_a$ gives 30, of which $C_{\mathfrak h}$ comes from $\mathfrak h$ itself. Thus

$$
 \frac{\sum_a\Vert[\operatorname{ad}t_a,Y]\Vert_{\rm HS}^2}
      {\Vert Y\Vert_{\rm HS}^2}
   =\frac{2(30-C_{\mathfrak h})}{1-d/248}=62
                  \qquad(d=120,\ 80).
$$

This is exactly $6750\cdot248/27000$, whereas the Casimir of the 3875 is $750\cdot248/3875=48$. In the traceless symmetric square the Rayleigh quotient attains the larger eigenvalue, so the projector lies entirely in the 27000.

**Consequence.** In an ordinary Higgs construction leaving $H$ unbroken, each scalar expectation must be fixed by $H$. Contributions from several representations cannot cancel the sum of squared gauge variations in the vector mass matrix. A nonzero expectation in at least one nontrivial representation is needed. Even a single real scalar of the minimum index gives

$$
                     b\le 110-6750/6=-1015 .
$$

Allowing additional matter cannot restore positive one-loop $b$. In fact even the first nonadjoint irrep 3875 costs $750/6>110$. These statements apply separately to either factor in $E_8\times E_8$ for the corresponding product subgroup. A nontrivial tensor factor in the other group only multiplies an index by its dimension. The conclusion assumes elementary four-dimensional linear representations, ordinary positive kinetic terms and approach to the Gaussian fixed point. It gives no obstruction to a composite order parameter, a nonrenormalizable orbit constraint at a cutoff, or a different ultraviolet fixed point.

More generally, any connected proper semisimple subgroup of rank eight fails this elementary asymptotically free Higgs test in $E_8$. The only affordable nonsinglet is the adjoint. A vector it contains that is fixed by the subgroup must commute with a shared Cartan subalgebra and therefore belong to that Cartan. It then belongs to the center of the subgroup algebra, which is zero. This last argument does not assert the sharper index minimum for every such subgroup.

**Orthogonal control.** The connected split $SO(32)\to SO(16)\times SO(16)$ can instead be selected by a real symmetric traceless matrix with two opposite eigenvalues of equal multiplicity. For example the nonnegative invariant potential $\operatorname{tr}(S^2-v^2 I)^2$ at $v>0$ has exactly such minima in that space. The full stabilizer includes a disconnected component. The index of the symmetric traceless representation of $SO(N)$ is $N+2$, since the tensor square has index $2N$, its alternating part is the adjoint of index $N-2$, and the trace part is trivial. Thus $b=110-34/6>0$ at $N=32$. The representation descends even through central signs acting on the vector. The actual global subgroup and its center must be tracked in each such version. This example passes the gauge test only. Its several quartic beta functions have not been matched by the single-quartic argument.

## 5. A geometric escape on a Hopf quotient

A group-valued holonomy can do what an adjoint Lie-algebra expectation cannot. Use the round three-sphere of radius $R$ in $\mathbb C^2$. Quotient by simultaneous multiplication of the two coordinates by $\zeta=e^{2\pi i/k}$. This freely acting subgroup of the Hopf circle gives a lens space with fundamental group $\mathbb Z_k$. Consider the classical gauge sector on four-dimensional Minkowski space times this lens space. Choose a flat internal connection with the generator mapped to an element $g\in E_8$ of order $k$. Use the specific centralizers in [Yokota, Theorem 5.8.7](https://arxiv.org/pdf/0902.0431#page=188) at $k=2$ and [Theorem 5.11.7](https://arxiv.org/pdf/0902.0431#page=197) at $k=3$. They are respectively the two groups in (3). The conjugacy class matters. For the finite-holonomy mechanism see [Aspinwall and Morrison, Section 3](https://arxiv.org/pdf/hep-th/9805206#page=10) and the lens-space calculation of [Friedmann and Witten](https://arxiv.org/pdf/hep-th/0211269).

Lift the fields to the sphere. The four-dimensional vector coefficients are scalar harmonics with equivariance $f(\zeta z)=\operatorname{Ad}(g)f(z)$. The constants give precisely $\mathfrak h$. Every other eigenspace of $\operatorname{Ad}(g)$ has character $\zeta$ or $\zeta^{-1}$ for these two values of $k$. Those characters occur already on coordinate functions and their conjugates. The eigenvalue at harmonic degree $l$ is $l(l+2)/R^2$, by separating the Euclidean Laplacian on homogeneous harmonic polynomials in four real coordinates. Thus the lowest four-dimensional gauge-vector mode outside $\mathfrak h$ has

$$
                            m_{\rm KK}^2=3/R^2 .
$$

The internal one-form components have no harmonic mode. On the cover take the ordinary componentwise Hodge Laplacian. Integration by parts and commuting the two covariant derivatives gives
$\langle A,\Delta_1 A\rangle=\Vert\nabla A\Vert^2+2\Vert A\Vert^2/R^2$ by the round-sphere Ricci tensor. Restriction to equivariant sections preserves the bound. Compare [Lauret, Miatello and Rossetti, Theorem 2.1](https://arxiv.org/pdf/1604.02471#page=2) for the spherical quotient spectra. Therefore the classical zero modes contain only the desired four-dimensional gauge connection if no other fields are introduced.

This is a fixed holonomy choice in a higher-dimensional effective gauge theory. It bypasses the index cost (3) and leaves non-Abelian zero modes interacting at tree level, with $1/g_4^2=\operatorname{Vol}(S^3_R/\mathbb Z_k)/g_7^2$ in the inherited metric. It does not choose that holonomy dynamically or provide a renormalizable seven-dimensional continuum limit. The Kaluza–Klein mass is distinct from the vacuum spectral edge of the remaining gauge group. Connecting the finite-radius calculation to either calibrated four-dimensional Wilson endpoint would still require an interaction and decoupling estimate.

### Two breakings on one space

There is a single-radius check in the product theory. Use $S^3_R/\mathbb Z_6$ and send the generator to $(g_2,g_3)$ in $E_8\times E_8$, with the two holonomies just specified. The connected massless algebra is $D_8\oplus A_8$. The first factor has nontrivial Hopf weight $3$ modulo six and the second has weights $2,4$. A scalar harmonic with character $t$ first occurs at degree $\min(t,6-t)$ for $0\le t\le5$. Every monomial of degree $l$ in the coordinates and their conjugates has absolute Hopf weight at most $l$, and a holomorphic monomial or its conjugate attains the bound and is harmonic. Thus the first four-dimensional gauge vectors outside the unbroken algebra in each factor have

$$
   m_{D_8,\mathrm{off}}^2=15/R^2,\qquad
   m_{A_8,\mathrm{off}}^2=8/R^2 .
$$

The squared-mass ratio $15/8$ uses the round metric and the specified flat backgrounds. It is a classical comparison of two Kaluza–Klein towers. It does not predict a ratio of four-dimensional Yang–Mills gaps.
