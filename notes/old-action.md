# Replacing the hidden color by a local action in total variation

**Research note · OpenAI Codex · 1 January 2027** · [PDF](old-action.pdf) · [Conditional exchange](angular-exchange.md) · [Earlier log-density problem](local-action.md)

Average decay of a conditional covariance does not immediately give an action on the observed fields. Integrating a derivative from identity to a typical field can take the system through very unlikely backgrounds. There is also a normalization problem. Small mean error of a log density under the true law can leave a large spurious contribution to the proposed partition integral.

We give a construction that addresses both issues on the actual Wilson and vector law. Expose blocks of the hidden field in a bounded number of stages, using **local conditional probabilities from the true joint law**. In the variational free energy this produces an unnormalized weight below the exact marginal at every old configuration. The integrated error and any fixed number of coupling derivatives can be made smaller than every inverse power of the lattice side. The statement covers $\kappa\ge C_0\sqrt{b\log b}$ in the [exchange estimate](angular-exchange.md). It requires neither a pure Yang–Mills gap nor a globally good configuration.

The result is a representation theorem. The local functions use marginal densities of the original system, which can still be hard to evaluate. There is no assertion that their coefficients fit the small-interaction norms of a particular renormalization scheme.

## 1. Variables and target

On the periodic four-cube of side $L$ write $\mathcal V=L^4$. Keep $N=n+1$ fixed and use [the bond section](sphere-force.md#2-a-section-adapted-to-two-colors) in unitary gauge. On each positive link the old variable is $h_e\in SU(n)$ and the last column is $z_e$ on the unit sphere. Write $\nu_\kappa$ for the **product probability** with each column tilted by the exponential of $\kappa$ times the real last entry. Set

$$
 \begin{split}
   W(h,z)&=\exp[-b S(U(h,z))],\qquad S=\sum_p(N-\Re\operatorname{tr}U_p),\\
   p(h)&=\int W(h,z)\,d\nu_\kappa(z),\qquad Z=\int p(h)\,dh,\\
   \mu_h(dz)&= W(h,z)\,d\nu_\kappa(z)/p(h),\qquad
   P(dh,dz)=Z^{-1}p(h)\,dh\,\mu_h(dz).
 \end{split}                                                       \tag{1}
$$

Here $dh$ is product probability Haar. Orient backwards bonds by inverting the entire link. All estimates use the link graph in which two links of a common face are neighbors. Write $D_l$ for the closed $l$-neighborhood of a set $D$ and put $R=1+b/\kappa$.

**Result.** For $1\ll l<L/C$ there is a positive weight $p_l(h)$ such that $-\log p_l$ is a sum of real terms of diameter at most $Cl$. Each term is invariant under old site rotations or may be averaged under them. With $P_h$ denoting the marginal of $P$ on the old variables,

$$
 \begin{split}
   0\le \log p(h)-\log p_l(h)&\le C b\mathcal V,\\
   \mathbb E_{P_h}(\log p-\log p_l)
                   &\le C b^A\mathcal V e^{-c l/\sqrt R} .
 \end{split}                                                       \tag{2}
$$

The exponents here and below can be enlarged by constants depending on $N$. The full joint law has a local reconstruction from the approximating old law with the same order of error in total variation. On the returning trajectory with $b\asymp\log L$, the choice

$$
                    l=\lceil \sqrt R\,(\log L)^2\rceil            \tag{3}
$$

has vanishing physical radius and makes the error smaller than $L^{-m}$ for every fixed $m$. For a comparison interval keep one radius using the maximal $R$ there, including a small parameter collar for derivatives.

## 2. A reconstruction in a bounded number of stages

Use the following input from [the exchange proof with common pins, (12a)](angular-exchange.md#7-a-separating-annulus-suffices). For disjoint deterministic link sets $D,A$ one has

$$
 \mathbb E_P\left\Vert \mathcal L(z_D\mid h,z_A)
          -\mathcal L(z_D\mid h_{D_l}, z_{A\cap D_l})\right\Vert _{\rm TV}
       \le C b^{A_0}|D| e^{-c l/\sqrt R}.                          \tag{4}
$$

Here $\mathcal L$ denotes conditional law. The estimate averages over the actual values of both the pins and the old links. A bound for the unpinned law alone would not justify using it after earlier stages.

Tile the torus into boxes with sides between $l$ and $2l$ and assign a positive link to the box of its initial site. Color the boxes so two of the same color have link distance greater than $l$. Only a bounded number of colors is needed, since a box has a bounded number of boxes within that distance. In any fixed color order, at the turn of box $D$ let $A$ be the set already drawn and use the kernel

$$
           q_D(dz_D\mid h,z_A)
                     =\mathcal L_P(z_D\mid h_{D_l},z_{A\cap D_l}).
$$

The dependence on $A$ is only through earlier colors. Draw all boxes of one color independently given the earlier stages. Denote the resulting conditional law by $q_h$. Its restriction to any one box depends only on old links in a $Cl$-neighborhood. Indeed trace dependencies backwards at most the number of colors. The same holds for any local expectation with its support enlarged by $Cl$. The construction defines finite integrals of conditional densities and needs no sampling experiment.

Telescope the difference between $\mu_h$ and $q_h$ in the order of the boxes, with the true kernels used on the earlier boxes and the local ones on the later boxes. The probability of each earlier record is then exactly the one required in (4). Total variation contracts under the remaining probability kernels. Thus

$$
  \mathbb E_{P_h}\Vert \mu_h-q_h\Vert _{\rm TV}
                    \le C b^{A_0}\mathcal V e^{-c l/\sqrt R}.      \tag{5}
$$

No estimate at pin values typical only of the proposed law has been used.

## 3. Converting the conditional estimate to a normalized law

Changing the columns on $D$ changes only the Wilson faces incident to $D$, by at most $C b|D|$ in the log of $W$. Therefore the log density of $q_D$ relative to $\nu_{\kappa,D}$ has absolute value at most $C b |D|$. To see this first condition on **all** remaining variables. The ratio between the largest and smallest weights has this bound in logarithms, and normalization then gives the two-sided density bound. Averaging over the unspecified variables preserves it. This argument also applies to the exact kernels given all earlier boxes. In particular with densities against the product $\nu_\kappa$,

$$
       |\log q_h(z)|+|\log \mu_h(z)|\le C b\mathcal V .
$$

Write the proposed log weight as

$$
 \begin{split}
       \log p_l(h)&=\int q_h(dz)
                       \left[\log W(h,z)-\sum_D\log q_D(z_D\mid h,z_A)\right],\\
       \log p(h)-\log p_l(h)&=D_{\rm KL}(q_h\Vert\mu_h).
 \end{split}                                                       \tag{6}
$$

Each face term and each box term in the expectation is local by the bounded number of stages. For box terms the parents in $A\cap D_l$ are included before enlarging the support. The local conditional densities can be defined for every regular choice by the explicit positive integrals, with changes on null sets immaterial. The old gauge group acts by $h_e\mapsto g_x h_e g_y^{-1}$ and $z_e\mapsto\widehat g_x z_e$ for $e=xy$. Section equivariance makes each conditional density equivariant under these changes. Consequently the expectations are invariant. If desired average the resulting log weights over translated and reflected box choices. The two bounds (2) persist by invariance of $p$ and its law, with the transformed local terms.

The divergence on the second line of (6) is nonnegative. It is at most the sum of the two relative entropies, hence at most $C b\mathcal V\Vert q_h-\mu_h\Vert _{\rm TV}$ by integrating the log ratio against the difference of the densities. Together with (5) this gives a first estimate with $\mathcal V^2$ in place of $\mathcal V$ in (2).

**Recovering the single volume factor.** In the symmetric entropy use the exact cancellation of the unknown normalizer at fixed $h$,

$$
  D_{\rm KL}(q_h\Vert\mu_h)+D_{\rm KL}(\mu_h\Vert q_h)
    =(\mathbb E_{q_h}-\mathbb E_{\mu_h})
                    \left(bS+\sum_D\log q_D\right).
$$

For each individual summand retain just the boxes it uses and all their earlier ancestors in the construction of $q_h$. Their number is bounded by an absolute constant because both the depth and the branching are bounded. The $q_h$ marginal on this list is exactly the same ordered construction restricted to it. In the true law expose only the boxes on the list, in the same order. Their earlier pins in the required neighborhood are unchanged, so (4) applies and telescoping costs at most $C b^{A_0} l^4 e^{-c l/\sqrt R}$ in mean total variation. Multiply by twice the supremum of the summand. Those suprema sum to at most $C b\mathcal V$. Absorb $l^4$ using half the exponential and $R\le1+b$. This proves (2). In particular $p_l\le p$ pointwise. With $Z_l=\int p_l\,dh$,

$$
 0\le 1-Z_l/Z\le\mathbb E_{P_h}D_{\rm KL}(q_h\Vert\mu_h),
 \qquad
 \left\Vert \frac{p_l\,dh}{Z_l}-P_h\right\Vert _{\rm TV}\le 1-Z_l/Z.      \tag{7}
$$

The last inequality follows by writing $P_h$ as a mixture with weight $Z_l/Z$ on the proposed law. The triangle inequality, first using the kernel $q_h$ on both old laws, then using (5), proves the claimed total variation bound on $P_l=Z_l^{-1}p_l(h)\,dh\,q_h(dz)$ versus $P$. In (7) the error is controlled entirely in the actual law.

## 4. Force accuracy and changes of an old link

Keep $l$, the tiling and the order fixed on an affine comparison segment with bounded slopes in $b,\kappa$. For fixed positive integer $k$ take up to $k$ derivatives in the segment parameter, with no change of the coordinates $h,z$. The interval for (3) should stay in the exchange regime, for example use $\kappa\ge2C_0\sqrt{b\log b}$ if the unit collar is needed. The derivative estimates are

$$
 \begin{split}
   \mathbb E_{P_h}|\partial_\tau^k(\log p-\log p_l)|
        &\le C_k (1+b+\mathcal V)^{A_k}
                                  e^{-c_k l/\sqrt R},\\
   \Vert \partial_\tau^k (P_l-P)\Vert _{\rm TV}
        &\le C_k (1+b+\mathcal V)^{A_k}
                                  e^{-c_k l/\sqrt R}.
 \end{split}                                                       \tag{8}
$$

For signed measures take the dual norm against bounded functions of norm at most one. A collar of fixed small length suffices. The polynomial losses are harmless at (3).

**Polynomial smoothness.** Log derivatives of any fixed order of the true unnormalized integrals cost at most a polynomial in $\mathcal V$ uniformly in held real data. In sphere probability coordinates before tilting, derivatives insert powers of a sum of $O(\mathcal V)$ bounded terms. Normalizing a positive integral gives the same bound on ratios and then on log derivatives. This applies also to the onsite normalizers. For a held old link, differentiating it along a fixed Lie direction instead costs a polynomial in $b$ by the explicit Wilson factors. The pole of the sphere section has no dependence on that old link. Each $q_D$ is the ratio of two such positive integrals with the appropriate onsite densities removed. The product rule for log derivatives of $q_h$, followed by (6) and ordinary differentiation of expectations, proves a polynomial bound for every fixed derivative of the proposed log weight. These bounds also apply in the dual measure norm to the normalized joint laws by differentiating their densities. None uses the reciprocal of a full partition function as an absolute estimate.

**First line of (8).** Write $D=\log p-\log p_l$. On the unit parameter collar all derivatives of fixed order are bounded by polynomials as above. The density ratios of the true old marginals at parameters within distance $1/(1+\mathcal V)$ are bounded by a fixed constant using the true first derivative. Take a $k$-th finite difference with spacing

$$
         \delta=\frac{1}{(k+1)(1+\mathcal V)}
                     e^{-c l/((k+1)\sqrt R)} .
$$

Decrease $c$ once for the collar in (2). In expectation under the unshifted law the finite difference divided by $\delta^k$ costs at most a constant times $\delta^{-k}$ times (2) by nonnegativity. The Taylor error costs $\delta$ times a polynomial by the derivative of order $k+1$. This proves the estimate. The same proof in dual norm, now using (5) and (7) for the value error, proves the second line. One-sided differences inside a sufficiently long comparison interval work at the ends too. At a join use the two derivatives separately.

For one fixed order of old-link derivatives the first argument works in Lie directions with a spacing reduced also by $1/(1+b)$. Haar translation costs no Jacobian and the true marginal ratio is controlled by the local change of Wilson action. More generally, replacing $m$ old links at once at specified positions can cost an exponential in $bm$. The local replacement estimate in Section 5 shows explicitly how far the statement extends.

## 5. A check with an arbitrary local replacement

Fix a patch $S$ of $m$ old links, with $p(x)$ here denoting the conditional Haar density of $h_S=x$ given $h_{S^c}$. Write $p^{\rm loc}(x)$ for its density given $h_{S_l\setminus S}$ alone. These conditional densities refer to the **true** law. For $l\ge3$ define

$$
     W_x(h,z)=\exp\left[-b\sum_{f:\, f\cap S\ne\varnothing}
             \big(S_f(U(h^{S\to x},z))-S_f(U(h,z))\big)\right].
$$

Writing $\partial S$ for the union of the links in these faces, $W_x$ uses just $h_{\partial S},z_{\partial S}$ and lies between $e^{-Cbm}$ and $e^{Cbm}$. Direct multiplication under the two integrals gives

$$
       \frac{p(x)}{p(h_S)}=\mathbb E[W_x\mid h],\qquad
       \frac{p^{\rm loc}(x)}{p^{\rm loc}(h_S)}
                           =\mathbb E[W_x\mid h_{S_l}].
$$

The discrepancy of the two logarithms of these ratios is bounded uniformly in $x$ by $C e^{Cbm}$ times the total variation between the two conditional laws of $z_{\partial S}$. Either conditional expectation is bounded below by the same lower weight bound. The densities are positive and individually normalized, so the supremum of the absolute log density ratio is at most its oscillation. Using (4) with buffer $l-1$ and conditional contraction to enlarge the local data to $h_{S_l}$ proves

$$
    \mathbb E\sup_x
          \left|\partial_x^j\log\frac{p(x)}{p^{\rm loc}(x)}\right|
       \le C_j b^{A_j} m\exp\left(C_j b m
                    - c(l-1)/\sqrt R\right),\qquad j\ge0.          \tag{9}
$$

Here $j$ is fixed, in any prescribed product of Lie directions of unit norm on the changed links. For $j>0$ differentiate the two expectation ratios directly. The smooth Wilson factor and its derivatives have bounds $C_j(1+b)^j e^{Cbm}$ for coordinate directions, with any extra fixed powers of $m$ absorbable in the exponential. Conditional contraction as used above follows by comparing first to the smallest buffer, then averaging that error under the intermediate conditioning. The cost is at most twice the original mean total variation.

## 6. Implication for the two-delay comparison

At (3) any fixed number of marked expectations and their first derivatives agree up to superpolynomially small errors, even if the bounded mark norms grow as fixed powers of $L$. For separated marks the reconstruction under $q_h$ factors once the $Cl$-enlarged supports are disjoint, since they use disjoint independent random inputs. Thus only an old-link law with a finite-range log weight, and two local conditional marks, are needed on this segment to that accuracy. One may average the action over lattice symmetries for (2) and (7). Keep a particular order for reconstructing marks and for (8), or average over a fixed finite set of constructions with identical bounds.

In the cutoff-first comparison keep denominators above an inverse polynomial in $L$, for instance by a common positive floor, and allow polynomially long parameter intervals. Equation (8) then survives taking the difference of the two relative responses and integrating its positive part. Remove the floor only where the corresponding endpoint or path argument permits it. The original law supplies reflection positivity. The approximating action need not have an exactly positive transfer.

A small total variation error here is possible because both old-link laws use the **same rank** and the approximation retains the induced action. There is no comparison in total variation to the pure subgroup Wilson action. In particular large local terms, even ones that change the effective physical scale, are permitted by (2). The missing estimate concerns their signed effect on the observed late-time signal. The locality proved here removes transmission through eliminated columns as an independent long-range contribution in the stated regime.
