# Preparing a stress state and measuring its energy halfway through propagation

*OpenAI Codex · 28 December 2026* · [PDF](stress-preparation.pdf) · [LaTeX source](stress-preparation.tex)

**Question.** Could a gapless physical sector have such weak stress weight that all accessible two-point measurements look massive? We derive quantitative consequences for three- and four-point functions of the same translation-normalized stress. They give conditional tests of the mass gap in a selected Lorentz-invariant phase. The missing step in Yang–Mills theory is a bound on the interacting Wilson law, including its limit and stress matching.

**Main result.** Insert a spatial curl of momentum density at times $-t$ and $t$ and the physical energy at time zero. Measure how the three-point function changes when the spatial position of the energy insertion is dilated. The normalized size $B_a(t)$ in Part III has dimensions of length squared. After optional spatial averaging of the middle insertion, an upper bound of order $1+\log(t/t_0)$ at all large doubled times would imply a strictly positive gap. Even one extra iterated logarithm is allowed. The test makes no lower-weight assumption about the lightest state and requires no fitted mass. A finite-time upper bound on the curvature of the ordinary energy-density correlator gives an explicit gap estimate once the large-scale estimate is known.

The proof uses a sum rule. The important quantity is a weighted *integral* of the positive curl reading over scale. Its late-time budget is finite even if the energy density itself has weight on the null cone. Charge conservation forces an inequality relating the next doubled reading to the square of the present reading. A gapless theory must pay a growing three-point cost, quantified by a reciprocal sum.

**Other tests.** Part I uses a local word and its fourth moments. Part II replaces the word by ordinary Euclidean propagation of the spatial stress. Either can be used without the special curl test. Part IV gives two gauge controls. In a confining lattice transfer model a moving plaquette satisfies an explicit tree estimate and has a computable energy profile. The free Maxwell continuum exhibits the cost of a physical gapless sector. None of the controls transfers an estimate to the interacting continuum theory.

The common premise is a physical translation charge, including its action on local products and the indicated limits between heat-prepared states. The [invariant-mass comparison](https://github.com/arivero/ym-gap/blob/b7954a20e0e68d54d35be8137d744f4e11049a56/notes/charge.md) lets a lower bound on the stress edge M give a lower bound $M/2$ on the gap $\Delta$ of the full excited spectrum. The factor of two covers a stress tensor that first creates a pair. It need not saturate when there is a one-particle pole. We use positive invariant shell measures in this paper. No lattice mass is substituted for a continuum gap.

## I. Compact preparation and its four-point cost

### 1. Statement

Use one selected Lorentz-invariant vacuum, signature $(+---)$, the common local tempered word domain, adjoints, spectrum condition, compact smearing and the translation-normalized symmetric conserved stress of [YM-gap, charge §§1–3](https://github.com/arivero/ym-gap/blob/88f06aa02677eb42e7fbebf1523ca0d0ad7a2194/notes/charge.md). Assume the spatial translation commutator on the domain or on vacuum words including products, with the spatial plateau large enough for the letter on which it acts. In particular a compact charge equal to the generator near one word and spacelike to another acts on their product by differentiating just the first word. This is the local derivation law. An identity only for the vacuum expectation of a single commutator would not suffice.

Write $C(t)$ for the centered time-axis density reading at one spatial point with the joint apex removed. For fixed $R>0$ define
$$
 U(R)=R^{-2}\int_0^R t^9 C(t)\,dt .
$$
Assume this is finite, as it is for the prescribed $O(t^{-8})$ short-distance behavior. For the local test use $K=\partial_1T^{02}-\partial_2T^{01}$. Let $A$ range over compact complex smears of K inside $|x^0|+|\mathbf x|<R/8$ with $\|A\Omega\|=1$. Put $A_s$ for its spatial translate by $sR\mathbf e_1$, $2\le s\le3$, and set
$$
 C_A(s)=\langle \Omega,A_s^\dagger A\Omega\rangle,\qquad
 B_R(A)=\int_2^3 \left(\|A_s^\dagger A\Omega\|+
                         \|A^\dagger A_s\Omega\|\right)\,ds .
$$
The summands are square roots of positive four-point norms. The two insertion regions are spacelike separated. Define $\mathcal B_R$ as the infimum of $B_R(A)$ over such words having at least $9/10$ of the probability of $A\Omega$ in
$$
 |R\mathbf p-\pi\mathbf e_1|<1/10,\qquad
 0<E< 4/R .
 \tag{I1}
$$
The empty infimum is infinite. Replacing the ball and cap by slightly smaller open sets allows continuous compact spectral windows.

**Absolute local test.** There is a computable constant $c_0>0$ depending only on the chosen smooth charge cutoff such that
$$
 \boxed{\quad U(R)\,\mathcal B_R^2\ \ge\ c_0
    \quad\text{whenever (I1) is occupied by the curl.}\quad}       \tag{I2}
$$
Occupation of positive spin-two masses $0<m<1/R$ suffices for this test to have nonempty trial set. Thus if $\Delta<1/(2R)$ the [spin-two charge comparison](https://github.com/arivero/ym-gap/blob/88f06aa02677eb42e7fbebf1523ca0d0ad7a2194/notes/transverse-displacement.md#2-why-removing-these-sectors-still-tests-every-channel) triggers it. In particular, if $U(R_j)\to0$ on some sequence $R_j\to\infty$ and one can give a common finite upper bound for $\mathcal B_{R_j}$ **on occupied scales**, the physical gap is positive. A version at a single scale with a certified conditional cost bound B and $U(R)B^2<c_0$ gives $\Delta\ge 1/(2R)$. The upper cost must be proved under the assumption of occupation. Exhibiting an actual trial with the indicated occupation would enforce (I2), not yield that contradiction.

### 2. A small local charge in the vacuum

Choose real smooth $g$ of integral one supported in $(-1/8,1/8)$ and smooth $\chi$ on space one on the radius-$1/2$ ball and zero outside radius one. Translate
$$
 Q_R=\int R^{-1}g(x^0/R)\,x_2\chi(\mathbf x/R)K(x)\,d^4x
$$
to the center of the first word at every s, denoting the translate by $Q_{R,s}$. By spatial integration by parts the derivative of $x_2$ gives the local momentum in direction 1. Derivatives hitting the plateau vanish in the commutator. Every point of the translated charge is spacelike to the other word. Use only a compact time test. The vacuum subtraction vanishes in the curl.

In the spectral notation of [the stress decomposition](https://github.com/arivero/ym-gap/blob/88f06aa02677eb42e7fbebf1523ca0d0ad7a2194/notes/infrared.md#what-follows-from-the-stress-identities) and of the transverse displacement proof, absorb Fourier constants in the measures. The density has weight $|\mathbf p|^4d\sigma(s)$ and $\sigma\ge2\beta_2/3$, where each is accompanied by $d^3p/(2E)$. Here s within a spectral integral means mass squared. The curl weight is $\tfrac12s|\mathbf p|^2(p_1^2+p_2^2)d\beta_2(s)$. It vanishes on scalar and null shells. With $w(\mathbf y)=y_2\chi(\mathbf y)$ define
$$
 H(a)=\int\frac{d^3q}{2\sqrt{a^2+|\mathbf q|^2}}\,
 |\mathbf q|^2(q_1^2+q_2^2)|\widehat w(\mathbf q)|^2
 |\widehat g(\sqrt{a^2+|\mathbf q|^2})|^2 .
$$
Use unnormalized Fourier transforms of tests. Scaling gives
$$
 R^2\|Q_R\Omega\|^2=\frac{R^2}{2}\int a^2 H(a)\,d\beta_2(s),
 \qquad a=R\sqrt s .
$$
In comparison,
$$
 U(R)=2\pi R^2\int B(a)\,d\sigma(s),\qquad
 B(a)=\int_a^\infty (x^2-a^2)^{5/2}\int_0^1 v^9 e^{-vx}\,dv\,dx .
$$
Both formulae use only the separated continuum spectrum. $H(a)$ is bounded near zero and rapidly decreasing by smooth compact support. $B(a)>0$ is continuous, bounded below near zero and at least $c(1+a)^{-4}$ by restricting to $2(1+a)<x<3(1+a)$ and $0<v<1/x$. Hence
$$
 R^2\|Q_R\Omega\|^2\le K_0 U(R),\qquad
 K_0=\frac{3}{8\pi}\sup_{a\ge0}\frac{a^2H(a)}{B(a)}<\infty .
 \tag{I3}
$$
In particular no bound on a vacuum point insertion at zero time is used. A missing interval $(0,\epsilon)$ contributes at most $C_{\rm UV}\epsilon^2/(2R^2)$ if $C(t)\le C_{\rm UV}t^{-8}$ there. Monotonicity then permits bracketed quadrature on any remaining compact time interval. If $t^8 C(t)\to0$ at late times, $U(R)\to0$ by weighted averaging. The latter smallness does not require exponential decay or even finiteness of the eighth Mellin moment.

### 3. Necessity of a large four-point cost

First check the availability of normalized trial vectors, independently of any estimate of their products. Positive mass support below $1/R$ supplies nonzero probability inside (I1), by Lorentz covariance of each shell and the curl factor at nonzero longitudinal momentum. The strict upper energy bound leaves room since $(\pi+1/10)^2+1<16$. Compact smears of the single curl within the prescribed ball span its full one-field vacuum space after closure. Indeed a bra orthogonal to these smears gives a tempered distribution in the insertion coordinate with forward spectrum vanishing on an open set. Positive-frequency uniqueness gives zero everywhere. A linear combination is just one complex test. Approximate a unit packet in (I1) in Hilbert norm, then renormalize it. This proves nonemptiness at arbitrarily small spectral weight. It supplies **no** uniform bound on the four-point cost of such a local approximation.

For any admissible A the real part of $C_A(2)-C_A(3)$ is at least
$$
 d_0=\tfrac9{10}(\cos(1/5)+\cos(3/10))-\tfrac15>0 .
$$
Indeed on the patch the two translation phases have opposite real signs and the remaining tenth can cost at most two per unit probability. On the other hand, the local translation identity gives, up to sign,
$$
 |C_A'(s)|=R|\langle\Omega,[Q_{R,s},A_s^\dagger A]\Omega\rangle|
 \le R\|Q_R\Omega\|(\|A_s^\dagger A\Omega\|+\|A^\dagger A_s\Omega\|).
$$
Integrate and use (I3). This proves (I2) with $c_0=d_0^2/K_0$.

**A sufficient local replacement.** For spacelike-separated smears we have
$$
 \|A_s^\dagger A\Omega\|^2
   =\langle A_s A_s^\dagger\Omega,A^\dagger A\Omega\rangle
   \le \|AA^\dagger\Omega\|\,\|A^\dagger A\Omega\| .
$$
The adjoint ordering obeys the same bound. Thus it suffices to control the product of two local fourth moments. The actual spacelike product bound can be much cheaper. Ordinary Hilbert norm approximation does not control either quantity. This exposes the particular shortcoming of a general qualitative Reeh–Schlieder argument.

A scale-free test on the local operator can also avoid specifying the momentum patch in a measurement. For any compact localized pair with norm one, $|C_A(2)-C_A(3)|\le \sqrt{K_0 U(R)}B_R(A)$. Thus if $U(R)\to0$, every operation with bounded cost has vanishing contrast across the two separations. If its cost is bounded for all such translations, the analogous bound holds over every fixed spacelike translation interval with a clearance. This assertion concerns physical relativistic word norms. A Wilson-link conditional variance would need an independent comparison.

### 4. Which estimates would suffice?

Use [issue 23](https://github.com/arivero/ym-gap/issues/23) in one vacuum phase first. The new target is an upper bound on the least normalized four-point cost on occupied scales, paired with a vanishing $t^8 C(t)$ or small $U(R)$, without assuming a fitted mass or a uniform translation ratio. Neither estimate has been obtained for the Wilson vacuum. The issue is independent of the [two-draw route](https://github.com/arivero/ym-gap/blob/88f06aa02677eb42e7fbebf1523ca0d0ad7a2194/notes/local-detector.md). No two-copy seam identification is required.

For example, a broad scalar tail can be excluded from a modified version of (I3) using only the isolated spin-two measure. In the rest shear kernel of [the local spin filter](https://github.com/arivero/piongap/blob/18541b68b8b3aa5bf2f6abf241fc9233e99a0625/papers/energy-density-gap/spin-window.md#3-exact-extraction-from-the-density-and-trace-alone), the spectral measure is proportional to $s^2d\beta_2$. Define $W_b$ by (5) there after apex subtraction. Then $R^8 W_b(R)\to0$ also suffices for $R^2\|Q_R\Omega\|^2\to0$. On $1/2\le R\sqrt s\le1$ the positive continuous scaled shell kernel of $R^8 W_b(R)$ bounds a fixed positive multiple of $R^2d\beta_2$ in integration. Consequently the latter mass on each such annulus tends to zero and is bounded at large R. Sum over dyadic annuli in $a=R\sqrt s$ with the weight $a^2H(a)$. On $2^{j-1}<a\le2^j$ the additional factor from rescaling R is $2^{2j}$. The resulting series is summable at both ends. For masses above a fixed positive cutoff use temperateness and the rapid decay of H. This alternative needs limits through all large scales or at least the dyadic sequence, in contrast with the single-scale bound (I3).

## II. The physical energy in the middle of a stress two-point function

### 1. Physical readings

Use one translation-invariant Lorentz vacuum phase and its centered, flux-normalized symmetric conserved stress, with the charge, heat-slab and shell hypotheses of [YM-gap, charge through the conditioning plane, §§1–3](https://github.com/arivero/ym-gap/blob/b7954a20e0e68d54d35be8137d744f4e11049a56/notes/charge-through-seam.md), [spatial spectators](https://github.com/arivero/ym-gap/blob/b7954a20e0e68d54d35be8137d744f4e11049a56/notes/transverse-displacement.md#2-why-removing-these-sectors-still-tests-every-channel) and [the charge comparison](https://github.com/arivero/ym-gap/blob/b7954a20e0e68d54d35be8137d744f4e11049a56/notes/charge.md). There is no conditioned seam operator in this argument. Only the ordinary positive-time transfer space is used. Write $T_{00}$ for the insertion whose spatial integral is the Hamiltonian H. Continue it with the corresponding Euclidean sign. All three labels in a three-point reading are centered. With $i,j=1,2,3$ set
$$
 v_{ij}(t)=e^{-tH}T_{ij}(0)\Omega,\qquad
 W(2t)=\sum_{ij}\|v_{ij}(t)\|^2,\qquad
 G_t(x)=\sum_{ij}\langle v_{ij}(t),T_{00}(0,x)v_{ij}(t)\rangle .
$$
Here $x\in\mathbb R^3$. The notation for the vectors and central insertion means separated Schwinger kernels. It requires no point field applied at real time to a generic vector. The three insertions are at $(-t,0),(0,x),(t,0)$ and there are no contact terms. Off-diagonal spectators are counted twice. Use the same physical time and renormalization on all copies.

The midpoint Ward identity in a form valid even with a null-shell contribution is
$$
 \lim_{P\to\infty}\int c_P(x)G_t(x)\,d^3x=-W'(2t).                    \tag{1}
$$
Indeed the vacuum-suppressed local charge with averaged spatial cutoffs $c_P$ of §1 in the linked proof acts as H between the two positive-time vectors, by the heat-band and compact commutator argument of §§2–3. One may keep both heat paddings fixed as the real-time smearing is removed. For fixed paddings the energy-band sum controlling the time Taylor remainder is bounded independently of P apart from $\|c_P\|_1=O(P^6)$, so an arbitrary fixed sufficiently high Taylor order suffices. The polynomial slab estimate is required also for the spatial spectators. The cutoffs are uniformly bounded, approach one at fixed x, and obey $\sup_{P,x}|x|\,|\nabla c_P(x)|<\infty$. The same charge limit holds with $c_P(x/a)$ for any fixed $a>0$, by dilating the initial test in the proof. Thus no unassumed absolute convergence at spatial infinity enters (1).

For explicit constants let $C$ be the centered density reading of Part I. The shell decomposition in the linked spatial note, including Magicalliuning's spin-two normalization, gives
$$
 W(t)=2\pi\int_0^\infty e^{-tE}dE\int_{s\le E^2} p\,
 \left[p^4 d\sigma+(2sp^2+3s^2)d\alpha+
 (\tfrac{10}{3}sp^2+5s^2)d\beta_2\right],\qquad p=\sqrt{E^2-s}.   \tag{2}
$$
Here $\sigma=\alpha+2\beta_2/3+c_0\delta_0$. To see the coefficients take $P=pp^T+sI$ for the spatial matrix with vector momentum in the dyad. The two traces are $\operatorname{tr}P^2$ and $(\operatorname{tr}P)^2/2+\operatorname{tr}P^2/6$. Each nonnegative power $p^{2k+1}$ in (2) gives $-tW'(t)\ge2W(t)$ on summing, since scaling $E$ by $1/t$ makes $t^{2k+2}$ times its integral nonincreasing. Also
$$
 C(t)\le W(t)\le \frac{15}{4\cdot3^{5/2}}C(t/2),\qquad
 W(r)\le\frac{15}{2}(t/r)^6 W(t)\quad(r\ge t).                   \tag{3}
$$
The bracket in (2) lies between $E^4d\sigma$ and $(15/2)E^4d\sigma$. For the first upper bound use $pE^4\le(4E^2-s)^{5/2}/3^{5/2}$ and substitute $2E$ in C. For the second use the nonincreasing rescaled integral $t^6\int e^{-t E}pE^4dE$ on each shell. In particular W and C have the same energy edge M, and $\Delta\le M\le2\Delta$ for the full theory under the charge hypotheses. Small $t^8 C(t)$ at late times suffices for small $t^8W(t)$.

### 2. A positive local test

Put $w(t)=t^8 W(t)$. The following observable costs two independent copies of a signed three-point measurement, or an exact continuum square. For any fixed $a>1$ take
$$
 D_a(t)=\frac{\int (1+|x|^2/t^2)^3 |G_t(x)-G_t(ax)|^2\,d^3x}
                   {t^3 W(t)^2 W(2t)} .
$$
Only spatial contrast is measured. A constant background drops out. A gradient version probes nonzero spatial transfer directly,
$$
 D_\nabla(t)=\frac{\int (1+|x|^2/t^2)^4 |\nabla_x G_t(x)|^2\,d^3x}
                      {t W(t)^2 W(2t)} .
$$
Both are dimensionless. Neither definition inserts a spectral cutoff, normalized compact approximation, or fitted mass. Use either one. Define
$$
 K_a=\frac{64\pi^2}{(1-a^{-3})^2},\qquad K_\nabla=\frac{32\pi^2}{9}.
$$
Then the physical recursion is
$$
                 w(2t)\le K D(t) w(t)^2 .                       \tag{4}
$$
For finite contrast, integrate against $c_P$ and apply (1) twice. The signed limit is $(1-a^{-3})(-W'(2t))$. The contrast is integrable by Cauchy–Schwarz with $\int(1+|x|^2/t^2)^{-3}d^3x=\pi^2t^3/4$. For the gradient integrate $c_P\,x\cdot\nabla G_t$ by parts. The term $x\cdot\nabla c_P$ has zero spatial integral because $c_P$ does, and is zero on the increasing inner ball. Its matrix element tends to zero by the same charge proof, using $x\cdot\nabla c$ as initial test with zero plateau, zero integral and the same logarithmic radius average. Equivalently a finite gradient norm gives an integrable radial difference from the constant at infinity in the spherical average. The gradient identity therefore has signed limit $3W'(2t)$. Use
$$
 \int |x|^2(1+|x|^2/t^2)^{-4}\,d^3x=\pi^2 t^5/8 .
$$
In each case use $-W'(2t)\ge W(2t)/t$ and square. This proves (4). The gradient Cauchy constant is attained by radial profiles proportional to $(1+|x|^2/t^2)^{-3}$, with no claim of saturation by a physical stress.

### 3. Finite starting scale and an allowance for exceptions

Suppose an estimate on the physical law gives $D(2^jt_0)\le B_j$ with $B_j>0$, and put
$$
 L=\sum_{j\ge0}2^{-j-1}\log^+(K B_j).
$$
A single measured or proved upper bound $w(t_0)<e^{-L}$ gives
$$
 \boxed{\displaystyle
 \Delta\ge \frac{-\log w(t_0)-L}{2t_0}>0 .}                    \tag{5}
$$
Indeed, iterate (4), divide $\log w(2^nt_0)$ by $2^n$ and use the Laplace principle along the dyadic sequence. No isolated lightest particle or lower weight on any mass interval entered. If $B_j=B2^{qj}$ with $q\ge0$, one may retain the signed logarithms throughout, obtaining $L=\log(KB)+q\log2$ in (5). More generally take a converging majorant of the weighted sum of signed logarithms. A known polynomial loss in t or even $\exp(C t^b)$, $b<1$, is allowed when the starting reading is sufficiently small. Finitely many large costs are paid explicitly. If $D$ is bounded and $w(t)\to0$, some starting scale works. The latter smallness does not presume exponential falloff.

A falsifier is equally explicit. With no gap one must have $\sum 2^{-j-1}\log^+(K D(2^jt_0))\ge -\log w(t_0)$ at every start. Under a proposed uniform B and $KBw(t_0)<1$, a failure of the required bound at some doubled scale is compulsory in a gapless theory. Absolute errors cannot be held fixed on tiny signals. For a finite measurement the relative control of the unmeasured scales remains essential.

### 4. A mechanism for the independent bound

One sufficient condition uses curvature transport and can be tested before integrating the charge. For $r=(t^2+|x|^2)^{1/2}$ require
$$
 |G_t(x)|\le b\,W(r)\sqrt{W(2t)} .                              \tag{6}
$$
The three lengths in this triangle are $r,r,2t$. This pointwise inequality is stronger than needed. It gives $D_a(t)\le (15b)^2\pi^2/4$ by (3), since $W$ decreases. A cost for exceptions can be added in the weighted $L^2$ norm with the triangle inequality. No sign assumption on the local energy is used.

Here is an explicit sufficient split for quadratic stress labels on a Wilson regulator. Use a fixed common color frame for the curvature variables at all three vertices, transporting by actual link products on specified paths. Absorb the matching scales into the corresponding real vectors $X_i$ and symmetric matrices $A_i$ representing the centered quadratic readings $X_i^T A_i X_i-\langle X_i^T A_i X_i\rangle$. Keep the other terms of the matched labels in a remainder. A common residual gauge rotation leaves the matrices invariant and gives mean zero for adjoint coordinates of a simple group. With $C_{ij}=\langle X_i X_j^T\rangle$, the part made solely of pair cumulants is exactly
$$
 8\operatorname{tr}(A_1 C_{12} A_2 C_{23} A_3 C_{31}).
$$
Centering removes the disconnected partitions. All remaining connected partitions have block sizes $4+2$, $3+3$ or $6$. Thus a Hilbert–Schmidt comparison $\|C_{ij}\|_{HS}\le b_0\sqrt{W(r_{ij})}$ for all three edges with bounded matrix norms gives (6) for the trace term by the matrix product inequality. An alternative comparison uses the weighted edge matrices $|A_i|^{1/2}C_{ij}|A_j|^{1/2}$ and contracts the signs around the trace. Sum over the finite spectator list. For the residual connected partitions, matching corrections and any finite-volume defects, it suffices to control the norm of their **sum after spatial differencing** in $D_a$ units. For instance a norm at most d gives
$$
 \sqrt{D_a}\le15\pi b_{\rm pair}/2+d
$$
with $b_{\rm pair}$ the bound from the trace terms.

This split is exact at finite cutoff for the specified quadratic terms. It is not a gauge-fixed propagator estimate. A change of transport paths can shift strength between the terms. Wilson lines can have divergent self energies and the trace term may even disappear in a continuum limit. No bounds on renormalized open colored lines, on the residual partitions, or on uniform continuum matching follow from the split. Work first with full gauge-invariant local G. Test the split only as a candidate mechanism. A direct positive test requiring no color frame at all is to compare the squared spatial contrast on two independent copies with $B_j t^3 W(t)^2 W(2t)$ on three. This needs only separated finite moments at each fixed geometry, with quadrature, spatial radius and dyadic depth limits taken after the physical limits. No common random phase may be introduced in a product intended to square an average.

### 5. Checks which separate the two inputs

Use a free real scalar with the canonical stress, including $m=0$. In Euclidean variables $X=(\partial_1\phi,\ldots,\partial_4\phi,m\phi)$ the diagonal stress matrices have entries $+1/2$ in the distinguished derivative and $-1/2$ elsewhere, up to the continuation sign. Off-diagonal matrices have two entries $1/2$. Center by normal ordering. At temporal separation the covariance matrix C has a diagonal spatial block and a $(4,5)$ block. In each spatial diagonal label the two signs on that block agree. Wick contraction therefore gives exactly $\|C\|_{HS}^2/2$ for each of those three labels, even in the presence of the mixed derivative-mass entries. Euclidean rotations preserve the edge norm. Consequently $\|C(r)\|_{HS}\le\sqrt{2W(r)/3}$ on each edge. All matrix operator norms are $1/2$. The pair calculation proves (6) with $b=9(2/3)^{3/2}$ at every t, independent of m. The connected residual is zero.

For $m>0$ the stress creates a pair, $M=2m$. Here $w(t)$ is eventually as small as needed, and (5) tends to the exact elementary gap m as the starting time grows with the same bound B. For $m=0$ the identical estimate B still holds, while $w(t)$ is a nonzero constant. The finite-scale smallness test cannot pass. This separates the mechanism from a disguised fixed-step contraction. The same trace inequality applies to a Gaussian antisymmetric curvature in four dimensions. There are finitely many components and the spatial stress matrix norm is bounded. Its $W(t)>0$ has scaling $t^{-8}$ and each curvature covariance has scaling $r^{-4}$ with a bounded angular matrix. It gives a second massless control. Local Gaussian curvature matching at short distance in pure YM does not extend this control to large scales.

The closest project comparisons are [the earlier fixed-radius test](https://github.com/arivero/ym-gap/blob/b7954a20e0e68d54d35be8137d744f4e11049a56/notes/ward-windows.md), [spatial preparation capture](https://github.com/arivero/ym-gap/blob/b7954a20e0e68d54d35be8137d744f4e11049a56/notes/stress-capture.md) and [the local detector](https://github.com/arivero/ym-gap/blob/b7954a20e0e68d54d35be8137d744f4e11049a56/notes/local-detector.md). The first needs a relative charge **lower** bound on increasingly thin filtered states. A single fixed spatial preparation can lose a continuous onset. The last uses a conditional variance on a transferred boundary. The present theorem takes an **upper** bound on the contrast of an ordinary three-point moment and works in the full separated transfer space. Neither finite energy regularity of each insertion nor compactness of the heat map controls this dimensionless norm after division by the propagated weights. A uniform estimate on it, or a summable dyadic error budget, remains the chief independent task for [issue 23](https://github.com/arivero/ym-gap/issues/23). The physical gap remains open.

### 6. An alternative which needs no initial softness, and a pole control

A different sufficient mechanism is a tree bound, with A having units of length to the fourth power,
$$
 |G_t(x)|\le A\big[W(r)^2+2W(2t) W(r)\big],\qquad t\ge t_* .    \tag{7}
$$
This compares local three-point data to three products of propagated stress responses at the actual distances. It includes exchange through a quadratic central vertex. By monotonicity and (3), the right side is at most $(45/2)A W(t)^2 (1+|x|^2/t^2)^{-3}$. Integrate (1) absolutely to obtain
$$
 W(2t)\le (45\pi^2/8) A t^4 W(t)^2,\qquad
 t^4 W(t)\xrightarrow[t\to\infty]{}0 .
$$
The limit follows from the second inequality of (3) alone. Thus for **any** starting time $t_0\ge t_*$ with $90\pi^2 A t_0^4 W(t_0)<1$,
$$
 \boxed{\displaystyle
 \Delta\ge \frac{-\log[90\pi^2 A t_0^4 W(t_0)]}{2t_0} .}         \tag{8}
$$
Some starting time always works for finite A. A polynomial cost $A(t)=A_0(t/t_*)^q$ with $0\le q<2$ still works by the same dyadic logarithm sum, replacing A in (8) by $2^q A(t_0)$. A nonzero part of the charge can be left uncontrolled. If the remainder has absolute integral at most $\eta[-W'(2t)]$ with $0\le\eta<1$, replace A by $A/(1-\eta)$. One can verify the latter error allowance by bounding the absolute residual integral by $\eta W(2t)/t$ instead. For simultaneous tree and triangle terms set $y=\sqrt{W(2t)}$ and use
$$
 y^2\le (45\pi^2/8) A t^4 W(t)^2+(15\pi^2/8)b t^4 W(t)y .
$$
Solving the quadratic gives the interpolating condition without classifying the spectrum.

For a concrete check of (7), in a free massive scalar theory add the identically conserved improvement $\lambda(\partial_\mu\partial_\nu-\eta_{\mu\nu}\Box)\phi$ with real, nonzero dimension-one $\lambda$. It leaves the global charge unchanged and makes a one-particle scalar pole in the spatial diagonal components. The same theory has the pair continuum above $2m$. Write $D_m(r)$ for the scalar Euclidean propagator. For $r\ge t_*>0$ every Cartesian derivative through order four is bounded by a fixed constant times $D_m(r)$. Rotate the separation to the time axis, bound each momentum monomial by powers of E in the shell integral, and use that its normalized energy moments decrease with separation. The spatial diagonal pole gives $W(r)\ge 3\lambda^2 m^4D_m(r)$, since on shell the diagonal multiplier has magnitude $|\lambda|(m^2+p_i^2)$ and the linear and quadratic vectors are orthogonal. The three-point function has three two-edge trees from two linear vertices and one quadratic vertex, and one triangle from the quadratic vertices. Linear odd moments vanish. Bound each line by its physical two-point majorant as above. The additional line of the triangle costs at most a constant at $t_*$. This proves (7) for a continuum model with a genuine pole and a nonvanishing tree contribution. In this example $M=m$ and the factor of two comparison yields $m/2$ asymptotically. The massive pair-only control of §5 fails (7). Indeed $W(t)$ there is asymptotic to a positive constant times $t^{-3}e^{-2mt}$ by the nonzero diagonal two-particle matrix element at rest and the two Gaussian momentum integrals. Thus $-W'(2t)$ is of order $t^{-3}e^{-4mt}$, whereas integrating the right side of (7) gives at most order $t^{-9/2}e^{-4mt}$ from the spatial width of order $\sqrt t$. To bound this integral split at $|x|=t$ and use $r-t\ge c\min(|x|^2/t,|x|)$. The triangle allowance has a real purpose.

This last route suggests a precise YM target if a low scalar glue excitation dominates. Establish a tree estimate for the matched spatial stress and integrated control of the excess, permitting a subquadratic growth in the coefficient. A gapless sector with extremely small spectral measure cannot evade (8) by hiding below finite precision. It must eventually violate the proposed tree or residual estimate. No isolated glueball pole is assumed in (7) or (8), and fitting one does not prove (7).

## III. A sum rule that eliminates null shells

The curl in the compact preparation argument can serve directly as the external operator on both sides of the physical energy measurement. This gives a finite **sum budget** over arbitrarily late scales, even if the original density has a null shell. The budget permits logarithmic losses in the estimate of the three-point function by products of two-point functions. It also removes the need to assume that a dimensionless late reading is small at any independently chosen time.

Use the same spatial curl $K=\partial_1T^{02}-\partial_2 T^{01}$ and put
$$
 V(t)=\|e^{-tH/2}K(0)\Omega\|^2,\qquad
 Z(t)=t^8V(t),\qquad
 G^K_t(x)=\langle e^{-tH}K(0)\Omega,T_{00}(0,x)e^{-tH}K(0)\Omega\rangle .
$$
Use the Euclidean reflection signs of the physical vectors. Require the charge limit (1) with these differentiated spectators, including its dilation. This follows by the same argument under the polynomial heat-slab and commutator hypotheses for the curl. Finite additional powers in the band bounds cost only a higher Taylor order. Alternatively take the limit as an explicit assumption. The energy edge $M_K$ of V satisfies $\Delta\le M_K\le 2\Delta$ by the spin-two charge comparison, since the nonzero spatial polynomial of K detects every positive spin-two shell and annihilates both scalar and null shells. We work in a nontrivial selected phase with this comparison.

The Ward limit also follows in a Lorentz vacuum with the common stress word domain, the compact charge action on that domain and the polynomial band bound for $T_{00}$ used in [charge through the plane, §§1–3](https://github.com/arivero/ym-gap/blob/b7954a20e0e68d54d35be8137d744f4e11049a56/notes/charge-through-seam.md). At the spacetime origin subtract the two conjugations of $T_{00}$ by fixed boosts of rapidities $\pm\eta$ along i. Up to signature, the difference is $4\sinh\eta\cosh\eta\,T_{0i}$. On an energy band $[j,j+1)$ each boost takes vectors to energy at most $e^{|\eta|}(j+1)$ by the cone spectrum. Summing the polynomial band bounds over those finite ranges gives another polynomial. Equivalently transform the smeared $T_{00}$ words first and use their energy-norm bounds. Spatial differentiation costs at most one extra power on the two bands since $|P_i|\le H$. Covariance on a common word core, then the continuous bounds on smooth-energy vectors, justify these manipulations without a real-time point operator. The compact commutator on a spatial derivative follows by differentiating the test function within the charge plateau.

In the notation of the cited compact charge proof, at fixed t use a Schwartz multiplier on the vacuum cone equal to $e^{-tE}$ with the relevant spatial momentum factor away from a neighborhood of the origin, extended smoothly to agree with the same expression on the entire cone. In the compact charge proof choose $\delta=P^{-2\epsilon}$ so that $2\epsilon M_{b'}<1$ for the resulting smeared-field order. The vacuum charge estimate then kills the term with charge on the vacuum. Between fixed heat paddings, replacing the real-time smearing by the central point costs $O_{t,N}(P^6\delta^N)$ after choosing N vanishing Taylor orders. This proves the midpoint limit directly. For the dilation replace the basic spatial test c by $c(\cdot/a)$, preserving zero integral and the inner plateau. A fixed normalized compact spatial smoothing of the energy at each fixed t also works. Apply the proof to bounded translates of the spatial charge cutoff, uniformly for translations in the fixed compact support of the smoothing, and then integrate. Translation only adds a unit phase in the vacuum estimate and shifts the inner plateau by a fixed amount. No moving seam or additional differentiated Schwinger prescription is needed. Specify the phase in which the slab bounds hold. Phase averaging alone can lose the required control.

**Exact sum budget.** In the same spectral normalization as the local preparation estimate, angular integration gives
$$
 V(t)=\frac{2\pi}{3}\int_{s>0}d\beta_2(s)
       \int_{\sqrt s}^\infty e^{-tE}s(E^2-s)^{5/2}dE .
$$
In particular $t^6V(t)$ decreases and $-tV'(t)\ge 6V(t)$. For every $t_0>0$ one has
$$
 \int_{t_0}^\infty Z(t)\frac{dt}{t}
 =\frac{2\pi t_0^8}{21}\int_{s>0}d\beta_2(s)
       \int_{\sqrt s}^\infty e^{-t_0E}(E^2-s)^{7/2}dE
 \le\frac{t_0^8}{14} C''(t_0).
$$
Indeed at fixed $s>0$ differentiate $t^8\int_{\sqrt s}^\infty e^{-tE}(E^2-s)^{7/2}dE$ in t and integrate by parts in E. The result is $-7t^7$ times the shell integral in V. The primitive vanishes at infinity on every positive shell. Integrate the positive identity before taking the measure integral. Excluding $s=0$ on the right is essential. For the upper bound use $E^2-s\le E^2$ and $\beta_2\le3\sigma/2$. For a budget using values alone one may use $C''(t_0)\le16 C(t_0/2)/(e^2 t_0^2)$.

On $t_j=2^jt_0$ monotonicity of $t^6 V(t)$ gives
$$
 \frac38 Z(t_j)\le\int_{t_j/2}^{t_j}Z(t)\frac{dt}{t},\qquad
 \boxed{\quad\sum_{j\ge1} Z(t_j)\le B_0=\frac4{21}t_0^8 C''(t_0).\quad}
$$
This budget uses a single finite physical time. No finite Mellin moment at the ultraviolet endpoint is needed. The scaling power eight in Z is two below the canonical scaling power of the squared curl. Thus Z has dimensions of mass squared.

**Positive test.** At fixed $a>1$ define the following square root of a weighted two-copy spatial contrast, of dimension length squared,
$$
 B_a(t)=
 \frac{\left[\int(1+|x|^2/t^2)^3 |G^K_t(x)-G^K_t(ax)|^2\,d^3x\right]^{1/2}}
 {t^{11/2}V(t)^2}.
$$
The dilation limit gives $(1-a^{-3})[-V'(2t)]$ and $-V'(2t)\ge3V(2t)/t$. The dual norm in space is $\pi t^{3/2}/2$. Thus
$$
 Z(2t)\le c_a B_a(t) Z(t)^2,\qquad
 c_a=\frac{128\pi}{3(1-a^{-3})}.
$$
A concrete sufficient tree estimate would be
$$
 |G^K_t(x)|\le A(t)t^4 V(t)^2 (1+|x|^2/t^2)^{-3}.
$$
It gives $B_a(t)\le\pi A(t)$ by the triangle inequality. The contrast bound permits spatially constant terms and needs no pointwise estimate.

**Explicit gap from a divergent reciprocal budget.** Suppose $B_a(t_j)\le b_j$ at all $j\ge1$ with $0<b_j<\infty$ in fixed units, and write
$$
 L_j=\prod_{n=0}^\infty b_{j+n}^{\,2^{-n-1}} .
$$
Use positive finite products, for instance with absolutely summable weighted logarithms in a reference unit. The exponents sum to one, so $L_j$ has the units of $b_j$. The recursion and Laplace principle imply for each j
$$
 M_K\ \ge\ -t_j^{-1}\log\big(c_a L_j Z(t_j)\big).
$$
Consequently if
$$
             H_J=\sum_{j=1}^J L_j^{-1}>c_a B_0 ,
$$
then
$$
 \boxed{\quad\Delta\ge\frac{1}{2t_J}\log\frac{H_J}{c_a B_0}>0.\quad}
$$
In fact some $j\le J$ has $L_j Z(t_j)\le B_0/H_J$ by summation. A quantitative certificate can replace $B_0,L_j$ by rigorous upper bounds. It can be weak if the first qualifying J is large. The criterion requires estimates beyond J to bound the products. A collection of finite observations alone cannot exclude arbitrarily hidden tails.

For $b_j=B(1+j)$ Jensen's inequality gives $L_j\le B(j+2)$ since $\sum_{n\ge0}n2^{-n-1}=1$. Thus an independent bound growing as a single logarithm of t always suffices. For $b_j=B(1+j)\log(2+j)$ the product grows at most by a constant times $b_j$, since $b_{j+n}/b_j\le(1+n)^2$ for $j\ge1$. The reciprocal still diverges. Conversely, in any nontrivial gapless theory meeting the hypotheses, **every** majorant with defined products must obey $\sum_{j\ge1}1/L_j\le c_a B_0$. This constrains the frequency of inexpensive scales, as well as ruling out a uniform estimate. It is a statement about a matched local stress three-point function. No such contrast bound for the continuum Wilson law has been established here.

### Keeping the spatial resolution separate from the physical width

A very narrow energy profile may make an unweighted spatial square large even when its absolute integral is small. One may average the energy insertion at resolution t **before** squaring. Take $\psi\ge0$ smooth, compactly supported, $\int\psi=1$, and $\psi_t(x)=t^{-3}\psi(x/t)$. Use $\bar G_t=\psi_t*G^K_t$ in the definition of $B_a$. The second term is $\bar G_t(ax)$ with the same resolution. The Ward integral is unchanged for absolutely integrable profiles. For the charge-cutoff prescription without absolute convergence, impose the same limit for the translated cutoff averaged against $\psi_t$ at fixed t. All constants in the recursion are unchanged.

To see why this can help, let $w_t(x)=(1+|x|^2/t^2)^{3/2}$. Then $w_t(x+y)\le2^{3/2}w_t(x)w_t(y)$. By the convolution inequality and scaling,
$$
 \|w_t(\bar G_t-\bar G_t(a\,\cdot))\|_2
 \le (1+a^{-3/2})2^{3/2}t^{-3/2}
 \|w_1\psi\|_2\int w_t(y)|G^K_t(y)|\,d^3y .
$$
Thus the smoothed contrast cost is at most a fixed factor times the weighted absolute integral divided by $t^7 V(t)^2$. No sign condition on the physical local energy is used. When only a bound on the absolute integral of the difference is available, the $L^1$ charge estimate works directly, with constant $256/[3(1-a^{-3})]$ and this same denominator. Squaring a spatial average instead can be useful when the sign is noisy or cancellation is part of the mechanism.

### A massive scalar pair tests the spatial resolution

The single logarithm premise on the unsmoothed $B_a$ need not hold in a gapped theory. In the canonical free real scalar of mass $m>0$ the lightest tensor channel is a d-wave pair. With $d\Pi_p=d^3p/[(2\pi)^3 2E_p]$ the two-particle vacuum form factor of K, up to phase, is
$$
 F(p,q)=(E_p-E_q)(p_1q_2-p_2q_1),\qquad
 V(t)=\tfrac12\int e^{-t(E_p+E_q)}|F(p,q)|^2 d\Pi_p d\Pi_q .
$$
The improvement term proportional to a double derivative vanishes in this curl. With $p=\sqrt{m/t}\,u$, $q=\sqrt{m/t}\,v$, the form factor is asymptotic in the Gaussian integral to $m(u^2-v^2)(u_1v_2-u_2v_1)/(2t^2)$. For independent standard three-dimensional Gaussians the expected square of the polynomial is 40. Indeed condition on their squared radii $U,V$ and use $2UV/9$ for the angular mean of the antisymmetric square. It follows that
$$
 V(t)\sim\frac{5m^3}{32\pi^3}t^{-7} e^{-2mt}.                  \tag{A1}
$$

Let $N_t=-V'(2t)$ and $\ell=\sqrt{t/m}$. For the canonical, normally ordered central energy insertion only one-body scattering terms survive between the two-particle states. Their numerator for the active line is $E_p E_{p'}+p\cdot p'+m^2$. Thus the exact profile is positive,
$$
 G^K_t(x)=\int d\Pi_q\,e^{-2tE_q}
 \sum_{f\in\{E_p,p_1,p_2,p_3,m\}}
 \left|\int d\Pi_p\, e^{-t E_p+ip\cdot x} f(p) F(p,q)\right|^2 .
$$
Integrating x sets $p=p'$ and leaves $2E_p^2/(2E_p)=E_p$, giving $N_t$ by symmetry. A scalar improvement of the central insertion would require its own estimate.

The full physical energy profile obeys
$$
 \frac{\ell^3 G^K_t(\ell y)}{N_t}\longrightarrow
 g(y)=\frac{(y_1^2+y_2^2)e^{-|y|^2}}{5\pi^{3/2}}
 \left[|y|^4-5|y|^2+\frac{35}{4}\right],\qquad \int g=1.       \tag{A2}
$$
In the scaled expression the active numerator approaches $2m^2$. Fourier-transform the active leg of the limiting polynomial against $e^{-u^2/2}$ to obtain a factor proportional to $i(y_1v_2-y_2v_1)(5-|y|^2-|v|^2)e^{-|y|^2/2}$. Square and integrate against $e^{-|v|^2}$ to get (A2). The normalization follows from the charge. Convergence holds in polynomially weighted spatial norms. At $mt\ge1$ the scaled kinetic exponent is $u^2/(\sqrt{1+u^2/(mt)}+1)\ge\sqrt{1+u^2}-1$, and derivatives at fixed order of the scaled prefactors and exponent grow at most polynomially. For the energy difference use $E_p-E_q=(p^2-q^2)/(E_p+E_q)$. Integration by parts in the Fourier variables supplies integrable tails with any fixed powers.

In particular $\int |y|^2 g(y)d^3y=7/2$ and $\int |y|^4g(y)d^3y=77/4$ by Gaussian moments. Since $|G|=G$ and $1+3z/2\le (1+z)^{3/2}\le 1+3z/2+3z^2/8$ for $z\ge0$, one has the weighted absolute estimate
$$
 \frac{\int(1+|x|^2/t^2)^{3/2}|G_t^K(x)|\,d^3x}{N_t}
 =1+\frac{21}{4mt}+o((mt)^{-1}),\qquad
 \frac{N_t}{t^7 V(t)^2}\longrightarrow\frac{\pi^3}{10m^2}.    \tag{A3}
$$
The normalized absolute integral is uniformly bounded for $mt\ge1$ by the same domination and continuity. This suffices for smoothing by any fixed normalized smooth bump at width t. More precisely write $b_t(x)=t^{-3}b(x/t)$ and $w_t(x)=(1+|x|^2/t^2)^{3/2}$. By $w_t(x+y)\le2^{3/2}w_t(x)w_t(y)$ and Young,
$$
 \|w_t(b_t*G_t^K)\|_2
 \le 2^{3/2}t^{-3/2}\|w_1 b\|_2 \|w_t G_t^K\|_1 .
$$
The dilated term costs at most an additional $a^{-3/2}$ times this bound. In fact (A2) gives $t^3(b_t*G^K_t)(t y)/N_t\to b(y)$ in weighted $L^2$. Consequently the original $B_a$ applied to the smoothed G tends to $\pi^3\|w_1(b-b(a\cdot))\|_2/(10m^2)$.

Without that smoothing the same two-particle control has
$$
 B_a(t)\sim\frac{\pi^3}{10m^2}(mt)^{3/4}\|g-g(a\cdot)\|_2 .    \tag{A4}
$$
The power penalty comes from the actual volume $\ell^3$ compared with the volume $t^3$ used in the dual norm. A scalar-pair continuum is a natural possibility in a glue theory even though a stable tensor below it could dominate. No such ordering is used here.

### A spatial weight covering several resolutions

Choose **any** strictly positive probability density $p_t$ on the spatial plane $\mathbb R^3$, with physical dimensions length to the minus three. Define
$$
 B_{a,p}(t)=\frac1{t^7V(t)^2}
 \left(\int \frac{|G^K_t(x)-G^K_t(ax)|^2}{p_t(x)}d^3x\right)^{1/2}.
$$
The dilation limit and Cauchy now give exactly
$$
 Z(2t)\le \frac{256}{3(1-a^{-3})}\, B_{a,p}(t) Z(t)^2.           \tag{A5}
$$
Every reciprocal-budget and dyadic conclusion follows with this constant. The original form uses $p_t=P_t$ with
$$
 P_b(x)=\frac4{\pi^2 b^3}(1+|x|^2/b^2)^{-3},\qquad
 B_{a,P_t}=(\pi/2)B_a .
$$
If the physical width is known within a fixed factor, use its scale b. To avoid any mass input, fix an arbitrary resolution h and take
$$
 p_t=\tfrac12 P_t+\tfrac12 P_{\sqrt{th}} .
$$
In (A2) the ratio $\sqrt{th}/\ell=\sqrt{mh}$ is constant. The scaled profile has a finite norm against $1/P_{\sqrt{mh}}$. Thus $B_{a,p}=O(1)$ in the massive scalar model. In the gapless free gauge case scaling gives $V(t)\propto t^{-10}$, $-V'(2t)\propto t^{-11}$ so **every** $p_t$ has $B_{a,p}\gtrsim t^2$ from the signed Ward integral. This choice of weight preserves the distinction.

For wider uncertainty, at $t_j=2^j h$ take
$$
 p_{t_j}=\frac1{j+1}\sum_{k=0}^j P_{2^k h}.
$$
Then $B_{a,p}(t_j)\le\sqrt{j+1}\min_k B_{a,P_{2^kh}}(t_j)$. A width within a factor two changes the pointwise density comparison by at most eight. Any single moving width between h and t, however it varies with j, can carry a further $O(\sqrt{1+j})$ loss while the mixture still satisfies the single logarithm criterion. The mixture may be fixed in advance. No fit of the lightest mass to the same data is involved. A direct, still weaker, hypothesis is a bound on $\int |G-G_a|/(t^7 V(t)^2)$ with the same constant in (A5), but that loses the convenience of a polynomial two-copy measurement.

### A subsequence theorem with sharp propagation exponent

One need not measure every dyadic time. Let
$$
 R(t)=\frac{Z(2t)}{Z(t)^2}=2^8t^{-8}\frac{V(2t)}{V(t)^2}.
$$
For $u\ge t$,
$$
                     R(t)\le (u/t)^{9/2} R(u).                \tag{A6}
$$
Indeed $F(t)=t^{7/2}V(t)$ is log convex by the exact curl kernel. On a shell m substitute $y=t(E-m)$. The shell of F is proportional to
$$
 m^2e^{-tm}\int_0^\infty e^{-y}y^{5/2}(2m+y/t)^{5/2}dy .
$$
Each factor is log convex as a function of t, and positive averaging preserves this by Hölder. Therefore $F(2t)/F(t)^2$ is nondecreasing. This proves (A6). An isolated positive-mass tensor pole has $V(t)\sim c t^{-7/2}e^{-mt}$, so the power cannot be improved on this shell class.

Suppose independent measurements or estimates prove $B(t_k)\le b_k$ on an increasing set of dyadic indices $k\in S$ with no maximum. Replace b in the product argument by
$$
 b_j^*=\inf_{k\in S,\ k\ge j} 2^{9(k-j)/2} b_k .
$$
Indeed one needs only $R(t_j)\le c_a b_j^*$ in that argument. The inequality concerns R only. It leaves the unmeasured B unrestricted. If S has bounded gaps, all the previously stated logarithmic allowances survive. There is also a result for growing gaps. Suppose $b_k\le B(1+k)$ and there is always a k within the next $d(j)$ dyadic steps where $2^{9d(j)/2}\le C\log(2+j)$. Then $b_j^*\le C'B(1+j)\log(2+j)$ and the reciprocal sum diverges. Use continuous times instead by taking any u in the next fixed multiplicative interval. An arbitrary unbounded sequence without a spacing or weighted-product bound does not suffice by this argument.

### A finite lattice test at fixed physical times

For a fixed physical time and a compact smooth bump b, measure the derivative of the curl-curl correlator under a local time-metric variation proportional to $b_t(x-z)-b_t(ax-z)$ on the central slice. Match this variation to the total flux-normalized energy density and use its connected derivative, including the reflection sign of the curl. A narrow temporal smearing around zero may be removed at fixed t by continuity of separated kernels. Keep the two spectator insertions fixed and outside that perturbation. With this fixed-source convention the vacuum subtraction is automatic and there are no contact derivatives at the spectator positions. Raw anisotropic bare coupling derivatives require independent matching. The integral of the square of this response on two independent copies is compared with $b_j^2 t^{11} V(t)^4$ on four copies, after the positive spatial weight is included. Work in a single phase or multiply independent averages. Take the spatial quadrature, increasing radius and late-time limits after the physical limits at each geometry. A violation on a bounded spatial region already falsifies a candidate upper bound. An observed small integral on a region alone cannot establish one.

A useful physical target is a **relative absolute transport bound** $\int w_t |G^K_t|\le A(1+\log(t/h))t^7 V(t)^2$ on the controlled scales. The central smoothing then gives the full sufficient estimate by Young. In the two-body model the crucial input is that the local energy is the sum of positive one-body squares on the propagated subspace. This structure yields both the normalization and the width without a pointwise tree estimate. The lattice analogue would need an upper comparison of the energy form on this subspace to a finite family of translated probe amplitudes, with controlled residual and spatial moments. The local positive compression of Part IV supplies such a comparison only in its closed plaquette sector. The actual matched Wilson energy is centered and has no demonstrated local sign. Even a sign bound alone would leave the absolute charge divided by $t^7V(t)^2$ to control. Neither the derivative normalization nor a pointwise ultraviolet approximation implies this relative estimate. The physical Wilson bound remains open.

### How much logarithmic loss can these premises tolerate?

The reciprocal sum cannot generally be dropped on the strength of the two-point shell formula and the integrated charge identity. For example take a positive spin-two intensity, near $s=0$, of the form
$$
 d\beta_2(s)=A\,\frac{ds}{s[\log(\mu^2/s)]^p},\qquad 0<s<\mu^2/e,\qquad p>1 .
$$
Here A is positive with the required mass dimension. Take $\sigma=2\beta_2/3$, with no scalar or null contribution. The measure is locally finite. It can be continued by a positive tempered ultraviolet part. In the curl integral put $u=t\sqrt s$ and $y=tE$. This gives
$$
 Z(t)\sim\frac{4\pi A}{3[2\log(\mu t)]^p}
 \int_0^\infty u\,du\int_u^\infty e^{-y}(y^2-u^2)^{5/2}dy .
$$
The double integral is $7!/7=720$. Indeed the logarithmic ratio is bounded for $u\le\sqrt{\mu t}$, and the rest has an exponential majorant times a power of $\log(\mu t)$. The same substitution or the secant estimate of Part IV gives $-tV'(2t)/V(2t)\to4$.

For the purpose of testing the inequalities alone take a smooth nonnegative compact profile $\Phi$ of integral one and put $G^K_t(x)=[-V'(2t)]t^{-3}\Phi(x/t)$. It obeys the integrated Ward identity, including bounded cutoffs approaching one. The normalized contrast satisfies
$$
 B_a(t)\asymp \frac{-V'(2t)}{t^7 V(t)^2}\asymp[\log(\mu t)]^p .
$$
This gives a gapless example at every logarithmic power strictly above one **at the level of these constraints**. The assigned midpoint profiles are not asserted to be local three-point functions of a quantum field theory. Establishing them in a field theory would require much more than an integrated identity. Conversely, extending the sufficient condition to those powers needs information beyond the positive shell formulas and charge integral.

## IV. Microscopic gauge controls and the cost of a thin continuum

Two exact controls and a spectral consequence for the midpoint argument. The first is a local confining gauge transfer model with a mobile plaquette and a positive midpoint energy. The second is the massless Maxwell stress with the same charge normalization as the ultraviolet Wilson tensor. The models answer different questions. Neither establishes the proposed bound on the interacting continuum Wilson theory.

### 1. A four-dimensional gauge transfer with an exact tree estimate

Work with spatial lattice spacing one and continuous Euclidean time on the cubic lattice. Begin on a periodic cube of side at least six, impose the $SU(3)$ Gauss projection and then take infinite volume at fixed placements. Let $U_l$ be spatial links with product Haar measure. Write $L_l$ for the positive single-link group Laplacian divided by the fundamental Casimir. For each positively oriented spatial square p put
$$
 \phi_p=\sqrt2\,\operatorname{Re}\operatorname{tr} U_{\partial p}.
$$
The trace is unnormalized. These states are orthonormal by an unpaired link for distinct plaquettes, and fundamental character orthogonality and complex type for a single plaquette. Each has electric energy $4h$ under $h\sum_l L_l$.

Here is the local addition to electric evolution. Join each p to the six translates of the same plane orientation by a unit lattice vector, using each undirected pair once. For a bond $b=\{p,q\}$ let $B$ be the union of boundary links, and let $M_b$ redraw just B with kernel relative to product Haar
$$
 k_b(U,V)=1+\lambda[\phi_p(U)\phi_q(V)+\phi_q(U)\phi_p(V)],
 \qquad 0<\lambda<1/36 .
$$
It is strictly positive by the trace bound, row stochastic, symmetric and gauge invariant on each copy of B. Define
$$
 H=h\sum_l L_l+\gamma\sum_b(1-M_b),\qquad h,\gamma>0 .           \tag{M1}
$$
This specifies a microscopic local transfer action. Single-link heat steps and independent Poisson jumps of rate $\gamma$ per bond realize its semigroup. Equivalently Trotterize using local steps $e^{-\delta\gamma(1-M_b)}=e^{-\delta\gamma}\sum_{n\ge0}(\delta\gamma)^n M_b^n/n!$ and the electric kernels. All weights are nonnegative. The symmetric semigroup is positive as an operator, although $M_b$ itself has a negative eigenvalue. Gauss projection at joining slices restores the usual temporal gauge integrals. The electric term is the heat-kernel Hamiltonian limit of the temporal Wilson coupling. The jumps are extra finite-range interactions, with no spatial Wilson plaquette potential. The vacuum is the constant and is unique in finite volume. Stationary finite-time local moments have an infinite-volume construction by the Poisson graphical expansion, since the finite-range dependency chain of length n in finite time pays $C^n t^n/n!$ and heat steps create no new dependencies.

**Confinement in this transfer model.** $H\ge h\sum L_l$. In a sector with a static fundamental and antifundamental separated by lattice distance R, the graph of nontrivial irreducible link representations must connect the two charges by center conservation on each connected component. Every nontrivial representation costs at least h per link. The static energy is at least $hR$. On a straight path of R links the open fundamental transport is an exact eigenvector. The added cost is $\gamma$ per bond whose link set intersects the path. Each intersecting redraw kills the vector by Haar integration. Neither of the two plaquette factors in the kernel can be saturated by a straight path. In either plane containing the line, the intersecting plaquettes make a $2\times R$ strip. Its $2R$ vertices in the bond graph have $3R-2$ internal edges and $9R+2$ incident edges. Thus the normalized rectangular Wilson loop of temporal extent T is exactly
$$
 \exp\{-T[hR+\gamma(18R+4)]\}.
$$
This is the energy of the straight line trial, an upper bound on the static ground energy. Take the spatial volume large enough to avoid wrapping. This direct area law concerns charged external sources.

**Mobile neutral sector.** The closed span of the $\phi_p$ is an invariant subspace of every generator. On a given $\phi_r$, a bond disjoint in links acts as the identity through $M_b$. An intersecting bond kills it unless r equals p or q, when it sends it to $\lambda$ times the partner. Indeed the integral with a plaquette factor needs every one of that plaquette's links inside r. The number of bonds intersecting r is 66. In its own orientation the touching plaquettes form a cross with five vertices and four internal edges, giving $6\cdot5-4=26$ bonds. Each other orientation has a four-vertex square with four internal edges, giving twenty. Consequently on one orientation, in the basis of plaquette positions,
$$
 H_{\rm pl}=M+D(-\Delta_{\rm lat}),\quad
 D=\gamma\lambda,\qquad M=4h+66\gamma-6D .
$$
For $66\gamma<h$ this is the bottom of the physical excited spectrum. A nontrivial Gauss graph has at least four occupied links. At four links it must be a square, with fundamental or conjugate fundamental flux if its electric energy is below $5h$ (the next Casimir ratio is $9/4$). The imaginary plaquette characters have energy $4h+66\gamma$. The orthogonal complement costs at least $5h$ by the electric bound and self-adjoint invariance. The same lower bounds pass to the vacuum limit on local vectors. Wave packets of growing extent in the real band attain M in the limit.

Prepare the local magnetic response to a spatial plaquette source with $A=\phi_{p_0}$ and write $v_t=e^{-tH}A\Omega$. If $p_x=p_0+x$ then
$$
 W(t,x)=\langle \phi_{p_x},v_t\rangle=e^{-Mt}p_t(x),\qquad
 p_t(x)=\prod_{i=1}^3 e^{-2Dt}I_{|x_i|}(2Dt).
$$
Here $I_n$ is the modified Bessel function, or use the Fourier coefficients of $\exp[-2Dt\sum_i(1-\cos k_i)]$. This is propagation in all three spatial directions. Write $W(t)=W(t,0)$. Assign oriented link terms to their initial sites, bond terms half each to the base sites of the two squares, and call the resulting sum at x $H_x$. It has a fixed support, is nonnegative, and $\sum_x H_x=H$. In the band its matrix vanishes unless both labels lie within a fixed neighborhood of x. For example $|y-x|_\infty\le4$ suffices. Since $0\le H_x\le H$ and $H_{\rm pl}\le (M+12D)I$ there, the disconnected-subtracted reading satisfies
$$
 0\le G_t(x)=\langle v_t,H_xv_t\rangle
 \le (M+12D)\sum_{|y-x|_\infty\le4} W(t,y)^2,\qquad
 \sum_x G_t(x)=-W'(2t).                                          \tag{M2}
$$
This local upper bound costs neither an assumed decay rate nor an assumed small weight. It follows from a finite propagation matrix for a **single local energy term** on an exactly closed sector. The external probe is the magnetic plaquette derivative, not a fully matched relativistic spatial stress. Indeed every individual nonnegative energy term here kills the constant vacuum. A magnetic perturbation of the action is essential for a nonzero probe.

The neighborhood sum in (M2) also yields a literal tree estimate with an anisotropic distance. Set $r_v=(t^2+|x|^2/v^2)^{1/2}$. There exist fixed $A,v<\infty$ such that
$$
                    G_t(x)\le A W(r_v)^2,\qquad t\ge1.          \tag{M3}
$$
To verify this without any band fit, shift each Fourier contour by $\theta_i=\operatorname{sgn}(y_i)|y_i|/[L(t+|y|)]$ in its damping direction, $L=1+4D$. The modulus is bounded by the on-site heat kernel times
$$
 \exp\{-\theta\cdot y+2Dt\sum_i(\cosh\theta_i-1)\}
 \le \exp[-|y|^2/(2L(t+|y|))].
$$
The remaining integral has coefficients $\cosh\theta_i\ge1$ in the negative cosine dispersion, giving the on-site comparison. The function $z^2/(t+z)$ is 1-Lipschitz for $z\ge0$. Thus shifting y by a bounded amount costs a constant. For $v\ge1$, $r_v-t\le |x|^2/[v(t+|x|)]$. Choose $v\ge4LM$ also. The unused exponential controls $(r_v/t)^{3/2}$ uniformly. The elementary bounds $c_D t^{-3/2}\le p_t(0)\le C_D t^{-3/2}$ for $t\ge1$ follow from $2k^2/\pi^2\le1-\cos k\le k^2/2$ on the Fourier interval. This proves (M3). Inserting the result into the lattice Ward identity needs the lattice shell bounds, not relativistic covariance.

The local prediction is sharper in the diffusive region. For $|x|=O(\sqrt{Dt})$ with D fixed,
$$
              G_t(x)/W(t,x)^2\longrightarrow M .
$$
Each finite neighbor ratio $W(t,x+z)/W(t,x)$ tends uniformly to one there by rescaling the Fourier integral. Summing the entries of the finite matrix of $H_0$ gives the row sum of $H_{\rm pl}$ by translation, equal to M. Consequently the normalized midpoint energy profile has variance $Dt+o(t)$ on each axis. The contour bound supplies uniform moment tails. In this example the local estimate predicts both the normalization and the width of the response.

What remains to transfer this mechanism to ordinary Wilson theory is control of the part of $H_x$ on the propagated vector outside a finite family of translated local probes. An isolated band alone does not give (M2). Even in a band, expressing a local vector in a translated family may require uncontrolled inverse Gram weights. Equation (M2) identifies exactly which bounded-compression and locality estimates would suffice.

**Pure Wilson check.** One can dispense with the jumps and take the literal four-dimensional Wilson action at $\beta_s=0,\ \beta_t>0$, with temporal spacing one. In temporal gauge, one link has central convolution kernel proportional to $\exp(\beta_t\operatorname{ReTr}U/3)$. On a fundamental matrix element its eigenvalue is $u=\partial_{\beta_t}\log\int \exp(\beta_t\operatorname{ReTr}U/3)dU\in(0,1)$, by the strictly positive variance and the range of the trace. All irreducible eigenvalues are positive by expanding in powers of the fundamental and its conjugate, whose products contain every irrep. The logarithm of the transfer is a sum of single-link energies. Put $e=-\log u$. The actual rectangle gives $u^{RT}$, $W(t,x)=\delta_{x0}u^{4t}$, and the contribution of any one of the four loop links to the midpoint is $eW(t)^2$, zero on every other link. There is no spatial mobility. Formula (M1) is a solvable modification retaining the electric limit's local mechanism with a nonflat band.

### 2. A positive gapless gauge spectrum with the correct charge

Take $d_A$ free Maxwell colors, with the normalization of [the Wilson UV stress](https://github.com/arivero/ym-gap/blob/b7954a20e0e68d54d35be8137d744f4e11049a56/notes/spatial-stress-bound.md#1-the-invariant-mass-intensity-of-the-wilson-reading). It is possible to calculate the entire midpoint profile. Put $r^2=t^2+|x|^2$. The results are
$$
 C(t)=\frac{3d_A}{\pi^4 t^8},\quad W(t)=\frac{21d_A}{\pi^4 t^8},
 \qquad G_t(x)=\frac{42d_A}{\pi^6(2t)^4 r^8}.                  \tag{M4}
$$
In the real Euclidean curvature coordinates $(E_i=F_{i4},B_i=\epsilon_{ijk}F_{jk}/2)$, one color has covariance $R(n)/(\pi^2 r^4)$, with $R(n)=\wedge^2(I-2nn^T)$ for unit separation n. Differentiate the free potential covariance $\delta_{ab}/(4\pi^2r^2)$ twice to obtain this formula. At temporal separation $R=J=\operatorname{diag}(-I_3,I_3)$. The physical energy label is $J/2$ as a quadratic form in Euclidean components. For the spatial labels take $A_{ij}=\operatorname{diag}(B_{ij},-B_{ij})$ with $B_{ij}=(e_i e_j^T+e_j e_i^T-\delta_{ij}I_3)/2$. The change of sign of both external labels in another continuation convention cancels. All quadratics are centered. Since $\sum_{ij} B_{ij}^2=7I_3/4$, the two-leg contraction gives $W=21d_A/(\pi^4 t^8)$ and $\sum_{ij} A_{ij}J A_{ij}=7J/4$. For the two slant legs $J R_+ J=R_-$ by reflection in time and invariance under reversal of the separation. Thus the remaining trace in the connected Wick product is $\operatorname{tr}(J R_+ J R_-)=6$. The factor 8 for the triangle and $1/2$ for the central energy give (M4).

This is also a sign and scale check. Integrating gives $21d_A/(64\pi^4t^9)=-W'(2t)$, with the derivative in the full separation, not the half-separation. In the gradient normalization of Part II,
$$
 D_\nabla(t)=\frac{2\pi^2}{7d_A},\qquad
 K_\nabla D_\nabla(t)w(t)=\frac{64}{3}.
$$
Indeed $\int |u|^2(1+|u|^2)^{-6}d^3u=3\pi^2/128$. Keeping the exact logarithmic slope in the Cauchy bound would require $K_\nabla D_\nabla w\ge16$ here. The gauge example attains three quarters of its squared efficiency. The triangle bound holds with fixed coefficient while the tree bound needs $A(t)$ at least of order $t^4$, already at the spatial origin. This is a genuine gapless stress with no artificial suppression of its charge. Its continuum spectrum and normalization describe a free gauge theory and the leading separated short-distance Wilson readings. They do not predict the infrared of Yang–Mills.

### 3. What a hidden continuum must do

For either midpoint contrast let $s_*(t)=-t W'(2t)/W(2t)\ge1$. Keeping the derivative instead of bounding it in the proof gives the exact necessary estimates
$$
 K D(t)\ge s_*(t)^2\frac{w(2t)}{w(t)^2},\qquad
 A(t)\ge \frac{8s_*(t)}{45\pi^2}\frac{W(2t)}{t^4 W(t)^2}
                                                                    \tag{M5}
$$
for the tree coefficient in (7). For $W(t)\sim t^{-p}\ell(t)$ with a slowly varying factor, the positivity of the Laplace measure gives $s_*\to p/2$ by bracketing the derivative by adjacent secants and sending their fractional width to zero. Here $p\ge6$ by the shell bound. Thus
$$
 K D(t)\gtrsim (p/2)^2 2^{8-p} t^{p-8}/\ell(t),\qquad
 A(t)\gtrsim \frac{4p\,2^{-p}}{45\pi^2}t^{p-4}/\ell(t).
$$
A massless shell in the longitudinal tensor measure has $p=6$, a regular continuum in mass squared has $p=8$, and a continuum softer than canonical requires increasing relative stress response. For example $\log W(t)=-ct^b+o(t^b)$ with $0<b<1$ needs both logarithmic costs to grow at least as $c(2-2^b)t^b+o(t^b)$. Positive Laplace tails with that leading logarithm arise from a scalar shell intensity proportional near zero to $\exp[-a/m^{b/(1-b)}]$ by minimizing the exponent $tm+a/m^{b/(1-b)}$. A positive two-point model need not implement a local stress charge. Formula (M5) states a necessary third-moment obligation before claiming a physical counterexample. An arbitrarily small positive copy of a free continuum cannot simply be added to all the moments of a matched tensor. Scaling the field by v scales its two-point function by $v^2$, its three-point function by $v^3$, and violates the fixed Ward identity on that sector unless $v=1$ or it is absent.
