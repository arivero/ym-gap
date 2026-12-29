# A PionGap fluctuation bound for the Wilson temporal spins

**Working derivation · Astra 6.3**

**Extension.** [The empirical estimates on growing patches](spin-patches.md) prove the same lower bound simultaneously for all directions on polynomially many cubes with negligible exceptional probability. They also give (9) with an additive error for positive times in the indicated conditional evolution.

The [PionGap mass calculation (M1), (M4)–(M6)][pion] extracts a positive constant from fluctuations on a fixed patch and then increases the patch. We can do this for the actual [Wilson spin system of one temporal layer](temporal-spin.md#1-the-conditional-spin-law-and-its-lower-bound). The two numerical contributions come from the electric curvature and the magnetic field of a connection midway between the two slices. The resulting coefficient uses the **four-dimensional** return integral of the pion calculation. Here it is a lower bound for a conditional curvature form, with a stated moment hypothesis on the tangent.

Write $V_y$ for the upward temporal links, $A_{yz},B_{yz}$ for the two spatial connections and $s^2=3/\beta$ as in [the local limit](local-wilson-limit.md). Tangents $w_y$ are in left-variation coordinates $\dot V_y=w_y V_y$ with metric $-\operatorname{tr}(XY)$. They may depend on the entire field. Define

$$
      \mathcal K(w)=\mathbb E\left[\tfrac32\sum_y |w_y|^2+
                                     \nabla_V^2 S(w,w)\right],\qquad
          c_4=\int_{[-\pi,\pi]^4}
                    \frac{d^4k}{(2\pi)^4}\frac1{4\sum_i\sin^2(k_i/2)} .
$$

**Metric correction, 29 December 2026.** The previous calculation used $3I$ for the Ricci tensor. For the bi-invariant metric $g(X,Y)=-\operatorname{tr}(XY)$ and an orthonormal basis $T_a$, the sectional curvature formula gives

$$
 \operatorname{Ric}(X,X)=\tfrac14\sum_a\|[T_a,X]\|^2
       =-\tfrac14 B(X,X)=\tfrac32\|X\|^2,
$$

since the Killing form of $\mathfrak{su}(3)$ is $B(X,Y)=6\operatorname{tr}(XY)$. The product metric contributes this term once per temporal link. The electric and magnetic estimates below are unchanged. The resulting conditional rate bound in (9), [the patch estimate](spin-patches.md) and [the center-invariant estimate](spin-loss.md) decreases by $3/2$ and remains positive. The [convex region argument](spin-chamber.md) already gives the same positive margin by a separate calculation in real coordinates.

All expectations use the original probability, also over the spatial slices. In particular we impose no pointwise lower curvature bound at arbitrary exteriors.

Suppose along the fine Wilson histories

$$
       \sum_y\mathbb E |w_y|^2=1,\qquad
           \sum_y\big(\mathbb E|w_y|^{2+\delta}\big)^{2/(2+\delta)}
                                   \le C_\delta<\infty             \tag{1}
$$

for some fixed $\delta>0$. The sites and the fields can change with the cutoff and period. Then

$$
        \boxed{\quad \liminf \mathcal K(w)\ge 12c_4-\tfrac32
                                      =0.3592\ldots .\quad}        \tag{2}
$$

Condition (1) allows spatial concentration, including support at a single site. It restricts concentration in **probability**. We use no independence between $w$ and the links. The same assertion holds on all temporal layers together, with the normalization and moment sum over all their sites, since the temporal Hessian has no interaction between different layers.

## 1. Completing the square before averaging

With $W_{yz}=A_{yz}V_zB_{yz}^{-1}V_y^{-1}$ and $k$ the Lie projection as in the local calculation, introduce the spatial transports

$$
            C_{yz}=e^{-k(W_{yz})/2}A_{yz},
       \quad (D_C w)_{yz}=\operatorname{Ad}_{C_{yz}}w_z-w_y,
       \quad E_{yz}=s^{-1}k(W_{yz}).
$$

Use the positive spatial orientations in the bond sum. This choice of $C$ is an exact group element and reverses by inversion. The expansion at the identity has linear spatial potential halfway between $A$ and the connection $V_y B_{yz} V_z^{-1}$.

Put $u=\operatorname{Ad}_A w_z$, $v=w_y$, $d=u-v$. The bond contribution to $s^2\nabla_V^2 S(w,w)$ is exactly

$$
         -\operatorname{Re}\operatorname{tr}(d^2 W)
                                -\langle d,[k(W),v]\rangle .
$$

Indeed the second derivative of $\operatorname{Re}\operatorname{tr}(e^{tu}W e^{-tv})$ uses $u^2+v^2-2vu=d^2+[u,v]$. The first term with the minus sign differs from $|d|^2$ by $O(r(W)^2 |d|^2)$, using the Hermitian part of $W-I$. In the second term $[u,v]=[d,v]$ and invariance fixes the sign. Expanding $\operatorname{Ad}_{C}w_z$ gives, with a fixed constant also on the compact remainder of the group,

$$
  s^2\nabla_V^2 S\big|_{yz}
       = |D_C w|^2-\tfrac14|[k(W),v]|^2
               +O\negthinspace \left(r^2 |D_C w| (|u|+|v|)
                                    +r^3(|u|^2+|v|^2)\right).
$$

Here and below $r=r(W)$. For instance the term linear in $d$ and $[k(W),d]$ in the squared norm vanishes by skew symmetry. Apply Young's inequality with coefficient $s^{1/2}$ to the mixed error. The remaining costs after division by $s^2$ are bounded in expectation by $C_\delta(s^{3/2}+s)$ summed over all bonds. This uses (1) and the uniform moments of $r/s$ from [local Wilson (4)](local-wilson-limit.md#2-uniform-moments). Thus

$$
       \mathcal K(w)\ge \tfrac32+(1-o(1))s^{-2}\mathbb E\|D_C w\|^2
                     -\tfrac14\sum_{\langle yz\rangle}
                                \mathbb E |[E_{yz},w_y]|^2-o(1).  \tag{3}
$$

The negative term is bounded by the same moment comparison without a small factor. Along any subsequence with the left side bounded above we therefore have $\mathbb E\|D_C w\|^2=O(s^2)$. It suffices to prove (2) along such subsequences.

## 2. A slowly varying tangent on a fixed patch

Use all translates of a fixed cube of $l^3$ spatial sites. For each translate choose its root $o$ and the ordered bottom tree frame. Transform the top frame using the actual temporal links so the connecting links are identity on the patch. This is a fixed change of coordinates at a sampled field for evaluation of the quadratic form, with no derivative of the choice of gauge. In this frame every fixed spatial link on either slice differs from identity by $O_l(s)$ in all fixed moments, by the plaquette bound and the fixed tree loops. In particular the potentials

$$
                       a_e=s^{-1} k(C_e)
$$

are bounded in every fixed moment. Write the transported $w$ in this frame.

For each fixed offset $r$ in the cube,

$$
               \sum_o \mathbb E |w_{o+r}-w_o|^2=O_l(s^2).          \tag{4}
$$

Telescope along a fixed path through the patch. The covariant differences have the bound following (3), counted with fixed multiplicity, and the frame comparison terms cost $C_l s^2$ by Hölder and (1). At this fixed $l$ we can multiply these differences by any one of the local arrays $a,E$, or finite fixed-degree polynomials in the scaled curvature, with error still tending to zero in the same square sum. Indeed interpolate the site $L^2$ norm with the $L^{2+\delta}$ norm to a slightly higher exponent than two, sum the squared interpolation inequality by Hölder in $o$, then use the higher moments of the local arrays. This controls the possible dependence of the tangent on the local fluctuations.

Consequently on all the internal bonds of each fixed patch, in the sum of squared errors over its translates,

$$
       s^{-1}D_Cw
                =s^{-1} d_{\rm sp}w+[a,w_o]+o_{L^2}(1) .          \tag{5}
$$

The first-order approximation uses the bounded scaled moments and (4). Here $d_{\rm sp}$ is the additive spatial derivative. Taking the additive curl of the midpoint connection in the same frame gives

$$
          d_{\rm sp} a =
                      \tfrac12(F^{(0)}_{\rm sp}+F^{(1)}_{\rm sp})
                                    +o_{L^p}(1)                   \tag{6}
$$

for every fixed finite $p$, at fixed $l$. The $F$'s are the spatial curvatures of the two consecutive layers in this common frame. In fact $W=A B^{-1}$ in this gauge and the linear coefficient of $C$ is the arithmetic mean. All relevant group Taylor errors after scaling are $O_l(s)$ in moments. Changes between the fixed paths here and the frames of [local Wilson (1)](local-wilson-limit.md) likewise use loops with this bound.

## 3. Evaluating the electric subtraction

In the negative term of (3) average over the $l^3$ positions of the starting site in a translated cube. Include the outward bonds with a one-link collar. By (4) and its weighted version one may replace $w_y$ by $w_o$ there at error $o(1)$ for every fixed $l$. Thus it is the average, tested on $w_o$, of the matrix

$$
             H_l=\frac1{l^3}\sum_{y\in Q_l,i=1,2,3}
                     \operatorname{ad}_{E_{y,i}}^{\ast}
                       \operatorname{ad}_{E_{y,i}} .
$$

For each fixed $l$ its moments tend to the corresponding moments in the Gaussian law (1) of the local calculation. In that law each bond has eight color coordinates of variance $1/2$. Consequently

$$
                         \mathbb E_{\rm Gauss} H_l=9 I_8
$$

using $\sum_a L_a^{\ast}L_a=6I_8$ for $L_a=\operatorname{ad}_{T_a}$. The matrix average converges to $9 I_8$ in every fixed finite moment as $l\to\infty$. Indeed the spatial cross covariances of the underlying Gaussian fields vanish at infinity by the bounded Fourier multiplier in (1). Gaussian pairings give vanishing covariance of the centered quadratic expressions. The variance of the cube average goes to zero, and higher moments are bounded by convexity.

To apply this to $w_o$, the error is bounded by

$$
        \sup_o\big\|\|H_l(o)-9 I_8\|\big\|_{(2+\delta)/\delta}
                           \sum_o \|w_o\|_{2+\delta}^2 .
$$

The first factor has the same value at each root by translation, with no conditioning on $w$. The second is bounded by (1). Taking first the fine limit and then increasing the fixed patch proves

$$
                   \tfrac14\sum_{\langle yz\rangle}
                         \mathbb E |[E_{yz},w_y]|^2\to 9/4 .       \tag{7}
$$

The Ricci term and the electric subtraction together give $3/2-9/4=-3/4$. The magnetic lower bound in §4 is essential for positivity. The replacement by a local average is valid because a field that could cancel the Ricci term must first meet (4).

## 4. The magnetic part which a gradient cannot remove

We give a lower estimate for the spatial term in (3). For fixed $n$ on the unbounded spatial lattice put

$$
           P=I-\Delta_{\rm sp}/12,\qquad
           G_n=\tfrac1{12}\sum_{j=0}^{n-1}P^j,\qquad
           Q_n=d_{\rm sp}^{\ast}G_n d_{\rm sp}
$$

on one-forms, with the appropriate form degree for each factor. This is a contraction. In Fourier coordinates it is the projection onto the two transverse directions times $1-(1-\widehat\Delta_{\rm sp}/12)^n$. It has range at most $n+2$ and kills additive gradients.

Extend the left side in (5) by zero from the internal bonds of each cube. Apply $Q_n$ and keep only sites a distance larger than $n+3$ from the boundary. On these sites the additive gradient drops out exactly, and (6) gives the remaining term

$$
            [Y^{(n)},w_o],\qquad
        Y^{(n)}=d_{\rm sp}^{\ast} G_n
                   \tfrac12(F^{(0)}_{\rm sp}+F^{(1)}_{\rm sp})
$$

up to a vanishing square-summed error at fixed $l,n$. The replacement after applying the operator uses the finite stencil and the moment hypothesis. The sum of the **original** internal bond energies over translated cubes divided by $l^3$ is at most the full bond energy. Thus summing the transverse estimate over those same cubes gives a lower bound. Keep the factor from omitting the boundary strip until $l$ increases. Applying the same spatial averaging as in §3 to $Y^{(n)}$, at fixed $n$ as $l\to\infty$, yields

$$
   \liminf s^{-2}\mathbb E\|D_C w\|^2
       \ge 6\int_{[-\pi,\pi]^4}
            \frac{2(1-p_4^2/4)}{\sum_\mu p_\mu^2}
                   \big[1-(1-\widehat\Delta_{\rm sp}/12)^n\big]^2
                                                       \frac{d^4k}{(2\pi)^4}.
                                                                    \tag{8}
$$

Here $p_\mu=2\sin(k_\mu/2)$. For clarity, the covariance of the Gaussian curl is that of $d A$ with potential multiplier $I/\sum_\mu p_\mu^2$ per color. This follows by multiplication of the symbols in [local Wilson (1)](local-wilson-limit.md). On spatial faces only the three spatial components enter, of which the transverse projection retains two. The time average has squared multiplier $|(1+e^{ik_4})/2|^2=1-p_4^2/4$. The color contraction gives the factor six. This calculation uses the actual adjacent-time covariance. Averaging the energies of two unrelated spatial samples would give a different result.

Finally let $n\to\infty$. The integrand converges away from the zero spatial mode and is bounded by an integrable multiple of the four-dimensional Green multiplier. Symmetry gives $\int p_4^2/(\sum p_\mu^2)=1/4$ in normalized measure. Thus (8) gives $6(2c_4-1/8)$. Combining (3), (7) and (8) yields

$$
                        \frac32-\frac94 +6(2c_4-1/8)=12c_4-\frac32
$$

as claimed. The order of the three operations is the fine limit, increasing the averaging cube, and increasing the finite Green stencil. All estimates on the actual tangent in §2 were made before either of the last two operations.

## 5. A positive estimate for conditional redraws

Let $A_V$ be the sum of the positive Wilson diffusions on the chosen temporal links with all the spatial links fixed. For smooth scalar $f$ let $w=d_V f/\|d_V f\|_2$ with nonzero denominator. The integrated Bochner identity for the conditional density proportional to $e^{-S}$ gives

$$
 \frac{\|A_V f\|_2^2}{\|d_V f\|_2^2}
   =\frac{\|\nabla_V^2 f\|_2^2}{\|d_V f\|_2^2}+\mathcal K(w).
$$

If (1) holds along the sequence, (2) therefore gives

$$
             \liminf\frac{\|A_V f\|_2^2}{\|d_V f\|_2^2}
                                             \ge12c_4-\tfrac32 .   \tag{9}
$$

The covariant second derivative square in that identity is nonnegative. For example, take any sequence of centered conditional readings $g$ and solve $A_V f=g$ on their conditional mean-zero fibres. If the normalized solution gradients obey (1), then

$$
            \limsup
             \frac{\langle g,A_V^{-1}g\rangle}{\|g\|^2}
                                      \le(12c_4-\tfrac32)^{-1}.
$$

By duality this also bounds the conditional Poincaré quotient on such readings in the form domain. On a finite torus with positive smooth density the fibre inverse exists on the orthogonal complement of the conditional constants. The implication uses the normalized directions of the solution, not only those of its source.

These are estimates on the spin motion with spatial links held fixed. The variation of the mean on the spatial links still enters the [original moving loss](charge-through-seam.md#5-the-exact-moving-loss). The unresolved work is to control the moment condition for the needed conditional directions and propagate a lower estimate through the moving prediction. No identification of the return integral with a physical particle mass was made.

[pion]: https://github.com/arivero/piongap/blob/1f33aa8057d54252f1672ebddbc41d43b553d0cf/papers/pion-range/paper.md#the-local-fluctuation-estimate
