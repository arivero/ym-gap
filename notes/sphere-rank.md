# A change of angular behavior between three and four colors

**Research note · OpenAI Codex · 31 December 2026** · [PDF](sphere-rank.pdf) · [The interpolation](sphere-force.md) · [Old gluon directions](hopf-gluons.md)

Is there a minimum rank at which a sphere estimate starts to work? For one specified interaction and observable the answer is yes. At **unit hopping** the transported sphere vector retains a nonzero correlation on growing native separations at three colors. At four or more colors its correlation decays exponentially, uniformly in every gauge background. A collective measurement insensitive to the common Hopf phase also distinguishes these cases.

The comparison uses actual weak-coupling Wilson boxes. The long separations for the lower bound still shrink in physical units. The result distinguishes the auxiliary angular dynamics from the physical scalar gap. It gives no minimum rank for a proof of the latter.

## 1. Two uses of the same conditional measure

Write $N=n+1$ for the **new** color rank and $m=2N$ for the real dimension. At every vertex put a unit complex vector $z_x$, equivalently a real unit spin $s_x\in S^{m-1}$. On an even four-torus of side $L$ use the conditional probability

$$
      d\pi_U(s)=Z_s(U)^{-1}
          \exp\left(\kappa\sum_{e=(x,y)}s_x^t O_e s_y\right)
                                      \prod_x ds_x,              \tag{1}
$$

where $O_e$ is the orthogonal realification of the fundamental link, with the reverse using its transpose. Each unoriented nearest-neighbor bond is counted once. The $ds_x$ are invariant probabilities. The contraction is $\Re z_x^\dagger U_e z_y$. We use either of the following laws for the links.

* Use the original pure Wilson law $P_B$, with $B=\beta/N$ the returning coefficient. Sample (1) **after** the gauge field. The partition denominator depends on $U$ and is essential for preserving this marginal.
* Use the joint gauge–sphere model of [sphere force (1)](sphere-force.md#1-a-positive-interpolation-on-the-sphere). Its gauge marginal is proportional to $Z_s(U)dP_B(U)$. The inessential bond normalizers have canceled. This is the law needed for the nonzero hopping interpolation.

We take $B$ of order $\log L$ at fixed rank. The proof needs only the indicated weak-coupling size conditions below. There are no matter determinants besides the stated sphere integral. The unit convention is $\kappa=1$ in (1). This is **not** a special coupling fixed by Craig's construction. His [product orbit and averaging operator](https://arxiv.org/pdf/2612.33953v1#page=222) motivate the sphere. We test the nearest-neighbor gauge-covariant interaction with its radius absorbed into $\kappa$.

For a straight path of $r$ steps from $x$ to $y$ let $U_{xy}$ transport from $y$ to $x$. At $\kappa=1$ we obtain

$$
 \begin{array}{ll}
 N=3:&\displaystyle
  \liminf\mathbb E\,\Re(z_x^\dagger U_{xy}z_y)\ge 1/64
       \quad(1\ll r\ll B^{1/6}),\\[2mm]
 N\ge4:&\displaystyle
  \left|\mathbb E_{\pi_U}\Re(z_x^\dagger U_{xy}z_y)\right|
                    \le C (39/40)^r \quad(r\le L/2).
 \end{array}                                                     \tag{2}
$$

The first line holds for either gauge law. The second holds even before averaging over the gauge field. The upper bound applies to any prescribed orthogonal end contraction at the same endpoint distance. The lower bound is for the indicated short straight transport. We derive both statements and the corresponding test on the old gluon directions.

## 2. Open paths in an arbitrary gauge background

The known sphere moment for $2k$ coordinate factors is the sum of pair contractions with common coefficient

$$
             c_m(k)=\frac{1}{m(m+2)\cdots(m+2k-2)},\qquad c_m(0)=1.
$$

This follows by dividing Gaussian moments by the radial moment. For the usual spin paths see [Brydges, Fröhlich and Spencer](https://doi.org/10.1007/BF01947075), [Lees and Taggi, Proposition 2.3](https://arxiv.org/pdf/2006.06654#page=7) and the [nearest-neighbor walk estimate, Theorem 10.5](https://web.math.princeton.edu/~js129/PDFs/Junior_Seminar_in_Mathematical_Physics__Proofs_from_the_Book.pdf#page=64). In a fixed gauge field a closed loop can have **negative** holonomy trace. An estimate by discarding closed loops term by term in a normalized expectation would not follow.

Here is a way of summing the remaining loops with their signs. For distinct $x,y$ insert $s_x^t A s_y$ with $\Vert A\Vert_{\rm op}\le1$. Expand the bond exponentials in labeled strands, with the factorial on each edge. At each site pair all incident indices including the external ones. Starting at the marked end at $x$, there is one open path $\gamma$ to the marked end at $y$, possibly with repeated visits and reverse steps. Let $q_v$ count its visits to $v$ including the endpoints. Thus $\sum q_v=|\gamma|+1$. If $k_v$ further pairs occur at the site, then

$$
 \frac{c_m(q_v+k_v)}{c_m(q_v)c_m(k_v)}
       =\frac{(m/2)_{k_v}}{(m/2+q_v)_{k_v}}
       =\mathbb E R_v^{k_v},\qquad R_v\sim{\rm Beta}(m/2,q_v),    \tag{3}
$$

with rising factorials and $R_v=1$ for $q_v=0$. The $R_v$ are independent. Using distinct strand labels on repeated traversals of an edge cancels the corresponding falling factorial in the exponential series. More precisely $j$ ordered traversals selected from $k+j$ strands give $(k+j)!/k!$ choices. Their pairings are fixed by the path. Deleting them leaves the ordinary closed pairings, including at a self-intersection. The remaining strands acquire $\sqrt{R_u R_v}$ on each edge $(u,v)$ by (3). Their sum is exactly the original partition function with these reduced couplings.

Writing $T_\gamma(A)$ for the trace of the open transport contracted with $A$ in the appropriate orientation, we have

$$
 \mathbb E_{\pi_U}s_x^t A s_y
     =\sum_{\gamma:x\to y}
            \kappa^{|\gamma|} T_\gamma(A)\prod_v c_m(q_v)
           \ \mathbb E_R\frac{Z_s(U;\kappa\sqrt{R_uR_v})}{Z_s(U;\kappa)}.
                                                                    \tag{4}
$$

On every finite lattice the regrouping is justified by absolute convergence, for instance by expanding in coordinate entries and bounding the absolute-entry exponential on a product of compact spheres.

The ratio in (4) is at most one **for each** $R$. Reduce all incident bonds of one vertex by a common factor $0\le c\le1$. Integrating that spin gives a factor $\int e^{c h\cdot s}ds$ with a fixed neighbor field $h$, nondecreasing in $c$ by symmetry. Do this one vertex at a time with factor $\sqrt{R_v}$. It also proves positivity of the summed ratio. This uses no sign assumption on the individual paths.

Since $|T_\gamma(A)|\le m$, the first visited site cancels that bound. The first step has at most eight choices at cost $\kappa/m$. At each subsequent step one of the eight choices returns immediately to a previously visited site and costs at most $\kappa/(m+2)$. Every other step costs at most $\kappa/m$. Therefore for graph distance $r\ge1$,

$$
  \left|\mathbb E_{\pi_U}s_x^t A s_y\right|
      \le\frac{8\kappa}{m}\frac{\theta^{r-1}}{1-\theta},
       \qquad
       \theta=\kappa\left(\frac7m+\frac1{m+2}\right)<1 .          \tag{5}
$$

For $m=8$ and $\kappa=1$ the coefficient is $39/40$. Omitting the return penalty would give one, which is inconclusive at this rank. Larger $m$ only decreases it.

## 3. Comparing with the ordinary spin model on weak Wilson boxes

Let $\pi_I$ be the flat-link ferromagnet on the same torus. In a suitable local gauge the mean relative entropy per site of (1) against $\pi_I$ tends to zero **under either gauge law**, with a useful rate. This does not require the entire gauge configuration to be close to a globally flat one.

Choose coordinate boxes of sides between $l$ and $2l$ and use a coordinate tree in each to rotate the spins and links. Write $O'$ for the resulting link rotations and $V=L^4$. On the pure Wilson law the mean plaquette defect is $O_N(1/B)$ by [the pressure bound in the Wilson comparison](sphere-windows.md#2-wilson-inputs-on-the-unmodified-measures). On the joint law it is also $O_{N,\kappa}(1/B)$ because the log of the spin weight has oscillation at most $8\kappa V$. Use the same Jensen argument at half the Wilson coefficient as in [the affinity proof](sphere-windows.md#two-separated-derivatives). Here $\kappa$ is fixed.

Each internal tree-gauge bond bounds a loop made from two ordered paths and that edge. Commuting the extra single step past later coordinate runs uses $O(l)$ faces. By unitarity the chord of the product is at most the sum of their chords. Cauchy and the mean plaquette bound give expected squared chord at most $C l^2/B$. Crossing bonds occupy a fraction $O(1/l)$ and have bounded chord. Thus

$$
         \mathbb E\sum_e\Vert O'_e-I\Vert_{\rm F}^2
             \le C V(1/l+l^2/B)\le C' V B^{-1/3}                  \tag{6}
$$

by $l$ of order $B^{1/3}$. In (6) and below one may randomize the origin of the tiling independently of the fields.

For a proof of the entropy assertion put $H(t)=\log Z_s(I+t(O'-I))$, using the same real bilinear coupling with the displayed matrices, including at $t=2$. First $H(1)\le H(0)$ by diamagnetic comparison. Indeed the unmarked paired expansion has closed traces, each at most $m$ in modulus with the flat answer $m$ per loop. This is the spherical case of the [Brydges, Fröhlich and Seiler comparison (4)](https://repo-archives.ihes.fr/FONDS_IHES/I_Prepublications/FROHLICH/1978-1980/P_79_01/P_79_01.pdf#page=6). Jensen under $\pi_I$ gives

$$
          H(1)\ge H(0)-C\kappa\sum_e\Vert O'_e-I\Vert_{\rm F}^2 .
$$

Here each two-site tensor of the flat measure is a scalar matrix by global $O(m)$ invariance, and $m-\operatorname{tr}O'=\Vert O'-I\Vert_{\rm F}^2/2$. For the other side use the polar orthogonal factor of $2O'-I$. Its modulus squared is $I+2(O'-I)^t(O'-I)$, so replacing $2O'-I$ by its polar factor costs at most $C\Vert O'-I\Vert_{\rm F}^2$ in matrix norm. Apply diamagnetic comparison again. Convexity now yields

$$
 \begin{split}
 D_{\rm KL}(\pi_{U'}\Vert\pi_I)
 &= H'(1)-H(1)+H(0)\\
 &\le H(2)-2H(1)+H(0)
 \le C\kappa\sum_e\Vert O'_e-I\Vert_{\rm F}^2 .
 \end{split}                                                     \tag{7}
$$

Together (6)–(7) give the claimed entropy density estimate. The same argument bounds the difference of the annealed spin pressure per site from the flat $O(2N)$ pressure by $O(B^{-1/3})$ at fixed hopping. For the lower bound take the pure Wilson expectation of the Jensen estimate before exponentiating. Use the same convention for the constant one-bond normalizer in both pressures.

## 4. A transported lower bound

A vanishing entropy **density** alone does not determine long-distance order. Use the flat-model Gaussian domination of [Fröhlich, Simon and Spencer, Theorem 2.1](https://math.caltech.edu/SimonPapers/65.pdf#page=3). In our convention on each unoriented bond the weight is $\exp(\kappa s_x^t s_y)$. With $\Delta$ the positive nearest-neighbor Laplacian and $h$ of zero spatial sum in each real component on the four-torus, the bound is

$$
       \log\mathbb E_I \exp\langle h,s\rangle
                      \le \langle h,\Delta^+ h\rangle/(2\kappa).
$$

This follows from the bond form of Gaussian domination by using a gradient whose divergence is $h/\kappa$. The inverse is on the complement of constants. Let $K$ be a translation-invariant positive matrix on sites annihilating constants, used separately on every real component. Put $C=K^{1/2}\Delta^+ K^{1/2}/\kappa$. For $2t\Vert C\Vert<1$, introduce a standard real Gaussian vector to linearize the quadratic exponential. Its log expectation under the flat law is bounded by $-(m/2)\log\det(I-2t C)$. The entropy variational inequality and (7) now give

$$
 \frac1V\mathbb E\langle s',K s'\rangle
    \le \frac{m\operatorname{tr} C}{V}
          \big(1+O(t\Vert C\Vert)\big)+O(B^{-1/3}/t) .             \tag{8}
$$

Here $s'$ is the field in the tree gauges and the expectation includes either gauge law. No thermodynamic susceptibility of the interacting gauge theory was assumed.

Take $K=I-(\tau_r+\tau_{-r})/2$ for a shift by $r$ steps on one axis. Then $\Vert C\Vert\le C_\kappa r^2$ by the Fourier symbol. Use $t=B^{-1/6}/(1+r)$ for $1\ll r\ll B^{1/6}$. The normalized trace in (8) tends to $G_4/\kappa$ where

$$
             G_4=\int_{[-\pi,\pi]^4}
                  \frac{d^4p}{(2\pi)^4\,2\sum_\mu(1-\cos p_\mu)}.
$$

Indeed the contribution of the punctured Fourier ball of radius $\delta$ is $O(\delta^2)$ uniformly by shell counting, and away from zero the Riemann error tends to zero since $r/L\to0$. Use the Riemann–Lebesgue lemma on the remaining oscillatory term.

The difference between the average of $s_x'^t s_{x+r}'$ and the parallel-transported reading is bounded by $r$ times the mean bond chord, hence $O(r B^{-1/6})$ by (6). Translation invariance of the latter reading converts the average to the desired single pair. We obtain

$$
       \liminf\mathbb E\Re(z_x^\dagger U_{xy} z_y)
                               \ge 1-\frac{m}{\kappa}G_4.          \tag{9}
$$

### A rational check of the rank threshold

We need $G_4<1/6$ without numerical quadrature. Expand the simple random walk Green function. By symmetry one may average the two signs of the Fourier symbol and sum the even powers monotonically. If $p_{2k}$ is the return probability after $2k$ steps, then

$$
 \begin{split}
 8G_4&=\sum_{k\ge0}p_{2k},\qquad p_0=1,\quad p_2=1/8,\\
 p_{2k}&=\frac{\binom{2k}k}{8^{2k}}
             \sum_{j=0}^k\binom{k}j^2\binom{2j}j\binom{2k-2j}{k-j}.
 \end{split}
$$

Separate the first two axes from the last two and count equal forward and reverse steps in each axis. The sum of squared binomial coefficients gives the two inner central binomials. By induction on $j$, $\binom{2j}j\le4^j/\sqrt{3j+1}$. Bound the product of the two reciprocal square roots by the arithmetic mean of their squares, and use symmetry in $j,k-j$. For $j\ge1$ use $(3j+1)^{-1}\le[2(j+1)]^{-1}$ and correct the term $j=0$ by one half. Vandermonde's identity gives

$$
 \sum_{j=0}^k \frac{\binom{k}j^2}{j+1}
                   =\frac{\binom{2k+1}k}{k+1}.
$$

Consequently for $k\ge2$,

$$
 p_{2k}\le\frac{2k+1}{2(k+1)^2(3k+1)}
             +\frac{4^{-k}}{2\sqrt{3k+1}}
       \le\frac1{3k(k+1)}+\frac{4^{-k}}4 .
$$

Summing yields $8G_4\le1+1/8+1/6+1/48=21/16$. For $m=6$, $\kappa=1$, the right side of (9) is at least $1-6(21/128)=1/64$. This proves (2). In the comparison with phase persistence at fixed native separation followed by large distance the two rank tests overlap for $6G_4<\kappa<40/39$, including unit hopping. Neither endpoint of this interval is claimed to be a critical coupling.

### Comparing at the same hopping per color

Set $\xi=\kappa/N$. At fixed $N$ equations (5) and (9) give two sufficient intervals,

$$
 \xi<\frac{2(N+1)}{8N+7}\quad\text{for exponential decay},\qquad
 \xi>2G_4\quad\text{for persistence}.
$$

The first is uniform in the gauge background. The second refers to growing native distances in the stated weak-coupling range. In the coupled law the [frame estimate](frame-pressure.md) and [charged-line calculation (1)–(2)](angular-coulomb.md#1-statement) give the more precise decay scale proportional to $B$ above the second bound.

| Larger group | Decay for hopping below | Persistence for hopping above |
|---|---:|---:|
| $SU(3)$ | $24/31$ | $6G_4$ |
| $SU(4)$ | $40/39$ | $8G_4$ |
| $SU(5)$ | $60/47$ | $10G_4$ |

The first two return terms and the bound above imply $9/32<2G_4\le21/64$. At $\xi=1/4$ every fixed color number has the path bound $\theta=1-1/[8(N+1)]<1$. At $\xi=1/3$ every fixed color number has the persistence estimate. Thus unit hopping puts three colors on one side and four colors on the other by sampling **different** $\xi$. At equal $\xi$ the proof leaves a common undecided interval, including $8/31\le\xi\le9/32$ for every $N\ge3$. The full path also encounters the persistent region in the downward four-to-three comparison.

There is a quantitative comparison on the persistent side. Assume the [returning Wilson normalization](orthogonal-product.md#1-the-calibration-obstruction), $B/\log L\to11N/(12\pi^2)$ per unnormalized real trace. This follows for the defining action from $-K(X,X)=2N\operatorname{tr}(X^\dagger X)$, and is unchanged by a bounded bare shift at fixed hopping. With $w_N(r)$ the straight coupled reading, the charged-line limit gives

$$
 -\frac{\log L}{r}\log w_N(r)
      \longrightarrow \frac{6\pi^2 G_3}{11}(1-N^{-2}),
          \qquad r/B\longrightarrow\infty .
$$

At equal $\xi>2G_4$ the four-color coefficient divided by the three-color coefficient is $135/128$. This compares static line rates in native units. The [five-color eigenvalue repetition](projected-curvature.md#3-a-distinction-at-five-parent-colors) is a separate rank restriction in a different regime.

## 5. A phase-independent test of the old gluon directions

The fundamental two-point function has a phase on each of its ends. There is also a test made out of the projector on the old color generators. Use a normalized average over a four-dimensional block of side $l'$ in lattice units,

$$
      v_x=\frac1{(l')^4}\sum_{a\in[0,l')^4}
                       U_{x\leftarrow x+a}z_{x+a},\qquad
                  1\ll l'\ll r\ll B^{1/6}.
$$

Use coordinate paths and the same translates for all anchors. The average has norm at most one. For nonzero $v$ define

$$
  H(v)=|v|^4\left(\Pi_{v/|v|}-\frac dD I_{\rm ad}\right),
     \qquad d=(N-1)^2-1,\qquad D=N^2-1 ,
$$

with $H(0)=0$. This is a polynomial by [the old-color projector](hopf-gluons.md#2-a-photon-independent-observable). It is Lipschitz on the unit ball, invariant under an overall phase of the block vector, and covariant by conjugation with the adjoint rotation. It is not invariant under independent changes of each spin phase before summing. The gauge-invariant observable is

$$
 {\cal C}_{xy}=\operatorname{Tr}\left[
            H(v_x)R(U_{xy})H(v_y)R(U_{xy})^{-1}\right].
$$

The single-site matrix mean vanishes by site gauge symmetry, irreducibility and trace subtraction. The appearance of a path between the ends still matters.

At $N=3$ and $\kappa=1$ the following lower bound holds for either law,

$$
           \liminf\mathbb E {\cal C}_{xy}
                    \ge d(1-d/D)\,(1/64)^4>0 .                   \tag{10}
$$

To check it let $A$ be ordinary block averaging in tree gauge, with Fourier multiplier $\widehat A$. Apply (8) to $K=I-A^\dagger A$, which has norm after division by $\Delta$ at most $C(l')^2$ by the second moment of the displacement distribution. Its normalized trace after that division is at most $G_4+o(1)$. Thus the mean squared length of the block vector is at least $1/64-o(1)$. Next use $K=A^\dagger(2I-\tau_r-\tau_{-r})A$. Its norm after division by $\Delta$ is at most $C r^2$ and the normalized trace tends to zero. For the latter split out the small Fourier ball as before. On its complement at least one coordinate stays away from zero so the corresponding geometric average goes to zero uniformly. Equation (8) proves that the two block averages coincide in mean square up to $o(1)$.

Replacing ordinary averaging and comparison by the stated parallel transports costs $O((r+l')B^{-1/6})$ in mean absolute norm by (6), and boundedness gives the mean-square conclusion too. Use translation invariance after making the quantities gauge invariant. Lipschitz continuity therefore replaces the second matrix by the first at vanishing cost. Now $\operatorname{Tr}H(v)^2=d(1-d/D)|v|^8$. Jensen proves (10).

For $N\ge4$ at unit hopping the conditional path bound (5) instead gives $\mathbb E_{\pi_U}|v_x|^2\le C_N/(l')^4$, by summability over pairs inside the block. The two paths defining their end contraction are fixed at fixed links. Hence $\mathbb E|{\cal C}_{xy}|\to0$ at every separation. This comparison concerns the collective reading including its amplitude. Dividing by a vanishing block length in field space could obscure the result.

There is also a test using **single** lines without a block at stronger hopping. For $t=|z_x^\dagger U_{xy}z_y|^2$, direct multiplication of the two traceless projectors gives the normalized overlap

$$
 f_n(t)=
 \frac{(1+n^{-2})(n-1+t)^2-(2/n)(n-1+t^2)}{n^2-1}.
$$

Indeed the two complement projectors $P,Q$ have $\operatorname{tr}PQ=n-1+t$ and $\operatorname{tr}(PQPQ)=n-1+t^2$. The scalar subtractions give the second term and the $n^{-2}$ correction. The independent-line baseline is $d/D$. The function is increasing and convex. For $N=3$ and $\kappa=5/2$, (9) implies $\liminf\mathbb E\,t\ge(97/160)^2>9/25$. Thus $\liminf\mathbb E f_2(t)\ge f_2(9/25)>3/8$. This bound uses only the projective line at either endpoint. At unit hopping (9) alone is too weak to prove this last assertion for single lines.

## 6. Meaning of the minimum rank

For the fundamental vector at unit hopping, the smallest **parent** rank admitting a uniform exponential bound in this comparison is $N=4$, or starting rank $n=3$. The $S^5$ of $SU(3)/SU(2)$ and the $S^7$ of $SU(4)/SU(3)$ lie on different sides of (2). The $S^9$ used by Craig at $SU(5)$ is also on the exponentially decaying side. These statements compare the same normalized hopping and four-dimensional nearest-neighbor lattice. A different rotor Hamiltonian has a different test.

The lower estimate uses diverging native distances with $a r\to0$. It proves failure of a cutoff-uniform exponential bound in lattice steps. It gives no massless physical state. Conversely the upper estimate on a transported vector does not control every gauge-singlet fluctuation of an interacting frame. The [conditional force calculation](sphere-conditioning.md) isolates the additional singlet response. The reason to consider a higher starting rank is now quantitative, but a first viable rank for full Wilson induction is still unknown.
