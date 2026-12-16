# How fast spatial observations lose the color of long temporal lines

**Working derivation · Astra 6.3 · 13 December 2026**

On the original four-dimensional $SU(3)$ Wilson histories the conditional mean of a pair of well-separated fundamental time lines has a computable exponential attenuation. The estimate is for **every line length through one time period**. Spatial separation can be a fixed nonzero physical distance. The one-layer coefficient comes from [the PionGap fluctuation calculation on two spatial slices](temporal-spin.md). The new [alignment of the center across a layer](common-center.md) is needed for the fundamental pair.

**Related work.** SYLforge's [*A conditional diffusion limit for Wilson lines*, §§1–3][columns] studies products closed with specified spatial connectors at spatial reach $o(\beta)$ for finite-time distributions. [*Static charge energies*, §§7–10, (11)–(15)][static] uses a score bound for conditional contraction and exponential moments for its errors. We use that score argument in §3 below with fixed test profiles and the product chord estimate of this project. For a one-link comparison see [David Shen, §26, p. 50][shen]. Our quantity is the **optimal squared prediction** given all spatial links, averaged on the Wilson ring. Its long-product lower bound uses a scalar determinant and the symmetric transfer. The rate below does not require the convergence of an uncentered path law.

## 1. Statement

Use $s^2=3/\beta$ and the Lie metric $-\operatorname{tr}(XY)$ of [temporal spin](temporal-spin.md). For a fixed number $r$ of sites $x_i$, take fixed irreducible unitary representations $\rho_i$ of $SU(3)$ with dimensions $d_i$ and quadratic Casimirs

$$
              -\sum_{a=1}^8 d\rho_i(T_a)^2=C_i I .
$$

Here $T_a$ is an orthonormal Lie basis. Suppose the tensor product of the representations is trivial on the **diagonal center**, meaning $\bigotimes_i\rho_i(z)=I$ for every central $z$. If this fails, independent center rotations of a temporal layer give zero conditional mean exactly. When there is more than one site require their minimum periodic distance in lattice units to tend to infinity. Keep these positions fixed through the time layers of each torus. They may change with the regulator.

Let $N$ be the native period and let $\mathcal X$ contain all spatial links. Put

$$
    R_j=\bigotimes_i\rho_i(V_{j,x_i}),\qquad
    M_j=\mathbb E[R_j\mid\mathcal X],\qquad
    d=\prod_i d_i,\qquad C=\sum_i C_i .
$$

For $1\le L\le N$ form $F_L=R_1 B_1 R_2 B_2\cdots B_{L-1}R_L$, where the $B_j$ are any unitary matrices known given $\mathcal X$. Additional unitary factors at the two ends are immaterial. The fraction of the full squared norm retained in the optimal conditional prediction is

$$
          P_L=\frac1d\thinspace \mathbb E\|\mathbb E[F_L\mid\mathcal X]\|_{\rm F}^2
             =\frac1d\thinspace \mathbb E\| M_1 B_1\cdots B_{L-1}M_L\|_{\rm F}^2 .
$$

The second equality uses conditional independence of distinct temporal layers. The mean depends on only two adjacent spatial slices at each step. The result is

$$
     \boxed{\quad \sup_{1\le L\le N}
         \left|-\frac{\beta}{L}\log P_L-3 c_3 C\right|
                                  \ \longrightarrow\ 0 ,\qquad
       c_3=\int_{[-\pi,\pi]^3}\frac{d^3k}{(2\pi)^3}
                            \frac1{4\sum_i\sin^2(k_i/2)} .\quad}     \tag{1}
$$

This is a logarithmic rate even for exponentially small predictions. Its uniformity includes arbitrary measured rotations $B_j$. It does not assert control of every matrix entry relative to its own expectation.

For $L/\beta\to v$ the retained fraction tends to $e^{-18c_3 v}$ for one adjoint line and $e^{-16c_3 v}$ for a fundamental and an antifundamental line. Indeed $C_{\rm ad}=6$ and $C_{\rm f}=8/3$ by the trace-normalized basis. For one layer the second case gives a mean squared error $144 c_3/\beta+o(1/\beta)$ in the full nine-dimensional matrix, equal at leading order to the unnormalized error for one adjoint. For fixed physical duration $t>0$ the exponent of $P_L$ is $-(3 c_3 C+o(1))t/(a\beta)$ with $L$ rounded from $t/a$. The corresponding physical attenuation length shrinks to zero. This statement concerns separated color lines and their predictions. The late stress reading is a local color singlet and may be regenerated from the spatial links themselves.

## 2. A scalar leading defect in each layer

Suppress $j$. For any fixed list as above,

$$
            \frac{I-MM^{\ast}}{s^2}\ \longrightarrow\ c_3 C I
                    \qquad\text{in }L^1(\mathcal X).              \tag{2}
$$

To prove it use an independent copy $V'$ given $\mathcal X$. Let $\Omega_x$ be the small Lie logarithm of $z_x^{-1}V'_x V_x^{-1}$ relative to the nearest center, set to zero outside a fixed small neighborhood. By [spin precision (1)](spin-precision.md) each $\Omega_x$ is $O(s)$ in every fixed moment. This uses the smooth inverse of the adjoint near the identity modulo the center. The discarded event is negligible at every power. By [common center (1)](common-center.md) the centers at all the indicated sites agree with the same accuracy in probability.

In separate bottom frames at the different sites we obtain

$$
      s^{-2}\mathbb E[\Omega_{x_i}^a\Omega_{x_j}^b\mid\mathcal X]
                 \ \longrightarrow\ 2c_3\delta_{ij}\delta_{ab}
                         \qquad\text{in }L^1.                     \tag{3}
$$

At a single site write $H_x^a$ for the eight fluctuations in [temporal spin (17)](temporal-spin.md#8-which-electric-information-do-the-two-slices-retain), rooted at $x$. Then

$$
              \Omega_x^a/s=H_x^{\prime a}-H_x^a+o_{L^2}(1).
$$

Indeed expand $\operatorname{Ad}_ {V'_ x}-\operatorname{Ad}_ {V_x}$ as $\operatorname{ad}_ {\Omega_x}\operatorname{Ad}_ {V_x}+O(|\Omega_x|^2)$ and test against $L_a\mathbb E[\operatorname{Ad}_ {V_x}\mid\mathcal X]/(6s)$. The replacements cost $O(s)$ in $L^2$ by the fourth moments, since $\operatorname{tr}(L_a^{\ast}L_b)=6\delta_{ab}$. The conditional covariance at one site now follows from the conditional second moments of (17) and the two independent samples.

For distinct sites first approximate each $H$ by the compact score $J(q)$ in the proof of (17), with the corresponding translated fixed scalar Green approximation and its own transported direction. The squared error can be made arbitrarily small in upper limit. For fixed supports and all sufficiently fine cutoffs the two score supports are separated by more than one bond. Their conditional product has expectation **zero** by integration by parts on the first support. The second score uses no temporal variable there, and both sets of directions depend on spatial links alone. Conditional Cauchy–Schwarz followed by averaging bounds the $L^1$ error by the errors in the two approximations times bounded second norms. Improve the fixed approximations after that limit. This proves (3) even when a common short spatial frame is unavailable.

On the joint good event, $R'R^{\ast}=\exp D$ with $D=\sum_{i,a}\Omega_{x_i}^a\thinspace d\rho_i(T_a)$ acting in the corresponding tensor factors. The common center has canceled. The conditional expectation of $R'R^{\ast}$ is $MM^{\ast}$, a Hermitian matrix. Take the Hermitian part before expanding. The linear term vanishes and the remainder past $I+D^2/2$ is $O(|D|^4)$. On the discarded event use boundedness. Equation (3) now gives (2). All errors are uniform in the time layer by translation invariance. This calculation uses the actual conditional covariance, including its response to the observed slices.

## 3. Upper bound on the predicted fraction through many layers

A small mean error in (2) alone gives no upper exponential estimate when $L$ is very large. We use an integrable bound before multiplying the layers. Compare [SYLforge, static (11)–(15)][static].

Take a real finite profile $q$ of radius $b$ on $\mathbb Z^3$ with $q_0=1$, and write $E_q=\sum_{\langle xy\rangle}(q_x-q_y)^2$. About each source use a translated copy. For fixed $b$ the supports and their incident bonds are eventually disjoint. Let $Z_{ia}$ be the derivative of the negative log Wilson density along the left spin rotation with profile $q$, direction $T_a$ at site $x_i$, transported by the bottom spatial links along fixed paths. The directions are fixed given $\mathcal X$. Conditional Haar integration gives mean zero and the variance in any linear combination of these scores equals the conditional expectation of the second action derivative in that same direction.

By [temporal spin (3)](temporal-spin.md#1-the-conditional-spin-law-and-its-lower-bound) the conditional Gram matrix in layer $j$ obeys

$$
        s^2\operatorname{Gram}(Z\mid\mathcal X)\le(E_q+X_j) I,
 \qquad X_j=C_q\sum_{p\in\mathcal D_j}
                      \mathbb E[r(U_p)\mid\mathcal X]\ge0 .        \tag{4}
$$

Here $\mathcal D_j$ is a fixed finite collection per source of bottom spatial and incident electric plaquettes, translated to that layer. The difference between the two transported frames across any bond is controlled by sliding paths across a fixed number of bottom plaquettes. Each transport is an isometry, so the error in the Dirichlet square is bounded by the sum of those chords times a profile constant. Include the chord remainder from (3) in the same list. No constants depend on the separation after the supports become disjoint.

For any unit vector $v$, integration by parts gives

$$
      \mathbb E[(R_j v-M_j v)Z_{ia}\mid\mathcal X]
                                  = d\rho_i(T_a) M_j v .
$$

The sum of squared norms on the right is $C\|M_jv\|^2$. The Gram bound applied to each coordinate on the left gives

$$
         \|M_j\|_{\rm op}^2\le
                        \left(1+\frac{s^2 C}{E_q+X_j}\right)^{-1}
          \le\exp\left(-\frac{s^2 C}{E_q}+C'_q s^4+C'_q s^2 X_j\right).
                                                                    \tag{5}
$$

Use $\log(1+x)\ge x-x^2/2$ and the tangent bound on the reciprocal. For a rough deterministic version take only the central site in each profile. The exact action Hessian there costs at most $6/s^2$ in a unit direction, since $-T_a^2$ is positive with trace one and each of the six plaquette transports is unitary. This gives $(1+s^2 C/6)^{-1}$ for the squared norm at separated sources without any random remainder.

For fixed profiles,

$$
            \mathbb E\exp\left(c_q s^{-2}\sum_{j=1}^L X_j^2\right)
                                                  \le C_q^L .     \tag{6}
$$

Indeed apply conditional Jensen first to the squares and the exponential, reducing to the sum of squared actual chords. The lists have bounded multiplicity per plaquette even through the full period. Split into the boundedly many orientations and parity classes of [the joint chord estimate](local-wilson-limit.md#2-uniform-moments) and apply Hölder. From (6),

$$
              \mathbb E\exp\left(C'_q s^2\sum_j X_j\right)
                                      \le \exp(C''_q s^3 L).
$$

Use $C'_q X_j/s\le C''_q+c_q X_j^2/s^2$ and the concavity of the power $s^3$ in the expectation. Multiplying (5) with the intervening unitaries now gives

$$
          \liminf \inf_{1\le L\le N}
                          \frac{-\log P_L}{Ls^2}\ge C/E_q .
$$

Finally send $E_q$ down to $1/c_3$ by the finite Green profiles of [temporal spin §1](temporal-spin.md#1-the-conditional-spin-law-and-its-lower-bound). The fixed profile was chosen before increasing the separation. This order needs no uniform bound on the profile constants.

## 4. Lower bound through the whole ring

For spatial slices $A,B$ let

$$
      q(A,B)=|\det M(A,B)|^{2/d}\in[0,1] .
$$

Here $q$ is a scalar weight, separate from the test profile in §3. Swapping the two slices sends every temporal link to its inverse in the conditional integral (2) of temporal spin by cyclicity and the real trace. Thus $M(B,A)=M(A,B)^{\ast}$ and $q$ is symmetric. Gauge changes preserve its modulus. The arithmetic-geometric mean of the squared singular values of the **whole conditional product** gives

$$
         P_L\ \ge\ \mathbb E\prod_{j=1}^L q(X_{j-1},X_j),
                          \qquad X_j=X(ja).
                                                                    \tag{7}
$$

This avoids multiplying smallest singular values in randomly rotating directions. Also $q$ is between the smallest and largest eigenvalues of $MM^{\ast}$, so (2) implies

$$
                 \mathbb E q=1-s^2 c_3 C+o(s^2).
$$

For even $L$ the right side of (7) is at least $(\mathbb E q)^L$, despite correlations of the spatial links. Let $K$ be the original one-mesh transfer normalized by its top eigenvalue and $J$ the kernel $K(A,B)q(A,B)$. The latter is self-adjoint and Hilbert–Schmidt. No positivity as an operator is required of $J$. Integrating the temporal variables gives

$$
        \mathbb E\prod_{j=1}^L q(X_{j-1},X_j)
                  =\frac{\operatorname{Tr}(J^L K^{N-L})}
                          {\operatorname{Tr} K^N}.
$$

Choose a positive eigenvalue $\lambda_i$ of $K$ with probability $\lambda_i^N/\operatorname{Tr}K^N$, including multiplicities. In its unit eigenvector sample the spectral measure of $J$ and divide the sampled value by $\lambda_i$. The resulting real variable has mean $\mathbb E q$. Its $L$-th moment is the displayed trace ratio for even $L\lt N$, and is at most that ratio for $L=N$ since terms on the null space of $K$ can then be added with nonnegative sign. These moments are finite by the bounded kernels and the finite trace of $J^2,K^2$. Jensen for the even power proves the claim. This comparison uses stationarity of the spatial positions at successive steps and leaves the unitary connectors arbitrary.

For odd $L$ add one more weight to (7), decreasing the product since $0\le q\le1$. The period $N$ is even. This proves the matching rate for every sequence $L\to\infty$, including $L$ of order the whole period. At bounded $L$ use $\prod q_j\ge1-\sum_j(1-q_j)$ for the sharper first order. Together the two cases give

$$
          \limsup \sup_{1\le L\le N}\frac{-\log P_L}{Ls^2}\le c_3 C.
$$

This proves (1).

The [control](../controls/temporal_lines.py) tests the lower comparison by direct enumeration of complete rings and by diagonalization, including an indefinite $J$ and a singular $K$. It also checks the two representation normalizations and the exact color cancellation in the tensor symbol. These are checks of the mechanisms in (1), separate from the proof on the interacting law.

[columns]: https://github.com/SYLforge/yang-mills-spectral-tests/blob/e4bcb80dd2d15b0eca19433ea88831e34da5c507/papers/columns.tex#L37-L89
[static]: https://github.com/SYLforge/yang-mills-spectral-tests/blob/e4bcb80dd2d15b0eca19433ea88831e34da5c507/papers/static.tex#L166-L246
[shen]: https://zenodo.org/records/24692288/files/Wilson_Transfer_and_the_Yang_Mills_Mass_Gap.pdf#page=50
