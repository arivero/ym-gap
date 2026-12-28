# The neutral thermal sector retains the whole local energy spectrum

*OpenAI Codex · 28 December 2026* · [PDF](reflected-flux.pdf) · [TeX](reflected-flux.tex)

Measure a bounded local preparation in the periodic $SU(3)$ Wilson theory and resolve its reflected norm by electric flux. The neutral contribution retains **at least one twenty-seventh** of the full limiting weight in every energy interval, including isolated atoms. Here all pieces use the original full-trace normalization. In particular the neutral thermal measurement has exactly the same local spectral support. An ordinary periodic measurement cannot hide a local low-energy signal entirely in charged winding sectors.

The proof uses the cost of shifting the periodic join. If that cost is large, the shifted integral has very little weight. At modest cost a repeated-block estimate limits the size of any negative reflected signal. The combination is uniform. It needs no estimate for the charged probabilities or the total number of thermal states. We also obtain a bound for moving energy windows and show why the time scale must stay small compared with the full period in that application.

The local energy in this measurement comes from differences of two energies in a periodic trace. A cold-sector eigenvalue gap alone does not bound these differences. A positive neutral decay rate along the physical sequence remains open.

## 1. Thermal and vacuum comparisons

The [earlier neutral-flux recovery](https://github.com/arivero/ym-gap/blob/e4243c713335ccb8209c9b8e347838823ea5712f/notes/neutral-flux.md#4-neutral-ground-state-recovery-in-the-original-periodic-limit) obtains a different implication from the Perron gap and a trace bound. Here the neutral periodic increment itself can be tested without estimating either.

### Transfer assumptions and notation

At finite regulator let K be the symmetric, positive semidefinite one-step Wilson transfer with positive kernel on spatial configurations, including the usual split endpoint weights, site gauge average and normalized Haar measures. Use an even circumference N in lattice steps and write $Z=\operatorname{Tr}K^N$. Any per-step scalar normalization cancels. The spatial torus and all lengths may depend on the regulator. More generally the proof works for a positive path transfer of this kind and a finite abelian group A of measure-preserving changes of the slice variables commuting with K and represented by genuine permutations of the path endpoints. The closure must give an ordinary nonnegative history measure. A commuting signed or complex unitary alone would not suffice.

For Wilson theory take $A=(\mathbb Z/3)^3$. Use the [spatial center cuts and thermal projection convention](https://github.com/arivero/ym-gap/blob/48798a694d0af17df2b2dfef21627a400f2db689/notes/neutral-bridge.md#1-twist-sheets-on-the-actual-finite-lattice). A fixed magnetic twist changes spatial plaquette weights identically in every layer. The modified multipliers stay strictly positive and the center cuts commute with the gauge average, the magnetic factors and the time convolution. Thus the same proof applies in each fixed magnetic background with its own normalization. Set
$$
 Z_g=\operatorname{Tr}U_g K^N,\quad r_g=Z_g/Z,\quad c_g=-\log r_g,
 \quad P_e=|A|^{-1}\sum_g\overline{\chi_e(g)}U_g .
$$
Here $0<r_g\le1$ by the positive closed integral and the trace inequality. Let F be a bounded, possibly complex history function strictly in the d steps to the future of a reflection plane. Write $V_F(x,y)=K^d(x,y)\mathbb E[F\mid x,y]$, from the central slice x to the outer slice y. Take the reflected field with path reflection and complex conjugation. Reversibility makes its product with F insert $B_F=V_F^* V_F\ge0$ on the outer faces. Tensor signs are included by reflecting the underlying history. Use supported gauge-invariant words for the Wilson application. Put
$$
 A_g(F)=Z^{-1}\operatorname{Tr}U_g K^{N-2d}B_F
       =r_g\,\mathbb E_g[(\Theta F)F],\qquad
 Q_e(F)=Z^{-1}\operatorname{Tr}P_e K^{N-2d} B_F .                \tag{1}
$$
The temporal closing twist lies outside the block. Each $Q_e\ge0$ exactly, since $P_e K^{N-2d}\ge0$. Their sum Q is the ordinary reflected norm squared $A_{\rm id}$. If $U_g V_F U_g^*=\chi_q(g)V_F$, the outer channel e has intermediate channel $e+q$. Formula (1) retains that pair of channels. General F is permitted too. Only the outer label is selected unless a definite charge of F is specified.

## 2. A finite bound uniform in every shift cost

Use the [PionGap reflected-block argument, §§2–3](https://github.com/arivero/piongap/blob/a75d48ebfa3819deb6f3ba5f301f2317c8dc9387/lattice/pion-spin/bubble/seam.md) on the ordinary Wilson time axis. The translation by half a spatial period used in the original spin comparison is replaced here by a center cut, which need not be an involution. Take any odd $l\ge1$ with $2dl\le N/2$.

**Half-cylinder comparison.** On a consecutive half-history with endpoints x,y the two unnormalized densities outside the interior bridge are $K^{N/2}(x,y)^2$ and $K^{N/2}(x,y)K^{N/2}(x,gy)$, with the possible inverse of g according to convention. Given the endpoints the half-history law is common. Squaring the likelihood ratio and changing y to gy gives
$$
  \mathbb E_{\rm id}\left[
        \left(\frac{d\mathbb P_g}{d\mathbb P_{\rm id}}\right)^2
    \right]=r_g^{-2}
$$
on the half-history. This uses the positive kernel and invariance of the reference measure. In particular for every nonnegative H supported there,
$$
                  \mathbb E_g \sqrt H\le r_g^{-1}
                               (\mathbb E_{\rm id} H)^{1/2}.
$$

The sharper entropy identity uses $k=K^{N/2}$. The change $(x,y)\mapsto(gy,x)$ preserves the endpoint reference measure, interchanges $k(x,y)$ and $k(x,gy)$ and preserves their product by symmetry and invariance under the simultaneous permutation. Hence the twisted mean log ratio of these two factors vanishes. The relative entropy on the half-history is exactly $D_{\rm KL}(\mathbb P_g\Vert\mathbb P_{\rm id})=c_g$. This identity only needs the untwisted positive kernel, and the logarithms are integrable here at every fixed compact regulator.

**Repeated blocks.** Start with real F and take $F_t=\tanh(\sqrt{t} F)$ at arbitrary $t>0$. Tile l successive blocks of width $2d$ inside this half and let H be the product of $1-(\Theta F_t)F_t$ on the translated blocks. Every factor is positive. Its block operator $D=K^{2d}-B_{F_t}$ is self-adjoint and satisfies $D\le K^{2d}$, even though D need not be positive semidefinite. Thus
$$
  0\le \mathbb E_{\rm id} H=
     Z^{-1}\operatorname{Tr}D^l K^{N-2dl}\le1 .
$$
In the last inequality drop the negative spectral part of $D^l$. Since l is odd, the min–max bound on the positive eigenvalues of D and trace rearrangement against $K^{N-2dl}$ give the sum of the Nth powers of the eigenvalues of K. These steps require no commutation of D with K or with the cut. In the twisted law every translated block within the chosen half has the same expectation, also for the logarithm of its factor. In fact only powers of K need be cycled past $U_g$ in the single-block trace. No cut is passed through the insertion.

The entropy inequality $\mathbb E_g\log H\le c_g+\log\mathbb E_{\rm id}H$ gives $l\mathbb E_g\log[1-(\Theta F_t)F_t]\le c_g$. For real $u,v$ use the §3 improvement
$$
 \log(1-\tanh u\tanh v)=\log\cosh(u-v)-\log\cosh u-\log\cosh v
               \ge -uv-(u-v)^4/12 .
$$
It follows by twice integrating $1-x^2\le\operatorname{sech}^2x\le1$. With $F^\theta$ denoting reflection of the real function, optimize over t to obtain
$$
 A_g(F)\ge -r_g\sqrt{\frac{c_g}{3l}
                 \mathbb E_g(F-F^\theta)^4}
             \ge-\frac{4\|F\|_\infty^2}{\sqrt{6\exp(1)l}} .        \tag{2}
$$
For zero pressure cost take the limit $t\downarrow0$. The last step is the key for electric projections. The multiplier $r_g\sqrt{c_g}=e^{-c_g}\sqrt{c_g}$ never exceeds $1/\sqrt{2\exp(1)}$. If the cost is sublinear in l, the normalized twisted correlation itself has vanishing negative part. If the cost is large, the twisted contribution to an electric projection carries a correspondingly small prefactor. No estimate of the cost remains.

For complex F apply the argument separately to the real and imaginary parts. The real part of $A_g(F)$ is their sum because the twisted path law is real. Cauchy on their two fourth-difference terms gives
$$
 \operatorname{Re}A_g(F)\ge-\epsilon_l(F),\qquad
 \epsilon_l(F)=4\sqrt{\frac{1}{3\exp(1)l}}\,\|F\|_\infty^2 .     \tag{3}
$$
For real F use the smaller constant in (2). One can retain the sharper fourth-moment form of (2) if an unbounded reading has those finite moments in the shifted law. The matching argument below needs no such assumption on a bare stress insertion.

## 3. Complex probes and the sector comparison

The real-part estimate alone controls the average of e and $-e$ for a complex probe. A cancellation between separated antisymmetric insertions recovers each sector separately. Put
$$
 Y=\operatorname{Im}[(\Theta F)F]=(\Theta F_R)F_I-(\Theta F_I)F_R
$$
where $F_R,F_I$ are real. Its inserted real kernel is $D=V_{F_R}^*V_{F_I}-V_{F_I}^*V_{F_R}$, so $D^*=-D$. For any two different blocks in the half-history, with intervening empty lengths a and b around the circle,
$$
 \mathbb E_{\rm id}Y_iY_j
   =\frac{\operatorname{Tr}D K^a D K^b}{Z}
   =-\frac{\|K^{a/2}D K^{b/2}\|_{HS}^2}{Z}\le0 .
$$
One of the lengths $a,b$ may be zero. Boundedness and the positive half-block padding justify the Hilbert–Schmidt products. Thus $\mathbb E_{\rm id}(\sum Y_i)^2\le l\mathbb E_{\rm id}Y^2$. Apply half-history Cauchy directly to this real signed sum. The cost cancels against the normalization in (1), giving
$$
 |\operatorname{Im} A_g(F)|\le
 \sqrt{\mathbb E_{\rm id}Y^2/l}\le \|F\|_\infty^2/\sqrt l
                    =:\eta_l(F).                               \tag{4}
$$
This step does not use a fourth moment under a twisted law.

Write $N_A=|A|$. Fourier inversion gives $Q_e=N_A^{-1}\sum_g\overline{\chi_e(g)} A_g$. Since these entries are real and nonnegative,
$$
 \boxed{\qquad
 0\le Q_0(F)\le Q(F)\le N_A Q_0(F)+(N_A-1)\epsilon_l(F).
 \qquad}                                                      \tag{5}
$$
Indeed $N_A Q_0=Q+\sum_{g\ne{\rm id}}\operatorname{Re}A_g$. Moreover for every nonzero e,
$$
 \begin{split}
 Q_e-Q_0&\le\epsilon_l+
       \eta_l N_A^{-1}\sum_g |\operatorname{Im}\chi_e(g)|,\\
 |Q_e-Q_{-e}|&\le2\eta_l N_A^{-1}\sum_g |\operatorname{Im}\chi_e(g)| .
 \end{split}                                                    \tag{6}
$$
Use $1-\operatorname{Re}\chi_e(g)\ge0$ of mean one in the first estimate. For $A=(\mathbb Z/3)^3$ the character factor on the right is $1/\sqrt3$. For real F the imaginary part vanishes identically. Even for complex F the aggregate bound (5) never needs the imaginary error.

This gives finite inequalities also for sectors chosen by a subgroup of cuts, taking that subgroup as A. A single cut of order three suffices for comparison within a factor three of Q for the sum over its three-dimensional-torus flux classes with zero component along that cut. A nonabelian finite group version uses the isotypic projection $d_\pi |A|^{-1}\sum_g\overline{\chi_\pi(g)}U_g$ and $|\chi_\pi|\le d_\pi$. Then (5) still holds with the trivial projection and $Q_\pi\le d_\pi^2(Q_0+\epsilon_l+\eta_l)$ for a nontrivial irrep. The proof uses no noncommuting charge projection conditioned inside a fixed section.

**What is projected.** For definite charge q, (6) compares the pair $e\to e+q$ with $0\to q$. For a general insertion both ends can be resolved first by extracting
$$
 V_{F,q}=|A|^{-1}\sum_g\overline{\chi_q(g)}U_g V_F U_g^* .
$$
In the Wilson law this is the insertion of the corresponding Fourier average of the simultaneous center changes throughout the occupied interval. It costs no increase in the supremum norm. Distinct q have orthogonal images of a fixed outer class and therefore add in $Q_e$. This does not imply dominance by an internally neutral state for a charged word. The internal charge in the comparison is q. For mixed observables use the quadratic comparison on all their complex linear combinations. The conclusion is an ordering of Gram forms and gives no entrywise ordering for off-diagonal matrix elements.

**Magnetic sectors.** All estimates to here hold at each magnetic background m, with arbitrary lengths and its own ordinary $Z_m$. One may also normalize by a common positive number, multiplying the errors by the corresponding ratios $Z_m/Z_{\rm ref}$. With the untwisted partition as reference, these are at most one by deleting incident sheets with the transfer inequality in successive directions. Thus for the matched projection in [neutral bridge (1)](https://github.com/arivero/ym-gap/blob/48798a694d0af17df2b2dfef21627a400f2db689/notes/neutral-bridge.md#2-a-positive-trace-in-every-time-orientation), its unnormalized reflected norm is bounded above by the sum of the magnetic neutral norms plus $O_{N_A}(\|F\|_\infty^2/\sqrt l)$ times the unmodified partition, since one label is selected per m. It includes the ordinary neutral contribution. This compares the indicated **sums**, with no assumed identification of continuum limits in different magnetic backgrounds. Individual magnetic background m and a different magnetic background $m'$ have not been compared by (6). Inserting a complex Pfaffian phase in the likelihood-ratio proof itself would invalidate its probability step.

## 4. How the comparison survives stress matching

Take the returning Wilson cylinder, fixed physical placements and ordered limits as in the [Wilson transfer calculation](https://github.com/arivero/ym-gap/blob/48798a694d0af17df2b2dfef21627a400f2db689/notes/transfer.md). For each fixed local preparation and any finite list of fixed time shifts let d denote the width in fine steps needed by the whole list and choose the largest odd l with $4dl\le N$. For R the physical period, $l\to\infty$ when the fixed-width list is retained through the mesh limit and then $R\to\infty$. More generally a uniformly bounded family with $d/N\to0$ already has vanishing comparison errors. No spatial support bound enters the finite inequality.

A literal cutoff stress is not uniformly bounded. Use the actual [separated-cell approximation](https://github.com/arivero/ym-gap/blob/48798a694d0af17df2b2dfef21627a400f2db689/notes/propagation.md#4-removing-c_k-and-matching-the-two-cells). In abstract form assume that each needed word or finite linear combination F admits bounded history approximants $F_j$, with fixed bound and width at each j, with bounded limiting full norms, and with
$$
      \lim_{j\to\infty}\limsup_R\limsup_{a\downarrow0}
                          Q(F-F_j)=0 .                          \tag{7}
$$
This is approximation in the **ordinary reflected norm**. For the Wilson reading the mixed and diagonal cell estimates give (7) by expanding the reflected square. Include the fixed translates and reflected adjoints. Require as usual that the bounded approximants are actual history insertions. If they use auxiliary sampling, first condition onto fine histories and use the separated support independence in the matching argument.

The finite upper bound $Q_e\le Q$ gives (7) in **all** electric classes at once, with the same error. Cauchy in each positive form then transfers (5) and (6) from the bounded $F_j$ to F. Take the physical limits at each fixed j before sending j to infinity. If a sequence of magnetic backgrounds is used, (7) and the limiting ordinary readings have to be established for that sequence. These hypotheses for a different background do not follow from the original history alone.

On any common extraction of the sector forms the result, as positive quadratic forms, is
$$
       \boxed{\quad Q/27\ \le\ Q_0\ \le\ Q,\qquad
                  Q_e=Q_{-e}\le Q_0\quad (\hbox{all }e).\quad}  \tag{8}
$$
Some class limits may depend on the extraction. The full form is fixed. With $q_N=\operatorname{Tr}P_0K^N/Z$, one has $1/27\le q_N\le1$ at every cutoff by the twist formula. If the **conditional neutral** norm is used, $\widetilde Q_0=Q_0/q_N$, this gives $Q/(27q)\le\widetilde Q_0\le Q/q$ along any extraction with $q_N\to q$. The number 27 comes from the order of the group, independent of d and of the choice of matched operator. Equality of each normalized neutral and full reading requires a further conclusion, for instance the unique-vacuum condition of §6 below.

## 5. Energy differences, spectral sets and a gap consequence

For a fixed grid delay h with $b=h/a$ integer write $\lambda_i$ for the one-step eigenvalues and choose a simultaneous eigenbasis of the center cuts. On the finite torus define
$$
 d\mu_{e,N}^F(x)=
 \frac1Z\sum_{j\in e,\ i}\lambda_j^{N-2d}
       |(V_F)_{ij}|^2\,d\delta_{(\lambda_i/\lambda_j)^b}(x).
$$
Omit zero denominator levels, which have zero weight by clearance. This is a finite measure of transfer **ratios**. If $p(x)=\sum_{l=0}^s c_l x^l$ is any fixed polynomial, padding the translated insertions to the same width gives
$$
 Q_e\left(\sum_l c_l\tau_{lh}F\right)=
                     \int |p(x)|^2\,d\mu_{e,N}^F(x).
$$
Indeed the padded kernel is $\sum_l c_l K^{lb}V_F K^{(s-l)b}$. The finite measure can have $x>1$. No pointwise comparison of its individual atoms with those in the neutral sector is asserted at finite volume.

Assume the ordinary limiting moments at all fixed shifts are the physical moments $\langle v_F,e^{-lhH}v_F\rangle$. This holds in the [matched spectral representation](https://github.com/arivero/ym-gap/blob/48798a694d0af17df2b2dfef21627a400f2db689/notes/transfer.md#identifying-the-limit-and-the-exact-edge). Each sector measure is a nonnegative summand of the full one. Bounds on each fixed higher moment give tightness and convergence of polynomial integrals on every weakly converging extraction, by uniform integrability. Concretely, the tail of the jth moment above B is bounded by the $(j+1)$st moment divided by B, or one may take any higher even power. The limiting full moments are bounded in their order by $\|v_F\|^2$. Thus the full limit is supported on $[0,1]$ and is unique by polynomial approximation. It is the push-forward of the physical energy measure by $x=e^{-hE}$. Every sector limit is supported there too. These statements can also be proved by choosing a diagonal sequence on increasingly many fixed moments in the prescribed limit order.

Apply (8) to all the polynomial preparations. Approximate the square root of any continuous nonnegative test on $[0,1]$ uniformly by polynomials and then use regularity of positive measures. In every simultaneous extraction one obtains the **measure inequalities**
$$
 \boxed{\quad \mu^F/27\le\mu_0^F\le\mu^F,
                   \qquad \mu_e^F=\mu_{-e}^F\le\mu_0^F .\quad}  \tag{9}
$$
They hold on every Borel set of the limiting measure, including isolated atoms. For finite-volume convergence of an indicator itself one still needs continuity endpoints or upper and lower continuous approximants. There is no claim of matching the mass-shell distribution of the lowest zero-temperature state in a nonzero electric sector. The energies before the limit were differences between the two propagation energies in a periodic trace. The statement includes the corresponding measures with positive weights such as $(1-x)^2$ to remove the zero-energy signal.

Thus the support and exponential rate of the full measurement are **exactly** those of the neutral thermal contribution. A spectral exclusion or lower-edge estimate requires no prior control of the relative partition weights beyond positivity. In particular, suppose on one common extraction the neutral contribution to the matched local energy-density increment $D=(1-\tau_u)Y$ obeys
$$
                  Q_0(\tau_{jh}D)\le C e^{-2\gamma jh}
                          \quad(j=0,1,\ldots).
$$
Then the full increment has the same upper estimate with $27C$. The [phase support argument](https://github.com/arivero/ym-gap/blob/48798a694d0af17df2b2dfef21627a400f2db689/notes/propagation.md#5-what-reaches-each-phase) and [local charge theorem](https://github.com/arivero/ym-gap/blob/48798a694d0af17df2b2dfef21627a400f2db689/notes/charge.md) give $\Delta_\alpha\ge\gamma/2$ in every selected phase. Taking all separated-word increments with a common threshold gives $\Delta_\alpha\ge\gamma$ by density, under those stronger matching assumptions. The neutral contribution may be normalized by its own trace since $q_N$ is bounded above and below. Charge comparison needs the flux-normalized total energy density, or the corresponding supported spin-two test with its own prerequisites.

The required neutral estimate is on the **periodic trace at fixed placements after the physical limits**, followed by increasing j. A bare eigenvalue gap within that sector alone is different. A high-energy thermal population could have small energy differences. This argument neither bounds that population nor proves the missing neutral rate.

## 6. What becomes exact in a single vacuum

Assume a common extraction of the reflected readings on a dense family of future words, including 1. Assume stability of that family under the chosen grid translations and the operation of taking a reflected product of two separated words, then translating the entire product strictly into the future. Require convergence of the corresponding ordinary reflected norms, including those of these larger words. The insertion law must be the same throughout. In particular a regulator history assigned to the larger word must represent the same separated product up to vanishing ordinary reflected error. These are stronger assumptions than convergence of a single two-point measurement.

By polarization each sector form is represented on the reconstructed Hilbert space by a positive contraction $M_e$ since $0\le Q_e\le Q$. The sum of the contractions is I. The finite identity
$$
 Q_e(\tau_h G,F)=Q_e(G,\tau_h F)
$$
uses only the transfer powers in the reflected pairing with one shifted word. Thus $M_e$ commutes with the limiting heat operator at that positive h. It follows that $M_e\Omega$ has energy zero. If the time-invariant subspace is the vacuum line then $M_e\Omega=q_e\Omega$, where $q_e=\lim\operatorname{Tr}P_e K^N/Z$. For separated G and F, choose a fixed shift b carrying all of $(\Theta G)F$ to positive time. Cycling only the empty transfer powers in (1) gives
$$
 Q_e(G,F)=Q_e(1,\tau_b[(\Theta G)F])=q_e Q(G,F).
$$
Hence every sector of nonvanishing probability has **exactly the same conditional local readings** in this case. No entropy estimate is needed for this last step. The repeated-block proof is important in the absence of a unique vacuum. In that case equality of the normalized forms is not assumed.

An equivalent quantitative version before taking the limit is useful. For any compatible history A with positive width and $\omega_e(A)=Q_e(1,A)$, replace A by its average over any fixed number J of positive time translations that fit. The scalar reading $\omega_e$ is unchanged. For $c$ the ordinary limiting mean,
$$
 |\omega_e(A)-q_{e,N}c|^2
 \le q_{e,N}\, Q\left(J^{-1}\sum_{j=1}^J\tau_{jh}(A-c)\right).
$$
In a single vacuum the right side vanishes after the ordered physical limits and then $J\to\infty$, by the spectral theorem. In a mixture it can retain the variance of the phase means. This identifies the precise extra input needed to conclude full proportionality just on a chosen subfamily.

**General phase interpretation under a direct-integral hypothesis.** Suppose in addition the unselected representation is the direct integral of the phase spaces with one invariant unit vector in each fibre and dense span of the common word sections. Then each $M_e$ acts by a real scalar weight $q_e(\alpha)$ on each phase, up to null sets. Indeed $M_e\Omega$ is an invariant square-integrable section $q_e(\alpha)\Omega_\alpha$. Pairing 1 against a translated whole product as above expresses $Q_e(G,F)$ as the integral of $\overline{q_e(\alpha)}Q_\alpha(G,F)$. For F in the common word domain assume a bounded fibre norm, as for continuous Gram entries on a compact phase space. Then $\overline{q_e(\alpha)}F_\alpha$ is a square-integrable section. Testing against the dense G identifies it with $M_e F$. Closedness of the possibly unbounded multiplication operator and boundedness of $M_e$ extend equality to the whole space. Positivity, (8) and the sum identity now imply $q_e=q_{-e}\le q_0$ and $1/27\le q_0\le1$ almost everywhere. Without this direct-integral identification retain (8)–(9), which require no disintegration argument.

## 7. Spectral comparison on moving energy scales

There is a stronger finite-size consequence for uniformly bounded history measurements. It uses no convergence of the Wilson theory itself. Let $F_N$ have a common bound $K_*$ and width $d_N$ steps. Choose positive integers $b_N$ and set $T_N=a_N b_N$. Assume only
$$
          (d_N+b_N)/N\longrightarrow0 .
$$
Use the discrete measures of §5 with $x=(\lambda_i/\lambda_j)^{b_N}$. In physical units $x=\exp[-T_N(E_i-E_j)]$. The comparison therefore follows energy differences of order $1/T_N$. The physical time $T_N$ may grow, provided it stays small compared with the period. Uniform boundedness is essential to this version. We do not apply a fixed-placement matching statement to an arbitrary sequence of moving bare stress tensors.

Every simultaneous weak limit of these finite measures obeys (9) on $[0,1]$. To prove it, note that the total mass in the full law is at most $K_*^2$. For any integer $k\ge0$ with $2(d_N+kb_N)<N$ one has the exact bound
$$
 \int x^{2k}\,d\mu_N(x)=Q(\tau_{kT_N}F_N)\le K_*^2 .
$$
It is the expectation of the product of two bounded histories in the original positive law. This also gives an explicit tail bound $K_*^2 e^{-2k\alpha}$ for $T_N(E_i-E_j)\le-\alpha$ with $\alpha>0$. The permitted order grows without bound, so all measures are tight, every fixed moment passes to subsequential limits, and those limits are supported in $[0,1]$. For a fixed polynomial of degree $s$ the enlarged word has bound $K_*\sum|c_j|$ and width $d_N+s b_N=o(N)$. Thus (5) and (6) apply with vanishing errors. Polynomial approximation proves the assertion. This argument works even if the bounded probe changes with N and the finite spectra have no joint level labelling.

A quantitative window test at finite N uses just a difference of two delays. For $0<\alpha<\beta$ put
$$
 m_{\alpha,\beta}=\min_{v\in\{\alpha,\beta\}}e^{-v}(1-e^{-v}),\qquad
 W=\tau_{T_N}F_N-\tau_{2T_N}F_N .
$$
On $T_N(E_i-E_j)\in[\alpha,\beta]$ the filter $x(1-x)$ is at least $m_{\alpha,\beta}$. With the largest odd $l$ satisfying $4l(d_N+2b_N)\le N$, whenever such an $l$ exists,
$$
 \boxed{\quad
 m_{\alpha,\beta}^2\,
 \mu_N\big([e^{-\beta},e^{-\alpha}]\big)
 \le27 Q_0(W)+26\,\epsilon_l(W) .\quad}                          \tag{10}
$$
In (3) one may use $2K_*$ for the norm of W. No sharp energy cutoff or polynomial fit to individual levels is required. The neutral filtered norm can also receive weight from outside the tested interval. Thus (10) is an upper bound on the ordinary weight in the window.

### Why the scale restriction matters

For a control within the positive transfer class take a group label $g\in A$ with uniform measure and a bit $y\in\{0,1\}$ with fair measure. A reversible generator flips the bit at rate $v>0$ and refreshes the group label uniformly at rate $\lambda_y>0$, leaving the bit unchanged at a refresh. Take the positive transfer $K_N=\exp(\mathcal L/N)$ of this generator and the bounded **neutral** probe $F=(-1)^y$ on a single slice. The finite kernel is strictly positive and the Perron vector is unique. The negative generator in the zero sector and every nonzero sector respectively is
$$
 H_0=\begin{pmatrix}v&-v\\-v&v\end{pmatrix},\qquad
 H_e=H_0+\operatorname{diag}(\lambda_0,\lambda_1).
$$
The insertion is diagonal with entries $1,-1$ in the bit basis. Its off-diagonal matrix element in either energy basis is nonzero since $v>0$. At $b_N/N\to c$ with $0<c<1/4$ the zero sector has nonzero differences only at $\pm 2cv$ in the scaled variable $-\log x$. The other sectors have atoms at
$$
           \pm c\sqrt{4v^2+(\lambda_1-\lambda_0)^2}.
$$
Their thermal weights remain positive since $K_N^N=\exp(\mathcal L)$. If $\lambda_1\ne\lambda_0$ the neutral spectrum misses those atoms. Thus the support conclusion cannot hold on a fixed fraction of the circumference from the transfer hypotheses alone. This example makes no assertion about the specific Wilson spectrum.

## 8. Sharpness, a physical diagnostic and limits

The factor 27 in (8) and (9) is sharp as a transfer inequality. Tensor a local model with a decoupled copy of the group A carrying the uniform stationary walk $P=(1-\delta_N)I+\delta_N\Pi$ and regular center action. Take $0<\delta_N<1$ and $N\delta_N\to0$. Its 27 thermal weights converge to $1/27$ and a local probe in the first factor has the same conditional spectrum in every class. A contrasting example with fixed $\delta_N>0$ has only the neutral sector surviving. These are controls of the general positive transfer argument. In the first example the positive weights of the cyclic shifts tend to zero. Nothing singular happens to the neutral comparison.

For a finite local diagnostic take an arbitrary polynomial filter and repeat the **whole filtered word** as one block. The ordinary rate and the neutral rate on that filter must obey (5) with the filter's actual supremum norm, or the corresponding fourth-moment estimate. In particular an interval with positive limiting weight w in the ordinary matched energy measure must carry at least $w/27$ in the neutral contribution under the full-trace normalization. No individual twist probability is needed to enforce this sign. In contrast, a negative reflected reading of size $\delta>0$ in a normalized center-shifted law for a real bounded probe forces
$$
     c_g\ge\frac{3l\delta^2}{16\|F\|_\infty^4}
$$
by (2). Therefore its full-trace contribution must become exponentially rare in the number of disjoint blocks. Such a normalized shifted limit need not itself be reflection positive. The theorem does not infer a rate for the neutral two-point function from this pressure dichotomy.
