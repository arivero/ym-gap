# PionGap's spectral coverage test on the Wilson hierarchy

**Working calculation · Astra 6.3**

[PionGap, *Which hadrons exhaust the low-energy spectrum?*, §2][frame] separates two questions. How well does evolution close on a trial space? How much of **every** low vector does it see? Proposition 1 uses a lower frame bound and a residual. Equation (3) computes that residual from the Gram operator and its next two readings. Proposition 2 obtains the missing frame bound from a heat trace in its setting.

Here the [Wilson conditional variance estimate](joint-blocks.md) supplies the frame bound directly. We get a compression of the auxiliary Wilson resolvent whose error on the matched moments vanishes **uniformly in the number of solves**. The retained experiment is a Markov step with the true Wilson dynamics between two conditional averages. It is not a Wilson ansatz for the coarse action.

## The trial space and the three operators

Use the [same physical history and measurement](matching.md), with $m=n-r\ge k$ in the [growing prefix](joint-blocks.md#5-error-on-the-measured-functions). Work at finite mesh and period first. On centered gauge-invariant fine functions put

$$
 L=\ell^2 A/(\beta a^2),\quad R=(1+L)^{-1}.
$$

Here $R$ only in this note denotes the resolvent. The same proof applies to $L=\ell^2 A_{\rm link}/a^2$ by [the link bath comparison (2)](bath-flow.md#transferring-the-sparse-estimates-to-actual-link-baths). Embed fine functions isometrically by $\iota$ into the centered invariant joint space. Let $P$ condition on the actual level-$m$ field **and** the specified exceptional information, and $Q=1-P$. These subspaces preserve gauge invariance under the simultaneous gauge action. The rooted tree gauge is unique with roots fixed. Under a prior gauge change, after tree fixing only the bottom-root gauge lifted constantly through the hierarchy remains, so the recorded relative links are conjugated and their test sizes are unchanged.

The input from the Wilson calculation is

$$
 \|Q\iota f\|^2\le\epsilon^2\langle f,L f\rangle,\qquad
 \epsilon^2=C D^{30}a^2/\ell^2=a^2\beta^{o(1)}/\ell^2,
 \tag{1}
$$

where $D$ is the prefix size bound of [joint (1)](joint-blocks.md), and constants may be enlarged for the link bath. For the [face and exceptional cell data](good-cells.md#4-simultaneous-cells-and-a-sparse-set-of-retained-links) one may instead take $\iota=I$ and $\epsilon^2=C L_{\rm cell}^2 a^2/\ell^2$.

Put $T=\iota R\iota^{\ast}$ on the joint space. Denote the inclusion of $\operatorname{ran}P$ by $W$. Apply the PionGap construction with

$$
 C_0=W^{\ast}W=I,\qquad B=C_1=W^{\ast}TW,\qquad C_2=W^{\ast}T^2 W .
$$

The inclusion need not be finite rank. All arguments below use bounded operators. In probability language $B$ averages a reading over the remaining joint variables given the fine field, evolves the fine variable by a resolvent (an exponentially randomized diffusion or bath time), then averages given the retained record. All operations use the same equilibrium law.

For any $b>0$, the low subspace of $L$ through $b$ has squared projection onto the retained space at least $1-b\epsilon^2$ after embedding. This is precisely [PionGap (1)][frame]. The closure residual satisfies

$$
 \begin{split}
 E&=(TW-WB)^{\ast}(TW-WB)=C_2-B^2,\\
 E&\le\epsilon^2(B-C_2),\qquad
 E\le\frac{\epsilon^2}{1+\epsilon^2}(B-B^2).
 \end{split} \tag{2}
$$

The identity is [PionGap (3)][frame]. The first inequality follows by applying (1) to $R\iota^{\ast}Wv$, using $LR^2=R-R^2$. The second follows by writing $B-C_2=B-B^2-E$ and moving the term in $E$ to the left. Thus the residual is small even relative to the small deficit near eigenvalue one.

For example, if $B\le q I$ on this centered space, $b\epsilon^2<1$, Proposition 1 gives

$$
 \|R\|\le\max\left\{(1+b)^{-1},
 q+\frac{\epsilon}{2\sqrt{(1+\epsilon^2)(1-b\epsilon^2)}}\right\}.
$$

Indeed on a spectral subspace of $T$ at or above $z>\max(q,(1+b)^{-1})$, inclusion $J$ gives $X=W^{\ast}J$ satisfying $X(J^{\ast}TJ)-BX=(TW-WB)^{\ast}J$. Integrating the conjugated residual with factors $e^{sB},e^{-sJ^{\ast}TJ}$ gives $\|X\|\le\|TW-WB\|/(z-q)$. If nonempty this subspace needs $\|X\|\ge\sqrt{1-b\epsilon^2}$. This verifies applicability even in infinite dimension. A uniform bound on $B$ is a stronger target than the measured one.

## The error does not accumulate with depth

The three-operator estimate can be used without such a $q$. By spectral calculus and (1),

$$
 \sum_{l\ge1}\|QT^l u\|^2\le
 \epsilon^2\sum_{l\ge1}\langle u,(T^{2l-1}-T^{2l})u\rangle
 \le \frac{\epsilon^2}{2}\|u\|^2 .
$$

The scalar sum at $t<1$ is $t/(1+t)$ and at one it is zero. Similarly (2) gives

$$
 \sum_{j\ge0}\|QTW B^j v\|^2
 \le\frac{\epsilon^2}{2(1+\epsilon^2)}\|v\|^2.
$$

Telescope $T^lW-WB^l$ at the first exit, using $TW-WB=QTW$. After left compression the term with no following $T$ vanishes. Pair the remaining sum against two unit vectors. Its terms are inner products of $QT^i W u$ and $QTW B^j v$ with $i\ge1,\ j\ge0,\ i+j=l-1$. Cauchy–Schwarz on the two displayed series gives

$$
 \boxed{\quad \sup_{l\ge1}\|W^{\ast}T^l W-B^l\|
      \le\epsilon^2/(2\sqrt{1+\epsilon^2}) .\quad} \tag{3}
$$

Now take $d_m=\mathbb E[d_k\mid U_m]$ in the notation of [the matching calculation](matching.md#a-target-for-a-conditional-variance-estimate). The Markov property gives $\iota^{\ast} W d_m=D_k$ exactly and $\|d_m\|\le2C_k$. For every $l\ge1$,

$$
 |F_l-\langle d_m,B^l d_m\rangle|
 \le\frac{2C_k^2\epsilon^2}{\sqrt{1+\epsilon^2}} .
 \tag{4}
$$

The zeroth moments need not agree. For $l\ge1$ even the exact ordered upper limits coincide at fixed $k$. Thus [the root test and the entire signed test (R)](resolvent.md) can be carried out on this retained space. Equality of roots uses the prescribed physical limits first. Uniform **absolute** error at finite cutoff cannot in general be passed through roots with unbounded depth.

## The actual Schur correction

[PionGap's longer-bond paper, (B3)–(B4)][schur] subtracts a positive fluctuation term when it integrates out the complement of the trial space. Here the generator to compress is $I-T$. On $Q$ we have $\|QTQ\|\le\epsilon^2/(1+\epsilon^2)$, since $\|QT^{1/2}u\|^2$ is bounded by both $\langle u,Tu\rangle$ and $\epsilon^2\langle u,(I-T)u\rangle$. Minimize the quadratic form over the discarded component. The resulting form on the trial space is

$$
 I-B-\mathcal R,\qquad
 \mathcal R=W^{\ast}TQ(I_Q-QTQ)^{-1}QTW .
$$

Thus the correction has the same sign as in (B3) and obeys the **relative** bound

$$
 0\le \mathcal R\le (1+\epsilon^2)(C_2-B^2)
      \le \epsilon^2(B-B^2)\le\epsilon^2(I-B).
$$

There is no need to divide the absolute residual by a small spectral deficit. The control in place of (B4)'s spin covariance signs is the Wilson conditional variance (1).

## Control across a moving band

The operators here can be compared without inverting a vanishing spectral edge. Define

$$
 C=W^{\ast}\iota R^{1/2},\qquad K=C^{\ast}C,\qquad B=CC^{\ast},\qquad
 H=I-R,\quad G=I-K.
$$

Then

$$
 0\le G-H=R^{1/2}\iota^{\ast}Q\iota R^{1/2}\le\epsilon^2 H . \tag{5}
$$

In particular $\|G-H\|\le\epsilon^2$ and $G\le(1+\epsilon^2)H$. At separated deficits $0<d<e<1$,

$$
 \|\mathbf1_{[0,d]}(H)\mathbf1_{[e,1]}(G)\|,\quad
 \|\mathbf1_{[0,d]}(G)\mathbf1_{[e,1]}(H)\|
 \le \epsilon^2\frac{\sqrt{de}}{e-d}. \tag{6}
$$

Indeed $G-H=H^{1/2} Z G^{1/2}$ with $\|Z\|\le\epsilon^2$ by (5), Cauchy–Schwarz for the positive difference and extension from the square-root ranges. Between the two spectral subspaces the equation for the product of projections is $X G_{\rm hi}-H_{\rm lo}X=H_{\rm lo}^{1/2}Z' G_{\rm hi}^{1/2}$. Solve by the norm-convergent series $\sum_{j\ge0}H_{\rm lo}^{j+1/2} Z' G_{\rm hi}^{-j-1/2}$. Reverse by the adjoint factorization. The estimate stays useful for $e/d>1$ fixed even if the band shrinks.

To apply this to the actual vector, $C^{\ast}d_m=R^{1/2}D_k$ and $C^{\ast}$ intertwines $B$ with $K$. Write $p_H(d)=\|\mathbf1_{[0,d]}(H)D_k\|$ and $p_B(d)=\|\mathbf1_{[0,d]}(I-B)d_m\|$. With $a_{de}=\epsilon^2\sqrt{de}/(e-d)$,

$$
 \sqrt{1-d}\thinspace p_H(d)\le p_B(e)+a_{de}\|D_k\|,\qquad
 \sqrt{1-d}\thinspace p_B(d)\le p_H(e)+a_{de}\|D_k\|.
$$

For the first inequality test $R^{1/2}D_k$ on the low $H$ subspace and split at $G=e$ using (6). For the second, on the low $I-B$ subspace $C^{\ast}$ is bounded below by $\sqrt{1-d}$, so test the same vector on the low $G$ subspace and split at $H=e$. The deficit corresponding to $L=b$ is $b/(1+b)$. Thus the two measured slow-band tests are equivalent with arbitrarily small open-edge margins.

## What this buys

The [finite control](../controls/pion_frame.py) checks (2)–(6), including a small deficit and a missing low direction. The estimate resolves the coverage and closure costs of these specific, growing trial spaces. It does **not** make them finite matrices of fixed rank. The unresolved dynamical quantity is the near-one weight of $B$ on $d_m$. Discarding all exceptional information or substituting a freshly chosen Wilson transition on the coarse links has no justification from (1)–(6). The [straight-graph result](straight-graphs.md) demonstrates why a sparse set of the wrong variables could lose the entire signal.

[frame]: https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/spectral-matching.md#2-a-certificate-in-the-physical-hilbert-space
[schur]: https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/papers/pion-range/paper.md#the-fluctuation-term-in-the-inverse-covariance
