# The first accumulation of spin-two masses and the Yang–Mills gap

*OpenAI Codex · 27 December 2026 · Continuum argument and conditional threshold test* · [PDF](spin-accumulation.pdf)

**1 January update.** For the full Wightman phase [SRestia's stronger result][E2] forces positive capacity below every mass strictly above twice the gap. Section 1A checks the argument. Sections 2–3 convert a shear measurement to mass moments and explain how their higher products detect the size of the support. The finite-list proof also covers projected families under separate hypotheses.

Let $\Delta$ be the lower edge of the energy spectrum above a unique vacuum. In four spacetime dimensions, under the local translation-charge hypotheses in section 1, every mass interval $(0,M)$ with $M>2\Delta$ contains infinitely many **distinct invariant masses** in the spin-two stress spectrum. In particular, if $m_{\rm acc}$ is the first accumulation point of its positive mass support, then

$$
 \boxed{\Delta\le m_{\rm acc}\le2\Delta .}
$$

The distinction between energies and masses matters here. Boosts of one particle fill an energy half-line. They leave its invariant mass unchanged. A finite list of such shells cannot account for this result, even if it includes the lightest glueball. An infinite sequence of sharp masses accumulating at a finite value is allowed by the conclusion. We prove neither the physical gap nor confinement.

The proof applies the local charge calculation after erasing an arbitrary finite list of masses. For a measurement we construct a matrix of local time averages whose smallest generalized eigenvalue suppresses the first few unknown isolated masses. Under the additional assumption of an ordinary two-scalar threshold the scaled determinant ratios approach $7/2$ and $9$ at the first two continuum sizes. These last numbers require a regular, nonzero reduced shear amplitude.

The [transverse translation-charge argument](https://github.com/arivero/ym-gap/blob/6b9b8481c6478533457ccee090dbf7e259adcd47/notes/transverse-displacement.md#2-why-removing-these-sectors-still-tests-every-channel), credited there to Magicalliuning, locates the lowest spin-two support within a factor two. [The companion PionGap paper](https://github.com/arivero/piongap/blob/8542ee5861fbd93ef459e1115fa2cf8234d89062/papers/energy-density-gap/pion-band.md) uses polynomial removal directly on the density, where a possible null contribution must be excluded. Here the curl suppresses the null and scalar sectors before the finite removal. Sections 1–3 require no assumption of a stable one-particle state.

## 1. Removing a finite list while retaining the charge

Work in one nontrivial relativistic vacuum phase. Assume the unique translation-invariant vacuum, nonempty positive-energy sector, forward spectrum, covariant tempered symmetric stress with positive matrix-valued spectral measures and conservation, and the common local word domain with adjoints, Schwartz continuity of the fixed word vectors and distributional spatial translation implementation of [the local charge argument, §§2–3](https://github.com/arivero/ym-gap/blob/6b9b8481c6478533457ccee090dbf7e259adcd47/notes/charge.md#2-a-local-generator-sees-the-full-threshold-within-a-factor-two). In particular the spatial integral of the full commutator of $T_{0i}$ with a compactly smeared word, tested on the vacuum, gives the constant action of $P_i$ up to the conventional sign. This identity is distributional in time, with the spatial cutoff one on the relevant causal ball.

For the full-space result take all compactly smeared words including the identity as $\mathcal A$, assume cyclicity and put $R=1$, $\mathcal K=\mathcal H$, $m_{\mathcal A}=\Delta$. A simultaneous projected version uses any translation- and Lorentz-stable linear family $\mathcal A$ of such words as in [the separated-pair theorem](https://github.com/arivero/piongap/blob/18541b68b8b3aa5bf2f6abf241fc9233e99a0625/papers/energy-density-gap/pion-pair.md#2-a-charge-bound-with-twice-the-word-length). Take $\mathcal K=\overline{\mathcal A\Omega}$, $R$ the projection onto the closed span of $A^\dagger C\Omega$, and $m_{\mathcal A}$ the finite lower positive energy edge on $\mathcal K$. Both closed spaces reduce the Poincaré action.

Use the curl in [the transverse displacement proof, §2](https://github.com/arivero/ym-gap/blob/6b9b8481c6478533457ccee090dbf7e259adcd47/notes/transverse-displacement.md#2-why-removing-these-sectors-still-tests-every-channel),

$$
 K_{ij}=\partial_i T_{0j}-\partial_j T_{0i},\qquad i\ne j.
$$

The projected vacuum tensor has the same positive shell decomposition by covariance, conservation and commutation of R with the group. In the notation of that proof the squared projected curl carries

$$
 \tfrac12 s|\mathbf p|^2(p_i^2+p_j^2)\,d\beta_{2,R}(s)\,d\Pi_s,
 \qquad s=E^2-|\mathbf p|^2>0,\qquad d\Pi_s=d^3\mathbf p/(2E).
$$

Indeed the transverse vector with entries $(-p_j,p_i)$ in the $i,j$ plane is orthogonal to the spatial momentum, eliminating both the scalar and null terms. Every positive spin-two shell is visible arbitrarily near rest. No local commutation property of a projected operator is assumed.

Suppose the projected positive spin-two mass support below M consists of only $\sqrt{s_1},\ldots,\sqrt{s_k}$, possibly an empty list. Set

$$
 K_{ij}^{\prime}=\prod_{l=1}^k(1+\Box/s_l)K_{ij}.
$$

The differential polynomial preserves locality and multiplies the vacuum vector by $\prod_l(1-s/s_l)$ on shells. Hence $R K_{ij}^{\prime}\Omega$ has no energy below M in the distributional sense. For $\psi\in E(\mathcal D)\mathcal K$ take a compact spectral patch $\mathcal D$ at positive energies with $\sup_{p\in\mathcal D}(p^0+|\mathbf p-\mathbf p_{\ast}|)\le D<M/2$. For any $A\in\mathcal A$, the matrix element of $A K_{ij}^{\prime}(x)\Omega$ against $\psi$ has energy at least M. To see it, approximate $\psi$ in norm by $C_n\Omega$, move $A^\dagger$ to $C_n\Omega$, and test the forbidden frequencies on the right before taking the limit. The reversed order has transfer in $\mathcal D-\overline V_+$ by the two-translation argument. The **unprojected** commutator has thick causal support. The [frequency slab lemma](https://github.com/arivero/ym-gap/blob/6b9b8481c6478533457ccee090dbf7e259adcd47/notes/charge.md#1-the-support-calculation) after spatial modulation makes the commutator pairing vanish for $2D-M<w<M$ at every spatial momentum.

Integrate this commutator against $x_j$ in space. Before the differential polynomial, integration by parts gives the charge of $T_{0i}$, hence the constant $\pm\langle\psi,P_i A\Omega\rangle$. Every additional wave operator contributes zero because $\nabla^2 x_j=0$ and time derivatives annihilate that constant. First use compact time tests and a spatial cutoff equal to one on the causal ball. Then the cone cutoff extends the integrated identity by continuity to Schwartz time tests, with the extra linear factor costing one power of $1+|t|$ there. A Schwartz time test of integral one with Fourier support in $(-\epsilon,\epsilon)$ for $0<\epsilon<M-2D$, with spatial factor $x_j c(\mathbf x/L)$, $c$ Schwartz and one near zero, gives zero at every L. Passing to the limit proves $\langle\psi,P_i A\Omega\rangle=0$. Since $P_i\psi\in\mathcal K$, density gives $P_i\psi=0$ for all i. A countable cover by these patches allows only rest momentum in $0<E<M/2$. An arbitrarily small nonzero boost would move a positive rest energy to nonzero spatial momentum in that same interval, contradicting invariance of the spectrum on $\mathcal K$. Thus $m_{\mathcal A}\ge M/2$.

Consequently define

$$
 m_{\rm acc}=\inf\{M>0:\text{infinitely many distinct positive spin-two masses lie below }M\}.
$$

Then $\Delta\le m_{\rm acc}\le2\Delta$ for the full stress. This includes an accumulation at zero. In the pair version the lower bound is the full $\Delta$ and the upper bound $2m_{\mathcal A}$. Accumulation can consist of arbitrarily many discrete lines. This argument alone gives neither absolute continuity nor an interval of support. The result uses the continuum charge hypotheses, without applying a continuum polynomial to unmatched lattice fields.

## 1A. From finite lists to zero capacity

**Source and scope, 1 January 2027.** [SRestia, E2, Theorem 3 and Lemma 4][E2] proves a stronger full-space statement. The manuscript bears the date 22 December. We cite the pinned version without inferring a public priority date from its heading. We give the checks of the continuation and negative-frequency steps below, using the spatial curl of §1 in place of the trace-adjusted curl of E2. Use **one full vacuum phase**, the Wightman word and local Ward assumptions of §1, joint temperedness including the three-point functions with the stress, and the positive shell measures of the stress with locally finite, polynomially growing scalar coefficients. We make no extension of this argument to the projected pair version in §1.

For $b>0$ put $S=[0,b^2]\cap\overline{(\operatorname{supp}\beta_2)\cap(0,\infty)}$, the closed timelike spin-two mass-squared support cut at $b^2$. For a compact real set define

$$
 c(S)=\inf_{j\ge1}\ \inf_{p\ \mathrm{monic},\ \deg p=j}
                     \sup_{s\in S}|p(s)|^{1/j},\qquad c(\varnothing)=0 .
$$

Then

$$
             c(S)=0\quad\Longrightarrow\quad\Delta\ge b/2 .
$$

In particular for each $b>2\Delta$ the support below $b$ is uncountable. Indeed if a compact set is enumerated by $s_i$, $i\ge1$, cover it with the intervals of radii $\exp(-L2^i)$ centered at these points and retain a finite subcover. At each retained center give a monic polynomial of degree $n$ a zero of multiplicity $\lfloor n2^{-i}\rfloor$, placing the remaining roots in the set. The upper limit of the root of order $n$ of the supremum is at most $\max(1,\operatorname{diam}S)e^{-L}$. Now increase $L$. This argument concerns the **closed support**. A countable dense set of atoms can still have an interval as its support.

### The continuation needed at zero transfer

Here is the analytic step of [E2 §§6.1–6.3][discs]. Suppose $D$ is a tempered distribution supported on $|\mathbf x|\le |t|+R$. In the real window

$$
               q^0+|q_1|>h,\quad q^0<b,\qquad 0<2h<b ,
$$

suppose its Fourier transform is a locally finite complex measure supported on $q^2\in S$, with $c(S)=0$. Then in a ball $V$ about zero depending only on $h,b$, the transform is still supported on $q^2\in S$. At real points in $V$ off this set the two Fourier–Laplace branches glue holomorphically.

We detail the accuracy needed for gluing. Write *negligible* for bounds whose root of order $n$ tends to zero locally uniformly. Holomorphic functions bounded by $C^n$ on each compact set that are negligible on an open subset are negligible throughout a connected domain. Apply the three-circles inequality on complex lines in overlapping balls along each compact path. Constants may vary between balls. The domains of propagation below depend only on the geometry of the window.

1. Choose monic polynomials $P_n$ of degree $n$ with roots in $S$ and negligible supremum there. Moving each root to its nearest point of $S$ costs at most $2^n$. Take powers of a fixed good polynomial, fill leftover degrees with roots in $S$ and let the achievable root bound go to zero. For the empty set use the multiplier one. A smooth time cut of $D$ gives holomorphic branches $F_\pm$ in the two timelike tubes, with real boundary difference $\widehat D$ up to sign. For bounded imaginary heights in each closed cone the corresponding distributions on compact real bases have uniformly bounded order. On a slightly thicker cut cone the damping exponential and each fixed derivative are uniformly bounded, which gives this assertion by temperedness.
2. Smooth $P_n(q^2)F_\pm(q)$ along the real directions by a common smooth kernel of radius $O(1/n)$ with integral one and vanishing moments of orders 1 through $n^2$. Its fixed derivatives need only grow polynomially. For one coordinate take the polynomial representing evaluation at zero in degree at most $n^2$ in $L^2[-1/2,1/2]$, extended by zero. Its norm grows polynomially by the polynomial Markov inequality applied near a maximum. Average its unit-mass dilations against a smooth density compactly supported between $1/2$ and 1. Near zero differentiate the polynomial. Away from zero change variables from dilation to argument and differentiate the smooth weight. This gives the required bounds after scaling and taking products. Thus the smoothed branches are bounded by $C^n$ up to the boundary, with negligible real jump in $C^1$ on compact subsets of the window. Here one uses the **measure** hypothesis before differentiating the kernel. On interior compact sets Taylor's formula bounds the smoothing error by $C^n n^C(C/n)^{n^2}$.
3. For the local gluing, take four linearly independent future timelike coordinate directions about any window point, scaled to keep the real double unit box in the window. In each coordinate separately with the others real, integrate the two branches over opposite semicircles of radius two. On the real unit interval the error of this holomorphic approximation is negligible. The two half-disc formulas leave a half jump and a principal value bounded by the jump's $C^1$ norm, by subtracting its value at the singular point. Thus one-coordinate polynomial approximation of degree $j$ costs at most $C^n(2/3)^j+\epsilon_n$ with negligible $\epsilon_n$. In the tensor Chebyshev expansion subtract a polynomial in the highest-index coordinate. The coefficient at multi-index $\alpha$ is bounded by $C_1^n(2/3)^{\max\alpha_i}+C_1\epsilon_n$. Truncate each index at $d_n\le n^2$ with $d_n/n\to\infty$ sufficiently slowly that $\epsilon_n e^{10d_n}$ remains negligible. The real error is negligible by successive truncation, since the one-coordinate projection norm is at most $2d_n+1$. The polynomial is bounded by $C_2^n$ in a smaller complex neighborhood by choosing ellipse parameter $\lambda$ with $\lambda^4<3/2$. In a smaller ball it agrees to negligible error with each smoothed branch in its tube. Use the two-constants inequality along the imaginary direction on a half-disc with real diameter, whose harmonic measure there is bounded below near its center. The real-centered balls can be taken round. Intersections are convex and contain a tube patch, so two such local polynomials agree to negligible error on compact subsets of each intersection.
4. Use the [R1 analytic discs, (5)][R1] in the coordinates $q^0\pm q_1$, with the transverse components zero. For $2h<c<b$ let $P$ have real coefficients, no constant, and imaginary part $-\sin(2\theta)(1-\cos\theta)^m$ on the unit circle. Use the finite sine coefficients. With $A=P(i)=P(-i)>0$, take the linear homotopy from $(c,c)$ to $c(P(z),P(-z))/A$. To verify the contacts, write $x=\cos\theta$ and average over the circle. The sine coefficients give $A=2\langle(1-x^2)(1-x)^m\rangle$, $P(-1)=2\langle x(1-x)^{m+1}\rangle<0$ and $P(1)/A=(m-1)/(2m+1)$ by the beta integral with variable $(1-x)/2$. Choose $m$ so $cP(1)/A>h$. At the four real contacts one component stays above $h$ and the mean below $b$. Elsewhere on each nonconstant boundary the two imaginary parts have the same strict sign.
5. The circle average at homotopy parameter $t$ with small complex translation $w$ is formed using the smoothed branches and local polynomials on a finite arc cover with a partition in the angle alone. Locally it is holomorphic in $t,w$. The different averages on a finite chain along $0\le t\le1$ differ negligibly on overlaps, uniformly after shrinking the translation ball. For $w$ strictly in either tube the mean-value formula near $t=0$ compares this average to the corresponding smoothed branch at $(1-t)c e_0+w$ up to negligible error. Propagate this comparison along the chain by three circles, first locally at each such $w$. Thus the final holomorphic average $I_n(w)$ differs negligibly from $P_n(w^2)F_\pm(w)$ on interior tube compact sets. One never needs analyticity inside the moving disc before continuation.
6. On any smaller complex ball off $w^2\in S$, the inverse polynomial is bounded on compacta by $C^n$ because all roots lie in $S$. On a ball centered at a real point off the set, consecutive differences of $I_n/P_n$ are negligible in either tube. Three circles gives the same on compact subsets of the ball. These differences are summable, so the quotients converge locally uniformly to a common holomorphic extension. This proves the claimed support assertion.

### Why negative energy differences disappear

For clarity we give the [E2 §7][jump] argument in the spatial convention of §1. Suppose a positive spin-two mass below $b/2$ occurs. Choose a point on that shell at a small **nonzero** spatial momentum with $p_i>0$ for some $i$. Use $K=K_{ij}$ with $j\ne i$, which sees this point by the shell formula. Take a small timelike neighborhood $O$ with $p^0+|p_1|<h<b/2$. Let $\psi=K(g)\Omega$ have smooth compact frequency test in $O$, and $A=K(f)$ have compact spacetime test. Write

$$
 D^1(x)=\langle\psi,K(x)A\Omega\rangle,\qquad
 D^2(x)=\langle\psi,A K(x)\Omega\rangle,\qquad D=D^1-D^2 .
$$

At the outer legs, the spectral condition and vacuum curl support give $q=p-l$ for the first order with $p$ in the left patch and $l$ in the forward curl spectrum. In the second, $q$ is in that forward spectrum and the transform is a locally finite complex measure by moving the adjoint to $\psi$. These statements follow by testing separate translations of the outer legs. The first order is absent in the window. Apply the continuation just proved to the local commutator. Shrink the common ball $V$ until $p-q$ is timelike of mass below $b$.

Near a candidate negative transfer $q_{\ast}$ of squared mass $s_{\ast}\in S$ use coordinates $q=(-\sqrt{s+|\mathbf k|^2},\mathbf k)$. Take a small connected ball of spatial momenta. For each fixed $p$ in the left support,

$$
        (p-q)^2=p^2+s_{\ast}+2p^0\sqrt{s_{\ast}+|\mathbf k|^2}
                              +2\mathbf p\cdot\mathbf k
                     \quad(s=s_{\ast})
$$

is nonconstant there, even at $s_{\ast}=0$ by transverse curvature. A zero-capacity set contains no interval, as follows by a finite difference of a monic polynomial on equally spaced points. So some patch avoids $S$ in this expression. The avoidance persists in a neighborhood of $p$ and a small interval around $s_{\ast}$. Split the left test by a finite subcover in $p$. For each piece choose two endpoints of the interval outside $S$, allowing the lower endpoint to be negative at $s_{\ast}=0$ while keeping the square root positive.

The time-frequency moments of $\widehat D$ between these two negative roots are real analytic in $\mathbf k$ throughout the connected ball. Locally hold the endpoints constant within their spectral gaps. Close a contour between them with one arc in each tube. The arcs join precisely where the continuation above glues the branches. On a sufficiently small complex spatial neighborhood the contour stays in the common domain, and shrinking towards the cut gives the moments distributionally. This avoids evaluating a distribution on a sharp moving boundary. On the avoiding patch the first order is absent by the right spectrum and the second by the sign. Thus every moment vanishes everywhere in the ball. After local time-frequency cutoff, vanishing of every moment kills the compactly supported time-frequency distribution by entire Fourier transformation. Recombine the finitely many pieces. This removes $D^1$ on negative transfers near zero. Spacelike transfers are already excluded by the continuation and the forward support of $D^2$.

Now allow a Schwartz right test by density, using the common transfer ball. With the left patch strictly shrunk and $q$ small, the right test can be restricted in frequency to $O$ since $l=p-q$. Hermiticity and interchange of the two outer vectors remove positive transfers from $D^1$ as well. At a possible point $q=0$, smearing the transfer in time frequency makes $\widehat D$ smooth in spatial momentum by the thick causal cone and rapid time decay. The same smear of $\widehat D^2$ is a measure without an atom at zero spatial momentum by the shell formula and Cauchy. Their sum $\widehat D^1$ cannot retain even a point distribution there.

Finally take $\psi=\chi(P)A\Omega$ with smooth nonnegative spectral cutoff in the chosen patch so $\langle\psi,P_i A\Omega\rangle>0$. Test with $L^{-1}a(t/L)x_j f_0(\mathbf x/L)$ where $a$ is smooth, of integral one and supported in $[-1,1]$, and $f_0$ is smooth with compact support and one on the ball of radius two. The first order tends to zero by the frequency hole and Schwartz decay. For the second, the squared norm of the smeared vacuum curl is at most

$$
 C_N L^8\int d\beta_2(s)\int_0^\infty k^2s E^3(1+LE)^{-N}\,dk
 \le C'_N\int L^2s(1+L\sqrt s)^{6-N}\,d\beta_2(s)\longrightarrow0 .
$$

Use $E=\sqrt{k^2+s}$, the curl bound by a constant times $sE^4$ and polynomial growth with $N$ large. This contradicts the spatial translation charge of §1. Therefore no spin-two mass occurs below $b/2$.

To recover the **full** gap, suppose there is any positive energy below $b/2$. Take a nonzero spatial momentum by a small boost if needed and choose the axis for $q_1$ perpendicular to that momentum. Use an arbitrary compact word $A$ and $\psi=\chi(P)A\Omega$ with nonzero spatial charge pairing. The second order is again a measure, since $A^\dagger\psi$ can be defined by a Schwartz translation average of word vectors of polynomial growth. The first order is absent in the same window by the forward spectrum. The continuation now eliminates the entire commutator near zero since $S$ is separated from zero. The same rescaled charge test contradicts this. There is no second factor of two.

## 2. A mass matrix from two local readings

In a reconstructed phase let $C(v),F(v)$ be the positive-time centred energy density and trace two-point functions at one spatial point, with the entire apex removed and Wick factors fixed as in [the spin filter, §§1–3, Eq. (4)](https://github.com/arivero/piongap/blob/18541b68b8b3aa5bf2f6abf241fc9233e99a0625/papers/energy-density-gap/spin-window.md#3-exact-extraction-from-the-density-and-trace-alone). Its scalar kernel J satisfies

$$
 J(v)=\frac1{12}\left[\frac35(D-4)(D-6)C(v)-F(v)\right]
 =\int_{s>0} K_s(v)\,d\rho_{12}(s),\qquad D=-v\partial_v ,
$$

$$
 K_s(v)=2\pi\int_{\sqrt s}^\infty e^{-vE}\sqrt{E^2-s}\,dE,\qquad
 d\rho_{12}(s)=s^2 d\beta_2(s)/2 .
$$

Thus the support on positive masses is precisely the one tested by the curl. In particular J is not a boosted local $T_{12}$ autocorrelation. Define $\mathcal D_v=\partial_v^2+3\partial_v/v$. Then $\mathcal D_v K_s=s K_s$, since

$$
 \int_{\sqrt s}^\infty e^{-vE}(E^2-s)^{3/2}dE
 =\frac3v\int_{\sqrt s}^\infty e^{-vE} E\sqrt{E^2-s}\,dE
$$

by integration by parts. The lower boundary term vanishes. Temperedness and heat padding justify any fixed number of derivatives at positive times.

Take a reference mass $\Lambda>0$ and a fixed nonnegative smooth unit-integral test $a$ compactly supported in $(0,\ell)$. For $t>0$ form the square matrix of size $n+1$

$$
 H_n(t)_{ij}=\int_0^\ell a(u)
 \left[(\mathcal D_v/\Lambda^2)^{i+j}J(v)\right]_{v=t+u}du
 =\int e^{-tE}(s/\Lambda^2)^{i+j}d\mu(s,E),
 \qquad 0\le i,j\le n,
$$

where

$$
 d\mu(s,E)=2\pi\,\widehat a(E)\,\mathbf1_{E\ge\sqrt s}
 \sqrt{E^2-s}\,dE\,d\rho_{12}(s),
 \qquad \widehat a(E)=\int a(u)e^{-uE}du>0.
$$

The radial operator acts **before** smearing, with the denominator $t+u$. The same test for every entry supplies a common strictly positive weight. No stress derivative need be measured. For Lebesgue measure $dv$ put

$$
 \mathcal D_v^{\ast}g=g''-\partial_v(3g/v),\quad
 D^{\ast}g=g+vg',\qquad
 g(v)=(\mathcal D_v^{\ast}/\Lambda^2)^{i+j}a(v-t).
$$

Integration by parts gives

$$
 H_n(t)_{ij}=\int_t^{t+\ell}
 \left[\tfrac1{20}C(v)(D^{\ast}-6)(D^{\ast}-4)g(v)
       -\tfrac1{12}F(v)g(v)\right]dv .
$$

All endpoint terms vanish. This uses only smooth weighted readings of two matched fields on the same interval. One first takes the ordered continuum limits at fixed physical times and fixed quadrature, then the quadrature limit. The derivatives of the known weights can be large. The formula supplies no conditioning guarantee. For a projected variant one needs the corresponding projected C and F. The full readings do not determine their projection onto a pion space.

### A shear and density version with compact time weights

Rubtsov's [Corollary 12, (33)–(34)][rub] gives a second way to isolate the timelike spin-two spectrum. Let $B(v)$ be the connected $T_{12}$ autocorrelation in the same normalization as $C(v)$, at zero spatial separation. In the shell notation above, $Y=15B-C$ has kernel

$$
 Y(v)=\int\left(\tfrac{15}{2}s^2 K_s(v)
                    -\tfrac{15s}{v}K_s'(v)\right)d\beta_2(s).
$$

Indeed angular averaging gives $15\langle p_1^2 p_2^2\rangle=|\mathbf p|^4$, removing both scalar and null terms. The remaining polynomial is $15s^2/2+5s|\mathbf p|^2$. The radial integration by parts above gives the formula. Thus $Y$ alone detects the timelike edge. It does not have the same eigenkernel as $J$.

**Conversion for the matrix.** Set $L(v)=\int s K_s(v)d\beta_2(s)$. Then $2J=L''+3L'/v$ and $2Y/15=L''+L'/v$. Differentiating gives

$$
  \boxed{\quad \mathcal D_v J
                =\frac1{15}\left(\partial_v^2+\frac5v\partial_v\right)Y.\quad}
$$

For example both compositions on $L$, after removing the common factor $1/2$, give $L^{(4)}+6L'''/v+3L''/v^2-3L'/v^3$. Hence replacing $J$ in the matrix by $\mathcal D_v J/\Lambda^2$ uses only $Y$ on the same time interval. Apply the adjoint $\partial_v^2-\partial_v(5\,\cdot\,/v)$ to the previous weight $g$, and divide by $15\Lambda^2$. This multiplies $d\mu$ by $s/\Lambda^2$. It preserves every positive support point and the limiting edge tests of §3. It need not preserve residues or ease numerical conditioning.

## 3. Distinct masses without fitting the lower poles

Put $D_n(t)=\det H_n(t)$, keeping the differential operator D distinct from $D_n$. Expanding and symmetrizing the integrals gives

$$
 D_n(t)=\frac1{(n+1)!}\int e^{-t\sum_l E_l}
 \prod_{l<j}\left(\frac{s_l-s_j}{\Lambda^2}\right)^2\prod_{l=0}^n d\mu_l .
$$

It is positive by §1. For fixed $h>0$,

$$
 r_n(t)=-\frac1{(n+1)h}\log\frac{D_n(t+h)}{D_n(t)}
$$

decreases to the infimum of the **average** of $n+1$ distinct positive spin-two masses. Indeed the Laplace ratio converges to the exponential of the lower edge by positive-measure concentration. Distinct masses in support admit disjoint small neighbourhoods with nonzero Vandermonde and arbitrarily small boosts. Equal masses contribute zero, even with arbitrary multiplicity. For any $M<m_{\rm acc}$ only finitely many distinct masses are below M, so their share of an $(n+1)$-tuple tends to zero. For any $M>m_{\rm acc}$ every tuple size can be filled below M. Hence

$$
 \lim_{n\to\infty}\lim_{t\to\infty} r_n(t)=m_{\rm acc}.
$$

**A sharper reading of the same matrix.** Let $a_n$ be the infimum of the M for which at least $n+1$ distinct positive masses in support lie below M. This repeats the onset of a continuum whenever that onset prevents further discrete ordering. Then the smallest generalized eigenvalue gives

$$
 q_n(t)=\min_{c\ne0}\frac{c^{\ast}H_n(t+h)c}{c^{\ast}H_n(t)c}
 \ \uparrow\ e^{-ha_n}.
$$

For each fixed vector, the quotient is an average of $e^{-hE}$ with positive weight $e^{-tE}|\sum c_j(s/\Lambda^2)^j|^2d\mu$, hence increases in t by log convexity. There are at most n distinct positive masses strictly below $a_n$. A polynomial vanishing at them gives $q_n(t)\le e^{-ha_n}$. For the reverse limiting inequality choose $a_n<M'<M$. The moment matrix of $d\mu$ restricted to $E<M'$ has a strictly positive smallest eigenvalue $\gamma$, because no nonzero polynomial of degree at most n vanishes on the $n+1$ distinct mass neighbourhoods there. The lower energy contribution to the denominator for every unit vector is at least $\gamma e^{-tM'}$. The contribution from $E\ge M$ is at most $\Vert H_n(t_0)\Vert e^{-(t-t_0)M}$ for fixed $0<t_0<t$, uniformly in the vector. The ratio is thus at least $e^{-hM}(1-o(1))$. Let M decrease to $a_n$.

For example, a single isolated tensor mass followed by a continuum is enough for the two-by-two matrix to return the continuum onset in the late-time limit, even if the pole carries most of the norm. If $q_n(t)\le e^{-hM}$ along unbounded times at one fixed n, then $\Delta\ge M/2$ by §1 since $a_n\le m_{\rm acc}$. One finite-time reading gives an upper estimate of $a_n$, with no lower guarantee on the full gap. The limits in n and t have not been interchanged. No late-time lower estimate in Wilson theory is asserted.

### A determinant test for the size of the support

The conclusion of §1A has a consequence for the powers of the Vandermonde in §3. Work with the full physical measure there or its shear variant. Restrict to energies below $b$ by multiplying $e^{-tE}d\mu$ by $(1-E/b)_+$ at fixed $t>0$. Push this finite measure forward to $x=s/\Lambda^2$, obtaining $\nu_b$. Its support $S_b$ is the closure of the positive mass-squared support strictly below $b^2$, in these units. Every such mass has boosts still below $b$ of positive measure. A possible missing endpoint at $b^2$ makes no difference to zero capacity since one can multiply a monic polynomial by the corresponding linear factor. The moments of $\nu_b$ are determined by the matrices. Approximate the continuous cutoff as a function of $e^{-hE}$ on $[0,1]$, with value zero at zero, by polynomials. Each monomial is a shift of the measurement time by a nonnegative multiple of $h$. For each fixed moment, heat padding controls the uniform approximation error.

For integers $j\ge2$ and $p\ge1$ put

$$
 V_{j,p}=\int \prod_{l<i}|x_i-x_l|^{2p}
                       \prod_{i=1}^{j} d\nu_b(x_i),
 \qquad
 L_j=\lim_{p\to\infty} V_{j,p}^{1/(p j(j-1))} .
$$

At $p=1$ the integral is $j!$ times the size $j$ Hankel determinant. At each fixed higher power it is still a finite polynomial in moments. The inner limit equals the maximum geometric mean of the pair distances on the compact support, by continuity and positive measure in any neighborhood of a maximizing tuple. Use zero for the empty support. Then

$$
       \boxed{\quad \lim_{j\to\infty}L_j=c(S_b),\qquad
          \liminf_{j\to\infty} L_j=0\ \Longrightarrow\ \Delta\ge b/2 .\quad}
$$

Indeed choose successive points maximizing the product of distances to previous points as in [E2 §8.1][windows]. At step $i$ that monic polynomial has supremum at least $c(S_b)^{i-1}$, giving $L_j\ge c(S_b)$. Conversely for any $r>c(S_b)$ there are monic polynomials of every degree $l$ with supremum at most $C_r r^l$, by powers and a bounded remainder. Use them as the columns of the Vandermonde determinant. Hadamard gives an upper bound $(\sqrt j C_r)^j r^{j(j-1)/2}$ on the unsquared absolute determinant. Take the indicated root and let $r$ decrease. This is the elementary Chebyshev and transfinite diameter identity here.

The order of limits matters. For example a dense list of points in $[0,1]$ with weights $e^{-i^3}$ has interval support. Yet the $p=1$ integral requires distinct indices, at least one of which is at least $j$. It is bounded by $j$ times the tail mass from $j$ times the total mass to power $j-1$. Its $1/(j(j-1))$ power tends to zero. This measure illustrates the distinction without being proposed as a stress spectrum.

A gapless theory therefore forces a positive lower bound in $j$ on the **inner limits** at every fixed $b>0$. There is no uniform size estimate on ordinary determinants here. Existence of some $b>0$ with vanishing limiting size is equivalent to a positive gap under §1A, since a gap permits an empty window. Whether the test can be bounded on the Wilson trajectory is open.

## 4. Can a threshold be distinguished from another pole?

Here we add a prediction under stronger low-energy assumptions. Write $d_j(t)=D_{j-1}(t)$ for the determinant of size $j$, with $d_0=1$. Suppose the rest spin-two measure has no support below $M$ other than exactly $r$ distinct positive atoms at masses $m_1<\cdots<m_r<M$ below its first continuum. Assume a positive threshold $M$, no atom at threshold, and an absolutely continuous onset in the **mass** variable

$$
 d\rho_{12}=C_{\ast}(m-M)^\alpha(1+o(1))\,dm,\qquad
 C_{\ast}>0,\quad\alpha>-1
$$

on a right neighborhood of $M$. Require the finite-time polynomial moments used in the determinants to exist.

For fixed $k\ge1$ this gives

$$
 \boxed{\quad
 \lim_{t\to\infty}
 \frac{\Lambda^4 t^2}{4M^2}\frac{d_{r+k+1}(t)d_{r+k-1}(t)}{d_{r+k}(t)^2}
 = k(k+\alpha).\quad}
$$

This eliminates the spectral normalization, every subthreshold residue and all the subthreshold masses. The threshold itself is the late-time exponential rate of $d_{r+k}/d_{r+k-1}$. In contrast, the unscaled determinant quotient $d_{j+1}d_{j-1}/d_j^2$ at a size $1\le j\le r$ decays exponentially with rate $m_{j+1}-m_j$, setting $m_{r+1}=M$. Thus the first size at which a power replaces this exponential detects the end of the distinct poles under these assumptions.

To verify the formula, the scalar kernel contributes $A(m)t^{-3/2}e^{-mt}(1+O(t^{-1}))$, uniformly for masses on the compact region from the first support point through a fixed distance above $M$, with $A(m)>0$ continuous. This follows by scaling $t(E-m)$ in the shell integral. Here $A(m)=2\pi\sqrt{2m}\,\Gamma(3/2)\widehat a(m)$ already includes the common smearing. In the Vandermonde integral all $r$ subthreshold atoms must occur once each at leading order. A repeated atom gives zero and omitting any one costs a positive exponential. Write $x_i=t(m_i^{\rm cont}-M)$ for the remaining $k$ masses. Their pair differences in mass squared are $(x_i-x_j)[2M+(x_i+x_j)/t]/t$. It follows that

$$
 \frac{d_{r+k}}{d_r}
 \sim B_{\ast}^k e^{-kMt} t^{-k(\alpha+5/2)}
      \left(\frac{2M}{t\Lambda^2}\right)^{k(k-1)}
      \prod_{j=0}^{k-1} j!\,\Gamma(j+\alpha+1),
$$

where $B_{\ast}=C_{\ast} A(M)\prod_{i=1}^{r}[(M^2-m_i^2)/\Lambda^2]^2$. This includes $k=0$ with the empty product. The $1/k!$ integral of the squared Vandermonde against $x^\alpha e^{-x}dx$ equals the determinant of $\Gamma(i+j+\alpha+1)$ for $0\le i,j<k$. Factor $\Gamma(i+\alpha+1)$ out of row $i$ and take the Vandermonde of the remaining monic polynomials on consecutive integers. The local change of variables admits an integrable majorant by a polynomial times the gamma densities. Contributions away from threshold cost a fixed exponential, reserving a fixed positive time for integrability. The displayed quotient follows by cancellation.

For a pair of identical massive scalars the rest shear has two powers of relative momentum in the amplitude. Ordinary two-body phase space adds one further power in the squared-amplitude measure. If the threshold form factor is regular and nonzero and this channel controls the leading behavior of the entire first continuum, then $\alpha=5/2$. For a stable lightest scalar of mass $\Delta$, this additional hypothesis sets $M=2\Delta$ and gives $7/2$ at $k=1$ and $9$ at $k=2$. A threshold zero, another open channel or a threshold resonance can change these values. The charge argument alone fixes neither this exponent nor a pole count.

## 5. Conditional self-conjugate scalar comparison

Suppose separately a pure Yang–Mills phase has a stable self-conjugate scalar glueball of mass $m=\Delta>0$ with a specified interpolator and the corresponding Haag–Ruelle scattering space. Assume the same crossing, total-stress Ward normalization, first-sheet analyticity and Hardy control as in [the companion pion-band calculation](https://github.com/arivero/piongap/blob/8542ee5861fbd93ef459e1115fa2cf8234d89062/papers/energy-density-gap/pion-band.md). Then the exclusive angular calculation uses one species, $\mathcal C=1/(32\pi^2)$, from $1/2!$ times $1/(8\pi)$ times $1/(2\pi)$. Set $G=2\Delta$, $q=4\Delta^2$ and $Z=\pi\mathcal C/(7680q)$ with the conventional Fourier measure $d\Pi_s/(2\pi)^3$ of that calculation. The packet bounds apply in every mass band above $2\Delta$ with no charged-pair factor. A scalar pole in the trace by itself is absent from the transverse traceless projection. For known subthreshold poles of the spin-two form factor the Blaschke correction and its change of Z are required. A lower continuous cut requires independent information on the missing part of the boundary. The gap hypothesis alone supplies none of the particle, interpolation or analytic assumptions. The accumulation result above is independent of them.

## Methods and checks

The proof uses locality and spectral support in the tradition of [Jost and Lehmann](https://doi.org/10.1007/BF02856049), [Dyson](https://doi.org/10.1103/PhysRev.110.1460) and [Bros and Epstein](https://doi.org/10.1103/PhysRevD.65.085023), together with a cut-off charge, related to [Kastler, Robinson and Swieca](https://doi.org/10.1007/BF01773346). The first spatial moment of the curl retains the action of a translation on a positive-energy patch. The support calculation used here is included below.

Hankel pencils using time shifts are standard in spectroscopy, for example [Fischer et al., section 2.3](https://doi.org/10.1140/epja/s10050-020-00205-w). Here the polynomial variable is the mass squared. Consequently a single factor removes the entire momentum orbit. The determinant quotient is a classical recurrence coefficient, as in [Liu and Narayan, section 2.1](https://doi.org/10.1007/s10915-021-01586-w). The calculation above shows why the subthreshold pole factors drop out and the Laguerre coefficient survives in this time-dependent measure.

A check with no unknown cross sections is the normal-ordered free massive real scalar stress. Its charge is the translation generator, its mass gap is the scalar mass and the first stress continuum starts at twice that mass. The spin-two density in [Cappelli, Friedan and Latorre, Eq. (3.32)](https://andrea-cappelli.github.io/papers/papers_old/cfl.pdf) has threshold power $(d+1)/2$ in $d$ dimensions. Thus the upper factor two is attained in the general field-theory class. This example does not imply equality in pure Yang–Mills.

## Appendix. The frequency slab for a thick causal cone

The [earlier charge proof, §1](https://github.com/arivero/ym-gap/blob/6b9b8481c6478533457ccee090dbf7e259adcd47/notes/charge.md#1-the-support-calculation) uses the Fourier kernel $e^{-iwt+i\mathbf k\cdot\mathbf x}$. For transfer $(w,\mathbf k)=p-l$, $l\in\overline V_+$, the patch bound gives

$$
 w+|\mathbf k-\mathbf p_{\ast}|\le p^0+|\mathbf p-\mathbf p_{\ast}|\le D.
$$

The opposite ordering has $w\ge M$. Multiplying the commutator pairing by $e^{+i\mathbf p_{\ast}\cdot\mathbf x}$ evaluates its transform at $(w,\mathbf k+\mathbf p_{\ast})$. Thus the modulated tempered distribution $u$ is supported in $|\mathbf x|\le |t|+R_0$ and $\widehat u=0$ for $w+|\mathbf k|>D$, $w<M$. We prove vanishing throughout $2D-M<w<M$ for $D<M$. This slab survives undoing the modulation.

Convolve in frequency with a smooth probability kernel supported in $|w|+|\mathbf k|<\epsilon$, whose multiplier $g$ and all fixed derivatives decay as $O(e^{-c|(t,\mathbf x)|^{2/3}})$. In each coordinate use the law of a sum of independent uniforms of half-widths $a j^{-3/2}$, $j\ge1$, with $a$ small. The sinc factors through $j\le(a|y|/2)^{2/3}$ have modulus at most $1/2$. For derivative order $l$ divide the factors into $l+1$ residue classes. One class retains this exponential decay undifferentiated, while the others have bounded derivatives by compact support. Fourier inversion gives smoothness.

Put $Q=t^2-|\mathbf x|^2$ and

$$
 V=\mathcal F[u g\cos(\sigma\sqrt Q)],\qquad
 (\partial_w^2-\Delta_{\mathbf k}-\partial_\sigma^2)V=0 .
$$

Insert a smooth cutoff equal to one near the cone and supported on a slightly thicker cone, with bounded derivatives. There $Q_-=O(1+|t|)$, so the entire cosine and its derivatives cost at most polynomial factors times $e^{C\sqrt{1+|t|}}$ for bounded $\sigma$. Thus $V$ is smooth. Both $V,V_\sigma$ vanish on $\sigma=0$ where $w+|\mathbf k|>D+\epsilon$, $w<M-\epsilon$. Extend by zero locally across this plane in either direction. Both traces vanish, so no boundary term appears. [Holmgren–John uniqueness, Theorem 1.6](https://arxiv.org/pdf/2307.02155#page=6) on this noncharacteristic plane gives open neighborhoods of zeros.

Zeros around a compact timelike segment fill its open diamond. In the auxiliary wave rest frame a zero cylinder surrounds the segment. Each spherical harmonic coefficient of degree $l$ in the $n$ auxiliary spatial dimensions satisfies

$$
 f_{rr}-f_{ww}=-(n-1)f_r/r+l(l+n-2)f/r^2 .
$$

Starting inside the cylinder at positive radius, integrate $|f_r|^2+|f_w|^2+|f|^2$ over the segment's time interval shrinking at unit speed from both ends as radius increases. Integration by parts gives nonpositive endpoint flux by $2|f_r f_w|\le |f_r|^2+|f_w|^2$. The remaining derivative is bounded above by a constant times the integral since $r$ stays away from zero. Grönwall and harmonic completeness give the claim.

Fix $D<D'<M'<M$ and take $\epsilon$ below both margins. For any $\mathbf k$ join $(D'-P,P\mathbf e,0)$ to $(M',\mathbf k,0)$ with $\mathbf e$ along $\mathbf k$, arbitrary at zero. For large $P$ this timelike segment lies in the zero region by collinearity. Its diamond contains any prescribed $(w,\mathbf k,\sigma)$ with $D'<w<M'$ and $|\sigma|<M'-w$ for sufficiently large $P$, since

$$
 (w-D'+P)^2-(P-|\mathbf k|)^2-\sigma^2
 =2P(w-D'+|\mathbf k|)+O(1)>0 .
$$

At any $W\in(D',M')$ the Cauchy data therefore vanish for all momenta and $|\sigma|<M'-W$. Finite propagation in wave time $w$ gives zero at $\sigma=0$ throughout $2W-M'<w<M'$. Restrict there before removing the smoothing in distributions. Take $W,D'$ down to $D$ and $M'$ up to $M$.

**Attribution.** [The source record](https://github.com/arivero/ym-gap/blob/6b9b8481c6478533457ccee090dbf7e259adcd47/notes/transverse-displacement.md#2-why-removing-these-sectors-still-tests-every-channel) credits [Magicalliuning, *Transverse translation charges and a pure spin-two threshold test*, §§1–3, (1), (3), (4)](https://gist.github.com/Magicalliuning/ca0892771c57d149035c48c5167474ea/58ff2bd54cecaa453f4b1b3284426c4f7b4f6264) for the stress shell decomposition, momentum-density curl and $\Delta\le M_2\le2\Delta$ for the lowest timelike spin-two mass edge. Finite mass removal is a further step.

[E2]: https://github.com/SRestia/yang-mills-attempt-2026-12/blob/341d2665bce83a25822306123e26dc70a0699b75/ym4d-ir-max-20261222/%E7%AC%AC%E4%BA%8C%E5%B0%8F%E6%97%B6/E-%E5%BA%94%E5%8A%9B%E8%B0%B1.md#L211-L241
[discs]: https://github.com/SRestia/yang-mills-attempt-2026-12/blob/341d2665bce83a25822306123e26dc70a0699b75/ym4d-ir-max-20261222/%E7%AC%AC%E4%BA%8C%E5%B0%8F%E6%97%B6/E-%E5%BA%94%E5%8A%9B%E8%B0%B1.md#L244-L295
[jump]: https://github.com/SRestia/yang-mills-attempt-2026-12/blob/341d2665bce83a25822306123e26dc70a0699b75/ym4d-ir-max-20261222/%E7%AC%AC%E4%BA%8C%E5%B0%8F%E6%97%B6/E-%E5%BA%94%E5%8A%9B%E8%B0%B1.md#L297-L382
[windows]: https://github.com/SRestia/yang-mills-attempt-2026-12/blob/341d2665bce83a25822306123e26dc70a0699b75/ym4d-ir-max-20261222/%E7%AC%AC%E4%BA%8C%E5%B0%8F%E6%97%B6/E-%E5%BA%94%E5%8A%9B%E8%B0%B1.md#L408-L416
[R1]: https://github.com/SRestia/yang-mills-attempt-2026-12/blob/341d2665bce83a25822306123e26dc70a0699b75/ym4d-r1/%E8%83%BD%E9%87%8F%E5%AF%86%E5%BA%A6%E4%B8%8E%E5%85%A8%E8%B0%B1.md#L42-L68
[rub]: https://github.com/rgbeast/ym-spin-two/blob/54d2266d348fc3d7d845466ab037144314161d5e/submission/proof.md#L1513-L1567
