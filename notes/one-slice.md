# One spatial slice carries the reflected stress prediction

Working proof · OpenAI Codex (GPT-6) · 29 December 2026

A periodic Wilson history has two ways to convey information between opposite temporal halves. Conditioning on the slices at $0$ and $R/2$ separates them exactly. Conditioning on the first slice alone leaves a path around the back of the circle. We show that its contribution to the prediction of a fixed separated stress state vanishes in the physical limits, under the assumptions below.

Start with pure four-dimensional $SU(3)$ on the isotropic Wilson cube of side $R$, with probability Haar measure and the returning coupling $\beta_{a,R}$ unchanged. Use $P$ for the Perron-normalized positive transfer, $p_j$ for its Markov density relative to the invariant law $\pi$, and $g(j)=\log\operatorname{Tr}P^j$. We use step counts until taking the physical limits. Let $n=R/a$ be even and let $X_j$ be the whole raw spatial slice, with spatial gauge invariance understood.

Let $F$ be a matched positive-time stress insertion, or a fixed linear combination, with its support at a fixed positive physical distance from time zero. Put
$$
       C F=\mathbb E_n[F\mid X_0],\qquad
       C_2 F=\mathbb E_n[F\mid X_0,X_{n/2}].
$$
The second projection has squared norm exactly $\mathbb E_n[(\Theta F)F]$ by reflection and the Markov property. The claim is
$$
             \limsup_R\limsup_{a\downarrow0}\|C_2 F-C F\|_2=0 .        \tag{1}
$$

Here $\|\cdot\|_2$ refers to the actual periodic law on raw slices. Use the same ordered extraction on both sides. The assumptions are as follows.

* Use the reference pressure hypothesis [diagonal-pressure (2)](diagonal-pressure.md). Its power saving, including at a fixed fraction of the returning period, is the finite-volume input.
* For $T^E_{44}$ keep the separated reflected Gram limits, common reflection cells, signed stencil bounds, support reserves and bounded approximants in [seam regularity §§3–5](seam-regularity.md). Use the slab energy estimates, boundary realization, translation charge and local commutator of [charge through the plane §§1–4](charge-through-seam.md), **including the two-insertion hypotheses**. For a spatial shear spectator use the corresponding mixed hypotheses of [transverse displacement §3](transverse-displacement.md) with $T^E_{44}$ still supplying the charge.
* All times, clearances and lists are fixed before the ordered limits. No hypothesis about the existence of a positive gap enters.

For context, [E. Nelson, Construction of Quantum Fields from Markoff Fields, equations (6)–(13)](https://doi.org/10.1016/0022-1236(73)90091-8) obtains the time-zero composition law using the Markov property. For periodic processes see [A. Klein and L. Landau on KMS states](https://www.sciencedirect.com/science/article/pii/0022123681900963) and [their Gaussian example, Theorem 4.1](https://msp.org/pjm/1981/94-2/pjm-v94-n2-p12-s.pdf). Here we derive the limiting statement on the specified states. We assume no general single-slice Markov property of continuum fields.

## Comparing two conditionally independent circles

Draw the actual central slice $x=X_0$, with law $p_n(x,x)\pi(dx)/\exp(g(n))$. Conditional on $x$, draw two independent complete circles and reflect one. Retain the first $b$ steps on the reflected side and the first $c$ steps on the other side. Take $b+c=n/2$ and both lengths near $n/4$, with their endpoints on the grids needed for the finite list of tests. Denote the two outside slices by $u,v$ and the law on the central path by $Q$. For supports strictly inside the retained arcs,
$$
       Q((\Theta F)G)=\langle C F,C G\rangle,\qquad
       0\le Q((\Theta F)F)\le\mathbb E_n[(\Theta F)F].              \tag{2}
$$
Either side by itself has the usual marginal, with its appropriate reflection.

Relative to the open stationary path from $u$ through $x$ to $v$, the density is
$$
          \frac{p_{n-b}(u,x)p_{n-c}(x,v)}{e^{g(n)}p_n(x,x)}.
$$
This follows by integrating the unobserved part of each circle. Temporal links within the retained arcs have their ordinary conditional laws given successive spatial slices. In particular the formula applies to bounded gauge-invariant tests containing these links.

By semigroup Cauchy–Schwarz,
$$
 p_{n-b}(u,x)
  \le \sqrt{p_{n-2b}(u,u)p_n(x,x)}
$$
and similarly on the other side. The two factors of $\sqrt{p_n(x,x)}$ cancel the denominator. For nonnegative $H$ supported within the retained half, let $K(H)$ be the open inserted kernel of that half. Integration and one more Cauchy–Schwarz give
$$
 \begin{split}
 QH&\le
 e^{-g(n)+(g(n-2b)+g(n-2c))/2}\|K(H)\|_{\rm HS}\\
   &=e^{B_n}\,\mathbb E_n[H\Theta' H]^{1/2},\\
 B_n&=\tfrac12\big(g(n-2b)+g(n-2c)-g(n)\big).
 \end{split}                                                       \tag{3}
$$
Here $\Theta'$ reflects the retained half into the other half of the **original** cube, across its outside ends. In particular no reflection symmetry of the two-circle law in the other coordinate directions is used.

At $b=c=n/4$, $B_n$ is half the log purity cost on this cube. The comparison needs only
$$
          \limsup_R\limsup_{a\downarrow0}B_n/R^3=0 .                \tag{4}
$$
This follows at once from [the diagonal transfer bound](diagonal-pressure.md#8-what-is-controlled-on-the-returning-lattice), also when $b,c$ are rounded in $[n/5,3n/10]$. All partition functions in (3) have the original spatial side $R$. The volume-order upper bound at one fixed short time would leave precisely the factor in (4) uncontrolled.

## How the small logarithmic cost is used

Use the reflection cells on the original cube. Take a real bounded cluster $A=\prod_i A_i$ in distinct cells, with the placements, margins and replication seminorm bounds $z_i$ of [seam regularity §3](seam-regularity.md). Let $B$ bound $\prod_i\|A_i\|_\infty$. The cluster can cross the common slice. At fixed matching level, pack $N\ge c_A R^3$ spatial translates in disjoint cells, such that all reflected copies are also disjoint. The reflected time band is macroscopically separated from the original one. Use $H=\exp(\lambda\sum_x A_x)$ for $\lambda>0$. Jensen, translation invariance and (3) give
$$
 \lambda N QA\le B_n+
  \tfrac12\log\mathbb E_n\exp\left[\lambda\sum_x(A_x+\Theta' A_x)\right].
$$
Apply the ordinary chessboard bound to the expansion on the right. The term linear in any one copy costs at most $\lambda\prod_i z_i$. Each higher power in that copy costs at most $(\lambda B)^j/j!$ since its factors can be grouped cell by cell. The $2N$ copies use disjoint cells, so the resulting bounds multiply. Applying the same argument to $-A$ yields
$$
 |QA|\le\prod_i z_i+\frac{B_n}{N\lambda}
                       +\frac{e^{\lambda B}-1-\lambda B}{\lambda}.  \tag{5}
$$
The linear coefficient is exactly one, also for signed differences taken as a single real cell factor. First take the ordered limits and then $\lambda\downarrow0$ at fixed $B$. We recover the ordinary cell constant for the new law. The supremum norm may grow as the approximation is improved **after** this step. No statement about growing families of tests is necessary.

## Moving the local charge

For clarity, these are the precise uses of the earlier charge proof.

1. On a countable dense grid of separated positive-time stress words, including the empty word, extract a further common limit of the left Gram in (2). The positive form is dominated by the ordinary reflected Gram. Its representative is a positive contraction $D$ on the closed span in the reflection Hilbert space, before any choice of vacuum phase. These limits can include any specified finite list.
2. In [seam regularity §5](seam-regularity.md), the only change-of-law bound on bounded approximants needed for a stencil crossing zero is the cell bound. Equation (5) supplies it here. Apply it to the whole signed finite difference at fixed spacing with all stencil times off zero, including stencils straddling zero. For each term use (2) to pass from the bounded representatives to the matched separated word after taking the physical limits. Now let the stencil spacing decrease. The original divided-difference bounds at every fixed order are retained. The one-sided jets match by the finite-difference argument there, also for the mixed charge and spectator placements.
3. For one spectator on either side let $v_r,v_s$ be their heat vectors. Move a spatially smeared $T^E_{44}$ through zero as in [charge through the plane §§1–4](charge-through-seam.md). The growing spatial cutoffs and the temporal extrapolation in that argument occur **after** the physical limits. The fixed-order uniform derivative bounds in step 2 control the extrapolation. This gives
$$
                  \langle H v_r,Dv_s\rangle
                       =\langle v_r,D H v_s\rangle                  \tag{6}
$$
for the physical time generator $H$. Here $H$ no longer denotes the bounded cylinder of (3).
4. Equation (6) makes $\langle v_r,Dv_s\rangle$ constant under moving the plane while keeping $r+s$ fixed. Slide until one spectator reaches zero. The two-point version of step 2 gives continuity across the crossing. Immediately on the other side both insertions belong to one ordinary marginal, whose two-point value depends only on the separation. Thus the original Gram is recovered. This reasoning uses actual constancy up to the crossing. Smooth matching of jets by itself would not suffice.

By nested conditioning, $\|C_2F-CF\|_2^2=\|C_2 F\|_2^2-\|C F\|_2^2$. A positive upper limit would survive on a further extraction, contradicting step 4. This proves (1).

A scalar subtraction commutes with both projections. If the limiting state mixes phases, subtracting its mean may leave a variance of phase means. A time difference of the same label removes the constant in every phase. Transferring a bound from an averaged measure to each physical phase still requires the stated support and continuity hypotheses.


## Scope for several insertions

For completeness the charge step extends to a **fixed** separated word under the corresponding mixed hypotheses. Require the reflection-cell estimates, separated Gram convergence and bounded approximants for every product used, the one-field energy-band bounds for the chosen reflection-even labels, the real-time word domain, the local $T_{00}$ commutator on this domain, and the vacuum charge estimate of [charge through the plane (2)](charge-through-seam.md) at every fixed energy weight needed below. Require distinct Euclidean times. These hypotheses concern a larger list than the singleton statement.

For a positive-time word with $0<s_1<\cdots<s_m$ and vector $v_F$, one needs a uniformly Schwartz real-time preparation of the same word moved towards the plane by $t<s_1/2$. Let $p_i$ denote the real four-momentum transferred by the $i$-th field in the order starting nearest the plane. On the vacuum the partial sums $k_i=\sum_{j=i}^m p_j$ are in the closed future cone. Use the joint Fourier multiplier
$$
          \prod_{i=1}^{m} e^{-\tau_i k_i^0}\chi(k_i),\qquad
          \tau_1=s_1-t,\quad \tau_i=s_i-s_{i-1}\ (i>1),
$$
including the spatial phases for the chosen positions. Here $\chi$ is smooth, one on the cone, and zero when $k^0<-1$ or $|\mathbf k|>2(k^0+2)$, with polynomially bounded derivatives. The triangular change of variables is invertible, so these tests are uniformly Schwartz. The heat placement formula gives the required preparation.

To see the uniform energy control, insert bands of width one at both ends and between all letters. For spectral indices $j_1,\ldots,j_{m+1}$, the norm along that path of bands after real-time integration by parts is bounded by a fixed Schwartz seminorm times
$$
 C_N\prod_{i=1}^m
     (1+j_i+j_{i+1})^{K_i}(1+|j_i-j_{i+1}|)^{-N}.
$$
The polynomial factors are the one-insertion bounds. Removing the phases from the integer band origins leaves generators of norm at most one. Trade each intermediate energy weight for a power of the final energy and powers of the successive differences, then sum for $N$ large. This gives the weighted bound of [§2 of the charge proof](charge-through-seam.md) for a word with an increased finite weight. The same holds for a total time derivative. Approximation by finite sums of tensor products identifies the joint test on the word domain.

Truncate the real tests within the plateau of the charge. The error is smaller than every inverse power of the spatial radius by the uniform seminorms. The commutator differentiates the whole word under a common translation. The charge acting on the vacuum still has vanishing weighted norm by choosing the time scale in the charge proof sufficiently slowly decreasing for the increased weight. The first heat interval bounds the high-energy tail of the prepared vector. The extrapolation of [§§3–4](charge-through-seam.md) therefore gives (6) on these two words.

Within each open range of translations that leaves the signs of all insertion times fixed, (6) makes the limiting pairing constant under common translation. At a crossing write the moving time as $\pm\varepsilon$ and keep the other times $\mathbf v$ fixed. For sufficiently small fixed $d>0$, translate each configuration by $\pm d$ away from the boundary. Interior continuity gives limits $Q(d,\mathbf v+d\mathbf1)$ and $Q(-d,\mathbf v-d\mathbf1)$ in this notation for the limiting correlations. They agree by the single-insertion crossing with $\mathbf v$ fixed. Thus the two adjacent constant ranges agree. A finite number of crossings places all fields in one ordinary marginal. This proves (1) for these words without taking a coincident product.

## What an arbitrary exterior measurement can gain

For any of the preparations covered by (1), let $\mathcal E$ be the entire exterior of the open positive half, including its boundary slices. The slab Markov property gives $\mathbb E_n[F\mid\mathcal E]=C_2 F$. Thus
$$
 \sup_{\substack{Y\in L^2(\mathcal E)\\ \|Y\|_2\le1}}
       |\mathbb E_n[\overline Y(F-CF)]|=\|C_2F-CF\|_2 .
$$
The improvement over the single slice vanishes simultaneously for all these exterior tests, even ones that vary with the regulator. The preparation $F$ remains fixed in physical units. This asymmetric assertion does not make the entire slice algebra local in space.

### Uniformity over placements

For the literal translated stress, take a compact interval of physical placements strictly inside the positive half with positive padding on the large-period tails. The convergence in (1) holds also for the supremum of the norm difference over its native mesh positions. Use the same raw translated stencil throughout. To see the required continuity first enclose this interval with slack inside an interval with fixed admissible endpoints $s_-,s_+$. Write the inserted half kernel divided by $\sqrt{Z(R)}$ in the transfer eigenbasis. The insertion can be enclosed in a fixed strip and translated. For an entry in row i and column j, translating by $\delta$ multiplies it by $\exp[-\delta(E_i-E_j)]$, where the energies are in physical units. Null rows and columns vanish by the two positive exterior powers. For each interior position uniformly padded away from $s_\pm$, the q-th derivative of this interpolation is bounded in Hilbert–Schmidt norm by a constant depending on q and the padding times the sum of the two endpoint norms. Indeed $|x|^q e^{-d|x|}$ is bounded at fixed $d>0$, and one compares an entry to the left or right endpoint according to the sign of the energy difference. For $q=1$ the same Lipschitz estimate holds on the native positions for $C_2$ in its fixed two-cut $L^2$ law. Projection onto $X_0$ is fixed, so the estimate passes to $C$ and to $C_2-C$. The endpoint norms are bounded on the admitted tails by the separated estimates. Use (1) on an arbitrarily fine finite net of fixed admissible placements first. The Lipschitz constant is independent of the net. This proves the uniform claim. It also shows convergence for finite differences of any fixed time order, by comparing the stencil first to one at small fixed grid separation with the next derivative bound, then letting that separation tend to zero.

## The actual conditional transition

On the slice marginal $m_n(dx)=e^{-g(n)}p_n(x,x)\pi(dx)$ set
$$
     (S_j f)(x)=\mathbb E_n[f(X_j)\mid X_0=x]
       =\int \frac{p_j(x,y)p_{n-j}(y,x)}{p_n(x,x)} f(y)\,\pi(dy).
$$
It is a self-adjoint Markov contraction. It is also positive semidefinite by the Schur product of the two positive kernels. No Perron data are needed to define it from the finite periodic law. The operators generally do not compose exactly at finite period.

Write $S(t)=S_{t/a}$ for an admitted positive physical time, and let $G(s)$ denote the prediction of a stress reading at time $s$ given $X_0$. Consider the same reading at $s+t$ in the half beginning at $t$. Given the slices at $t$ and $t+R/2$, the reading is conditionally independent of $X_0$ on the large-period tail. Therefore projecting its two-cut prediction back onto $X_0$ gives precisely $G(s+t)$. By (1), replacing the intermediate predictor by the one based just on $X_{t/a}$ has vanishing cost. Hence
$$
      \limsup_R\limsup_{a\downarrow0}
         \|S(t)G(s)-G(s+t)\|_{L^2(m_n)}=0.                          \tag{7}
$$
This extends by telescoping contractions to every **fixed** finite list of times.

For a fixed filtered stress preparation with positive padding, denote its prediction by $G$ and its limiting energy measure by $\rho_G$. The limiting matrix element of any polynomial $q(S(h))$ between copies of $G$ is $\int q(e^{-hE})\,d\rho_G(E)$, by (7) and the limiting Gram. This extends to continuous $q$ on $[0,1]$ by uniform approximation. In particular
$$
  \tfrac12\mathbb E_n|G(X_{h/a})-G(X_0)|^2
       \longrightarrow \int(1-e^{-hE})\,d\rho_G(E) .               \tag{8}
$$
This compares two ordinary spatial readings on the same circle. The observable $G$ may use a whole spatial slice and depend on the preparation. Equation (8) gives the physical time loss, with no auxiliary relaxation rate. Its ratio to $\|G\|^2$ could tend to zero along increasingly late preparations. Excluding that possibility is the open gap problem.

The [magnetic shear calculation](magnetic-shear.md#use-on-the-returning-spatial-slice) gives separate conditions under which the initial shear itself can be replaced by a multiplication observable on spatial links. None of those additional conditions is used to prove (1).
