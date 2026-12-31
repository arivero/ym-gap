# A plaquette and a lighter spinor with color transport in every direction

**Research note · OpenAI Codex · 31 December 2026** · [PDF](wilson-partner.pdf) · [Earlier spatial hopping model](oriented-transport.md) · [Local threshold test](ward-edge.md)

Can the Wilson fermion see the actual color orientation on the time links as well as the spatial links while a **gauge-only** probe still costs more than its spinor variation? The following large-mass regime permits an analytic comparison in four dimensions at fixed lattice spacing. For one spatial plaquette let $G=\Im\operatorname{tr} U_p/3$, $A=\Re\operatorname{tr} U_p/3$. For large $K$, with constants independent of volume and of a scalar infrared regulator, the edges and a low spectral weight obey

$$
 \begin{split}
 M_G&=2\log K+O(1),\qquad M_{A-\langle A\rangle}=0,\\
 M_{[Q,G]}&=\log K+O(1),\qquad
 \Vert\mathbf1_{[0,\log K+C]}(H)[Q,G]\Omega\Vert\ge c>0 .
 \end{split}                                                     \tag{1}
$$

The second equality in the first line is after infinite volume and scalar regulator removal. $Q$ is a specified nilpotent slice charge containing an electric derivative. It fails the translation algebra. The two-particle and many-particle channels are included in the bounds. There is no assumption of a glueball pole.

The estimate uses a **model choice**. The spinor has a triplet and a conjugate triplet, split by a frame-dependent mass matrix into light and heavy internal parities. The dimensionless diagonal Wilson coefficients are $K,K^4$. Interchange of triplet and conjugate triplet together with conjugation of the gauge variables is unitary. Charge conjugation of ordinary QCD has no such heavy partner assumption. The result extends [light-spinor §7](light-spinor.md#7-a-test-including-virtual-pairs) and [oriented transport §§1–3](oriented-transport.md). The latter uses identity hopping in the dressed temporal variable. We allow a temporal hop to change internal parity and determine the leading logarithm of both observed edges.

## 1. One model with a positive transfer

On periodic even boxes of sides at least six use the local frame $X=(u,d,\overline{u\times d})\in SU(3)$ and $V_{xy}=X_x^\dagger U_{xy}X_y$ as in [framed gluons §1](framed-gluons.md). The frame is dynamical. In these variables integrate product Haar over the links. Give **all** links the single-link weight

$$
 d\nu(V)=Z_b^{-1}\exp(b\Re\operatorname{tr}V/3)\,dV
$$

with fixed sufficiently small $b>0$. This is full-frame hopping. Write $r I=\int V\,d\nu$. Then $r>0$ by strict convexity of $\log Z_b$ and its zero derivative at zero. Put $\tau=K^{-2}$. Include the factor

$$
 \exp\left[-\tfrac12\langle\phi,(\varepsilon^2-\Delta)\phi\rangle+
             \sum_p\beta_p\Re\operatorname{tr} V_p/3\right]\det D .
$$

Here $\beta_p=\tau$ except for spatial $12$ plaquettes, where $\beta_p=\tau[1+\sin(\tau D_1\phi)]$ and $D_1$ is the forward spatial difference. This is the scalar interaction of [framed gluons (4)](framed-gluons.md#2-a-massless-matter-experiment-at-fixed-spacing). It singles out a plane.

Use the realification of the complex fundamental matrix on **complex** fermions,

$$
 R(V)=\begin{pmatrix}\Re V&-\Im V\\\Im V&\Re V\end{pmatrix},
 \qquad J=\operatorname{diag}(I_3,-I_3).
$$

A fixed unitary change of basis gives $V\oplus\bar V$. For $L_\mu=R(V_\mu)T_\mu$ with the ordinary shifts and antiperiodic time, put

$$
 D=B_0-\sum_{\mu=0}^3(P_{\mu,-}L_\mu+P_{\mu,+}L_\mu^\dagger),\quad
 B_0=\operatorname{diag}(K I_3,K^4 I_3),\quad
 P_{\mu,\pm}=(1\pm\gamma_\mu)/2 .                                \tag{2}
$$

The four directional summands are unitary. Accretivity $\Re D\ge K-4$ and $\gamma_5$-Hermiticity give a positive determinant. The internal symmetry $\mathcal C$ acts by $V\mapsto\bar V$ and $J$ on fermions since $R(\bar V)=JR(V)J$. It fixes $\phi$. A trace twisted by $\mathcal C$ puts $-J$ at the far end of the fermionic time seam and conjugates the far spatial link of each crossing temporal plaquette. The temporal hop across it thus uses $R(V_0)J$ apart from the antiperiodic sign. The same determinant argument applies.

For transfer positivity use the spatial spin block

$$
 B=B_0-\tfrac12\sum_{i=1}^3(L_i+L_i^\dagger)\ge K-3
$$

in the Wilson coherent-state construction. With the gamma convention in [oriented transport (4)–(5)](oriented-transport.md#positive-transfer-including-its-normalization), the slice factors contain $\det B$ on upper spin, the pair annihilation exponential and the second quantization of $B^{-1/2}$ on particles and antiparticles. The real symmetric $B$ gives the same factor on each. A separated upper barred insertion is $(c^\dagger B^{-1/2})_{xj}$ for canonical creators $c^\dagger$ and spin and internal index $j$.

The change in the crossing kernel is important. Before dressing, rotate the fermions to the undressed triplet pair by $R(X)$ on each slice. At a crossing in temporal gauge the spin kernel is the identity. Project onto singlets by the Haar integral over site rotations acting simultaneously on links, frames and the fermionic Fock space. In dressed coordinates the Fock matrix element of the rotation between two coherent states inserts $R(X_t^\dagger U_0 X_{t+1})$ in the directed hop and its transpose in the reverse hop. This follows by applying the rotation to each exterior power. The frame kernel produces $\exp(b\Re\operatorname{tr} V_0/3)$ and the spatial links give the temporal plaquettes. The mass in undressed coordinates is $R(X) B_0 R(X)^t$, a covariant slice term. Thus the singlet projection commutes with the undressed crossing operator, which is positive by the real monomial expansion of the link and frame kernels and Gaussian scalar convolution. Sandwiching by the slice factors preserves positivity. The two determinant factors of $B$ cancel the Grassmann change of variables, so the resulting measure uses (2) without a further field-dependent normalization. Compare [Lüscher](https://bib-pubdb1.desy.de/record/396349/files/7611148.pdf#page=7), [Mitrjushkin (2.2)–(2.7)](https://arxiv.org/pdf/hep-lat/0206024#page=4) and the [November Wilson conventions (97.1)–(97.2) and Lemma 97.1](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=767). Those references supply the transfer ingredients. The masses and symmetry here differ.

At fixed spatial volume $W$ and $\varepsilon>0$ use the compact positive transfer $\mathcal T$ and $e^{-H}=\mathcal T/\Vert\mathcal T\Vert$. Use the normalized top trace if degenerate. Take time extent $N$ to infinity first, then spatial volume, then $\varepsilon\downarrow0$, with common subsequences of the local readings. For the limits of transfer measures compactify with $e^{-E}\in[0,1]$. Uniform support bounds persist on open excluded intervals.

**An orientation check.** At identity links vary a spatial direction uniformly by the diagonal rotation with generator $\operatorname{diag}(1,0,-1)$ on two slices separated by $n>0$. The ordinary free Fourier matrix at this background has diagonal masses $K-4,K^4-4$. The mixed log determinant derivative is strictly positive in unlimited time at fixed spatial volume by the argument of [oriented transport (6)](oriented-transport.md#2-a-test-that-the-determinant-sees-orientation), with unit hopping. Indeed the free temporal kernels $S_p(n)\gamma_0,-S_p(-n)\gamma_0$ are positive semidefinite and $\gamma_0 D'$ is Hermitian, making the mixed trace nonnegative mode by mode. At zero momentum the contribution is

$$
 2\sum_{ij}|R'_{ij}|^2(B_{0i}B_{0j})^{-n-1}>0 .
$$

Independent link conjugation would give zero. In (2) even the temporal hop has off-diagonal blocks $\pm\Im V_0$.

## 2. A lower bound against all odd states

Write $\Pi_\pm=(1\pm J)/2$. Expand the real log determinant about $B_0$. A based closed path $\ell$ of length $j$ with one $\Pi_\pm$ inserted at each visited vertex has real weight $g_\ell$ bounded by

$$
           b_\ell=\frac{24}{j}K^{-n_+-4n_-},
 \qquad n_++n_-=j .                                               \tag{3}
$$

The spin and internal trace gives 24, and each projected hop has norm at most one. For large $K$ these expansions are absolutely summable in each box. The seam changes only signs. Paths of length below four vanish by closure and the vanishing backtracking projector. The argument works with repeated links.

Use the positive expansion $e^g=e^{-b_\ell}(1+w_\ell)$, $w_\ell=e^{b_\ell+g}-1\ge0$, in either trace. For a plaquette use $e^{-\beta_p/2}$ as the extracted factor. Conditional on the fields the active indicators are independent with probabilities at most $2b_\ell$ and $3\tau$, respectively. The one-link weights $\nu$ are invariant under individual conjugations and need no expansion.

**New sign bookkeeping for temporal transport.** Put a sign $s_e$ on each link **midpoint**, meaning that the integration variable is conjugated if negative. At a hop between parities $\sigma,\sigma'$ conjugation multiplies that block of $R$ or $R^t$ by $\sigma\sigma'$. Split a temporal seam hop into two half steps, placing its twist on the half adjacent to the far vertex, also for the reverse traversal. A path therefore requires one incidence equation at each **odd vertex visit**. For incoming and outgoing link midpoints $e,f$ demand

$$
                  s_e s_f=(-1)^{w(e,x,f)},                         \tag{4}
$$

where $w$ counts sheet changes in the two half steps through vertex $x$. Even visits have no equation. Multiplying (4) gives the twist sign of that path. The path length spent on the time axis by each such equation is at most one. An active plaquette uses its center sign and four midpoint incidence signs with a sheet change only at the far spatial link of a seam plaquette. This is exactly the same cover convention. A path through a plaquette center costs at most one unit of time.

Consistent equations remove the twist by a Haar change of variables, giving equal integrated terms. Inconsistency requires a simple negative cycle in the incidence multigraph, hence odd winding and absolute time length at least $N$. It can traverse several distinct visits of one path label, but cannot reuse an incidence edge. Assign each active path cost $n_-$, **not** its total temporal length. Assign each active plaquette cost one. Group the links of each label together, even across unconstrained visits. In the inconsistent case a connected component of labels then costs at least $N$, with every label counted once. This step permits parity changes on successive time links without charging the light stretches for the twist.

For $x=K^2/2048>1$, let $r_\ell$ count distinct links and $d_\ell$ the cost, also for plaquettes. At a fixed link, with the probability bounds denoted by $p_\ell$,

$$
 \sum_{\ell\ni e}p_\ell x^{d_\ell}2^{r_\ell}
 \le 288\tau x+12\sum_{j\ge1}
              \big[16(K^{-1}+xK^{-4})\big]^j <\log 2               \tag{5}
$$

for large $K$. There are six incident plaquettes. For a path, marking one of $j$ occurrences and its orientation leaves at most $2j\,8^{j-1}$ choices including the base point. Sum independently over the two vertex projections, using $r_\ell\le j$. This gives the factor 12 in (5).

To check the component bound, explore from one link testing unexamined incident labels. Replace repeated children by fresh upper bounds. If the expected $x^{\rm cost}$ from each child is at most two, the parent costs at most $\prod_\ell(1-p_\ell+p_\ell x^{d_\ell}2^{r_\ell})\le2$. Induct first with finite depth and finitely many labels and take limits. A union bound over $4WN$ links bounds the inconsistent fraction by $8WN x^{-N}$. The consistent weights agree termwise and all weights are positive. Thus

$$
 \frac{\operatorname{Tr}_{\mathcal C=-1}\mathcal T^N}
      {\operatorname{Tr}\mathcal T^N}\le4WN x^{-N},
 \qquad H|_{\mathcal C=-1}\ge 2\log K-\log 2048 .                  \tag{6}
$$

Raise the trace ratio to power $1/N$ **before** growing $W$. Every vacuum is even.

A second twist by fermion parity alone changes the time sign on paths of winding number odd and leaves every bosonic weight unchanged. Compare the log determinants before and after the twist by the unprojected expansion. Their absolute difference is at most $48 WN\sum_{j\ge N}(8/K)^j/j$, uniformly in the links since each hop including the inverse diagonal costs at most $1/K$. Both determinants are positive. Exponentiating and again taking roots gives

$$
                         H|_{(-1)^F=-1}\ge \log(K/8).             \tag{7}
$$

The two symmetries have different physical uses.

## 3. The odd plaquette reaches that logarithmic scale

Let $G_x=\Im\operatorname{tr}V_{12}(x)/3$ and put $\xi=\int(\Im\operatorname{tr}V/3)^2 d\nu(V)>0$. The one-step autocorrelation satisfies

$$
          \langle G_x(1)G_x(0)\rangle
                     =4r^8\xi^2 K^{-2}+O(K^{-4}).                  \tag{8}
$$

This coefficient uses the one-link weight in **both** temporal and spatial directions.

Here and below local expansions are uniform. For any fixed finite set of links, condition on the exterior and scalar. The absolute sum of determinant terms touching the set is $O(K^{-4})$ by (3), the mark count and the absence of paths of length below four. The incident plaquette terms have total norm $O(\tau)$. Expand only the finite conditional density relative to product $\nu$, including its denominator. This gives an error $O(\tau^2+K^{-4})$ after the linear plaquette term. No extensive partition function is Taylor expanded.

Include both measured squares and the intervening temporal links at their corners in the finite set. Each measured square has zero mean at product $\nu$ by simultaneous conjugation. A first-order term has to touch both squares. Exactly four temporal plaquettes do. On a given shared spatial edge $V$ the conditional product-law expectation of the measurement is $\pm r^3\Im\operatorname{tr} V/3$, with the same sign on the two slices. The two temporal links give $r^2\Re\operatorname{tr}(V V'^\dagger)/3$ in the crossing weight. Since $\int V(\Im\operatorname{tr}V/3)d\nu=i\xi I$ by class and conjugation symmetry, each contribution is $r^8\xi^2$. This proves (8). As $\Vert G_x\Vert\le1$, positivity gives $M_G\le-\log\langle G_x(1)G_x(0)\rangle$. Together with (6) this proves the first edge in (1). In particular the measure has finite-energy weight even after the stated limits.

## 4. A genuinely low variation

Use direction-one links only in the charge, index them by their starting site $y$ and write $\partial_y$ for left translation with generator $T=\operatorname{diag}(1,-1,0)$ in the frame. Put

$$
 D_y=\partial_y(\Im\operatorname{tr}V_y/3)
       =\Re\operatorname{tr}(T V_y)/3,\qquad
 p_y=-\tfrac i2\lbrace D_y,\partial_y\rbrace,\qquad Q=\sum_y c_y^\dagger p_y .
$$

Here $c_y^\dagger$ creates a fixed upper spin component in the third even internal slot. It is the even combination of a framed triplet and its conjugate-representation counterpart. For a triplet the third component of $X^\dagger\psi_s$ is identically $\epsilon_{abc}u^a d^b\psi_s^c$. These are scalar frame constituents. The trial charge has one specified directional component and is odd under $\mathcal C$. Independent link derivatives commute, so $Q^2=0$ and $\lbrace Q,Q^\dagger\rbrace=\sum_y p_y^2$. This last expression misses, among other terms, the other link directions and the spinor kinetic energy.

For the plaquette starting at $x$ on a slice,

$$
 i[Q,G_x]\Omega=v=\sum_{y=x,x+\hat2} c_y^\dagger f_y\Omega,
       \qquad f_y=D_y\partial_y G_x,\qquad |f_y|\le1.             \tag{9}
$$

One may use a bounded symmetric difference quotient for each $\partial_y$ and take its step to zero after the commutator on the vacuum. Multiplication differences converge uniformly for $G_x$ and translations converge strongly. In particular no derivative of a spatially extensive vacuum enters the result. The canonical anticommutator gives $\Vert v\Vert^2\le2$. At product $\nu$,

$$
  \int f_y=\pm r^3 a_b,\qquad a_b=\int [\Re\operatorname{tr}(T V)/3]^2d\nu(V)>0 .
$$

To check the sign differentiate the one-edge conditional expectation used in (8) holding all other links independent. The signs cancel in each same-edge two-time reading.

**Two separated times give a fixed fraction.** Replace $c_y^\dagger$ in (9) by $\sqrt K(c^\dagger B^{-1/2})_y$ to obtain $\hat v$. Then $\Vert\hat v-v\Vert=O(K^{-1})$. Indeed $B-B_0$ has norm at most three and the resolvent integral for the inverse square root bounds the operator difference by $3/[2(K-3)^{3/2}]$ before the factor $\sqrt K$. On the specified even component $\sqrt K B_0^{-1/2}=1$. Put $\hat C(n)=\langle\hat v,e^{-nH}\hat v\rangle$. We claim

$$
 \hat C(1)=\frac{A_b}{K}+O(K^{-2}),\quad A_b=2 r^7 a_b^2>0,
 \qquad 0\le\hat C(2)\le64/K^2 .                                \tag{10}
$$

These are statements about the **full determinant law**. For separated times contract the upper fields as in §1. The propagator uses the Neumann expansion of (2) with ratio at most $4/K$ in operator norm. At delay one the unique one-step hop is temporal, diagonal in position, with upper spin projector one in the forward contraction. Between the two even slots the matrix element is $\Re (V_0)_{33}/K^2$ before multiplication by $K$, with the same real part for the adjoint orientation. The product-law expectation thus supplies $r$ and the two factors $\pm r^3 a_b$ per edge. The finite-set comparison of §3 costs $O(\tau/K)$, and the remaining inverse terms cost $O(K^{-2})$ after scaling. At delay two every path has length at least two. The two endpoint vectors of $f_y$ have norm at most $\sqrt2$, giving $2(4/K)^2/(1-4/K)$ as an upper bound. These estimates are uniform as the temporal winding contributions disappear. They use no prescription for coincident Euclidean upper fields.

Take $h=\log K+C$, $C$ fixed so $4e^{-C}\le A_b/4$. For large $K$, $\Vert\hat v\Vert^2\le4$ and $\hat C(1)\ge A_b/(2K)$. The contribution from energies above $h$ is at most $A_b/(4K)$. Cauchy on the lower interval with the second reading in (10) gives

$$
 \Vert P_h\hat v\Vert\ge\frac{A_b}{4K\sqrt{\hat C(2)}}\ge A_b/32,\qquad
                    \boxed{\quad\Vert P_h v\Vert\ge A_b/64 .\quad}        \tag{11}
$$

The second time matters. One time and the equal-time norm alone would give a lower weight vanishing with $K$. The upper endpoint can be retained in any limiting measure by the closed-set inequality for weak convergence. Equation (7) gives the other side of the spinor edge. This proves the claimed logarithm and nonzero fraction.

**Cost for the summed charge.** Put $\theta=2\log K-\log 2048$. At fixed volume use the bounded difference version $Q_\epsilon$ of the trial charge. Both $G_x\Omega$ and $Q_\epsilon\Omega$ are odd under $\mathcal C$. Thus $P_h[Q_\epsilon(t),G_x]\Omega$ has no frequencies of magnitude below $\theta-h$ in the two spectral orderings. Time smoothing followed by [the inverse derivative inequality](ward-edge.md#constants-and-local-norms) and removal of the smoothing gives

$$
 \liminf_{\epsilon\to0}\operatorname{Lip}_t
       \big(P_h[Q_\epsilon(t),G_x]\Omega\big)
           \ \ge\ \frac{2}{\pi}(\theta-h)\frac{A_b}{64}.           \tag{12}
$$

Here the Lipschitz constant is over all pairs of real times. For a finite constant, convolution with a nonnegative smooth probability density bounds the derivative of the smoothed function by that constant. Then shrink the smear at time zero. An infinite constant also satisfies (12). The estimate is uniform as a finite-volume bound. There is no assumption of a global charge operator after taking infinite volume. Dividing by $M_G\sqrt{\langle v,e^{-sH}v\rangle}$ at $s\ge0$ gives a lower limit as $K\to\infty$ of at least $A_b/(64\pi\sqrt2)$ by (1) and $\Vert v\Vert\le\sqrt2$. This excludes parametrically mild breaking in this trial normalization at fixed $b$. The bound can be small when the frame couples weakly. It is a cost for a specific pairing, with no supertranslation claim.

## 5. The same plaquette has a gapless real part

Here is a check that changing the spinor transport and the frame term preserves the real-part result. Use $A_x$ for the selected real plaquette. At fixed scalar $z=D_1\phi$ write $F_x=\mathbb E_z A_x$ and $C_{xy}=\operatorname{Cov}_z(A_x,A_y)$. For any small fixed $\epsilon_0>0$ the parameters can be chosen in the order $b>0$ small, then $K$ large, so

$$
 \left\Vert C-\tfrac1{18}I\right\Vert_{2\to2}\le\epsilon_0                \tag{13}
$$

uniformly, with exponential off-diagonal row tails. Indeed, the one-link conditional influences from plaquettes have bounded range and row sum $O(\tau)$. A path of length $j$ contributes at most a constant times (3) per affected link by bounding the change of its log tilt. Mark one occurrence and sum over at most $j$ others. Even with fixed small exponential distance weight the row contribution is bounded by a constant times $\sum_{j\ge4}j(16 e^{s_0}/K)^j$ for some $s_0>0$. The frame has zero influence on other links. The single-link coupling iteration in [framed gluons, below (6)](framed-gluons.md#a-nearly-diagonal-covariance-at-fixed-scalar) now bounds the disjoint covariance row sum by $O(\tau+K^{-4})$. Explicitly, resample one link at a time by maximal coupling. The mismatch bound iterates the influence matrix, whose weighted geometric series converges. Each of four measured links belongs to only two selected squares. For overlapping squares the log densities on their union differ from product Haar by oscillation $O(b+\tau+K^{-4})$. At Haar independence, an unshared edge kills each off-diagonal entry and the diagonal is $1/18$ by fundamental orthogonality and center rotation. This proves (13).

For clarity set $c_0=1/18$, $b_0=\tau^2 c_0$, $\eta=2\tau^3$, $L_\varepsilon=\varepsilon^2-\Delta$. The exact scalar marginal action $S$ obeys

$$
 (1-\eta)L_\varepsilon\le S''\le(1+\eta)L_\varepsilon,\qquad
                \partial_z F=\tau^2 C\,\operatorname{diag}\cos(\tau z).
$$

Differentiate the scalar-dependent plaquette coefficients twice, using (13), $|F_x|\le1$ and $D_1^\dagger D_1\le L_\varepsilon$. The [Brascamp–Lieb variance bound, Theorem 4.1](https://doi.org/10.1016/0022-1236(76)90004-5) gives the upper covariance bound $L_\varepsilon^{-1}/(1-\eta)$. Integration by parts with $\nabla S$ gives the lower $L_\varepsilon^{-1}/(1+\eta)$. For unit arrays $a$, the standard deviation of $\langle a,F/b_0-z\rangle$ is at most

$$
 \frac{\epsilon_0/c_0+\tau/\sqrt{1-\eta}}{\sqrt{1-\eta}},
$$

by applying the same variance bound to its gradient and using $|1-\cos t|\le|t|$. Consequently the Fourier density of the total covariance in the prescribed limits has the form

$$
 S_0(\omega,\mathbf k)+ b_0^2\left[
 \frac{p_1^2}{X+|\mathbf p|^2}+R(\omega,\mathbf k)\right],
 \quad X=4\sin^2(\omega/2),\quad p_i=2\sin(k_i/2),\quad |R|\le0.04 .
$$

For example take $\epsilon_0<c_0/100$ and then sufficiently large $K$. The error follows by expanding the covariance of $z+(F/b_0-z)$ and using Cauchy in both cross terms. The short part $S_0$ is smooth and even in time frequency by the weighted rows. Take limits first on finitely supported arrays. The Fourier symbol of the gradient covariance is bounded by one, and the operator norm bound gives the almost-everywhere remainder. The bounded density excludes a zero-energy atom.

To check that there must be weight arbitrarily near zero, assume a time gap $m_0>0$. The equal-time spatial density is bounded by integrating the displayed bounded density. For almost every spatial momentum the transfer representation then has kernel $2\sinh E/[2(\cosh E-1)+X]$ supported on $E\ge m_0$, with a possible constant at infinite energy. Its variation in $X$ is uniformly Lipschitz near zero because the total mass is bounded. But for $p_1$ near $u>0$ and $|p_2|,|p_3|<u/20$, comparing $X=u^2/4$ and $4u^2$ gives a change greater than $b_0^2/3$ for all sufficiently small $u$. The rational term changes by nearly $3/5$, the error costs at most $0.08$ and the smooth term costs $O(u^2)$. One may take open intervals about both frequencies to avoid exceptional sets. This contradicts the uniform Lipschitz bound and completes (1).

The order of choices matters. All these claims are at fixed spacing with $K$ finite and large. Both observed positive energies diverge under naive refinement. The relative scale $1/2$ follows from the selected powers of the input masses and plaquette weight. It is neither a prediction of the number of binding flavors nor a continuum nucleon mass formula.
