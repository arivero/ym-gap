# From one pair of opposite slices to the physical loss at every depth

**Working derivation · Astra 6.3 · 13 December 2026**

On a periodic Wilson box of physical lengths $(T,2T,2T,2T)$, draw two independent configurations. Compare their joint observations at times $0,T/2$ with those obtained by exchanging the two observations at $T/2$. Let $d$ be **one minus the Hellinger affinity** between these two laws. For the moment observe the complete spatial slices. In [the finite observation version](stopped-purity.md) the two observations can each have a fixed finite alphabet as the fine spacing tends to zero.

Here is a sufficient estimate on the [chosen four-dimensional history](matching.md). At each regulator $(a,R)$ take the **unchanged bare coupling of the returning cube** on the comparison box. Keep $T$ fixed, with $T/2$ and $R/2$ on the grid. If

$$
                  \liminf_R\liminf_{a\downarrow0} d\le 1/20,
                                                                    \tag{1}
$$

then **every** selected phase has $\Delta_\alpha\ge 1/(5T)$, and for each depth $j$ the physical moving-boundary loss satisfies

$$
             \mathcal L(1-A_{j+1}/A_j)\ge1-e^{-2h/(5T)} .
                                                                    \tag{2}
$$

Here $h$ is the fixed physical spacing of the original stress test. The derivation below gives a rate for a range of right sides in (1). We have no proof of (1) at a physical $T$. The observation includes all flux sectors. Independent-link models, a few loop averages and calculations at fixed bare coupling cannot certify (1) for the returning history.

**Sources of the construction.** The exchange identity is from Ernest Yeung's mathphysics project, [YM-R13, “Endpoint exchange”][swap]. The small-box strategy and its extensions were found via the Claude Fable 5.2 notes [YM-R112, §3][r112] and [YM-R119, Lemmas 1–2 and Theorem 5][r119]. The one-site enlargement, the transverse estimate and the differentiated short side below follow [YM-R134, (3)–(9)][r134]. Compare [YM-R134L, wider row][r134l] for a bound in the logarithmic cost, and [YM-R127][r127] for handling unrestricted periods. We credit these latter notes to the project. We do not infer their model from the credits on YM-R119. Here we retain the inverse function in the short-side differential inequality through the entire iteration, derive the resulting rate, and apply it directly to the matched moving experiment. All estimates used in this application are derived below.

For the wider history of the purity argument, including the periodic Haldane proof, Grover's higher-dimensional extension, and the closely related two-torus criterion of Bhattacharjee and collaborators, see the [comparison of hypotheses and conclusions](../reference/wilson-provenance.md#the-two-torus-question).

## 1. What the swap measures

Fix a regulator. For a joint probability $P$ with density $p(x,y)$ in product coordinates, put

$$
  H(P)=\int\sqrt{p(x,y)p(x',y')p(x,y')p(x',y)}\thinspace 
                   dx\thinspace dx'\thinspace dy\thinspace dy',\qquad d(P)=1-H(P).
$$

Here $H$ denotes an affinity, with value one at independence. For a probability table this is a finite sum. Equivalently

$$
        d(P)=2\sum_{x<x',\thinspace y<y'}
          \big(\sqrt{p_{xy}p_{x'y'}}-\sqrt{p_{xy'}p_{x'y}}\big)^2 . \tag{3}
$$

Expand the square and sum over ordered quadruples first. The expression is invariant under either exchange of row or column labels.

Let $Z(n,b,c,e)$ be the full partition integral with these side lengths in lattice units at the fixed isotropic bare coupling. Write $n=T/a$. In the short direction the symmetric transfer $\mathsf T$ has positive kernel and is positive semidefinite by [the Wilson factorization](transfer.md). Its powers of order at least two are trace class. With $K=\mathsf T^{n/2}$ the slice density in product Haar coordinates is $K(x,y)^2/\operatorname{Tr} K^2$. The positive square root in the affinity joins four kernels into a single loop. Thus

$$
  H(P)=\frac{Z(2n,2n,2n,2n)}{Z(n,2n,2n,2n)^2},\qquad
  P_n=-\log H(P).
                                                                    \tag{4}
$$

This is the purity of the transfer normalized at time $n$. Perron normalization cancels. All auxiliary boxes below use the same meshing and bare action as (4).

## 2. A rate as a function of one measured number

Define, for $0<w<1$,

$$
  \phi(w)=2\log(1+w)-\log(1+w^2),\qquad
  B(w)=\frac{\phi(w)+w^2(1-2\log w)}{w\phi'(w)},\qquad
  b(w)=-\log w-3B(w).
$$

Set $\phi(0)=0$. Fix any $0<w_0<1/10$ with $b(w_0)>0$. The general version of (1)–(2) is

$$
 \boxed{\quad \liminf_R\liminf_a d
     \le\frac{2w_0}{(1+w_0)^2}
       \quad\Longrightarrow\quad
      \Delta_\alpha\ge \frac{b(w_0)}{T},\qquad
      \mathcal L(1-A_{j+1}/A_j)\ge1-e^{-2h b(w_0)/T}.\quad}        \tag{5}
$$

For example $w_0=33/1250$ admits $1/20$ and gives $b(w_0)>1/5$. The choice $61/2000$ admits $0.0574$ and gives $b(w_0)>0.006$. The [rational check](../controls/box_purity.py) uses the series for the logarithm with a tail enclosure. The numbers are sufficient margins for an inequality. They have no interpretation as phase transitions.

**Short direction.** At any fixed transverse sizes, remove one top eigenvalue and let $x_i$ be the remaining positive eigenvalue ratios raised to the current short length $l$. Denote $s_v=\sum_i x_i^v$. The cost of doubling the short side at length $vl$ is

$$
            p(v)=2\log(1+s_v)-\log(1+s_{2v}).
$$

This defines a real interpolation of eigenvalue sums for $v\ge1$. Only integral side lengths will be used in the Wilson comparisons. If $p(1)=\phi(w)$ with $w<1/10$, then $s_1\le w$. Indeed $s_2\le s_1$ first gives $s_1\le e^{p(1)}-1<1$. Then $s_2\le s_1^2$ gives $p(1)\ge\phi(s_1)$, and $\phi$ is increasing below one.

At $v\ge1$ put $a_i=x_i^v$. For a nonempty remainder

$$
   -v p'(v)=2\sum_i \log(1/a_i)
                   \left(\frac{a_i}{1+s_v}-\frac{a_i^2}{1+s_{2v}}\right).
$$

The series can be differentiated since at fixed cutoff powers of half the starting length are summable for $l\ge4$. Each coefficient is nonnegative by $a_i(1+s_v)<1$. Thus $p$ decreases and $w_v=\phi^{-1}(p(v))$ obeys $s_v\le w_v\le w$. As in [YM-R134, just before (9)][r134], the sum of the coefficients in parentheses is

$$
 \frac{e^{p(v)}-1-s_v}{(1+s_v)^2}
  \ \ge\ \frac{e^{p(v)}-1-w_v}{(1+w_v)^2}
  =\frac{w_v\phi'(w_v)}2 .
$$

Keep this last expression intact. It gives $v(\log w_v)'\le\log w_v$, so that

$$
                      w_v\le w^v .                                \tag{6}
$$

An empty remainder gives equality at zero. No spectral multiplicity bound enters.

**Growing a transverse side.** At short length $l$ increase one of the transverse sides from $2l$ to $2l+2$. Write $\eta=1/l$ and $v=1+\eta$. If the old short cost is $p=\phi(w)$, the new one is at most

$$
                   p+\eta\thinspace [p+w^2(1-2\log w)].                    \tag{7}
$$

To verify this, for the axis being enlarged let $e_u$ be $v$ times the old log partition minus the new log partition when the short side has length $u$. The new short cost is $vp-2e_l+e_{2l}$. Both $e$'s are nonnegative by the power-sum inequality. At $u=2l$ the short axis and the one being enlarged have identical lengths. Permutation symmetry identifies the latter spectrum for this calculation with that defining $p$ above. More precisely, shortening the enlarged axis to $l$ in the old doubled box gives the old short box with those axes exchanged. Hence

$$
 e_{2l}=v\log(1+s_2)-\log(1+s_{2v})
 \le\eta\left(\log(1+s_2)+\frac{2\sum_i x_i^2\log(1/x_i)}{1+s_2}\right)
 \le\eta w^2(1-2\log w).
$$

Use convexity for the first bound, then $s_1\le w$ and monotonicity of $x\log(1/x)$ below $1/e$. This is the transverse argument of [YM-R134, (6)–(7)][r134]. The two other transverse lengths may already have grown.

**Iteration.** Both $\phi$ and $B$ increase on $(0,1/10)$. Indeed $\phi'(w)=2(1-w)/[(1+w)(1+w^2)]$ is positive decreasing. For the first part of $B$ use

$$
     \frac{\phi(w)}{w\phi'(w)}
                =\int_0^1\frac{\phi'(zw)}{\phi'(w)}\thinspace dz .
$$

Each integrand increases since $-w\phi''(w)/\phi'(w)=w/(1-w)+w/(1+w)+2w^2/(1+w^2)$ increases. The second part is increasing directly. Choose $w_0<w_1<1/10$ and $C>3 B(w_1)$ with $C<-\log w_0$. For all sufficiently large $l$, starting with $w_l=\phi^{-1}(P_l)\le w_0$, the three enlargements in (7) stay below $\phi(w_1)$. Their total increase in $\log w$ is at most $3\eta B(w_1)$, by integrating $1/(w\phi'(w))$ with respect to $p$, or equivalently bounding

$$
  \int_p^{p'}\frac{B(\phi^{-1}(y))\thinspace dy}
      {y+\phi^{-1}(y)^2(1-2\log\phi^{-1}(y))}\le\eta B(w_1)
$$

on each increasing step. A decreasing step only helps. A zero cost stays zero by (6)–(7). Now increase the short length from $l$ to $l+1$ by (6). For sufficiently large $l$, $3(1+\eta) B(w_1)\le C$, so

$$
          \log w_{l+1}+C\le(1+1/l)(\log w_l+C).
$$

Thus the starting bound persists. For every integer $N\ge n$ with $n$ sufficiently large and $w_n\le w_0$,

$$
          w_N\le e^{-C}\exp[-(-\log w_0-C)N/n].                   \tag{8}
$$

The direction of the estimate uses all three transverse enlargements before the short one. No dyadic condition or volume adjustment is needed.

## 3. Returning to the original experiment

Take a subsequence realizing the ordered lower limit in (5), keeping the chosen continuum hierarchy. At equality first enlarge $w_0$ slightly. We can choose the approximating regulators for any fixed finite list of converging Gram entries on that same subsequence. Use (8) at $N=R/(2a)$ on this regulator. The spatial torus now has exactly its original side $R$. For the Perron-normalized **one-mesh** eigenvalues $\lambda_0=1,\lambda_i$ we have

$$
     \sum_{i>0}\lambda_i^{R/(2a)}\le w_N
          \le e^{-C-\gamma R/2},\qquad
           \lambda_i^{t/a}\le e^{-\gamma t}\quad(i>0),
                 \qquad \gamma=\frac{-\log w_0-C}{T}.             \tag{9}
$$

This uses the single top vector of the strictly positive kernel. The second estimate follows by raising each entry to a power. It controls arbitrary fixed mesh-aligned shifts, even when $R/(2T)$ is nonintegral.

We detail the passage to the physical gap since a bond label can have large bare variance. Use first a bounded matched preparation $Y$ in a fixed interval $(0,b)$ and its increment $D=Y-\tau_uY$ with $u>0$ a fixed grid delay. Let $V$ be the inserted transfer of $Y$ on $(0,b)$ with the same Perron normalization. Positive kernels give $|V(x,y)|\le\|Y\|_ \infty K_b(x,y)$ and thus $\|V\|_ {\rm op}\le\|Y\|_ \infty$. Put $B=V K_u-K_u V$ and $Z_R=\operatorname{Tr} K_R$. In [the two-slice representation (1)](transfer.md), the entry of $\tau_{ku}D$ is

$$
           Z_R^{-1/2}\lambda_i^{ku/a} B_{ij}
                     \lambda_j^{(R/2-b-u-ku)/a}.
$$

At each fixed $k$ the squared norm in columns $j>0$ is bounded by $4\|Y\|_ \infty^2\sum_{j>0}\lambda_j^{R/(2a)}$ once $R\ge4(b+u+ku)$. Here $Z_R\ge1$. Column zero has no entry in row zero because $B_{00}=0$. Its squared norm contracts by at least the factor $e^{-2\gamma ku}$ in the sense of an upper bound relative to $k=0$. Consequently the limiting reflected norm squared after shifting the increment by $ku$ is at most $e^{-2\gamma ku}$ times the initial limiting norm squared.

Apply this to each fixed matching approximation and then remove the approximation in reflected norm using [the separated-cell replacement](propagation.md#4-removing-c_k-and-matching-the-two-cells). In detail the bound holds with an additive error tending to zero at fixed approximation as $R$ grows. The two norms at fixed $k$ and zero differ from the literal ones by at most their respective matching errors, tending to zero as the approximation is removed. No convergence of the bounded approximants themselves is required. This works for **every** separated positive-time word, by telescoping the finitely many matched factors in its reflected Gram matrix. All shifts and both reflected halves fit before the physical limits. The approximation constants can depend on the word and on its fixed grid.

In the physical measure of such a word vector $v$, this excludes energies in $(0,\gamma)$ by taking $k\to\infty$ in the squared norm of $e^{-kuH_{\rm phys}}(1-e^{-u H_{\rm phys}})v$. The filter is positive at each strictly positive energy. [Continuity, full support and density](propagation.md#5-what-reaches-each-phase) pass the exclusion to every phase and every vector. This is why there is no factor-of-two loss in (5). For the stress in particular, the [moving-boundary identity (9)](charge-through-seam.md#5-the-exact-moving-loss) gives the physical fractions in (5) with $u=2h$. Let $C$ decrease to $3 B(w_0)$ by taking $w_1$ down to $w_0$, and remove the initial enlargement of $w_0$.

Only the finite-volume implication and its use after matching are established here. An estimate of the required size on an actual returning family is still needed. The [fixed observation construction](stopped-purity.md) identifies which joint probabilities suffice.

[swap]: https://github.com/ernestyalumni/mathphysics/blob/76aec828cbe46f45acd05829c79aa6d6d733a4a2/docs/plans/yang-mills-mass-gap/notes/YM-R13-replica-swap.md#endpoint-exchange
[r112]: https://github.com/ernestyalumni/mathphysics/blob/76aec828cbe46f45acd05829c79aa6d6d733a4a2/docs/plans/yang-mills-mass-gap/notes/YM-R112-seed-area-law-all-sides.md#3-the-recurrence-with-transverse-sides-held-fixed
[r119]: https://github.com/ernestyalumni/mathphysics/blob/76aec828cbe46f45acd05829c79aa6d6d733a4a2/docs/plans/yang-mills-mass-gap/notes/YM-R119-limit-state-area-law.md
[r134]: https://github.com/ernestyalumni/mathphysics/blob/76aec828cbe46f45acd05829c79aa6d6d733a4a2/docs/plans/yang-mills-mass-gap/notes/YM-R134-one-unit-growth.md
[r134l]: https://github.com/ernestyalumni/mathphysics/blob/76aec828cbe46f45acd05829c79aa6d6d733a4a2/docs/plans/yang-mills-mass-gap/notes/YM-R134L-one-step.md#result
[r127]: https://github.com/ernestyalumni/mathphysics/blob/76aec828cbe46f45acd05829c79aa6d6d733a4a2/docs/plans/yang-mills-mass-gap/notes/YM-R127-native-periods.md
