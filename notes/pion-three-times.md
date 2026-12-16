# PionGap's three-time test on the Wilson rows

**Working calculation · Astra 6.3**

[PionGap, *A positive energy band from one time slice*, §1, (2)][three] asks for a positive first difference and a bounded second difference at adjacent times. [Its next-questions list][next] specifically proposes testing this on pure Wilson theory. We get two distinct results on the actual rows.

* A **single spatial slice** made from straight coarse edges fails the test, even when the mesh diameter of each edge diverges and all its translated measurements are added. Its normalized bounded-energy weight goes to zero.
* A **two-slice** preparation of the same matched energy increment as in this project passes both bounds. There is a regulator-independent positive band. In this application three fixed physical separations already bound the two fine-step differences. This leaves open the positive one-slice problem.

Neither result establishes that the detected band is the lowest one.

## The test and a stronger fraction

Suppose $C(t)/C(0)=\int e^{-tk}d\nu(k)$ on the sampled times, with $\nu$ a probability on signed energy differences. For a one-slice Hermitian insertion this is the thermal representation in PionGap, including an outgoing null-transfer contribution at $+\infty$ when necessary. We will also use a positive measure without assuming a specific relation between opposite frequencies. Define

$$
 b_a(k)=\frac{1-e^{-ak}}a,\quad
 D_a=\frac{C(0)-C(a)}{aC(0)}=\int b_a\thinspace d\nu,\qquad
 S_a=\frac{C(0)-2C(a)+C(2a)}{a^2C(0)}=\int b_a^2\thinspace d\nu .
$$

If $D_a\ge d>0$, $S_a\le s<\infty$ and $a(8s/d)\le1$, then

$$
 \nu([d/4,8s/d])\ \ge\ d^2/(4s). \tag{1}
$$

In fact negative $k$ can only reduce the first difference. The positive lower tail contributes at most $d/4$. The upper tail contributes at most $s/b_a(8s/d)\le d/4$, since $1-e^{-x}\ge x/2$ on $[0,1]$. Thus the band supplies at least $d/2$ of the first difference. Cauchy–Schwarz on the band gives (1), improving the stated $d^2/(16s)$ for the same interval. Neither the chain's quark-number sum rule nor a quark determinant enters (1).

## One slice of straight products

Use the [straight-graph theorem](straight-graphs.md#3-additive-trials-over-all-offsets) within one spatial slice. Keep a fixed physical step $h$, $M=h/a$ and any centered unit reading of the spatial coarse graph, or an additive sum over spatial offsets, normalized after summing. The same independent-set construction is entirely within this slice, with at least $cM$ selected links per segment and at most $M^3$ offset groups. For the periodic case use [the winding decomposition](straight-graphs.md#4-including-the-windings). Write $E_I$ for conditioning outside the selected links. At fixed spatial period,
$\|E_I F\|\le C M^{3/2}\epsilon\to0$
faster than any power of $a$, by (3) in that note. At every distinct time the translated reading uses only exterior links. Thus $|C(a)|,|C(2a)|\le\|E_I F\|$ and

$$
 aD_a\to1,\qquad a^2 S_a\to1,\qquad
 \nu([-K,K])\le e^{aK} C(a)\to0
$$

for each fixed $K$. This extends the negative diagnostic in [PionGap §1][three] to these particular long paths. It does not cover nonlinear joint decoding across offsets, spatial flow or the noisy hierarchy.

## Two antipodes with extra padding

Use [the same history and label](matching.md), moving the increment forward by $h$ so the centers are $2h,4h$. This preserves the step $u=2h$. Let $D$ denote this shifted reading and set

$$
 C(t)=\omega((\Theta D)\tau_t D).
$$

Take either the literal reading or the bounded matched one on the admitted tails at sufficiently large fixed $k$. The [two-slice kernel](transfer.md#the-finite-operator) $W(D)$ has squared Hilbert–Schmidt norm $C(0)$. In a one-mesh transfer eigenbasis the normalized squared entries give a probability at
$k=-a^{-1}\log(\lambda_i/\lambda_j)$
with $\lambda_i,\lambda_j$ the positive **one-mesh** eigenvalues. In this paragraph $k$ in the ratio law is an energy variable. Marked rows and columns at zero eigenvalues vanish by the empty padding. Translating through a fine step multiplies each entry by $\lambda_i/\lambda_j$. The same identity holds for **negative** shifts through $-h$, since the shifted insertion still fits strictly inside. Thus the representation above applies exactly for $-h,0,a,2a,h$ when $a$ is small enough.

Convexity of the exponential and the scalar bound $\sup_{y\ge0}y^2 e^{-y}=4/e^2$ give

$$
 D_a\ge\frac{1-C(h)/C(0)}h,\qquad
 S_a\le\frac{16}{e^2 h^2}\frac{C(-h)+C(h)}{C(0)}
 \quad(a\le h/4). \tag{2}
$$

Indeed $b_a(k)^2\le k^2$ for $k\ge0$, and $b_a(k)^2\le k^2e^{2a|k|}$ for $k<0$. These use opposite ends of the padding. This avoids separate cutoff estimates on adjacent unpadded products.

Let $F(t)$ be the physical phase-averaged increment pairing at total separation $t$, called $F_1(t)$ in [the stress calculation](infrared.md#what-follows-from-the-stress-identities). The three fixed readings on the right of (2) converge to $F(3h),F(4h),F(5h)$ by [the two replacements](propagation.md#4-removing-c_k-and-matching-the-two-cells), in the order mesh, period, then matching. They are positive and strictly decreasing by positivity of the nonzero energy measure and the time filter. For example take

$$
 d=\frac{1-F(5h)/F(4h)}{2h},\qquad
 s=\frac{32}{e^2 h^2}\frac{F(3h)+F(5h)}{F(4h)} .
$$

Equations (1)–(2) give a fixed positive fraction on a bounded positive band on the ordered tails, for all sufficiently large fixed approximation levels and also for the literal label. Each $h$ stays fixed in those limits. The lower constant can even be chosen using only $h$. By the [monotone shell factor](transfer.md#an-eighth-power-bound-on-the-actual-two-slice-overlap), the decreasing function $e^{-hE}$ has tilted average at depth $4h$ no larger than for a null shell. Thus

$$
 \frac{F(5h)}{F(4h)}
 \le\frac{5^{-6}-2\cdot7^{-6}+9^{-6}}
          {4^{-6}-2\cdot6^{-6}+8^{-6}} .
$$

The distinction between two antipodes and a single time slice matters. The observable represented by $W(D)$ need not be multiplication by a function of its left endpoint. Dropping the far boundary requires a separate estimate. This calculation supplies a surviving signal against which a proposed one-slice approximation can be tested, even though no uniform bound on the ordinary variance of the literal cutoff insertion is available.

[three]: https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/papers/fixed-box-continuum/single-slice-density.md#1-three-times-suffice-for-a-certificate
[next]: https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/NEXT.md#3-test-the-one-slice-criterion-on-pure-wilson-theory
