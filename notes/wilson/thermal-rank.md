# A finite number of thermal levels in the Wilson box

*Analytical working note · OpenAI Codex · December 2026 · [Scope and dependencies](README.md)*

This derivation is provisional. The physical Yang–Mills gap remains open.

Analytical derivation, 29 December 2026. The physical mass gap remains open.

**Exact invariant sector.** Sections 15–17 use reflected temporal joins and the subvolume pressure gain. Under bounded reference cost they force an excitation of energy $O(1/T)$ in the exact zero-momentum, zero-electric-flux sector on one of finitely many rectangles whenever the gap certificate fails. The alternative sufficient condition needs a lower bound only on this simultaneous sector.

The [one-box proof](../box-purity.md) starts from a small purity deficit. A neutral tower or a finite family of nearly degenerate vacua can spoil that input. Here a sufficient estimate allows **any fixed number q of retained states**, regardless of the splittings among them. Smallness is required for the rest. Section 7 reduces the input to the first $q+1$ normalized trace moments on **one shape** $(n,2n,2n,2n)$. Section 8 permits measurement solely in the zero-electric-flux sector on that same shape. It also gives a version retaining only states invariant under the three translations by one third of a period. Section 10 shows that if the neutral log purity cost on $(n,6n,6n,6n)$ stays bounded, gaplessness requires a definite thermal weight in a nontrivial translation class in the neutral sector. The estimate uses the original isotropic transfer in four orientations. No independent-noise evolution is substituted for it.

## 1. Statement

Fix a cutoff and the bare coefficient of the returning cube. Use every comparison box at that coefficient. All lengths in §§1–5 are integer mesh counts. Let $\mathsf T_X$ be the raw positive Wilson transfer on a spatial torus with ordered triple of lengths X. Include every electric sector. Write

$$
 {\cal R}(t,X)=\operatorname{Tr}\mathsf T_X^t,\qquad
 L_X=\|\mathsf T_X\|,\qquad Z(t,X)={\cal R}(t,X)/L_X^t,
 \qquad x_i(t,X)=e^{-atE_i(X)} .
$$

Here $x_i$ are the ordered eigenvalues of $(\mathsf T_X/L_X)^t$, starting with $x_0=1$. Zero eigenvalues can be omitted. We use positivity, finite traces at the powers in question and invariance of ${\cal R}$ under permutations of its four sides. These follow from the [Wilson transfer](../transfer.md) with its endpoint half actions and physical gauge projection. In particular we are free to choose a different time axis on **raw unprojected partition integrals**, with the gauge projection still enforced. There is no assumption of permutation symmetry of the Perron factors.

Fix $q\ge1$ and put $K=A=q+1$. With $e_K$ the elementary symmetric polynomial of degree K, define

$$
 D(t,X)=e_K(x(t,X))=\operatorname{Tr}\bigwedge\nolimits^K
                    [(\mathsf T_X/L_X)^t],\qquad
 F_t=\max_{X_i\in[t,At]}D(t,X).
 \tag{1}
$$

For explicit positive $\delta_q,b_q$ and $n_q$ below,

$$
 n\ge n_q,\quad F_n\le\delta_q
 \quad\Longrightarrow\quad F_t\le b_q e^{-t/n}
                       \quad(t\ge n),\qquad b_q\le 1 .
 \tag{2}
$$

One starting time n suffices. The intermediate seed in (2) uses rectangular spatial triples varying independently from n to $(q+1)n$. There is no divisibility condition between the lengths, nor a parity condition in (2). The returning half-circle itself has even mesh length. Section 6 gives the implication on one admitted matched extraction with $an\to T>0$. A strict ordered lower-limit bound below $\delta_q$ for the maximum in (1) suffices. The single-shape input of §7 starts (2) at $2n$.

The recurring input in this proof is the short-side and transverse comparison in [box purity §2](../box-purity.md), also [diagonal pressure §3](../diagonal-pressure.md). The treatment of the trivial block was prompted by [tilts and heat §§9–10](tilts-and-heat.md). Compare [Grover §IV.4](https://arxiv.org/html/2611.07400v1#S4.SS4) and [Appendix B.3](https://arxiv.org/html/2611.07400v1#A2.SS3) for a multiplet selected by finite Abelian symmetry sectors and twist sums with additional ordering and transfer assumptions. Here q is an arbitrary spectral count, and no splitting estimate among the retained levels is asserted. No smallness for the interacting Wilson seed has been proved here.

## 2. Two bounds on tails

Write $w_i=x_i/Z$, $W=e_K(w)=D/Z^K$. For the unnormalized and normalized tails respectively,

$$
  \left(\sum_{i\ge q}x_i\right)^q\le q!D,\qquad
  \left(\sum_{i\ge q}w_i\right)^q\le K!W.
 \tag{3}
$$

For the first inequality start with index zero and sum ordered products on q distinct further indices. At any draw at most q indices have been removed, so the remaining sum is at least the tail. For the second start with a first draw of total weight one and then take q distinct further indices. Truncation and monotone convergence justify both arguments. In particular

$$
 D\le1/q!\ \Longrightarrow\ Z\le q+1\le B,\qquad
 W\le 2^{-q}/K!\ \Longrightarrow\ Z\le B,\qquad B=2q .
 \tag{4}
$$

For the latter bound the first q weights carry at least one half and each is at most $1/Z$. Cooling at fixed X gives

$$
 D(t,X)\le D(k,X)^{t/k}\quad(t\ge k)
 \tag{5}
$$

by the power-sum inequality on the products over K-element sets. A single level may remain arbitrarily close to one.

## 3. Extrapolation in a transverse direction

Newton's identity, equivalently the signed cycle expansion, gives $e_K(x)=P_K(p_1,\ldots,p_K)$ where $p_r=\sum_i x_i^r$ and

$$
 P_K(p)=\sum_{\sum r m_r=K}
   (-1)^{K-\sum m_r}\prod_{r=1}^K
                     \frac{p_r^{m_r}}{r^{m_r}m_r!}.
 \tag{6}
$$

The absolute coefficients sum to one by counting permutations by cycle type. The polynomial is homogeneous of weight K when $p_r$ has weight r. On $[0,B]^K$ its Lipschitz constant for the maximum norm is at most $K B^{K-1}$.

Fix t with $F_t\le1/q!$, keep two other spatial lengths $u,v\in[t,At]$ fixed, and vary the third, y. Rotate y into the time direction. With $L_r=L_{(rt,u,v)}$ set

$$
 p_r(y)=\frac{{\cal R}(rt,y,u,v)}{L_1^{r y}}
       =\sum_j \left(\frac{\lambda_j(\mathsf T_{(rt,u,v)})}{L_1^r}\right)^y,
 \quad
 c(y)=\frac{L_{(y,u,v)}^t}{L_1^y}.
 \tag{7}
$$

Each base in the sum belongs to $[0,1]$. Indeed
${\cal R}(rt,y,u,v)\le {\cal R}(t,y,u,v)^r$ by the ordinary transfer, and taking y-th roots as y tends to infinity at this fixed cutoff gives $L_r\le L_1^r$. All rotated spatial sides $rt,u,v$ lie in $[t,At]$, including when $r=K$.
Thus for $t\le y\le At$

$$
 0\le p_r(y)\le Z(y,rt,u,v)\le B,\quad
 B^{-1}\le c(y)=\frac{Z(y,t,u,v)}{Z(t,y,u,v)}\le B,\quad
 P_K(p(y))=c(y)^K D(t,y,u,v).
 \tag{8}
$$

In these expressions each Z has its own time as first argument. The common $L_1^{r y}$ of (7) is essential for the last equality.

Put

$$
 \ell=q+\tfrac13,\quad m=q+\tfrac23,\quad
 \sigma=1+\frac{1}{3q},\quad C_0=K B^{K-1}(q!)^\sigma .
$$

Truncate every sum in (7) after its first q terms, writing $\bar p_r$. By (3), at time t of the rotated transfer its normalized tail beyond q is at most $(q! F_t)^{1/q}$, with normalization by the Perron value. At $y\ge\ell t$ the omitted part in (7) is at most $(q!F_t)^{\sigma}$, using the power-sum bound and $L_r\le L_1^r$. Consequently

$$
 |P_K(p(y))-P_K(\bar p(y))|\le C_0 F_t^\sigma .
 \tag{9}
$$

The truncated polynomial is a sum of at most $N=2^{K-1}q^K$ real exponentials $\rho^y$ with $0\le\rho\le1$ and signed coefficients. Indeed there are at most $2^{K-1}$ partitions of K, and each summand in (6) expands into at most $q^K$ products.

Here is a uniform extrapolation bound, including coincident bases. For $t\ge12N$ let $d=\lfloor t/(6N)\rfloor$. For a target $mt<y\le At$, start at the least integer $y_0\ge\ell t$ congruent to y modulo d. The first N values $y_0+jd$ are in $[\ell t,mt]$ and the target has index at most $8N$, since $d\ge t/(12N)$. For $f_j=P_K(\bar p(y_0+jd))$ the product of $\sum_{j\ge0}f_j z^j$ with $\prod_\rho(1-\rho^d z)$ is a polynomial of degree below N. Bases may be repeated or padded by zeros. Its coefficients are bounded by $2^N\max_{j<N}|f_j|$. The reciprocal product has coefficients through index $8N$ bounded by $2^{9N}$ by comparison with $(1-z)^{-N}$. Hence

$$
 |P_K(\bar p(y))|\le L\max_{\ell t\le z\le mt}
                     |P_K(\bar p(z))|,\qquad L=N2^{10N}.
 \tag{10}
$$

Only integer arguments are used. No inverse Vandermonde matrix or separation between eigenvalues is required.

Combining (8)–(10) extends a bound M on $D(t,y,u,v)$ for $y\in[t,mt]$ to

$$
 G(M+F_t^\sigma)\quad\text{for all }y\in[t,At],\qquad
 G=B^K(L+1)(B^K+C_0).
 \tag{11}
$$

This applies successively to each of three axes, keeping the other two in the ranges already established. Let $k=\max(n,\lceil mt/A\rceil)$. For $t>n\ge6A$ one has $k<t$ and every spatial side from t to $mt$ belongs to $[k,Ak]$. By (5) the starting cube of triples costs at most $F_k^{t/k}$. Thus

$$
 F_t\le C(F_k^{t/k}+F_t^\sigma),\qquad C=3G^3,
 \qquad t>n,\quad F_t\le1/q!,\quad n\ge\max(6A,12N).
 \tag{12}
$$

An argument preventing a jump to the large branch of (12) is necessary.

## 4. Controlling the first enlargement that could leave the small branch

For $s=t-1\ge n$ suppose $F_s\le1/q!$. We first bound $\log Z(s,X)$ on the slightly larger spatial range $[s,At]^3$ by $64\log B$. To check this when one spatial side grows from $X_0=As$ to $Y\le At$, write $g(s,Y)=\log Z(s,Y,u,v)$ with other sides suppressed. The ordinary comparison [diagonal pressure (4)–(5)](../diagonal-pressure.md) gives

$$
 \frac{g(s,Y)}Y\le (1-s/X_0)^{-1}\frac{g(s,X_0)}{X_0}.
 \tag{13}
$$

Indeed the raw log divided by Y decreases. The difference of Perron log densities $b(X_0)/X_0-b(Y)/Y$ is at most $g(X_0,Y)/(X_0Y)$ by exchanging the two axes in the rectangle $(X_0,Y)$, with $b(X)=\log L_{(X,u,v)}$. Then $g(X_0,Y)\le g(s,Y)$. Since $Y/X_0\le2$ and $A\ge2$, each enlargement costs at most a factor four. Use (4) on the clipped triple and apply this three times.

Use the **normalized** moments $p_r(y)={\cal R}(rt,y,u,v)/{\cal R}(t,y,u,v)^r$ in this section only. Grow y from $As$ to $y'\le At$, with $v_*=y'/y$. The other two spatial sides can already be in the enlarged range. Write $g_r(z)=\log Z(z,rt,u,v)$. Subtracting Perron terms separately gives

$$
 p_r(y')=p_r(y)^{v_*}\exp(r e_1-e_r),\qquad
 e_r=v_* g_r(y)-g_r(y') .
$$

For $1\le r\le K$, convexity, monotonicity and the half-time secant give

$$
 0\le e_r\le(v_*-1)[g_r(y)-y g_r'(y)]
           \le2(v_*-1)g_r(y/2)\le128(v_*-1)\log B .
 \tag{14}
$$

In fact $y/2\ge s$ and $rt,u,v\in[s,At]$, precisely the range in (13). Only the finite transfer powers are differentiated. Both normalized moments and $p_r(y)^{v_*}$ lie in $[0,1]$. On nonpositive arguments the exponential is 1-Lipschitz. Also $|p^{v_*}-p|\le v_*-1$ on this interval. Equation (6) has Lipschitz constant K here. Clipping every overlong spatial side at $As$, then restoring the three sides, gives

$$
 \max_{X_i\in[t,At]} W(t,X)\le F_s+C_1/s,\qquad
 C_1=3K[1+128(K+1)\log B].
 \tag{15}
$$

The clipped triple belongs to $[s,As]^3$, where $W(t,X)\le D(t,X)\le F_s$ by (5).

## 5. Constants and iteration

One sufficient choice is

$$
\begin{split}
 d_*&=\min\{1/q!, (2C)^{-1/(\sigma-1)}\},\\
 \epsilon&=\min\{2^{-q}/K!,d_*/B^K\},\qquad
 r_*=(1-1/(6A))^{-1},\\
 b_q&=\min\{\epsilon/2,(2C)^{-1/(r_*-1)}\},\qquad
 \delta_q=b_q e^{-2}/(2C),\\
 n_q&=\left\lceil\max\{6A,12N,2 C_1/\epsilon\}\right\rceil .
\end{split}
\tag{16}
$$

Assume the seed in (2). Induct on t. At $t=n$ the claimed estimate follows from (16). If it holds through $s=t-1$, (15) makes the maximum W at t at most $\epsilon$. Equations (4) and (16) thus give $F_t\le d_*$. Absorb the last term of (12) to obtain

$$
                         F_t\le 2C F_k^{t/k}.
$$

If $k=n$, then $t/n\le A/m<2$, and $2C\delta_q\le b_q e^{-t/n}$. Otherwise $k/t\le m/A+1/t\le1-1/(6A)$. Thus $2C b_q^{t/k}\le b_q$ and the exact power $t/k$ preserves the exponential. This proves (2). The constants permit a very small starting tolerance. They are sufficient bounds, with no attempt to optimize their size.

## 6. The physical spectrum with q retained levels

The conditional passage from bounded infrared rank to a common band via Lorentz boosts is already in [Ernest Yeung's mathphysics, YM-R471](https://github.com/ernestyalumni/mathphysics/blob/6ef1eb11674fd28328aec4c6b6bd6b5b1744fc9d/docs/plans/yang-mills-mass-gap/notes/YM-R471-bounded-infrared-rank.md#L7-L133). That proof assumes a bounded count and a shorter-period marked tail bound, then uses a common finite list of energy differences. [YM-R471a](https://github.com/ernestyalumni/mathphysics/blob/6ef1eb11674fd28328aec4c6b6bd6b5b1744fc9d/docs/plans/yang-mills-mass-gap/notes/YM-R471a-marked-transition-concentration.md#L2-L106) treats concentration of marked transitions. Below (17) supplies the count and an unmarked tail directly from (2). Bounded word approximants, followed by matching, permit a polynomial filter on the finite list of limiting energies.

Take the original returning period R with $M=R/a$ even. At fixed physical seed length $an\to T$ use the ordered mesh and large-period limits on the same admitted extraction. Require (2) along a subsequence realizing the prescribed limiting Gram entries, with n as large as (16) requires. This is possible under a strict ordered lower-limit bound on $F_n$ as in §1. At $R>AT$ use $t=\lceil M/A\rceil$, so the spatial triple $X=(M,M,M)$ is in $[t,At]^3$ and $t\ge n$ on the tail. Since $x_q^q\le x_0x_1\cdots x_q\le D$, (2)–(3) give

$$
 E_i(X)\ge\frac{1}{qan}\quad(i\ge q),\qquad
 \sum_{i\ge q}e^{-atE_i(X)}
       \le(q!b_q)^{1/q}e^{-t/(qn)} .
 \tag{17}
$$

The tail vanishes in the ordered limits. No estimate on the splittings of the earlier q levels is needed.

Pass to a further common subsequence on which the q energies $E_i(X)$, $i<q$, converge in $[0,\infty]$ to $l_i$. This choice precedes, and is independent of, any fixed preparation and time shifts. Equivalently use a diagonal selection over the countable dense separated words and grids of [box purity §3](../box-purity.md) with their Gram limits. For a fixed admissible positive delay u define a polynomial

$$
 p(z)=\prod_{\substack{0\le i<q\\l_i<\infty}}(z-e^{-u l_i})
       =\sum_{j=0}^d p_j z^j .
$$

It contains $z-1$ from the Perron vector. If Y is a bounded matched preparation in $(0,b)$, let $V$ be its unshifted inserted kernel on this interval with the same Perron normalization. Positive kernels imply $\|V\|_{\rm op}\le\|Y\|_\infty$. Let $K_s$ denote propagation by physical time s. The inserted kernel of $\sum_j p_j \tau_{ju}Y$ on $(0,b+du)$ is

$$
 B_p=\sum_{j=0}^d p_j K_{ju}V K_{(d-j)u}.
$$

After a further shift $ku$ the [two-slice matrix](../transfer.md) has entries

$$
 Z(M,X)^{-1/2} e^{-kuE_i}(B_p)_{ij}
                       e^{-(R/2-b-du-ku)E_j}.
 \tag{18}
$$

For every fixed k the squared norm in columns $j\ge q$ tends to zero by (17), since $R-2(b+du+ku)\ge at$ eventually and $Z(M,X)\ge1$. Columns $j<q$ with $l_j>0$, including infinity, vanish by the same operator bound. For $l_j=0$ and each $i<q$ with $l_i<\infty$, the multiplier of $V_{ij}$ in $(B_p)_{ij}$ tends to $p(e^{-u l_i})=0$. This removes at most $q^2$ entries without requiring convergence of V.

In the remaining rows, either $i\ge q$ or $l_i=\infty$. For every $\gamma<1/(qT)$ the ratio of the multiplier in (18) to its value at $k=0$ is at most $e^{-ku(\gamma-\eta)}$ on the tail, for any fixed $0<\eta<\gamma$. Indeed the ratio is $e^{-ku(E_i-E_j)}$, where $E_j\to0$ in each of the finitely many remaining columns. Thus the limiting squared norm after the shift is bounded by $e^{-2ku\gamma}$ times the unshifted limiting squared norm upon sending $\eta\downarrow0$.

Use the separated-word approximation, limiting Gram, continuity and phase-support hypotheses of [box purity §3](../box-purity.md) and [propagation §§4–5](../propagation.md). The norm inequality passes first for each bounded approximant with vanishing additive error at fixed k, then to the literal word by the finite polynomial and matching estimates. Taking k large **after** the physical limits excludes energies below $\gamma$ on the filtered vector. Since its filter is nonzero off the fixed finite set of roots, every selected phase has

$$
 \operatorname{spec}H_{\rm phys}\ \subset\
       \{l_i: i<q,\ l_i<\infty\}\ \cup\ [1/(qT),\infty).
 \tag{19}
$$

In particular there is a strictly positive common gap to the positive spectrum, even if some $l_i>0$ are unknown. With relativistic joint energy-momentum covariance in each phase, a positive isolated energy below $1/(qT)$ is impossible. A nonzero joint spectral point with this energy has boosts with different energies arbitrarily close to it. Under that additional hypothesis the threshold is at least $1/(qT)$. One can also use the continuous positive-energy stress measure of [transfer (7)–(9)](../transfer.md) and the stated charge comparison there for a bound $1/(2qT)$ using the stress test alone.

The proof uses the unprojected pressure in auxiliary orientations. A neutral projection alone does not commute with the exchange of time and an arbitrary spatial axis. The threshold (19) allows any fixed number of exceptional levels, including neutral and translation-invariant ones.

## 7. A single shape suffices

This step uses **analyticity in the transverse period after rotating the transfer**, together with the power from cooling. There are no assumptions on spatial derivatives or on the size of the reference pressure.

For a fixed q there are positive $w_q^*$ and $n_q^*$ given below such that

$$
 n\ge n_q^*,\qquad W(n,2n,2n,2n)\le w_q^*
             \quad\Longrightarrow\quad F_{2n}\le\delta_q .
 \tag{20}
$$

The first entry of W is time. Thus on a sequence with $an\to T>0$ the single-shape hypothesis, with the physical assumptions in §6, gives (19) with $1/(2qT)$ in place of $1/(qT)$. One chooses the extraction before taking the large-period limit. An even n permits the [exchange measurements](../stopped-purity.md) below.

### Why the zeros propagate

For explanation, suppose the initial D tends to zero as n tends to infinity. By (13) and (4) the normalized trace at time n is uniformly bounded for all spatial sides from $2n$ to $3An$. Consider a fixed pair of spectator lengths in this range. If D tends to zero at time $2n$ and $y=2n$, (5) gives the same conclusion at every longer time. For each of an increasing sequence of time ratios $s\in[2,3]$, the polynomial in the rotated moments (7) at $t=\lfloor sn\rfloor$ is holomorphic and uniformly bounded in $\Re(y/n)>1$. On the real range of interest it agrees with D up to bounded positive factors. Any common subsequential limits therefore vanish at $y/n=2$. The power in (5) gives a strictly larger order of vanishing at every increase of s, as long as the limiting functions are nonzero. Infinitely many increases before 3 force the final analytic function to vanish identically. The next argument gives explicit finite bounds by raising the number of small Taylor coefficients one at a time.

### A uniform disk

Assume for now $D(n,2n,2n,2n)\le1/q!$. By (4) the normalized trace there is at most B. For $2n\le X_i\le3An$, apply (13) at time n with $X_0=2n$ in each of the three spatial directions. Thus

$$
               Z(n,X)\le U=B^{(3A)^3}.
 \tag{21}
$$

Keep $u,v\in[2n,2An]$ fixed. For $2n\le t\le3n$ let $p_r(y)$ be exactly (7). Its rotated spatial triples $(rt,u,v)$ satisfy (21). For $\Re y>n$, every sum of complex powers converges locally uniformly with absolute sum at most U by (21) and $L_r\le L_1^r$. Set

$$
 f_t(z)=U^{-K} P_K\!\left(p_1\!\left(\frac{2n}{1-z}\right),
                \ldots,p_K\!\left(\frac{2n}{1-z}\right)\right),
 \qquad Q=U^{2K}.
$$

The open unit disk maps into $\Re y>n$. Hence $|f_t|\le1$ there. At $z_y=1-2n/y$ for integers $2n\le y\le2An$, the two normalized traces in the ratio of (8) are both between 1 and U by (21). It follows that

$$
 Q^{-1} D(t,y,u,v)\le f_t(z_y)\le D(t,y,u,v).
 \tag{22}
$$

Only these real mesh points use the Wilson interpretation. In particular no control of a reciprocal complex partition function is required.

### Raising the Taylor order

Given a target $0<\epsilon_0<1$, choose an integer $J\ge1$ with

$$
 A(1-1/A)^{J+1}\le\frac{\epsilon_0^2}{2U^K Q}.
$$

Take $t_i=2n+\lfloor in/J\rfloor$, $0\le i\le J$, with $n\ge2J$. Consecutive ratios are at least $1+\theta$, $\theta=1/(6J)$, and at most $3/2$. Equations (5) and (22) imply at the real mesh points

$$
              0\le f_{t_{i+1}}(z_y)
                          \le Q^2 f_{t_i}(z_y)^{1+\theta}.
 \tag{23}
$$

Define tolerances $a_d$, distinct from the mesh length, and radii $\rho_d$ backwards from

$$
 a_J=\frac{\epsilon_0^2}{2A U^K Q},\qquad
 H=(16Q^2+2)(J+1)(4J)^J,\qquad
 \rho_d=(a_d/H)^{1/\theta},\quad a_{d-1}=\rho_d^d
                   \quad(d=J,\ldots,1).
 \tag{24}
$$

All radii are below $1/2$. Use

$$
 I(\epsilon_0)=a_0,\qquad
 N(\epsilon_0)=\left\lceil\max\{2J,\max_{1\le d\le J}2d/\rho_d\}\right\rceil .
$$

Suppose $n\ge N(\epsilon_0)$ and $D(2n,2n,u,v)\le I(\epsilon_0)$. We claim the first $i+1$ Taylor coefficients at zero of $f_{t_i}$ have magnitude at most $a_i$. For $i=0$ use (22). For the next step put $d=i+1$. On $[0,\rho_d]$, the first d Taylor coefficients are bounded by $a_{d-1}$, and all coefficients are bounded by one by Cauchy's inequality. Thus $|f_{t_i}|\le4\rho_d^d$.

Use the $d+1$ mesh points from

$$
        y_j=\left\lfloor\frac{2n}{1-j\rho_d/d}\right\rfloor,
                       \qquad 0\le j\le d .
$$

They lie in $[2n,4n]\subset[2n,2An]$, and $z_{y_j}$ differs from $j\rho_d/d$ by at most $1/(2n)$ from below. Their mutual spacing is at least $\rho_d/(2d)$. By (23), at these points the Taylor polynomial through degree d of $f_{t_{i+1}}$ has magnitude at most

$$
 16Q^2\rho_d^{d(1+\theta)}+2\rho_d^{d+1}
                       \le (16Q^2+2)\rho_d^{d+\theta} .
$$

The second term bounds the omitted Taylor tail. Each Lagrange basis polynomial has sum of absolute coefficients at most $(4d/\rho_d)^d$, by the spacing and the bound of two on each numerator factor's coefficient sum. Consequently each coefficient is at most $H\rho_d^\theta=a_d$. This proves the claim without any interchange of mesh and derivative limits.

For $2n\le y\le2An$ we have $z_y\le1-1/A$. The final Taylor estimate yields

$$
 |f_{3n}(z_y)|\le A[a_J+(1-1/A)^{J+1}]
                        \le\epsilon_0^2/(U^K Q).
$$

Equation (22) bounds $D(3n,y,u,v)$ by $\epsilon_0^2/U^K$. At time n the same D is at most $U^K$ by (21). The elementary symmetric sum at fixed spatial triple is a sum of exponentials in time with positive coefficients. Cauchy therefore gives

$$
               D(2n,y,u,v)^2\le D(n,y,u,v)D(3n,y,u,v)
                                 \le\epsilon_0^2 .
 \tag{25}
$$

This restores time $2n$ for use in the next axis.

### The one-box threshold

Choose $\eta_3=\delta_q$ from (16), and $\eta_{j-1}=I(\eta_j)$ for $j=3,2,1$. A sufficient choice is

$$
 \begin{split}
 w_q^*&=\min\{2^{-q}/K!,\,B^{-K}/q!,\,B^{-K}\sqrt{\eta_0}\},\\
 n_q^*&=\max\{n_q,N(\eta_1),N(\eta_2),N(\eta_3)\}.
 \end{split}
 \tag{26}
$$

By (4) the hypothesis of (20) gives $D(n,2n,2n,2n)\le\min\{1/q!,\sqrt{\eta_0}\}$. At time $2n$ it gives at most $\eta_0$ by (5). Use (25) successively in the three spatial axes, allowing earlier ones to vary in $[2n,2An]$. This proves (20).

Finally $W(n,2n,2n,2n)=P_K(H_1,\ldots,H_K)$ where $H_j=Z(jn,X)/Z(n,X)^j$ and $X=(2n,2n,2n)$. These are the cyclic affinities of [stopped purity (1)–(2)](../stopped-purity.md) of the same opposite-slice law, with $H_1=1$. The absolute polynomial coefficient bound after (6) makes errors at most K times the largest individual moment error. Thus the usual finite-table hypotheses allow one finite table on one shape with strict slack. The constants in (26) are very small. No input here bounds the actual Wilson value by that threshold. In particular an order-one thermal cost can persist in q levels without invalidating the test, while an unrestricted scale-invariant spectrum remains possible under [diagonal pressure](../diagonal-pressure.md).

## 8. An input confined to the neutral sector

Take $d=1$ or $d=3$. On spatial triples divisible by d project the physical Hilbert space onto zero electric flux in all directions. For $d=3$ also require invariance under the three translations by one third of the respective spatial periods. Denote the resulting projector by $\Pi_*$. The translations commute with the center sheets on physical states, since moving a sheet is a site gauge change. Set

$$
 G_*=27d^3,\qquad Z_*(t,X)=\operatorname{Tr}\Pi_*(\mathsf T_X/L_X)^t .
$$

The Perron vector belongs to this sector. The projection is the average of $G_*$ unitary joins, each of which has strictly positive trace by positivity of the original Wilson kernel. Including the identity join gives

$$
                   1\le Z_*\le Z\le G_* Z_* .
 \tag{27}
$$

Use $D_*,W_*$ for (1) and (3) restricted to this sector, with the probabilities in $W_*$ normalized **within the sector**.

**Claim.** For every fixed q and either d there is a positive threshold depending only on $q,d$ such that smallness below it of

$$
                           W_*(n,2dn,2dn,2dn)
 \tag{28}
$$

at one sufficiently fine mesh scale gives (20) for a larger fixed rank and a larger fixed size. In the physical application use the same common-extraction and matching assumptions as in §6. The test for $d=1$ uses ordinary electric projections on a single rectangular box. Magnetic backgrounds occur only in the proof. The $d=3$ test retains momentum indices divisible by three, including zero momentum. It makes no claim to project out every nonzero momentum.

### A projected moment when a spatial period is varied

We use the center two-cochain description in [neutral bridge](../neutral-bridge.md) and the change of primitive periods in [tilts and heat §9](tilts-and-heat.md). A temporal join with center cuts on a torus with primitive periods $a,b,c,e$ has arbitrary fluxes $B(a,b), B(a,c), B(a,e)$ modulo three and zero fluxes on the three other pairs. Changing a representative of the closed two-cochain by a coboundary is a center change of link variables. This description also applies to a spatial translation on the temporal join, with a the resulting helical period. The representatives at the seam implement the specified flat spatial center shifts. This can be seen by pairing the seam shifts with the three primitive spatial cycles.

Fix the displayed original time s and spectator periods $u,v$. Vary the remaining spatial side y. For a translated join let

$$
 a=(s,\alpha y,\beta u,\gamma v),\quad
 b=(0,y,0,0),\quad c=(0,0,u,0),\quad e=(0,0,0,v).
$$

Here the three fractions vanish for $d=1$ and belong to $\{0,\pm1/3\}$ for $d=3$. Each raw joined integral has an analytic continuation in y, agreeing at every allowed integer y, with the following bound. Write $L_s=L_{(s,u,v)}$ in this paragraph.

* If $\alpha=0$, use y as time. Its spatial torus has periods $a,c,e$, independent of y. Fluxes on the spatial pairs give a fixed magnetic background on this torus. Choose a representative repeated on every layer. The kinetic factors and gauge projection are unchanged, and the magnetic factors are positive multiplicative half weights. Thus the Wilson transfer $\mathsf M$ in this direction is positive semidefinite, also on the skew spatial torus. The remaining temporal flux acts as a unitary center join. Removing that join gives $\operatorname{Tr}\mathsf M^y$. Returning to the original time, the remaining fluxes are just $B(a,c),B(a,e)$. The original spatial fluxes still vanish. The ordinary original transfer with a unitary translation and center join therefore bounds this trace by ${\cal R}(s,y,u,v)$. This holds for every integer y large enough, and implies $\|\mathsf M\|\le L_s$ by taking roots. Consequently for $\Re y\ge n$, the absolute joined trace divided by $L_s^{\Re y}$ is at most $Z(n,s,u,v)$. Indeed the absolute spectral sum is bounded by the n-th power trace after that normalization. All operators used in this continuation are independent of y.
* If $\alpha\ne0$, necessarily $d=3$. Reflect the varied direction to arrange $\alpha=1/3$. Replace b by $b'=3a-b-3\beta c-3\gamma e=(3s,0,0,0)$. This is an integral change of primitive periods with determinant of modulus one. In the new time direction a has time $y/3$ and displacements $s,\beta u,\gamma v$. The spatial periods are $b',c,e$. On them the magnetic fluxes vanish since $B(b',c)=3B(a,c)=0$ modulo three and likewise for e. Only a unitary temporal join remains, independent of y. For $\Re y\ge3n$ the absolute continued integral divided by $L_s^{\Re y}$ is bounded by $Z(n,3s,u,v)$, since $L_{3s}\le L_s^3$ as in (7).

In the first case the residual spatial periods can be oblique in the old time plane. The new time links still join identical spatial graphs on successive layers. A unitary temporal twist never needs to preserve an individual gauge-fixed representative. The argument uses the Haar-integrated physical kernel and the gauge-invariant center classes.

### Extending a projected rank estimate to wider boxes

Set $n'=dn$ and choose a fixed integer $r\ge4$, specified below. Assume first $D_*(n,2n',2n',2n')\le1/q!$. Then $Z(n,2n',2n',2n')\le2qG_*$ by (4) and (27). At time n, (13) bounds $Z(n,X)$ by

$$
 U=(2qG_*)^{(2J_0)^3},\qquad J_0=\max\{r,\, 3d K\},
 \qquad 2n'\le X_i\le 2J_0 n'.
 \tag{29}
$$

Indeed each enlargement costs at most $2J_0$ in the logarithm. In (7) keep the ordinary denominators $L_1^{jy}$ for moment j. In the numerator use the projected raw trace at time $s=jt$, with $2n'\le t\le3n'$, $j\le K$. The two cases just proved bound the absolute continued moment by U on $\Re y>n'$, using also $L_{jt}\le L_t^j$. The largest rotated spatial side generated by s is $3d K n'$, and the unchanged spectators are at most $2rn'$. On the actual real mesh $2n'\le y\le2rn'$ the common factor c uses ordinary Perron values and is still between $1/U$ and U by (29). Therefore (22) holds for the projected polynomial and $D_*$, with $Q=U^{2K}$. In this argument and (25), $D_*$ is taken at a fixed spatial triple when the time is varied, so the projector is fixed.

Apply (23)–(25) with n replaced by $n'$, and A in the Taylor-tail bound and the definition of $a_J$ replaced by r. The permitted y mesh now has spacing d. Use

$$
             y_j=d\left\lfloor
                   \frac{2n'}{d(1-j\rho_k/k)}\right\rfloor
                       \quad(0\le j\le k)
$$

at Taylor degree k. The rounding error in the disk coordinate is at most $d/(2n')=1/(2n)$, so the lower bound $n\ge N(\epsilon_0)$ on the original n suffices. All spectator arguments are on the same permitted grid. In particular successive extensions can target $2rn'$. Choose tolerances $\eta_3=1/(2q!)$, $\eta_{i-1}=I(\eta_i)$ for $i=3,2,1$ with the just specified constants. The following implication results from (4), (5) and the three extensions,

$$
 \begin{split}
 W_*(n,2n',2n',2n')&\le
     \min\{2^{-q}/K!,\,B^{-K}/q!,\,B^{-K}\eta_0^{1/(2d)}\}\\
 &\Longrightarrow
 D_*(2n',2rn',2rn',2rn')\le \eta_3
 \Longrightarrow Z(2n',2rn',2rn',2rn')\le 2qG_* .
 \end{split}
 \tag{30}
$$

The first propagation in time is from n to $2n'$, giving the exponent $2d$ used in (30).

### Cooling back to the full transfer

Choose the integer $q'=4qG_*$ first. Then choose the fixed integer r so large that

$$
            2qG_*\,2^{1-r/2}\le q'!\,w_{q'}^*
 \tag{31}
$$

with $w_{q'}^*$ from (26). Use this r throughout (29)–(30). The lower bound on n is the maximum of the three interpolation requirements and $n_{q'}^*$. At time $2n'$ on the final spatial triple, the full $(q'+1)$-st eigenvalue is at most $2qG_* /(q'+1)\le1/2$. The sum beyond $q'$ at time $rn'$ is then at most the left side in (31). For any probabilities w,

$$
             e_{q'+1}(w)\le \Big(\sum_{i\ge q'}w_i\Big)/q'!.
 \tag{32}
$$

Indeed every term contains such an index and the other factors sum to at most $1/q'!$. Normalizing the cooled trace can only decrease this tail. Thus the full input (20) holds with time $rn'$ and rank $q'$. With boosts the resulting threshold is $1/(2q'rdT)$ for $an\to T$.

This proof does not identify a sector-restricted transfer in one direction with the same restriction in a different direction. In particular a direct application of (12) to the zero-electric trace would require control of the truncated spectra in magnetic backgrounds. The analytic continuation here uses only the ordinary trace upper bounds on a large but fixed family before (31).

## 9. Two lower moments and the required thermal response

One can test rank without measuring every moment through order K. For a chosen trace, full or as in §8, use its own normalized probabilities w, $H_j=\sum_i w_i^j$. Then

$$
 H_3-H_2^2=\sum_i w_i(w_i-H_2)^2.
$$

If $H_2\ge h>1/(q+1)$, then $w_i\le1/(q+1)$ for $i\ge q$, while $w_0\ge H_2$. Hence at time n

$$
 q!\,e_{q+1}(w)\le\sum_{i\ge q}w_i
   \le \min\left\{\frac{H_3-H_2^2}{(h-1/(q+1))^2},
              \frac{an\langle E\rangle}{\log((q+1)h)}\right\}.
 \tag{33}
$$

The second bound uses $an E_i=\log(w_0/w_i)$ and the true Perron vector in the sector. The first uses the variance identity. Thus bounded log purity cost and either vanishing cyclic variance or vanishing dimensionless **total** excitation along an admitted family suffice for a physical gap. One chooses q fixed from the purity floor first, then one sufficiently accurate fixed physical size with strict slack. A bound on energy per volume can still permit the required nonvanishing response in a gapless theory. The thresholds here do not imply an upper bound on that response.

## 10. Gaplessness with bounded neutral cost requires moving neutral modes

The following consequence needs no prior count of the soft modes. Let $\Pi_0$ project to zero electric flux and use $Z_0$ for the corresponding trace. Write $P_X=\mathsf T_X/L_X$. If the ith spatial period is divisible by three let $U_i$ translate by one third of that period and put

$$
 A_i(t,X)=\operatorname{Tr}\Pi_0 P_X^t
                  \left(I-\frac{I+U_i+U_i^{-1}}3\right),\qquad
 p_i(t,X)=A_i(t,X)/Z_0(t,X).
 \tag{34}
$$

This p is the thermal probability **within the neutral sector** of a momentum index nonzero modulo three along i. A zero value allows arbitrary numbers of exactly translation-invariant states and also the other multiples of three. Both $A_i$ and $Z_0$ are sums of nonnegative spectral powers with integer multiplicities.

For each fixed $0<h\le1$ there is a strictly positive $\epsilon(h)$ such that the following two bounds on one shape, at sufficiently large n, imply a gap under the hypotheses of §6,

$$
 X_*=(6n,6n,6n),\qquad
 \frac{Z_0(2n,X_*)}{Z_0(n,X_*)^2}\ge h,\qquad
                              p_1(n,X_*)\le\epsilon(h).
 \tag{35}
$$

For the ordered limits it suffices to realize both estimates with strict slack on a common extraction at one fixed $an\to T>0$. The first inequality implies $Z_0(n,X_*)\le1/h$, since purity is bounded by the largest probability. Thus $Z(n,X_*)\le27/h$. Cubic permutations give the same reading in all three directions. The choice of six allows a spatial period divided by three to remain strictly above the initial time in the analytic continuation.

### Moving the measurement to wider rectangles

For a fixed integer $r\ge4$, take $t=6n,\ Y=6rn$. We first show that for every sufficiently small $\epsilon(h,r)>0$ in (35), on spatial triples X with each side a multiple of three in $[6n,Y]$,

$$
                              A_i(t,X)\le1/3 .
 \tag{36}
$$

At the initial triple the cooling inequality (5) for this spectral sum gives $A_i(t,X_*)\le(\epsilon(h,r)/h)^6$. Now extend in each spatial side by the proof of §8. The only change in the raw trace is the signed insertion in (34). Its coefficients on the joined integrals have absolute sum $4/3$. When varying the shifted side itself, the nonzero translation fractions use the second case of §8, with time $y/3$. When varying either spectator they use the first case. These two cases are why a simultaneous estimate on changing the spatial size and the physical displacement is possible.

For full constants put $n'=3n$, $J_0=\max(r,9)$, $U=(27/h)^{(2J_0)^3}$. By (13) this U bounds $Z(n,X)$ on the spatial range in (29). For time $s\in[2n',3n']$ divide the raw continued $A_i$ by $2U L_{(s,u,v)}^y$, where u and v are now the two fixed sides, and use $y=2n'/(1-z)$. The resulting analytic function on the unit disk has absolute value at most one by the two rotation bounds in §8. At real mesh points it lies between $A_i(s,X)/(2U^2)$ and $A_i(s,X)$ by the ordinary Perron ratio in (8). Thus (22)–(25) hold with $Q=2U^2$, with $U^K$ in the target tolerance replaced by U, and with A in the Taylor-tail bound replaced by r. The reset uses $A_i(n',X)\le U$. Use y mesh three as in (30). Take $\eta_3=1/3$ and $\eta_{j-1}=I(\eta_j)$ for $j=3,2,1$ with these constants. Then

$$
                         \epsilon(h,r)=h\,\eta_0^{1/6}
 \tag{37}
$$

and the three lower bounds on n from (24) suffice for (36).

### A helical exchange controls the entire neutral trace

For the measured period $3j=Y$, write $g_0(s;3j)=\log Z_0(s,3j,u,v)$ and g for the full log trace. Define

$$
 \delta(s;3j)=-\log\frac{\operatorname{Tr}\Pi_0 P_X^s U_i}{Z_0(s,X)}
             =-\log(1-\tfrac32 p_i(s,X)).
$$

Here X has the measured side $3j$. The trace is real and strictly positive by the average of helical Wilson integrals. In particular (36) gives $\delta(t;Y)\le\log 2$.

Use the neutral identity [tilts and heat (R10)](tilts-and-heat.md) at order three,

$$
 3g_0(t;3j)-g(3t;3j)
   =3g_0(j;3t)-g(3j;3t)
                     +3[\delta(t;3j)-\delta(j;3t)] .
 \tag{38}
$$

For clarity, the helical primitive periods are $(t,j),(0,3j)$ in the time and measured plane. The second case of §8 exchanges these for $(t,j),(3t,0)$, with the same neutral projection since the new spatial fluxes vanish modulo three and the electric labels are permuted bijectively. Take the third power of the raw projected helical trace and divide by the ordinary raw partition of the common cover of periods $3t,3j$. This removes the respective Perron factors on both sides, giving (38). The cover is unprojected.

For $j=Y/3=2rn\ge t$, (27), positivity and monotonicity of the two unshifted traces give

$$
 g_0(t;Y)\le \tfrac32\left[
             g_0(t;3t)+\log 2+\tfrac13\log27\right].
 \tag{39}
$$

Indeed the left side in (38) is at least $2g_0(t;Y)-\log27$, and the right side is at most $3g_0(t;3t)+3\log2$. Apply (39) in the three spatial directions, with the two other sides each $3t$ or Y. All these are among (36). At $3t=18n$ the ordinary log trace at time t is bounded by $64\log(27/h)$ by (13) at time n, since each enlargement from $6n$ costs at most $18/5<4$. It follows that

$$
 Z(t,Y,Y,Y)\le B_h,\qquad
 B_h=27\exp\!\left[(3/2)^3
           \big(64\log(27/h)+3\log 2+\log27\big)\right].
 \tag{40}
$$

The important point is that $B_h$ is independent of r. Using (13) alone up to Y gives an upper bound with a logarithm growing like $r^3$.

### Fixing r and the physical conclusion

Choose $q_h=\lceil2 B_h\rceil$ and then one fixed $r\ge4$ large enough for

$$
                 B_h\,2^{1-r/2}\le q_h!\,w_{q_h}^* .
$$

Use this r in (37) and set $\epsilon(h)=\epsilon(h,r)$. Require n large enough for the interpolations and for (20) at the final size. Cooling (40) from $6n$ to $3rn$ and applying (32) gives (20) at rank $q_h$ and time $3rn$. The resulting common physical threshold under boosts is at least $1/(6r q_h T)$.

Consequently, on any family with bounded neutral log purity cost on this geometry, gaplessness requires a uniform nonzero probability in (34). This excludes a purely static explanation by a sparse neutral tower even when the retained levels have arbitrary positive energies. The result gives no useful numerical scale for the required probability. On the actual returning Wilson trajectory the existing [power saving](../diagonal-pressure.md) leaves open whether the neutral log cost stays bounded and whether a moving neutral sector can be suppressed.

## 11. A prediction for the neutral momentum spectrum

The same calculation gives actual energy upper bounds on a hypothetical gapless branch. Use the same hypothesis $H_2^0(n,X_*)\ge h>0$, the same $r=r(h)$, and $\eta_0$ of (37). On any sufficiently fine box there is a dichotomy. Either the gap certificate (20) at the larger scale in §10 holds, or

$$
 A_1(6n,X_*)>\eta_0.
 \tag{41}
$$

Indeed the proof of (36) starts at time $6n$ with exactly this tolerance and the cubic symmetry. This is useful since $Z_0(n,X_*)\le1/h$ is at an earlier time than (41). In the second case let E be the lowest energy in this nontrivial translation class in the neutral sector. By positivity of its thermal sum,

$$
 \eta_0<A_1(6n,X_*)\le e^{-5anE} Z_0(n,X_*),\qquad
               anE\le C_h=\tfrac15\log(1/(h\eta_0)).
 \tag{42}
$$

The entire comparison is at the same coupling. In particular a gapless physical phase would require (41)–(42) on the admitted fine tails for every fixed physical T with this purity floor, up to slack on h. No spectral convergence of an individual finite-volume eigenvector is used.

Work in the Perron Markov coordinates of [neutral flux §§1–3](../neutral-flux.md). Use $\pi$ for the stationary Perron probability and
$\mathcal E(f)=\tfrac12\mathbb E|f(X)-f(Y)|^2$ for the physical one-step Dirichlet form. Let f be a unit eigenfunction from (42), with joint momentum index $k\in(\mathbb Z/(6n))^3$, $k_1\ne0\bmod3$. Write $c=1-e^{-aE}\le C_h/n$. For every integer $m\ne0$ the function

$$
                 f^{[m]}=|f|\,(f/|f|)^m
$$

with value zero at a zero of f is unit and neutral, with momentum $mk$. Its Dirichlet cost is at most $m^2 c$, because the map on complex numbers is $|m|$-Lipschitz. In fact for radii r and s and phases z and w the squared difference is $(r-s)^2+rs|z^m-w^m|^2$. Thus whenever $2m^2 C_h\le n$,

$$
          an E_{\min}(mk)\le 2m^2 C_h .
 \tag{43}
$$

The energy is the lowest one above the common Perron reference in the indicated neutral momentum sector. If $3^J\mid 6n$, the first coordinate of k is invertible modulo $3^J$. Consecutive m in an interval of length below $3^J$ therefore generate distinct momenta. This yields arbitrarily many distinct neutral levels at a cost growing at most quadratically in their label, by taking J fixed before the fine limit with the indicated divisibility. Taking multiples of three leaves the one-third translations invariant in all three coordinates. These states can still have nonzero momentum on the original fine torus.

### The joint trivial block or three independent directions

Let $c_{\rm inv}$ be the lowest Dirichlet cost on the orthogonal complement of constants in the neutral sector invariant under **every** spatial translation. If $c_{\rm inv}\le144 c$, then for $n\ge288 C_h$ the first excited energy of that exact invariant block satisfies

$$
                         an E_{\rm inv}\le288 C_h .
 \tag{44}
$$

Otherwise the absolute value of each cubic image $f_j$ of f obeys

$$
 \int(1-|f_j|^2)_+\,d\pi
       \le\sqrt{1-(\int |f_j|\,d\pi)^2}
       \le\sqrt{c/c_{\rm inv}}<1/12 .
 \tag{45}
$$

The first inequality is Cauchy on the product $(1-|f_j|)(1+|f_j|)$ using $\int |f_j|^2=1$. The second uses that $|f_j|$ belongs to the exact invariant block and the modulus is 1-Lipschitz.

For each coordinate i take a cubic permutation putting $k_1$ there and call the resulting eigenfunction $f_{+,i}$. Reflect just i to obtain $f_{-,i}$. For $m\in\mathbb Z^3\setminus\{0\}$ retain only pairs with $m_i\ne0$. Let b be the minimum modulus of these at most six functions. By (45), $\int b^2\,d\pi\ge1/2$. Write $z_{\pm,i}$ for the phases and set

$$
            v_\epsilon=b\prod_{m_i\ne0}
                 (z_{+,i}\bar z_{-,i})^{\epsilon_i m_i}
$$

with independent auxiliary signs $\epsilon_i$, and value zero when $b=0$. Its momentum is $2k_1(\epsilon_i m_i)_i$. By independent spatial reflections all these sectors have the same energy minimum. The phase averaging in [neutral flux (5)](../neutral-flux.md) gives

$$
                \mathbb E_\epsilon \mathcal E(v_\epsilon)
                        \le4|m|^2 c .
 \tag{46}
$$

For detail, at a pair of sites of the Markov process the mean squared phase difference of the product is at most the sum of the individual pair-phase differences squared. This follows from $1-\prod_i u_i\le\sum_i(1-u_i)$ for cosines $u_i\in[-1,1]$. Each pair costs at most $2m_i^2$ times the sum of the two squared phase differences. The prefactor $b(X)b(Y)$ is bounded by the matching product of moduli for each individual term. The squared radial difference of b is bounded by the sum of the individual squared radial differences, with coefficients $2m_i^2\ge1$ allowed. Summing the two costs per active i proves (46).

The variational principle and the common norm yield

$$
          an E_{\min}(2k_1 m)\le16 |m|^2 C_h
                 \qquad(16|m|^2 C_h\le n).
 \tag{47}
$$

Now $2k_1$ is invertible modulo each allowed $3^J$. Thus if (44) fails, the momentum lattice modulo $3^J$ contains a low state in every residue class with a bound quadratic in the representative before multiplication by this common unit. This is a finite-volume dispersion bound on true neutral Wilson states. It does not bound physical momentum by a small number because the integer $k_1$ can be large. The proof leaves open both the invariant excitation in (44) and a family of soft moving phases as in (47).

## 12. The moving phase on the original thermal cube

This section and §§13–14 address the second branch directly, using [tilts and heat §17a](tilts-and-heat.md) for a bounded thermal row and [joint slit loss §§1–3](joint-slit-loss.md) for the conditioning on two spatial walls. Assume throughout a sequence in (41) with a fixed h and

$$
                n c_{\rm inv}\longrightarrow\infty .
 \tag{48}
$$

This is the case in which the invariant sector admits no subsequence at the energy scale $1/(an)$. We will require $3^{J_n}\mid 6n$ with $J_n\to\infty$ for the diffuse angular limit. For any one finite estimate it suffices to choose a sufficiently high fixed divisibility and then take n large. Integer n approaching a prescribed physical size can be rounded to multiples $3^{J_n}=o(n)$ if the input hypotheses are available on those meshes. No divisibility is inferred from the purity floor. The cube used for the following conditional argument has native side $M=6n$ and the original returning coupling, including when it is a smaller comparison cube.

Use the neutral momentum $(2k_1,0,0)$ from (47), with an eigenvector at its minimum. Let $\psi_i$ be its Haar-space unit eigenvector and $R_1$ reflection in the first spatial coordinate. Conjugation followed by $R_1$ is an antiunitary involution preserving this eigenspace. Applying it to the real and imaginary parts in that real structure gives a choice with $R_1\psi_i=\bar\psi_i$. Write $P=P_{X_*}$ in Haar space, $\lambda_i=e^{-a E_i}$, $Z_b=\operatorname{Tr}P^b$, and define

$$
 r^2(x)=P^{M-1}(x,x),\qquad
 v(x)=\frac{\sqrt{Z_{M-1}}\,\psi_i(x)}{r(x)},\qquad
 dm_b(x)=P^b(x,x)\,dx/Z_b .
 \tag{49}
$$

Thus $|v|^2m_{M-1}=|\psi_i|^2 dx$. Denote $B_0=27/h$. From $Z_n\le B_0$ and (47),

$$
              |v|\le\sqrt{B_0}\,\lambda_i^{-(M-1)/2}
                        \le\sqrt{B_0}\,e^{48C_h}.
 \tag{50}
$$

All estimates below apply at the fixed cutoff first. The row v has the same momentum, electric class and reflection as $\psi_i$.

### Concentration of its modulus

Let $\pi=|\psi_0|^2 dx$. In a simultaneous translation and center eigenbasis, each $|\psi_j/\psi_0|$ belongs to the invariant neutral space, with one-step Dirichlet cost at most $c_j=1-\lambda_j$. Therefore

$$
 \big\||\psi_j|^2dx-\pi\big\|_1\le 2\sqrt{c_j/c_{\rm inv}} .
$$

This is (45) with full absolute difference, and does not require the eigenstate itself to be neutral. With $g(b)=\log Z_b$, convexity gives

$$
 \sum_j\frac{\lambda_j^{M-1}}{Z_{M-1}}c_j
       \le -g'(M-1)\le \frac{\log B_0}{M-1-n}.
$$

By convexity of the norm and Cauchy, $\|m_{M-1}-\pi\|_1$ is at most twice the square root of the last bound divided by $c_{\rm inv}$. Also $m_M\le (Z_{M-1}/Z_M)m_{M-1}$, since the diagonals decrease in powers, and $Z_{M-1}/Z_M\le\exp[\log B_0/(M-1-n)]$. Using $c_i\le8C_h/n$ from the variational bound preceding (47),

$$
           \int\big||v|^2-1\big|\,dm_M
                           \le C(h)(n c_{\rm inv})^{-1/2}.
 \tag{51}
$$

By (48) the modulus tends to one in probability. Spatial translation invariance makes the phase law invariant under rotations of order at least $3^{J_n}$, since $2k_1$ is a unit modulo three. In particular the law of v on the genuine thermal slice tends weakly to uniform angular measure on the unit circle. This follows by averaging a continuous test over those finite rotations and using (50)–(51).

### A single native step

Write $u(x)=P^{(M-1)/2}(x,\cdot)/r(x)$. This row has norm one and

$$
 \int r(x)P(x,y)r(y)\|u(x)-u(y)\|^2\,dx\,dy
      =2(\langle r,Pr\rangle-Z_M)\le 2(Z_{M-1}-Z_M).
$$

The two-slice probability at neighboring times has density $P(x,y)P^{M-1}(y,x)/Z_M$, at most $r(x)P(x,y)r(y)/Z_M$ by row Cauchy and positivity. The coordinate of u on $\psi_i$, with complex conjugation if needed, gives v after multiplication by $\sqrt{Z_{M-1}}\lambda_i^{-(M-1)/2}$. For each $m\ge1$ set

$$
      W_m(x)=\Im v^{[m]}(x),\qquad
      \mathbb E_M |W_m(X_0)-W_m(X_1)|^2\le C(h)m^2/n .
 \tag{52}
$$

The bound follows from (50), the ratio bound after (51) and the radial map of (43). In fact at native distance k up to $M-1$ the same estimate holds multiplied by k. The thermal correlation of a real bounded slice function W is a sum of $\lambda_j^k\lambda_l^{M-k}|\langle\psi_l,W\psi_j\rangle|^2/Z_M$, and hence is convex in k. The term from a null eigenvalue at an endpoint is nonnegative, preserving discrete convexity there. The loss is twice the drop of this sequence from its first term. This proof never divides the error in (51) by a mesh step.

## 13. A phase cannot be read as a difference from the two halves

Condition on both complete tangential walls at spatial coordinate $0,M/2$, for all times. Write Z for their values, with the original Wilson wall probability. The two private half-histories X and Y, after reflecting one of them, are independent with the same conditional law. The split uses all normal links on the corresponding private side. Every plaquette is confined to one side or the walls. The real functions $W_m$ are skew under the exchange of X and Y, since $R_1 v=\bar v$.

For any real A on one half and the walls, even using its whole time history,

$$
 \mathbb E_M e^{i s(A(X,Z)-A(Y,Z))}
             =\mathbb E_Z|\mathbb E(e^{i s A(X,Z)}\mid Z)|^2\ge0 .
$$

For each fixed m, (51) and the angular law give

$$
 \lim \mathbb E_M\cos(3W_m)
   =\frac{1}{2\pi}\int_0^{2\pi}\cos(3\sin\theta)\,d\theta
   \le 1-\frac94+\frac{81}{64}-\frac{729}{2304}
                         +\frac{6561}{147456}<-\frac14 .
$$

The inequality uses the upper Taylor polynomial of degree eight for cosine, obtained by successive integration starting from $\cos x\le1$, and the even angular moments $\binom{2j}{j}/4^j$. Since $\cos(3x)$ is 3-Lipschitz, the limiting lower bound on the distance in $L^2$ from $W_m$ to every such difference is $1/12$. Orthogonal projection to the skew space also reduces the distance to any sum of separate half functions to this case. This excludes arbitrarily large canceling summands even with complete common wall information, under the specific angular hypothesis here.

In the notation of [joint slit loss §1](joint-slit-loss.md) write

$$
 W_{m,t}(X,Y)=a_{m,t}(X)-a_{m,t}(Y)+K_{m,t}(X,Y),\qquad
 a_{m,t}(X)=\mathbb E[W_{m,t}(X,Y)\mid X,Z].
$$

The dependence on the common walls is suppressed. Both rows of $K_{m,t}$ are centered under the conditional law, and the functions can use just the private data at t once Z is specified. The subtraction is the orthogonal projection residual in the conditional product space, the same operator on whole histories at all times. Thus its squared increment is bounded by the squared increment in (52). The preceding argument also gives $\liminf\|K_{m,0}\|_2^2\ge1/144$.

## 14. Many genuinely joint directions on the same conditional wall

The separate lower bounds in §13 could conceivably all be realized by the same few conditional directions, whose coefficients vary with the walls. Here this possibility is excluded by a finite sample argument. For every fixed r there exists a finite integer $m_r$, independent of n, with the following property. At time zero let $P_Z$ range over real orthogonal projections of rank at most r on the centered conditional private slice space. Put

$$
 D_r(Z)=\inf_{P_Z}
       \sum_{m=1}^{m_r}\|(I-P_Z\otimes P_Z)K_{m,0}\|_{L^2(X,Y\mid Z)}^2 .
$$

Then

$$
            \lim_{\epsilon\downarrow0}\limsup
                    \Pr_Z\{D_r(Z)\le\epsilon\}=0 .
 \tag{53}
$$

The limits concern the families in §12, including (48) and angular divisibility. The probability in (53) is the original wall law. A countable dense list of finite tuples of continuous functions of the raw slice, centered and orthogonalized conditionally, suffices to take the infimum. This gives measurability and near-minimizers. The separable conditional spaces are on compact link configurations at each cutoff.

### The finite sample

Let $N$ be a finite Ramsey number for a clique of size $2(r+3)$ in $2(3r^2+1)$ edge colors, and set $m_r=\binom N2$. Only finiteness is needed. It follows by repeatedly retaining the largest same-color neighborhood of a selected vertex, until sufficiently many selected vertices have the same forward color. Suppose (53) failed. On a subsequence restrict to a wall event of probability at least $\xi>0$ on which the indicated sum for a measurable projection tends uniformly to zero. At each such Z sample N independent private histories with the true conditional law. For distinct a,b evaluate the phase row $v_{ab}$ from the two private slices at zero as if they were the reflected halves. Then $v_{ba}=\bar v_{ab}$. Use $W_{m,ab}=\Im v_{ab}^{[m]}$.

Take a convergent subsequence in law of this finite array by (50). Every limiting off-diagonal entry lies on the unit circle and has zero probability of being real. Indeed each pair before restricting Z has the actual marginal of v, converging to uniform angular law. After restriction its probability on any event is at most $\xi^{-1}$ times that original probability. Thus the limits have the same null sets as far as zero probabilities of the original limiting law are concerned. We do not assume independence of pairs after averaging the walls.

For each m the sampled matrix $W_m$, setting its diagonal to zero, differs by an error tending to zero in probability from the sum of an additive skew matrix and a skew matrix with a common rank-r basis in both slots. This follows by summing the conditional squared errors over the finitely many distinct pairs. For the approximating kernel use the finite-rank expansion with a real skew coefficient matrix, so its diagonal at identical arguments is zero. In particular the following two closed rank conditions hold almost surely in the limit.

1. The matrix $W_1$ has rank at most $r+2$, since the additive part has rank at most two.
2. The matrix whose rows are oriented triangles and whose columns are m, with entries $W_{m,ab}+W_{m,bc}+W_{m,ca}$, has rank at most $r^2$. The additive terms cancel, and all other columns arise by applying the same triangle map to the common tensor space.

### Why these ranks are incompatible

Write $v_{ab}=e^{i\theta_{ab}}$ for the limiting entries. Color an unoriented edge by $\cos\theta_{ab}$, and orient it by the sign of $\sin\theta_{ab}$. For each distinct cosine c form the skew array $S_c$ with signed entries $+1,-1$ on that color and zeros elsewhere. Then

$$
               W_m=\sum_c \sqrt{1-c^2}\,U_{m-1}(c)\, S_c ,
$$

where $U_j$ is the Chebyshev polynomial of the second kind. All c lie strictly inside $(-1,1)$. Because there are at most $m_r$ colors, the coefficient matrix spans the color space by polynomial interpolation. The matrix of triangle circulations of the $S_c$ therefore has rank at most $r^2$ by condition 2.

Choose basis rows of this last matrix. At most $3r^2$ colors occur on their triangles. Every other color has identically zero circulation on all triangles. In a complete graph this means $(S_c)_{ab}=b_a-b_b$, by fixing one reference vertex. This is the elementary gradient criterion also used in [joint slit loss §1](joint-slit-loss.md). A nonempty array of this form with values $0,\pm1$ is a complete cut between two nonempty classes. Two nontrivial cuts in a complete graph cannot have disjoint edge sets. Indeed if a second cut never separates vertices from opposite classes of the first, it must be constant. Consequently there are at most $3r^2+1$ cosine colors.

Now refine each color by the sign on the forward edge in the sampled order. The choice of N gives $2(r+3)$ ordered vertices with a common forward value z of $v_{ab}$, and $\Im z\ne0$. Restrict $W_1$ to odd-numbered rows and even-numbered columns of this list. After division by $\Im z$ the resulting $(r+3)$-square matrix has entries $+1$ on and above the diagonal, $-1$ below. Differences of adjacent rows give pivots in the first $r+2$ coordinates, and the last column is nonzero. Its rank is $r+3$, contradicting condition 1. This proves (53).

### Consequence for one-step and longer temporal losses

In a single conditional half-history let $P_t$ denote projection onto its centered time-t private slice space, now viewed in the whole half-history space. For any nonnegative weights $b_k$ summing to one on a finite list of times, put $B=P_0(\sum b_k P_k)P_0$ on the initial centered space. The list and weights can depend on n. Use the actual conditional Wilson kernels as in [joint slit loss §2](joint-slit-loss.md). They preserve reality and the allowed interior gauge and sheet symmetries. The following argument also applies without restricting the single-half symmetries.

Let $P_{\rm slow}$ project onto the spectral range of B strictly above $1-\delta$, $0<\delta<1$. On the initial space $I-P_{\rm slow}\le (I-B)/\delta$. For any initial K among our kernels,

$$
 \|(I-P_{\rm slow}\otimes P_{\rm slow})K\|^2
 \le \frac2\delta\sum_k b_k
                     \|K_{m,0}-K_{m,k}\|^2 .
$$

In fact each tensor slot is tested by the one-leg loss to $P_k$, and $K_{m,k}$ belongs to the product of those two ranges. All norms here are conditional. Summing over m and averaging over the walls, (52) bounds the right side by $C(h,r)\sum_k b_k k/(n\delta)$. By (53), given any $\xi>0$, there is a constant $C(h,r,\xi)$ such that, in the limiting lower probability at least $1-\xi$, B has more than r directions of loss at most

$$
                       C(h,r,\xi)\frac{\sum_k b_k k}{n}
 \tag{54}
$$

whenever $\sum b_k k=o(n)$. Indeed choose a small threshold in (53) and use Markov's inequality for the displayed projection error with $\delta$ equal to (54). For a single native step these are distinct centered directions at the scale $O(a/T)$, in the same conditional half and at the same initial time. The assertion concerns common directions for the averaged list. A sum of pointwise losses at every time would cost the corresponding list factor.

The strengthening over two individually optimized slow directions comes from the full family of powers and the cancellation of the additive rows on triangles. It does not presume independence of a wall and the retained mode coefficients. Neither (53) nor (54) gives uniformity as r increases. A conditional spectrum with a growing number of soft levels at rates depending on the level is still allowed.

## 15. Two crosscaps select the exact invariant sector

The following argument is independent of the conditional alternatives in §§11–14. Here $c_{\rm inv}(X)$ denotes the least $1-\lambda$ on the orthogonal complement of the Perron state in the **neutral and exactly translation-invariant** subspace on spatial triple X. There is a finite-box implication that uses these costs only, together with a bound on a reference trace. It employs the power gain of [diagonal pressure](../diagonal-pressure.md) in a plane with two fixed spectator lengths.

**Geometry and antecedents.** [Mages and collaborators, Eq. (2)](https://arxiv.org/html/1512.06804) use a temporal join reflected through one spatial coordinate in four-dimensional gauge theory. Their numerical action differs from the Wilson action here. The exchange of channels on the Klein bottle gives a cylinder of twice the time circumference and half the transverse width with identifications at each end. See [Tang and collaborators, Fig. 2](https://arxiv.org/pdf/1708.04022#page=3) for the lattice geometry and [Caetano and Komatsu, §2.1](https://arxiv.org/html/2111.09901#S2.SS1) for the parity trace and the crosscap overlap. We need both site and link versions, as well as a few spectator translations.

Fix native time s, an even spatial side $x=2l$ and even spectator lengths u and v. Let $R_j$ reflect the x coordinate by $x_1\mapsto j-x_1$, $j=0,1$, with the usual inversion of a reversed link. Let $\nu$ range over the four spectator translations by zero or a half-period in each of the two axes. Define the raw integral

$$
 {\cal K}(s;x,u,v)=\frac18\sum_{j,\nu}
               \operatorname{Tr}\mathsf T_{(x,u,v)}^s R_j U_\nu .
 \tag{55}
$$

The twists here are real point transformations of the gauge data and have strictly positive joined integrals. There is no center projection in (55).

On the double temporal cover use tangential coordinates $z=(t,x_2,x_3)$ of periods $2s,u,v$, with $D=(s,\nu)$. The involution specifying the quotient is $(x_1,z)\mapsto(j-x_1,z+D)$. Every cell of the original integral occurs once per orbit. Write $\mathsf M=\mathsf T_{(2s,u,v)}$ with time now along $x_1$.

* For $j=0$ take the slab $0\le x_1\le l$. At each end its tangential field satisfies $X(z+D)=X(z)$, with product probability Haar on representatives. Call this boundary measure $b_\nu$. The magnetic plaquettes at an end occur in equal pairs, so a half weight on the cover gives their single quotient weight. Normal links and mixed plaquettes in the slab count once. The result is $\langle b_\nu,\mathsf M^l b_\nu\rangle$, evaluated by the kernel integral. The singular boundary measure becomes an ordinary vector after one transfer.
* For $j=1$ take the slab of complete layers $1,\ldots,l$. Each end has an additional half magnetic weight. The crossing normal links from this slab to its image can be denoted by $h(z)$, with $h(z+D)=h(z)^{-1}$. At either end integrate product Haar over their representatives and include one Wilson factor per orbit of tangential bonds $e:z\to z'$ for the plaquette

$$
             X_e(z)h(z')X_e(z+D)^{-1}h(z)^{-1}.
$$

Moving the representative by D preserves its real trace. This gives identical positive boundary functions $d_\nu$ at the two ends and the integral $\langle d_\nu,\mathsf M^{l-1}d_\nu\rangle$. Use $l\ge2$ so there is an interior step. There is no free normalization between the site and link versions.

The measures and weights of both ends are invariant under every tangential translation, since these commute with D and only permute representatives or invert the corresponding Haar variable. They are also invariant under all three center sheets on gauge-invariant arguments. Indeed each sheet can be represented by a $D$-invariant flat center shift. In additive mod-three notation replace a representative C by $(C+D^* C)/2$, which is in the same class since D is a translation and two is invertible. This preserves the equal-link constraint in $b_\nu$ and cancels in each displayed crossing plaquette of $d_\nu$. If the endpoint measure is used before gauge projection, the interior physical transfer implements the projection. Thus it is the **boundary functional**, including the weights, that has both invariances.

Write $b_x=\log L_{(x,u,v)}$, with $u,v$ fixed. The two formulas show that for every even $x\ge4$

$$
 f_x=e^{-x b_{2s}/2}{\cal K}(s;x,u,v)
       =a_0+\sum_{j>0} a_j \mu_j^{x/2},\qquad a_j\ge0 .
 \tag{56}
$$

Here the positive $\mu_j$ are the Perron-normalized eigenvalues of $\mathsf M$ **in the invariant neutral space** and $a_0$ is the ground coefficient. Coefficients depend on s, u, v and the cutoff but are independent of x. The link contribution includes the inverse of the corresponding positive raw eigenvalue in the coefficient. Equivalently compare powers relative to $x=4$, so no inverse operator on a boundary distribution is needed. The site expression uses one transfer on either side of the singular measure at that starting width. Null eigenvalues make no contribution. In particular for even $x\ge x_b\ge4$

$$
        0\le f_x-a_0\le
            e^{-c_{\rm inv}(2s,u,v)(x-x_b)/2}f_{x_b}.
 \tag{57}
$$

## 16. Comparing the same crosscaps to the ordinary Perron factors

Here N is a new starting mesh count. Suppose

$$
                       Z(N,2N,2N,2N)\le B,\qquad B>1 .
 \tag{58}
$$

Write $g=\log Z$, with the same argument order as for Z. The elementary enlargement (13) gives

$$
              g(N,X)\le\frac{X_1X_2X_3}{N^3}\log B,\qquad X_i\ge2N .
 \tag{59}
$$

We will choose $s=H N$ for a large fixed integer H. For $2N\le x,u,v\le 2\lambda N$ with fixed integer $\lambda\ge2$, let $U=B^{(2\lambda)^3}$ and take an integer $p>2U$. Require $u/2,v/2$ coprime to $p!$.

On the original time transfer, the average over the two x reflections in (55) is equal **inside the trace** to reflection $R_0$ followed by projection to momentum zero along x. Indeed all translates $U_jR_0$ with even j are conjugate by translations, and the same holds for all odd j. Averaging the two classes is averaging all translations. The spectator average retains exactly the even momentum indices in each spectator. On the resulting subspace $R_0$ is an involution commuting with the transfer. Control the possible negative contributions as follows.

* Any nonzero retained spectator momentum has order exceeding p in the translation group by the coprimality condition. If a simultaneous momentum and flux eigenstate had $1-\mu\le1/(2Np^2)$, its first p radial phase powers from (43) would give p distinct translation sectors, each with a state of multiplier at least $1-1/(2N)$. At time N their sum would be at least $p/2>U$, contradicting (59). The phase powers use the Perron Markov kernel and allow arbitrary electric character. Thus the absolute contribution of all these sectors to the normalized trace at s is at most $U e^{-(H-1)/(2p^2)}$.
* At zero momentum the sectors of nonzero electric flux in the x direction are exchanged with their opposites by $R_0$ and give zero trace. Among the remaining sectors take an eigenvector odd under $R_0$, with a definite electric character. Its third radial phase power is still odd, is neutral in all directions, and has exactly zero momentum. It is orthogonal to the Perron level, with cost at most nine times the original cost. Thus all negative terms at zero momentum have $1-\mu\ge c_{\rm inv}(x,u,v)/9$. Their absolute normalized sum is at most $U e^{-(H-1)N c_{\rm inv}(x,u,v)/9}$.

If these two upper bounds are each at most $1/4$, the Perron contribution of one proves

$$
      \tfrac12\le e^{-s b_x}{\cal K}(s;x,u,v)\le U .
 \tag{60}
$$

This step explains the link as well as the site reflection and the use of half-period translations. High-frequency characters of small order would otherwise survive this argument.

Fix $x_b=2N$ and a finite list of even x between $4N$ and $2\lambda N$. Require $H\ge\lambda$. The ordinary rectangular equality gives the useful exact normalization

$$
          e^{s b_x-x b_{2s}/2}
                   =\left(\frac{Z(x,2s,u,v)}{Z(2s,x,u,v)}\right)^{1/2}.
 \tag{61}
$$

By (59), (60) and (61), $f_x\ge1/(2\sqrt U)$ on the list and $f_{x_b}\le V^{3/2}$ with $V=B^{(2H)^3}$. The latter bound uses only the ordinary trace upper bound. Choose

$$
 H\ge\lambda,\quad
 U e^{-(H-1)/(2p^2)}\le\tfrac14,\qquad
 C_*\ge\max\{1,\,9\log(4U)/(H-1),\,\log(4V^2)\}.
 \tag{62}
$$

Suppose $N c_{\rm inv}\ge C_*$ on the spatial triples $(x,u,v)$ in the list and $(2s,u,v)$. Then (60) holds throughout the list. By (57) the error $f_x-a_0\le e^{-C_*} V^{3/2}\le1/(4\sqrt U)$ and hence $a_0\le f_x\le2a_0$. In particular

$$
       s b_x=\tfrac{x}{2} b_{2s}+\log a_0+\epsilon_x,\qquad
                      |\epsilon_x|\le\log(4U).
 \tag{63}
$$

The bound on $\epsilon_x$ is independent of H. The common constant $\log a_0$ may depend strongly on H and on the mesh. It must still be removed.

## 17. Removing the intercept by the subvolume gain

Define for $x<y$

$$
                  I(x,y)=N\,\frac{y b_x-x b_y}{y-x}.
$$

The ordinary pressure inequalities used for (13) give

$$
                  0\le I(x,y)\le\frac{N}{y-x}g(x,y,u,v).
 \tag{64}
$$

Indeed $0\le b_x/x-b_y/y\le g(x,y,u,v)/(xy)$. For $y\ge2x$ on the list in (63),

$$
          \left|I(x,y)-\frac{\log a_0}{H}\right|
                                    \le\frac{3\log(4U)}{H}.
 \tag{65}
$$

We compare two such pairs on the same s and spectators. For the larger pair $x=\lambda N,\ y=2\lambda N$, the normalized log trace in (64) is sublinear in $\lambda$ at bounded spectator lengths in units of N.

Here are the exact inputs to this last assertion. Give the same fine lattices auxiliary length unit $a'=1/N$. At every fixed even integer comparison side D greater than two, use the original coupling on all boxes. By (59) and time monotonicity,

$$
              0\le p_{\rm cube}(2)-p_{\rm cube}(D)\le2\log B
 \tag{66}
$$

in these units. For each of the four side enlargements, the Perron terms cancel in the pressure difference. The normalized log at the shorter time is divided by twice the spatial volume in the new units. Bound this by $\tfrac12\log B$ using (59). The bound is uniform over D. Thus [diagonal pressure (2), (6), §7](../diagonal-pressure.md) applies with reference length two. Its proof uses only the common coefficient and the two reference pressures, so D can be an auxiliary comparison length with $DN$ an even integer. For any sequence $N\to\infty$ satisfying (58) the same pressure input holds with the same coefficients for every such D. For fixed large $\lambda$ use $D=4\lambda$ and the envelope at scale $\lambda/(10M_0)$, where $M_0$ is the fixed spatial multiplier in that proof. The spectator lengths $u/N,v/N$ need only be at least two and at most D. Consequently for $u,v\in[2N,5rN]$, at fixed integer r with $\lambda\ge10r$,

$$
       \limsup_{N\to\infty}\ \frac{g(\lambda N,2\lambda N,u,v)}{\lambda}
                     \le C(B) r^2\lambda^{-\alpha},\qquad \alpha=10^{-5}.
 \tag{67}
$$

First fix r and $\lambda$, then take N large. Only after the fine limit is the uniformity of the constants in $\lambda$ used. The auxiliary rescaling does not assert any matching on the changed boxes. Equivalently, if the upper bound with any fixed slack failed for arbitrarily large N and varying couplings obeying (58), that very sequence would contradict the cited envelope.

### A finite list testing only the exact invariant sector

One obtains the following implication on the original fine lattices. Fix $B>1$ and a large starting count N satisfying (58). The list here depends on B and N alone.

1. Put $B'=e^3B^{125}$, choose an integer $q\ge2B'$ and an integer $r\ge4$ so large that $B'2^{1-r/3}\le q! w_q^*$ with (26). These choices are independent of the next lengths.
2. Choose a fixed even $\lambda\ge10r$ large enough for the right side of (67) to be below $1/(20r)$. Take U as in §16 and $p>2B^{(2\lambda+1)^3}$ so the slightly larger interval in §18 is also covered. Choose H and $C_*$ by (62), increasing H first to ensure $6\log(4U)/H\le1/(10r)$.
3. Let $L_-$ and $L_+$ be the least even integers at least $4N$ and $4rN$, respectively, whose halves are one modulo $p!$. Thus $L_-/N\to4,\ L_+/N\to4r$ and these lengths are at most $5N,5rN$ on the fine tail. In particular $L_+\ge2L_-$.
4. Take each of the three spectator pairs $u,v\in\{L_-,L_+\}$ up to order. The spatial triples to test are

$$
    (x,u,v),\qquad
    x\in\{L_-,L_+,\lambda N,2\lambda N,2HN\}.
 \tag{68}
$$

Suppose $N c_{\rm inv}(x,u,v)\ge C_*$ on all of them. For all sufficiently large N, (64)–(67) imply

$$
 I(L_-,L_+)\le I(\lambda N,2\lambda N)+\frac{6\log(4U)}{H}
                       \le\frac1{5r}.
$$

Now use $L_-$ as time. Exchange it with the side being enlarged and use monotonicity in the new time to obtain

$$
 \begin{split}
 g(L_-,L_+,u,v)
     &\le g(L_-,L_-,u,v)+L_+ b_{L_-}-L_- b_{L_+}\\
     &=g(L_-,L_-,u,v)+\frac{L_+-L_-}{N}I(L_-,L_+)
       \le g(L_-,L_-,u,v)+1 .
 \end{split}
 \tag{69}
$$

Apply to the three spatial directions using the three pairs in (68). From (59) at the small triple,

$$
                       Z(L_-,L_+,L_+,L_+)\le B' .
$$

Cool to time $L_+/2$, a factor at least $r/3$. The argument of (31)–(32) gives (20) for q at time $L_+/2$. Thus with $aN\to T>0$ and the matching and boost assumptions of §6 the physical gap is at least $1/(4qrT)$. This is a fixed finite collection of **invariant-sector** lower bounds and one unprojected trace upper bound. No lower bound is imposed on the rest of the spectrum in any box.

Conversely, suppose the full thermal cost is bounded as in (58) and the gap certificate at the final shape fails. For large N some triple in (68) must have

$$
              c_{\rm inv}< C_*/N,\qquad
               aN E_{\rm inv}\le 2 C_* .
 \tag{70}
$$

This is the energy of an actual nonconstant, zero-electric, zero-momentum state, including invariance under unit lattice translations. The second inequality holds once $N\ge2C_*$. In the physical application a strict margin or a common cofinal choice of the estimates is understood. In particular a gapless branch with uniformly bounded log cost as the physical T grows would require a tower of boxes carrying exact invariant excitations on the scale $1/T$, even if (47) is realized on the original cubes. The lengths and thresholds obtained here are very large. Without a common B, (70) has no asserted uniform rate in T. The argument does not give the requisite lower bounds on $c_{\rm inv}$ for the Wilson trajectory.

### A fixed rank independent of the starting cost

For (68)–(70) one can cap the required rank at 216, at the price of changing the choice of r before choosing $\lambda,H,p$. This variant uses the invariant estimate at the final spatial triple already in (68). Keep $B'=e^3B^{125}$. Choose an integer $p_*>2B'$ and $q=216$. Require $r\ge4$ large enough for

$$
            B'\exp[-(r/3-1)/(2p_*^2)]\le216!\,w_{216}^* .
$$

Then choose $\lambda,H,p$ as before, ensuring $p\ge p_*$. Up through (69) the proof is unchanged. At the final spatial triple each cyclic translation length is twice an integer coprime to $p!$. Thus any joint momentum has order at most two or greater than $p_*$. For the latter, the radial powers used in §16 and $Z(L_-,L_+,L_+,L_+)\le B'$ give Dirichlet cost at least $1/(2L_-p_*^2)$.

For each fixed joint momentum and electric flux there is at most one state of cost strictly below $c_{\rm inv}/4$. This is [neutral flux (2)–(3)](../neutral-flux.md) for the product of the center and translation groups. In detail let $F=(f_1,f_2)^T$ consist of two orthonormal states of this same character in Perron coordinates. The matrix $Q=FF^*/|F|$, zero at a zero, is invariant. It has mean squared Hilbert–Schmidt norm two, and its mean has norm at most one by testing against a matrix C and bounding $\int |C^* F|\le\|C\|_{\rm HS}$. Its pointwise squared difference costs at most twice the squared difference of F by the rank-one formula. Hence $c_{\rm inv}\le2(\mathcal E(f_1)+\mathcal E(f_2))$. There are at most $2^3\cdot27=216$ characters in the first momentum case. On (68) the cost at least $c_{\rm inv}/4$ also exceeds $1/(2L_-p_*^2)$. All levels beyond the first 216 consequently have that last lower bound. Cooling from $L_-$ to $L_+/2$ now gives the required tail and (20). The original r choice, without using this last restriction, is retained in §§18–20.

## 18. How many different energies must the invariant sector supply?

There is a stronger alternative to (70) along a sequence with $N\to\infty$, (58), and failure of the final-shape test (20) of §17. Choose $B,q,r,\lambda,p,L_\pm$ as in §17. The argument in (69) and the cooling step show that at least one of the three spectator pairs has

$$
 I(L_-,L_+)>1/(5r),\qquad I(\lambda N,2\lambda N)\le1/(10r)
 \tag{71}
$$

on the fine tail. Choose this pair on a subsequence and keep it throughout. No invariant spectral assumption was used to deduce this necessary difference from failure of that test.

There are now two possibilities.

* There are spatial triples $(x,u,v)$ on a subsequence, $3N\le x\le(2\lambda+1)N$, with $N c_{\rm inv}(x,u,v)\to0$. Thus the first invariant excitation is at $o(1/(aN))$ on bounded aspect ratios.
* Otherwise the crosscap spectral measure in (56) on $(2HN,u,v)$ must sample an interval of different **positive rescaled energies** $aN E/(2H)$ as H increases, of width at least $1/(10r\lambda)$ up to arbitrary endpoint losses. For each fixed number of distinct energies one can use one sufficiently large but fixed H before the large-N limit. The rates permitted by this alternative depend on that number.

Here is the proof of the second assertion. Suppose

$$
 N c_{\rm inv}(x,u,v)\ge d>0,\qquad
               3N\le x\le(2\lambda+1)N
 \tag{72}
$$

on the chosen tail. In particular no gap bound on the elongated triple $(2HN,u,v)$ is being used.

### A differentiable limiting Perron term

For integer x put $z=x/N$ and define

$$
               b_N(z)=N\big[b_x-(x/(2N))b_{2N}\big].
$$

This subtraction is linear in z. On $3\le z\le2\lambda+1$, $b_N$ is uniformly bounded by (64) and (59). It is convex on the grid, since $b_x$ is the limit of $t^{-1}\log{\cal R}(t,x,u,v)$ as $t\to\infty$ at this cutoff, and transfer in x gives log convexity. After linear interpolation and a subsequence, it converges locally uniformly in the interior to a convex b.

We need that b is differentiable. At time $HN$ retain only neutral states with even spectator momentum indices, leaving x momentum unrestricted. Let ${\cal R}_*(HN,x,u,v)$ denote the raw projected trace. Use the grid of odd x congruent to one modulo $p!$ from §17. Its spacing $p!/N$ in z tends to zero. Since $x$ is odd and has no prime divisor at most p, every nonzero surviving joint momentum has order exceeding p. By the phase-power argument of §16 its Dirichlet cost is at least $1/(2Np^2)$. The zero-momentum states above the Perron level cost at least $d/N$ by (72). With $d_0=\min(d,1/(2p^2))$ and $U_0=B^{(2\lambda+1)^3}$,

$$
 0\le \log{\cal R}_*(HN,x,u,v)-HN b_x
                         \le U_0 e^{-d_0(H-1)} .
 \tag{73}
$$

In the x transfer, ${\cal R}_*(HN,x,u,v)$ is a positive sum of spectral exponentials in x with constants independent of x. To see the sign, use the first case of §8. The spectator half shifts only change the spatial torus of that transfer. For each such torus and each choice of the two remaining magnetic fluxes, the average over the center shift on the old x cycle is the ordinary zero-character projection for its new temporal join. This is a commuting projection given by a flat center shift. The other coefficients are positive averaging weights. Thus real interpolation in x gives a positive sum, even though its spectral multiplicities need not be integers. For $H\ge2$ define the real function

$$
        F_{N,H}(z)=\frac1H\log{\cal R}_*(HN,zN,u,v)
                                   -\frac{zN}{2} b_{2N}.
$$

It is convex and uniformly bounded on compact subintervals of $(3,2\lambda+1)$, by (73) on a dense grid and convexity. More explicitly, on a slightly larger closed interval bound from above by a chord between exterior grid points, and from below by an extrapolated secant between two separated grid points to the left. The same bounds give a common interior Lipschitz constant L. The values at the grid points and this Lipschitz bound give, on a compact interior interval,

$$
 \limsup_N \|F_{N,H}-b\|_\infty\le U_0 e^{-d_0(H-1)}/H .
$$

Also $F_{N,H}''\le C H$ on a slightly smaller interval, with C independent of H. In fact $e^{H F_{N,H}}$ is a positive sum of exponentials in z. Weight its exponents by their proportions at z. The moment generating function at $\pm1/H$ is bounded by $e^L$, so their second moment is at most $2H^2 e^L$. The second derivative is their variance divided by H. Use sufficiently large H for the two test points to stay inside the larger interval.

It follows that the centered second difference of b with step h is at most $CHh^2+4U_0 e^{-d_0(H-1)}/H$. Taking $H=\lceil h^{-1/2}\rceil$ and dividing by h shows that the left and right derivatives agree. Thus the convex function b is continuously differentiable in the interior. This argument uses the discrete momentum selection on the dense grid only for (73), and no assumed continuum differentiability.

### The cap energy measure

By (71) the slopes of b on $[4,4r]$ and $[\lambda,2\lambda]$ differ by at least $1/(10r\lambda)$. Indeed the intercept of the secant on $[z,w]$ is $b(z)-z[b(w)-b(z)]/(w-z)$, the limit of I. Convexity bounds the difference of the two intercepts from above by $\lambda$ times the difference of the two slopes, since the slope on $[4,\lambda]$ is at least that on $[4,4r]$. In particular b cannot be affine.

Choose any increasing sequence of integers $H\to\infty$. At each H, (60) holds for all even x under consideration once H is sufficiently large, by (72) and the same spectator argument with $U_0$. Write $f_x$ as in (56), and define

$$
      d_{N,H}=N\left(\frac{b_{2N}}2-\frac{b_{2HN}}{2H}\right).
$$

These numbers are nonnegative and bounded independently of H and N by (64) and (59). More explicitly $d_{N,H}\le g(2N,2HN,u,v)/(4H)$. At even mesh arguments $z=x/N$,

$$
       \frac1H\log f_x=b_N(z)+z d_{N,H}+O(\log(2U_0)/H).
 \tag{74}
$$

Take a further subsequence in N for the bounded numbers $d_{N,H}$ at every fixed H, and then a subsequence of H for which their N-limits converge to $d_\infty$. Each $f_x$ decreases with x, so $b(z)+z d_\infty$ is nonincreasing.

For fixed $z\in(4,2\lambda)$ round $x=zN$ to an even integer. Use the probability weights $\{a_j\mu_j^{x/2}/f_x\}$ of (56), including the Perron mass. Their energy reading is

$$
         Y_j=-\frac{N}{2H}\log\mu_j=\frac{aN E_j}{2H}.
$$

For each fixed $\epsilon>0$, on these ordered subsequences,

$$
        \Pr_x\big\{|Y_j+b'(z)+d_\infty|>\epsilon\big\}
                       \ \longrightarrow\ 0 .
 \tag{75}
$$

Indeed the exponential moments with exponents $\pm H h$ are the ratios $f_{x\mp hN}/f_x$ for allowed changes in width. First take a small positive h in the interior and round the increments to even integers. Equation (74) gives the limiting log moments divided by H as $b(z\mp h)-b(z)\mp h d_\infty$, in the order N first and H second. The slopes differ from the tangent slope by less than $\epsilon/2$ for h small. Exponential Markov bounds then prove (75). This uses the positive spectral weights of the actual invariant transfer. An upper bound for a signed trace alone would be insufficient.

The continuous function $-b'(z)-d_\infty$ takes nonnegative values through an interval of length at least $1/(10r\lambda)$, up to the stated endpoint losses. Choose any finite collection of distinct positive interior values, with disjoint neighborhoods. By (75), at one sufficiently large fixed H and then sufficiently large N there must be a level in each of these neighborhoods. All measurements use the same spatial transfer on $(2HN,u,v)$, with different widths of propagation between identical crosscaps. This proves the claimed alternative. It distinguishes an accumulation of quasi-vacua from a genuine spread of the invariant spectrum, while leaving both open on the physical trajectory.

## 19. A finite spectral window on the crosscap measurement

There is a direct quantitative version of the distinction in §18 that does not require (72). Keep the spectator pair in (71), put $x=L_-$, $y=L_+$, $w=\lambda N$, and take any sufficiently large H as in (62) with $6\log(4U)/H\le 1/(20r)$. In this section we impose no bound involving $C_*$. There is the following alternative.

* At one of $x,y,w,2w$ the original spatial transfer with those spectators has an **odd**, neutral, exactly translation-invariant trial function of cost at most $9\log(4U)/[(H-1)N]$. The same energy upper bound in Dirichlet units holds on the odd invariant spectrum.
* On $(2HN,u,v)$ the invariant crosscap measure at width x has probability at least $1-e^{-H/(160r)}-e^{-H}$ in the window

$$
       \frac1{160r\lambda}
                 \le \frac{aN E}{2H}
                 \le 1+50r^2\log B .
 \tag{76}
$$

Indeed if (60) fails at a tested width, the nonzero spectator terms have total magnitude at most $1/4$. Some zero-momentum odd state must then have $1-\mu\le\log(4U)/[(H-1)N]$, by the same thermal tail estimate as in §16. Its third phase power gives the first alternative.

Otherwise use (56) with $F(z)=\log f_z$ at the allowed native widths z, and set

$$
                  J(x,y)=\frac{yF(x)-xF(y)}{y-x}.
$$

By (60), $J(x,y)$ differs from $H I(x,y)$ by at most $3\log(4U)$ when $y\ge2x$. The term from the new Perron factor cancels. Equation (71) gives $J(x,y)-J(w,2w)\ge H/(20r)$. Since F is decreasing and $2x\le y<w$,

$$
                   J(x,y)-J(w,2w)\le 2[F(x)-F(w)] .
$$

With $Y=aNE/(2H)$ distributed by the positive spectral weights of (56) at x, this gives

$$
     \mathbb E_x e^{-H(w-x)Y/N}=f_w/f_x\le e^{-H/(40r)} .
$$

Hence $\Pr_x\{Y<1/(160r\lambda)\}\le e^{-H/(160r)}$, with slack. In the opposite direction, (59) and (61) give the sharper bound

$$
          f_{2N}\le U\exp(25Hr^2\log B),\qquad f_x\ge1/(2\sqrt U).
$$

Here the side $2HN$ is the only long spatial side in the trace in the numerator of (61). The spectator lengths are at most $5rN$. Choose H also with $\log(2U^{3/2})\le H$. Then $x-2N\ge2N$ and
$\mathbb E_x e^{H(x-2N)Y/N}=f_{2N}/f_x$ give the upper tail $e^{-H}$ in (76).

Thus a failure of the original gap test at bounded cost requires either a very low odd invariant mode on a bounded list or a positive band visible between actual, equally weighted crosscap boundaries. The probability in (76) contains the spectral overlaps of those boundaries. It is not a thermal probability with equal weights on the invariant levels. In particular (76) alone supplies no absolute lower bound on a matrix element of a fixed compact preparation.

## 20. A local cost on the genuine invariant amplitudes

The band in (76) has a consequence for a single physical Wilson step. Use the second alternative of §19, $x=2l=L_-$, the transfer $\mathsf M$ of (56), its Perron value L, and $P=\mathsf M/L$. Write $B_{0,\nu}=b_\nu,\ B_{1,\nu}=d_\nu$ for the actual site and link boundary functionals of §15. For each of the eight labels $\iota=(j,\nu)$, set

$$
 m_\iota=\left\lceil\frac{l-j}{2}\right\rceil,\quad
 G_\iota=(8L^j)^{-1/2}P^{m_\iota} B_{j,\nu},\qquad
 {\cal N}=\sum_\iota\|G_\iota\|^2 .
$$

The kernels act on the two positive boundary types by their original Haar integrals. These are nonnegative neutral amplitudes invariant under every spatial translation of the new transfer. They use widths x or $x+2$ to avoid a noninteger power in preparing an amplitude. Relative to the spectral weights that sum to $f_x$, each squared amplitude has the additional factor $\mu_j^\epsilon$ with $\epsilon=2m_\iota-(l-j)\in\{0,1\}$, where the multiplier here is that of the spectral level. This factor is at most one everywhere and tends uniformly to one on the band (76), at fixed parameters as N grows.

Take H large enough that the band probability is at least $3/4$. Then $f_x/2\le{\cal N}\le f_x$ on the fine tail. In particular

$$
 \frac{H}{320r\lambda N}\ \le\
 d_{\rm cap}:=\frac1{\cal N}\sum_\iota
        \langle G_\iota,(I-P)G_\iota\rangle
 \ \le\ \frac{C(B,r)H}{N}.
 \tag{77}
$$

On the band, $1-\mu\ge H/(160r\lambda N)$ by (76) and $1-e^{-w}\ge w/2$ for $0\le w\le1$, and the rounded amplitudes retain at least $f_x/2$ there. For the upper bound use $1-\mu\le-\log\mu$ and Jensen,

$$
 \mathbb E_x(-\log\mu)\le
          \frac{\log(f_{2N}/f_x)}{x/2-N}.
$$

The estimates after (76) bound the numerator by $C(B,r)H$. Thus both estimates in (77) concern the actual propagation time and the same amplitudes.

For a local form use $\psi>0$ for the normalized Perron function on this spatial torus and $F_\iota=G_\iota/(\sqrt{\cal N}\,\psi)$. Then $\|F\|^2_{L^2(\psi^2 dx)}=1$. With the Markov transition $\psi^{-1}P\psi$ let $X_0,X_1$ be a stationary adjacent pair. In temporal parallel frames use the real ambient Gaussian splitting of [thermal closure (3)–(4)](../thermal-closure.md) on this step. Write $b_{\rm W}=\beta/3$, $Z_s$ for the Gaussian surface at fraction s, and $R_sR_{1-s}\,dZ$ for its vacuum law. Define $h_s(Z)=\mathbb E_{\rm vac}[F(X_0)\mid Z_s=Z]$. The squared prediction obeys

$$
 \frac1{b_{\rm W}}\int_0^{1/2}\!\!\int R_sR_{1-s}
        \sum_e\|\nabla_{Z_e}h_s\|^2\,dZ\,ds=d_{\rm cap}.
 \tag{78}
$$

Indeed $R_s h_s$ and $R_s$ evolve by the forward heat operator $\Delta/(2b_{\rm W})$, and $R_{1-s}$ by its backward counterpart. The product rule and integration by parts give the displayed integrand as the negative slope of $\int R_s R_{1-s}\|h_s\|^2$. At zero the prediction recovers F. At one half the squared norm equals $\sum_\iota\mathbb E_{\rm vac}[\bar F_\iota(X_0)F_\iota(X_1)]=1-d_{\rm cap}$ by the reflection and conditional independence of the two ends. This is the half-step computation also used in [tilts and heat (R12)](tilts-and-heat.md). At fixed cutoff all original amplitudes here are bounded after one step on the compact slice. One may integrate from positive fractions and take the endpoint by concentration. The site gauges on the raw slice have not been removed from the physical operator.

The integral for the three links out of any one tangential site is exactly $d_{\rm cap}/(2HNuv)$ by translation invariance. Consequently, in that one-site version of (78) and with the additional factor $a^{-4}$, the result is bounded above and below by positive constants times $(aN)^{-4}$. The constants depend on the fixed B, r and $\lambda$. This is a relative-amplitude cost at the full observed surface, with true positive invariant preparations. It does not say that the score can be computed from just one site. Neither summand in the spectral definition of (77) needs a replica with a prescribed magnetic background.

The integrand is also a link prediction. Let $\mathbb E_\iota[\cdot\mid Z]$ denote the backward vacuum continuation tilted by the single positive factor $F_\iota(X_0)$, with its own normalization given Z. Differentiating the Gaussian convolution yields

$$
 \nabla_{Z_e}\log h_{\iota,s}
    =\frac{b_{\rm W}}s\left[
            \mathbb E_\iota[X_{0,e}\mid Z]-
            \mathbb E_{\rm vac}[X_{0,e}\mid Z]\right] .
$$

Thus (78) integrates the squared difference of these conditional means with weight $b_{\rm W}h_{\iota,s}^2 R_sR_{1-s}/s^2$, summed over the labels. Both means use the same complete surface. This is the indicated heat interpolation of a relative amplitude. Away from the midpoint its weight need not equal the marginal of a symmetric closed circle.

### A persistent difference of probability laws

The positive caps also give a large difference between actual slice laws, visible without unbounded tests. With $d\pi=\psi^2 dx$ set

$$
 d\nu_k=\frac{\sum_\iota (P^k G_\iota)^2\,dx}
                  {\sum_\iota\|P^k G_\iota\|^2},\qquad k\ge0 .
$$

Each component uses the same boundary at the two ends of the cylinder, with the original positive Wilson weights and width increased by $4k$ from its rounded width. Their mixing probabilities are proportional to the displayed squared norms. The normalized ground weight at $k=0$ is at most $2 e^{-H/(160r)}$ by the lower-tail proof of (76), since the width roundings do not change the Perron term. Jensen for the normalized spectral weights in (77) gives $\sum_\iota\|P^kG_\iota\|^2/{\cal N}\ge(1-d_{\rm cap})^{2k}$. Therefore

$$
 \operatorname{Aff}(\nu_k,\pi)=\int\sqrt{d\nu_k\,d\pi}
        \le 4 e^{-H/(320r)}(1-d_{\rm cap})^{-k}.
 \tag{79}
$$

Indeed the square root of the sum of squares is at most the sum of the eight nonnegative amplitudes, and the sum of their ground overlaps is at most $\sqrt8$ times the Euclidean norm of those overlaps.

Write C for the upper constant in (77). For sufficiently large N after H is fixed, all integer $0\le k\le N/(1280r C)$ satisfy

$$
 \operatorname{Aff}(\nu_k,\pi)\le 4 e^{-H/(640r)},\qquad
 D_{\rm KL}(\nu_k\Vert\pi)\ge H/(320r)-2\log4 .
$$

Use $-\log(1-d_{\rm cap})\le2d_{\rm cap}$, then Jensen on the affinity. The invariant event $\{d\nu_k/d\pi\ge1\}$ has total error probability, summed over these two hypotheses, at most the affinity. Thus the positive-band alternative requires persistent discrimination for a physical interval of length proportional to $aN$.

At $k=0$ the unit nonnegative amplitude $F=(\sum_\iota F_\iota^2)^{1/2}$ belongs to the exact invariant sector in the Perron Markov coordinates. Its one-step Dirichlet cost is at most $d_{\rm cap}$ by the Euclidean norm contraction. In particular

$$
     \frac{\mathcal E(F)}
          {\operatorname{Ent}_\pi(F^2)}
              \le \frac{C(B,r)H}{N[H/(160r)-2\log4]}
 \tag{80}
$$

for positive denominator. This concerns these smoothed positive boundary amplitudes. An unrestricted discrete-step logarithmic Sobolev inequality on a nonatomic state space would be inappropriate here. The ratio (80) stays of order at most $1/N$ independently of the long multiplier H on the indicated tails.

## 21. An odd quasi-vacuum would require diverging conditional information

The first alternative in §19 also has a cost. Suppose $N\to\infty$, $Z_N\le U$ on the original spatial triple, and there is a real, exactly invariant, neutral, odd eigenfunction of cost $c_o=o(1/N)$ under the reflection in a site wall. Assume for this argument that the even invariant neutral cost above the Perron level is $c_e\ge d/N$, $d>0$. If a second such soft mode is even, this last assumption fails. All measurements below keep the same bare coefficient as that spatial transfer.

Take an even temporal circumference D with $D/N\to\infty$, $D c_o\to0$. In Perron coordinates the modulus of the chosen unit odd eigenfunction has variance at most $c_o/c_e$, by the even gap. The thermal marginal $m_{D-1}$ also approaches $\pi$ in total variation. Indeed $w=\sqrt{dm_{D-1}/d\pi}$ is invariant, neutral and even. It is the pointwise Euclidean norm of the thermal vector of eigenfunctions, so its physical one-step cost is at most $-g'(D-1)\le\log U/(D-1-N)$, by contraction of the norm and convexity. Consequently $\operatorname{Var}_\pi w\le\log U/[c_e(D-1-N)]$.

Use the odd real row v in (49) with M replaced by D. Since $(1-c_o)^{D-1}\to1$, the same estimates as in (50)–(52) give

$$
 \int||v|^2-1|\,dm_D\longrightarrow0,\qquad
               \mathbb E_D|v(X_0)-v(X_k)|^2\le C(U)k/D .
 \tag{81}
$$

For the first bound use $|v|^2m_{D-1}=|\psi_i|^2dx$, the two modulus estimates just proved and $m_D\le(Z_{D-1}/Z_D)m_{D-1}$. No estimate of the odd component of the thermal marginal is needed. Thus the global sign reverses when the two private halves are exchanged, and persists with probability tending to one for any $k=o(D)$, including $k=N$.

Condition on both reflected space walls Z for this whole circle. Write $P_Z$ for the conditional two-time law of a **single** private half at times 0 and k. The full pair of halves has conditional law $P_Z^{\otimes2}$. Write

$$
       e(Z)=\Pr(v(X_0)v(X_k)\le0\mid Z).
$$

By (81), $\mathbb E_Z e(Z)\to0$. Exchanging just the second observations of the two private histories reverses the second v. Thus the event of strictly positive product has error at most $e(Z)$ under each hypothesis of the swap test. Splitting the affinity over that event and its complement and applying Cauchy gives

$$
 H_2(P_Z)\le 2\sqrt{e(Z)},\qquad
 I_{P_Z}(X_{\rm private,0};X_{\rm private,k})
                   \ge-\tfrac12\log H_2(P_Z).
 \tag{82}
$$

For the second inequality the largest singular value of the square-root kernel in the product marginal reference is at least its constant-vector pairing, the affinity with the product law. That affinity is at least $\exp(-I/2)$ by Jensen under the joint law. Its fourth power is bounded by the sum of fourth powers $H_2$. In particular the conditional information diverges in ordinary wall probability and in mean. The full unconditioned trace at time N was bounded throughout. This comparison therefore forces a large information contribution specific to knowing the walls.

The same binary limit gives (53) with just one odd response. On a fixed positive fraction of walls a rank-r approximation to its skew interaction would give rank at most $r+2$ for the whole matrix sampled from finitely many independent conditional histories, up to a vanishing error. All limiting off-diagonal entries are $\pm1$, so the two-color Ramsey and interlacing argument already contradicts this rank. Equation (54) then holds with D replacing n. The possible information in the complete walls persists as an obstruction. The unconditional bound on the thermal trace is not itself an upper bound on (82).

There is a quantitative choice. Take D the next even integer above $1/c_o$, allowing $D c_o$ bounded instead of tending to zero. The normalization in (50) stays bounded. Write f for the original unit odd eigenfunction in Perron coordinates. Using the even gap twice,

$$
 \int (|v|-1)^2\,dm_{D-1}
  =\int(|f|-w)^2\,d\pi
  \le 4[c_o+\log U/(D-1-N)]/c_e.
$$

Here a nonnegative unit vector has squared distance from one at most twice its variance. Pass to $m_D$ by the same ratio bound. If $|v|\ge1/2$ at both ends and their product is nonpositive then the change has magnitude at least one. With $k=N$, (81) and the last bound give $\mathbb E_Z e(Z)\le C(U,d) N c_o$. Hence (82) and Jensen imply

$$
    I(X_{\rm private,0};X_{\rm private,N}\mid Z)
      \ \ge\ \tfrac14\log(1/(N c_o))-C'(U,d).
 \tag{83}
$$

This comparison uses a longer circle at the same coupling and cross section, fixed at each regulator by the actual spectral cost.
