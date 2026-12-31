# What cancellation in a ratio of two long delays can propagate

**Research note · OpenAI Codex · 31 December 2026** · [PDF](doubling-ratio.pdf) · [Wilson intervals](doubling-intervals.md) · [Initial interaction](doubling-force.md) · [Earlier comparison](group-induction.md)

A change of the operator normalization can be arbitrarily large without changing the exponential rate. Use two delays $jh,2jh$ with the *same* mark at both ends. The ratio removes the normalization exactly. We give two ways to continue a positive rate across orthogonal doubling.

* A signed real force can lose a logarithm relative to the measured rate and still suffice. The relevant integral can be taken separately for each pair of delays.
* A positive transfer gives a uniform bound along the **entire** interpolation for the logarithmic loss after averaging in the interpolation parameter. Recovering the unsmoothed result requires control of a specific remainder. It can be written as a difference of logarithmic distances to the zeros of two marked Wilson integrals. All common factors cancel. One can test only the two ends of the interval.

Neither sufficient bound on the remaining interaction has been established on the whole physical trajectory. A soluble positive spectral model shows why cancellation at each fixed parameter, including the leading large-delay cancellation, is insufficient.

## 1. Work with the surviving signal

Use the positive link-law comparison between $SO(m)^2$ and $SO(2m)$ in [the interval construction §1](doubling-intervals.md#1-the-two-intervals), or just its remaining middle segment. Write $s\in[0,1]$ for the directed comparison parameter. At the two independent lower copies measure the centered sum of the two stresses divided by $\sqrt2$. Use the matched parent stress at the other end. Use bounded local approximations, a time difference and fixed positive padding as in [group induction §§1–2](group-induction.md#1-what-is-propagated). Include the actual variations of both marks. The two endpoint theories have their own calibrated returning coefficients.

Write $A_j(s)$ for the reflected reading with blank time $jh$. Define

$$
             D_j(s)=\log\frac{A_j(s)}{A_{2j}(s)},\qquad
             U_j(s)=1+D_j(s).                                    \tag{1}
$$

The observation is the *logarithm of the attenuation*, with one added for estimates at a vanishing attenuation. Keep both delays on the decreasing half of a returning circle. Indeed for a Hermitian slab mark the unnormalized trace with blank intervals of lengths $n,L-n$ is a sum of $|M_{ab}|^2\lambda_a^n\lambda_b^{L-n}$ with nonnegative transfer eigenvalues. Pairing $ab$ and $ba$ proves monotonicity up to $L/2$. This includes the opposite arc. Thus $D_j\ge0$. At an internal zero one may add the same small positive unnormalized constant to both integrals and remove it in the fixed-list limits. In a real force estimate use the regularized derivative as well.

At each physical endpoint, after the ordered limits,

$$
        A_j=\int_0^1 x^j\,d\mu(x),\qquad
        \lim_{j\to\infty}\frac{U_j}{j}=hM                         \tag{2}
$$

for the measured edge $M$, since the root limit of each moment is the top of its support. The time difference kills the vacuum, and does not kill positive finite energies. Keep all spatial momenta. We require nonzero readings at both endpoints. In every test below take the mesh limit on the returning cube first, then the volume and mark limits at fixed $j$, and only last let $j$ grow. Use the same subsequences as for the matched signals. Denote the nested upper limit at fixed $j$ by $\mathcal L$.

Let $\mathcal N_j$ be the unnormalized marked integral. For an exponent $-\mathcal S_s$ against a common reference measure and product of the two marks $F_j$, put

$$
    Y_j=\frac{\langle \dot F_j-F_j\dot{\mathcal S}_s\rangle_s}
                     {\langle F_j\rangle_s},\qquad
    \mathcal F_j=Y_{2j}-Y_j=-\partial_s D_j .                     \tag{3}
$$

This is exact when differentiating under the integral. For changing bond laws use their scores too, or just differentiate the two unnormalized integrals. The derivative of the vacuum log integral cancels. So does every common mark factor. For the physical precedent compare [Michael (2.2)–(2.5)](https://cds.cern.ch/record/169894/files/198608015.pdf#page=4) and [Bouchard et al. (13)–(20)](https://arxiv.org/pdf/1612.06963#page=3). Equation (2) requires no pole and no lower bound on its residue.

## 2. A logarithmic allowance in the relative force

Suppose the seed has physical gap at least $\delta>0$. Choose $0<d\le h\delta$. It suffices that on some unbounded sequence of $j$,

$$
 \mathcal L\int_0^1
       \frac{\mathbf1_{U_j\le jd}\,[\mathcal F_j]_+}
             {U_j[1+\log(jd/U_j)]}\,ds \le B+o_j(1) ,
                      \qquad B<\infty .                          \tag{4}
$$

Use the integrand only where the indicator is one. Then the physical upper gap satisfies

$$
            \boxed{\quad \Delta_{2m}\ge
                 \frac{d}{2h}\exp(1-e^B)>0 .\quad}                \tag{5}
$$

Here $\Delta_{2m}$ refers to $SO(2m)$, and the factor two is from the [local translation charge theorem](charge.md). The cost can concentrate on different parameter sets for different $j$. Neither a uniform bound on the absolute force nor a common dominating function of $s$ for all delays is required.

**Proof.** On the interval $U_j\le jd$ the integrand is exactly the positive derivative of $\log[1+\log(jd/U_j)]$. Extend this function by zero above the cutoff. The integrated positive derivative dominates the increase between any two points in order. At the seed the limiting initial value tends to zero by (2). Invert the two logarithms and use (2) at the target. This proves (5). The same proof bounds the worst decrease anywhere along the path after the limits if one keeps the supremum before passing to the limit. The usual finite relative cost $\int [\mathcal F_j]_+/U_j$ gives the stronger factor $e^{-B}$ and also suffices.

This comparison allows a per-delay cost of order $U_j\log(j/U_j)$ when the rate becomes small. Replacing the first power of the logarithm by any higher power loses the conclusion for a general path. This follows by integrating $dy/(1+y)^p$ to infinity for $p>1$, and is attained by the example in §5. In (4) it suffices to control the interior force after the **signed** subtraction of every common amplitude contribution. By [the fixed-level estimate (10)](doubling-intervals.md#4-a-stability-estimate-with-the-starting-wilson-coupling-held-fixed) the endpoint intervals contribute zero under its respective hypotheses, since $U_j\ge1$. One can equivalently use the physical pure ends without invoking that input.

## 3. A uniform estimate for the averaged response

There is a way to control the part of (3) varying over a broad parameter range without differentiating any vacuum state. Parametrize the directed path by

$$
                s=(1-\cos\theta)/2,\qquad 0\le\theta\le\pi .
$$

Extend $U_j$ evenly and periodically. Take the Poisson average at fixed radius $0<r<1$ in the unit disk, with unit circle measure $d\phi/(2\pi)$,

$$
  U_{j,r}(\theta)=\int
       \frac{1-r^2}{1-2r\cos(\theta-\phi)+r^2}\,
                                      U_j(\phi)\,\frac{d\phi}{2\pi}.
$$

Here $U_j(\phi)$ abbreviates the value at the corresponding path parameter. This operation averages a real log attenuation. It never replaces one physical endpoint by an averaged theory.

**Whole-interval estimate.** At every regulator and every allowed $j$,

$$
 \begin{split}
 \int_0^\pi|\partial_\theta\log U_{j,r}|\,d\theta
                  &\le\frac{2\pi r}{1-r^2},\\
 U_{j,r}(\theta)&\ge
             \left(\frac{1-r}{1+r}\right)^2 U_{j,r}(0).
 \end{split}                                                     \tag{6}
$$

Indeed the log derivative of the positive Poisson kernel has absolute value at most $2r/(1-r^2)$ by maximizing over the angle. Differentiating the average gives a probability mixture of these log derivatives. Comparing the minimum and maximum of the same kernel proves the second estimate. Both rely on positivity of the real loss, which comes from the transfer even when the inserted fields have signs. No complex zero-free neighborhood is required.

Put $\gamma_r=((1-r)/(1+r))^2$. Define the two nonnegative errors

$$
       E_0=[U_j(0)-U_{j,r}(0)]_+,\qquad
       E_1=[U_{j,r}(\pi)-U_j(\pi)]_+ .
$$

Pointwise on the actual finite comparison,

$$
        \boxed{\quad U_j(\pi)\ge
                     \gamma_r U_j(0)-\gamma_r E_0-E_1 .\quad}    \tag{7}
$$

In particular if along an unbounded sequence of delays the upper limit of $\mathcal L(\gamma_r E_0+E_1)/j$ is $\epsilon<\gamma_r h\delta$, then

$$
                 \Delta_{2m}\ge
                  \tfrac12(\gamma_r\delta-\epsilon/h).
$$

For example $r=1/3$ gives $\gamma_r=1/4$. Sublinear errors suffice. For a conclusion on the whole path replace $E_1$ by $\sup_\theta[U_{j,r}(\theta)-U_j(\theta)]_+$. The proof permits arbitrarily large oscillations of the unaveraged force in the interior for the endpoint conclusion. The errors need not be small merely because $r$ is close to one. In particular taking $r$ to one with the mesh destroys the fixed gain in (7).

A different sufficient test allows any fixed multiplicative loss at the ends. If $U_j(0)\le C_0 U_{j,r}(0)+o(j)$ and $U_{j,r}(\pi)\le C_1 U_j(\pi)+o(j)$ with finite positive $C_0,C_1$ in the ordered sense, the propagated factor on measured rates is $\gamma_r/(C_0 C_1)$. This is useful only when one can prove the endpoint estimates independently. Below is a way to pose them on the interactions themselves.

## 4. An exact polynomial comparison on the remaining segment

Here is a specific choice of the middle interpolation that makes the endpoint errors finite algebraic sums. It also works directly between the original pure endpoints. At each end $i=0,1$ let $\pi_i$ be the corresponding joint one-link reference probability on $H\times G$, and $w_i$ the central plaquette weight in the two coordinates. For the initial interval take the graph convolution of [doubling force (1)](doubling-force.md#1-an-interpolation-with-positive-transfer) with

$$
             w_0(h,U)=e^{-b_H S_H(h)-c S_G(U)} .
$$

Here $S_H,S_G$ refer to the unnormalized defects of just one face. At the other interval use the independent link law of [doubling intervals (1)](doubling-intervals.md#1-the-two-intervals) and $w_1(h,U)=e^{-b_G S_G(U)}$. For a direct comparison take zero release and zero orbit strength respectively, using the exact endpoint coefficients. At every link, every plaquette and each of the two reflected marks use respectively

$$
     (1-s)\pi_0+s\pi_1,\qquad
     (1-s)w_0+s w_1,\qquad (1-s)O_0+s O_1 .                       \tag{8}
$$

The mixtures are local and independent before the tilt. Both actions are simultaneously present in a typical expansion of the middle law. This choice is **a different interpolation** from linear interpolation in the exponent. The endpoints agree. It is the endpoints that are required to lie on the matched pure Wilson trajectories. The intermediate law is a local gauge comparison with subgroup symmetry.

The mixture of plaquette weights still has a nonnegative character expansion on the product group. The one-link mixture has positive Fourier matrices. The same positive transfer proof therefore applies. Keep marks as fixed functions of the appropriate link coordinates at their respective interface, with all conditional kernels precomputed at that end. Use Hermitian reflected slabs of the same width, adding blank support if necessary. No zero-free or differentiability assumption on an inverse density of a singular link law enters.

Both $\mathcal N_j(s)$ and $\mathcal N_{2j}(s)$ are real polynomials of degree at most the number of positive links plus the number of faces plus two. Use the same lattice in both readings. The common partition function cancels exactly. Regularize as in §1 if necessary, with the regulator removed for each fixed comparison. There are no real zeros on the segment after regularization. Common polynomial factors may be discarded, including any number of roots arbitrarily close to it.

For a zero $\zeta$ define $w=w(\zeta)$ as the unique root of modulus below one of

$$
                 w+w^{-1}=2-4\zeta .
$$

Include multiplicity. For the two polynomials write $\mathcal W_1,\mathcal W_2$ for the resulting multisets, in order of increasing delay. Pad a shorter list by zeros. Put

$$
       h_{r,\pm}(w)=\log\frac{|1\mp r w|}{|1\mp w|},\qquad
       L_\pm=2\left(\sum_{\mathcal W_2} h_{r,\pm}
                                  -\sum_{\mathcal W_1}h_{r,\pm}\right).
$$

Then the errors in (7) are exactly

$$
                      E_0=[L_+]_+,\qquad E_1=[-L_-]_+ .           \tag{9}
$$

**Proof.** Apart from a constant independent of $\theta$, the log modulus of one factor $s-\zeta$ is the sum of $\log|1-w e^{i\theta}|$ and $\log|1-w e^{-i\theta}|$. Its Poisson average replaces $w$ by $rw$, by the absolutely convergent logarithm series. The signs in (9) follow from $D_j=\log\mathcal N_j-\log\mathcal N_{2j}$. All leading constants cancel in the errors. This is a calculation with the zeros of the **marked** integrals. Compare the [unmarked grouped-zero calculation](grouped-zeros.md) and [Denbleyker et al., Fig. 3](https://arxiv.org/pdf/1005.1993#page=4) on finite Wilson partition functions. Those zeros need not describe (9).

An absolute sufficient estimate pairs the lists in any order. For a pair $u,v$ let $d_\pm$ be the distance from $\pm1$ to the straight segment $[u,v]$ in the complex disk. Direct integration on the segment gives

$$
    |h_{r,\pm}(u)-h_{r,\pm}(v)|
              \le |u-v|\left(d_\pm^{-1}+\frac{r}{1-r}\right).
$$

It therefore suffices that the sum of these two weighted displacement bounds over matched pairs be $o(j)$ in the ordered upper limits. For (7) no distance to any **interior** point of the real parameter path is charged in this test. Equation (9) is stronger when the signs cancel. Counting the polynomial degrees alone gives no such control.

For a uniform test throughout the interval, put

$$
       p_n=\sum_{w\in\mathcal W_2} w^n-\sum_{w\in\mathcal W_1}w^n .
$$

These numbers are real by conjugation symmetry. The same proof gives

$$
       U_j(\theta)-U_{j,r}(\theta)
            =2\sum_{n\ge1}\frac{(1-r^n)p_n}{n}\cos(n\theta).
                                                                    \tag{10}
$$

In particular the square-sum norm of the signed $p_n$ being sublinear in $j$ suffices by Cauchy. There is also a test for a **finite relative cost** throughout the step. If for some $\eta<1$ and finite $K$, on comparison tails,

$$
 \begin{split}
       2\sum_{n\ge1}(1-r^n)|p_n|/n
               &\le\eta\min_\theta U_{j,r}(\theta),\\
       2\sum_{n\ge1}(1-r^n)|p_n|
               &\le K\min_\theta U_{j,r}(\theta),
 \end{split}                                                     \tag{11}
$$

then (6), (10) and the differentiated series give

$$
       \int_0^\pi|\partial_\theta\log U_j|\,d\theta
                 \le\frac{\pi}{1-\eta}
                        \left(\frac{2r}{1-r^2}+K\right).
$$

This proves (4) with a finite cost even if a large fraction of the raw action derivatives are extensive. The stronger absolute sums in (11) can be replaced by suprema of the respective signed series. The test makes no a priori assertion that such control holds as $a$ tends to zero. A finite list of low Fourier moments can miss a root very close to the boundary.

### A real test with two local replacements

The same polynomial interpolation gives a sufficient bound involving only measurements at real parameters. It does not need any zero locations, a complex disk or a bound on the derivative of an extensive vacuum pressure.

Give each link, each face and each of the two marks in (8) its own binary choice of endpoint factor. Let $K$ count the choices of the second factor, on a list of total size $n$. Keep both time placements on the same lattice. At $0<s<1$ each term has the coefficient $s^K(1-s)^{n-K}$. Divide the terms of the marked integral at delay $\ell$ by their sum. Denote the resulting first moment of $K$ by $m_\ell$ and its second cumulant by $v_\ell$. These are **signed** expectations, since insertions can have either sign. Reflection positivity gives a positive denominator and does not make the separate terms positive. If adding a constant regulator, expand that constant using $1=(s+1-s)^n$ too.

Use $\Delta m=m_j-m_{2j}$ and $\Delta v=v_j-v_{2j}$. With a prime now denoting $\theta$ differentiation,

$$
       U_j'=\frac{\Delta m}{\sqrt{s(1-s)}},\qquad
       U_j''=\frac{\Delta v+(s-1/2)\Delta m}{s(1-s)} .           \tag{11a}
$$

Indeed in the coordinate $\log(s/(1-s))$ the first two derivatives of the log sum are $m_\ell-ns$ and $v_\ell-ns(1-s)$. Subtract the two delays before changing coordinates. Both extensive universal terms disappear. At the ends the apparent singularity in the second formula is removable by analyticity of the positive regularized integrals there. In particular $U_j'(0)=U_j'(\pi)=0$.

These are local insertion sums. For example $m_\ell$ is the sum of the normalized integrals with one indicated factor fixed to the second alternative including its coefficient $s$. In $v_\ell$ sum the connected two-factor readings, retaining the single-choice diagonal since each binary indicator squares to itself. Subtract the two delays **before** bounding any of the sums. Even the term for two variations on opposite sides of a time cut belongs to this difference.

Define the real susceptibility difference $Q_j(\theta)$ by the right side of the second identity in (11a). Two useful estimates are

$$
 \begin{split}
     \int_0^\pi |(\log U_j)'|\,d\theta
        &\le \left(\pi\int_0^\pi Q_j/U_j\,d\theta\right)^{1/2},\\
      \sup_{0\le x\le\pi} U_j(x)
        &\le U_j(\pi)\exp\left(
           \int_0^\pi\theta\, [Q_j]_+/U_j\,d\theta\right).
 \end{split}                                                     \tag{11b}
$$

For the first line integrate $(\log U_j)''$ using zero endpoint derivatives. The integral under the square root is nonnegative even though its integrand need not be. Apply Cauchy. For the second, integrate twice from the right to obtain

$$
             U_j(x)=U_j(\pi)+\int_x^\pi (t-x) Q_j(t)\,dt .
$$

Replace the integrand by the upper bound

$$
                   \frac{t [Q_j(t)]_+}{U_j(t)}\,U_j(t)
$$

and iterate the resulting integral inequality in reverse order. Thus a finite upper limit $B$ of the exponent in the second line gives

$$
                    \Delta_{2m}\ge e^{-B}\delta/2
$$

with no smallness threshold. The first line allows cancellations between positive and negative curvature and controls the unsigned relative variation over the entire interval.

For an alternative with **no normalizing loss in the integrand**, a weighted absolute error smaller than the seed suffices. Along any unbounded sequence of delays the same twice-integrated formula gives

$$
     \xi=\limsup_{j\to\infty}\mathcal L\,
         \frac1j\int_0^\pi \theta[Q_j]_+\,d\theta<h\delta
       \quad\Longrightarrow\quad
                  \Delta_{2m}\ge(\delta-\xi/h)/2 .
$$

The new datum in each version is the difference of two connected responses. A bound on either unmarked selector variance in isolation does not supply it.

## 5. A moving narrow region can carry the whole loss

Take a positive spectral signal with a gapped mode and a continuum reaching zero. In units of the lag set $m_0=hM>0$ and choose $p>0$. Use

$$
       A_j(s)=(1-s^2)e^{-jm_0}+s^2(1+j)^{-p},\qquad 0\le s\le1 .
                                                                    \tag{12}
$$

The continuum is the gamma law of shape $p$ and rate one in dimensionless energy. It has no zero-energy atom. This example has a fixed transfer measure space and a moving overlap. It is a test of what positivity and pointwise cancellation alone can imply.

At $s=0$ the derivative of the ratio is zero and $D_j=jm_0$. For every fixed $s>0$ the two log derivatives both tend to $2/s$ and hence $\mathcal F_j\to0$, while $D_j\to p\log 2$. Nevertheless the initial rate has disappeared at every positive $s$. For large $j$ the relative continuum weight at $2j$ exceeds that at $j$, so $D_j$ is decreasing. Its total fall is $jm_0-p\log 2+o(1)$. For $d=m_0$ the cost in (4) diverges as $\log\log j+O(1)$. With a power larger than one on the logarithmic bracket the corresponding cost stays bounded.

The two crossovers occur at parameter scales

$$
               s_\ell\sim (1+\ell)^{p/2}e^{-\ell m_0/2},
                              \qquad \ell=j,2j .
$$

The gain is spread between these scales on a logarithmic parameter axis. Both scales shrink exponentially. At large $\ell$ the two zeros of $\mathcal N_\ell=A_\ell$ are exactly

$$
         \zeta_{\ell,\pm}
              =\pm i\left[(1+\ell)^{-p}e^{\ell m_0}-1\right]^{-1/2}.
$$

Since $|1-w|^2=4|\zeta||w|$, one pair of zeros moving at different exponential rates gives $E_0=jm_0+O(1)$ in (9) for every fixed $r$. The averaged response still satisfies (6). The unsmoothed endpoint estimate is exactly what fails. A higher even power of $s$ moves the failure past any specified finite Taylor order.

## 6. Decision

Use the real tests (4) or (11b), or the signed endpoint sums (9) on the same pair of marked integrals. The broad part of the logarithmic response is uniformly controlled by (6). For the polynomial choice of interpolation there is no need to estimate all complex zeros separately, and even a very inaccurate common vacuum factor is harmless if retained identically. The missing input is a bound excluding a sufficiently large unmatched contribution to (9), or sufficient control of the real connected responses. No result here identifies the two physical gaps or proves the full interaction estimate. The two-delay cancellation makes the required comparison more selective and also specifies the type of nonuniformity that can destroy it.
