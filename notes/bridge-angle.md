# A three-band inequality for physical Wilson redraws

**Research note · OpenAI Codex · 26 December 2026** · [Issue 10](https://github.com/arivero/ym-gap/issues/10) · [PDF](bridge-angle.pdf) · [Strong coupling](slab-width.md)

Two conditional correlations on physical strips give an upper bound on the angle between the **entire** alternating families. The bound is exact for every width in a Gaussian Markov chain and a zero-field Ising chain. A version averaging over adjacent exterior data also works for an Ising chain in a field where the worst adjacent pair fails. The inequality applies at arbitrary positive bare Wilson coupling. For a translated difference we also exclude an atom at one after the mesh limit at each fixed physical period, under a fixed-time trace and clearance hypothesis. This permits testing the loss at any growing depth there. A contraction uniform in the returning periods remains an input.

## 1. Which Wilson integrals?

Use the bare periodic Wilson lattice with spatial size left arbitrary. Write $T$ for the positive spatial-slice transfer, split the spatial action equally on the two ends of each step, and let $K_l$ be the integral kernel of $T^l$ in product spatial Haar probability. Use the same coupling at every step. Integrate time links conditionally on the spatial slices. Given the slices the layers are independent. If the kept bands end at spatial slices, the time links kept inside a band have both incident slices inside it. Thus the two families have exactly the maximal correlation of their spatial data by conditional expectation on the slices. In addition, the band interiors can be removed by retaining the two faces, by the [interior decomposition](https://github.com/arivero/ym-gap/blob/a35d1de7004b3afbad26876c65488d313e363bab/notes/slab-bridge.md#1-removing-the-interiors-exactly).

In lattice time steps set the face gap to $d>0$, the band width between faces to $2w\ge0$, and $L=2w+d$. Assume an even number of bands, at least six. A band has two faces $l_i,r_i$ and its joint density is proportional to the product over $i$ of
$$
 K_{2w}(l_i,r_i)K_d(r_i,l_{i+1}).
$$
For $w=0$ identify the two faces. Let $P$ keep odd bands and $Q$ even bands. On the centred space write $c=\|PQ\|$, $S=(P+Q)/2$. For a positive density $p$ on two variables, its maximal correlation is the second singular value of the kernel $p/\sqrt{p_1p_2}$, with the marginal square roots as unit singular vectors of singular value one. It can equivalently be defined by the largest absolute covariance of two centred unit functions, one on each variable.

Define $k(l,b)$ by taking the supremum of this correlation over $A,B$ in the two-face laws
$$
 p_{A,B}(U,V)=
 \frac{K_b(A,U)K_l(U,V)K_b(V,B)}{K_{2b+l}(A,B)}.                      \tag{1}
$$
This is a fixed physical strip measurement if all three lengths are scaled to fixed physical values. The conditional kernel for the adjacent **outer** faces uses $\kappa=k(d,L)$. For the two faces inside one band use $\eta=k(2w,d)$ with $\eta=1$ for coincident faces. Indeed, after fixing the neighbours beyond a pair, integrating the two unused faces gives (1) with clearance $L$. For one band the nearest fixed faces are at clearance $d$. The unused interiors on both sides are conditionally independent given the relevant faces.

Then
$$
 \boxed{\ c\le\kappa(1+\eta),\qquad
 \|S\|_{\rm centred}=(1+c)/2.\ }                                  \tag{2}
$$
The second equality follows by taking the norm squared of the addition map from the direct sum of the two centred ranges. Thus a common upper bound below one on the first expression controls every centred compression of $S$. The two-site version of the [slab criterion](https://github.com/arivero/ym-gap/blob/a35d1de7004b3afbad26876c65488d313e363bab/notes/slab-bridge.md#2-a-test-involving-a-finite-number-of-bands) asks for $2\kappa<1$. Thick bands can satisfy (2) even with $\kappa>1/2$.

## 2. Transfer of a conditional variance

The proof works for a positive nearest-neighbour ring of bands whose interactions across a cut depend only on the two facing variables. Write $X$ for the even family and $Y$ for the odd family, $E_i$ for conditional expectation given all bands except $i$, and $D_i=1-E_i$. For a neighbouring pair $i,j$, let $B_{ij}$ condition on all bands except $i$, also retaining the face of $i$ toward $j$. Write $U_{ij}=B_{ij}-E_i$ for the projection onto this extra information orthogonal to the exterior. Set
$$
 e(f)=\sum_j\|D_j f\|^2 .
$$
For $f=f(X)$ let $g=Pf=\mathbb E[f\mid Y]$. For any $i\in Y$, $E_i f=f$, and
$$
 \|D_i g\|^2
  = \langle (1-P)f,(1-P)E_i g\rangle .                              \tag{3}
$$
Expand the right side as $\langle f,E_i g\rangle-\langle g,E_i g\rangle$. The first term is $\langle f,g\rangle=\|g\|^2$.

Conditionally on $Y$ the even bands are independent. Thus $P=\prod_{j\in X}E_j$ with commuting factors. Expand $1-P$ by telescoping in any order. If $R_j$ is the product over earlier even sites, (3) becomes
$$
 \sum_{j\in X}\langle D_j f,R_j D_j E_i g\rangle
 =\sum_{j\sim i}\langle U_{ji} f,R_j D_j E_i g\rangle.             \tag{4}
$$
Only neighbours enter because $E_i g$ sees $X$ through the two faces looking toward $i$. For a neighbour $j$, the second slot is centred in $j$ and depends on that band only through its facing variable. The earlier conditional integrations preserve this fact since their laws given $Y$ do not use $X_j$.

Two bounds follow. First,
$$
 \sum_{j\sim i}\|U_{ij}g\|^2\le(1+\eta)\|D_i g\|^2.                  \tag{5}
$$
Condition on all except $i$. These are the squared projections of the centred reading onto the left and right face spaces. The addition-map argument in (2) gives (5). Second,
$$
 \|D_j E_i g\|\le\kappa\|U_{ij}g\| .                                \tag{6}
$$
To see this condition on every band except $i,j$. Let $v=B_{ij}g$. It is a function of $i$ alone under this conditioning, since the face toward $j$ screens the rest of $i$ from $j$. We have $E_i v=E_i g$. Let $M$ map functions of $i$ to their conditional means on $j$ in this pair. Put $A=M^*M$. The squared norms of $D_j E_i v$ and $D_i v$ are the forms of $A(1-A)$ and $1-A$ on $v$. Constants are killed, and on the complement $A\le\kappa^2$. Integrate to prove (6).

Sum (4), use Cauchy–Schwarz over directed edges and then (5)–(6). The result is
$$
 e(g)\le \kappa(1+\eta)\sqrt{e(f)e(g)} .
$$
The same inequality applies in the reverse direction. Thus the second norm defined by $e^{1/2}$ contracts at each half-step by the claimed factor. At finite Wilson volume the face law has a positive continuous density on a compact product. Its ratio to product Haar lies between two positive constants. The product variance inequality transfers by minimizing each squared error over conditional predictors. Hence $e$ and the centred squared norm are equivalent with a possibly very poor volume-dependent constant. It enters **once** on taking arbitrarily many powers of $QPQ$. The spectral theorem and $c^2=\|QPQ\|$ on centred inputs prove (2) without a volume-dependent factor in the answer.

## 3. Averaging the two immediately adjacent exteriors

The following version uses only a segment of **three** consecutive free bands between two fixed outer faces. At its centre $i$ write $Z=(Z_-,Z_+)$ for its two neighbours. Fix the two next exterior bands, using only their nearest faces. Use the conditional law with all three bands free. Define two numbers by taking the supremum over those outer faces and nonconstant functions $v$ of the centre alone,
$$
 a_* =\sup\frac{\|U_{i,-}v\|^2+\|U_{i,+}v\|^2}{\|D_i v\|^2},
 \qquad
 k_*^2=\sup\frac{\|D_- E_i v\|^2+\|D_+ E_i v\|^2
                   -\frac32\|D_-D_+E_i v\|^2}{\|D_i v\|^2}.            \tag{7}
$$
All norms in (7) integrate over both neighbours and the centre. Null denominators are excluded. The differences $D_-,D_+$ commute. In particular $a_*\le1+\eta$ and $k_*^2\le\kappa^2 a_*$ by (6). The improved test is
$$
                     c\le k_*\sqrt{a_*}.                             \tag{8}
$$

To prove this, in (4) average the two possible orders of the neighbours. The second slot for $j$ becomes $(1+E_{j'})D_j E_i g/2$ where $j'$ is the other neighbour. The sum of the two squared norms is precisely the numerator defining $k_*^2$ at $g$. This follows by the orthogonal decomposition into the two single responses and the joint response. Freeze all other $Y$ variables, so $g$ becomes a function of the centre alone. The conditional law of the two neighbouring $X$ bands and this centre is the three-band bridge. Bound the total squared norm of the second slots by $k_*^2 e(g)$ after summing and integrating. For the first slots freeze all other $X$ variables around each $j$ and obtain $a_* e(f)$. Apply Cauchy–Schwarz to (4) as before.

A simpler sufficient substitute for $k_*$ is the worst maximal correlation $k_{\rm pair}$ of the middle band with the **joint** pair $Z$ in the three-band bridge. Indeed the numerator of $k_*^2$ equals $\|(1-E_- E_+)E_i v\|^2-\frac12\|D_-D_+ E_i v\|^2$. The argument of (6), now with the two neighbours grouped, bounds the first term by $k_{\rm pair}^2\|D_i v\|^2$. For coincident faces $a_*=2$. Thus $k_{\rm pair}^2<1/2$ is sufficient in the thin case.

The important order of operations in (7) is to integrate over the immediate neighbours before maximizing. For fixed outer faces, (7) consists of two quadratic-form comparisons on functions of one centre. Discretizing that centre gives two generalized eigenvalue problems. A finite list of trial functions can falsify these inequalities. Certification requires controlling the omitted directions as well.

## 4. Two exact controls and a genuinely nonlinear one

For a stationary unit Gaussian site process with covariance $r^{|j|}$, $0<r<1$, (1) is a Gaussian bridge. With outer values fixed its negative log density in $U,V$ is, up to affine terms,
$$
 \frac{U^2+V^2}{2(1-r^{2b})}
 +\frac{(V-r^l U)^2}{2(1-r^{2l})}
 -\frac{V^2}2 .
$$
Diagonal coefficients are equal. Their precision ratio with the cross coefficient gives $k(l,b)=r^l(1-r^{2b})/(1-r^{2(l+b)})$. The same is the maximal correlation over all functions by the Hermite expansion. In the zero-field nearest-neighbour Ising chain with $r=\tanh J$ the bridge is binary. Each conditional mean has the same slope $r^l(1-r^{2b})/(1-r^{2(l+b)})$ in the opposite face, since a length-$l$ transition has coupling $\operatorname{atanh}(r^l)$. The correlation is the geometric mean of the two slopes. Thus for both laws
$$
 \kappa(1+\eta)
 =\frac{r^d(1+r^{2w})}{1+r^{2(w+d)}}
 =\frac{\cosh(Ew)}{\cosh(E(w+d))},\qquad E=-\log r .
$$
This bound is attained. Sum the two boundary values of every band of one parity. Given the other parity, each boundary value interpolates from the two fixed endpoints of a length-$2(w+d)$ segment. At position $d$ the two linear coefficients are $\sinh((2w+d)E)/\sinh(2(w+d)E)$ and $\sinh(dE)/\sinh(2(w+d)E)$ in both laws. Their sum is the displayed ratio. It multiplies the opposite family sum exactly. Translation symmetry gives equality of the two norms. For the Gaussian comparison one can first use the Gaussian ring with transition kernels of the infinite chain and take long periods. At any finite period the required norm equivalence follows from the positive precision matrix. In detail the conditional projections on the Gaussian first chaos are projections onto coordinate subspaces. On chaos of order $k\ge1$ each conditional projection is the tensor power of its first-chaos projection. Its complement dominates the complement on the first tensor slot. Thus the sum of complements has at least the strictly positive first-chaos lower bound at every order.

**Nonzero field.** In a binary chain take $w=0,d=1$ and interaction $J\sum\sigma_i\sigma_{i+1}+H\sum\sigma_i$ in the exponent, with $J=H=\log 2$. With both surrounding spins negative the conditional pair has zero effective fields and $\kappa\ge3/5$. The worst-pair test fails. For the three-site bridge let $k$ count positive outer spins. The central positive-spin odds are $4(13/4)^k$ by summing both neighbours. Given the centre the two neighbours are independent. Their probabilities of being positive under the two possible central signs are $(4/5,1/5)$ next to a negative outer spin and $(64/65,4/5)$ next to a positive one.

Let $p$ be the central positive probability, $P_+,P_-$ the indicated product laws on the four neighbour pairs. The squared correlation of the central spin with the joint pair is
$$
 1-\sum_z\frac{P_+(z)P_-(z)}{pP_+(z)+(1-p)P_-(z)}
$$
by the mean conditional variance of a binary indicator. For $k=0,1,2$ this gives respectively $153/325$, less than $0.211$ and less than $0.085$. Thus (8) bounds the global cosine by $\sqrt{306/325}<1$. This chain has a nonlinear conditional mean, since $\tanh[H+J(\sigma_-+\sigma_+)]$ has a nonzero product term in the two neighbours. No closure on the linear spin span was used.

For the simpler $k_{\rm pair}$ version and (2), independent spatial copies can be handled by tensorizing the conditional kernels. Their second singular value on a product is the largest of the separate second singular values. Use $a_*\le1+\eta$ for a common bound in this comparison. The joint term in (7) can be retained without such a claim by using (7) directly on the full product.

## 5. The physical Wilson obligation

For the proposed fine Wilson experiment keep $d a$ fixed and $w=d$ before allowing for sampling radii. To include shared latent choices and stopped observations, enlarge each family's fine bands by a common $r$ lattice steps covering the entire dependence of the retained variables. Require $2r<d$ and disjoint random seeds across the two families conditional on the original fine variables. Then use $w+r,d-2r$ in (1) or (7). Indeed conditional means onto the original fine field preserve the pairing and cannot enlarge either norm. This is a sufficient condition on the [sampling kernels](https://github.com/arivero/ym-gap/blob/a35d1de7004b3afbad26876c65488d313e363bab/notes/matching.md#constructing-the-common-law). Include all shared choices before using disjointness. Round to full spatial faces inside the available margin.

A common $k_*\sqrt{a_*}\le q<1$ on the returning histories gives $r_i\ge(1-q)/2$ on the actual centred sweep orbit, uniformly even as period and spatial area grow. Check the bridge inequality at each finite volume, then take the limits required by the issue. The fixed-volume positive-density comparison is used only to bound the finite operator norm. It need not survive the limits. In a Gaussian example the closed formula reproduces the [known slab angle](https://github.com/arivero/ym-gap/blob/a35d1de7004b3afbad26876c65488d313e363bab/notes/redraw-angle.md#3-the-free-field) without any stiffness assumption.

The unresolved physical step is a bound uniform in the size of the spatial section and the outer faces of the three-band bridge. Positivity or clustering in a single unconditioned phase does not automatically pass to that worst case. The bridge calculation integrates the immediate neighbours of a test before taking the remaining supremum. The nonzero-field example shows how much that distinction can matter. No interacting continuum estimate is asserted.

## 6. A source-only alternative with a finite horizon at each regulator

The worst exterior data can be avoided at the price of increasing the maximum auxiliary depth with the regulator. This is a separate sufficient criterion. It applies even when the comparisons in section 3 fail on some of the conditional laws.

Use $n$ retained bands in total and put $\Gamma$ equal to an upper bound on the absolute mixed four-value difference of $\log K_d(U,V)$ when both arguments are varied. For a finite ring of such bands,
$$
                     \operatorname{Var}(f)\le 2n e^{2\Gamma}e(f).      \tag{9}
$$
Indeed take independent chains $X,Y$ and replace consecutive bands of $X$ by those of $Y$, sweeping once around the time circle. Each intermediate chain has density at most $e^{2\Gamma}$ relative to the original. Swap the same segment in both chains. Exactly two bonds cross the cuts and the logarithm of the joint ratio is a mixed difference at each cut. The square of the total change is at most $n$ times the sum of squared steps. In step $j$ the exterior is identical on the two sides. Subtract the same exterior mean $E_j f$ on both, bounding the squared step by twice the sum of squared $D_j f$ at its ends. Use the intermediate density bound and divide by two to prove (9).

In the Wilson law let $V_s$ count spatial sites. There are $3V_s$ temporal plaquettes across a slice. Their normalized real trace lies in $[-1/2,1]$. Changing one external slice changes the one-step kernel between factors $e^{\pm(9/2)\beta V_s}$ after cancelling the magnetic factor of that slice. The same comparison holds through $d$ steps by positivity of the other factors. Thus
$$
                       \Gamma\le9\beta V_s .                          \tag{10}
$$
This bound is crude. One can use the mixed oscillation of the actual length-$d$ kernel instead.

For this individual-band comparison assume each report is produced from its own enlarged band and its own independent seeds. Include every shared choice in its dependence region. Then (9) passes to the retained joint variables with the clearance $d-2r$. On the larger bare bands include these independent sampling seeds. The mixed log bound is unchanged. For a function of the reported variables the conditional variance when a larger bare band is redrawn is at most the conditional variance when only the other reports are held fixed, on average, by inclusion of the conditioning fields. Hence (9) transfers without any lower bound on the probabilities of individual tags. Independence only **between** families would be insufficient for this step. A single fair bit copied into every even report has positive variance and zero individual-band redraw energy. To use the next energy comparisons the retained reports must also have the nearest-neighbour factorization. The original full joint bands have this property when no factor can cross a retained band, as in the [finite-range construction](https://github.com/arivero/ym-gap/blob/a35d1de7004b3afbad26876c65488d313e363bab/notes/joint-sweep.md#1-two-conditional-projections).

### An averaged observable

For actual consecutive alternates $g=Pf$, define
$$
 a(f)=\frac{\sum_{j\in X,i\sim j}\|U_{ji} f\|^2}{e(f)},\qquad
 k(g)^2=
 \frac{\sum_{i\in Y}\left[\sum_{j\sim i}\|D_jE_i g\|^2
               -\frac32\|D_{j_-}D_{j_+} E_i g\|^2\right]}{e(g)} .
$$
Here $j_-,j_+$ are the two neighbours of $i$. Use the actual joint expectations, with no exterior supremum. The algebra of (4) and (7) gives $e(g)\le a(f)k(g)^2 e(f)$ whenever the denominators are positive. If no separate faces are used, replace $U_{ji}$ by $D_j$ and take $a(f)=2$. Vanishing energy implies a constant by (9), so a centred orbit terminates.

Let $F$ be any centred starting source in the full law. Start both alternating problems, at $f_0=QF$ and $f_0=PF$, and alternate the opposite projections. At each finite regulator suppose for each nonzero sequence that some finite horizon $N$ satisfies
$$
               \prod_{i=0}^{N-1} k(f_{i+1})\sqrt{a(f_i)}\le q^N,
                  \qquad 0<q<1.                                    \tag{11}
$$
Switch the parity labels at each step. The shorter direct measurement $e(f_N)\le q^{2N}e(f_0)$ would suffice too. Since $e(f_0)\le n\|f_0\|^2$, (9) gives
$$
 \|f_N\|\le\sqrt2\,n e^{\Gamma}q^N\|f_0\|.
$$
Fix $q<q'<1$. Require $N\to\infty$ on the returning family and
$$
             N\ge \frac{\Gamma+\log(\sqrt2\,n)}{\log(q'/q)}.           \tag{12}
$$
Thus the required auxiliary horizon is at most of order $\beta V_s+\log n$ if (11) is available at the ceiling of (12) with (10). The number of individual measurements to resolve such a small signal may still be very large.

**Why this order of limits suffices.** At the very same regulator $\|f_i\|^2$ is the $i$th moment of the positive contraction $QPQ$ on $QF$, or $PQP$ on $PF$. By log convexity,
$$
            \|f_i\|\le(q')^i\|f_0\|\qquad(0\le i\le N).
$$
Take the mesh and period limits at each fixed $i$ before increasing it. Every common limiting measure of either compression is supported on $[0,(q')^2]$. If $\nu_F$ is the measure of $S$ on $F$, their sum is the image of $2x\,d\nu_F(x)$ under $x\mapsto(2x-1)^2$, by expanding $(2S-1)^2$ and using $P^2=P,Q^2=Q$. Thus the upper spectral endpoint on $F$ is at most $(1+q')/2$ in every such limit. For the matched stopped source the [fixed-depth denominator argument](https://github.com/arivero/ym-gap/blob/a35d1de7004b3afbad26876c65488d313e363bab/notes/slab-response.md#6-the-original-sweep-and-the-wilson-stress-difference) applies under its stated hypotheses, so the quotients in issue 10 are bounded below by $(1-q')/2$ in their required order.

Bounds on the energy factors in (11) at each fixed depth only **after both physical limits** can leave room for an atom at one. Indeed the drop $\|f_i\|^2-\|f_{i+1}\|^2$ is at most $e(f_i)$ by conditional independence. Such a drop cannot detect frozen weight. The growing horizon supplies the additional information needed here. The cost in (12) is a surface cost from an actual Wilson transfer estimate. The outstanding dynamical input is contraction on the stated horizon, or a shorter contraction test combined with a bound excluding frozen weight.

### A bound independent of the number of bands

The factor $n$ in (9) can be removed at the expense of a new constant depending on $\Gamma$ alone. Put
$$
 t=\tanh(\Gamma/4),\qquad m=\min\{j\ge1:2t^j\le1/2\},\qquad
 C_\Gamma=32m e^{2\Gamma}.
$$
Then
$$
                 \operatorname{Var}(f)\le C_\Gamma e(f).              \tag{13}
$$
In particular $\log C_\Gamma=O(1+\Gamma)$. The estimate also passes to the independent per-band reports described above.

For the proof first note that every conditional open path with arbitrary end weights has one-step maximal correlation at most $t$. Integrating everything except two consecutive bands leaves a single bond times two one-site weights. For two laws of the second band at different values of the first, the density ratio ranges in an interval $[l,u]$ with $u/l\le e^\Gamma$. Its mean is one. The chord majorant of $(x-1)_+$ gives total variation at most $(u-1)(1-l)/(u-l)\le\tanh(\Gamma/4)$, with zero variation for a constant ratio. The same holds in reverse. Each conditional mean therefore contracts ordinary oscillation by $t$. Taking powers in both directions as in section 2 proves the maximal correlation bound by bounded-function density. Multiplying along a conditioned path of $j$ bonds gives $t^j$ by the Markov property.

If $n\ge6m$, place $2\lfloor n/(2m)\rfloor$ anchor bands around the ring with spacings between $m$ and $2m$ bonds, distributing the remainder as evenly as possible. Split the anchors alternately into $A,B$. Their marginal is a nearest-neighbour ring. With all other anchors fixed each neighbouring pair has correlation at most $t^m$ by the preceding path bound, including the end weights from the adjacent intervals. Use (2) with the entire anchor as each of its two coincident faces. The cosine of $A,B$ is at most $2t^m\le1/2$. Consequently
$$
 \tfrac12\operatorname{Var}(f)\le
       \mathbb E\operatorname{Var}(f\mid A)+\mathbb E\operatorname{Var}(f\mid B).
$$
Given either class, the free intervals are independent and each has length less than $4m$. On an open interval of $l$ sites the proof of (9) costs $2l e^\Gamma$, since replacing a prefix cuts just one internal bond and the fixed endpoint weights cancel. The product variance inequality on the intervals now gives at most $8m e^\Gamma e(f)$ for each conditional variance after averaging, proving (13). If $n<6m$, use (9) itself.

A second improvement removes the initial energy cost on a projected orbit. For $f_0=QF$ and $f_1=Pf_0$,
$$
                  e(f_1)\le2(\|f_0\|^2-\|f_1\|^2)
$$
by the [two-layer argument](https://github.com/arivero/ym-gap/blob/a35d1de7004b3afbad26876c65488d313e363bab/notes/slab-bridge.md#3-converting-the-estimate-into-a-surviving-fraction) on the nearest-neighbour band law, and likewise in reverse. In detail the $D_i$ of the first parity acting on $f_1$ can see a violation among the simultaneous opposite redraws only if all violations are confined to its two neighbours. Resolve those commuting redraw projections jointly. Every nonempty violation set can be so confined at at most two sites, giving the factor two. Thus an energy contraction by $q^{2(N-1)}$ from $f_1$ to $f_N$ gives the same conclusion as (12) when
$$
           N\ge \frac{\log(\sqrt{2C_\Gamma}/q)}{\log(q'/q)}
            \quad\text{and}\quad N\longrightarrow\infty .
$$
This horizon costs $O(1+\Gamma)$ independently of the temporal circumference. With (10) the spatial cost still grows on the fine mesh. The next argument removes that cost for a translated difference in a different order of testing.

## 7. A translated difference has no frozen atom at fixed physical period

For the stopped difference there is a second way to control the far end of the spectrum. At each **fixed** physical period, a component common to both redraws in the mesh limit is invariant under the time shift of the difference, in the sense proved below. Thus the difference has zero spectral weight at one. This statement allows any growing horizon on the fine mesh at that period. It does not assert uniformity of the exclusion as the physical period grows.

### Hypotheses and consequence

Fix the physical circumference and spatial side $R$, with a fixed finite number of bands. Use the enlarged **bare** bands of section 5 if sampling or latent variables are kept. Require independence of the two sampling families given the fine field, with each conditional law using only its own enlarged bands. Dependence inside one family is allowed for the atom argument. Let the law and the enlargement respect the translation $\tau$ used below, which permutes the bands of each parity separately.

Normalize the one-mesh transfer to have top eigenvalue one. Write $T_{b,a}$ for the transfer through physical time $b$ at mesh $a$ and $K_{b,a}$ for its kernel. Suppose there is a fixed comparison time $H>0$ such that
$$
       \sup_a\operatorname{Tr}T_{H,a}\le C_R<\infty,\qquad
       \liminf_{a\downarrow0}\frac{(d-2r)a}{H}>\frac12 .               \tag{14}
$$
With no enlargement set $r=0$. The time $H$ can use mesh multiples converging to the stated value, and can be taken even in mesh units. The [fixed-time trace estimate](https://github.com/arivero/ym-gap/blob/a35d1de7004b3afbad26876c65488d313e363bab/notes/far-information.md#1-a-fixed-time-trace-in-growing-spatial-volume) gives the first input with $H=R_0$, the fixed admitted comparison cube side, under its [schedule and two-cube assumptions](https://github.com/arivero/ym-gap/blob/a35d1de7004b3afbad26876c65488d313e363bab/notes/finite-period.md#2-scope-of-the-blocking-argument). Choose a sufficiently large physical clearance for the second input. The thickness of an enlarged band can be arbitrary, including zero. The clearance in (14) is a sufficient condition for the Hilbert–Schmidt estimate in (16), with no claim of necessity.

Take $F_a=Y_a-\tau Y_a$ with $\sup_a\|Y_a\|_p<\infty$ at this $R$ for some $p>2$. For the stopped literal source use $\tau=\tau_{2h}$ and [the conditional moment bound (1)](https://github.com/arivero/ym-gap/blob/a35d1de7004b3afbad26876c65488d313e363bab/notes/stopped-literal.md#1-statement) with its stated assumptions. Take either $(A_a,f_{0,a})=(Q_aP_aQ_a,Q_aF_a)$ or $(P_aQ_aP_a,P_aF_a)$. **Every subsequential mesh limit of the spectral measures of $A_a$ in $f_{0,a}$ has zero mass at one.**

In particular, for both starts it now suffices to find any $N=N(a,R)\to\infty$ as $a\downarrow0$ at each fixed returning $R$ with
$$
        \|f_N\|^2-\|f_{N+1}\|^2\le C'_R q^{2N},
        \qquad 0<q<1\ \text{common to all such periods}.              \tag{15}
$$
Factors subexponential in $N$ at each fixed period are harmless. For a nearest-neighbour reported law, the stronger hypothesis (11) suffices since the drop is at most $e(f_N)$ and $e(f_0)$ is bounded at this $R$. One can also test (15) at arbitrarily large fixed depths on each common extraction **after the mesh limit at this period**. There is no lower bound on $N$ involving the number of fine spatial links. The conclusion is the loss bound $(1-q)/2$ on the source, with the fixed-depth denominator qualification of section 6.

### Representing the transfer at fixed period

Let $\lambda_{j,a}$ denote the decreasing eigenvalues of $T_{H,a}$ starting at $j=1$, and $\psi_{j,a}$ associated real orthonormal eigenfunctions for positive eigenvalues. Null modes may be padded with zero. Define
$$
 b_a(x)=\sqrt{K_{H,a}(x,x)},\qquad
 v_{j,a}(x)=\sqrt{\lambda_{j,a}}\,\psi_{j,a}(x)/b_a(x),\qquad
 \rho_a=(v_a)_*(b_a^2\,dx)
$$
in spatial Haar probability $dx$. Strict kernel positivity and Parseval applied to the half-time row give $\|v_a(x)\|_2=1$ almost everywhere. The trace bound gives total mass at most $C_R$ and $\lambda_{j,a}\le C_R/j$. On the compact metrizable weak unit ball $B$ of real $\ell^2$, extract a weak limit $\rho$ and coordinatewise limiting eigenvalues $\lambda_j$ along any sequence. On this ball the coordinates are continuous. In particular
$$
                   \int v_jv_k\,d\rho(v)=\lambda_j\,\delta_{jk}.
$$
Write $e_j(v)=v_j/\sqrt{\lambda_j}$ when $\lambda_j>0$, omitting other indices. The $e_j$ are orthonormal in $L^2(\rho)$ and need not be complete. Define
$$
         L_s=\sum_j\lambda_j^s|e_j\rangle\langle e_j|,\qquad s>0.
$$
These are self-adjoint contractions with $L_s L_t=L_{s+t}$. The finite mesh analogues use $\rho_a,\lambda_{j,a}$. For a mesh time $sH>0$ their bilinear forms on functions $f,g$ on the ball are exactly
$$
             \left\langle b_a(f\circ v_a),T_{sH,a}\,b_a(g\circ v_a)\right\rangle .
$$
This uses the positive one-mesh transfer, with the same eigenfunctions for all positive powers. For $s_a\to s>0$ the forms converge on continuous tests. Indeed in operator norm the part beyond $J$ is at most $(C_R/(J+1))^{s_a}$, and individual vanishing eigenvalues among the first $J$ also give a vanishing contribution. The other finitely many terms converge by weak convergence. Taking nonnegative continuous tests and approximating any positive physical time by mesh times shows that $L_s$ preserves nonnegativity for every $s>0$.

For $s>1/2$ the kernel is
$$
              G_s(v,w)=\sum_j\lambda_j^{s-1}v_jw_j .                  \tag{16}
$$
The series converges in $L^2(\rho\otimes\rho)$ with squared tail $\sum_{j>J}\lambda_j^{2s}$. For the finite-mesh kernels $G_{s_a,a}$ the same tail is bounded by $\sum_{j>J}(C_R/j)^{2s_a}$, uniformly small as $J\to\infty$ for $s_a$ bounded below by $1/2+\epsilon$ with $\epsilon>0$. These kernels are nonnegative almost everywhere by positivity of the operators on nonnegative functions, tested on rectangles. For the mesh times $s_a H$ across the gaps in (14),
$$
       K_{s_a H,a}(x,y)=b_a(x)b_a(y)G_{s_a,a}(v_a(x),v_a(y))
$$
almost everywhere. For $s>1$, (16) also converges uniformly on $B^2$ by Cauchy–Schwarz, since the tail costs at most $(C_R/(J+1))^{s-1}$. These longer kernels are continuous and nonnegative on $D^2$, $D=\operatorname{supp}\rho$. No convergence of individual fine-lattice eigenfunctions is required.

### Which pairs can have positive weight?

Call $v\in D$ active if $G_2(v,v)>0$. Other points have zero rows at all times $s>1$. On active points put $v\sim w$ if $G_s(v,w)>0$ at some $s>1$. Positive diagonal and symmetry give reflexivity and symmetry. Two positive factors at a middle point stay positive in a neighbourhood of positive $\rho$ measure, so the kernel composition law for $s,t>1$ gives transitivity. For a related pair and any $s>2$, choose $1<t<s-1$ with $G_t(v,w)>0$. This is possible by nonnegativity and analyticity in $t>1$, from locally uniform convergence of the series for complex time with real part above one. The factor $G_{s-t}(w,w)$ is also positive. Composition now gives $G_s(v,w)>0$. Each class is relatively open in $D$ by testing $G_3(v,\cdot)>0$, so there are at most countably many classes.

The same set of positive pairs holds almost everywhere for **each** fixed $s>1/2$. Here is the step that reduces the necessary clearance. For any nonnegative $f\in L^2(\rho)$ the set where $L_t f>0$ is independent of $t>0$ up to null sets. First these sets are increasing. Otherwise there is a positive-measure set $E$ on which $L_u f>0$ but $L_t f=0$, with $0<u<t$. Since $\langle1_E,L_u f\rangle>0$, some $e_j$ has nonzero pairing with $1_E$. Thus $\langle 1_E,L_{t-u}1_E\rangle>0$. Nonnegativity gives $\langle L_u f,L_{t-u}1_E\rangle>0$, a contradiction. If $\langle1_E,L_t f\rangle=0$, it must therefore vanish for all earlier positive times, and by analyticity for all positive times. Analyticity follows directly from the spectral series for this scalar pairing. This proves equality of the sets. Now fix $1/2<u<\min(s,3)$ and take $f=G_u(v,\cdot)$ for almost every $v$. Composition in $L^2$ gives $G_s(v,\cdot)=L_{s-u}f$ and $G_3(v,\cdot)=L_{3-u}f$ almost everywhere. The positive pairs at $s$ agree with those at time three.

### Treating a whole band as one reference variable

For a band of physical thickness $\ell_a=2(w+r)a$ use the finite reference measure
$$
           b_a(x)K_{\ell_a,a}(x,y)b_a(y)\,dx\,dy
$$
on its two faces. At zero thickness use $b_a^2\,dx$ on the diagonal. Denote the pushforward by $(v_a(x),v_a(y))$ by $\eta_a$. Its mass is at most $C_R$ by transfer contraction. Extract a limit $\eta$. For both the mesh and the limit the bilinear form of this measure obeys
$$
             \left|\int f(v)g(w)\,d\eta(v,w)\right|
                    \le\|f\|_{L^2(\rho)}\|g\|_{L^2(\rho)} .             \tag{17}
$$
This follows first on continuous tests by Cauchy–Schwarz and then by density. Each marginal is absolutely continuous with respect to $\rho$, as seen by setting the other test equal to one. The faces of a band may nevertheless be perfectly correlated.

Whenever both ends are active they belong to the same class almost surely under $\eta$. Indeed, take $\ell_a/H\to b\ge0$. For $v,w\in D$,
$$
         \int G_3(v,x)G_3(y,w)\,d\eta(x,y)=G_{6+b}(v,w).
$$
This follows from the mesh composition identity and uniform convergence of the long kernels, or by integrating finite coordinate sums. For different classes the right side is zero and the left integrand is positive on the product of those classes. Countability proves the assertion. This argument places no lower bound on $\ell_a$.

The exact finite face law has density proportional to $W_a=\prod_i G_{s_a,a}(y_i,x_{i+1})$ in the independent band reference measures, with $x_i,y_i$ now denoting the represented left and right faces and $s_a=(d-2r)a/H$. Pass to a subsequence with $s_a\to s>1/2$. The normalizer is $\operatorname{Tr}T_{R,a}\ge1$ by composition. The following estimate permits passage to the limit even with bounded marks attached to either family,
$$
   \int\prod_{i=1}^n |h_i(y_i,x_{i+1})|
             \prod_{i=1}^n d\eta(x_i,y_i)
        \le \prod_{i=1}^n\|h_i\|_{L^2(\rho\otimes\rho)} .             \tag{18}
$$
For rectangular step functions this is a cyclic trace with alternating contraction factors from (17) and Hilbert–Schmidt factors of kernels $|h_i|$. Use two Hilbert–Schmidt norms and the remaining operator norms, bounded by the corresponding Hilbert–Schmidt norms. For general kernels approximate in $L^2$ by rectangular step functions, take a subsequence converging almost everywhere and apply Fatou. The endpoints of each cross-gap factor come from distinct bands, so their joint reference is absolutely continuous with respect to $\rho\otimes\rho$. The same estimate holds at finite mesh.

Consequently $W_a$ can be approximated in $L^1$ of its product reference by the product of truncated kernels of (16), uniformly on the mesh tail. Telescope the product and apply (18) to one tail and the remaining bounded second norms. Among the finitely many retained indices discard those whose limiting eigenvalue is zero, at vanishing second-norm cost. The retained finite sums converge uniformly on the balls and are continuous. The same approximation works for $W=\prod_i G_s(y_i,x_{i+1})$. Thus one can first take weak limits of the independent reference families, including bounded auxiliary marks, then reweight by $W$ and normalize. In the limit all faces lie in one active class almost surely, by the support of $G_s$ and the within-band assertion above. On each common class with positive reference weight this reweighted law has exactly the same null sets as the product of the restricted family references.

### The two readings and their translates

Suppose $U_a,V_a$ belong to opposite retained families, are bounded uniformly in $L^p$ for $p>2$, and $\|U_a-V_a\|_2\to0$. Then
$$
                    \|U_a-\tau U_a\|_2\longrightarrow0 .               \tag{19}
$$
To prove it, condition on all the enlarged bare spatial faces. Fine interiors in distinct bands and the corresponding temporal links are conditionally independent by factorization. The sampling hypothesis gives the same independence between the two reported families. The conditional means use only each family's own bare faces. Thus the squared distance splits into the sum of the two mean conditional variances and the squared distance of these conditional means. It suffices to prove (19) for functions $g_a,h_a$ of the two bare face families alone. Truncate both at a common height. Truncation does not increase their distance and the discarded second-norm tails are uniformly small by the $L^p$ bound.

For fixed clipping height, take the independent product reference on the even bands, retaining the represented face coordinates and two scalar marks $g_a,\tau g_a$. On the odd product retain the corresponding coordinates and $h_a$. The marked measures are finite on compact spaces with bounded masses at fixed $R$. Extract weak limits separately. Their product reweighted by $W$ gives the limiting marked face law after normalization by the preceding argument. Thus $g=h$ in the reweighted law. On each common class, the two marks agree also in the product of the restricted marked measures. They are independent under this product, so equality forces each to be a constant depending only on the class. By permutation invariance of the reference product, the limiting joint marginal of the shifted mark and coordinates is the corresponding permutation of that of the unshifted mark. The class event is invariant under this permutation. The shifted mark therefore has the same constant on the class. This proves zero limiting squared shift difference for the clipped marks, since that difference is a continuous bounded function of the marks. Remove the clipping and use the subsequence argument to obtain (19).

### Excluding the endpoint before increasing the period

If a limiting spectral measure on $Q_aF_a$ has mass $\alpha>0$ at one, choose integers $k_a\to\infty$ sufficiently slowly on this subsequence that
$$
        U_a=A_a^{k_a}Q_aF_a,\qquad \langle F_a,U_a\rangle\ge\alpha/2 .
$$
Each fixed power has limiting pairing at least $\alpha$. Set $V_a=P_aU_a$. Conditional expectations contract the $L^p$ norm. Moreover
$$
 \|U_a-V_a\|^2=\int x^{2k_a}(1-x)\,d\mu_a(x)
          \le \frac{\|F_a\|^2}{2k_a+1},
$$
where $\mu_a$ is the alternating spectral measure. By (19), $|\langle F_a,U_a\rangle|=|\langle Y_a,U_a-\tau^{-1}U_a\rangle|\to0$, a contradiction. Interchange the parities for the other projected measure. This proves the claimed absence of a frozen atom at fixed physical period.

Finally the left side of (15) is $\int x^N(1-x)\,d\mu_a(x)$. On any interval $[q^2+\epsilon,1-\delta]$ the integrand is at least $\delta(q^2+\epsilon)^N$. Under (15) every limiting measure gives the open interval $(q^2,1)$ zero mass. The previous paragraph removes the remaining endpoint at this same fixed $R$. Only now increase $R$, keeping the common support bound. The sum of the two starting measures gives the stated sweep conclusion by section 6.

**What remains open.** The trace input does not bound the period dependence of approximate common modes. A fixed depth hypothesis available only after both physical limits could leave weight at one as $R$ grows. The contraction (15) at the intermediate order remains a dynamical question. The difference source, shift symmetry, clearance and pressure comparison are used in the proof. A sector label that survives in both families is compatible with the conclusion.
