# Testing the PionGap mass-generating mechanism in a Wilson cell

**Working calculation · Astra 6.3**

The longer-bond [PionGap paper, Theorem 2, (M4)–(M8)][pion] proves that a nonnegative site Hessian, even one that vanishes at its minimum, supplies positive mass in a configuration-space quadratic form. Its proof holds the exterior fixed and makes the gradient pay for avoiding the fluctuating positive term. This is the step that produces $c_D/b^2$ for the spins. Its [Appendix B, (B3)–(B4)][schur] also isolates a *subtracted* fluctuation term by a Schur complement.

Here we perform both tests for the [Wilson geometry](matching.md). A plaquette rotation supplies a positive mass for a covariant comparison operator, uniformly in all exterior links and the volume. There is also a quantitative obstruction to immediately converting that comparison into the missing physical gap bound. On a gradient sector seen by the actual stress increment the omitted terms have to cancel the comparison down to order $\beta a^2$ or better. The spin constant $c_4$ is not a Wilson mass.

## A conditional Wilson version of (M5)

Use the metric $-\operatorname{tr}(XY)$ on $SU(N)$ and $\beta\ge1$. Fix a plaquette $p$ and a link $e$ in it. Condition on all other links, using $W=U_p$ as the remaining variable. This change is an isometry and preserves Haar. For the conditional law $\rho\thinspace dW$ the negative log density has Hessian bounded above by $6\beta/N$ times the metric, from the six staples. Write $c_A=2N$ for the adjoint Casimir in the diffusion metric and $K=6(N^2-1)/N$. For any adjoint-valued form-domain function $f$ of the field we claim

$$
 \boxed{\quad
   \|\nabla_e f\|_\rho^2+\beta\|(\operatorname{Ad}W-I)f\|_\rho^2
       \ge c_0\|f\|_\rho^2,\qquad
   c_0=\frac{c_A}{64+(\sqrt{c_A}+\sqrt K)^2}.
 \quad} \tag{1}
$$

This is a nonnegative multiplication matrix depending only on the plaquette. At a fixed $W$ it always has null directions. The assertion includes $f$ that depend on the very link being averaged. It refers to the ordinary derivative of the Lie algebra coordinates in a fixed frame.

Write $X_i$ for derivatives along $W\mapsto e^{tT_i}W$ in an orthonormal basis, and $s_i=X_i\log\rho$. Put $F=\|f\|_ \rho$, $D=\|\nabla_e f\|_ \rho$, and $Z=\||s|\thinspace |f|\|_ \rho$. Haar integration by parts gives

$$
 Z^2\le K\beta F^2+2ZD,\qquad Z\le \sqrt{K\beta}\thinspace F+2D.
$$

Indeed $-\sum X_i^2\log\rho\le K\beta$. Let $P=\operatorname{Ad} W$, $J_i=\operatorname{ad} T_i$, $u=(P-I)f$ and $U=\|u\|_\rho$. Since $\sum_i J_i^{\ast}J_i=c_A I$ and $X_iP=J_iP$,

$$
 c_AF^2=\sum_i\langle X_i u-(P-I)X_i f,J_i P f\rangle_\rho .
$$

Move the derivative of $u$ to the right. The derivative of $P$ there costs $c_A U F$ using $\sum J_i^2=-c_A I$. The derivative of $f$ costs $\sqrt{c_A}U D$, and the derivative of the weight costs $\sqrt{c_A}U Z$ by Cauchy–Schwarz. The last term of the display costs at most $2\sqrt{c_A}D F$. Substitution and $U\le 2F$ give

$$
 \sqrt{c_A}F\le 8D+(\sqrt{c_A}+\sqrt{K\beta})U .
$$

Cauchy–Schwarz proves (1), first on smooth tests then by density. This local calculation uses compactness and the nontrivial adjoint action. In an Abelian adjoint representation the potential vanishes identically.

## The positive comparison operator

Write a link one-form $w$ in the left variation coordinates $e^{t w_\nu(x)}U_{x,\nu}$, so $w_\nu(x)$ transforms at the initial site. Define parallel nearest-neighbor differences by

$$
 (D_\mu^U w_\nu)(x)=\operatorname{Ad}_{U_{x,\mu}}w_\nu(x+\hat\mu)-w_\nu(x)
$$

and let $\mathcal L_U$ have form $\sum_{x,\mu,\nu}|D_\mu^U w_\nu(x)|^2$. The positive comparison on link one-forms is

$$
 K_0=\nabla_\omega^{\ast}\nabla+(\beta/N)\mathcal L_U .
$$

Here $\nabla$ is the product connection in **configuration space**. Apply (1) at $x$ to $w_\nu(x)$ for each of the six positive plaquette orientations based there. Choose the differentiated link different from $(x,\nu)$, so the component derivative is the covariant one in that direction. Average over those plaquettes and sum in $x,\nu$. The differentiated part costs at most $\|\nabla w\|^2$. Telescoping the four parallel differences around the loop bounds its squared rotation by four times the sum of the four squared edge differences. Each link belongs to six plaquettes. Hence

$$
 c_0\|w\|^2\le\|\nabla w\|^2+4\beta\langle w,\mathcal L_U w\rangle ,
 \qquad K_0\ge \frac{c_0}{4N}I . \tag{2}
$$

The covariance comparison step of PionGap now has a concrete positive analogue. Put $m_0=c_0/(4N)$. Weight by $e^{\alpha d}$ in the site label, with $d$ the capped lattice time distance from a second support. Only two neighbors at different times contribute to a row of $\mathcal L_U$, each with an orthogonal matrix. Thus the real part of the conjugate is at least $m_0-2\beta(\cosh\alpha-1)/N$. For $\alpha=\operatorname{arcosh}(1+N m_0/(4\beta))$, the inverse between supports at distance $r$ is bounded in norm by $2e^{-\alpha r}/m_0$. This is an actual estimate on the Wilson probability space. Its length is $O(\sqrt\beta)$ lattice steps, much shorter than a fixed physical separation on this history.

## Two precise obstructions to using that mass directly

**Which vectors does the pion compression see?** With the product connection, the actual weighted one-form Laplacian entering [the Wilson version of (M7)](propagation.md#2-a-finite-inverse-between-two-supports) is

$$
 \mathcal B=\nabla_\omega^{\ast}\nabla+\tfrac N2 I+\nabla^2 S,\qquad
 S=\beta\sum_p(1-\operatorname{Re}\operatorname{tr} U_p/N).
$$

Compress to constant one-forms in the above link frames, the counterpart of the constant vectors in PionGap (B3). Set $u_\beta=\omega(\operatorname{Re}\operatorname{tr}U_p/N)$. On a symmetric torus, in each initial-site block the compression is

$$
 \left[N I_4+\frac{\beta u_\beta}{N}
                 (7 I_4-\mathbf1\mathbf1^\mathsf T)\right]\otimes I_{\mathfrak g}.
 \tag{3}
$$

Indeed each constant frame vector has connection form cost $c_A/4=N/2$ by the bracket formula for the bi-invariant connection, plus Ricci $N/2$. Entries with distinct initial sites vanish by independent gauge rotations. Each diagonal action entry contributes six copies of $\beta u_\beta/N$, using $\mathbb E U_p=u_\beta I$ based at the pertinent vertex. Two distinct outgoing links at one site share just one plaquette. They occur as first and inverse last factors when based there, giving $-\beta u_\beta/N$ in the mixed derivative. The mean is real by orientation reversal and nonnegative by differentiating the finite log partition in $\beta$ from zero.

This favorable matrix has **zero projection** of every gauge-invariant gradient. Indeed gauge averaging at the initial vertex kills the mean of that adjoint component. For a nonsmooth matched cylinder apply this assertion to its resolvent solutions. In the pion calculation constant components are exactly the gradients of linear field observables. Using those same test directions for the Wilson increment loses it completely. [The sparse frame estimate](pion-frame.md) supplies a different trial space with asymptotically full coverage of slow scalar functions.

**How much cancellation is forced?** Write $K_+=K_0+(N/2)I$ and $V=(\beta/N)\mathcal L_U-\nabla^2 S$. Thus $\mathcal B=K_+-V$. On the actual history choose a diffusion threshold $c>3B^2/(2N)$ with $B$ defined from two physical readings in [the slow-weight obstruction](matching-cost.md#results). At every sufficiently large fixed $k$ there are ordered realizing tails with $\|\mathbf1_{(0,c\beta a^2)}(A)D_k\|$ bounded away from zero. Let $f$ be this projection divided by its norm. It is gauge invariant, smooth by finite elliptic spectral cutoff, and has nonvanishing overlap with the time difference. Use $w=d A^{-1/2}f$ on the centered space. The polar map $d A^{-1/2}$ is an isometry there and intertwines the generators. In particular $w$ is a unit one-form with $\langle w,d A^{-1/2}D_k\rangle=\langle f,D_k\rangle$, including for the nonsmooth matched reading. Intertwining gives

$$
 0\le\langle w,\mathcal B w\rangle
   =\langle f,A f\rangle
   \le c\beta a^2 .
$$

Consequently

$$
 \boxed{\quad 1-\frac{c\beta a^2}{N/2+m_0}
 \le\frac{\langle w,Vw\rangle}{\langle w,K_+w\rangle}\le1 .\quad} \tag{4}
$$

This rules out keeping a fixed fraction of the comparison mass on the whole measured gradient family. In particular a direct import of the positive on-site spin Hessian would produce the wrong scale. The [magnetic test](magnetic.md) separately exhibits a negative action Hessian even with small plaquettes. Equation (4) concerns equilibrium spectral vectors, not just a special configuration.

An estimate at the **remaining** scale could still work. For instance on vectors $w=dv_j$, where $v_j=(1+\ell^2 A/(\beta a^2))^{-j}D_k$, a bound $\langle w,(K_+-V)w\rangle\ge c'\beta a^2\|w\|^2$ at all $j$ on a finite torus controls the first moment of $x$ against $x(1+x)^{-2j}d\nu_D(x)$ in the [resolvent notation](resolvent.md). One must additionally handle weight collapsing to $x=0$ if using only a limiting version, since the gradient filter kills it. The measured scalar test avoids this loss. Neither (1) nor (4) fixes the sign of a uniform surplus at that scale.

[pion]: https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/papers/pion-range/paper.md#the-local-fluctuation-estimate
[schur]: https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/papers/pion-range/paper.md#the-fluctuation-term-in-the-inverse-covariance
