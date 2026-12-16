# A necessary use of temporal links in a successful tangent

**Working calculation · Astra 6.3**

**Positive reconstruction.** [The conditional spin estimate](temporal-spin.md) recovers the adjoint temporal rotation from two spatial slices with mean squared error asymptotic to $144c_3/\beta$. It concerns observable prediction. The calculations below concern the cost in the full divergence of an auxiliary tangent.

An optimal test cannot stay in a [bounded spatial box](tangent-range.md). There is a further restriction even after summing over **the entire spacetime volume**. On the [strengthened schedule of the finite-period estimate](finite-period.md#2-scope-of-the-blocking-argument), gradients of arbitrary smooth functions of **all spatial links at all times** give zero in the prescribed ordered loss test. This includes arbitrary sums and nonlinear processing of spatial-slice predictors. It applies at each fixed depth. Temporal links in the full Wilson adjoint are retained throughout.

We prove the stronger variant below. The proof uses the fundamental $SU(3)$ matrix algebra, including its noncommutative products. The mechanism is absent for the linear Gaussian control in which translated single-time functions can suffice.

## 1. The trial space

Let $X$ denote all spatial links, $V_{x,t}$ the temporal link at a spatial site $x$ and time $t$ (in lattice units), and use left velocity coordinates $\dot U=qU$. Consider the diffusion tangents with spatial components $q_e(X)$ and temporal variations of the form

$$
          \dot V_{x,t}=\ell_{x,t}(X)V_{x,t}-V_{x,t} r_{x,t}(X).    \tag{1}
$$

All coefficients are in $\mathfrak{su}(3)$ and may depend on the entire $X$. Allow all smooth real choices. The space in the first assertion is obtained with $\ell=r=0$. Denote the class by $\mathcal C$. For $Z=d_\omega^{\ast}z$, $\|z\|_\tau^2=\|Z\|^2+\tau\|z\|^2$ and $\tau=3\beta\pi^2a^2/(8Nh^2)$, our result is

$$
 \boxed{\quad
     \mathcal U\sup_{z\in\mathcal C,\ \|z\|_\tau>0}
       \frac{|\langle\widehat G_j,Z\rangle|^2}{\|z\|_\tau^2}=0
                       \quad (j\text{ fixed}).\quad}              \tag{2}
$$

This also holds for the closure in the displayed norm on each finite torus. Real and imaginary parts give the complex version. Taking arbitrary suprema **before** the physical limits allows the best linear combination at every cutoff.

## 2. A two-link estimate on the actual law

First set $r=0$ and write $b=\ell$. For a spatial edge $e=(x,y)$ at time $t$ write $e^+$ for its copy at $t+1$ and

$$
           (D_X b)_e=b_{x,t}-\operatorname{Ad}_{X_e} b_{y,t}.
$$

We will use

$$
 \boxed{\qquad
 \|Z\|^2\ge \frac c\beta
          \big(\|q-D_X b\|^2+\|q\|^2\big),\qquad \beta\ge1 .
 \qquad}                                                          \tag{3}
$$

In particular for $b=0$ every such tangent pays at least $c/\beta$ per squared norm, much more than the $O(\beta a^2)$ test clock.

**Locating the mixed term.** Fix $X$. The ordinary divergence of the spatial components depends only on $X$. The temporal components have zero unweighted Haar divergence. For the temporal plaquette $X_e V_{y,t} X_{e^+}^\dagger V_{x,t}^\dagger$ the derivative of the Wilson action gives, with $W=V_{y,t}$ and $V=V_{x,t}$,

$$
 -\frac{\beta}{3}\operatorname{Re}\operatorname{tr}
     V^\dagger\big(P X_e W X_{e^+}^\dagger
                     -X_e W X_{e^+}^\dagger Q\big),\quad
      P=q_e-(D_X b)_e,\quad Q=q_{e^+}.                            \tag{4}
$$

No other term uses both $V$ and $W$. Every time layer can be treated at once. For one of three spatial directions and one of the $4^3$ residues of the initial spatial site modulo four, select those pairs at every time. The native side is divisible by four. No selected endpoints from different pairs share a plaquette as temporal links. Conditional on $X$ and the remaining temporal links, these pairs have independent laws, each with a log density whose gradient and Hessian are bounded by $C\beta$ in norm. The divergence is a constant plus a sum of functions on the separate pairs. At each pair only (4) matters for a variance lower bound modulo arbitrary functions of one variable.

**A local product calculation.** For any such pair law $\rho$, the mean squared norm of the log derivative is at most $C\beta$ by Haar integration by parts on the Laplacian. Thus at least half the probability lies on centers where that derivative has norm at most $C'\sqrt\beta$. From each such center $(V_0,W_0)$ move to

$$
                V=V_0\exp(t A),\qquad W=W_0\exp(t B),
                \qquad t=c_0/\sqrt\beta,
$$

with $A,B$ independent and uniform in the unit Lie algebra ball, $c_0$ a sufficiently small fixed constant. Taylor's inequality bounds the density ratio to the center by fixed constants in both directions. The mixture of these product draws over the good centers, without renormalizing them, is bounded above by $C\rho$. Indeed each displacement is a right translation preserving Haar, and at its preimage use the density ratio just proved. A lower bound on the squared integral against every product draw therefore gives a fixed multiple of that bound for the full law.

In the real Hilbert space of complex matrices with Hilbert–Schmidt metric let $C_t$ be the covariance of $\exp(tA)$. On the real subspace of traceless anti-Hermitian matrices the covariance is bounded below by $c t^2$, and on traceless Hermitian matrices by $c t^4$. These are reducing subspaces. Inversion symmetry separates the Hermitian and anti-Hermitian parts and unitary conjugation separates scalar and traceless parts. For the lower bounds, the first odd term is $tA$. The second even term is $t^2A^2/2$. For a nonzero traceless Hermitian $H$, $\operatorname{tr}(H A^2)$ cannot be constant on the ball. Diagonalize $H$ and use imaginary diagonal $A$ with two opposite nonzero entries. The pair sums of eigenvalues cannot all vanish in dimension three. Uniform lower bounds follow by compactness of the unit spheres and Taylor remainder bounds. This is one place where the representation matters.

In the new coordinates (4) is $-\beta/3$ times the bilinear pairing between the two random matrices with complex-linear map

$$
  L(B)=V_0^\dagger
    \big(P X_e W_0 B X_{e^+}^\dagger-X_e W_0 B X_{e^+}^\dagger Q\big).
$$

The squared distance to sums of functions of one variable under the product draw is
$\beta^2\operatorname{Tr}_{\mathbb R}(C_t L C_t L^{\ast})/9$ by centering each factor. Restrict the input to traceless anti-Hermitian matrices and the output to all traceless complex matrices. The covariance lower bounds give at least

$$
       c\beta^2 t^6\|\Pi L\Pi\|_{{\rm HS},\mathbb C}^2 ,
$$

where $\Pi$ removes the scalar complex direction. A real orthonormal basis of the traceless anti-Hermitian matrices is a complex orthonormal basis of all traceless matrices, which accounts for the complex matrix norm here.

On the full complex matrix space $\|L\|_{{\rm HS},\mathbb C}^2=3(|P|^2+|Q|^2)$ by unitarity and tracelessness. Removing the input and output directions $I/\sqrt3$ costs at most $2(|P|+|Q|)^2/3$ in total, by applying $L$ and $L^{\ast}$ to this unit vector. The remaining squared norm is at least $5(|P|^2+|Q|^2)/3$. This proves the claimed pair lower bound since $\beta^2t^6=c_0^6/\beta$. Sum the conditional variances over independent pairs, integrate the exterior and average the $3\cdot4^3$ choices. Each $e^+$ is counted once in that sum. This proves (3). The [matrix check](../controls/temporal_links.py) includes the case of equality for the projected map.

## 3. What (3) already excludes

For spatial tangents alone take $s=1/\beta$. By (3),
$\|Z\|^2+s\|q\|^2\le C\|Z\|^2$.
The [full dual test](resolvent.md#direct-use-on-the-moving-boundaries) at this larger shift bounds the quotient in (2) by

$$
              C\left\langle \widehat G_j,
                     \frac{A}{A+1/\beta}\widehat G_j\right\rangle .
$$

It tends to zero by [finite-period (6)](finite-period.md#6-consequences-for-the-actual-resolvent-test). This comparison does not require differentiating $G_j$.

## 4. Allowing both endpoint rotations

We give details since $D_X$ can have very small singular values at special fields. First average the trial over the full vertex gauge group. Its numerator is unchanged by gauge invariance of $G_j$, its denominator can only decrease and its coefficients in (1) are now equivariant. Subtract the infinitesimal gauge change at each site with parameter $r_{x,t-1}(X)$. This sets the right term to zero. It changes $q$ by the corresponding spatial covariant difference. Its full weighted divergence is zero, including the derivatives of the parameters. Indeed the fixed gauge fields preserve the action and Haar, and the derivative of an equivariant parameter in its own generating direction is a bracket whose component along that generator vanishes. It suffices to control the **same $Z$** with the new $q,b$. We do not assume the norm of the new tangent is smaller.

Here is a typical-field estimate using only spatial links. Fix an ordered pair of elementary spatial plaquettes based at one vertex, in planes $12$ and $13$. One can find a pair of $SU(3)$ matrices with no common invariant traceless adjoint vector. For example take a simple-spectrum diagonal matrix and a cyclic permutation matrix. A vector commuting with the first must be diagonal, and invariance under the second makes it scalar. We need a conditional probability uniform over all exteriors. To get it let $P_1,P_2$ denote the actual two plaquette products and set

$$
        B(P_1,P_2)=
          \det\sum_{i=1,2}(\operatorname{Ad}P_i-I)^{\ast}
                              (\operatorname{Ad}P_i-I)
$$

on the real eight-dimensional Lie algebra. This is a fixed real analytic function on the connected compact product, nonzero at the first example. There are constants $K,c>0$ such that in every small ball of radius $t$ in the product there is a subball of radius $ct^K$ on which $B\ge c t^K$. To see this, at every center some finite derivative is nonzero by analyticity. Use finitely many coordinate patches to bound the required order by $K$ with a common lower bound on the maximum of the derivatives through that order. On rescaling a ball by $t$, equivalence of polynomial coefficient and supremum norms in fixed degree bounds the supremum of the Taylor polynomial below by $c t^K$. The uniform next derivative controls the remainder. Shrink around a point of large value by the first derivative bound, using the inner half-ball for the initial test. Increase $K$ to at least one. All eigenvalues in the determinant are bounded above by eight, so the smallest is at least a constant times $B$.

Hold every link fixed except one private link per plaquette, choosing the two direction-1 edges at offsets $+e_2,+e_3$. The map to the two products is a pair of Haar isometries, with the shared edge fixed. At a maximizer of the conditional density, a ball of radius $1/\beta$ keeps the log density within a constant by the uniform $O(\beta)$ derivative. Apply the subball assertion there and bound the normalizing integral by the maximum density times Haar probability one. We have proved

$$
 \Pr\{B(P_1,P_2)\ge 2\beta^{-k}\mid\text{all other links}\}\ge\beta^{-k}        \tag{5}
$$

for some fixed integer $k$ at all large $\beta$, increasing it to absorb constants and the sixteen-dimensional ball volume.

Partition each spatial slice into boxes with sides between $\lceil\beta^{k+2}\rceil$ and twice that integer. The native side is exponentially large in $\beta$ at fixed period. In each box choose at least $c\beta^{3(k+2)}$ disjoint fixed-size patches for (5). Iterated conditioning bounds the probability of no success anywhere in that box by $\exp[-c\beta^{2k+6}]$. A union bound over the whole torus still gives $O(\exp(-\beta^2))$. There is a smooth $0\le\chi(X)\le1$ equal to one except on this rare event and vanishing unless each box contains a patch with $B\ge\beta^{-k}$. Use a smooth step $\sin^2\vartheta(\beta^k B)$ with angle changing from zero to $\pi/2$ between one and two. Take one minus the product of the complementary steps within each box, then the product over boxes.

This $\chi$ is the probability that in each box at least one independent coin succeeds. In any unit direction the variance of the score of these coins is at most $4\sum |\partial\vartheta|^2\le C\beta^{2k}$ by bounded patch overlap. Pairing the score with the event by Cauchy–Schwarz gives $|d\chi|\le C\beta^k$, with the derivative supported on the same rare event. Deterministic outcomes have zero first derivative. This is the [soft-test argument](smooth-mean.md#crossing-the-tests) on the spatial field.

Where $\chi>0$, for every array $b$ one has

$$
                |b|^2\le C\beta^p |D_X b|^2                    \tag{6}
$$

in counting norms, for some fixed finite $p$. At one successful anchor in each box, telescope each of the two plaquette rotations of $b$ along its four edges and use the smallest-eigenvalue bound. Transport to every other vertex by paths inside the box. Cauchy–Schwarz costs at most the path length per vertex times the squared differences in the box. Summing costs at most the box volume times the length and the anchor constant, all polynomial in $\beta$. The chosen loops fit within the boxes.

Finally use $\chi z$ with the gauge-adjusted $q,b$. By (3) and (6),

$$
               \|\chi z\|^2\le C\beta^{p+1}\|Z\|^2 .
$$

Since $d^{\ast}(\chi z)=\chi Z-\langle d\chi,q\rangle$, (3) now gives

$$
     \|d^{\ast}(\chi z)\|^2+\beta^{-p-1}\|\chi z\|^2
                         \le C\beta^{2k+1}\|Z\|^2 .
$$

Take a fixed bounded matched predictor $g_k$ at depth $j$ (the index here labels the matching approximation, independently of the integer in (5)). The difference between $\langle g_k,Z\rangle$ and $\langle g_k,d^{\ast}(\chi z)\rangle$ is at most $C\|g_k\|_ \infty(1+\beta^{k+1/2})e^{-\beta^2/2}\|Z\|$ by Cauchy–Schwarz and (3). For the second pairing use the dual bound with $s=\beta^{-p-1}$. The quantitative estimate before normalization in [finite-period §6](finite-period.md#6-consequences-for-the-actual-resolvent-test) is $O_{R,j,k}(a\thinspace \operatorname{poly}(\beta))$ at this shift. It beats every fixed power of $\beta$ at each fixed period. Thus the supremum of $|\langle g_k,Z\rangle|/\|Z\|$ tends to zero. This last assertion is for the original gauge-averaged divergence, independent of the possibly changed norm of the tangent. Approximate the literal mean after the two physical limits and divide by its original norm using [directional (2)–(3)](directional.md#exact-rate-in-both-ordered-limits). This proves (2).

## What remains available

Dependence on the temporal links themselves can restore a component of the response. In particular the optimal conditional correction in [the seam construction](seam-response.md) is a function of the slab interior. A translation average of gradients on spatial fields alone cannot substitute for that correction. Equation (2) does not bound the full resolvent loss from above.
