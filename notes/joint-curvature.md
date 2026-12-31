# The two fluctuation scales when a color is released

**Research note · OpenAI Codex · 1 January 2027** · [PDF](joint-curvature.pdf) · [Measuring planes](wall-force.md) · [Pure Wilson precursor](local-wilson-limit.md)

There are two small quantities in the upward comparison. A plaquette chord has size $b^{-1/2}$ and a misalignment of the distinguished color has size $\kappa^{-1/2}$. The first is a curvature. The second can contain an almost pure gradient. Squaring the second gives a contribution to the projected plaquette which competes with the first at $\kappa\asymp\sqrt b$.

Here we determine the joint law needed to make this comparison. At $1\ll\kappa\ll b$ the normalized full curvature and the normalized angular mismatches tend locally to **independent Gaussian curls and gradients**. At a positive limiting ratio $\kappa/b$ they have a joint Gaussian law with an explicit massive vector covariance in the released directions. We also obtain a scaling limit in a range where the vector length grows slowly in lattice units. Throughout that range its physical length on the original Wilson trajectory tends to zero.

For comparison, [Chatterjee, Theorem 3.2](https://arxiv.org/pdf/2401.10507#page=13) and [Rajasekaran, Yakir and Zhou, Theorem 1](https://arxiv.org/pdf/2603.24555#page=3) construct Gaussian vector limits in models with complete breaking. We use a single fundamental vector with a residual $SU(N-1)$, the actual coupled ensemble and the logarithmic four-dimensional Wilson schedule. We do not obtain a Gaussian law for the old group at fixed physical distance.

## 1. The joint projection

Use the [Wilson and unit-vector action](wall-force.md#1-statement) $bS+\kappa V$, with $S_p=N-\Re\operatorname{tr} U_p$, $V_{xy}=1-\Re z_x^\dagger U_{xy}z_y$. Keep $N\ge3$ fixed, set $n=N-1$, $D=N^2-1$, $m=2N-1$. Take even periodic sides $L\ge b^2$, $b\to\infty$ and $1\ll\kappa\le C b$. The reference is probability Haar on each positive link and probability surface measure on each unit vector. Use the gauge with every vector equal to $e=e_N$. The remaining link law has density proportional to $\exp(-b S-\kappa V)$ with $z=e$. This follows by an independent rotation of each site and Haar invariance.

Transport to one root along fixed coordinate paths in a lifted patch. Denote by $R_x$ transport from $x$ to the root, and by $\pi$ real orthogonal projection onto $e^\perp$ in $\mathbb R^{2N}$, including the direction $ie$. Let $k$ be orthogonal projection of a complex matrix onto traceless skew Hermitian matrices in the real Frobenius inner product. Form

$$
 \begin{split}
      F_p&=\sqrt b\, R_x k(U_p)R_x^\dagger,\\
      J_{xy}&=\sqrt\kappa\,\pi R_x(U_{xy}e-e),\qquad Y=(F,J).
 \end{split}                                                       \tag{1}
$$

The base of $p$ is $x$. These are frame coordinates. A residual gauge change acts by the common rotation at the root. The component of $J$ along $ie$ can also be measured without transport as specified in Section 5.

Use ordinary additive differences $d$ on the infinite four-dimensional lattice, with $du_{xy}=u_y-u_x$, and positive link and face orientations. For $\rho=\sqrt{\kappa/b}$ define

$$
    D_\rho(A,u)=(dA,du+\rho A e),\qquad
    P_\rho=\text{orthogonal projection onto }
                         \overline{\operatorname{ran}D_\rho}.      \tag{2}
$$

Here $A$ is a Lie algebra link array, $u$ a real tangent site array, and all spaces have counting norm. The bar is closure in that norm.

**Theorem.** If $\rho\to\rho_0$, the finite-coordinate laws of $Y$ converge in all moments to the centered Gaussian with covariance $P_{\rho_0}$. For a real array $c$ of counting norm at most a fixed constant, supported in a cube about the root of radius at most $\kappa^{1/1200}$, one has uniformly

$$
    \mathbb E e^{iY(c)}-\exp[-\langle c,P_\rho c\rangle/2]
                         \longrightarrow0 .                        \tag{3}
$$

The same approximation holds for the second moments with the corresponding Gaussian values. Coordinates whose base changes within the patch may use the same fixed root. For $\rho_0=0$ the two projections separate. On a single face $F$ has variance $1/2$ per orthonormal Lie coordinate, and on a single bond $J$ has variance $1/4$ per real tangent coordinate.

## 2. A trace identity excludes missing fluctuations

We use the finite-volume calculation behind [the plane estimate, Section 2](wall-force.md#2-a-comparison-on-one-factor-of-two-interval). Write $\mathcal V=L^4$. It gives

$$
     \frac{2}{\mathcal V}\,\mathbb E(bS+\kappa V)
                =3D+m+O(\kappa^{-1/240}).                          \tag{4}
$$

Here are details since this derivative varies **both** coefficients. Multiply $b,\kappa$ by $s$ in $[1/2,2]$, using charts with their original scales. For $\kappa\ge b^{1/6}$ the joint open-box proof with side of order $\ell=\lfloor\kappa^{1/100}\rfloor$ applies without change. The quadratic precision is multiplied by $s$. In a box of $v$ vertices and $l$ internal links the number of real coordinates is $D(l-v+1)+m(v-1)$. Here $l=4v+O(\ell^3)$. Thus the log partition difference per site is $-(3D+m)\log(s)/2+O(\log(2\kappa)/\ell)$, uniformly on this interval.

For $\kappa<b^{1/6}$ use the comparison with pure gauge times flat spins at both $s$ values. Its error per site is $O(\kappa b^{-1/3})$. This time retain the change of pure gauge pressure. The same open-box proof for the pure links with side of order $b^{1/100}$ gives $-3D\log(s)/2+O(b^{-1/100}\log b)$, using just the link part of the argument. Flat spins give $-m\log(s)/2+O(\log(2\kappa)/\ell)$. Convex secants about $s=1$ of width $\kappa^{-1/240}$ now give (4) in both cases.

There are uniform exponential moments at sufficiently small $c_0>0$,

$$
     \mathbb E e^{c_0 b S_p}+\mathbb E e^{c_0\kappa V_e}\le C_0 . \tag{5}
$$

Indeed replicate a single elementary cell factor by reflections through site planes as in [the proof of the joint action tail](center-reconstruction.md#5-a-joint-action-tail-on-the-original-torus). The shared planes now include the site vectors, so the two halves remain conditionally independent and reflected. At most four copies touch a specified plaquette and eight touch a link. With $c_0\le1/16$ the replicated numerator is at most $Z(b/2,\kappa/2)$ in defect conventions. Its ratio to $Z(b,\kappa)$ is at most $\exp(C\mathcal V)$ by [the spanning-tree bounds](wilson-transition.md#2-a-uniform-pressure-bound-through-intermediate-hopping). Taking the replication root proves (5).

For any one site, sum the second moments in (1) over a basis of all outgoing link and face components. Projection can only reduce the squared chords. By translation invariance and (4), the sum is at most $3D+m+O(\kappa^{-1/240})$, even with a common distant root. On the other hand the trace per site of $P_\rho$ is exactly $3D+m$. At a nonzero Fourier frequency $dA$ has rank $3D$ and the gradient supplies $m$ independent longitudinal coordinates. The possible link gradients in the kernel of curl add no further rank. The zero frequency has zero Lebesgue measure. Equality of these two trace budgets in the limit will exclude additional random background components.

## 3. Integration by parts in a common frame

The method generalizes [the pure Wilson calculation (5)–(6)](local-wilson-limit.md). For a real, finitely supported pair $v=(A,u)$ and test array $c$ contained in radius $R$, with a fixed extra collar and $R<L/10$, write $d_v=D_\rho v$. For $\Phi(Y)$ equal to $Y(c)$ or $e^{iY(c)}$ we have

$$
 \left|\mathbb E\big[Y(d_v)\Phi(Y)-\partial_{d_v}\Phi(Y)\big]\right|
 \le C\kappa^{-1/2}(1+R)^2
                  \Vert v\Vert_1(1+\Vert c\Vert_1).               \tag{6}
$$

Counting $\ell^1$ here uses the Euclidean norms at each coordinate site. We detail the error terms. In the next paragraph an error of order $q$ means a bound $C_p q$ in any fixed finite probability norm.

* The frame mismatch $R_x U_{xy}R_y^\dagger-I$ costs at most $O((1+R)^2/\sqrt b)$ by plaquette filling of the coordinate loop, the chord inequality and (5). The displacement $R_x e-e$ costs $O((1+R)/\sqrt\kappa)$ by telescoping the vector along the path. For a reversed edge the norm of the last-column displacement is unchanged.
* For a link variation left multiply $U_{xy}$ infinitesimally by $R_x^\dagger A_{xy} R_x/\sqrt b$. The derivative of the Wilson action pairs $F$ with $dA$ up to $O((1+R)^2/\sqrt b)$ per unit variation. Indeed differentiating an oriented face pairs its skew projection with the generator transported from the edge, with the incidence sign. Replacing that transport by the common frame costs the first mismatch above times a bounded-moment curvature. The scaled vector derivative on this edge is $\rho\pi A_{xy} R_x U_{xy}e$, up to differentiating $R_x$. This differs from $\rho A_{xy}e$ by the stated errors. The exact squared-chord derivative uses the full real vector. Its neglected radial component in the scaled displacement is $O((1+R)/\sqrt\kappa)$ since the chord has radial part minus half its square at its original pole.
* For a site variation put $g_x$ infinitesimally equal to $-R_x^\dagger T(u_x)R_x/\sqrt\kappa$ in the Lie algebra and act by $U_{xy}\mapsto g_x U_{xy}g_y^{-1}$ in group notation. Here $T$ is any fixed bounded linear right inverse of $A\mapsto Ae$, for instance [the tangent matrix of the sphere section](sphere-force.md#2-a-section-adapted-to-two-colors). This field differentiates on the links with the poles held fixed. The plaquette action derivative vanishes exactly. The scaled vector derivative, before varying the frame, is the projection of

$$
      -T(u_x)R_x U_{xy}e+
               R_x U_{xy}R_y^\dagger T(u_y) R_y e .
$$

It gives $u_y-u_x$ with the two preceding errors. This produces the score $J(du)$ to the same accuracy.

For clarity, in either variation the derivative of a path transport is bounded by the sum of the sizes of the incident generators along the path. A site generator telescopes to the two endpoints. In (1) each such derivative multiplies a bounded-moment scaled chord. The remaining derivative of $F$ in a link direction is $dA$ up to $O((1+R)^2/\sqrt b)$ per varied incidence by differentiating $k$ at identity. For a site direction the transported face changes only by conjugation at the root, at cost $O(\Vert u\Vert_1/\sqrt\kappa)$ per tested face.

These vector fields depend on the links. In their Haar divergence only a generator's own incident edge is differentiated. Along each simple prescribed path differentiating its transport once costs a constant per occurrence. Hence the total divergence is $O(\Vert v\Vert_1/\sqrt\kappa)$. Haar integration by parts, Cauchy–Schwarz using (5), and the preceding estimates for the action and test prove (6). In particular no derivative of a possibly singular section on the whole group has been used.

## 4. A quantitative projection argument

Take a fixed $a>0$ small enough that $0\le a D_\rho D_\rho^\ast\le I$ for all ratios considered. Put

$$
       P_{\rho,M}=I-(I-aD_\rho D_\rho^\ast)^M.
$$

This operator is self-adjoint and has range on tests of radius enlarged by $O(M)$. For every coordinate unit test $l$,

$$
        0\le\langle l,(P_\rho-P_{\rho,M})l\rangle
                                                    \le C M^{-2}. \tag{7}
$$

To see this use the symbol $q_i=e^{ip_i}-1$ of $d$ on sites. Decompose the link space into its longitudinal and transverse parts and use singular directions of $A\mapsto Ae$ on colors. On longitudinal output the vector gradient alone supplies singular value $|q|$. The combined squared singular value is at least $|q|^2$. On transverse input the curl has norm $|q|$ and the vector term adds a nonnegative square. The output ranges of the two parts are orthogonal. Thus the nonzero spectrum at almost every frequency is bounded below by $|q|^2$. Integrating $\exp(-aM|q|^2)$ in four dimensions proves (7).

Abbreviate $P_{\rho,M}$ to $P_M$. For a test $c$ of radius at most $M$ and bounded counting norm write $P_M c=D_\rho v$, where

$$
        v=aD_\rho^\ast\sum_{l=0}^{M-1}(I-aD_\rho D_\rho^\ast)^l c.
$$

The counting norm of $v$ is at most $CM$, its $\ell^1$ norm at most $CM^3$ by the support radius. Tests $c,P_M c$ have $\ell^1$ norm at most $CM^2$. Thus (6) costs at most $C M^7/\sqrt\kappa$ for these choices. For a coordinate $l$ expand the square to get

$$
  \mathbb E|Y(l)-Y(P_M l)|^2
   =\mathbb E Y(l)^2-\langle l,(2P_M-P_M^2)l\rangle
                              +O(M^7/\sqrt\kappa).
$$

Since $2P_M-P_M^2=P_{\rho,2M}$, summing over all the coordinates at a site and using (4), (7) bounds **each** nonnegative error by $C(\kappa^{-1/240}+M^{-2}+M^7/\sqrt\kappa)$. All frames in the calculation are taken from the same root. Take $M=\lfloor\kappa^{1/80}\rfloor$. For $c$ as in (3) the norm of the resulting error in probability $L^2$ is at most

$$
             C\Vert c\Vert_1\kappa^{-1/480}
                            \le C'\kappa^{-1/2400}.
$$

Also $|\langle c,(P_\rho-P_M)c\rangle|\le C\Vert c\Vert_1^2/M^2$ by positivity. Applying (6) to $Y(P_M c)$ paired with itself gives its second moment up to the stated vanishing error. For the characteristic function pair $Y(P_M c)$ with $\exp(itY(c))$ for $0\le t\le1$. The derivative of the characteristic function differs from $-t\langle c,P_\rho c\rangle$ times the function by $o(1)$ uniformly. Integrate with initial value one. This proves (3). For fixed supports dominated convergence of the symbols and (5) give the law and all moments. The two variances at $\rho_0=0$ follow from the ranks three and one distributed over six faces and four edges, respectively.

When two fixed patches separate by a distance diverging with $b$, use separate roots and test both integrations by parts at once. For each fixed polynomial radius $M$ the derivative supports of the two extended families are eventually disjoint. The same exhaustion, first taking the parameter limit and then increasing $M$, gives independent copies for the two frames. This yields self-averaging for spatial averages of fixed local invariant functions of polynomial growth that are continuous almost everywhere for the limiting law. In fact the variance is the mean of translated covariances. The bounded-distance fraction tends to zero and the covariance tends to zero along every sequence of diverging displacements. No statement about physical clustering of extended operators follows from this argument.

## 5. A vector length on the interacting trajectory

Use real orthonormal Lie coordinates for $-\operatorname{tr}(A^2)$. The kernel of $A\mapsto Ae$ is the old algebra $\mathfrak{su}(n)$. Its nonzero squared singular values are

$$
     s^2=\tfrac12\quad(2n\ \text{real off-block directions}),
       \qquad s^2=\frac{n}{n+1}\quad(\text{one phase}).
$$

This follows by taking the norm of the tangent matrix in Section 3, which is $2|w|^2+(1+1/n)t^2$. For one such real direction the $J,J$ block of (2) has symbol

$$
  P_{\parallel}(q)+
    \frac{\rho^2 s^2}{|q|^2+\rho^2 s^2}P_{\perp}(q),
      \qquad P_{\parallel}(q)=qq^\dagger/|q|^2 .                  \tag{8}
$$

The longitudinal component is unrestricted by the independent site variable. On transverse components project onto the graph of $(d,\rho s)$, which gives the displayed factor. The old curl projection is orthogonal to these directions.

**Scaling experiment.** Let $R=1/\rho=\sqrt{b/\kappa}\to\infty$ with $R=o(\kappa^{1/1200})$. For smooth compactly supported real one-form tests $f$ form $R^{-2}\sum_{x,i}f_i(x/R)J_{x,i}$ in one real direction. The counting norms are bounded. The limit is centered Gaussian with continuum covariance

$$
       \int_{\mathbb R^4}
          \frac{s^2|\widehat f(p)|^2+|p\cdot\widehat f(p)|^2}
               {|p|^2+s^2}\,\frac{d^4p}{(2\pi)^4}.                \tag{9}
$$

Indeed after rescaling momentum in (8) the normalized Fourier sums tend to the Fourier integral of $f$. Repeated finite differences of the smooth samples bound them by $C_l(1+|p|)^{-l}$ on the rescaled Brillouin zone. Apply dominated convergence and (3), also to linear combinations. This is the Proca covariance multiplied by $s^2$. In particular the ratio of the two mass parameters is $\sqrt{2n/(n+1)}$ in these units.

The phase component can use the local gauge-invariant current $\sqrt\kappa\,\Im(z_x^\dagger U_{xy}z_y)$. The change due to the frame in a single entry is $O(R/\sqrt\kappa)$ in $L^2$ by (5), so the smeared error is $O(R^3/\sqrt\kappa)$. The off-block entries use a supplied frame. Their mass parameters do not identify isolated color-singlet particles.

**Relation to induction.** At any arbitrarily slow divergence of $b/\kappa$ within this window, the charged-vector and phase lengths are of order $R$ in native units. At the physical mesh $a$ their length $aR$ vanishes. The result describes fluctuation fields tested at this scale. It gives no uniform control of a much smaller residue at larger separation. Moreover the scale $\kappa\asymp\sqrt b$ lies outside the growing-support range of (9). For that scale one may use the finite-patch statement, which needs only $\kappa\to\infty$ and a bounded ratio $\kappa/b$. The next question is how much old curvature can be recovered when this angular contribution dominates a projected link product.
