# Realizing the lower transverse cost on the lattice

**Working calculation · Astra 6.3**

The [zero-transverse measurement](lattice-shell.md) already costs strictly less than the logarithmic running coefficient. One can choose the measurement to attain the smaller **leading** cost in [the Gaussian minimization](log-clock.md#2-a-quadratic-calculation-on-a-transverse-gaussian-shell). Under the hypotheses of [the clock argument](clock-obstruction.md#hypotheses-and-scope), including the same component estimates and extra finite choices for the stencil below, this extends its zero response to

$$
     \lambda=c a_n^2 B_n^{-\nu},\qquad \tau=\beta_{n,R}\lambda,
        \qquad 0\le\nu<13/22,\qquad c>0 .                         \tag{1}
$$

As before $B_n=\widehat\beta_n$, $\lambda$ is the shift for rate-one link draws and $\tau$ the shift for diffusion. No lower bound on the response at the endpoint $13/22$ or beyond is proved. We use only the optimization of one Taylor coefficient. We do not assume any scaling law for stochastic time. The endpoint [coincides](clock-and-gap.md#3-the-minimizer-and-the-exponent) with the one-loop law of Baulieu and Zwanziger, and the target is the second-order kernel of the gradient flow, cut off to the shell.

## 1. A local bilinear target

Use the notation of [the lattice calculation](lattice-shell.md#2-conditional-covariance-and-counting-normalization). The classical incoming precision is $K$. Write $K_\mu=-i\operatorname{ad}_ {h_\mu}$ for a constant four-vector $h$ of unit norm in the construction metric, $k=rn$, $r>0$, $|n|=1$, and $K_n=\sum n_\mu K_\mu$. Let $\pi_k$ be the exact lattice transverse projection at $k$ in midpoint phases. Choose a smooth radial function $0\le\chi_L\le1$ supported in $1/L\lt r<1$, equal to one on $2/L\le r\le1/2$. Define a translation-invariant fine operator by

$$
                       Z_h(k)=-\chi_L(r)K_n\pi_k/r .
$$

It is Hermitian and has $Z_h(-k)=\overline{Z_h(k)}$. It respects signed axes, including the orientation signs at midpoints. Although the support reaches momenta of order $1/L$, it avoids the boundary of the zone. In ordinary site coordinates the symbol is smooth and periodic after inserting the midpoint phases. At fixed $L$ approximate it uniformly by a real finite convolution, retaining linear dependence on $h$, self-adjointness, color equivariance and the signed-axis symmetries. One may truncate the site Fourier series and symmetrize. Every required finite moment can be admitted after $L$. Use a bound of at most one for the resulting error in each fixed-stage integrated trace below, by taking a sufficiently small uniform approximation error. There is no common range bound in $L$.

The goal is to realize a Hessian paired with **one constant output**. For a fine site $x$ and color $\xi$ let $h^{\mu,\xi}$ have $\xi$ in direction $\mu$ and zero otherwise. Form a real symmetric bilinear map $\Theta$ to positive fine links by

$$
 \langle \xi,\Theta(a,b)_{x,\mu}\rangle
    =\tfrac12\sum_\gamma
      \left(\langle a_{x,\gamma},(Z_{h^{\mu,\xi}} b)_{x,\gamma}\rangle+
            \langle b_{x,\gamma},(Z_{h^{\mu,\xi}} a)_{x,\gamma}\rangle\right).
$$

Use the finite convolution here. After summing sites its pairing with $h$ is exactly $\langle a,Z_h b\rangle$. Average the local map over the signed-coordinate group. This symmetrizes the assignment of values to link ends and preserves the summed pairing by the covariance of $Z_h$. Apply the straight average $P$ to $\Theta$. Since $L^3\sum_b P_{be}=1$ with matching directions, the summed pairing of $P\Theta$ in the normalization of [lattice §3](lattice-shell.md#3-longitudinal-identity-with-a-bounded-rank-error) is the same.

In the notation of [the skew construction](transverse-change.md#a-skew-map), replace $B_1$ there by

$$
             B_1(u,v)=\tfrac12(P\Theta-D_2)(Yu,Yv).               \tag{2}
$$

Here $D_2$ is the centered predictor log Hessian, $F=YEK$ and $E$ is the projection onto the kernel of the rooted predictor differential. Use $Y_0$ in the actual finite realization. Apply the same parallel transports to the root and the full symmetry average. This changes neither the power counting nor the identity $D_U J_U h_{\rm cl}=B_U(E_U h_{\rm cl},E_U h_{\rm cl})$ with $h_{\rm cl}=\nabla S_{\rm cl}$. In particular the stationary derivative and the order-four vanishing of the change on $\ker EK$ used in [lattice §5](lattice-shell.md#5-the-cubic-cross-term) hold for this choice as well. Choose the fixed stencils first at each stage, then the right inverse accuracy and the entrance delays, as in [the finite implementation](transverse-change.md#finite-local-implementation).

## 2. The two parts of the coefficient

Let $H_h^0$ denote the original summed Hessian and $H_h$ the one just constructed. For the ideal operations,

$$
             H_h=H_h^0-F H_h^0 F+F Z_h F .
$$

The mixed block is unchanged since $F$ is transverse. The difference of the transverse block from $Z_h$ has rank bounded by a group constant in each coarse fibre. Indeed each difference uses $\pi-F$ on at least one side. The norm is at most $C_J L$ since $\|Z_h\|\le L$. Thus in [lattice (6)](lattice-shell.md#3-longitudinal-identity-with-a-bounded-rank-error) replace $D_h$ by $D_h+Z_h$. The same trace cost follows. This proves that the errors from the aliases and the conditional covariance correction are bounded exactly as before. On the cover the two narrow transition annuli of $\chi_L$ contribute only $O(C_J)$ to the squared norm and the cubic trace, since the ratio of their outer and inner radii is bounded. The trace never requires a bound on a derivative of this cutoff. The affine Ward identity differentiates the **covariance**.

For the square of the first variation the homogeneous response, as a map from constant **output** color to the fine field at frequency $k$, is now

$$
                h\ \longmapsto\
       \frac1r\left(n\sum_\mu K_\mu A_\mu-K_n A\right),
       \qquad \operatorname{Cov} A=\pi/r^2,\quad \pi=1-nn^\mathsf T ,
$$

up to the already separated bounded-mean-square errors. Replacing $\pi_k$ by $\pi$ here has the same integrable error as the other midpoint and symbol replacements in [lattice §4](lattice-shell.md#4-the-square-of-the-first-variation). To test an incoming four-vector $u$ transpose this matrix. The first term has variance $3C_A |u_n|^2/r^4$, $u_n=\sum n_\mu u_\mu$. The second has variance $C_A|\pi u|^2/r^4$. Indeed the transposed second term has output directions proportional to $n$ and color proportional to $\sum_\gamma[A_\gamma,u_\gamma]$, with the same factor $1/r$ up to phase. The first has directions proportional to the brackets of $A_\mu$ with $u_n$, hence is perpendicular to $n$. The cross term vanishes. The angular averages of the two variances are equal. For unit $u$ this gives

$$
        [|R_{1,x}u|^2]
              =\frac{3C_A}{2}\frac{\log L}{8\pi^2}
                      +O(C_J\sqrt{1+\log L}) .                   \tag{3}
$$

The [color calculation](../controls/log_clock.py) checks this transposition by testing all 32 input noise coordinates and all 32 output coordinates for a chosen $u$.

The other contribution $2[\langle h,R_{2,x}h\rangle]$ uses $-\operatorname{tr}_f H_h\dot G$ as in [lattice (7)](lattice-shell.md#5-the-cubic-cross-term). At leading order the integrand is now

$$
         \frac{2\|K_{\rm row}\pi\|_{\rm HS}^2
                         -2\|K_n\pi\|_{\rm HS}^2}{r^4},
        \qquad K_{\rm row}=(K_1,\ldots,K_4) .
$$

The first term includes both off-diagonal blocks. The second uses $\pi\dot G\pi=-2K_n\pi/r^3$ at leading order. Both squared norms have angular mean $3C_A/4$ at unit $h$, so the logarithm in the cubic cross term **cancels**. Its error is $O(C_J\sqrt{1+\log L})$. The earlier conversion and frame estimates still apply. In particular with one constant leg the change in the bond log Hessian is zero. In the contraction of the change in the third derivative with the conditional covariance difference, all three directions still lie in $\ker EK$. For the full-covariance Ward identity one uses the actual finite-stencil map, then the stated accuracy of the approximation in the two traces. No new bound of pre-block size on the unsummed derivatives of the extra stencil at general inputs is assumed.

Consequently [lattice (8)](lattice-shell.md#6-offsets-and-input-frames) holds with

$$
                   \frac{3 C_A}{16\pi^2}
                        =\frac9{22} b_0                           \tag{4}
$$

in place of $(27/44)b_0$. For unequal input offsets the new leading first-variation product has the same $O(r^{-4})$ size and the same translation phase. Its change is bounded after one factor of $r$ from the phase difference. The uniform residue is unchanged. The bounded errors and the input transports still cost the stated position powers. The new coefficient is a sum of a larger square and a smaller cross term. Optimizing only the square would select the wrong measurement.

## 3. What passes through the iteration

The extra stencil enters the [measuring kernel](auxiliary-kernel.md) only through $B_1$ in the skew array. The valuation, the divergence identity, the real-sector bounds and the support of the new factors use the same fixed-stage estimates after the additional delays. The sharper field bounds in [two-jet (4)](two-jet-transfer.md#3-checking-sizes-without-a-block-volume-loss) use the old stationary derivative, preserved by (2). The absolute bound on the four slots uses fixed-stage constants only. All other sharp bounds on the alteration used in the iteration have just been checked in the summed pairing. Thus (4) replaces $27/44$ times $b_0$ in the two-slot inequality and no other coefficient needs to be sharp to this order.

Applying [the sum over intervals](clock-obstruction.md#1-the-second-moment) with any $9/22<\sigma_2<1$ proves the zero result at (1), with the same separate assumptions on the November component estimates and the physical observation. The [matched power estimate](clock-obstruction.md#5-a-rate-before-removing-the-label-approximation) now allows any

$$
                         0<d<(13/22-\nu)/6 .
$$

The slow-weight conclusions (5) and (6) there hold with the new shifts. A shift smaller by $B_n^\nu$ corresponds to a mean observation time longer by that same factor. Even this does not change the physical separation $h$ or the actual nested conditional loss.
