# How strongly a Wilson plaquette excites the soft spatial directions

**Working derivation · Astra 6.3**

**Conditional counterpart.** [The predicted electric energy](electric-weight.md) has the same normalized limiting weights. Its mean squared gradient is one ninth of the magnetic value in the limit.

The [full spatial Hessian count](spatial-spectrum.md) is unweighted. Here we compute the weight with which an **actual magnetic measurement** samples it. A plaquette gives one additional power of the threshold. In particular two regularized inverse moments converge, with the second fixed by the same four-dimensional return integral that enters [the PionGap fluctuation argument](spin-curvature.md).

Use the notation $s^2=3/\beta$, $V=N^4$, $Q$ and $H$ of [the counting estimate](spatial-spectrum.md). For one fixed spatial plaquette $p$ set

$$
     Y_p=\beta(1-\operatorname{Re}\operatorname{tr}U_p/3),\quad
     v_p=s\nabla Y_p,\qquad
     \mu_s(I)=\frac{\mathbb E\|\mathbf1_I(H)v_p\|^2}
                      {\mathbb E\|v_p\|^2} .
$$

Use the spatial-link gradient. The vector is transverse by gauge invariance. The numerator and denominator are averaged separately. This response varies the **observed** links.

Write $\Lambda(k)=4\sum_{j=1}^4\sin^2(k_j/2)$ and $dk_0=d^4k/(2\pi)^4$ on $[-\pi,\pi]^4$. For $x\ge0$, $y=x+s^{2/3}\le1$,

$$
 \boxed{\quad
      \mu_s((-\infty,x])\le C y^3(1+|\log y|),\qquad
      \mu_s\ \Longrightarrow\ \Lambda_{\ast}\negthinspace \left(\frac{\Lambda(k)}8\thinspace dk_0\right).
                   \quad}                                        \tag{1}
$$

The sharper asymptotic in a shrinking window is

$$
         \mu_s((-\infty,x])\sim\frac{x^3}{384\pi^2}
       \qquad\left(x\downarrow0,\quad\frac{s|\log s|}{x^4}\to0\right).
                                                                    \tag{2}
$$

For a positive sequence $\delta_s\to0$ with $s\sqrt{1+|\log s|}=o(\delta_s)$, define $H_\delta$ by raising every eigenvalue below $\delta_s$ to $\delta_s$, including the negative ones. Then

$$
   \boxed{\quad
      \frac{\mathbb E\langle v_p,H_\delta^{-1}v_p\rangle}{\mathbb E\|v_p\|^2}
           \longrightarrow\frac18,\qquad
      \frac{\mathbb E\|H_\delta^{-1}v_p\|^2}{\mathbb E\|v_p\|^2}
           \longrightarrow\frac{c_4}8,\qquad
                       c_4=\int\Lambda(k)^{-1}\thinspace dk_0 .\quad}        \tag{3}
$$

The spectral cutoff in this assertion is essential to the proof. It can be taken below the scale $s^{2/3}$ in (1). The analysis does not assume positivity of the original Hessian.

## 1. The force is a curl

Write $F_p=k(U_p)/s$ in the initial frame of the plaquette. Let $\mathcal C$ be the spatial covariant curl from [spatial spectrum §1](spatial-spectrum.md#1-comparing-the-quadratic-forms), with $\mathcal C_p v=(D_i v_j-D_j v_i)(x)$ for a positive $ij$ face at $x$. Then

$$
                 v_p=\mathcal C_p^{\ast} F_p,\qquad
              \mathbb E\|v_p\|^2=4\thinspace \mathbb E|F_p|^2\to16 .        \tag{4}
$$

Indeed, the two forward bond insertions in the face use the transports $I,T_i$ and the two inverse ones can be transported back by the other side. The two choices differ by $\operatorname{Ad}_{U_p}$, which fixes $F_p$ exactly. The scaled derivative of the negative real trace is the inner product with $F_p$. There are four different bonds, each with isometric transport. The last limit is [the local variance](local-wilson-limit.md#2-uniform-moments).

Put $P=\mathbf1_{(-\infty,x]}(H)$ on the transverse space, extended by zero on the spatial gradients. Denote by $\mathscr L$ the three copies of the full covariant site Laplacian. First we bound

$$
                V^{-1}\mathbb E\operatorname{Tr}(P\mathscr L)
                                                \le C y^3.        \tag{5}
$$

In [spatial spectrum (2)](spatial-spectrum.md#1-comparing-the-quadratic-forms) the term with $H$ is bounded above by $x\operatorname{Tr}P$. The positive covariance costs $C s^2 V$ in expected trace. For the other error use

$$
  \mathbb E|\operatorname{Tr}(P R)|\le
         (\mathbb E\operatorname{Tr}P)^{3/4}
                       (\mathbb E\operatorname{Tr}|R|^4)^{1/4}
                                 \le C V y^{3/2}s .
$$

Here we used the count in (1) of that note. Since $s\le y^{3/2}$, all three terms have the claimed bound. No uniformity of the gradient vector inside the soft spectral space is used.

The elementary square bound $\mathcal C^{\ast}\mathcal C\le2\mathscr L$ follows by bounding each difference of two terms. Thus

$$
          \mathbb E\operatorname{Tr}(\mathcal C_p P\mathcal C_p^{\ast})\le C y^3
$$

at each face by summing first and using translation and spatial permutation symmetry. In (4) restrict first to $|F_p|^2\le K$. There $\|P v_p\|^2$ is at most $K$ times this nonnegative local trace. For the rest use $4|F_p|^2$ and the exponential moment of the chord. Taking $K=C'(1+|\log y|)$ proves the first inequality of (1).

This upper bound also applies, before normalization, to the scaled gradient of $\langle F_p,F_q\rangle$ for two distinct spatial faces with the same basepoint. Such terms occur in the magnetic part of a shear. The leading gradient is $\mathcal C_p^{\ast} F_q+\mathcal C_q^{\ast} F_p$. The remainder has $L^2$ norm $O(s)$ because the derivative of the Lie projection and the holonomy in the return transport differ from their identity values by $O(r(U_p))$ or $O(r(U_q))$. Use the chord moments and the same cutoff on both vectors. Its squared error is absorbed by $y^3$. For example for the $13$ and $23$ faces the full norm stays positive, since three unshared bonds per face contribute $3\mathbb E(|F_p|^2+|F_q|^2)$ to the leading squared norm.

## 2. Passing from the measured Hessian to a finite walk

On the entire bond space put $\widetilde H=H\oplus U L U^{\ast}$ in the transverse and longitudinal decomposition of [spatial spectrum §2](spatial-spectrum.md#2-removing-exactly-one-copy-of-the-site-operator). Then

$$
                 \mathbb E\|\widetilde H-\mathscr L\|_1\le C s V . \tag{6}
$$

Here $\|\cdot\|_ 1$ is trace norm. Indeed (2) there bounds the transverse error by $CsV$ in mean trace norm, by Hölder on the fourth-power estimate. Replacing the transverse compression by $L_\perp$ costs $C s^2 V$. Finally the two gradient arrays in (5) there have bounded operator norms and squared Frobenius distance at most $C s^2 V$ in mean. Factor their difference of squares and apply the trace norm bound by the product of two Frobenius norms. This gives (6).

For a fixed smooth rapidly decreasing function $f$ and $0<x\le1$ we get

$$
 \left|\mathbb E\langle v_p,
       (f(\widetilde H/x)-f(\mathscr L/x))v_p\rangle\right|
                       \le C_f s(1+|\log s|)/x .                  \tag{7}
$$

By Fourier inversion, Duhamel's formula for two unitaries and (6), the mean trace norm of the operator difference is at most $C_f s V/x$. Indeed $\int |t\widehat f(t)|\thinspace dt$ is finite. For any self-adjoint difference $B$, use $\operatorname{Tr}(\mathcal C_p |B|\mathcal C_p^{\ast})$ and the cutoff on $|F_p|^2$ as in §1. Summing these traces over the faces costs at most $\|\mathcal C\|^2\operatorname{Tr}|B|$. The large-field remainder uses $\|B\|\le2\|f\|_\infty$. This proves (7) for real tests, which suffice.

For $t\ge1$ a walk expansion of the second operator gives

$$
 \left|
   \frac{\mathbb E\langle v_p,e^{-t\mathscr L}v_p\rangle}
                   {\mathbb E\|v_p\|^2}
            -\frac18\int\Lambda(k)e^{-t\Lambda(k)}\thinspace dk_0
 \right|\le C s^2(1+t)^4+C\Pr\{\operatorname{Poisson}(8t)\ge N-3\}. \tag{8}
$$

To see this condition on the walk length $n$ and a path. Each component of the gradient has two entries of opposite sign along the corresponding direction. Contributions with matching endpoints contract $F_p$ against its adjoint transport around a closed path of at most $n+2$ steps, including the two face transports in (4). For $n<N-3$ that path lifts without winding and can be reduced by at most $C(n+2)^2$ elementary square moves and cancellations. The $L^4$ norm of the distance of its transport from identity is at most $C s(n+2)^2$ by the chord bound. For an orthogonal transport $O$, the change in $\langle F_p,O F_p\rangle$ from identity is exactly $-\|(O-I)F_p\|^2/2$. Apply Hölder with the fourth moment of $F_p$. There are only a fixed number of possible pairs of face entries. For longer paths use the full unitarity bound and the stated Poisson tail. Averaging the length gives (8).

With the transports removed, the scalar face has Fourier square $|e^{ik_i}-1|^2+|e^{ik_j}-1|^2$. Upon integrating against a function of $\Lambda$ it contributes $\Lambda/2$ by symmetry. Divide by four from (4). The factor $\mathbb E|F_p|^2$ cancels before any approximation of its limiting value. This explains the coefficient $1/8$ and avoids a convergence-rate hypothesis on the local plaquette variance.

## 3. Low windows and the inverse moments

For fixed $t>0$ take $f(u)$ equal to $e^{-tu}$ for $u\ge0$ and cut off smoothly below $-1$. Use (7) at $x=1$ and (8) at fixed time, whose proof works also below time one. The contribution at negative eigenvalues tends to zero by §1. The resulting Laplace transforms give the probability limit in (1). More explicitly one may clip the vanishing negative weight to zero energy, push forward by $z=e^{-\lambda}$ and use polynomial approximation on $[0,1]$. The limiting measure has total mass one and no mass at $z=0$, since $\int\Lambda\thinspace dk_0=8$ and the symbol is bounded.

For (2) use the same test $f$ with arbitrary fixed $t>0$, now at scale $x$ and walk time $t/x$. In the stated regime (7) is $o(x^3)$. The walk error is also $o(x^3)$ since $s^2/x^7\to0$ and the native side is larger than every power of $1/s$. The nonpositive mass costs $O(s^2(1+|\log s|))$. Rescale $k$ by $\sqrt x$. The sine lower bound gives Gaussian domination, and the limiting transform is

$$
     \lim_{s\downarrow0} x^{-3}\int_{\lambda>0} e^{-t\lambda/x}\thinspace d\mu_s
             = \frac18\int_{\mathbb R^4}
                    |q|^2 e^{-t|q|^2}\frac{d^4q}{(2\pi)^4}
             =\frac{1}{64\pi^2 t^3}.
$$

This is the Laplace transform of $z^2\thinspace dz/(128\pi^2)$ on $z\ge0$. For a direct justification of the count through one, first weight the rescaled positive measures by $e^{-z}$. Their masses converge and the integer-shifted transforms give all moments after mapping by $e^{-z}$ into $[0,1]$. Undo the weighting on $[0,1]$ in the original $z$ variable using the absence of an endpoint atom in the limit. Integration gives (2).

Finally put $a_{\ast}=s^{2/3}$. The contribution from $\lambda\le a_{\ast}$ to the second inverse moment with floor $\delta_s$ is bounded by $C s^2(1+|\log s|)/\delta_s^2=o(1)$. On $a_{\ast}<\lambda\le\epsilon$ split into dyadic bands. Equation (1) bounds their summed contribution by $C\epsilon(1+|\log\epsilon|)$. The first inverse moment is easier by the same comparison. On the remaining interval use the weak limit in (1) and then let $\epsilon$ decrease to zero. This proves (3). The [finite check](../controls/magnetic_weight.py) compares the walk, Fourier normalization, and derivatives on actual noncommuting link arrays.

**Open step.** The extra power in (1) uses the local magnetic curl. To follow the displacement measurement one would need a bound relative to the norm **after** conditioning for many physical layers, including the electric part of the stress. The regularized response of a single bare plaquette does not furnish that bound.
