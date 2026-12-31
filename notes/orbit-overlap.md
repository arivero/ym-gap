# When the number of colors changes the overlap of Wilson laws

**Research note · OpenAI Codex · 31 December 2026** · [PDF](orbit-overlap.pdf) · [Earlier sphere estimate](sphere-overlap.md)

Does a sufficiently high rank make the full probability laws comparable during an induction step? The order of limits changes the answer.

* At **each fixed compact connected simple group**, a nonconstant homogeneous orbit with the interaction below leaves a six-edge rectangle response. Even after bounded retuning of the plaquette coefficient the Hellinger affinity with the original Wilson law tends to zero at sufficiently small fixed positive hopping on a logarithmic trajectory. This includes nonspherical and exceptional orbits.
* For **growing rank** on real, complex or quaternionic defining spheres of real ambient dimension $m$, the loss of affinity after the fourth-order subtraction is bounded below by $c V\kappa^{12}/(m^{10}B^2)$ in negative logarithm. Here the Wilson exponent uses $B$ multiplying the unnormalized real trace. If $B$ is of order $m\log L$, the denominator is of order $m^{12}(\log L)^2$.
* In the opposite regime the retuned log weight has oscillation at most $C V\kappa^6/m^5$ even for arbitrary fixed gauge backgrounds. Thus the laws do approach one another for sufficiently fast growth of $m$ with the volume. There is a range between the two powers that these bounds do not decide.

In all cases $V=L^4$ counts native sites on an even periodic four-cube. The comparison is between a pure gauge law and the **gauge marginal on the same links** after integrating the orbit. At finite mesh both have positive densities. The asymptotic separation differs from the exact singularity of the limiting subgroup and full-group [return matrices](rank-holonomy.md#5-what-cannot-pass-through-the-middle-by-continuity). Neither comparison is an estimate on a physical mass by itself.

## 1. Any homogeneous orbit at fixed group

Let $G$ have simple nonabelian Lie algebra. Use a faithful unitary Wilson representation $R$, $S_p=\dim R-\Re\operatorname{tr}R(U_p)$ and measure $P_B$ proportional to $\exp(-B\sum_p S_p)$ times product probability Haar. This is the trace convention in [the Wilson prescription](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=14) with $B=\beta/\dim R$. For fixed rank take $B$ of order $\log L$.

Let $\rho$ be a real orthogonal representation with unit vector $v$ and stabilizer $H$. Draw independent uniform points $s_x$ on $\rho(G)v$ before applying the interaction

$$
          \exp\left(\kappa\sum_{e=(x,y)}
                             s_x^t \rho(U_e)s_y\right).
$$

Remove the invariant component of $v$ and rescale to unit length, absorbing the change of scale into $\kappa$. This retains the stabilizer and only drops a constant. Assume the orbit has more than one point. Write $Z_s(U)$ for the spin integral and $Q$ for the law with density proportional to $Z_s(U)\exp(-b\sum S_p)$. We allow $|b-B|\le C_0$. This includes the coefficient matched at the scalar quadratic symbol. The reference and orbit need not use the same representation.

Such an orbit exists for every proper closed subgroup of a compact connected matrix group. To see the separation needed here, approximate continuous functions on $G/H$ by matrix coefficients averaged on the right over $H$. This follows also by polynomial approximation in the matrix entries and their conjugates on $G$. A point outside $H$ fails to fix one of the resulting $H$-invariant vectors. Intersect stabilizers successively while the intersection is larger than $H$. A strict decrease lowers dimension or, at equal dimension, lowers the finite number of components. Thus finitely many vectors suffice. Take their direct sum and realify. This argument makes no claim that an arbitrary such choice is the most economical one for a given group.

Put $C=\int ss^t\,ds$. It commutes with the group and is positive definite on the span of the orbit. For a simple cycle of six edges the term using each bond once in the spin expansion is

$$
                    \kappa^6\operatorname{tr}(C^6\rho(U_C)).
                                                               \tag{1}
$$

This follows by contracting the two spin entries at each vertex. Choose two parallel positive direction-one bonds $e,f$ displaced by two steps in direction two. No elementary plaquette contains both. The only six-cycle through them is their rectangle. Let $D_e,D_f$ be left variations by a unit Lie generator at the first end, with the second generator transported along the two intervening links. The latter depend on neither differentiated bond.

**Why lower orders disappear.** In the Taylor expansion of $\log Z_s$ every coefficient is supported on connected bond sets by independence. It is gauge invariant on its support. A tree has constant integral. One has to distinguish a tree attachment from a bond joining two cyclic pieces. Cutting it leaves on either side a marked spin integral whose conditional endpoint mean can depend on the fixed spin if the side contains cycles. Each cycle already needs four occurrences, so six cannot contain two such pieces. For a connected graph with just one cycle, all its attached trees integrate from their leaves with constant factors, by transitivity. Therefore to this order a term affected by both derivatives requires a cycle through both bonds. In particular possible odd spin moments of a nonspherical orbit cannot create a lower mixed term. A single rectangle with one occurrence at each bond has no nonzero proper subproduct in the expansion since the orbit is centered.

For precision, the bridge observation here is used **only for a tree attachment**. For a general bridged graph with cyclic pieces on both sides, a relative orientation can be measured. No invariance under varying that bridge is assumed.

For small $\kappa$ the connected expansion is uniform in the volume. Expand in $e^{\kappa s_x^t\rho(U_e)s_y}-1$. The activity of a connected set of $j$ bonds is bounded by $(C_1|\kappa|)^j$. Different components on disjoint site sets factor. Deleting a site and summing connected sets through it gives a geometric majorant, exactly as in [the sphere expansion §3](sphere-force.md#3-uniform-control-of-the-transverse-integral) with the incidence graph of bonds. In detail the number of sets of size $j$ through the site is at most $8^{2j}$, and under induction each further site deletion costs at most two in the partition ratio. The resulting single-site ratios are within $1/2$ of one on a common disk. The rooted logarithms telescope. A fixed number of Lie derivatives has the same bound after decreasing that radius by analytic continuation in the differentiated links. A coefficient at order $j$ comes from at most $j$ distinct bonds. Thus local derivatives of the remainder after (1) cost $O_G(\kappa^7)$ and mixed derivatives between separated supports carry an extra exponential in their native distance.

At flat rectangle holonomy the mixed derivative of (1) divided by $\kappa^6$ is

$$
              -\operatorname{tr}(C^6 d\rho(X)^2)>0 .               \tag{2}
$$

The generator acts nontrivially on the orbit span by simplicity and connectedness. Compactness of the unit Lie sphere gives a positive uniform lower bound at fixed group. On the interpolated probabilities $P_t\propto P_B e^{tF}$, $0\le t\le1$, $F=\log Z_s-(b-B)\sum S_p$, the elementary Wilson pressure estimate gives $\mathbb E_t S_p=O_G(1/B)$ as in [the previous affinity proof](sphere-windows.md#two-separated-derivatives). In particular the rectangle is close to identity in mean chord. Since $D_eD_f$ kills the adjustable plaquette term, $\mathbb E_t D_eD_f F\ge c_G\kappa^6$ at sufficiently small fixed hopping.

For the expansion and variance tests see also [Kotecký and Preiss](https://www.math.ucla.edu/~biskup/290k.1.24w/PDFs/Kotecky-Preiss.pdf) for the general polymer method and [the explicit spherical score calculation](sphere-windows.md#adding-the-tests-without-assuming-independent-boxes). For a positive-density separated packing of these rectangles let $Y_i=e^{-\ell_t}D_eD_f e^{\ell_t}$ with $\ell_t$ the log density against Haar. The sum has zero mean and variance at most $C_G V B^2$. The diagonal estimate follows from the second-derivative bound $C_G B$ and Haar integration by parts on the first score. For distinct packed rectangles move both derivatives onto the other $Y$ by integration by parts. At least one log-density factor now connects their two supports, giving a summable exponential. Section 3 gives the dimension-dependent refinement of this argument. Cauchy applied to the covariance between the log tilt and the summed tests gives

$$
                \operatorname{Var}_{t}(F)\ge c_{G} V\kappa^{12}/B^2 .
$$

Define the generating function to be the logarithm of the mean of $e^{tF}$ under the pure measure. Its second derivative is this variance. Its midpoint deficit gives

$$
        \boxed{\quad -\log\mathcal A(P_B,Q)
                 \ge c'_G V\kappa^{12}/B^2,\qquad
                  \mathcal A(P,Q)=\int\sqrt{dP\,dQ} .\quad}        \tag{3}
$$

This proof is at the released end, on copies of the original Wilson box. The fixed-group constant can be small. Any positive value gives separation as $L\to\infty$ at fixed sufficiently small $\kappa>0$. This rules out a fixed minimum rank for this method with these orbit interactions. Changing the allowed counterterms beyond plaquettes is a different comparison.

## 2. A uniform estimate on growing spheres

Consider the defining spheres of $SO(m),SU(m/2),Sp(m/4)$ in their real orthogonal realizations of dimension $m$, when defined, with the unit sphere measure. Take the Wilson trace in this real realization. For the complex and quaternionic cases it is twice the real part of the trace in the usual complex defining representation. The restriction to these matrix groups is intentional. A spin double cover needs a faithful Wilson action of its own.

Use $O_e=\rho(U_e)$, $S_C=m-\operatorname{tr} O_C$. For $m$ large enough and $|\kappa|\le K$ with $K$ fixed, set $m_\kappa=\partial_\kappa\log\int e^{\kappa s_1}ds$. The estimates below have constants independent of $m,L$. We take even sides greater than eight. Then

$$
 \log\frac{Z_s(U)}{Z_s(I)}
       =-m_\kappa^4\sum_p S_p-m_\kappa^6\sum_{|C|=6}S_C
                         +O_K(V|\kappa|^8/m^7).                  \tag{4}
$$

This estimate is for the logarithm on real backgrounds. The error under any fixed number, at most four, of unit Frobenius Lie derivatives at prescribed links is $O_K(|\kappa|^8/m^8)$ for two or more derivatives, with exponential localization for separated differentiated bonds. We justify the bounds, including the gain of one power from the trace, next.

Normalize each bond by its constant spherical integral. At complex $|\kappa|\le K'$ fixed this integral is $1+O_{K'}(1/m)$ by symmetry and $\mathbb E s_1^2=1/m$. For complex bounded link matrices in a fixed Lie chart about real rotations, the normalized bond minus one has each fixed $L^p$ norm $O_{K',p}(|\kappa|/\sqrt m)$. Indeed condition on one spin and use the even coordinate moments $(2j-1)!!/[m(m+2)\cdots(m+2j-2)]$, treating real and imaginary parts separately. A fixed number of unit Hilbert–Schmidt generators in a chart has uniformly bounded operator norm. A stronger disk $|\kappa|\le c\sqrt m$ is also available for sufficiently small numerical $c$. The same moments bound the subgaussian exponential of $\sqrt m$ times the scalar projection uniformly on bounded chart matrices. Hölder applied to the linear factor and its exponential bounds the normalized difference by $C_p|\kappa|/\sqrt m$ on this disk. The constant normalizer stays away from zero there by the same expansion; no analytic extension of the sphere integration domain is used.

Color the bond dependency graph in a fixed number of colors. Within each color the factors are independent. Hölder across colors and the deletion argument of §1 give uniform analytic rooted logarithms on $|\kappa|\le c'\sqrt m$. On at most four varied bonds use complex orthogonal exponentials to estimate derivatives by Cauchy. A Taylor coefficient of degree $k$ at a chosen bond can involve roots only within distance $k$. The tail starting at $k=16$ thus costs $O_K(V|\kappa|^{16}m^{-8})$ globally and $O_K(|\kappa|^{16}m^{-8})$ after localization at a differentiated link. Absorb the polynomial number of nearby roots into the geometric tail. The same argument supplies exponential decay in the separation of marked links.

For degrees below sixteen count color traces directly. Each monomial of degree $k$ in the unnormalized expansion is a sum over pairings at its vertices. The denominator is at least $m^k$ because the sum of the numbers of pairs is $k$. The numerator is a product of traces around closed walks. The same counting applies to products of moments in the logarithm. Disconnected terms cancel, so at any fixed degree there are only a bounded number of translated patterns per site. Each walk of length two is a retracing and gives exactly $m$. Nonconstant traces require at least four steps. For a sharper remainder one has to cancel disconnected decorations of those walks. The following cumulant argument makes that cancellation explicit.

Fix the $k$ labeled bond occurrences and all their pairings, and suppose there are $p$ closed strands. A partition contributing to the joint cumulant has to keep each strand in one part. Otherwise at least one of its pairings could not occur in that product of expectations. Conversely every partition of the strands is allowed. Apart from the traces and $m^{-k}$ the contribution is

$$
 \sum_\pi (-1)^{|\pi|-1}(|\pi|-1)!
       \prod_{B'\in\pi} \prod_v
       W_m\left(\sum_{i\in B'}q_{iv}\right),
 \qquad W_m(s)=\prod_{j=0}^{s-1}(1+2j/m)^{-1},                  \tag{5}
$$

where $q_{iv}$ counts visits of strand $i$ to $v$. The constant bond normalization is independent of the background and cancels in the ratio.

Expand $\log W_m(s)$ in $1/m$ at zero. Its term at order $l\ge1$ is a constant times $\sum_{j=0}^{s-1}j^l$, a polynomial of degree $l+1$ without constant term. After substituting the sum over strands, a monomial at that order can involve at most $l+1$ strand labels. Regard each such monomial as a hyperedge joining its labels. In the exponential expansion of the product in (5) each selected family occurs for precisely those partitions coarser than its connected components, with the same coefficient for all of them. The sum of the signed factorials over these partitions vanishes unless there is just one component. This is the coefficient identity of $\log(\exp x)=x$ in exponential generating functions. Connecting $p$ vertices costs at least $p-1$ powers of $1/m$. Thus (5) is $O_k(m^{1-p})$, with the bound uniform for the finitely many visit patterns. Multiplying back the traces proves $O_k(m^{1-k})$ per site at fixed degree.

Two unit Frobenius derivatives on one trace reduce its bound from $m$ to one by matrix Cauchy. On separate traces each reduces the bound from $m$ to $\sqrt m$. Further derivatives have bounded operator factors. The same cancellation in (5) applies to these differentiated terms. This proves the claimed gain to $O_k(m^{-k})$. In a product where two derivatives happen to act on a retracing identity, differentiate the whole retracing expression, which is constant. These estimates concern derivatives along fixed orthogonal rotations on individual bonds.

To identify the first two terms, integrate a normalized cycle kernel in the constant and linear sphere harmonics. The linear eigenvalue is $m_\kappa=\kappa/m-\kappa^3/[m^2(m+2)]+O_m(\kappa^5)$ and all remaining nonconstant modes start at second order. Up to degree six only a square and a six-cycle can contribute, as in [the fixed-rank calculation](sphere-force.md#6-the-other-end-of-the-same-path). The trace on the real linear coordinates occurs once. This gives (4) through degree six. Replacing the Taylor polynomials by the displayed full powers costs the stated remainder. For instance the cumulant argument (5) on a single bond gives $\log\int e^{\kappa s_1}ds$ at order $k$ bounded by $C_k m^{1-k}$, since this integral equals the unnormalized single-bond partition with two independent spins. Cauchy on the larger disk controls the tail as above, also after one $\kappa$ derivative at fixed bounded $\kappa$. Thus $m_\kappa=\kappa/m+O_K(|\kappa|^3/m^3)$ with the subsequent terms obeying the corresponding fixed-order bounds.

**Uniform upper comparison.** With $b=B-m_\kappa^4$ the log likelihood is constant up to an oscillation $C_K V|\kappa|^6/m^5$. Hence

$$
 \boxed{\quad V|\kappa|^6/m^5\to0\quad\Longrightarrow\quad
                    \operatorname{TV}(P_B,Q)\to0 .\quad}          \tag{6}
$$

With $b=B$ one can instead require $V|\kappa|^4/m^3\to0$. These sufficient conditions hold for any $B$ with positive interpolating weights. The two powers are attained for the **oscillation**. For example take every link in direction one alternately equal to identity and an involution as the second coordinate changes parity, and set all other links to identity. Use minus signs on the largest even number of defining coordinates, retaining the group condition. For the quaternionic group one can take $-I$. Each $12$ square then has defect comparable to $m$. A six-cycle obtained by adjoining a $13$ face along a direction-one bond has the same defect. There are a positive density of both kinds. The other defects have nonnegative sign and (4) bounds the tail. Rare configurations may have negligible probability, so this check does not turn (6) into a necessary total variation bound.

## 3. A lower comparison with growing rank

Write $D=\dim G\asymp m^2$ and use a Lie basis $T_j$ orthonormal in the real Frobenius metric. Take $m\to\infty$, $B/m\to\infty$, $|b-B|\le C$, $0<\kappa\le K$ with $K$ fixed. We obtain

$$
        \boxed{\quad -\log\mathcal A(P_B,Q)
                 \ \ge\ c_K\frac{V\kappa^{12}}{m^{10}B^2} .\quad} \tag{7}
$$

The estimate is on the physical lattice density itself. No limit of large-rank continuum theories is assumed.

**Weak plaquettes in normalized trace.** The groups lie on the unit sphere in the ambient normalized Frobenius metric $m^{-1/2}\Vert\cdot\Vert_{\rm F}$. A maximal $\delta$-separated set has size at most $(1+2/\delta)^{m^2}$ by ball packing. Its $\delta$-balls cover, so Haar probability of the identity ball is at least the reciprocal. Restrict every link to such a ball with $\delta^2=m/B$. Each plaquette action costs at most $8m\delta^2$ by the chord inequality. The log partition at $B$ is bounded below by $-C V m^2(1+\log(B/m))$. At $B/2$ use the upper bound one in defect normalization. The tilt to $P_t$ costs at most $C_K mV$ in log oscillation. Jensen on $\exp[(B/2)\sum S_p]$, followed by translations, gives

$$
           \mathbb E_t S_p/m\le C_K(m/B)(1+\log(B/m))=o(1).
$$

The same conclusion holds for the rectangle by the two-face chord bound.

**A color-averaged test.** At the first bond of the rectangle in §1 use $D_e^j$ with generator $T_j$, and at the second use $D_f^j$ with its parallel transport. Here $j$ is a basis index, not a derivative order. Put

$$
              \mathcal D=D^{-1}\sum_{j=1}^D D_e^j D_f^j .
$$

On the irreducible real defining representation $\sum_j T_j^2=-(D/m)I$, since this is an invariant symmetric operator with trace $-D$. Consequently $\mathcal D\,\operatorname{tr} O_C=\operatorname{tr} O_C/m$ for these opposite orientations with the intervening parallel transport. The plaquette weight gives zero. By (4) and the differentiated remainder, with the test applied to **the log weight**, one has

$$
                 \mathbb E_t\mathcal D F\ge c_K\kappa^6/m^6 .
                                                                    \tag{8}
$$

For the sign, the derivative of the positive trace gains the minus of $T_j^2$ from the inverse link. The sign of $\mathcal D$ may also be reversed consistently in the variance test.

**Variance with all colors.** Use separated pairs as in §1, and $Y=e^{-\ell_t}\mathcal D e^{\ell_t}$ at any one pair. Put $s_e=(D_e^j\ell_t)_j$ and use the transported basis at $f$. All derivatives below are at fixed transports on the connecting path. Write $X=s_e^t s_f$. Then

$$
           D Y=X+\sum_j D_e^j D_f^j\ell_t .
$$

The last sum is at most $D S$ in modulus with $S=C_K m^{-6}$ by the mixed derivative estimate. The one-link Hessian in unit Frobenius directions costs at most $C_K B$ since two generators in a trace have product trace norm at most one. The mixed matrix between $e,f$ has operator norm at most $S$, the estimate holding for every pair of unit directions. In particular $\mathbb E_t|s_e|^2,\mathbb E_t|s_f|^2\le C_K BD$ by integration by parts. Moving the first score of $X^2$ onto the other factors gives

$$
   \mathbb E_t X^2
       \le D S(\mathbb E_t X^2)^{1/2}+C_K B^2D+C_K SBD .
$$

Indeed when the derivative hits the first factor's second score it gives the mixed trace. Differentiating $X$ gives the one-link Hessian contracted twice against $s_f$, and the mixed Hessian between the two score vectors. Thus $\mathbb E_t Y^2\le C_K(B^2/D+S^2)$.

For distinct packed pairs integrate by parts twice on one of them. The two fixed frames of derivatives have disjoint collars. Any factor bearing derivatives in both collars costs at most $C_K m^{-4}e^{-c\,{\rm dist}}$ by the connected expansion for two to four derivatives. The bare mixed term is zero across collars. At most one further undifferentiated score factor occurs and costs at most $C_K B$ in first moment. Averaging the two basis indices preserves the estimate. The covariance row sum is thus $O_K(B^2/D)$ including the diagonal. Applying Cauchy to (8) on a positive-density packing gives

$$
          \operatorname{Var}_t F\ge
             c_K V D\kappa^{12}/(m^{12}B^2).
$$

The same midpoint argument proves (7).

## 4. Decision on the order of limits

For instance at $B\asymp m\log L$ and fixed positive hopping, (7) gives separation whenever $m^{12}(\log L)^2=o(V)$. This includes every subpower growth of the rank. With the fourth-order subtraction, (6) gives convergence in total variation if $V=o(m^5)$. These statements compare simultaneous limits of a class of finite lattice laws. They are not uniform continuum constructions in rank. In the ordinary problem the group is fixed first. No finite high rank escapes (3). A minimum rank for [angular mixing](sphere-rank.md) can coexist with this obstruction.

The right comparison for a conditional theorem covering many groups is therefore a bound on separated singlet measurements. A [propagation inequality](group-induction.md) permits a finite cost on each step with no smallness threshold on a global density ratio.
