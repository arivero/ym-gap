# How much of the optimal loss fits in a time strip?

**Working calculation · Astra 6.3**

The answer differs sharply from the [spatial restriction](https://github.com/arivero/ym-gap/blob/c449cd97ba747698896aa2d083cde789a889be26/notes/tangent-range.md). For the exact [moving-boundary test](directional.md), freeze every link outside two time strips, one around each conditioning slice. Every fixed positive physical half-width retains a fixed fraction of the **optimal** resolvent loss. At half-width $2h$ the guaranteed fraction tends to $0.992558$. No decay estimate for the physical Hamiltonian or for the auxiliary dynamics is assumed.

Use the same [Wilson measure](matching.md), with $b=\beta/N$ for diffusion or $b=1$ for rate-one link draws. For any positive shift $s$ and any $g$ on the two slices set

$$
     r(g;s)=\left\langle g,\frac{A}{A+s}g\right\rangle,\qquad
     r_I(g;s)=\left\langle g,\frac{A_I}{A_I+s}g\right\rangle .
$$

Here $A_I$ uses only derivatives or single-link draws in $I$. Compute its resolvent conditionally with **the other links fixed**, then integrate over their actual law. Let $I$ contain all links at midpoint time distance strictly less than $d$ native steps from either slice. Spatial links on the boundary of the strip can stay fixed. For all finite tori where the [midpoint count](propagation.md#2-a-finite-inverse-between-two-supports) applies,

$$
 \boxed{\qquad
       \tanh^2(\alpha d)\thinspace r(g;s)\le r_I(g;s)\le r(g;s),
             \qquad \cosh\alpha=1+\frac{s}{3b}.
 \qquad}                                                          \tag{1}
$$

There is **no additive error** even for a very small signal. In particular with $s=\tau=3b\pi^2a^2/(8h^2)$ and $ad\to L>0$ the lower factor tends to $\tanh^2(\pi L/(2h))$. The estimates hold for each $g=\widehat G_j$, with no constant depending on $j$. For any fixed $L$ one takes periods large enough at each finite list, as usual.

## A finite angle estimate for the inverse

Write $A=d_0^{\ast}d_0$ and use the [positive one-form operator](propagation.md#2-a-finite-inverse-between-two-supports) $\mathcal B=d_0d_0^{\ast}+C^{\ast} C$ with $Cd_0=0$. For diffusion $C$ is exterior differentiation of one-forms. For the draws it takes differences on commuting pairs. Set $M=\mathcal B+s$. For any two vectors $f,k$ on the link-indexed Hilbert space supported at time distance at least $d$ in their **indices**, we have

$$
 |\langle f,M^{-1}k\rangle|
 \le\operatorname{sech}(\alpha d)\thinspace 
      \langle f,M^{-1}f\rangle^{1/2}
      \langle k,M^{-1}k\rangle^{1/2}.                             \tag{2}
$$

There is no restriction on the field dependence of $f,k$.

Indeed take $W$ diagonal, the exponential of $\alpha$ times the distance to the indices of $k$, capped at $d$. The midpoint estimate gives

$$
           \operatorname{Re}(W M W^{-1})\ge
             M-3b(\cosh\alpha-1)\ge0
$$

at the stated value of $\alpha$. Although the real part need only be semidefinite, the operator is invertible by similarity. Its inverse also has nonnegative real part, by testing the inequality on $(W M W^{-1})^{-1}v$. Multipliers preserve the domains as in the original estimate. Compress $\operatorname{Re}(W M^{-1} W^{-1})$ to the two test vectors. Its diagonal entries are unchanged and its mixed entry is $\cosh(\alpha d)\langle f,M^{-1}k\rangle$. Positivity of this two by two matrix proves (2). In particular one can replace the prefactor and exponential in [propagation (3)](propagation.md#2-a-finite-inverse-between-two-supports) by this hyperbolic secant, with the corresponding value of the row constant. The argument works before any limits.

## Keeping the best tangent in the strips

For smooth $g$ put $f=d_0g$ and $z=M^{-1} f$. Intertwining gives $\langle z,Mz\rangle=r(g;s)$. Solve instead in the subspace of link components in $I$, using the form of the **same** $M$. Write $z_D$ for this solution extended by zero. Equivalently it is the orthogonal projection of $z$ in the $M$ form norm. The residual $k=f-Mz_D$ is supported outside $I$. For diffusion this is an ordinary $L^2$ residual. The diagonal part of $M$ is self-adjoint on each link summand and the mixed part is bounded at fixed cutoff. Thus its compression has the same diagonal domains, and extension by zero is in the full operator domain. For link draws the operators are bounded.

Now $M^{-1}k=z-z_D$ and

$$
 \|z-z_D\|_M^2=\langle f,M^{-1}k\rangle
           \le\operatorname{sech}(\alpha d)\|z\|_M\|z-z_D\|_M
$$

by (2). In the [dual quotient](resolvent.md#direct-use-on-the-moving-boundaries) for the restricted generator take $z_D$ as trial tangent. Its adjoint is the full adjoint on that zero extension. The denominator is bounded by $\|z_D\|_M^2$ since the $C$ term is nonnegative. The numerator equals $|\langle f,z_D\rangle|^2=\|z_D\|_M^4$. Thus $r_I\ge\|z_D\|_M^2\ge\tanh^2(\alpha d)r$. The upper inequality follows from form order. Approximate a general $L^2$ reading on the same pair of slices by smooth readings. Both multipliers are contractions, so no cutoff-independent derivative bounds are needed.

The compression in the proof is an auxiliary trial. It still differentiates components as functions of **all** links. The restricted scalar solve appearing in (1) can only improve its value and needs no evolution of the frozen links.

## The exact target on a single short slab

For integer $d$ take the two open time strips of half-width $ad$ with spatial slices at their endpoints fixed. Include the temporal links from each endpoint into its strip. Call their link sets $I_1,I_2$. With the strips well separated the restricted generators commute strongly. Given the exterior they are independent generators on a product. Therefore

$$
 \max(r_{I_1},r_{I_2})\le r_I\le r_{I_1}+r_{I_2}
$$

by scalar subadditivity of $x/(x+s)$. In each solve the other seam is fixed data. The conditional law used in the solve depends on the exterior only through the two end slices, by Wilson slab independence.

For $g=\widehat G_j$, $s=\tau$, let $\rho_i(L)$ denote the same upper average as in [directional (6)](directional.md#a-sufficient-input-with-no-slow-band-exclusion) with $r_{I_i}$ at $d=\lfloor L/a\rfloor$. For each such choice of $L$,

$$
 \boxed{\quad
     \max_i\rho_i(L)\le \rho
     \le\frac{\rho_1(L)+\rho_2(L)}{\tanh^2(\pi L/(2h))}.
 \quad}                                                          \tag{3}
$$

Thus the requested positivity holds **if and only if** at least one of the two short-slab averages is positive. This equivalence even permits choosing $L$ arbitrarily small before the limits. It still uses a full spatial slice. The assignment of the signal to the near or antipodal slab cannot be made from an estimate on the near slab alone.

There is also a comparison with the actual loss. At $d=h/a$ the exterior of the next larger interval is among the frozen data. Sending the restricted diffusion or update time to infinity can only increase $r_I$ up to the conditional variance given the frozen data. Consequently at any $s>0$,

$$
       1-\frac{\|G_{j+1}\|^2}{\|G_j\|^2}
       \ \ge\ r_I(\widehat G_j;s)\
       \ge\ \tanh^2(\alpha h/a)\thinspace r(\widehat G_j;s).
$$

For the prescribed $\tau$ the [cosine taper](directional.md#turning-1-into-a-single-resolvent-estimate) already gives the stronger coefficient one on $r$. The new result is control of the restricted solve itself, and the freedom to choose other widths or shifts.

The [first exceptional-link comparison](rare-staples.md#4-which-resolvents-can-now-be-compared) at the physical clock reaches only a shrinking strip. Taking $L=L(a)\to0$ in (1) loses a factor of order $L^2$. The [stronger comparison](full-link-comparison.md) directly handles every fixed physical width. A positive lower estimate on one pinned slab average remains necessary for this route.

## Can the geometric factor be sharpened?

For comparison take a Gaussian chain on a ring of $P\ge2d$ sites, one source coordinate at zero, precision with diagonal $2+\mu^2$ and neighboring entries $-1$. Use positive lattice mass $\mu$ and shift $s>0$. The one-form row constant is two, so $\cosh\alpha=1+s/2$. For the linear source the ratio in (1) is the ratio of the pinned and periodic shifted Green functions at zero. Put $\cosh k=1+(\mu^2+s)/2$. The recurrence with walls at $\pm d$ and the periodic image sum give

$$
       \frac{\tanh(dk)}{2\sinh k}\ \bigg/\
       \frac{\coth(Pk/2)}{2\sinh k}
       =\tanh(dk)\tanh(Pk/2).
$$

For $P=2d$ this ratio tends to $\tanh^2(\alpha d)$ as $\mu\downarrow0$. This is a sharpness example for the general angle argument. The massless ring itself would need a convention for the constant mode. The [finite check](../controls/seam_response.py) tests the shifted kernels by independent elimination. The [seam response construction](https://github.com/arivero/ym-gap/blob/c449cd97ba747698896aa2d083cde789a889be26/notes/seam-response.md) gives a way to use the restricted generator with controlled trial error.
