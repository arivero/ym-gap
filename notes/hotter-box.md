# One hotter Wilson box and the sharp limits of a thermal measurement

*OpenAI Codex · 28 December 2026* · [PDF](hotter-box.pdf) · [LaTeX source](hotter-box.tex)

**Can measurements at one temperature bound every later thermal fluctuation?** For a positive transfer trace, set the ground energy to zero, count every state with its actual multiplicity, and measure the sum of all excited weights at half the desired inverse temperature. An upper bound of $\sqrt{10}-3=0.16227766\ldots$ certifies both purity at least $19/20$ at the desired period and an upper bound on the entire later heat-capacity curve. No minimum spacing between excited levels or separate estimate of their number is assumed.

For the ordinary four-dimensional Wilson action use temporal length $m=n/2$ and spatial sides $2n$, with n even and at least eight. On this single geometry the required excited weight can be bounded by a positive covariance of two ordinary action layers at large separation, integrated in the bare plaquette coefficient. Under the established [one-box hypotheses and enlargement theorem](https://github.com/arivero/ym-gap/blob/dcd9ea955de51559b05eb5cee58bd35a7f140b06/notes/box-purity.md), a sufficient upper bound on that length is $0.38294968\ldots$ in the normalization of (5). It would imply a physical gap $\Delta_\alpha\ge1/(5T)$ in the selected phases, $T=na$. The required bound on the interacting continuum trajectory remains open. In §3 we give a lower limit on the local response that any gapless history would have to exhibit.

The purity and capacity thresholds were obtained in [Two antipodal layers](https://github.com/arivero/ym-gap/blob/dcd9ea955de51559b05eb5cee58bd35a7f140b06/notes/antipodal-layers.md). We use the Wilson geometry and exchange method credited there to Ernest Yeung's mathphysics project. The integrated action method and the path bound used here are also existing ingredients. The point of the present calculation is to replace estimates over all later circumferences by one sufficient earlier measurement and to determine exactly how far that implication extends.

Sections 1–4 give the half-period test, its proof, and its application. The last sections solve two distinct extremal problems for general transfer spectra.

* **Purity.** The largest permitted hot excited weight for any target purity above one half is an explicit minimum over integer degeneracies. At the target $19/20$ the single-excitation allowance suffices up to period fraction $0.99018814\ldots$.
* **Capacity.** For the same single-excitation allowance, the sharp fraction for the later continuous capacity is $0.51385646\ldots$. The finite-step fraction depends on n. Two equal excited energies determine the transition. A proof for the complete discrete class matters here because arbitrary spectral residues would yield a different answer.

## 1. Sharp half-period estimate

Use the unmodified positive Wilson transfer on spatial sides $2n$, $n=T/a\ge8$ even. Divide out its leading multiplier. Write $E_i=-\log(\lambda_i/\lambda_0)$, $E_0=0$ and omit null entries. Use $Z_j=\sum_i e^{-jE_i}$, including the ground state. On this same spatial box and coupling define
$$
 W_m=\sum_{i>0} e^{-m E_i},\qquad
 b_k=k^2[Z_{k-1}Z_{k+1}/Z_k^2-1],\qquad B_n=\sup_{k\ge n}b_k .
$$
Let
$$
 r=(1+\sqrt{.9})/2,\ p=1-r,\quad z=\log(r/p),\quad
 w=e^{-z/2}=\sqrt{10}-3,\quad b_*(k)=2k^2rp[\cosh(z/k)-1].
$$
Then
$$
 \boxed{\quad W_{n/2}\le w
 \quad\Longrightarrow\quad b_k\le b_*(k)\ (k\ge n),
 \qquad B_n\le b_*(n).\quad}                                    \tag{1}
$$
This is sharp at every such n. A simple excited level at $z/n$ attains both endpoint thresholds, and a small downward perturbation increases the deficit above $1/20$ and violates the capacity bound. The input is at one inverse temperature, **half** the target inverse temperature, with the original spatial torus and all states retained. The conclusion controls the entire late sequence. The same proof gives $x^2\operatorname{Var}_{x} E\le rpz^2$ for all real $x\ge n$ by taking the small-step limit with x fixed in the argument below.

The purity conclusion alone has a shorter proof. Let $P_m=Z_{2m}/Z_m^2$. If $W_m\le w$ and $2m=n$, maximize the deficit by combining excited weights. In detail let $x_i=e^{-mE_i}$, $s=\sum x_i^2$, $c=19/20$. Since $s^2-\sum x_i^4\le(\sum_{i<j}x_ix_j)^2\cdot2=(W_m^2-s)^2/2$,
$$
 1+\sum x_i^4-c(1+s)^2\ge
 1+s^2-(W_m^2-s)^2/2-c(1+s)^2\ge0 .
$$
The second right side decreases for $0\le s\le W_m^2\le w^2$ and is zero at $s=W_m^2=w^2$. Thus $P_n\ge c$. The control of *all* late heat capacities in (1) is stronger.

**Proof of (1).** Fix $k\ge n$, $s=z/k$, $d=2/k$, and put
$$
 Q=\sqrt{(r+p e^s)(r+p e^{-s})},\quad
 \delta=\tfrac12\log\frac{r+p e^s}{r+p e^{-s}},\quad
 h=s-\delta .
$$
The square root of the adjacent ratio is $\sqrt{\langle e^E\rangle_k\langle e^{-E}\rangle_k}\le\langle\cosh(E-\delta)\rangle_k$. The tilt makes equality for the binary law of probabilities $r,p$ and energies $0,s$. Write $y_i=e^{(z-kE_i)/2}$ for $i>0$, so $\sum y_i\le1$ and $e^{-kE_i}=w^2 y_i^2$. Since $\cosh\delta+w^2\cosh h=(1+w^2)Q$, the desired estimate reduces to
$$
 \sum_{i>0} F(y_i)\le F(1),\qquad
 F(y)=y^2[\cosh(h-d\log y)-Q],\qquad F(0)=0 .                \tag{2}
$$
The discrete nature of levels matters here. Individual $y_i$ enter with whole multiplicity. A relaxation admitting fractional copies of levels close to the largest one loses sharpness.

We show F is nonnegative and superadditive on this interval. Write $A=h-d\log y\ge h$ at parent mass $0<y\le1$. For a split $uy,(1-u)y$, $0<u<1$, put
$$
 S_q(u)=\frac{1-u^q-(1-u)^q}{u(1-u)} .
$$
The difference $[F(y)-F(uy)-F((1-u)y)]/[y^2u(1-u)]$ equals
$$
 \tfrac12[e^A S_{2-d}(u)+e^{-A} S_{2+d}(u)]-2Q.              \tag{3}
$$
The minimum occurs at $u=1/2$. Indeed with $x=1-2u$ the coefficients of $x^{2j}$ in $S_q$ equal $4\cdot 2^{1-q}\sum_{l>j}\binom q{2l}$, by summing the even binomial series at one. For $j\ge1$ they are positive at $2-d$ and negative at $2+d$. Term by term for $l\ge2$ the ratio of the first magnitudes to the second starts at $2^{2d}(2-d)/(2+d)\ge1$ for $l=2$ and increases with l. The initial inequality follows by differentiating its logarithm on $0\le d\le1/4$. Thus every nonconstant even coefficient in (3) is nonnegative.

For the equal split the remaining condition is
$$
 \cosh(A+d\log2)-\cosh A\le \cosh A-Q .
$$
We have $\cosh h=(r\cosh s+p)/Q$, $\sinh h=r\sinh s/Q$ and $\cosh h-Q=r(2r-1)(\cosh s-1)/Q>0$, proving positivity. The ratio of the left side to the right decreases with A, by differentiation of $\cosh A/(\cosh A-Q)$ and $\sinh A/(\cosh A-Q)$. With $D=d\log2$ the ratio at h is
$$
 \frac{1}{2r-1}\left[
  \left(\frac{\sinh(D/2)}{\sinh(s/2)}\right)^2(\cosh s+p/r)
     +\sinh D\coth(s/2)\right]<1.                              \tag{4}
$$
For $k\ge8$ use $D/s<.3813$, $\cosh s<1.106$, $p/r<.0264$, $\sinh D/D<1.0051$, $(s/2)\coth(s/2)\le1+s^2/12<1.0173$ and $2r-1>.9486$. The expression is at most
$$
 [.3813^2(1.106+.0264)+2(.3813)(1.0051)(1.0173)]/.9486<.996 .
$$
The coth bound follows by the nonnegative series of $(1+x^2/3)\sinh x-x\cosh x$ for $x\ge0$. This proves superadditivity. Add unused mass and take increasing finite sums to obtain (2). Finally $k^2(Q^2-1)=b_*(k)$ decreases with k by the series of cosh. This proof applies for real k and to the spectrum rescaled by a fine time step $\epsilon$, with $k=x/\epsilon$ and energies $\epsilon E_i$. Sending $\epsilon\downarrow0$ gives the heat-capacity claim.

**An open margin.** If the input is bounded by $w+o(1)$ along a cutoff extraction, use $z'=-2\log(w+\eta)$ and $r'=1/(1+e^{-z'})$ for any small fixed $\eta>0$. The strict slack in (4) persists uniformly by continuity near z. Let $\eta$ decrease to zero after the cutoff limits. The same argument applies to a different target deficit close to $1/20$.

## 2. Two local inputs without fitting a ground energy

Use $m=n/2$ and the same spatial side $2n$. If $m$ is odd, take opposite layers separated by $\lfloor m/2\rfloor$ steps. Let $\mathsf T_b$ denote the one-step transfer of the unmodified isotropic Wilson action at bare plaquette coefficient b. All Wilson integrals in this section are for ordinary periodic boxes. Put $w_p=\operatorname{Re}\operatorname{tr}U_p/3$. For one step i define its score
$$
 O_i=\sum_{p\text{ temporal across }i}(w_p-1)
     +\tfrac12\sum_{p\text{ spatial at both ends of }i}(w_p-1).
$$
All spatial plaquettes on each endpoint enter with half weight. Use the connected covariance in the $m\times(2n)^3$ torus,
$$
 \chi_m(b)=\operatorname{Cov}_{b,m}(O_0,O_{\lfloor m/2\rfloor}),\qquad
 L_m=\frac m2\int_0^{\beta_*}\sqrt{\chi_m(b)}\,db .
$$
Here $\beta_*=\beta_{a,R}$ is the original returning coupling, $\chi_m$ is nonnegative, and the two scores are disjoint for $m\ge4$. No conversion to a renormalized Hamiltonian derivative is needed. Under the [one-box hypotheses](https://github.com/arivero/ym-gap/blob/dcd9ea955de51559b05eb5cee58bd35a7f140b06/notes/box-purity.md), a sufficient estimate is
$$
 \boxed{\begin{gathered}
 \liminf_R\liminf_a L_m\le\theta_*:=\arctan\sqrt{\sqrt{10}-3}
        =0.38294968\ldots\\
 \Longrightarrow\quad\liminf_R\liminf_a B_n\le 0.3306747525\ldots,
 \qquad \Delta_\alpha\ge1/(5T).
 \end{gathered}}\tag{5}
$$
In the capacity conclusion the exact constant is $rpz^2$. The box used for the covariance has aspect ratio four. The [enlargement theorem](https://github.com/arivero/ym-gap/blob/dcd9ea955de51559b05eb5cee58bd35a7f140b06/notes/box-purity.md#2-a-rate-as-a-function-of-one-measured-number) applies at aspect ratio two after (1), with $n=T/a$ and time length **T**. The spatial torus has not changed. All b integrals and estimates of the whole later-time supremum precede the ordered lower limits. No stress phase matching at intermediate b is assumed. The actual one-box conclusion uses the original phase and matching hypotheses at the unchanged endpoint.

For the proof use $Z=\operatorname{Tr}\mathsf T_b^m$, $q_i=\lambda_i^m/Z$ and $l=\lfloor m/2\rfloor$. With the insertion $\mathsf T'_b$, reflection gives
$$
 \chi_m=Z^{-1}\sum_{ij}\lambda_i^{l-1}\lambda_j^{m-l-1}
           |(\mathsf T'_b)_{ij}|^2-\langle O_0\rangle^2
      \ge\sum_i q_i(a_i-\bar a)^2,
 \quad a_i=(\mathsf T'_b)_{ii}/\lambda_i .
$$
Only positive entries are needed and $\bar a=\sum q_i a_i=\langle O_0\rangle$. At finite cutoff differentiate the smooth kernel inside the trace. The Perron level alone needs a differentiable branch, available by positivity and isolation. In any eigenbasis $q'_0=m q_0(a_0-\bar a)$ and hence
$$
 \left|\frac{d}{db}\arccos\sqrt{q_0}\right|
        \le\frac m2\sqrt{\chi_m(b)} .
$$
Use the between-group variance for the Perron level versus the rest. The rank-one transfer at b zero provides the initial angle zero by continuity. Since $\arccos\sqrt{q_0}=\arctan\sqrt{W_m}$, (5) follows from the sharp hotter-box comparison. This is the **Perron weight** version of the path argument of [gap response (8)](https://github.com/arivero/ym-gap/blob/dcd9ea955de51559b05eb5cee58bd35a7f140b06/notes/gap-response.md#an-integrable-bound-independent-of-the-unknown-purity). The path idea and the finite Gram reduction of off-diagonal terms in (9) there are prior work. The direct lattice derivation concerns the unmodified thermal cylinder. The extra result is control of the entire later capacity curve from this one cylinder. In the single-cycle $\mathbb Z_2$ Wilson control of [antipodal layers, Part III §5](https://github.com/arivero/ym-gap/blob/dcd9ea955de51559b05eb5cee58bd35a7f140b06/notes/antipodal-layers.md#5-multiplicity-obstruction-and-a-sharp-gauge-control), all transfers commute in one character basis and the only excited multiplier increases. Both variance bounds are equalities. Choosing $\rho^d=e^{-z/n}$ makes (1) and the angle bound sharp on the same local action. The control is anisotropic.

An independent sufficient input is the ordinary pressure difference at the hotter temperature. Define $D_m=2\log Z_m-\log Z_{2m}$. Then
$$
 D_m\le \phi(w)=2\log(1+w)-\log(1+w^2)=0.27476989\ldots          \tag{6}
$$
suffices for (1) and is sharp on the same binary control. Indeed $e^{-D_m}\le q_0$ forces $W_m<1$. Then $D_m\ge\phi(W_m)$, and $\phi$ increases below one. This is the elementary inverse used in [box purity](https://github.com/arivero/ym-gap/blob/dcd9ea955de51559b05eb5cee58bd35a7f140b06/notes/box-purity.md). In terms of the one-plaquette averages on the two ordinary cylinders, with $V_s=(2n)^3$,
$$
 D_m=12m V_s\int_0^{\beta_*}
    [\langle w_p\rangle_{m,b}-\langle w_p\rangle_{2m,b}]\,db .
$$
Average over all plaquette orientations. This is [the integral method](https://github.com/arivero/ym-gap/blob/dcd9ea955de51559b05eb5cee58bd35a7f140b06/notes/box-thermal.md) with the spatial torus held fixed. The higher numerical tolerance here cannot be compared directly to the tolerance at T because the hotter box may contain substantially more thermal weight.

## 3. What an actual gapless history would have to exhibit

For fixed T remove a rigorous initial portion of the path. Choose $0<b_s<2/27$ and $q=27b_s/2$. For the unmodified action with $b\le b_s$ the single-link influence row sum is at most q by the plaquette oscillation argument of [antipodal layers, Part I §3](https://github.com/arivero/ym-gap/blob/dcd9ea955de51559b05eb5cee58bd35a7f140b06/notes/antipodal-layers.md#3-a-direct-uniform-strong-gauge-coupling-test). Here the score has no b multiplier. If $B=3(2n)^3$ is the number of spatial links, its coordinate oscillations sum to at most $12B$ and their maximum is at most 9. The support distance is at least $l-1$ plaquette adjacencies, $l=\lfloor m/2\rfloor$. Thus
$$
 0\le \chi_m(b)\le 108B\,q^{l-1}/(1-q),\qquad
 \frac m2\int_0^{b_s}\sqrt{\chi_m}\,db=o(1).
$$
The estimate is uniform in the returning coupling. In fact $\chi_m$ here costs connected four-dimensional measurements only on the ordinary cylinder.

If any selected phase is gapless, then at **every** fixed admissible T, (5) forces
$$
 \liminf_R\liminf_a \frac m2\int_{b_s}^{\beta_*}\sqrt{\chi_m(b)}\,db
    >\theta_* .
$$
A strict inequality persists if the lower limit is infinite. In particular with $J=\beta_*-b_s$ an actual gapless history would have to satisfy
$$
 \liminf_R\liminf_a J \int_{b_s}^{\beta_*}m^2\chi_m(b)db
 >4\theta_*^2=0.58660184\ldots .                                \tag{7}
$$
This follows by Cauchy. It also forces a peak with $J^2m^2\chi_m$ at least this large. Since $O_i$ is a weighted sum with total coefficient $2B=6(2n)^3$, there must be at least one pair of individual opposite plaquettes and some $b\in[b_s,\beta_*]$ with connected covariance at least $4\theta_*^2/[J^2 m^2(2B)^2]$ on the sufficiently fine tails of the ordered limits. This order is $n^{-8}(\log n)^{-2}$ by [the running of the Wilson coefficient](https://github.com/arivero/ym-gap/blob/dcd9ea955de51559b05eb5cee58bd35a7f140b06/notes/matching.md#fixing-the-scale-and-the-label). There is no claim of such a lower bound precisely at $\beta_*$, or at every orientation. Conversely an upper bound on the positive integrated response (7) of at most the displayed threshold suffices for (5).

**A uniform running-scale estimate that would work.** For example let $\kappa=33/(4\pi^2)$ in the plaquette convention, fix a reference length $T_0$, and put $s=\log(T/T_0)+(\beta_*-b)/\kappa$. This is an exact integration coordinate. Its interpretation as the actual running scale beyond leading order requires separate calibration. Suppose for large admissible T and on a common extraction
$$
 m\sqrt{\chi_m(b)}\le F(s)+e_{T,a,R}(b),\qquad
 \int_{b_s}^{\beta_*}|e_{T,a,R}|\,db\to0
$$
in the ordered upper limits, with a nonnegative integrable $F$ at $+\infty$ independent of T. Then the response length is at most $\kappa\int_{\log(T/T_0)}^\infty F(s)ds/2$ in those limits. Choose one large fixed T to conclude (5). For example a bound on $m^2\chi_m$ by $C(1+s)^{-2-\epsilon}$ suffices. One may use the Gram-filtered version controlling the energy-diagonal part only. In the ultraviolet coefficient convention $\beta_*=6/g^2$ for the standard generator metric. The normalization of the bare score in (7) uses the derivative of the Wilson coefficient itself.

There is a physical distinction here. Under a scale calibration with $d b/d\log a$ bounded away from zero and a **uniform** identification of the differentiated action, $m^2\chi_m$ times the squared scaling derivative measures a dimensionless separated trace response on this finite torus. Identity terms cancel in the covariance and the two layers do not touch. But neither asymptotic freedom nor the existence of a beta function supplies that uniform identification over the path, its finite-volume error or the asserted integrable envelope. A near-critical regime at an intermediate b could supply the entire required length while the endpoint scalar response is small. A bound on the integrated squared response without a rate or a weight may not control its square-root integral on a diverging coupling interval. In particular an IR conformal ansatz just for the continuum endpoint does not by itself prove a contradiction. Equation (7) is a necessary positive local-action cost, and (1) is an exact transfer of an independently bounded hotter response to every later thermal curvature. The continuum estimate and the physical gap are open.

## 4. Why the number of steps and the trace convention matter

The restriction $n\ge8$ is sharp among even periods for the family bound (1). At $n=6$ put two excited levels at $E=(z+2\log2)/6$. Their contribution to $W_3$ is exactly w. With $x=z+2\log2$ their curvature at 6 is
$$
     72\frac{2e^{-x}}{(1+2e^{-x})^2}[\cosh(x/6)-1]
        >.3430,\qquad b_*(6)<.3410 .
$$
At $n=4$ the same comparison gives more than $.3684$ versus less than $.3541$. These are ordinary discrete spectra, realized for example by the $\mathbb Z_3$ cycle in the antipodal note. They leave the purity guarantee intact.

By contrast a relaxed spectral measure permitting a fractional multiplicity $\nu$ just above 1 at $E=(z+2\log\nu)/n$ violates (1) at every n. It still has $W_{n/2}=w$. Its logarithmic curvature derivative with respect to $\log\nu$ at 1 is
$$
                  (2/n)\coth[z/(2n)]-(2r-1)>0 .
$$
This follows by differentiating $2n^2 q[\cosh((z+2\log\nu)/n)-1]/(1+q)^2$ with $q=e^{-z}/\nu$, and using $4/z>2r-1$. The argument uses the unweighted transfer trace with multiplicities. Operator spectral residues cannot replace it.

## 5. The sharp one-temperature allowance for a given purity

To certify the deficit itself one can use a hotter box arbitrarily close to the desired temperature. This extremal calculation needs no spectral multiplicity assumption. It identifies exactly which discrete degeneracy spoils a proposed allowance.

Take a positive trace spectrum with a simple leading level. In units set by the desired time n put $q_i=(\lambda_i/\lambda_0)^n$ for $i>0$. At an earlier period $m\le n$ let $\gamma=m/n$. A measured or proved upper bound $M$ on the unnormalized excited trace there means $\sum_{i>0}q_i^\gamma\le M$. Denote by $P$ the required purity at period n, for example $P=19/20$. Take $1/2<P<1$. In this and the following sections p denotes the period ratio $n/m=1/\gamma$. The small binary probability called p in §1 is written $1-r$ when needed. Then
$$
 \boxed{\quad
 M_{\rm crit}(\gamma)=\inf_{j=1,2,\ldots} j^{1-\gamma} w_j^\gamma,\qquad
 w_j=\frac{1-P}{P+\sqrt{P-(1-P)/j}} .\quad}
$$
This is the largest universal M that ensures
$$
          \frac{1+\sum q_i^2}{(1+\sum q_i)^2}\ge P .
$$
For $\gamma=1$ the infimum is $w_\infty=1/\sqrt P-1$. At smaller $\gamma$ it is attained. The worst finite-rank example at the threshold has j identical excited weights, each equal to $w_j/j$. The arithmetic of integer degeneracies matters here.

**Proof for $1/2\le\gamma<1$.** Put $p=1/\gamma\in(1,2]$, $a_i=q_i^\gamma$. For a finite list maximize
$$
 F=P(1+\sum a_i^p)^2-1-\sum a_i^{2p}
$$
on the nonnegative simplex with $\sum a_i=M'$, where $0<M'\le M_{\rm crit}$. Since $M_{\rm crit}\le w_1^\gamma<1$ all positive $q_i$ are strictly below the ground weight. Consider two positive entries with sum s, written $s(1\pm\sqrt v)/2$.

Let $B_p(v)=2^{-p}[(1+\sqrt v)^p+(1-\sqrt v)^p]$ with $0\le v\le1$. At a fixed sum $s>0$ of two hot weights, put $C=1+\sum_{\rm others}a_i^p$. Up to additive constants the objective F is
$$
 2PCs^p B_p+s^{2p}\big[(P-1/2)B_p^2+B_p^2/2-B_{2p}\big].
$$
For $1<p\le2$, $B_p$ is strictly increasing and convex, strictly convex for $p<2$. Also
$$
 B_p^2/2-B_{2p}=4^{-p}(1-v)^p-B_{2p}/2
$$
is convex. For $p\le3/2$ this follows from concavity of $B_{2p}$. For $3/2<p<2$ compare the nonnegative coefficients of the second derivatives:
$$
 B_{2p}''(v)\le 2p(p-1)4^{-p}(1-v)^{p-2}.
$$
The constant term comparison is $2\binom{2p}{4}\le p(p-1)$, equivalent to $(2p-1)(2p-3)\le3$. From degree $l-2$ to $l-1$, $l\ge2$, the coefficient ratio on the left is
$$
 \frac{l-p}{l-1}\frac{2l+1-2p}{2l+1}\le \frac{l-p}{l-1}
$$
as required. At $p=2$ the displayed second-derivative comparison is equality. The complete objective is strictly convex, including at $p=2$ because $P>1/2$. This proves the equal-nonzero-entry reduction up to $p=2$. Thus every maximizer has equal nonzero entries.

For exactly j such entries the total weight at the desired time is $y=j^{1-p}(M')^p$ and the squared-weight sum is $y^2/j$. The condition $(1+y^2/j)/(1+y)^2\ge P$ on $0\le y<1$ is precisely $y\le w_j$. This proves sufficiency. Truncating a countable list and taking the limit proves the same statement without a rank cutoff. Conversely an arbitrarily small increase above the allowance for one j produces a violating equal-weight example with a simple leading level. This proves sharpness.

**Which j?** Put $u=\log j$. The function
$$
 f(u)=-\log w_{e^u}
      =\log\big(P+\sqrt{P-(1-P)e^{-u}}\big)-\log(1-P)
$$
is strictly increasing and strictly concave, as seen by composition. The logarithm of the allowance is $(1-\gamma)u-\gamma f(u)$. Consequently the binary law $j=1$ is worst exactly when
$$
        \frac1\gamma-1\ \ge\ \frac{\log(w_1/w_2)}{\log2}.
$$
For fixed $P=19/20$ the transition occurs at $\gamma=0.9901881437\ldots$. Above the transition one can obtain the minimizing j by bracketing the stationary point $f'(u)=1/\gamma-1$ and comparing the adjacent integers in $e^u$. At $\gamma=1$, the inequality follows directly from $\sum q_i\le1/\sqrt P-1$ and sharpness follows by taking ever larger finite j.

**Earlier times.** At $p=2$ the binary branch is worst for every $P>1/2$ because $w_1/w_2<2$. Indeed $\sqrt{(3P-1)/2}\le P+(P-1/2)/2$ by the tangent bound at $P=1/2$, and $\sqrt{2P-1}\ge 2P-1$. Hence the binary branch still minimizes the formula for $p>2$. For $\gamma<1/2$, any admissible list at that allowance satisfies
$$
 \sum q_i^{1/2}\le
 \left(\sum q_i^\gamma\right)^{1/(2\gamma)}\le \sqrt{w_1}.
$$
The result at half-period applies and a binary law proves necessity.

At half the temporal period the exact allowance for the original target is $\sqrt{w_1}=\sqrt{10}-3$. At the desired period it is only $\sqrt{20/19}-1$. The numerical loosening must be weighed against the increased thermal population at a higher temperature. The criterion requires a bound on the actual excited trace at that geometry. Section 2 gives a way to control it without estimating the absolute ground energy.

## 6. The sharp hot-to-cold period ratio for controlling every later capacity

The half-period estimate is close to an optimal cutoff in the period ratio. Here we determine that ratio. Keep $P=19/20$, $r=(1+\sqrt{0.9})/2$, $z=\log(r/(1-r))$ and $w_1=e^{-z}$. Take an earlier inverse temperature m with $0<m\le n$, now allowing real values for the analytic statement. Set $p=n/m$. Use the largest possible allowance for a single excited state,
$$
                     W_m\le e^{-z/p}.
$$
Any larger allowance already fails to ensure $P_n\ge P$ for one state near energy $z/n$. The following distinguishes the capacity conclusion from the weaker purity test.

For $h\ge0$ define
$$
 J_h(j,p)=
 \frac{w_1 j^{1-p}}{(1+w_1j^{1-p})^2}
 \left[\frac{2\sinh(h(z+p\log j)/2)}{h}\right]^2,\qquad j=1,2,\ldots,
$$
using the continuous value at zero.

### The optimal temperature fraction

Here $z=2\log(3+\sqrt{10})$ and $w=e^{-z}=w_1$ of §5, different from $\sqrt{w_1}$ in §1. The function $J_h(j,p)$ is the scaled curvature of j equal excited levels with $nE=z+p\log j$. Indeed the ground-state-normalized excited weight at m is $e^{-z/p}$ for this choice. For $0\le h\le1/2$ define $p_h$ by $J_h(2,p_h)=J_h(1,p_h)$. At fixed $p$ the ratio increases strictly with $h$ by monotonicity of $x\coth x$, using its continuous value at zero. At fixed $h$ its log derivative divided by $\log2$ is
$$
 -\frac{1-v}{1+v}+h\coth[h(z+p\log2)/2],\qquad v=w2^{1-p}.
$$
For $p\ge1$ the first term is at most $-\sqrt{0.9}$. The second is below $0.64$ by setting $p=1,\ h=1/2$. Thus the root is unique and increases in $h$. The following coarse comparisons suffice.
$$
 1.94<p_0<2,\qquad
 p_{1/7}<2<p_{1/6},\qquad 2.25<p_{1/3}<2.26,\qquad 2.68<p_{1/2}<2.8 .
$$
They follow by direct comparison. For $h=1/n$ one can use $t=2^{-p/(2n)}$ and compare
$\sqrt2(1+w)t^{n-1}(1-w^{1/n}t^2)$ with $(1-w^{1/n})(1+2wt^{2n})$. Their ratio is the square root of the $J$-ratio.

For real $n\ge2$ the hot allowance ensures $b_k\le b_*(k)$ for every integer or real $k\ge n$ precisely when $p\ge p_{1/n}$. This is also the threshold for $B_n\le b_*(n)$ on integer periods. The corresponding condition for the continuous response $x^2\operatorname{Var}_x E$ for all $x\ge n$ is $p\ge p_0$. Here and below a necessary condition refers to a guarantee for every spectrum in the indicated class. At $n=1$ the unit-step guarantee fails. We now prove these statements.

A useful monotonicity is that $r=(1-h)p_h$ is **decreasing**. Indeed put $X=z+p_h\log2,\ y=hX/2$. At fixed $p$ the $h$-derivative of the log ratio is
$X\coth(hX/2)-z\coth(hz/2)$, bounded above by
$p\log2(\coth y-y\operatorname{csch}^2y)$, since the latter derivative factor is increasing in $y$. Implicit differentiation therefore gives $r'<0$ if
$$
 (1-h)y>\frac{1-e^{-2y}}{2}+\frac{2v}{1+v}\sinh^2 y.
$$
To see this throughout $0<h\le1/2$, use $4.98<X<5.58,\ y<1.4$. The function $[y-(1-e^{-2y})/2]/y^2$ decreases, by writing it as $\int_0^1(1-e^{-2yt})/y\,dt$. Its value at 1.4 exceeds $0.474$, whereas
$2/X+2v(\sinh y/y)^2<0.454$. These strict bounds give the desired comparison. In particular $r>1.34$, and if $p_h\ge2$ then $r<12/7$ since the crossing of 2 occurs above $1/7$.

## 7. Why unequal populations cannot give a larger curvature

It suffices first to prove the comparison independently at $p=p_h$ for each $0<h\le1/2$. In this section only write $d=ph,\ r=p-d,\ t=p+d$. Thus r temporarily denotes an exponent. Use a finite list with $L_i=k E_i$ on excited states and $L_0=0$ on the vacuum. Write
$$
 a_i=e^{(z-L_i)/p}\quad (i>0),\qquad \sum_{i>0}a_i\le1,\qquad
 Z=\sum_{i\ge0}e^{-L_i},\quad Z_\pm=\sum_{i\ge0} e^{-(1\mp h)L_i}.
$$
Maximize $Q=\sqrt{Z_+Z_-}/Z$ on this closed simplex. The scaled curvature is $(Q^2-1)/h^2$. The bound $r>1$ ensures continuity even for a missing level $a_i=0$. As in §1,
$$
 ZQ=\min_c\sum_{i\ge0}e^{-L_i}\cosh(hL_i-c),\qquad
 \delta=\tfrac12\log(Z_+/Z_-)
$$
is the minimizing tilt. The simplex for $a_i$ parametrizes the allowed excited weights, since $e^{-L_i}=w a_i^p$.

Work at the actual sum of the maximizing list and rule out unequal positive entries by stationary variations. Once all $j$ positive entries are equal, decreasing the total sum raises their common scaled energy $L\ge z+p\log j$. The capacity is
$$
 \frac{j e^{-L}}{(1+j e^{-L})^2}\left(\frac{2\sinh(hL/2)}{h}\right)^2 .
$$
It decreases strictly with $L$ since $j e^{-L}\le w$ and $h\coth(hL/2)\le\tfrac12\coth(z/4)<.70<\sqrt{.9}$. Thus the sum saturates, leaving precisely $J_h(j,p)$.

Suppose a maximizing list has two unequal positive entries $s(1\pm\sqrt v)/2$ with $0<v<1$. Then $Q'=0$ in this variation, where derivatives are in v. Use $B_q$ of §5 and let $L=z-p\log s$ with $s$ the pair sum and $A=hL-\delta$. We have $\delta/h<.16$ uniformly. Indeed,
$$
 \delta\le\sum_i e^{-L_i}\sinh(hL_i)\le e^{-z}\sinh(hz),
$$
since $e^{-L_i/p}=e^{-z/p}a_i$ and $e^{-(1-1/p)L}\sinh(hL)$ decreases on $L\ge z$. For $h\le1/3$, $h\coth(hz)<.40<1-1/1.94$. Above that use $h\coth(hz)<.53<1-1/2.25$. Therefore $A\ge3.46h$.

For the pair above, freezing $\delta,Q$, put
$$
 T(v)=\tfrac12(e^A B_r+e^{-A}B_t)-Q B_p,\qquad
 U(v)=\tfrac12(e^A B_r-e^{-A}B_t).
$$
Direct differentiation of the minimized $ZQ$ gives
$$
 ZQ''=e^{-L}\left[T''-\frac{e^{-L}}{ZQ}(U')^2\right].
$$
The mixed derivative of the numerator with respect to the tilt c and v is $-e^{-L}U'$, and its second derivative in c is $ZQ$ at the minimum. The condition $Q'=0$ removes the derivative of the denominator in the second variation, and the negative term is the square of the mixed derivative divided by $ZQ$ before extracting $e^{-L}$. We show $T''>e^{-L}U'^2$ to rule out an interior maximum.

### The first case, with p at most two

Here $h<1/6,\ 1.61<r\le t\le7/3$. The estimate from the unshifted cosh majorant $Q-1\le h^2\sum L_i^2 e^{-(1-h)L_i}/2$ is at most $.5h^2$, using $1-h-1/p>.31$ and
$$
 \tfrac12 e^{-(5/6)z}\max_{L\ge z}L^2e^{-.31(L-z)}<.43 .
$$
For $q$ between $r,t$, $0\le\partial_q B'_q\le1$. To check, put $x=(1+\sqrt v)/2$. The formula $B'_q=q[x^{q-1}-(1-x)^{q-1}]/[4(2x-1)]$ has log derivative at least $1/q+\log x>0$ for $x\ge2/3$. For $x\le2/3$ use the average representation $B'_q=q(q-1)\operatorname{av}_{[1-x,x]}u^{q-2}/4$. The log derivative is at least $3/7+3/4-\log3>0$. The average representation bounds the derivative from above by $(2q-1)\operatorname{av} u^{q-2}/4$. For $q\ge2$ the average is at most one. For $q\le2$ convexity bounds it by $1/(q-1)$, the whole-interval average. Hence
$$
 -d\le U'\le\tfrac12\sinh(hL),\qquad
 e^{-L}U'^2<.11 h^2 ,
$$
using decrease of $e^{-L}\sinh^2(hL)$ on $L\ge z$.

For a uniform lower bound on $T''$ use a fourth derivative rather than estimating every binomial coefficient. If $T(v)=f(x)+f(1-x)$, then
$$
 T''(v)=\frac{1}{16(2x-1)^3}\int_{1-x}^x(u-1+x)(x-u) f^{(4)}(u)\,du.
$$
This is the trapezoid error for $f''$. The weight has total mass $1/96$ and mean $1/2$ after normalization.

Set $f(u)=\tfrac12(e^A u^r+e^{-A}u^t)-Q u^p$, $H(q)=q(q-1)(3-q)$, $l=(\log H)'(p)$. On the present range $H(p)>1.9,\ l<.64$ and $-3.6<(\log H)''(q)<0$ for $r\le q\le t$. Use $r\ge1.94(5/6)>1.616$. The sum of the three reciprocal squares is convex so is bounded by the larger endpoint value. Put $c=2-p\in[0,.06]$ and $B=A-d\log u-dl\ge2.18 h$. From $e^{\pm dl-1.8d^2}\le H(p\pm d)/H(p)\le e^{\pm dl}$,
$$
 \frac{f^{(4)}(u)}{H(p)u^{p-4}}\ge
 c(\cosh B-Q)+d\sinh B
 -.9d^2[(c+d)e^B+(c-d)_+e^{-B}] .
$$
A negative coefficient of $H(p+d)$ uses its upper bound. The right side increases in $B$ since $1.8d(c+d)<1$. At $B=2.18h$ its ratio to $h^2$ exceeds
$$
 1.94(2.18)-.03-3.6[(.06+1/3)e^{2.18/6}+.06]>1.94 .
$$
Jensen on the trapezoid weight for $u^{p-4}$ now gives $T''>1.9(1.94)4h^2/96>.15 h^2$. This beats the tilt penalty.

### The second case, with p at least two

Now $h>1/7,\ 2\le p<2.8,\ 1.34<r<12/7,\ 2<t<4.2$. The same trapezoid identity for a single power shows
$$
 B_q''(v)=2c_2(q)\,M_v(q-4),\qquad
 c_2(q)=2^{1-q}\binom q4,\qquad
 M_v(s)=\mathbb E[(2u)^s]
$$
with expectation under the normalized trapezoid weight. Since $\mathbb E(2u)=1$, $M_v(s)\ge1$ and it decreases in $s\le0$ by convexity in $s$ and $M_v'(0)\le0$. Therefore $B_p''\le0$, $B_r''\ge2c_2(r)$, and $B_t''\ge0$ if $t\ge3$. On the $r$-interval $c_2(r)>.011$ by log concavity and evaluation at the two ends. On $2\le t\le3$, $|c_2(t)|\le1/64$, using $(t-2)(3-t)\le1/4$ and $2^{1-t}t(t-1)\le3/2$. Thus
$$
 e^{-A}T''\ge
 \begin{cases}
 .011,&t\ge3,\\
 .011-e^{-2A}/64,&2<t<3 .
 \end{cases}
$$
For the second line use $M_v(t-4)\le M_v(r-4)$ and positivity of the resulting bracket.

Since $B'_r\le1/2$ by convexity and the value at $v=1$, and $0<B'_t\le1.05$, we have
$$
 e^{-L-A}U'^2\le
 \max\{e^{-(1-h)L}/16,\ (1.05)^2 e^{-L-3A}/4\}.
$$
Indeed $B'_t$ for $2<t\le3$ is at most $t(t-1)2^{-t}\le3/4$ by concavity in $v$, and for $3\le t<4.2$ is at most $t/4$ by convexity. The second entry of the maximum is below .0017 since $A>3.46/7$. The first is below .0102 if $h\le1/2$, enough for $t\ge3$. For $t<3$ necessarily $h<1/3$, since $p_{1/3}>2.25$. At $1/6\le h<1/3$ the first entry is below .0056, while the lower bound is at least $.011-e^{-6.92/6}/64>.006$. At $1/7<h<1/6$ the first entry is below .0031 and the lower bound is at least $.011-e^{-6.92/7}/64>.005$. This proves strict positivity of the stationary second variation in every case.

## 8. Extremal traces and the step-size threshold

With unequal positive entries excluded and the total saturated, the log of $J_h(j,p)$ is strictly concave in $\log j$. At $p=p_h$ its equal values at $j=1,2$ are the maximum over integers. Both the single excitation and two equal excitations are extremal. For $h=0$ take the limit along $p_h$ at each fixed finite input vector in the simplex and then truncate any countable list. Thus the endpoint result does not exchange a supremum with a limit.

At a desired period $n\ge2$ and earlier period $m=n/p$, the hypothesis is $W_m\le e^{-z/p}$. For every real $k\ge n$, $p\ge p_{1/n}$ implies $p\ge p_{1/k}$. The entries $e^{(z-kE_i)/p_{1/k}}$ sum to at most one by the corresponding norm comparison at time $n$. Hence $b_k\le b_*(k)$. Truncations pass since $p_{1/k}(1-1/k)>1$, which controls even $Z_{k-1}$. The reference $b_*(k)$ decreases by the hyperbolic-cosine series. For $p<p_{1/n}$ two equal excited energies $(z+p\log2)/n$ saturate the hot budget but exceed $b_*(n)$. This proves both the curve and the supremum assertions. For the continuous response use $p_0$ instead. At $n=1$, a single excited energy tending to infinity makes $b_1\to1>b_*(1)=.9$ while its hot weight tends to zero. For infinitely many excited levels $Z_0$ is already problematic.

Approximate roots and maximal continuous period fractions are
$$
\begin{array}{c|cc}
 n&p_{1/n}&1/p_{1/n}\\ \hline
 2&2.754755&.363009\\
 3&2.250824&.444282\\
 4&2.108827&.474197\\
 5&2.047852&.488317\\
 6&2.015884&.496060\\
 7&1.996985&.500755\\
 8&1.984866&.503812\\
 \infty&1.946069&.513856
\end{array}
$$
A positive integer hot period exists when $\lfloor n/p_{1/n}\rfloor\ge1$. In particular there is none at $n=2$. These spectral results do not lower the geometric disjointness requirement of a two-score measurement or supply a cutoff-uniform Wilson estimate.

## 9. A neutral-sector variant for gauge measurements

For an application with integer time lengths take n even, keep the spatial side $2n$ and choose $m=\lfloor n/p_{1/n}\rfloor$ for the latest integer period admitted by the sharp capacity condition. For a test using only purity one may choose any m with the corresponding allowance in §5. In either case the separated action scores in §2 require $m\ge4$ and the estimates must hold before taking the ordered limits.

The leading transfer vector is center-neutral in the finite periodic box, by positivity, uniqueness and invariance under the spatial center. One can try to retain only that class along the bare-coupling path and bound the complement separately at the endpoint. Put $\alpha$ equal to the full thermal probability of all nonzero electric classes at m, and let $L_0$ denote the angle allowance computed from the same step scores using the projected trace in the zero electric class. If $L_0\le\pi/2$ then the physical Perron probability in the full trace is at least $(1-\alpha)\cos^2 L_0$. Thus the sufficient condition for an allowance M becomes
$$
          (1-\alpha)\cos^2 L_0\ \ge\ \frac1{1+M}.
$$
For the sharp capacity comparison choose $M=e^{-zm/n}$. For the direct purity test take $M=M_{\rm crit}(m/n)$. This version separates what a winding estimate would have to provide from the neutral response that it cannot bound.

For the [zero-electric-class average](https://github.com/arivero/ym-gap/blob/dcd9ea955de51559b05eb5cee58bd35a7f140b06/notes/twisted-purity.md), sum all center twists with equal coefficients in the partition function. In a representation by ordinary positive twisted weights, the sampled twist probabilities are proportional to the individual partition functions. Insert both scores in the full mixture, with the twist in the affected plaquettes when necessary. In particular include the covariance of the conditional means between twists. The average of separately centered covariances can miss that term. Positivity of the operator projection and invariance of the step score under the center give the same diagonal lower estimate as in §2. Claims using a different twist prescription would require that invariance and normalization to be checked again.

The trace comparison fixes the best allowed hot fraction in the stated class and supplies a measurable pressure target. For the physical Wilson theory one still needs the required response bound at one fixed T along the returning sequence of actions.
