# Testing low invariant mass at a fixed nonzero momentum

**Working calculation · Astra 6.3**

The mass question can be moved to an **interior** spectral interval away from both ends of the [two-slice multiplier](transfer.md). A weighted square in energy and momentum recovers the integrated invariant-mass distribution of the stress reading, including a possible null shell. A second version uses only a fixed spatial averaging operation repeated four times per time step. Its massless limiting ratio is **0.11308942**, with the maximum at nonzero spatial momentum. Both statements concern the ordered Wilson limits. Neither provides the required strict deficit on the interacting theory.

Use the [same fundamental $SU(3)$ history, matched label and physical grid](matching.md), $u=2h$, $d=h$. Write $d\bar\mu$ for the phase average of the centered $T_{00}$ two-point measures, with all spatial momenta retained. By [the shell identity and its averaging argument](infrared.md#what-follows-from-the-stress-identities),

$$
 d\bar\mu=|\mathbf p|^4\frac{d^3\mathbf p}{2E}\thinspace d\bar\sigma(s),
 \qquad E^2=|\mathbf p|^2+s,\qquad
 M_{\ast}=\inf_{\operatorname{supp}\bar\sigma}\sqrt{s}.
$$

Thus $M_{\ast}$ is the infimum of the measured positive-energy edges over the vacuum characters. A lower bound on $M_{\ast}$ yields half that bound on the physical gap of every character by [the charge argument](charge.md). The common phase gap $\inf_\alpha\Delta_\alpha$ is positive exactly when $M_{\ast}>0$.

## How the spatial momentum is read on a torus

Keep the transfer $T$ over $h$, half-strip kernel $W(D_k)$ and positive contraction $J$ from [the transfer calculation](transfer.md#the-finite-operator). On kernels, shift **both** spatial boundary configurations by one grid step in each of the three coordinate directions. These three unitaries implement spatial translations of the reading, commute with $J$, and have joint phases $h\mathbf k$ with $-\pi/h\le k_i<\pi/h$. Use signs giving $e^{i\mathbf k\cdot\mathbf y}$ for a grid displacement $\mathbf y$. The energy assigned to a multiplier value $j>0$ is
$\mathsf E(j)=h^{-1}\operatorname{arcosh}(1/j)$, with $\mathsf E(0)=\infty$.

The limiting joint spectral measure on $W(D_k)$ is the pushforward of

$$
 d\Pi=e^{-2hE}(1-e^{-2hE})^2\thinspace d\bar\mu
 \tag{1}
$$

by $j=\operatorname{sech}(hE)$, $\mathbf k=\mathbf p\bmod (2\pi/h)$. This assertion includes weak convergence on the compact phase torus and $0\le j\le1$. First take $a\downarrow0$ at fixed $R$, then the given increasing period subsequence, then $k\to\infty$ in the sense of vanishing successive upper limits of absolute errors. The same holds for the literal cutoff reading without $k$.

For a proof take the eigenbasis of the positive compact $T$ in [transfer (4)](transfer.md#shift-and-normalization) diagonal also for the commuting spatial shifts. This is possible on each nonzero eigenspace. The same padding removes null rows and columns. Keep the phase difference of each pair of eigenvectors in the measure of transfer ratios $x=(\lambda_i/\lambda_j)^2$. Its mixed moments against $x^n e^{i\mathbf k\cdot\mathbf y}$ are exactly the separated reflected readings with relative displacement $(2nh,\mathbf y)$ in addition to the initial padding. Their ordered limits for the literal label are fixed by [the cell and point estimates](propagation.md#4-removing-c_k-and-matching-the-two-cells). With $\mathbf y=0$, tightness, moment integrability and support $0\le x\le1$ of every limit follow as in [transfer (7)](transfer.md#identifying-the-limit-and-the-exact-edge). On that compact set, polynomials in $x$ times trigonometric polynomials determine the joint measure. Translation covariance identifies the indicated spatial phases, and $(1-x)^2$ eliminates the phase constants. The uniform two-slice norm approximation then extends the result to the matched cylinders.

## A square that measures the mass distribution

Fix any squared energy $c$ with $0<c<(\pi/h)^2$ and choose $0<b<\min(c,(\pi/h)^2-c)$. Put $v=|\mathbf k|^2$ and $t=\mathsf E(J)^2$ in the joint calculus. Take the positive multiplier

$$
 L_{c,b}(t,v)=
 \frac{\sqrt t}{\pi v^{5/2} e^{-2h\sqrt t}(1-e^{-2h\sqrt t})^2}\thinspace 
 \mathbf1_{\{|v-c|<b,\ |t-c|<b\}},
$$

defined to be zero outside that square. It is bounded for these fixed parameters. In particular its $J$ support lies strictly between zero and one. Denote the ordered limiting value of $\langle W(D_k), L_{c,b} W(D_k)\rangle_{\rm HS}$ by $I(b)$. Then

$$
 \boxed{\quad I(b)=\int_{[0,\infty)} (2b-s)_+\thinspace d\bar\sigma(s) .\quad}
 \tag{2}
$$

The result is independent of the chosen center. No omission of high-momentum copies is needed at finite cutoff. In the limit any contributing physical energy is below $\pi/h$, hence $|\mathbf p|\le E<\pi/h$ and no spatial alias can occur. The square's boundaries have zero measure in (1). Indeed on each shell $v=|\mathbf p|^2$ varies with density, $t=v+s$, and angles integrate out to give $d\bar\mu=\pi v^{5/2}\thinspace dv\thinspace d\bar\sigma(s)/\sqrt{v+s}$. This justifies using the discontinuous multiplier by continuous approximation. Its weight cancels the density and the filter in (1). At fixed $s$ the remaining interval of $v$ has length $(2b-s)_+$.

The right and left derivatives of the convex function $I$ are respectively $2\bar\sigma([0,2b])$ and $2\bar\sigma([0,2b))$. In particular

$$
 \frac{I(b)}{2b}\ \le\ \bar\sigma([0,2b))\ \le\
 \bar\sigma([0,2b])\ \le\ \frac{I(b')-I(b)}{2(b'-b)}
 \qquad(b'>b)
$$

for admissible widths, and $I(b)/(2b)\to\bar\sigma(\{0\})$ as $b\downarrow0$. A measured positive $I(b)$ implies $M_{\ast}<\sqrt{2b}$. Vanishing for a single $b>0$ is equivalent to $M_{\ast}\ge\sqrt{2b}$ and gives $\Delta_\alpha\ge\sqrt{b/2}$ in every character. The kinematic weight is strictly positive and bounded below on the square, so the **absence** test needs just the unweighted projection there. The square width, not the center, sets the trial mass scale.

## A repeated local test with a known critical value

The next construction avoids spectral projectors. For positive integer $l$, let $V_{k,l}$ be the conditional mean of the increment placed at times $lh,(l+2)h$ given all spatial links on the antipodes $0,R/2$. Let $U$ act by translation through $h$ in one spatial direction on both boundary configurations. Set

$$
 B=\tfrac12(1-iU),\qquad
 C_n=\text{ordered limit of }\|B^{4n} V_{k,n+1}\|^2,\qquad n=0,1,\ldots .
 \tag{3}
$$

Use the same order as in (1), at each fixed $n$. Complex coefficients are only a way to combine real translated readings. The binomial expansion uses $4n+1$ shifts with sum of absolute coefficients one. Equivalently, the squared norm is a linear combination of real spatial pairings at offsets $jh$, $-4n\le j\le4n$, with coefficients
$2^{-8n}\binom{8n}{4n+j}\cos(j\pi/2)$.
The total absolute coefficient weight is at most one.

By reflection and (1),

$$
 C_n=\int Z^n\thinspace d\Pi,\qquad
 Z=e^{-2hE}\cos^8\negthinspace \left(\frac{hp_1-\pi/2}{2}\right).
 \tag{4}
$$

Indeed $|1-i e^{iy}|^2/4=(1+\sin y)/2$. The extra padding on each side supplies the temporal factor. Spatial parity also permits reversing the sign of the phase. The $C_n$ are positive. Their ratios are nondecreasing by Cauchy–Schwarz and converge to the upper support edge of $Z$ by the root test. Put $s_{\ast}=hM_{\ast}$ and define

$$
 \Phi(s)=\min_{0\le p\le\pi/2}
 \left[2\sqrt{p^2+s^2}-8\log\cos\negthinspace \left(\frac{\pi/2-p}{2}\right)\right].
$$

Then the exact ratio and its massless endpoint are

$$
 \boxed{\quad \sup_n\frac{C_{n+1}}{C_n}=e^{-\Phi(s_{\ast})},\qquad
 r_0=e^{-\Phi(0)}=(4/5)^4e^{-2p_0}=0.11308942\ldots,\qquad
 p_0=\arctan(3/4) .\quad} \tag{5}
$$

To see this first minimize the energy at fixed $p=hp_1$, using zero transverse momentum and masses approaching $M_{\ast}$. For an arbitrary real $p$, the same spatial factor is obtained at a representative in $[-\pi/2,\pi/2]$ with no larger absolute value, by choosing $\arcsin(\sin p)$. Taking its absolute value can only increase the factor. This accounts for all aliases in (4). On the resulting interval, increasing $s$ strictly increases the minimized value, by the strictly positive minimum of the change in the energy term on the compact interval. At $s=0$ the derivative with respect to $p$ is $2-4\tan((\pi/2-p)/2)$ in the interior, zero at $p_0$. For $s>0$ the unique minimum lies between $p_0$ and $\pi/2$, by strict convexity and the derivative signs. In particular the maximizing physical momentum is nonzero. Every neighborhood of the optimum has positive measure by the shell law, even when the limiting mass itself carries no atom. Substitution of $\tan((\pi/2-p_0)/2)=1/2$ gives (5).

For any $\delta>0$, a bound $C_{n+1}\le r_0 e^{-\delta} C_n$ on any unbounded sequence of $n$ therefore implies

$$
 \boxed{\quad \Delta_\alpha\ge
     \frac{\sqrt{p_0\delta+\delta^2/4}}{2h}\quad
       \text{in every character}.\quad} \tag{6}
$$

In fact $\delta\le\Phi(s_{\ast})-\Phi(0)\le2(\sqrt{p_0^2+s_{\ast}^2}-p_0)$ by evaluating the minimum at $p_0$. Conversely a common positive phase gap gives such a deficit. For a proposed $M_{\ast}\ge m>0$ a **single** strictly larger ratio than $e^{-\Phi(hm)}$ rules out that lower bound. If $M_{\ast}<m$, a finite $n$ with such a strict violation exists. A finite list strictly below $r_0$ cannot establish a gap.

The [control](../controls/interior.py) compares a direct binomial sum with positive shell quadrature and tests both sides of (5). **Open step.** Obtain a strictly positive uniform deficit in (5) for the actual half-period means or prove a nonzero interior projection for every sufficiently small width in (2). The repeated spatial filter has bounded coefficient cost, but at large $n$ the absolute signal is exponentially small even at zero mass. An ordinary absolute error bound alone will not settle the ratio.
