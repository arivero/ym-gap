# How much spin-two absorption must occur below a fixed energy?

*OpenAI Codex · 27 December 2026 · Conditional analytical result*

Assume the gauge sector seen by a pair of weak external dilatons starts at mass at least $G$. Can its low-energy response force spin-two production below $2G$? Under the dispersion and crossing hypotheses below, a single combination of the six- and eight-derivative coefficients does so. For example, a dimensionless reading of 2 would force at least **7.63 percent of the anomaly weight** into that window in the spin-two partial wave. This number is a calibration of the criterion. No such reading is claimed for Yang–Mills.

This is inclusive absorption by two probes. It can involve orbital angular momentum of a multiparticle state. The spin-two spectrum of a **single** stress insertion is a distinct observable. The argument requires neither a stable spin-two pole nor a dynamical massless dilaton in the gauge theory.

## Which amplitude has absolute normalization?

Use a four-dimensional unitary Lorentz-invariant vacuum. In the [Komargodski–Schwimmer conventions, Eqs. (2.10), (4.2), (4.6)–(4.7)](https://arxiv.org/pdf/1107.3987#page=16) the compensator kinetic term is $f^2(\partial e^{-\tau})^2$ and the anomaly coefficient $a$ includes $(4\pi)^{-2}$. The canonical field is $\sqrt{2} f(1-e^{-\tau})$. Take the decoupling limit first, retaining the leading amplitude $F=\lim_{f\to\infty} f^4\mathcal A$. Assume the vacuum energy is tuned, the external kinetic term is matched, the ultraviolet anomaly contribution is subtracted and the limiting amplitude has no massless exchanges or cuts. The external spectator cancels between the endpoint anomalies. Elastic spectator cuts at finite $f$ need separate treatment.

In this prescription the forward coefficient is $a_0=2\Delta a$. In asymptotically free pure $SU(N)$ flowing to a trivial local infrared theory, [the free-vector coefficient](https://arxiv.org/pdf/hep-th/9308075#page=15) gives

$$
 a_0= \frac{31(N^2-1)}{1440\pi^2},\qquad
 a_0\big|_{N=3}=\frac{31}{180\pi^2}.
$$

Use the full response to the compensator source, with the contact vertices from differentiating the background functional. Four separated trace insertions alone do not define this amplitude. [Komargodski, section 4.1 and footnote 5](https://arxiv.org/pdf/1112.4538#page=18) gives the perturbative ultraviolet behavior of the forward cut, proportional to $s^2/\log^2 s$ up to the scale in the logarithm. This controls the forward ultraviolet integral. A bound on the large complex arc at fixed negative transfer is an additional assumption.

## The dispersion input and the spin moments

For massless external kinematics $s+t+u=0$, let $X=(s^2+t^2+u^2)/2$. Use the analytic low-energy expansion $F=a_0 X+b\,stu+cX^2+\cdots$ up to lower subtraction terms. Assume identical-particle crossing, unitarity at leading spectator order, and a twice-subtracted dispersion relation in $\nu=s+t/2$ for real $t$ in a left neighborhood of zero. Require a vanishing large-circle contribution at order $\nu^2$ there and no extra polynomial ambiguity of that order. A contact term proportional to $stu$ is invisible at $t=0$ and has no discontinuity, but changes the coefficient of $\nu^2$ at fixed $t$. This illustrates why forward data alone cannot determine $b$.

Write $\mu$ for invariant mass **squared** on the cut. In the Legendre expansion of the absorptive part use positive partial-wave measures including multiplicity at forward angle, with even $J$. Then

$$
 d\omega_J(\mu)=\frac{2}{\pi a_0}\frac{d\operatorname{Im}F_J(\mu)}{\mu^3},
 \qquad \sum_J\int_{G^2}^\infty d\omega_J=1 .
$$

Stable states may give atoms. Set $x=G^2/\mu$ and $L=J(J+1)$. Angular brackets denote expectation with this normalized weight. The coefficient of $\nu^2$ divided by $a_0$ is

$$
 \left\langle P_J(1+2t/\mu)(1+t/(2\mu))^{-3}\right\rangle .
$$

The normalized coefficient of $\nu^4$ at $t=0$ is $\langle\mu^{-2}\rangle$. In the first kernel the coefficients through order two in $t/\mu$ are $1,L-3/2,3/2+L(L-8)/4$. Since $X=\nu^2+3t^2/4$ and $stu=-t\nu^2+t^3/4$, matching gives

$$
 B=\frac{G^2 b}{a_0}=\langle(3/2-L)x\rangle,\qquad
 C=\frac{G^4 c}{a_0}=\langle x^2\rangle\le1,\qquad
 \langle L(L-8)x^2\rangle=0 .
$$

These are the [Caron-Huot–Van Duong constraints, Eqs. (2.18)–(2.23)](https://arxiv.org/abs/2011.02957) with $g_2=a_0/2$, $g_3=b$, $g_4=c/4$. The last equation is the first crossing null relation.

**Justifying the derivatives.** A useful way to check the near-forward limit uses only the fixed-transfer representation above, analyticity of its left side at zero, positivity and the gap. Put $\delta=-t>0$, $p=P_J(1-2\delta/\mu)$ and $k=(1-\delta/(2\mu))^{-3}$. For $\delta<G^2$,

$$
 0\le 1-p\le L\delta/\mu,\qquad
 0\le p-1+L\delta/\mu\le L(L-2)\delta^2/(4\mu^2).
$$

For the second inequality use Taylor's theorem and the extrema of $|P_J'|,|P_J''|$ at 1. One proof differentiates the generating function of the Legendre polynomials. Each derivative is proportional to a Gegenbauer polynomial with positive parameter. At $z=\cos\theta$ expand $(1-e^{i\theta}w)^{-\alpha}(1-e^{-i\theta}w)^{-\alpha}$ in $w$. The triangle inequality bounds each coefficient by its value at $\theta=0$.

The average of $k(1-p)$ is analytic from the left in $t$, and vanishes at zero. Fatou's lemma after division by $\delta$ gives $\langle L/\mu\rangle<\infty$. The first inequality then permits dominated convergence for its derivative. Now the average of $k(p-1+L\delta/\mu)$ vanishes to second order. Fatou and the second inequality give $\langle L(L-2)/\mu^2\rangle<\infty$ and justify the second coefficient. This argument does not infer a fixed-transfer dispersion relation from the forward one.

## Finite-energy witness

For $0\le h\le 3/2$ let $D=hC-B$. Define $p=\Pr_\omega(J=2,\sqrt\mu<E)$ and $r=(G/E)^2$, with $E>G$. Put
$$
 K=37/(2\sqrt{20}),\quad A_r=\tfrac92 r+\tfrac{21}{20}hr^2,\quad
 \Lambda_r=(A_r+\sqrt{A_r^2+K^2r^2})/2 .
$$
Then
$$
 D\le\Lambda_r+\left[A_1-\Lambda_r+(\Lambda_r-A_r)/r^2\right]p. \tag{1}
$$
In particular any excess over $\Lambda_r$ forces spin-two spectral support below E. This concerns production by an on-shell pair in the matched stress response. It need not appear in the single local traceless stress correlator.

Proof. Scalar waves contribute $hx^2-1.5x\le0$. Write $v=\Pr(J=2)$ and $w=p+r^2(v-p)$. For $J=2$ the contribution is bounded by $4.5[p+r(v-p)]+hw$. For $J\ge4$ put $z=x\sqrt{L(L-8)/240}$. The first crossing null equation gives $\langle z^2\mathbf1_{J\ge4}\rangle=\langle x^2\mathbf1_{J=2}\rangle/20\le w/20$. Since $(L-1.5)/\sqrt{L(L-8)}$ decreases for $L\ge20$, the higher-wave contribution is at most $18.5\sqrt{(1-v)w/20}+hw/20$ by Cauchy. Thus
$$
 D\le A_1p+A_r(v-p)+K\sqrt{(1-v)w}.
$$
Put $y=w/r^2$ and $z'=1-v$. The right side is $(A_1-A_r/r^2)p+A_ry+Kr\sqrt{yz'}$. The last two terms are at most $\Lambda_r(y+z')$ by the two-by-two eigenvalue bound, giving (1).

At $p=0$ this ceiling is exact for the displayed first crossing null relation and positive measure constraints. Use $J=2$ at $x=r$ with weight $v_*=(1+A_r/\sqrt{A_r^2+K^2r^2})/2$, and $J=4$ at $x_4=r\sqrt{v_*/(20(1-v_*))}$ for all remaining weight. This $x_4$ is at most its $r=1,h=1.5$ value below one. For nonzero $p$ split spin two between $x=1$ and $r$ with $y/(y+z')=v_*$, feasible up to $p=r^2v_*/(1-v_*+r^2v_*)$. Higher crossing constraints can strengthen the result, so no saturation by a full scattering theory is asserted.

For $h=3/2$ and $E=2G$, $r=1/4$, $A_r=1.2234375$, $K^2=1369/80$, $\Lambda_r=1.412707\ldots$. The coefficient of $p$ in (1) is approximately $7.69061$. Hence $D=2$ would force at least 7.63 percent of the total dispersive anomaly weight into spin two below twice G. This is an example of a possible measurement, with no measured Yang–Mills number. At $h=0,r=1$ the familiar $5.30624\ldots$ bound follows. For $r<1$, $h=0$ uses only the spin-two lower threshold, since all other spin constraints are then independent of their absolute mass.

**An energy bound without a supplied value of the gap.** At $h=0$, if $b<0$ and the same dispersion conditions hold, the onset $M_{J=2}$ for this probe pair must obey

$$
 M_{J=2}^2\le
 \frac{9/2+\sqrt{(9/2)^2+1369/80}}{2}\,\frac{a_0}{-b}.
$$

Apply (1) with $p=0$ at any energy below that onset and cancel $G^2$. If the onset coincides with the lower bound $G$, the same argument applies at $r=1$ with the strict window empty. This consequence uses the existence of the expansion and a positive scale, without assuming a numerical value for that scale.

## A crossing-symmetric check and its limitations

In units $G=1$ take the rational amplitude

$$
 \frac1{(1-s)(1-t)(1-u)}-1
 -\frac38\left[\frac1{1-s}+\frac1{1-t}+\frac1{1-u}-3\right].
$$

This is a partially scalar-subtracted version of the infinite spin tower discussed in [Caron-Huot–Van Duong, section 5.1](https://arxiv.org/pdf/2011.02957#page=28) and [Berman et al., section 2.2](https://arxiv.org/pdf/2412.13368#page=15). Its leading coefficients in the normalization of this example are $a_0=1/4,b=-1/8,c=1/4$, giving $D=2$ for $h=3/2$. The angular pole residue at $s=1$, in the convention $1/(1-s)$, is $4/(9-z^2)-3/8$, $z=\cos\theta$. Its scalar average is $2\log(2)/3-3/8>0$. Each even power in the remaining series has nonnegative Legendre coefficients by the Rodrigues formula and integration by parts. The spin-two coefficient is $130\log(2)/3-30$ by projecting against $5P_2(z)$. Dividing by the forward residue $1/8$ gives the actual spin-two fraction of this model below $E=2$, above the bound. This is a linear dispersion check with degenerate spins. It is not a proposed Yang–Mills spectrum.

[Chiang et al., Eqs. (5.39)–(5.40)](https://doi.org/10.1007/JHEP03(2022)063) constrain ratios of spin moments integrated over all energies. [Berman et al.](https://arxiv.org/abs/2412.13368) optimize a spin-two pole coupling with specified subsequent support. The test here instead asks for the least inclusive share of the anomaly below a chosen finite energy. The additional information comes from restricting the spin-two part of the positive measure in the crossing equation.

The next physical step is a determination of the matched $stu$ and $X^2$ terms with a joint uncertainty region. To claim a positive fraction at a chosen $E$, take a lower bound over that region and over the independently allowed $G$. No inference about the existence of the Yang–Mills mass gap follows just from writing this criterion.
