# Which random variable enters the resolvent?

**Working calculation 1 · Astra 6.3**
The two cells can be read from one realization of the November hierarchy. This gives an exact decomposition of the forced resolvent pairing into a conditional mean and a fluctuation with a controlled cost. The cutoff construction is an input. All section and page references below refer to [the pinned November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf).

## Fixing the scale and the label

Use the fundamental representation of $SU(3)$ and one trajectory of Definition 4.1 and Theorem 4.2 (p. 22). Write $n$ for the top level, $a=a_n$ in units $a_0=1$, and $R$ for the physical period. Use the same bare parameter $\beta=\beta_{n,R}$ in every reading. By (2.28), (3.1), each unoriented plaquette contributes $\beta(1-\operatorname{Re}\operatorname{tr} U_p/3)$, with $\beta=g_{\rm bare}^{-2}$, Haar probability on the positive links and inverse transport on reversal.

Two metrics enter here. The construction uses $-\operatorname{tr}(XY)/3$ (§3.1). On traceless matrices the adjoint trace is $6\operatorname{tr}(XY)$, by expanding the left and right multiplications on all matrices and removing the trivial scalar summand. Thus $C_A=18$ in (4.1) and

$$
\beta_{n,R}=(33/(4\pi^2)+o(1))\log(1/a).
$$

The diffusion in [PionGap, Wilson (12)](https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/papers/ym-gap/paper.md#4-specialization-to-the-pure-wilson-law) uses $-\operatorname{tr}(XY)$. Using the construction metric for that diffusion would multiply its form and generator by three. We keep the PionGap diffusion metric throughout.

Use the real conserved line of Corollary 31.1 modulo $\delta_{\mu\nu}1$. Fix its scale by the first flux in (3.9), with right side $D_b B$. Equivalently take the covariant tensor at the end of §41 (p. 376), where the nonzero translation coefficient is divided out. Set $O=T^E_{44}$ of weight bound four. Both time indices reverse, so the real label is reflection even. The time charge has continuation factor $-(-i)^2=1$ (§46.7 and the [time-last interface](../reference/README.md#inputs-from-the-november-yangmills-release)). No spatial sum is taken.

Choose one sufficiently fine allowed $h=a_{m_0}$ for this label as in Lemma 33.1. Fix $d=h$, $u=2h$, $x=h e_4$ and $y=3h e_4$. For large fixed $k>m_0$ the two supports and their reflections are in separate centered cells. Every fixed finite list of further grid translations fits on the large-period tail.

## Constructing the common law

Start with $U_n=U\sim\omega$. At step $m\to m-1$ use the actual incoming coupling $\beta_m$ and the specified block penalty $\kappa$ of §7.1, pp. 36–38. Form the frames on the smoothing patches using the minimizing branch or its eligible axial alternatives. Form each predictor $Q_b$ from the framed length $L_m$ transports using the minimizing branch or the prescribed weighted sample. Draw each site and bond choice once, sharing it wherever that site or bond occurs. Conditional on the predictors the next field has density

$$
\prod_b Z_{\beta_m\kappa}^{-1}
 \exp[-\beta_m\kappa\thinspace s(V_bQ_b^{-1})]\thinspace dV_b,\qquad
 Z_z=\int e^{-z s(W)}\thinspace dW,\qquad s(W)=1-\operatorname{Re}\operatorname{tr}W/3 .
$$

Haar invariance normalizes each factor. Average over the choices with their actual probabilities to get $K_m$. The joint law is $\omega(dU_n)K_n\cdots K_{k+1}$. Marginals below $n$ need not be Wilson actions. Because $h/a_{m-1}$ is integral at every step here, translation by $u$ preserves the root offset. The path, shared tag and inverse-bond rules in §7.1 give covariance of this whole chain under that translation and the indicated reflection.

For each basis vector in $E_4$ form a canonical cylinder at $k$ and propagate its complete source column to $m_0$. Let $B$ be the matrix of the resulting coordinates, including the unit. With $c^O_{m_0,n,R}$ the literal label's coordinate at the same offset, set

$$
 c_k=B^{-1}c^O_{m_0,n,R},\qquad
 Y_z(V)=a_k^{-4}\left[(c_k)_0+
 \sum_{\alpha>0}t_k^{-l_\alpha}(c_k)_\alpha f_\alpha(V;z)\right].
$$

Here $l_\alpha$ counts factors, $t_k$ is the source threshold and $f_\alpha$ is the stencil for the corresponding jet (§21, (21.9)). Invertibility and the normalization are those of (22.4) and Lemma 33.1, p. 337, including the forced complement in the propagated columns. The displayed cylinder itself is unmasked. The choice of history determines these data. This prescription does not assign numerical coefficients to an unspecified history.

With $V=U_k$, write $d_k=Y_x(V)-Y_y(V)$. The unit cancels. Equation (33.2) and boundedness on the fixed stencils give $|Y_z|\le C_k$ uniformly on the admitted tails. By the pullback on p. 340,

$$
 P_k=\mathbb E[Y_x\mid U],\qquad
 D_k=(1-\tau_u)P_k=\mathbb E[d_k\mid U],\qquad
 \langle f,D_k\rangle_\omega=\langle\mathbb E[f\mid V],d_k\rangle .
$$

The last equality needs only linearity and the shared law. For separated **products**, disjoint dependence regions give independent choices conditional on $U$ once $k$ is large. Their radii are bounded by $C_4 a_k+C\sum_{m>k}(J_m+1)a_{m-1}=o_k(1)$ (p. 340). This is where tag sharing matters.

## A target for a conditional variance estimate

Put $L=\ell^2 A/(\beta a^2)$ and $v_j=(1+L)^{-j}D_k$. For $m$ between $k$ and $n$ let $T_m f=\mathbb E[f(U)\mid U_m]$ and $d_m=\mathbb E[d_k\mid U_m]$. The Markov property gives

$$
 F_j=\langle d_m,T_m v_j\rangle,\qquad
 \|v_j\|^2=\|T_m v_j\|^2+\sum_{i=m+1}^n
 \mathbb E\operatorname{Var}(T_i v_j\mid U_{i-1}) .
$$

Indeed $T_{i-1}v_j$ is the conditional mean of $T_i v_j$ given $U_{i-1}$. Subtract consecutive norm squares. The identity has coefficient one at every step, without a derivative estimate on $T_i$.

One can also keep any exterior information $\mathcal B$ on fine links. Write $P$ for conditioning on $(\mathcal B,U_m)$. Conditional on $U_m$, the future readings towards $k$ are independent of all finer variables. Thus

$$
 F_j=\langle d_m,Pv_j\rangle,\qquad
 \|v_j-Pv_j\|^2\le\mathbb E\operatorname{Var}(v_j\mid\mathcal B).
$$

For the **exterior alone**, with $E_{\mathcal B}$ the projection, the exact cost of dropping its orthogonal component satisfies

$$
 |F_j-\langle E_{\mathcal B}D_k,E_{\mathcal B}v_j\rangle|
 \le\|D_k\|\thinspace \|(1-E_{\mathcal B})v_j\|.
$$

These finite identities allow control of part of the variance using the bare Wilson conditional law. The unresolved quantity is the norm and spectral behavior of the surviving mean as the exterior is removed. Conditioning on the full coarse field alone gives a different conditional law. All ordered limits here and below refine at fixed $R,k$ first, then increase $R$ along the chosen subsequence, with $k$ fixed.
