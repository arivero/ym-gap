# The transverse curvature of the spatial Wilson marginal

**Working derivation · Astra 6.3**

**Full lattice.** [The count of low-curvature directions](spatial-spectrum.md) includes every time layer and all spatial plaquette terms. It has a four-dimensional leading law in the stated shrinking window.

What force remains on the two spatial slices after the temporal spins have been integrated out? The [range estimate](spin-screening.md#5-what-remains-on-the-spatial-links) shows rapid spatial decay of the induced interaction in mean. Here we compute its leading strength on the actual gauge-invariant directions. In particular we get a **positive curvature of order $\beta$ for one varying spatial slice**, simultaneously on a growing prescribed support. Moving both slices together has a separate family of low directions.

Use the [temporal spin law](temporal-spin.md#1-the-conditional-spin-law-and-its-lower-bound) on adjacent spatial connections $A,B$ and the same metric $-\operatorname{tr}(XY)$, $s^2=3/\beta$, $V_s=N^3$ spatial sites. In left-variation coordinates write

$$
      (D_A q)_{yz}=\operatorname{Ad}_{A_{yz}}q_z-q_y,\qquad
               Q_A=\operatorname{proj}_{\ker D_A^{\ast}},
$$

and likewise for $B$. The range of $D_A$ consists of infinitesimal gauge transformations, up to a common sign convention. We call $\ker D_A^{\ast}$ transverse. Take the positive temporal integral $K$ of [spin screening (5)](spin-screening.md#5-what-remains-on-the-spatial-links), without the magnetic half-weights. At the observed configuration set

$$
      H=s^2\nabla^2_{A,B}(-\log K),\qquad Q=Q_A\oplus Q_B .
$$

Use the Riemannian Hessian in the product metric, evaluating directions at that point. Do not differentiate the projections or the choices of frames. The expectations below are over the original Wilson configuration.

**Related work.** [SYLforge, *A sign change in the first correction to conditional Wilson link fluctuations*, §17, (25)][syl] removes scalar vertex gradients in a weighted Dirichlet calculation. [Ernest Yeung's mathphysics, YM-R269, (1)][force] and [YM-R272, (1)][forcebound] study projections of the step force onto observed slices for $SU(2)$. Our calculation concerns second variation of the integrated density on arbitrary spatial bonds of the full $SU(3)$ layer. It uses the two-sample estimate of [spin precision (1)](spin-precision.md) and the [midpoint expansion](spin-curvature.md#1-completing-the-square-before-averaging).

## 1. Three consequences

* On the entire spatial slice,

$$
  Q_A(I-H_{AA})Q_A\ge0,\qquad
       \frac1{V_s}\mathbb E\operatorname{Tr}\thinspace [Q_A(I-H_{AA})Q_A]
                                \le C s^2 .                       \tag{1}
$$

The same holds on $B$. This controls the total deficit in curvature summed over **all** transverse directions.
* Let $S$ be any predetermined set of $b$ positive bonds of one spatial slice. Let $\mathcal H_{\rm sp}$ be the unscaled Hessian of the negative log spatial marginal, with only that slice varied, including its magnetic plaquettes and both adjoining temporal integrals. For each fixed $\delta>0$, $b\le\beta^{1-\delta}$, on an event whose complement has probability smaller than every prescribed power of $1/\beta$,

$$
 \boxed{\quad
       s^2\mathcal H_{\rm sp}(v,v)\ge (2-o(1))\|v\|^2
       \quad \text{simultaneously for all }v=Q_Av
                      \text{ supported on } S .\quad}             \tag{2}
$$

The $o(1)$ can be chosen independent of the particular set of this size. The event may be intersected over polynomially many prescribed sets and slices. In particular the direction may depend on the observed fields.
* For **both** slices free, consider the ordered eigenvalues $\sigma_i$ of $Q H Q$ restricted to its transverse space. With $n=16 V_s$ that space has dimension $2n$ almost surely. We obtain

$$
      \boxed{\quad \frac1{V_s}\mathbb E
           \left(\sum_{i=1}^{n}|\sigma_i|
                        +\sum_{i=n+1}^{2n}|\sigma_i-2|\right)
                                   \le C s^2 .\quad}               \tag{3}
$$

Only the temporal integral is included in (3). There are equally many directions near zero and two at leading order. The estimate permits exceptional eigenvalues of either sign. No positive bound on the smallest joint eigenvalue is asserted.

## 2. A two-copy estimate for the spatial score

For $e=yz$ put $W_e=A_e V_z B_e^{-1}V_y^{-1}$ and $E_e=k(W_e)/s$, with $k$ the Lie projection in the [local Wilson calculation](local-wilson-limit.md). Define

$$
           R_y=\operatorname{Ad}_{V_y},\qquad
           \widetilde E_e=-R_y^{\ast} E_e,\qquad F=(E,\widetilde E).
$$

The vector $F$ is $s$ times the gradient in $A,B$ of the negative log unintegrated temporal weight. Indeed under $A_e\mapsto e^{t v_e}A_e$, $B_e\mapsto e^{t w_e}B_e$ the plaquette becomes $e^{t v_e}W_e e^{-t R_y w_e}$. The second field is the electric field of the reversed step, since its plaquette is $V_y^{-1} W_e^{-1}V_y$.

Form $F'$ with an independent temporal sample given $\mathcal X$. For $D=D_A\oplus D_B$ we obtain

$$
        F'-F=D q+\mathcal R,\qquad
                 \sup_e\|\mathcal R_e\|_p\le C_p s
                        \quad(1\le p<\infty).                     \tag{4}
$$

The site field $q$ need not be observed. At each site let $s q_y^A$ be the small logarithm of $V'_ y V_y^{-1}$ after removal of its nearest center, set to zero outside a fixed small neighborhood. Define $s q_y^B$ the same way for $(V'_ y)^{-1} V_y$. Their $p$-th norms are $O_p(s)$ before dividing by $s$, by [spin precision (1)](spin-precision.md) and the local inverse of the adjoint modulo center. For any one bond the labels at its ends agree outside an event negligible at every order, by the electric chord bounds and the relative plaquette identity of [spin precision §4](spin-precision.md#4-a-common-center-on-a-connected-patch). The same holds for the reversed step.

On this event $W'_ e=\exp(s\operatorname{Ad}_ {A_e}q_z^A)W_e\exp(-s q_y^A)$. Taylor expansion of $k$ gives (4) on the first slice. The error is bounded by a constant times

$$
        s(|q_y^A|+|q_z^A|)^2+
                           r(W_e)(|q_y^A|+|q_z^A|).
$$

Use the [chord moments](local-wilson-limit.md#2-uniform-moments) and Hölder. On the exceptional event all terms cost at most $C/s$ per bond by the cutoff on the logarithm and compactness. Apply the same proof to the reversed step. This argument obtains (4) per bond **without** a union bound over the spatial torus. It also extends [temporal spin (18)](temporal-spin.md#8-which-electric-information-do-the-two-slices-retain) to the exact covariant gradient in the measured spatial links.

Consequently

$$
    \mathbb E\operatorname{Tr}
                [Q\operatorname{Cov}(F\mid\mathcal X)Q]
        =\tfrac12\mathbb E\|Q(F'-F)\|^2
        \le \tfrac12\mathbb E\|\mathcal R\|^2\le C s^2 V_s.         \tag{5}
$$

For unit transverse tests supported on $b$ specified bonds, the supremum of the conditional quadratic form is bounded by $\tfrac12\mathbb E[\sum_{e\in S}|\mathcal R_e|^2\mid\mathcal X]$. Its $p$-th norm as a random function of $\mathcal X$ is at most $C_p b s^2$. The support can be disconnected. This uses exactly $D^{\ast}v=0$ on the whole grid, including at the support boundary.

## 3. Direct second variation and a single free slice

Differentiating the normalized integral twice gives

$$
               H=\mathbb E[H_{\rm dir}\mid\mathcal X]
                                   -\operatorname{Cov}(F\mid\mathcal X),
$$

where $H_{\rm dir}$ is the negative second derivative of $\sum_e\operatorname{Re}\operatorname{tr} W_e$. For $w=0$ it is the sum of $-\operatorname{Re}\operatorname{tr}(v_e^2 W_e)$. This lies below $\sum_e |v_e|^2$ since $-v_e^2$ is positive Hermitian. Its deficit is nonnegative and at most $C\sum_e r(W_e)^2 |v_e|^2$ by the Hermitian part of $I-W_e$. Thus (5) and the chord bound give (1).

For support $S$ the $p$-th norm of the supremum of the direct deficit over unit vectors is bounded by $C_p b s^2$ by summing the local bounds. The same holds for the covariance by (5). Use this on both neighboring temporal integrals. At $b\le\beta^{1-\delta}$ their combined deficit has norm $O_p(\beta^{-\delta})$ for each fixed $p$. Markov at tolerance $\beta^{-\delta/2}$ gives negligible exceptional probability.

Include the spatial magnetic plaquettes of the slice. On a face, cycle and transport the four tangent factors to one base so the word is $\prod_{i=1}^4\exp(tu_i)\thinspace U_p$ with $\|u_i\|$ equal to the corresponding bond length of the variation, including inverse links. At $U_p=I$ the negative real trace Hessian is $|\sum_i u_i|^2$. Replacing $I$ in the second derivative by $U_p$ costs at most $C r(U_p)\sum_i|u_i|^2$. This uses the fixed transports at the evaluation point. For all faces meeting $S$ the chord is at most $s|\log s|$ outside a negligible event. Each bond belongs to a bounded number of faces. The scaled magnetic term therefore loses only $o(1)$ in the lower bound. This proves (2). The spatial marginal and the conditional density of that slice given all other spatial slices have the same Hessian in its own variables.

## 4. Both slices free

In the two-slice variation of §2 set $u_e=R_yw_e$ for $e=yz$ and take the orthogonal bond transport

$$
     O_e=\operatorname{Ad}_{\exp(k(W_e)/2)}R_y,\qquad
             \bar O=\mathbb E[O\mid\mathcal X]
$$

with $O$ block diagonal over bonds. The direct quadratic form differs from $\sum_e|v_e-O_e w_e|^2$ by at most

$$
           C\sum_e r(W_e)^2 (|v_e|^2+|w_e|^2).
$$

Indeed the mixed part is $2\operatorname{Re}\operatorname{tr}(v_e W_e u_e)$. Its linear correction at identity equals $\operatorname{Re}\operatorname{tr}(v_e[k(W_e),u_e])$ to second-order error because the generators are anti-Hermitian. This gives the plus sign in the exponent of $O_e$. The hermitian terms use §3. Extend the quadratic remainder by compactness.

Let $B_0=Q_A\bar O Q_B$ between the transverse spaces. In trace norm on their direct sum, the preceding direct bound and (5) imply

$$
      \mathbb E\left\|Q H Q-
         \begin{pmatrix} I&-B_0\\-B_0^{\ast}&I\end{pmatrix}\right\|_1
                                               \le C s^2 V_s .    \tag{6}
$$

Indeed the direct errors have bounded block dimension and the covariance is positive semidefinite. The loss of squared norm under the off-diagonal contraction satisfies

$$
           \mathbb E\operatorname{Tr}_{Q_B}(I-B_0^{\ast} B_0)
                                                   \le C s^2 V_s. \tag{7}
$$

First, $\mathbb E\operatorname{Tr}(I-\bar O^{\ast}\bar O)=\mathbb E\|O-\bar O\|_{\rm F}^2\le C s^2V_s$. Compare $O_e$ with $R_y$ by the chord bound and then use [the adjoint estimate](temporal-spin.md). The remaining term in (7) is the mean squared Frobenius norm of $(1-Q_A)\bar O Q_B$, bounded by that of $(1-Q_A)O Q_B$ by Jensen.

Here is the bound for this last term, which includes arbitrarily soft spatial modes. At sites use the orthogonal map $R=\operatorname{diag}(R_y)$. For every array $a$ on the bottom sites, one has on $e=yz$

$$
    |(O^{\ast} D_A a-D_B R^{\ast} a)_e|
                   \le C r(W_e)(|a_y|+|a_z|).                    \tag{8}
$$

For $R_y^{\ast}$ in place of $O_e^{\ast}$ this follows by rearranging $A_e V_z=W_e V_y B_e$. The change to $O_e^{\ast}$ has the same cost. Let $a_j$ be an orthonormal eigenbasis of $D_A^{\ast}D_A$ with eigenvalues $\lambda_j$. The squared norm is

$$
        \|Q_B O^{\ast}(1-Q_A)\|_{\rm F}^2
             =\sum_{\lambda_j>0}\lambda_j^{-1}
                                      \|Q_B O^{\ast}D_A a_j\|^2 .
$$

Each summand is at most one. For $\lambda_j\ge s^2$ apply (8), using $Q_B D_B=0$. The kernel diagonal bound

$$
    \sum_j\frac{|a_j(y)|^2}{\lambda_j+s^2}
                      \le 8 g_s(0)\le C                            \tag{9}
$$

is deterministic. The nearest-neighbor walk in the covariant inverse transports by isometries, so its blocks are majorized by those of the scalar massive Green function as in [temporal spin (7)](temporal-spin.md#3-estimates-for-the-spatial-inverse). The scalar bound here uses $Ns\to\infty$ in spatial dimension three. Since $1/\lambda_j\le2/(\lambda_j+s^2)$ in this range, the contribution is at most $C\sum_e r(W_e)^2$. The remaining eigenvalues below $s^2$ number at most $2s^2$ times the sum over $y$ in (9). Their total contribution is at most $C s^2 V_s$. This proves (7) after averaging. There is no lower spectral bound assumed on the covariant spatial Laplacian.

The two transverse ranks are both $n=16 V_s$ almost surely. A null site vector of $D_A$ would be parallel, so its value at one base point commutes with every holonomy there. Under product Haar two edge-disjoint elementary loops at that base give independent Haar holonomies. Almost surely the first has simple eigenvalues, and in its eigenbasis all entries of the second are nonzero. Any commuting traceless skew-Hermitian matrix is zero. The exceptional set remains null under the finite Wilson law by absolute continuity. There are $8 V_s$ site variables and $24 V_s$ spatial bond components. The same proof applies to $B$.

If the singular values of $B_0$ are $b_i\in[0,1]$, the comparison matrix in (6) has eigenvalues $1-b_i$ and $1+b_i$. Their total deviation from the two lists of zeros and twos is $2\sum_i(1-b_i)\le2\operatorname{Tr}(I-B_0^{\ast}B_0)$. A self-adjoint perturbation changes the ordered eigenvalue list in absolute sum by at most its trace norm. This follows by adding its signed rank-one spectral terms one at a time and using monotonicity and the trace for each term. Equations (6)–(7) now give (3).

The [matrix control](../controls/spin_screening.py) checks the mixed sign in the midpoint expansion and the comparison of the two transverse spaces. The physical issue left by (2)–(3) is the cost of changing **many successive slices together**. In particular a positive one-slice Hessian at typical fields does not bound the decay of these joint motions.

## 5. Growing together for a finite time interval

A first control of the common motions follows by keeping their actual variation in time. Fix $\delta>0$. On a prescribed run of $m$ consecutive spatial slices let the transverse tangent on each be supported on a prescribed set of at most $b$ bonds, possibly at different locations. Set the tangent to zero on the two adjoining slices. Assume

$$
                  m\le\beta^{1/4-\delta},\qquad
                  b m^2\le\beta^{1-\delta}.
$$

Outside a negligible event, the Hessian of the full negative log spatial marginal $\mathcal V_{\rm sp}$ satisfies, simultaneously for those directions,

$$
     s^2\nabla^2\mathcal V_{\rm sp}(v,v)
          \ge (1-o(1))\thinspace 4\sin^2\frac{\pi}{2(m+1)}
                                      \sum_{j=1}^m\|v_j\|^2 .     \tag{10}
$$

This includes motions chosen after observing the spatial links. For each of the $m+1$ interfaces the expectation of the direct square in §4 is at least $(\|v_{j+1}\|-\|v_j\|)^2$ by orthogonality of $O$. Its error and the conditional covariance on the two supports cost at most $\beta^{-\delta/2}m^{-2}$ times their summed squared norm except with negligible probability. Indeed their $p$-th norms as worst unit errors are bounded by $C_p b s^2$ by (4)–(5) and the chord bound. The stated threshold is larger by order $\beta^{\delta/2}$ or more. Apply Markov with any sufficiently high fixed power and sum the failure probabilities over the polynomial list of interfaces. The magnetic lower error per layer from §3 costs at most $C s|\log s|=o(m^{-2})$. Finally the ordinary Dirichlet difference form on the scalar sequence $\|v_j\|$ with zero endpoints has first eigenvalue $4\sin^2(\pi/(2(m+1)))$ by the sine basis. This proves (10).

These time lengths grow in lattice units and shrink in physical units. For $m=1$ the sine factor is two, recovering the constant in (2). The bound concerns the Hessian at the sampled field, without assuming convexity throughout a chart of field configurations.

[syl]: https://github.com/SYLforge/yang-mills-spectral-tests/blob/e4bcb80dd2d15b0eca19433ea88831e34da5c507/papers/tube-response.tex#L386-L405
[force]: https://github.com/ernestyalumni/mathphysics/blob/76aec828cbe46f45acd05829c79aa6d6d733a4a2/docs/plans/yang-mills-mass-gap/notes/YM-R269-mirror-limit.md
[forcebound]: https://github.com/ernestyalumni/mathphysics/blob/76aec828cbe46f45acd05829c79aa6d6d733a4a2/docs/plans/yang-mills-mass-gap/notes/YM-R272-mirror-rate.md
