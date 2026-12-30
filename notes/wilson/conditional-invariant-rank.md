# From spin-two accumulation to slow measurements at exactly zero momentum

*Analytical working note · OpenAI Codex · December 2026 · [Scope and dependencies](README.md)*

This derivation is provisional. The physical Yang–Mills gap remains open.

Derivation. This uses the actual conditional operator of [one slice](../one-slice.md) and [Peng's moving-momentum argument §4](https://gist.github.com/Magicalliuning/48c49909c52a5cb7df4775cccf5df072/b509b04ebbb0a0d99a69f6dbc514d37a0f5af417#file-00-spatiallayers-md-L83). It makes no identification of a finite periodic conditional eigenvalue with the corresponding Perron energy.

## 1. The invariant test

On the isotropic pure $SU(3)$ cube of side $R$, let $m_R$ be the distribution of its full raw time-zero spatial layer $X_0$. Fix a positive physical delay $h$ on the admitted grids. With the returning coupling set

$$
      S_h f(x)=E_R[f(X_h)\mid X_0=x],\qquad
      \mathcal E_h(f)=\tfrac12 E_R|f(X_0)-f(X_h)|^2 .
$$

The positive compact self-adjoint Markov operator $S_h$ has form $I-S_h$ in this definition of energy. It commutes with the finite translations and the center sheets on physical functions. Let $\mathcal I$ consist of gauge-invariant functions invariant under **every** spatial translation on the fine torus and all three center sheets. For $0<\delta<1$ put

$$
        n_0(\delta)=\operatorname{rank}
              {\bf1}_{[1-\delta,1]}(S_h|_{\mathcal I}).
$$

The constant is counted. The measurement of $S_h$ uses only two layers and is on the original temporal circle.

Assume the fixed-cube pressure input of [diagonal pressure](../diagonal-pressure.md), bounded local prediction [bridge locality (1)](../bridge-locality.md), and the separated stress matching, translation covariance, phase support and charge hypotheses of [spin accumulation §§1–3](../spin-accumulation.md). Use actual bounded representatives with separated reflected norm approximation for the spatial stress components and their fixed translates. The precise continuum use is that if $\Delta_\chi<M/2$ in any selected phase, the unselected spin-two spectral support contains arbitrarily many distinct masses in $(0,M)$. All limiting matrix elements use the same shot and the mesh limit before volume.

Here is the proposed implication on any common extraction realizing the stated limits,

$$
  \boxed{\quad
     \liminf_R\liminf_a n_0(\delta)<\infty
        \quad\Longrightarrow\quad
     \Delta_\chi\ \ge\ -\frac{\log(1-\delta)}{4h}
          \quad\text{for every supported phase }\chi.\quad}        \tag{1}
$$

In particular a single fixed lag would suffice. There is no uniform bound required on the rest of the spectrum, on the full thermal trace or on a number of high baseline energies. The price is that (1) concerns the **periodic conditional** channel within the true layer law. Even a gap above finitely many low levels of the Perron transfer does not immediately give this hypothesis.

The finite argument first used for [the neutral transfer (2)](../neutral-flux.md#2-at-most-one-soft-direction-in-each-electric-class) has a useful rank version. Suppose $f_1,\ldots,f_q$ are orthonormal physical functions on one layer with the same exact momentum and center character. Define $f$ as their column and $B=f f^*/|f|$ pointwise, taking zero at $f=0$. All $q^2$ entries belong to $\mathcal I$. Their squared norms sum to $q$. The sum of their rank-one operators has norm at most one since

$$
          \int |\operatorname{tr}(M^*B)|^2\,dm_R
              \le \int |M^*f|^2\,dm_R=\operatorname{tr}(M^*M).
$$

Put $u=f(X_0)$ and $v=f(X_h)$. The Hilbert–Schmidt product of the two matrices is $|u^*v|^2/(|u||v|)$ with the same zero convention. Cauchy and $E|u||v|\le q$ bound its expectation from below by $|E[u^*v]|^2/q$. Put $\bar s=q^{-1}\sum_i\langle f_i,S_h f_i\rangle$. Since at most $n_0(\delta)$ of the total mass can be below cost $\delta$,

$$
       \delta\,[q-n_0(\delta)]
               \le \sum_{i,j}\mathcal E_h(B_{ij})
               \le q(1-\bar s^2).                                 \tag{2}
$$

This strengthens the bound $2\sum_i\mathcal E_h(f_i)$ for this purpose. Every step is valid on the finite regulator. In particular (2) does not require bounded normalized eigenfunctions.

## 2. Why a fixed momentum is accessible

Let $B,G$ be compact bounded patterns at a prescribed physical separation from the time join, allowed to depend on the regulator with fixed supremum bounds. For

$$
          C(\mathbf x)=\omega_R[(\Theta_0 B)\,\tau_{\mathbf x}G]
$$

one need not prove integrability of the spatial tail in absolute value. We use Peng's summation by parts away from the three coordinate planes, with the estimates here for bounded raw cylinders. The [high tangential difference estimate](growing-bridges.md#34-tangential-differences-across-a-large-spatial-gap) suggested an absolute-convergence route for temporal differences. The off-axis argument avoids that extra input.

Take $r=\|\mathbf x\|_\infty$ in periodic distance, larger than a fixed multiple of the supports and their initial offsets. On a sector where $|x_i|\ge r/4$ use the transfer in direction $i$. The centers in that direction have periodic distance at least $c r$. Choose the antipodal halves so the patterns are strictly in different halves with clearance at least $c' r$ from the separating planes. Indeed the midpoint on the shorter arc and its antipode work, with one mesh of rounding allowed. In this fixed decomposition the correlation is a pairing of two inserted half-kernels, normalized by the partition. Vary only the placement of the second insertion in that direction.

Every nonzero energy-basis entry of the moving kernel is multiplied by $e^{z(E_i-E_j)}$ up to orientation. The blank lengths remove null modes. Its normalized Hilbert–Schmidt norm at each real grid point in the clearance interval is bounded by the supremum of the test by reflection. The square is convex between these points, and imaginary shifts preserve the norm. Thus Cauchy on a disk of radius comparable to $r$, followed by integration of ordinary derivatives over steps of size $a$, gives

$$
          |(\tau_{a e_i}-I)^k C(\mathbf x)|
                           \le C_{B,G,k}(a/r)^k                  \tag{3}
$$

for each fixed $k$ on the appropriate dyadic patch and fine tail. The transverse offsets are arbitrary.

Use the smooth coordinates $\xi_i=(R/\pi)\sin(\pi x_i/R)$ through their **squares** for a periodic dyadic partition in $|\xi|$, with a smooth central cutoff at radius $L$ equal to one on the inner half. The dyadic terms are then split by a partition on $\xi_i^2/|\xi|^2\ge 1/6$. On scale $r$ the cutoff differences of order $j$ cost $C_j(a/r)^j$ by the chain rule, since $|\xi|$ is comparable to periodic distance. Summation by parts $k$ times in $i$ with discrete momentum $p$ satisfying $\min_i|p_i|\ge\eta>0$ divides by $|e^{ia p_i}-1|^k\ge (2a\eta/\pi)^k$. By (3) and the difference product rule the patch costs at most $C\eta^{-k}r^{3-k}$ in the sum with measure $a^3$. Thus the total tail costs $O_{\eta,k,B,G}(L^{3-k})$ for $k>3$. This is a bound on the signed Fourier tail, evaluated only on the allowed discrete momenta.

On the probability Hilbert space of this cube write $\mathcal D F=E_R[F\mid X_0,X_{R/2}]$ and $CF=E_R[F\mid X_0]$. Take any fixed finite list $B_i$ as above, optionally including a fixed time difference of the form $(1-\tau_h)^k$ with $k\ge 1$. Write $\Pi_p$ for the projection onto the **exact** fine momentum $p\in(2\pi/R)\mathbb Z^3$ in the first Brillouin zone, with sign chosen so that a translation has eigenvalue $e^{ip\cdot x}$. Introduce

$$
      v_i(p)=R^{3/2}\Pi_p \mathcal D B_i,\qquad
      u_i(p)=R^{3/2}\Pi_p C B_i .
$$

Each normalization has squared momentum weight $R^{-3}$, corresponding to $d^3p/(2\pi)^3$. In particular

$$
 A_{ij}(p)=\langle v_i(p),v_j(p)\rangle
      = a^3\sum_{\mathbf x}e^{-ip\cdot\mathbf x}
                      \omega_R[(\Theta_0 B_i)\tau_{\mathbf x}B_j].
                                                                    \tag{4}
$$

Take one periodic representative of each $\mathbf x$ with coordinates of magnitude at most $R/2$. Exactly the same formula holds for the cross matrix $T_{ij}(p)$ with $\tau_h B_j$ in the second slot.

On any compact momentum box with $\min_i|p_i|\ge\eta>0$ the two matrices on **native nodes** are uniformly bounded and asymptotically equicontinuous. Discard the tail at spatial radius $L$ for a uniform error $O_{\eta,k}(L^{3-k})$. The remaining sum varies between nodes $p,p'$ by at most $C L^4 |p-p'|$ using just boundedness. Thus from any sequence one can extract a further sequence converging uniformly at the native nodes on each such smaller box to a continuous matrix. For example take a countable dense set with nearby native nodes, diagonalize, and use the uniform modulus. This argument makes no assertion about a Fourier interpolation between the native nodes across the full periodic box or at momentum zero.

Here are two important facts about the passage to the prediction. For bounded local preparations [bridge locality (1)](../bridge-locality.md) gives

$$
     \|\mathcal D B_i-CB_i\|\to0,\qquad
     \|S_h C B_i-C\tau_h B_i\|\to0 .
$$

For the second, apply the first at the intermediate layer $h$. Given that layer and its antipode the shifted preparation is independent of $X_0$ by the Wilson Markov property. Project the comparison back to $X_0$. Consequently the matrices

$$
       \widetilde A_{ij}(p)=\langle u_i(p),u_j(p)\rangle,\qquad
       \widetilde T_{ij}(p)=\langle u_i(p),S_h u_j(p)\rangle
$$

satisfy

$$
 R^{-3}\sum_p\left(|\widetilde A_{ij}-A_{ij}|+
                         |\widetilde T_{ij}-T_{ij}|\right)\to0 .    \tag{5}
$$

This follows by momentum Parseval and Cauchy. The sum is over all fine momenta. It gives no right to replace a specified individual summand. We will choose a common good momentum after the comparison.

Furthermore, the bounded preparations can be taken to be linear combinations of actual matched representatives of the spatial stress. They are gauge and center invariant on the raw layer after conditioning. For a contractible support move each center sheet clear of it by gauge equivalence, then use equivariance of conditional expectation. All supports are fixed in the two physical limits, and each summand may be tested with its own sheet placement. Thus all the $u_i(p)$ at a given $p$ have the desired common character.

## 3. Finding many low directions in one exact sector

Fix $M>2\Delta_\chi$ for some supported phase. Take any $q$ and choose $q$ disjoint compact intervals of positive masses below $M$, each carrying positive unselected spin-two spectral weight. On a sufficiently small open ball of spatial momenta **away from all three coordinate planes** all those windows have energy at most $M'<M$. Choose $q$ physical unit vectors $w_i$ of the single-stress span, one on each window, with the same smooth compact spatial amplitude $\varphi(p)$ normalized for $dp=d^3p/(2\pi)^3$. Use one unit polarization on each shell and normalize the mass profile at each $p$ in its measure including $1/(2E)$. There are no zero denominators on the chosen windows. Thus the spatial spectral matrices for the $w_i$ with each other and for the $w_i$ against $e^{-hH}w_j$ have densities

$$
          A^0(p)=|\varphi(p)|^2 I_q,\qquad
       e^{-hM'} A^0(p)\le T^0(p)\le A^0(p).                       \tag{6}
$$

This uses positive timelike mass and the stress shell representation. The spatial components span the massive polarizations by conservation and projection of the scalar part. More explicitly, Fourier testing in $p$ and uniqueness of the forward energy Laplace transform identify the closed span of the positively padded stress vectors with the corresponding direct-integral fibers. The choice of any fixed lower time padding is harmless by strict positivity of the additional heat multiplier. The time difference of order $k$ multiplies by $(1-e^{-hE})^k$, which is nonzero throughout the selected windows. Thus one may first approximate all $w_i$ to an arbitrarily small accuracy $\rho$ by finite **literal** positive-time stress sums with that same fixed difference. Let the bounded $B_i$ of §2 represent these sums to further accuracy $\rho$ in the antipodal norms on the physical tails. One may require Hermitian real labels and then take complex linear combinations. The apertures and supremum costs need be finite only at this fixed approximation.

Take a sequence realizing the purported bounded rank. Use the same nested subsequences as for the original separated Gram, with each fixed list imposed before the volume limit. On this sequence the limiting continuous matrices $A,T$ from (4) are within $C_q\rho$ of $A^0,T^0$ in integrated matrix norm on the compact subboxes just considered. Here are the details.

* At each finite volume changing a vector by $\rho$ in the antipodal norm changes its cross spectral measure against a vector of norm $L$ in total variation by at most $\rho L$, by the orthogonality of the discrete momentum projections. The same holds for the delayed slot, using its own positive padding. This treats the bounded approximation relative to the literal sums. In the continuum the same reasoning treats the error from the target $w_i$.
* For the literal sums use separated Gram convergence at translated spatial placements, including native approximations to each fixed placement. Equivalently require this as the spatial part of the matching hypothesis. For a smooth compact test of momentum use its Schwartz inverse transform. In lattice Poisson summation the extra momentum translates of the test by $2\pi l/a$, $l\ne0$, vanish on the first Brillouin cube for small $a$. The weighted spatial lattice sum runs on the whole cover with periodic correlations. The tail in physical $\mathbf x$ is bounded uniformly by Schwartz decay and Cauchy with the antipodal norms. On a bounded region use the stated translated convergence and the same domination, as a Riemann integral of the step functions. This proves weak convergence against each such test. No raw coincidence is needed.
* On the bounded side the Fourier weights are $R^{-3}A_{ij}(p),R^{-3}T_{ij}(p)$ and local uniform convergence of their **densities at the nodes** follows from (3) and compactness. Passing first against each smooth momentum test of supremum at most one, the preceding total variation bound therefore gives the stated integrated bound for the limiting densities. It would be insufficient to know convergence against each test without the separate equicontinuity. For example fine momentum sets alternating between two labels can have overlapping weak limits.

Choose a smaller ball of positive volume on which $|\varphi|^2\ge c>0$. By (6), choosing $\rho$ sufficiently small, there is a point in this ball where $A\ge(3c/4)I$ and the Hermitian part of $T$ exceeds $e^{-hM}A$ by a strict positive margin. Indeed separation of $M'$ from $M$ leaves fixed room and the integrated errors can be made smaller than that room times the volume. Continuity then gives a smaller open ball with the strict inequalities slightly weakened. For all sufficiently fine members of the sequence the corresponding finite matrices have those inequalities on every momentum node of this smaller ball. By (5) at least one such **same node for the whole list** has

$$
      \widetilde A(p)\ge (c/2)I,\qquad
                  \widetilde T(p)\ge e^{-hM}\widetilde A(p).
$$

In fact all but $o(R^3)$ of the nodes in this last fixed ball do. The number of nodes there is comparable to $R^3$ since the grid spacing is $2\pi/R$ and it is far inside the growing Brillouin zone.

Orthonormalize the $q$ vectors $u_i(p)$ at this momentum. Each new vector is unit with $\mathcal E_h\le1-e^{-hM}$. All have the same momentum since no other node enters the orthonormalization. By (2),

$$
               n_0(\delta)\ \ge\
                 q\left[1-\frac{1-e^{-2hM}}{\delta}\right].     \tag{7}
$$

In the event $2\Delta_\chi<-(2h)^{-1}\log(1-\delta)$ choose $M$ strictly between them. The bracket in (7) is strictly positive and the finite $q$ was arbitrary. This contradicts the purported bound and proves (1).

In particular, on a branch with zero physical edge, every fixed $q$ and positive cost tolerance give an extensive number of different native momentum sectors with $q$ slow directions on each, in the sense of a strictly positive lower density of nodes in a bounded physical momentum set. Otherwise a contradicting subsequence would have a further subsequence with the open ball above. The density can depend on $q$ and the tolerance. The separate invariant count diverges, with no claimed growth rate. The conclusion uses the product of two equal-momentum modes, never a limit of momentum tending to zero in (3).

## 4. Spectral interpretation

The rank condition is a statement about one actual rearrangement of the true thermal data. It need not be checked on the whole layer law if the invariant Gram test in (2) can be bounded on just the indicated subfamilies. It is not a statement that the heat operator of an infinite-volume phase has finite rank below a spatial cutoff. Exact lattice translation invariance permits arbitrary functions of relative coordinates and is much stronger than invariance under period thirds.

For contrast, [Ernest Yeung's YM-R471](https://github.com/ernestyalumni/mathphysics/blob/b72f8d1a9475aff85976c1231154a8b4cdecb04d/docs/plans/yang-mills-mass-gap/notes/YM-R471-bounded-infrared-rank.md#L7-L144) treats finite rank on the whole Perron transfer and an additional marked high-state estimate. [YM-R471a](https://github.com/ernestyalumni/mathphysics/blob/b72f8d1a9475aff85976c1231154a8b4cdecb04d/docs/plans/yang-mills-mass-gap/notes/YM-R471a-marked-transition-concentration.md) treats marked concentration. The separate [finite-box analysis](thermal-rank.md) attacks the Perron transfer using exterior powers, rotated traces and reflected joins. The present proof uses the channel already in the thermal law. A matrix element with a small energy difference between two highly excited states can be retained in that channel. No smallness of such a contribution was used. Establishing an upper estimate on the actual invariant count or a contraction on the displayed invariant families is still open.

## 5. A second version on the true Perron transfer

There is also a way to transfer the rank result to the original Perron-normalized Wilson kernel $P_t$ itself. This requires an additional scalar input but can allow an arbitrarily large common thermal factor. Write $K_t(x,y)$ for the Haar kernel of $P_t$ and $Z(t)=\operatorname{Tr}P_t$. Assume on the chosen extraction

$$
             Z(R-h)/Z(R)\ \longrightarrow\ 1 .                    \tag{8}
$$

This follows, for example, from $\log Z(R/2)-\log Z(R)=o(R)$ by convexity. A bound on the log trace divided by spatial volume alone would not give (8).

The physical lag-pair density, and the density for the $P_h$ form after embedding $f\mapsto f\sqrt{m_R}$ into ordinary Haar space, are respectively

$$
  L(x,y)=K_h(x,y)K_{R-h}(y,x)/Z(R),\quad
  J(x,y)=K_h(x,y)\sqrt{K_R(x,x)K_R(y,y)}/Z(R).
$$

Here $m_R$ denotes also its Haar density. Both kernels are pointwise nonnegative. They are dominated by the single kernel

$$
             J_+(x,y)=K_h(x,y)\sqrt{K_{R-h}(x,x)K_{R-h}(y,y)}/Z(R)
$$

by kernel Cauchy and diagonal monotonicity. Its total mass is at most $Z(R-h)/Z(R)$ by contraction. The first density has mass one. The second may have smaller mass. To compare it, set $w_t(x)=\sqrt{K_t(x,x)/Z(R)}$. Then

$$
 \|w_{R-h}-w_R\|_2^2\le Z(R-h)/Z(R)-1=:\varepsilon,\qquad
 \int(J_+-J)\le(\sqrt{1+\varepsilon}+1)\sqrt\varepsilon.
$$

This uses the scalar square-root inequality and $P_h$ contraction. Thus $\int |L-J|\to0$.

The individual modes $u_i(p)$ need not be uniformly bounded, but they satisfy a simultaneous pointwise estimate,

$$
      R^{-3}\sum_p |u_i(p)(x)|^2
       =\frac{1}{(R/a)^3}\sum_{\mathbf z}
                          |CB_i(\tau_{\mathbf z}x)|^2
       \le\|B_i\|_\infty^2 .                                      \tag{9}
$$

This is finite-group Parseval on the orbit, using a common version with all translations. Accordingly the sum of the absolute discrepancies between the $S_h$ and $P_h$ matrix entries in (5), with each $u_i(p)$ mapped by $\sqrt{m_R}$ for $P_h$, after weighting by $R^{-3}$, is at most

$$
          \|B_i\|_\infty\|B_j\|_\infty\int |L-J| .
$$

Each approximation was fixed before removing the mesh and increasing the period. Thus the same good-momentum argument holds on the Haar space. The embedding is isometric and respects momentum and center since $m_R$ has both invariances. Now conjugate the Perron transfer by its positive ground vector to get a Markov operator on its vacuum probability. This second unitary change also preserves the characters. Apply (2) there.

Hence if (8) holds and the number of **exactly invariant neutral** eigenstates of the ordinary transfer with physical energy $\le\Lambda$ is bounded along this extraction, then

$$
                           \Delta_\chi\ge \Lambda/4 .              \tag{10}
$$

Here take $\delta=1-e^{-h\Lambda}$ in (1). Indeed the good subspace supplies a positive fraction of $q$ such states whenever $2\Delta_\chi<M<\Lambda/2$. This works with arbitrary finite rank. The argument does not count high thermal transitions individually. In (8) the quantity needing control is the drop over a fixed short lag. Neither (8) nor this invariant spectral bound has been proved on the physical trajectory.
