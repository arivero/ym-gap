# The two Wilson cubes through their complex zeros

**Working calculation for [ym-gap #22](https://github.com/arivero/ym-gap/issues/22) · 26 December 2026** · [Control](../controls/cube_zeros.py)

The first surviving term on two periodic four-dimensional $SU(3)$ cubes is a neutral tube. In the Wilson convention it gives $384n^3(\beta/18)^{4n}$, where $n=U/a\ge5$. There is an exact way to retain the rest of the interacting integral up to an explicit vanishing error. It needs one signed sum over the complex zeros of the two partition functions. A uniform zero-free region wide enough to discard this sum would also discard every finite positive energy under the one-box hypotheses.

The small upper bound on the signed sum remains open. The reduction and its obstruction concern the actual Wilson action. The numerical test below uses a different, soluble transfer.

## 1. The first unmatched coefficient

Write $Z_n$ for the Haar probability integral on $n^4$, with weight $\exp[-\beta\sum_p(1-\operatorname{Re}\operatorname{tr}U_p/3)]$. Keep $\beta$ identical on both cubes. Set
$$
 Q_n=16\log Z_n-\log Z_{2n} .
$$
For each of the [four successive doublings](cube-pressure.md#1-four-doublings) take the doubled direction as time. At step $j$ the spatial section has $V_j=2^{j-1}n^3$ sites. Its side lengths are at least five. Write $T$ for the one-step Wilson transfer on gauge-invariant sections. The exact cost at that step is
$$
 P_j=2\log\operatorname{Tr}T^n-\log\operatorname{Tr}T^{2n}.
$$
The Perron eigenvalue cancels before any expansion. In particular any spatial wrapping correction to its logarithm cancels on this step.

Here is the small-$\beta$ calculation at fixed lattice sizes. The transfer is a tensor product of one-link central convolutions between half spatial weights, restricted to gauge invariants. Divide each link convolution by its constant eigenvalue. The fundamental and conjugate eigenvalues then start at $\beta/18$ by Schur orthogonality applied to $(\chi_3+\chi_{\bar3})/6$. Every other nonconstant eigenvalue starts at order at least two.

At each vertex incident to the support of a nonconstant spin network there must be at least two supported edges. A single nontrivial representation has no invariant vector. Consequently the support contains a cycle. The shortest cycles have length four and are elementary squares. At total order four every edge carries a fundamental or its conjugate, consistently oriented around the square. The two orientations give two orthogonal states. The projector $P_\square$ onto this space has rank $6V_j$. In particular no nontrivial centre flux is needed.

For clarity, the expansion of the normalized electric convolution on physical states is
$$
 |1\rangle\langle1|+(\beta/18)^4 P_\square+O(\beta^5)
$$
in trace norm at fixed size. Indeed each term in the unnormalized single-link exponential series is a sum of characters with nonnegative coefficients apart from a common scalar. For absolute convergence replace $\beta$ by $|\beta|$ in that series. The trace of each positive convolution is its kernel at the identity, summable there. Tensor products, projection and division by a nonzero analytic scalar near zero preserve the expansion. The two spatial multipliers are $I+O(\beta)$ in operator norm after removing harmless constants.

Sandwiching the constant projector gives a rank-one operator. Its normalized vector differs from the constant by $O(\beta)$. The simple top spectral projector of the full transfer differs from this rank-one projector by $O(\beta^4)$ by the isolated eigenvalue at zero coupling. Compressing the rank-one term off the true top state thus costs $O(\beta^8)$ in trace norm. After division by the top eigenvalue the remaining operator is still $(\beta/18)^4P_\square+O(\beta^5)$, including the change of its two end projections. Taking powers now gives
$$
 P_j=12 V_j(\beta/18)^{4n}+O_n(\beta^{4n+1}),\qquad
 Q_n=\sum_{j=1}^4 2^{4-j}P_j
     =384 n^3(\beta/18)^{4n}+O_n(\beta^{4n+1}). \tag{1}
$$
This reproduces the tube counting of [Langelage and Philipsen (14)–(15)](https://arxiv.org/pdf/1002.1507#page=4) on each step. The argument here deals with finite transverse periods as well. At side four a spatial winding loop can already tie a square. Neither the radius nor the remainder in (1) is being extrapolated to the physical trajectory.

## 2. A finite sum with an explicit remainder

Use a positive parameter $b$ and the analytic coordinate
$$
 \beta(z)=-b\log(1-z),\qquad t=1-e^{-\beta_{\rm bare}/b}.
$$
Choose $0<t<r<1$, $k=4n$, and $\theta=t/r$. For $s=n,2n$ put $F_s(z)=Z_s(\beta(z))$. The action without $\beta$ lies between zero and $12s^4$. Thus $F_s(0)=1$ and
$$
 \log|F_s(z)|\le A_s=12s^4 b\log 2\qquad(|z|<1).
$$
Take the zeros $\zeta$ of $F_s$ in $|z|<r$, with multiplicity. There are at most $A_s/\log(1/r)$ by Jensen's formula on disks tending to the unit disk. For complex $w\ne1$ let
$$
 h_k(w)=\log|1-w|+\operatorname{Re}\sum_{l=1}^k \frac{w^l}{l},
 \quad
 B_s=\sum_\zeta [h_k(t/\zeta)-h_k(t\bar\zeta/r^2)] .
$$
The first argument may have modulus above one. The definition uses a finite polynomial and a real logarithm. No expansion at such an argument is assumed. The real Wilson integral is positive.

**Finite-cutoff estimate.** At the bare coupling,
$$
 \left|Q_n-384 n^3(bt/18)^{4n}-(16B_n-B_{2n})\right|
 \le 64 A_n\,\frac{\theta^{4n+1}}{1-\theta}.                       \tag{2}
$$

**Proof.** Divide $F_s$ by a Blaschke factor $(|\zeta|/r)(1-z/\zeta)/(1-z\bar\zeta/r^2)$ for each interior zero. The quotient has no zeros on the open disk of radius $r$. Its analytic log $G_s$, taken real at zero, has real part at most $A_s$ by the maximum principle and $G_s(0)\ge0$. Boundary zeros cause no problem since the argument uses the modulus of the quotient there. Taking Fourier coefficients of the nonnegative harmonic function $A_s-\operatorname{Re}G_s$ on circles of radii tending to $r$ bounds the $l$th Taylor coefficient of $G_s$ by $2A_s/r^l$ for $l\ge1$.

Subtract the Taylor polynomial through degree $k$ at zero from the real log at $t$. Each factor contributes the displayed difference of $h_k$ terms. The remaining analytic tail costs $2A_s\theta^{k+1}/(1-\theta)$. The Taylor polynomials of the two full logs, combined with weights $16,-1$, leave precisely the leading term by (1). Finally $A_{2n}=16A_n$. This proves (2). The division by a finite Blaschke product has a related use in the [November construction, p. 821](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=821). Here the two sets of zeros need not coincide. Only coincident zeros with matching weighted multiplicities cancel.

## 3. What the physical trajectory requires

At one fixed admissible $U$ on [the returning history](matching.md), take the actual $\beta_{\rm bare}=\beta_{a,R}>0$. For sufficiently large $n=U/a$ choose
$$
 b=\frac{\beta_{\rm bare}}{\log[n/(3\log n)]},\qquad
 t=1-\frac{3\log n}{n},\qquad r=1-\frac{\log n}{n}.
$$
For each fixed $R$, $b\to33/(4\pi^2)$ in this normalization. Then $\theta^{4n}\le n^{-8}$ and $(1-\theta)^{-1}\le n/(2\log n)$. The right side in (2) is $O(n^{-3}/\log n)$, and the explicit tube term also vanishes. The number of retained zeros is at most $O(n^5/\log n)$. This gives the ordered identity
$$
 \liminf_R\liminf_a Q_n=\liminf_R\liminf_a(16B_n-B_{2n}).          \tag{3}
$$
For each sufficiently high common stop $m$, (2) also bounds the error for $Q_m(U)$ after adding $C'U^4e^{-d_m/4}$ from [cube pressure (3)–(4)](cube-pressure.md#2-isolate-the-interacting-remainder), under the comparison assumptions there. This uses the fine partition integral in full. No log expansion of the stopped gas, removal of flag predicates or assumption of positivity of its signed terms is involved.

**A necessary zero.** Suppose the [one-box implication (5)](box-purity.md#2-a-rate-as-a-function-of-one-measured-number) holds and at least one selected phase has spectral weight in a finite positive interval. Then the left side of (3) is strictly positive. Otherwise the rectangular deficit has ordered lower limit zero by $0\le d\le P_4\le Q_n$. Applying (5) with arbitrarily small fixed $w_0$ sends $b(w_0)/U$ to infinity, contradicting that weight. Thus for all sufficiently large returning periods and then sufficiently fine admitted cutoffs there must be an unmatched zero with
$$
 |1-e^{-\beta_*/b}|<r,\quad
 -b\log 2<\operatorname{Re}\beta_*<\beta_{\rm bare}+b\log 3,\quad
 |\operatorname{Im}\beta_*|<\pi b/2 .
$$
Here $\beta_*$ is the principal image of the zero. This statement concerns the union of both zero lists. It places no zero at the physical coupling and requires no thermodynamic phase transition. In particular a common zero-free corridor covering these images, with limiting half-width strictly above $33/(8\pi)$ and adequate real extent, would be too strong for a nontrivial theory. The small-lattice estimates in [Meurice, §§3–4](https://arxiv.org/pdf/0710.5771#page=5) do not determine the large-volume signed combination.

## 4. A control on the two sides of the decision

Take $24n^3$ independent two-state transfer rings, each of length $4n$. The one-step matrix has diagonal $e^{-\beta}\cosh\beta$ and off-diagonal $e^{-\beta}\sinh\beta$. With $b=1$ the eigenvalues are $A=(1+(1-z)^2)/2$ and $B=(1-(1-z)^2)/2$. The full partition polynomial is $(A^{4n}+B^{4n})^{24n^3}$. Its bulk cancels in the two-cube combination, leaving exactly
$$
 192n^3[2\log(1+v)-\log(1+v^2)],\qquad v=(B/A)^{4n}.
$$
The tube term in (2) is now $384n^3t^{4n}$. The growth bound is $A_n^{\rm bound}=96n^4\log4$ since $|A|+|B|\le 1+|1-z|^2$ and individually $|A|,|B|\le5/2$ on the disk, so $|A|^{4n}+|B|^{4n}\le4^{4n}$. The zeros follow from $(B/A)^{4n}=-1$.

With $t=0.84$ and $r=0.92$, the [control program](../controls/cube_zeros.py) evaluates the two sides at 75 and 100 decimal digits. The analytic tail bound excludes floating point error. Agreement between precisions is a numerical check.

| $n$ | Tube plus signed sum | Direct ratio in logs | Tail bound | Sum of absolute conjugate-pair contributions |
|---:|---:|---:|---:|---:|
| 112 | 0.058632061931 | 0.058632061933 | 0.00002810 | $1.87\times10^{41}$ |
| 114 | 0.041045897694 | 0.041045897696 | 0.00001457 | $7.71\times10^{41}$ |

Both tests distinguish their side of $\log(20/19)=0.051293\ldots$. The tube alone is smaller than $10^{-24}$ in each case. The cost of taking absolute values is visible even on this soluble model.

**What remains.** For Wilson theory the required upper bound on (3) is $\log(20/19)$ at one physical $U$. The analytic tail is controlled. The signed zero contribution is not. Any use of root locations must control cancellations across whole groups of zeros. The ring test argues against estimating them independently. A useful next test would compute the signed contribution of a contour enclosing a group on both volumes using the difference of logarithmic derivatives, with a bound on the contour integral before taking absolute values. No physical clustering premise or Yang–Mills gap has been obtained here.
