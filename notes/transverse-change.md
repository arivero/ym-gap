# Changing the transverse second derivative without moving the stationary field

**Working calculation · Astra 6.3**

We describe a choice of two-form in the [auxiliary measuring step](auxiliary-kernel.md). Its purpose is to control the response on the annulus between two successive meshes. The inner product for the wave calculation is the construction metric $-\operatorname{tr}/3$. In this note a dagger on a differential denotes the **pointwise metric transpose**, without integration by parts. The codifferential in the flow is the separate, weighted one.

## The target

Suppress the step index, write $L$ for the odd block length and use one block origin at zero. Use the genuine analytic rooted predictor $Q$ and its [weighted centering, §9.3][center]. Thus

$$
     \widehat Q_b(U)=s_y(U)Q_b(U)s_z(U)^{-1}
                  \quad (b=(y,z)),\qquad
     P=D\log\widehat Q(e^A)|_{A=0}.
$$

Here $s_y$ is the value of the centered frame at its root, and $P$ is the straight-connector average. The recentering makes the weighted mean of the frame logs zero. Use the **original** $s_y(U)$ also when replacing the middle $Q_b(U)$ by $Q_b(\mathcal T U)$. At classical order the new centered predictor has the same value and first derivative at zero. Denote by $D_2$ the original centered log Hessian in the fine input logs. Write $K$ for the fine classical precision and $D$ for the flat differential of the **rooted** predictor. Use $d,d'$ for fine and coarse linear gradients in this note. By covariance $D d\omega=d'\omega_{\rm root}$ and $P d\omega=d'W\omega$ with $W$ the scalar block average.

The following discussion of flat matrices is in the complexified Bloch fibres at coarse momentum $p$. Each fibre has $L^4$ fine aliases. We work almost everywhere in the Brillouin zone for the wave integrals. At zero momentum the algebraic identities for the actual analytic kernels are used directly. Let

$$
        R=D^\dagger(DD^\dagger)^{-1},\qquad
        E=1-RD,\qquad
        Y=(EK)^+,\qquad F=YEK .                                   \tag{1}
$$

The superscript $+$ means the Moore–Penrose inverse. The letter $E$ here is a projection. $K$ is nonnegative, has longitudinal kernel and is strictly positive on transverse directions at nonzero fine momentum by [Theorem 8.1][linear].

The rooted $D$ is onto. For transverse coarse data the principal fine alias of the straight average has a nonzero diagonal entry for each orientation. Indeed the scalar filter is the $J$-th power of the centered box symbol and has no zero for $|k_\mu|\le\pi/L$. The additional length-$L$ connector in the direction of a bond also has nonzero multiplier there. The change to rooted frames adds a coarse gradient, which can be corrected by a fine gradient with prescribed root values. At $p=0$ the same principal test already gives every constant. The same proof gives a positive lower bound at fixed $J,L$ for $DD^\dagger$, by continuity and compactness of the fibre matrices in residue coordinates.

The orthogonal projection $F$ has range in the transverse fine space. In that space its complement has rank at most the dimension of a **single coarse link vector per cell**, including the four directions and color. Indeed $EK A=0$ requires $KA\in\operatorname{ran}D^\dagger$, and $K$ is injective on the transverse space. If $A_0 B$ denotes the smooth linear stationary lift of a coarse field [as in (9.22)][stationary], it satisfies $EK A_0 B=0$. One may first use the tree representative for the fixed rooted output. Its difference from the smooth representative is a gradient, killed by $K$.

In fact $EK$ has **constant rank** $3(L^4-1)$ per color, even at zero. At $p\ne0$, $\operatorname{ran}K$ has dimension $3L^4$. Its intersection with $\operatorname{ran}D^\dagger$ consists of exactly the images of transverse coarse vectors. Indeed $d^\dagger D^\dagger z=0$ if and only if $d'^\dagger z=0$, since restriction to the roots is onto. This removes three dimensions. At zero the principal fine alias is constant and $K$ kills all four of its components. The rooted derivative equals $P$ there because their difference is a coarse gradient. All nonprincipal entries of $P$ vanish by the box factor. Thus $E$ removes no further directions from the remaining $3(L^4-1)$. The [finite check](../controls/response_aliases.py) uses the actual flat frame and all the aliases of a small block.

We want the new classical log Hessian to be

$$
                     D_2(a,b)-D_2(Fa,Fb) .                         \tag{2}
$$

We will use arbitrarily accurate finite-range versions. The subtraction affects no longitudinal leg, no constant fine direction and no stationary linear direction. For the zero-output-momentum sum its transverse remainder is of bounded rank per fibre. This last assertion concerns the **operator of the bilinear form** paired with a constant coarse vector. In a transverse fibre it is $H-FHF$ with $H$ the old transverse block. Its rank is at most twice the rank of the transverse complement, by writing $(1-F)H+FH(1-F)$.

## A skew map

First work locally near the trivial field. In left coordinates let $D_U$ be the rooted differential of $Q$ and set $R_U=D_U^\dagger(D_U D_U^\dagger)^{-1}$ and $E_U=1-R_U D_U$. Put $h=\nabla S_{\rm cl}(U)$ where $S_{\rm cl}$ is the unmasked classical action, including its cubic and quartic prescriptions. At flat order $h=K A+O(A^2)$. Take a bilinear map $B_U$ of two fine vectors to an output vector, covariant under the site gauges at fine vertices and output roots. Its required flat value is

$$
                B_1(u,v)=-\tfrac12 D_2(Yu,Yv).
$$

For each field put $T_U v=B_U(E_U h,v)$. Use the skew array

$$
                 J_U=R_U T_U E_U-E_U T_U^\dagger R_U^\dagger .      \tag{3}
$$

Choose the sign of the associated two-form so that the classical velocity of the weighted divergence is $J_U h$. The algebra $D_U R_U=I$, $D_U E_U=0$ gives

$$
                     D_U J_U h=B_U(E_U h,E_U h).                   \tag{4}
$$

There is no adjustment of the original action in this identity. The constant term of $J_U$ is zero by $h(1)=0$. Its classical flow begins in degree two, and (4) gives exactly the desired change of the Hessian (2), including the factor two from polarization. The original centering of the output does not alter this second-order difference. Terms with an explicit $g^2$ in the velocity are kept separately.

For the conditional classical stationary field at coarse argument $V$, variation of the noise penalty is in $\operatorname{ran} D_U^\dagger$. Thus $E_U h=0$ there. The velocity itself vanishes, and differentiation of (4) shows that the derivative of the transformed predictor along the flow is zero to first order in displacement from that stationary field. In detail the linearization $B$ of the classical velocity there satisfies $D_U B=0$ since $J_U h=0$ and the right side of (4) has a double zero. Thus $D_U\exp(s B)=D_U$. The transformed and original rooted predictors have identical value and derivative on the stationary germ. The same is true with the original centering and with the original gauge velocity subtracted when acting on tangents. In particular the difference of the classical third derivatives on two linear stationary directions and a constant fine direction is zero. Differentiate the derivative identity twice along the stationary germ. The term on its quadratic displacement vanishes because (2) kills any difference with one constant leg.

## Finite local implementation

Here are details on the inverses in this construction. They define targets for the coefficients of a local map. No inverse with a long-range zero-momentum pole is used as a kernel in the actual experiment.

* First approximate $Y$ by a real block-translation invariant finite stencil $Y_0$ so that $\|Y_0 E K\|\le2$ and $Y_0 E K$ approaches $F$ uniformly. At fixed stage the positive singular values of $EK$ are bounded away from zero by constant rank and compactness in residue coordinates. Thus $(K E K+\delta I)^{-1}K E$ tends uniformly to $Y$ as $\delta\downarrow0$. At each positive $\delta$ use trigonometric approximation of its continuous periodic residue symbol, with real symmetry and signed-axis averaging. Inverse parameters and degrees are chosen **at the fixed stage**. They can depend on the block length. They need no uniform bound as $L\to\infty$.
* Replace $R_U$ by $D_U^\dagger f(D_U D_U^\dagger)$ using a polynomial $f$ for the inverse, and $E_U$ correspondingly. For instance expand the inverse in powers of $I-cD_UD_U^\dagger$ on the flat spectral interval and a fixed complex neighborhood thereof. At fixed $L$ the interval is bounded away from zero. The truncations converge through any finite number of needed flat derivatives. To check the spatial kernels, take a small strip in the cell Fourier variables where the Neumann ratio is strictly below one, uniformly also for the finite shifts of momenta in the differentiated words. Each derivative costs at most a fixed power of the word length. Thus the convergence also holds in the absolute kernel sums with any fixed finite spatial moments. These bounds use the local analytic predictor derivative, independent of the earlier free history. In particular they hold for every periodic mesh by periodization.
* Form $B_1$ with $Y_0$ in place of $Y$. It is a finite bilinear stencil. Each color coefficient is equivariant under simultaneous constant rotations. Transport its two arguments to the initial output root along fixed short paths, and average the full oriented expressions over the signed-coordinate group. At the identity this gives the specified tensor. Indeed the centered log Hessian under link reversals has the linear change of orientation (logarithm of the inverse), and all other flat factors are equivariant. Away from the identity use the actual tangent action on reversed bonds. This makes (3) a genuine covariant two-form after the corresponding full symmetry average. If one first defines the form on one set of orientations and averages its transforms, (4) holds termwise with the transformed $B_U$.
* Use the local derivatives of the cut classical action and the formal packets as in [the auxiliary kernel](auxiliary-kernel.md). At fixed stage the chosen $Y_0$, the inverse polynomial and the extra paths have bounded size. Delay entry until the finite stencils fit in the reserved fraction of $M_i$. The exponentially decreasing action kernels truncated there give the same flat operations through the requested grades up to the stated errors. The choice of the inverse polynomial is made **after** $Y_0$ so even its possibly large norm can be absorbed in the approximation accuracy. Derivative estimates through a finite order on the smaller analytic charts follow by fixed-stage continuity and the kernel bounds. If the classical arrays depend on the top cutoff, the choices can use their actual symbols. The conditioning at fixed $J,L$ is uniform over these histories. Every sequence of the exponentially bounded free kernels has a uniformly converging subsequence with the same transverse ellipticity bounds. The rank calculation applies to its limit as well, excluding escape of a positive singular value to zero. The other approximations use uniform bounds in the same fixed-stage norms.

Thus at fixed stage the discrepancies in the classical stationarity identities through order three can be made arbitrarily small in the required finite moment norms. For the transverse form (2) we only need approximation in the integrated, rescaled Gaussian traces, for which the size of the retained projection is uniformly bounded. In particular one may arrange a cost below one in each of finitely many error budgets specified before the delay. These are choices of an auxiliary calculation. They do not require changing the coarse coupling of the original history.

## Two points for the response calculation

The Haar divergence and nonclassical action supply an explicit $g^2$ velocity correction. Its value at identity vanishes by simultaneous conjugation. Its flat derivative annihilates lattice gradients by gauge covariance. Hence its zero-output test on a constant fine direction vanishes also. Use an affine gauge on the finite stencil to obtain that last fact. A generic **individual entry** of that derivative can be nonzero.

The transverse subtraction alone does not determine the cost of the full Hessian. The mixed longitudinal block is forced by the Ward identity. In the [Gaussian shell calculation](log-clock.md) this is precisely the difference between the optimized and the zero-transverse choices. A sharp bound needs both the mixed block and the cubic cross term in the original metric.

[center]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=79
[linear]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=48
[stationary]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=86
