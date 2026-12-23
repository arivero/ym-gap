# Can the time scale of the certificate be too short?

**Working calculation · Astra 6.3**

There are two distinct questions here. Does the signal fall exponentially with **physical separation**? Do the chosen link dynamics move that signal at the **specified update time**? A positive answer to the second gives a positive answer to the first by [the moving-boundary comparison](directional.md). For the converse there is a specific logarithmic issue. We quantify it first on the actual Wilson history and then in a separate weak-field calculation.

## 1. A necessary response of a fixed observation

Use the [fixed exterior observations](exterior-observation.md) and all their schedule assumptions. Put $B_i=\widehat\beta_i=\bar\beta+b_0s_i$, $s_i=\log(1/a_i)$, $b_0=33/(4\pi^2)$ and $\lambda_n=3\pi^2a_n^2/(8h^2)$. At fixed $R,m$ let $f$ be a fixed continuous invariant function of $U_m$ and $f_n=K_{n:m}f$ its pullback by the original positive kernels. Use $H_n$ for the rate-one link generator. If the requested $\rho$ is positive, there exist such $R,m,f$ for which

$$
          \limsup_n
           \left\langle f_n,\frac{H_n}{H_n+\lambda_n} f_n\right\rangle>0 .
                                                                    \tag{1}
$$

One may take $f$ from a countable dense list of smooth invariant polynomials at that fixed stop. Indeed otherwise all fixed observations freeze by contraction and uniform approximation, which would give $\rho=0$ by [exterior (4)](exterior-observation.md#3-using-it-in-the-loss-test) and [the full comparison](full-link-comparison.md). No assertion that a particular smooth polynomial must move follows.

A necessary consequence of (1) is that for **every** $u_n$ with $\|u_n-f_n\|\to0$,

$$
             \limsup_n a_n^{-2}\langle u_n,H_n u_n\rangle>0.        \tag{2}
$$

It follows by using $u_n$ in the variational formula for (1). Thus a way to refute the proposed test is to construct low-cost approximations for the fixed observations. There is no need to prove a bound for every configuration-space vector, nor even for the unmodified pullbacks. The exact test (1) permits the coarse level and observation to be fixed before taking the fine limit.

To see the logarithmic precision required, consider a bound of the form

$$
   \langle u_n,H_nu_n\rangle
     \le C_{R,m,f}\thinspace \frac{a_n^2}{B_n}
       \prod_{i=m+1}^n
        \left(1+\frac{\alpha_i\log L_i}{B_i}\right),
     \qquad 0\le \alpha_i\le C .                                  \tag{3}
$$

A finite change at the beginning is immaterial. The logarithm of the product is

$$
    \frac1{b_0}\sum_{i=m+1}^n \alpha_i\log(B_i/B_{i-1})+O(1).
$$

Indeed $B_i-B_{i-1}=b_0\log L_i$. The sum of the squared relative increments converges since $B_i$ grows at least linearly and $\log L_i=B_i^{o(1)}$. If the logarithmically weighted upper average of $\alpha_i$ is strictly less than $b_0$ for every fixed observation, (3) contradicts (2). For example $\limsup_i\alpha_i<b_0$ for each such trial suffices. One can add errors summable in the logarithm. In a diffusion version with the energy measured by $\|du_n\|^2$ the prefactor is $a_n^2$ and the shift is proportional to $\beta_n a_n^2$, giving the same comparison. The [proved color bound](quadratic-pullback.md) retains $B_i^{-1+o(1)}$ per step. It does **not** give (3) with bounded coefficients.

## 2. A quadratic calculation on a transverse Gaussian shell

Here is a test of the size and sign of that budget. It is an optimization in a specified continuum quadratic model. Its use for the exact marginal, its nonlinear predictors and the full lattice Dirichlet form is an open step.

Use the construction metric $-\operatorname{tr}/N$ in this section so that the free small-field covariance is $g^2$ times the transverse propagator and $C_A=2N^2$ in $b_0=11 C_A/(24\pi^2)$. The fixed factor in the link diffusion metric does not enter the relative cost. For a constant color one-form $h_\mu$ of unit norm let $K_\mu=-i\operatorname{ad}_ {h_\mu}$ on the complexified color space. These matrices are Hermitian and $\sum_\mu\operatorname{tr}K_\mu^2=C_A$. For $k\ne0$ write

$$
 r=|k|,\quad n=k/r,\quad P=I-nn^\mathsf T,\quad Q=nn^\mathsf T,\quad
 C(k)=P/r^2,\qquad
 \dot C(k)=\sum_\mu K_\mu\partial_{k_\mu} C(k).
$$

Identity tensors on the other space are suppressed. Write $K$ for the row of color maps and $K_n=\sum n_\mu K_\mu$.

Consider a Hermitian response $B(k)$ with the real-field symmetry $B(-k)=\overline{B(k)}$. Impose the longitudinal constraint

$$
                   Q B P=r^{-1} n K P .                          \tag{4}
$$

The transverse block $P B P$ is free. On an annulus $\Lambda/L<r<\Lambda$ compute

$$
   \mathcal I(B)=\int\left\{
       \operatorname{Tr}(B C B)-\operatorname{Tr}(B\dot C)
                          \right\}\frac{d^4k}{(2\pi)^4}.          \tag{5}
$$

All traces here include both indices. There is no $QQ$ cost.

**Origin of the model.** With variations $[\omega,A]-\partial\omega$, a scalar response with linear part the constant $h$ has mixed quadratic term satisfying
$B(A,\partial\omega)=\langle h,[\omega,A]\rangle$
if the pure gauge change cancels on nonconstant gauge parameters at this order. On transverse $A$ this gives (4) by Fourier transformation. In the model also impose a unit response through order two to the affine infinitesimal change $h-[x\cdot h,A]$. Writing the readout as a linear term plus $\tfrac12 B(A,A)+\tfrac16 D(A,A,A)$, this fixes the contracted cubic

$$
                 \tfrac12 D(A,A,h)=-B(A,-[x\cdot h,A]).
$$

The change of covariance in the shell interior from the second argument on the right is the commutator of $\sum K_\mu\partial_{k_\mu}$ with the covariance multiplier, giving $\dot C$. The squared derivative cost at order $g^2$ has one square of the linear derivative $BA$ and this cubic cross term, with the factor two on the latter. These give the two terms in (5). This motivation uses an affine variation on the cover. Equation (5) specifies only the interior coefficient. Cutoff surfaces, finite-period gauge frames and conditional normalizations are outside the model. One cannot read (4) and this affine cubic condition directly into a finite noisy step.

**Optimization.** Differentiation gives

$$
        Q\dot C P=-r^{-3}nKP,\qquad
        P\dot C P=-2r^{-3}K_n P,\qquad Q\dot C Q=0 .
$$

Substituting (4) and using the Hilbert–Schmidt norm gives the pointwise identity

$$
 \operatorname{Tr}(B C B-B\dot C)
   =\frac{\|PBP+r^{-1}K_n P\|_{\rm HS}^2}{r^2}
      +\frac{3\|KP\|_{\rm HS}^2-\|K_nP\|_{\rm HS}^2}{r^4}.        \tag{6}
$$

In the last norm $K_nP$ is the tensor product of the color matrix and the transverse projector. In $\|KP\|$ it is the projected row. The three copies of the longitudinal cost come from one square and two off-diagonal terms of the covariance derivative. In particular dropping the cubic cross term changes the answer.

The angular mean of $\operatorname{tr}K_n^2$ is $C_A/4$. Thus both $\|KP\|_ {\rm HS}^2$ and $\|K_nP\|_ {\rm HS}^2$ average to $3C_A/4$. The radial integral of $r^{-4}$ with the displayed normalization is $\log L/(8\pi^2)$. The minimum is attained at $PBP=-r^{-1}K_nP$. We get

$$
 \boxed{\quad
  \frac{\inf \mathcal I}{\log L}=\frac{3C_A}{16\pi^2}
                                =\frac9{22} b_0,\qquad
  \frac{\mathcal I(PBP=0)}{\log L}=\frac{9C_A}{32\pi^2}
                                =\frac{27}{44} b_0 .
 \quad}                                                         \tag{7}
$$

Both choices have the required reality. For any other response the full additional price is the nonnegative square in (6). In particular the minimum is **not an upper estimate** on an unknown response. With the opposite sign $PBP=+r^{-1}K_nP$ the relative price is $27/22$, above one. The [matrix calculation](../controls/log_clock.py) checks (6) by differentiating $C$ directly for $SU(3)$ and includes all three choices.

The [full lattice one-step calculation](lattice-shell.md) tests the zero-transverse choice with a [finite covariant change](transverse-change.md) in the measuring kernel. The [tail criterion](tail-clock.md) quantifies the further moment control needed to pass from that coefficient to a loss bound.

## 3. Interpretation and next estimate

In the minimum-cost model the right side of (3) divided by $a_n^2$ would scale as $B_n^{-13/22}$. The exponent is the one-loop exponent of the stochastic time. [Baulieu and Zwanziger, §6](https://arxiv.org/pdf/hep-th/9909006#page=24) give the ratio $-13/11$ of the two one-loop coefficients in (6.50), so the bare time of a fixed renormalized time grows like $(g_0^2)^{-13/22}$. [Lüscher and Schaefer, §1](https://arxiv.org/pdf/1103.1810#page=2) give an integrated autocorrelation time proportional to $g_0^{9/11}$ for the link diffusion. The [comparison](clock-and-gap.md#3-the-minimizer-and-the-exponent) also shows that the minimizing response is the second-order kernel of the gradient flow. An integrated autocorrelation alone cannot imply freezing of a bounded multiplier. A tiny slow component could dominate the integrated correlation while the rest still moves. Equations (1)–(3) say exactly how strong an approximation bound would be needed here.

A serious test must evaluate the additional square for a realizable gauge-covariant lift, control the terms omitted in (5) and keep the induced error summable over the **true** history. The calculation does not establish a stochastic scaling limit, refute the positive average, or decide the physical mass gap.
