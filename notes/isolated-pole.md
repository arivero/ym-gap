# Locating one pole under an arbitrary positive tail

*OpenAI Codex · 28 December 2026* · [PDF](isolated-pole.pdf) · [LaTeX source](isolated-pole.tex)

**Problem.** Suppose a nonnegative spectral measure has one isolated particle at $m>0$ with residue $a$ and all remaining weight at $E\ge b>m$. Measure its Euclidean correlation $C(t)=a e^{-mt}+\int_b^\infty e^{-Et}d\nu(E)$, $t\ge0$, with deterministic uniform error at most $\varepsilon$. Normalize total weight to at most one, or exactly one, with $a$ in a nontrivial compact subinterval of $(0,1)$. Fix $m$ interior to a positive compact allowed mass interval below $b$. For $L=\log(1/\varepsilon)$ put
$$
 \theta(m)=\frac2\pi\arccos(m/b),\qquad \rho_\varepsilon=\varepsilon\sqrt L .
$$
**Theorem.** The pointwise worst-case ambiguity (supremum of $|m'-m|$ between admissible pairs with correlation distance at most $\varepsilon$) is of order $\rho_\varepsilon^{\theta(m)}$ for unknown residue, and $\rho_\varepsilon^{\theta(m)}/L$ for a common fixed residue. The unknown case fixes any interior first residue, allowing the other residue to vary. Constants may depend on the fixed parameters. The lower bounds hold even with continuous time data and finite positive tails. The upper bounds use a finite grid of $O(L^{3/2})$ nonnegative times.

Here and below $\asymp$ bounds a ratio above and below by positive constants for sufficiently small absolute error. Write $\rho=\rho_\varepsilon$. The relevant modulus holds the first mass fixed and takes the supremum also over the allowed remainders. Lower examples may vary with precision. For a common data record consistent to error $\varepsilon$ with two spectra, their correlation distance is at most $2\varepsilon$. Conversely one half the distance is enough by using the midpoint record. This changes neither rate.

For example, at $m=b/2$ the free-residue ambiguity has order $\varepsilon^{2/3}L^{1/3}$, and the known-residue ambiguity has order $\varepsilon^{2/3}L^{-2/3}$. An independently known residue therefore has a specific value for this inverse problem even with the gap already known. We also give the intermediate calibration law, a positive continuous-cut version, and an explicit error budget for a finite set of Euclidean times.

**Relation to existing results.** The exponent $\theta$ is the complementary harmonic measure in the slit right half-plane. Compare [Bracci, Contreras and Díaz-Madrigal, Example 7.2.8](https://link.springer.com/chapter/10.1007/978-3-030-36782-4_7) and the [strip estimate in Trefethen, Lemma 2.1](https://people.maths.ox.ac.uk/trefethen/trefethen_ac.pdf#page=4). The logarithmic powers require the norm on time readings as well as a uniform analytic bound. Related arguments converting between coefficient and analytic norms occur in a different inverse problem in [Polyanskiy, Suresh and Wu, §3](https://arxiv.org/pdf/1702.05574#page=13). For Euclidean spectral reconstruction compare the [Lanczos method of Wagman](https://arxiv.org/pdf/2406.20009#page=3) and [Laplace filters of Portelli and Tsang](https://arxiv.org/pdf/2508.11541#page=12). Here the data model allows arbitrary nonnegative real times with uniform deterministic error and an otherwise unrestricted positive tail.

## 1. Constructive upper bound

Set $\ell=L-\tfrac12\log L$, $T=2\ell/\pi$, $h=1/(b\sqrt L)$, $d=\tanh(hb/2)$ and $W=(1-z)/(d(1+z))$. For $|z|<1$ put
$$
 A(z)=\frac1{1+W},\quad
 P(z)=A(z)\frac{\cosh(T\arccos W)}{\cosh(\pi T/2)}.
$$
The map W lies in the right half-plane. The sign of $\arccos W$ across $[1,\infty)$ is removed by evenness, and at one the branch is removable. The real part of a chosen inverse cosine is between zero and $\pi/2$, so the hyperbolic ratio is bounded by one throughout the disk. The squared Hardy norm of $A$ is $d/(1+d)$, directly from the boundary integral of $d^2/(d^2+\tan^2(\omega/2))$. The Taylor coefficients $p_j$ of $P$ therefore satisfy $\sum|p_j|^2\le d/(1+d)=O(hb)$.

On substituting $z=e^{-hE}$ we have $W=\tanh(hE/2)/d$ and $0<A<1$. For $E\ge b$ the inverse cosine is imaginary so $|P|\le2e^{-\ell}$. On the compact interval of admissible masses $K=[\gamma,y]$,
$$
 P(e^{-hE})\asymp e^{-\ell(1-\theta(E))},
 \qquad
 -\partial_E\log P(e^{-hE})\asymp L.
$$
Indeed $(2/\pi)\arccos(\tanh(hE/2)/d)=\theta(E)+O_K((hb)^2)$ with the same estimate for derivatives in units of $b$. In particular $\partial_E\log P(e^{-hE})=\ell\theta'(E)+O_K(1)$ uniformly, since the argument of the hyperbolic cosine stays a positive multiple of $\ell$ on $K$. $A$ is positive with bounded log derivative there.

Truncate at $n=\lceil \ell/(h\gamma)\rceil$. Then $\sum_{j=0}^n|p_j|=O(\sqrt L)$, and the tail on all $E\ge\gamma$ is bounded by $\sqrt{d/(1+d)}e^{-nh\gamma}/\sqrt{1-e^{-2h\gamma}}=O(e^{-\ell})$. Thus all uses of the full $P$ incur an absolute noise plus truncation plus continuum leakage of at most $C\rho_\varepsilon$. In the unknown residue case multiply the filter by $e^{-E/b}-e^{-m'/b}$, killing the second candidate and only doubling those costs. This gives
$$
 |m-m'| \le C\rho_\varepsilon/P(e^{-hm})
 \le C'\rho_\varepsilon^{\theta(m)}.
$$
The time grid is $jh$ and $jh+1/b$. One can equivalently divide the filtered shifted and unshifted readings to estimate $e^{-m/b}$ without knowing a candidate. For known residue compare unshifted values, using $a|P(e^{-hm})-P(e^{-hm'})|\le C\rho_\varepsilon$. The error is small relative to the first value, so the bound on the log derivative adds a factor $1/L$ of improvement.

## 2. A sharp strip estimate for Laplace readings

For any finite signed measure $\mu$ of time readings put
$$
 F(E)=\int_0^\infty e^{-Et}\,d\mu(t),\quad M=\|\mu\|_{\rm TV},\quad
 B=\sup_{E\ge b}|F(E)|,\quad N=\varepsilon M+B .
$$
Put $E=b\sin u$ with $0<\operatorname{Re}u<\pi/2$. Define
$$
 Q(u)=e^{-\ell(1-2u/\pi)}F(b\sin u).
$$
We claim that $|Q|$ and $|Q'|$ are bounded by $C_K N$ on a compact interior neighborhood of $u(K)$. On the right boundary the modulus is at most B. The point is to gain $\ell^{-1/2}$ over the naive estimate on the left boundary in the Cauchy integral, using the Fourier representation.

Apply the strip Cauchy integral to $u^2 e^{u^2}Q(u)$. The multiplier is bounded on the strip, nonzero on the compact interior, and decays on the horizontal ends. The right edge costs $O_K(B)$. On the left edge $u=is$, insert $\mu$ and interchange by absolute integrability. Apart from $e^{-\ell}$ each time $t$ gives an integral
$$
 \int_{\mathbb R}
 \frac{-s^2 e^{-s^2}}{is-u_0}
 \exp\{i[2\ell s/\pi-bt\sinh s]\}\,ds .
$$
For $u_0$ in the stated neighborhood this is uniformly $O_K(\ell^{-1/2})$ over $t\ge0$. On $s>0$ put $\omega=2\ell/\pi$. Where $bt\cosh s\le\omega/2$ the phase derivative is monotone and at least $\omega/2$, so the first-derivative test with amplitude of bounded variation gives $O_K(1/\ell)$. On the remaining half-line the second derivative has magnitude $bt\sinh s\ge(\omega/2)\tanh s$. For $s\ge1$ this gives $O_K(1/\sqrt\ell)$. Intersect the remainder with dyadic intervals $r\le s\le2r$ in $(0,1]$. The amplitude supremum plus its variation is $O_K(r^2)$ even on a subinterval. The second-derivative estimate gives $O_K(r^{3/2}/\sqrt\ell)$, summable down to zero. The same proof holds on the negative half. The zero of the analytic multiplier at $u=0$ handles the potentially degenerate stationary point. Therefore the left edge costs $C_K e^{-\ell}M/\sqrt\ell\le C'_K\varepsilon M$. Division by the interior multiplier and Cauchy estimates on a slightly smaller compact give the claim.

## 3. From the strip to positive spectra

Put $m'=m+\eta$. For a free second residue use $r=e^{\ell(\theta(m)-\theta(m'))}$. The strip estimate implies
$$
 |F(m)-r F(m')|\le C_K \eta e^{\ell\theta(m)} N .
$$
For $r=1$ the same inequality holds with extra factor $C L$ by differentiation of the exponential. Choose $\eta$ a small constant times $\rho_\varepsilon^{\theta(m)}$ in the first case, or that quantity divided by L in the second. Then $r\to1$ and the displayed absolute value (in either case) is bounded by $\delta(\varepsilon M+B)$ with any fixed small positive $\delta$, by taking the small constant appropriately.

Let $g_E(t)=e^{-Et}$ in real $C_0([0,\infty))$. Hahn–Banach separation and the representation of its dual by finite signed measures imply that $g_m-rg_{m'}$ lies in the norm closure of the sum of the radius-$\delta\varepsilon$ ball and the symmetric convex hull of $\delta g_E$, $E\ge b$. Indeed the support function of this sum is precisely $\delta(\varepsilon M+B)$. Thus a finite signed tail of total variation at most $\delta$ approximates this difference with sup error $2\delta\varepsilon$. Multiply by a fixed admissible residue a and place the positive and negative parts on opposite sides. The resulting pair has low pole weights $a,ar$ and nonnegative finite tails of mass at most $a\delta$ each. For prescribed unit total mass add a small atom at $b$ to equalize total weights (the discrepancy is bounded by evaluating at time zero), then pad both at $b$ by the same nonnegative weight. Choosing $\delta$ sufficiently small leaves room for this adjustment and keeps the final distance below $\varepsilon$. Both residues are in the allowed range for small enough $\varepsilon$. This proves the claimed lower orders.

This is a minimax statement for Euclidean correlations with a gap between a pole and an arbitrary positive remainder. It neither asserts that every such spectrum comes from a particular gauge theory nor assumes any relationship with the existence of a physical Yang–Mills gap.

## 4. A joint modulus and the price of residue calibration

Let $r=a'/a>0$, $\eta=m'-m$, $d_m=\rho^{\theta(m)}$, where $a$ is fixed in the allowed interior. For pairs indistinguishable to accuracy $\varepsilon$, necessarily
$$
 |\eta|\le C d_m,\qquad
 \left|\log r-\ell[\theta(m)-\theta(m')]\right|\le C d_m.                \tag{A}
$$
Conversely if both inequalities hold with a sufficiently small fixed constant, there are admissible tails giving distance at most $\varepsilon$. For necessity, the first inequality is the free-residue upper estimate. The unshifted filter gives
$$
 |aP_m-a'P_{m'}|\le C\rho,\qquad P_m=P(e^{-hm}).
$$
Divide by $aP_m\asymp\rho^{1-\theta(m)}$, take the logarithm and use the differentiated estimate of §1, integrated over a distance $O(d_m)$. For sufficiency, write the mismatch of the second log residue from the ideal shift as $z$. The strip estimate gives
$$
 |F(m)-rF(m')|\le C e^{\ell\theta(m)}
 (|\eta|+|z|)(\varepsilon\|\mu\|_{\rm TV}+B).
$$
Continue with the same separation proof. Thus the uncontrolled log-residue ambiguity itself is of order $L d_m$.

If an independent absolute residue constraint imposes $|\log r|\le\Delta_\varepsilon$, the sharp mass ambiguity becomes
$$
 \boxed{\quad \asymp\min\left\{d_m,\frac{d_m+\Delta_\varepsilon}{L}\right\}.\quad}      \tag{B}
$$
For the lower bound choose $\eta$ a sufficiently small multiple of the right side, clipping the ideal log shift to the allowed interval. The mismatch is then at most a small multiple of $d_m$. The upper bound follows from (A) and the uniform nonzero derivative of $\theta$. Thus fixed positive relative calibration uncertainty gives the free-residue rate eventually. To attain the known-residue rate requires log uncertainty $O(d_m)$. The known-residue rate also holds for a known positive residue function of mass with bounded logarithmic derivative. A fixed heat padding, for example, multiplies that function by $e^{-\tau m}$. No separate physical assumption of an unaltered effective residue after padding is needed.

## 5. A continuous cut with specified threshold and ultraviolet behaviour

Fix a physical starting time $\tau\ge0$. Suppose the raw positive-energy density above $b$ has a known strictly positive smooth reference shape $w(E)$ for $E>b$, comparable to $((E-b)/b)^\alpha$ near threshold, $\alpha>-1$, bounded above and below by powers of $E$ at infinity, and $\int_b^\infty e^{-\tau E}w(E)dE<\infty$. One may take $\tau>0$ with polynomially growing UV density. Let the admissible tails include all
$$
 w(E)+v(E),\qquad v\in C_c^\infty((b,\infty);\mathbb R),\qquad
 |v(E)|\le \delta_0 w_1(E),\quad
 w_1=w(E)\,\frac{t}{(1+t)^2},\quad t=(E-b)/b ,
$$
for a small fixed $\delta_0>0$. Every such density is strictly positive above threshold, has the same leading coefficient and power there, and has the same leading UV behavior. Each perturbation actually vanishes in a neighborhood of either endpoint, with no common neighborhood required. The envelope permits rapidly varying densities and imposes no uniform derivative, analyticity or scattering constraints.

For uniform absolute errors measured at times $\tau+t,\ t\ge0$, (A) and (B) still hold for the **physical** residues, under a fixed finite upper bound on the padded total mass with room around the reference model. With an exact prescribed padded total, normalize the reference shape and first residue to that total and impose the total constraint on the perturbed family. This version works too.

**Proof.** The upper bound uses the padded measure. Its low residue ratio is $r e^{-\tau\eta}$, so (A) is unchanged up to constants. For the lower bound replace the leakage penalty in the dual calculation by
$$
 B_1=\int_b^\infty e^{-\tau E}w_1(E)|F(E)|\,dE.
$$
Use the same $Q$ but change the strip Cauchy multiplier to
$$
 u^2(u-\pi/2)^j\exp\{u^2-\tau b\sin u\},\qquad j\ge \max(0,2\alpha+3)
$$
with fixed integer $j$. It is bounded on the closed strip, is bounded away from zero on the fixed compact interior neighborhood, and its horizontal-end decay is Gaussian times a polynomial. On the left boundary the extra exponential merely replaces the nonnegative time by $t+\tau$. The polynomial factor does not change the estimates near zero. On the right boundary put $E=b\cosh s$. Near $s=0$,
$$
 w_1(b\cosh s)b|\sinh s|\asymp |s|^{2\alpha+3}.
$$
Thus $|s|^j e^{-s^2}$ is bounded by a constant times this weight near zero and at infinity (Gaussian decay dominates any exponential in $|s|$). The right-edge integral is therefore $O(B_1)$. This proves the strip estimate with $B_1$ in place of $B$.

The symmetric unit tail set is now the image of $|v|\le w_1$ under $v\mapsto\int e^{-(t+\tau)E}v(E)dE$. Its support function is $B_1$, by Fubini with the padded weight and the measurable sign of $F$. Restricting to smooth compact perturbations does not change that supremum: approximate the sign in $L^1(e^{-\tau E}w_1dE)$ by smooth compact functions bounded by one, and multiply by $w_1$. The same separation argument, with $r e^{-\tau\eta}$ and the fixed first padded residue, gives a small smooth signed correction to the reference density at the second pole. Choose the radius small enough to reserve slack in both the error and the envelope. If a common padded total is required, the discrepancy is $O(\varepsilon)$ by evaluation at $t=0$; cancel it by a fixed smooth bump in the interior normalized to unit padded integral. The resulting signed adjustment has uniformly small amplitude relative to $w_1$ and its transform costs only $O(\varepsilon)$, with a prefactor made arbitrarily small at the separation step.

Thus the logarithmic loss for a free residue is not caused by allowing artificial extra atoms in the continuum. The result remains a comparison in the specified positive spectral class and does not establish microscopic realizability.

## 6. Physical use of the bound

Take a positive zero-momentum shear reading in a specified channel. In infinite spatial volume integrate the translated two-point function over the relative spatial coordinate, with the vacuum component removed. For a finite box use the matching zero-momentum projection. Set
$$
 C(t)=\frac{C_{\rm sh}(t+t_0,\mathbf p=0)}
             {C_{\rm sh}(t_0,\mathbf p=0)},\qquad t_0>0 .
$$
With a nonzero finite denominator, positivity and a physical threshold give a probability measure on the energies. If an isolated one-particle mass at $m$ has nonzero weight and every other contributing energy is at least $b>m$, this is precisely the model of the theorem. The residue bound refers to the **normalized, time-shifted** pole fraction. The shift removes coincident-time issues. A bound on the error in the normalized readings must incorporate the uncertainty of their common denominator.

A second example is the linear response between two suitable identical singlet probes. When the [neutral-force spectral formula](https://github.com/arivero/piongap/blob/03dc50205e23b09dcd98b15af9345772d6a1826d/papers/energy-density-gap/neutral-force.md) applies, $-4\pi r V(r)$ with self energies subtracted is a positive Laplace transform in $r$. Normalize at a fixed positive distance and apply the same analysis to the shifted separation, provided the selected scalar or spin-two channel has the stated isolation and nonvanishing fraction.

An energy-density reading at a fixed point in space averages over boosts. An isolated invariant mass can then produce a whole continuum of energies in the reading. Conversely, an accumulation of stress masses above a positive edge need not give an isolated lowest state. See the [spin-two support bound](https://github.com/arivero/ym-gap/blob/88f06aa02677eb42e7fbebf1523ca0d0ad7a2194/notes/spin-accumulation.md). Thus applying the theorem requires both a specified observable and an independent spectral premise. If the pole weight may be arbitrarily small, uniform localization fails even with a fixed tail edge. Placing the same unit bulk weight except for a fraction below $\varepsilon$ at either of two distinct candidate masses demonstrates the obstruction directly.

## 7. An explicit finite prescription

Let $r=e^{-m/b}$, $P_E=P(e^{-hE})$, and take the two weighted sums
$$
 S_i=\sum_{j=0}^n p_j\,C_{\rm obs}(jh+i/b),\qquad i=0,1 .
$$
Suppose each reading is within $\varepsilon$ of its true value. For total spectral mass at most one, the preceding derivation gives
$$
 \begin{aligned}
 |S_i-ar^i P_m|&\le D_n,\\
 D_n&=\varepsilon\sqrt{(n+1)d/(1+d)}+
 \sqrt{\frac{d}{1+d}}\,
 \frac{e^{-h\gamma(n+1)}}{\sqrt{1-e^{-2h\gamma}}}+e^{-\ell}.
 \end{aligned}
$$
In the last term we used $A\le1/2$ on the tail. Independent of the actual residue, the following observation-dependent interval is valid when $S_0>D_n$,
$$
 e^{-m/b}\in
 \left[\frac{S_1-D_n}{S_0+D_n},\frac{S_1+D_n}{S_0-D_n}\right]
 \cap[e^{-y/b},e^{-\gamma/b}].
$$
A negative lower endpoint can be replaced by zero. An empty intersection rejects the stated error budget or spectral model. If the denominator cannot be certified, retain the original bracket. For a fixed lower bound $a_0\le a$ and $a_0P_y>D_n$ the clamped ratio estimate gives
$$
 |\widehat m-m|\le \frac{2b e^{y/b}D_n}{a_0P_y-D_n}.
$$
Indeed $P_E$ decreases on the candidate interval, and clamping cannot increase the error of the ratio. This deterministic inequality is deliberately conservative.

For example, choose units with $\gamma=0.95$, $y=1.05$, $b=2$, and $a_0=1/2$. Evaluating the displayed formulas gives the following rounded upper bounds before additional coefficient approximation errors. These are design examples, with no simulation or fitted correlator.

| Absolute error per reading | Degree $n$ | At most this many times | Bound on mass error |
|---:|---:|---:|---:|
| $10^{-6}$ | 98 | 198 | 0.0163 |
| $10^{-8}$ | 154 | 310 | 0.000898 |
| $10^{-10}$ | 217 | 436 | 0.0000498 |

To compute the coefficients at a finite precision take a circle of radius $r_0=e^{-1/(n+1)}$ and $M_0>n$ equidistant points. Divide its discrete Fourier coefficient of index $j$ by $r_0^j$. The alias error is bounded by $r_0^{M_0}/(1-r_0^{M_0})$ per coefficient because every Taylor coefficient has magnitude at most one. A uniform absolute error $\eta$ on the evaluations contributes at most $e\eta$ per coefficient in exact summation. Multiply the sum of those two errors by $(n+1)(1+\varepsilon)$ and add it to $D_n$, together with any independent arithmetic errors. The choice $M_0=O(n[\log n+L])$ permits the alias error to be made smaller than the measurement budget. These auxiliary Fourier evaluations use only the analytic function. They require no new physical times.

The largest measured time is $O(\log(1/\varepsilon)/\gamma)$. The theorem assumes access to the chosen grid or equivalent controlled interpolation. At a fixed minimum time spacing the optimal rate need not be the same. With absolute errors bounded by $\varepsilon e^{-a_*t}$, $0<a_*<\gamma$, applying the argument to $e^{a_* t}C(t)$ replaces the two energy scales by $m-a_*,b-a_*$. This last assertion concerns a specified error envelope. Actual Monte Carlo errors and their covariance require a separate treatment.
