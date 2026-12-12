# Handoff for the first Yang–Mills gap investigation

**Starting question.** Can a slow fluctuation of a four-dimensional Wilson field carry a detectable difference of two measurements of the total energy density at a fixed physical time separation?

The first deliverable should be a bound or a counterexample for that particular overlap. This file gives a reproducible specification of the problem and a proposed sequence of calculations. The [source map](reference/README.md) fixes the versions and identifies where independent checks are needed.

## 1. Fix the physical problem before estimating anything

Work first with fundamental $SU(3)$ in four Euclidean dimensions. Keep $N$ symbolic for the local estimates with $SU(N)$, $N\ge2$. The group, representation, construction parameters, physical reference length and Wilson history stay fixed. Use the same history for every observable and limit.

* At spacing $a$ and physical period $R$, take a periodic torus with one independent positively oriented link per coordinate direction. Count each unoriented plaquette once. An inverse orientation uses $U^{-1}$. On anti-Hermitian generators use the metric $-\operatorname{tr}(XY)$.
* Use the November convention $\beta=g_{\rm bare}^{-2}$ multiplying the **normalized** plaquette cost. State the conversion explicitly if changing conventions. The probability law and scalar Dirichlet form are

$$
d\omega=Z^{-1}\exp\left[-\beta\sum_p\left(1-\frac{\operatorname{Re}\operatorname{tr} U_p}{N}\right)\right]\prod_e dU_e,\qquad
\mathcal E(f)=\int\sum_e|\nabla_e f|^2\,d\omega=\langle f,Af\rangle .
$$

Here $dU_e$ is Haar probability and $A=d_\omega^*d$ on scalar functions. Constants are its kernel on the finite connected configuration manifold. Shift of the spacetime lattice commutes with $A$. Diffusion time, Euclidean time on the torus and physical Hamiltonian evolution have different meanings.

* Choose a fine allowed **physical** grid and hold $u>0$ fixed with $u/2$ on the grid. Take the real, reflection-even field label $T^E_{44}$, its vacuum constant removable by differencing, and a positive time padding $d$ that keeps the two reflected supports separated. Use exactly the bounded gauge-invariant $P_{k,a,R}$ of [Lemma 33.1](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=336). The level $k$ indexes matching to reference coefficients and conditional pullback to the fine links. The support shrinks as $k$ grows. The bound $\|P_{k,a,R}\|_\infty\le C_k$ holds on the admitted tails for each fixed $k$. It can deteriorate with $k$.
* A bare plaquette is a useful diagnostic. Substituting it for $P_k$ would require a normalization and matching theorem. The spatial integral of the energy density can annihilate the vacuum. The trace of the stress tensor can miss a massless traceless sector. Keep the **local** time-time component with all spatial momenta.
* For the physical conclusion take a selected vacuum phase from this history, vacuum $\Omega$, and positive-energy translation generator $H$. The target $\Delta=\inf\sigma(H|_{\Omega^\perp})$ concerns the closure of the local field states in that phase. External charges, matter and a finite box transfer gap have different scopes.

### Limit order

Write $\mathcal U X=\limsup_{R\to\infty}\limsup_{a\downarrow0}X$ on the admitted tails. First refine the mesh at fixed physical period. Then take the specified increasing period subsequence. Keep $k,u,d$ fixed in both. Each finite set of grid delays must fit without overlapping the reflection seams. Any spectral tail argument at fixed $k$ must give a finite-delay bound independent of $C_k$ before removing $k$ at fixed delays. A joint path $a=a(R)$ needs a separate uniformity proof.

## 2. Open estimate and stronger sufficient condition

Set $D_k=P_{k,a,R}-\tau_uP_{k,a,R}$ and $\lambda_a=c\beta a^2$, where $c$ has inverse length squared units. The immediate target is [energy-density equation (18)](https://github.com/arivero/piongap/blob/786ea7edeb4cc284fcaedb425eba928bd148f025/papers/energy-density-gap/paper.md#a-sufficient-estimate-with-one-type-of-lattice-insertion).

$$
\exists c>0,\ k_0\quad\forall k\ge k_0:\qquad
\mathcal U\left\|\mathbf1_{(0,\lambda_a)}(A)D_k\right\|_2^2=0 .
\tag{W}
$$

The upper limit of the squared norm is taken at each **fixed** $k$. No finite-torus exclusion of the slow eigenvalues themselves is required. The same constant must survive all the indicated limits.

A stronger target is the Poincaré inequality from [Wilson equation (14)](https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/papers/ym-gap/paper.md#4-specialization-to-the-pure-wilson-law),

$$
\mathcal E(f)\ge c\beta a^2\|f\|_2^2
\qquad\text{for gauge-invariant }f\text{ with }\Pi_{\rm stat}f=0 .
$$

$\Pi_{\rm stat}$ averages over all discrete time translations on the torus. This subspace reduces $A$ and contains $D_k$. The time difference kills exactly stationary modes, while nearby frequencies can survive. The curvature lower bound $N/2-24\beta/N$ is positive only for $\beta<N^2/48$. It provides a control case at strong coupling. The weak bare coupling trajectory eventually leaves that range.

## How the bound would reach physical energy

The following is a dependency chain to audit. The [PionGap drafts](reference/README.md#the-two-piongap-drafts) give the proposed proofs. The November construction supplies specific inputs, including a translation law. It does not supply (W).

1. **Control propagation.** The Wilson mixed derivatives between different time labels have row sum bounded by $J=6\beta/N$. For functions with link sets separated by $r$ lattice time steps, Wilson Theorem 1 uses the weighted inverse of the shifted one-form Laplacian and a scalar spectral remainder. With $\alpha=\operatorname{arcosh}(1+\lambda_a/(2J))$, $s(F)=\|\mathbf1_{(0,\lambda_a)}(A)F\|_2$ and $\sigma_F^2=\operatorname{Var}_\omega F$, the claimed bound is

$$
|\operatorname{Cov}_\omega(F,G)|
\le4e^{-\alpha r/2}\sigma_F\sigma_G+s(F)s(G).
$$

Apply it to a reflected and a translated increment. Their means vanish and the slow norms agree. Under (W) the remainder disappears. With supports fixed at level $k$ the decay rate in physical distance tends to

$$
\gamma=\lim_{a\downarrow0}\frac{\operatorname{arcosh}(1+cNa^2/12)}{2a}
=\frac12\sqrt{cN/6}.
$$

2. **Remove a dangerous prefactor.** At fixed $k$, extract simultaneous limits of the bounded reflected pairings $b_{k,n}$ at delays $nu$. Reflection positivity for both Hankel matrices, with shifts $0$ and $u/2$ of the two halves, gives moments on $[0,1]$. The increment pairing is

$$
e_{k,n}=b_{k,n}-2b_{k,n+1}+b_{k,n+2}
=\int_0^1 x^n(1-x)^2\,d\mu_k(x).
$$

A bound $e_{k,n}\le K_k e^{-\gamma nu}$ for every $n$ forces the filtered measure to be supported on $[0,e^{-\gamma u}]$. Any weight strictly above that interval would eventually exceed the bound. Hence $0\le e_{k,n+1}\le e^{-\gamma u}e_{k,n}$. This last inequality survives $k\to\infty$ at fixed $n$, even for unbounded $K_k$. Check the matching of each separated pair, including the reflected label.

3. **Select the vacuum.** The physical spectral filter $e^{-2dE}(1-e^{-uE})^2$ is strictly positive for every finite $E>0$. Nonnegative continuous spectral tests, continuity in the vacuum character and full support of its averaging measure are required to transfer absence of weight from the average to each phase. This gives $M_{00}\ge\gamma$ for the connected point correlation

$$
C(t)=\langle T^E_{44}(t,\mathbf0)T^E_{44}(0,\mathbf0)\rangle_c,\qquad
M_{00}=-\lim_{t\to\infty}t^{-1}\log C(t).
$$

4. **Reach every local state.** The independent energy-density argument claims $\Delta\le M_{00}\le2\Delta$. It uses the local implementing charge on every compactly smeared word, cyclicity, positive metric, a unique vacuum direction in the phase, forward spectrum, Lorentz invariance, temperedness and locality. The factor two permits the first visible threshold to be a pair. This step would give $\Delta\ge\frac14\sqrt{cN/6}$, or $\sqrt{c/2}/4$ for $SU(3)$.

Under the single-field argument the genuinely equivalent physical criterion is $\sup_{t\ge t_0}C(t+u)/C(t)<1$ for any fixed $t_0,u>0$. Positivity of the Laplace measure makes this ratio nondecreasing by log convexity, with limiting value $e^{-uM_{00}}$. A measured ratio at a finite time bounds the supremum **from below**. The implication from (W) goes in one direction only.

### Independent review comes first

Reconstruct the thick-cone support statement of energy-density Lemma 2 from scratch. For a tempered commutator supported on $|\mathbf x|\le |t|+R_0$, determine whether vanishing in $D_0-|\mathbf p|<p^0<M$ with $M>2D_0$ guarantees vanishing near the origin. Check the Gevrey smoothing, the auxiliary wave equation, the noncharacteristic surfaces for Holmgren uniqueness and uniformity as the smoothing is removed. Then check the spatial cutoff in the charge identity on products, the step from compact joint spectrum to arbitrary low energies via boosts, and the precise continuation factor for $T^E_{44}$.

Independently verify the Wilson covariance bound including the nonsmooth approximation step, the grid approximation for separated products, the phase argument and the limit order above. Document each premise by a source location or written proof. Existing internal low-energy estimates of order $u^2$ for the specified smeared words permit $\mathbf1_{(0,1)} E\,dE$ and therefore leave the gap open. A passing numerical test cannot settle a support theorem.

## First calculation

The following reformulation uses only the spectral theorem. It provides a way to ask for estimates on successive **functions of the links**. A matrix on the four-dimensional graph of spacetime sites has a different spectrum.

Choose a fixed reference length $\ell$ and write $L=\ell^2 A/(\beta a^2)$, $b=c\ell^2$. For the rest of this calculation suppress $a,R,k$. Put $v_0=D$, solve $(1+L)v_j=v_{j-1}$, and define

$$
F_j=\langle D,v_j\rangle=\int_{(0,\infty)}(1+x)^{-j}d\nu_D(x),
\qquad \nu_D(I)=\|\mathbf1_I(L)D\|^2 .
$$

There is no atom at zero on the finite torus since $D$ has mean zero. With $m_b=\nu_D((0,b))$ one has the elementary bounds

$$
(1+b)^{-j}m_b\le F_j\le m_b+(1+b)^{-j}\|D\|^2 .
$$

Consequently **(W) for some positive constant is equivalent to** the existence of a $q<1$ and $k_0$ with

$$
\limsup_{j\to\infty}(\mathcal U F_{j,k})^{1/j}\le q\qquad(k\ge k_0).
$$

For the forward implication take $q=(1+b)^{-1}$ and use $\|D\|\le2C_k$. For the converse fix any $b>0$ with $(1+b)q<1$, take $\mathcal U$ in the lower bound first and let $j$ grow. A single $b$ works for all large $k$. The spectral edge itself is immaterial for this open interval. Interchanging either physical limit with the root test can give the wrong answer.

### A restricted inequality worth trying

Seek dimensionless $\delta>0$, $0\le r<1$ and $k_0$ such that for every fixed $k\ge k_0$ there is a finite $K_k\ge0$ for which every integer $j\ge1$ satisfies

$$
\mathcal U\Big(\delta\|v_j\|^2-
  \frac{\ell^2}{\beta a^2}\mathcal E(v_j)\Big)_+
\le K_k r^{2j},\qquad 0\le r<1 .
\tag{R}
$$

Here $(z)_+=\max(z,0)$ is taken **inside** the ordered limits at fixed $j$. $K_k$ may grow with $k$ but must be independent of $j$. Only the resolvents forced by the prescribed time difference occur. This remains open for the Wilson law.

**Why it suffices.** Write $e_j$ for the positive part. The resolvent equation gives
$(1+\delta)\|v_j\|^2\le\|v_j\|\|v_{j-1}\|+e_j$.
Solving this scalar inequality and taking the ordered upper limits gives, for $x_j=\mathcal U\|v_j\|$,

$$
x_j\le (1+\delta)^{-1}x_{j-1}+\sqrt{K_k/(1+\delta)}\,r^j .
$$

Iteration bounds $\limsup_j x_j^{1/j}$ by $\max\{(1+\delta)^{-1},r\}$. In the equal-rate case a factor $j$ drops out of the root. Since $F_j\le2C_k\|v_j\|$, the preceding test applies. This argument still needs a dynamical reason for (R). A finite list of small residuals gives no such reason.

**First concrete attempt.** Recover the positive block kernel used in the matched representative and keep fine links $U$ and coarse variables $V$ in the same probability space. For a common translation-compatible kernel with $D(U)=\mathbb E[d_k(V)\mid U]$, the exact identity

$$
\langle f,D\rangle_\omega
=\langle \mathbb E[f(U)\mid V],d_k(V)\rangle
$$

isolates the projection that matters. Derive the common-kernel representation for both translated cells from the actual matching construction first. Next split $\|v_j\|^2$ into expected conditional variance and squared conditional mean. Try to control the variance by derivatives in each block with its boundary fixed. Keep the contribution of the conditional mean explicit. The new estimate must control it on the next scale without losing a fixed factor at each refinement. Calculate the accumulated constants as $a\to0$. Uniform control for a single finite block leaves the growth of that product unresolved. Starting by assuming exponential decorrelation of the coarse means would risk assuming the desired conclusion.

**Independent obstruction test.** For any normalized gauge-invariant trial $f$ in the form domain,

$$
\|\mathbf1_{(0,\lambda_a)}(A)D\|
\ge |\langle f,D\rangle|-\|D\|\sqrt{\mathcal E(f)/\lambda_a}.
$$

Split at $\lambda_a$ and use the spectral theorem on the high part of $f$. Constants drop out against $D$. A positive lower bound surviving the ordered limits defeats that candidate $c$ at that $k$. To rule out (W) completely, produce such surviving weight for every $c>0$ at arbitrarily large fixed levels. A nearly conserved, exactly time-stationary quantity has zero overlap. Test a band of nonzero time frequencies and keep its normalization. [The free control](controls/README.md#spectral-controls) illustrates why the very lowest mode alone can mislead.

**Numerical discipline.** If $w_0=D$ and $w_i$ are approximate solutions in the operator domain, contracting each residual by $(1+L)^{-1}$ yields

$$
|F_j-\langle D,w_j\rangle|
 \le\|D\|\sum_{i=1}^j\|(1+L)w_i-w_{i-1}\|.
$$

Use independent estimates of the **full** residual, including directions outside any chosen basis. A projected solve or an autocorrelation measured in a different Markov chain has no automatic interpretation as $F_j$. A residual floor fixed in $j$ can mask the tail.

## Exact heat baths as an alternative to diffusion

The supplied 12 December note *Wilson observable relaxation at a fixed physical scale* proposes overlapping conditional resampling and gives a Gaussian obstruction to disjoint updates. [Wilson §9, equations (32)–(40)](https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/papers/ym-gap/paper.md#9-exact-conditional-updates-on-links-and-overlapping-blocks) develops this into a separate sufficient condition. The note's linear propagation bound loses the physical rate for a single-link threshold of order $a^2$. The shifted inverse recovers that rate even for exact single-link heat baths.

Keep the Wilson measure, the matched $T^E_{44}$ increment $D_k$ and the ordered limits fixed. For an update region $R_i$ let $E_i$ be conditional expectation given all links outside it, $Q_i=I-E_i$ and $A_{\rm h}=\sum_i r_i Q_i$. Here $r_i$ are auxiliary update rates. For either schedule below, prove

$$
 \mathcal U\|\mathbf1_{[0,\lambda_a)}(A_{\rm h})D_k\|_2^2=0
 \qquad(k\ge k_0)
$$

at one common scale. This is a separate alternative to (W). There is no assumed comparison between the spectra of $A$ and $A_{\rm h}$.

| Exact update | Threshold | Conditional bound on $\Delta$ using just the total energy density |
|---|---|---|
| One independent link at rate one | $c_{\rm h}a^2$ | $\sqrt{c_{\rm h}/6}/4$ |
| Every translated $2^4$ group of cells at rate $1/16$, cell side tending to $\ell>0$ | Fixed $\lambda>0$ | $\operatorname{arcosh}(1+2\lambda/125)/(8\ell)$ |

For the second row, use compatible periodic tilings and assign links by their initial sites. Each cell belongs to sixteen updates. A full conditional draw keeps **all** links outside that region fixed. A few internal sweeps, the stochastic kernel used to match a renormalized label, and the exact conditional law are different operations.

**Why the implication works.** Put $(df)_i=\sqrt{r_i}Q_i f$. For disjoint regions with no plaquette in common the projections commute. Adding the squared differences $\|\sqrt{r_j}Q_j v_i-\sqrt{r_i}Q_i v_j\|^2$ for these pairs to the quadratic form of $dd^*$ cancels its distant matrix entries and leaves its action on gradients unchanged. The resulting operator is nonnegative, so the weighted inverse estimate gives the square-root dependence with an $L^2$ prefactor. One placement of $D_k$ suffices. Translate the entire pairing by the negative delay under the Wilson law. The other factor's low spectral norm is bounded by $2C_k$ regardless of the tiling. Use the fixed-$k$ Hankel argument before removing the approximation as above.

### What to measure or bound first

Use $v_s=\exp(-sA_{\rm h}/\lambda_a)D_k$. The desired sum of conditional variances is

$$
 \mathcal V(v_s)=\sum_i r_i\|Q_i v_s\|^2
 =\tfrac12\sum_i r_i\,\mathbb E|v_s(U)-v_s(U^{(i)})|^2 ,
$$

where $U$ is stationary and $U^{(i)}$ is an independent interior redraw given the same exterior. Try to prove $\mathcal V(v_s)\ge\lambda_a(\|v_s\|^2-\epsilon_{k,a,R})$ for all $s\ge0$, with $\mathcal U\epsilon_{k,a,R}=0$ at every large fixed $k$. Integrating the norm derivative gives the spectral target at any smaller fixed fraction of $\lambda_a$. Use that reduced threshold when quoting a physical rate. A strong result at $s=0$ alone can coexist with a slow component.

**Beware of the direction of approximation.** For any predictor $p_i$ based only on exterior links,
$\|v-p_i\|^2=\|Q_i v\|^2+\|E_i v-p_i\|^2$.
A poor predictor overstates the residual variance. For a lower bound use tests $g_i$ with $E_i g_i=0$. Completing the square gives

$$
 \mathcal V(v)\ \ge\ \sum_i r_i
       (2\operatorname{Re}\langle v,g_i\rangle-\|g_i\|^2).
$$

On a compact Wilson torus try $g_i=d_{R_i,\omega}^*h_i$ for a smooth field of link tangents supported on the updated link indices. The adjoint uses the actual Wilson weight. Integrating a weighted divergence in the interior at each fixed exterior gives $E_i g_i=0$, including plaquettes crossing the boundary. This test needs only pairings with $v$ and hence applies to bounded nonsmooth representatives. For a first quantitative result construct $h_i$ at two successive resolutions and track the loss in this lower bound as a function of $s$. A vanishing lower bound from a restricted test family is inconclusive.

**Control before simulation.** In a massive Gaussian chain disjoint cells trap the bounded seam reading $\tanh(\phi_0+\phi_1)$, even after subtracting its translated copy. The expected conditional variance of the increment is at most $8a$ while its variance survives. With adjacent pairs of cells resampled at rate $1/2$ the exact full gap tends to $(1-\operatorname{sech}(m\ell))/2$. [Run the comparison](controls/README.md#conditional-update-controls). This justifies overlapping regions for a physical block test. The uniform Wilson input is still open.

## If an approach stalls

| What failed | What to keep and try next |
|---|---|
| A premise of the single-field argument cannot be supplied | Retain the Wilson locality estimate. Use all separated matched field words in Wilson (17) with one common constant, then the density argument gives $\Delta\ge\gamma$ without the charge lemma. |
| A slow mode defeats the uniform Poincaré inequality | Calculate its actual overlap with $D_k$. It can be invisible in (W). |
| Slow weight persists at fixed $k$ but falls as $k$ grows | Test Wilson (20). Bound $C_k^2$ against the *combined* matching and slow-projection error. If the combined error tends to zero uniformly in separated clusters and $C_k^2\le C\,{\rm error}_k^{-p}$ for a fixed $p\ge 0$, the argument would retain a one-label physical rate $\gamma/(p+1)$ before the factor two. |
| A slow auxiliary diffusion defeats the link estimate | First try the exact conditional generator above. At physical spacing $h=u/2$ test Wilson (24), the projection above $q^2<1$ of $PQP$ on the projected increments. $P,Q$ condition on the even and odd spatial slices. The one-label conclusion would be $\Delta\ge\operatorname{arcosh}(1/q)/(2h)$. Nonlinear many-slice functions can saturate a stronger prediction bound. |
| The diffusion and slice approaches both stall | In one selected phase target $C(2t)\le A_0t^p C(t)^2$ at all sufficiently late dyadic times for $0\le p<6$. Together with the draft’s $C(t)=O(t^{-6})$, this gives $\Delta\ge(2T)^{-1}\log[1/(2^p A_0T^p C(T))]$ at a sufficiently large seed $T$. Ordinary log convexity points the other way. This sufficient condition can fail even in a gapped spectrum. |

## Starting assignment for the next researcher

> Reconstruct the matched $T^E_{44}$ time difference at one allowed physical separation. Cite the construction for every normalization. Derive a conditional variance estimate for the first resolvent at one blocking step and compute explicitly how its constant changes at the next step. Track the conditional mean. For the conditional heat bath, test a lower bound with weighted divergences and compare disjoint with overlapping regions. Compare with the free massive and massless controls. Report which part survives the ordered limits and give a normalized trial function for any proposed obstruction. Do not assume a mass gap, a uniform mixing time or a continuum identification for a raw plaquette.

Record the history, observable, claimed inequality, all parameter dependences, proof or countercalculation and smallest unresolved step in each research note. Distinguish an exact finite identity, a continuum theorem conditional on inputs and evidence from a finite run. Reserve an independent review for the step that would change the physical conclusion.
