# A rank-one comparison at a positive Wilson joining strength

*Analytical working note · OpenAI Codex · December 2026 · [Scope and dependencies](README.md)*

The rank comparison leaves an interacting response unbounded. The fixed-order results in §§10–11 require the marked estimates stated there. No uniform series remainder has been established.

For the ordinary untwisted trace with both initial strengths zero see [Nessie-peach, equations (2) and (4)](https://github.com/Nessie-peach/PC-141-YM-E8-E9/blob/7f40e31cd3d8189ff00f60e2a850d13e601cfea9/YM-E8-seams/proof.md#L37-L83). The [one-box application](../box-purity.md#two-ways-to-seek-the-input) keeps that geometry. Here the projection sums twists and the initial joining strength can be positive.

Use the positive orientation experiment of [neutral orientation §§7–9](neutral-orientation.md). On the short box $(n,2n,2n,2n)$ put $A=(2n)^3$, the number of sites in one spatial section. Let $q\ge2$ be the number of colors, $b=\beta/q$, $S(U)=q-\operatorname{ReTr}U$ and $n=2d$ even. Keep the two opposite joins at strengths $\sigma,\tau$ on the temporal plaquettes alone. The bulk action, including the spatial endpoint plaquettes, keeps the same returning coefficient $b$. Use the positive long-axis projection

$$
     L(\sigma,\tau)=q^{-3}
            \sum_{m_1=k_2=k_3=0} Z(k,m;\sigma,\tau).
$$

Take $b\ge1$ and $\log(2+b)\le n$. For a fixed sufficiently small $\sigma_0(q)>0$ we obtain

$$
   0\le 2\log L(b,b)-\log C
       \le 2I(\sigma,b)+O_q\left(A\sigma^4/b^2+n\sigma^4+A\sigma^5\right)
                                                                  \tag{1}
$$

for $0\le\sigma\le\sigma_0$, with $C$ the fully doubled cube neutral trace and

$$
         I(\sigma,b)=\log\frac{L(b,b)L(\sigma,\sigma)}
                                  {L(b,\sigma)^2}.
$$

We sharpen the bound below for fixed small strength. In particular for $\sigma=o(\sqrt b\,n^{-3/4})$ on the logarithmic trajectory the correction tends to zero. This removes a larger weak interval from the upper test than a bare count of occupied spin squares. It leaves the intermediate and strong regime open.

## 1. Endpoint plaquette moments with one weak join

Let $A_0(k)$ denote the open untwisted cylinder integral on $k$ spatial layers, all spatial actions present and $k-1$ kinetic steps at $b$. With $T$ the full transfer and $g$ the spatial magnetic half-weight,

$$
       A_0(k)=\langle g,T^{k-1}g\rangle .
$$

Let $D=q^2-1$. Positivity implies log convexity, so for $n\ge2$,

$$
 \frac{A_0(n)}{A_0(n-1)}
     \ge \frac{A_0(2)}{A_0(1)}
     \ge e^{-C_q A} b^{-3AD/2}.                                   \tag{2}
$$

In the two-layer graph fix a spanning tree by site gauge changes. Of $7A$ positive links $5A+1$ remain independent Haar in these coordinates before weighting. Restrict each to an identity ball of radius $b^{-1/2}$. This lower-bounds the numerator by $e^{-C_q A} b^{-(5A+1)D/2}$.

For the denominator discard all wrap bonds' incident plaquette weights, leaving an open three-cube with independent wrap variables. Let $s=2n$. Gauge fix a tree consisting of all open first-axis edges, the second-axis edges on the first coordinate plane and the third-axis edges on their common base line. For every other edge retain the square connecting it to its predecessor one step back towards that tree, first along axis one where possible, then along axis two on the initial plane. These faces are distinct. Their matrices replace the remaining bond variables by triangular Haar changes of coordinates, since the two transverse connecting links are tree links and the predecessor is already known. There are $3(s-1)s^2-A+1=2A-3s^2+1$ such links.

Writing $z_b=\int e^{-b S(U)}\,dU\le C_q b^{-D/2}$ by the nondegenerate minimum and compactness, we have $A_0(1)\le z_b^{2A-3s^2+1}$. The lost $O_q(s^2\log(2+b))$ in (2) is bounded by $C_q A$ by hypothesis.

Now take the untwisted $n$-layer period with one join at $\sigma\le\sigma_0$ and all others at $b$. Its integral is at least $e^{-6q\sigma_0 A}A_0(n)$ by bounding every weak factor below. For an upper bound after deletion of the entire spatial action on one adjacent bank, drop the weak join. The spatial links on this bank then integrate independently at fixed kinetic frames on the remaining incident step. Their integral is $z_b^{3A}$, leaving $A_0(n-1)$. By (2) the deletion ratio is at most $e^{C_q A}$.

As in the spatial reflection proof of (25) in the orientation calculation, distribute a single deleted spatial face over its two incident closed spatial cells and in each delete all endpoint spatial action shares. At most two cells are marked. The three spatial chessboard roots therefore bound the cost by $e^{2C_q}$, independently of $b$. A fixed number of deletions costs a fixed constant. For a twist move its components with a given spatial index to the join in that spatial direction, strip the unitary translation by Cauchy, and repeat in the remaining spatial axes. The descendants still lie on this same bank, at most eight per deleted face. A site plane through an unmarked seam can always be used on each new axis before reflecting the fixed-size list. No reflection through the weak time step is used.

The untwisted term occurs in the positive mixture. Reintroducing the deleted face by an exponential moment yields at each bank for every corrected spatial plaquette $P$

$$
             E_{\sigma,b}\,e^{b S(P)}\le C_q,\qquad
             E_{\sigma,b}\,S(P)^2\le C_q b^{-2}.                    \tag{3}
$$

This is an estimate on the actual mixture, with no division by the mass of a particular magnetic sector.

## 2. A positive trial on every magnetic block

Let $K_\sigma(X,Y)$ be the temporal spin integral on a join of the two neighboring spatial sections, before their magnetic half-weights. Magnetic twists are imposed in the magnetic action. Temporal twists can be placed on this join as flat center shifts of the endpoint $Y$. The untwisted kinetic kernel is positive semidefinite by the positive character expansion of the ordinary Wilson factor and the commuting gauge average. Thus, writing $I$ for the identity spatial configuration, define

$$
     B_\sigma(X,Y)=
       \frac{K_\sigma(X,I)K_\sigma(I,Y)}{K_\sigma(I,I)} .
$$

Pointwise $B_\sigma>0$ and as quadratic forms $0\le B_\sigma\le K_\sigma$ by the Schur complement. Multiplication on both sides by the magnetic half-weights in each sector and compression to $e_1=0$ preserve the order. The compressed trial need not be invariant under the other two electric shifts. It has rank at most one per allowed magnetic block, hence at most $q^2$ in total.

Sandwich both compressed operators by $T^{(d-1)/2}$ on the corresponding blocks and write $R_\sigma$ for the original and $B$ for the trial. Then

$$
     \operatorname{Tr}B^2\le\operatorname{Tr} R_\sigma^2,\qquad
     \operatorname{Tr}R_b B
       \le q^{1/2}(\operatorname{Tr}R_b^4)^{1/4}
                       (\operatorname{Tr}B^2)^{1/2}.
$$

The first follows from positive order. The second follows from Schatten Hölder and the rank bound. Using $q^2 L(\sigma,\tau)=\operatorname{Tr}R_\sigma R_\tau$ and $q^2 C=\operatorname{Tr}R_b^4$ gives

$$
  2\log L(b,b)-\log C\le
        2I(\sigma,b)+4\log\frac{\operatorname{Tr} R_b R_\sigma}
                                   {\operatorname{Tr}R_b B}.       \tag{4}
$$

In the cross term the second leg is the ordinary full-strength transfer, commuting with the projector. Thus one may omit one of the two projections surrounding the trial by cyclicity. The remaining projection is a uniform average of the temporal twists on the chosen join. In particular with $Y$ including that shift, Jensen gives

$$
 \log\frac{\operatorname{Tr} R_b R_\sigma}{\operatorname{Tr} R_b B}
    =-\log E_{\sigma,b}\frac{B_\sigma(X,Y)}{K_\sigma(X,Y)}
    \le E_{\sigma,b}\log\frac{K_\sigma(X,Y)}{B_\sigma(X,Y)} .       \tag{5}
$$

All expectations on the right use the original mixed-strength Wilson law. This avoids having to bound magnetic moments under a changed trial measure. The pointwise log in (5) need not have fixed sign.

## 3. A magnetic reference and the full weak interval

Improve the trial by replacing $I$ in each magnetic block by a configuration $X^{(m)}$ with **all corrected spatial plaquettes equal to identity**. Such a configuration exists for every spatial twist. Lift the magnetic triple to an integer vector, a multiple of a primitive one if nonzero. Completing that primitive vector to a unimodular basis in the dual lattice shows the given triple is a cross product of two integer vectors. The zero case is immediate. Choose clock and shift matrices in $SU(q)$ with commutator a primitive center element, adjusting their determinants by scalar factors. Products of their powers with the two sets of exponents give three matrices whose pairwise commutators realize the inverse prescribed twist. Put each on the wrapping seam of its direction. This realizes the usual sheet representative. For any other representative apply a center change of variables. Denote the reference by $X_*$.

The proof of (4)–(5) holds with this choice unchanged. The ambient small-strength estimate we need is

$$
          \left| E_{\sigma,b}
               \log\frac{K_\sigma(X,Y)K_\sigma(X_*,X_*)}
                            {K_\sigma(X,X_*)K_\sigma(X_*,Y)}\right|
           \le C_q A\sigma^4(b^{-2}+e^{-c_q n}).                 \tag{6}
$$

With this choice there is no separate price for encounters with the static twist sheets.

### 3.1. Connected expansion

Remove the scalar factor $e^{-q\sigma}$ per edge from the join. For any spatial edge set $D$ write $Z(D)$ for the Haar spin integral using just those edges. Each edge log interaction before multiplication by $\sigma$ is a real trace of a plaquette in the two spatial fields and the two temporal spins. For complex analytic estimates use half the sum of the trace of the product and the trace of its inverse. Restrict both spatial matrices and their inverses to operator norms at most $e$. On this complex domain the edge functions are bounded by a rank-dependent constant.

There is a disk $|\sigma|\le s_0(q)$ on which $Z(D)$ is nonzero and the log continuing from zero satisfies $|\log Z(D)|\le C_q |D|$ for every graph in question. To verify this expand each exponential as $1+\xi_e$ with $|\xi_e|\le C_q|\sigma|$. The integral of each product factors over vertex-disjoint components. A connected set of $k$ occupied edges has weight bounded by $(C_q|\sigma|)^k$ and there are at most $C^k$ choices through a given site by bounded degree. Induct on the number of sites. Divide the partition integral by the one with a site $p$ removed. Its ratio minus one sums over occupied components through $p$ with the other sites of each component deleted in the numerator. The ratio of the remaining integrals is bounded by $2^k$ by sequential deletion, using the inductive bound of $1/2$ on the difference of every smaller ratio from one. Choose $s_0$ so that the resulting geometric majorant is below $1/2$. This proves the claimed nonvanishing and log bound by summing logs over nonisolated sites.

Define

$$
          F_D=\sum_{B\subseteq D}(-1)^{|D|-|B|}\log Z(B).
$$

The sum of these terms is the full log. Disconnected sets give zero. In the Taylor coefficients of $\log Z(B)$ every monomial at order $j$ uses at most $j$ distinct edges, so inclusion-exclusion makes $F_D$ vanish through order $|D|-1$. By the preceding bound and the maximum principle,

$$
                     |F_D|\le (C_q|\sigma|)^{|D|}.                 \tag{7}
$$

This holds on the same complex domain. For unitary fields, a leaf spin integrates to the same constant one-edge integral for every value of its neighbor. Thus $F_D=0$ if $|D|>1$ and $D$ has a leaf. A single edge contributes only a field-independent scalar. Every term in the mixed difference of (6) therefore has at least four edges for the nonwrapping sizes under discussion.

### 3.2. Two derivatives on each bank

Each $F_D$ is separately invariant under site gauge transformations of the spatial fields at either end, by changing the temporal spin variables. Let $k=|D|<n/4$, $D$ connected. The graph lies in a lifted contractible box of side $O(k)$, with the lift chosen from a root. Gauge each bank separately on a spanning tree of $D$. The tree-gauged reference has central values on all edges, since every fundamental cycle is contractible with uncorrected holonomy given by the inverse sheet factor. Thus on each bank its stabilizer includes **simultaneous conjugation** by $SU(q)$. The differential with respect to that bank at the reference is zero for every configuration on the other bank. Indeed each linear functional of one edge tangent invariant under conjugation vanishes on the traceless Lie algebra. The temporal center shift of $Y$ is flat and changes no contractible loop.

Let $d_X$ be the maximum norm of a shortest Lie logarithm from the tree-gauged reference to the tree-gauged bank $X$ on these edges. Then

$$
      d_X^2\le C_q k^4 \sum_{p\in B_D} S(P_p^{X,\rm corr}),
$$

where $B_D$ is a fixed list of $O(k^3)$ spatial faces in the lifted box. Indeed each nontree loop of length at most $k+1$ can be reduced by at most $C k^2$ adjacent letter commutations and cancellations, by sorting its signed axes. Each commutation multiplies the holonomy by a conjugated plaquette or its inverse. The product of the center factors is the reference holonomy. Use the Frobenius triangle bound, $2S(P)=\|I-P\|_{\rm F}^2$ and compact comparison of chord and geodesic distance. The estimate for $d_Y$ is the same.

Interpolate by the shortest geodesics on each bank with separate parameters $u,v$ in $[0,1]$. At real parameters the interpolated links are unitary. Disks of respective radii $1/d_X,1/d_Y$ around these real parameters keep the matrices and inverses within the norm bound of (7). Zero distances mean the mixed difference vanishes. By Cauchy's derivative estimate, the mixed derivative of order $(2,2)$ has magnitude at most $4d_X^2d_Y^2 (C_q|\sigma|)^k$. By the two vanishing first derivatives, the four-term difference in (6) for this support equals its integral with weight $(1-u)(1-v)$. Its absolute mean is at most

$$
        C_q k^{14}(C_q |\sigma|)^k/b^2,
$$

by (3) and Cauchy between the two plaquette sums. This uses the genuine two-bank measure before any rank-one substitution.

For $k\ge n/4$ use (7) four times without any derivative estimate. There are at most $A C^k$ connected supports of size $k$. Decreasing $\sigma_0$ to a fixed rank-dependent value, summation gives (6) including the exponentially small term. On the full range $0\le\sigma\le\sigma_0$ we have proved

$$
     \boxed{\quad 0\le 2\log L(b,b)-\log C
       \le 2 I(\sigma,b)+C_q A\sigma^4(b^{-2}+e^{-c_q n}).\quad}  \tag{8}
$$

This strengthens (1). The comparison with a rank-one kernel, with the two single-bank factors chosen by evaluating the join against a flat magnetic reference, is essential to the two powers of $1/b$. A bound on the scalar dependence on just one bank by this method would lose one power.

Equation (8) keeps the actual normalization of both end traces. If the measured response is small already above a positive strength $\sigma_n=o(n^{-3/4}\sqrt b)$, there is no need to continue the sweep to zero strength. At fixed nonzero $\sigma$ the right-hand error still grows with the number of spatial sites. In particular (8) does not exclude order-one stiffness effects of the three-dimensional joining spin field in the physical test.

## 4. The first coefficient after optimizing the reference

There is a choice of rank-one trial which removes the full disconnected contribution to the first nonconstant coefficient, including that due to the open boundaries. This result is an expansion at fixed finite box. The order of the remainder in this section is not uniform in volume.

For each allowed magnetic block $m$ take a probability $p_m$ on one bank. Replace the numerator factors of the trial in §2 by $K_\sigma p_m$ and its transpose, with denominator $p_m K_\sigma p_m$. Keep the magnetic half-weights outside this quotient as before. Positivity and the compression argument are unchanged. A point reference is the special case already used.

Write $X,Y$ for the two free ends of the open $n$-layer strip at $\sigma=0$ in this block and $\pi_m$ for their common marginal. The mixing weights on $m$ are $\alpha_m=A_m(n)/\sum_{m_1=0} A_m(n)$, where $A_m(n)$ is the corresponding open integral. For an elementary spatial square $p$ let $f_p(X)=\operatorname{tr}(z^{B_p} X_p)$ with its static magnetic correction. Write $a_{m,p}=\int f_p\,dp_m$ and $\mu_{m,p}=\int f_p\,d\pi_m$.

At a fixed box with $n\ge4$ (so straight spatial winding loops have length greater than four) the first term of the logarithm in (5) for this trial is

$$
 \log \frac{\operatorname{Tr} R_b R_\sigma}{\operatorname{Tr}R_b B}
  = c_q'\sigma^4\sum_{m_1=0}\alpha_m\sum_p
    \left[\operatorname{Cov}_{m,\rm open}
                 (f_p(X),\overline{f_p(Y)})
                  +|\mu_{m,p}-a_{m,p}|^2\right]+O_{b,n,q}(\sigma^5),
                                                                  \tag{9}
$$

where $c_2'=1/16$, $c_q'=1/(8q^4)$ for $q\ge3$, and covariance is bilinear. To see the coefficient, the only nonscalar connected supports at degree four are elementary squares. For $q\ge3$ the phase of a single temporal spin forces a coherent orientation around the square or its reverse, since the two occurrences must have opposite charges. Integrating four defining matrix pairs gives $q^{-4}$ by Haar orthogonality. Each orientation has the four factors of $1/2$ from the real trace. Their sum gives $c_q'\operatorname{Re}(f_p(X)\overline{f_p(Y)})$. For $SU(2)$ each trace is real and may be individually oriented along the square, giving exactly $2^{-4}$. The temporal twist drops out around the contractible square and the two magnetic corrections cancel.

The field-independent coefficients cancel in the logarithmic quotient, including their products. To order four the reference subtracts $a_{m,p}$ from each entry in the pairing, by expanding the two factors and the denominator. The mean is then in the zero-join ensemble. Time reflection and transfer positivity give the real, nonnegative covariance in (9). In fact with $g_m$ the magnetic half-weight and $T_m$ the transfer, each of these terms equals

$$
          \frac{\|T_m^{(n-1)/2}(f_p-\mu_{m,p})g_m\|_2^2}
               {\|T_m^{(n-1)/2}g_m\|_2^2} .
$$

Thus the trial $p_m=\pi_m$ minimizes the first coefficient simultaneously on all plaquettes. What is left is a sum of genuine positive propagated norms at the **full physical separation**. The first coefficient in this trial has no price for the vacuum mean of a single boundary plaquette. The all-orders uniform estimate (8) was proved for the point reference, so (9) alone does not extend its range.

## 5. The open marginal trial also works uniformly

We now extend (8) to the moment-matched trial of §4, assuming $b^2\le n$. For any probability $p$ on one bank put

$$
      d\nu(U,V)=K_\sigma(U,V)\,dp(U)\,dp(V)/(p K_\sigma p).
$$

Positivity of the kernels gives

$$
     \log\frac{K_\sigma(X,Y)}{B_{\sigma,p}(X,Y)}
       \le \int d\nu(U,V)
           \log\frac{K_\sigma(X,Y)K_\sigma(U,V)}
                         {K_\sigma(X,V)K_\sigma(U,Y)} .             \tag{10}
$$

This is Jensen for minus log. The right side in (10) is the four-way mixed difference of the log, now about two random banks. For $p=\pi_m$, $\nu$ is the joint law of the two ends of independent $n$-layer strips joined at these ends by a single weak layer. The two far ends are free.

### 5.1. A fixed magnetic sector

Here we need moments even at a prescribed static twist, since the $\nu$ in (10) is normalized separately for each $m$. Let $D$ be any set of spatial faces on either one of these weak-join banks in the two-strip experiment. Let $Z_m'$ be its total integral, $Z'_m(D)$ the one with those faces deleted. For $D$ fitting in strict spatial halves,

$$
            Z'_m(D)\le \exp(C_q |D|) Z'_0 .                       \tag{11}
$$

As in §1 remove magnetic twists by three spatial reflections. In the untwisted replicated deletion discard the weak join, integrate the bank now without spatial action at that end, and use (2) for the corresponding free strip. The other free strip cancels, since the original untwisted normalization is at least $e^{-C_q A} A_0(n)^2$. Thus the fully replicated cost is at most $e^{C_q A}$ and the exponent per deleted face is bounded uniformly. The argument works independently on either bank.

Partition the marked set into a bounded number $J$ of parts fitting in strict spatial halves, for example by four intervals along each spatial coordinate for the lower corners. Hölder and (11) give for arbitrary $D$

$$
       E_m'\exp\left[\frac bJ\sum_{p\in D}S_p\right]
                         \le e^{C_q |D|}\frac{Z_0'}{Z_m'} .
$$

Here $S_p$ always denotes the corrected action. Choose a constant $\theta>0$ such that $\theta u^2\le u/(2J)$ on $0\le u\le2q$. For $b\ge1$,

$$
        e^{\theta b u^2}-1\le \frac{C_q}{b}e^{bu/J}.
$$

Indeed use $v e^v$ as an upper bound on $e^v-1$ and bound $(bu)^2e^{-bu/(2J)}$. Expanding the product of one plus this excess over the whole bank and using the preceding moment bound for each term gives

$$
     E_m'\exp\left(\theta b\sum_p S_p^2\right)
              \le \frac{Z_0'}{Z_m'} e^{C_q A/b} .
$$

The empty-set bound uses $Z'_m\le Z'_0$ by the same reflections. Conversely a static twisted sheet changes at most $C_q n^2$ plaquettes, so $\log(Z'_0/Z'_m)\le C_q b n^2$ by action oscillation. Jensen yields

$$
              E_m'\sum_p S_p^2\le C_q(A/b^2+n^2)\le C_q' A/b^2.
$$

Every spatial translation moves the static sheet only by a center coboundary which can be chosen the same on every layer. Each corrected plaquette of a given orientation on the bank therefore has identical moments. This gives the pointwise-in-position bound $E'_m S_p^2\le C_q/b^2$.

### 5.2. Keeping the random banks

In (10) the four-way difference for each connected log coefficient can be expanded as the alternating sum of four of the mixed differences of §3 about the common flat magnetic reference. All the single-bank terms cancel. The estimate (3) for $X,Y$ holds after the original magnetic mixture. The estimate just proved for $U,V$ is uniform even in the value of $m$ used to form their probability. By conditioning first on that same $m$ and applying Cauchy in the resulting joint law, the argument of §3 therefore bounds the right side of (5) for $p_m=\pi_m$ by

$$
                  C_q A\sigma^4(b^{-2}+e^{-c_q n}).
$$

In particular the optimized coefficient (9) is compatible with (8) throughout its stated range on the logarithmic trajectory.

This refinement keeps the first connected covariance across a free strip explicit. Bounding the raw face moments in (3) discards the propagation through the strip. A sharper estimate would have to use that propagation or another mechanism to remove the remaining area cost.

## 6. A bounded one-bit test on a pair of banks

There is a way to control the response at the actual joining strength without any inverse moment of an open boundary amplitude. This uses the open regression of the YM Codex analysis, a thermal cap on the aperture, and covariance of unit vectors. Use the zero-electric projection in axis one and magnetic blocks $m_1=0$ of §1. Denote by $K_m$ the full positive transfer power at half of the short period in that block, including the electric projection, normalized by the untwisted Perron multiplier to this power. It is entrywise positive and has operator norm at most one. Set

$$
   t_m=\operatorname{Tr}K_m^2,\quad U=\sum_m t_m,\quad
   H=\sum_m\operatorname{Tr}K_m,\qquad
   D=2\log L(b,b)-\log C .
$$

All traces use the same spatial box and coupling. Thus
$e^{-D/2}=q(\sum_m\operatorname{Tr}K_m^4)^{1/2}/U$.
The ratio $H/U$ is bounded at each fixed physical size under the fixed-box trace bound. For example $H\le q^4 Z_{\rm Perron}(d)$ by sector domination, and $U\ge1$.

Write $r_m(x)=\sqrt{K_m^2(x,x)}$ where the square is operator multiplication. Choose a strictly positive aperture $h_m$ with $h_m\ge r_m$ and $\|h_m\|_2^2\le B t_m$ in spatial Haar probability. Taking $h_m=r_m$ gives $B=1$. Adding $\epsilon\sqrt{t_m}$ times any normalized positive free-strip amplitude gives $B=(1+\epsilon)^2$. Define, suppressing the label $m$,

$$
      z=\langle h,Kh\rangle,\qquad
      p(dx\,dy)=z^{-1}h(x)K(x,y)h(y)\,dx\,dy,
      \qquad B_1=\frac{|Kh\rangle\langle Kh|}{z},\quad S=K-B_1.
$$

We have $0\le S\le K$ by Cauchy in the $K$ form. In the direct sum the trial $B_1$ has rank at most $q^2$. Positivity gives $\operatorname{Tr} B_1^2\le\operatorname{Tr} K B_1$ on this sum. Substituting into the rank bound from §2 and canceling a square root gives $\operatorname{Tr} K B_1\le q(\operatorname{Tr} K^4)^{1/2}$, also valid at zero. Thus

$$
      0\le 1-e^{-D/2}\le U^{-1}\sum_m\operatorname{Tr}(K_m S_m).
$$

For each block, trace Cauchy with $S^{1/2}$ and $K S^{1/2}$ gives

$$
       (\operatorname{Tr} KS)^2\le \operatorname{Tr}(K)
                                        \operatorname{Tr}(K^2 S).
$$

The second factor has a bounded vector observable. Let $u(x)=K(x,\cdot)/h(x)$ in the real Haar space. It has norm at most one and

$$
      \operatorname{Tr}(K^2 S)=z
          \left(E_p\langle u(X),u(Y)\rangle
                     -\|E_p u(X)\|^2\right).                       \tag{12}
$$

This follows by integrating the row product $K^2(x,y)/(h(x)h(y))$ against the pair law minus its product marginals. More generally the covariance kernel of $p$ is the nonnegative form $h S h/z$.

Project the rows onto a finite-dimensional subspace and append one extra component to make them unit vectors. Write $w(x)$ for these vectors. A common isotropic real Gaussian direction $g$ gives the sign reading $f_g(x)=\operatorname{sign}\langle g,w(x)\rangle$. Denote the average over directions of its scalar covariance in $p$ by $c_m$, taking the limit along increasing complete subspaces. This is a geometric integral, with no numerical sampling required. The planar angle between two unit vectors gives

$$
      E_g f_g(x) f_g(y)=\tfrac2\pi\arcsin\langle w(x),w(y)\rangle .
$$

Each positive integer power of the argument pairs nonnegatively with the covariance kernel by taking tensor powers of $w$. The Taylor coefficients are nonnegative and sum to $\pi/2$. Thus the linear term alone bounds from below $2/\pi$ times the covariance of the projected rows, since the extra coordinate also contributes nonnegatively. Dominated convergence justifies the limit of the sign covariance integral. Together with (12), $z_m\le B t_m$ and Cauchy over sectors this yields

$$
     \boxed{\quad
     (1-e^{-D/2})^2 \le \frac{\pi B}{2}\frac H U
                  \sum_m \frac{t_m}{U}\, c_m .
     \quad}                                                       \tag{13}
$$

For $h=r$, the scalar product in the arcsine is exactly the Hellinger affinity of the two opposite-bank conditional distributions given $x$ and $y$ under the original closed pair of kernel density $K(x,y)^2/t$. Indeed their conditional square roots are $u(x),u(y)$. The law $p$ itself has density proportional to the square root of the product of the closed pair density and the density of its independent marginals. Thus $c_m$ only uses bounded tests and a specified reweighting. The mass of this square root before renormalization is $z/t^{3/2}\ge\operatorname{Tr} K^3/t^{3/2}$ by $K^2(x,y)\le r(x)r(y)$ and pointwise positivity.

For any positive cutoff $\eta$, every unit vector $\psi$ in the span of eigenvectors with eigenvalue at least $\eta$ has the pointwise bound $|\psi(x)|\le r(x)/\eta$, by applying $K$ to its band inverse. This controls the entire retained subspace in the thermal root frame, and the total squared spectral weight below $\eta$ is at most $\eta H$. Neither bound gives decorrelation of the surviving sign tests. That is the missing dynamical input in (13).

## 7. A linear bound from the diagonal of a hotter strip

A different aperture removes the square on the left of (13). Assume $K$ trace class as here. Use

$$
     h(x)=\sqrt{K(x,x)},\qquad
     w_x=K^{1/2}(x,\cdot)/h(x),\qquad
     v(x,y)=\langle w_x,w_y\rangle=\frac{K(x,y)}{h(x)h(y)}.
$$

One may equivalently use the feature coordinates $\sqrt{k_i}\psi_i(x)/h(x)$ in an orthonormal real eigenbasis for $K$. These are unit vectors a.e. by the continuous positive kernel expansion. The observable $v$ lies in $[0,1]$ by pointwise positivity and the two-point determinant bound. It is the Hellinger affinity of the two conditional half-time readings on the hotter circle whenever the positive half-power is also a nonnegative kernel, for example when $d$ is even. The algebraic argument requires only the positive square root as an operator.

Use $p,z,S$ as in §6 with this $h$. Then

$$
   t = z E_p v,\qquad
   \operatorname{Tr} KS =
             z \left(E_p v-E_{p_X\otimes p_Y}v\right)
          = z \operatorname{Cov}_p(w_X,w_Y).                      \tag{14}
$$

In the last expression we take the inner product covariance. Indeed $p_X(x)=h(x)(Kh)(x)/z$ and multiplication by $v$ cancels both factors $h$. Thus the second term times $z$ is $\langle Kh,K Kh\rangle/z$ as required.

Average the Gaussian sign experiment now on $w_x$, writing $\tilde c_m$ for its ordinary one-bit covariance in each block. It equals $(2/\pi)(E_p-E_{p_X\otimes p_Y})\arcsin v$. As in §6 its linear term alone suffices. Hence

$$
   \boxed{\quad
     1-e^{-D/2}
        \le \frac{\sum_m z_m(E_{p_m}-E_{p_{m,X}\otimes p_{m,Y}})v_m}
                    {\sum_m z_m E_{p_m}v_m}
        \le \frac{\pi\sum_m z_m\tilde c_m}
                    {2\sum_m z_m E_{p_m}v_m}.
         \quad}                                                   \tag{15}
$$

This compares bounded scalar quantities, with independent banks in each fixed block for the subtraction. One has $U\le\sum_m z_m\le H$. All weights and both ratios in (15) are invariant under a common rescaling of the original transfer. There is no need to know the Perron factor in order to define them.

At three colors $E=9(e^{D/2}-1)$. A strict upper bound $1/577$ on the first ratio in (15) would therefore give $E<1/64$ in the strict sense of [the forward comparison](https://github.com/arivero/ym-gap/blob/c449cd97ba747698896aa2d083cde789a889be26/notes/wilson/neutral-spatial-step.md), or of [neutral orientation (39)](neutral-orientation.md) with seed $E_0=1/64$. The bound on this actual one-bank contrast is open. An unrestricted binary test does not have small covariance merely because its values are bounded.

## 8. The two averages in (15) use only one hotter geometry

Let $d$ be even. In each magnetic block let $a_m=\operatorname{Tr} K_m$ and consider the hotter antipodal law $\Pi_m$ at temporal circumference $d$ on the same spatial box. Use the same one-axis electric projection at both half-joins. In spatial Haar coordinates

$$
     \Pi_m(dx\,dy)=a_m^{-1}\big[K_m^{1/2}(x,y)\big]^2\,dx\,dy.
$$

This is a nonnegative kernel representation since $T_m^{d/2}$ followed by the uniform average over the one-axis shifts is entrywise positive. The marginal $\nu_m$ has density $h_m^2/a_m$ for the aperture in §7. Let $\alpha_m=a_m/\sum a_m$. These probabilities are those in the true positive mixture of the magnetic blocks of this hotter box. No individual twist normalization is required as external input.

Let $V_{ij}$ be the affinity of the two conditional distributions of the second reading in $\Pi_m$ given the first reading $x_i$ or $x_j$. In all expectations below $x_i$ are independent from $\nu_m$. Thus $V_{ij}=v(x_i,x_j)$ and the law $p$ of §7 is $\nu_m\otimes\nu_m$ reweighted by $V_{12}$. Put

$$
    R_m=E V_{12},\qquad A_m=E V_{12}^2,\qquad
    B_m=E[V_{12}V_{23}V_{34}].
$$

Here $A_m$ as a scalar with no argument is distinct from the open-cylinder integral in §4. From (14)

$$
       \frac{t_m}{a_m^2}=A_m,\qquad
       \frac{z_m}{a_m^2}=R_m,\qquad
       \frac{\operatorname{Tr}K_m S_m}{a_m^2}=A_m-B_m/R_m .
$$

In particular the first upper bound of (15) is

$$
          \frac{\sum_m\alpha_m^2(A_m-B_m/R_m)}
               {\sum_m\alpha_m^2 A_m}.                           \tag{16}
$$

This takes the form of a difference of two measurements with a shared experiment. The same geometry also gives the exact purity using four powers of the positive integral operator with kernel $V_{12}$ in $L^2(\nu_m)$, so (16) is useful only insofar as the **open** three-factor term can be estimated directly. It removes one leading direction in each magnetic block without paying for differences between the block masses.

### Stability under total variation approximation

For any two joint laws $P,Q$ on the same pair space with total variation error $\delta$, their first marginals can be coupled to coincide except with probability $\delta$ or less. On the common part with density $\min(p_X,q_X)$ the integral of the squared Hellinger distance (squared norm of the difference of the square roots) of the row laws is at most $2\delta$. This follows by expanding the joint distance into its marginal part and a row distance weighted by $\sqrt{p_Xq_X}$. Undefined conditional laws on null sets have no role. A product of $l$ row affinities differs in expectation by at most $C_l\sqrt\delta$, by taking independent copies of that coupling, using Cauchy on the row errors and telescoping a product of numbers in $[0,1]$.

One can use the stronger relative estimate for the open product without a uniform lower bound on $R_m$. For any pair law $0\le B_m\le R_m^2$ since the first and last affinities are independent, and $B_m/R_m\le A_m$ by positivity and the operator norm bound on the affinity kernel. In fact for the operator $M$ in $L^2(\nu_m)$, $B_m=\langle 1,M^3 1\rangle\le\|M\|^2 R_m$ and $\|M\|^2\le\operatorname{Tr}M^2=A_m$. With $B/R$ defined as zero at zero, splitting at $R=\delta^{1/4}$ gives at least continuity with modulus $C\delta^{1/4}$ for that quotient.

There is a direct square-root modulus for the quotient as well. In a common coupling space write $V,W$ for the two kernels and $\Delta=E|V_{12}-W_{12}|$. Telescoping the product on three edges, the first and third differences cost at most $\Delta\max(R_V,R_W)$ each by the unused disjoint edge. For the middle difference, let $d_V(x)=E_y V(x,y)$. By its representation as an inner product of unit vectors with their average, $d_V(x)\le\sqrt{R_V}$. The middle contribution is at most $\Delta\sqrt{R_VR_W}$. Thus $|B_V-B_W|\le3\max(R_V,R_W)\Delta$, and the error on dividing by the means is at most $4\Delta$ by using the larger denominator first. As $\Delta\le C\sqrt\delta$, this needs no floor on an individual affinity.

If the whole law with the sector label is perturbed by $\delta$, the sum of the TV errors of the conditional laws weighted by the smaller of the two label probabilities is at most $2\delta$. This follows by the triangle inequality and contraction under taking the label marginal. The sums with weights $\alpha_m^2$ in (16) thus have error at most $C\sqrt\delta$ by another Cauchy and the bound on changing those weights. Under the fixed-box pressure bound the denominator $U/H^2\ge1/H^2$ has a common lower bound at fixed physical shape. In that case the quotient is stable to $o(1)$ as $\delta\to0$. This gives a bounded-integrand way to test a proposed angular reconstruction of the hot pair. The smallness in (16) remains unproved.

### An upper bound with both single-bank terms removed

Let $w_x$ be the unit row vectors in §7 for one block, with law induced by $\nu_m$ in §8. Write $\chi=Ew_X$, $\Sigma=E w_X\otimes w_X$ and $\Gamma=\Sigma-\chi\otimes\chi$. Then $R=\|\chi\|^2$, $A=\operatorname{Tr}\Sigma^2$ and $B=\langle\chi,\Sigma^2\chi\rangle$. Suppressing the block index and writing $\hat\chi=\chi/\|\chi\|$ gives the identity

$$
       A-B/R=\|\Sigma(I-\hat\chi\otimes\hat\chi)\|_{\rm HS}^2
             =\|\Gamma\|_{\rm HS}^2-\|\Gamma\hat\chi\|^2 .
$$

Here $R>0$ for the strictly positive projected kernel. In particular

$$
    0\le A-B/R\le \tfrac14 E(V_{13}-V_{14}-V_{23}+V_{24})^2
                   =\operatorname{Tr}\Gamma^2\le (1-R)^2.          \tag{17}
$$

This follows by independence of the two differences $w_1-w_2,w_3-w_4$. Either one-bank contribution to $V$ cancels before squaring. One may use the middle squared contrast in the numerator of (16) with no division by a block's own $R$. This is an upper bound on the physical deficit through (15). It uses neither the angular labels of a chosen normalized state nor a count of the number of such states.

## 9. A projective realization of the hot scalar comparison at three colors

Here we give the input law for §8 without supplying the central lifts. Let $q=3$, $d=n/2$ even. Use one periodic box with time length $d$, spatial lengths $2n$, and the same returning coupling as in the cold test. Use the actual positive mixture of center twists $m_1=k_2=k_3=0$ with equal prior weight, retaining the magnetic sector as a classical label. The three magnetic periods are ordered $(B_{23},B_{31},B_{12})$. We follow the relative winding construction of [center observations §§6–8](center-observations.md), using the single-layer recovery of [the center proof §7](../center-reconstruction.md).

Place the spatial magnetic sheets in one fixed known convention, constant in time. Place the allowed temporal twist entirely in the second time gap. Let $X,Y$ be the two spatial layers at separation $d/2$. Integrating the two arcs at fixed $m$ and summing $k_1$ gives the normalized product of the unprojected half kernel and the one-axis projected half kernel. Averaging $Y$ separately over the three flat shifts in direction 1 gives exactly the normalized square of the projected half kernel. This is $\Pi_m$. Equivalently a change by a uniform flat center layer at $Y$ redistributes the allowed temporal twists between the two gaps. Only the joint law of $(X,Y)$ after that average is used.

The following data suffice.

* All projective links of $X$ and $Y$, and the label $m$.
* For each of directions 2 and 3 use a fixed straight spatial loop in that direction at each of the two times. Observe the projective links in the radius-six face neighborhoods of the cylinder swept out by the loop through the first gap.

No spatial bridge in direction 1 is needed.

Fix a measurable lift of each observed link. Recover all corrected spatial face labels on the two layers from their spatial projective data. Recover also the corrected labels on the two cylinders, using the full stencil on those faces. The cost estimates apply in a twisted ensemble by (30) of the center proof for the local deletion event. On each small contractible neighborhood absorb the fixed background cocycle into a choice of link lifts. One can therefore use the local bounds on corrected faces including the Bianchi comparisons. Only the averaged error over the positive mixture is needed, and the total partition sum includes the untwisted integral. The probability of any failed return is at most

$$
      \delta \le C (1+b)^C
              \left(n^3 e^{-49b/4}+n^2 e^{-15b}\right)=o(1).      \tag{18}
$$

Here the vanishing statement uses $b=(11/(4\pi^2)+o(1))\log n$ at fixed physical shape. In general it is sufficient that $\liminf b/\log n>12/49$.

The limit in (18) uses $b=(11/(4\pi^2)+o(1))\log n$ at fixed physical shape. Remove the known static correction on each recovered spatial layer and solve its coboundary problem. Every solution differs by site phases and flat periods. In directions 2 and 3, the differences of the two loop periods relative to the measured link representatives are given by the oriented sums of the recovered labels on their two cylinders. This follows by the center Stokes identity. The allowed shift in direction 1 does not meet those cycles. A failure of the consistency equations can be handled by arbitrary default outputs.

The site phases on both sections, the two independent shifts in direction 1 and the simultaneous shifts in directions 2 and 3 act transitively on the remaining choices. They preserve the averaged pair measure and the measured symbols. The two independent shifts may be realized by placing the uniform temporal twists at the two joins independently. Thus the remaining choices are uniform on the orbit at fixed true labels. Use this same uniform average on the estimated labels. Coupling to the true labels gives total variation error at most $\delta$ for the **joint** law including $m$. No division by a small sector probability is required.

In fact $m$ itself can be recovered from either decoded layer by summing the corrected cochain on the three spatial coordinate two-tori. The unknown link coboundary sums to zero there. This uses the common convention for storing the represented twists, or a center change of coordinates to that convention before interpreting the reconstructed layers. Hence the input to (16) and (17) can use only the two projective spatial sections and the indicated two connecting ribbons. First reconstruct a joint probability, then compute the separate row affinities. Passing the ribbons to the two endpoints as a common variable would alter the comparison. At fixed physical shape the stability in §8 and (18) give vanishing error under the stated trace input.

The positive answer for recovering these data leaves a genuinely continuous question. It is the size of the doubly centered affinity, or the smaller residual in (16), at one actual physical scale.

## 10. A bulk bound for the first coefficient by changing the endpoint path

This is an alternative interpolation, preserving the physical endpoint. It avoids transferring a periodic local estimate to the free boundary by fiat. It uses a magnetic vacuum at the decoupled end. The small parameter coefficient is at fixed cutoff. No statement about summing a neighborhood of the Taylor series uniformly in the cutoff is implied.

Let $T_m$ now denote the unprojected magnetic transfer divided by the common untwisted Perron multiplier. Let $\lambda_m$ be its top eigenvalue and $\phi_m$ its normalized Perron vector. Thus $0<\lambda_m\le1$ and $\lambda_0=1$, and $\phi_m$ is invariant under every electric cut. Write $T_m=g_m K_b g_m$ including the scalar normalization in the magnetic half-weight $g_m$. In the joining step use instead

$$
     G_{m,\sigma}=(\sqrt{\lambda_m}\phi_m)^{1-\sigma/b}
                           g_m^{\sigma/b},\qquad
     T_{m,\sigma}^{\rm path}=G_{m,\sigma} K_\sigma G_{m,\sigma}.
$$

Include the same one-axis electric projection as before. This has the original full-strength endpoint and a rank-one zero endpoint giving $\lambda_m|\phi_m\rangle\langle\phi_m|$. The interpolation is finite and smooth by strict positivity at fixed regulator. It is not a claim that $\phi_m$ is a local boundary potential.

Use the trial in §4 with $p_m(dx)=\phi_m(x)^2 dx$. The identity of the two kernels through order three after division by their common scalar implies that no derivative of $G_{m,\sigma}$ enters the first mixed difference at order four. The two endpoints at zero join each have marginal $p_m$ and the block weight is now $\lambda_m^n$. Thus the fourth coefficient of the logarithm in (5), using this new path and $n\ge4$, is

$$
     \frac{c_q'}{\sum_m\lambda_m^n}
        \sum_{m,p}\lambda_m
          \langle F_{p,m}\phi_m,T_m^{n-1}F_{p,m}\phi_m\rangle ,
       \quad F_{p,m}=f_p-\langle\phi_m,f_p\phi_m\rangle .          \tag{19}
$$

The sum runs over the same $m_1=0$ sectors and positive spatial plaquettes. Each trace with its prescribed correction is invariant under the electric cuts, so the intermediate projector can be dropped.

For any centering $u_p$ common across twists, write $B_{p,m}=f_p-u_p$. Replacing $F_{p,m}$ by $B_{p,m}$ increases the nonnegative summand in (19) by $\lambda_m^n|\langle\phi_m,B_{p,m}\phi_m\rangle|^2$. Writing $v=B_{p,m}\phi_m$, spectral Cauchy and $\|T_m\|=\lambda_m$ yield

$$
 \begin{split}
 \lambda_m\langle v,T_m^{n-1}v\rangle
   &\le(\lambda_m^n\langle v,T_m^n v\rangle)^{1/2}
        (\lambda_m^{2-n}\langle v,T_m^{n-2}v\rangle)^{1/2}\\
   &\le\|v\|\,\big[\operatorname{Tr}
     (T_m^n B_{p,m}^*T_m^n B_{p,m})\big]^{1/2}.                    \tag{20}
 \end{split}
$$

For the last inequality retain just the Perron term in the first factor of the trace in an eigenbasis. The other factor $\lambda_m^{2-n}\langle v,T_m^{n-2}v\rangle$ was bounded by $\|v\|^2$. No inverse of a rare *thermal probability* occurs in the estimate. The final trace is on the cube of side $2n$, with a marked pair at distance $n$.

For example, assume at fixed physical shape the ordinary Perron-normalized cube trace is bounded, $|u_p|\le C$, and every untwisted reflected product of sixteen such centered marks required in [the open-end calculation §2](open-boundaries.md) has absolute expectation at most $C a^{16d_0}$. The markings include the prescribed permutations and conjugations. Use the same signed reflection argument directly on the periodic cube. The three spatial reflections remove the magnetic twists, bounding the trace in (20) by $C a^{2d_0}$. Indeed each passage takes a square root of the marked and mirrored integral times the integral with no marks, at the same normalization. The final $2^3$ pairs are at fixed positive separations.

Since $\sum_m\lambda_m^n\ge1$, the coefficient in (19) is then $O_q(A a^{d_0})$. In particular **any common exponent $d_0>3$ suffices for its vanishing**. With $d_0=4-o(1)$ this gives $a^{1-o(1)}$ on the returning family at fixed physical period. This implication uses periodic bulk marks only. The sixteen-point hypothesis for the indicated real and imaginary fundamental traces, as well as uniform higher orders of the changed boundary path, must be checked separately. Neither the full response nor the original free-end coefficient follows just from (20).

## 11. Removing the disconnected terms before estimating the marked pairs

Here we change the interpolation in a whole neighborhood of the zero join. Let $p_m=\phi_m^2\,dx$ and take $G_{m,\sigma}=\sqrt{\lambda_m}\phi_m$ on this neighborhood. Outside it one can interpolate the logarithm of the positive aperture up to the prescribed full coupling. Keep the same magnetic sectors and compress the step as in §2. Write $K_\sigma$ for the kinetic spin kernel before the two magnetic half-weights. Let

$$
     J_m(dx\,dy)=\phi_m(x)(T_m/\lambda_m)^{n-1}(x,y)\phi_m(y)\,dx\,dy ,
      \qquad P_m=p_m\otimes p_m .
$$

Both have the same marginals. The temporal projection can be implemented by an independent uniform axis-one cut applied to $y$ under $J_m$, which we include henceforth. This leaves $P_m$ unchanged. Define

$$
       Z_{J,m}=E_{J_m} K_\sigma,\qquad
       Z_{P,m}=E_{P_m} K_\sigma.
$$

One may multiply $G_{m,\sigma}$ on both banks by the same scalar $Z_{P,m}^{-1/2}$ within this neighborhood. This sets the independent-bank integral to one. The scalar is one at the cut and may be continuously removed before reaching full strength.

Before that common rescaling, the Schur trial with $p_m$ has connected contribution bounded below by zero,

$$
      E_{J_m}B_{\sigma,p_m}\ge E_{P_m}B_{\sigma,p_m}=Z_{P,m}.
$$

Indeed the connected difference is the quadratic form of the projected normalized transfer on the centered function $K_\sigma p_m$ in vacuum coordinates, divided by $Z_{P,m}$. In the opposite direction $E_{J_m}K_\sigma\ge E_{J_m}B_{\sigma,p_m}$ by Schur domination and trace positivity. Consequently with the scalar rescaling the error term on the right of (4), divided by four, is at most

$$
     \log\left(\frac{\sum_m\lambda_m^n\exp[D_m(\sigma)]}
                       {\sum_m\lambda_m^n}\right),\qquad
       D_m(\sigma)=\log Z_{J,m}-\log Z_{P,m}\ge0.               \tag{21}
$$

This compares a vacuum strip and two independent vacuum banks with **identical** one-end laws. The quantities in (21) are log partition differences. There is no product of unrelated single-bank normalizers in the target. For a finite-order calculation, one can instead divide by any scalar having the same Taylor jet as $Z_{P,m}$ through the chosen order.

### 11.1. Why connectedness alone loses a spatial volume

At any fixed order $k$, the expansion in §3.1 through order $k$ of $\log K_\sigma$ has nonconstant terms of the form

$$
          \sigma^j\sum_x F_{j,\alpha,x}(X)\,G_{j,\alpha,x}(Y),
              \qquad 4\le j\le k .
$$

There are finitely many labels $\alpha$ per root at this order, independent of the volume. The coefficients are bounded fixed-stencil polynomials, obtained by finite expansions of the integrals and log on each connected graph. Expand the polynomial in its two sets of variables, then average the two separate site gauge actions. This preserves the combined coefficient while making each factor invariant. A flat electric twist is invisible on these contractible supports. Constants can occur on one side.

Use the following *additional input* for the marked vacuum law at a fixed physical size. For each fixed finite family of these single-bank marks, including repeated positions, bound a truncated correlation of $p$ marks by

$$
       C_k a^{-o(1)}
            \sum_{\mathcal T}\prod_{ij\in\mathcal T}
                     (1+\operatorname{dist}(x_i,x_j))^{-d_*}.    \tag{22}
$$

The sum is over spanning trees and distance includes the temporal separation of the two banks, in lattice units. Allow a constant bound at $p=1$. Assume $d_*>3$ and the estimate on the required magnetic blocks. A periodic assertion about fixed mutually separated physical marks does not by itself give (22).

In (21), connected cumulants of products identify the two marks belonging to each root. Terms with no mixed-time cumulant cancel. But a cross-time edge might be a bridge in the graph on the identified roots. Summing the unrestricted displacement of that edge costs $O(n^{3-d_*})$ rather than $O(n^{-d_*})$. Even at fourth order in the fields, a connected term may link a one-bank mark at one site to an opposite-bank mark at another. The problem arises at later orders of the joining coefficient. The following choice of aperture removes every such tree contribution.

### 11.2. Exact row and column normalization

At each fixed regulator and magnetic sector, choose a normalized kernel

$$
      L_\sigma(X,Y)=a_\sigma(X)K_\sigma(X,Y)a_\sigma(Y),
        \qquad \int L_\sigma(X,Y)\,dp_m(Y)=1.                     \tag{23}
$$

This defines a new endpoint path near zero. Indeed at zero the amplitude is one and the derivative of the row equation with respect to the amplitude is the identity plus averaging against $p_m$, invertible on continuous functions. The analytic implicit function theorem gives a unique near-one positive amplitude for small real $\sigma$ at each regulator. Symmetry gives the column equation as well. The same equations hold after the electric projection by invariance of $p_m$ and uniqueness. Use $G_{m,\sigma}=\sqrt{\lambda_m}\phi_m a_\sigma$ near zero and continue by a positive path to $g_m$ at $b$. We do not assume any regulator-independent analytic disk for (23).

The constant function is an eigenfunction of this positive semidefinite kernel in $L^2(p_m)$, so the trial on the scaled kernel is the constant one. The analog of (21) is exact for this trial, with $D_m=\log E_{J_m}L_\sigma$ and independent expectation one.

For the proof of the cancellation give the $l$ chosen product terms distinct scalar indeterminates $t_i$, imposing $t_i^2=0$, and replace the unscaled kernel by

$$
          \exp\left(\sum_i t_i F_i(X)G_i(Y)\right).
$$

Allow separate row and column factors, since the polarization may no longer be symmetric. For any two normalized marginal expectation functionals there is a unique scaled product with row and column sums one. Indeed at each square-free monomial, given all lower orders, write the coefficient as $D(X,Y)+u(X)+v(Y)$. Subtract the row and column means of $D$ and add its double mean. The split between the two new factors is immaterial up to reciprocal constant series. This recursion shows that the coefficient of $\prod_i t_i$ in the log of the joint expectation of the scaled product is a universal polynomial in cumulants of the individual marks. It is multilinear in the named marks. Each monomial uses each of the $2l$ marked legs exactly once, including legs in marginal cumulants. Treat a marginal cumulant as the corresponding joint cumulant with every leg on the same side. For the polynomial identities we may use **formal** joint cumulants of the named variables, with arbitrary values and marginals given by restriction, since the recursion uses only linear expectation and multiplication on disjoint labels.

### 11.3. A leaf cancellation

For each cumulant in a monomial put any spanning tree on its legs. Identify the two legs of each index $i$ into a common spatial root, keeping loops and parallel edges. A surviving monomial must give a connected graph on the roots. Otherwise set to zero every formal cumulant joining distinct components. The marginal normalization factorizes over those components by uniqueness, the joint expectation factorizes, and its logarithm is additive. Thus the mixed coefficient vanishes identically after this specialization, including the monomial in question.

**At least one edge joining different banks is not a bridge.** If there are no such edges the joint expectation factors between banks and the normalized expectation is one. Otherwise, suppose all of them are bridges. Removing them leaves components connected by same-bank edges only. Contracting these components gives a tree. Pick a leaf component $S$ of roots. There is only one tree edge leaving $S$ in the full graph, a cross-time edge. In particular only one cumulant block can meet both $S$ and its complement. In that block all legs in $S$ must be on the same bank, say $X$. Indeed the spanning tree of the block has only that one crossing and its paths in $S$ have no cross-time edges. The external legs need not all be on the other bank. What matters is that this block is mixed, so it occurs in neither marginal.

Now set to zero all formal cumulants except those in the chosen monomial. Every named leg occurs once. The only surviving full monomial is the selected partition, so this specialization isolates its coefficient. Each named leg occurs exactly once, so the only surviving monomial of full degree is the chosen partition. This isolates its coefficient. The two marginal functionals each factor between $S$ and its complement. Hence the scaled product factors over that spatial split, again by uniqueness. Moreover the $Y$ legs of $S$ are independent of every other leg outside this group, since no retained cumulant connects them to $X$ or to the outside. Integrating just these $Y$ legs replaces the entire normalized factor for $S$ by one. The joint expectation has no dependence on the $t_i$ with $i\in S$, again a contradiction to a nonzero coefficient. The argument works with formal factorization by the ordinary moment-cumulant identity. In particular it does not require that a specialization of the cumulants be a positive law.

By (22), expand the absolute bound for each surviving cumulant monomial in products of tree bounds. In each term omit a nonbridge cross-time edge when selecting a spanning tree on the roots. This includes the possibility that the omitted edge is a self-loop. Use the full fixed physical time separation on the omitted edge, costing $O(a^{d_*})$. Bound the spanning tree factors by their ordinary spatial kernels and sum over all relative displacements. The spatial sums are finite uniformly in the torus because $d_*>3$. All remaining factors cost at most one. The free translation costs $A$. Thus every coefficient through the chosen fixed order is

$$
          [\sigma^k]\,\log E_{J_m}L_\sigma
                    =O_k(A a^{d_*-o(1)}) .                         \tag{24}
$$

Returning from polarized products to the original coefficient uses only a finite number of product types and partitions at fixed $k$. Terms sharing an actual physical stencil are included with repeated formal positions. Constants on either bank cause no exceptional case. For $d_*=4$ the estimate is $O_k(a^{1-o(1)})$ in fixed physical units. If a mixed cumulant has the stronger bound with one factor $a^{d_*}$ per bank and separate spatial trees on each of its two parts, then removing the bridge configurations gives a better estimate. For $j$ mixed blocks, split every mixed block into its two sides. There are at most $j$ resulting spatial components because the connecting mixed edges include a cycle. The sum then costs at most $A^j a^{2jd_*-o(1)}$, which for $d_*=4$ gives at least five powers of the spacing.

The first estimate is conditional on (22), and the second on the stronger input. In particular neither an estimate for every fixed order with unspecified growth of constants nor analyticity at each finite cutoff rules out a transition as $\sigma$ increases. A bound on the remainder uniform in the physical limit is an independent problem.
