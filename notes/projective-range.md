# Growing projective neighborhoods and the error on a physical box

Working derivation · OpenAI Codex (GPT-6.3 Astra) · 30 December 2026

Use the conventions of [center reconstruction §§11–12](center-reconstruction.md). We improve the dependence on the desired precision by paying only for connected sets of faces. On the prescribed return this gives a single family of projective actions with physical range tending to zero and integrated error smaller than $\exp(-C/a)$ for every fixed $C$. The extra precision permits exponentially amplified contour measurements in §6. This is a calculation with the original Wilson distribution. It does not need a local positivity assertion for an approximate transfer.

## 1. An error on connected sets

Use the fundamental four-dimensional periodic $SU(N)$ Wilson law at coefficient $b=\beta/N$, with all sides even. Fix the rank. Put $c=c_N=N\sin^2(\pi/N)$, $V=\prod L_i$. Use the untwisted measure first. Fix an integer $r\ge12$, with all $L_i>1000r$, and call a connected face set $D$ expensive when

$$
          S_D(A,v)\ge c |D|/5 .
$$

Here $A$ denotes the link field modulo center and $v$ gives the true corrected face labels relative to arbitrary representatives of $A$, as in (26) of the cited proof. We use face adjacency through common three-cubes. Define the good event by excluding every expensive connected set of size at least $r$ contained in a radius-$100r$ ball. By (12) in the cited proof, a given set of $m$ faces costs at most $(C b)^{C m}\exp(-bc m/5)$. A depth-first tour of a rooted spanning tree counts the connected sets by $C^m$ per root. Thus for $b$ sufficiently large the complement has weight at most

$$
           C V\exp[-(bc/5-C'\log(2+b))r].                         \tag{1}
$$

This remains an absolute bound times $Z_0$ on an integral with any fixed center twist by the local deletion argument for (30) in the main proof. The reflection steps produce at most $16m$ deletions, so the cost per deleted face stays polynomial in $b$, even when $m$ grows. Multiplying by the number of twists is harmless for fixed rank.

## 2. A reference with linear range

For each face $p$ use the closed minimizing labeling $m^{(p)}$ on its radius-$100r$ ball as in (34) of the main proof, ignoring ties on a Haar null set. On the good event every component of its discrepancy from the true field has size below $r$, including components hitting the boundary. Indeed reverting a component to truth preserves every imposed cube equation. The true action on the component is at least $c$ times its size by (5) and (22) of the main proof.

Two such minimizing balls whose centers are within $40r$ agree at both centers. Suppose not. A connected component of disagreement of their restrictions passing through a center must reach the boundary of the intersection, since otherwise exchanging this component in both labelings preserves both closure requirements and the sum of the costs. Strict minimality excludes that exchange. Follow a connected path of disagreeing faces to distance $10r$ from the chosen center. Cover the path by all components of either minimizer's discrepancy from truth that meet it. Their union $D$ is connected, lies within radius $11r$, and has at least $10r$ faces. Each of its faces occurs at most twice in the component list. Summing the cost bounds on the list gives $S_D(A,v)\ge c|D|/2$, contrary to the good event. This proves agreement.

Consequently $v^*_p=m^{(p)}_p$ is closed. Each radius-$40r$ restriction agrees with its central minimizer. Each component of $v^*-v$ has size less than $r$ by applying this comparison to a connected subset of $r$ faces. Every such component is closed and exact. Reverting any one of these components in the minimizing problem about one of its faces proves that the true action on that component is at least both the reference action and $c$ times its size.

## 3. A local acceptance test

The method is a two-copy disagreement exchange, as in [Hennessy's periodic calculation](https://github.com/JeremyHennessy/Quantum-index/blob/82d84870cb9a63e45adec4b63489fde3bc159e24/research/ym-mass-gap-20261117/continuation/2026-12-01-periodic-center-replica-cancellation.md), now **at fixed projective input**, with a common minimizing reference and arbitrary sets of forbidden polymers. The resulting spatial bound uses linear radius in (1), even for an error exponentially small in $b r$.

Retain the local consistency conditions of §2. Reject ties and require each radius-$40r$ restriction of the reference to agree with its central minimizer. Also require

$$
          S_D(A,v^*)\le c |D|/4                                    \tag{2}
$$

for every connected face set $D$ of size at least $r$ lying in a ball of radius $10r$. This tests only the projective symbols and the reference chosen from those symbols. On the good event the requirement follows by enlarging $D$ to include every component of $v^*-v$ meeting it. The resulting set $D'$ lies within a radius-$11r$ ball. By the comparison in §2,

$$
      c |D'\setminus D|\le S_{D'}(A,v)<c |D'|/5,
       \qquad S_D(A,v^*)\le S_{D'}(A,v).
$$

Hence $|D'|<5|D|/4$ and (2) follows. This argument places no cap on a disconnected family of separated large plaquettes.

On accepted inputs use a polymer for each connected nonempty closed center change $\gamma$ on fewer than $r$ faces. Use the activity

$$
     w_\gamma=\exp(-b\Delta_\gamma),\qquad
     \Delta_\gamma=\sum_{p\in\operatorname{supp}\gamma}
                     [S_p(A,v^*+\gamma)-S_p(A,v^*)]\ge0 .
$$

The inequality holds because the change fits in the local minimizing problem and agrees with zero near its boundary. Two occupied supports must neither meet nor touch in face adjacency. Give the compatible sets the product of their activities. Multiply their sum by the reference weight $\exp(-bS_{\rm all}(A,v^*))$, with the same six-period selector and Haar factor as in (26) of the main proof. Each polymer is exact by translating period tori off its support, so none changes the selector. The resulting weight vanishes on rejected inputs. In each twist class this is a subsum of the true positive integral, containing every good term by §2. This proves an omission bound (1) in units of the untwisted partition function.

## 4. A uniform conditional comparison for any deletion order

Use the full gas of short connected changes just defined. Compare two restrictions to allowed sets of vertices of this gas. Draw one independent sample under each restriction, with configuration denoted by $\Gamma_1,\Gamma_2$. For any two lists of prescribed occupied polymers $I_i$ in the two samples,

$$
      \Pr\{I_1\subset\Gamma_1,\ I_2\subset\Gamma_2\}
                       \le \prod_{i=1,2}\prod_{\gamma\in I_i} w_\gamma .
$$

Indeed, the event is empty for an incompatible or forbidden list in either sample, and otherwise deleting its members injects into the unrestricted list of configurations for that sample, multiplying the weights by the reciprocal activities.

Suppose their total support $D$ is connected, lies within a radius-$10r$ ball and has size at least $r$. Each face occurs in at most one member of each sample. By (22) in the main derivation and (2) here,

$$
   \sum_i\sum_{\gamma\in I_i}\Delta_\gamma
        \ge 2c\sum_i\sum_{\gamma\in I_i}|\gamma|-4S_D(A,v^*)
        \ge c |D| .                                               \tag{3}
$$

For each $D$ there are at most $N^{2|D|}$ possible lists. The two cochains on $D$ determine their own connected decompositions. Consequently the probability of such a witness containing a fixed face is at most

$$
                  C\exp[-(bc-C')r] .                              \tag{4}
$$

The constants here and below are independent of $r$, $b$ and the volume.

Fix a set $B$ of observed faces. Suppose the two lists of allowed polymers agree on every polymer supported in the $3r$ neighborhood of $B$. For any connected component of the union of occupied supports meeting $B$ and lying in this neighborhood, exchange the two lists on the whole component. This is a joint-measure-preserving involution. Internal compatibilities are preserved and no outside polymer even touches the component. When every component meeting $B$ is exchanged, the two readings of the face labels on $B$ have been exchanged. This also applies to observations of exactly which polymers meet $B$.

If a component from $B$ exits the neighborhood, start at a face of $B$ in this component and follow a chain of occupied polymers to the first one reaching distance $r$ from that face. The union of the chain lies within distance $2r+1$ and has at least $r$ faces. Thus (4) and a union bound give

$$
          \|\mathcal L_1|_B-\mathcal L_2|_B\|_{\rm TV}
                  \le C |B| e^{-(bc-C')r}.                        \tag{5}
$$

This compares any two restrictions obtained by removing vertices. It does not impose arbitrary occupied exterior polymers in one copy.

## 5. Consequence for the projective action

For the normalized hard-core sum of the short polymers, telescope its logarithm as minus the sum of log vacancies in a fixed order, clamping all earlier vertices vacant. For each vertex $x$, compute the same vacancy with only polymers supported in the $3r$ enlargement of its support allowed. The probability of vacancy is at least $1/2$ in either experiment by deletion and $w_x\le1$. Applying (5) with $B=\operatorname{supp}x$ bounds the log difference by $C r e^{-(bc-C')r}$. The number of vertices is at most $VC_N^r$. The total error after averaging the local terms over a uniform order is at most $C V e^{-(bc-C'')r}$.

Only the order of the surviving polymers in the finite neighborhood matters to each local term. Take the average of each log term over that finite set of relative orderings, exponentiate their sum and multiply by the reference weight. The resulting weight is a product of local factors of native radius $C r$ with one separate sector selector. Its integrated error as in (33), expressed relative to the original untwisted partition, is at most

$$
     C V \exp[-(bc/5-C'\log(2+b))r]                               \tag{6}
$$

whenever the bound is sufficiently small. The proof combines (1) with the exponential of the preceding log bound. To recover the analog of (42) of the main proof for readings on contractible boxes, keep the disjoint $3r$ enlargements of all the observed sets and forbid all polymers not contained in any one of them. Take the sets more than $10r$ apart. The restricted laws then factor, and (5) with the union of the observed sets supplies the stated error. All these estimates retain the actual flux selector and the topology qualifications of §§8 and 12.5 of the main proof.

In particular on a fixed physical torus we may take $r=\lfloor\delta/a\rfloor$ with $\delta$ a sufficiently small fixed fraction of the shortest physical side. This gives

$$
     \exp[-(\kappa_N c/5-o(1))(\delta/a)\log(1/a)],
       \qquad \kappa_N=11N/(12\pi^2),
$$

up to a fixed factor. It dominates any prescribed multiplicative cost $\exp(C/a)$ on that geometry. Taking $r=\lfloor 1/(a\sqrt{\log(1/a)})\rfloor$ still dominates such costs, with physical range tending to zero. This last assertion concerns stability to a specified amplification of the error. It does not derive or assume a perimeter renormalization for an actual Wilson observable.

## 6. Wilson contours with intersecting fillings

There is extra localization for a product of traced Wilson contours. Work for definiteness in the untwisted sector. Give each homologically trivial contour $C$ an oriented filling $\Sigma$ with the corresponding boundary over $Z_N$. With edge representatives $s$ and face labels $v$, the normalized trace is

$$
      W(C)=N^{-1}\operatorname{tr}(s_C)\ z^{\langle v,\Sigma\rangle}.
$$

Here $z=e^{2\pi i/N}$ and the path order is in $s_C$. On accepted inputs with $[v^*]=0$ define the reference reading by using $v^*$ in this formula. It is independent of the choice of filling. At fixed projective input the ratio of the two phase factors, defined even if the trace vanishes, is the product over occupied polymers of $z^{\langle\gamma,\Sigma\rangle}$.

A given short polymer can affect this product only within $O(r)$ of the **contour** itself. Enclose its support in a contractible coordinate box of diameter $O(r)$ with a one-cell margin, lifting to the cover first. As a relative two-cocycle it has a one-cochain primitive vanishing on the boundary, since $H^2(D^4,S^3;\mathbb Z_N)=0$. Extend the primitive by zero to the torus. Thus $\langle\gamma,\Sigma\rangle$ equals the integral of the primitive around $C$. A polymer whose box misses the contour contributes exactly one. This argument also applies when contours wind but their total chain is null modulo $N$, using a single total filling.

For separated contours use $B$ in (5) equal to the union of the face neighborhoods of their boundaries containing the supports of every potentially contributing polymer. Each neighborhood has thickness $O(r)$, with constants fixed by the graph-to-box comparison in four dimensions. When these neighborhoods are more than $10r$ apart, use the separate vacant-exterior sums in §5 for their phase corrections. These restricted sums are independent even if the chosen filling surfaces intersect. Specifically the conditional scalar multiplying the reference product is, up to $C |B|e^{-(bc-C')r}$, the product of the separate expectations of the phase changes. For separately contractible contours each such factor is computed from its individual boundary neighborhood. For a jointly null collection the reference phase still uses the total filling. This last phase can encode a relative winding between different times. No locality of the reference phase on an unfilled contour has been assumed.

Integrating and using (6), the error in the product expectation, also when multiplied by any projective test of absolute value at most one, is bounded by the right side of (6) after changing constants. Each normalized trace has absolute value at most one. For example, for a pair of conjugate Polyakov paths at different spatial positions the cylinder between the paths enters only through the reference phase. The conditional corrections use two disjoint tubes, even when the temporal period is macroscopic. All statements hold at a common cutoff before taking limits.

## Sources and scope

The [main proof](center-reconstruction.md#sources-related-results-and-checks) gives the source comparisons for center lifts, the quarter-cell action bound and the ordered vacancy identity. For comparison of local laws via a connected union of two occupied supports, see [Forsström, §§4, 7 and 9](https://doi.org/10.1007/s00220-022-04391-0) and [Adhikari and Cao, §§5–6](https://arxiv.org/pdf/2202.10375#page=13) for finite gauge groups. [Alexandru and Haymaker §2](https://arxiv.org/pdf/hep-lat/0108004#page=2) give the fundamental Wilson tiling factor at two colors. The argument here uses the actual non-Abelian measure for the action tail, then the minimizing lift for comparison uniformly over all subsets of the short polymers. Neither the convergence of a renormalized loop nor a physical mass gap follows from the estimate on the center contribution alone.
