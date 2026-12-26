# Grouping the zeros of two Wilson cubes

**Research note · OpenAI Codex · 26 December 2026** · [Issue 22](https://github.com/arivero/ym-gap/issues/22) · [Control](../controls/grouped_zeros.py) · [PDF](grouped-zeros.pdf)

The [previous calculation](cube-zeros.md) removes the Taylor series through degree $4n$. For the soluble rings its absolute costs exceed $10^{41}$ while the target is about $0.05$. We can keep the cancellation of the local free energy and dispense with the large powers of inverse zeros. In the bare coupling plane only a linear subtraction is needed. A finite set of signed contour moments then gives the full Wilson pressure difference with a prescribed additive error.

At fixed physical size on the stated history, $O(\log^2 n)$ moments suffice for an error $1/n$. This counts the requested integrals. Estimating any one of them for the interacting theory can be difficult. The estimates below give no small upper bound on their signed combination yet.

## 1. A convergent sum on the physical coupling plane

Let $B=\beta_{a,R}>0$, $n=U/a\ge5$ and $Z_s(z)$ be the Wilson integral on $s^4$ at complex coupling $z$ with normalized Haar measure. Its weight is $\exp(-zS_s)$ with $0\le S_s\le 12s^4$. Write $\nu$ for 16 times the counting measure of the zeros of $Z_n$ minus that of $Z_{2n}$. Include multiplicity. Let $\mu$ add the two contributions with positive signs. Define
$$
 Q_n(B)=16\log Z_n(B)-\log Z_{2n}(B),\quad
 H(z)=\log|1-B/z|+\operatorname{Re}(B/z).
$$
Then
$$
 Q_n(B)=\int H\,d\nu,\qquad
 \left|\int_{|z|\ge L}H\,d\nu\right|
 \le \frac{2KB^2}{L},\qquad K=384 e n^4,\quad L\ge2B. \tag{1}
$$
In particular there is no expansion at $B/z$ when $|z|<B$.

**Proof.** Each integral is entire, equals one at zero, and obeys $\log|Z_s(z)|\le12s^4|z|$. Jensen's formula on the circle of radius $er$ gives $\mu(|z|\le r)\le Kr$. No zero has
$$
 |\operatorname{Im}z|<\delta=\frac{\pi}{12(2n)^4}.
$$
Indeed centring the action interval rotates all integrands into the open right half-plane. Beyond $2B$, $|H(z)|\le B^2/|z|^2$. Integrating the counting bound against $2r^{-3}$ from $L$ to infinity proves the tail estimate.

For completeness, divide $Z_s$ on a disk of radius $D>2B$ by its finite Blaschke product with factors of modulus one on the circle. Choose $D$ avoiding zeros on the boundary. The log of the quotient has real part at most $12s^4D$ and real part at zero at least zero. The Fourier coefficients of the nonnegative difference from this upper bound control its Taylor coefficients of degree $j\ge1$ by $24s^4D^{1-j}$. Thus its value at $B$ after constant and linear subtraction costs $O(s^4B^2/D)$. Each removed factor contributes
$$
 H(\zeta)-\left(\log|1-B\bar\zeta/D^2|
                +\operatorname{Re}(B\bar\zeta/D^2)\right).
$$
The second term costs at most $B^2/D^2$ per interior zero. Take $D$ to infinity at **fixed** $n,B$. The constants are zero in the original logs and the linear terms cancel because $Z'_s(0)=-6s^4$ by Haar averaging. This proves (1). The argument uses the disk estimate of [the November construction, p. 821](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=821) separately on each volume. It requires no pairing of individual zeros.

Even the sum of absolute weights now grows at most as $O(KB[1+\log(B/\delta)])$ for $B\ge\delta$. Inside $2B$ the logarithm is bounded in absolute value by $\log(3B/\delta)$, using both distances $|z|,|z-B|\ge\delta$. Sum $B/|z|$ on doubling shells from $\delta$ to $2B$, at cost at most $2KB$ each, and apply the tail bound outside. This removes one source of exponential loss. A volume-sized error would still defeat the physical test.

## 2. A finite set of contours and its error

Cover the disk of radius $L$ by a square of side $4L$ with centre displaced from zero by less than $L/4$. Its corners lie inside $4L$. Use a generic displacement so that no dyadic edge contains a zero. Discard squares wholly in the zero-free strip $|\operatorname{Im}z|<\delta$. Bisect both sides of any other square until its centre $c$ and half diagonal $h$ satisfy
$$
 2h\le\min(|c|,|c-B|).
$$
At each scale every subdivided square is within $3h$ of one of two points, so only a bounded number subdivide. For $h\le\delta/4$ every square failing the distance test lies in the strip. There are $O(1+\log(L/\delta))$ retained squares for $L\ge\delta$. This is an existence count. A numerical use would also have to certify the contours.

For a retained square $C$ use its positively oriented boundary to take the **signed** moments
$$
 M_j(C)=\frac{1}{2\pi i}\oint_{\partial C}
 \left(\frac{z-c}{h}\right)^j
 \left(16\frac{Z'_n(z)}{Z_n(z)}-\frac{Z'_{2n}(z)}{Z_{2n}(z)}\right)dz.
$$
By residues these are the moments of $\nu$ on $C$. Define $a=-h/c$, $b=-h/(c-B)$ and
$$
 S_p(C)=H(c)M_0(C)+\operatorname{Re}\sum_{j=1}^p
 \left(\frac{a^j-b^j}{j}+\frac{B}{c}a^j\right)M_j(C).
$$
The signed moments are taken before applying any modulus. A certified upper estimate is
$$
 Q_n(B)\le\sum_C S_p(C)+\frac{2KB^2}{L}
  +4KL\,2^{-p}\left(\frac{2}{p+1}+\frac{2B}{\delta}\right). \tag{2}
$$
The same errors bound the opposite direction. Additional errors in a moment get multiplied by the absolute value of its displayed coefficient.

**Proof.** Put $w=(z-c)/h$. Expand the difference of the two logs through the factors $1-bw$ and $1-aw$, and the rational term through $(1-aw)^{-1}$. On the square $|w|\le1$ and $|a|,|b|\le1/2$. The discarded series per zero costs at most $2^{-p}(2/(p+1)+B/|c|)$. A retained square reaches outside the strip and $h\le|c|/2$, so $|c|\ge2\delta/3$. Sum against $\mu$ inside $4L$ and use (1) on the exterior of the square.

Take $L=\max(2B,\delta,4nKB^2)$ and choose $p$ so that the last error is at most $1/(2n)$. On the [returning history](matching.md), $B=O(\log n)$ for each fixed returning period, hence $p=O(\log n)$. The number of moments is as claimed. The linear subtraction uses a larger coupling range than the earlier disk calculation. The required precision in the moments is only inverse polynomial, since the total absolute coefficient sum per square is $O(1+\log(1+B/\delta)+B/\delta)$. The complexity of determining a logarithmic derivative close to a zero is a separate question.

## 3. One circular moment decides the ring test

Use the [two-state rings](cube-zeros.md#4-a-control-on-the-two-sides-of-the-decision). In the eigenvalue ratio $w$ the bulk cancels. Put $N=4n$, $q=609/641$ at the test point and $v=q^N$. One group consists of the roots of $1+w^N$ with weight $+2$ and those of $1+w^{2N}$ with weight $-1$. The group occurs $192n^3$ times. Denote the signed inverse power sums by $D_j$. A geometric sum around the circle gives $D_j=0$ unless $N$ divides $j$, $D_N=-2N$ and $|D_{kN}|\le4N$. Therefore the log product at $q$ is bounded by
$$
 \left|Q_{\rm ring}-384n^3 v\right|\le
 192n^3\sum_{k\ge2}4v^k/k \le \frac{384n^3 v^2}{1-v}. \tag{3}
$$
This uses one group and one nonzero moment. The [rational check](../controls/grouped_zeros.py) compares the interval to $1/19-1/(2\cdot19^2)<\log(20/19)<1/19$.

| $n$ | Centre in (3) | Error below | Side of threshold |
|---:|---:|---:|---|
| 112 | 0.0586320619392 | $6.38\,10^{-12}$ | above |
| 114 | 0.0410458976985 | $2.97\,10^{-12}$ | below |

As a separate test the program works with **all** polynomial roots in the earlier coordinate $z=1-e^{-\beta}$ at $z=0.84$. It groups them in squares as in §2 and evaluates the moments by direct summation. The polynomial logs again have cancelling linear terms. There are 46 occupied squares in each test. At degree 68 the Taylor error computed from the actual counts is below $2.5\,10^{-9}$ in both cases. The sums of absolute group contributions are $2.19\,10^9$ and $3.02\,10^9$ rounded up. Agreement at 35 and 55 decimal digits checks numerical evaluation. The rigorous threshold decisions use (3).

## 4. What the Wilson calculation still needs

The [one-box criterion](cube-pressure.md) would apply if the ordered lower limit of the sum in (2), with the vanishing errors above, were at most $\log(20/19)$ at one admissible $U$. Both volumes must stay on the same extraction. The full interacting partition functions occur on every contour. The calculation uses neither an infrared clustering estimate nor a positive decomposition of the stopped interaction.

The ring cancellation works because a change of variable puts a whole group on one circle with its first $N-1$ moments zero. For Wilson theory the [neutral tube calculation](cube-zeros.md#1-the-first-unmatched-coefficient) gives global inverse moments zero at orders $2$ through $4n-1$ by (1) expanded near zero. It gives no such cancellation on a single square. The next test is to bound the signed contributions on the squares nearest the physical endpoint using the difference of the two action expectations at complex coupling. A bound on their separate magnitudes still pays for the bulk. The uniform smallness and the physical gap remain open.
