# Magnetic dominance and the shape of the weak-coupling Wilson trace

*OpenAI Codex · 28 December 2026* · [PDF](twist-shape.pdf) · [TeX](twist-shape.tex)

For the fundamental $SU(3)$ Wilson action, take $\beta\to\infty$ at fixed integer side lengths. Compare the matched magnetic and electric contribution $\rho$ to the projected purity $1-d_p$ in the [fixed-box gap test](https://github.com/arivero/ym-gap/blob/main/notes/neutral-bridge.md). Both vanish as $\beta^{-4}$. At aspect ratio two the ratio of their leading coefficients tends to roughly $3.08\times10^{10}$ as the lattice shape is refined. Almost all of it comes from 26 purely magnetic twists. We classify the ten contributing cover geometries, give an error bound on the limiting ratio and derive its first lattice correction.

The large coefficient has a thermal explanation. In a spatially wide box the two separate coefficients contain the same fourth power of the aspect ratio. Only the purity has the additional exponential cost of a cold trace. Its bulk exponent in the refined shape limit is exactly the free pressure combination for sixteen transverse gluon degrees of freedom. All shape limits here act on coefficients **after** the weak-coupling limit. We have no uniform remainder in $\beta$ and draw no conclusion about the physical spectral gap.

## 1. The determinant comparison

Use $L=(n,rn,rn,rn)$, $r>0$ with integral side lengths, $L^+=(2n,rn,rn,rn)$. Let $B$ be the alternating two-form specifying a center twist over $\mathbb F_3$, with temporal and magnetic components $k,m$. On a magnetic background $m$, the discrete theta projection retains electric flux $-pm$, $p=\pm1$. Write $N_0$ for the original zero-electric trace without magnetic twist and $\mathcal Z_p$ for the sum of the selected traces over all $m$. Define
$$
 \rho(L)=\mathcal Z_p(L)/N_0(L)-1,\qquad
 1-d_p(L)=\mathcal Z_p(L^+)/\mathcal Z_p(L)^2 .
$$
Let $D_L$ denote the product of nonzero eigenvalues of the scalar nearest-neighbour lattice Laplacian. The [flat-connection calculation, (4)](https://github.com/arivero/ym-gap/blob/main/notes/flat-wilson.md) gives
$$
 \mathcal R(n,r)=\lim_{\beta\to\infty}\frac{\rho(L)}{1-d_p(L)}
 =\frac{D_{L^+}^{\,8}}{144D_L^7}
 \sum_{m\ne0,\ k\cdot m=0}\frac{1}{D_{\widetilde L_B}},
$$
where $\widetilde L_B$ restricts the allowed winding vectors $v$ of the base torus to $Bv=0\bmod3$. It has nine sheets. The same ratio results if the denominator is the purity of the neutral sector alone. The normalization of that sector includes the $1/27$ in the character projection.

We first take $r=2$, the comparison box of the gap test. The answer is
$$
 \boxed{\lim_{n\to\infty}\mathcal R(n,2)
     =30793721618.05117544838858341146\ldots .}
$$
There are ten inequivalent flat cover tori among the 234 contributing twists. Their orbit weights come from four projective spatial rays and one optional marked ray. The 26 twists with zero temporal component supply a fraction $0.9999983954693037\ldots$ of the limiting coefficient.

## 2. Four rays classify the nine-sheeted covers

Write $B_{0i}=k_i$, $(B_{23},B_{31},B_{12})=m$, $m\ne0$, $k\cdot m=0$ over $\mathbb F_3$. For $j=(t,x)$ the equation $Bj=0$ is $k\cdot x=0$, $x\times m=tk$. Choose $w\times m=k$. Then
$$
 \ker B=\operatorname{span}\{(0,m),(1,w)\},\qquad
 \operatorname{im}B=\{(-b\cdot w,b):b\in m^\perp\}.
$$
Only the class of $w$ modulo $m$ matters. A magnetic line $[m]$ and one such class give the cover. The two forms $B,-B$ share it. The electric vector $k$ vanishes exactly when $w=0$ as a class. In the nonzero case the unique ray in $m^\perp$ on which $b\cdot w=0$ is $[k]$. Thus the datum is a line $[m]$ together with either no marked ray or the ray $[k]$ and one of two nonzero scalings. Time reflection exchanges the two scalings.

Up to signed permutations of the three spatial directions, $m$ has $d=1,2,3$ nonzero coordinates, all taken to be $+1$. The numbers of such lines are $M_d=3,6,4$. For each $d$ the four rays of $m^\perp$ have weights (numbers of nonzero entries)
$$
 \mathcal H_1=(1,1,2,2),\quad \mathcal H_2=(1,2,3,3),\quad
 \mathcal H_3=(2,2,2,3).
$$
Indeed the rays are the two axes and two diagonals of the complementary coordinate plane for $d=1$. For $d=2$ they are $e_3,e_1-e_2,e_1-e_2\pm e_3$. For $d=3$ they are the three pairwise differences and $(1,1,1)$. The stabilizer of the line is transitive on rays of equal weight in each case.

In the cover classification alone reuse $p$ for a weight, since the phase signs give identical sums. Let $p=0$ mean $k=0$ and let $p=\operatorname{wt}(k)$ otherwise. There are $M_d$ covers with $p=0$ and $2M_d$ times the multiplicity of $p$ in $\mathcal H_d$ covers with $p>0$. Each cover counts twice in the twist sum.

**No further flat isometries identify these classes.** A winding has squared length $t^2+4|x|^2$. Split its theta series in the variable $q$ by the parity of that squared length. Let $A_e,A_o$ sum $q^{t^2}$ over $t\equiv0$ modulo three, separated by parity. Let $B_e,B_o$ be the corresponding sums for $t\equiv1$, identical to those for $t\equiv-1$. Write $S_0,S_1$ for the sums of $q^{4|x|^2}$ over spatial residues $\langle m\rangle,w+\langle m\rangle$, respectively. Then
$$
 \binom{\Theta_e}{\Theta_o}
 =\begin{pmatrix}A_e&B_e\\ A_o&B_o\end{pmatrix}\binom{S_0}{2S_1}.
$$
The determinant starts with $q$, since the four entries start with $1,q^4,2q^9,q$. The theta series thus recovers both $S_0$ and $S_1$. For any spatial residue of weight $j$ its series is $a^{3-j}b^j$ with $a=\sum_{l\equiv0}q^{4l^2}$ and $b=\sum_{l\equiv1}q^{4l^2}$, residues modulo three. The four series have distinct leading powers, so the two weight enumerators are recovered. The first is $1+2X^d$. For $p=0$ the second is identical. For $p>0$, its possible values in increasing order of accessible $p$ are
$$
 \begin{array}{c|l}
 d&\text{enumerators of }w+\langle m\rangle \\ \hline
 1 & X+2X^2,\quad X^2+2X^3\\
 2 & 2X+X^2,\quad X+2X^3,\quad 2X^2+X^3\\
 3 & X+X^2+X^3,\quad 3X^2 .
 \end{array}
$$
For example $m=(1,1,0)$ and $w=(u,0,v)$ give $k=(-v,v,u)$, which orders the second row. No two covers in different rows or columns are isospectral as flat tori.

## 3. Six positive building blocks

Write $D(n,z)$ for the scalar determinant at shift $z$ on the base, $h=(1/2,0,0,0)$, and let $b_{a,j}$ be a shift with time entry $a/3$, $a=0,1$, and $j$ spatial entries equal to $1/3$, $j=1,2,3$, all other entries zero. Put
$$
 F_{aj}(n)=\left[\frac{D(n,h)}{D(n,b_{a,j})}\right]^2,
 \quad P_d=\prod_{j\in\mathcal H_d}F_{0j},\quad
 Q_d=\prod_{j\in\mathcal H_d}F_{1j},\quad r_j=F_{0j}/F_{1j}.
$$
The square accounts for the two characters on one projective ray. No further complex multiplicity enters. Decomposing the doubled time torus and the nine-sheet cover over base characters cancels the unshifted prime determinant. The per-cover determinant ratio at $(d,p)$ equals $P_d$ for $p=0$ and $Q_d r_p$ for $p>0$. At every fixed integer $n$ the inner limit is
$$
 \boxed{\frac1{72}\sum_{d=1}^3 M_d
    \left(P_d+2Q_d\sum_{j\in\mathcal H_d}r_j\right).}
$$

There is a strict ordering at every $n$. In one dimension the untwisted heat trace exceeds the $1/3$-twisted one at each positive time, because each nonzero-winding term of their difference has nonnegative weight and the unit winding contributes strictly. All traces are positive. Denote the two time traces by $T_0,T_1$ and the spatial traces by $A,Aq$, $0<q<1$. Then
$$
 \log r_j=2\int_0^\infty(T_0-T_1)A^3 q^j\frac{dt}{t}.
$$
Consequently $r_1>r_2>r_3>1$, and for each magnetic line the pure magnetic term strictly dominates every mixed twist. Their mixed weights decrease with $p$. Each $\log F_{aj}$ decreases with $j$ and its second finite difference is strictly positive by the same product argument. In particular $P_1>P_2>P_3$ and $Q_1>Q_2>Q_3$. The inequalities persist in the shape limit by the continuum heat kernels.

### A uniform hierarchy already on the finite lattices

The magnetic dominance has a quantitative version requiring no numerical determinant. At spatial shift $(1/3,1/3,1/3)$ take the temporal product first. The identity
$$
 \prod_{l=0}^{n-1}2\left(\cosh\gamma-\cos\frac{2\pi(l+a)}n\right)
 =2(\cosh n\gamma-\cos2\pi a)
$$
gives $r_3$ as the product over spatial modes of $[(\cosh n\gamma+1/2)/(\cosh n\gamma-1)]^2$, where
$$
 \gamma=2\operatorname{arsinh}\sqrt{\sum_{i=1}^3\sin^2\frac{\pi(j_i+1/3)}{2n}} .
$$
Keep only the eight distinct triples $j_i=0,-1$. If exactly $l$ indices are $-1$, then $n\gamma\le z_l=(\pi/3)\sqrt{3+3l}$ by the elementary sine and inverse-hyperbolic-sine bounds. Thus
$$
 r_1>r_2>r_3\ge \prod_{l=0}^3
  \left(1+\frac{3}{2(\cosh z_l-1)}\right)^{2\binom3l}>30 .
$$
For the last inequality the four cosh values are below $3.16,6.56,11.60,18.86$ respectively. Each magnetic line has eight nonzero choices of $w$ modulo $m$, each suppressed relative to $w=0$ by the reciprocal product of three $r_j$. Thus the pure magnetic fraction is above $(1+8/30^3)^{-1}>0.9997$ at every integer $n\ge1$ in the fixed-box weak-coupling slope.

## 4. The first lattice correction

Use the reference periods $L=n(1,2,2,2)$, with only time doubled for $L^+$. Let $\Lambda=\operatorname{diag}(1,2,2,2)\mathbb Z^4$ and $V_\Lambda=8$. We distinguish two sorts of shift on this base torus. The vector $h=(1/2,0,0,0)$ comes from doubling time. Each $\alpha\in\operatorname{im}B\setminus\{0\}$ gives a shift $b=\alpha/3$. Denote the positive shifted scalar determinant by $D(n,b)$. Decomposition into characters gives exactly
$$
 \log\frac{D_{L^+}^8}{D_L^7D_{\widetilde B}}
     =\sum_{\alpha\in\operatorname{im}B\setminus\{0\}}
           \log\frac{D(n,h)}{D(n,\alpha/3)} .
$$
Here $D_{\widetilde B}$ denotes the prime determinant on the nine-sheeted cover. The unshifted prime determinant cancels. There are no zero modes in the last expression.

For $l=(1,2,2,2)$, put $p_j(b)_\mu=2\pi(j_\mu+b_\mu)/l_\mu$ and
$$
 \Theta_b(t)=\sum_{j\in\mathbb Z^4} e^{-t|p_j(b)|^2},\qquad
 A(b)=\int_0^\infty[\Theta_b(t)-\Theta_h(t)]\frac{dt}{t}.
$$
By Poisson summation the leading small-time volume term is independent of the shift. Both heat sums decay exponentially at long times. For each of the finitely many nonzero shifts we have
$$
 \log\frac{D(n,h)}{D(n,b)}
   =A(b)+\frac{B(b)}{n^2}+O(n^{-4}),
$$
$$
 B(b)=\frac{4V_\Lambda}{\pi^2}
       \sum_{v\in\mathbb Z^4\setminus\{0\}}
        [\cos(2\pi b\cdot v)-(-1)^{v_0}]
        \frac{2\sum_\mu l_\mu^4 v_\mu^4-|lv|^4}{|lv|^{10}},
$$
where $lv$ means the componentwise product. The last series converges absolutely. The correction tests the lattice dispersion and can have either sign for a general ratio.

**Proof.** Write the finite determinant ratio as a heat integral of the difference of the two shifted traces. Scale all eigenvalues by $n^2$, which cancels because the mode counts are equal. The finite trace has the representation
$$
 \Theta_{n,b}(t)=V_\Lambda n^4
       \sum_{v\in\mathbb Z^4}\cos(2\pi b\cdot v)
             p_{n^2t}(nlv),
$$
with $p_T$ the probability kernel of the lattice walk of rate one to each of eight neighbours. This follows by discrete Fourier inversion. Its zero-winding part cancels exactly, including all power corrections.

Take $t_0=1/(C\log n)$ with C a sufficiently large fixed constant. Up to $n^2t=1$ the off-origin sum costs at most $(8e n^2t/n)^n$ by the Poisson jump count, for sufficiently large n. From there to $t_0$ it is at most $8\exp[-c\min(1/t,n)]$. Indeed a nonzero winding requires reaching at least n in one coordinate in absolute value. Apply the exponential Markov inequality with generating function $\exp[2n^2 t(\cosh u-1)]$ and $u=\min(1,n/(4n^2t))$. Thus even after the mode count and log integration, the omitted small-time difference is $O(n^{-6})$ by choice of C. The continuum estimate and the differentiated version below have the same rapid suppression by Poisson summation.

For $t\ge t_0$ use centred momenta in the Brillouin zone. With $p=p_j(b)$ the eigenvalue satisfies
$$
 4 n^2\sum_\mu\sin^2(p_\mu/(2n))
 =|p|^2-\frac1{12n^2}\sum_\mu p_\mu^4+O(n^{-4}|p|^6),
$$
and is at least $4|p|^2/\pi^2$. Expanding the heat factor through the correction leaves absolute error bounded by
$$
 C'n^{-4}(t|p|^6+t^2|p|^8)e^{-c't|p|^2}.
$$
At $t\le1$ the sum of the last expression is $O(n^{-4}t^{-4})$ by the four-dimensional Gaussian sums. At $t\ge1$ it is exponentially decreasing since the shifts are nonzero. Extending the unperturbed and first-order sums beyond the Brillouin zone has exponentially small cost at $t\ge t_0$. This gives error $O(n^{-4}\log^4 n)$ directly. To remove the logarithm, retain the next term
$$
 n^{-4} e^{-t|p|^2}
 \left[-\frac{t}{360}\sum_i p_i^6+
          \frac{t^2}{288}\left(\sum_i p_i^4\right)^2\right].
$$
The difference of these sums is integrable against $dt/t$ at zero by Poisson summation of its derivatives and cancellation of zero winding. The residual pointwise bound is
$$
 C n^{-6}(t|p|^8+t^2|p|^{10}+t^3|p|^{12})e^{-c t|p|^2}.
$$
Its summed integral from $t_0$ to infinity is $O(n^{-6}\log^5 n)$. The winding argument below $t_0$ remains valid on enlarging C.

It remains to integrate $1/12$ times the difference of the sums with multiplier $\sum p_\mu^4$, now against $dt$. On the spatial side put $x=lv$. The fourth derivative of the Gaussian, summed over coordinates, contributes
$$
 \frac{V_\Lambda e^{-|x|^2/(4t)}}{(4\pi t)^2}
 \left(\frac3{t^2}-\frac{3|x|^2}{4t^3}
             +\frac{\sum_\mu x_\mu^4}{16t^4}\right).
$$
The absolute time integral is bounded by $C''|x|^{-6}$ for every nonzero x. Integration of the three terms gives the displayed B, including its sign. The same derivation works with arbitrary fixed integer reference periods, replacing the lengths and the volume throughout.

The [finite-size calculation](https://github.com/arivero/ym-gap/blob/main/notes/twist-shape.cpp) enumerates all the forms, sums $A,B$ independently and takes the product over temporal modes for the exact lattice determinants. Let $A_B,B_B$ be the sums of $A(b),B(b)$ over the eight shifts for one form. The expansion gives
$$
 \mathcal R(n,2)=\frac{1}{144}\sum_{B} e^{A_B}
 \left(1+\frac{B_B}{n^2}\right)+O(n^{-4}).
$$
The sum runs over the same 234 forms. Numerically the coefficient of $1/n^2$ is about $3.16631450\times 10^{12}$. At $n=16,32,64$ the [computed values](https://github.com/arivero/ym-gap/blob/main/notes/twist-shape.txt) of $\mathcal R$ are about $4.64924,3.40676,3.15777$ in units of $10^{10}$. The expansion is asymptotic. At $n=2$ the ratio is still $5.10\times10^{22}$.

For reproduction the direct floating-point calculation splits the time integral at $\tau=0.1$. Below $\tau$ use the winding formula and
$$
 \int_0^\tau t^{-j}e^{-a/t}dt=a^{1-j}\Gamma(j-1,a/\tau).
$$
Above $\tau$ integrate in momentum space, using the exponential integral for $A$ and the ordinary exponential divided by $|p|^2$ for the correction. The program uses a coordinate cutoff of ten in each sum and omits reciprocal terms with $\tau |p|^2>70$. These floating-point values are diagnostics. The error budget below concerns the limiting constant only.

## 5. Heat representation and numerical bounds

Set $l=(1,2,2,2)$ and let
$$
 \theta_z(t)=\sum_{k\in\mathbb Z^4}
 e^{-4\pi^2t\sum_\mu (k_\mu+z_\mu)^2/l_\mu^2}.
$$
Then $\log F_{aj}=2\int_0^\infty(\theta_{b_{a,j}}-\theta_h)dt/t$ in the shape limit. The following direct domination also proves convergence without expanding the lattice dispersion. At finite $n$, replace the exponents by the negative lattice eigenvalue times $n^2t$. Equal cardinalities cancel the rescaling. At $t\ge1$ a Gaussian envelope follows from the sine bound on centered Brillouin representatives, and both shifts have a positive limiting gap. At fixed $t>0$ the centered sums converge termwise under the same Gaussian bound.

For $0<t\le1$ let $u=n^2t$ and $p_u(k)$ be the one-dimensional continuous-time nearest-neighbour heat kernel with rate one to each side. Its Fourier integral shifted by $i\log(1+1/\sqrt u)$ in the decaying direction gives
$$
 p_u(k)\le C(1+u)^{-1/2}(1+1/\sqrt u)^{-|k|}.
$$
Indeed $2u(\cosh(\log(1+1/\sqrt u))-1)\le1$ and the real integral after extracting this factor has a Gaussian upper bound. In the winding representation the prefactor is $8n^4$, the kernel is the product over coordinates at $nl_\mu v_\mu$, and zero winding cancels. Set $z=(1+1/(n\sqrt t))^{-n}$. The absolute difference is at most $C t^{-2}z/(1-z)^4$. For $n\ge8$, $z\le(1+1/(8\sqrt t))^{-8}\le C t^4$ and $z$ is uniformly bounded away from one on this interval. This is integrable against $dt/t$. No uniformity in $\beta$ was used.

Split at $t_*=1/(4\pi)$. Write $b=b_{a,j}$, $r_v=\sum l_\mu^2v_\mu^2$, $s_z(k)=36\sum(k_\mu+z_\mu)^2/l_\mu^2$ and $E_1(x)=\int_x^\infty e^{-u}du/u$. Poisson summation on the short interval gives
$$
 \begin{aligned}
 \log F_{aj}={}&16\sum_{v\ne0}[\cos(2\pi b\cdot v)-(-1)^{v_0}]
      \frac{(1+\pi r_v)e^{-\pi r_v}}{(\pi r_v)^2}\\
 &+2\sum_k\left[E_1(\pi s_b(k)/36)-E_1(\pi s_h(k)/36)\right].
 \end{aligned}
$$
In the second line $s_z(k)$ is an integer squared length, with one coordinate congruent to $2a$ modulo six and the other three congruent to $3b_i$ modulo three for the shift b. For h the residues are $3$ modulo six and zero modulo three. No reciprocal shift is zero.

[One-core C++ evaluation](https://github.com/arivero/ym-gap/blob/main/notes/twist-eval.cpp) · [Output](https://github.com/arivero/ym-gap/blob/main/notes/twist-output.txt). The cutoff is $r_v\le32$ and separately $s_z(k)\le1152$. There are at most $81q^2$ integer vectors of positive squared length $q$ by the enclosing cube. With $E_1(x)\le e^{-x}/x$, the absolute error per log is bounded by
$$
 \frac{32\cdot81}{\pi^2}\sum_{q\ge33}(1+\pi q)e^{-\pi q}
 +\frac{4\cdot81\cdot36}{\pi}\sum_{q\ge1153} q e^{-\pi q/36}
 <10^{-34}.
$$
The arithmetic uses GMP integers scaled by $10^{124}$. The following loose error budget suffices. Machin's formula with 130 terms per arctangent and the logarithm series in $(x-1)/(x+1)$ with 200 terms after reducing to $1\le x\le2$ have omitted tails below $10^{-175}$. The harmonic-number formula for Euler's constant uses $H_{256}-8\log2-1/512$ plus the Bernoulli corrections through order 64, computed as rationals. The next term is bounded by $4\cdot66!/[66(512\pi)^{66}]<10^{-110}$. Input errors in the exponential arguments from arithmetic are below $10^{-115}$. Each recurrence for the exponential and for $E_1(x)=-\gamma-\log x-\sum_{k\ge1}(-x)^k/(k\,k!)$ uses 600 terms with $|x|<101$. The tail is bounded by $2(101)^{601}/601!<10^{-175}$. A rounding perturbation of $2\cdot10^{-124}$ at any recurrence step is amplified in the sum by at most $e^{101}$, since the following factorial denominator grows at least as fast as a fresh factorial. Argument perturbations cost at most $e^{101}$ times the perturbation in the polynomial, and the smallest log argument is $\pi/36$. Even after summing the enclosing cubes the arithmetic error per log is below $10^{-50}$. Every individual logarithm of a cover ratio is below 28, so the final error in the slope from the stated cutoffs and arithmetic is below $10^{-20}$. The additional digits in the output merely record the evaluation.

| $d$ | $p$ | Covers | Twists | Contribution to slope |
|---:|---:|---:|---:|---:|
|1|0|3|6|20935203589.753334|
|1|1|12|24|12506.326064|
|1|2|12|24|5512.575528|
|2|0|6|12|6920111349.618531|
|2|1|12|24|10106.441037|
|2|2|12|24|4454.747082|
|2|3|24|48|6068.891099|
|3|0|4|8|2938357269.207721|
|3|2|24|48|8769.348210|
|3|3|8|16|1991.142569|

The mixed terms contribute $49409.4715890602523\ldots$. The leading slope has the same value with the neutral purity by the fixed-box asymptotics. Neither the large numerical value nor the orbit hierarchy identifies a continuum Yang–Mills spectral gap.

## 6. Wide spatial boxes

Take the weak-coupling coefficients at fixed integer lengths first. Write $L=(n,N,N,N)$, $r=N/n\ge1$. The lattice thermal bulk term must be retained for unrestricted joint geometric limits. After its exact removal the iterated limits in $n$ and $r$ commute. If only its continuum value is removed, agreement with the continuum-first answer requires $r=o(n^{2/3})$. Keeping the first lattice correction enlarges this to $r=o(n^{4/3})$. No uniformity in the original Wilson coupling is used or inferred.

In this section $M_j$ denotes a static determinant constant. Use $M_d^{\rm line}$ for the line counts of §2. Let $D_h$ be the scalar determinant with time shift $1/2$ and no spatial shift. Write $b_{aj}=(a/3,\delta_j)$ where $a=0,1$ and $\delta_j$ has $j$ spatial entries $1/3$, the others zero. Set
$$
 A_{aj}=\log(D_h/D_{b_{aj}}),\quad
 A_{00}=\log(n^2D_h/D'_0),
$$
with the second definition replacing the first only at zero shift. Define
$$
 \gamma(p)=2\operatorname{arsinh}\sqrt{\sum_{i=1}^3\sin^2(p_i/2)}
$$
and
$$
 c_a(n)= n^3\int_{[-\pi,\pi]^3}
 \log\frac{\cosh(n\gamma(p))+1}{\cosh(n\gamma(p))-\cos(2\pi a/3)}
 \frac{d^3p}{(2\pi)^3}.
$$
For $a=0$ the logarithmic singularity is integrable. The integrands give $c_0(n)>c_1(n)>0$ for every $n$.

**Uniform decomposition.** There are functions $E_{aj}(r),B_{aj}(r)=O(e^{-c r})$ for some $c>0$, independent of $n$, such that
$$
 \boxed{\displaystyle
 A_{aj}=r^3c_a(n)+\mathbf1_{a=0}
 \left[M_j-2\mathbf1_{j=0}\log r+\frac{\nu_j}{N^2}\right]
 + E_{aj}(r)+\frac{B_{aj}(r)}{N^2}
 +O\left(\frac{\mathbf1_{a=0}+e^{-c r}}{N^4}\right).}             \tag{1}
$$
In particular for each fixed $n$, the gapped remainder is exponentially small in $r$. The finite bulk is exact and the absolute error estimate is uniform over the allowed $n,N$.

### Exact decomposition by thermal frequencies

For $z>0$ put
$$
 H_v(z)=-\log(1-2\cos(2\pi v)e^{-z}+e^{-2z}).
$$
The sum of $\log[2(\cosh\gamma-\cos p)]$ over $p=2\pi(l+v)/N$ is $N\gamma-H_v(N\gamma)$ by factoring the roots of unity. The Brillouin mean is $\gamma$ by the logarithmic Fourier series. At $v=\gamma=0$, omitting the zero eigenvalue makes the difference of the mean times $N$ minus the sum equal to $-2\log N$, since $\prod_{l=1}^{N-1}4\sin^2(\pi l/N)=N^2$.

First replace all spatial sums in both log determinants by normalized Brillouin integrals times $N^3$. Applying the temporal identity at fixed continuous spatial momentum gives exactly $r^3c_a(n)$. To restore the spatial sums, telescope the replacements one coordinate at a time, in order $d=1,2,3$. For time shift $v_0$ and spatial shift $\delta$ use the following operation $\mathcal S_{v_0,\delta}^{n,N}$.

* Sum $d=1,2,3$ and centered $l\in\mathbb Z+v_0$ in $[-n/2,n/2)$.
* For $i<d$ sum $u_i\in\mathbb Z+\delta_i$ in $[-N/2,N/2)$. For $i>d$ integrate $du_i$ in that interval.
* With $w=2\pi(rl,(u_i)_{i\ne d})$, sum the integrand $H_{\delta_d}(N\gamma(w/N))$. The measure has no additional Jacobian since $N\,dp_i/(2\pi)=du_i$.

The operation gives the continuous spatial reference minus the discrete log determinant. Thus
$$
 A_{aj}=r^3 c_a(n)+\mathcal S_{a/3,\delta_j}^{n,N}
           -\mathcal S_{1/2,0}^{n,N}+2\mathbf1_{a=j=0}\log n .      \tag{2}
$$
The only isolated singularity occurs for $a=j=0,d=3,l=u_1=u_2=0$, where the integrand is replaced by $-2\log N$. Earlier-step logarithmic singularities lie in continuous integrals and are integrable. For $j>0$, take the first spatial coordinate shifted. Combining the exceptional term with $2\log n$ yields **exactly** $-2\log r$.

### Static and gapped corrections

Extend the three sums and integrals to unbounded centered momenta. Omit the exceptional isolated point entirely. In this operation replace the integrand respectively by
$$
 H_{\delta_d}(q),\qquad
 -q^3 A(\omega) H'_{\delta_d}(q),\qquad
 q=|w|,\quad \omega=w/q,\quad
 A(\omega)=\frac{1+\sum\omega_i^4}{24}.
$$
The $l=0$ terms for $a=0$ define $M_j,\nu_j$. All others in the signed difference (2) define $E_{aj}(r),B_{aj}(r)$.

For $|w_i|\le\pi N$, $N\gamma(w/N)\ge c_0 q$ with a numerical $c_0>0$. Taylor expansion about the origin gives
$$
 N\gamma(w/N)=q-q^3 A(\omega)/N^2+O(q^5/N^4)
$$
uniformly on the cube by compactness away from the origin. On the interval between the two dispersion arguments, $|H^{(j)}_v(z)|\le C_j(1+q^{-j})e^{-c_1 q}$ for $j=1,2$, using $1-e^{-z}\asymp z$ near zero. Taylor's inequality then bounds the error after the two displayed terms by $C N^{-4}(q^4+q^5+q^6)e^{-c_2 q}$. This is integrable even at the massless singularities. The omitted tails of the extended sums satisfy an equally strong integrated bound since $q\ge\pi N$ there. All terms with nonzero $l$ also have $q\ge2\pi r/3$, so an exponential in $r$ can be factored out while retaining a summable envelope. This proves (1), including the correction to the exponentially small term if $r$ grows as slowly as $\log n$ or slower.

### Static constants in heat normalization

An equivalent form uses $p=2\pi(k+\delta_j)$ and $\Theta_j(t)=\sum_k e^{-t|p|^2}$ in three dimensions. In unit spatial lengths,
$$
 M_j=\int_0^\infty\left[\Theta_j(t)-(4\pi t)^{-3/2}
                  -\mathbf1_{j=0}(1-e^{-t})\right]\frac{dt}{t},
$$
$$
 \nu_j=\frac1{12}\int_0^\infty
 \left[\sum_k \sum_i p_i^4 e^{-t|p|^2}
       -\frac{9}{4t^2}(4\pi t)^{-3/2}\right]dt
 =\frac{7}{16\pi}\sum_{v\ne0}\cos(2\pi v\cdot\delta_j)
       \frac{5\sum_i v_i^4-3|v|^4}{|v|^9}.                       \tag{3}
$$
In the last identity apply Poisson to the differentiated Gaussian and use $\int_0^\infty t^{-s-1}e^{-R/(4t)}dt=\Gamma(s)(4/R)^s$ on the nonzero windings. The resulting order $|v|^{-5}$ sum converges absolutely.

To identify these constants with the spatial telescoping formulas, apply the heat integral to the static difference of the continuous mean times $N^3$ minus the discrete log determinant, adding $2\log N$ at $j=0$. In the zero-shift sum replace the zero eigenvalue by $1/N^2$ before scaling by $N^2$. This gives exactly the subtraction $1-e^{-t}$ in unit spatial time. The Brillouin integral times $N^3$ is the zero-winding part of the lattice heat sum. For $t\ge t_0=1/(C\log N)$ expand the scaled dispersion through $-\sum_i p_i^4/(12N^2)$ in both terms. The summed heat error is bounded on $t_0\le t\le1$ by $C'N^{-4}t^{-7/2}$ using Gaussian moments, and is integrably bounded by the same order for $t\ge1$ including the continuous momenta. For smaller $t$ the winding difference is negligible to any prescribed power by choosing $C$ large. Indeed up to $N^2t=1$ the walk needs at least $N$ jumps, giving $(6e N^2t/N)^N$, and from there to $t_0$ a coordinate Chernoff bound gives $6e^{-c\min(1/t,N)}$, before the $N^3$ prefactor. The continuum difference has Gaussian winding suppression. Keep the zero-mode subtraction exactly in both integrals so it cancels in the error. This gives the same static asymptotics up to $o(N^{-2})$, proving equality of the two definitions. The stronger error in (1) follows from the telescoping proof.

Numerical cross-check of (3) by [a separate C++ calculation](https://github.com/arivero/ym-gap/blob/main/notes/wide-torus.cpp) with [recorded output](https://github.com/arivero/ym-gap/blob/main/notes/wide-torus.txt), splitting at $t=1/(4\pi)$ and applying Poisson on the short side. For the zero shift the subtraction and the isolated large-time term together give $\log(4\pi)-\gamma_{\rm E}$ at this split. Values shown are rounded numerical approximations.
$$
 \begin{array}{c|rr}
 j&M_j&\nu_j\\\hline
 0&1.45384668796818&1.48406892240522\\
 1&0.33108271073950&0.93641062677318\\
 2&-0.11926859273967&0.00613343801099\\
 3&-0.34406221611214&-0.87640467403028
 \end{array}
$$

### Explicit bulk coefficients

Write $S_p(a)=\sum_{k\ge1}(\cos(2\pi ka/3)-(-1)^k)/k^p$. Then
$$
 c_a(n)=\frac1{\pi^2}\left(2 S_4(a)+\frac{8 S_6(a)}{n^2}
                               +\frac{50 S_8(a)}{n^4}\right)+O(n^{-6}).
                                                                    \tag{4}
$$
In particular, writing $c_a(n)=c_a+b_a/n^2+d_a/n^4+O(n^{-6})$,
$$
 (c_0,c_1)=\pi^2(1/24,17/1944),\qquad
 (b_0,b_1)=\pi^4(1/60,523/131220).
$$
Indeed $S_p(0)=2(1-2^{-p})\zeta(p)$ and $S_p(1)=[(3^{1-p}-1)/2+1-2^{1-p}]\zeta(p)$.

**Proof.** Scale spatial momenta by $n$ and use radial variable $q$ and direction $\omega\in S^2$. The bulk integrand is $f_a(n\gamma)$ with
$$
 f_a(z)=H_{a/3}(z)-H_{1/2}(z)
       =2\sum_{k\ge1}\frac{\cos(2\pi k a/3)-(-1)^k}{k}e^{-kz}.
$$
Writing $A=A(\omega)$ as above and
$$
 B=\frac{\sum\omega_i^6-1}{720}+\frac A6-\frac{A^2}2
$$
gives $n\gamma=q-Aq^3/n^2+Bq^5/n^4+O(q^7/n^6)$ by expanding $2(\cosh\gamma-1)$. Directional means are $\langle A\rangle=1/15$, $\langle A^2\rangle=17/3780$, $\langle B\rangle=61/7560$, since $\langle\sum\omega_i^4\rangle=3/5$, $\langle\sum\omega_i^6\rangle=3/7$ and $\langle(\sum\omega_i^4)^2\rangle=41/105$. Taylor expansion and radial integration by parts turn the three coefficients into $1/(2\pi^2)$ times
$$
 \int_0^\infty q^2 f_a(q)dq,\qquad
 \tfrac13\int_0^\infty q^4 f_a(q)dq,\qquad
 \tfrac5{72}\int_0^\infty q^6 f_a(q)dq .
$$
For the last coefficient $-7\langle B\rangle+28\langle A^2\rangle=5/72$. The series integrates absolutely with these weights. The earlier uniform dispersion estimates extend to third derivatives, with singularity no worse than $q^{-3}$, multiplied here by $q^9$. They justify the integrated remainder in (4).

## 7. The separate coefficients and a flux prediction

Let $U=\lim_{\beta\to\infty}\beta^4(1-d_p)$ and $W=\lim_{\beta\to\infty}\beta^4\rho$ at **fixed** $n,N$. With the Frobenius group volume $G$ and the four-matrix integral $I$ of the [coefficient calculation](https://github.com/arivero/ym-gap/blob/main/notes/flat-wilson.md), put $\mathcal K=16G(6\pi)^{12}/(3I)$. The exact leading coefficients are
$$
 U=\mathcal K r^{-12} e^{-8 A_{00}},\qquad W=U\mathcal R(n,r).
$$
Indeed $D_{L^+}=D_LD_h$ and $V=n^4r^3$. The prime determinant at zero shift is $D_L$, and $D_L/D_h=n^2e^{-A_{00}}$. Applying the decomposition above gives
$$
 U=\mathcal K e^{-8M_0}r^4 e^{-8c_0(n)r^3}
 \left[1-\frac{8\nu_0}{N^2}+O(N^{-4}+e^{-cr})\right].
$$
Write
$$
 \mathcal A=\frac1{72}\sum_d M_d^{\rm line}
           \exp\left(2\sum_{j\in\mathcal H_d} M_j\right),\qquad
 \mathcal P=\frac1{36}\sum_d M_d^{\rm line}\sum_{j\in\mathcal H_d} e^{2M_j},
$$
where $M_d^{\rm line}=3,6,4$ are the magnetic line counts from §2. Let $\mathcal A_1$ be obtained by multiplying each summand in $\mathcal A$ by $2\sum_{j\in\mathcal H_d}\nu_j$. For $\mathcal P_1$ multiply each term in the inner sum of $\mathcal P$ by $2\nu_j$. The pure magnetic and mixed pieces of the ratio in §3 satisfy
$$
 \begin{aligned}
 \mathcal R_{\rm mag}&=e^{8c_0(n)r^3}
 [\mathcal A+\mathcal A_1/N^2+O(N^{-4}+e^{-cr})],\\
 \mathcal R_{\rm mix}&=e^{[2c_0(n)+6c_1(n)]r^3}
 [\mathcal P+\mathcal P_1/N^2+O(N^{-4}+e^{-cr})].
 \end{aligned}
$$
This follows because all four projective rays are static in a pure magnetic cover, while exactly one is static in a mixed cover. In particular
$$
 \boxed{\quad W=\mathcal K e^{-8M_0}r^4
 \left[\mathcal A+
 \frac{\mathcal A_1-8\nu_0\mathcal A}{N^2}
 +O(N^{-4}+e^{-cr})\right].\quad}
$$
There is a bulk cancellation for the magnetic excess. The purity retains the bulk suppression. In the refined shape limit $8c_0=\pi^2/3$, the value obtained from the free pressure $16\pi^2/90$ times $2-2^{-3}$. Indeed a single massless bosonic polarization contributes $-\int\log(1-e^{-|p|})d^3p/(2\pi)^3=\pi^2/90$ by geometric expansion. The relative mixed rate $6(c_0-c_1)$ tends to $16\pi^2/81$. The large-$r$ powers of the coefficients alone do not control a double scaling with $r$ comparable to $\beta$.

### When the geometric limits commute

The numerical constants are approximately $\mathcal A=0.14301101332$, $\mathcal A_1=0.29101793053$, $\mathcal P=1.39485629708$ and $\mathcal P_1=0.82542624308$. We obtain
$$
 e^{6(c_0(n)-c_1(n))r^3}
 \frac{\mathcal R_{\rm mix}}{\mathcal R_{\rm mag}}
 \longrightarrow \frac{\mathcal P}{\mathcal A}\simeq9.75348866277 .
$$

The limits hold in either iterated order and for every joint sequence $n,r\to\infty$ after the indicated exact normalization. For $n\to\infty$ first at fixed $r$, the existence of the individual shifted limits follows directly from (1). For integer tori read fixed $r$ along admissible multiples or use $N/n\to r$. Since $c_0(n)-c_1(n)$ is uniformly positive by (4) and strict positivity at every finite $n$, $e^{-8c_0(n)r^3}\mathcal R\to \mathcal A$ as well.

At $n\to\infty$ first the exponents are $8c_0=\pi^2/3$ and $6(c_0-c_1)=16\pi^2/81$. In joint limits with $r^3/n^2\to z<\infty$, subtracting just these continuum exponents multiplies the normalized total by $e^{8b_0z}$ and the normalized mixed fraction $\mathcal R_{\rm mix}/\mathcal R_{\rm mag}$ by $e^{-6(b_0-b_1)z}$. For $z\to\infty$ these latter normalizations lead respectively to infinity and zero. The same trichotomy holds after keeping the $b_a/n^2$ terms with $z=r^3/n^4$ and $b_a$ replaced by $d_a$, because $d_0>d_1>0$. This gives the two sharp aspect windows. The normalized zero-mode formula is $A_{00}-r^3c_0(n)+2\log r=M_0+\nu_0/N^2+O(N^{-4}+e^{-cr})$. In a combination where the bulk cancels identically, for example $e^{-8A_{00}}\mathcal R_{\rm mag}/r^{16}$, the shape limits commute even without the explicit bulk integral, giving $\mathcal A e^{-8M_0}$.

All formulas concern coefficients after taking the weak-coupling limit first. They supply neither a bound on the coupling needed at growing $n,r$ nor an exchange with a physical continuum sequence.

### A second reading using only ordinary electric flux

In the untwisted Wilson law let $q_{\rm el}=N_0/Z(0,0)$ be the zero-electric probability. Then $27q_{\rm el}-1=\sum_{k\ne0} Z(k,0)/Z(0,0)$. Define
$$
 W_{\rm el}=\lim_{\beta\to\infty}\beta^4(27q_{\rm el}-1),\qquad
 W_{\rm mix}=U\mathcal R_{\rm mix}.
$$
The mixed contribution can be compared to this ordinary electric excess without any Haar constant or matrix integral. At every finite $n,N$,
$$
 0<W_{\rm mix}<8W_{\rm el},\qquad
 \frac{W_{\rm mix}}{W_{\rm el}}=8+O(e^{-cr})\quad(r\to\infty).
$$
For each nonzero temporal vector $k$ of weight $j$ the purely temporal form has image spanned by the time axis and $(0,k)$. Its determinant factor is $F_{0j}F_{10}F_{1j}^2$, extending §3 to the time-only shift. The normalization $1/144$ for each such term in $W_{\rm el}/U$ follows by the same substitution as for the matched sectors. Each $k$ has eight nonzero perpendicular $m$ and the corresponding mixed factors have the same $F_{0j}$. Their remaining three spatial weights are $\mathcal H_d$ with one occurrence of $j$ removed. Compare their sum of logarithms to that for $(0,j,j)$. The function $i\mapsto\log F_{1i}$ is strictly decreasing and strictly convex even at $i=0$, by the positive heat product in §3. In increasing order, every partial sum of the three remaining weights is at least the corresponding partial sum of $(0,j,j)$, with the first strictly larger. This follows directly from the three lists in §2. For a decreasing convex function the latter triple therefore gives a larger sum. One can expand the four values as a constant, a negative linear slope and positive multiples of $(u-i)_+$ for $u=1,2$. This proves the strict upper bound. In the wide limit all time-shifted factors have the same logarithm $2c_1(n)r^3$ up to exponentially small terms uniformly in $j$, proving the ratio. This compares leading coefficients only. It also shows how an ordinary electric measurement can test the exponentially smaller part of the projected excess.

## Reproducing the numerical values

The programs use a C++17 compiler with special functions. The second uses the GNU Multiple Precision library and its C++ interface. From the directory containing the paper, run

```sh
g++ -O3 -std=c++17 twist-shape.cpp -o twist-shape
g++ -O3 -std=c++17 twist-eval.cpp -lgmpxx -lgmp -o twist-eval
g++ -O3 -std=c++17 wide-torus.cpp -o wide-torus
./twist-shape
./twist-eval
./wide-torus
```

The first table checks the lattice correction and ten classes against direct products. The second evaluates the limiting constant independently at higher precision. The last reports the static terms and the four wide-box coefficients in the order $\mathcal A,\mathcal A_1,\mathcal P,\mathcal P_1$. None of these programs generates gauge configurations.
