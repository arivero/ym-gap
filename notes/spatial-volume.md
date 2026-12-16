# How many spatial origins share the surviving prediction?

**Working derivation · Astra 6.3**

The [moving norm identity](charge-through-seam.md#5-the-exact-moving-loss) determines a spatial measure of the actual boundary signal. We use **positive squares at a single depth**. The quantity is the volume occupied by spatial correlations of the normalized prediction. The distinction between linear and square-root growth of a length enters through the dispersion of the relativistic stress.

Write $G_j$ for the original literal Wilson prediction from the two moving slices, $h$ for the physical grid, $u=2h$, $t=2(j+1)h$ and $M=M_{\ast}$. For grid displacements $\mathbf x$ set

$$
     K_{a,R,j}(\mathbf x)=
       \frac{\langle G_j,\tau_{\mathbf x}G_j\rangle}{\|G_j\|^2}.
$$

The denominator is bounded away from zero on the tails at each fixed $j$. For any finite set of displacements, [the charge identity (1)](charge-through-seam.md) on the corresponding grid words gives ordered convergence to

$$
     K_t(\mathbf x)=F_1(t,\mathbf x)/F_1(t,\mathbf0),
$$

using [the stress momentum formula](infrared.md#what-follows-from-the-stress-identities). This statement uses both moving boundaries. It does not replace them by antipodes on a finite lattice.

Define the spatial volume on the fixed grid by

$$
       V_h(t)=h^3\sum_{\mathbf x\in h\mathbb Z^3}|K_t(\mathbf x)|^2 .
$$

We will prove

$$
 \boxed{\quad
     \lim_{j\to\infty}\frac{V_h(t)}{t^{3/2}}
                =\frac{21\pi^{3/2}}{80}\thinspace M^{-3/2},
     \qquad 0^{-3/2}=+\infty .
          \quad}                                                 \tag{1}
$$

The same limit holds if the sum at each depth is restricted to
$|\mathbf x|_\infty\le h(j+1)^{3/4}$. More generally any radii increasing faster than $\sqrt t$ in reference units work. For a finite sum take the mesh and period limits at that $j$ before increasing it. Thus the test needs no exchange of an infinite spatial sum with these limits.

For the physical loss, a bound by $C t^{3/2}$ on the restricted volume on **one unbounded sequence** yields

$$
        M_{\ast}\ge (21\pi^{3/2}/(80 C))^{2/3},\qquad
        \Delta_\alpha\ge\tfrac12(21\pi^{3/2}/(80 C))^{2/3}.
                                                                    \tag{2}
$$

In particular the ordinary limiting loss is at least $1-\exp[-2h(21\pi^{3/2}/(80 C))^{2/3}]$. The test on the squared spatial correlations avoids resolving a difference of two close measurements. We also obtain an unconditional bound $V_h(t)\le C_0(t^3+h^3)$ below. Bringing the power down to $3/2$ on the interacting law is the remaining estimate.

## 1. One shell, including zero mass

By the stress shell law, $K_t$ is the characteristic function of the momentum probability with density proportional to

$$
      |\mathbf p|^4 \int \frac{e^{-t E}(1-e^{-uE})^2}{2E}
                  \thinspace d\sigma(s),\qquad E^2=|\mathbf p|^2+s .
$$

The order of normalization matters. This is a mixture of normalized shell probabilities at $m=\sqrt{s}$, with the time-tilted mass distribution. Write $\rho_t$ for its density per unit $d^3\mathbf p$, and $\rho_{m,t}$ for a single normalized density. Put

$$
       w_m=\sqrt{1+tm}/t,\qquad
       b=tm,\quad z=t(E-m),\quad \mathbf q=\mathbf p/w_m .
$$

Uniformly in $m\ge0$, $u,t>0$ the single-shell law satisfies

$$
                 w_m^3\rho_{m,t}(w_m\mathbf q)
                                \le C e^{-c|\mathbf q|}.           \tag{3}
$$

Indeed $|\mathbf q|^2=z(z+2b)/(1+b)$ and the unnormalized density per unit $d^3\mathbf q$ after removing constant factors is

$$
         \frac{(1+b)|\mathbf q|^4}{z+b}e^{-z}
         \left(\frac{1-e^{-(u/t)(z+b)}}{1-e^{-(u/t)(1+b)}}\right)^2 .
$$

Its integral has a positive absolute lower bound by restricting to $1\le z\le2$. On that range the radial Jacobian is comparable to one. The bracket is at most $\max(1,z)$ by concavity. We have $(1+b)/(z+b)\le 1+1/z$ and $|\mathbf q|^2\le z(z+2)$. These give a polynomial in $1+z$ times $e^{-z}$ as an upper bound even at zero. Use $z\ge\sqrt{1+|\mathbf q|^2}-1$ to obtain (3).

## 2. Passing to the lattice sum

Put $\mathcal B=[-\pi/h,\pi/h]^3$ and fold the normalized density by its reciprocal lattice:

$$
         \rho_t^h(\mathbf p)=\sum_{\mathbf n\in\mathbb Z^3}
                                \rho_t(\mathbf p+2\pi\mathbf n/h)
                           \qquad(\mathbf p\in\mathcal B).
$$

For each mass, (3) and summing exponential tails on the grid give

$$
                 \|\rho_{m,t}^h\|_\infty\le C(w_m^{-3}+h^3).
$$

For instance the lattice sum of $e^{-c|\mathbf p+2\pi\mathbf n/h|/w_m}$ on the cube is at most $C(1+h w_m)^3$ by the product of three geometric sums. Hence the mixture is bounded too. Parseval for its Fourier series gives the exact equality

$$
          V_h(t)=(2\pi)^3\int_{\mathcal B}|\rho_t^h|^2\thinspace d^3\mathbf p
                  \le C (t^3+h^3).                               \tag{4}
$$

Here we used its total integral one and $w_m\ge 1/t$. Thus at fixed time the spatial sum is finite regardless of how thin the invariant mass weight may be.

Suppose $M>0$. Scale momenta by $\sqrt t$ and extend the rescaled folded density by zero outside $\sqrt t\thinspace \mathcal B$. It is a probability density, bounded uniformly for large $t$ since $t^{-3/2} w_m^{-3}\le M^{-3/2}$. Its limit in both $L^1$ and $L^2$ is

$$
          g_M(\mathbf q)=(2\pi M)^{-3/2}
                \frac{|\mathbf q|^4}{15M^2}e^{-|\mathbf q|^2/(2M)} .
                                                                    \tag{5}
$$

To check the limit, first take a single mass tending to $M$. Then $t(E-m)$ at $\mathbf p=\mathbf q/\sqrt t$ tends to $|\mathbf q|^2/(2M)$ and the filter tends to the strictly positive $(1-e^{-uM})^2$. The envelope (3) in these variables is uniformly integrable for masses near $M$. It gives the limit with the Gaussian fourth moment $15 M^2$, and the noncentral folded images have vanishing total mass. This works along every sequence of such masses. In the actual tilt $m\to M$ in probability by concentration of $E$ at $M$ and $M\le m\le E$. Therefore the same $L^1$ limit holds for the mixture by averaging, using the bound two on the distance of probability densities. The uniform supremum bound then gives $L^2$ convergence. This accounts also for mass tails without assuming uniform concentration in the original untilted measure.

Change variables in (4). The limiting value of $V_h(t)/t^{3/2}$ is

$$
          (2\pi)^3\int_{\mathbb R^3} g_M^2
             =\frac{4\pi}{225}\int_0^\infty y^{10} e^{-y^2}\thinspace dy
                                      \ M^{-3/2}
             =\frac{21\pi^{3/2}}{80} M^{-3/2}.
$$

## 3. Finite lists suffice in both cases

For $M>0$, $K_t(\sqrt t\thinspace \mathbf y)$ converges uniformly on compact sets to the characteristic function of (5). Use the same argument before folding or [the one-displacement limit (5)](infrared.md#a-spatial-test-insensitive-to-edge-thickness). For $M=0$, this convergence is to the constant one, since $t\mathbb E_t|\mathbf p|^2\to0$ by [infrared (4)](infrared.md#a-spatial-test-insensitive-to-edge-thickness). On each fixed cube in $\mathbf y$ the corresponding sums with mesh $h/\sqrt t$ hence converge to the integrals of the squared limiting functions. Increase that fixed cube after taking the lower limit in $t$. At $M>0$, continuous Parseval gives the entire value on the right of (1). The upper bound follows from the full sum already evaluated. At $M=0$, the lower bound is arbitrarily large. This proves both versions of (1).

For an experimental interpretation, take two independent draws of the moving prediction on the same torus, $g,g'$, normalized to unit mean square. At any displacement the summand before taking the limits equals

$$
             \mathbb E[g\thinspace g'\thinspace (\tau_{\mathbf x}g)(\tau_{\mathbf x}g')].
$$

The spatial volume is the integrated correlation of this product of two independent copies. The expectation is nonnegative at every displacement even when the stress correlation changes sign. Equivalently take a large finite set of spatial translates, form their normalized Gram matrix and sum the squares of its entries per row. Increasing the set through cubes after the physical limits gives $V_h(t)/h^3$ by (4). These descriptions use the same physical time on both copies.

## 4. A lower estimate at every depth

There is a direct finite-depth comparison with the actual physical fraction $\ell(t)=1-F_1(t+u)/F_1(t)$. Use just the first-time constant

$$
                D_h=\frac{-F_1'(u)}{F_1(u)-F_1(2u)} .
$$

Here $F_1$ without spatial argument is evaluated at the origin. Its derivative is taken with the filter step $u$ fixed. For all $t\ge u$ from the experiment,

$$
        \boxed{\quad
        \ell(t)\ge
          \frac{t}{3D_h\big(\sqrt3 h/2+(3 V_h(t)/\pi)^{1/3}\big)^2}.
          \quad}                                                  \tag{6}
$$

This bound uses the whole spatial sum. The corresponding sharp late-time decision only needs the finite sums of §3.

Indeed $\mathbb E_t E/\ell(t)$ is the expectation of the increasing function $E/(1-e^{-uE})$ under the same law with one additional factor $1-e^{-uE}$. Its time derivative is minus the covariance with $E$ and is nonpositive. By the shell integration by parts in [infrared (4)](infrared.md#a-spatial-test-insensitive-to-edge-thickness),

$$
               t\thinspace \mathbb E_t|\mathbf p|^2
                         \le 9\mathbb E_t E\le 9D_h\ell(t).
$$

Rotation invariance and $1-\cos x\le x^2/2$ give

$$
                   K_t(\mathbf x)
                         \ge 1-\tfrac16|\mathbf x|^2
                                      \mathbb E_t|\mathbf p|^2 .
$$

It is at least $1/2$ through radius $\sqrt{t/(3D_h\ell(t))}$. The cubes of side $h$ centered on the grid points in that ball cover the ball with radius decreased by $\sqrt3 h/2$, using zero if negative. Summing $1/4$ at those points gives (6).

In particular a physical mechanism limiting the volume of correlated predictions to the growth of a ball of radius $O(\sqrt t)$ would supply a positive lower bound. An estimate on the unnormalized correlation without the corresponding size of the surviving prediction would not give (6).

## 5. A test by revealing spatial patches

**Related work.** David Shen [§26, (26.1), p. 49](https://zenodo.org/records/24692288/files/Wilson_Transfer_and_the_Yang_Mills_Mass_Gap.pdf#page=49) previously used a random reveal of links on two opposite faces and a fixed axial strip. This reference came to light through [Magicalliuning, §§3–4 and 6](https://gist.github.com/Magicalliuning/d44b3409a331a71be44b8a85a2e66215/46f652a5da43aec00de933e82c33747d706feed5). The test below uses pairs of spatial cells on the moving slices and a growing ball in three dimensions.

There is a way to seek concentration of the spatial correlations using only **positive conditional variances**. It needs a fixed fraction in one small region. No estimate on the second moment or on all distant sites is required.

At the original cutoff and depth $j$, partition the two observed slices into pairs of spatial cells of side $h$, combining both time locations at each spatial index. Use any fixed consistent tie convention for the links. Expose the cell pairs in uniformly random order, independently of the fields. Write $D_z$ for the martingale difference at the exposure of position $z$ in a given order. Put

$$
          p_j(z)=\frac{\mathbb E_{\rm order}\|D_z G_j\|^2}
                             {\|G_j\|^2}.
$$

Each numerator can be computed by conditioning the **original reading** on the observed cells with and without $z$, by the tower property. There is no need to have a separate measurement of $G_j$ as a function. The probabilities sum to one since $G_j$ is centered and fully observed at the end. Translating the source translates this distribution, because the order is randomized over the whole grid. Independence of the link fields in different cells is unnecessary.

For a fixed $b>0$, suppose a ball of physical radius $b\sqrt t$ carries a fraction $\eta>0$ of this probability in the physical limits, along an unbounded sequence of $j$. Allow its center to depend on the regulators. Then

$$
        \boxed{\quad M_{\ast}\ge \frac{3\eta}{112 b^2 q^2},
                  \qquad q=\lceil(4/\eta)^{1/3}\rceil .\quad}     \tag{7}
$$

In this statement a physical upper limit of at least $\eta$ on the largest such fraction suffices. One may use maximum-norm balls.

To see this consider any set $B$ of cells. From orthogonality at each order and the triangle inequality in the direct sum over positions and orders,

$$
       |\sqrt{p_j(B+\mathbf x)}-\sqrt{p_j(B)}|
       \le \frac{\|\tau_{\mathbf x}G_j-G_j\|}{\|G_j\|}.
$$

On the physical limit of the squared right side the bound is
$|\mathbf x|^2\mathbb E_t|\mathbf p|^2/3$, by the same rotation argument as in §4. Use $q^3$ disjoint translates of the ball with indices $0,\ldots,q-1$ on each axis and grid spacing just above $2 b\sqrt t$ between centers. Include the original ball. At fixed $t$ all fit on the period tails. One translate has mass at most $q^{-3}\le\eta/4$. Thus along a realizing extraction the lower bound on the maximum squared difference is at least $\eta/4$. The largest squared displacement is at most $3q^2(2b\sqrt t+h)^2$. Now $t\mathbb E_t|\mathbf p|^2\to7 M_{\ast}$ by [infrared (4)](infrared.md#a-spatial-test-insensitive-to-edge-thickness). This gives (7).

The same estimate follows for any orthogonal reveal order averaged with a spatially translation-invariant law of orders. For instance one can first expose whole larger spatial blocks in random order, then refine inside each block, with a randomized common origin. A lower bound in (7) would establish the common gap using the spatial location of a positive fraction of the explained variance. This is stronger information than a large variation of the original source before conditioning.
