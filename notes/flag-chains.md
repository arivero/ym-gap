# How often can one disturbance meet exceptional patches at many scales?

**Working calculation · Astra 6.3**

The [one-scale probability](coarse-flags.md) alone gives no product bound when a single disturbance is followed down the actual measurement chain. Large fields at different scales could be dependent. We prove a product bound in a prescribed sequence of neighborhoods. This is the estimate needed to follow a link change all the way to a **fixed physical scale**.

Use the [actual joint law](matching.md), the [strengthened slow schedule](coarse-flags.md#which-schedule-and-density-estimates-enter) and the flag convention of [the November construction, (7.3)–(7.4)][vac]. Write $\widehat\beta_i$ for the reference inverse coupling, $r_i=\lceil(\log\widehat\beta_i)^2\rceil$ for the cover radius and

$$
 \varpi_i=\exp((\log\log\widehat\beta_i)^2),\qquad
 t_i=\varpi_i/\sqrt{\widehat\beta_i},\qquad
 w_i=\exp(-\varpi_i^{1/5}),\qquad k_i=\sqrt{w_i}.
$$

The last two quantities are the vacuum forced cap and the divisor for a forced single insertion, respectively. Neither is the fixed noise penalty $\kappa$. A flag at a site means that an incident plaquette has chord larger than $t_i$. The joint law includes all shared choices, with no change of the block action.

## Statement

Let $o_i$ be the successive nearest-block ancestors of a specified fine site. Let $\mathcal B_i$ be deterministic boxes about $o_i$ of radius at most $C_{\ast}(1+J_i)(1+L_i)$ in level $i$ units, for a fixed $C_{\ast}$. Let $B_i$ denote the presence of a flag at any site in $\mathcal B_i$. For a sufficiently high but fixed stop $m$, every cutoff $n\gt m$ and every subset $S\subset\lbrace m+1,\ldots,n\rbrace$,

$$
       \boxed{\quad
       \Pr\Big(\bigcap_{i\in S} B_i\Big)
          \le C_{R,m}\prod_{i\in S}\exp(-c\varpi_i^{1/5}).
       \quad}                                                     \tag{1}
$$

The bound is uniform over fine origins and in the choice of $S$. We allow $C_{R,m}$ to depend on the fixed physical period, as the mesh limit is taken first. The same proof allows increased fixed polynomial box sizes provided a previously chosen site projects within $O(r_i)$ of the next one at each insertion. For the stated boxes it suffices to include the fixed $L$ geometry requirement $C_{\ast}(1+J_i)(1+L_i)\ll r_i$ in the [plateau delays][schedule]. At a fixed stage $J,L$ are fixed and $r_i$ grows. Use the same choices throughout the history.

The proof uses **only one marker**, regardless of the number of scales. We multiply the incoming insertion by a new bad-site indicator before carrying it through the next kernel.

## The scalar insertion and its two bounds

Use [Theorem 21.2, (21.9)–(21.10)][one] at engineering weight zero. At level $i$ a represented insertion has a scalar $c_i$, regular remainders on good supports $X$ through the anchor, and forced alternatives on labels with nonempty flag sets. Its remainder norm is

$$
 R_i=\sum_X e^{A d_{r_i}(X)}\|F_X\|_{\rm reg}
        + k_i^{-1}\sum_\gamma e^{A d_{r_i}(X_\gamma)}\|K_\gamma^s\|_\infty ,
$$

including all occurrence indices. Here $d_r$ is the connected-cover number of [§7.4][vac]. Use a fixed sufficiently large source exponent $A$ and the same estimates with exponent $A+1$, derivative order at least six and direction order at least two. Include the transitions between these two exponents and the stronger vacuum support weights in the finite choices before $L$, as in [(21.11)][support] and [§22.1][margins]. The physical status of the label being estimated later is irrelevant to the weight-zero calculation.

The constants from these fixed norms and the finite support conversions are included in the plateau delays so their logarithms are $o(\varpi_i^{1/5})$. The vacuum forced hit bound at exponent $A$ and the singleton output at $A+1$ are used together. No level is chosen by looking at an actual sampled field.

Write $N_i=|c_i|+R_i$, using the stronger exponent on arrival at each level. Two consequences of the source estimates will be used.

* With no new flag test, $N_{i-1}\le N_i$ for all sufficiently high levels. Indeed the only coordinate at weight zero is the scalar, with exact unit transfer. Its error is at most $\epsilon_i R_i$ and the output remainder is at most $q_i R_i$. By (22.2) one has $\epsilon_i+q_i\le1$ on the tail. No engineering power is inserted.
* For input **only in forced alternatives**, write $F_i^{\rm raw}$ for their weighted sum *before* division by $k_i$ at exponent $A$. The output at the stronger exponent satisfies

$$
                    N_{i-1}\le p_i F_i^{\rm raw},                 \tag{2}
$$

where $p_i$ is at most a fixed power of $\widehat\beta_i$ on the chosen schedule. It is important to retain the incoming divisor gain when using [the proof of Lemma 21.4][count].

Here are details for (2). Take a positive marker radius $\sigma$ small enough that $\sigma F_i^{\rm raw}/k_i\le\widehat\beta_i^{-1}$ in (21.12), and consider the unscaled step. At a forced occurrence the integral weight on p. 234 is $\sigma$ times its actual supremum including all predicates. In passing to (21.18) the text allows dropping the factor $k_i$ in that weight. Keep it instead. Every term contributing to this singleton has exactly one such marked input. The first connected tree rooted there consequently costs $p_i\sigma F_i^{\rm raw}$, using (21.11) for all support and hit powers. Other vertices have the vacuum estimates. In each term of the repeated-occurrence logarithm tree there is again just one marked component. The product derivative and reanchoring estimate (21.20) uses a single total derivative order. It costs the indicated finite powers, with the reserved cover increases.

Every forced **output** has its own required seed, including after the indicator corrections in [§21.5][merge]. The reserved seed factor at (21.19) pays $k_{i-1}^{-1}$ independently of the saved input factor. The shift of scalar constants and their failed-mask attachments in (21.21) uses only bounded projection operations and the same forced merger bound. The isolated regular term (21.15) cannot arise from the forced-only input. Thus all output terms together cost at most $p_i\sigma F_i^{\rm raw}$ with their prescribed divisors. Divide by $\sigma$ using the exact linearity on the singleton. This proves (2). This argument uses the underlying absolute estimates. The final displayed bound (21.13) read without its proof would lose $k_i$.

## Inserting one more flag without adding a marker

Choose one prescribed site $z$ in the current box and require $z\in\operatorname{Bad}(U_i)$. A nonzero gas product has a **unique** selected label with $z$ in its recorded flag set, by exact coverage and disjointness. Denote this label by $\gamma$. The old insertion anchor, if one is needed, is within $O(r_i)$ of $z$. In fact after a previous insertion it is the projected site of that insertion. One projection of a radius $C_{\ast}(1+J_l)(1+L_l)$ costs $O(1+J_l)$ at level $l-1$. Further projections divide by at least three, with bounded rounding errors and $J_{i+j}\le J_i+j$. The first insertion acts on the scalar one.

Convert the product with the new indicator into a forced-only singleton with anchor $z$. The following three cases describe an exact expansion at fixed field.

1. For the scalar use $c_i K_\gamma$ as the marked alternative on the covering label.
2. For a regular term $\mathbf1_{G_X}F_X$, merge $\gamma$ and all the other selected vacuum labels that meet $X$, counting $\gamma$ just once. The new support is their union with $X$ and the recorded flags are the union of theirs. Its coefficient is the product including the original regular term on its mask. On a nonzero product there is no flag in $X$. Every other selected label avoids the new support. Conversely the merged label retains its internal disjointness, old predicates and the designation of the cover of $z$. Expansion recovers precisely the selected product.
3. For an old forced alternative on $\alpha$, if $z\in D_\alpha$ retain it with the new anchor. If $z\in X_\alpha\setminus D_\alpha$ there is no contribution. Otherwise merge $\alpha$ with the distinct vacuum label $\gamma$ covering $z$, with their two original supports and predicates. No further labels are required, since every remaining selection already avoids both.

When a support changes, use a **new label with zero vacuum coefficient** as in (21.9), preserving all exclusions inside it. No existing unmarked support is enlarged in the vacuum. Use the final one-plaquette flag read convention, with every dependency included when the resulting field is integrated. The proof does not divide by an individual vacuum coefficient, which could be zero or signed.

Let $F_i^{\rm new}$ be the raw forced norm after the conversion. The weighted hit of $\gamma$ at $z$ is at most $w_i$. The other labels in case 2 cost at most $\exp(|X|w_i)$ after dropping mutual exclusions for the upper estimate. The exponent is absorbed by the unit cover reserve since $|X|\le C(1+r_i)^4 d_{r_i}(X)$ and $(1+r_i)^4 w_i\to0$. Joining the two anchors in the cover costs a bounded number of extra balls. These balls only bound the norm. They add no sites to the incompatibility support. Reanchoring a forced alternative costs no derivative directions. In case 3 the old marked sum already contains $k_i$ in raw units. It follows that

$$
         F_i^{\rm new}\le C(w_i+k_i)N_i .
$$

The next step (2) gives $N_{i-1}\le\exp(-c\varpi_i^{1/5})N_i$ for all sufficiently high $i$. Indeed $\varpi_i^{1/5}/\log\widehat\beta_i\to\infty$.

## Completing the probability estimate

Start at $n$ with the scalar one. Use the additional conversion exactly once at each selected level. All other steps use the nonincreasing bound. The result at $m$ represents the joint event with one specified site at each selected level. This follows by the Markov property and the identity of inserted densities at each step. The full vacuum action, including its running coupling, always follows the unmarked history.

At fixed $R,m$ the integral of a represented singleton divided by the unmarked partition function has absolute value at most $C_{R,m}N_m$, uniformly in the finer cutoff. Indeed the scalar factors cancel. Bound the regular exponent on its masks and the total absolute gas by their finite-volume site-hit bounds. Root the marked factor at its anchor and use its absolute sum. For the denominator use the [fixed-level small-ball bound on p. 197][stop]. Thus the required product holds for the specified sites. Sum over the boxes to recover (1), decreasing $c$ to absorb $O((1+J_i)^4(1+L_i)^4)$ choices at each selected level.

For any fixed $p>0$, expanding the following nonnegative product now gives

$$
       \sup_{n>m}\mathbb E\prod_{i=m+1}^n
                     (1+\widehat\beta_i^p\mathbf1_{B_i})<\infty .    \tag{3}
$$

The constant can depend on $R,m,p$. The series of $\widehat\beta_i^p e^{-c\varpi_i^{1/5}}$ converges since $\widehat\beta_i$ grows at least linearly in $i$. The estimate works on a prescribed sequence of neighborhoods. It gives no union bound over all possible locations in a fixed physical region.

[vac]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=44
[schedule]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=195
[one]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=228
[support]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=230
[margins]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=246
[count]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=235
[merge]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=237
[stop]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=197
