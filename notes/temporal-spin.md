# How accurately do two spatial slices determine the temporal color transport?

**Working derivation · Astra 6.3**

**Further estimate.** The [conditional curvature calculation](spin-curvature.md) uses the electric and magnetic covariance in a common frame to get a positive lower bound for directions satisfying a moment hypothesis.

The [higher-moment calculation](spin-precision.md) gives simultaneous alignment on growing boxes. [Conditional spin loss](spin-loss.md) uses this property to include arbitrarily slow spectral bands of bounded center-invariant observations.

**Long lines.** [The common-center estimate](common-center.md) compares any fixed number of sites, even at macroscopic separations. [The line calculation](temporal-lines.md) gives a sharp exponential attenuation of the squared prediction for every line length up to the whole time period.

[PionGap's longer-bond calculation, (M1) and (M4)–(M8)][pion] identifies a mass correction by a local fluctuation and the return integral of a walk. Here we find the return integral **inside the original Wilson probability**. Conditional on the spatial links at two adjacent times, the links joining them form a compact spin system in three dimensions. Measuring spatial curvatures on the two slices lets us estimate those spins in the adjoint representation. We calculate the optimal leading mean squared error.

Use the fundamental $SU(3)$ law, $s=\sqrt{3/\beta}$, and the normalization of [the local Wilson limit](local-wilson-limit.md). Take the native side $N$ divisible by four with $Ns\to\infty$ as on the original histories. Let $A_{xy},B_{xy}$ be the spatial links on the bottom and top of **one fine time step**, and $V_x$ the upward temporal links. Write

$$
      R_x=\operatorname{Ad}_{V_x},\qquad \mathcal X=\sigma(A,B),
       \qquad
      c_3=\int_{[-\pi,\pi]^3}\frac{d^3k}{(2\pi)^3}
                               \frac1{4\sum_i\sin^2(k_i/2)} .
$$

Use the real $8\times8$ Frobenius norm. Then

$$
 \boxed{\quad
      \lim s^{-2}\mathbb E
                  \|R_x-\mathbb E[R_x\mid\mathcal X]\|_{\rm F}^2
                           =48c_3 .\quad}                         \tag{1}
$$

In units of $\beta^{-1}$ the coefficient is $144c_3$. The answer pertains to the true conditional law, averaged over the two actual spatial slices. In particular it allows the number of spatial sites to grow through the continuum limit. A single fundamental $V_x$ has conditional mean zero by center symmetry. We will make no choice of a fundamental lift of its adjoint.

The positive content of (1) is that a microscopic spin observable, which a gauge average would erase in a fixed color frame, is recoverable with an asymptotically sharp error from **two measured frames**. This is a calculation at one fine step. Propagation over a fixed physical time would involve a diverging number of steps. A physical gap does not follow from (1) alone.

## 1. The conditional spin law and its lower bound

For spatial neighbors put

$$
      W_{xy}=A_{xy}V_y B_{xy}^{-1}V_x^{-1}.
$$

Given $\mathcal X$ the density of $V$ relative to product Haar is proportional to

$$
               \exp\left[s^{-2}\sum_{\langle xy\rangle}
                                        \operatorname{Re}\operatorname{tr}W_{xy}\right].
                                                                    \tag{2}
$$

Count each spatial bond once. No other plaquette uses these temporal links, so (2) also holds when fixing every other temporal layer. It is an exact nearest-neighbor spin action with two spatial connections and the global symmetry $V\mapsto z V$, $z^3=1$.

Write $L_a=\operatorname{ad}_ {T_a}$ in the orthonormal metric of the local calculation. Then $\sum_a L_a^2=-6I_8$, $\|L_a\|_ {\rm F}^2=6$. For a scalar tangent $q_y\in\mathfrak{su}(3)$ at each temporal link, the temporal Hessian of the full negative log weight satisfies

$$
 s^2\thinspace \nabla_V^2 S(q,q)=
   \sum_{\langle yz\rangle}\left(
     |q_y-\operatorname{Ad}_{A_{yz}}q_z|^2+
       O(r(W_{yz}))(|q_y|^2+|q_z|^2)\right) .                    \tag{3}
$$

Indeed $W$ changes by left and right multiplication by $\exp(\operatorname{Ad}_A q_z)$ and $\exp(-q_y)$ on the geodesic. At identity the second derivative is the indicated square. The change is bounded by the chord times the quadratic size, by linearity in $W$.

Use the following divergence estimate also for matrix-valued tangent fields, summing over output entries. For negative weighted divergence $d_\omega^{\ast}$ on any product of active links,

$$
  \|d_\omega^{\ast} Z\|_2^2
       \le \mathbb E\big(\|\nabla Z\|^2+
                     \langle Z,(\operatorname{Ric}+\nabla^2 S)Z\rangle\big).
                                                                    \tag{4}
$$

It follows by two integrations by parts, commuting the derivatives and bounding the contraction $\sum_{i,j}\nabla_i Z_j\nabla_j Z_i$ by the sum of squares. One may hold all other links fixed. On the full product one can use the coarse bound $C s^{-2}\|Z\|_2^2$ for the curvature terms by the bounded plaquette incidence. Frame conversion in the derivative costs a fixed multiple of $\|Z\|_2^2$.

Let $q$ now be a real compactly supported scalar function of spatial sites. In the temporal tangent at $y$, in directions obtained by parallel transport of $T_a$ from $x$ using $A$, put matrix coefficient $q_y L_a R_x$. Denote this field by $Z$. Its conditional divergence has mean zero given $\mathcal X$ and

$$
                \langle R_x,d_\omega^{\ast} Z\rangle=48q_x .
$$

By (3)–(4) and [the local plaquette estimate](local-wilson-limit.md#2-uniform-moments),

$$
       \limsup s^2\|d_\omega^{\ast} Z\|_2^2
                      \le 48\sum_{\langle yz\rangle}|q_y-q_z|^2 .
$$

For each fixed bond in the support the two transported frames agree up to a loop of fixed length tending to identity in moments. Only $R_x$ depends on temporal links in these coefficients. Cauchy–Schwarz against the centered residual now bounds the lower limit in (1) by $48$ times the supremum of $q_x^2/\sum|q_y-q_z|^2$. The supremum is $c_3$. Fourier Cauchy–Schwarz gives the upper estimate, and truncated lazy-walk Green columns give equality by monotone convergence in the inverse multiplier. This is the finite test followed by an increasing spatial test volume, in the order used in PionGap's fluctuation argument.

## 2. Constructing the estimator

At each $y$ take the two spatial fourth differences of a $12$ plaquette from [local Wilson (7)–(9)](local-wilson-limit.md#5-a-local-inverse-useful-for-the-noisy-measurements). Use spatial transports based at $y$ on their **own** slices. Write $a_y,b_y$ for the two real eight-vectors, with $a_y$ on the bottom. The constant $c_{\ast}>0$ is (9) there. Our unsmoothed matrix reading is

$$
                             M_y=c_{\ast}^{-1} a_y b_y^\top .
$$

For an array of real $8\times8$ matrices define the orthogonal bond transport and the positive spatial Laplacian

$$
    \mathcal T_{yz}F=\operatorname{Ad}_{A_{yz}} F\operatorname{Ad}_{B_{yz}}^{-1},
       \qquad
    (\mathcal L F)_y=\sum_{z\sim y}(F_y-\mathcal T_{yz}F_z).
$$

Choose a fixed $\lambda>0$ and use

$$
        \mu=\lambda s^{2/3},\qquad G=(\mathcal L+\mu^2)^{-1},
        \qquad D=\mu^2 G,\qquad
               \widehat R_x=\operatorname{polar}((DM)_x).        \tag{5}
$$

Here polar chooses a nearest orthogonal matrix in Frobenius norm, with an arbitrary measurable choice on singular inputs. All the quantities on the right of (5) use only the two spatial slices. A real matrix estimate suffices to bound the mean square of the conditional mean. We will prove

$$
           \limsup_{\lambda\downarrow0}\limsup_{s\downarrow0}
                 s^{-1}\|\widehat R_x-R_x\|_2
                                      \le \sqrt{48c_3}.           \tag{6}
$$

The second limit uses the original Wilson rows. The length $1/\mu$ is a growing number of native spatial steps, tending to zero in physical units at each fixed $\lambda$.

## 3. Estimates for the spatial inverse

Write $g$ for the scalar three-dimensional Green kernel of mass $\mu$ on the same spatial torus. Expand $G$ as a sum over nearest-neighbor walks, with each step transporting by $\mathcal T$. In $D$ the walk length has probabilities

$$
                 \frac{\mu^2}{6+\mu^2}
                            \left(\frac{6}{6+\mu^2}\right)^k
                         \qquad(k=0,1,\ldots).
$$

Conditional on length take simple random walk. Thus

$$
       \|G_{xy}\|\le g(x-y),\quad g(0)\to c_3,\quad
          \sum_y g(x-y)^2\le C/\mu,\quad \sum_y g(x-y)=1/\mu^2 .  \tag{7}
$$

The block norm is operator norm on real matrices with Frobenius metric. The scalar estimates follow by summing $(\mu^2+\widehat\Delta)^{-1}$ or its square on the mesh of spatial momenta. For example group frequencies by dyadic radii down to $\mu$. Each ball of radius $r\ge\mu$ contains at most $C N^3 r^3$ frequencies since $N\mu\to\infty$. The small ball costs $O(\mu)$ in the first integral and $O(1/\mu)$ in the second. Away from zero use ordinary Riemann sums.

In a local ordered tree gauge including both slices and the upward root link, every fixed finite list of links tends to identity in all moments. Consequently $G_{xy}$ at fixed relative positions in that gauge converges in every finite moment to $g_0(x-y)I$, where $g_0$ is the infinite massless spatial Green function. Indeed first use walks of bounded length. For the scalar remainder, the positive walk expansion converges to $g_0$ at those positions by (7) and the Fourier formula. The matrix remainder is bounded by it. We may choose this gauge for analysis only. Every squared error and all the transports in the proof are covariant under changes of the two slice frames.

We will also use an averaging consequence of the local limit. Suppose a translation-covariant matrix field $Y_y$ in the same two frames has uniformly bounded finite moments and is approximable, with arbitrarily small limiting $L^p$ error, by local fields whose values in the tree gauge converge jointly to centered polynomials of (1) of the local calculation. Their finite translates must have this same local convergence in a common frame. Then

$$
            \lim_{s\downarrow0}\|(DY)_x\|_2=0                    \tag{8}
$$

at fixed $\lambda$. To prove it put $P=I-\mathcal L/12$, the covariant lazy walk with spectrum in $[0,1]$. At every fixed integer $n$,

$$
             \|D(I-P^n)\|\le n\mu^2/12
$$

on the counting space. The same norm bounds the output at a single site in mean square by stationarity after summing and dividing by volume. Also $D$ is a contraction. For a fixed local approximation and fixed $n$, $P^nY$ tends in moments to the scalar lazy average of the corresponding Gaussian polynomials. The spatial covariances of these centered polynomials tend to zero at infinity. For individual curvatures this follows by Fourier integration of the bounded matrix multiplier in (1) of the local calculation. For polynomials it follows by Gaussian pairings. Therefore the variance of their lazy average tends to zero as $n\to\infty$ by splitting pairs of walk endpoints at a fixed distance and using the vanishing return probability. This proves (8) by taking the small-spacing limit first, then $n\to\infty$ and the local approximation error to zero. The same averaging statement for the fixed $n$ limit holds in $L^4$ by interpolation with higher bounded moments and the walk representation.

## 4. Averaging the noisy plaquette reading

We claim the bound

$$
          \limsup_{s\downarrow0}s^{-1}\|(D(M-R))_x\|_2
                                                \le C\lambda^{3/2}. \tag{9}
$$

In (8) of [the local calculation](local-wilson-limit.md#5-a-local-inverse-useful-for-the-noisy-measurements) use the time-first path order. Relative to the bottom frame the two readings there are $a_y$ and $R_y b_y$. Choose $l=\lfloor1/s\rfloor$, which fits by $Ns\to\infty$. Multiply the matrix formula on the right by $R_y/c_{\ast}$, keeping the product-rule term. The result is

$$
                     M_y-R_y=d_\omega^{\ast} Z_y+s E_y .
$$

Here $Z_{y,e,a}$ includes the right multiplication and uses the ordinary left derivatives at the active fine links $e$. For the summable envelope $h$ of the local calculation,

$$
 \begin{split}
      \|Z_{y,e,a}\|_p&\le C_p s\thinspace h(e-y),\\
      \|\partial_f Z_{y,e,a}\|_p
               &\le C_p h(e-y)\big(\mathbf1_{f\in J_y}
                     +s\thinspace \mathbf1_{f\text{ on the path from }y\text{ to }e}\big).
 \end{split}                                                     \tag{10}
$$

$J_y$ is a fixed translated stencil, enlarged for the multiplication by $R_y$. The indices include native time offsets. The envelope can be summed in all four directions, hence also over the spatial roots $y$ at fixed $e$. The paths in (10) end at the initial site of $e$. The field $E$ has the property required in (8). Indeed the remainder divided by $s$ has the odd local polynomial approximation proved there, and the added product-rule term after division by $s$ is linear to leading order in the upper spatial reading. The moments and tight local approximation hold also under finite translations. Relative changes of the finite frames go to identity in the common tree gauge, with all their nontrivial transformations retained in (10).

Commuting the spatial inverse past this divergence gives

$$
 \begin{split}
       (D(M-R))_x &= d_\omega^{\ast} Z'_x+s(D(E+E'))_x,\\
       Z'_{x,e,a}&=\mu^2\sum_y G_{xy}Z_{y,e,a},\\
       E'_u&=-\sum_{v,y,e,a}
                      (\partial_{e,a}\mathcal L)_{uv}
                                       G_{vy}(Z_{y,e,a}/s).
 \end{split}                                                     \tag{11}
$$

Use $\partial G=-G(\partial\mathcal L)G$. Only a neighbor $v$ and a link in its spatial bond on one of the two slices can occur for each $u$. This term matters because the coefficients in the averaging operator are correlated with the readings. Its $y$ tail is bounded in each fixed moment by the tail of $h$ times a constant by (7). At fixed offsets the Green blocks converge to the scalar limits in §3. The differentiated bond transports in the local gauge have deterministic limits, and $Z_{y,e,a}/s$ has a linear Gaussian limit by (8) of the local calculation. Thus $E'$ satisfies (8) above too. Its spatial averaging costs $o(1)$ in (11).

For the remaining divergence use (4) on the full product. By convolution with $h$ and (7),

$$
       \sum_{e,a}\|Z'_{x,e,a}\|_2^2\le C s^2\mu^3,\qquad
       \sum_{f,e,a}\|\partial_f Z'_{x,e,a}\|_2^2
                                    \le C(\mu^3+s^2\mu^2).       \tag{12}
$$

Here is the second estimate in detail. Where the derivative hits $Z$, take the square sum in $f$ in (10) first. It costs a factor at most $C(1+s\sqrt{1+|e-y|})$ against $h(e-y)$, leaving a summable envelope by its first moment. For the square sum in $e$ use the convolution inequality and $\mu^4\sum g^2\le C\mu^3$. Where a derivative hits $G$, it is on a spatial bond $uv$ in one of the two slices and costs at most

$$
                 C\big(g(x-u)g(v-y)+g(x-v)g(u-y)\big).
$$

For each such bond convolve the second scalar Green factor with $h$ as before against the first bound of (10). Squaring and summing also the first Green factor over bonds costs at most $C s^2\mu^4(\sum g^2)^2\le C s^2\mu^2$. The finite Lie directions are included in the constants. This proves (12).

The divergence norm squared is consequently at most $C(\mu^3+s^2\mu^2)$. The other two terms in (11) together have norm $o(s)$ for each fixed $\lambda$. Since $\mu^3=\lambda^3 s^2$, this proves (9).

## 5. The spin fluctuation left by spatial averaging

It remains to estimate $DR-R=-G\mathcal L R$. By (2) and the left derivative at $V_y$,

$$
        s^2 X_{y,a} S=-\sum_{z\sim y}\langle T_a,k(W_{yz})\rangle .
$$

Use all six bonds directed from $y$. Also $\mathcal T_{yz}R_z=\operatorname{Ad}_ {W_{yz}}R_y$. Thus, using negative divergence only in the temporal variables of this layer,

$$
 \begin{split}
            (G\mathcal L R)_x &=d_V^{\ast} U_x+(G C R)_x,\\
        U_{x,y,a}&=s^2 G_{xy}(L_a R_y),\\
        C_y&=\sum_{z\sim y}
             (I-\operatorname{Ad}_{W_{yz}}+\operatorname{ad}_{k(W_{yz})})
                                                            -6s^2 I_8 .
 \end{split}                                                     \tag{13}
$$

The last subtraction accounts for differentiating $L_a R_y$ in the divergence. The spatial blocks $G_{xy}$ are independent of the temporal **arguments** in this derivative. No statistical independence from the spins is needed.

We first prove

$$
              \limsup_{s\downarrow0}s^{-2}\|d_V^{\ast} U_x\|_2^2
                                        \le 48c_3 .               \tag{14}
$$

Apply (4) on the conditional law. The derivative and Ricci terms cost $C s^4\sum g^2\le C s^4/\mu=o(s^2)$. The chord remainder in (3) costs at most $C s^3/\mu=o(s^2)$ using (7), the bounded rotations and the true one-plaquette moments. For the leading Hessian term write $U/s^2$ in place of $q$ in (3), summing over output entries. The required limit of its mean squared spatial differences is $48c_3$.

Indeed on any fixed finite spatial ball these differences converge in moments, in the local gauge, to those of $g_0(x-y)L_a$. The sum on all bonds of the squared scalar Green differences is $c_3$ by the counting Fourier integral. To justify the tail, use the exact row identity with the Hilbert–Schmidt norm of maps on the space of real matrices:

$$
 \sum_{\langle yz\rangle}\|G_{xy}-G_{xz}\mathcal T_{zy}\|_{\rm HS}^2
          =\operatorname{Tr}(G\mathcal L G)_{xx}
                          \le\operatorname{Tr}G_{xx}\le64 g(0).
$$

At every fixed finite list its terms tend in mean to 64 times the scalar squared differences. The full limiting sum of these lower bounds is $64c_3$. Thus the remaining row-gradient tail goes to zero in mean as the fixed ball grows. In comparing with the tangent at $z$ transported to $y$, use

$$
        \mathcal T_{yz}(L_a R_z)
                        =\operatorname{ad}_{\operatorname{Ad}_{A_{yz}}T_a}
                                                   \mathcal T_{yz}R_z .
$$

The resulting differences are bounded by a constant times those row differences plus $C g(x-z) r(W_{yz})$ per bond. The second squared sum costs $C s^2/\mu=o(1)$. This proves the claimed tail and (14).

We will use uniform integrability of $\|d_V^{\ast} U_x/s\|^2$. Truncate the coefficient row smoothly to a ball of radius $2D_0$ with cutoff one on the radius $D_0$ ball and differences $O(1/D_0)$. For the error, the same estimates as in (14) give vanishing upper-limit norm as $D_0\to\infty$. The only extra term, after first passing to fixed-radius scalar limits, is at most

$$
                   C D_0^{-2} \sum_{|y-x|\le 3D_0} g_0(x-y)^2=o(1).
$$

For example $g_0$ is in $\ell^4(\mathbb Z^3)$ since the scalar Fourier multiplier belongs to $L^{4/3}$. Equivalently, convolve that multiplier with itself in $L^2$ by Young's inequality and use Parseval. Cauchy–Schwarz bounds the sum by $O(D_0^{3/2})$. The truncated divergence divided by $s$ has bounded fourth moments at every fixed radius by (13), the local score formula and (4) of the local calculation. This proves the required uniform integrability along the limit.

## 6. Removing the symmetric error

A direct norm estimate of $G C R$ in (13) would be too large. Only the part skew relative to $R_x$ contributes to first order in the polar estimate. We claim, at every fixed $\lambda>0$,

$$
       \|(G C R)_x\|_4=O_\lambda(s^{2/3}),\qquad
       \|\operatorname{skew}((G C R)_x R_x^\top)\|_2=o(s).        \tag{15}
$$

Indeed $C_y=O(s^2)$ in every fixed moment. Its skew part is $O(s^3)$ since the quadratic term of $I-\operatorname{Ad}_ W+\operatorname{ad}_ {k(W)}$ is $-\operatorname{ad}_ {\log W}^2/2$. This gives the first bound of (15) by (7), and the skew part of $C$ itself costs at most $C s^3/\mu^2=o(s)$ even before the final skew projection. The local Gaussian limit shows that $\operatorname{sym}(C_y)/s^2$ has mean limit $c I$ for a fixed scalar $c$, since the color contraction is invariant and the adjoint is irreducible. It converges locally in moments in the tree frames to a quadratic Gaussian polynomial. The scalar term $c s^2 GR$ contributes $o(s)$ to the desired skew estimate. In fact (13)–(14) and the first bound of (15) imply $\|(DR)_ x-R_x\|_ 2=O_\lambda(s^{2/3})$. Use $s^2 GR=(s^2/\mu^2)DR$ and $\operatorname{skew}(R_x R_x^\top)=0$.

For the centered symmetric part set

$$
          C_y^0=s^{-2}\operatorname{sym}(C_y)-c I,\qquad
          Y_y=C_y^0 R_y .
$$

We record a transport estimate that allows averaging the centered term before taking the skew part. For a simple or lazy random walk path $\gamma$ of length $n$ from $x$ to $y$, independent of the Wilson field, write $\mathcal T_\gamma$ for its product transport. Then

$$
             \|\mathcal T_\gamma R_y-R_x\|_{L^4(\omega,\gamma)}
                                                   \le C s\sqrt n
                                 \qquad(n\ge1).                   \tag{16}
$$

Each one-step difference has fourth norm at most $C s$ by the chord bound. The square-root gain uses reversal. Here is a proof valid with the noncommuting orthogonal transports.

By stationarity we may start the walk uniformly on the spatial torus. Hold the field fixed, let $x_i$ be the walk, $T_i$ the transport from $x_i$ to the initial frame along its past, and $P'$ the corresponding covariant step. Set $Z_i=T_i R_{x_i}$ and $b_i=T_i(P'-I)R_{x_i}$. The increments $Z_{i+1}-Z_i-b_i$ are forward martingale differences with fourth norms $O(s)$ after the field average. On the reversed walk take the analogous differences and, after summing, transport the entire sum into the initial frame by $T_n$. The resulting terms are $Z_i-Z_{i+1}-b_{i+1}$. The reversed path has the same law, and the final transport preserves the norm of the sum. Subtracting the two sums gives $2(Z_n-Z_0)+b_n-b_0$. The endpoint terms have fourth norm $O(s)$ by Jensen. For either martingale the fourth norm of the sum is $O(s\sqrt n)$. For instance expand the fourth power when appending one difference. The linear term vanishes and the increment of the fourth moment is at most $C(s^2 a_i^2+s^3 a_i+s^4)$ for preceding fourth norm $a_i$, by Hölder. Induction gives $a_i^4\le C' s^4 i^2$. This proves (16).

For a fixed $n$, replace $G Y$ by $G P^nY$ using the lazy walk $P$ of §3. Since $\|G(I-P^n)\|\le n/12$, the cost after the factor $s^2$ is $O(n s^2)$ in site $L^2$. Write

$$
                    (P^nY)_y=(D_y^n+E_y^n)R_y
$$

by taking the symmetric and skew parts after right multiplication by $R_y^\top$. Every transported term from a path ending at $z$ is a symmetric conjugate of $C_z^0$ times $\mathcal T_\gamma R_z$. By (16) and Hölder, $\|E_y^n\|_2\le C s\sqrt n$. Moreover

$$
                     \lim_{n\to\infty}\limsup_{s\downarrow0}
                                      \|D_y^n\|_4=0
$$

by the fixed $n$ averaging argument in (8) on the centered polynomials. The $E^n$ term costs at most $C s^3\sqrt n/\mu^2=o(s)$ at fixed $n$.

Finally apply the walk formula for $\mu^2 G$ to $D_y^n R_y$. The transported $D_y^n$ remains symmetric. When taking the skew part at $x$ we may thus subtract $R_x$ from $\mathcal T_\gamma R_y$ in each term. Use Hölder and (16) for every path length, followed by the geometric length average of $\sqrt{\text{length}}$, at most $C/\mu$. The second norm after multiplication by $s^2$ is at most

$$
                 C(s^3/\mu^3)\thinspace \|D_y^n\|_4
                               = C\lambda^{-3}s\thinspace \|D_y^n\|_4 .
$$

Keep $\lambda$ fixed, then take $s\downarrow0$ and $n\to\infty$. This proves (15).

## 7. The measured error

By (9) and (13), $(DM)_x$ differs from

$$
                        A_x=R_x-d_V^{\ast} U_x-(G C R)_x
$$

by a term whose $L^2$ norm divided by $s$ has upper limit at most $C\lambda^{3/2}$. Near an orthogonal matrix $R$, the derivative of polar projection sends $E$ to $\operatorname{skew}(E R^\top)R$. This follows by the expansion of $(AA^\top)^{-1/2}A$. The map is uniformly Lipschitz in a fixed small neighborhood of the compact orthogonal group.

At $A_x$ the contribution of the full quadratic remainder from the term $G C R$ costs $O_\lambda(s^{4/3})$ by (15). For the divergence use (14) and the uniform integrability at the end of §5. In detail the probability that either perturbation leaves a fixed small ball is $o(s^2)$ by those estimates and the fourth-moment bound of (15). On the small ball the first-order error of the divergence has norm bounded by a constant times the ball radius times its $L^2$ norm. Send the radius down after the small-spacing limit. The bounded polar result off the ball costs $o(s)$ in $L^2$. Thus (14)–(15) give

$$
        \limsup_{s\downarrow0} s^{-1}
                  \|\operatorname{polar}(A_x)-R_x\|_2\le\sqrt{48 c_3}.
$$

When $A_x$ is near $R_x$, the additional change of its polar factor is bounded by a fixed constant times $\|(DM)_x-A_x\|$ even for large changes, by boundedness outside the Lipschitz neighborhood. On the exceptional set for $A_x$ use boundedness again. This proves (6). Since the conditional expectation is the best mean-square predictor, §1 proves (1).

In the spin language a directly measurable consequence is obtained from two independent samples $V,V'$ of (2) at the same $A,B$. Their mean adjoint overlap is

$$
       \frac18\mathbb E\operatorname{Tr}
                (\operatorname{Ad}_{V'_x V_x^{-1}})
                    =1-6 c_3 s^2+o(s^2) .
$$

Indeed the unnormalized expectation is the squared norm of the conditional mean. The coefficient uses the three-dimensional return integral and the adjoint Casimir in our link metric. This is the Wilson counterpart of retaining the local fluctuation in [PionGap (M5)–(M6)][pion]. There the fluctuation enters the auxiliary field Hessian. Here it measures the loss in recovering a temporal rotation. The physical average-loss calculation still requires a bound over **physical** distances.

[pion]: https://github.com/arivero/piongap/blob/1f33aa8057d54252f1672ebddbc41d43b553d0cf/papers/pion-range/paper.md#the-local-fluctuation-estimate

## 8. Which electric information do the two slices retain?

The matching bounds identify the actual fluctuation on every fixed list of sites. In a common bottom color frame reached by spatial paths let $J_{y,a}$ be $s$ times the directional derivative of $S$ at $V_y$ with direction $T_a$ transported from that frame by the bottom links. For a finite array $q$ of coefficients write $J(q)=\sum q_{y,a}J_{y,a}$. The directions in this formula are fixed given $\mathcal X$.

Transport the two ends of $R_y$ by bottom and top spatial paths to the common pair of frames. Denote the matrix so obtained by $T_y$, its conditional mean by $\bar T_y$, and write

$$
          D_y=s^{-1}(T_y-\bar T_y),\qquad
          H_y^a=\tfrac16\langle D_y,L_a\bar T_y\rangle_{\rm F}.
$$

The new $H_y$ are real eight-vectors. For each fixed finite set they have limiting centered Gaussian law with covariance

$$
         \mathbb E[H_y^a H_z^b]\longrightarrow
                                   \delta_{ab} g_0(y-z).           \tag{17}
$$

In fact the conditional characteristic functions given the two slices converge in $L^1$ to those of this Gaussian. The convergence includes the conditional second moments in $L^1$.

To prove this, conditional integration by parts and (3) give

$$
      \mathbb E J(q)^2\to \sum_{\langle yz\rangle}|q_y-q_z|^2,
       \qquad
      \mathbb E[J(q) H_z^a]\to q_{z,a}.
$$

For the second identity the derivative falls only on $T_z$, giving $\langle L_b T_z,L_a\bar T_z\rangle/6$ in direction $b$, which tends in mean to $\delta_{ab}$ by (1). The first identity also holds for the conditional second moment in $L^1$ since the scaled conditional Hessian tends to the deterministic Dirichlet form there. More generally the same integration by parts against $\exp(iuJ(q))$ gives for its conditional characteristic function $\phi(u)$

$$
             \phi'(u)=-u\thinspace \mathbb E\big[
                  e^{iuJ(q)}s^2\nabla_V^2S(q,q)\mid\mathcal X\big].
$$

The notation in the Hessian includes the spatial transports. Its difference in $L^1$ from the differential equation with the limiting Dirichlet constant in place of the scaled Hessian tends to zero uniformly on bounded $u$ intervals. Integration from zero proves conditional Gaussian convergence for every $J(q)$.

For a single coordinate $H_z^a$ the second identity and scalar Green optimization give $\liminf\mathbb E|H_z^a|^2\ge c_3$. On the other hand

$$
                       6\sum_a |H_z^a|^2\le\|D_z\|_{\rm F}^2
$$

because the map of basis vectors to $L_a/\sqrt6$ is isometric and multiplication by $\bar T_z$ is contractive. Equation (1) forces equality in the limiting sum. Thus each coordinate has limiting squared norm $c_3$. More explicitly for real $q$ in color $a$ the limiting squared error of the approximation $H_z^a\approx J(q)$ is

$$
        c_3-2 q_z + \sum_{\langle xy\rangle}|q_x-q_y|^2 .
$$

It goes to zero for finite test functions tending to $g_0(\cdot-z)$ in Dirichlet norm. Jointly the scalar products of their gradients tend to the matrix in (17). First using fixed approximants and then improving them proves the conditional characteristic and moment statements by Cauchy–Schwarz. Also

$$
             \|D_y-\operatorname{ad}_{H_y}\bar T_y\|_2=o(1)
$$

by expanding the squared norm and using the contraction inequality just saturated. In particular the squares of the $D_y$ are uniformly integrable along the limit, since at each fixed radius the approximating scores have bounded fourth moments.

For a positive spatial bond $yz$ let $E_{yz}=s^{-1}k(W_{yz})$ transported to the common bottom frame. This is the normalized electric plaquette, with the time and spatial directions of (2). We obtain

$$
          E_{yz}-\mathbb E[E_{yz}\mid\mathcal X]
                         =H_z-H_y+o_{L^2}(1).                    \tag{18}
$$

Indeed $\operatorname{ad}_ {E_{yz}}$ in that frame is $(\operatorname{Ad}_ {W_{yz}}-I)/s+O_{L^2}(s)$ by (4) of the local calculation. In these frames $\operatorname{Ad}_ {W_{yz}}$ is the product of the bottom bond, $T_z$, the inverse top bond and $T_y^\top$, all in the adjoint representation. Each spatial bond in its own transported frame tends to identity at fixed offsets. Insert $T=\bar T+sD$ and subtract the conditional expectation. The product term $sD_z D_y^\top$ with its intervening rotations tends to zero in $L^2$, since $sD_z$ is bounded and tends to zero in probability and $\|D_y\|^2$ is uniformly integrable. The product with both means tends to identity in probability, since the original plaquette does and the residuals vanish before division by $s$. Thus the linear terms reduce to $\operatorname{ad}_ {H_z}-\operatorname{ad}_ {H_y}$ in $L^2$, using again uniform integrability. This proves (18) by the isometry factor six.

The limiting error covariance is the spatial **gradient projection** $d_{\rm sp}\Delta_{\rm sp}^{-1}d_{\rm sp}^{\ast}$ in each color. In particular a finite divergence-free test of the electric field in the common frame is recovered with vanishing mean squared error. For any one oriented plaquette and one color the total limiting variance is $1/2$ by (1) of the local calculation, and the lost variance is $1/3$ by the three-dimensional gradient projection. The two slices retain variance $1/6$, a fraction **one third**.

There is also a gauge-invariant result with no frame in the observable. For a single temporal plaquette $p$ set $Y=\beta(1-\operatorname{Re}\operatorname{tr}U_p/3)$. Then

$$
          \boxed{\quad
           \frac{\operatorname{Var}(\mathbb E[Y\mid\mathcal X])}
                    {\operatorname{Var}(Y)}
                          \longrightarrow \frac19 .\quad}        \tag{19}
$$

Indeed the limiting electric residual is independent of every limiting conditional-mean vector, by the conditional characteristic functions. The full vector has centered Gaussian law with covariance $I_8/2$. Division by the nonzero residual characteristic function gives the limiting law of the conditional mean, a centered Gaussian of covariance $I_8/6$. The normalized plaquette $Y$ differs from $|E_{yz}|^2/2$ by $o(1)$ in every fixed moment. Its conditional mean is therefore half the squared mean vector plus half the conditional residual second moment, up to $o(1)$ in $L^2$. The latter moment tends to $8/3$ also in $L^2$, by (17)–(18) and the uniform higher moments of the electric field and its conditional mean. Taking variances of the two Gaussian squares gives (19).

The coefficient in (19) is for one microscopic energy. [Differentiating its conditional mean](electric-weight.md) gives a separate factor of one ninth for the ratio of squared spatial gradients to the magnetic reference. The renormalized total stress is a different preparation involving both magnetic and electric terms and the full physical time padding. Extended color transports and sums on growing stencils require uniform estimates beyond the fixed lists here.
