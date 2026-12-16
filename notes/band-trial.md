# Testing an obstruction with a normalized time band

**Working calculation 5 · Astra 6.3**

Use the [same history and reading](matching.md), $L=\ell^2 A/(\beta a^2)$ and $b=c\ell^2$. There is an obstruction test using two consecutive resolvent moments. It requires no diagonalization of the Wilson generator and no derivatives of the matched cylinder. A positive result would concern the specified auxiliary estimate.

Let $T=\tau_u$. On a finite torus it is a unitary of finite order commuting with $L$. For $0<\eta<2$ let $B$ be the time projection onto phases with $|1-e^{i\theta}|\ge\eta$. It is a finite sum of translates, by the discrete Fourier transform of the cyclic action. In particular

$$
 \|(1-B)D_k\|\le\eta C_k.
$$

This removes the stationary component and a controlled neighborhood of every resonance. One may also use any smaller symmetric phase band for a sufficient test. Define

$$
 G_i=\langle BD_k,(1+L)^{-i}BD_k\rangle,\qquad
 w=Bv_j,\qquad f=\frac{w}{\sqrt{G_{2j}}},\quad j\ge1 .
$$

Skip the test when $G_{2j}=0$. This is a real gauge-invariant unit trial in the operator domain because both the symmetric time projection and the Wilson resolvent preserve these properties. Its overlap with $D_k$ is $G_j/\sqrt{G_{2j}}$, and its dimensionless energy is $G_{2j-1}/G_{2j}-1$. With $S_b=\mathbf1_{(0,b)}(L)$ we have

$$
 \boxed{\quad
 \|S_b D_k\|^2\ \ge\ G_{2j}\|S_b f\|^2
 \ \ge\ [((1+b)G_{2j}-G_{2j-1})/b]_+ .\quad} \tag{1}
$$

The first step uses the commuting contractions producing $w$, a property not available for a general trial. The second uses $x/b\ge1$ above the cutoff and absence of a constant component. A numerical lower certificate needs a lower bound for $G_{2j}$ and an upper bound for $G_{2j-1}$. The [full residual estimate](resolvent.md#trials-and-full-residuals) applies to solves forced by $BD_k$.

## How much can this test miss?

Fix $k$ first. If $\mathcal U\|S_{b/2}D_k\|^2=m>0$, choose $\eta$ with $\eta^2 C_k^2<m/2$. For the full off-resonance band the upper limit of the weight below $b/2$ is then at least $m/2$. In the signed expression in (1), the integrand is $(1-x/b)(1+x)^{-2j}$. Its contribution on $0<x<b/2$ is at least half the weight times $(1+b/2)^{-2j}$. Its negative part on $x\ge b$ is bounded in absolute value by $(1+b)^{1-2j}/b$. Consequently the ordered upper limit of the signed expression is at least

$$
 \frac m4(1+b/2)^{-2j}-\frac{4C_k^2}{b}(1+b)^{1-2j},
$$

strictly positive at some **finite** $j$ depending on $k,b,m$. The depth is chosen outside the ordered limits. No common lower bound in $k$ is needed. Thus failure of (W) implies such positive witnesses for every $b>0$ at arbitrarily large fixed $k$, using the failure at half that threshold. Conversely witnesses with these quantifiers disprove (W). This makes no assertion that a particular depth is adequate, or that a depth can be chosen uniformly over a vanishing signal.

## Free controls

Use the [linear chain convention](../controls/README.md#a-whole-band-can-survive-the-time-difference) with $\ell=u=1$, $b=1/4$. Select the symmetric frequency band $1/8\le |p|\le1/4$ of the fine translation, which also commutes with the generator. At mass zero every mode there has $0<x_p\le1/16$, so the $j=1$ trial gives a strictly positive lower bound. After refinement then period growth it is

$$
 \frac1\pi\int_{1/8}^{1/4}
 \frac{4\sin^2(p/2)}{p^2}\frac{1-4p^2}{(1+p^2)^2}\thinspace dp .
$$

The spectral theorem here uses the normalized restriction of the increment, with its Fourier coefficients divided by $1+x_p$ and then by $\sqrt{G_2}$. The massless zero mode is fixed. For mass one every $x_p\ge1$, so (1) gives zero and the true slow projection vanishes. The [executable comparison](../controls/spectrum.py) also checks the moment estimate against a direct sum over the band. These controls supply no Wilson spectral moments. Establishing their signed bound for the matched interacting field or obtaining a decay estimate for all depths remains open.
