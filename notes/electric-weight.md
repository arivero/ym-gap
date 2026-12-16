# The low-curvature weight of a predicted electric plaquette

**Working derivation · Astra 6.3**

Fix all spatial links $\mathcal X$ of the actual $SU(3)$ Wilson cube. For the electric plaquette over a spatial bond $e=yz$ of a time layer put

$$
     W_e=A_e V_z B_e^{-1}V_y^{-1},\quad
     Y_e=(3-\operatorname{Re}\operatorname{tr}W_e)/s^2,\quad
     \bar Y_e=\mathbb E[Y_e\mid\mathcal X],\quad
     v_e=s\nabla_{\rm sp}\bar Y_e,\qquad s^2=3/\beta .
$$

The mean is a function of the two adjacent spatial slices $A,B$. The gradient differentiates that function, **including** the conditional normalization. Use the scaled spatial Hessian $H$ and transverse projection $Q$ of [the all-layer calculation](spatial-spectrum.md). Gauge invariance gives $Qv_e=v_e$.

The [two-slice calculation (19)](temporal-spin.md#8-which-electric-information-do-the-two-slices-retain) gives a retained variance fraction $1/9$ for this microscopic energy. The **mean squared gradient** is also one ninth of the limiting magnetic value $16$, giving

$$
               \boxed{\quad\mathbb E\|v_e\|^2\longrightarrow16/9.\quad} \tag{1}
$$

Normalize the expected spectral weight by this gradient's own expected squared norm, writing $\mu_s^{\rm el}(I)=\mathbb E\|\mathbf1_I(H)v_e\|^2/\mathbb E\|v_e\|^2$. Then **all three conclusions** of [magnetic weight (1)–(3)](magnetic-weight.md) hold for $\mu_s^{\rm el}$ with the same constants in the limits. In particular with $y=x+s^{2/3}\le1$, $x\ge0$, and $\Lambda(k)=4\sum_{j=1}^4\sin^2(k_j/2)$,

$$
 \begin{split}
     \mu_s^{\rm el}((-\infty,x])&\le C y^3(1+|\log y|),\\
     \lim_{s\downarrow0}\int f\thinspace d\mu_s^{\rm el}
             &=\int_{[-\pi,\pi]^4} f(\Lambda(k))\thinspace \frac{\Lambda(k)}8
                                            \frac{d^4k}{(2\pi)^4}
 \end{split}                                                       \tag{2}
$$

for bounded continuous $f$. The extra factor of $\Lambda$ now comes from a time difference followed by a spatial projection. The argument uses [the PionGap-inspired recovery of the temporal fluctuation](temporal-spin.md), [the conditional convex region](spin-chamber.md) and [the spatial screening estimate](spin-screening.md). The measured plaquette is a microscopic input. An estimate on a normalized late prediction of the matched stress remains open.

## 1. Differentiating a full conditional mean

Put $E_e=k(W_e)/s$, $m_e=\mathbb E[E_e\mid\mathcal X]$ and $R_y=\operatorname{Ad}_{V_y}$. Let $F=(E,\widetilde E)$ collect the scaled score on the two adjacent spatial slices, with $\widetilde E_e=-R_y^{\ast} E_e$, as in [spatial kinetic §2](spatial-kinetic.md#2-a-two-copy-estimate-for-the-spatial-score). Extend it by zero to the other slices. Use $G_4=\widehat T_4-I$ from [spatial spectrum §1](spatial-spectrum.md#1-comparing-the-quadratic-forms) on a full sample above $\mathcal X$. For the inclusion $\iota_e$ of the eight-dimensional color space at the bottom bond, we show

$$
     \boxed{\qquad
       v_e=-Q G_4^{\ast}\iota_e m_e+\epsilon_e,\qquad
       \mathbb E\|\epsilon_e\|^2\le C s^2(1+|\log s|).
       \qquad}                                                    \tag{3}
$$

The first term uses a random time transport. The comparison is in the joint norm. In particular no derivative is taken through a gauge choice.

Indeed differentiating the finite positive integral gives the exact equation

$$
       v_e= Q\mathbb E[-G_4^{\ast}\iota_e E_e\mid\mathcal X]
                         -Q\operatorname{Cov}(F,Y_e\mid\mathcal X).
                                                                    \tag{4}
$$

The expectation on the right has entries $m_e$ and $-\mathbb E[R_y^{\ast} E_e\mid\mathcal X]$. Replacing the second by $-R_y^{\ast}m_e$ costs $O(s)$ in second norm by [spin precision (1)](spin-precision.md) and the bounded fourth norms of the electric field, first subtracting the mean rotation in each term. The covariance term in (4) can involve the entire layer. We bound it next.

## 2. A variance estimate with electric rather than spin derivatives

For any prescribed spatial cube of polynomial size in $1/s$ in one time layer, let $\Sigma$ be the conditional covariance matrix of all electric energies $Y_e$ there given $\mathcal X$. Then

$$
                   \|\|\Sigma\|_{\rm op}\|_{L^2(\mathcal X)}
                                  \le C(1+|\log s|).               \tag{5}
$$

The constant can depend on the fixed power specifying the cube. We supply the needed strengthening of the curvature bound. Use the active cube, reference and exterior conditioning of [spin loss §1](spin-loss.md#1-removing-the-dependence-on-distant-spin-boundary-values), with the prescribed cube a distance at least $s^{-2}$ from its boundary. Use the restricted density $\nu$ of that proof on the product of convex bodies. Denote the negative log density in its log coordinates by $\mathcal V$. Write $u$ for a variation in these coordinates and $w$ for its actual left velocity, extended by zero on the exterior. On the good data of that proof

$$
         \nabla^2\mathcal V(u,u)
                       \ge c\big(\|u\|^2+s^{-2}\|D_A w\|^2\big).    \tag{6}
$$

To see this retain the squared derivative in [spin chamber (8)](spin-chamber.md#3-the-hessian-in-these-coordinates). Write $C$ for its midpoint connection, $\tau=s^{1-\eta}$, $\eta=1/100$, $l=s^{-1/10+o(1)}$. The negative electric terms are bounded in modulus by a constant times $\sum_{yz} (|E_{yz}|^2+|E^{\ast}_{yz}|^2)|u_y|^2$. Both arrays have bounded mean square on each small cube and maximum $O(s^{-\eta})$. Replace $u$ by $w$ for this upper bound using their pointwise norm comparability. On each small cube in the ordered frame, the mean of $w$ costs $C\|w\|^2$ after summing all cubes. The remainder costs at most

$$
       C s^{-2\eta} l^2
       \left(\|D_C w\|^2+
             (\tau+l s(1+|\log s|))^2\|w\|^2\right).
$$

Use the ordinary cube Poincaré inequality and the connection estimate of [spin chamber §4](spin-chamber.md#4-controlling-the-mixed-electric-term). The first coefficient is $o(s^{-2})$ and the coefficient on $\|w\|^2$ is $o(1)$. This gives $\nabla^2\mathcal V\ge c_1 s^{-2}\|D_C w\|^2-C_1\|u\|^2$. Combine a sufficiently small fixed multiple with the positive bound (6) of spin chamber. To replace $C$ by $A$, use the rotation $e^{-k(W_{yz})/2}$ at the initial site. The difference of the two transported velocities is bounded by $C s|E_{yz}|(|w_y|+|(D_Cw)_{yz}|)$. Apply the same mean-square estimate and the maximum bound, including the bonds to the frozen collar where the exterior tangent vanishes. This proves (6).

In this coordinate variation $d Y_e(u)=s^{-1}\langle E_e,(D_Aw)_e\rangle$. Thus for any coefficients $b_e$, the squared derivative of $\sum b_eY_e$ is bounded by $C\nabla^2\mathcal V(u,u)\sum_e |b_e|^2 |E_e|^2$. The convex-domain variance inequality gives

$$
               \operatorname{Var}_\nu(\textstyle\sum b_eY_e)
                   \le C\sum_e |b_e|^2\thinspace \nu |E_e|^2 .
$$

Indeed solve the Neumann equation for the centered function, integrate the gradient pairing by parts and apply Cauchy–Schwarz in the Hessian metric. The differentiated equation bounds the integrated Hessian form on the solution gradient by the variance, with the nonnegative boundary term of [spin loss (4)](spin-loss.md#1-removing-the-dependence-on-distant-spin-boundary-values). Approximate the convex sets there as in that proof.

To restore the full conditional law, weight this variance by the mass of the restricted domain given the exterior. Treat reference or exterior failure as mass zero. The contribution from the discarded part of the law, including the mixture of means, costs at most a polynomial in $1/s$ times its missing mass for unit $b$, since each $Y_e\le C/s^2$ and the support is polynomial. The expected missing mass is negligible at every power. The remaining variance of the conditional means given the exterior compared with those given $\mathcal X$ has negligible expected trace by [spin loss (3)](spin-loss.md#1-removing-the-dependence-on-distant-spin-boundary-values) applied separately to each $Y_e$. All these errors are polynomially bounded, so also negligible in second norm. After averaging the weighted right side it is bounded by $C\|b\|^2\max_e\mathbb E[|E_e|^2\mid\mathcal X]$. The maximum has second norm $O(1+|\log s|)$ by conditional Jensen, [the exponential chord bound](local-wilson-limit.md#2-uniform-moments) and the polynomial list length. This proves (5).

## 3. Summing the change of density

Use two independent spin samples in the layer given $\mathcal X$. The exact identity [spatial kinetic (4)](spatial-kinetic.md#2-a-two-copy-estimate-for-the-spatial-score) gives

$$
    Q\operatorname{Cov}(F,Y_e\mid\mathcal X)
            =\tfrac12 Q C_{\cdot e},\qquad
            C_{je}=\mathbb E[\mathcal R_j(Y'_e-Y_e)\mid\mathcal X],
$$

where $j$ indexes the score components. The gradient part has been killed before estimating individual entries. Each scalar $\mathcal R_j$ costs $O(s)$ in fourth norm and uses only the spins at that bond in both copies. Nearest-center logarithms can be defined as zero outside the small center neighborhoods, making the remainders invariant under separate common center rotations on the two copies.

For fixed $j$, include the bonds $e$ within distance $s^{-2}$ in one polynomial cube. By conditional Cauchy–Schwarz against arbitrary unit coefficients and (5),

$$
       \mathbb E\sum_{e\ {\rm near}\ j}|C_{je}|^2
          \le 2\mathbb E\left[
             \mathbb E[|\mathcal R_j|^2\mid\mathcal X]\thinspace \|\Sigma\|_{\rm op}\right]
          \le C s^2(1+|\log s|).                                  \tag{7}
$$

For the remaining entries use [spin screening (1)](spin-screening.md) on the two copies. Their conditional product costs at most twice the single-copy total variation bound on the center-invariant near data and the far spins. Under the product of the two regional marginals the difference $Y'_e-Y_e$ has mean zero. The suprema of both factors are polynomial in $1/s$, so the second moment is bounded by a fixed polynomial times $e^{-c\thinspace d(j,e)/M}$ with $M=\lceil s^{-6/5}\rceil$. The sum past $s^{-2}$ is negligible at every power by the cubic shell count. Thus (7) holds for the full row. Sum all rows in the layer, contract by $Q$, and divide by the number of bonds using translation and spatial permutation symmetry. This gives the squared error in (3) for each fixed $e$. In particular the spatial torus volume cancels.

## 4. The extra momentum factor

For the unnormalized low weight of the leading term in (3) use the positive local trace of $G_4 P G_4^{\ast}$, with $P=\mathbf1_{(-\infty,x]}(H)$ on the transverse space. Its expected trace per bond is at most $C y^3$ by [magnetic weight (5)](magnetic-weight.md#1-the-force-is-a-curl), since $G_4^{\ast}G_4\le\mathscr L$. The same truncation of $|m_e|^2$ at $C'(1+|\log y|)$ applies by conditional Jensen. The squared error in (3) fits this bound since $s^2(1+|\log s|)\le C y^3(1+|\log y|)$. This proves the upper bound in (2) once (1) is established.

For the limiting distribution fix $t>0$. Use $f(u)$ equal to $e^{-tu}$ on $u\ge0$, cut off smoothly below $-1$. As in [magnetic weight §2](magnetic-weight.md#2-passing-from-the-measured-hessian-to-a-finite-walk) let $\widetilde H=H\oplus U L U^{\ast}$ on the transverse and longitudinal spaces. Here $D$ is the spatial covariant gradient, $U=D(D^{\ast}D)^{-1/2}$, $L$ the four-dimensional covariant site Laplacian and $\mathscr L$ the three copies on spatial bonds. We justify the following simultaneous comparison, including the spatial projection. For $0<x\le1$ either fixed or tending to zero with $s|\log s|/x^4\to0$, it gives

$$
 \begin{split}
   \mathbb E\langle v_e,f(H/x)v_e\rangle
       &=\mathbb E|m_e|^2\int |p_4|^2
                  \left(1-\frac{|p_i|^2}{\sum_{j=1}^3 |p_j|^2}\right)
                 e^{-t\Lambda/x}\frac{d^4k}{(2\pi)^4}+o(x^3)\\
       &=\frac{\mathbb E|m_e|^2}{6}
                           \int\Lambda e^{-t\Lambda/x}\frac{d^4k}{(2\pi)^4}
                             +o(x^3),\qquad p_j=e^{ik_j}-1 .       \tag{8}
 \end{split}
$$

Here $i$ is the spatial direction of $e$. Values on the null set of zero spatial frequency are immaterial. The second line uses first the three spatial permutations, then the four permutations in the scalar integral.

At $x=1$ the same comparison holds for $f=1$, as shown below. Since $\int\Lambda=8$ with the indicated normalization and $\mathbb E|m_e|^2\to 8/6$ by [temporal spin (18)](temporal-spin.md#8-which-electric-information-do-the-two-slices-retain), this gives $16/9$ in (1). After division the scalar multiplier in (8) is $\Lambda/8$ in the limit. The bounded-test argument, rescaled Laplace argument and inverse-moment summation of [magnetic weight §3](magnetic-weight.md#3-low-windows-and-the-inverse-moments) now apply, using the bound in (2) to discard the nonpositive part. In particular the coefficient in the shrinking window is $1/(384\pi^2)$ and the two regularized inverse moments are $1/8$ and $c_4/8$.

## 5. Justifying the projection and the walk in (8)

By (3) and Cauchy–Schwarz the quadratic form can use $-QG_4^{\ast}\iota_e m_e$ at absolute cost $O_f(s\sqrt{1+|\log s|})=o(x^3)$. Set $b=t/x$ and use the finite polynomial

$$
     P_J=(I-D^{\ast}D/12)^J,\qquad
     Q_J=I-D\left(\tfrac1{12}\sum_{l=0}^{J-1} (I-D^{\ast}D/12)^l\right)D^{\ast}
                         =Q+U P_J U^{\ast} .
$$

Both operators are contractions. For $x\downarrow0$ take $J=\lceil x^{-1}(1+|\log x|)^2\rceil$. For fixed $x$, take $J$ fixed first and send it to infinity last. The local color multiplier $|m_e|^2$ can be cut at $K=C'(1+|\log x|+\log(1+J))$ in comparisons of uniformly bounded matrices by its exponential tail. The errors from discarded values are $o(x^3)$ with sufficiently large $C'$ and vanish also in the fixed $x$ order. A bound on the expected trace norm per site of any covariant error matrix then costs only $C K$ times this bound at the specified bond. This follows by testing the local positive diagonal of its absolute value and summing as in magnetic weight §2.

**The omitted spatial gradients.** With $f(\widetilde H/x)$ between the two projections the cross terms of $Q_J=Q+U P_J U^{\ast}$ vanish. The extra longitudinal term after the two time differences is positive with trace

$$
                       \|G_4 U P_J e^{-b L/2}\|_{\rm F}^2 .
$$

Its expectation divided by $V$ is at most

$$
       C s^2(1+J+b)^2+
          C b^{-1}\big((1+J)^{-3/2}+N^{-3}\big)
                                \big((1+b)^{-1/2}+N^{-1}\big).      \tag{9}
$$

Indeed replace $G_4 U$ by $U D_4$ using [spatial spectrum (3)](spatial-spectrum.md#2-removing-exactly-one-copy-of-the-site-operator). Commute $D_4$ past $P_J$ and then past one $e^{-b L/4}$. The first commutator is a telescoping sum of $J$ terms and the second an integral of length $b/4$. The elementary commutators with $D^{\ast}D$ and $L$ have expected squared Frobenius norm at most $C s^2 V$ by the same two-path plaquette comparison. All surrounding operators in the sums and integrals are contractions. This gives the first term of (9) by the squared triangle inequality. The remaining product is $U P_J e^{-b L/4}D_4 e^{-b L/4}$. The last two factors together have squared operator norm at most $C/b$ since $D_4^{\ast}D_4\le L$. The earlier factors have squared Frobenius norm $\operatorname{Tr}(P_J^2 e^{-b L/2})$. Dominate paths by the ordinary scalar walks. The spatial lazy walk of $2J$ steps has return probability at most $C((1+J)^{-3/2}+N^{-3})$ by the sine bound in Fourier space, even with the extra spatial heat. The time heat contributes at most $C((1+b)^{-1/2}+N^{-1})$. This proves (9). Multiplying by $K$ still gives $o(x^3)$ in the indicated orders. At $f=1$, $x=1$ simply use $4\operatorname{Tr} P_J^2$ and the spatial bound alone.

**Replacing the Hessian.** Now replace $f(\widetilde H/x)$ between the two $Q_J$ factors by $e^{-b\mathscr L}$. Equation (6) and the Fourier argument of [magnetic weight §2](magnetic-weight.md#2-passing-from-the-measured-hessian-to-a-finite-walk) give error at most $C_f K s/x$ after truncation. It has the required order. For $f=1$ this step is exact with the heat factor replaced by identity.

**Taking the scalar symbol.** Expand the two $Q_J$ factors and the time differences as sums of spatial lazy walks with at most $J$ steps and a fixed number of additional shifts. The sum of absolute coefficients is at most $C(1+J)^2$. Insert also the ordinary four-dimensional heat walk with Poisson length of mean $8b$. Each returning path sees the same color vector $m_e$ at both ends. For heat length $n$, if $n+2J+C<N$, flatten the closed transport at mean cost at most $C s^2(1+n+J)^4$ by [magnetic weight (8)](magnetic-weight.md#2-passing-from-the-measured-hessian-to-a-finite-walk). The fourth norm of $m_e$ suffices for that estimate. At other lengths use bounded transports and the Poisson tail.

For shrinking $x$, the scalar probability of an eligible return from the heat walk, given the other shifts and its length $n$, is at most $C(1+n)^{-2}$ below the winding threshold. Indeed the largest point probability of the simple walk on $\mathbb Z^4$ is bounded by the integral of the absolute $n$-th power of $(\sum_\mu\cos k_\mu)/4$. Only the neighborhoods of its two absolute maxima on the frequency torus contribute at polynomial order, and both are bounded by Gaussian integrals. After summing the walk lengths the total flattening error is at most

$$
           C s^2(1+J)^2(1+b+J)^4(1+b)^{-2}
$$

plus the negligible winding tail. For instance split $n$ below $4b$ using the exponential Poisson bound and above $4b$ using the return estimate and the fourth moment of the length. The displayed error is $o(x^3)$ because $s=o(x^4)$ and $J=O(x^{-1}(1+|\log x|)^2)$. At fixed $x,J$ the comparison also holds without using the return saving, including at $f=1$.

The surviving scalar walks have the infinite-lattice Fourier symbol with the two factors $Q_J$. Its longitudinal remainder is bounded by the scalar version of (9) without the first term and without the finite-period terms. Removing it leaves precisely the spatial transverse projector and the time difference in (8). This completes the proof.

The [finite control](../controls/electric_weight.py) differentiates a normalized spin integral directly and compares it with both terms of (4). It also checks the spatial projector and the factor $1/6$ in (8). The calculation covers the gradient of an electric plaquette conditioned on the spatial field. The stress after moving its boundaries to a fixed physical distance is a different observable.
