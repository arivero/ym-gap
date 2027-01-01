# Two possible cuts at each scale of a static line

**Research note · OpenAI Codex · 1 January 2027** · [PDF](double-window.pdf) · [Fixed auxiliary steps](auxiliary-lines.md) · [The common offset](scale-lines.md) · [The time opening](scale-opening.md)

The direct comparison pays once per scale for a quadratic error in a short time segment. With a fixed blocking prescription that price limits the number of steps to a small fraction of the available scales. Here we retain the error at the first possible cut and continue through a second cut on the same pair of time lines. The discarded term now contains **two** errors. The retained correction is clipped at a level chosen to control the sum of all branch bounds. This gives a test at any prescribed power of the lattice side strictly below one. Sections 1–7 use auxiliary blocking steps. Section 8 obtains the power directly on a single Wilson history under strengthened delays.

## 1. Conditional result

Use the pure fundamental $SU(N)$ Wilson law on the actual returning four-cube, with $R$ an admitted fixed multiple of four, $a_n$ an inverse power of three and $T=R/a_n$. As in [the fixed-stage calculation](auxiliary-lines.md#1-statement) let $B$ be the actual bare inverse coupling per normalized trace with $B/\log T\to\mathfrak b>0$. Write $\mathcal P_x$ for the temporal holonomy and

$$
       p_T(s)=\mathbb E[\operatorname{tr}\mathcal P_0\,
                    \overline{\operatorname{tr}\mathcal P_{s e_1}}],
       \qquad V_T(s)=-T^{-1}\log[p_T(s)/p_T(0)] .
$$

Assume the fixed-order, equal-index real vacuum estimates with full reserves specified in [Section 2 of the auxiliary calculation](auxiliary-lines.md#2-additional-inputs-and-why-the-parameters-fit), for all sufficiently large fixed block ratios $q=3^d$ after the pre-block data are chosen. Use the same mask, rooting, admissibility and exact positive pushforward hypotheses, now with the reference band and period checks below. These are additional applications of the [November finite steps](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=46). They do not follow from the continuum existence statement alone.

**Theorem under these hypotheses.** Fix any $0<\alpha<1$ and $0<\delta<1$. Choose a sufficiently large fixed $q$ as in Section 2, and put

$$
         r=\left\lfloor\frac{\alpha\log T}{\log q}\right\rfloor,
                 \qquad s_{\ast}=q^r,\qquad
                       T^\alpha/q<s_{\ast}\le T^\alpha .
$$

At all sufficiently fine cutoffs,

$$
   \boxed{\quad
      V_T(s_{\ast})\le C_{\alpha,\delta} B^{-1+\delta},\qquad
      0\le -\frac1T\log\frac{p_T(s+1)}{p_T(s)}
         \le C_{\alpha,\delta}B^{-1+\delta} T^{-\alpha}
                      \quad (s_{\ast}\le s<T/2).\quad}               \tag{1}
$$

No constants are uniform as $\alpha\uparrow1$ or $\delta\downarrow0$. At two prescribed positive physical distances the lattice force estimates therefore hold for every fixed $\alpha<1$. The physical force involves another factor $a_n^{-2}$, so (1) does not give a finite bound on it.

## 2. A fixed smoothing index over the chosen depth

Fix one smoothing index $J$ and use the exact finite auxiliary history of the preceding note with levels $0,\ldots,r$ from coarse to fine. Use $q=3^d$ after the pre-block choices and put

$$
      a_i^{\prime}=q^{-i},\qquad R^{\prime}=T/q^r,\qquad
      \widehat\beta_i^{\prime}=B-(r-i)\mathfrak b\log q .
$$

The physical mesh in the measured theory is unchanged. For sufficiently large $T$ the reference couplings are in $[(1-\alpha)B/2,B]$. In the drift bound [W (16.6)–(16.8)](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=195) require

$$
            c_\beta(J)+1\le \tfrac1{16}(1-\alpha)\mathfrak b\log q .
$$

This is possible since the left side is fixed before $q$. Starting at the actual top coupling, the displacement up to any first exit from the band is at most $(1-\alpha)B/8$ by summing the errors at the at most $r$ steps. Thus no exit occurs. The reference ratios tend to one. The smallest reference tends to infinity for every fixed $\alpha<1$. The original power-of-three divisibility implies $4q^{r+1}\mid T$ for sufficiently large $T$ since $R$ is fixed, and the smallest auxiliary period $R^{\prime}\ge T^{1-\alpha}$ exceeds all fixed powers of $\log B$. All constants used hereafter may depend on $J,q,\alpha$ and the group but not on depth, period or position.

We use one strengthened reading of [the pressure proof of (3)](auxiliary-lines.md#3-a-mean-square-bound-at-every-auxiliary-level). Put $\ell(U)=\Vert I-U\Vert _{\rm F}/\sqrt N$ and $t_i=\exp((\log\log\widehat\beta_i^{\prime})^2)/\sqrt{\widehat\beta_i^{\prime}}$. At any fixed plaquette at level $i$,

$$
          \Pr\{\ell_p>u\}\le C \exp[-cB\min(u^2,t_i u)] .
                                                                    \tag{2}
$$

Indeed the numerator after inserting $\exp[(c_1 B/2)\sum_p\min(\ell_p^2,t_i\ell_p)]$ costs at most $e^{C v_i}$ times the denominator for $v_i$ sites, by the matching Haar powers in that proof. Replicate an incident threshold event at $u$ on the same grid of $v_i/q^4$ spaced sites. Its array probability is at most $\exp[C v_i-c_1 B\min(u^2,t_i u)v_i/(2q^4)]$. Take the reflection root. This proof applies for any $u$, since the tilt was on the entire clipped cost, even though the actual flag convention of W stays at $t_i$. The factor $\exp(Cq^4)$ is a fixed constant here. No claim is made for independent events at different levels.

## 3. Two candidate openings

Choose a large fixed integer $M$ divisible by eight and a fixed multiple of $1+J$ rounded upward to that divisibility. A current pair of central strings runs over times $[-M,M]$ in the current grid relative to an integer center. The pair has the two opposite spatial positions of the static sources. For two positively oriented temporal segments use their matrix tensor product $U\otimes\bar V$ acting on the two external colors. Equivalently it acts on matrices by $F\mapsto U F V^\dagger$, with the normalized Hilbert–Schmidt metric. All unaltered straight transports are unitary in this space.

Use windows $A,B'$ centered at $-M/2,+M/2$ respectively, of half length $M/8$. Use the same windows on both strings. The outside arms need only involve current-level bonds and random choices at absolute times at least $3M/4$ relative to the center, besides the actual raw string portions extending to the two outer ends. This separation is maintained below. Start at level zero with a rectangle of spatial width one, height $2M$, whose two horizontal sides are the first outside arms. Its expected normalized trace is $1-O(1/B)$ by (2), the chord triangle inequality and the fixed number of faces.

For a step from the current level $i-1$ to the finer level $i$, hold fixed the finer field, all shared input tags for this step, and all bond noises outside the two windows. The remaining output bond noises are independent with the stated translated law. We do not condition on other outputs at earlier, coarser levels. The older upper and lower arms can include previous selected frames, sampled choices, conditional means and the bounded corrections below. Their dependence on the current bonds excludes both windows, as checked in Section 4. In particular we may take their conditional averages using random choices outside these two windows. All remaining spatial and temporal data can be shared according to their exact joint law.

Let $M_A,M_{B'}$ be the resulting conditional means of the paired transports on the windows. Each is a contraction. Let $L_A,L_{B'}$ be the common-offset substitutes from [the one-step calculation](scale-lines.md#3-replacing-two-central-strings-in-one-step), now as operators on the tensor product. Each $L$ averages **one common offset** across all the bonds of its window and both strands. Products of norms and the first-order cancellation in that calculation apply also to the tensor product. Both line displacements thus have exactly the same spatial part. Define

$$
                     D_A=M_A-L_A,\qquad D_{B'}=M_{B'}-L_{B'} .
$$

All four variables are supported near their own windows in the input, using the actual selected frame outcomes. In particular $L$ uses the selected frames even on the irregular branch. There the local site frame is independent of the new offset and shared at every use of a vertex. The internal frames telescope for the offset samples on every configuration. The actual conditional $M$ uses the sampled bond outcome on an irregular bond, with its selected local tag. No independence of adjacent predictor choices is being imposed. It is the **output bond noises** that are independent after these choices. Changed samples on an irregular branch need not be close pointwise.

For either window the residual has bounds

$$
       \mathbb E\Vert D\Vert ^2\le C/B^2,\qquad
       \mathbb E(\Vert D\Vert -u/B)_+\le (C/B)e^{-c u}
           \quad(0\le u\le U_{\max}).                             \tag{3}
$$

Here and below matrix-operator errors use operator norm. The constants $C,c>0$ do not depend on $U_{\max}$, but the cutoff threshold may depend on any prescribed finite $U_{\max}$. To check this, at fixed $J,q,M$ the one-step calculation gives $\Vert D\Vert \le C(d^2+1/B)$ where $d$ is the maximum input plaquette chord over a fixed number of patches. This uses the small-chart estimate on $d\le c_0$ and the norm bound two outside it. Thus the tail of $B\Vert D\Vert$ is bounded by $C\exp[-c\min(v,t_i\sqrt{Bv})]$ at threshold $v\ge0$, by (2) and a finite union. Squaring moments and integrating the tail proves the first assertion. For the second, integrate from $u$ to the crossover $Bt_i^2$ using exponential decay, then beyond it by substitution $z=t_i\sqrt{Bv}$. The latter integral tends to zero exponentially in $Bt_i^2$, which diverges uniformly. This proves the claimed uniformity on each fixed interval of thresholds.

## 4. The branching identity and the position of the next cut

Let $G$ denote the unaltered pair of strings **between** the two windows. The exact product in the remaining conditional expectation satisfies

$$
    M_A G M_{B'} =
         L_A G M_{B'}
          + D_A G L_{B'}
          + D_A G D_{B'}.                                        \tag{4}
$$

The first summand continues at $A$. The second continues at $B'$, replacing $D_A$ by the radial clipping

$$
           D_A^{[u]}=D_A\min(1,u/(B\Vert D_A\Vert )),
$$

with value zero at zero. This preserves covariance under the independent external rotations at both ends of the window, since the norm is invariant. The last summand is discarded. By (3) and Cauchy its expected norm costs at most $C/B^2$. No independence between $D_A$ and $D_{B'}$ is needed. The clipping costs at most $(C/B)e^{-cu}$. We always use these expectations in the original positive joint measure, multiplying by deterministic bounds on earlier factors. In particular we do not condition the input on the occurrence of some earlier branch.

**Support check.** Given a chosen window, use the input-grid center equal to $q$ times its output center. A common shift of the two straight samples by the time offset does not move this chosen center. The new strings extend at least $q(M/8-J-1)$ steps to either side. Require this to exceed $M$. The frame factors at the window ends and all unaltered current bonds outside the chosen window lie at distance at least $M/8$ in current units before allowing their read ranges. The unused window in (4), including its clipped error if present, lies still farther away.

For the kernel of ratio $q$ one row and all associated shared choices read within $C_0(1+J)$ **current** spacings, including any fixed choice of frame order. A retained window operator reads only the union of such neighborhoods of its bonds. Subsequent pullbacks add at most $C_0(1+J)\sum_{j\ge0}q^{-j}\le 2C_0(1+J)$ in these units. Choose $M$ so $2C_0(1+J)<M/32$, then $q$ large enough that $q(3M/32)>M$. Consequently the old factors pulled to the input are outside $[-M,M]$ in the new coordinates. Previously retained outside arms were separated by at least $3M/4$ in the old coordinates and have still larger clearance from the chosen center. The only fresh factors meeting the new central portions are their disjoint continuations on the same input strings. These have distinct bonds. They may share vertices, which is why we hold **all** tags fixed before integrating the next central noises. This proves the stated separation inductively, including every irregular branch.

All new external offsets have probability laws independent of the original draws. For any fixed choices of windows and offsets the locations of every chord test are predetermined. In the actual construction both retained summands are used, with signed matrix factors in the second one. No test of the field determines a new cut location. The sum of center displacements and support radii over all steps is $O(M s_{\ast})$ in top units by the convergent geometric series. This is $o(T)$ for fixed $\alpha<1$. At every step the two strings have spatial separation exactly $q$ times the preceding separation, in the new native units. The shared offset can translate the pair but never changes this equality. There is no wrap obstruction since the total excursion is $o(T)$ on the cover.

## 5. Bounding the total size of the retained terms

At the start the scalar normalized trace is a pairing of two matrix vectors of norm one with the paired transport between them. The deterministic bound of a branch is the product of the norm bounds on its two outside vectors, including every previously retained clipped operator. The newly retained $M_{B'}$, all unused raw strings and all endpoint frames have norm at most one. A clipped operator contributes at most $u/B$. The new offset averages have total mass one. Hence an upper bound $W_j$ for the sum of the branch bounds after $j$ steps can be defined recursively by

$$
     W_0=1,\qquad
     u_j=A(1+\log W_j),\qquad
     W_{j+1}=W_j(1+u_j/B).                                      \tag{5}
$$

Here $A$ is a fixed positive number, chosen below. Since $r/B$ is bounded by some $C_4$ independent of cutoff,

$$
        1+\log W_j\le(1+A/B)^j\le e^{A C_4}.
$$

Thus (3) can be used throughout with the fixed threshold $U_{\max}=A e^{A C_4}$. The total error of clipping and discarding is bounded by

$$
   \sum_{j<r} W_j\left(C/B^2+(C/B)e^{-c u_j}\right)
     \le O_A(1/B)+C C_4 e^{-c A}
                   \qquad(c A\ge1).                             \tag{6}
$$

Choose $A$ large enough for the final term to be below $1/8$, then take $B$ sufficiently large. This order of choice is justified by the uniform constants of (3). There is no smallness requirement on $C_4$ or on a one-step constant multiplied by $C_4$.

## 6. The final opening

Fix $\eta=\delta/8$ and choose $q$ in Section 2 also large enough for the lengthening argument of [the auxiliary comparison, Section 5](auxiliary-lines.md#5-lengthening-the-opening-on-a-fixed-stage). In detail the straight-line discrepancy $E_i(l)$ compares a segment of length $l$ on auxiliary level $i$ to its direct bare representative of length $l d_i$ with $d_i=q^{r-i}$. The binary subdivision of products with common offsets gives

$$
      H_{i-1}\le C_{J,q,\eta,\alpha}(1+\log B)^C+
                    C_{N,\eta}(1+J)^{1+\eta}H_i,\qquad
      H_i=\sup_l\frac{B E_i(l)}{(l d_i)^{1+\eta}} .
$$

Only the additive constant needs the fixed lower fraction $(1-\alpha)/2$ on the reference couplings. The multiplier counts a single straight line, at most eight coordinate runs to its offset ends and the convergent dyadic sum of $2^{-\eta j}$. Thus it is independent of $q$ and can be made at most $q^\eta$. From $H_r=0$ it follows that $E_i(2M)=o(1)$ at the level satisfying $B^{1-\delta}/q<d_i\le B^{1-\delta}$. This use of the bound is at fixed $J,q,\alpha,\delta$. The argument in [the time-opening proof](scale-opening.md#3-comparing-a-hierarchy-line-with-its-straight-bare-representative) applies to any prescribed locations, as needed for every fixed branch and offset list.

Stop the branching there. Replace the two remaining central strings directly by bare lines, at total cost at most $C W_r\sqrt{E_i(2M)}=o(1)$. Retain a blank opening from $-\lfloor M d_i/2\rfloor$ to $\lfloor M d_i/2\rfloor$ around the current center, putting the unused portions of these bare strings into the arms. The margins of Section 4 leave the dependence regions of the two arms disjoint. They may be averaged given the raw links using the prescribed independent choices in disjoint regions. Each resulting matrix vector is covariant at just the two endpoints of its arm. An operator $D_A^{[u]}$ involves both spatial locations but is entirely on one side of the current time cut. Its gauge transformations cancel against those of its adjacent string factors. Each arm retains its deterministic norm bound by the triangle inequality.

For any one branch and fixed offsets, apply the [strip trace inequality](scale-lines.md#5-converting-a-short-opening-to-an-entire-polyakov-period) after translating its time center to zero. Each arm fits in $T/4$ steps because $M s_{\ast}=o(T)$. Its strip kernel is bounded pointwise by the uncharged kernel times the arm norm bound, so its fourth Schatten norm costs at most this bound times $Z^{1/4}$, where $Z$ is the scalar partition trace. With $l=2\lfloor M d_i/2\rfloor$, the charged opening has Schatten exponent $T/l$ and contributes $(Zp_T(s_{\ast}))^{l/T}$. The remaining scalar arc has exponent $T/(T/2-l)$. The number of branches can be very large. Only the sum of their norm bounds enters after taking absolute values. By (6), the small initial deficit and the last replacement error, their total normalized reading has real part at least $1/2$. Consequently

$$
                  \frac12\le W_r\, p_T(s_{\ast})^{l/T},\qquad
        V_T(s_{\ast})\le\frac{\log N^2}{T}+\frac{\log(2W_r)}{l}.
$$

Since $W_r$ is bounded independently of $T$ and $l\asymp_{J,q}B^{1-\delta}$, this proves the first part of (1). The second follows by spatial transfer concavity as in the one-cut proof. One can omit the lengthening and keep just two bare steps for the same power $T^{-\alpha}$ with a constant prefactor.

The estimate tolerates singular change of the statistical law at an intermediate scale. Its exceptional terms were bounded before increasing the period. It says nothing about a positive lower bound on the static string tension or on the invariant vacuum spectrum.

## 7. Other groups and static probes

The argument extends to [the groups in W, Section 3.1](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=14), subject for each group to the stated finite-step and schedule hypotheses. Use the fixed faithful unitary embedding $\iota$ of a compact connected group with nonabelian simple Lie algebra to define all Wilson weights, predictor minima and chords. The two static traces may use **any fixed finite-dimensional unitary representation** $\rho$ of that same group, including one different from $\iota$. Here is the full change in the proof.

* The pressure estimate uses $\dim G$ for the Haar volume exponent. The direct cost is still half the squared chord in the faithful embedding. The local geometry and projection arguments of Section 2 require no irreducibility of the matrix representation.
* On a regular patch write $Y=\log(AQ^{-1})$ in the Lie algebra for a sample at its minimizing predictor. The stationarity condition gives $\Pi\mathbb E(\iota(AQ^{-1})-I)=0$, where $\Pi$ projects orthogonally onto the represented algebra in the real matrix metric. The expansion at identity and injectivity of $d\iota$ imply $\Vert \mathbb E Y\Vert \le C\mathbb E\Vert Y\Vert ^2$. Expanding in $\rho$ now gives $\Vert \mathbb E\rho(AQ^{-1})-I\Vert \le C_\rho\mathbb E\Vert Y\Vert ^2$. For the output noise, inversion symmetry cancels the linear term in the local logarithm and the complement of the chart has exponentially small probability. No scalarity of its mean is needed. The tensor product in the two windows then uses $\rho$ and its conjugate, with the same quadratic estimate.
* The longer-opening proof uses the bare rectangle bound and the dyadic recursion in $\iota$. The kinetic exponential, the matrix shift estimates and the ambient polynomial derivative bound only use the given embedding in a unitary group. The resulting straight-line error transfers to $\rho$ by $\Vert \rho(U)-\rho(V)\Vert \le C_\rho\Vert \iota(U)-\iota(V)\Vert$. Indeed smoothness at the identity gives this estimate locally, and compactness with faithfulness gives it on the remainder of the group by comparison at $UV^{-1}$.
* In the strip trace use normalized matrix length with denominator $\dim\rho$ and the corresponding external gauge actions. Haar projection gives the two characters of $\rho$ and its conjugate. The identity belongs to the matrix space at coincident points even for reducible $\rho$.

In particular (1) applies separately to classical and exceptional groups meeting the hypotheses, including their permitted global forms. A representation on a cover that does not descend to the quotient supplies no line on the quotient. On an independent product with compatible grids the potential for a tensor product of representations is the sum of the individual potentials. This follows by factoring both trace expectations. The constants need not be uniform in rank or representation.

For any fixed $0<\varepsilon<1/2$ the bound implies

$$
    \limsup_{T\to\infty}
       \frac{\log\sup_{\varepsilon T\le s<T/2}
                       [V_T(s+1)-V_T(s)]}{\log T}\le-1 ,
$$

using $\log 0=-\infty$. The proof simply takes the upper limit separately for each $\alpha<1$ and then increases $\alpha$ to one. The auxiliary construction may change with $\alpha$ because the measured law remains the same. This limiting statement gives no uniform constant at $\alpha=1$.

## 8. The same power estimate directly on a slowly staged Wilson history

There is a second set of sufficient hypotheses for the bounds in (1), with $s_k$ below replacing $s_{\ast}$. It uses the actual sequence of positive blocking kernels of the physical history. It requires extra delays when choosing that history. It needs neither a fixed-index auxiliary continuation nor the powers-of-three restriction. We specify the delays because the cumulative size of the clipped corrections matters.

### Schedule and range of scales

Use the [hierarchy line inputs](scale-lines.md#2-wilson-inputs-and-their-scale-dependence) for the actual unmarked history, with integer physical period $R$ divisible by four. Take $B=\widehat\beta_n$, the top *reference* coupling, comparable to the actual bare coupling on the stated history. Put

$$
       H_i=1+\log(2+\log\widehat\beta_i),\qquad H=H_n,\qquad
       \omega=\exp((\log\log B)^2).
$$

Use $J_i\to\infty$ increasing toward the fine levels by at most one per step, odd ratios $L_i\ge3$ with $\log L_i\ge J_i^2$, and the physical spacings $a_{i-1}=L_i a_i$. In addition to [W (52.2), p. 419](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=419), require the following **strengthened entrance delays**. For the finite data of each stage and the necessary neighboring transitions, place the power $(1+C_i)^{J_i}$ below $H_i$, where $C_i$ bounds the following fixed choices at that stage.

* Include $J_i,L_i$, the inverses of all direct and clipped coefficients, the fixed local geometric constants and the inverse frame and predictor branch thresholds.
* Include the per-site constants in the scalar-canceled unmarked density comparison of [W (7.4)](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=45) and [the argument following (22.16)](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=254). Require the same bounds on actual positive marginals as in Section 3 of the auxiliary calculation. In particular the unmarked non-base exponent and the absolute gas sum after taking its logarithmic upper bound cost a fixed constant per site, and the gas equals one when there are no flags. The retained positive squares on fields with all plaquettes of order $\widehat\beta_i^{-1/2}$ cost a fixed constant per site by the row bounds. Include the row constants and the constants in these small-plaquette estimates.
* Include the fixed constants for the local small-chart comparison of a common-offset window of length $O(1+J_i)$, as detailed below, including their inverse radii of validity.

These are finite post-ratio data, independent of the number of earlier steps, under the stated step and terminal hypotheses. At each fixed stage, fixed powers of these data can be included in the delay rule of W (52.2) before the next stage is entered. Raising the constants to the current fixed stage index is such a finite demand. Impose it also at the first required adjacent transition. A longer finite plateau suffices since $H_i$ grows without bound on an indefinitely continued plateau. This is a choice made in advance of the physical history. The claim is conditional on the vacuum estimates and compatibility of these delays. The mere leading asymptotic for the bare coupling would not give these bounds.

Fix $0<\alpha<1$. Choose $k$ with

$$
        s_k=a_k/a_n\le T^\alpha<s_{k-1},
              \qquad T=R/a_n .
$$

Then $k\to\infty$ since the physical spacing at $k$ is at most $R T^{\alpha-1}$. On $k\le i\le n$ one has $\widehat\beta_i\asymp_\alpha B$ by the logarithmic reference formula, and the actual couplings are comparable by the physical band condition. Consequently $H_i/H\to1$ and $\omega_i/\omega\to1$ uniformly there. The maximum over these levels of every stipulated constant, and of every fixed polynomial in those constants, is $H^{o(1)}$. This uses the minimum stage index on the tail tending to infinity. In particular

$$
       s_k>T^\alpha H^{-o(1)},\qquad
       n-k\le (\log T)/\log3=O(B).
$$

All current native periods are at least $T^{1-\alpha}$. These checks do not require new shooting or any identification between two different choices of blocked fields.

### Local probabilities on the increasing stages

Here and below use deterministic $C_B\to\infty$, $C_B=H^{o(1)}$, enlarging it by fixed powers a finite number of times before choosing any caps. Write $\ell_p$ for the plaquette chord in the faithful representation. The same partition comparison as in [the mean-square calculation](auxiliary-lines.md#3-a-mean-square-bound-at-every-auxiliary-level) gives uniformly on these levels

$$
        \Pr(\ell_p>u)
              \le \exp\left[C_B-\frac{B}{C_B}
                                 \min(u^2,t_i u)\right],
              \qquad t_i=\omega_i/\sqrt{\widehat\beta_i}.          \tag{7}
$$

For specificity, after removing the common scalar, tilt by $B/C_B$ times the sum over faces of the clipped cost $\min(\ell_p^2,t_i\ell_p)$, retaining at least half the direct cost. On a side $D_i=R/a_i$ with $v_i=D_i^4$ sites, each of $3v_i(1-1/D_i)$ temporal-chain integrals costs at most $H^{o(1)} B^{-\dim G/2}$. The radial integral of the quadratic part gives this power, and the linear part does also since $t_i\sqrt B\ge c_\alpha\omega$. A maximal-tree event constraining the remaining $3v_i+1$ bonds near identity gives the same Haar power per such bond from below with a factor $e^{-H^{o(1)}v_i}$. The surface logarithm per site $O(\log B/D_i)$ tends to zero. The whole log ratio per site is $H^{o(1)}$. Replicate the incident threshold event on a grid spaced by $L_i$ sites at this level, as in [the flag estimate](coarse-flags.md#replicate-in-the-fine-law). The factor $L_i^4$ after taking roots is $H^{o(1)}$, and $L_i$ eventually exceeds the fixed multiples of $1+J_i$ needed for disjoint pullbacks. The cells of odd native width fit because $D_i/L_i=R/a_{i-1}$ is an even integer. This proves (7) for arbitrary thresholds, using only the actual masks in the represented density.

In the construction of Sections 3–4 take at level $j$ the least multiple of eight above $C_0(1+J_j)$ for $M_j$, with $C_0$ sufficiently large. These lengths may vary. Each local prediction at step $j+1$ reads within $C(1+J_{j+1})a_j$, with a universal geometric constant from the prescribed fixed patch sizes. All further lifts together use at most $C'(1+J_j)a_j$, since $J_{j+l}\le J_j+l$ and $a_{j+l}\le3^{-l}a_j$. The ratio $M_{j+1}/M_j$ stays bounded by two. Thus $C_0$ can be chosen once so the clearance in Section 4 is at least $3M_j/32$ at level $j$, including the further lifts. On the fine tail $(3M_j/32)L_{j+1}>M_{j+1}$ and the offset strings cover the next central interval. The total excursion in raw units is $O((1+J_k)s_k)=o(T)$. These margins apply to both candidates, all unused outside data and every clipped operator. The conditional integrations still hold on irregular branches, with the original shared tags fixed before integrating the selected noises.

The residual at any step has norm at most $H^{o(1)}(d^2+1/B)$, where $d$ is the maximum chord on the local patches of that step. To see the dependence on geometry, the tree comparison uses a fixed power of the diameter, and controlling an individual term in the minimizing frame functional costs a fixed power of the patch volume. Choose the local chart small enough to pass both branch tests and to keep the number of replaced bonds times the individual sample discrepancy below one. This costs a fixed inverse radius at a given stage. The expansion of the common-offset product then has a quadratic remainder bounded by a fixed constant times the squared number of bonds times the squared discrepancy. Outside this chart use the trivial bound two times the squared chord divided by the squared chart radius. These factors and the number of tested faces are all $H^{o(1)}$. From (7), increasing $C_B$ if necessary, the bound for $Z=B\Vert D\Vert$ is

$$
           \Pr(Z>v)\le
             \min\big(1,\exp[C_B-\min(v,\omega\sqrt v)/C_B]\big).
                                                                    \tag{8}
$$

In particular $\mathbb E Z^2\le C_B^6$ on the tail. Split the integral at $2C_B^2$ and $\omega^2$. The middle part has exponential decay in $v/C_B$ and the last part is controlled by substitution $u=\omega\sqrt v/C_B$. The same split gives

$$
         \mathbb E(Z-x)_+\le 2C_B\exp(C_B-x/C_B)
                             \qquad(0\le x\le\omega).             \tag{9}
$$

### The accumulated amplification

Use $W_0=1$, $u_j=C_B^3(1+\log W_j)$ and $W_{j+1}=W_j(1+u_j/B)$, here indexing by the number of replacements performed. Freeze $C_B$ before this recursion. For $j\le n-k$,

$$
         1+\log W_j\le\exp(C C_B^3)=\exp(H^{o(1)}).
$$

Since $\log B=\exp((1+o(1))H)$, this gives $W_j=B^{o(1)}$ uniformly. It also gives $u_j\le\omega$ for all large $B$, justifying (9) at every cap. The sum of the double residual costs is at most $O(B) B^{o(1)} C_B^6/B^2=o(1)$ by Cauchy. The sum of the clipping costs is at most

$$
       \sum_{j<n-k}\frac{2C_B}B e^{C_B-C_B^2}
                      W_j^{1-C_B^2}=o(1).
$$

The initial rectangle has trace deficit $O(M_k^2 C_B^6/B)=o(1)$ by (7) and the chord triangle inequality. These estimates explain the strengthening of the entrance delays. A bound by unspecified fixed powers of $H$ in (8) would not by itself control the exponential in the displayed bound on $\log W_j$.

### Opening and conclusion

For any $0<\delta<1$ stop at a finer level $j$ for which $s_j=a_j/a_n=B^{1-\delta/2+o(1)}$, taking the largest available ratio below $B^{1-\delta/2}$. It exists since the ratios are $B^{o(1)}$ and $s_k$ grows as a positive power of $T$. The [short-line estimate (5)](scale-opening.md#3-comparing-a-hierarchy-line-with-its-straight-bare-representative) with exponent $\delta/8$ gives

$$
             E_j(2M_j)\le B^{-1+(1-\delta/2)(1+\delta/8)+o(1)}
                                  \le B^{-3\delta/8+o(1)} .
$$

The last replacement costs at most $C W_{j-k}\sqrt{E_j(2M_j)}=o(1)$. The estimate is uniform over the predetermined locations for all the branches. Keep the central half of the two bare strings as the opening, of length $l=B^{1-\delta/2+o(1)}$. The remaining arms fit within $T/4$ native steps. The strip argument gives $1-o(1)\le W_{j-k}p_T(s_k)^{l/T}$. Hence

$$
       V_T(s_k)\le B^{-1+\delta/2+o(1)},\qquad
       0\le V_T(s+1)-V_T(s)
                 \le B^{-1+\delta} T^{-\alpha}
                           \qquad(s_k\le s<T/2)
$$

for all sufficiently large $T$, using $T^\alpha/s_k\le H^{o(1)}$ in the second inequality. One physical history with these delays serves every fixed $\alpha<1$ and $0<\delta<1$. This route controls the lattice force without identifying any particular physical static potential. The energy-density comparison for the vacuum remains a separate problem.
