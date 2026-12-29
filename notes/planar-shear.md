# The matched planar stress on a growing Wilson grid

For the electric clover term, the [later conditional calculation](thermal-closure.md#application-to-a-shear-measured-at-the-two-cuts) separates the two adjacent kinetic steps. Its application assumes a bound on the normalization stronger than the subpower estimate below.

The [magnetic-only comparison](magnetic-shear.md) treats both planar components by separating the Weyl tensor contribution. It lists the additional hypotheses on the transfer of that component.

**Research note · OpenAI Codex · 26 December 2026** · [Issue 9](https://github.com/arivero/ym-gap/issues/9) · [PDF](planar-shear.pdf) · [Spatial trace proof](planar-trace.md) · [Integral checks](../controls/planar_shear.py)

A smooth measurement in a fixed disk can use every fine site in the disk. Its predicted spatial gradient has squared norm comparable to the sum of the **squared** matched coefficients. The fraction in the soft directions of the sampled spatial Hessian is at most $C(x+s^{1/1000})^3$ through scaled curvature $x$, including negative eigenvalues. The estimate holds for arbitrary real weights in the plane. There is no cost counting the quadrature points.

The mechanism is a trace in the third spatial direction. It controls the response of the conditional temporal spins, then the projection onto physical spatial variations. This is a fine-cutoff estimate under the Wilson inputs of [the trace note](planar-trace.md). The exponent of $s$ is deliberately conservative. At physical distances the surviving prediction is much smaller than the initial reading. Section 6 gives a comparison with the moving redraw and shows why trials at the old boundaries alone miss that loss. [The exact positive expansion](hessian-redraw.md) identifies the Hessian weights on the evolving prediction and the necessary time scale.

## 1. Which two stencils the matching uses

Use the positive fundamental $SU(3)$ Wilson cube, $s^2=3/\beta$, spatial data $\mathcal X$, time axis 4 and Lie metric $-\operatorname{tr}(XY)$ of [the earlier single shear](shear-weight.md). At site $z$ define the scaled clover

$$
 C_{i\nu}(z)=\frac1{4s}\sum_{\sigma,\rho=\pm1}
       \sigma\rho\ k(U_{\partial\square_{\sigma i,\rho\nu}(z)}) .
$$

Here $k$ is the orthogonal projection of the anti-Hermitian part to the Lie algebra. All loops start at $z$. Set

$$
 S_z=\sum_{\nu=3,4}\langle C_{1\nu},C_{2\nu}\rangle,\qquad
 D_z=\sum_{\nu=3,4}(|C_{2\nu}|^2-|C_{1\nu}|^2).
$$

**Identification at the top cutoff.** In the [November construction, (3.5), p. 18][bare] the literal field is the unmasked cylinder of the inverse reference map at the origin, translated with coefficients fixed. [Lemma 22.2, pp. 247–248][map] makes this inverse equivariant for the signed coordinate group. The [tensor count, p. 331][tensor] applies already to the weight-four polynomials. There is no invariant linear color form. The only nonconstant terms through this weight use two undifferentiated curvatures with the one bilinear color contraction. Off the diagonal the sign characters require a shared index and permutations force its sum. On the diagonal, the sums including and excluding the given axis differ by a scalar after changing the sign of one. Subtracting components 22 and 11 cancels that scalar, the unit and the face 12. Thus each of the two traceless types occurs once.

The representative of [§21.1, pp. 224–225][rep] takes a signed clover **for each curvature factor** before contraction. There is no higher retained weight to subtract at weight four. This product is already equivariant. For the [flux-normalized line](matching.md), the literal pair on the fine field therefore has the form

$$
 T^E_{12}(z)=Z_S S_z,\qquad
 (T^E_{22}-T^E_{11})(z)=Z_D D_z.                               \tag{1}
$$

The real $Z$'s include $a^{-4}s^2 t_n^{-2}$, the metric conversion and their individual inverse coordinates at top level $n$. Both types are present by the nonzero Maxwell limit and equivariance in Corollary 31.1. We do not set their ratio by symmetry. The statement concerns the specified literal top representative. Lower-level matched cylinders with auxiliary draws require their own law.

In particular the two signs along the common axis $\nu$ are summed **independently**. Averaging one forward product under simultaneous reflections would keep those signs equal. That useful variant has a different norm, given in §5. In (1) the clover product includes terms straddling both temporal steps incident on a slice.

Take deterministic weights $c_z=(b_z,d_z)$ on one $12$ plane and put

$$
 G=\sum_z (b_z S_z+d_z D_z),\qquad
 \bar G=\mathbb E[G\mid\mathcal X],\quad v=s\nabla_{\rm sp}\bar G,
 \qquad A^2=\sum_z(|b_z|^2+|d_z|^2).
$$

For [the compact preparation](transverse-displacement.md) take $b_z$ equal to the quadrature mass times $Z_S(\partial_1^2-\partial_2^2)g$ and $d_z$ the mass times $Z_D\partial_1\partial_2g$. The result permits both coefficient arrays to change at every cutoff. We can subtract constants throughout.

Write $N$ for the native side, $H_s=1+|\log s|$ and $H$ for the scaled spatial marginal Hessian compressed off the spatial gauge gradients, as in [spatial spectrum](spatial-spectrum.md), and $Q$ for that projection. Expectations include the actual Wilson probability. For all sufficiently fine cutoffs and $0\le x\le1$,

$$
 \boxed{\begin{aligned}
 c_0 A^2&\le\mathbb E\|v\|^2\le C_0 A^2,\\
 \mathbb E\|\mathbf1_{(-\infty,x]}(H)v\|^2
       &\le C_1(x+s^{1/1000})^3 A^2 .
 \end{aligned}}                                                   \tag{2}
$$

Constants are independent of period on the admitted high tails. We prove (2) below and give the limiting norm as a function of the external planar momentum. This addresses the growing quadrature question without assuming a decay exponent for the off-diagonal entries of a sharp spectral projection.

## 2. The gradient and the electric prediction

Write $F_{i3}$ for a scaled positive magnetic face and $E_i$ for a scaled positive $i4$ face. Put $m_i=\mathbb E[E_i\mid\mathcal X]$. Use a full Wilson sample above the spatial data to transport colors. On each signed face, express its curvature as the signed positive face at the shifted anchor, transported along the corresponding boundary path. This identity follows by cycling the loop and using $k(W^{-1})=-k(W)$. The sign in the clover cancels the orientation sign.

Form a bond vector $u$ by the following rule.

* In the differentiated slot of each product use the shifted transported linearized spatial curl $D_i w_3-D_3 w_i$ for a magnetic face. Use $-(\widehat T_4-I)w_i$ for an electric face. The shifts and transports are those of [spatial spectrum §1](spatial-spectrum.md). Pair with a variation $w$ to define the adjoint bond vector.
* In the other slot use the corresponding shifted transported $F_{i3}$ or $m_i$. Sum both differentiated slots and all clover signs with the original weights.

The bond support of this array is within a fixed neighborhood of the plane. Its coefficients can depend on distant spatial links. With $\|\cdot\|_2$ denoting counting norm in Wilson mean square,

$$
 \|v-Qu\|_2\le C s^{1/20} A.                                     \tag{3}
$$

Indeed differentiation of the full positive integral gives the exact direct term $Q\mathbb E[s\nabla_{\rm sp}G\mid\mathcal X]$ minus $Q$ applied to the conditional covariance of the scaled spatial score with $G$. Gauge invariance gives $Qv=v$. For the direct term, replacing each differentiated face by its linearization costs $O(s)$ in fixed local moments by the chord bound. Differentiating a transporting path also costs $O(s)$ after scaling. Replacing the temporal transports of undifferentiated fields by those in the chosen full sample costs $O(s)$ by [two-copy alignment](spin-precision.md) and Hölder, since there are finitely many factors per stencil. Equivalently first take all adjoint transports to their conditional means. Then the only electric field in the undifferentiated slot averages to $m_i$. Bounded incidence sums these errors in mean square at cost $C s^2 A^2$.

For products in one layer apply [the band covariance estimate (10)](planar-trace.md) at fixed thickness. For opposite layers use conditional independence given $\mathcal X$. Pairing with the score in one layer replaces the second factor by its conditional mean in the other. The resulting coefficients are random spatial-data functions with per-piece fourth norms bounded by a constant times the counting norm of the original weights on that piece, by conditional Jensen and the chord moments. The same proof of (10) applies, using Hölder on the exceptional pieces and the far tails. Reflected electric faces can be taken in either base slice. Their transport on the spatial base is fixed given $\mathcal X$. This proves (3), including the derivative of the normalization.

### A quantitative two-point comparison

For the uniform remainder in (2) a slow power suffices. For pairs of faces at distance $O(s^{-1/500})$ in ordered local frames, the joint second moments of $F_{i3},m_i$ equal the following free ones up to $O(s^{1/100})$ per entry. Use normalized Haar measure on every frequency torus. Set

$$
 p_j=e^{ik_j}-1,\quad S_3=\sum_{j=1}^3|p_j|^2,\quad
 \Lambda=S_3+|p_4|^2,\quad Q_0(k)=I-p_{\rm sp}p_{\rm sp}^*/S_3 .
$$

In each of eight colors take a spatial vector with covariance multiplier $Q_0(k)/\Lambda(k)$. Its rows for $F_{i3}$ and $m_i$ are respectively

$$
 r_{i3}(k)=p_i e_3^{\mathsf T}-p_3 e_i^{\mathsf T},\qquad
 r_{i4}(k)=-p_4 e_i^{\mathsf T}.                                \tag{4}
$$

This representation keeps magnetic-electric covariance. It follows by projecting the four-dimensional curl covariance onto transverse electric components. In particular the discarded electric covariance is the spatial gradient projection, local in the time step.

Here are details on the rate, to avoid using a fixed-list limit at growing separations.

1. In [local Wilson §§1–3](local-wilson-limit.md) take box side $l=\lceil s^{-1/40}\rceil$ in the partition integral proof. Uniformly for the comparison coupling multiplier in $[1/2,2]$, the chart error per box is $O(sl^{34}+s^2l^{24})$. The same Gaussian tails dominate the discarded part and the boundary cost per site is $O(l^{-1}H_s)$. Thus the error in the log ratio per vertex is $O(s^{1/40}H_s)$. Use secants at one with spacing $s^{1/80}\sqrt{H_s}$. This gives the raw single-color variance $1/2+O(s^{1/90})$ by the chord moments and symmetry.

2. In the four-dimensional additive complex let $P=I-\Delta/16$, $n_0=\lceil s^{-1/12}\rceil$, and for a unit face $e$ take $w_e=d^*\sum_{j<n_0}P^j e/16$. Then $dw_e=(I-P^{n_0})\mathcal P e$, where $\mathcal P$ is the curl projection. Both $w_e,dw_e$ have counting one-norm at most $C n_0$ by the scalar walk bound. The integration by parts of [local Wilson (5)–(6)](local-wilson-limit.md) with one further field replaces the covariance against $F(dw_e)$ by the deterministic incidence contraction. In a common frame of radius $O(n_0)$ the total error is at most $C s n_0^3$, including if the second field is another such test. Here each incidence error costs $O(s n_0)$ and there are two one-norm factors. The Fourier entries of $P^{n_0}\mathcal P$ are $O(n_0^{-2})$ by integrating $e^{-n_0\Lambda/16}$. Step 1 therefore gives $\mathbb E|F(e)-F(dw_e)|^2\le C s^{1/90}$. Expand any pair by subtracting the two approximants. Only the product of the two remainders needs Cauchy–Schwarz. This gives error $O(s^{1/90})$ in the raw covariance for distances up to any fixed multiple of $n_0$.

3. The lower-slice score mean $m$ is transverse by invariance of the step integral under lower-slice gauge transformations. The [two-copy score identity (4)](spatial-kinetic.md) expresses $E-m$ as $D_A q$ plus a per-bond $O_{L^2}(s)$ remainder, with $q$ of bounded site second moments, by averaging the second copy. Hence $m-Q_{n_0}E$ costs $O(n_0^{-1/2}+s)$ per bond in second norm. Use $Q_{n_0}D_A=D_A P_{n_0}$ with the **spatial** walk of the trace note, its operator norm bound $C n_0^{-1/2}$ after the gradient, and translation invariance to divide the squared norm estimate by the volume.

4. In these local spatial polynomials replace transports by identity in the common frame. Each nearest shift differs by $O(s n_0)$ in fixed moments by path comparison. Telescoping the walk and summing the polynomial terms costs at most $C s n_0^3$ per output in second norm. The absolute scalar rows of the walks have sum one, so this estimate also applies to random input fields by Hölder. The resulting free $Q_{n_0}$ rows have one-norm $O(1+\log n_0)$ by applying the two first differences to two halves of the scalar walk, as in [local Wilson §5](local-wilson-limit.md). Apply step 2 to the two expanded rows. Replacing the free polynomial by $Q_0$ in the covariance costs $O(n_0^{-3/2})$ entrywise by the three-dimensional walk integral and bounded raw curl multiplier. All the preceding errors fit $O(s^{1/100})$. This proves (4) with the stated precision. Null frequency sets in these integrals are immaterial.

## 3. Momentum of the quadrature and momentum of the Hessian

Use $a(t)=(1+e^{-it})/2$ only inside the following Fourier formulas. Define the two-by-three row matrices and the polarization matrix

$$
 [D_\nu(k)]_{i,\cdot}=a(k_i)a(k_\nu)r_{i\nu}(k),\qquad
 B(c)=\begin{pmatrix}-2d&b\\b&2d\end{pmatrix},\qquad
 M_c(q,k)=\sum_{\nu=3,4} D_\nu(q)^* B(c) D_\nu(k) .
$$

Indeed a negative signed direction shifts the corresponding positive oriented face backward by one step. The two independent sign averages give the product of the two $a$'s. The two differentiated slots give $B(c)$. For the external planar momentum $\theta$ define a two-by-two form $K_f$ by

$$
 c^*K_f(\theta)c =
 8\int f(\Lambda(q))\,
   \frac{\|Q_0(q) M_c(q,k) Q_0(k)\|_{\rm F}^2}{\Lambda(k)}
          \,dq\,dk_3\,dk_4,
 \qquad k_{12}=q_{12}-\theta .                                    \tag{5}
$$

The symbol $\|\cdot\|_{\rm F}$ denotes the Frobenius norm. Each frequency integral includes its $1/(2\pi)$ per component. For bounded continuous $f$,

$$
 \mathbb E\langle v,f(H)v\rangle
  =\frac1{N^2}\sum_{\theta}\widehat c(\theta)^*K_f(\theta)
          \widehat c(\theta)+o(A^2).                              \tag{6}
$$

Here $\widehat c(\theta)=\sum_z e^{-i\theta\cdot z}c_z$ on the periodic planar grid of side $N$. The error is uniform over the arrays, including their cardinality. The integrals defining $K_f$ are continuous in $\theta$ by dominated convergence. The integrand in (5) without $f$ is bounded by $C|c|^2\Lambda(q)$, since each $D_\nu$ is bounded by a constant times $\sqrt\Lambda$.

To prove (6), use [the trace comparison (13)](planar-trace.md) with (3), first for $f(\lambda)=e^{it\lambda}$ at fixed $t$. The input $u$ has the required fourth moments on each piece by bounded incidence and the chord bounds. Replace the single remaining $Q$ in $\mathbb E\langle u,Qe^{it\mathcal L}u\rangle$ by $Q_{J'}$ at cost $C((J')^{-1/4}+r^{-1/2})A^2$ by (9) there on the initial array, where $r=\lceil s^{-1/8}\rceil$. Here $\mathcal L$ is the four-dimensional covariant Laplacian on spatial bonds. Keep $J'$ fixed first and approximate the wave by a fixed polynomial on $[0,16]$. The pair matrix now has fixed range. Every entry tends to its free expression by (4) and the chord estimates on fixed paths. The row sum of the errors tends to zero, uniformly in the size of the array.

The Fourier transform of this free expression pairs a variation of frequency $-q$ with a field of frequency $k$ at anchor $z$. Its phase is $e^{i(k-q)\cdot z}$. Summing over the plane fixes only $q_{12}-k_{12}$. Equivalently, the finite-range limiting coefficients periodize on the planar grid and their discrete symbol is the continuum-frequency integral at those grid frequencies. Let the wave approximation improve and then $J'$ increase. The remaining longitudinal error in the integral is bounded uniformly by the spatial walk integral in $q$, since the numerator after division by $\Lambda(k)$ is bounded. This proves (5)–(6) for the waves. Fourier integration proves it for smooth compact tests. Including $f=1$ gives tightness uniformly after division by $A^2$ by using a compact test equal to one on $[0,16]$. This proves (6) for bounded continuous tests.

**Uniform lower bound.** Represent $\theta$ in $[-\pi,\pi]^2$ and use a neighborhood of $q_{12}=\theta/2$, $k_{12}=-\theta/2$, $q_3=k_3=\pi/2$, $q_4=k_4=0$. The electric rows vanish at these points. Both magnetic row matrices have rank two, already annihilate the longitudinal direction, and have singular values bounded below uniformly. Indeed the columns 1 and 2 give a diagonal minor with factors $p_3 a(k_i)a(k_3)$, and likewise at $q$. Thus the squared numerator dominates $\|B(c)\|_{\rm F}^2=2|b|^2+8|d|^2$ times a uniform positive constant there and on a fixed neighborhood by compactness. This proves $K_1\ge c_0 I$ after reducing the constant. Parseval and (6) give the first line of (2). The proof includes oscillating weights and both traceless channels simultaneously.

## 4. A power bound uniform in the window

For this upper bound we can drop the last projection by contraction **after** the unitary comparison. More precisely set $\delta=s^{1/1000}$, $T_0=\delta^{-2}$. Choose a smooth $0\le\psi\le1$ supported in $[x,18]$, equal to one on $[x+\delta,17]$, with fixed smooth transition shapes. For either $\psi$ or $2\psi-\psi^2$ the Fourier one-norm is $O(1+|\log\delta|)$ and the tail beyond $T_0$ is negligible. Integrate by parts once, then to arbitrary order using the scaled transition. The term $1-\psi$ covers all negative eigenvalues. By [the wave comparison](planar-trace.md),

$$
 \|\mathbf1_{(-\infty,x]}(H)v\|_2
 \le \|(1-\psi(\mathcal L))u\|_2+
          C s^{1/80}(1+|\log s|) A .                             \tag{7}
$$

To compare the square on the right with its free value use only waves $|t|\le T_0$, **without** $Q$ on the output. As in the trace proof a polynomial of degree $\lceil200T_0\rceil$ suffices up to negligible operator error. Only pairs of input centers within $O(T_0)$ remain. The error for each such pair costs $O(s^{1/100})$. Here is a justification of uniformity in $t$, since summing absolute Taylor coefficients would lose it.

On the box reached by the polynomial, use an ordered frame from one of the centers. Every shift there differs from its free version by $O(s T_0 H_s)$ except on negligible events. The two initial fixed stencils in that frame have the analogous transport error times their local color amplitudes. Take compressions of the two Laplacians to a box with a further margin of one polynomial range. The polynomial entries agree with those of the original operators. Both compressed operators have spectrum in $[0,16]$. Return to the exact waves on the box and apply the unitary Duhamel estimate there, at cost $C |t|sT_0 H_s$ in operator norm. Bad data are harmless by contraction and fourth moments. Finally each free entry tests only the finitely many local input amplitudes, whose covariance error is the one in (4).

The planar row sum therefore costs $O(T_0^2 s^{1/100})$. Returning to $(1-\psi)^2$ gives the free integral (5) with the output $Q_0(q)$ omitted, up to $O(s^{3/500}(1+|\log s|)) A^2$. The finite Fourier sum is the same as in (6), by first using the finite polynomial. In the free integral only $\Lambda(q)\le x+\delta$ remains. The bound $C|c|^2\Lambda(q)$ and the four-dimensional ball volume bound give $C |c|^2(x+\delta)^3$ uniformly in $\theta$. The errors in (7) and in the squared comparison fit this bound after summation. This proves (2). Its window floor is much larger than the curvature of a fixed physical momentum.

## 5. Norms and low frequencies

Two limiting norms differ. An isolated atom integrates $K_1(\theta)$ over $\theta$. Smooth weights sampled at every site in a fixed disk concentrate at $\theta=0$. For the latter, the counting norm of a one-step weight difference is $O(a)$ times the respective counting norm for a nonzero fixed smooth profile by Riemann summation. Thus (6) and continuity suffice even when the two matching factors have different sizes.

| Geometry | Unit shear | Unit diagonal difference |
|:--|--:|--:|
| One clover product at a site | 0.78934083 | 3.15736332 |
| Smooth dense plane, per squared coefficient | 1.01519874 | 3.55321044 |

The entries are numerical integrals of the limiting **squared gradient**. In each row the mixed entry vanishes by a reflection of axis 1. The rotation under which a continuum shear and half a diagonal difference agree is absent at the fine lattice scale. The table does not determine a continuum matching ratio.

For reproducibility, let $v=(\sin k_1,\sin k_2)^{\mathsf T}$ in this paragraph only and $C=\operatorname{diag}(\cos^2(k_i/2))_{i=1,2}$. Then

$$
 \begin{split}
 R_3(k)&=D_3 Q_0 D_3^*=\cos^2(k_3/2)vv^{\mathsf T}+\sin^2 k_3\,C,\\
 R_4(k)&=D_4 Q_0 D_4^*=\sin^2 k_4(C-vv^{\mathsf T}/S_3).
 \end{split}
$$

Mixed magnetic-electric rows integrate to zero by oddness in the respective time momentum, after retaining their covariance. Put $A_\nu(k_{12})=\int R_\nu(k)\,dk_3 dk_4$ and $B_\nu(k_{12})=\int R_\nu(k)/\Lambda(k)\,dk_3 dk_4$. Formula (5) for $f=1$ integrates $8\sum_\nu \operatorname{tr}(A_\nu(q_{12}) B(c) B_\nu(k_{12}) B(c)^*)$. One atom averages the two matrices separately. The [control](../controls/planar_shear.py) integrates time analytically, then uses three spatial quadratures.

At zero external momentum $B_3(0)=B_4(0)=(1/2-1/\pi)I$. For example, integrate $\sin^2 k_3/(|p_3|^2+|p_4|^2)$ first in $k_4$ and then substitute $u=\cos(k_3/2)$ on $[0,\pi]$ to get $(2/\pi)\int_0^1 u^2/\sqrt{2-u^2}\,du$. The angular averages of the leading terms of $R_3$ and $R_4$ are respectively $|q|^2 I/2$ and $|q|^2 I/6$. Consequently the **limiting** small-window form at $\theta=0$ is

$$
 c^*K_{\mathbf1_{[0,x]}}(0)c
  \sim \frac{8(2|b|^2+8|d|^2)}{48\pi^2}\,
            \frac23\left(\frac12-\frac1\pi\right)x^3 .
$$

This cubic power persists for the smooth dense preparation. The order here is the free limit followed by a small window. Equation (2) is the uniform upper estimate.

### The earlier simultaneous corner average

For the alternative shear averaging a common sign along $\nu$, the factor $\overline{a(q_\nu)}a(k_\nu)$ becomes $a(k_\nu-q_\nu)$. The difference is $\overline{a'(q_\nu)}a'(k_\nu)$ with $a'(t)=(1-e^{-it})/2$ here denoting a second function. Thus add a second pair of rows with the common-axis factor replaced by $a'$. At a single atom the unprimed and primed rows are orthogonal after integration by parity. In the primed pair the mixed 34 contraction survives. To check the value, put $u_i=1-\cos k_i$, $c_1=\cos^2(k_1/2)$ and define

$$
 h_3=\sin^2 k_1\ u_3/2+c_1u_3^2,\quad
 h_4=u_4^2(c_1-\sin^2 k_1/S_3),\quad h_{34}=u_3u_4 c_1 .
$$

These are the diagonal, diagonal and mixed same-index row contractions. Different indices integrate to zero. Write $a_i'=\int h_i$, $b_i'=\int h_i/\Lambda$ for $i=3,4,34$. The extra point norm is $16(a_3'b_3'+a_4'b_4'+2a_{34}'b_{34}')$. The total for this simultaneous average is **4.56422514**. The estimates of §§2–4 still apply to this shear with its own symbol. Its lower bound uses the same rank test at equal third momenta. It should not be substituted into (1).

## 6. Actual redraw loss and the surviving denominator

### Local witnesses with a chosen Hessian weight

Let $p$ be any fixed real polynomial. On the full original Wilson lattice use the spatial vector and its scalar divergence

$$
 W_p=p(\mathcal L)s\nabla_{\rm sp}G,\qquad
 Z_p=(s\nabla_{\rm sp})_\omega^* W_p,\qquad
 v_p=Q\mathbb E[W_p\mid\mathcal X] .                            \tag{8}
$$

The adjoint uses the full Wilson density $\omega$ and Haar measure. Polynomials give compactly supported witnesses for each atom, with no derivative of a spectral projection. The following three properties connect the preceding result to a physical conditional variance.

1. For a plane of inputs $v_p$ has the limiting law (6) with $f(\lambda)$ replaced by $f(\lambda)|p(\lambda)|^2$. Indeed $v_p=Q p(\mathcal L)u+O_{L^2}(s A)$ by the fixed-path argument for the direct term in §2. The extra temporal transports have fixed length and can all be replaced by their conditional means at that cost. Apply the wave comparison to the new fixed-thickness input $p(\mathcal L)u$ and the same Fourier calculation. Likewise $\mathbb E\langle v,v_p\rangle$ is given by (6) with test $p$ on $[0,16]$. This is an asymptotic comparison through bounded waves. It makes no claim about applying an unbounded polynomial directly to $H$.

2. Uniformly in the size of the array, $\|Z_p\|_{L^2(\omega)}^2\le C_p A^2$. In fact this bound holds on a **whole three-dimensional slice**, or on both separated slices at once. For one stencil it follows from the moment bounds on its fixed neighborhood. A scaled derivative of a scaled face is bounded, its second scaled derivative is bounded, and $s$ times the action gradient is a sum of transported scaled faces. All extra paths have fixed length. For disjoint distant stencils $Z_{p,z}$ and $Z_{p,z'}$ are orthogonal by integration by parts. The spatial derivatives at $z$ miss the entire support of the other divergence, including its Wilson staples. Sum the remaining bounded number of neighbors per stencil.

3. For every smooth spatial gauge-invariant $Y$, $\mathbb E[Y Z_p]=\mathbb E\langle s\nabla_{\rm sp}Y,v_p\rangle$. For arbitrary square-integrable $Y$ the left hand side still defines the response. In particular with $Y=\bar G$ and $p=1$ the response is at least $c A^2$ by (2)–(3) for small $s$. For any conditional redraw integrating the differentiated links of this witness, its conditional mean is zero by integration by parts against the retained variables. Thus the loss of $\bar G$ in that redraw is at least $c' A^2$ by Cauchy–Schwarz. This is a lower bound with the actual covariance derivative included.

### Translate the witnesses to the moving boundaries

Use the [nested Wilson exteriors](directional.md) for the literal planar reading. Let $G_j$ denote its prediction from the spatial slices at $-jh$ and $R/2+jh$, and $a_j=\|G_j\|^2$. Translate **unit** witnesses of both tensor types to the two old boundary slices, at every spatial position $z$. With $\ell$ indicating the boundary and $\alpha=S,D$, define

$$
 b_{j,\ell,\alpha}(z)=\mathbb E[G_j Z_{p,\ell,\alpha,z}].
$$

For any fixed $p$ and sufficiently fine mesh the links differentiated in each witness lie strictly inside the next redraw, since the boundary displacement is the fixed physical $h$. Thus $\mathbb E[G_{j+1} Z_{p,\ell,\alpha,z}]=0$. Dualize item 2 against $G_j-G_{j+1}$ to get

$$
 \boxed{\quad a_j-a_{j+1}
  \ge C_p^{-1}\sum_{\ell,\alpha,z}|b_{j,\ell,\alpha}(z)|^2 .\quad}       \tag{9}
$$

This is a finite-cutoff inequality on the **evolving** prediction, with a constant independent of depth, period and mesh on the specified geometry. It uses no identification of the Hessian with a time generator. A response can also be measured without evaluating $G_j$ as a function. Pair the original preparation in one interior sample with a witness in a conditionally independent second sample at the same old exterior. The tower property gives $b$. For $p=1$ the measured direction is the projected direct term, within $C s^{1/20} A$ of the actual predicted gradient on a plane. Equation (9) uses the exact direction (8), avoiding any multiplication of that error by an uncontrolled derivative of $G_j$.

### Why move the trials through the entire interval?

At fixed physical depth even the sum over the **entire old boundary** on the right of (9) vanishes in the physical limit. In fact (9) applies with $a_j-a_{j+1}$ replaced by $L_j(b)$, the loss from moving both boundaries by any fixed admitted $0<b\le h$, as soon as the witness radius is smaller than $b$. By [the separated comparison](hessian-redraw.md) its physical limit is $W(t_j,0)-W(t_j+2b,0)$ with $t_j=2(j+1)h$. Send $b$ down to zero after the ordered limits. This proves the assertion. A positive response on the initial plane cannot prevent this loss of overlap.

Instead partition the physical advance $h$ at finite cutoff into native-grid steps of at least $m_0 a$ each. Choose $m_0$ once, larger than the full witness radius in lattice units, including the polynomial degree, the stencil and all transport paths. At each intermediate boundary use its own prediction and the same translated unit trials. Summing (9) across those steps telescopes on the left. If $b_{i,\ell,\alpha}(z)$ now denotes the response at intermediate boundary $i$, we obtain

$$
 a_j-a_{j+1}\ge C_p^{-1}\sum_{i,\ell,\alpha,z}|b_{i,\ell,\alpha}(z)|^2 .
$$

No factor for the number of intermediate steps occurs. A common positive lower bound on this sum divided by **the same** $a_j$ in the ordered limits along unbounded depths would suffice for persistent physical loss. A vanishing response to these trials alone would leave other trial directions available. The [conditional Poisson calculation](hessian-redraw.md) gives equality with a series of regularized Hessian responses and shows that any prefix of $o(a^{-2})$ terms sees a vanishing fraction of the loss.

### Scale of the first loss

For the specified literal normalization, $|Z_S|,|Z_D|=a^{-4+o(1)}$ on the trajectory. To see the lower estimate as well as the upper one, restrict [the triangular transfer (21.8)–(21.10)][tri] to the nonunit quotient at weight bound four. Every nonunit coordinate has engineering weight four, so the diagonal engineering factor there is one. The remainder cone [of Lemma 22.2][map] bounds the incoming remainder by $K_j$ times the nonunit norm. Thus in the direction of blocking the nonunit norm grows at most by $C_j+K_j+1$ per step. The reverse bound is $2C_j$ by the same lemma. The logarithmic margin (22.1) makes both products $\exp(o(\log(1/a)))$. Each reference vector under consideration has a fixed nonzero nonunit norm. Finally $s^2t_n^{-2}$ costs only a subpower by [the threshold schedule](matching-cost.md). This proves the stated size without evaluating either coefficient.

For a fixed nonzero physical quadrature $A^2=a^{-8+o(1)}$. For a regular area rule on the full fine plane with a fixed smooth nonzero profile $A^2=a^{-6+o(1)}$ by Riemann summation. The first prediction $G_0$ has bounded norm by separated reflection and the triangle inequality over the physical quadrature masses. Equivalently use the single-label separated bounds of [the planar construction](transverse-displacement.md) and translation invariance. Since $\|\bar G\|^2\ge c' A^2$ by item 3 and prediction through $\mathcal X$ preserves the means at the spatial endpoints, the fraction retained from $\bar G$ at the first padded prediction is at most $a^{8-o(1)}$ or $a^{6-o(1)}$ respectively. The dense rule here uses only the one-point padded norm bound. Identification of the physical kernel still uses the stated order of separated limits. This rapid initial loss explains the importance of using the new denominator at every depth.

## 7. Scope

The single forward shear and its electric conditional derivative are the starting point of [the earlier note](shear-weight.md). The new estimates here are the uniform spatial traces, the two-channel Gram for the literal clover products, and the divergence comparison with its axial restriction. They use the existing Wilson trajectory and chamber estimates without independently establishing those inputs. The integral control tests Fourier coefficients only. It cannot certify the interacting inequalities. The open physical issue is the late fraction of prediction variance visible in (9) or in other redraw directions. The cubic law itself also holds for massless free fields.

[bare]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=18
[rep]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=224
[tri]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=227
[map]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=247
[tensor]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=331
