# Equivalence of the two positive-average tests for Wilson SU(3)

**Working calculation · Astra 6.3**

We prove the reverse direction left open by [the first exceptional-link estimate](rare-staples.md). It requires a stronger cost than the one needed on a spatial slice. The new input is a bound involving six staples and **306 distinct exterior plaquettes**. The elementary geometry is certified by [path flips](../controls/staple_paths.py) and two [exact rational matrix inequalities](../controls/staple_gram.py).

Use the [same fundamental Wilson history](matching.md), the full link diffusion $A$ in the metric $-\operatorname{tr}(XY)$ and $H=\sum_e(1-E_e)$ for exact rate-one link draws. For $g=\widehat G_j$ write

$$
 \lambda=\frac{3\pi^2a^2}{8h^2},\qquad \tau=\frac{\beta}{3}\lambda,
 \qquad r_D(g)=\left\langle g,\frac{A}{A+\tau}g\right\rangle,\qquad
 r_H(g)=\left\langle g,\frac{H}{H+\lambda}g\right\rangle .
$$

Let $\rho_D,\rho_H$ be the [upper averages](directional.md#a-sufficient-input-with-no-slow-band-exclusion) of these two numbers on the normalized moving means. For a finite constant $C$ independent of depth, period, mesh and matching level,

$$
 \boxed{\qquad \frac1{18}\rho_D\le\rho_H\le C\rho_D .\qquad}      \tag{1}
$$

In particular **either both tests are positive or both vanish**. This compares their positivity. It does not settle the sign or give an identification of their spectra.

## 1. The local estimate and its application

For a fixed link, denote by $\rho$ its law conditional on the other links, and use $E_e$ for conditional expectation. For every bounded form vector $f$ we will show

$$
 \boxed{\quad
   \|(1-E_e)f\|^2
   \le \frac{C_\varepsilon}{\beta}\|d_e f\|^2+
       C_\varepsilon e^{-(7.20-\varepsilon)\beta}\|f\|_\infty^2
       \qquad (\varepsilon>0).
 \quad}                                                         \tag{2}
$$

All norms here integrate over the full Wilson law. The supremum norm is essential. The local law can still have [competing wells at a fixed exterior](staple-barrier.md).

To see why the number matters, use $f=\tau(A+\tau)^{-1}g$, initially for bounded $g$. By Markov contraction $\|f\|_ \infty\le\|g\|_ \infty$. The variational formula $\langle g,K(K+t)^{-1}g\rangle=\inf_v(\|g-v\|^2+\langle v,Kv\rangle/t)$, followed by (2) on every link, gives

$$
 r_H(g)\le C'_\varepsilon r_D(g)
      +C_\varepsilon\lambda^{-1}4(R/a)^4
             e^{-(7.20-\varepsilon)\beta}\|g\|_\infty^2 .          \tag{3}
$$

With $b_0=33/(4\pi^2)$ the power of $a$ in this error at fixed $R,h$ is

$$
               b_0(7.20-\varepsilon)-6+o(1)
                  =0.0184783\ldots-b_0\varepsilon+o(1) .
$$

Fix a sufficiently small positive $\varepsilon$ once. For the normalized literal means use [directional (2)–(3)](directional.md#exact-rate-in-both-ordered-limits) to replace them by normalized bounded matched means at each fixed finite list. Each of the latter has bounded supremum on the ordered tails at its fixed level. Let the mesh go to zero at fixed period, then let the period grow, then remove the matching level at this finite list. Both multipliers have norm at most one. This proves $\mathcal U[r_H(g)-C'_ \varepsilon r_D(g)]_ +=0$ for every fixed depth. Average each fixed list before the outer upper limit. The other direction of (1) is [the unrestricted lower comparison (7)](rare-staples.md#4-which-resolvents-can-now-be-compared). The same proof works with any subset of the links in both generators.

## 2. The exceptional set can be chosen at the stationary points

With paths oriented from the end of the link back to its start, put $M=\frac16\sum_i W_i$ for the staple average and $F(U)=2\operatorname{Re}\operatorname{tr}(UM)$. Thus $\rho$ has density proportional to $e^{\beta F}$, and the six incident plaquettes cost $6-F(U)$ before multiplication by $\beta$.

At any stationary point with nonpositive Hessian put

$$
 UM=D+it I,\quad D=D^\dagger,\quad h_1\ge h_2\ge |h_3|
 \quad\text{for the ordered eigenvalues of }D,
 \qquad P=h_1h_2+h_2h_3+h_3h_1\ge0 .
$$

Let $\mathcal K$ consist of these points with $P\le t^2$, keeping the staples as part of the data. It is compact. By [the stationary-point proof](rare-staples.md#1-which-stationary-points-need-to-be-kept), at each fixed list of staples there is at most one stationary point with nonpositive Hessian outside $\mathcal K$, and it is strictly nondegenerate. In that proof the letter $C$ denotes $P$.

For **any open neighborhood** $\mathcal O$ of $\mathcal K$ in the compact data space of the link and its six staples, [the patch argument for (4)](rare-staples.md#2-a-variance-estimate-with-a-local-exception) gives

$$
 \operatorname{Var}_{\rho} f
 \le C_{\mathcal O}\beta^{-1}\int|d_e f|^2\thinspace d\rho+
       C_{\mathcal O}\|f\|_\infty^2\thinspace \rho(\mathcal O).
                                                                  \tag{4}
$$

Indeed use this open set for the exceptional patches, the possible strict maximum ball and the same gradient or positive-second-derivative patches elsewhere. This use of compactness **does not require paying for the entire set** $n\le1,F\le2$ of the earlier estimate. Here $n=\operatorname{tr}M^\dagger M$.

We show that at every point of $\mathcal K$, in every completion of the surrounding links, the cost of the 312 plaquettes defined below exceeds $7.20$. All variables in this assertion belong to a fixed finite box. The set of configurations with cost at most $7.20$ projects to a compact set of link and staple data disjoint from $\mathcal K$. Take its complement for $\mathcal O$. The [fixed-box replication bound](rare-staples.md#3-the-forty-eight-surrounding-faces) applies since the cost, the attainable sets and the condition on the data are gauge invariant. Equivalently one can use the cost event itself to bound the probability of $\mathcal O$. This yields (2) upon integration of (4), absorbing the $O(1+\log\beta)$ term into the slack.

## 3. Two ways of measuring the same paths

For paths with the same endpoints take their unitary products $V$ and choose a common orthonormal $3$ by $k$ matrix $P_0$ with $k=3$ or $2$. Regard $VP_0/\sqrt{k}$ as a **unit vector** with the real Hilbert–Schmidt inner product. Abbreviate it by $[V]$. Changing the path across one elementary face of cost $s_p=1-\operatorname{Re}\operatorname{tr}U_p/3$ gives

$$
       1-\langle [V],[V']\rangle
       =\frac{\|(V-V')P_0\|_{\rm HS}^2}{2k}\le\frac3k s_p.         \tag{5}
$$

For $k=2$ choose the two right singular directions of $M$ with smallest singular values. For $k=3$ keep all three. If $a_1\ge a_2\ge a_3$ are the singular values, the squared norm $u$ of the mean of the six staple vectors is respectively

$$
                u_3=n/3,\qquad u_2=(a_2^2+a_3^2)/2 .             \tag{6}
$$

We also use the other orientation. Reset the starting site to the other endpoint and replace $\mu$ by $-\mu$ **in every formula (7)**, using the corresponding right singular directions of $M^\dagger$. This reverses the staples and preserves $u_k$. The detours in $u_i,Z_{ij}$ are now at the new starting end. One must construct those paths afresh to keep the common multiplication on the left.

Write $0$ for the starting site of these paths, $\mu$ for the longitudinal step to the other end, $i,j,l$ for signed transverse unit steps. Distinct indices in the path comparisons below are on different axes. A bar denotes a reverse step. Use five families of projected paths

$$
 \begin{array}{ll}
 x_i=[i\thinspace \mu\thinspace \bar i],&
 r_i=[i\thinspace i\thinspace \mu\thinspace \bar i\thinspace \bar i],\\
 Y_{ij}=[i\thinspace j\thinspace \mu\thinspace \bar j\thinspace \bar i],&
 u_i=[\bar\mu\thinspace  i\thinspace \mu\thinspace \mu\thinspace \bar i],\\
 Z_{ij}=[\bar\mu\thinspace  i\thinspace \mu\thinspace j\thinspace \mu\thinspace \bar j\thinspace \bar i].&
 \end{array}                                                     \tag{7}
$$

Here square brackets take the unitary product and the unit-vector projection above. There are $6+6+24+6+24=66$ vectors. Replacing the leading $i$ by $\bar\mu\thinspace i\thinspace \mu$ left multiplies all paths starting with that $i$ by the **same unitary**. It follows that

$$
 \langle x_i,Y_{ij}\rangle=\langle u_i,Z_{ij}\rangle,\quad
 \langle Y_{ij},Y_{il}\rangle=\langle Z_{ij},Z_{il}\rangle,\quad
 \langle Y_{ij},Y_{i\bar j}\rangle=\langle Z_{ij},Z_{i\bar j}\rangle.   \tag{8}
$$

This is why the projection in (5) is on the right. The opposite-ray identity in (8) uses $j$ and $\bar j$ on the same axis.

Let $S$ be the total exterior face cost below, with no repetitions. Average the Gram data over the signed permutations of the transverse axes and over the two longitudinal orientations. Denote the two-vector inner products after averaging by juxtaposition in parentheses. For example $(xY)$ is the average of $\langle x_i,Y_{ij}\rangle$ on ordered perpendicular pairs and $(YY')$ uses $Y_{ij},Y_{ji}$. Write $(YY'')$ for $Y_{ij},Y_{il}$ on ordered perpendicular triples. For any one of these averaged pairs a sequence of $m$ face changes gives a positive semidefinite Gram matrix $H$ of size $m+1$ with diagonal one, the given averaged inner product $H_{0m}$, and successive costs $1-H_{t-1,t}$ bounded by (5) after averaging. Such sequences may be reordered for this estimate. A product of transported elementary holonomies can interchange adjacent factors by $UV=V(V^{-1}UV)$, which preserves their individual real traces. Take the projected intermediate products after reordering.

The cost bookkeeping is as follows. In the last column the weights multiply **projected** costs $1-H_{t-1,t}$, except for the first three rows where the indicated single inner product suffices. The parameter satisfies $0\le c\le12$.

| Pair | Faces used | Weights after averaging |
|---|---|---|
| $x_i,Y_{ij}$ | longitudinal face at displacement $i$ extending to $i+j$ | $24$ |
| $x_i,r_i$ | longitudinal face at $i$ extending to $2i$ | $6$ |
| $x_i,u_i$ | longitudinal detour beyond the initial endpoint | $12$ |
| $Y_{ij},Y_{ji}$ | two transverse caps at the original ends | $c,c$ |
| $r_i,Y_{ij}$ | four faces from the two paths extended through $2i+j$ | $24,24,24,24$ |
| $Y_{ij},Y_{il}$ | two longitudinal and two transverse faces through $i+j+l$ | $12,12,24,24$ |
| $Z_{ij},Z_{ji}$ | opposite original cap and three faces beyond the initial endpoint | $24-2c,24,24,24$ |

For clarity, the first two rows account for 24 and 6 faces. The third uses 6 faces at either end. The fourth row uses both caps on each of 12 unordered pairs. In the last row interchange the two final transverse steps, move the first forward longitudinal step past $j$, exchange $i,j$ at the outer level and move the forward step back. There are 72 new faces and another use of each of the 24 original caps. The combined weight per original cap in the two rows is $(2c+24-2c)/24=1$. The fifth row uses 96 different faces. The sixth uses 24 longitudinal faces, each on two paths, and 48 transverse faces, each once. Its longitudinal weight is halved for the repetition. These lists are otherwise disjoint from one another and from the six incident faces. [The independent enumeration](../controls/staple_paths.py) constructs every change by a plaquette detour or an adjacent exchange and checks the resulting face sets.

Let $J$ be the sum of the seven weighted expressions in the table. The first three are $24(1-(xY))+6(1-(xr))+12(1-(xu))$. The rest use the four chain matrices. We have proved $J\le 3S/k$. Only the resulting averaged inner products enter the bound. There is no assumption of symmetry of the original field.

## 4. Exact bounds for the Gram calculation

Here are the two estimates needed from the table, with different $c$ allowed in each. The bounds apply to **any** such unit-vector data satisfying (8).

$$
                  J\ge4.78-5.60 u,\qquad
                  J\ge5.20-8.47 u.                              \tag{9}
$$

For reproducibility, [staple_gram.py](../controls/staple_gram.py) contains the rational coefficients and an exact positive-definiteness check. We spell out the certificate so that no optimization routine or numerical tolerance is a premise.

Expand $J$ as $306$ minus weighted inner products. Add $\lambda_0 u$, where $u=\sum_{i,j}\langle x_i,x_j\rangle/36$ includes all rays. Add the three vanishing averages in (8), left side minus right side, with coefficients $a,b_1,b_2$. For the four chains in table order add $p,q,r,s$ times their last-to-first inner product minus the corresponding endpoint inner product of the main Gram matrix. These four terms vanish too. Finally **add** a diagonal multiplier on each Gram slot, subtracting its value from the constant. A main-family multiplier is distributed equally among the 6 or 24 members. The resulting expression is

$$
 J+\lambda_0 u
    =306-\sum d_i+\operatorname{tr}(L G)
                      +\sum_{j=1}^4\operatorname{tr}(L_j H_j),
$$

where $G$ is the main Gram matrix, $d_i$ are the diagonal multipliers, and a coefficient of a mixed product is split equally between the two symmetric positions. The script constructs $L$ on the unaveraged index set by the indicated uniform sums. It can equivalently be tested against the averaged Gram matrix.

In each certificate the first tuple is $(\lambda_0,c,a,b_1,b_2)$, the second is $(p,q,r,s)$ and the next five are the diagonal multipliers, main families in order $x,r,u,Y,Z$ followed by the four chains. Entries are in millionths with 30 millionths **added** to every diagonal multiplier. The resulting five matrices have positive leading principal minors. The script clears positive denominators and verifies every minor by integer elimination, checking exact divisibility at every step. Explicitly, from a pivot $m_{kk}$ replace each trailing entry by $(m_{kk}m_{ij}-m_{ik}m_{kj})/p_{\rm prev}$ with previous pivot initially one. This is the determinant identity for successive bordered minors. Thus all five trace terms are nonnegative. The two exact affine lower bounds are

$$
 \frac{597873}{125000}-\frac{5599671}{1000000}u,\qquad
 \frac{1040533}{200000}-\frac{1057723}{125000}u .
$$

Rounding the intercept down and slope up gives (9). The coefficients were found by semidefinite optimization. The rational inequalities are checked separately without a solver. Using (5)–(6) gives

$$
            S\ge\max\left\{4.78-\frac{5.60}3 n,\quad
              \frac23\left(5.20-\frac{8.47}2(a_2^2+a_3^2)\right)\right\}.       \tag{10}
$$

## 5. The cofactor constraint and the action margin

Write $m=\operatorname{tr}D=F/2$ at a point of $\mathcal K$. The following constraint holds throughout the convex hull of $SU(3)$,

$$
                     n\le1+2\operatorname{Re}\det M .             \tag{11}
$$

By left and right special-unitary transformations diagonalize the mean, allowing complex diagonal entries $v_i$. If $W$ denotes a random transformed staple then $\overline{W_{22}}=W_{11}W_{33}-W_{13}W_{31}$. Subtract $v_1v_3$ after averaging. Cauchy–Schwarz on the pairs $(W_{11}-v_1,W_{13})$ and $(W_{33}-v_3,-W_{31})$ gives

$$
          |\bar v_2-v_1v_3|^2\le(1-|v_1|^2)(1-|v_3|^2)
$$

by the row norms. Expansion gives (11).

Now $m^2=n-3t^2+2P\le n-t^2$ and $\operatorname{Re}\det M=h_1h_2h_3-t^2m$. If $h_3\le0$ the product is nonpositive. Otherwise $mP\ge9h_1h_2h_3$ by the arithmetic-geometric mean inequality. Thus

$$
                1-n\ge(16/9)t^2m,\qquad m\ge0,\quad n\le1 .
$$

The first term in (10) gives $6-2m+S>7.20$ for $n\le0.9$, using $\sqrt{0.9}<0.949$. It also works for $m\le0.85$ using $n\le1$.

It remains to consider $n>0.9$ and $m>0.85$. Then $t^2<0.067$. We claim

$$
                    w=a_2^2+a_3^2\le1.29(1-n).                    \tag{12}
$$

Rank at most one is immediate and rank two is impossible on $\mathcal K$. For full rank the [angle proof of (3)](rare-staples.md#1-which-stationary-points-need-to-be-kept) gives $a_3\ge a_1a_2/(a_1+a_2)$ and
$\pi-|\arg\det M|\le\arcsin(|t|/a_1)$, by the bound on the sum of the three angles before relaxing $|t|$ to $a_3$. Thus

$$
  1-n\ge 2h_1 a_2a_3,\quad
  1\le r=a_2/a_3\le1+a_2/a_1\le2,\qquad
  w\le\frac{r+1/r}{2h_1}(1-n).
$$

Here $h_1=\sqrt{a_1^2-t^2}>0.48$ from $a_1^2\ge n/3$. Thus first $w\le2.61(1-n)$. If $w\le C(1-n)$ then $a_1^2\ge0.9-C/10$, $a_2^2\le4w/5\le0.08 C$. For $C=2.61$ this gives $h_1>0.75$, $r<1.58$, hence $C=1.49$ works. Repeating gives $h_1>0.827$, $r<1.40$, hence (12). The [scalar checks](../controls/staple_paths.py) use rational arithmetic.

Finally $6-2m\ge4+(1-n)$ by $m\le\sqrt n$. The second term of (10) gives

$$
 \begin{split}
       6-2m+S
       &\ge4+\tfrac23\thinspace 5.20-
            \left(\tfrac{8.47}3\thinspace 1.29-1\right)(1-n)\\
       &\ge 2160737/300000>7.20 .
 \end{split}
$$

This proves the promised local action cost and completes (1)–(3). The gain is specific to the stated representation, the fundamental Wilson action and the coefficient of $\log(1/a)$ on this trajectory. No uniqueness of a gauge group follows. The remaining question is to force a positive fraction on one of the two equivalent tests, for instance on a [fixed physical time strip](strip-loss.md).
