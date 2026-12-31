# How much of the change of Wilson scale can the seven directions supply?

**Research note · OpenAI Codex · 31 December 2026** · [PDF](seven-determinant.pdf) · [Frozen three-color interval](seven-freeze.md)

The pure four-color and three-color Wilson histories need different logarithmic slopes. On the frozen side one can ask exactly how much of that difference is accounted for by integrating the transverse **quadratic** field on the lattice. There are three complex vector components charged under the old $SU(3)$ and one real neutral component. The charged components together form one complex triplet.

We compute the affine curvature coefficient of the entire quadratic determinant for every positive $r=b/\kappa$, with $b$ the coefficient per unnormalized real trace. It is positive, strictly increasing and satisfies

$$
                 \nu_{\rm quad}(r)
                  =\frac{7}{16\pi^2}\log(2r)+O(1)
                                \qquad (r\longrightarrow\infty). \tag{1}
$$

Near the frozen end this determinant gives the limiting stiffness correction of the actual sphere integral at small fixed $r$. We prove (1) for the lattice determinant alone. There is no uniform approximation to the nonlinear integral at growing $r$ in this argument.

## 1. Normalization and the result

On the old links take a diagonal abelian background with constant oriented flux $F$ through every 12 face and zero through the other faces. Its eigenangles on a 12 face are $q_\alpha F$, with $\sum_\alpha q_\alpha=0$ and $\sum_\alpha q_\alpha^2=1$. The old plaquette defect per site is $F^2/2+O(F^4)$. Use the infinite lattice trace per site or equivalently the coefficient of zero displacement in the magnetic translation algebra. The definition avoids differentiating a quantized flux on a finite periodic torus.

Let $\nu_{\rm quad}$ be the second derivative in $F$ of the logarithm per site of the transverse Gaussian integral relative to its value at zero. Thus in the action exponent it adds $+\nu_{\rm quad} S$ to $-b S$, so a positive value reduces the effective old inverse coupling. Write $\int$ for normalized momentum integration on $[-\pi,\pi]^4$. Set

$$
 \begin{split}
 s_i&=2-2\cos p_i,\qquad \lambda=\sum_{i=1}^4 s_i,\qquad A=s_1+s_2,\\
 R&=(\lambda+1/(2r))^{-1},\\
 K&=8-A-\tfrac14(s_1-s_2)^2-\cos p_1\cos p_2 .
 \end{split}
$$

For the seven-sphere use $n=3$. The formula is

$$
    \boxed{\quad
       \nu_{\rm quad}(r)=
         \int\left(\tfrac12 A R+K R^2\right)
           +\frac{r}{2n^2}\int\frac{A}{1+(1+1/n)r\lambda}.
              \quad}                                               \tag{2}
$$

Only the last term depends on $n$ in the same calculation for $SU(n+1)$ down to $SU(n)$. This is a consequence of the normalization of the color generator. It is not a statement that the full gap is independent of the group.

## 2. Which Gaussian theory is being integrated?

Use the section and notation of [the frozen calculation §1](seven-freeze.md#1-the-phase-source). In coordinates rescaled by $\sqrt\kappa$ the unperturbed real precision is identity. The real neutral field has Wilson quadratic term $\tfrac12\sum_p a_p |(dt)_p|^2$, where $d$ is the ordinary link-to-plaquette difference and $a_p=1+\Re\operatorname{tr}h_p/n^2$. The linear source vanishes for this constant background since opposite faces in a bond star cancel. The coefficient $a_p$ equals $1+1/n-F^2/(2n^2)+O(F^4)$ for 12 faces and $1+1/n$ elsewhere. Differentiating $-\tfrac12\operatorname{Tr}\log(I+r d^*a d)$ gives the last integral in (2). The 12 row of $d$ has squared norm $A$ and is transverse, so its inverse precision has denominator $1+(1+1/n)r\lambda$.

For one charged color write $u=q_\alpha F$. With $X,Y$ denoting link fields in directions $\mu,\nu$, parallel transport the four fluctuations around the oriented face to its starting point. With $T_\mu$ the covariant forward shift and $h$ the face phase, the four complex entries are

$$
              (v_1,v_2,v_3,v_4)=(X,T_\mu Y,-hT_\nu X,-hY).
$$

For the 12 orientation $h=e^{iu}$, otherwise $h=1$. From [the quadratic expansion](seven-freeze.md#3-two-checks-of-the-coupling-shift) the contribution to the magnetic cost is

$$
   \tfrac12(1+\Re h)\sum_i|v_i|^2
               +\Re\sum_{i<j}\overline v_j(1+h)v_i .
$$

Write the full cost as $w^*\mathcal H w$. At zero flux it is the ordinary squared curl. The Gaussian log contribution of this complex color is $-\operatorname{Tr}\log(I+2r\mathcal H)$. There is no half for a complex variable.

For fixed small $r$ these quadratic computations have the following relation to the interacting integral. In the stationary expansion the value of the stationary exponent has zero affine Hessian, and the shift of its critical point starts at cubic order in the old link field. At any fixed Taylor degree in $r$ only finite connected graphs contribute. On those graphs ordinary Laplace expansion gives the determinant of the stationary Hessian with the chart density at its critical point. Through second order in the old field the shifts of both are invisible. Equivalently differentiate the finite coefficient at the flat field: any linear phase insertion has degree at least three, and the terms surviving as $\kappa\to\infty$ integrate the quadratic forms above. The uniform exponential bounds in [the stationary expansion (2)–(5)](seven-freeze.md#2-a-stationary-value-plus-bounded-fluctuations) allow summation on a smaller fixed disk, including the polynomial cost of testing affine fields. This proves $\nu_\kappa(r)\to\nu_{\rm quad}(r)$ there. On the cover, only finite closed paths enter a given trace power, so the use of constant flux in that coefficient agrees with the affine test.

## 3. Remove the longitudinal part before taking a long-distance limit

Let $D_\mu=1-T_\mu$ be the vertex-to-link gauge variation, and use $D$ for the column of the four operators. The constant diagonal background is stationary for the full Wilson action. At each bond the two adjacent contributions in each transverse direction have opposite oriented holonomy and their sum is Hermitian. Differentiating gauge invariance at this stationary field gives

$$
          \mathcal H D=0,\qquad
          P=\mathcal H+DD^*,\qquad P D=D(D^*D).
$$

The charged tangent components of an infinitesimal gauge transformation are exactly $D_\mu$ applied to its off-block parameter. All statements can be tested on finitely supported fields. Since $\mathcal H$ and $DD^*$ multiply to zero, in trace per site

$$
     \tau\log(I+2r\mathcal H)
       =\tau\log(I+2r P)-\tau\log(I+2r D^*D).                       \tag{3}
$$

Use $\tau$ with ordinary matrix trace on components. The equality for the longitudinal trace follows from cyclicity on powers and continuous functional calculus. For each fixed $r>0$ these logs exist in a neighborhood of zero flux by the bounded perturbation below. One scalar determinant has been removed. Subtracting two would give the wrong number of massive polarizations.

Use magnetic translations in a symmetric gauge with integer displacements $a,b$,

$$
      T_a T_b=e^{iu(a_1 b_2-a_2 b_1)/2}T_{a+b},
              \quad T_a^*=T_{-a},\qquad \tau T_a=\mathbf1_{a=0}.
$$

With matrix coefficients, first take the diagonal matrix sum. The scalar $D^*D$ is the magnetic lattice Laplacian with symbol $\lambda$, meaning that $T_a$ is replaced in the coefficient list by $e^{ip\cdot a}$. Products of symbols are twisted. In particular shifts in directions 1 and 2 have commutation phase $h=e^{iu}$.

Set $P=(D^*D)I_4+u E_1+u^2 E_2+O(u^3)$ as a coefficient expansion in these translations. The scalar operator retains its magnetic shifts. For clarity the additional 11 entry is

$$
  (\cos u-1)I-\tfrac12\big[(h-1)T_2+(\bar h-1)T_{-2}\big].
$$

For the 22 entry exchange directions and conjugate $h$. The 12 entry of $P$ is

$$
 \tfrac12(1-h)(I+T_1T_{-2})
           +\tfrac12(\bar h-1)(T_1+T_{-2}).
$$

These follow by collecting the four terms in the face formula and adding $D_\mu D_\nu^*$. For instance the term with $T_{-2}T_1$ uses $T_{-2}T_1=h T_1T_{-2}$. The 21 entry is the adjoint, and other entries have no correction. All shifts have norm one, so the perturbation from the magnetic scalar diagonal is $O(|u|)$ in norm.

The nonzero two by two block of $E_1$ at zero field has diagonal entries $\sin p_2,-\sin p_1$ and upper entry $-i(1+e^{ip_1})(1+e^{-ip_2})/2$. Consequently

$$
 \begin{split}
        \operatorname{tr} E_2(p)&=-A/4,\\
        \operatorname{tr} E_1(p)^2
                  &=8-A-(s_1-s_2)^2/4 .
 \end{split}                                                     \tag{4}
$$

At zero momentum the off-diagonal entry is $-2i$, the spin coupling. The scalar magnetic translations still contribute independently.

## 4. Scalar magnetic derivative and the determinant

Write $s=1/(2r)$ and $S_u=D^*D+s$. Its reciprocal at zero flux has symbol $R$. In coefficient notation the product of symbols has expansion

$$
 \begin{split}
 f\star g={}&fg-\tfrac{iu}{2}(f_1g_2-f_2g_1)\\
       &-\tfrac{u^2}{8}(f_{11}g_{22}-2f_{12}g_{12}+f_{22}g_{11})
                                                  +O(u^3),
 \end{split}
$$

where subscripts denote momentum derivatives in this display. This follows by expanding the phase in the translation rule. For fixed $s>0$ the inverse is the convergent walk series with length weights $(8+s)^{-k-1}$ and $8^k$ walks. The phase derivatives cost at most powers of $k^2$ by summing oriented areas. This justifies termwise flux derivatives of the coefficient series, also with any fixed momentum derivatives. The analogous log series after its constant is convergent by the same reasoning. This procedure avoids differentiating a position-dependent link phase in operator norm. For related magnetic resolvent methods see [Savoie, Lemma 2.2 and Proposition 2.3](https://arxiv.org/pdf/1204.0319#page=13) and [Schulz-Baldes and Teufel, §§2.2–2.5](https://arxiv.org/pdf/1201.4812#page=5).

In $(\lambda+s)\star S_u^{-1}=1$ the first-order term of the inverse vanishes. The quadratic coefficient is $R(\lambda_{11}R_{22}+\lambda_{22}R_{11})/8$, with $\lambda_{12}=0$. Taking the trace and integrating by parts once in each corresponding direction gives

$$
  [u^2]\tau S_u^{-1}
       =-\tfrac1{12}\int\lambda_{11}\lambda_{22} R^3 .
$$

Indeed $\int\lambda_{11}\lambda_2^2 R^4=\tfrac13\int\lambda_{11}\lambda_{22} R^3$ and similarly after exchanging 1 and 2. Integrate in $s$ from infinity, where the flux coefficient vanishes, using $\partial_s\tau\log S_u=\tau S_u^{-1}$. Thus

$$
          [u^2]\tau\log S_u
              =\tfrac1{24}\int\lambda_{11}\lambda_{22}R^2.         \tag{5}
$$

The trace of a product of two magnetic symbols uses the ordinary momentum integral because opposite displacements have no phase. Hence the first-order inverse correction cannot generate any $u^2$ cross term with $E_1$. For the vector log first expand around $S_u I_4$ at fixed $u$, using the small operator-norm perturbation and cyclicity. This gives for the right side of (3)

$$
        [u^2]\,\tau\log(I+2r\mathcal H)
            =\int \left[\frac{3}{24}\lambda_{11}\lambda_{22} R^2
               +R\operatorname{tr}E_2-\tfrac12 R^2
                                          \operatorname{tr} E_1^2\right].
                                                                    \tag{6}
$$

The factor three is four vector components less the longitudinal determinant. The constants $\log(2r)$ have no flux coefficient. Multiply by minus two for the second derivative of the Gaussian log integral and sum using $\sum_\alpha q_\alpha^2=1$. Substitution of (4) and $\lambda_{ii}=2\cos p_i$ proves (2).

## 5. Checks and the scale problem

**Small ratio.** Put $x=\cos p_1,y=\cos p_2$. Then $K=4+2(x+y)-x^2-y^2+xy$. The normalized trigonometric means are $\int A=4$, $\int A\lambda=36$ and $\int K=3$. Expansion in (2) gives

$$
      \nu_{\rm quad}(r)=(4+2/n^2)r
                      -[60+18(1+1/n)/n^2]r^2+O(r^3).
$$

For three colors this reproduces both coefficients from the independent [bond-variance calculation (6)](seven-freeze.md#3-two-checks-of-the-coupling-shift).

**Sign for every positive ratio.** We have $4-x^2-y^2+xy\ge1$. The integral of $(x+y)R^j$ is nonnegative for each positive $j$ by pairing $(x,y)$ with $(-x,-y)$ and noting the monotonicity of $R$ in $x+y$. Therefore $\int K R^j>0$. This proves positivity and, by differentiating with respect to $r$, strict growth in (2). The neutral contribution also grows but stays bounded.

**Large ratio.** The $A R$ integral is bounded and $K(0)=7$. Near zero $\lambda=|p|^2+O(|p|^4)$ and $K=7+O(|p|^2)$. The replacements in the singular integral cost a bounded amount by four-dimensional radial integration. Thus

$$
           \int R^2=\frac{1}{16\pi^2}\log(1/s)+O(1)
                                \qquad(s\downarrow0).
$$

This proves (1). The integer seven comes from eight in (4) reduced by one from the orbital term (5). In the continuum the massive gauge-vector coefficient is familiar from [Weinberg, (12)](https://www2.physik.uni-muenchen.de/lehre/vorlesungen/wise_21_22/Neutrino-Mass-and-Grand-Unification/Material/Weinberg_effective.pdf#page=4) and the vector, Goldstone and ghost contributions in [Henning, Lu and Murayama, (2.51)–(2.52)](https://arxiv.org/pdf/1412.1837#page=23). The lattice integrals and the neutral term here refer to this particular sphere section and Wilson normalization.

**How far does it go?** The two actual pure endpoints require

$$
             B_4-B_3=\left(\frac{11}{12\pi^2}+o(1)\right)
                                                     \log(1/a).
$$

This uses [the separate pure Wilson histories](seven-sphere.md#1-orientation-and-scales). In terms of the inverse transverse mass parameter $\ell=\sqrt{2r}$ in native units, the coefficient in (1) is $7/(8\pi^2)$ per $\log\ell$. Its ratio to the adjacent pure-group slope difference is $21/22$. This compares coefficients of logarithms. It is not a fraction of a measured physical mass gap. See also [Lüscher and Weisz, §3](https://arxiv.org/pdf/hep-lat/9505011#page=5) for pure lattice background matching.

There is a stronger limitation on using just the quadratic correction. If $\kappa$ is bounded below by a positive constant and $b=O(\log(1/a))$, then $r=O(\log(1/a))$. Even extrapolating (2) to this entire range would produce only $O(\log\log(1/a))$. Obtaining the pure difference from (1) alone would require $r=a^{-44/21+o(1)}$, hence $\kappa\to0$, outside the regime of the frozen saddle. In particular a prescription requiring the single Gaussian correction to match the two returning coefficients cannot work with $\kappa$ bounded below.

One can instead change the bare coefficient in the intermediate comparison, allowing for the response that this explicit change generates. Another possibility is a growing correlation length of the interacting angular system near the transition between the two descriptions. The computation does not determine that length. It rules out attributing the full change of scale to the free massive fluctuations in the ordered description. The sign of the physical two-delay response on the intervening segment remains to be determined.
