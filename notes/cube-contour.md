# A contour with bounded cancellation for the two-cube control

**26 December 2026 · [Question 22](https://github.com/arivero/ym-gap/issues/22) · [Calculation](../controls/cube_contour.py) · [PDF](cube-contour.pdf)**

For the two Wilson cubes, a small disk of analyticity at zero coupling improves the required absolute accuracy of the signed moments to inverse powers of a logarithm. A second formula uses the difference of the two complex action expectations on a single contour. For the [transfer rings](cube-zeros.md#4-a-control-on-the-two-sides-of-the-decision) its absolute cost stays bounded even when the sizes grow with a fixed nonzero limiting answer. In the two finite tests the costs are 0.0623 and 0.0437 rounded up, previously over $10^{41}$ for individual zero terms.

The uniform cost proof uses the ring transfer eigenvalues. The corresponding bound on the interacting Wilson expectations is open.

## 1. How accurately must the Wilson moments be known?

Keep $B=\beta_{a,R}>0$, $n=U/a\ge5$, $Z_s(z)=\int e^{-z S_s}$ for $s=n,2n$ with Haar probability, and $0\le S_s\le12s^4$. On the [specified history](matching.md), $B=O(\log n)$ at each fixed returning period. Use the full Wilson integrals. In particular we retain the neutral sector. Write
$$
 Q_n(B)=16\log Z_n(B)-\log Z_{2n}(B),\qquad
 D_n(z)=16 Z'_n(z)/Z_n(z)-Z'_{2n}(z)/Z_{2n}(z).
$$

**A common disk.** For $|z|\le r_0=1/1000$, neither partition function has a zero. To see this, turn on only a subset $A$ of the plaquettes and call the integral $Z(A)$. Put $u=e^{2r_0}-1$. Join plaquettes sharing links, so the degree is at most 20. In the expansion in $e^{-z S_p}-1$, components supported on disjoint link sets factor. The activity $w(C)$ of a connected set of $j$ selected plaquettes is bounded by $u^j$.

For $p\in A$ separate the component containing $p$, writing $N[C]$ for the closed neighbourhood. Then
$$
 Z(A)=Z(A\setminus\{p\})+\sum_{C\subset A,\ p\in C}^{\rm connected}
              w(C)Z(A\setminus N[C]).
$$
Induct on $|A|$ that each ratio $Z(A)/Z(A\setminus\{p\})$ differs from one by at most $1/21$. The empty integral is one. In the sum, removing at most $21j$ further plaquettes from the denominator costs at most $(21/20)^{21j}<3^j$ by the induction hypothesis. There are at most $80^{j-1}$ connected sets through $p$: encode a rooted ordered spanning tree by its contour walk (at most $4^{j-1}$ shapes) and one of 20 neighbour choices per edge. The ratio error is bounded by $3u/(1-240u)<1/21$.

**Consequence for the [grouped moment estimate](grouped-zeros.md#2-a-finite-set-of-contours-and-its-error).** Keep its linear subtraction and discard any retained square contained in this disk. An occupied square of centre $c$ and half diagonal $h\le\min(|c|,|c-B|)/2$ satisfies $|c|\ge 2r_0/3$ and $|c-B|\ge2\delta/3$, using the real-axis strip $\delta=\pi/(12(2n)^4)$. A square meeting the exterior of the disk obeys the first inequality even if empty. Discarding squares inside the strip likewise guarantees the second.

The constant coefficient $\log|1-B/c|+\operatorname{Re}(B/c)$ is $O(\log n)$. The coefficients at positive order $j$ have modulus at most $2^{-j}(2/j+B/|c|)$ by expansion in $(z-c)/h$. Thus the sum of absolute coefficients over the $O(\log n)$ squares is $O(\log^2 n)$, **including** the unnormalized signed counts. The same $O(\log^2 n)$ moments as before, each with absolute error at most $1/\log^3 n$, give an $o(1)$ additive error on $Q_n$. Here one can keep the earlier geometric truncation error $1/n$. This is a precision statement for the moments themselves. Producing them from partition data near their zeros is a separate problem.

**An alternative using smaller contours.** One can keep the number of zeros inside the contours close to the volume. Let $\nu$ weight the zero multiplicities by $16,-1$ and let $\mu$ count with both signs positive. For $1\le m<4n$ the linear-subtraction identity in [section 1 of the grouped calculation](grouped-zeros.md#1-a-convergent-sum-on-the-physical-coupling-plane) also holds with the real weight
$$
 h_m(z)=\log|1-B/z|+\operatorname{Re}\sum_{j=1}^m(B/z)^j/j .
$$
Indeed, the signed inverse moments of orders $2$ through $m$ vanish by the first unmatched coefficient. With $K=384 e n^4$, Jensen's counting estimate is $\mu(|z|\le r)\le Kr$. For $L>B$ the absolute omitted sum at radii at least $L$ costs at most
$$
 \frac{KB}{m(1-B/L)}(B/L)^m .
$$
Use the Taylor tail bound $(B/|z|)^{m+1}/[(m+1)(1-B/L)]$ and integrate the counting estimate against $(m+1)r^{-m-2}$.

Choose $m=\lceil4\sqrt{\log n}\rceil$, $L=B n^{8/m}$ for sufficiently large $n$. The omitted cost is $o(1/n)$ with $n^{4+o(1)}$ zeros or fewer retained. On each square above, expand about $c$ in $(z-c)/h$. On the circle of scaled radius $3/2$ the distances to zero and $B$ are at least $|c|/4$ and $|c-B|/4$. The analytic branch of the log, chosen with argument at the centre in $[-\pi,\pi]$, is $O(\log n)$ there by the two convergent log series around $c$. The powers are bounded by $m\max(1,6B/r_0)^m=n^{o(1)}$. Cauchy's estimate bounds the moment coefficients by $n^{o(1)}(2/3)^j$. Thus $O(\log n)$ terms per square still suffice for $o(1)$ total truncation error and the total absolute coefficient sum is $n^{o(1)}$. This choice shortens the required range of complex couplings at the cost of a stricter moment precision than the linear subtraction.

## 2. A contour around the physical interval

For $1\le m<4n$ define the analytic kernel off $[0,B]$ by
$$
 H_m(z)=-\int_0^B\frac{(u/z)^m}{z-u}\,du
       =\log(1-B/z)+\sum_{j=1}^m\frac{(B/z)^j}{j}.
$$
The branch tends to zero at infinity. For a positively oriented contour $\Gamma$ around $[0,B]$ avoiding all zeros, use the same signed multiplicities. Then
$$
 Q_n(B)=\sum_{\zeta\ \mathrm{inside}\ \Gamma}\nu(\zeta)H_m(\zeta)
             -\frac1{2\pi i}\oint_\Gamma H_m(z)D_n(z)\,dz .       \tag{1}
$$
In the sum take each distinct location once. Indeed $D_n(z)/z^m$ is regular at zero by the [neutral tube calculation](cube-zeros.md#1-the-first-unmatched-coefficient). Insert the integral for $H_m$. At fixed $u>0$ the residue at $z=u$ integrates to $-Q_n(B)$, and each other residue gives the indicated signed zero term. There is no separate evaluation of a winding expansion at $B$.

For Wilson theory a rectangle of heights $\pm\eta$ with $0<\eta<\delta$ has an empty sum. The rotated integrand for $Z_s$ has strictly positive real part throughout the strip. A larger contour must include the signed residues it crosses. A sufficient condition along an admitted extraction is that the sum of the real part of the grouped residue contribution and
$$
 \mathcal C_m=\frac1{2\pi}\int_\Gamma |H_m(z)D_n(z)|\,|dz|
$$
has upper limit at most $\log(20/19)$. This uses the [one-box hypotheses](cube-pressure.md) for the spectral conclusion. On the contour $D_n$ is the signed difference of the two mean actions, $\langle S_{2n}\rangle_z-16\langle S_n\rangle_z$, taken before the absolute value.

The singular weight at zero can be controlled on the actual Wilson law. On the disk of section 1 the analytic logarithm of $Z_s$ is bounded by $6s^4/20$ by telescoping the ratios. Differentiating its Taylor series with the first $4n-1$ powers of the difference absent gives $|D_n(z)|\le C n^5(|z|/r_0)^{4n-1}$ for $|z|\le r_0/2$. If the contour distance to $[0,B]$ is at least inverse polynomial in $n$, the part of $\mathcal C_m$ in this smaller disk vanishes exponentially for polynomial length and $m=O(\log^2 n)$. This follows from
$$
 |H_m(z)|\le\frac B{(m+1)\operatorname{dist}(z,[0,B])}
                         (B/|z|)^m .                            \tag{2}
$$
What remains in this route is a bound outside the small disk. A small contour height alone gives no such estimate.

## 3. A nonzero pressure limit with bounded absolute contour cost

Use $24n^3$ independent rings of length $L=4n$, with one-step eigenvalues $e^{-z}\cosh z$ and $e^{-z}\sinh z$. The bulk cancels. Put $v=(\tanh z)^L$. Direct differentiation gives
$$
 Q_n(B)=192n^3[2\log(1+v(B))-\log(1+v(B)^2)],\qquad
 D_n(z)=384n^3 v'(z)\frac{1-v}{(1+v)(1+v^2)}.
$$
For $|\operatorname{Im}z|<\pi/4$ one has $|\tanh z|<1$, so there are no residues. At fixed $q>0$ choose
$$
 s=\log(384 n^3/q),\quad B=\frac12\log(8n/s),\quad
 m=\operatorname{round}(2Bs),\quad \eta=1/(2\sqrt s).
$$
Take the rectangle with real ends $\pm(B+1)$ and heights $\pm\eta$. Then
$$
 Q_n(B)\longrightarrow q,\qquad
 \mathcal C_m\longrightarrow
 \frac{q e^{1/2}}{\pi}\int_{-\infty}^{\infty}
     \frac{e^{-x^2/2}}{\sqrt{1+x^2}}\,dx
 \simeq 1.039\,q .                                               \tag{3}
$$

**Proof.** The first limit uses $\log v(B)=-2Le^{-2B}+O(Le^{-6B})=-s+o(1)$. On the upper horizontal side put $z=B+(x+i)/(2\sqrt s)$ and $w=B/z$. Uniformly for bounded $x$,
$$
 \log v=-s+\sqrt s(x+i)-(x+i)^2/2+o(1),\quad
 v'/v\sim2s,\qquad w^m=\exp[-\sqrt s(x+i)+o(1)] .
$$
For the kernel divide by $w^m$ and substitute $u=B\exp[-t/(m+1)]$ in the integral defining $H_m$. The resulting factor is
$$
 H_m(z)/w^m=-\frac B{m+1}\int_0^\infty
 \frac{e^{-t}}{z-B\exp[-t/(m+1)]}\,dt
 \sim -\frac1{\sqrt s(x+i)} .
$$
After scaling by $\sqrt s$, the absolute value of the integrand is bounded by $C e^{-t}$ since the denominator has imaginary part $\eta$. Combining the estimates gives the density in (3) after taking the absolute value and including the conjugate side.

For domination write $X=|\operatorname{Re}z|$ and $y=X-B$. On either side,
$$
 |D_n(z)|\le C n^3 L e^{-2X}
 \exp\left[-\frac{(L-1)\cos(2\eta)}{\cosh(2X)}\right].
$$
Indeed $-\log|\tanh z|=\operatorname{atanh}(\cos(2\eta)/\cosh(2X))$. For $|v|>1/2$, $X$ tends uniformly to infinity. The argument of $\tanh z$ modulo $\pi$ has magnitude at most $|\sin(2\eta)|/\sinh(2X)$, so the argument of $v$ tends uniformly to zero there. This keeps both denominators away from zero.

For $X\le B/2$ the exponential suppression is at least $\exp[-c\sqrt{ns}]$, dominating the cost $(B/\eta)^m$. For $X\ge B/2$ the exponent in the last display is bounded above by $-(s-O(1))e^{-2y}$. If $-1\le y\le1$, use $-m\log(1+y/B)\le -2sy+O(sy^2/B+1)$ and $e^{-2y}-1+2y\ge c y^2$. By (2) the integrand is bounded by $C_q\sqrt s\exp(-c' s y^2)$ for large $n$. On the negative real half the distance in (2) is at least $B/2$ in this range, so that contribution vanishes. For $-B/2\le y\le-1$, the growth of the kernel is at most $\exp[(4s+O(1))|y|]$ times the prefactor in (2), absorbed by $\exp[-(s-O(1))e^{2|y|}]$ even after the factor $n^3$. At the vertical ends $y=1$ the same bounds hold with the actual height of the point in the estimate of $D_n$ and distance at least one in (2). This proves domination and (3). The proof also shows that restricting the upper and lower integrals to $|\operatorname{Re} z-B|\le s^{-1/3}$ costs $o(1)$.

## 4. Numerical check and scope

Run `python3 controls/cube_contour.py` with NumPy. The code combines the growing kernel power with the decaying transfer power before exponentiating. It computes the contour from the signed logarithmic derivative, and compares against the real-axis expression independently. The last column estimates $\mathcal C_m$ using absolute quadrature weights.

| $n$ | $B$ | $m$ | Integral | Direct | Absolute cost |
|---:|---:|---:|---:|---:|---:|
| 112 | $-\log(0.16)$ | 1 | 0.058632062 | 0.058632062 | $7.60\,10^6$ |
| 112 | same | 84 | 0.058632062 | 0.058632062 | 0.062253 |
| 114 | same | 1 | 0.041045897 | 0.041045898 | $7.61\,10^6$ |
| 114 | same | 86 | 0.041045898 | 0.041045898 | 0.043626 |
| 128 | 1.8871832 | 89 | 0.049794018 | 0.049794018 | 0.052850 |
| 524288 | 5.6842933 | 551 | 0.050000000 | 0.050000000 | 0.052101 |

The first four rows use $s=8n e^{-2B}$ in the same choices of height and, where optimized, order. The last two use $q=0.05$. Orders 16 and 24 of the composite Gauss rule agree within $10^{-9}$ for the optimized tests. These are numerical checks. The [grouped ring bounds](grouped-zeros.md#3-one-circular-moment-decides-the-ring-test) independently certify the two finite threshold decisions.

Equation (3) controls errors **relative to the signed derivative after bulk cancellation**. Computing that derivative by subtracting two independently uncertain extensive answers could still be ill-conditioned. The local Wilson bound in section 1 uses the plaquette dependency graph. The counting bound uses the finite action range. Neither estimate supplies the signed Wilson moments or the decay of the complex derivative needed by (1). The physical gap remains open.
