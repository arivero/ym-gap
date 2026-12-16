# Keeping only thin corridors on the stopped Wilson lattice

**Working derivation · Astra 6.3**

We reduce further the degrees of freedom needed for the long-distance part of the [positive physical rate problem](coarse-rate.md). On the actual field $X=U_m$ at one fixed fine physical resolution, cut the lattice into large blocks. Keep only the links in narrow corridors between their interiors. We prove an **exponential rate for the part discarded by this observation**, with just a logarithmic width in the block side. The fraction kept can be made arbitrarily small. The rate is uniform in the period and in the original ultraviolet cutoff at each fixed choice of the blocks.

This is conditional screening. The remaining fields in the corridors still interact. We do not make a product approximation to their law or assume any uniformity over imposed boundary conditions.

## 1. Choice and estimates

Use [the stopped interaction](stopped-interaction.md) with $B=\widehat\beta_m$, $b=\lceil B^{12}\rceil$, $m$ fixed sufficiently high. Use native units at this stop. Take a large integer $L$, and put

$$
             g=\lceil C_m^{\ast} b\log(2L)\rceil,\qquad 10g<L .
$$

Here $C_m^{\ast}$ is sufficiently large, and every sufficiently large $L$ at this $m$ is allowed. Subdivide each periodic coordinate into integer intervals of lengths between $L$ and $2L$. Use rectangular tiles indexed by the resulting four-dimensional grid. A core consists of sites after omitting $g$ layers at each end of each component interval. Assign links by initial site. Denote by $\Sigma$ all $X$ links outside the cores. Their fraction is $O(g/L)$ by counting in each tile. Distances on the index grid are periodic maximum distances. The native distance between cores is at least $g$ times their index distance. The same bound holds between a core and the whole outside of a set of tiles, using distance to the complementary indices.

For any proper nonempty set $\Omega$ of tiles let $\Sigma_\Omega$ denote just the corridor links in those tiles. Take a bounded $F$ of $X$ in tiles $S\subset\Omega$ and any bounded $G$ of the field outside $\Omega$. Both may also read the common conditioned data. For either $\mathcal A=\Sigma$ or $\Sigma_\Omega$,

$$
      \boxed{\quad
       \mathbb E|\operatorname{Cov}(F,G\mid\mathcal A)|
        \le C\|F\|_\infty\|G\|_\infty
                      \sum_{i\in S} e^{-c\thinspace d(i,\Omega^c)} .
       \quad}                                                     \tag{1}
$$

In particular there is **no factor for the size of the exterior**. All probabilities of exceptional events below use the original marginals. The constants are uniform on the large-period tails with this block choice. Use the same tiling for both members of every pair.

## 2. Exchange signs of a conditional pair

Take $X,X'$ independent given $\mathcal A$ with their true conditional distributions. We can assign each interior core in $\Omega$ a sign determining whether to exchange the two arrays there. One further sign $*$ exchanges all the unconstrained variables outside $\Omega$ together. All other links agree. Write $X^\xi,(X')^\xi$ for the resulting pair at sign assignment $\xi$. Conditional on the fixed data, the two-copy expectation of any bounded function can be evaluated by first taking its average on this orbit with sign weights

$$
                    W(\xi)=p(X^\xi)p((X')^\xi),                   \tag{2}
$$

then integrating over the original pair. Indeed product Haar on the two sets of free links is invariant under every such exchange. Average the numerator and denominator on this finite orbit, using their common conditional normalization. The formula holds with multiplicities if several sign choices give the same data. The law (2) is invariant under simultaneous reversal of all the signs.

The conditional covariance equals one half the conditional expectation of $(F(X)-F(X'))(G(X)-G(X'))$ for real inputs. In the orbit average the second factor is the original difference times $\xi_{\ast}$. The first factor is a function of the signs in $S$, with the second copy obtained by reversal. Thus [exchange signs (2)](exchange-signs.md#1-conditional-influence-by-paths-without-repetitions) bounds the orbit average including the half by

$$
                C\|F\|_\infty\|G\|_\infty\sum_{i\in S}P_i .
$$

Here $P_i$ is the path sum of that note. Take absolute value before averaging the orbit bound over the pair. For complex tests use real and imaginary parts. We verify the inputs to the path estimate next.

## 3. A common exceptional pattern for every assignment

Use the union $\mathcal M$ of the marked small cells in $X,X'$ as in [conditional screening §2](conditional-screening.md#2-repairing-a-prescribed-subset). Each elementary plaquette touches at most one variable region in (2), since the gaps are wide and the other links agree. Each plaquette value in any hybrid is therefore the corresponding one from one of the original lines. Thus $\mathcal M$ is a common marking for **every** assignment. In particular no union bound over the number of signs is needed. The joint law of all free coordinates and the common data has a Haar density. The transformed pairs have this property too, so the full-measure versions required in [the large-set estimate](stopped-interaction.md#3-exchanging-two-large-sets-of-links) apply simultaneously.

As in [screening §5](conditional-screening.md#5-sparsity-along-a-connection) also use cells of sides between $b$ and $2b$. Call a connected set of $k$ such cells dense if it meets more than $2k$ distinct members of $\mathcal M$. For each ordinary tile $i$ let $n_i$ be the maximum size of a dense connected set meeting the tile or its one-$b$-cell collar, zero if none. The definition uses the whole torus. If $n_i\ge g/(C_{\ast} b)$ draw a grid ball centered at $i$ of integer radius

$$
                  r_i=A\big(1+\lceil n_i b/L\rceil\big).
$$

Take the geometric constant $C_{\ast}$ at least that in [stopped interaction (4)](stopped-interaction.md#3-exchanging-two-large-sets-of-links), increasing it to allow fixed collars. The integer $A$ is chosen sufficiently large after $C_{\ast}$. The ball contains the whole witnessing set with its small-cell collar well inside. Indeed the native diameter of the set is at most $C n_i b$. In addition, if another core, or the outside of $\Omega$, is at native distance at most $C_{\ast} b n_i$ from this core, that ball reaches the other tile or the outside indices. This uses the lower bound $(d-1)L$ in native units for index distance $d\ge2$ and the fixed enlargement for nearer tiles.

Join adjacent or intersecting balls into groups as in [exchange signs §2](exchange-signs.md#2-a-random-partition). Use the whole grid for this step, then keep the ordinary indices in each group. A group reaching the outside is terminal. Uncovered sites are singletons.

For two ordinary signs in different groups, (4) of the stopped interaction applies at the native separation $D$ of the two cores. Otherwise a dense witness of size at least $D/(C_{\ast}b)$ from the first would have joined the two groups. Apply the same reasoning from a nonterminal sign to the last sign using the outside tile set. Each estimate uses the smaller input $U$ consisting of a **single core**, of at most $4(2L)^4$ links, for the four assignments of the two signs at any fixed values of all the other signs. Each log difference for (2) consists of two such terms. Thus for index distance $d\ge1$ in the ordinary or terminal estimate,

$$
         \Delta\le C_m' L^4 e^{-c_1 g d/b}
                         \le a\thinspace e^{-d}.
$$

By the choice of $C_m^{\ast}$ and a sufficiently large $L$, the number $a$ can be taken below the fixed small constant in the path estimate with $\lambda=1$. This also meets the smallness condition in (4) of the stopped interaction. The condition concerns off-group changes only.

## 4. Paying for the random groups

For a prescribed list of disjoint drawn balls of positive radii $r_i$, each witness has $n_i\ge c g r_i/b$. For bounded radii this follows from the test for drawing a ball, and for larger radii from its definition with $L>10g$. Witnesses for disjoint balls can use disjoint sets of small cells, by the enlargement in §3. For each fixed set of witness sizes, the starting $b$-cells have at most $C(1+L/b)^4$ choices per ball. A given starting cell has at most $C_1^n$ connected sets of size $n$. Select $2n$ marked cells out of at most $C_2 n b^4$ possibilities at cost at most $(C_3 b^4)^{2n}$. The selected markings for all balls are distinct. Apply [screening (6)](conditional-screening.md#5-sparsity-along-a-connection) to **one** list of these marks. This estimate uses only the marginal laws of the original conditional pair.

Consequently the probability of the prescribed balls is bounded by

$$
       \prod_i \left[C(1+L/b)^4
              \sum_{n\ge c g r_i/b} e^{-c'\varpi n}\right]
                        \le \exp\left(-L_0\sum_i r_i\right)
$$

with $L_0$ as large as required, by taking the stop sufficiently high and the width constant and minimum $L$ sufficiently large. We used $\varpi=\exp((\log\log B)^2)\gg\log b$ and the stronger exponent on the true marks. The product is a counting bound. No claim of independence between groups is made. Now [exchange signs (3)](exchange-signs.md#2-a-random-partition) proves (1).

## 5. Passage to the measured stress

For a function $F$ as in (1), the mean given $\Sigma$ is itself local up to an exponential error. Indeed take $\mathcal A=\Sigma_\Omega$ and $G=\mathbb E[F\mid\Sigma]$ with the common data allowed. Projection gives

$$
    \|\mathbb E[F\mid\Sigma]-\mathbb E[F\mid\Sigma_\Omega]\|^2
       =\mathbb E\operatorname{Cov}(F,G\mid\Sigma_\Omega)
       \le C\|F\|_\infty^2\sum_{i\in S}e^{-c\thinspace d(i,\Omega^c)}
                                                                    \tag{3}
$$

for real $F$. Thus the result applies also to the exponentially localized functions of [coarse rate (1)](coarse-rate.md#1-fixed-stop-arbitrary-matching-level-above-it). First truncate each to a quarter of the distance being tested. The polynomial number of occupied tiles in this truncation is absorbed by reducing the exponent. The truncation errors are bounded in $L^2$, which suffices by conditional contraction and Cauchy–Schwarz. This proves (3) with the resulting exponential decay for the full single-cell posterior. The same truncation in (1) with $\mathcal A=\Sigma$ estimates the covariance of two such posteriors given the corridors. One can take $\Omega$ out to half the separation of their centers, leaving the other test in the exterior.

For the bounded source on the joint chain, use $d^\Sigma=\mathbb E[d_k\mid\Sigma]$ and $d^\Sigma_{\rm ref}=\mathbb E[\Theta\tau_{ju}d_k\mid\Sigma]$. The same actual corridor set is used for both, regardless of its position relative to the original time grid. Write $D_k$ for the fine pullback as in [matching](matching.md). Combining the last bounds with [coarse rate (2)](coarse-rate.md#1-fixed-stop-arbitrary-matching-level-above-it) gives

$$
 \boxed{\quad
    |\omega((\Theta\tau_{ju}D_k)D_k)-\mathbb E[d^\Sigma_{\rm ref}d^\Sigma]|
                  \le C_{k,m,L}\exp[-c\thinspace j u/(L a_m)] .
       \quad}                                                     \tag{4}
$$

We used $L\gg b$ and decreased $c>0$ to include all geometry and norm costs. The two projections are bounded by $2C_k$. They are exponentially localized in the observed data about the corresponding two placements by (3). All comparisons are on the cutoff and period tails at each fixed $j$, with $R$ large enough to have no short periodic return. No projection is taken after selecting a vacuum phase.

Thus with any sufficiently large **fixed** $L$ the omitted variables already give a strictly positive rate, uniform in the two physical limits and common to all sufficiently large fixed $k$. A lower bound $\gamma>0$ on the rate of the remaining covariance gives $M_{\ast}\ge\min(\gamma,c/(L a_m))$ by [coarse rate §4](coarse-rate.md#4-how-much-decay-is-still-needed). The width and the rate must be used together. The retained fraction is at most $C g/L$, but growing $L$ indefinitely would also diminish the certified rate. The dynamical problem now concerns transmission along the retained corridors and between their faces.

## 6. The dependence on corridor width

The constants can be kept explicit in the two length ratios. On the high tail take $L\ge B^{14}$ and

$$
                   C_{\ast}' b\log(2L)\le g\le L/11
$$

with a sufficiently large fixed $C_{\ast}'$. In (1) the exponent can be taken $c\thinspace g/b$ per tile and in (4) the rate can be taken

$$
                        \gamma_{m,L,g}=\frac{c\thinspace g}{b L a_m}.       \tag{5}
$$

In (4) the prefactor may still depend on $k,m,L,g$. We give the uniformity details.

First the prefactor in [the large-set bound](stopped-interaction.md#3-exchanging-two-large-sets-of-links) can be bounded independently of $m$ for $d\ge C_{\ast} b$ on the high tail. The gas estimate has no marked amplitudes. The price $2 B^4 u$ and the counts in [screening §6](conditional-screening.md#6-summing-the-connected-terms) are absorbed at that distance. For the unmarked exponential use the $C B^2$ per-link bound from [repair (2)](patch-repair.md#2-a-lower-bound-for-one-isolated-cluster), with a spare fraction of the cover and path rates when summing. The selector length, cover radius and reciprocal path rates are $B^{o(1)}$. Thus for $d\ge C_{\ast}b$ the polynomial prefactor in the bulk tail is absorbed in its decay at the slower rate $c_1/b$. This accounts for both parts of the four-assignment estimate.

Next keep $\lambda=c_1g/(2b)$ in [the weak steps](exchange-signs.md#1-conditional-influence-by-paths-without-repetitions) after a possible fixed decrease of $c_1$. The available prefactor is at most $C L^4 e^{-c_1 g/(2b)}$. It is sufficiently small under the displayed width condition. The probability exponent in §4 can likewise retain a positive constant times $g/b$ after the $L^4$ cost. The path count in [exchange signs §2](exchange-signs.md#2-a-random-partition) can consequently reserve $c g/b$ per unit of distance. Use the actual outside-contact convention for terminal balls, so $s_i$ for an entry in such a group is at most its full diameter with no additive cost. The remaining distance and diameter sums are bounded by the same constants as for fixed exponents. This gives the stated improvement in (1). When translating to native separation in (4), a bounded rounding loss in tile distance is paid once by the prefactor. The earlier conditional screening rate $c/(b a_m)$ is larger than (5) after a common decrease of $c$.

In particular for a fixed sufficiently high $m$ and any large enough fixed $L$ one can keep a fraction $O(b\log L/L)$ of that lattice with positive rate (5) for everything discarded. One can also choose a sequence of **fixed-stop experiments** with $L$ of order $\ell/a_m$ for a fixed physical side $\ell>0$, and $g=\lceil B^{14}\rceil$. Then both the retained fraction and the physical collar width tend to zero while the rate in (5) grows at least as $c B^2/\ell$. For each of these experiments use the original order of physical limits and $k>m$ fixed through those limits. No simultaneous growth of $m,k,R,n$ is needed for either assertion.
