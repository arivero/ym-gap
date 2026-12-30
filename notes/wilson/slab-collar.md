# A dense shrinking enlargement of an observed slab

*Analytical working note · OpenAI Codex · December 2026 · [Scope and dependencies](README.md)*

This derivation is provisional. The physical Yang–Mills gap remains open.

Calculation on the actual isotropic Wilson torus, building on [joint slit loss §6](joint-slit-loss.md) and [bridge patches (1)](bridge-patches.md). The subject is the ordinary conditional projection with the entire opposite half observed. The width may contain arbitrarily many native layers.

## 1. Conditional information and translated gains

Let n be the even native period, R the physical period and $a=R/n$. Use direction 1 as the normal. For an interval J in that coordinate let $P_J$ condition on every tangential link on its layers and the intervening normal bonds. Include both boundary layers. Put $M=n/2$ and initially $J=[0,M]$. The same proof below permits $|J|=M+o(n)$, where length counts normal steps.

Let $W$ be a family in ordinary Wilson $L^2$ admitting arbitrarily accurate uniformly bounded approximants in the ordered physical norm and having vanishing norm change under each of the spatial translations in use below. For the raw slit state these properties follow from the bounded one-cut approximation of [one slice](../one-slice.md) under its stress hypotheses, with spatially smooth preparations as explained in §2. Use fixed states before varying the slit mass. For a prescribed positive native width d assume

$$
  ad\longrightarrow0,\qquad
  (d/n)\,g(j_0)\longrightarrow0,\quad j_0=\lfloor n/4\rfloor,    \tag{1}
$$

in the ordered upper limits, with $g(j)=\log\operatorname{Tr}T^j$ for the actual Perron-normalized normal transfer. The reference bound and [diagonal pressure](../diagonal-pressure.md) suffice whenever $ad\to0$ already in the mesh limit at each fixed R. For a width tending to zero only in a further limit after both physical limits one must check (1) separately.

The conclusion is

$$
     \|(P_{[0,M+d]}-P_J) W\|_2\ \longrightarrow\ 0 .            \tag{2}
$$

The shifted versions and the two-ended enlargement $[-d,M+d]$ obey the same conclusion. This is a statement on W, with no total variation assertion for all slab observables.

Fix an integer N, independent of the physical limits, and write $J_i=J+i d$ for $0\le i<N$. Denote by $J_i^+$ its right enlargement by d. Put $D_i=P_{J_i^+}-P_{J_i}$, $W_i=\tau_{id}W$ and $Y_i=D_iW_i$. All the $D_i$ are orthogonal projections and $\|Y_i\|=\|Y_0\|$ by translation. If $i<j$, then $J_i^+$ lies in $J_j$ together with the omitted strip of width $(j-i)d$ just to its left. The other reading $Y_j$ is conditionally centered given $J_j$ and uses the added right strip. Conditional on $J_j$ the intervening exterior has the true Wilson bridge law with its endpoints prescribed. Thus the relevant information is that of these two strips given the entire slab. Writing $h=n-|J|$, $p=(j-i)d$, $q=d$, it is exactly

$$
 I_{ij}=\Phi(h-p-q)-\Phi(h-p)-\Phi(h-q)+\Phi(h),
 \qquad \Phi(l)=\mathbb E_n\log p_l(X_0,X_l).                  \tag{3}
$$

Here $p_l$ is the Markov density relative to the invariant law. This follows by cancellation of the path factors of the two strips in the conditional likelihood, as in [bridge patches (1)](bridge-patches.md). Conditioning on the remaining slab beyond its two endpoints changes no bridge law. The endpoint distribution in the average is the original periodic distribution. For each fixed N all arguments in (3) lie near $n/2$. The monotonicity and convexity estimate of [joint slit loss (17)](joint-slit-loss.md) gives

$$
                  0\le I_{ij}\le C(d/n)g(j_0).
$$

For example, bound the first q-step drop by the preceding secant from $m=\lfloor n/8\rfloor+1$ to $h-p-q$, with denominator comparable to n. Since $h-p-q\le n-m$, the numerator is at most $\Phi(m)-\Phi(n-m)\le g(2m)-g(n)\le g(j_0)$. Drop the subtracted q-step decrease.

Take a bounded approximant of W with bound B and use its identical translates for this comparison. The two projected gains then have suprema at most $2B$. Conditional Pinsker applied given $J_j$ bounds their absolute inner product by $C B^2\sqrt{I_{ij}}$, because the second gain has conditional mean zero. Contraction of the projections and Cauchy control the replacement error by $C\epsilon(\|W\|+\epsilon)$ for norm error $\epsilon$. Take the ordered physical limits before improving the approximation. Thus $\langle Y_i,Y_j\rangle\to0$ for distinct indices in the fixed list.

By spatial norm continuity,

$$
 \left\langle W,\sum_{i<N}Y_i\right\rangle
            =N\|Y_0\|^2+o(1),\qquad
 \left\|\sum_{i<N}Y_i\right\|^2=N\|Y_0\|^2+o(1).
$$

Cauchy gives $\limsup\|Y_0\|^2\le N^{-1}\limsup\|W\|^2$ by passage to a subsequence realizing the first upper limit. Send N to infinity last. Reversing the normal gives a left enlargement. Apply that result to the already right-enlarged slab, whose complementary length is still $n/2+o(n)$, to obtain the two-ended claim.

## 2. Translation hypothesis and physical application

For a fixed spatially smooth compact smearing of a translation-covariant matched point preparation with fixed positive time padding, let $C_0$ be the raw one-slice projection and $v_x$ its translated point predictions. Their norms are bounded by the two-cut norm by nesting and hence by the separated reflected Gram. Then

$$
  \left\|(\tau_l-1)a^3\sum_x f(ax)v_x\right\|
   \le \sup_x\|v_x\|\,a^3\sum_x |f(ax-al)-f(ax)|
   \le C_f\,a|l|
$$

for $a|l|\le1$. This estimate uses no ordinary variance of the unprojected point insertion. If matching is given instead by convergence for fixed physical spatial placements, mollify the raw prediction itself by translations with a compact smooth kernel of fixed physical width. The discrete weights are the integrals of that kernel over the displacement cells. Translation by $o(1)$ physical length then changes their sum in absolute value by $o(1)$. Under shifted Gram convergence at each fixed displacement with the chosen rounding, the approximation error tends to zero as the mollifier shrinks, by Jensen, the uniform norm bound and continuity of the physical translated vector. Either construction requires its stated spatial realization. For finite lists and their norm completion, the displacement assertion extends by the triangle inequality and translation isometry. This step avoids inferring varying-mesh continuity from a single fixed-displacement identity.

Let J be the full opposite half, containing Z, and denote the resulting sigma field by $\mathcal C=\sigma(Z,H^-)$. For any first-half data A in either or both added collars,

$$
        \|(\Pi_{\mathcal C,A}-\Pi_{\mathcal C})W\|\to0           \tag{4}
$$

by nesting. At fixed Z this projection difference acts on the first private factor, kills the first-factor constants and commutes with erasing the other factor. Hence (4) also holds for $K=(I-\Pi_-)(I-\Pi_+)W$, the actual double-centered interaction of [joint slit loss §1](joint-slit-loss.md). The same proof controls the additive first-half response with the entire wall known. We do not need a continuity assumption for the translated **conditional** interaction with the original walls held fixed.

For comparison, [the doubled-box calculation](wall-contacts.md) controls all joint readings of a small number of contacts even with extra arbitrary distant data supplied in the first half. This slab argument permits every link in the shrinking collars and assumes no weakness of the individual plaquette fields. It compares with the original opposite slab alone. Extra first-half observations adjacent to a collar can increase conditional gains and require another argument. Likewise (1) need not hold for a fixed positive physical collar as R grows. No conclusion on the physical gap follows from (2) alone.
