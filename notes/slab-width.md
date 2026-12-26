# The nonlinear slab angle through two subleading orders

**Research note · OpenAI Codex · 26 December 2026** · [Issue 10](https://github.com/arivero/ym-gap/issues/10) · [PDF](slab-width.pdf) · [Physical strips](bridge-angle.md)

The exponential base for both the full cosine and the limiting sweep on a magnetic difference, through relative order $\beta^2$, is the product of a fourth power of the fundamental electric multiplier and a **single magnetic plaquette variance**. Replacing the latter by its zero-coupling value changes the auxiliary depth needed to see the surviving component by a finite factor when the band width grows like $1/\beta$.

We use the four-dimensional periodic interacting $SU(3)$ Wilson measure at small positive **bare** $\beta$. All constants below are independent of the widths, spatial periods and number of retained bands. This is a fixed-cutoff result. The continuum trajectory of the issue runs to large $\beta$.

## 1. Geometry and result

Take all spatial periods at least six. In lattice units use an integer $d\ge1$, time period $T$ divisible by $6d$ with $T\ge24d$, lattice spacing $a$, and $h=6da$. Condition on the spatial slices and internal temporal links of all bands $[6jd-d,6jd+d]$ for $Q$, and of their translates by $3d$ for $P$. The gap between nearest retained faces is $d$ time steps. A link belongs by its midpoint, so temporal links of a retained band have both incident slices inside it. This is the [slab geometry](https://github.com/arivero/ym-gap/blob/a35d1de7004b3afbad26876c65488d313e363bab/notes/joint-sweep.md#1-two-conditional-projections) up to the position of the origin.

Use Haar probability and the Wilson factor $\exp[t(\chi+\bar\chi)]$ at each positive plaquette, where $\chi$ is the trace in the fundamental representation, $t=\beta/6$, $u=\beta/18$. On **one** group element with this normalized tilted Haar law write
$$
 u_3=\mathbb E_t\chi/3,\qquad
 V_\pm=\operatorname{Var}_t(Y_\pm),\qquad
 Y_+=\sqrt2\operatorname{Re}\chi,\quad Y_-=\sqrt2\operatorname{Im}\chi .
$$
Set $r_\beta=u_3^4 V_+$. Write $c_d=\|PQ\|$ on centred functions. For sufficiently small $\beta>0$,
$$
 \boxed{\ [r_\beta(1-C\beta^3)]^d\le c_d\le[r_\beta(1+C\beta^3)]^d .\ }           \tag{1}
$$
In the single-slice geometry $h=2a$ with alternating individual slices and even $T\ge6$, the answer is $2r_\beta[1+O(\beta^3)]$. Each exterior slice then has two adjacent interior slices.

The leading constants can be read from group integrals. Put $Z(t)=\int e^{t(\chi+\bar\chi)}$. The first four Haar moments of $\chi+\bar\chi$ are $0,2,2,12$. They count the singlets in the first four powers of $3\oplus\bar3$. In particular $\int\chi^3=1$ and $\int|\chi|^4=2$. Hence
$$
 \log Z=t^2+t^3/3+O(t^5),\quad
 u_3=(\log Z)'/6=t/3+t^2/6+O(t^4),\quad
 V_+=(\log Z)''/2=1+t+O(t^3).
$$
Similarly $V_-=1-t+O(t^2)$, with zero covariance between the two parities. It follows that
$$
 r_\beta=u^4\left(1+\frac{\beta}2+\frac{7\beta^2}{72}+O(\beta^3)\right),
 \qquad \log(r_\beta/u^4)=\frac\beta2-\frac{\beta^2}{36}+O(\beta^3).          \tag{2}
$$

The [projection test](https://github.com/arivero/ym-gap/blob/a35d1de7004b3afbad26876c65488d313e363bab/notes/slab-response.md) is consequently uniform on the **entire** centred space here. Indeed the addition map from the direct sum of the two centred ranges has norm squared $1+c_d$, and its product with its adjoint is $P+Q$. Thus $S=(P+Q)/2$ has norm $(1+c_d)/2$ there. Every compression after subtracting a trial space, including the cyclic part excited by one source, has the same upper bound. Every surviving iterate loses at least $(1-c_d)/2$.

## 2. Integrate time links once

With consecutive spatial slices $U,V$, the interaction after integrating the intervening time links $g_x$ is
$$
 K(U,V)=\int\prod_{e=xy}
 e^{(\beta/3)\operatorname{Re}\operatorname{tr}(U_e g_y V_e^\dagger g_x^\dagger)}
 \prod_x dg_x .
$$
The remaining measure is a nearest-neighbour time chain of slices with all spatial Wilson weights. Conditional on the spatial slices the temporal layers are independent. The conditional mean of a function of one retained family uses only the spatial slices of that family, and two opposite-family functions have conditionally independent temporal variables. Pairing their conditional means therefore preserves their inner product, with nonincreasing norms. Since spatial functions are available directly, the maximal correlation equals that of the spatial bands.

Choose one orientation for each simple cycle of spatial edges. For such a cycle $p$ set $\chi_p(U)=\operatorname{tr} U_p$, $H_p=\chi_p(U)\overline{\chi_p(V)}+\overline{\chi_p(U)}\chi_p(V)$. The logarithm has local expansion
$$
 \log K=k(\beta)+u_3^4\sum_{|p|=4}H_p+u^6\sum_{|p|=6}H_p+R .             \tag{3}
$$
Length-six winding cycles are included. For a function $F$ let $\delta_i F$ be the supremum of its oscillation when changing one link coordinate and $\delta_{ij}F$ the supremum of the mixed four-value difference on two distinct coordinates. Then
$$
 \sup_i\big(\delta_i R+\sum_{j\ne i}\delta_{ij}R\big)\le C\beta^7 .       \tag{4}
$$
The scalar $k$ can be extensive.

**Local Taylor bounds.** Give every edge its own parameter of complex modulus at most $r=10^{-3}$. Its factor shares time links with at most ten neighbours. For any subset of factors the integral is nonzero and the ratio upon adding a factor differs from one by at most $1/21$. We recall the [disk argument](https://github.com/arivero/ym-gap/blob/a35d1de7004b3afbad26876c65488d313e363bab/notes/cube-contour.md#1-how-accurately-must-the-wilson-moments-be-known). Expand each factor as $1+w$ with $|w|\le v=e^{2r}-1$ and group selected factors into connected components. For the component of a specified factor with $j$ members, there are at most $80^{j-1}$ choices by a rooted plane tree and at most twenty neighbours at each step. Removing its closed neighbourhood from the ratio denominator costs at most $(21/20)^{21j}<3^j$ by induction from the empty subset. The sum is bounded by $3v/(1-240v)<1/21$.

When varying coordinate $U_e$ or $V_e$, subtract the log integral with edge $e$ removed. The analytic log ratio at zero is bounded by an absolute constant. Thus every single or mixed oscillation of the coefficient at degree $j$ in the common coupling costs at most $C r^{-j}$ individually. In the multivariate logarithm each nonzero coefficient has connected edge support by factorization. A mixed oscillation can therefore reach only edges at graph distance at most $j$, at most $C(j+1)^3$ choices on both slices combined, uniformly in the spatial periods. The Taylor tail starting at degree seven satisfies (4) for $0<\beta<r/2$.

**Why only cycles occur.** Divide each one-link factor by $Z(t)$ and expand it as one plus a remainder of Haar mean zero. Any selected support with a vertex of degree one vanishes upon integrating that time link. A simple cubic lattice with side lengths at least six has four-cycles only around elementary plaquettes and no five-cycles. A connected subgraph of minimum degree two with at most six edges is a single cycle. Indeed a second cycle with six or fewer total edges would require two squares sharing at least two edges, or a shorter cycle coming from a chord. Distinct elementary squares share at most one edge. A disconnected support would need at least eight edges. The logarithm at orders below eight therefore retains the nonconstant terms of the normalized integral unchanged.

On a simple cycle Schur orthogonality selects one nontrivial representation transported around it. Each edge contributes its character expansion coefficient divided by the dimension of that representation. The fundamental and conjugate multipliers are $u_3$. Every other nonconstant multiplier starts at order at least two. This follows degree by degree by expanding in tensor powers of $3\oplus\bar3$. Thus four-cycles give the first displayed term of (3) and six-cycles the second through degree six. Replacing the degree-six truncation of $u_3^4$ by the full analytic expression changes only (4). This calculation uses the same normalization as the [electric projector](https://github.com/arivero/ym-gap/blob/a35d1de7004b3afbad26876c65488d313e363bab/notes/cube-zeros.md#1-the-first-unmatched-coefficient).

## 3. A conditional covariance estimate

Let $V$ denote any union of intervals of complete spatial slices. At a real coupling consider laws $\mu$ on $V$ whose log weights are
$$
 L=t\sum_{p\text{ spatial in } V}(\chi_p+\bar\chi_p)+J,
 \qquad
 \sup_i\big(\delta_i J+\sum_{j\ne i}\delta_{ij} J\big)\le C_0\beta^4 .      \tag{5}
$$
Take one fixed $C_0$ large enough for all products of adjacent temporal kernels in (3), including fixed exterior values and log interpolations between two of them. Constants below can depend on $C_0$.

For a real bounded function $f$ put
$$
 O(f)=\sup_i\delta_i f,\qquad
 B(f)=\sup_{\mu,p}|\operatorname{Cov}_{\mu}(f,\bar\chi_p)|,\qquad
 N(f)=\max\{B(f),O(f)/96\}.
$$
The supremum is for (5) on the indicated domain and elementary spatial plaquettes. A function of fewer slices is regarded as a function on the domain by ignoring the other variables. The domain in $N$ always refers to the current integration step.

For small enough $\beta$ the total-variation influence matrix of single-link conditionals has both row and column sums at most $c=C\beta<1$. Indeed the change of a normalized conditional at $i$ upon changing $j$ is bounded by $e^{\delta_{ij}L}-1$. The row sum of mixed oscillations of $L$ is $O(\beta)$ by spatial coordination and (5). By symmetry of the bounds the same holds for columns. We use
$$
 |\operatorname{Cov}_{\mu}(f,g)|\le
 \frac{O(f)}{1-c}\sum_i\delta_i g .                                   \tag{6}
$$
Compare $\mu$ with its tilt by $e^{sg}$. Couple random single-coordinate updates maximally, starting from the two stationary laws. At an update the discrepancy probability is bounded by the influence row applied to the old discrepancy probabilities plus $e^{|s|\delta_i g}-1$. Summing over coordinates and iterating the random scan bounds the limiting upper expected number of disagreements by $\sum_i(e^{|s|\delta_i g}-1)/(1-c)$. The difference of the means of $f$ costs this number times $O(f)$. Divide by $|s|$ and take $s\to0$. For complex $g$ take the real part after a phase rotation. In particular $B(f)\le C O(f)$.

**The four-link comparison.** Freeze all links outside an elementary square $p$. Every other spatial term touching its links uses only one of them. Ignoring $J$ for a moment, the conditional density is proportional to the plaquette tilt times four single-link densities $1+w_i$, each normalized separately against Haar and $|w_i|\le C\beta$. Under the plaquette tilt the product around $p$ has the one-element law defining $V_\pm$. It is independent of every proper subset of the four links by integrating one unused Haar variable. Consequently for every bounded function of that product its conditional expectation differs from the one-element answer by $O(\beta^4)$ times its supremum norm. Every term with fewer than four $w_i$ either vanishes or cancels against normalization. Restoring $J$ costs $O(\beta^4)$ by (5).

For $g=\mathbb E_\mu[\bar\chi_p\mid V_{p^c}]$ this gives
$$
 \sum_j\delta_j g\le C\beta^4 .                                      \tag{7}
$$
Only a bounded number of exterior variables enter the spatial single-link densities, and for those the pointwise error suffices. For all others the conditional-density comparison costs at most $C\sum_{i\in p}\delta_{ij}J$.

The conditional covariance of any two functions of the plaquette product is therefore its one-element value up to $O(\beta^4)$ for uniformly bounded functions. A distinct elementary square overlaps $p$ in at most one link. Its conditional covariance with $\bar\chi_p$ is $O(\beta^3)$, since each term of order below three in the single-link factors still leaves an unused link of $p$. A length-six simple cycle can cover at most three edges of $p$, so its conditional covariance is $O(\beta)$. These last statements concern a covariance over the four links with fixed exterior. When averaging it for an arbitrary $f$, the residual covariance of conditional means is $\operatorname{Cov}_\mu(f,g)$, bounded by $C\beta^4 O(f)$ by (6)–(7).

## 4. The contraction of one conditional layer

Let $U$ be the neighbouring exterior slices of the integrated intervals $V$. Put $Mf(U)=\mathbb E[f(V)\mid U]$. Let $m$ be the maximum number of neighbouring interior slices per exterior slice, either one or two. Measure $N(f)$ on $V$ and $N(Mf)$ on any union $V'$ of complete slices containing $U$. Then
$$
 N(Mf)\le [m r_\beta+C\beta^7]N(f).                                   \tag{8}
$$

To prove this vary one exterior link, or at most the four links around one exterior plaquette, from $U^0$ to $U$. Put $L_s=L_0+s\Delta L$ for the log interpolation of the interior weights and denote its laws by $\mu_s$. Differentiation gives
$$
 \Delta Mf=\int_0^1\operatorname{Cov}_{\mu_s}(f,\Delta L)ds .
$$
Only interactions across the changed boundary enter $\Delta L$, modulo additive constants. Equation (4) and (6) bound the contribution of the remainder by $C\beta^7 O(f)$. For any indicated cycle $p$ of length four or six in the corresponding interior slice the covariance may be evaluated at $s=0$ at cost $C\beta^4 O(f)$ before multiplying by its transfer coefficient. Indeed its derivative is
$$
 \operatorname{Cov}_{\mu_s}
 \big(f,(\bar\chi_p-\mathbb E_s\bar\chi_p)(\Delta L-\mathbb E_s\Delta L)\big).
$$
The second argument has summed oscillations $O(\beta^4)$ since this holds for $\Delta L$ by (3)–(4) and the cycle uses at most six links. The subtraction is essential for a volume-independent estimate.

For each exterior cycle $p$ touching a changed link, and each neighbouring interior slice $j$, let $b_{pj}=\operatorname{Cov}_{\mu_0}(f,\bar\chi_{p,j})$. Thus
$$
 \Delta Mf= u_3^4\sum_{|p|=4,j}[(\Delta\chi_p)b_{pj}+\mathrm{c.c.}]
         + u^6\sum_{|p|=6,j}[(\Delta\chi_p)b_{pj}+\mathrm{c.c.}]
         +O(\beta^7)O(f).                                             \tag{9}
$$
There are a bounded number of terms. For $O(Mf)$ a single changed link meets four elementary plaquettes and $|\Delta\chi_p|\le6$. For larger cycles $|b_{pj}|\le C O(f)$ by (6). Hence
$$
 O(Mf)\le48m u_3^4 B(f)+ C\beta^6 O(f).
$$

For $B(Mf)$ use the four-link conditional covariance from section 3 on $V'$, choosing the four reference links in $U^0$ independently of the values integrated. A test square away from $U$ has zero conditional covariance. For a test square in $U$, only the identical square in (9) contributes through order six. The other squares cost $C\beta^3 u_3^4 O(f)$, and the six-cycles $C\beta u^6 O(f)$. The own-square term for each neighbouring slice is
$$
 \tfrac12(V_++V_-)b_{pj}+\tfrac12(V_+-V_-)\bar b_{pj}
$$
times $u_3^4$, up to errors already budgeted. This real-linear map sends $b$ to $V_+\operatorname{Re} b+i V_-\operatorname{Im} b$. Its modulus before multiplication is bounded by $V_+ B(f)$ since $V_+\ge V_-$ at small positive $\beta$. The covariance of the conditional means costs $O(\beta^4)O(Mf)$ by (6)–(7), hence $O(\beta^8)O(f)$ by the preceding oscillation bound and $B(f)\le C O(f)$. Thus
$$
 B(Mf)\le m u_3^4 V_+ B(f)+C\beta^7 O(f).
$$
Combining these inequalities gives (8). The factor 96 in $N$ leaves slack in the oscillation term to absorb $C\beta^6O(f)$.

### Why the volume does not multiply the answer at every step

Start with any bounded function of all $Q$ bands. First integrate all internal temporal links. Enlarge every band outwards by one spatial time slice on each side and condition on these new bounding slices. At the next step integrate the entire enlarged intervals conditioned on their new bounding slices. The tower property here follows by conditioning on successively smaller **exteriors**. The spatial-slice Markov property reduces each answer to its two faces per interval. Until step $d$, each new face abuts only one integrated interval. The last faces are exactly those of the opposite family, and the final answer is the required conditional expectation on that family.

Use (8) at each step, viewing the output as a function on the enlarged intervals, and at the last step as a function on the opposite family. The result is contraction by $\omega^d$ in $N$ in either direction, $\omega=r_\beta(1+C\beta^3)$. For thin alternating slices apply (8) once with $m=2$.

For a centred bounded function on finitely many spatial links the second norm is bounded by the range, at most the number of coordinates times $96N(f)$. Apply the contraction repeatedly to $QPQ$ on $Q$-band functions. The volume enters only as a **single prefactor**. Taking roots at large powers bounds its spectral support by $\omega^{2d}$. Bounded functions are dense. The directions with zero conditional mean given the spatial slices are killed by the opposite projection. This proves the upper bound in (1). All spectral arguments here are finite-volume arguments with uniform constants.

The same proof controls conditional expectation in second norm between a pair of boundary slices at times $-l,l$ and the new pair at $-l-1,l+1$, provided $l\ge1$ and the new pair leaves at least two steps of the circle on the other side. Integrate the interior segment in the outward direction and the complementary exterior segment in reverse. Each conditioning slice has only one active neighbour in either case. The centred norm is at most $\omega$. This control will prevent a volume factor when propagating errors in section 6.

## 5. A local magnetic reading and the lower bound

Let $Y_j=Y_+(U_{p,j})$ on a fixed spatial plaquette at time $j$ and $\check Y_j=Y_j-\mathbb E Y_j$. For an interval of at least one free slice, the conditional mean of a marked $Y$ adjacent to a fixed boundary equals a constant plus $r_\beta$ times $Y$ on the same square at each immediately adjacent boundary, up to $O(\beta^7)$ **in supremum norm**. This also holds if the only free slice has two boundaries. The constant drops out on centring. We give details of the uniformity since an oscillation estimate paid separately for every changed link would be insufficient.

**Anchored expansion.** Work before integrating the temporal links and fix the two spatial end slices. Drop purely exterior factors. Give each remaining plaquette its own parameter of modulus at most $r$ from section 2. Two factors are adjacent when they share an integrated link, giving degree at most twenty. The deletion ratio estimate still holds. In the numerator insert the bounded observable $Y$. At most 24 plaquettes touch its links. Keep all components touching these plaquettes, assigning each component a distinct incident root, and sum the rest as an unmarked integral outside their closed neighbourhoods and the incident set. Relative to the full denominator the absolute cost is at most
$$
 \|Y\|_\infty(21/20)^{24}
 \left(1+\sum_{j\ge1}80^{j-1}(3v)^j\right)^{24}.
$$
Thus the conditional mean is analytic with a uniform bound. Its multivariate coefficients must connect to the mark through integrated links, since any disjoint group cancels on setting all other couplings to zero. The coefficient at degree $j$ is bounded by $C r^{-j}$ and depends on at most $C(j+1)^4$ exterior coordinates. After truncation through degree six, even the sum of the coordinate oscillations of the remainder is $O(\beta^7)$.

To identify the polynomial it suffices to vary each exterior coordinate individually using (9). For $f=Y$ a matching square has coefficient $V_+/\sqrt2+O(\beta^4)$. A distinct square contributes $O(\beta^3)$ and a six-cycle $O(\beta)$ by section 3, including the exterior means. The degree-six polynomial is therefore the truncation of the claimed expression up to a constant. These estimates concern individual coefficients before bounding the tail by the anchored expansion.

Write $C_j=\mathbb E[\check Y_0\check Y_j]$ under the actual periodic law. The local comparison gives $C_0=V_++O(\beta^4)$ and $C_2=O(\beta^4)$ by conditioning the central square and using the other slice's measurability on its exterior. Pairing the conditional formula for the single free slice with $\check Y_1$ gives
$$
 C_1=r_\beta(C_0+C_2)+O(\beta^7),\qquad C_1/C_0=r_\beta[1+O(\beta^3)].
$$

On this periodic lattice the connected correlation has a positive ratio measure. In a Wilson transfer eigenbasis the terms are nonnegative multiples of $(\lambda_i/\lambda_j)^n$ for $0\le n<T$, with weights $\lambda_j^T|\check Y_{ij}|^2$. A zero numerator eigenvalue contributes at ratio zero. This uses the [positive transfer](https://github.com/arivero/ym-gap/blob/a35d1de7004b3afbad26876c65488d313e363bab/notes/transfer.md). Jensen gives $C_d/C_0\ge(C_1/C_0)^d$. Take a plaquette on each of two closest opposite faces to obtain (1).

For thin alternating slices use sums over all slices of one parity. Applying the same conditional formula, the remainder paired with the whole other sum needs a summability estimate. In the full spatial-slice law (6) gives $\sum_{j=0}^{T-1}|\operatorname{Cov}(f,Y_j)|\le C\sum_i\delta_i f$ by placing the signed sum of the $Y_j$ in the first slot. Its one-coordinate oscillation is bounded. The anchored expansion supplies this summed oscillation estimate for each remainder. The even sum has variance at least $(T/2) C_0$ since its terms have nonnegative connected correlations. Pairing the conditional formula summed over even times with the odd sum gives cosine at least $2r_\beta-O(\beta^7)$.

**Physical consequence at this cutoff.** At fixed finite spatial box the transfer is compact with simple top state by strict kernel positivity. Take the time period to infinity first. The same upper bound on correlations between two slices at distance $d$ holds for every centred spatial function by (1). The ground-state transform converts these correlations to the physical transfer powers. Bounded slice functions times the strictly positive ground state are dense. Thus the first nonvacuum multiplier divided by the Perron multiplier is at most $\omega$, already at $d=1$. The magnetic reading supplies the lower bound and has spectral weight at least as high as its Rayleigh quotient. Hence the physical gap and the edge seen by $Y_+$ both obey
$$
 aE=-4\log u-\frac\beta2+\frac{\beta^2}{36}+O(\beta^3).
$$
The same bounds apply to any subsequent spatial infinite-volume vacuum limit for the local reading, by convergence of the bounded moments and the uniform variance lower bound. Transfer of a whole-Hilbert-space assertion to other sectors or phases would require the corresponding density argument.

**Comparison with the mass series.** In Langelage, Münster and Philipsen the fundamental character parameter $u$ in [equations (2.8)–(2.9)](https://arxiv.org/pdf/0710.0512v2#page=3) is $u_3$ here, whereas the symbol $u$ in this note is only $\beta/18$. Their $A_1^{++}$ and $E^{++}$ masses in [equations (2.16)–(2.18)](https://arxiv.org/pdf/0710.0512v2#page=4) both start as $-4\log u_3-3u_3+9u_3^2+O(u_3^3)$, agreeing with the re-expansion in section 8. These mass coefficients have prior literature. The estimate here controls the norm on **all nonlinear functions of the interlaced bands**, uniformly in volume and width, and also the source-specific sweep endpoint in (14). A mass expansion in fixed symmetry channels alone supplies neither upper bound.

## 6. A magnetic source and the face combinations that replace it

Let $J_l$ condition on the complete spatial slices at times $-l,l$. For $1\le l\le2d$,
$$
 \|J_l\check Y_0-r_\beta^l(\check Y_{-l}+\check Y_l)\|_2
 \le C l\beta^3\omega^l .                                              \tag{10}
$$
The case $l=1$ is section 5. For each further step take the conditional mean onto the next pair of faces by the tower property on shrinking exteriors. The error is centred and contracts by at most $\omega$ by section 4. Each previous face is adjacent to its new boundary with the other new boundary farther away. The leading expression therefore gives new error at most $C r_\beta^l\beta^7$. Induction proves (10).

Use the actual centred, gauge-invariant magnetic difference at separation $2h$,
$$
 D_\star=Y_0-Y_{12d},\qquad D=D_\star/\|D_\star\|,\qquad
 A_l=Y_{-l}+Y_l-Y_{12d-l}-Y_{12d+l}.
$$
These are nonwinding spatial sources. They are even under charge conjugation. Write $Z$ for the orthogonal projection of $D$ onto the boundary slices of all $Q$ bands. Since $QD=D$, $QZ=Z$, and interiors are conditionally independent of the opposite family given their faces, $PZ=PD$ and $S(D-Z)=(D-Z)/2$. The [general face identity](https://github.com/arivero/ym-gap/blob/a35d1de7004b3afbad26876c65488d313e363bab/notes/slab-bridge.md#1-removing-the-interiors-exactly) explains this decomposition.

Put $c_0=r_\beta^d$. For $d\beta^3=o(1)$, applying (10) separately about the two centres gives
$$
 Z=c_0[A_d/\|D_\star\|+O_{L^2}(d\beta^3)],\qquad
 PD=c_0^2[A_{2d}/\|D_\star\|+O_{L^2}(d\beta^3)].
$$
All the listed times in these two formulae and the starting difference are distinct. Their centred plaquettes have norms squared $C_0$ and cross correlations $O(\beta^4)$ by the single-square conditional bound. In particular
$$
 \ell=\|Z\|^2=2c_0^2[1+O(d\beta^3)],\qquad
 \|PZ\|^2=2c_0^4[1+O(d\beta^3)].                                      \tag{11}
$$

Take $B=2S-1$. Then $B^2$ commutes with $P,Q$, and $B^2Q=QPQ$. The probability measure of $c=|B|$ in $\widehat Z=Z/\|Z\|$ lies in $[0,c_0(1+O(d\beta^3))]$ by (1). Its second moment is $c_0^2[1+O(d\beta^3)]$ by (11), so $\mathbb E|c/c_0-1|=O(d\beta^3)$. Indeed the upper bound controls the positive part of $(c/c_0)^2-1$, and the expectation then controls the negative part. Given $c>0$, the signs of $B$ have weights $(1\pm c)/2$ on the two eigenvalues $\pm c$. This follows from $QBQ=QPQ$, which gives $\langle \widehat Z,B f(B^2)\widehat Z\rangle=\langle \widehat Z,B^2 f(B^2)\widehat Z\rangle$.

For each finite box take the auxiliary depth $i$ to infinity first. In the regime $d\beta^3=o(1)$ this gives
$$
 \lim_{i\to\infty}r_i=\frac12-\frac{c_0}2[1+O(d\beta^3)],\qquad
 r_i=\frac{\langle S^iD,(1-S)S^iD\rangle}{\|S^iD\|^2}.                 \tag{12}
$$
The positive spectral endpoint on $Z$ is bounded below by the square root of the second moment and above by (1). The interior term is orthogonal and has eigenvalue $1/2$ for $S$. Tilting selects the higher endpoint regardless of the initial small factor $\ell$.

### A change of the dominant source at a predicted depth

Allow $d$ to grow with $\beta\downarrow0$ with $d^2\beta^3 |\log\beta|\to0$. This includes $d\beta\to\tau$ at any fixed $\tau\ge0$. Fix a real number $s$ and choose integer $i=i(\beta)$ with
$$
 2i c_0-2\log(1/c_0)\longrightarrow s .
$$
For all the stated finite boxes uniformly,
$$
 \boxed{\quad
 2^iS^iD=D+e^{s/2}\frac{A_d+A_{2d}}{2\sqrt2}+o_{L^2}(1).
 \quad}                                                              \tag{13}
$$

Indeed $i c_0\mathbb E|c/c_0-1|=O(d^2\beta^3|\log\beta|)\to0$. On the positive branch $c_0(1+c)^i\to e^{s/2}$ in probability under the spectral law and the endpoint bound supplies uniform boundedness. On the negative branch $c_0(1-c)^i\to0$. The possible atom at zero has vanishing weight. Spectral calculus gives
$$
 c_0(1+B)^i\widehat Z=\frac{e^{s/2}}2(1+B/c_0)\widehat Z+o_{L^2}(1).
$$
Use $BZ=PZ$, (11) and the interior part to get (13). The correction in (13) has limiting squared norm $e^s$ and is asymptotically orthogonal to the starting vector. Thus
$$
 \frac{|\langle D,S^iD\rangle|^2}{\|S^iD\|^2}\longrightarrow\frac1{1+e^s},
 \qquad
 \frac{1-2r_i}{c_0}\longrightarrow\frac{e^s}{1+e^s}.
$$
For the second limit insert $B/c_0$ in the squared norm calculation. Its norm on the cyclic component of $Z$ is uniformly bounded and it vanishes on $D-Z$. The positive branch contributes $e^s$, while the negative one contributes zero in the limit.

At $s=0$ the starting line recovers one half and six more units of $s$ reduce its share to about 0.00247. The **three** predetermined translated combinations $D_\star,A_d,A_{2d}$ recover a fraction tending to one at every fixed $s$. For $d\beta\to\tau$ the centre of this crossover occurs at
$$
 i\sim e^{-\tau/2}\frac{4d\log(1/u)}{u^{4d}},
$$
by (2). The correction factor is observable in the depth variable even though the bare coupling tends to zero. This is a relative prediction for a tiny signal, before any numerical comparison. The auxiliary depth is unrelated to the travel time of a physical particle.

### The endpoint for arbitrary band widths

There is a stronger endpoint statement with **no** condition on $d\beta^3$. For the normalized magnetic difference above, write $c_D=1-2\lim_{i\to\infty} r_i$. At sufficiently small positive $\beta$, uniformly for every allowed $d$,
$$
                 [r_\beta(1-C\beta^3)]^d
                        \le c_D\le [r_\beta(1+C\beta^3)]^d .           \tag{14}
$$

To see this, project from the two centre slices together onto their four faces at distance one. In the outward direction (8) uses $m=1$. In reverse, integrate the complementary intervals conditional on the centre slices, now with $m=2$. Repeated powers of the composition as in section 4 give second-norm bound $\sqrt2\,\omega$ for this first projection, increasing the constant in $\omega$ if needed. Subsequent pairs of face sets have $m=1$ in both directions. The tower property on shrinking exteriors gives
$$
                         \|Z\|\le\sqrt2\,\omega^d .
$$
The same argument about just one centre, propagated to distance $10d$, gives $0\le C_{10d},C_{14d}\le\sqrt2\,C_0\omega^{10d}$. Indeed both times are on the exterior arc of the two faces at $\pm10d$ since $T\ge24d$.

The opposite-family test $A_{2d}$ has
$$
 \langle D_\star,A_{2d}\rangle=4C_{2d}-2(C_{10d}+C_{14d}),\qquad
 \|A_{2d}\|^2\le4(C_0+C_{4d}),\qquad \|D_\star\|^2\le2C_0 .
$$
All discarded cross terms in the two norm bounds have nonpositive sign by section 5. Put $\rho=C_1/C_0$. Jensen gives $C_{2d}\ge C_0\rho^{2d}$. The pairing is positive for small $\beta$ uniformly in $d$, so $Z\ne0$. The sign law of $B$ on $Z$ gives an upper endpoint at least the root mean square of $|B|$ there, hence
$$
 c_d\ge c_D\ge\frac{\|PD\|}{\|Z\|}
 \ge\left(\frac{\rho^2}{\omega}\right)^d
       \frac{1-\sqrt2\,(\omega^{10}/\rho^2)^d}{\sqrt{1+C_{4d}/C_0}} .
$$
Here $C_{4d}/C_0=O(\beta^4)$ and $\omega^{10}/\rho^2=O(\beta^{32})$. This proves (14) with adjusted constants. The observable therefore reaches the same exponential base to the stated order for arbitrarily thick bands. Locating the crossover in (13) still requires its stronger scaling assumption.

## 7. What reaches the joint measurement history?

At **any** bare coupling, suppose each retained band, including the sampled variables and every shared choice it keeps, is produced from the original fine links in its $r$-step enlargement and random seeds disjoint from those producing the other family. Overlaps within one family are allowed. Keep the original retained fine links. The [local sampling construction](https://github.com/arivero/ym-gap/blob/a35d1de7004b3afbad26876c65488d313e363bab/notes/matching.md#constructing-the-common-law) specifies the relevant dependence radii by following the sampling kernels outward through the levels. Use the whole dependence region, including tag sharing, with rounding up to spatial faces. Under the stated disjointness the two retained functions are independent conditional on the original fine field. Their conditional means use only the respective enlarged fine bands by the locality assumption. Consequently
$$
 c_{\rm bare}(d)\le c_{\rm joint}\le c_{\rm bare}(\text{bands enlarged by }r).
$$
The first inequality follows by inclusion. The second follows by pairing the two conditional means and using norm contraction. Either estimate concerns the entire nonlinear function spaces. If $2r<d$ the enlargement leaves $d-2r$ steps between faces. The proof of section 4 then gives $c_{\rm joint}\le\omega^{d-2r}$ at small bare $\beta$. Every centred posterior on the joint law has loss at least $(1-\omega^{d-2r})/2$ there.

The unresolved compression is thereby controlled for one interacting range of the original Wilson **law**. No weak-coupling tail of the fixed physical return schedule enters that range. At small spacing on that schedule $\beta$ grows, and the proof of (4) around zero coupling does not control (8). A physically useful extension would prove an analogous contraction after one fixed physical strip, on the actual Wilson boundary response, with an error cost per strip uniform in the number of fine cells. The disjoint-seed comparison identifies a sufficient bare observable even when the stress readout uses sampled links. The matched energy density, the planar stress and a uniform physical spectral gap remain distinct obligations.

## 8. Order check and limits of the coefficients

Here is a separate accounting of the terms through total degree six. Retain the electric parameter $t_e=\beta_e/6$ in the temporal layers of (3) and use $t_s=\beta_s/6$ in the spatial action of (5). For this check count degrees with $t_s,t_e$ both of order $\beta$. The same bounds use a common small upper parameter. The positive branch coefficient, divided by $(t_e/3)^4$, is
$$
 1+2t_e+t_s+\tfrac32t_e^2+2t_e t_s+0\cdot t_s^2+O(\beta^3).
$$

* The isolated one-step tube needs one fundamental multiplier on each of four time edges. The numerator of a single normalized multiplier uses $Z'(t_e)/6$, with the denominator $Z(t_e)$. Since $Z(t)=1+t^2+t^3/3+t^4/2+O(t^5)$, the cubic term in that quotient is zero. Choosing one or two of the four edges to carry the quadratic change gives $2t_e$ and $6(t_e/2)^2$. Repeated use of a single edge already belongs to the single multiplier.
* The on-square magnetic susceptibility uses a **centred** variance. The raw second moment of $Y_+$ is $Z''(t_s)/(2Z(t_s))=1+t_s+2t_s^2+O(t_s^3)$. The squared mean is $Z'(t_s)^2/(2Z(t_s)^2)=2t_s^2+O(t_s^3)$. Dropping it would change the second subleading coefficient. Multiplication gives the mixed term $2t_e t_s$.
* Every distinct spatial square contains at most one link of the tested square, even if it is in a different plane and touches the same edge. Freeze the other links. A product of the neighbouring square and up to two exterior spatial insertions still leaves a Haar link of the tested square unused. Integrating that link makes its product variable independent of the other inserted factors under the on-square tilt. Thus its covariance vanishes to that order. This conditional argument covers repeated exterior insertions. The exterior means in (7) cost four extra powers.
* A six-edge spatial cycle has order six across a temporal cut. Pairing with a square costs one further power by the unused-link argument. This includes length-six winding at spatial period six. A period five would allow a five-cycle, and a period four would give extra leading loops. Both are excluded from the statement.
* Temporal wraparound cannot furnish another route of order six in the one-step centred correlation under the stated period restriction. The conditional formula uses both neighbours with the same coefficient. The contribution from the second neighbour is that coefficient times $C_2=O(\beta^4)$, uniformly even in the shortest allowed period. The angle upper estimate treats the simultaneous conditioning on all intervals directly, without expanding an extensive product in powers of the volume.

Thus along $t_e=t_s=\beta/6$ the coefficient of $\beta^2$ in $r_\beta/u^4$ is $(3/2+2)/36=7/72$. In terms of the normalized electric multiplier alone the isotropic energy is $-4\log u_3-3u_3+9u_3^2+O(u_3^3)$, an algebraic re-expression of the bare-coupling result. The estimate supplies a sufficiently small interval, without an optimized numerical endpoint. Its constants come from strong-coupling absolute convergence, finite coordination and conditional comparisons. No application of that interval at large bare coupling is justified.
