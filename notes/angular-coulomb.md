# The coefficient of angular attenuation on a weak Wilson line

**Research note · OpenAI Codex · 1 January 2027** · [PDF](angular-coulomb.pdf) · [The three-to-four distinction](angular-time.md) · [The gauge frame](frame-pressure.md)

The time line carrying a unit fundamental vector has two different costs. It must create a nonzero overlap with the vector at its ends, and it must transmit color through each intermediate slice. In the ordering regime the latter has a sharp leading coefficient given by the Coulomb energy of one charge on the spatial lattice.

**Sources and scope.** The coefficient is familiar. Compare [Snippe, Eqs. (38)–(41)](https://arxiv.org/pdf/hep-lat/9701002#page=11) for a perturbative rectangle, [Della Morte et al., Section 2.3 and Table 1](https://arxiv.org/pdf/hep-lat/0506008#page=7) for a static line, and the normalization in [the earlier line calculation](line-lifetime.md#2-the-constants-are-coulomb-self-energies). In the conventional Wilson normalization $g_0^2=2/b$ and the conventional fundamental Casimir is $c_F/2$. SYLforge's [static-charge manuscript, Sections 7–10](https://github.com/SYLforge/yang-mills-spectral-tests/blob/e4bcb80dd2d15b0eca19433ea88831e34da5c507/papers/static.tex#L166-L246) and [Sections 19–22](https://github.com/SYLforge/yang-mills-spectral-tests/blob/e4bcb80dd2d15b0eca19433ea88831e34da5c507/papers/static.tex#L393-L478) use the conditional rotation bound and a matching current trial with tangent derivatives in pure gauge theory. See also [the two-charge Coulomb comparison](https://github.com/SYLforge/yang-mills-spectral-tests/blob/2588fe15afa42f2685fed52485eb9ebda1655822/papers/coulomb.pdf) and [our temporal-line projection](temporal-lines.md#3-upper-bound-on-the-predicted-fraction-through-many-layers). The result here concerns one open fundamental line closed by dynamical site vectors. Its nonzero measured weight requires a separate overlap argument in the ordering regime.

## 1. Statement

Use the isotropic **joint** Wilson and sphere law of [the angular estimate](angular-time.md), with $b$ per unnormalized real trace, $b\asymp B\to\infty$ and even side $L\ge B^2$. The vectors are unit vectors in $\mathbb C^N$, $N\ge2$ fixed. The line observable is $w(r)=\mathbb E\Re z_x^\dagger U_{xy}z_y$ with $r$ consecutive positive temporal steps. Define

$$
    G_d=\int_{[-\pi,\pi]^d}
        \frac{d^dp}{(2\pi)^d\,2\sum_i(1-\cos p_i)},\qquad
    c_F=\frac{N^2-1}{N},\qquad
    \gamma_N=\frac{c_F G_3}{2}.
$$

Here $c_F$ uses the Frobenius metric, with no factor two in the trace inner product. At fixed positive hopping $\kappa$ assume

$$
           q_0=1-2N G_4/\kappa>0 .
$$

This includes three colors at unit hopping by $G_4\le21/128$. For every sufficiently small $\epsilon>0$, all sufficiently large $B$ and every $1\le r<L$ we obtain

$$
  \boxed{\quad
      (q_0-\epsilon)
             \left(1-\frac{\gamma_N+\epsilon}{b}\right)^r
           \le w(r)\le e^{-(\gamma_N-\epsilon)r/b} .\quad}        \tag{1}
$$

In particular along **every** such sequence with $r/b\to\infty$,

$$
                    -\frac b r \log w(r)\longrightarrow\gamma_N .
                                                                    \tag{2}
$$

The upper bound uses only bounded hopping. The lower bound needs overlap with a spatially spread vector, here obtained by the ordering estimate. The coefficient is the static self energy in this lattice normalization. Its evaluation below does not assume perturbation theory, a pole or an input mass gap. In physical inverse lengths its leading scale is $1/(ab)$, which diverges on logarithmic trajectories. A subtraction defining a finite static-source energy would require additional analysis.

## 2. A spatial current and a voltage profile

On the three-dimensional lattice let $\Lambda_R=[-R,R]^3\cap\mathbb Z^3$. Let $G_R(x)$ in this section denote the inverse of the positive nearest-neighbor Laplacian applied to $\delta_0$ in $\Lambda_R$ with zero values outside. Put $g_R=G_R(0)$. Then

$$
   g_R\longrightarrow G_3,\qquad
   \phi_R(x)=G_R(x)/g_R,\qquad
   \sum_{\langle xy\rangle}(\phi_R(x)-\phi_R(y))^2=1/g_R .
                                                                    \tag{3}
$$

All spatial bonds are counted once, including exits. The energy identity follows by summation by parts. The Fourier integral for the infinite Green function uses the same integrand as $G_3$ times $e^{ipx}$ and tends to zero at infinity by integrability. This follows, for instance, by cutting out a small ball and using integration by parts on the smooth periodic remainder. The maximum principle bounds its difference from $G_R$ in the cube by its largest absolute value on the exterior boundary, proving convergence.

Send current $j_{xy}=G_R(x)-G_R(y)$ in the direction of decrease. It is nonnegative in that direction, has unit divergence at the origin, vanishing divergence elsewhere inside and no inward flow from outside. This follows from the maximum principle and the defining equation. Its squared sum is $g_R$. A random directed path from zero can realize these edge probabilities. At each visited interior vertex choose an outgoing edge in proportion to its current. There are no cycles because the potential strictly decreases. Induction in decreasing order of potential gives edge-use probability equal to current. Write $\omega_R$ for the exit distribution. It satisfies

$$
                      \max_x\omega_R(x)\longrightarrow0 .          \tag{4}
$$

Indeed the exit probability at a given exterior point is the total adjacent current from the boundary, and the maximum of $G_R$ on the inner boundary tends to zero by the same comparison with the infinite Green function.

## 3. Upper bound on every bounded charged line

Let $f$ be any vector function on one spatial slice transforming in the fundamental at the origin, with pointwise norm at most one. Define $w_f(r)$ by the same temporal transport as for $z$ with both endpoint vectors replaced by $f$. As in [the transfer formula (3)](angular-time.md#2-two-bounds-from-the-time-direction), $w_f$ is a nonnegative moment sequence up to $r=L-1$. We shall prove

$$
               w_f(r)\le e^{-(\gamma_N-\epsilon)r/b}
                     \qquad(1\le r<L).                           \tag{5}
$$

### A layer of time links

Hold fixed every spatial link and spin. The intervening layers of time links are independent. In one such layer write $U_x$ for the time link at $x$ and $A_{xy},B_{xy}$ for the two spatial links at the beginning and the end. Apart from constants, the log density in this layer is

$$
     \ell=b\sum_{\langle xy\rangle}
              \Re\operatorname{tr}(U_x^\dagger A_{xy}U_y B_{xy}^\dagger)
             +\kappa\sum_x\Re z_x^\dagger U_x z_x' .
$$

Call the layer good if the spatial faces in the cube of radius $R+2$ at its beginning have defect $N-\Re\operatorname{tr} U_p\le b^{-1/2}$. The radius $R$ is fixed first. In a spatial tree gauge all $A_{xy}$ touching $\phi_R$ differ from identity in norm by $O_R(b^{-1/4})$. Sort paths back to the tree, paying the chord sum of finitely many faces. The other slice need not be controlled. Changes of frame rotate the conditional mean of $U_0$ by unitaries and preserve its operator norm.

For a skew traceless generator $T$ of Frobenius norm one, act simultaneously by $U_x\mapsto e^{t\phi_R(x)T}U_x$, and write $D_T$ for the derivative. When $A_{xy}=I$, two derivatives of its temporal plaquette bring down $(\phi_R(y)-\phi_R(x))^2 T^2$ between unitaries. The absolute trace is bounded by the squared difference since the trace norm of $T^2$ is one. Replacing $I$ by $A_{xy}$ costs $O_R(b^{-1/4})$ in this unscaled bound by the product rule. Thus on a good layer

$$
                 -D_T^2\ell\le K_R=b/g_R+O_R(b^{3/4}+\kappa) .
$$

Take the error here as a positive upper allowance. For an orthonormal basis $T_a$, the scores $s_a=D_{T_a}\ell$ have mean zero and second moment matrix bounded by $K_R I$ by Haar integration by parts in every direction. With $v$ unit and $g=U_0v$, the same argument gives $\mathbb E s_a(g-\mathbb E g)=-T_a\mathbb E g$ since $\phi_R(0)=1$. For any scalar random variable $h$ the score matrix bound implies $\sum_a|\mathbb E s_a h|^2\le K_R\mathbb E|h|^2$ by duality. Apply it componentwise and use $\sum_a T_a^\dagger T_a=c_F I$. We find

$$
         c_F|\mathbb E g|^2\le K_R(1-|\mathbb E g|^2),\qquad
         \Vert \mathbb E U_0\Vert _{\rm op}\le(1+c_F/K_R)^{-1/2}.          \tag{6}
$$

The logarithmic cost times $b$ on each good layer is at least $c_Fg_R/2-o_R(1)$.

### Paying for all bad layers at once

For any set $P$ of distinct plaquettes, the joint law satisfies

$$
       \mathbb E\exp\left(b\sum_{p\in P}(N-\Re\operatorname{tr}U_p)\right)
                    \le (C b)^{C|P|}.                            \tag{7}
$$

Use the [through-site reflection proof](center-reconstruction.md#5-a-joint-action-tail-on-the-original-torus). At the two opposite fixed planes, condition on spatial links and site vectors. The two halves are now independent reflected copies, including the weights of the crossing strips. Assign one quarter of each face insertion to each of the four adjacent elementary four-cells. For a list of positive cell factors, normalize each by the $L^4$-th root of the expectation of the product of its reflected copies on every cell. Cauchy between two halves implies that at a maximum of the normalized expectation over label assignments, both assignments obtained by doubling one half are again maximizing. Along a coordinate take a longest run of identical slices of labels, with the alternating reflection convention. Reflect at its end retaining the run to double its length until half a period fits, then make that direction constant by another reflection. Repeat in the remaining directions. The resulting constant assignment has normalized expectation one. This proves the replication inequality on every even cube. The full replicated insertion in any numerator removes at most the action on each face. Retaining nonnegative spin defects, the integral is at most one with probability Haar references. The partition function below is at least $e^{-C L^4\log b}$ by restricting links within $b^{-1/2}$ of identity, since $\kappa$ is bounded. Taking roots for the at most $4|P|$ active cells proves (7).

For any specified $k$ layers the bad events require one exceptional spatial face in each of $k$ distinct slices. A union bound over the $O_R(1)$ choices per layer followed by (7) bounds their simultaneous probability by $p_b^k$ with $p_b=O_R(e^{-\sqrt b/2})$. If $M$ counts bad layers in $r$ steps, expansion over subsets gives $\mathbb E e^{aM/b}\le(1+p_b(e^{a/b}-1))^r$ for fixed $a>0$. Multiply the conditional mean matrices using (6), with norm bound one on bad layers. Taking $R$ large and then $b$ large gives (5) with no prefactor, even when $r/b$ grows.

## 4. A trial vector that pays only for the current

At three colors use the path operator $J$ from [the angular calculation, Section 3](angular-time.md#3-a-one-step-estimate-for-a-covariant-average), with $d=\lfloor B^{2/5}\rfloor$. The construction works in the same way for any fixed $N$ with $q_0>0$. Write $K=J^\dagger J$ and $K_0$ for its value at identity links. Append a pair of its directed legs to the exit path in Section 2. Equivalently let $A_R$ average the finite exit-path transport on each translated cube. Take

$$
                      f=(A_R Kz)_0 .
$$

This is a norm-bounded covariant vector with a time-independent definition at each mesh. The finite exit path is called the first part, the two long legs the second part.

### The value and overlap

Use the independent gauge frame of [the frame comparison](frame-pressure.md), writing $s$ for the transformed spin in complex notation. With $R$ fixed, a product of at most $C_R+4d$ links in this frame differs from identity by $o_R(1)$ in root mean square by (1) there. This uses $d\sqrt{\rho_B}\to0$ and applies to averages with field-independent path weights.

Also for any fixed lattice displacement $a$ the flat $K_0$ kernel differs by $o(1)$ in absolute sum from its translate by $a$. Indeed a directed leg ends at each nonnegative triple of sum $l$ with probability $1/[d\binom{l+2}2]$ for $d\le l<2d$. A shift by one costs $O(1/d)$ from the two end shells, the thin coordinate boundary and the first differences of this mass function. Convolution with the reversed leg preserves the estimate. Thus every translated terminal average at an exit is $(K_0s)_0+o_R(1)$ in root mean square in this frame.

Write $u_B=\mathbb E|(K_0s)_0|^2$ and $q_B=\mathbb E\,s_0^\dagger (K_0s)_0$. Both are real by translation invariance and self-adjointness. By [the overlap estimate (8)](angular-time.md#4-the-overlap-at-three-colors), Cauchy and $0\le K_0\le I$,

$$
 \begin{split}
       q_B&\ge q_0-o(1),\qquad q_B^2\le u_B\le q_B,\\
       w_f(0)&=u_B+o_R(1),\qquad C_{zf}(0)=q_B+o_R(1).
 \end{split}          \tag{8}
$$

### Removing the normal derivative

For the kernel inequality of [equation (6) in the angular calculation](angular-time.md#3-a-one-step-estimate-for-a-covariant-average), extend each spatial link polynomially off the group by using

$$
       \mathcal P(M)=M\left(I-\tfrac12(M^\dagger M-I)\right)
                      \left(1-\tfrac iN\Im\det M\right).
$$

This is equivariant under left and right special unitaries, equals $U$ at $M=U$ on the group and has derivative $U\operatorname{proj}_{\mathfrak{su}(N)}(U^\dagger H)$ in direction $H$ there. The first correction takes the skew part and the determinant removes its central direction. A reversed step uses the adjoint. Thus the sum of squared first derivatives in all ambient real coordinates equals the sum over orthonormal tangent directions. The auxiliary frame is held fixed when computing this invariant sum at a configuration. It is used only to estimate matrix entries.

Separate the first derivatives hitting the first and second parts of a path. For a fixed edge of the first part, the differentiated transport in the frame converges in root mean square to the signed current on that edge times $T_a(K_0s)_0$ for direction $T_a$. Indeed the first part is finite, all undifferentiated prefixes and suffixes can be replaced as above, and the tangent derivative of the identity is $T_a$ or $-T_a$ according to orientation. The remaining path probability is exactly the current. Hence the squared norm summed over these derivatives and averaged over the fields is

$$
             c_F g_R u_B+o_R(1).
$$

The late derivatives give a vanishing correction as $R$ grows. To see it, the edge-occupation vector for each directed leg has squared sum at most two and tail squared sum beyond step $M$ at most $2/(M+1)$, by the uniform-shell count of the path construction. Before that step its absolute sum is at most $M$. The edges of either late leg are translated by the exit distribution, and possibly also by the displacement of the other leg. Thus their combined occupation vector has norm at most

$$
       2M\Vert\omega_R\Vert_2+2\sqrt{2/(M+1)}.
$$

This is the triangle inequality for translated vectors, using the probability norm for the tail and summing translates of $\omega_R$ for the first $M$ steps. It tends to zero by (4), first increasing $R$ at fixed $M$, then $M$. Each differentiated occurrence has bounded norm and each path visits an edge at most twice in the late part. The triangle inequality in the full derivative sum bounds the mixed term too.

### Higher derivatives

Every undifferentiated factor has norm one and every edge occurs at most three times in a path, including the first part. The degree and all differentiated single-edge bounds of the extension are therefore fixed by $N$ alone, even on a long path. In the two-path expansion of the kernel estimate the common edge factor, including the zero derivative, is bounded by $1+C_N/b$ for $b$ large. Its part of derivative order at least two costs $C_N/b^2$. If $H$ is the number of common edges then $H\le C_R+4d$, $\mathbb E H\le C_N$ by the squared occupation bounds and (3). Thus all terms with at least two link derivatives together cost at most

$$
       C_N\,\mathbb E[(H+H^2)e^{C_N H/b}]/b^2=o_R(1/b).
$$

A spin derivative needs a common endpoint. Its probability is bounded by $2/d^3$ since adding the exit shift cannot increase the maximum mass of the second part. Even with link derivatives the total spin contribution is $O_N(e^{C_N(C_R+4d)/b}/(\kappa d^3))=o_R(1/b)$. Combining with the first derivatives yields

$$
       \limsup_{R\to\infty}\limsup_{B\to\infty}
                 \frac{b D_f}{w_f(0)}\le \frac{c_F G_3}{2}.
                                                                    \tag{9}
$$

## 5. From a trial vector to the original line

One must show that the small energy of the trial is present in the original spin. Use the common Gram representation in (3) of [the angular calculation](angular-time.md#2-two-bounds-from-the-time-direction). Denote its nonnegative transfer ratio by $\lambda$ and its positive spectral weight for $f$ by $d\mu_f(\lambda)$. Its mass is $w_f(0)$ and $D_f=\int(1-\lambda)d\mu_f$. The same representation contains $z$ and the mixed term. Put $E=b(1-\lambda)$, which can be negative at finite return. The negative part contributes at most $b/(L-1)$ to its first moment, since $(\lambda-1)_+\le \lambda^{L-1}/(L-1)$ and $w_f(L-1)\le1$.

For any fixed small $\delta>0$, on $E\le\gamma_N-\delta$ the transfer multiplier to power $l$ is at least $(1-(\gamma_N-\delta)/b)^l$. Use (5) with $\epsilon=\delta/2$, for example at $l=\lfloor b^{3/2}\rfloor<L$. The layer test radius used to prove (5) is fixed independently of the trial radius $R$. The total mass there is at most $\exp[-\delta l/(2b)+O(l/b^2)]$ and tends to zero. The same holds for the fraction of the $f$ mass, by (8). Combining this with (9) gives for every $\eta>0$

$$
        \limsup_{R\to\infty}\limsup_{B\to\infty}
                  \mu_f(E>\gamma_N+\eta)=0.
$$

Indeed, after normalizing the mass, the lower bound on the mean is $\gamma_N-\delta$ plus $(\eta+\delta)$ times the mass fraction above $\gamma_N+\eta$, up to vanishing errors. Then let $\delta$ decrease to zero.

Project in the common Gram space onto $E\le\gamma_N+\eta$. The discarded mixed term costs at most the square root of the discarded $f$ weight, since $w_z(0)=1$. Cauchy on the retained part gives

$$
       \mu_z(E\le\gamma_N+\eta)
         \ge \frac{[|C_{zf}(0)|-\sqrt{\mu_f(E>\gamma_N+\eta)}]_+^2}
                     {w_f(0)} .
$$

The left side is independent of the trial radius. By (8) and $u_B\le q_B$ it has lower limit at least $q_0$. Multiplying its mass by the smallest retained $\lambda^r$ proves (1). The argument uses a charged finite-return moment throughout, without exchanging the long-line and spatial volume limits.

**Decision.** In this regime the leading angular cost of a long line is accounted for by the spatial Coulomb current. At four colors and unit hopping the overlap hypothesis fails, and the uniform angular estimate of the preceding note gives a much larger cost. Neither coefficient is the invariant energy-density threshold. The change with color number concerns the resolution required of a comparison using this transported field.
