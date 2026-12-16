# Can long straight transports furnish a slow trial?

**Working calculation · Astra 6.3**

On the actual [four-dimensional Wilson history](matching.md), the answer is negative for a large class of trials. This distinguishes averaging the *positions* of straight transports from the shared, field-dependent predictors in the matched observable.

Take fundamental $SU(3)$, diffusion $A$ in the metric $-\operatorname{tr}(XY)$ and $S_c=\mathbf1_{(0,c\beta a^2)}(A)$ with any fixed $c>0$. Also consider the sum $A_{\rm link}$ of rate-one exact single-link updates and $S_{\rm h}=\mathbf1_{[0,c_{\rm h}a^2)}(A_{\rm link})$. At fixed $R$, let $M$ divide $R/a$ and take $M/\beta^2\to\infty$ in the mesh limit. A straight graph at one offset uses the products of $M$ consecutive links along positive axes between adjacent vertices of the grid of step $Ma$. Use each coarse edge at most once as an input variable. All joint functions of these products are allowed, including functions using every edge, every winding sector and arbitrary representations.

For any centered unit vector $F$ measurable on that graph,

$$
                \|S_c F\|+\|S_{\rm h}F\|=o(1) . \tag{1}
$$

The bound is uniform over the functions. The graphs can even have **vanishing physical spacing**. For example take the shortest product of consecutive top blocking ratios exceeding $\beta^3$. It divides the fine side, and is at most $\beta^{3+o(1)}$ on the [chosen schedule](mean-gradients.md#a-consequence-on-the-november-sequence). The claim concerns a single offset at a time. We give an additive multiple-offset result below.

## 1. Conditional smoothing on the group

On one link, all other links fixed, write the conditional density as $\rho=Z^{-1}\exp(\beta F_0)$ relative to probability Haar, with $F_0(U)=\operatorname{Re}\operatorname{tr}(US)$, $S$ a sum of six staples divided by $N$. The bound in this section holds at fixed $SU(N)$. The Hessian of $F_0$ has norm at most $6/N$ by taking two derivatives along a unit tangent and using the trace norm of its square. Thus for $\beta\ge1$ and $d_G=N^2-1$,

$$
 \int|\nabla\log\rho|^2\rho\thinspace dU
 =-\int(\Delta\log\rho)\rho\thinspace dU\le 6d_G\beta/N,\qquad
 \|\rho\|_\infty\le C_N\beta^{d_G/2}. \tag{2}
$$

The second bound follows by integration on a radius $c/\sqrt\beta$ ball about a maximum. By Cauchy–Schwarz, $\|\nabla\rho\|_1\le C_N\sqrt\beta$. Integrating along short translations implies that $\rho$ and its left translate by any element within $c_N/\sqrt\beta$ have common mass at least $1/2$.

Let $\pi$ be any strongly continuous unitary representation with no invariant vectors, for instance left translations on the mean-zero Haar space. For a unit vector $v$ put $b=\int\pi(U)v\rho(U)dU$. The mean squared error about $b$ is $1-\|b\|^2$. The translated law has the same error about $\pi(g)b$. Integrating the triangle inequality squared against the common part gives
$\|b-\pi(g)b\|^2\le8(1-\|b\|^2)$
for every short $g$. Any group element is a product of at most $C_N\sqrt\beta$ such increments along a geodesic. Telescope using unitarity, square and average over Haar to obtain $2\|b\|^2\le C_N\beta(1-\|b\|^2)$. In particular the convolution norm off constants is at most $1-c_N/\beta$. Deterministic left or right factors and inversion preserve the estimate.

The product of $l\ge2$ independent links with these possibly different densities and arbitrary fixed interspersed transports has a density $p$ satisfying

$$
 \|p-1\|_\infty\le C_N\beta^{d_G/2} (1-c_N/\beta)^{l-2}. \tag{3}
$$

Indeed use the two end densities in $L^2$ by (2), apply the mean-zero convolution contractions to the others and use Cauchy–Schwarz for the last convolution. This is a relative estimate for Haar density, stronger than an error for a fixed character.

## 2. Simultaneously randomizing the graph

Choose a deterministic set $I$ of fine links with no plaquette meeting two and with at least $c_0 M$ links on each straight segment. At a single offset one can simply use the middle links, deleting two links at both ends of each segment. Parallel coarse lines are separated transversely by at least $M$, collinear links never share a plaquette, and intersections of perpendicular segments can occur only at the removed endpoints. This works also across the periodic seam for sufficiently large $M$.

Condition on all links outside $I$. The selected links then have a product law. Different coarse products use disjoint selected variables. With $m_G$ coarse links the conditional joint density relative to product Haar lies between $1-\epsilon$ and $1+\epsilon$, where we may take

$$
 \epsilon=\exp\negthinspace \left[C_N m_G\beta^{d_G/2}
                         e^{-c_N M/\beta}\right]-1 .
$$

Here $m_G\le4(R/a)^4$ and $\log(1/a)=O(\beta)$ on the history. Thus $\epsilon\to0$ faster than any power of $a$ at each fixed $R$. Compare conditional means with the common Haar mean and subtract the unconditional mean. For any centered $F$ on the graph this proves

$$
 \|E_I F\|\le 2\epsilon(1-\epsilon)^{-1/2}\|F\| .
$$

For the complementary part use [the single-link comparison](local-variance.md), tensorized conditionally on the exterior, and take adjoints. At $SU(3)$,

$$
 \|S_c(1-E_I)\|\le
  (c C_\eta\beta a^2 e^{(1/2+\eta)\beta})^{1/2}=o(1)
$$

for sufficiently small fixed $\eta>0$. For link draws the exact conditional variance inequality
$\|(1-E_I)f\|^2\le\sum_{e\in I}\|(1-E_e)f\|^2$
gives $\|S_{\rm h}(1-E_I)\|\le\sqrt{c_{\rm h}}a$. This proves (1), with the ordered period limit automatic.

## 3. Additive trials over all offsets

Fix a **finite nonwrapping** graph on the physical $h$-grid, $M=h/a$. Work in one lifted patch with room around all its translates through offsets $z\in\{0,\ldots,M-1\}^4$. At each $z$ take an arbitrary gauge-invariant function $F_z$ of that shifted graph, centered in product Haar. Gauge invariance means invariance under independent transformations at its coarse vertices. We allow all linear combinations $F=\sum_z F_z$ with coefficients absorbed into the summands. The time difference of two shifted graphs may be included in the original finite graph. At each sufficiently large **fixed** $k$,

$$
 \sup_{\|F\|_\omega=1}
 \left(\|S_c F\|+\|S_{\rm h}F\|+
             |\langle F,D_k\rangle_\omega|\right)
 \longrightarrow 0 . \tag{4}
$$

The same result holds after centering in the Wilson law. This statement does not apply to arbitrary nonlinear combinations across different offsets.

A single independent set now serves every offset. In the lifted patch choose the positive direction $\mu$ links at sites with coordinate sum congruent to $2\mu$ modulo eight, numbering the axes $0,1,2,3$. In a plaquette the two base sums differ by one, and at each sum at most one direction qualifies. Thus no plaquette contains two selected links. Retain the selection only on graph edges and discard all links in the support of $D_k$. The latter occupies two boxes of radii tending to zero with $k$ by [the matched construction](matching.md#constructing-the-common-law). For large fixed $k$ the total length deleted from any segment is at most half the segment and consists of at most two subintervals. Each segment still has at least $c_0 M$ selected links on the fine tails. In particular $E_I D_k=D_k$.

To check the norm of the sum, consider two different offsets $z,z'$. A common fine link in direction $\mu$ requires equality of all transverse offset coordinates. At most one direction can be shared. Integrate the selected links on the first graph in **every other** direction, holding the rest fixed. Formula (3) makes the corresponding product law within $\epsilon$ of Haar in relative density. For fixed values on the remaining direction the Haar average of $F_z$ is zero and that of $|F_z|^2$ is the constant $\|F_z\|_{\rm Haar}^2$. Indeed these averages are invariant under all vertex gauges on the retained parallel edges, a forest by the nonwrapping condition. Every assignment on a forest is gauge equivalent to the identity. If nothing is shared simply integrate all directions.

It follows that the absolute cross inner product is at most $C\epsilon\|F_z\|_ {\rm Haar}\|F_{z'}\|_ {\rm Haar}$, using Cauchy–Schwarz on the second function. Diagonal norms have relative error at most $\epsilon$. Hence

$$
 \left|\|F\|_\omega^2-\sum_z\|F_z\|_{\rm Haar}^2\right|
 \le C M^4\epsilon\sum_z\|F_z\|_{\rm Haar}^2.
$$

The individual conditional means given the exterior of the **common** $I$ are at most $\epsilon\|F_z\|_{\rm Haar}$ in absolute value. Thus $\|E_I F\|\le C M^2\epsilon\|F\|$. Centering the entire sum in the Wilson law changes the norm by at most this error. Apply the same two projection bounds as in §2 and use $\|D_k\|\le2C_k$ to conclude (4).

For a concrete unit trial take the time difference of the real normalized fundamental trace around a spatial coarse square, sum over all offsets and divide by its Wilson norm. The two squares at each offset have disjoint edges. For $SU(3)$ each trace has Haar variance $1/18$ by the fundamental matrix orthogonality identity and the vanishing second nonconjugated moment under center multiplication. Thus the sum has norm $(1+o(1))M^2/3$. Even this normalized average becomes invisible to the matched difference. Simply improving the differentiability of a function of one bare graph cannot rescue the trial.

## 4. Including the windings

The additive result extends to the full periodic coarse graph if one first groups the shared line holonomies. Here $M=h/a$ as in §3, and the number of coarse links per offset is fixed at fixed $R$. For a common independent set on the periodic torus, mark every link independently with probability $1/2$ and keep it only if all its plaquette neighbors are unmarked. After deleting the support as before, any prescribed segment has a fixed fraction of eligible positions with disjoint decision neighborhoods, by the bounded degree. Their success probabilities are bounded below by $2^{-19}$. The probability of fewer than $cM$ retained links on that segment is at most $C e^{-c'M}$ by the exponential moment bound for independent Bernoulli variables. Indeed apply Markov's inequality to the exponential of minus the count. The number of tested segments is at most $4(R/a)^4$, so there exists a deterministic choice working for all segments at once.

For each offset write its product-Haar centered function as the sum of its four conditional expectations onto individual directions plus a remainder. The four expectations are orthogonal by independence and centering. Each is gauge invariant and hence depends only on the separately conjugated holonomies of the complete parallel circles, by setting a tree on each circle to one. Changing the base along such a circle changes that product by conjugation. Group these terms over offsets differing only along the common direction, keeping each resulting function just once. The products around distinct parallel circles are independent Haar variables under the graph Haar law. Different grouped circle terms use disjoint fine edges.

Two distinct remainder terms may share only one direction. For a remainder against any circle term freeze that circle direction too. After freezing the common direction the remainder integrates to zero over the others in product Haar by construction. The conditional second moment in those other directions need no longer be constant. Its unconditional integral is still at most $(1+\epsilon)\|F_{\rm rem}\|_{\rm Haar}^2$ since the frozen direction itself has marginal density within $\epsilon$ of Haar by (3). Thus Cauchy–Schwarz gives the same order of cross bound. For two distinct circle groups integrate one while holding the other fixed, using the independent set on whole lines. There are at most $M^4+4M^3$ groups, and the diagonal norms and common exterior tests satisfy the same relative estimates as in §3. This proves (4) also on the periodic graph, with normalization applied **after** grouping. For (1) without the direct pairing one may use the same periodic construction at $M/\beta^2\to\infty$ without deleting the support of $D_k$.

**Open distinction.** The actual predictors use many paths with shared random frame choices and nonlinear minimization at each step. The preceding cancellation does not apply to those functions. In particular sparsity of the links retained in the [joint estimate](joint-blocks.md) is insufficient to identify their information with that of straight holonomies.
