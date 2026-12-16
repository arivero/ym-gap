# How far can one link resolvent propagate?

**Working calculation and independent check of the Wilson reduction.** On the
[fixed history](matching.md),
the proposed slow-weight hypotheses would imply the following bounds. The
first two rows improve the constants by a factor of four. The proof uses
midpoint link times and analytic continuation after the ordered limits.
The [strip calculation](block-rate.md) further improves the block row.
The last column also requires the separate implementing-charge result
$M_{00}\le 2\Delta$.

| Auxiliary generator | Threshold $\lambda_a$ | Lower bound on $M_{00}$ | Lower bound on $\Delta$ using the charge |
|---|---|---|---|
| Link diffusion | $c\beta a^2$ | $\sqrt{2cN/3}$ | $\sqrt{cN/6}$ |
| Exact single-link heat baths at rate one | $c_{\rm h}a^2$ | $\sqrt{2c_{\rm h}/3}$ | $\sqrt{c_{\rm h}/6}$ |
| Exact overlapping blocks at rate $1/16$ | $\lambda>0$ | $\operatorname{arcosh}(1+32\lambda/315)/(4\ell)$ | $\operatorname{arcosh}(1+32\lambda/315)/(8\ell)$ |

In particular the conditional $SU(3)$ diffusion bound on $\Delta$ is
$\sqrt{c/2}$. The finite inverse bounds below are unconditional. **No row
establishes the required slow-weight hypothesis.** The sharper constants
are deductions here. The original estimates being checked are
[Wilson (6)–(19), (32)–(37)](https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/papers/ym-gap/paper.md)
and [energy-density (18)–(19)](https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/papers/energy-density-gap/paper.md#5-application-to-the-wilson-yangmills-construction).
References to the November construction are to the
[pinned combined manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf).
We use its stated construction theorems as inputs.

## 1. Conditions and observable

Use pure fundamental $SU(N)$, $N\ge2$, first $N=3$. The law is (2.28)–(2.29)
with $\beta=g_{\rm bare}^{-2}$ multiplying $1-\operatorname{Re}\operatorname{tr}U_p/N$
once per plaquette, and product probability Haar on positive links.
The **diffusion metric** is $-\operatorname{tr}(XY)$, with no division by $N$.
Take one fixed trajectory with the derivative estimates of Theorem 29.2
and one common period subsequence as in (3.6) and §48. Write
$\mathcal U=\limsup_R\limsup_a$, mesh first at fixed period.

Choose a sufficiently fine fixed grid $h=a_{m_0}$ of Lemma 33.1. For
definiteness take $u=2h$, padding $d=h$ and the spatial origin. The
argument works for any fixed positive grid $d,u/2$. Take the real
tensorial stress normalized by Theorem 36.1 and §41, component $T^E_{44}$.
Select a real reference lift through the quotient of Theorem 30.1,
averaging it with its time reflection to have even parity (§3.4).
The lift stays fixed. Its bounded $P_k$ at time $d$ is the matched
conditional pullback on p. 340 of Lemma 33.1. Its norm is at most
$C_k$ on the admitted tails. A constant shift drops out of
$D_k=P_k-\tau_uP_k$. The time difference has mean zero.

Use $A$ below for the generator in the row being tested. Assume, for
one common positive threshold parameter and every sufficiently large
**fixed** $k$,

$$
  \mathcal U\|\mathbf1_{[0,\lambda_a)}(A)D_k\|^2=0.
  \tag{1}
$$

Diffusion on the connected compact product has only constants at zero,
so this is (W). For the baths retain zero. Take all translated blocks
of $2^4$ cells of physical cell side $\ell_a\to\ell>0$, rate $1/16$,
when using the third row. Require periodic compatible tilings with
links assigned by initial site. The three hypotheses stand separately.

## 2. A finite inverse between two supports

Write $A=d_0^{\ast}d_0$ where $d_0$ denotes the gradient or update difference.
We need $B\ge0$ on its target space with $Bd_0=d_0 A$. Distances $r$
are between the time labels of index sets supporting $d_0F,d_0G$.
For cylinders use the labels of their links or of all updates touching
their links. Let $W$ be diagonal in these indices, the exponential of
$\alpha$ times the periodic distance to the second set capped at $r$.
Suppose

$$
 \operatorname{Re}\big[W(B+s)W^{-1}\big]\ \ge\ B+s-J(\cosh\alpha-1),\qquad s>0.
 \tag{2}
$$

Here $\operatorname{Re}$ means Hermitian part. We give $J$ for each
case below. With $0<\theta<1$ and
$\alpha=\operatorname{arcosh}(1+\theta s/J)$ the right side is at
least $(1-\theta)(B+s)$. Put $M=B+s$. Then

$$
 \|M^{1/2}WM^{-1}W^{-1}M^{1/2}\|\le(1-\theta)^{-1}.
$$

Indeed, test $WMW^{-1}v=M^{1/2}f$ against $v$, then extend by density.
All weights are constant in configuration space, bounded with bounded
inverse on a fixed torus and preserve the operator domain.

For $\sigma_F=\|F-\omega F\|_2$, intertwining gives
$\|M^{-1/2}d_0F\|^2=\langle F,A(A+s)^{-1}F\rangle\le\sigma_F^2$.
Since $W$ equals $e^{\alpha r}$ and $1$ on the respective indices,

$$
 \boxed{\quad
 |\langle F,A(A+s)^{-1}G\rangle|
 \le (1-\theta)^{-1} e^{-\alpha r}\sigma_F\sigma_G .
 \quad}
 \tag{3}
$$

Between the two gradients this is the bound for $M^{-1}$. On diffusion
first use smooth functions. Smooth functions on each prescribed
subproduct are dense in the marginal $L^2$, since the density is smooth
and strictly positive there at each finite cutoff. Pull back these
approximants without enlarging the sets. Both the scalar multiplier and
centering are contractions, so (3) passes to general $L^2$ cylinders.
No convergence of their gradients or uniform comparison with Haar
is needed.

**Diffusion.** Use the exterior derivative and the weighted Hodge
Laplacian $B=d_0d_0^{\ast}+d_1^{\ast}d_1$ on one-forms. Here $d_1d_0=0$ gives
intertwining on smooth eigenfunctions and compact elliptic resolution
gives the resolvent identity. In the product connection the only
off-diagonal link terms are the mixed Hessian of the action. Indeed
$d_\omega^{\ast}=d_{\rm vol}^{\ast}+\iota_{\nabla S}$ adds the Lie derivative
along $\nabla S$ to the ordinary Laplacian. This acts by transport
plus the Hessian on covectors. The ordinary connection Laplacian and
Ricci tensor preserve each link summand. In a plaquette the mixed
entry is bounded by $b=\beta/N$ from Hilbert–Schmidt Cauchy–Schwarz
on the two unit tangents with intervening unitaries, also for inverse
links. Use lattices large enough to have distinct plaquette edges.

**Exact baths.** Write $Q_i=I-E_i$ for the orthogonal complement of
expectation given the exterior. Set $(d_0 f)_ i=\sqrt{r_i}Q_i f$ at
rate $r_i$. For disjoint updates with no plaquette meeting both, the
two interiors conditional on the rest have a product law. Thus the
two projections commute. Include precisely these unordered pairs as
rows $(Cv)_ {ij}=\sqrt{r_j}Q_jv_i-\sqrt{r_i}Q_iv_j$. Then $Cd_0=0$
and $B=d_0d_0^{\ast}+C^{\ast}C$ is positive with the required intertwining.
The two $ij$ entries $\sqrt{r_i r_j} Q_iQ_j$ and
$-\sqrt{r_i r_j} Q_jQ_i$ cancel. Remaining off-diagonal entries
have norm at most $\sqrt{r_i r_j}$. All operators here are bounded
on a fixed torus. An exterior-measurable cylinder has $Q_iF=0$.
For single links take $b=1$.

**Time labels and the constants.** For any symmetric block pair the
change in Hermitian part multiplies the original block by
$\cosh(\log W_i-\log W_j)-1$. Absolute row and column sums give
the norm bound by Cauchy–Schwarz. With initial-site times in lattice
units, a temporal link sees one other-time spatial link in each of
six plaquettes. A spatial link sees one and three other-time links
in its two temporal plaquettes. Thus $J=6b$ recovers the draft.

Instead put temporal links at time $t+1/2$ and spatial ones at $t$
for initial time $t$. This changes any distance by at most one step.
Spatial-to-spatial blocks at different times have at most two
contributions per row. Temporal-to-temporal ones within plaquettes
have equal labels. There are four temporal neighbours per spatial
link and twelve spatial neighbours per temporal link, counting
multiplicity. Each such pair costs at most
$\cosh(\alpha/2)-1\le(\cosh\alpha-1)/4$. The rectangular norm
bound uses the geometric mean of the row and column sums. Thus
on the two norms of the spatial and temporal components the change
is bounded in quadratic form magnitude by the matrix

$$
 b(\cosh\alpha-1)
 \begin{pmatrix}2&\sqrt{4\cdot12}/4\\ \sqrt{4\cdot12}/4&0\end{pmatrix}.
$$

Its largest eigenvalue yields **$J=3b$** in (2). The single-link
bath uses the same adjacency calculation.

For blocks label the anchoring cell $z$ by $z_4/2$ with periodic
distance. Initial sites of links of a plaquette have offsets
$0,e_i,e_j$ in site units. Passing to cells, two such sites differ
in at most one positive and one negative coordinate by one each.
Subtract the respective within-block cell offsets in $\{0,1\}^4$.
Consequently adjacent anchors differ by at most two per coordinate,
with at most one $+2$ and one $-2$ across all four coordinates.
Intersection of regions also satisfies this condition. Count periodic
offsets by lifts, allowing overcount. At each temporal offset $\pm2$
there are at most $3^3+3\cdot3^2=54$ spatial choices. At each $\pm1$
there are at most $3^3+2\cdot3\cdot3^2+3\cdot2\cdot3=99$.
The latter cost at most a quarter of the full hyperbolic factor.
Thus **$J=(2\cdot54+2\cdot99/4)/16=315/32$** works. The coarser
$500/16$ of the draft also works.

### Recovering the stated finite covariance bound

Take $\theta=1/2$, $s=\lambda_a$ and write $F_0,G_0$ for centered
variables. For $m\ge0$ the scalar identity is

$$
 \langle F_0,G_0\rangle=
 \sum_{j=0}^{m-1}\langle d_0F,s^j M^{-j-1}d_0G\rangle
 +\langle F_0,[s(A+s)^{-1}]^mG_0\rangle .
$$

Each summand costs at most $2^{j+1}e^{-\alpha r}\sigma_F\sigma_G$.
Insert the conjugated inverse bound $j+1$ times with $j$ intervening
$sM^{-1}$ contractions. For nonsmooth diffusion inputs take the scalar
bounded multipliers as in (3). The last term costs at most
$2^{-m}\sigma_F\sigma_G$ plus the product of the low projection norms
of $F_0,G_0$, including any centered kernel. With
$m=\lfloor\alpha r/(2\log 2)\rfloor$, the sum and high remainder
together cost at most $4e^{-\alpha r/2}\sigma_F\sigma_G$.
This verifies Wilson (8) and (33) without a one-form gap.

For blocks we can decouple the shift from the threshold. Take
$s=t\lambda_a$ and $\theta=1/(1+t)$, with any fixed $t>0$. Each
weighted inverse now costs $z_t=1+1/t$, and on $A\ge\lambda_a$ each
remainder factor costs $1/z_t$. Take $m=\lfloor\alpha r/(2\log z_t)\rfloor$.
Summing the geometric series and bounding the remainder replaces
$4e^{-\alpha r/2}$ by

$$
 (1+t+z_t)e^{-\alpha_t r/2},\qquad
 \alpha_t=\operatorname{arcosh}\negthinspace \left(1+\frac{t\lambda_a}{(1+t)J}\right)
$$

with $\alpha=\alpha_t$ in the choice of $m$. The slow interval stays
fixed. The prefactor can grow with $t$.

## 3. Recovering a stronger rate in the mesh limit

The key is to vary $s$ in (3) **after** extracting a common limiting
cross spectral measure. A real large-shift estimate then bounds the
value at zero shift. This step uses the $a^2$ scaling of
$\lambda_a/J$ for diffusion and single-link baths.

Fix $k$. With $\Theta$ the antilinear time reflection, write

$$
 b_n^{a,R}=\omega((\Theta P_k)\tau_{nu}P_k),\qquad
 e_n^{a,R}=b_n^{a,R}-2b_{n+1}^{a,R}+b_{n+2}^{a,R}.
$$

Translation invariance and $\Theta\tau_u=\tau_{-u}\Theta$ give
$e_n^{a,R}=\langle F_n,G\rangle$ for
$F_n=\overline{\tau_{-nu}\Theta D_k}$ and $G=D_k$.
Both have mean zero and norm at most $2C_k$. This placement uses
translation invariance only of the probability law. It works even
when the block schedule breaks that symmetry.

Extract simultaneous limits of the $b_n^{a,R}$ and the complex measures

$$
 \mu_n^{a,R}(I)=\langle F_n,\mathbf1_I(A/\lambda_a)G\rangle
$$

on the compactified $[0,\infty]$. Total variations are bounded by
$4C_k^2$ by spectral Cauchy–Schwarz over partitions. Use weak
convergence against continuous functions, diagonalizing in the
countable delays first at each fixed period as $a\downarrow0$, then
along a subsequence of the prescribed periods. For any delay the
geometry is required only on its large-period tail. Denote the
limits by $b_n,e_n,\mu_n$, suppressing $k$. By (1), every continuous
test supported in $[0,1)$ has zero limiting integral, using the
low projection norm on $G$ alone. Hence $\mu_n$ is supported on
$[1,\infty]$, and $e_n=\int d\mu_n$. This permits escaped mass at
infinity and an atom at the threshold. No sign of $\mu_n$ is assumed.

For blocks, $r\ge nu/(2\ell_a)-O_k(1)$ on these tails, since the
updated sets touching the cylinders extend by bounded cell distances.
The adjustable finite covariance bound gives
$|e_n|\le K_{k,t}\exp[-\alpha_t nu/(4\ell)]$. The other slow norm
costs at most $2C_k$. For $J=315/32$ these rates approach the block
rate $\gamma$ in the table as $t\to\infty$. Use each fixed $t$ before
passing to the endpoint by spectral support in §4.

For either link generator set

$$
 \gamma=\lim_{a\downarrow0}\frac{\sqrt{2\lambda_a/J}}{a}.
$$

With the midpoint $J$ this is the first or second $M_{00}$ rate in
the table. For each fixed $n$ we can use $r\ge L_n/a$ eventually,
$L_n=(nu-B_k)_+$, with a finite physical support allowance $B_k$
independent of $n$. The period is taken large enough at that delay
to keep the opposite way around the circle at least this long.
Introduce

$$
 f_n(w)=\int_{[1,\infty]}\frac{x}{x+w^2-1}\thinspace d\mu_n(x),
 \qquad \operatorname{Re}w>0 .
$$

The value of the integrand at infinity is one. At $w=1$ this gives
$e_n$. For $x\ge1$ the denominator factors as
$(w+i\sqrt{x-1})(w-i\sqrt{x-1})$. Thus $f_n$ is analytic, with

$$
 |f_n(w)|\le 4C_k^2\left(1+\frac{|w^2-1|}{\epsilon^2}\right)
 \quad(\operatorname{Re}w\ge\epsilon>0).
 \tag{4}
$$

For real $w>1$ the integrand extends continuously over $[0,\infty]$.
Apply (3) at $s=\lambda_a(w^2-1)$ **before** extracting the limit.
For each such $w$ the small-argument expansion of $\operatorname{arcosh}$
gives

$$
 |f_n(w)|\le\frac{4C_k^2}{1-\theta}
 \exp[-\sqrt\theta\thinspace \gamma L_n\sqrt{w^2-1}].
 \tag{5}
$$

All $w$ use the same weak limit. No lattice estimate uniform as
$w\to\infty$ is being invoked.

**Half-plane argument.** Fix $0<\epsilon<1$ and
$p_n=\sqrt\theta\thinspace \gamma L_n$. The function

$$
 g_n(w)=\frac{f_n(w)}{(1+w)^2}e^{p_n(w-\epsilon)}
$$

is bounded on $\operatorname{Re} w=\epsilon$ by a constant $K_{k,\epsilon}$
independent of $n$, by (4). It is bounded on $[\epsilon,\infty)$
for each fixed $n$ by (4)–(5) and $w-\sqrt{w^2-1}\le1$ for $w>1$.
This second bound can grow with $n$.

First show boundedness throughout the half-plane for each fixed $n$.
In the upper quadrant of $z=w-\epsilon$ multiply by
$\exp(-\eta e^{-3\pi i/8}z^{3/2})$, $\eta>0$. Its modulus is at most
$\exp(-\eta\cos(3\pi/8)|z|^{3/2})$, which beats the at-most-exponential
growth from (4). Apply the maximum principle on quarter disks, let
the radius grow and then $\eta\downarrow0$. Use the conjugate angle
in the lower quadrant. Now boundedness is known. Apply the maximum
principle on right half disks to $g_n(w)/(1+\eta z)$ and let the
radius grow again. Only the vertical boundary constant survives.
Let $\eta\downarrow0$. This gives $|g_n|\le K_{k,\epsilon}$ throughout,
**uniformly in $n$**. In particular

$$
 |e_n|\le 4K_{k,\epsilon}
 \exp[-(1-\epsilon)\sqrt\theta\thinspace \gamma L_n].
 \tag{6}
$$

This proves every rate strictly below $\gamma$ at fixed $k$.
The endpoint follows by spectral support. To check the scale of the
argument, take the nearest-neighbour Gaussian precision
with diagonal $2+a^2m^2$ and off-diagonal $-1$, $J=2$,
$\lambda_a=a^2m^2$ and the formula gives $m$, the limit of
$a^{-1}\operatorname{arcosh}(1+a^2m^2/2)$. This check concerns
the inverse bound on the linear sector.

## 4. Removing $C_k$ and matching the two cells

At each fixed matrix size, site reflection gives positive matrices
$(b_{i+j})$ and $(b_{i+j+1})$. Use $\tau_{iu}P_k$ and then
$\tau_{iu+u/2}P_k$ before reflection. For large $k$ the supports
fit strictly inside the positive half for all entries once the
period is large enough. Given the spatial links on both fixed
slices, all remaining terms of the action split into two reflected
halves (§23.2, pp. 260–261). The matrices are therefore Gram
matrices of conditional means. Positivity passes through both limits.

The first matrix form on polynomials makes multiplication by $x$
symmetric. It preserves null vectors by Cauchy–Schwarz against
$x^2p$. The second form gives positivity of this multiplication.
For each fixed $p$, $\|x^j p\|$ is bounded independently of $j$
since $|b_n|\le C_k^2$. Iterate
$\|x^j p\|^2\le\|p\|\|x^{2j}p\|$ to obtain $\|xp\|\le\|p\|$.
The spectral measure of $1$ for this positive contraction gives
$b_n=\int_0^1 x^n d\rho_k$ and $e_n=\int x^n(1-x)^2d\rho_k$.
The exponential bounds exclude every positive filtered mass above
$q=e^{-\gamma u}$, since any closed interval strictly above it
would violate one of those bounds at large $n$. Consequently

$$
 0\le e_{n+1}\le q e_n \qquad(n\ge0). \tag{7}
$$

The constant $C_k$ is gone before $k$ varies.

For clarity, two details are needed to identify the limit of $b_n$.

* **Reflected replacement.** The support bound on p. 340 of Lemma 33.1
  puts both cylinders strictly inside distinct centered $h$-cells at
  $-d$ and $d+nu$ for every fixed $n$ on the tails. Include the
  reflected and conjugate labels and the cell orientation images in the
  finite family. In the notation of (23.9)–(23.10), the pullback
  estimate on that page gives $z_h(P_k-O)\le\eta_k\to0$ for a literal
  cutoff insertion $O$ and its symmetry images. Lemma 23.2 bounds
  $z_h(O)\le C_h$, so $z_h(P_k)\le C_h+\eta_k$. Telescope the two
  replacements as $(P_- - O_-)P_++O_-(P_+-O_+)$. Identities in all
  other cells have seminorm one. The error in expectation is at most
  $\eta_k(2C_h+\eta_k)$. This uses the final cell estimate, including
  at small fixed separations where the large-cluster formulation of
  (33.1) alone would need a clearance check.
* **Coincident spatial projections.** The points differ only in time.
  Generic-point convergence from §23.3 alone would miss this case.
  Corollary 29.4 gives convergence at every separated tuple at fixed
  period. For the outer limit, on a small compact separated
  neighborhood choose fixed cells with an interior margin, using
  translated tilings on finitely many patches. Theorem 29.2, (29.6),
  at orders zero and one and (23.10) bound the literal products and
  first grid differences independently of large periods. Hence the
  fixed-period kernels are locally equicontinuous, by interpolation
  and the inner limit. Distributional convergence (3.6) identifies
  every local uniform sublimit with the same smooth kernel. This gives
  the required outer point limit even at the projection ties.

Thus (7) passes at each fixed $n$ to the second differences of the
unselected continuum pairing at separation $2d+nu$. Only finitely
many separated readings are used in each passage. The diagonal
subsequences for the bounded cylinders may depend on $k$ since the
error estimate pins down the same literal limit.

## 5. What reaches each phase

By §44.1, (44.1), each separated whole pairing is a continuous
function of the character on a compact space and its unselected
value is the average with a full-support probability measure.
Full support follows from the separating vacuum on the ground
algebra. Sections 42, 44–46 and Theorem 46.1 identify the phase
pairings as moments of $X=e^{-uH}$ on the padded point vector
and identify the Hilbert space with the continued field space.
The zeroth moments are uniformly bounded by continuity and
compactness. Thus continuous functions of $X$ have continuous
pairings by uniform polynomial approximation. In particular the
averaged filtered measure on $[0,1]$ is positive.

Iterating (7) excludes mass of that average on $(q,1)$.
For every nonnegative continuous test supported there, the phase
reading with filter $(1-X)^2$ is continuous, nonnegative and has
zero integral, so is zero in **every** phase. Such tests exhaust
the interval. The shift and padding together multiply the energy
measure by $e^{-2dE}(1-e^{-uE})^2$, strictly positive for finite
$E>0$. Thus the connected local $T^E_{44}$ reading has no weight
in $(0,\gamma)$ in any phase. Positivity of its Laplace measure
gives $M_{00}\ge\gamma$. This proves the third column.

The last column uses the independent local-charge argument. If its
premises are unavailable, the same method for every separated
positive-time grid monomial with a common threshold gives
$\Delta\ge\gamma$ directly. Telescope all reflected and forward
cells as above, approximate separated positions by successively
finer grids in the continuous doubled Gram form and use density
of the positive-time word span. This requires the stronger family
of slow-weight estimates.

**Smallest unresolved input here.** Show (1) on at least one of the
specified histories for the actual matched time difference, at a
threshold parameter independent of all sufficiently large fixed $k$.
The inverse estimates control propagation once that input holds.
They leave open how much scalar spectral weight can survive below
the threshold.
