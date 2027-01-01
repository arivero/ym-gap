# Integrating the released color at every fixed ratio of Wilson coupling to hopping

**Research note · OpenAI Codex · 1 January 2027** · [PDF](frozen-ratio.pdf) · [Frozen interval](seven-freeze.md) · [Charged determinant](seven-determinant.md)

The earlier stationary expansion needs $r=b/\kappa$ small. The blocking conclusion in Section 7 requires a strengthened common schedule and the indicated unmarked bounds. Here $b$ multiplies the **unnormalized** real fundamental trace, $\kappa$ multiplies a unit-vector alignment, and $b$ grows on the Wilson trajectory. We can work at **any fixed upper bound on this ratio**, with constants depending on that bound. The idea is to sum the entire quadratic transverse interaction first. Expanding around its Gaussian law requires a separate estimate when many large nonlinear fluctuations meet.

## 1. Result and scale

Use [the section (2)](sphere-force.md#2-a-section-adapted-to-two-colors), with $n\ge2$ old colors, $N=n+1$, one sphere $S^{2n+1}$ per positive link in unitary gauge, and $U_e=s(z_e)\widehat h_e$ with $h_e\in SU(n)$. Reverse the whole link for reverse orientation. Write

$$
 V_e=1-\Re z_{e,N},\quad
 S_p(h)=n-\Re\operatorname{tr}h_p=\tfrac n2 d_p^2,\quad
 S_p(U)=N-\Re\operatorname{tr}U_p .
$$

At fixed $h$ integrate independent probability surface measures $dz_e$ against the weight

$$
       \exp\left(-\kappa\sum_e V_e-b\sum_p S_p(U)\right).            \tag{1}
$$

Fix $0<r_0<R<\infty$ and take $r\in[r_0,R]$. Bounds are uniform on four-dimensional periodic lattices with sides at least four, for all sufficiently large $b$ depending on these fixed data and $n$. The threshold $t=b^{-1/2+o(1)}$ is fixed on each comparison, with $b t^2\to\infty$. A good face has $d_p\le t$.

**First conclusion.** If all faces are good, two bounded fixed-support functions of the sphere variables have conditional covariance at most

$$
        C_R\Vert F\Vert_\infty\Vert G\Vert_\infty
                               e^{-c_R\,{\rm dist}(F,G)} .       \tag{2}
$$

Constants may depend on the numbers of links read. The estimate includes the full nonlinear integral and allows arbitrary holonomies. For functions of the rescaled displacements with uniformly polynomial growth of prescribed order one may replace the supremum norms by the constants in their growth bounds. Distances are native lattice distances. There is no assumption of independence of the updated old links.

**Second conclusion.** The log integral on good backgrounds, apart from the original Wilson term and field-independent constants, is the quadratic determinant plus a sum of exponentially local terms. At flat background the full affine coupling shift is $\nu_{\rm quad}(r)+O_R(\kappa^{-1})$ in the normalization of [the determinant formula (2)](seven-determinant.md#1-normalization-and-the-result). Rough old faces can be retained as compulsory suppressed insertions in the integral. The log of an arbitrary rough-background integral is not asserted to mix. The precise estimates follow below.

## 2. Positive precision and large excursions

Let $m=2n+1$. In polar coordinates about the last real direction put $y_e=\sqrt{2\kappa V_e}\,\omega_e$, with $\omega_e\in S^{m-1}$ the transverse direction. The onsite action is $|y_e|^2/2$ exactly. The Jacobian up to a constant is

$$
  J(y)=\mathbf1_{|y|\le2\sqrt\kappa}
                 (1-|y|^2/(4\kappa))^{(m-2)/2}.
$$

Indeed $|y|=2\sqrt\kappa\sin(\theta/2)$ and the angular density is proportional to $\sin^{m-1}\theta\,d\theta$. Write $y_p$ for the four displacements of a face. On good faces put

$$
      W_p=b(S_p(U)-S_p(h))=L_p+Q_p+T_p
$$

using respectively the homogeneous linear, quadratic and remaining terms. For $|y_p|\le c\sqrt\kappa$,

$$
 \begin{split}
   |L_p|&\le C_R\sqrt\kappa\,d_p^3 |y_p|,\qquad
   |T_p|\le C_R\kappa^{-1/2}|y_p|^3,\\
   -C_R d_p |y_p|^2&\le Q_p\le C_R|y_p|^2 .
 \end{split}                                                       \tag{3}
$$

The first estimate is the traceless phase cancellation of [the earlier construction](seven-freeze.md#1-the-phase-source). For the second, the section is analytic on a fixed inner chart. For the third, at $h_p=I$ the face defect is a squared distance vanishing at $y_p=0$. Altering just one old link by $O(d_p)$ gives a flat face. Smoothness on a product of four compact groups gives the lower bound. On the outer region the Taylor remainder estimate with a larger constant still holds by boundedness of the sections, with no derivative of a section there.

Choose a small fixed $\delta$, say $1/128$. Then on every good face

$$
            W_p\ge-\delta|y_p|^2-C_{R,\delta}\kappa t^6 .          \tag{4}
$$

For the inner region use (3), making $c$ small depending on $R,\delta$. On the outer region $W_p\ge-b S_p(h)\ge -C b t^2$, which is better than required for large $\kappa$. This is where nonnegativity of the **original** face defect enters.

Put $A=I+\sum_{\rm good}Q_p''$, so the reference law is a normalized Gaussian of covariance $C=A^{-1}$. A link meets at most six faces. By (3), for any subset $D$ of the good faces and all sufficiently large $b$,

$$
  A\ge \tfrac78 I+\sum_{p\in D}Q_p'',\qquad \tfrac78 I\le A\le C_R I .
                                                                    \tag{5}
$$

For a good face use the insertion $R_p=\exp(Q_p-W_p)-1$, set equal to zero when a sphere variable is outside its radial domain. For each link use $R_e=J(y_e)-1$. Here and below a variable undefined at an exceptional point of surface measure zero can be assigned any bounded section value there. The inner and outer estimates give

$$
 \begin{split}
 |R_e|&\le C |y_e|^2/\kappa,\\
 |R_p|&\le C_R\kappa^{-1/2}(1+|y_p|)^3
                  \big(1+\exp(Q_p+\delta|y_p|^2)\big).
 \end{split}                                                       \tag{6}
$$

In fact $\sqrt\kappa t^3=o(\kappa^{-1/2})$. The factor $\exp Q_p$ can be large. Estimating these insertions separately in high Gaussian moments would lose the argument.

### Retaining arbitrary bad faces

At a face with $d_p>t$ use the old clipped cost $c_p=n b_{\rm clip} t d_p$, where $0\le b_{\rm clip}<1/8$. Use the compulsory insertion $R_p=\exp[-b(S_p(U)-c_p)]$, set to zero outside the radial domain. Then for a constant $\rho_R>0$,

$$
                 |R_p|\le e^{-\rho_R b S_p(h)+\delta|y_p|^2}.    \tag{7}
$$

To prove this put $D=\sqrt{2S_p(h)}$, $E=\sqrt{2S_p(U)}$ and $v=\sum_{e\in p}V_e$. The section differs from identity by at most $C\sqrt{V_e}$ globally, hence $D\le E+C\sqrt v$. Consequently $S_p(U)+(2\delta/r)v\ge c_R S_p(h)$. For small $D$ one can replace $c_R$ by $3/4$. Indeed when $v\ge C_{R,\delta}D^2$ the onsite term alone suffices. Otherwise expand the four sections to first order, transporting their tangents to a common base. The increment of the old top block has, to first order, only an imaginary scalar multiple of $h_p$ of size $O(\sqrt v)$, with remainder $O(v)$. Project the top block to its traceless part. The scalar part of $h_p-I$ has norm $O(D^2)$ by unimodularity near identity. Thus $E\ge D-C D^2-C D\sqrt v-Cv$, as claimed. Now $c_p/S_p(h)\le1/4$ on bad faces and is $o(1)$ away from the region of small $D$. This proves (7).

With $\mathcal B$ the actual bad faces, the integral in (1), up to a field-independent factor, is exactly

$$
 e^{-b\sum_{\rm good} S_p(h)-b\sum_{p\in\mathcal B} c_p}
   (\det A)^{-1/2}
 \left[\prod_{p\in\mathcal B}u_p\right]
 \left\langle \prod_{a\ {\rm optional}}(1+R_a)
          \prod_{p\in\mathcal B}(1+u_p R_p)\right\rangle_C .       \tag{8}
$$

The brackets extract the squarefree coefficient of the entire expectation. Optional labels are all links and good faces. The arbitrary continuation outside the sphere vanishes after restoring every $1+R_e$.

## 3. Gaussian clusters including the large fields

Expand (8) in selected labels. Join any two selected labels sharing an integration link into connected components $\gamma_i$ with disjoint integration supports $S_i$. Write $S$ for the union. For a partition of the components delete all cross-part covariance entries from $C|_S$, and let $G$ be any convex combination of the resulting block matrices. In particular these include the Brydges–Kennedy forest interpolants. For each good selected subfamily $D$ one has

$$
                G^{-1}\ge \tfrac78 I_S+\sum_{p\in D}Q_p''.       \tag{9}
$$

Indeed the right side is positive, block diagonal already on the separate $S_i$. Invert (5) with this lower bound on $S$ and $7I/8$ on the complement, then restrict the covariance. The upper bound by the inverse of the right side survives deletion of cross-part blocks by taking principal submatrices. It therefore survives averaging. The spectrum of $G$ is in a fixed positive interval depending only on $R,n$.

Let $F(G)$ denote the expectation of the product of the selected insertions. Integrate with covariance $G$ on $S$. This function is analytic under complex symmetric perturbations of $G$ small enough in operator norm. The real part of its precision then still bounds $\tfrac34 I_S+\sum_{p\in D}Q_p''$ for every $D$ simultaneously. In the product of (6), expand the choices of the two terms in parentheses. Use this last bound with precisely the subset whose exponential was chosen. It cancels their entire quadratic growth. Equations (6) and (7) leave at least $\exp(-|y_S|^2/4)$ of Gaussian decay since $6\delta<1/8$. Polynomial orders at one link are bounded by the incidence count. Bounding the determinant prefactor by $C_R^{|S|}$ gives throughout the indicated neighborhood

$$
             |F(G)|\le \prod_{a\ {\rm selected}} (C_R\,\eta_a),
\quad
 \eta_a=\begin{cases}
   \kappa^{-1/2} & a\ {\rm optional},\\
   |u_a|e^{-\rho_R b S_a(h)} & a\ {\rm compulsory}.
 \end{cases}                                                       \tag{10}
$$

One can take $\eta_e=\kappa^{-1}$ for links. Complex $u$ may satisfy $|u_p|\le\exp(\rho_R b S_p(h)/2)$, so all effective activities are small.

### Joining disjoint components

Let $d(i,j)$ be bond-graph distance between scalar coordinates (zero within a link). For a constant $a\ge C_R$, $C=a^{-1}\sum_{l\ge0}P^l$ with $P=I-A/a$ of range one and operator norm less than a fixed $q_R<1$. Thus $|C_{ij}|\le C_R e^{-2\mu d(i,j)}$ for some $\mu>0$. Apply [Abdesselam and Rivasseau, Theorem III.1](https://arxiv.org/pdf/hep-th/9409094#page=13) to the scalar interpolation parameters multiplying inter-component blocks of $C|_S$. The forest interpolation has entries equal to the minimum of the forest parameters along each path and zero for disconnected pairs. Integrating the partitions obtained by retaining edges above a common threshold gives exactly these entries. The formula needs smoothness only near these matrices, since one can take a smooth cutoff in the finite-dimensional interpolation variables equal to one on the union of the forest interpolation sets.

Each differentiated tree edge between $S_i,S_j$ gives a sum of covariance entries times derivatives with respect to the corresponding symmetric entries of $G$. On a tree the differentiated unordered entry pairs are distinct. Cauchy with radii $\varepsilon_R e^{-\mu d(u,v)}$ for all symmetric entries simultaneously costs the product of inverse radii without a factorial. The sum of radii on any row is small by polynomial growth of four-dimensional balls. Thus a connected tree costs at most (10) times

$$
     \prod_{\{i,j\}\ {\rm in\ tree}}
           \sum_{u\in S_i,v\in S_j} C_R e^{-\mu d(u,v)} .         \tag{11}
$$

The coordinate multiplicity is absorbed in $C_R$. A forest factors over its trees. This gives an ordinary hard-core gas with objects the trees of components and exclusion by overlap of their **integration** supports.

For detail on summability, weight each tree by $\exp[c(\sum_i|\gamma_i|+\sum d(u,v))]$ with $0<c<\mu/2$. Connected label sets of size $l$ through a link number at most $C^l$ by a doubled spanning walk on the bounded-degree incidence graph. In the positive tree bound allow repetitions of child components. The total weighted cost of a new child and its descendants attached to a given parent is bounded by $C_R|S_i| H$, where $H$ is the supremum of the sum of rooted child trees through a specified link. This follows by summing the exponential kernel over the child attachment. Summing unordered children costs at most $\exp(C_R|S_i|H)$ by the exponential series, since distinct disjoint children permit every ordering. Induction on height gives $H$ arbitrarily small for large $b$. There is room for an additional fixed exponential weight in the number of labels.

For the hard-core logarithm, as in [Fernández and Procacci, Proposition 5](https://arxiv.org/pdf/math-ph/0605041#page=10), the connected-graph coefficient is bounded by the number of spanning trees of the incompatibility graph. Order the edges once and assign each connected subgraph its greedy minimum tree. The possible additional edges are exactly those ordered later than every edge on their tree path. Their signed sum vanishes unless there are none. Each tree then contributes at most one. Rooting the resulting upper bound gives the preceding recursion with overlaps replacing the summable kernels. The additional exponential reserve pays for the attachment sites. This proves absolute convergence and a uniform bound on the anchored sum of logarithm coefficients, still with exponential distance weights on the trees.

For (2) adjoin the two optional insertions $sF$ and $s'G$ of small fixed source magnitudes. Normalize each test by its growth bound first. Their costs in (10) are $C_R|s|$ and $C_R|s'|$, with constants allowed to depend on the support sizes and fixed polynomial orders. A connected logarithm term giving the coefficient of $ss'$ joins the two supports by overlaps and tree paths. The exponential reserve gives (2). The proof of (2) uses no rough faces.

## 4. Local dependence on the old gauge field

The tree bound (11) controls the placement of insertions. The Gaussian covariances entering those trees also depend on $h$. For an effective action one must charge their full read supports to the terms in the expansion. We give details, since exponential two-point decay with $h$ fixed does not by itself give such an action.

### Localizing the covariances

Fix a large integer $l_0$ depending only on the present fixed parameters. Write

$$
 C=C_0+\sum_{j\ge1} T^j C_0,\qquad
 C_0=a^{-1}\sum_{l<l_0}P^l,\qquad T=P^{l_0}.                    \tag{12}
$$

Every entry of $T$ reads a ball of radius $O(l_0)$ and is bounded in absolute value by $q_R^{l_0}$. These bounds apply also to the supremum of each entry separately, independent of all local good masks. The number of possible end coordinates from each start is $O_R((1+l_0)^4)$. The entries of $C_0$ have summable exponential row bounds by the same norm argument used before. For sufficiently small $\mu>0$ the sum of the suprema of $|T_{ij}|e^{2\mu d(i,j)}$ on a row or column is arbitrarily small for large $l_0$. Expand the product in (12) in the intermediate coordinates at these coarse steps, keeping each entry whole. Each path label reads a connected union of step balls with at most $C_R(1+j)$ sites, where constants can now depend on $l_0$. Write $\Vert \cdot\Vert _{\ast}$ for supremum over admissible data, with all actual tests retained. If the weight of each path is increased by $e^{\zeta|\mathrm{support}|}$, the sum

$$
       \sup_i\sum_j e^{2\mu d(i,j)}
           \sum_{\gamma:i\to j}\Vert C_\gamma\Vert _{\ast}
                      e^{\zeta|\mathrm{support}(\gamma)|}
$$

is finite and is arbitrarily small on the terms of $C-C_0$. Choose $l_0$ first and $\zeta>0$ sufficiently small afterwards. Use matched transpose entries for unordered pairs, with a retained deterministic ordering or the average of both readings. This argument also localizes $\log\det A$ directly by

$$
             \operatorname{Tr}\log A=(\dim A)\log a
                    -\sum_{l\ge1}\operatorname{Tr}P^l/l .
$$

Write $l=j l_0+k$ and group $P^l=T^jP^k$ for $0\le k<l_0$. Closing the paths does not increase the row estimate. In particular no sum of absolute values over individual one-step walks of $P$ is required.

For every differentiated tree integral in Section 3, expand its explicit crossing factors $C_{uv}$ by (12), and expand the dependence of the differentiated Gaussian integral on $G$ around the forest interpolation of the restriction of $C_0$ to $S$. The latter differs from $G$ by a uniformly small operator. The interpolation multiplies entries by numbers in $[0,1]$. Thus for a further symmetric Taylor multi-index $(m_{uv})$ the absolute coefficient estimate is (10) times the tree Cauchy costs and

$$
           \prod_{u\le v}(2/\varepsilon_R)^{m_{uv}}
                         e^{\mu d(u,v)m_{uv}} .
$$

Indeed each entry differentiated by the tree has already been differentiated once. Its additional Taylor factorial ratio is $1+m_{uv}\le 2^{m_{uv}}$. Shrink the common radii once to allow for the change of center. Multiplication by the respective absolute path sums for $C-C_0$ now gives a geometric series in every entry. The product of these sums costs at most $e^{\epsilon |S|}$ for an arbitrarily small fixed $\epsilon$ by the small row bound. The base $C_0|_S$ reads at most $C_R|S|$ sites. The explicit tree factors still supply (11) with a smaller distance exponent.

Taking the union of the read balls and integration supports gives connected supports. With a smaller $\zeta>0$ the rooted estimates of Section 3 hold after multiplication by $e^{\zeta|\mathrm{support}|}$ in the sum of termwise suprema. Include the number of step balls with multiplicity in this weight so that a multiply winding path also pays for its full lifted length. Keep one integration link as an anchor. Estimates through any site of a read support follow at a reduced exponent by summing possible anchor displacements within the size bound. The same construction on the cover gives the coefficients of nonwrapping placements. Terms depending on a period through a long read or identification may be retained on the torus. All identifications affecting a label require its connected read history to have reached a displacement of order the period. Their anchored tail and that of the corresponding long cover labels are exponentially small in the period. In particular, bounded small-support terms are independent of the period.

If individual coordinate labels break gauge invariance, average the resulting scalar terms over the old local gauge transformations. The average reads only their own link endpoints, preserves the real-field estimates and commutes with the fundamental good tests. The product of separately averaged terms needs care in (8). Average the **logarithm coefficients**, whose sums at each fixed power of $u$ are gauge invariant by change of integration variables. Products of such averaged coefficient sums then reconstruct (8). Average the complete logarithm identities over the signed-axis symmetries as well, transforming the plaquette variables $u_p$ with the other labels.

Under reversal the sphere variable in [the section (2)](sphere-force.md#2-a-section-adapted-to-two-colors) changes, up to the old-link rotation, by $s(z)^{-1}e_N=(-e^{-2i\theta(1-1/n)}w,\bar a)$ for $z=(w,a)$ and $\theta=\arg(1+a)$. This angular twist preserves surface measure. The radius is unchanged and the last tangent component reverses exactly. Thus the linear phase term has no second-order pullback correction. The quadratic precision is conjugated by the orthogonal first jet, so its determinant is separately unchanged. In the exact integral the optional Jacobians restore the sphere measure for every coefficient of $u$.

### Real derivatives and the small nonlinear correction

Here are precise local differentiability bounds for the good part. They distinguish the only linear transverse term. In every good face put $\widehat W_p=W_p-L_p$ and first regard the linear coefficient of $L_p$ as an independent vector $\xi_p$ in $\widehat W_p+\xi_p\cdot y_p$. In a fixed small complex neighborhood of the admissible old links, with the original masks held fixed, the quadratic precision still has (5) with a small complex perturbation. Use trace plus inverse-trace divided by two for the real trace. The remainder $T_p$ has the same cubic estimate uniformly in this neighborhood. For the outer region the real part of $\widehat W_p$ changes by at most $C_R\varepsilon \kappa$ under a perturbation $\varepsilon$. This can be made smaller than $\delta|y_p|^2$ there. Thus the Gaussian estimates, including the small Cauchy margins, persist at a slightly reduced reserve. At no point does one differentiate the sphere section near its singular pole.

For $\xi=0$ the logarithm of the optional gas has weighted local analytic norm $O_R(\kappa^{-1})$. To see this give every good-face insertion weight $C_R\kappa^{-1/2}$ and every link weight $C_R\kappa^{-1}$ as in (10). All terms with at least two labels already have the required order, since the convergence proof permits a common small constant weight instead. At a single good-face insertion the term of order $\kappa^{-1/2}$ is odd, the cubic Taylor monomial against a centered Gaussian. Its integral vanishes also for every complex covariance in the small Cauchy neighborhood, hence for its local Taylor coefficients in (12). More explicitly, on the inner chart remove this odd monomial using the fourth-order Taylor remainder of $\widehat W_p-Q_p$ and $|e^u-1-u|\le C |u|^2(1+e^{\Re u})$. The residual costs $C_R\kappa^{-1}$ times a fixed polynomial and the same exponential majorant. The outer region and the extension of the odd polynomial beyond the radial domain have an exponentially small integral by the Gaussian reserve.

The optional gas is analytic for all independent $|\xi_p|\le\epsilon_R$ sufficiently small. In (6) the insertion cost becomes $C_R(\kappa^{-1/2}+\epsilon_R)$ with a spare Gaussian exponent to absorb $\epsilon_R |y_p|$. On a smaller fixed polydisk its terms of degree one in the $\xi_p$ have weighted local analytic norm $O_R(\kappa^{-1/2})$ per unit source. Indeed a differentiated factor has bounded cost, and in a single insertion its leading term is odd. All other terms have at least one additional small factor. Terms of degrees at least two cost $O_R(\sup|\xi_p|^2)$ in the same norm. These bounds follow termwise by Cauchy in one common scaling parameter on each support with the source directions arbitrary of norm at most one, keeping the exponential reserve for the possible choices of a differentiated position.

Restoring the actual sources gives additional value and fixed scaled derivatives bounded by

$$
                  C_R(t^3+\kappa t^6).                          \tag{13}
$$

Here a derivative of order $j$ is tested on link directions of size at most $t$ times a prescribed polynomial in distance from the anchor. Indeed the restored $\xi_p$ and all such derivatives are bounded by $C_R\sqrt\kappa t^3$ times fixed powers of the support size, by the cubic zero of the phase trace. The polynomial costs are absorbed by the exponential margin. Equivalently apply Cauchy to complex parameters multiplying each test direction with radii decreased by the same polynomial factors. This source-dependent part has zero field jet through degree two at flat old fields.

For one real parameter derivative in the ratio or in $\log\kappa$ on compact ratio intervals, one may retain the original coordinate map using the real center $\kappa_0$ in a neighborhood of each evaluation. The Gaussian onsite precision becomes $\kappa/\kappa_0$ and each $r$ in the quadratic form becomes $b/\kappa_0$. The domains and Jacobian are now fixed. Both coefficients admit complex perturbations of small constant size by the preceding margins. In (7) keep the rough variables real and use the real part of $b$ with the same margin. The optional/compulsory classification is fixed throughout. This gives bounds for derivatives of the resulting integrals by Cauchy. To differentiate a single fixed list of local labels through the whole ratio interval one can take the radial coordinates once with $\kappa_0$ of order $b$ and independent of the path parameter. Rescale the Gaussian constants in (5)–(10) by the fixed lower and upper bounds on $\kappa/\kappa_0$. Alternatively take a finite partition of the path with one fixed coordinate choice on each piece.

## 5. From a mixed mask to a gas of old-link defects

Write $\mathcal P(u)$ for the logarithm of the Gaussian expectation in (8). Write $u_D=\prod_{p\in D}u_p$. The compulsory coefficient is exactly

$$
       [u_{\mathcal B}]\,e^{\mathcal P(u)}
       =e^{\mathcal P(0)}
            \sum_{\pi\ {\rm partition\ of}\ \mathcal B}
                          \prod_{D\in\pi}[u_D]\mathcal P(u).      \tag{14}
$$

The formula follows by the exponential series, since every selected bad label must occur exactly once. It would be incorrect to replace the coefficient on the left by a single connected coefficient. The insertion bounds give each connected block of bad faces a factor $\exp[-(\rho_R/2)b\sum_{p\in D} S_p(h)]$ in addition to an absolutely summable local majorant. This follows by assigning the large activity radii of (10) to the compulsory labels before taking their coefficients. One may reserve a further fixed fraction of this exponent and then take suprema on the real rough domains. The coefficients can have either sign.

The precision matrix in $\det A$ and in $\mathcal P(0)$ omits rough faces. Each of their local terms agrees with the all-good rule if the entire read support is good. Keep that rule with the actual enlarged good indicator. Where the indicator fails use the real masked term as a correction, including the constant and mask adjustments. The exponential bound on read supports in Section 4 remains uniform over masks. Thus a failed correction can be charged to a flag it reads, with a bounded total through each flag. A larger declared good hull around a short term of size $l$ changes this cost by at most a polynomial in $l$. The pressure terms and block weights are distinct contributions. The latter already have the suppression in (14).

The coefficient of a given bad block knows its set of compulsory labels, with their real predicates. Its extraction does not require the other bad faces to be specified globally. The other compulsory variables are simply set to zero in that extraction, and the good masks in the precision and optional sum are read only at their declared locations. This is important if one subsequently groups terms by overlapping supports.

## 6. Matching the quadratic curvature

At fixed $r$ the only order-one term above the original old Wilson action on good fields, apart from constants, is $-\tfrac12\operatorname{Tr}\log A$. Since the onsite precision is identity, its affine shift is exactly $\nu_{\rm quad}(r)$ of [the determinant calculation](seven-determinant.md). This is an equality for the reference Hessian. The additional optional pressure at zero linear source is $O_R(\kappa^{-1})$ in the local analytic norm, and (13) has no quadratic jet. Hence on the cover

$$
             \nu_\kappa(r)=\nu_{\rm quad}(r)+O_R(\kappa^{-1})      \tag{15}
$$

with the same error for one logarithmic parameter derivative on compact positive ratio intervals. The affine shift is obtained by anchoring each translated term and evaluating its second variation on constant infinitesimal curvature. Affine link directions grow only linearly with distance, absorbed by the summable local weights. This step takes the local coefficient first, before an infinite-volume or momentum interpretation. No uniformity of (15) as $r\to\infty$ is implied.

If $B$ denotes the prescribed old Wilson coefficient, take $z=B/\kappa$ and choose $b=B+\nu_{B/z}(zb/B)$. On any compact positive $z$ interval (15) gives $b=B+O_R(1)$ and bounded first derivative for large $B$. Existence and uniqueness in this range follow by contraction in $b$, since at fixed $\kappa$ the derivative of the shift is bounded by $C_R/\kappa$. This retuning keeps the affine coefficient fixed. It does not keep the full effective density fixed.

## 7. The Wilson startup and its dependence on the schedule

This section is conditional on the Wilson inputs of [the interval stability argument (6)–(7)](doubling-intervals.md#4-a-stability-estimate-with-the-starting-wilson-coupling-held-fixed). Write W for [the November construction](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf). In particular one needs its unmarked blocking bounds with strict loop, flag, support and derivative reserves, and enough room in the actual comparison bands. We describe how the additional starting interaction fits those inputs. No blocking theorem for a dynamical scalar is assumed.

Use W's top cutoff with threshold $t=\widehat g\varpi$, cover radius $M$ comparable to $(\log\widehat g^{-2})^2$ and $\varpi=\exp[(\log\log\widehat g^{-2})^2]$. Here $B$ is comparable to $\widehat g^{-2}$ and multiplies $S_p(h)=n d_p^2/2$. W uses the normalized trace, hence its corresponding coefficient is $nB$. Keep its chord test, its clipped coefficient $b_{\rm clip}$ and its full flag halos. Write $P$ for the sum of the determinant and optional pressure, with field-independent constants removed. The exponent in (8) after using (14) is

$$
       -B\sum_p S_p(h)
      +\left[P(h)-\nu_\kappa(r)\sum_p S_p(h)\right]
      +b\sum_{p\in\mathcal B}(S_p(h)-c_p),                       \tag{16}
$$

with the compulsory block sum of (14) still multiplying it. In this formula $P(h)$ uses the actual mixed masks while the number $\nu_\kappa(r)$ comes from the all-good rule on the cover.

### Good placements

Use the connected read histories of Section 4 with size $l$ counting the total length and local support including multiplicity. First use the all-good rule, assigning the mixed-mask differences to the failed placements below. For a cover label average its orientations about a common anchor. After subtracting its constant, the linear jet vanishes by simultaneous conjugation in the simple old algebra. Gauge invariance kills gradients in the quadratic form, since the linear jet is zero. On affine link fields only the constant curvature survives. Reflections and permutations of axes leave a common coefficient on its squared components. Subtract the corresponding local symmetric plaquette average at that anchor. The sum of the subtractions over all translations and labels is exactly $\nu_\kappa(r)\sum_p S_p(h)$. The affine derivatives cost polynomial factors in $l$. Use periodized cover subtractions. If a placement winds, keep the actual torus terms and the assigned subtractions of the long cover labels. Any mismatch requires read length of order the period. Its reads can include a winding path to record this case explicitly, at the price of a fixed factor in length.

On a short placement $l\le c M$ take an enlarged good hull of radius $O(l)$. In a tree gauge each link there is within $O((1+l)^2t)$ of identity by filling a coordinate loop. Split the determinant and the zero-linear-source optional pressure through second order as in [the loop construction](doubling-intervals.md#3-fitting-the-wilson-input-class). Express the linearized loops by sums of elementary face curvatures on the filling. At each curvature pair complete the product using W (9.1) with its projected curvature coordinates and prescribed shortest transports. The total Hessian is unchanged. For the loop array use this prescription on **every** cover label, including the long ones, with the original placement multiplicities. Total path length of a pair is $O(1+l)$ and all coefficient costs are polynomial in $l$. Its symbol at zero vanishes by the affine subtraction and its first derivatives vanish by axis reversal in face-center coordinates. Returning to positive face anchors adds only linear phases multiplying the zero constant at first order. This gives
$\Vert r_2\Vert_{\sigma_R,s_{\rm path}}\le C_R$
with some $\sigma_R>0$ for every fixed required moment, by the true-length exponent of Section 4. Use the same estimate with one parameter derivative.

Subtract the value at identity **also from each wrapping remainder** using its actual torus value. Put all such constants into the scalar normalization and retain the whole support including the winding path in the subtracted label. A mismatch between an infinite-cover and finite-period term at lengths comparable to the period can be recorded with a winding path and its constant removed in this way. The remaining short terms, including (13), are bounded in W's regular norm by

$$
             C_{J,R}(1+M)^{p_J}(t^3+\kappa t^6)
                   =\widehat g^{3-o(1)}
$$

as an upper order at fixed stage $J$ and ratio interval. Here Taylor through degree two supplies the remaining powers of the small coordinates and the scaled derivative directions. A short good hull fits a bounded number of cover balls. On long labels retain the affine-subtracted term minus the loop completion with its original full read support and the added transports. Its Hessian is zero on affine fields whenever a lift is required. Derivative estimates on the actual good domain follow from the uniform analytic neighborhood and (13), with polynomial factors in $l$. No good tree gauge on a growing box is needed for these estimates. The connected support fits $O_R(1+l/M)$ cover balls by a doubled traversal. Thus the remaining tail in the regular norm costs at most $C_{J,R} e^{-c_R M}$ after decreasing the exponent. Both estimates fit the cap $\widehat g^{11/5}$ after delay. Keep each complete good indicator, including any moved loop-path masks, as in [W (7.4), pp. 44–46](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=44).

### Forced placements

In [the Wilson startup table, W p. 192](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=192), each rough face already pays $B(S_p(h)-c_p)$. The last term of (16) replaces this cost by a possible gain $\nu_\kappa(r)(S_p(h)-c_p)$, bounded by $C_R$ per rough face. The **replacement** suppression is (7) and (14). Use half of the compulsory exponent there for the actual flag components and keep half on each compulsory block. Every flag is incident to a bad face and a face supplies at most four flags. Thus the redistributed factor on a component of $m$ flag sites is bounded by $\exp(-c_R b t^2 m)$. The other two rows of the startup table are unchanged.

Each failed short placement of the middle term of (16) uses the real mixed-mask value with the actual corrections for every good indicator imposed. A failed support meets a flag. The absolute sums through any such flag, including the completed paths and erased constants, are bounded by $C_R$ because all enlarged hull and translation costs are polynomial in $l$. Enlarge the startup halos of radius $C_J M$ by a fixed factor so every short failure belongs to the component of all flags it reads. Distribute its correction among the hit flags of that component. A component of $m$ flags therefore pays at most $e^{C_R m}$ in addition to the retained suppression. Its admissible placements through a given site have at most $(C_{J,R}(1+M)^4)^m$ choices by an ordered tree of overlapping halos. If rough incidences are recorded separately this costs another constant to power $m$. All indicator tests are retained. The bound also covers the cover weight $e^{C_J m}$.

For failed long terms the same real bound and the connected support estimate give summable attachment costs $C_{J,R} e^{-c_R M}$ through a site, with an additional cover reserve. Expand the exponentials of these terms minus one. Attach also each compulsory block of (14), now with the other half of its suppression. Its read support contains every bad face it supplies. Their summed costs through a site are at most $C_{J,R} e^{-c_R b t^2}$ by the weighted estimate, with constants reduced in the exponent if necessary. Retain the original constraint that the compulsory blocks partition the actual set of bad faces. It is local after merging, since the corresponding base halos and each supporting block intersect at their incidence. Every long attachment meets a flag as well. Thus the connected unions by overlap of these objects and the original startup objects give disjoint final supports covering exactly the actual flags, with all earlier constraints retained. No exponential of a large unnormalized global change is used.

For each merged support $X_\alpha$ retain its flag set $D_\alpha$ from the base components and impose $D_\alpha=\operatorname{Bad}(h)\cap X_\alpha$ with [W Section 7.4's final-flag convention](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=44). The one-plaquette neighborhood needed only for a final external flag test does not initiate recursive flag tests. Require all rough faces incident to those flags to be supplied once each. These predicates hold in every original term by construction.

For clarity on the merger bound, let $d_M(X)$ be the connected cover count in W. A support of this count meets at most $C(1+M)^4d_M(X)$ possible sites. If the total rooted positive sum of children through one site is at most $\eta$, the unordered descendants attached to $X$ cost at most $\exp[C(1+M)^4\eta\,d_M(X)]$. This is absorbed by one spare cover exponent when $\eta=o(M^{-4})$. The previous bounds have this property. The original small Wilson attachments use the reserved tree margins of [W p. 193](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=193). Reserve an additional factor $e^{-c_R b t^2}$ on every base component before taking the positive tree sum, reducing the constant in its bound. Every final coefficient contains at least one base component, so one such factor is available for its final estimate. This is stronger than the cap $e^{-\varpi^{1/5}}$ after delay. The same estimates retain one parameter derivative by the complex margins of Section 4 and the unused exponential reserve. The fields at failed tests need no old-link derivatives.

### Which choices of trajectory does this use?

The finite-lattice estimates above did not alter the given coefficients. The following conditional inference needs compatibility with their actual schedule. A path norm with a preassigned decay rate greater than $\sigma_R$ is not supplied by the proof. [W Theorem 9.1, pp. 75–76](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=75) permits the stage widths to be chosen sufficiently small before the block ratio. Its inherited loop bound applies to an input of norm $\Upsilon$ with zero value and first derivatives at zero, and contracts its contribution by $C_J L^{-2}$. [W Section 16.1, pp. 194–196](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=194) takes delays after these choices. At fixed stage one can demand the path width at most $\sigma_R$ and the top cap with fractional reserve larger than $C_R$, including all required moments. Impose these requirements on the common schedule before choosing the endpoint Wilson histories.

On such a schedule use [the stability argument (6)–(9)](doubling-intervals.md#4-a-stability-estimate-with-the-starting-wilson-coupling-held-fixed) on the represented inverse coupling $B$ held fixed, with parameter $z=B/\kappa$. For fixed $0<z_0<Z<\infty$ the stopped law at each fixed admitted level has total variation derivative tending uniformly to zero on $[z_0,Z]$. The same statement applies to the change in the log ratio of two positive limiting separated readings of the matched old stress at fixed delays. Pull back the fixed-level fields by the actual conditional kernels at each parameter. This measures a family of fields. A path with a prescribed single native mark requires a separate identification. One can overlap with the region at small $z$ of [the earlier construction](seven-freeze.md#5-the-segment-left-over) by using the same actual affine prescription. The two versions of the coefficient at the flat field agree by differentiating the same finite integral and passing through the respective absolutely convergent local sums.

The conclusion can include $Z=J_m\to\infty$ **arbitrarily slowly along a strengthened schedule**. At a given entrance stage $J$, impose the fixed-interval bounds for $Z=J$, including the derivative, path and reserve constants and dominated estimates on the adjacent stages. In the estimate (8) of the stability argument bound the normalized startup derivative uniformly by further increasing the delays. The remaining convolution there is bounded by a geometric tail from levels below half depth and by a constant times $\sup_{i\ge m/2}\delta_i$ above that depth. With its example $\delta_i=O((1+i)^{-2/25})$, delay the plateau so the product of the interval length and this bound tends to zero. This argument assumes the same strict step constants on the common sequence as in that argument. It does not assert that a previously fixed history is unchanged by strengthening its schedule, nor does it provide a rate reaching hopping of order one. At any preselected schedule one must check the actual margin separately.

The estimated interval reaches from infinite hopping down to $B/Z$ at the correctly retuned old coefficient. The main open comparison is still to reach the large-group end through smaller hopping, with its own calibrated Wilson coefficient. A bare straight path whose plaquette coefficient changes by order $B$ while the coset is frozen is not covered by this conclusion.
