# How many soft directions survive on the full spatial lattice?

**Working derivation · Astra 6.3**

**Weight of a measurement.** [The magnetic plaquette calculation](magnetic-weight.md) gives an additional power of the threshold for its spatial gradient and computes two regularized inverse moments.

The [two-slice calculation](spatial-kinetic.md#4-both-slices-free) gives two equally large sets of transverse directions near scaled curvature zero and two. It leaves open how many directions are still soft when **all** slices move and the spatial plaquettes are included. We give an upper estimate at every scale and a matching asymptotic in a shrinking window. These are properties of the Hessian at a Wilson sample. They concern neither the spectrum of the Hamiltonian nor that of a stochastic update.

Retain the original $SU(3)$ cube of native side $N$ and the conventions $s^2=3/\beta$ and $-\operatorname{tr}(XY)$ of [the local Wilson calculation](local-wilson-limit.md). Put $V=N^4$. On the spatial marginal let $\mathcal V_{\rm sp}$ be the negative log density relative to product Haar. In the bond tangent space let $Q$ be the direct sum of all the spatial transverse projections of [spatial kinetic §1](spatial-kinetic.md#1-three-consequences), one per time layer. Define

$$
      H=Q\thinspace s^2\nabla^2\mathcal V_{\rm sp}\thinspace Q\big|_{\operatorname{ran}Q},
       \qquad
      F_s(x)=\frac{\#\{\text{eigenvalues of }H\le x\}}{16V}.
$$

The rank is $16V$ almost surely. Include multiplicities and **all** negative eigenvalues.

For the specified high tails, uniformly in the native period,

$$
  \boxed{\quad\mathbb E F_s(x)\le C(x+s^{2/3})^2\quad(x\ge0),\qquad
         \frac{F_s(x)}{x^2}\ \longrightarrow\ \frac{1}{32\pi^2}
         \ \text{in }L^1\quad
         (x\downarrow0,\ s^{2/3}/x\to0).\quad}                    \tag{1}
$$

In particular the expected fraction of nonpositive directions is $O(\beta^{-2/3})$. At any fixed $x$, $F_s(x)$ converges in $L^1$ to the fraction of the four-dimensional Brillouin zone with $4\sum_{\mu=1}^4\sin^2(k_\mu/2)\le x$. The coefficient in (1) is the corresponding small-ball volume. The estimate starts with the actual Hessian, including the derivative of the conditional normalizing integral. A count of individual nearly flat plaquettes would not give (1).

## 1. Comparing the quadratic forms

Use one full Wilson sample above the spatial data. For an adjoint site field define the isometries

$$
       (T_\mu u)_x=\operatorname{Ad}_{U_{x,\mu}}u_{x+\hat\mu},
       \quad D_\mu=T_\mu-I,\quad
       D=(D_1,D_2,D_3)^{\mathsf T},\qquad
       L=\sum_{\mu=1}^4 D_\mu^{\ast} D_\mu .
$$

Here $D$ includes all times but has only spatial output components. The same operators $T_\mu$ on each of three bond components are denoted by $\widehat T_\mu$. Set $G_\mu=\widehat T_\mu-I$, $G=(G_\mu)_{\mu=1}^4$ and $\mathscr L=G^{\ast}G$, three copies of $L$. In particular $Q$ is the orthogonal projection off the range of $D$.

We have on $\operatorname{ran}Q$

$$
   H=Q\mathscr L Q+Q R Q-B,\qquad
      B\ge0,\quad\mathbb E\operatorname{Tr}B\le C s^2 V,\qquad
                    \mathbb E\operatorname{Tr}|R|^4\le C s^4 V .  \tag{2}
$$

All compressions below are taken on their indicated spaces. The right side can depend on the sampled temporal links before the cancellation in the equality.

For the temporal terms take $B$ to be the sum of the compressed conditional covariances in [spatial kinetic (5)](spatial-kinetic.md#2-a-two-copy-estimate-for-the-spatial-score). Its trace is bounded as claimed since each adjacent pair contributes $O(s^2N^3)$ in expectation. By the direct bond variation there, replacing the conditional mean of the direct Hessian by

$$
                  \sum_x\sum_{i=1}^3
                     |v_{x,i}-\operatorname{Ad}_{V_x}v_{x+\hat4,i}|^2
$$

costs a matrix with bounded incidence and each coefficient $O(s)$ in fourth norm. Here $x$ ranges over all sites. Indeed replacing the plaquette by identity in the direct second derivative costs a bounded constant times its chord. Replacing the conditional mean of the adjoint temporal rotation by the actual rotation uses [spin precision (1)](spin-precision.md). This gives $G_4^{\ast}G_4$ with the required local error.

On the spatial $ij$ face at $x$ the linearized curl in its initial frame is $D_i v_j-D_j v_i$, up to errors bounded by the plaquette chord times the sum of the four tangent lengths. To see it, transport the four insertions along the oriented boundary. The first two give $v_i+T_i v_j$, the reversed bonds give $-T_j v_i-v_j$ after replacing the final holonomy by identity. The omitted rotations differ by the adjoint of the face itself. In the negative real trace Hessian setting the final plaquette to identity incurs the same order error in the quadratic form, by [the direct variation](spatial-kinetic.md#3-direct-second-variation-and-a-single-free-slice). Now

$$
 \sum_{i<j}\|D_i v_j-D_j v_i\|^2+\|D^{\ast}v\|^2
   =\sum_{i,j}\|D_i v_j\|^2+
             \sum_{i,j}\langle v_j,[D_j,D_i^{\ast}]v_i\rangle .
$$

The commutator compares the two paths around one square and has the same chord estimate. The divergence term vanishes on the indicated space. This supplies the remaining three derivatives. All these real self-adjoint error matrices have bounded row and column incidence and entrywise fourth moments $O(s^4)$. Expanding the trace of the fourth power gives the last bound in (2) by Hölder.

## 2. Removing exactly one copy of the site operator

We need the correct number of polarizations even in the shrinking window. For that purpose compare the **first derivatives** before squaring. Write $A=(D^{\ast}D)^{1/2}$ and $U=D A^{-1}$ for its polar isometry. The inverse exists almost surely by [the rank argument](spatial-kinetic.md#4-both-slices-free). There is no uniform bound on that inverse.

For each of the four directions the intertwining error satisfies

$$
            \mathbb E\|\widehat T_\mu U-U T_\mu\|_{\rm F}^2
                                                    \le C s^2 V . \tag{3}
$$

We prove (3) for one direction, abbreviating the two shifts by $\widehat T,T$. Let

$$
              S=\widehat T D-D T,\qquad S'=\widehat T^{\ast}D-D T^{\ast} .
$$

Each component of either is a difference of two transports round a plaquette acting on a site vector. Thus for an orthonormal eigenbasis $a_j$ of $A$ with eigenvalues $\sigma_j$,

$$
           \mathbb E\sum_{\sigma_j\ge s}
                   \frac{\|S a_j\|^2+\|S'a_j\|^2}{\sigma_j^2}
                                  \le C s^2 V .                    \tag{4}
$$

Indeed use $1/\sigma_j^2\le2/(\sigma_j^2+s^2)$ and sum over each endpoint using the deterministic spatial Green diagonal [spatial kinetic (9)](spatial-kinetic.md#4-both-slices-free). This leaves a fixed multiple of the sum of squared plaquette chords. The same diagonal bound shows $\#\{\sigma_j<s\}\le C s^2 V$ deterministically. This argument also applies to the commutator with the time shift, since the input sites are summed in their own spatial slices.

The $Q$ part of $\widehat T U-U T$ on $a_j$ is $Q S a_j/\sigma_j$. For the other part let $Y=U^{\ast}\widehat T U-T$. Direct multiplication gives

$$
                       Y A + A Y=U^{\ast} S+(S')^{\ast}U .
$$

For entries with both indices above the cutoff divide by $\sigma_i+\sigma_j$. Bound the first term using $1/\sigma_j$, the second using $1/\sigma_i$, and sum the squares by (4). Entries with either index below the cutoff cost at most a constant times their number of rows or columns, since the operator norms are at most two. The same low-column bound holds for the $Q$ part. This proves (3), also for the inverse shifts.

Set

$$
        G'_\mu=Q G_\mu Q+ U D_\mu U^{\ast},\qquad G'=(G'_\mu)_\mu .
$$

The columns on $\operatorname{ran}U$ of $G-G'$ are bounded by (3). On $\operatorname{ran}Q$ the missing blocks are $U U^{\ast} G_\mu Q$, bounded by (3) for the inverse shifts. Consequently

$$
    \mathbb E\|G-G'\|_{\rm F}^2\le C s^2 V,\qquad
    (G')^{\ast}G'\simeq L\oplus L_\perp,\quad
          L_\perp=\sum_\mu QG_\mu^{\ast}QG_\mu Q\big|_{\operatorname{ran}Q}.
                                                                    \tag{5}
$$

Moreover $Q\mathscr L Q-L_\perp$ on the transverse space is positive and its trace is the sum of squares of those missing blocks, with expectation at most $C s^2 V$. This gives the required subtraction without treating a low spatial eigenvalue as invertible at a uniform cost.

## 3. Counting the site eigenvalues

Write $n_L(x)$ for the count through $x$ of the $8V$ eigenvalues of $L$. On every field

$$
               n_L(x)\le C V(x^2+N^{-4})\qquad(0\le x\le1).        \tag{6}
$$

In the heat kernel expansion a path transports by an isometry. Its real trace is at most eight. Hence $\operatorname{Tr} e^{-t L}$ is at most eight times the ordinary scalar heat trace. In one dimension the latter per site is bounded by $C(t^{-1/2}+N^{-1})$ for $t\ge1$ by summing the exponential of the squared distance to zero in frequency, using the sine lower bound. Multiply four copies and take $t=1/x$, with a limit for $x=0$.

For $x\downarrow0$ with $x\ge s^{2/3}$,

$$
              \frac{n_L(x)}{8Vx^2}
                     \ \longrightarrow\ \frac{1}{32\pi^2}
                                \qquad\text{in }L^1 .              \tag{7}
$$

The same proof allows any fixed positive multiple of $s^{2/3}$ in the lower restriction. Partition each direction into intervals of lengths between $l$ and $2l$ with $l=\lceil(1+|\log x|)/\sqrt x\rceil$. There is room on the native period. Delete crossing edges for an upper bound on the count by the sum of box Neumann counts. For a lower bound take the subspace zero on the outermost layer of sites of each box. The remaining Dirichlet forms are independent as quadratic forms since the omitted crossing terms have zero arguments.

Except on boxes with a plaquette chord above $s|\log s|$, put each interior link in the ordered tree gauge. In this gauge the distance of each link from identity is bounded by $C l s|\log s|$ by moving the final coordinate step through the path. This includes all edges used in either box form. Thus the norm of the **difference of the gradient operators** from ordinary box gradients is at most $C l s|\log s|=o(\sqrt x)$, since $x\ge s^{2/3}$ and the degree is bounded. The expected fraction of sites in discarded boxes is smaller than every power of $s$ by [the chord bound](local-wilson-limit.md#2-uniform-moments) and the polynomial box volume. No simultaneous good event in the entire lattice is required.

The ordinary scalar Neumann frequencies on an interval of size $b$ have squared differences $4\sin^2(\pi j/(2b))$, $0\le j<b$. The Dirichlet ones with the two endpoint values zero use $b-1$ in the denominator in place of $b$ and $1\le j\le b-2$. In four dimensions the eigenvalues add. The singular-value changes just proved permit radii $(1+o(1))\sqrt x$ in both counts. Since $l\sqrt x\to\infty$ the rescaled frequency sums converge uniformly over these boxes to the orthant volume of the four-ball. Equivalently the fraction through $x$ is

$$
             \frac{\pi^2/2}{(2\pi)^4}\thinspace x^2(1+o(1)).
$$

Multiply by the eight colors, bound the discarded counts by their dimensions and sum. This proves (7). For a fixed $x>0$ take $l=\lceil1+|\log s|\rceil$ and use the exact sine symbol in the Riemann sum. Its level sets have Lebesgue measure zero by first fixing all but one frequency. This gives the asserted fixed-$x$ limit for the site operator.

## 4. Counting the true Hessian eigenvalues

For $0<\epsilon<1/10$ and $0<x\le1$ compare the squared singular values of $G$ and $G'$ at level $x$. Discard the right singular vectors of $G-G'$ of singular value above $\epsilon\sqrt x$. Their number is bounded by $\|G-G'\|_{\rm F}^2/(\epsilon^2 x)$. On the remaining subspace the two norms differ by at most $\epsilon\sqrt x$ times the vector norm. The min-max principle and (5) give

$$
 \begin{split}
      3n_L((1-\epsilon)^2 x)-n_L(x)-r
          &\le n_{L_\perp}(x)\\
          &\le 3n_L((1+\epsilon)^2 x)-n_L(x)+r,\qquad
                  \mathbb E r\le C s^2 V/(\epsilon^2 x).
 \end{split}                                                      \tag{8}
$$

This uses the extra site operator at the **unshifted** threshold on both sides. Comparing the second derivatives by a Frobenius estimate at threshold $\epsilon x$ instead would lose a power of $x$.

By (2) and (5), $H-L_\perp$ on the transverse space is a sum of two signed terms of total expected trace norm at most $C s^2 V$ and a compression of $R$. To compare the counts, discard the singular directions with singular values above $\epsilon x/3$ in each of the three terms. The sum of their dimensions $r'$ satisfies

$$
     \mathbb E r'\le C V\left(\frac{s^2}{\epsilon x}
                                  +\frac{s^4}{\epsilon^4 x^4}\right).
$$

Here a compression cannot increase the fourth-power sum of singular values by min-max. Consequently

$$
      n_{L_\perp}((1-\epsilon)x)-r'
               \le 16 V F_s(x)
               \le n_{L_\perp}((1+\epsilon)x)+r'.                 \tag{9}
$$

The argument includes negative eigenvalues.

For the uniform bound in (1) increase $x$ to at least $s^{2/3}$ and fix $\epsilon$. The errors per site in (8)–(9) are at most $C x^2$, since $s^2/x\le x^2$ and $s^4/x^4\le x^2$. Apply (6), recalling that $N$ grows faster than any power of $1/s$. Above a fixed threshold use $F_s\le1$. For the asymptotic suppose $x/s^{2/3}\to\infty$. The same errors are now $o(x^2)$ in mean at each fixed $\epsilon$. Apply (7) to all the shifted levels, then let $\epsilon$ decrease to zero. The multiplicity difference $3-1=2$ leaves $16$ real transverse components per site, giving (1) in $L^1$. With fixed positive $x$ the same comparison and the fixed-level limit in §3 give the lattice dispersion law. For $x\le0$ use the uniform bound at zero.

**What this decides.** The many soft directions of one temporal interface do not remain an extensive fraction at a vanishing threshold once all four directions are included. But a small fraction of configuration-space Hessian directions could still carry the whole normalized late predictor. The next comparison needs the weight of the measured predictor and the actual spatial probability. No implication from (1) to a Hamiltonian gap is used.

The [finite control](../controls/spatial_spectrum.py) checks the curl identity, the polar comparison, the subtraction of the scalar site count and the min-max inequalities on noncommuting arrays.
