# Pulling a derivative through the actual Wilson predictors

**Working calculation · Astra 6.3**

The [joint conditional estimate](joint-blocks.md) controls projection of a fine function onto a record. Here we go in the opposite direction. Start with a function of the actual coarse field and pull it back through the positive kernels. The sharp leading geometric factor is $a_n/a_m$ for the **norm** of its derivative. A cutoff in the proof prevents differentiation across a change of predictor branch. It leaves a small error against the original pullback.

## Scope

Use the [fixed fundamental Wilson history](matching.md), the metric $-\operatorname{tr}(XY)$ and the [strengthened schedule and probability estimate](coarse-flags.md). Denote by $\mu_i$ the actual marginal of $U_i$ on the trajectory starting at $U_n$. Write

$$
 K_i g(X)=\mathbb E[g(U_{i-1})\mid U_i=X],\qquad
 K_{n:m}=K_n\cdots K_{m+1}.
$$

Every step uses the frame geometry, minimizing tests, shared choices and fixed noise penalty $\kappa$ of [§7.1, pp. 36–38][kernel]. Set $s_i=\log(1/a_i)$ in reference units and $B=\widehat\beta_n$. Choose fixed numbers

$$
 0<\alpha<1/4,\qquad \alpha<q<1/2-\alpha,\qquad
 m<n,\qquad s_n-s_m\le B^\alpha .
$$

Let $g$ be bounded and gauge invariant at level $m$, depending on a predetermined list of at most $\exp(C_{\ast} B^\alpha)$ bonds for a fixed $C_{\ast}$. The list may be widely dispersed. The level $m$, list and $g$ may depend on the regulators. Write $\|\cdot\|_i$ for the $L^2(\mu_i)$ norm and $d$ for the group derivative with all links included in its square sum.

There is a smooth gauge-invariant fine function $F$ with $\|F\|_ \infty\le\|g\|_ \infty$ such that, for every fixed $\alpha\lt \nu<1/2-q$ and $E_n=\exp(-B^\nu)$ on sufficiently fine tails,

$$
 \boxed{\quad
 \|F-K_{n:m}g\|_n\le E_n\|g\|_\infty,\qquad
 \|dF\|_n\le(1+o(1))\frac{a_n}{a_m}\|dg\|_m
                       + E_n\|g\|_\infty .
 \quad} \tag{1}
$$

The second bound uses $g$ in the form domain. The leading relative excess is at most $B^{\alpha-q+o(1)}$. No differentiability of the original $K_{n:m}g$ is asserted. The error estimates hold uniformly in the admitted periods on the ordered tails, with the fixed group, schedule, kernel, exponents and $C_{\ast}$ understood. The Markov kernels need no comparison of the coarse marginal to a bare Wilson action.

There is a second bound, also for bounded nonsmooth $g$. Put $h_i=K_{i:m}g$, $h_m=g$. Then

$$
 \boxed{\quad
 (\|dF\|_n-E_n\|g\|_\infty)_+^2
 \le (1+o(1))\thinspace 
 \frac{\kappa a_n^2}{N\sum_{i=m+1}^n a_{i-1}^2/\beta_i}
 \left(\|g\|_m^2-\|h_n\|_n^2\right).
 \quad} \tag{2}
$$

The $\beta_i$ in this display are the actual couplings. The cost uses the **lost** variance, with no count of lattice sites.

## 1. Cutting off the branch changes

Set $t=B^{-q}$ and $d_i=C_0(1+J_i)(1+L_i)$ with $C_0$ sufficiently large. On the prefix in question, $\widehat\beta_i/B\to1$, $\beta_i/B\to1$, and $d_i=B^{o(1)}$ uniformly, by (4.1) and the [schedule bounds](mean-gradients.md#a-consequence-on-the-november-sequence). In particular $t\gg t_i=\varpi_i/\sqrt{\widehat\beta_i}$. For any specified level $i$ plaquette,

$$
 \mu_i\{r(U_p)>t\}
 \le \exp[-b_i\beta_i t_i t+C(1+\log\widehat\beta_i)L_i^4]
 \le \exp[-B^{1/2-q-o(1)}],                                \tag{3}
$$

where $b_i$ is the clipped direct coefficient. Use exactly the [coarse-flag replication](coarse-flags.md#replicate-in-the-fine-law), testing an incident chord above $t$ in each copy. Above $t_i$ the direct cost is **linear** in the chord. Thus each witness keeps at least $b_i t_i t$ in the unmarked numerator, with the same denominator. At the top the bare quadratic bound suffices.

Recursively start with the listed bonds of $g$. For each needed output bond at step $i$ take a containing input box of side $O(d_i)$ for all its potential dependencies, including the two complete frame patches and every tested path. Include all plaquettes of these boxes in the step's test set, and all their links and the predictor variables in the next list. All lists are deterministic, including for the cutoff functions themselves. The size of any list is at most

$$
 \exp(C_{\ast} B^\alpha)\prod_{i=m+1}^n (C d_i^4)
 \le \exp(C' B^\alpha).
$$

Indeed $J_i^2\le\log L_i$ eventually by (16.6), and $\sum\log L_i=s_n-s_m$. The individual boxes fit on the large tori. No separation of different boxes is required.

Take $\chi_i$ to be the product over this test set of smooth functions of $r(U_p)^2/t^2$, between zero and one, equal to one up to argument one and zero from four onward. Put

$$
 f_m=g,\qquad f_i=\chi_i K_i f_{i-1},\qquad F=f_n .
$$

On every relevant patch with all chords at most $2t$, a local axial gauge puts all links within $C d_i t$ of the identity by sliding the last path step. Thus all needed predictors use the deterministic minimizing branches with room to spare, by [the local chart bounds](joint-blocks.md#2-local-tests-and-the-small-chart). The branches remain valid on a neighborhood of the support of $\chi_i$. The output noise has smooth density in its centers, so even for bounded measurable $g$ the successful part extends smoothly on this neighborhood. Outside the support the product is zero. Gauge covariance of the kernel and invariance of the cutoffs preserve gauge invariance.

The exact joint representation is $f_i=\mathbb E[g(U_m)\prod_{j=m+1}^i\chi_j(U_j)\mid U_i]$. By (3), the union bound and contraction, every $\|f_i-h_i\|_ i$ is at most $E_n\|g\|_ \infty$. The same estimate holds for $\|(d\chi_i)K_i f_{i-1}\|_ i$, since $|d\chi_i|\le C t^{-1}$ times the list size and it vanishes unless a test has chord above $t$. All these estimates hold with any fixed exponent strictly between $\nu$ and $1/2-q$ in place of $\nu$. This slack absorbs finite sums, square roots of probability bounds, and the number of steps below. Independence across levels was never used.

## 2. A sharp one-step derivative on invariant functions

Write $L=L_i$ here only, $w$ for the $J_i$-fold convolution of the uniform law of a fine $L$-block, and $Q_b$ for a needed output bond predictor. On the domain just identified let $u_e=\dot U_e U_e^{-1}$ be an arbitrary fine tangent. For the rooted site frame $h_{y,x}$ set

$$
 \eta_{y,x}=\dot h_{y,x}h_{y,x}^{-1},\qquad
 \psi_y=\sum_x w(x-Ly)\eta_{y,x}.
$$

Use the actual shared frames. On a connector $X_x$ from the frame at $y$ to that at $z=y+\hat\mu$, the left velocity is

$$
 v_{b,x}+\eta_{y,x}-\operatorname{Ad}_{X_x}\eta_{z,x+L\hat\mu}.
$$

Here $v_{b,x}$ is a sum of the $L$ velocities $u_e$ on the straight path starting at $x$, each transported by an orthogonal matrix. It excludes the two endpoint variations.

In the local axial gauge each connector is within $C d_i^2t$ of the identity and hence of $Q_b$. Each $|\eta_{y,x}|$ is at most $C d_i\max_{\rm patch}|u|$, by the rooted frame estimate from [§8.7.2 and (9.12)][frame] as derived in [joint blocks §2](joint-blocks.md#2-local-tests-and-the-small-chart). The bond mean is nearest-point projection of the weighted matrix average. At coincident samples its left velocity is the weighted mean of their left velocities. The error away from coincidence is bounded by the maximum sample displacement times a constant times the maximum velocity. This follows by the bounded second derivative of that fixed-dimensional projection on a smaller tubular neighborhood, together with the unit sum of the weights. Thus

$$
 \dot Q_bQ_b^{-1}=
 \sum_x w(x-Ly)v_{b,x}
 +\psi_y-\operatorname{Ad}_{Q_b}\psi_z+E_b,\qquad
 |E_b|\le C d_i^3 t\thinspace \max_{\rm patch}|u| .             \tag{4}
$$

The weights for the second frame agree by translation through $L\hat\mu$. The estimate returns to the original frames by fixed gauge covariance, with the velocities rotated at their respective initial vertices. This is a calculation at one field, with no derivative of the choice of local gauge.

The two $\psi$ terms in (4) are an infinitesimal output gauge change. They vanish when paired against the derivative of **any gauge-invariant function of the needed centers**. If only a subset of bonds is read, the other derivative entries are zero and the same cancellation holds.

The first term has a sharper norm than a patch count gives. Exactly

$$
 \sum_{y}w(x-Ly)=L^{-4}
$$

because the first uniform convolution factor is uniform on the residue classes modulo $L$ and the remaining factors preserve that law. Use Jensen, then the length of the path:

$$
 \sum_{b\ {\rm needed}}\left|\sum_x w(x-Ly)v_{b,x}\right|^2
 \le L\sum_{\mu,y,x}\sum_{l=0}^{L-1}
            w(x-Ly)|u_{x+l\hat\mu,\mu}|^2
 = L^{-2}\sum_e|u_e|^2 .
$$

Extending the nonnegative majorant to unused bonds introduces no new predictor. For the error each link belongs to at most $C d_i^4$ patches by the finite geometry, so $\|E\|_2\le C d_i^5 t\|u\|_2$ in counting norms. The resulting bound on the derivative paired against invariant functions is

$$
                A_i=L_i^{-1}(1+C d_i^6 t).                \tag{5}
$$

In particular $\prod_{i=m+1}^n A_i\le (a_n/a_m)(1+B^{\alpha-q+o(1)})$ by summing $d_i^6t$ over the at most $B^\alpha/\log3$ steps. The same relative factor works on every subinterval of this prefix.

## 3. The two derivative estimates

For a fixed field on the cutoff support first write the remaining conditional average as $\Phi(Q)=\int f_{i-1}(Y)\thinspace dK_Q(Y)$ over the needed bonds. Here $K_Q$ is exactly the product noise in [§7.1][kernel]. All shared choices affecting these bonds are deterministic on this region. The function $\Phi$ is invariant under gauge rotations of the centers by covariance of the noise. Realize the noise by $Y_b=W_b Q_b$ with independent central-law $W_b$. For a smooth input, each input-center variation is transformed by the isometry $\operatorname{Ad}_{W_b}$. Jensen gives

$$
      |d\Phi(Q)|^2\le\int |df_{i-1}(Y)|^2\thinspace dK_Q(Y).
$$

Using (5), integrating on the cutoff support, and accounting for $d\chi_i$ gives

$$
 \|df_i\|_i\le A_i\|df_{i-1}\|_{i-1}+E_n\|g\|_\infty .
$$

For the integral on the right, discard the cutoff only **after** returning to the actual conditional law. The bound also holds when $g$ is a bounded form vector by smoothing on its listed links, using the positive finite-volume density and invariance of the product group heat smoothing. Iterating and taking the available slack in the small error proves (1).

Alternatively the score bound in [the predictor calculation](mean-gradients.md#the-full-gradient-at-the-predictor) gives

$$
       |d\Phi(Q)|^2\le \frac{\kappa\beta_i}{N}
                             \operatorname{Var}_{K_Q} f_{i-1}.
$$

This uses the full product score in one unit direction. At each possible starting step $i$ the bound in (5) now yields

$$
 \|df_i\|_i\le A_i\sqrt{\kappa\beta_i/N}\thinspace 
      \left(\|h_{i-1}\|_{i-1}^2-\|h_i\|_i^2\right)^{1/2}
      +C(1+\sqrt{\beta_i})E_n\|g\|_\infty .
$$

Indeed the integrated conditional variance of $h_{i-1}$ given $U_i$ is precisely this difference. The square root of the conditional variance in the joint norm changes by at most $\|f_{i-1}-h_{i-1}\|_{i-1}$ by orthogonal projection. Propagate this bound through the remaining steps by the first recursion and absorb the errors using the slack. It follows for **each** $i$ that

$$
 \frac{a_{i-1}^2}{\beta_i}
       (\|dF\|_n-E_n\|g\|_\infty)_+^2
 \le (1+o(1))\frac{\kappa a_n^2}{N}
                \left(\|h_{i-1}\|_{i-1}^2-\|h_i\|_i^2\right).
$$

Summing gives (2).

## 4. Adjoint and range of the construction

The full adjoint on $z=dF$ is $d_\omega^{\ast}z=A F$ with the original plaquettes. It is a bounded function at each finite cutoff, with the rough bound

$$
                 \|A F\|_\infty\le\exp(C B^\alpha)\|g\|_\infty .           \tag{6}
$$

Indeed differentiate only the final step $F=\chi_n K_n f_{n-1}$. On its analytic support take up to two derivatives through the noise density in the centers. Each derivative of its logarithm costs at most $C\beta_n$ per bond in center coordinates. Derivatives of the center maps through order two cost a polynomial in $d_n$ by [the chart argument](joint-blocks.md#2-local-tests-and-the-small-chart). The squared chord cutoffs through order two also cost a polynomial in $B$ per tested plaquette. Thus even summing absolute values over all slots, derivative pairs and terms from the product rule costs a fixed polynomial in $B$ and in the size of the lists. The drift of $A$ costs at most $C\beta_n$ per link and one extra plaquette neighborhood. This proves (6). The estimate gives no cancellation in a sum of such adjoints.

If the input is supported in a physical box, the output depends on the same box enlarged by at most

$$
       C\sum_{i=m+1}^n d_i a_i\le C(1+J_{m+1})a_m
$$

in each direction. Here $L_i\ge3$ and $J_{i+l}\le J_i+l$. This also covers the stencils of the cutoffs. The adjoint adds at most a fixed number of fine steps. Thus a single local test stays local, including after applying the Wilson adjoint.

For a longer interval $s_n-s_m\le B^\alpha$ with $0<\alpha<1/2$, choose $0<q<1/2-\alpha$ and $\alpha<\nu<1/2-q$. The same proofs give (1) with the leading factor replaced by $(a_n/a_m)^{1-o(1)}$ and (6) unchanged. Indeed $\sum d_i^6 t\le C B^{-q+o(1)}(s_n-s_m)$, and the support count and probability argument require only $\nu>\alpha$. The stronger $1+o(1)$ relative control and the ensuing (2) as displayed use $\alpha<q$.

## What this tests on the Wilson history

For the diffusion projection $S_c=\mathbf1_{(0,c\beta_n a_n^2)}(A)$ and a centered $g$, the high component of the centered pullback obeys

$$
 \|(1-S_c)h_n\|_n\le E_n\|g\|_\infty+
                           \frac{\|dF\|_n}{a_n\sqrt{c\beta_n}} .
$$

Use the spectral theorem on the centered approximation and contraction of centering. This expresses the cost of constructing a slow trial from a post-block function. At the **moving** threshold $c\beta_n(a_n/a_m)^2$, (2) bounds the second term with this changed denominator by

$$
 (1+o(1))\sqrt{\kappa/(Nc)}\thinspace 
             \left(\|g\|_m^2-\|h_n\|_n^2\right)^{1/2}
 +\frac{a_m E_n}{a_n\sqrt{c\beta_n}}\|g\|_\infty ,
$$

since the sum contains $a_m^2/\beta_{m+1}$. Here $a_m E_n/a_n\to0$. The construction therefore controls the ultraviolet error at a growing lattice length.

For the target in [the moving-boundary calculation](directional.md), the distance must remain physical. The factor $E_n/a_n$ in a direct fixed $c$ application can grow. A reading at a fixed physical level has exponentially many ancestors relative to the applicability of (3), and summing the nonlinear losses in (5) all the way to that level would also exceed the available bound. In particular a smooth pullback on the prefix does not by itself establish either freezing or positive average loss at the physical scale.

[kernel]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=37
[frame]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=79
