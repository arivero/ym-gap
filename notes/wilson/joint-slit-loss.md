# Conditional time loss of a genuinely joint slit response

*Analytical working note · OpenAI Codex · December 2026 · [Scope and dependencies](README.md)*

This derivation is provisional. The physical Yang–Mills gap remains open.

Working derivation on the actual isotropic Wilson torus. No update process replaces physical time. The slit localization assumptions and their scope are in [touching-halves](touching-halves.md) and [slit-joint](slit-joint.md). The graph estimate below uses [independent-heat](../independent-heat.md). All probabilities at a fixed regulator use the same returning bare coefficient.

## 1. Exact geometry of the two halves

Use a periodic four-cube of even native side n, time coordinate 4, and perpendicular normal 1. Condition on Z, all the tangential links of both complete walls at $x_1=0,n/2$, for every time, including their time links. These walls are fixed pointwise by spatial reflection in 0 in the convention that a reversed normal link is inverted. Divide the remaining links into two half-volumes, identifying the second with the reflected first. Every plaquette belongs to one half or the walls. Thus conditional on Z the two full half-histories are independent and have the same normalized law $P_Z$. This is a calculation with compact Haar integrals on the full Wilson measure. In particular the distribution of Z has the pure wall weights times the square of the *unnormalized* half-integral. Replacing it by a product wall measure would change the experiment.

Fix t. Write $X_t,X'_t$ for the two private spatial configurations on its time layer, using the reflection identification. Their common law given Z is $m_{Z,t}$. It includes the normal bonds attached to a wall. The shared tangential time-zero links are already supplied by Z. Use a gauge-invariant, spatially odd time-layer observation $W_t$, translated from one and the same function at time zero. It can use the whole spatial slice and depend on the regulator. At fixed Z it is the skew kernel $w_{Z,t}(x,y)=-w_{Z,t}(y,x)$ in $L^2(m_{Z,t}\otimes m_{Z,t})$. Put

$$
 a_t(x)=\int w_{Z,t}(x,y)\,dm_{Z,t}(y),\qquad
 k_t(x,y)=w_{Z,t}(x,y)-a_t(x)+a_t(y),\qquad
 K_t=k_t(X_t,X'_t).
$$

All dependence on Z is understood. Both one-variable integrals of $k_t$ are zero. This is the actual interaction after subtracting the two separate conditional means **given Z**. It need not agree with the distance to the sum of the two unconditioned half spaces. It also satisfies

$$
 \|w_{Z,t}\|^2=2\|a_t\|^2+\kappa_t,\qquad
                    \kappa_t=\|k_t\|^2.                          \tag{1}
$$

Indeed $K_t=(I-\Pi_-)(I-\Pi_+)W_t$ where $\Pi_\pm$ condition on each *whole* space-time half together with Z. The projections commute with one another, their product conditions on Z, and each erases the other private history by independence. Their joint residual commutes with time translation. Hence for any two times,

$$
 2\mathbb E_Z\|a_t(X_t)-a_u(X_u)\|^2_{P_Z}
              +\|K_t-K_u\|^2=\|W_t-W_u\|^2 .                   \tag{2}
$$

The second and last norms use the unmodified circle. Equivalently, for three independent private histories conditioned on a single Z form

$$
  D_t=w_{Z,t}(X^1_t,X^2_t)+w_{Z,t}(X^2_t,X^3_t)
                                +w_{Z,t}(X^3_t,X^1_t).
$$

The additive terms cancel identically. Different unordered pairs in the residual sum are orthogonal even at different times by integration over the unshared history. Thus $\mathbb E(|D_t|^2\mid Z)=3\kappa_t$ and $\|D_t-D_u\|^2=3\|K_t-K_u\|^2$. The extra half may be drawn after sampling Z from the original law. The three-copy unnormalized partition with a common wall would give the wrong Z distribution.

## 2. Two distinct centered temporal directions

For fixed Z the half law still has an exact temporal transfer. In each step integrate all private temporal links against Haar with fixed wall time links. Include the two magnetic half weights of the private spatial action and omit scalar wall-only factors. Call the resulting strictly positive kernel $D_t(x,y)$. It need not be self-adjoint at prescribed Z. It is invariant under the independent gauge changes at the two slices' **interior** vertices, by changing integration variables on the private temporal links. It is not invariant under independent changes of fixed wall data. Writing $D_{tu}$ for the ordered product along the indicated forward arc, the density of $X_t,X_u$ is

$$
 \frac{D_{tu}(x,y)D_{ut}(y,x)}
      {\operatorname{Tr}\prod_{v\ {\rm around\ circle}}D_v}
                  \,dx\,dy .                                   \tag{3}
$$

No vacuum normalization or approximation of the opposite arc is used. Gauge-invariant w and its rows live in the sector invariant under interior site gauges. If the full preparation is neutral under multiplying all normal bonds in an interior sheet by a common center element, use also the invariant subspace of that symmetry separately on each side. This applies to the stress preparations from the unmodified spatially translation-invariant Wilson law because the sheet may be placed strictly in either half, and its symmetry commutes with projection onto the spatial layer.

Let $T_{tu}$ be conditional expectation from the centered $L^2(m_{Z,u})$ space to its counterpart at t using (3). Use the indicated physical subspaces. For distinct times it is compact by strict positivity and continuity on compact spaces at finite cutoff. Its singular values in decreasing order are $\sigma_1,\sigma_2,\ldots$; constant modes are excluded. Its norm is less than one for each fixed Z and cutoff. None of the following uses a uniform lower bound on transition densities. In the complex case use the complexification of the real conditional spaces. Then

$$
 \mathbb E(\overline{K_t}K_u\mid Z)
                 =\langle k_t,(\wedge^2T_{tu})k_u\rangle .
$$

Skewness forbids using the same singular direction twice. Since the operator norm of this exterior square is $\sigma_1\sigma_2$,

$$
 \mathbb E(|K_t-K_u|^2\mid Z)
 \ge (\sqrt{\kappa_t}-\sqrt{\kappa_u})^2
             +2\sqrt{\kappa_t\kappa_u}(1-\sigma_1\sigma_2).       \tag{4}
$$

A one-dimensional slow sector, even arbitrarily slow, cannot carry the skew interaction. In particular only centered modes of the same conditional half enter. Near degeneracy confined to nonneutral sectors does not suffice in the neutral experiment.

There is also a projection bound with no comparison of the two masses $\kappa_t,\kappa_u$ required. Identify a function of $X_v$ with a function on the half-history space $L^2(P_Z)$ and denote the orthogonal centered projection onto that subspace by $P_v$. Because $k_u$ is supported on that tensor square,

$$
 \|(I-P_u\otimes P_u)k_t\|^2\le
                        \mathbb E(|K_t-K_u|^2\mid Z).
$$

For any probability weights $c_u$ on an arbitrary finite list of times, let $B_t=P_t(\sum_u c_u P_u)P_t$ on the centered time-t subspace. This operator is the average of $T_{tu}T_{tu}^*$, with the identity if $u=t$. Write

$$
 I_t(Z)=\sum_u c_u\mathbb E(|K_t-K_u|^2\mid Z).
$$

Since $I-P_u\otimes P_u\ge(I-P_u)\otimes I$, we obtain, with $R_t$ the partial trace of $|k_t\rangle\langle k_t|$,

$$
    \operatorname{Tr} R_t(I-B_t)\le I_t(Z),\qquad
    \operatorname{Tr} R_t=\kappa_t,\quad 0\le R_t\le \tfrac12\kappa_t I .
                                                                    \tag{5}
$$

The norm bound follows by decomposing the skew tensor into the summands using or avoiding any one unit vector. The former summand contributes equally in the two slots and at most total mass $\kappa_t$. If $\lambda_1,\lambda_2$ are the two largest spectral values of $B_t$ counted with multiplicity, then

$$
       \tfrac12\kappa_t(2-\lambda_1-\lambda_2)\le I_t(Z).        \tag{6}
$$

This singles out two common modes at the *same initial slice* across the time list, stronger than a pointwise test of separately optimized two-time singular values. No time homogeneity given the walls is needed.

## 3. Application to the low-mass slit states

Use the normalized odd packets w of [touching-halves §2](touching-halves.md), including the exact shear-sector projection and the finite-list one-slice hypotheses there. Write $L=\log(1/\mu_0)$ in fixed units and assume the mass window is nonempty. For each fixed packet and fixed time difference h, the one-slice Gram identities and their temporal shift version give

$$
 \|W_{t+h}-W_t\|^2
  \longrightarrow 2\int (1-e^{-|h|E})\,d\rho_w(E)
          \le C\frac{\log(2+|h|)}{L},                            \tag{7}
$$

where $\rho_w$ is the normalized energy measure. First use the compact preparation approximants. Their one-cut conditional transition gives the physical pairing by [one-slice (7)](../one-slice.md). Then take the norm completion, using the isometry of shifts in ordinary probability. For the upper bound integrate $\min(|h|E,1)$ against $|\widehat h_{\rm slit}(q)|^2\,dq/(2E)$ with the normalized transverse weights. Split at $|q|=1/|h|$ and at a fixed positive reference frequency. The unnormalized estimate is logarithmic, while the normalization squared is comparable to L. At any one shift one can use the minimum with the trivial upper bound. The physical limits precede growth of the shift or number of terms in any list. Use these conclusions on the corresponding ordered extractions, with each packet fixed before them.

Write $D_T=C\log(2+T)/L$ with T bounding all time displacements in a finite list. By (2) and (7), the ordered upper limit of $\mathbb E_Z I_t(Z)$ is at most $D_T$. The probability measure relevant to observing a residual is $\kappa_t dP_Z/\mathbb E_Z\kappa_t$. If the interaction mass has positive lower limit $\kappa$ along a sequence, the probability of $2-\lambda_1-\lambda_2>\delta$ in this measure has upper limit at most $2D_T/(\delta\kappa)$. For instance take $\log(2+T)=o(L)$. For any fixed packet, N displacements can first be selected and this estimate used on that very list. The price for a bound holding simultaneously at *each* of N displacements by summation is at most $N D_T$. Thus the useful obstruction persists even when N grows, provided $N\log(2+T)=o(L)$. There is no assumption of uniform integrability of the packet family across changing masses. In particular an unweighted estimate on typical walls is not a substitute for these inequalities.

To see the constraint on the actual contributing directions, choose any orthonormal eigenbasis of $B_t$ (identity plus compact), and expand $k_t$ in its normalized exterior pairs $e_i\wedge e_j$, $i<j$. Equation (5) prices the squared coefficient at $(i,j)$ by $(2-\lambda_i-\lambda_j)/2$. The total squared coefficients involving a direction of loss at least $\delta$ are at most $2 I_t(Z)/\delta$. Hence most of the interaction, if present, must use *distinct* common directions nearly reconstructible from the time-shifted half slices. This statement remains true after averaging over Z. Coherent orientation is additionally required in (4), since two arbitrary pairs of high-persistence modes need not yield near-unit overlap.

A small interaction mass is a separate possibility. It leaves $a_t(X_t)-a_t(X'_t)$ with possible dependence on every wall coordinate, even if the original W was a raw time-slice reading. The half-function obstruction in [touching-halves §§3–6](touching-halves.md) applies directly only to genuinely single half-cut summands. One must not use it to eliminate these extra wall inputs.

## 4. Suppression on a sparse observed graph in the actual half

Here is a support restriction on the preceding paired directions. It uses the independent-heat inverse with the exact Gamma clocks and extends the disjoint path comparison of the spatial localization analysis’s [calculation, §11](tilts-and-heat.md). No independent redraw of entire temporal slabs is postulated.

Let A be a deterministic set of observed positive spatial links on the initial private slice, and B other retained links there. Include the two fixed walls in the conditioning. More generally the selection can be prescribed by retained information provided it is made without using any link in A and the conditional laws below remain those with those retained inputs. Consider the graph of A with one vertex for each endpoint, and identify in one vertex all endpoints pinned by B or the fixed walls. A loop or parallel pair counts as a cycle of length one or two. Set $N=\max(2,|A|)$, and let g be the girth of this wired graph. If acyclic use $g=\infty$. The following claim holds for the conditional law of the *whole* array $X_A$, given B, Z and any disjoint data invariant under the remaining free vertex gauges. For example take a later private time slice $X_u$ with $u\ne t$. For constants depending only on the group and the fixed heat choice there are $C,c>0$ such that when

$$
                 g\ge C b\log(2N),
$$

this density relative to product Haar lies between $1-\varepsilon$ and $1+\varepsilon$, with

$$
  \varepsilon\le C b\exp(-c g/b).                              \tag{8}
$$

In the forest case it is exactly one. This includes arbitrary nonlinear functions, even when the observed cycles overlap. The claim does **not** condition simultaneously on every other raw link incident to each free vertex. Doing so pins those vertices and can destroy the required girth.

To prove this, use inverse heat on precisely A first. Conditional on $Y_A$ and the disjoint raw observations the law of $X_A$ is the product of the independent central kernels $K(Y_e^{-1}X_e)$, with spectral multipliers $(1+s C_\lambda)^{-m}$, $s=c_0/b^2$, $m=\lceil K_0 b\rceil$. Here $C_\lambda$ denotes the link Casimir and $K_0$ is any fixed sufficiently large number, for example 10. Averaging over the latent values does not change any uniform pointwise bound. The conditional law of $X_A$ given the stated observed data is invariant under independent left-right gauge changes at vertices not pinned in the definition. Thus its density is also the mixture of the same product **averaged over these gauges**. On a disconnected component not meeting a pin one can average all gauges. Several pins are fixed at identity for this integration, which is exactly the convention of wiring them in one vertex.

Write $K_d=K^{*d}$. For every integer $d\ge1$,

$$
  \|K_d-1\|_\infty\le C(1+b/d)^4 e^{-c d/b},\qquad
  \|K_d-1\|_1\le 2 .                                             \tag{9}
$$

For the first bound reserve half the exponent $md$ against the smallest positive Casimir. For the other half use $(1+s C_\lambda)^{-md/2}\le (1+c_1 d C_\lambda/b)^{-5}$ by Bernoulli's inequality since $md\ge10$. In the $SU(3)$ dominant weights of total size j there are $j+1$ choices, dimension $O((1+j)^3)$, and $C_\lambda\ge c_2j^2$ for $j\ge1$. Summing $(1+j)^7(1+c_3dj^2/b)^{-5}$ gives the stated power. The second bound uses positivity and normalization.

Expand the gauge average of $\prod_{e\in A}(1+(K_e-1))$, writing $K_e$ for the kernel with the fixed endpoint and latent arguments. Each nonempty support H must have no degree-one vertex except possibly the single wired vertex: integration there would otherwise kill the term. Denote by $l$ its number of edges. Every component has a cycle and $l\ge g$. Integrate the private degree-two vertices on each maximal chain, breaking a pure cycle at one root. The result on a chain of length d is a translate of $K_d-1$ with its two endpoint gauge variables. This uses Haar convolution, centrality and inversion symmetry, after consistently orienting each chain. For example an edge kernel can be written as $K(X_e^{-1}g_v^{-1}Y_e g_w)$ up to cyclic order or inversion. Multiplication along the chain concatenates the observed and the latent transports separately. No independent assumption on the colors of the paths is needed.

### Charging the branching and the support count

For precision set $H_N=\log(2N)$. A graph with at most $2N$ vertices and girth G much larger than $H_N$ has cycle rank at most $C v H_N/G$ with v its vertex count. Delete leaves and isolated vertices, preserving cycle rank. On the nonempty 2-core use a nonbacktracking walk with the stationary uniform directed-edge distribution, choosing among the allowed next edges uniformly. Conditional on the starting directed edge, paths of $r=\lfloor (G-1)/2\rfloor$ further steps have distinct final vertices, since two paths to one endpoint would make a cycle shorter than G. Their entropy is at most $H_N$. Its average is $r\sum_x d_x\log(d_x-1)/\sum_x d_x$, at least $r\log(\overline d-1)$ by convexity of $d\log(d-1)$ for $d\ge2$ (degrees refer to the core). Therefore $\overline d-2\le C H_N/G$. Add at most $v/G$ components of the core to the edge excess, proving the bound.

For the support H above, this gives rank $O(lH_N/g)$. The number of vertices of degree at least three, plus one if the wire has smaller degree, plus the cycle roots, is at most $C l H_N/g$ by the degree sum and at most one possible leaf. The compressed graph therefore has at most $C l H_N/g$ vertices and chains, since compressing degree two preserves rank. Write r for its number of vertices.

Use the supremum bound (9) on all long chains $d>b$. For the short chains take a spanning forest by Kruskal's algorithm in increasing order of length and reserve the $L^1$ bound on its edges. Integrate leaves toward a root in each tree after taking all other suprema, choosing the wire as root of its tree if present. In particular no supremum cost from short tree edges remains. For $1\le u\le b$ the number of skipped short chains of length at most u is precisely the cycle rank of the compressed subgraph using chains of length at most u. Each of its cycles lifts to a cycle of length at most u times its own length, so its girth is at least $g/u$. With a sufficiently large constant in the hypothesis this is always much larger than $H_N$, in particular no loops or parallel pairs are present among the short chains. Its rank is at most $C r u H_N/g$. Consequently

$$
 \sum_{\text{skipped }d\le b}\log(b/d)
       \le \int_1^b C r u H_N/g\,\frac{du}{u}
       \le C r b H_N/g .
$$

Combining these estimates bounds the absolute contribution of the support by

$$
 \exp[-c l/b+C l H_N/g+C l b H_N^2/g^2].
$$

Here absorbing the exponential weight on all short chains costs only a constant per chain since $d/b\le1$.

The number of possible nonzero supports of length l is at most $\exp(C l H_N/g)$. Double each edge with the two orientations and pair incoming to outgoing arrows at each vertex by a cyclic permutation of its neighbours with no fixed point, except at the only possible leaf. This partitions the oriented edges into closed walks without immediate reversal except at that leaf. Every walk has length at least g. For a walk through the leaf cut there, so all interior steps are nonbacktracking. Divide each walk into nonbacktracking pieces of length at most $\lfloor(g-1)/2\rfloor$. The total number of pieces is at most $C l/g$. Each piece is determined by its two endpoints in the original wired graph since two distinct short simple paths with these endpoints would violate girth. The union of the unoriented edges of the pieces determines H. Counting ordered endpoint lists proves the assertion. Taking the hypothesis constant large and then summing in $l\ge g$ proves (8).

### Consequence for the conditional pair

Let $\Pi_{A,B}$ and $\Pi_B$ denote conditional projections on the indicated observations on the initial half slice at fixed Z, with $\mathcal D=\Pi_{A,B}-\Pi_B$ their projection difference. For any centered one-half function v of the later slice,

$$
                     \|\mathcal D v\|\le C\varepsilon \|v\|        \tag{10}
$$

when (8) holds and $\varepsilon\le1/2$. Indeed the likelihood of A given B and the later slice, divided by its likelihood given only B, differs from one by at most $2\varepsilon/(1-\varepsilon)$. Use conditional Cauchy with $v$ and average. All norms in this display are conditional at Z. There is no boundedness hypothesis on v or count of the joint estimator. The estimate applies to a later function with arbitrary dependence on the other half-history if its norm is measured in the corresponding independent tensor product.

By inserting $P_u$ on the first leg and using (5),

$$
 \|(\mathcal D\otimes I)k_t\|
           \le I_t(Z)^{1/2}+C\varepsilon\sqrt{\kappa_t},           \tag{11}
$$

provided the list has no atom at t. Here use the triangle inequality in the direct sum with weights $c_u$. In particular even retaining the *entire other half* cannot give the specified sparse graph a substantial extra contribution to a persistent joint mode after conditioning on B. Both-leg deletion is obtained by the same estimate with the roles interchanged. Alternatively, when both sectors consist entirely of the tested graph and no B, the projection of $k_u$ onto the pair of centered graph spaces has norm at most $C^2\varepsilon^2\sqrt{\kappa_u}$. Every individual contributing common half direction with temporal loss $\delta$ in (6) satisfies $\|\mathcal D v\|\le\sqrt\delta+C\varepsilon$ for unit v, with $\delta$ its average loss from the time list.

At a fixed physical size $N\le C_R a^{-3}$, $b\asymp\log(1/a)$. The choice $g\gg b\log(2N)$ with the indicated constant extinguishes the extra signal even for unbounded nonlinear estimators. In particular networks with short local branching but only long cycles and long routes between pins are covered. This argument does not remove a gauge-complete fine slice, whose elementary squares have length four. Nor can it ignore a large set of short cycles that supports an extended collective mode. Measurements such as short smeared coarse links can violate both the graph and pin hypotheses. The remaining estimate must address these degrees of freedom.

## 5. Microscopic persistence, with a telescoped energy instead of a bare norm

There is a stronger choice of representatives if disjoint time *pairs* may be used. This avoids inferring a native-scale rate from convergence at fixed times. Take a fixed smooth matched stress preparation or finite sum F, strictly inside the positive half, odd in the perpendicular reflection and neutral as above. Write $L_0=n/2$ in native units. For $r=ia$ on $[0,H]$, H fixed in physical units, let

$$
 W_i=\mathbb E[F\mid X_{-i},X_{L_0+i}],\qquad
 C_i=\mathbb E[F\mid X_{-i}] .
$$

Only in this section $X_k$ denotes the **complete** raw slice. Choose the large-period tail so $H$ and all insertions have fixed positive clearance from the second endpoint. The first conditional expectation equals projection on the full complement of the expanding open arc by the Markov property. These exterior observations decrease with i. Thus

$$
 \sum_{i=0}^{N_H-1}\|W_i-W_{i+1}\|^2
       =\|W_0\|^2-\|W_{N_H}\|^2,\qquad N_H=\lfloor H/a\rfloor .
                                                                    \tag{12}
$$

Under the [one-slice hypotheses](../one-slice.md) the two endpoint norms have physical limits $\|v\|^2$ and $\|e^{-H H_{\rm phys}}v\|^2$, where v is the stress vector of F. In fact $\sup_{0\le i\le N_H}\|W_i-C_i\|\to0$ in ordered limits. Translate the near cut to zero. The observation defining $W_i$ lies, as an *exterior projection of the translated insertion*, between the one-slice and antipodal predictions in norm. The one-slice comparison is uniform on compact placement intervals by the fixed padded endpoint Hilbert–Schmidt comparison of [one-slice](../one-slice.md#uniformity-over-placements). Pythagoras proves the assertion. This argument uses no estimate on the norm of the raw unprojected insertion.

Apply the fixed conditional interaction projection of §1 to $W_i$, denoting the result by $K_i$. Given Z it is the skew tensor of the **two times** $(-i,L_0+i)$ of each half. The two successive pairs are disjoint, and the same is true of any two different pairs on this interval. Let $K_i^0$ be the interaction projection of $C_i$. The unscaled comparison $\sup_i\|K_i-K_i^0\|\to0$ follows, and

$$
 \sum_{i=0}^{N_H-1}\|K_i-K_{i+1}\|^2
        \le \|W_0\|^2-\|W_{N_H}\|^2 .                             \tag{13}
$$

For the slit vector w approximate at each fixed L and H by a finite list F with $\|v-w\|\le\epsilon$; use the ordered limits before improving the list. The endpoint difference then has upper bound $C\log(2+H)/L+C\epsilon$ for $\epsilon\le1$ by (7). For fixed small H the sharper $CH/L+C\epsilon$ follows from the uniform $O(1/L)$ mean physical energy of w. Also the entire curve stays near its initial value, in the sense that $\|K_i-K_0\|^2\le\|W_i-W_0\|^2\le\|W_0\|^2-\|W_{N_H}\|^2$. No bound uniform in unbounded derivatives of $F_\epsilon$ is needed.

At each i condition on Z as before. Let $\kappa_i=\mathbb E(|K_i|^2\mid Z)$ and let $P_i$ project onto the centered half-functions on this pair of times. Define $P_i^0$ using only its first time. The elementary projections $P_i,P_{i+1}$ are related by the true joint marginal of the four times, obtained by chaining (3) around the circle and dividing by the original conditional trace. Equations (5)–(6) apply with those pair observations in place of single times. In particular

$$
 \begin{split}
 \operatorname{Tr} R_i(I-P_{i+1})&\le
                        \mathbb E(|K_i-K_{i+1}|^2\mid Z),\\
 \operatorname{Tr} R_i(I-P_i^0)&\le
                        \mathbb E(|K_i-K_i^0|^2\mid Z).
 \end{split}                                                     \tag{14}
$$

These are statements on the lifted full conditional half history. The first holds with the same bound also on the second slot. The two errors on the right, averaged over i uniform among the $N_H$ advances and Z in its actual law, are respectively at most

$$
 \frac{a}{H-a}\big[\|W_0\|^2-\|W_{N_H}\|^2\big]\quad\text{and}\quad
       \sup_i\|W_i-C_i\|^2 .                                     \tag{15}
$$

The second is only $o(1)$ and must not be divided by a.

There is a direct simultaneous-selection consequence without assuming that either cap is invariant under the other projection. For $\kappa_i>0$ the density $R_i/\kappa_i$ has norm at most $1/2$. Weight $(i,Z)$ by $\kappa_i$ and normalize. If the total mean weight stays above $\kappa>0$, divide the two right sides of (15) by $\kappa$. For any chosen positive tolerances $\delta_1,\delta_2$ the fraction of this probability on which the average trace of

$$
         (I-P_{i+1})/\delta_1+(I-P_i^0)/\delta_2
$$

in $R_i/\kappa_i$ exceeds one is at most the sum of those two divided errors with their respective tolerances. Off that fraction two orthogonal unit vectors in the initial pair space can be chosen with individual losses at most $3\delta_1,3\delta_2$ in the two tests. Indeed the restriction of the sum of forms to that space must have spectral subspace below 3 of dimension at least two by the norm bound $1/2$. A real skew kernel can alternatively be decomposed into its orthogonal real skew pairs, so one contributing pair attains a sum of the two vector costs at most two. Complex packets may be split into their real and imaginary parts before using this last observation. Both tests can include additional prescribed shifts by adding the corresponding positive forms as in (5).

For fixed H and approximation tolerance of order $1/L$ or less, one may therefore extract pairs carrying a nonzero fraction of the original interaction weight with native step loss $O_\kappa(a/L)$, and simultaneously with $o(1)$ loss to the near single slice on that extraction. Use a sufficiently large constant in the first tolerance and take the second tolerance tending to zero more slowly than its bound. This is stronger than testing the individual time spectra. A mode may use the far slice to attain the $O(a/L)$ precision even when its norm on the far remainder tends to zero.

### Actual product heat on both cuts

At each i heat the private spatial bonds on both cuts of the first half, holding Z and every other link raw. Use the exact independent Gamma channel from [independent heat](../independent-heat.md). For any centered unit mode u of that pair with fixed Z, its best estimate at the adjacent pair of times is untouched by this heat. Conditional least squares and [touching-halves (3)](touching-halves.md) give

$$
 2(m_h-1)s_h\,\mathbb E_{\nu|Z}\sum_e|\nabla_e T u|^2
       \le \mathbb E_{\nu|Z}\operatorname{Var}_{\rm heat}(u)
       \le \|(I-P_{i+1})u\|^2 .                                  \tag{16}
$$

Here $m_h=\lceil K_0 b\rceil$, $s_h=c_0/b^2$, and the heat acts on every selected coordinate independently after the actual latent draw. The same proof applies with the full interaction as a vector-valued input. Thus both selected directions have *summed* squared smoothed gradients $O_\kappa(ba/L)$ with no spatial-volume factor or exceptional clocks. Equation (11) also applies with (14) and the graph on the time pair, wiring every vertex pinned by its retained data. These estimates leave the variation along the remaining dense, gauge-invariant directions uncontrolled.

## 6. Exactly which near-bridge innovations a long code can use

This section concerns the two ends of each *spatial-normal* bridge. Use the same walls Z, half length $H_0=n/2$ native steps and a width $1\le d<H_0/2$. Let N and F denote the near and far end strips on one half, including their end cuts at d and $H_0-d$. In this section N is a strip, not a count. The ordinary endpoint wall marginal is essential. For the physical transfer in this spatial direction with Markov kernels $p_j$ and traces $e^{g(j)}$, put $\Phi(j)=\mathbb E_n\log p_j(X_0,X_j)$ in that orientation. Then

$$
 I(N;F\mid Z)=\Phi(H_0-2d)-2\Phi(H_0-d)+\Phi(H_0).              \tag{17}
$$

In fact the conditional likelihood relative to the product of the two strip marginals is

$$
 \frac{p_{H_0-2d}(X_d,X_{H_0-d})p_{H_0}(X_0,X_{H_0})}
      {p_{H_0-d}(X_0,X_{H_0-d})p_{H_0-d}(X_d,X_{H_0})}.
$$

The path factors of the two strips cancel. The formula includes all local gauges. The final bridge holonomy may be retained in the central unobserved interval. The differentiated conditioning-slope argument credited to Magicalliuning in [stopped-purity §2](../stopped-purity.md), or conditional entropy directly on the ordered bridge, gives convexity and monotonicity of $\Phi$ and
$\Phi(j)-\Phi(n-j)\le g(2j)-g(n)$ for $j\le n/2$. When $d\le (1/4-\epsilon)n$ this bounds (17) by $C_\epsilon(d/n)g(j_0)$ for an integer $j_0$ comparable to n. For example take $m=\lfloor(H_0-2d)/2\rfloor$ and use the slope at $H_0-2d$ bounded by $g(2m)/(H_0-2d-m)$. The [power saving](../diagonal-pressure.md) gives, with fixed reference units, $O_\epsilon(D R^{2-\alpha})$ on the mesh upper limits for physical width $D=ad$. For bounded native d the actual bound tends to zero already at fixed R. This does not imply a bound tending to zero at fixed *physical* D as the transverse volume grows.

Use the actual Gaussian bridge augmentation of [thermal-closure](../thermal-closure.md) in this orientation. In N subtract the true conditional backward drift with the far wall prescribed, in a frame transported from the near wall. Given Z the resulting innovations $\xi$ are independent Brownian motions on the tangential bonds, continued for d steps. This follows stepwise from the heat bridge conditional law and the deterministic quadratic variation. Gauge frames can be chosen by temporal gauge in this spatial direction rooted at the near wall throughout the strip; the remaining holonomy is not frozen. The array can be defined measurably from the strip with its normal transports, prescribed endpoints and independent Gaussian bridges. These extra bridges do not use F. Consequently $I(\xi;F\mid Z)\le I(N;F\mid Z)$. Translation along any of the three tangential directions preserves the joint law of Z, the innovations and the far strip. It is the averaged law that is invariant, not a bridge at an arbitrary imposed Z.

For a deterministic subset A of M tangential sites take all innovations on their three outgoing tangential bonds, throughout N. The sites can form a disconnected set. Then

$$
 I(\xi_A;F\mid Z)\le\frac{M}{n^3} I(N;F\mid Z).                 \tag{18}
$$

Indeed order the sites once. Independence conditional on Z and the chain rule imply

$$
 I(\xi_A;F\mid Z)
 \le\sum_{j\in A} I(\xi_j;F\mid Z,\xi_{<j}).
$$

For each j adding earlier independent variables to the second argument can only increase the conditional information. Sum over the $n^3$ tangential translates, each site being counted M times, and use stationarity. This works also for a deterministic list of possibly different sets with overlap bounded by a fixed multiplicity, where one retains the summed bound instead of the averaged equality. No claim is made for an adaptive set targeting a high-risk part of the current wall.

In particular, for $M a^3$ fixed the bound is $O_\epsilon((M a^3)D R^{-1-\alpha})$. Every fixed-width tangential patch works even for $D$ comparable to R within the clearance, by the positive $\alpha$. For a whole initial temporal layer of tangential sites $M=n^2$, hence (18) tends to zero already in the mesh limit at fixed R. The same holds for any vanishing physical fraction at fixed R. This is a statement on the **driving innovations**, which can differ substantially from the corresponding raw links because of the drift of the spatial bridge.

### All nonlinear functions, also with the other half known

Let K be centered in the first private history given Z and the other private history. Write $\Pi_F$ for projection onto the first far strip with these same common variables known, and $\Pi_A$ for projection onto its near innovation array $\xi_A$ with the common variables known. For $|K|\le B$,

$$
    \|\Pi_A K\|_2
       \le \|(I-\Pi_F)K\|_2+
          B\sqrt{2(M/n^3) I(N;F\mid Z)} .                        \tag{19}
$$

Apply contraction to the residual. The far projection is bounded by B and centered. Apply conditional Pinsker to its mean with and without $\xi_A$. The independent second half costs no extra mutual information when included in both sigma-fields. This proof includes all orders of dependence on the selected innovations. For a general fixed stress packet first approximate it by bounded projected preparations with positive padding in the same Hilbert norm. The interaction projection sends each such bounded approximant to one of bound at most four times the original bound. Replace K in the second term by this approximation before increasing the accuracy, at a cost at most its norm error. The order of limits is important if the packet depends on a small mass.

If the enlargement of the second half by a first-half strip annihilates the corresponding *one-leg* interaction residual, that means exactly that the first far test in (19) has small error. Indeed conditioned on Z the first-half and second-half projections commute. After first centering in the second half, adding first-strip data to the complete second half simply projects the residual K in its first tensor slot. Thus a persistent interaction reproduced from both ends of a conditional bridge must escape every localized innovation subspace of the size in (18), even with the whole other half given. If only a simultaneous enlargement in both tensor slots is known, the remaining product of the two missed projections can vanish even though neither separate projection has small error. Under that weaker premise (19) cannot be used to assert the separate conclusion.

The conditional information idea and the distinction between first-chaos budgets and wall modulation came from the lead Codex analysis. The fraction in (18) exploits temporal and spatial stationarity after averaging the true walls. A mere unconditional Bessel bound for a family of translated coefficients does not imply the corresponding bound conditional on Z. For example multiplying a common scalar mode by separate independent centered signs supplied by Z makes the readings orthogonal without adding any conditional rank. The independent coordinates used in (18) avoid this problem for their deterministic localized sigma-fields.

## Scope and limitations

The finite conditional results are (1)–(6), the skew-pair constraint, (8)–(11), the wired graph restriction, (12)–(16), the averaged native temporal loss on nested pairs, and (17)–(19), the information bound on arbitrary nonlinear functions of deterministic subsets of the conditional driving innovations. These do not imply a positive physical mass. Neither the unconditioned wall-free single-time approximation nor the temporal persistence estimate can be used to divide the single-slice approximation error by a native step. The calculations have not been independently reviewed.

The unresolved step is to bound the actual joint prediction through the interacting raw fields rather than the independent input coordinates. The conditional drift can carry information from other links. A raw observation dictionary could be low rank at fixed Z but acquire many distinct translates through the common wall data. Neither the conditioned temporal-pair bound nor graph erasure eliminates short cycles or such modulation.

For comparison, if an interaction is approximated separately by both end strips given Z, any intermediate full spatial wall in that half screens the strips by (3). Project the near approximant onto the far strip, factoring this conditional expectation through the intermediate wall, to see that the interaction must itself be predictable there up to the two approximation errors. For a macroscopic central wall, the unconditioned information with the two end regions together is bounded by the fixed-fraction thermal trace cost of order $R^{3-\alpha}$ using the two enclosing sections and the Markov property. A chain reveal of order $R^3$ tangentially translated compact raw readings therefore has small *mean conditional* information gain per reading after earlier observations are supplied. This is not a bound on the prediction from those earlier observations. Controlling the remaining dependence on arbitrarily sparse, distant tangential pins remains open in this derivation. The alternative short-arc charge comparison cannot assume that the norm of the shorter two-cut predictor is bounded above by the ordinary antipodal norm, since the elementary ordering goes the other way.
