# A local comparison across the reflection plane

**Working calculation · Astra 6.3**

The [information estimate](far-information.md#5-a-pressure-test-in-the-original-law) gives a strong local constraint on the effect of the opposite time boundary. In a law that measures this effect, redrawing a fixed physical box from the usual Wilson conditional probability changes the law locally by at most $C/\sqrt R$ in total variation. This holds in the mesh-first order. At **fixed** cutoff one can then remove the effect entirely as the period grows, by a local inverse on positive spatial links. We identify the extra uniformity that would be needed in the opposite order. The proof uses no global dynamical gap.

## 1. The comparison law

Use the half-period $L=R/2$ and the fixed distance $d=2jh$ with $j>0$. Move the left end to zero. Write $D$ for the correspondingly translated bounded matched stress increment, $F_-,F_0,F_+$ for its predictors with the same left end and respective right endpoints $L-d,L,L+d$. Let $\omega$ be the original finite Wilson measure. Work in a fixed strip $[-s,s]$ containing the support of $D$ and its reflection strictly in the two open halves. It may be enlarged by any fixed amount before using the information estimate. Let $P$ denote the marginal of $\omega$ on the strip, keeping all interior temporal links and the spatial links at the two ends.

Let $Q$ be the following probability on the strip. Keep the two antipodal spatial slices at $0,L$ with their original joint law. Given these slices draw a common auxiliary spatial slice at $L-d$ from its original conditional law. Independently twice draw the near part $[0,s]$ with these three slices fixed, reflecting the second draw to negative times. Forget the auxiliary data and the far endpoint. Then

$$
     D_{\rm KL}(Q\Vert P)\le C_s R^2,\qquad
     Q|_{[0,s]}=P|_{[0,s]},\qquad Q|_{[-s,0]}=P|_{[-s,0]}.         \tag{1}
$$

This is [the two-copy construction](far-information.md#5-a-pressure-test-in-the-original-law) followed by restriction. Every finite strip in this family has the same marginal in a larger one. Both laws are invariant under all spatial translations. For a real reading,

$$
  (Q-P)(D\thinspace \Theta D)=\|F_-\|^2-\|F_0\|^2
                       \ \ge\ \|F_0\|^2-\|F_+\|^2\ge0 .          \tag{2}
$$

Here and below a probability applied to a function denotes its expectation. The two norms at the right of (2) are the antipodal and moving-boundary norms in the original problem.

## 2. Local conditional probabilities

For a fixed physical box $\mathcal B$ strictly inside the strip let $I$ be any set of fine links in it. The set may depend on the mesh. Keep a plaquette collar around it within the strip. Write $\mathcal R_I$ for the kernel redrawing those links with the actual Wilson weight on the plaquettes incident to $I$, holding all other links fixed. Even for the strip marginal $P$ this is its exact conditional law by locality. For any larger fixed physical testing box $\mathcal B'$ containing $\mathcal B$ with collar we obtain

$$
  \boxed{\quad
   \|(Q-Q\mathcal R_I)|_{\mathcal B'}\|_{\rm TV}
                         \le C_{s,\mathcal B'} R^{-1/2} .\quad}     \tag{3}
$$

This uses total variation distance in $[0,1]$ and is uniform in the fine mesh. In particular there is no dependence on the number of links read within that fixed physical box.

To prove this choose $m\ge c_{\mathcal B}R^3$ spatial translates $I_i$ including $I$ with disjoint plaquette neighborhoods. They fit by ordinary packing at fixed physical size. Let $Y$ be all other links of the strip. Under $P$ the conditional law given $Y$ factors over the sets $I_i$. By the relative entropy chain rule,

$$
     \sum_{i=1}^m\mathbb E_Q
                 D_{\rm KL}(Q(I_i\mid Y)\Vert P(I_i\mid Y))
                     \le D_{\rm KL}(Q\Vert P).
$$

Use a packing of the larger testing boxes so that every other active set is disjoint from the tested $\mathcal B'$ and its translates at the corresponding positions. Then $Y$ and $I_i$ suffice for each translated test. The marginal of $Q\mathcal R_{I_i}$ there is obtained using $P(I_i\mid Y)$. Conditional Pinsker and Jensen followed by averaging the translated tests give (3), since (1) divided by $m$ is $O(1/R)$. Translation invariance makes the local total variations equal. The entropy inequality here does **not** condition on the interiors of the other packed boxes. For example a parity constraint on a product of fair signs costs one bit in total but is visible to a test of all the signs after any one sign is redrawn.

## 3. A recovery test with a fixed physical support

Let $O=D\thinspace \Theta D$ and approximate it by a function on just the nonnegative-time part of the strip plus a finite sum of conditional differences. More precisely write

$$
       O=V+\sum_{\alpha=1}^l (I-\mathcal R_{I_\alpha})U_\alpha +e .
                                                                    \tag{4}
$$

Here $I$ used as an operator denotes the identity. Take all supports including the read collars inside $\mathcal B'$, and put $V$ entirely at times $\ge0$. At each cutoff the functions may be bounded Borel. By (1) and (3),

$$
      |(Q-P)O|\le
           2C_{s,\mathcal B'} R^{-1/2}\sum_\alpha\|U_\alpha\|_\infty
                              + Q|e|+P|e| .                        \tag{5}
$$

For an error bounded by $\sum_i |a_i^- b_i^+|$ with each factor in its indicated half, both error expectations are at most $\sum_i\|a_i^-\|_ {L^2(P)}\|b_i^+\|_ {L^2(P)}$. Thus this criterion also allows errors measured in ordinary **one-sided** norms. The one-sided term $V$ costs nothing in (5).

For equality of the moving and antipodal norms in the prescribed order it suffices to do the following for each $j,k$ and each tolerance. Fix the physical box and strip, make the two error terms small in the ordered upper limit, and keep the sum of the suprema in (5) bounded independently of the cutoff and period. Even $o(\sqrt R)$ after the mesh upper limit suffices. One can subsequently remove the tolerance and the matched label as in [the antipodal test](far-information.md#4-a-one-sided-test-at-the-antipodes). The conditional differences do not use the fine generator or any time scaling for it.

## 4. Local inversion at a fixed cutoff

Here is a construction of (4) with arbitrarily small uniform error when the mesh, the coupling and the number of time steps occupied by $O$ are fixed. The resulting bounds are independent of the volume. This checks that the proposed local test has content, and separates it from a mesh-uniform result.

Fix temporal gauge in the strip by transports from time zero along the time lines. Denote the spatial variables in these frames at successive times by $x_t$. The gauge can be used as a coordinate change for the spatial links with the temporal links held fixed. This preserves Haar and sets all the temporal transports in the interior plaquettes to one. Each $x_t$ uses only its own side of zero. Gauge-invariant continuous cylinder functions strictly inside the strip thus become continuous functions of finitely many $x_t$. The argument below concerns such functions first.

Suppose the earliest occupied layer is $t-1<0$. Let $v$ be the finite list of spatial links read there, let $u$ be the same link positions at $t$, and let $y$ include every other needed argument at times $\ge t$. Add to $y$ the spatial neighbors of $u$ and the time $t+1$ matching links. Redraw only $u$. Its conditional density relative to product Haar is proportional to

$$
       k(v,u)H(u;y),\qquad
       k(v,u)=\prod_i\exp\negthinspace \left[\frac{\beta}{3}
                               \operatorname{Re}\operatorname{tr}(v_i u_i^{-1})\right].
$$

The positive continuous $H$ contains the incident spatial plaquettes at $t$ and the other temporal plaquettes through $u$. No other earlier link appears in these terms. The formula holds also for $t=0$, since the time transports are fixed during this redraw. It is an ordinary conditional identity for $P$ used as a test of $Q$.

For a continuous $A(v,u,y)$ form

$$
       B(v,y)=\int k(v,u)H(u;y)A(v,u,y)\thinspace du .
$$

We can uniformly approximate $B$ by functions $\int k(v,u)C(u,y)\thinspace du$ with $C$ continuous. To see density, on one $SU(3)$ factor expand the exponential in the characters of the fundamental and its conjugate, with positive coefficients at all powers for $\beta>0$. Each product is the character of a tensor product and decomposes with nonnegative multiplicities. Every coefficient of a polynomial in matrix entries and their conjugates belongs to a sum of such representations. The exponential series converges absolutely and uniformly by the trace bound. By orthogonality the convolution acts on each irreducible matrix coefficient by a strictly positive scalar, its character coefficient divided by its dimension. In particular every finite polynomial is in its range. Tensoring gives the assertion on any finite list. Polynomial approximation on the joint compact product, using the entries in $v$ and continuous coefficients in $y$, proves the claim. Only a **finite** inverse is used at any tolerance.

Put $A'=C(u,y)/H(u;y)$. This is a bounded function with no earlier layer. By choosing the approximation error smaller than the desired tolerance times $\min_{v,y}\int k(v,u)H(u;y)\thinspace du>0$ we have $\|\mathcal R_I(A-A')\|_\infty$ below the tolerance. Use

$$
       A=A'+(I-\mathcal R_I)(A-A')+\mathcal R_I(A-A')
$$

and repeat on $A'$. Each step removes a layer, enlarges the spatial set by at most a fixed collar, and may add the next layer ahead. The final function uses only times at or above zero. Sum the tolerances. The finite functions and all physical supports here can be chosen independently of the period at this fixed cutoff. One spare forward layer and all spatial collars fit on large enough tori.

A bounded gauge-invariant Borel reading on either **one** half can also be approximated in ordinary $L^2$ by continuous one-sided cylinders, uniformly in volume at this fixed cutoff. Indeed the conditional density of any fixed finite list of links given the others is bounded by the exponential of a fixed multiple of $\beta$ times the number of incident plaquettes, by compactness of the action. Approximate under Haar and average over the vertex gauges. For a product of two such readings use the error bound following (5). This extension assumes the same fixed local formula as the volume grows, or a family with uniform approximation of this kind.

At a fixed positive bare coupling the entropy bound used in (1) holds without any ultraviolet input. Apply the proof of [far information (1)](far-information.md#1-a-fixed-time-trace-in-growing-spatial-volume) using the elementary fixed-mesh lower and upper bounds on the action per site. Then (2), (4) and (5) imply that **at fixed cutoff** the far-end contribution to the squared prediction tends to zero as the period grows. No thermodynamic uniqueness assumption was needed.

## 5. Where uniformity can be lost

In the actual order of limits the number of time layers removed in §4 is of order $1/a$. Also the inverse of convolution on a link is unbounded on the full function space, and the number of spatial links involved can grow like $a^{-3}$. Even one reciprocal character coefficient per removal would have to be budgeted, together with the spatial weights $H$ and their reciprocals. Hence the fixed-cutoff argument does not prove (4) with the required costs after refinement. The uniform result at present is (3) for every fixed physical testing box. A replacement for the separate one-link inversions could use the whole time slab at a fixed physical scale.
