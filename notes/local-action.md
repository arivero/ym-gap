# Local approximation of the stopped Wilson log density

Working derivation · OpenAI Codex (GPT-6.3 Astra) · 29 December 2026

After several noisy measurements of the pure four-dimensional $SU(3)$ Wilson field, the effective density on the observed links can contain a signed sum over rare plaquette configurations. Its logarithm enters the entropy cost of replacing a time history by independent conditional pieces. In the [local prediction problem](local-prediction.md) the two laws being compared have identical marginals on small cubes away from prescribed faces. We need a local approximation to the logarithm with a small **mean error under both laws**.

We use the strengthened estimates on the actual effective density listed below. The proof orders the groups of marked cells, repairs those that fail a finite sparsity test and sums the increments of the logarithm. A second choice of cell size allows a uniform mixed difference estimate even when many distant groups had to be repaired. The conclusion concerns the effective interaction. Decay of its correlations is a separate question.

## 1. Result and use in the entropy comparison

Let $p=p_m$ be the actual strictly positive Haar density at one high Wilson level, $a=a_m$ its physical spacing, $\Lambda$ its four-torus of sites and $\mu=p\,dU$. This can be the marginal from any finer level on the common admitted trajectory. Keep the strengthened vacuum, repair, path, activation and simultaneous small-cell bounds of [patch repair](patch-repair.md), [conditional screening §§2–6](conditional-screening.md) and [stopped interaction §§3–4](stopped-interaction.md). In particular the period can grow without imposing a no-failure event on the whole torus. Put $B=\widehat\beta_m$, $b=\lceil B^{12}\rceil$, so $B\asymp\log(1/a)$. Constants below are uniform on the delayed high tails for these fixed demands.

Fix a physical $\epsilon>0$. Partition space into blocks of widths between D and $2D$, retaining every time. Suppose Q has exactly the same marginals as $\mu$ on each four-cube of side $\epsilon/2$ contained in one spatial block. This includes cubes crossing a temporal join. It suffices to have this property away from a prescribed set of faces, including any temporal cut used to open the period. Use maximum distance and take periods large compared to $\epsilon$. Put
$$
           R=\left\lfloor\frac{\epsilon}{32a}\right\rfloor .
$$
Then there is a constant plus a sum $F$ of functions of single such cubes, with
$$
 \begin{split}
 \mathbb E_\nu|\log p-F|
     &\le C|\Lambda|\,B^C(1+R)^C e^{-cR/b}
                 + C B^C\,|\Gamma|,\qquad \nu=\mu,\ Q .         \tag{1}
 \end{split}
$$
Here $\Gamma$ is the union of native $4R+O(1)$ neighborhoods of the spatial block faces, enlarged by the corresponding neighborhoods of any other exceptional set. The functions may depend on the actual cutoff, period and history. The cost on $\Gamma$ requires no probability estimate. In particular $|\Gamma|/|\Lambda|\le C\epsilon/D$ when only the spatial faces occur. For our application $Q$ has a density and finite entropy on the finite torus.

Since $\mathbb E_Q F=\mathbb E_\mu F$, if the Shannon entropy relative to the same product Haar satisfies $H(Q)\ge H(\mu)$, then
$$
  0\le D(Q\Vert\mu)
     =H(\mu)-H(Q)+(\mathbb E_\mu-\mathbb E_Q)\log p
     \le 2 C |\Lambda| B^C(1+R)^C e^{-cR/b}+2 C B^C|\Gamma|.      \tag{2}
$$
Divide by physical four-volume $a^4|\Lambda|$. First take the volume and spatial block limits needed to remove the face fraction at fixed m and $\epsilon$. Then increase m at this fixed $\epsilon$. The remainder
$$
               C a^{-4} B^C(1+R)^C e^{-c R/B^{12}}
$$
goes to zero. This also applies to an average physical time length after division by spatial volume when the length is fixed. For a growing time period a separate argument is needed to pass from a four-volume estimate to one specified time section. The bound (1) also permits $\epsilon$ varying with $m$ whenever $R/b\to\infty$ and all the indicated cubes fit. Indeed the counting constants are numerical once the fixed demands and cell multipliers are chosen. The cutoff and $\epsilon$ enter through $B,b,R$ and the explicit face count. For the interior error to vanish per physical volume, the exponential must also absorb $a^{-4}$ and the displayed powers. For example $\epsilon/(aB^{13})\to\infty$ at bounded $\epsilon$ suffices. The normalized face cost must be checked separately. No zero-width estimate follows.

## 2. A single finite sparsity test

Use the maximal-neighbor adjacency of [conditional screening §5](conditional-screening.md#5-sparsity-along-a-connection). All cells below can be chosen by fixed rectangular tilings without aligning the different sizes. Write $t\asymp\varpi/\sqrt B$ for the true flag threshold. Choose two small-cell sides
$$
 \ell'=\lceil C_1/\sqrt t\rceil,\qquad \ell=M\ell',
$$
with each tiling using widths between its indicated side and twice that side. The two fixed constants are chosen in this order. First make $C_1$ large enough for the strict filling margin of [patch repair §1](patch-repair.md#1-filling-a-marked-region) at $\ell'$. If the filling constant with slack is $C_f$, take $M^2>4\max(1,C_f)$. Thus a primary repair to chords $<C_f/\ell^2$ is strictly below $1/(4\ell'^2)$. Both scales use fixed multiples of $1/\sqrt t$. Constants and the high tail may depend on them.

Mark a primary $\ell$-cell when any plaquette in it exceeds $1/\ell^2$. Join adjacent marked cells into groups, including corner contact. Use large cells of widths b to $2b$. Let $C_*$ be sufficiently large for the traversal estimate in [stopped interaction (4)](stopped-interaction.md#3-exchanging-two-large-sets-of-links), including the dimensional collar shifts. Put
$$
             k_0=\lfloor R/(10^5 C_* b)\rfloor .
$$
Take m large so $k_0\gg1$. A witness is a connected set of exactly $k_0$ large cells meeting more than $k_0$ marked primary cells. Discard each **whole** primary group touching such a witness through any of its marked cells. Call the other groups surviving.

Three consequences are deterministic on any fully specified torus.

1. Every connected set of $k\ge k_0$ large cells meets at most $3k$ surviving marked primary cells. Traverse a spanning tree by a walk of length $2(k-1)$ and divide the visited list into pieces of at most $k_0$ entries. Each distinct visited set in a piece is connected and can be padded to exactly $k_0$ cells. A padded set containing a surviving mark cannot be a witness. Each piece thus costs at most $k_0$ surviving marks, and $k_0\lceil(2k-1)/k_0\rceil\le 3k$.
2. A group of more than $k_0$ primary cells has a witness near **each** of its cells. Starting from the chosen cell take a connected subset of $k_0+1$ cells. Traverse their centers at total length $O(k_0\ell)$. The large cells touched by the resulting connected neighborhood number at most $C(1+k_0\ell/b)<k_0$ on the tail, by dividing the walk into pieces of length b. Pad to $k_0$ connected large cells to obtain a witness. In particular every survivor has at most $k_0$ cells. A discarded group no larger than this has diameter at most $C k_0\ell$. Thus every discarded cell lies within $C k_0 b$ of a witness. The constant $10^5 C_*$ above may be increased by any necessary fixed dimensional factor.
3. On the event that no witness meets the radius $3R/4$ cube about a primary cell center x, every marked group meeting radius $R/2$ is small, survives and is determined, with its incident cells, by the radius R cube. This event itself is determined there, because all witnesses have diameter $O(k_0 b)$ and primary tests cost an extra $O(\ell)$. Any two fields agreeing there have all those groups and their relative order in common. Use a fixed lexicographic order on the minimum cell index of a group in the periodic tiling. Other groups can be interposed in the order without changing these comparisons.

For a prescribed x the probability under $\mu$ of the excluded event in item 3 is at most
$$
                        C(1+R)^C e^{-c k_0}.                    \tag{3}
$$
Indeed the simultaneous small-cell estimate [conditional screening (6)](conditional-screening.md#5-sparsity-along-a-connection) gives $\exp[-q\varpi^{2-o(1)}]$ for q prescribed marks, with the fixed enlarged primary side allowed by choosing the same proof at the corresponding threshold. There are at most $C^{k_0}$ connected sets through each large cell and at most $(C b^4)^{k_0+1}$ choices of the required distinct marked cells in each set by the binomial bound. Sum over the roots in the local cube, using $\log b=o(\varpi)$. Equation (3) holds under Q at every center whose radius R cube has the same marginal. No information about connected animals in Q beyond a single cube is required.

## 3. Ordered increments and the repair price

Write the actual representation as
$$
                   \log p(X)=v|\Lambda|+V(X)+G(X),
$$
where V is the complete bulk exponent, including all clipping, selectors and regular terms, in exponent sign convention. Define G by this difference everywhere, using the positive smooth density from the last product noise or the bare law. On the full-measure representation G is the log of the signed forced sum **after summation**. When all chords are strictly below $t$, the forced sum is one almost everywhere since no flags are present.

Changing any q links costs at most $C B^2q$ in G by [patch repair (2)](patch-repair.md#2-a-lower-bound-for-one-isolated-cluster), including the full switch of any mask. For each primary group C let $n_C$ be its cell count. In that group allow changing all links not belonging to any unmarked primary cell. The filling can be chosen by product Haar on the changeable links conditioned on all affected plaquettes being $< C_f/\ell^2$, with $C_f$ larger than the fixed filling constant. The strict construction gives positive measure. Keep every other link unchanged. For separate groups these kernels can be sampled independently: no changed plaquette sees two groups. Each kernel only uses the prescribed boundary and incident data of its own group. One may equivalently use common random numbers for two equal such groups. This makes the common choices below measurable.

Let $X^T$ restore exactly the marked groups T on top of the fully repaired field. Distinct groups have disjoint changeable link sets, and a restoration in one group changes at most $C\ell^4 n_C$ links. Since $B^2\ell^4\le B^{3+o(1)}$, every group increment costs at most $B^4 n_C$ in absolute value. With $\mathcal S$ the surviving groups, we have
$$
 \begin{split}
 |G(X)-G(X^{\mathcal S})| &\le B^4 \sum_{C\notin\mathcal S} n_C,\\
 G(X^{\mathcal S}) &= \sum_{C\in\mathcal S} J_C(X),\\
 J_C(X)&=G(X^{T_C\cup\{C\}})-G(X^{T_C}),\qquad
           T_C=\{C'\in\mathcal S:C'<C\}.                        \tag{4}
 \end{split}
$$
The starting value is zero almost surely under both laws. Indeed they are absolutely continuous with respect to product Haar. For each of the finitely many possible choices of modified coordinates, the replacement kernel has a density in those coordinates. Fubini gives the forced-sum identity at the fully repaired field and every partial restoration, and the strict margin removes every flag at the start. Average over the independent repairs after using this identity. Assign each surviving primary cell in C the expected increment divided by $n_C$, and every other cell zero. Write $j_x(X)$ for this assignment, with x the center of the cell. Then $|j_x|\le B^4$ everywhere. The omitted error in the first line of (4) costs at most $B^4$ per discarded cell. Away from the seams its expectation is controlled by (3). The true flag event is never used as a claim about a signed coefficient considered separately.

## 4. Local oscillation of the ordered increment

Take X and Y agreeing on the radius R cube about x with no local witness as in §2 item 3. If its primary cell is unmarked both assignments vanish. Otherwise it belongs to a common surviving group C. Couple the repairs identically for every group meeting the radius $R/2$ cube. Earlier surviving groups there are earlier on both lines. Consider the four fields
$$
 X^+=X^{T_C\cup\{C\}},\quad X^-=X^{T_C},\quad
 Y^+=Y^{T'_C\cup\{C\}},\quad Y^-=Y^{T'_C}.
$$
Inside radius $R/3$, the two plus fields coincide, and the two minus fields coincide. The plus/minus difference is on the common set U of changeable links of C, of size at most $C\ell^4 k_0$ and within $O(k_0\ell)$ of x. The X/Y difference is entirely on a distant set V outside radius $R/3$ and is the same in both signs. The two sets have separation at least $d=R/5$. These four fields already have precisely the two independent choices needed for the mixed difference of [stopped interaction (4)](stopped-interaction.md#3-exchanging-two-large-sets-of-links). No cross-field interpolating configuration with unknown markings is required.

The primary marking itself need not work for this application. A discarded group has been repaired to strict *true* cleanliness, but may still contain primary small-cell marks. Instead use the second small-cell tiling with side $\ell'$. Take the common allowed marking $\mathcal M$ to be all secondary cells meeting any surviving primary marked cell of either field, including a fixed incident collar. Outside this list every plaquette in the four arrays has chord at most
$$
                  \max(1,C_f)/\ell^2<1/(4\ell'^2).
$$
Indeed an affected plaquette of a repaired group has the strict filling bound, and an unchanged plaquette away from all restored groups is either in an unmarked primary cell or satisfies that same bound from the full repair. Thus $\mathcal M$ includes all secondary marks, with strict slack elsewhere. It need not include the full discarded groups. Each surviving primary cell meets at most $C M^4$ of these secondary cells with collar. Enlarging a connected large-cell animal by a one-cell collar costs a fixed factor. Item 1 of §2 on the two original fields therefore gives, for every connected set of $k\ge k_0$ large cells,
$$
                 \#\{\text{members of }\mathcal M
                           \text{ meeting the set}\}\le C_M k .  \tag{5}
$$
This covers every animal rooted at U above the size $d/(C_* b)$ required in the mixed comparison. Only the surviving marks enter this count.

For clarity the replacement of $2k$ by this fixed $C_M k$ in that argument has the following cost. For a connected activation component crossing the distance d, let q be the sum of its atom cover lengths and u the count of secondary cells of its required groups, allowing the two extra groups witnessing the tags. The traversal through the covers and these cells gives
$$
   d\le C\ell'(q+u),\qquad u\le C_M'(1+\ell'(q+u)/b).
$$
Hence $q\ge c d/\ell'$, $u\le C_M''(1+\ell' q/b)$, $2 B^4u\le q$ and $(\ell')^4u\le Cq$ on the high tail. In particular a group alone cannot connect both changes. The coefficient of q coming from $(\ell')^5/b$ tends to zero even with the fixed $C_M''$. This is sufficient for the very same fixed atom exponent reserve. In the two-copy activation expansion, exchanging components carrying the distant tag and no near tag cancels every term without a crossing. Keeping a nonempty family of crossing components by inclusion-exclusion leaves the uncovered sums equal to the exact positive partially repaired factors on each line. Their relative price is at most $\exp(2 B^4u)$ for the corresponding union. Equivalently use [the subset-exponential identity (5)–(6)](stopped-interaction.md#4-a-ratio-with-all-untouched-groups-in-the-denominator-field) to bound each direction of the ratio. This uses all original compatibility tests. The connected tile sets through a specified contact number at most $\exp(Cq)$, and the available-atom cost is $\exp(C q r^4\sqrt w)$, $r\asymp(\log B)^2$. The spare exponent thus bounds the crossing sum per contact by $C e^{-c d/\ell'}$. The only root factor is $C(1+|U|)$, independently of the size of V. These estimates give constants at most polynomial in B for the present large d, without using any unspecified growth of a fixed-stop prefactor.

The mixed difference of the bulk costs at most $C B^C(1+|U|)e^{-c d/b}$, since only terms with full reads meeting both sets contribute. Regular terms use the cover reserve, and transported squares and curvature placements use true exponential path lengths and the selector radii $B^{o(1)}$. Thus the mixed difference of $\log p$, and hence of G after subtracting the bulk difference, has this same bound. The density comparison can first be done at generic values of the common links and the two independent choices on each set. Almost every such triple of lists of variables gives valid density identities at all four fields, by Fubini, and all further repairs can be chosen simultaneously as in the quoted proof. To extend to the four specified fields, perturb the common entries together and each independent assignment separately within arbitrarily small Haar neighborhoods. The strict slack outside $\mathcal M$ keeps the identical allowed marking (5) on all four fields. Pass to the limit in the mixed difference of the smooth positive **total** density. Subtract the bulk difference at the target fields using the direct hit estimate, without assuming continuity at a hard mask. For the application in this project all the compared laws are absolutely continuous.

Averaging the common local repair coupling yields the deterministic local comparison
$$
   |j_x(X)-j_x(Y)|\le C B^C(1+R)^C e^{-c R/b} .                 \tag{6}
$$
There was no simultaneous global sparsity test on either sampling law. The local deletion rule enforced the needed long-distance sparsity for the comparison itself.

## 5. From local increments to a function of one cube

For each primary center outside the seam region, take the bounded function
$$
             f_x(X_{B_R(x)})=
                     \mathbb E_\mu[j_x\mid X_{B_R(x)}].
$$
The conditional law here may be defined by the strictly positive Haar density on the original complement. Equivalently a measurable version can be used, since the two local marginals coincide. On the local no-witness event (6) bounds $|j_x-f_x|$ for every completion of those data. On its complement the bound is $2B^4$, paid by (3). The discarded-cell term in (4) has the same expectation bound. Omit the centers at seams, charging the deterministic $B^4$ cost there. This approximates G in the two required absolute first moments. The total number of primary centers is at most a constant times $|\Lambda|$.

For V use its original placements in the exponent. Keep each complete dependency list fitting in the radius R box about its anchor, including the final one-plaquette reads, actual transports and selector tests, omitting anchors at seams. At an interior anchor the discarded absolute sum is at most $C B^C e^{-cR/b}$ by the same bulk estimates as in §4. In a squared row, first expand into pairs of paths. A displacement beyond R after the selector radius requires one long path or an equally long connected cover. The whole cost per omitted seam anchor is bounded by $C B^C$. Include $v|\Lambda|$ unchanged. The retained placements together with the $f_x$ are the desired F, and (3), (4) and (6) give (1).

The [application to overlapping time windows](local-prediction.md) establishes the marginal identity and the entropy inequality separately. It relies on the stated error bound, without assuming that the stopped action has strictly finite range.
