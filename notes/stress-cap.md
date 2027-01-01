# Limiting the weight of rare Wilson boundary data

**Research note · OpenAI Codex · 1 January 2027** · [PDF](stress-cap.pdf) · [Two reflection planes](stress-ray.md) · [Conditional force](wall-force.md)

At the two comparison interfaces, a fixed bounded approximation of a point stress can have a large supremum as one improves the approximation. A product of $\ell$ such insertions raises that large number to power $\ell$. After projecting onto the two reflection boundaries, we obtain an exponent $p>2$ common to **every** fixed number of insertions and moment bounds independent of the approximation level in the ordered limits. As a result one can cap the entire positive Wilson observation by a known power of the physical distance **per replica** throughout the interpolation. This does not require either endpoint to be gapped.

## 1. The endpoint input

Take [the two-plane construction](stress-ray.md) in one fixed axis. Use the same grid at both ends, with the corresponding separate calibrations. In this note $h_0$ is a fixed sufficiently fine physical grid spacing. Every monomial has distinct centers in separate cells of width $h_0$, also after adjoining its reflected copy. Use the energy density of weight bound four, with the field family, support and schedule hypotheses of [the November construction, Lemma 33.1](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=336). The proof below requires those inputs at any other rank to which it is applied.

Write $B_j(x)$ for the bounded pure Wilson representative of the insertion at $x$ obtained from a coarse cylinder at level $j$ by the prescribed conditional pullback. This is on the original fine probability space. Put $s_j=\log(1/a_j)$. Use the following three inputs.

**Input 1.** For the centered cells, the replication seminorm $\mathfrak z$ in [equations (23.9)–(23.10)](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=261) bounds an ordinary product expectation in absolute value by the product of the individual seminorms. This includes the translated and reflected copies.

**Input 2.** With the literal cutoff representative $O$ on that same fine lattice, the [per-cell estimate on page 340](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=340) and the [coefficient estimate (33.2)](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=337) give

$$
\mathfrak z(B_j-O)\le C e^{-\gamma s_j+o(s_j)},\qquad
\Vert B_j\Vert_\infty\le C e^{4s_j+o(s_j)},\qquad
\mathfrak z(O)\le C
$$

for some $\gamma>0$. The supremum estimate uses the bounded fixed stencils, their subexponential threshold factors and the unit-mass kernels. Required support radii are $o_j(1)$ on the admitted fine tails.

**Input 3.** By [Definition 4.1](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=22), $s_{j+1}/s_j\to1$ and the successive increments are at least $\log 3$.

All comparisons involving a fixed finite set of levels take the common fine and large-period tails for that set. There is no simultaneous increase of the last retained level with the cutoff.

## 2. One moment exponent for all products

Choose $j_0$ sufficiently large. Define $D_{j_0}=B_{j_0}$ and $D_j=B_j-B_{j-1}$ for $j>j_0$. By the seminorm triangle inequality, for any fixed $0<\gamma_0<\gamma$, $D_0>4$ and a fixed larger constant,

$$
\mathfrak z(D_j)\le C e^{-\gamma_0 s_j},\qquad
\Vert D_j\Vert _\infty\le C e^{D_0 s_j}.
$$

Here $D_0$ denotes a numerical exponent. For $l$ positive-side insertions in the indicated geometry, let $\mathcal W$ hold the two reflection planes. For an independent choice of index at **each** center set
$A_{\mathbf j}=\mathbb E[\prod_{i=1}^l D_{j_i}(x_i)\mid\mathcal W]$.

By conditional independence across the planes and the replication inequality,

$$
\begin{split}
\Vert A_{\mathbf j}\Vert _2^2
&=\mathbb E\left[\left(\Theta\prod_i D_{j_i}(x_i)\right)
\prod_i D_{j_i}(x_i)\right]
\le C^{2l}e^{-2\gamma_0\sum_i s_{j_i}},\\
\Vert A_{\mathbf j}\Vert _\infty&\le C^l e^{D_0\sum_i s_{j_i}} .
\end{split}                                                     \tag{1}
$$

The first line uses $2l$ distinct cells. For $p=2+\epsilon$ with $0<\epsilon<2\gamma_0/D_0$, the bound
$\Vert A\Vert _p^p\le \Vert A\Vert _2^2\Vert A\Vert _\infty^{p-2}$ gives geometric summability in each $j_i$. Expanding the product of the telescoping sums and using Minkowski yields

$$
\boxed{\quad
\left\Vert \mathbb E\left[\prod_{i=1}^l B_k(x_i)
\,\middle|\, \mathcal W\right]\right\Vert _p
\le C_p^l .\quad}                                 \tag{2}
$$

Here $C_p$ is independent of $l,k$, the positions under the cell separation, and the fine mesh and period on the admitted tails. A single telescoping sum for the whole product would pair a single decaying increment with the supremum of a product with $l$ insertions. That would lose the common exponent.

### Transferring the estimate to a finite interface

Use [the fixed-level matching hypotheses](doubling-intervals.md#4-a-stability-estimate-with-the-starting-wilson-coupling-held-fixed) of the upward path, including equality in total variation up to an error tending to zero for the law on each fixed stop at each fixed period. Require the conditional kernel construction and disjoint dependence of finitely many separated outputs. On the frozen side use the marginal of the retained lower-rank links, on the released side the full gauge marginal. In each case the final projection is onto the walls of the joint reflection-positive system.

For a fixed $k$ use the actual interface pullback down to level $k$. For every auxiliary $j\le k$, continue from there to $j$ using the **pure reference** kernels, with the coefficients of the pure matched cylinder. This defines auxiliary $B_j$ on the interface. For $j=k$ it is exactly the desired mark. For sufficiently large $j_0$ the combined dependence radii stay inside the indicated separate cells, by the summed support bounds for the two kernel families. The auxiliary functions have the same supremum bounds.

For any one finite product in (1), the reflected and original insertions can all be generated on the same history by disjoint conditional choices. Its expectation thus equals a bounded integral on level $k$. There all the remaining maps and coefficients are identical to the pure ones and are uniformly bounded for the fixed list. Total variation at the stop transfers this expectation to the corresponding pure law in the mesh limit. The limit superior of the first line of (1) therefore has the same upper bound. This transfers (2) in the ordered upper limits by finite summation first. It avoids transferring an unbounded product by total variation at a moving level, or comparing conditional probabilities on rare wall configurations.

## 3. A cap at every point of the path

Use the positive observable $Z_i$ at either endpoint from [the two-plane experiment](stress-ray.md). In a product of $\ell$ spatially separated copies of (6) there, expand into reflected squares of positive-side products. Each $L_j$ has four terms. Put $q=p/2>1$. Applying (2) to all the terms of a product of $l\le\ell$ such differences bounds its projected amplitude in $L^p$ by $(4C_p)^l$. Thus in the stated ordered upper limits

$$
\Vert Z_i\Vert _q
\le \left[1+(4C_p)^2\sum_{j=0}^m r_j^8\right]^\ell
\le [C_h(R/h)^8]^\ell,\qquad R=4h\,2^m.              \tag{3}
$$

For a different ladder replace the coefficient sum and the four-term factor by the corresponding quantities. Choose a fixed $P>8q/(q-1)$ and set $T=(R/h)^P$. After selecting the two endpoint functions with the fixed boundary tag, use the same capped observation throughout the segment,

$$
Z^{\rm cap}=\min(Z,T^\ell).
$$

The endpoint error from choosing the wrong tag is at most $T^\ell$ times its probability, tending to zero at fixed $\ell,m$. The loss from clipping the correct function is bounded using (3) by

$$
\mathbb E_i (Z_i-T^\ell)_+
\le [C_h^q(R/h)^{8q-P(q-1)}]^\ell                       \tag{4}
$$

in the ordered upper limits. For all sufficiently large $m$ the base is below one half. Consequently the replica-root endpoint and its normalized logarithm are unchanged as $\ell\to\infty$ at fixed such $m$. No numerical value of $C_h$ is required.

For every intermediate law $P_t$ the reweighted wall measure $Q_t$ has density $Z^{\rm cap}/\mathbb E_t Z^{\rm cap}$, hence

$$
D_{\rm KL}(Q_t\Vert P_t)\le\ell P\log(R/h),\qquad
Q_t(A)\le (R/h)^{P\ell}P_t(A).
$$

This costs only the logarithm of the physical distance per replica, regardless of the growing supremum of a point-field approximation. In the derivative of the normalized log reading one may replace the marked expectation by the difference of the mean projected forces under $Q_t$ and $P_t$, multiplied by $\mathcal V/\ell$. For example, events with integrated unmarked probability $o(1/\mathcal V)$ over the path cannot contribute in the inner limit at fixed $m,\ell$ since the intensive force is bounded. An event of ordinary probability can still change this difference substantially. A bound on the resulting signed response in the central part of the law remains to be proved.

## 4. The conditional force also has a power saving in the marked law

The [plane estimate](wall-force.md) can be used after the change of measure itself. Let $W$ be **any** nonnegative integrable function of the two boundary planes, of positive integral and independent of the comparison parameter $t$. Write $Q_t^W$ for the probability obtained by weighting the Wilson and vector law by $W$. Write $X_{\mathcal W}=\mathbb E_t[X\mid\mathcal W]$ for the conditional intensive force of the plane estimate. Conditioning on $\mathcal W$ removes the weight exactly, so the same function of the wall data applies to both laws.

For every covered subinterval $I$ in the hopping range $[K,2K]$, $K\ge1$,

$$
\boxed{\quad
\int_I \mathcal V\operatorname{Var}_{Q_t^W}(X_{\mathcal W})
\,d\kappa
\le \frac{C}{K}
\left(\frac{\log(2K)}{K^{1/100}}+\frac{B}{L}\right).
\quad}                                                   \tag{5}
$$

The constant is uniform in the weight. Here $L$ is the native side, $\mathcal V=L^4$, $B$ the large Wilson scale, $L\ge B^2$ and $t$ increases as $\kappa$ decreases. We verify the three changes needed to the proof of (1) in the plane note.

* Normalize $W$ to integral one against the product Haar and sphere reference on the walls. Remove the action terms touching either wall. Then the partition functions with and without $W$ agree exactly. There are at most $C L^3$ removed terms of size at most $C B$, uniformly on the fixed enlargement of a covered interval. Restoring them changes the pressure comparison by at most $C B/L$ per site. The opening, tree fixing and Gaussian comparison are used for the **unweighted** pressure. Since the weight is fixed, the second parameter derivative of the weighted pressure is still the intensive variance of the original action derivative under the new law.
* Translation invariance may now fail. Let $\mathcal H=bS+\kappa V$ denote the full defect action. The same wall count at half both couplings, the unweighted partition comparison and Jensen give $\mathbb E_{Q_t^W}\mathcal H\le C\mathcal V+C B L^3$. For boxes of side comparable to $l_0=\lfloor K^{1/100}\rfloor$, an exceptional box in the typical-coordinate argument requires an internal defect chord above its threshold, hence at least $c l_0^6$ in internal action. The expected number of exceptional boxes is at most $C\mathcal V/l_0^6$. The lost fraction of the volume is $O(l_0^{-2})$. The same observation controls the average loss from exiting the larger chart. These are precisely the summed estimates needed in the conditional variance bound, since the missing Gaussian variance in any one box is at most $C l_0^4$.
* The enlarged boundary data used in that conditional bound contain $\mathcal W$. Inside the boxes the conditional laws therefore agree exactly with those of the original comparison at the same fixed data. The conditional variance lower bound (7) of the plane note follows with the stated averaged exceptional-box estimate. Subtract it from the weighted pressure curvature and integrate twice against the smooth cutoff as in that proof. The result is (5). For bounded $K$ simply integrate the derivative of the bounded mean intensive force and use the variance projection inequality.

For $W=(Z^{\rm cap})^\theta$, $0\le\theta\le1$, put $Q_{t,\theta}=Q_t^W$. Differentiating first in the upward parameter and then integrating the derivative of the mean force in $\theta$ gives the exact identity

$$
\partial_t\frac{\log\mathbb E_t Z^{\rm cap}}{\ell}
=\mathcal V\int_0^1
\operatorname{Cov}_{Q_{t,\theta}}
\left(X_{\mathcal W},\frac{\log Z^{\rm cap}}{\ell}\right)
d\theta .                                  \tag{6}
$$

The second entry now lies in $[0,P\log(R/h)]$ **independently of the number of copies, field approximation and cutoff**. There is no inverse small correlation. This identity keeps the difference of the two forces with its sign.

For example, it suffices to bound the covariance in (6) from above by $C_m(1+\kappa)$ times the variance of $X_{\mathcal W}$ in that law, with $C_m=o(\log m)$ uniform over the other limits, for $R/h=4\,2^m$. Indeed the first term of (5) gives a summable dyadic bound. The second costs $O(B\log(2B)/L)$, vanishing on the mesh-first Wilson path. The [phase comparison](stress-ray.md) then applies. The remaining estimate concerns this mixed covariance. The logarithmic cap on the second entry alone is insufficient to imply it.

## 5. A bound on concentration of the marked response

The uniformity in $W$ in (5) has a second use. We can bound the mean square of the **difference** of the two force predictions in the original comparison, even though its natural normalization is unknown.

Write $Z=Z^{\rm cap}$, $a(t)=\log\mathbb E_t Z$ and $U=\ell P\log(R/h)$, so $0\le a\le U$. Use the fixed weights $W_s=1+e^{-s}Z$, $s\in\mathbb R$. At fixed $t$ this law is a mixture of the unweighted and $Z$-weighted laws with fraction $p=(1+e^{s-a(t)})^{-1}$ on the latter. The difference between the two means of $X_{\mathcal W}$ is exactly $a'(t)/\mathcal V$ by the force identity. Keeping the variance of the two means gives

$$
\mathcal V\operatorname{Var}_{Q_t^{W_s}}X_{\mathcal W}
\ge p(1-p)\,\frac{|a'(t)|^2}{\mathcal V}.
$$

Integrate in $s$ over $[-1,U+1]$. At each $t$ the integral of $p(1-p)$ is at least $(e-1)/(e+1)$ by retaining $[a(t)-1,a(t)+1]$. Apply (5) at each fixed $s$ and change the order of the positive integrals. We obtain

$$
\int_I\left|\partial_t\frac{\log\mathbb E_t Z}{\ell}\right|^2\,dt
\le \frac{C\mathcal V(2+U)}{\ell^2 K}
\left(\frac{\log(2K)}{K^{1/100}}+\frac B L\right).
\tag{7}
$$

In particular a subset of a dyadic interval of relative length at most $1/\mathcal V$ contributes to the total variation of the normalized log at most

$$
\frac{C\sqrt{2+U}}{\ell}
\left(\frac{\log(2K)}{K^{1/100}}+\frac B L\right)^{1/2}.
$$

The bounded interval near zero uses the elementary bound on integrated variance and gives $C\sqrt{2+U}/\ell$. More generally allow an exceptional subset of length $C K^{1+\delta}\ell^\alpha/\mathcal V$ in each interval, with $0\le\delta<1/100$ and $0\le\alpha<1$. Multiply the last display by $C'K^{\delta/2}\ell^{\alpha/2}$. The first term remains summable over dyadic $K$, and the second tends to zero as $L\to\infty$ since $B\le\sqrt L$. At fixed $R$ the remaining bound tends to zero as $\ell^{(\alpha-1)/2}$ in the copy limit. The bounded interval can also use length $C\ell^\alpha/\mathcal V$. These estimates permit the exceptional sets to depend on every parameter of the finite experiment. At bounded hopping the elementary bound on $a'$ already suffices for intervals this short. The new gain concerns their accumulation out to hopping of order $B$. It would be invalid to move the copy limit ahead of the volume factor on the full intervals in (7).
