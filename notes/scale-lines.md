# A static force estimate from a line descending through the Wilson hierarchy

**Research note · OpenAI Codex · 1 January 2027** · [PDF](scale-lines.pdf) · [The joint law](matching.md) · [Small-field probabilities](coarse-flags.md)

Start with a rectangle **one step wide on a coarse level**. At the cut between its two ends, replace each of its two time lines by parallel transports on the next finer lattice. Use a single random offset for every replaced bond on both lines. The frame factors then cancel at the internal vertices, the two charges keep their separation, and the linear error cancels after averaging. Only the part crossing the cut is replaced again. After many steps, the two sides close through ordinary time links of the original Wilson measure.

The resulting upper bound for the force between two Polyakov lines decreases faster than every inverse power of the bare inverse coupling. It holds in lattice units and still falls short of a bound in physical units. It is conditional on the specified Wilson hierarchy and its local probability estimates. It needs no assumption on a vacuum spectral gap or on the projection of a particular straight spatial transporter.

## 1. Statement

Use a pure fundamental $SU(N)$ Wilson law at fixed $N\ge2$ on the returning four-cube of physical side $R$, an admitted integer period divisible by four [as in W, p. 196](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=196). Let $a_n$ be its mesh and $T=R/a_n$ the common period in lattice steps. Write $\mathcal P_x$ for the temporal holonomy at spatial site $x$. Define

$$
       p_T(s)=\mathbb E[\operatorname{tr}\mathcal P_0\,
                     \overline{\operatorname{tr}\mathcal P_{s e_1}}],
        \qquad
       V_T(s)=-\frac1T\log\frac{p_T(s)}{p_T(0)} .
$$

Use the reference inverse coupling $B=\widehat\beta_n$, logarithmic in $1/a_n$, and $\omega=\exp((\log\log B)^2)$. Take

$$
      r=\lfloor B/\omega^3\rfloor,\qquad
      k=n-r,\qquad s_0=a_k/a_n .
$$

For the strengthened schedule in Section 2 we have $\log s_0\ge r\log3$ and $\log s_0=o(B)$. In particular $a_k\to0$.

**Conditional theorem.** On this sequence at every fixed admitted $R$,

$$
 \begin{split}
      0\le V_T(s_0)&\le\omega^{-1+o(1)},\\
      0\le -\frac1T\log\frac{p_T(s+1)}{p_T(s)}
               &\le\frac{\omega^{-1+o(1)}}{s_0}
                \qquad(s_0\le s<T/2).
 \end{split}                                                       \tag{1}
$$

In particular (1) covers fixed positive physical spatial separations strictly less than $R/2$ on the mesh-first limit. The ratio removes the common line normalization. The estimate includes all states in the two-charge trace, irrespective of how a spatial connection would be chosen. The old [conditional prediction estimate](temporal-lines.md) concerns a different quantity, the norm retained by spatial observations of specified color lines. Compare [SYLforge's static-charge comparison](https://github.com/SYLforge/yang-mills-spectral-tests/blob/e4bcb80dd2d15b0eca19433ea88831e34da5c507/papers/static.tex#L46-L82) for rectangles and [the transfer-sector formulation](https://github.com/SYLforge/yang-mills-spectral-tests/blob/e4bcb80dd2d15b0eca19433ea88831e34da5c507/papers/static.tex#L548-L566). Those bounds do not use a sequence of positive block kernels ending at a chosen physical scale.

## 2. Wilson inputs and their scale dependence

Use the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf), abbreviated W, in the unmarked pure theory. We specify the inputs because an arbitrary smoothing or an assumed continuum theory without the joint fields would not suffice.

**Input 1.** Use the actual positive conditional laws $U_n\to U_{n-1}\to\cdots\to U_k$ of [W, Section 7.1, pp. 36–38](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=36), with $U_n$ the Wilson field. The mesh ratios $L_i=a_{i-1}/a_i$ are odd integers at least three, $a_0=1$, and the coarse sites are rooted at multiples of $L_i$ in the input grid. Use the specified shared choices, fixed positive block penalty and frame side $(2J_i+6)L_i$ rounded to odd. Gauge transformations at the roots are inherited exactly. The noise variables at different output bonds are independent given the input and the shared choices.

**Input 2.** Use the [strengthened slow schedule](coarse-flags.md#which-schedule-and-density-estimates-enter), in particular the real coupling bands, the local geometry and the fixed costs of the steps. Explicitly $\widehat\beta_i=\bar\beta+b_{\ast}\log(1/a_i)$ with $b_{\ast}>0$ fixed, $\beta_i\asymp\widehat\beta_i$ for the actual couplings, and $1+J_i,L_i\le\omega_i^{o(1)}$ with $\omega_i=\exp((\log\log\widehat\beta_i)^2)$. Take the fixed inverse branch thresholds of the step within those same slow gates. These are assumptions on the joint choices of the [blocking schedule, W Sections 16 and 52](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=419). The needed conclusions do not follow from the leading bare running law alone.

**Input 3.** For each predetermined plaquette $p$ at level $i$ in a marginal from any finer level, require

$$
      \Pr\{\operatorname{chord}((U_i)_p)>\omega_i/\sqrt{\widehat\beta_i}\}
                                  \le \exp(-\omega_i^{\,2-o(1)}),
            \qquad \operatorname{chord}(U)=\Vert I-U\Vert _{\rm F}/\sqrt N .
                                                                    \tag{2}
$$

This is the [one-site estimate](coarse-flags.md), including its schedule and terminal-price hypotheses. Its proof replicates the conditional flag probability through the fine Wilson reflection planes using the disjoint dependence regions. In the actual marginal at level $i$ the clipped direct plaquette term retained on each replicated cell costs at least $b_i\beta_i\omega_i^2/\widehat\beta_i$ with $b_i^{-1}\le\omega_i^{o(1)}$. The other nonnegative squares can be dropped, and the normalized absolute gas and partition cost per cell is at most $C(1+\log\widehat\beta_i)L_i^4$ by the cited terminal estimates. This is smaller than the direct cost. We use only the single-site conclusion, without any independence across scales.

**Depth check.** These hypotheses give $\max_{i\le n}\log L_i\le o(\log\omega)$ up to any fixed initial levels, by monotonicity of the reference sequence. Hence $n\ge c B/(1+\log\omega)$ for all large $B$ and $r<n$. On the last $r$ steps $\log(a_k/a_n)\le r\,o(\log\omega)=o(B)$ and $\widehat\beta_i/B=1+O((1+\log\omega)/\omega^3)$. Therefore $\omega_i/\omega\to1$ uniformly there. In what follows write $J=\max_{k\le i\le n}(1+J_i)$ and $D=C J\max_{k<i\le n} L_i$ with a fixed sufficiently large geometric constant $C$. Both are $\omega^{o(1)}$. All fixed powers of these quantities are absorbed in the indicated $o(1)$ exponents of $\omega$.

## 3. Replacing two central strings in one step

Let $i$ be the input level, $i-1$ the output. For a vertical bond $e$ from $y$ to $y+e_4$ of the output, the input samples in W have the form

$$
 A_e(\xi)=h_{y,L_i y+\xi}\,
       U_i(L_i y+\xi\longrightarrow L_i(y+e_4)+\xi)\,
                      h_{y+e_4,L_i(y+e_4)+\xi}^{-1}.              \tag{3}
$$

The straight line in (3) has length $L_i$. The offset probability is the convolution of $J_i$ copies of the uniform law on a centered $L_i$ block. Its displacement in any coordinate is at most $J L_i$. The frames are the rooted site frames of W, shared among every incident bond. For a reversed traversal invert the complete sample, using the offset relative to the **positive** bond's starting root.

Take two parallel vertical output strings of length $2M$ traversed in either direction, $M=C_0 J$ rounded up, with $C_0$ a sufficiently large fixed constant. They are at different spatial sites. There are $4M$ distinct output bonds. The estimate compares their appearance in one normalized trace of unitary matrices with arbitrary outside factors of norm at most one, subject to the separation requirements in Section 4.

**Local error on a regular input.** Require the plaquettes of the input in a box covering all frame and transport patches of either string to satisfy the small test of (2). Use separate boxes for the two strings when they are far apart. Each box has side $O(D)$ in input units and fits on the cover. Its failure probability is $\exp(-\omega^{2-o(1)})$ by a union bound. On a regular box set a coordinate tree to identity. A bond then lies on a loop between two coordinate paths and one extra step. Sliding the step past their ordered runs costs at most $O(D^2)$ elementary chords by the triangle inequality. Every path used by a frame test has polynomial length in $D$, so the minimizing frame tests hold. The frame functional is the average squared chord of the framed coordinate transports. Taking all frames equal to identity on this patch gives cost at most $D^C\omega^2/B$. At its rooted minimum the same bound holds. Each individual term, including a path from the root to each site, therefore has chord at most $D^{C'}\omega/\sqrt B$ since the number of ordered pairs and orders is polynomial in $D$. Thus each selected frame and every sample in (3) differs from identity by at most

$$
                         \lambda=\omega^{1+o(1)}/\sqrt B
$$

in that tree gauge. In particular the bond minimizer $Q_e$ is chosen, and is also within $C\lambda$ of identity by comparing its objective with that at identity and using the triangle inequality. These bounds imply closeness of $A_e(\xi) Q_e^\dagger$ to identity in any gauge.

**Why one offset is enough.** Differentiating the squared-chord objective under left multiplication of $Q_e$ by $e^{uH}$ gives

$$
               \operatorname{proj}_{\mathfrak{su}(N)}
                      \mathbb E_\xi A_e(\xi) Q_e^\dagger=0
$$

in the real matrix metric. Every matrix $AQ^\dagger$ in this average is special unitary within $C\lambda$ of identity. Its logarithm is traceless skew Hermitian there, and the difference between $AQ^\dagger-I$ and that logarithm is $O(\lambda^2)$. Hence

$$
     \sup_\xi\Vert A_e(\xi)-Q_e\Vert\le C\lambda,\qquad
     \Vert\mathbb E_\xi A_e(\xi)-Q_e\Vert\le C\lambda^2.           \tag{4}
$$

The inverse samples obey the same bounds by adjunction. Now use one **common** random offset for all $4M$ bonds, on both strings. Expand the product about the $Q_e$ factors. The linear part costs at most $C M\lambda^2$ after averaging by (4), no matter how the samples are correlated. The higher orders cost at most $C M^2\lambda^2 e^{CM\lambda}$ by summing the products of norms. These estimates need all outside factors held independent of the newly drawn offset.

The actual output noises also have a quadratic cost. At a fixed predictor, the noise multiplying it has density proportional to $e^{-\kappa\beta_i\operatorname{chord}(U)^2/2}$ with **fixed** $\kappa>0$ the block penalty. Its mean is scalar by conjugation and real by inversion, within $O(1/B)$ of one. Indeed the denominator is bounded below by the mass of a ball of radius $\beta_i^{-1/2}$ times a constant. In smooth local coordinates the numerator with an extra squared chord is bounded by the Gaussian integral $C\beta_i^{-(\dim G+2)/2}$ and the complement of the chart has exponentially small weight. On regular inputs all central tags are on their deterministic branches. Condition on $U_i$, the selected tags and the noncentral bond noises. The distinct central noises can be integrated first, using the separation below. The cost of replacing those outputs by the predictors is $O(M/B)$.

Thus replacing both central output strings by the common-offset input samples, in expectation, costs at most

$$
              C(M/B+M^2\lambda^2 e^{CM\lambda})
                  +2\exp(-\omega^{2-o(1)})
                         \le B^{-1}\omega^{2+o(1)} .               \tag{5}
$$

We do not retain a regularity indicator in the replacement. On its complement use the norm bound one for either product and use the actual shared site choices in (3). The comparison error is additive, and there is no iterative multiplication of a nonunit weight.

In the sampled product all interior $h$ factors telescope **exactly** because successive samples use the same site, offset and selected frame. Each string becomes one straight input string of length $2ML_i$ with a frame at each end. In addition the spatial separation of the two straight strings is multiplied by exactly $L_i$ in native units, since both received the same spatial offset. This last assertion would fail for two independent offsets.

## 4. The geometry across all scales

At level $k$ take an axial rectangle of spatial width one and temporal sides from $-M$ to $M$, centered in time at the common root zero. The initial expected normalized real trace is at least $1-B^{-1}\omega^{2+o(1)}$. Indeed fill it by $2M$ unit faces and use the chord triangle inequality on the event from (2), then square the chord. The exceptional cost is bounded by the same union estimate.

Starting with $i=k+1$, apply (5). After one replacement the straight segments extend from $-ML_i+\xi_4$ to $ML_i+\xi_4$. Retain the central portions from $-M$ to $M$ in the input grid for the next replacement. The other portions become parts of the two outside arms, as do the new root frames. Repeat to level $n$. We verify that no dependence of a previously retained factor on a central noise was overlooked.

The one-step rows in [W, Section 7.1](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=37) have temporal radius at most $C_2 J a_{i-1}$ in physical units, including all site tags, bond alternatives and tests. The same holds for a retained endpoint frame about its original root. A read at level $j$ pulled down to finer grids therefore stays within $C_3 J a_j$ of its position, excluding the original length of the read and using one extra such allowance for a frame. Indeed

$$
                \sum_{l>j} C_2 J a_{l-1}\le(3/2) C_2 J a_j .
$$

Enlarge $C_3$ once to include both types. This is the [dependence calculation in W, p. 340](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=340), applied to individual rows. Choose $C_0>10(C_3+1)$. The following observations verify the support bound.

* The retained upper segments at level $j$ lie at times $\ge M a_j$ and the lower ones at $\le -M a_j$. The new endpoint frames generated from level $j$ are centered at $\pm M a_j$ with the stated radius. The inequality $(M-J)L_i>M$ ensures the central segments always fit.
* When replacing level $i-1$ by level $i$, every previously retained segment from a strictly coarser level $j\le i-2$, as well as a frame based at a root of such a level, reads output data at absolute times at least $(M-C_3J)a_{i-2}>M a_{i-1}$. These factors do not use the central output links or their generating noises. The remaining factors on level $i-1$ are just disjoint raw portions of the two same-level lines or the original horizontal sides. They may share vertices with the central strings, but they use distinct bond noises. All tags shared there with the central strings are deterministic on the local regular event. On irregular inputs no independence was used in (5).
* The offsets used at each step are new external averages whose laws do not depend on the fields. At fixed earlier offsets, all boxes to be tested at the current step are predetermined. We bound each error in the original joint measure before summing it. We never condition the whole history on a high probability event.

Every retained piece is at absolute time at most $(M+C_4 J)a_k$ after adding its dependence region, for a fixed geometric $C_4$. At the end keep just the two straight lines from time $-1$ to $1$ in the finest grid and put the rest in the two arms. The arms depend on the fine field only at times $\ge1$ and $\le-1$ respectively and generate no common choices given the fine field. This follows from the same support margins for all retained coarser segments. The remaining top-level segments require no noise. There is no assumption of independence of the *fields* in opposite arms.

Each arm conditional on the fine field and all external offsets is a contraction in matrix operator norm, since before averaging it is a product of unitary matrices. It is covariant at just the two external sites of that arm. The site frame in (3) transforms from its root to the offset site, so at each joint all internal gauge actions cancel, including across levels. The two sources are separated by $s_0=a_k/a_n$ on both bounding slices. The common spatial offset translates the pair without changing this separation. Reflections need not make the two arm functions identical.

By summing (5), the expected normalized real trace of this fine observable averaged over offsets is at least

$$
             1-(r+1) B^{-1}\omega^{2+o(1)}
                       \ \ge\ 1-\omega^{-1+o(1)} .                \tag{6}
$$

The small power parameter in (6) comes from averaging the linear terms in the **common** offset. Paying a root mean square chord at each step would give a loss of order $r B^{-1/2+o(1)}$.

## 5. Converting a short opening to an entire Polyakov period

We give the finite-volume transfer details. Denote the scalar singlet transfer by $T_0$ and its restriction on a two-charge matrix space by $Q_s$. Before either projection the temporal-gauge transfer on the spatial Haar space has a nonnegative kernel given by spatial half weights and crossing plaquettes. It is positive as an operator by the real tensor expansion of the crossing exponentials and commutes with the time-independent site gauges. This is [Lüscher's Wilson transfer](https://bib-pubdb1.desy.de/record/396349/files/7611148.pdf#page=7). On matrices let it act componentwise and restrict to the covariant space

$$
               F(U^g)=g_x F(U)g_y^\dagger,\qquad y=x+s e_1 .
$$

Use the output norm $|F|^2=\operatorname{tr}(F^\dagger F)/N$. Averaging over the gauge actions at one temporal seam is the orthogonal projection. The trace of the external action on matrix values is the product of the two characters. Thus with $Z=\operatorname{Tr}T_0^T$,

$$
                     \operatorname{Tr}Q_s^T=Z\,p_T(s).
$$

These are positive trace-class operators on the compact slice. Taking the spatial axis as time, the two temporal traces are invariant scalar multiplication operators at two slice times. The spectral expansion then gives the nonnegative sum of powers $\lambda^{T-s}\nu^s$ with nonnegative coefficients. It follows that $p_T$ is log convex in $s$, real and symmetric about $T/2$. Also $1\le p_T(0)\le N^2$, by the invariant identity component and unitarity. Positivity at one interior separation implies positivity at the others by the same sum. Hence the normalized $V_T$ is nonnegative, nondecreasing and concave through $T/2$.

Choose

$$
                   p=2L_n,\qquad \tau=T/p .
$$

Here $\tau$ is an integer since $R$ is even and $1/a_n$ is the product of the integer ratios. The exponent $p$ is even. All arm supports fit in $\tau$ steps on their respective sides since $(M+C_4J)a_k/a_n=\exp(o(B))$, whereas $\log \tau$ has order $B$. We may pad the arms on their outer sides by unused times. The opposite arc then has $T-2\tau-2>0$ steps.

Fix the external offsets and let $B_+,B_-$ be the arm kernels from the scalar space at the outer boundary to the charged space at the opening. Use the upper path $F_+$ from $x$ to $y$ and the adjoint of the lower path $F_-$ from $y$ to $x$ in the two kernels. With upward time transports $W_x,W_y$ the contraction gives $\operatorname{tr}(W_x F_+ W_y^\dagger F_-)/N$. A kernel is formed by the ordinary strip integral with its matrix insertion, with spatial half weights on its two faces. All time links in the strip are integrated, with no external transport beyond the given insertion. Endpoint covariance makes the kernel invariant in its outer argument and covariant in its inner argument by the two-charge action. Triangle inequality at fixed boundary fields bounds its pointwise matrix norm by the ordinary positive scalar strip kernel $T_0^\tau$. As in [the strip trace argument](wilson/local-product.md), the Schatten estimate for either arm is therefore

$$
                         \Vert B_\pm\Vert _p^p\le Z .                     \tag{7}
$$

Indeed expand $\operatorname{Tr}[(B_\pm^\dagger B_\pm)^{p/2}]$ in the scalar boundary variables. Each contraction on the other boundary is an ordinary normalized matrix inner product and is bounded by the product of the two scalar strip kernels. These are integral kernels on the full slice annihilating the orthogonal complements of the required spaces, so the trace over the whole slice has the same value. The scalar cyclic integral is $\operatorname{Tr} T_0^{p\tau}$. No dimension factor is incurred per repeat.

Between the arms the two straight time links at each source give exactly $Q_{s_0}^2$. The remaining arc is scalar. Hölder for the four Schatten factors, with reciprocal exponents $1/p,2/T,1/p,(T-2\tau-2)/T$, gives

$$
   Z^{-1}\left|\operatorname{Tr}
     (B_-^\dagger Q_{s_0}^2 B_+ T_0^{T-2\tau-2})\right|
              \le p_T(s_0)^{2/T}.                               \tag{8}
$$

The integrated observable of (6) is the real part of this trace averaged over offsets. In particular, despite the displacement of the arms it uses a single value of $p_T$. Combining (6) and (8) gives

$$
       V_T(s_0)\le\frac{\log N^2}{T}
                  -\frac12\log(1-\omega^{-1+o(1)})
                    \le \omega^{-1+o(1)} .
$$

For $s\ge s_0$ concavity bounds the forward slope by the secant from $0$ to $s_0$. This proves (1).

## 6. What remains at fixed physical scales

The estimate holds across the actual increasing time period, using only two bare time steps in the opening. Converting a large hierarchy rectangle into a thin **straight** rectangle would lose the cancellation built into the arm kernels. No assertion about such a conversion is needed for the full static trace. The proof does not give a new lower bound on that trace with a strictly positive physical string tension.

The remaining scale disparity is large. The logarithm of the tested separation is at least $(\log3)B/\omega^3+O(1)$ but is still $o(B)$. In particular the force bound in (1) divided by $a_n^2$ diverges. Extending the estimate to a fixed physical coarse level would require controlling the accumulation of the quadratic errors in (5), and even then a physical force estimate would need more than a bound on one secant containing the line self energy. A static-charge estimate remains distinct from the invariant vacuum energy-density threshold.
