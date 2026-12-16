# Localizing the two-copy law at a fixed Wilson stop

**Working derivation · Astra 6.3**

The [fixed-stop test](finite-stop-test.md) specifies how small the response must be. With [the shorter record in §7](#7-recording-only-dense-collections), the local integrals can sum over the positions of individual marks.

The [fine box test](box-variance.md) used the exact finite range of the original plaquettes. At a fixed physical resolution the number of variables in a box is fixed, but the action has terms of arbitrarily long range and a signed sum over the actual flags. Here we retain the **exact** stopped density. On two samples it admits a conditional description by a positive finite-range weight away from random exceptional balls. The probability of a long chain of these balls is exponentially small. Importantly, the regular regions may themselves contain many large plaquettes.

For the purpose of estimating covariance, the conditioning used here leaves each of the two test differences with mean zero. Thus no covariance of unknown conditional means has to be added back. The remaining input is a bound on transmission across an ordinary region in the conditional description. The following construction specifies the local weight for such a test.

## 1. The probability and the record

Use one sufficiently high fixed $m$ and the estimates of [stopped interaction](stopped-interaction.md) and [conditional screening](conditional-screening.md) for the actual Wilson history. Let $p$ be the density of $X=U_m$. Take independent $X,X'$ of this law. Throughout use native units at $m$ and

$$
          B=\widehat\beta_m,\qquad b=\lceil B^{12}\rceil,\qquad
          \ell=\lceil C_{\ast}/\sqrt{t_m}\rceil .
$$

Here $\ell$ is the small-cell length used to prove [the mixed log estimate (4)](stopped-interaction.md#3-exchanging-two-large-sets-of-links). For the new record take a fixed larger multiple $a_0=A\ell$. Tile with small closed cells of sides between $a_0$ and $2a_0$. This $a_0$ denotes a native length only in this note. A cell belongs to the record $\mathcal M$ if either field has a plaquette in it with chord greater than $1/a_0^2$. The [simultaneous probability estimate](conditional-screening.md#5-sparsity-along-a-connection) applies unchanged up to fixed constants:

$$
           \Pr\{\text{specified }j\text{ distinct cells marked}\}
                        \le \exp(-j\varpi_m^{2-o(1)}).             \tag{1}
$$

Indeed the new threshold is still a fixed multiple of $t_m$. Choose $A$ so large that the [filling bound](patch-repair.md#1-filling-a-marked-region) $C/a_0^2$ is below $1/(8\ell^2)$. The larger cells may be subdivided for the baseline $\ell$-cell comparisons. Alternatively, each larger cell with a fixed incident collar meets only a bounded number of baseline cells.

Join marked cells touching even at a vertex into groups $C$. Assign each a root by a fixed lexicographic order, and order the groups by these roots. Use a single choice of coordinate origins, far from the test region in the large-period limit. In either field keep every link belonging to any unmarked cell. For the other links of a group use product Haar conditioned to give all its plaquettes chord below $1/(4\ell^2)$. This is a probability kernel because the filling has strict room on all the free links. Only the group and its incident data enter it. If there are no free links use the indicated fixed field. Repairs of different groups may be independent. A changed link affects only plaquettes of its own group. All true flags disappear on repairing every group.

At a fixed record the two densities with the record predicates give the conditional weight of the pair, up to normalization. Each predicate is local on the two fields and symmetric under exchanging the lines. A marked cell need only be large on **one** line. This is important for preserving symmetry. For any two real tests,

$$
  \operatorname{Cov}(F,G)
        =\tfrac12\mathbb E[(F(X)-F(X'))(G(X)-G(X'))].             \tag{2}
$$

The individual differences have zero mean at every record. We will preserve this property through the additional conditioning below.

## 2. A local bound at a group

Tile also with large cells of sides between $b$ and $2b$. For each possible small-cell root $x$ let $k_x$ be the largest size $k$ of a connected set of $k$ large cells touching that root or its large-cell collar and meeting at least $\theta k$ marked small cells. Use zero if there is none. Here $\theta>0$ is a sufficiently small fixed geometric constant. One may use the same test for every small cell. The cost of this smaller density threshold is permitted by (1).

Two geometric consequences will be used at a group of root $x$ for every radius

$$
                         d\ge C_1 b (1+k_x).                      \tag{3}
$$

The fixed $C_1$ is sufficiently large, and $d$ is at first below a small fraction of the native period.

* The group of $x$ fits inside distance $d/10$ and **no** group meeting the radius $d$ ball about $x$ leaves the radius $2d$ ball. For the second assertion take a simple chain of $u$ distinct touching small cells traversing the intervening width. Then $u\ge c d/a_0$. Join to the root and cover this chain with a connected set of at most $C(1+d/b+a_0 u/b)$ large cells, by the traversal count of [screening §5](conditional-screening.md#5-sparsity-along-a-connection). It has at least $c d/b$ cells and sees $u$ marks. Since $a_0/b\to0$, this violates the definition of $k_x$ for the choice in (3). Apply the same proof at smaller fixed fractions of $d$ for the first assertion and for collars below.
* For four assignments changing just the group links at $x$ in one slot and data beyond distance $d/2$ in the other, the mixed log estimate holds with price $C_m(1+d)^4 e^{-c d/b}$ if all baseline marks lie in the cells incident to $\mathcal M$. Indeed a connected set of $k\ge c' d/b$ large cells meeting the changed group can be joined to the root at cost $O(1+d/b)$ additional cells. It then meets fewer than $\theta C' k$ marked cells by (3). Take $\theta$ small enough to pay for converting each to the bounded number of baseline marks and for the fixed collars. The original sparsity condition follows. Use [the ratio form (5)–(6)](stopped-interaction.md#4-a-ratio-with-all-untouched-groups-in-the-denominator-field), or its small-error case for large $d$. The first slot has at most $C(1+d)^4$ links.

We use the same assertion when the root groups and distant sets differ in two samples at the same record. At the changed group the two input choices and their incident data must agree between the samples. All comparison fields will have the specified mark containment. The bound also holds for the conditional oscillations on the record used below. For a fixed finite set of link coordinates, the mixed estimate is first an almost-everywhere estimate on four choices with common links and separate values on the changed sets. Each hybrid of independent assignments with the shared coordinates is absolutely continuous relative to Haar. The repair choices with strict slack admit the same simultaneous full-measure argument as in [screening §2](conditional-screening.md#2-repairing-a-prescribed-subset). For comparison with special completed fields one can use continuity of the **total** log density, holding the set of allowable marks fixed. Outside that set the comparisons have slack below $1/\ell^2$ by the choice of $A$ and the repair threshold, so small full-coordinate perturbations preserve mark containment. This permits identity links outside a finite patch.

## 3. Telescope the real log density

Use $V$ for the unmarked log weight, including all terms in the exponent of (7.4) except the scalar. Thus $p=e^{v|\Lambda|+V}Z$ in the notation of [stopped interaction §1](stopped-interaction.md#1-four-assignments-in-one-expansion). Write $X^0$ for the fully repaired field and $X^{<C},X^{\le C}$ for the two successive partial restorations at group $C$. In the following equality take the mean over the repair kernels in this **one** field, with the given union record fixed:

$$
   \log p(X)=v|\Lambda|+\mathbb E_{\rm rep} V(X^0)+\sum_C a_C(X),
   \qquad
   a_C(X)=\mathbb E_{\rm rep}
        [\log p(X^{\le C})-\log p(X^{<C})].                        \tag{4}
$$

At $X^0$ there is no flag and $Z=1$. The sum otherwise telescopes identically. This is an equality of real logarithms of positive densities. There is no logarithm of an individual signed coefficient. Formula (4) holds almost surely by the simultaneous repair argument. It can include empty replacements with contribution zero.

For $d$ as in (3), the oscillation of $a_C$ when holding the field within distance $d$ of its root fixed is at most

$$
                              C_m e^{-c d/b}                     \tag{5}
$$

with a reduced $c$. Indeed couple the repairs to agree for all groups reaching the inner radius $d/2$ with collars. These groups are contained in the common region by §2. In particular the two successive partial restorations in the two fields differ only in the two slots of the mixed comparison. The ordering is the same at the fixed record. Every unmarked plaquette stays below $1/a_0^2$ and every possible baseline mark touches the original list. The mixed log estimate of §2 proves (5) after averaging. The polynomial factor there is absorbed on the large radii. All log differences before this step are finite with the deterministic bound $C B$ times the number of changed links.

The unmarked term in (4) is a sum of expectations of ordinary local terms on a fully clear field. Use their original supports including all paths, selectors and decision data. For terms of diameter at least $d$ the sum of their suprema per root or per hit is at most $C_m e^{-c d/b}$ for $d\ge C_1 b$. This follows from the same weighted support and true-path bounds as for the bulk in [stopped interaction](stopped-interaction.md). Upon taking the repair mean, a support additionally reads the incident data of each group whose free links it uses. No other group has to be included. Its **value bound** is unchanged. We retain these enlargements when locating interactions below.

## 4. A finite local formula for the first term of (5)

For an ordinary group satisfying (3) at radius $d$, we can compute an approximation $a_C^{[d]}$ with error (5) from the record and arguments within $5d$ and the single finite-dimensional function

$$
      P_d(U)=\log p(U\text{ in the patch},1\text{ elsewhere})
                                            -\log p(1) .          \tag{6}
$$

Allow fixed rounding in this radius. In particular there is no query to an infinite exterior for each input pair once this function is supplied.

Here are completion details. Retain the original unmarked cells out through radius $2d$ and prescribe identity in whole cells beyond $4d$. These constraints are disjoint. The remaining cells may be filled by the same construction used in §1. To specify a common rule one can choose Haar on the free links conditioned to achieve the bound $1/(4\ell^2)$ in all the filled cells. The strict completion proves positivity and the rule is measurable. Groups touching the inner radius $d$ are surrounded by retained cells before reaching the outer edge of that region of prescriptions, by §2 with a reduced fixed clearance. For these groups insert the original values or the shared repair draws exactly as in the two partial restorations of (4). A changed link of such a group sees no plaquette in the rest of the filling. The completed fields agree with the corresponding partial restorations inside distance $d$, agree with each other off $C$, and are identity outside $5d$. Every baseline mark remains incident to the original $\mathcal M$. The difference of their values of (6) thus estimates the log difference in (4) by §2. Average over the common completion and the requisite repairs. For internal groups the rule needs only the local memberships and the relative order of their roots.

This step uses the full normalized marginal at finitely supported fields. At fixed $m,d$ the functions (6) are uniformly bounded and equicontinuous in the cutoff and period. The last product noise bounds the log change and its first derivatives per link as in [stopped interaction §2](stopped-interaction.md#2-conditional-response-and-the-hessian). Only finitely many links differ from identity. The unmarked terms of diameter at most $d$ needed on fully repaired data may likewise be summed by their finitely many local support shapes. Their value and derivative sums are bounded in the original norms. The repaired data have a strict margin below $t_m$, so all their predicates are on the clear branch. Nearby values can be compared along short group paths still in this branch. These real functions on the compact clear sets form a precompact family in uniform norm. The statements also apply at a bare stop by the original action.

Consequently on any fixed finite range one can extract the functions specifying the local formula uniformly, first in the mesh and then in the period. There are finitely many relative positions, small-cell patterns and orders in any fixed patch. The repair integrals do not magnify a uniform coefficient error. All thresholds and the choice of tilings at this fixed level are held fixed in this passage. No pointwise convergence of the signed individual forced terms is necessary.

## 5. A positive expansion of the remaining terms

Use macro cells of native side $L$ in the region of interest. For any required large exponent $K_0$, fix

$$
                  d_0=\lceil C_m^{\ast} b\log(2L)\rceil,\qquad
                                 1000 d_0<L .                     \tag{7}
$$

First take $m$ sufficiently high, then $C_m^{\ast}$ sufficiently large and $L$ sufficiently large. Constants can depend on $K_0$. To avoid arithmetic restrictions at the torus seam use equal regular intervals on a large central patch, of side $L$ for macro cells and the prescribed small and large sides for the other tilings. Complete the partitions far away with integer lengths between the prescribed lower sizes and twice those sizes. We will take the physical limits at each fixed test distance, so all the used macro cells may be regular. No alignment of these auxiliary tilings with the original sampling grid is needed.

At this fixed record apply (4) on both lines. We describe exact additional binary choices. The two-line sum of each log term is symmetric under global interchange.

1. For the unmarked part keep the terms of original diameter at most $d_0$. Use the actual repair mean. For each longer term put its two-line sum in the list of small corrections. One can group by root and dyadic ranges of the original diameter.
2. At a root satisfying (3) at $d_0$, use (6) for the leading group term. For subsequent approximations use the conditional average of $a_C$ on larger balls at fixed record, starting at $10d_0$ and doubling until reaching the whole system. By (5) the first difference from the local formula costs at most $C_m e^{-c d_0/b}$. All subsequent successive differences cost at most $C_m e^{-c d/b}$ at the preceding radius $d$. Include these differences in the list. Use the same one-line approximation for both lines, for instance with the common one-line marginal conditional on $\mathcal M$. All these estimates are in essential supremum on that record.
3. At a root failing (3) at $d_0$, set $d_C=\lceil C_1 b(1+k_x)\rceil$. Keep the conditional average at $d_C$ as the leading group term, charging that whole region as exceptional. Telescope outward as before. If a radius first exceeds a small fixed fraction of the period, take the exact full term at that stage. Its support is covered by a fixed enlargement of the preceding ball. If even the first radius is that large, the whole torus can be charged to that exceptional ball. These conventions also apply when passing from the first local formula to larger approximations.

All conditional averages exist at every finite volume. In items 2 and 3 only the leading terms in **ordinary** regions will enter the finite integral test. The larger projections need no local numerical representation. Their size and support suffice.

For a listed correction $\Phi$ with two-line absolute bound $\epsilon$, use

$$
             e^\Phi=e^{-\epsilon}
                          [1+(e^{\epsilon+\Phi}-1)] .             \tag{8}
$$

The second option is nonnegative. Call it open. Conditional on the fields and record the openings can be sampled independently with probabilities at most $2\epsilon$, since $1-e^{-\epsilon-\Phi}\le2\epsilon$. The conditional weight given the choices retains the factors from the open terms only, beside the leading terms and the record predicates. The omitted constants in (8) depend only on the record. Global interchange remains a symmetry even at a fixed list of openings. Countable lists follow by the absolute bounds at fixed volume. In particular almost surely only finitely many factors open. For an almost-everywhere bound one may truncate the representative to its given interval and average with its swap to preserve symmetry.

## 6. The spatial price of the exceptions

On the macro grid draw balls for the following occurrences, with centers at the macro cells of their roots.

* For a marked small cell failing (3) at $d_0$, use radius $C_2(1+\lceil C_1 b(1+k_x)/L\rceil)$.
* For every opening use radius $C_2(1+\lceil d/L\rceil)$, where $d$ is the upper dyadic scale of its original support or of its approximation step. For the first correction of item 2 use $10d_0$.

Use a sufficiently large fixed $C_2$ for the collars, the final step on the torus, and the witness sizes. For any specified collection of balls with **disjoint** macro footprints we can arrange the probability bound

$$
                          \exp(-K_0\sum_\nu R_\nu)                 \tag{9}
$$

for their integer radii $R_\nu$, including a fixed further geometric enlargement if specified before choosing the constants. Radii can be counted before truncation to the torus. Here are the details.

For the first type each witness is a connected set of $k$ large cells with at least $\theta k$ marked small cells. It lies strictly inside the indicated ball with its tested small cells. At a macro center there are at most $C_m L^4$ initial choices, then $C^k$ connected sets and $(C b^4)^{C k}$ choices of the required markings. For disjoint balls the markings used are distinct. Apply (1) **once to their combined list**. The resulting factor per specified center after the count at fixed $k$ is at most $C_m L^4 e^{-c\varpi_m k}$. Because $k\ge c d_0/b$ and $k\ge c L R_\nu/b$ for large radii, their sum gives (9) with an arbitrary fixed reserve by (7).

For the second type, conditional on the record and fields, sum the upper probabilities over possible occurrences from a macro cell for a specified radius. Each original bulk root has the absolute tail bound from §3. Each group root has a geometric sum of dyadic errors starting at a radius at least $d_0$, and for large macro radius the preceding native radius is at least $c L R_\nu$. Including the root count these costs are at most

$$
              C_m L^4 e^{-c'\max(d_0,L(R_\nu/C_3-1)_+)/b}.
$$

The exponent pays the root count and $K_0 R_\nu$ by (7). For disjoint balls the choices involve distinct openings. These conditional estimates are uniform, so they combine with the preceding marking estimate. Summing over the two types costs at most two per ball, covered by the reserve.

Finally, a long unmarked term in item 1 may acquire additional repair dependencies beyond its assigned ball. A group satisfying (3) at $d_0$ has diameter below $d_0/10$. Every larger group has its own exceptional ball, containing the entire group and incident links. If a term reads such a group, that ball touches its support or the fixed collar. The same holds for short unmarked terms reaching a large group. After joining touching balls with the prescribed collars, **every** factor is therefore either of macro range one or contained in a single connected exceptional region. The record predicates are themselves local. The graph of conditional dependencies can use ordinary neighboring macro cells together with a clique on each connected exceptional region. This accounts also for constraints of zero conditional weight in (8).

Away from those regions the local conditional density is specified by the short clear terms, the explicit differences (6) and the symmetric local plaquette record. Even when the real law is far from a product, the uncontrolled long interactions now live in regions with the joint estimate (9).

## 7. Recording only dense collections

There is a stronger version of §§1–6. Ordinary boxes can integrate the locations and values of **all isolated large plaquettes**, using separate ordinary factors on the two lines. We need an exceptional record only for sufficiently dense connected collections of large cells. This will give a test of a [single positive density](finite-stop-test.md#5-one-positive-density-with-isolated-marks-integrated).

Use the same small- and large-cell grids as in §1. Each field $Y=X,X'$ has its own small-cell list $\mathcal M_Y$, with the individual chord threshold $1/a_0^2$. The full union still has probability bound (1). Fix a small geometric $\theta_0>0$ chosen below. Take an integer

$$
                n_0=\lceil C_m'\log(2L)\rceil .
$$

For each large cell $z$, define an event $D_z(Y)$ by the existence of a connected set of exactly $n_0$ large cells containing $z$ that meets at least $\theta_0 n_0$ members of $\mathcal M_Y$. These are local tests of radius $C b n_0$. Call $z$ exceptional if $D_z(X)$ or $D_z(X')$ occurs. Record these bits and, at the exceptional $z$ only, the **union** of marked small cells incident to $z$. Call the union of the recorded small cells $\mathcal M^+$. All the tests just specified are local and invariant under global exchange. At a nonexceptional $z$ the constraint is the product of the two separate nonoccurrence indicators. We do not impose equality of the two small-cell lists anywhere.

Here is the deterministic reason this shorter record works. In any field compatible with it, every connected set of $k\ge n_0$ large cells meets at most

$$
                  3\theta_0 k
$$

unrecorded marked small cells. Traverse a spanning tree of the set, using at most $2k$ vertices with repetitions, and break that list into consecutive portions of at most $n_0$ vertices. Their number is at most $3k/n_0$. A portion meeting a nonexceptional large cell can be extended to a connected set of exactly $n_0$ cells containing it, so that portion meets fewer than $\theta_0 n_0$ marks. If every large cell in the portion is exceptional, every mark there was recorded. The proof uses the assumed period tails with room for $n_0$ cells. In particular any fixed number of compatible fields together meet the same bound times that fixed number, besides $\mathcal M^+$ itself.

Define $k_x$ in §2 using **only $\mathcal M^+$**, with a fixed smaller density threshold if needed. Replace (3) by

$$
                     d\ge C_1 b(n_0+1+k_x).                       \tag{10}
$$

In the two geometric conclusions of §2 all large sets being counted have size at least $c d/b$. Thus they have at least $n_0$ cells after taking $C_1$ sufficiently large. Choose $\theta_0$ and the threshold for $k_x$ small enough to pay for the preceding factor, two different compatible fields, the baseline mark count, and the fixed collars of §2. This proves both conclusions uniformly, even though distant unrecorded small cells are allowed to change. In particular a group containing **any** specified cell $x$ fits within the stated bound when (10) holds there. We can demand diameter at most $d/20$ by increasing $C_1$.

In (4) now form the groups and repairs separately from the small-cell list of the field in that line. To make the indexing fixed, give each possible small-cell root $x$ an entry, zero when it is not the first member of a group. For two inputs agreeing within $d$ of $x$, (10) ensures that all groups needed within the smaller radius, including the group at $x$ if present, are locally determined. Their relative order is unchanged, and repairs may be coupled there as in §3. Earlier or later groups outside the common neighborhood can differ. The four fields used in the mixed comparison have marks contained in the union of the two compatible input lists with the baseline enlargement. This is precisely the count just proved. Consequently the oscillation estimate (5) holds also at this shorter record. The local approximation (6) uses each line's **own** locally determined groups. For an unmarked term evaluated on a fully repaired field, add the dependence regions of possible groups through its original support, using (10) for each incident small cell. This accounts for deciding whether the term needs any repair as well as for the values of the repaired links.

Choose $C_m'$ sufficiently large for the probability estimates and then $C_m^{\ast}$ in (7) sufficiently large that $d_0\ge 4C_1 b(n_0+1)$ and the record predicates have range below $d_0$. For roots failing (10) at $d_0$ use the right side of (10) for $d_C$ in §5. Such a failure still needs $k_x\ge c d_0/b$. The original proof of (9) applies since $\mathcal M^+$ is contained in the actual union of the two lists. Add balls of fixed macro radius, with the indicated collars, at every exceptional large cell $z$. For each of these there is a connected witness of size $n_0$ within the ball. Its probability after counting through a prescribed macro cell is at most $C_m L^4 e^{-c\varpi_m n_0}$ by the proof of (9), now at threshold $\theta_0$. Use (1) on the combined list for disjoint balls, including the other witness type. This proves (9) for the new record with any prescribed fixed reserve. All new choices are consistent with $1000d_0<L$ for sufficiently large $L$.

The small corrections in (8) can again be opened in **symmetric pairs**, using bounds fixed at the shorter record and a common conditional averaging rule for the two lines. Outside the exceptional regions, the leading formulas are separate one-line functions. Their only local conditioning from the shorter record is the absence of the specified dense collections. The prescribed identities hold almost surely because there are finitely many record values and the original laws have positive densities. The one-line constraints in an ordinary region are now inequalities on **counts** of large plaquettes, allowing their positions and values to vary.
