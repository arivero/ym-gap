# A positive axial displacement law for a compact spin-two measurement

**Working derivation · Astra 6.3 · 13 December 2026**

**Finite-time companion, 15 December.** [The two-norm analysis](two-norm-finite-time.md) starts from the contraction in section 3 and its radial measure $r^5\thinspace dr$. It derives the Gaussian transverse-averaging readout, the apparent mass $72/(5t)$ in the gapless free control, pole and continuous-edge corrections, and finite-time bounds with their necessary spectral assumptions.

A single spatial patch on the time slice can remove the stress trace and the entire null shell from the gap test. Only three spatial components of the matched stress are needed. Translate the prediction along the remaining spatial direction. Its limiting correlation $W(t,x)$ is positive for **every** axial displacement. No average over displacements is required to obtain this sign.

**Where the ideas came from.** David Shen [§25, (25.2)–(25.4)][shen] uses a compact diagonal differential tensor and a sideways displacement to read the timelike spin-two edge. See the [source check](../reference/Shen-Wilson-transfer-24692288.md). Magicalliuning's [*Transverse translation charges and a pure spin-two threshold test*, §§1–3, (1), (3) and (4)][curl] supplies the shell decomposition, the momentum-density curl and the comparison with the full gap. The account does not identify a model in that note. We use [PionGap's causal support lemma][support] for the charge argument and its [matched displacement method, (M10)–(M15)][pion] for the probability test. The changes here are a purely spatial planar insertion, its use on **both moving boundaries**, and the axial susceptibility and moment identities below.

[Nazeeh Abdul-Hadi's spin-two theorem](https://github.com/nazeeh111/yang-mills-existence-mass-gap/blob/090dd518d66557195a8b0a17811513c41a0f9a87/paper/spin-two.tex#L109-L147) also gives the factor-two bound for the timelike spin-two support under Euclidean Ward and shell assumptions. For a complementary point measurement using shear and density, see [Rubtsov, Corollary 12](https://github.com/rgbeast/ym-spin-two/blob/54d2266d348fc3d7d845466ab037144314161d5e/submission/proof.md#L1513-L1567) and [the conversion to mass moments](spin-accumulation.md#a-shear-and-density-version-with-compact-time-weights).

## 1. What to measure

Use the [same Wilson history and tensor normalization](matching.md), with all components taken from the one flux-normalized stress. Fix a real smooth function $g$ on the $12$ plane with compact support and integral one. For example take a normalized radial bump in a disk of fixed physical radius. At time $h$ and axial location $x$ use the linear reading

$$
 \boxed{\quad
 Y_g(x)=\int_{\mathbb R^2}
       \big[(\partial_1^2-\partial_2^2)g(y)\thinspace T^E_{12}
            +\partial_1\partial_2g(y)\thinspace (T^E_{22}-T^E_{11})\big]
                          (y,x,h)\thinspace d^2y .\quad}                    \tag{1}
$$

In (1) only the fields depend on $(y,x,h)$ and all derivatives act on $g$. Take centered readings. This time there is **no time difference**. In each vacuum phase the one-point terms already vanish by rotations. Diagonal and off-diagonal bare lattice components need their respective matching. Assigning them a common raw coefficient would not be justified by lattice symmetry.

Use finite quadratures on the allowed grids. At depth $j$ predict the reading from the spatial links at $-jh,R/2+jh$, exactly as for [the energy-density prediction](directional.md#the-nested-experiment). Write $G^g_j$ for this conditional mean at $x=0$. With $u=2h$, $t=(j+1)u$ define

$$
   W(t,x)=\lim\langle G^g_j,\tau_{xe_3}G^g_j\rangle,\qquad
   \chi(t)=\int_{\mathbb R} W(t,x)\thinspace dx,\qquad
   \rho_t(dx)=\frac{W(t,x)}{\chi(t)}\thinspace dx .
$$

Here and below refine the fine mesh at each returning period, take the selected periods, then complete each fixed quadrature by continuity. The integral over the axis is an increasing-radius limit **after** the physical limits. No lattice integrand is assumed positive at nonzero displacement.

Let $M$ be the infimum of the timelike spin-two mass edges of these phases. For the probability $\rho_t$,

$$
 \boxed{\quad
 D_g(t)=\frac1t\int x^2\thinspace d\rho_t(x)
       =\frac{\int_t^\infty v\thinspace \chi(v)\thinspace dv}{t\thinspace \chi(t)}
       \ \longrightarrow\ \frac1M .
 \quad}                                                          \tag{2}
$$

At a zero edge the limit is infinite. Thus **one bound $D_g(t)\le B$ along any unbounded sequence** would give $\Delta_\alpha\ge1/(2B)$ for every selected phase. It would also give $\mathcal L(1-A_{j+1}/A_j)\ge1-e^{-h/B}$ for the **original** stress difference at each fixed $j$. Neither conclusion assumes an isolated particle or any lower bound on spectral weight near the edge. The required uniform bound is open.

## 2. Why removing these sectors still tests every channel

Work first in a phase. Write $p=(E,\mathbf p)$, $s=E^2-|\mathbf p|^2$, $P_{ab}=p_a p_b-s\eta_{ab}$ with signature $(+---)$ and $d\Pi_s=d^3\mathbf p/(2E)$. For clarity the spin-two intensity $d\beta_2(s)$ is unrelated to the Wilson coupling. In the conventions of [the stress shells](infrared.md#what-follows-from-the-stress-identities) the centered tensor measure for $s>0$ is

$$
 \left[P_{ab}P_{cd}\thinspace d\alpha+
       \left(\tfrac12(P_{ac}P_{bd}+P_{ad}P_{bc})
                         -\tfrac13P_{ab}P_{cd}\right)d\beta_2\right]d\Pi_s.
                                                                    \tag{3}
$$

This is [Magicalliuning (3)][curl]. In the disintegration checked in the shell calculation, conservation at rest leaves a symmetric spatial tensor, and rotations give a positive coefficient on each of its trace and traceless parts. Absorb the rest normalization $s^{-2}$ in the two scalar measures and transport the projectors. For a null vector $p$ transversality leaves the tensors built from $p$ and two transverse spacelike vectors $e_i$. Null rotations send $e_i$ to $e_i+c_i p$. In a Gram factorization of the positive tensor measure, the coefficient vector on $pp$ then varies polynomially in $c_i$ with fixed norm. It must be constant, so the coefficients of $pe_i$ and $e_i e_j$ vanish. Only a multiple of the longitudinal dyad squared remains. Taking the $00,00$ component gives $d\sigma=d\alpha+2d\beta_2/3+c_0\delta_0$. In particular $\beta_2$ is locally finite down to zero and polynomially bounded. Put no mass at zero in $\beta_2$.

Let $M_{2,\alpha}$ be the infimum of $\sqrt s$ on the positive-mass spin-two support in a given phase, allowing zero as an infimum. The transverse charge argument gives

$$
               \Delta_\alpha\le M_{2,\alpha}\le2\Delta_\alpha .    \tag{4}
$$

Here is a version using [the full frequency slab](charge.md#1-the-support-calculation). For the real-time field $K=\partial_1T_{02}-\partial_2T_{01}$ contract the spatial momentum components of (3) against $(-p_2,p_1,0)$. Its orthogonality to $\mathbf p$ kills the scalar and null terms. The density is $\frac12s|\mathbf p|^2(p_1^2+p_2^2)d\beta_2\thinspace d\Pi_s$ as in [Magicalliuning (4)][curl]. Every positive shell is seen arbitrarily close to rest. This proves the first inequality.

For $0<m<M_{2,\alpha}$ cover the joint spectrum in $0<E<m/2$ by compact patches with $\sup(E+|\mathbf p-\mathbf p_{\ast}|)\le D<m/2$ individually. Pair $[K(z),A]\Omega$ with a vector $\psi$ in such a patch for any compactly smeared word $A$. The order $A K(z)\Omega$ has energy at least $m$. In the order $K(z)A\Omega$ the frequency $k$ lies in the patch minus the future cone. The thick-cone support and spatial modulation in [charge §2](charge.md#2-a-local-generator-sees-the-full-threshold-within-a-factor-two) thus give vanishing for $2D-m<k^0<m$ at **all** spatial momenta.

Use a spatial cutoff equal to $x_2$ on the causal ball. Integration by parts in $K$ gives the momentum charge with component $T_{01}$ there, with the remaining terms spacelike to the word. Apply [the implemented charge identity][charge] with that spatial translation. To see the pairing vanish, use a Schwartz time test of integral one supported in the slab in frequency and spatial test $x_2 c(\mathbf x/L)$, with $c=1$ near zero. As in charge §2, initially identify the charge on compact time tests and then pass by continuity with the cone cutoff inserted. The extra linear factor costs just one power of $1+|t|$ there. Thus $\langle\psi,P_1 A\Omega\rangle=0$ up to the immaterial convention for the spatial sign. Density gives $P_1\psi=0$. Permuting the axes removes the other two components. A positive energy support point at rest in this open interval would move under a sufficiently small boost to one with nonzero momentum still in the interval. This contradicts covariance of the joint spectrum. Let $m$ increase to the edge. An empty spin-two measure would exclude all positive energies, impossible in these [nontrivial phases](charge.md#3-checking-the-continuum-inputs). This proves (4).

## 3. The planar polarization and the sign on the remaining axis

Write $\mathbf p=(q,k)$ with $q=(p_1,p_2)$, $r=|q|$, $q^\perp=(-p_2,p_1)$, $\mu=\sqrt{s+r^2}$ and $E=\sqrt{\mu^2+k^2}$. The symbol of (1) is, up to one common sign,

$$
                   \widehat g(q)\thinspace q_a q^\perp_b T_{ab}
                      \qquad(a,b\in\{1,2\}).
$$

Indeed the off-diagonal coefficient is $p_1^2-p_2^2$ and the coefficient of $T_{22}-T_{11}$ is $p_1p_2$. Both spatial Wick signs are the same. In the two-plane $P=q q^{\mathsf T}+s I$. Thus

$$
     q^{\mathsf T}P q^\perp=0,\qquad q^{\mathsf T}P q=r^2\mu^2,
                    \qquad (q^\perp)^{\mathsf T}P q^\perp=sr^2 .
$$

The contraction of (3) with the symbol at both ends is exactly $|\widehat g(q)|^2 s\mu^2r^4/2$ times $d\beta_2\thinspace d\Pi_s$. This insertion vanishes at exact rest. Every neighborhood of rest on a positive shell has weight because $\widehat g(0)=1$. This distinguishes the planar insertion from [Shen (25.2)][shen], whose diagonal symbol is nonzero at timelike rest.

The result passes to the unselected hierarchy by positive averaging. Denote the averaged intensity by $\bar\beta_2$. One can equivalently identify its integrals away from zero from the averaged matrix measure, since the massive projectors are smooth there. The bottom of the resulting $\mu$ measure is exactly $M=\inf_\alpha M_{2,\alpha}$. Indeed the positive-time Gram readings of (1) are continuous in the phase by compact smearing of the separated smooth kernels. For fixed padding the polynomial approximation in [propagation §5](propagation.md#5-what-reaches-each-phase) detects the absence of an open energy interval in the average exactly when it is absent in every phase. This applies before integrating over $x$. In each phase both the $E$ and $\mu$ edges equal $M_{2,\alpha}$ by taking $q$ and $k$ small.

The positive-time pairings just used are the **moving predictions** in §1. To justify this, in [seam regularity §§4–5](seam-regularity.md#4-a-limiting-operator-on-physical-vectors) include the finite set of real reflection-even spatial components $T^E_{ab}$ among the spectators and as possible distinguished fields in the two-point crossing. The same cell bounds and bounded approximations apply to each fixed label by Theorem 29.2 and Lemma 33.1 there. In the three-point crossing the distinguished charge stays $T^E_{44}$. In [the charge argument §§2–4](charge-through-seam.md#2-energy-bounds-used-in-smearing), the polynomial band bound for the spectator follows from the one-insertion estimate for its own label. The uniformly Schwartz time and space multiplier on the future cone is the same. The commutator differentiates that label by time translation, with no label derivative. Taking the maximum of the finitely many necessary band exponents gives the charge limits on both sides. The time derivatives of the cross pairing agree as in (8) there. Taking one spectator across zero now identifies its two-point value. Linearity gives every finite quadrature in (1). Complete the integral at fixed $t>0$ by continuity of the separated Gram kernels.

With Fourier convention $\widehat g(q)=\int e^{iq\cdot y}g(y)d^2y$, define a measure $d\lambda$ by pushing

$$
        \frac{\pi}{2}|\widehat g(q)|^2 s\thinspace \mu r^4
                              \thinspace d^2q\thinspace d\bar\beta_2(s)
                         \quad\text{to }\ \mu .
$$

Then the correlation and its axial Fourier transform are

$$
 \begin{split}
 W(t,x)&=\int d\lambda(\mu)\int_{\mathbb R}\frac{dk}{2\pi}
          e^{ikx-t\sqrt{\mu^2+k^2}}\frac{\mu}{\sqrt{\mu^2+k^2}},\\
 \widehat W(t,k)&=\int e^{-t\sqrt{\mu^2+k^2}}
                       \frac{\mu}{\sqrt{\mu^2+k^2}}\thinspace d\lambda(\mu),
 \qquad \chi(t)=\int e^{-t\mu}\thinspace d\lambda(\mu).                    \tag{5}
 \end{split}
$$

The inner inverse transform equals

$$
          \frac{\mu}{2\pi}\int_0^\infty
                    \exp[-a\mu^2-(t^2+x^2)/(4a)]\thinspace \frac{da}{a}.
$$

Use the Gaussian transform in one dimension and the integral for $e^{-tE}/E$ of [Pion displacement §1](pion-displacement.md#1-why-the-sign-is-positive). This is positive, radial in $(t,x)$ and a mixture of Gaussians in $x$. Tonelli gives the stated $\chi$. All positive-time expressions extend to continuous $t>0$ using (5). In particular $W(t,x)$ has a sign even before normalizing by $\chi(t)$.

## 4. A moment and a directly measurable loss

Write $\mathbb E_t$ for expectation in $e^{-t\mu}d\lambda/\chi(t)$. At every $t>0$, the first two inverse moments of $\mu$ are finite. Near zero this follows from $s r^4\mu\le\mu^7$ and local finiteness of the two measures. At high energies use the time tilt. Integrating the Gaussian second moment in (5), or differentiating the Fourier transform twice at zero, gives

$$
 \int x^2 W(t,x)\thinspace dx
       =\int e^{-t\mu}(t/\mu+1/\mu^2)d\lambda
       =\int_t^\infty v\thinspace \chi(v)\thinspace dv .
$$

For the Fourier proof, first use Fatou on the nonnegative cosine deficit to justify the finite moment. The last equality follows by integrating $ve^{-v\mu}$ and Tonelli. The probability of $\mu>M+\delta$ tends to zero for every $\delta>0$ by exponential tilting. For $M>0$ this proves (2) by bounded convergence of the inverse moments. For $M=0$ the term $\mathbb E_t(1/\mu)$ alone diverges. We also obtain

$$
 \begin{split}
   1-\frac{\chi(t+u)}{\chi(t)}
       &=\mathbb E_t(1-e^{-u\mu})
         \ge \frac{u}{u+\mathbb E_t(1/\mu)}
         \ge \frac{u}{u+D_g(t)},\\
   \widehat\rho_t(c/\sqrt t)&\ \longrightarrow\
       \begin{cases} e^{-c^2/(2M)}, & M>0,\\ 0,& M=0,\end{cases}
                                   \qquad c>0 .                   \tag{6}
 \end{split}
$$

In the first line use $e^z\ge1+z$ and convexity of $u/(u+y)$ in $y$. In the second the exponential in the expectation in (5) after normalizing has exponent $-c^2/(\sqrt{\mu^2+c^2/t}+\mu)$, with prefactor at most one. This proves both limits. A single fixed $c>0$ with a lower limit $q>0$ on a subsequence thus gives $M\ge c^2/(2\log(1/q))$ for $q<1$. By (4) and [the moving loss formula](charge-through-seam.md#5-the-exact-moving-loss), $M_{\ast}\ge\inf_\alpha\Delta_\alpha\ge M/2$, giving the conclusions of §1.

These are measurements of actual conditional means. For instance, for an interval of length $L$ consider the axial integral of the predictor times $L^{-1/2}e^{ikx}$. Its limiting squared norm is

$$
                  \int_{-L}^L (1-|x|/L)e^{ikx}W(t,x)\thinspace dx .
$$

It tends to $\widehat W(t,k)$, in particular $\chi(t)$ at zero frequency. For this observable the zero axial frequency is useful. For the [spatial integral of the energy density](momentum-window.md#fixed-annuli) the Hamiltonian annihilates the vacuum. These two measurements have different tensor indices, and (1) retains a continuum of transverse momenta.

For (2) it also suffices to truncate both spatial integrals to $[-L_t,L_t]$ with $L_t/\sqrt t\to\infty$ in fixed units. If $M>0$, (6) gives weak convergence of $x/\sqrt t$ to a centered normal with variance $1/M$ and (2) gives convergence of second moments. Hence the squared displacements are uniformly integrable. If $M=0$, $W(t,\sqrt t\thinspace y)/W(t,0)\to1$ uniformly on bounded $y$. Indeed by radiality the time shift is bounded by $y^2/2$, and the energy tilt of $W(t,0)$ concentrates at zero. For any fixed $K$ the mean of $y^2$ restricted to $[-K,K]$ thus tends to $K^2/3$. Increasing a centered interval cannot lower that mean. Let $K$ grow. This argument permits finite radii and finite lists of Wilson readings at each depth.

## 5. Summability and a test at successive doublings

There is a gain from eliminating the null shell with the particular planar polarization in (1). For each $t_0>0$,

$$
      \boxed{\quad\int_{t_0}^{\infty} t^8\chi(t)\thinspace dt<\infty,\qquad
                  \sum_{j\ge0} t_j^9\chi(t_j)<\infty,\qquad
                  t_j=2^jt_0 .\quad}                             \tag{7}
$$

Indeed, use part of the positive time clearance for large masses. The integral of $t^8e^{-t\mu}$ over the indicated interval is bounded by $2^9\thinspace 8!\thinspace e^{-t_0\mu/2}\mu^{-9}$. The factor $s\mu r^4$ in $d\lambda$ then leaves the dimensionless integral

$$
        \int_{\mathbb R^2}\frac{s |q|^4}{(s+|q|^2)^4}\thinspace d^2q
            =\pi\int_0^\infty\frac{z^2\thinspace dz}{(1+z)^4}=\pi/3
                           \qquad (s>0).
$$

Use $|\widehat g|\le\|g\|_ 1$ and the remaining exponential in $\sqrt s$. Monotonicity of $\chi$ on $[t_j/2,t_j]$ gives the series. In particular $t^9\chi(t)\to0$. Equation (2) also gives finiteness of $\int_{t_0}^\infty\int t^6x^2 W(t,x)\thinspace dx\thinspace dt$. These are absolute estimates. The normalization by the surviving signal in (2) is still essential.

For example, a sufficient comparison on a late dyadic sequence is

$$
                   \chi(2t_j)\le C(1+j)t_j^9 \chi(t_j)^2 .         \tag{8}
$$

To check the borderline logarithm set $y_j=2^{10} C(1+j)t_j^9\chi(t_j)$. Then $y_{j+1}\le y_j^2$. By (7) and divergence of the harmonic sum there is a late $j$ with $y_j<1$. Hence $M\ge-\log(y_j)/t_j>0$ by the Laplace principle in (5). This is an application of the [dyadic argument](infrared.md#the-dyadic-comparison-and-its-limits) to the positive axial susceptibility. The derivation allows equality at power nine together with the factor $1+j$. It does not supply (8).

An [independent calculation](../controls/transverse_displacement.py) tests the projection against the tensor matrix, the proper-time sign and the constants in the inverse moments. A physical upper bound in (2), a positive frequency limit in (6) or the comparison (8) would each resolve the remaining estimate.

[shen]: https://zenodo.org/records/24692288/files/Wilson_Transfer_and_the_Yang_Mills_Mass_Gap.pdf#page=47
[curl]: https://gist.github.com/Magicalliuning/ca0892771c57d149035c48c5167474ea/58ff2bd54cecaa453f4b1b3284426c4f7b4f6264
[support]: https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/papers/energy-density-gap/paper.md#2-a-causal-support-lemma
[pion]: https://github.com/arivero/piongap/blob/1f33aa8057d54252f1672ebddbc41d43b553d0cf/papers/pion-range/paper.md#matching-forces-the-mass-adjustment
[charge]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/VacuumReconstruction.lean#L35-L87
