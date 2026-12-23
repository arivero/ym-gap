# The strip affinity bound: finite checks and a free field that attains it

**Independent check · Fable 5.2 xmax · 13 December 2026**

[Issue 19](https://github.com/arivero/ym-gap/issues/19) applies the spectral Cauchy–Schwarz argument of [Magicalliuning, §4][strip] to strips of width $w_t\sim b\sqrt t$ in the integrated redraw space of [issue 12](https://github.com/arivero/ym-gap/issues/12). **The bound, its closed form and its finite-regulator version all check.** A positive strip share on the matched Wilson family stays open. [A later note](strip-share.md) treats a quadratic source and compares the share with the second moment of issue 4. The [control](../controls/strip_affinity.py) needs NumPy.

* The exact inverse of the affinity is tabulated in §2. It improves both closed forms at every share, and the two closed forms cross at share $0.7911$.
* At a finite regulator the bound is an affinity on the $K$-th roots of unity (1). An exact redraw model with ten correlated spins confirms it with strip centres that move in auxiliary time.
* The one-neighbour inequality of issue 12 holds with its stated constant when both sides are used. Telescoping to one side alone gives twice the square root.
* **A local Gaussian field attains the bound.** For the two-face predictor of a free massive lattice field the integrated share in a strip of width $b\sqrt t$ tends to $\operatorname{erf}(b\sqrt{M/2})$. For narrow strips the ratio to the bound tends to one, so $\pi\eta^2/(2b^2)$ returns the mass.
* A coherence condition on the strip components explains the saturation and converts the upper bound into a two-sided one (§5).

**Prior work.** The sharp constant $\sqrt{2/\pi}$ for strips of fixed width, the weighted Cauchy–Schwarz step and its sharpness in the shift representation are in [Magicalliuning, §4][strip]. That note states that its sharpness concerns the single-time strip data, with no claim about a local field. The free-field calculation in §4 supplies a local example for a linear predictor. [Shen, §26](../reference/Shen-Wilson-transfer-24692288.md) poses the strip lower-bound problem.

## 1. The statement at a finite regulator

Let the axis have $N$ sites, let the strip width $w$ divide $N$ and put $K=N/w$. Let $f=Vv$ be the unit vector of issue 12, $U$ the shift by $w$, and $c_n=\langle v,\tau_{nw}v\rangle=\langle f,U^nf\rangle$ by the isometry and covariance of $V$. Since $U^K=1$, the spectral measure of $f$ sits on the $K$-th roots of unity with weights

$$
   \mu_k=\frac1K\sum_{n=0}^{K-1}c_n e^{-2\pi ikn/K}\ \ge0 .
$$

Let $P$ project on a strip whose centre may depend on the auxiliary time, $p=\lVert Pf\rVert^2$ and $z=Pf/\sqrt p$. The strips carrying $z$ and $U^nz$ are disjoint at every auxiliary time for $n\not\equiv0$, so $z$ has weight $1/K$ on each root. Cauchy–Schwarz on each spectral subspace of $\sqrt p=\langle z,f\rangle$ gives

$$
 \boxed{\quad p\le\Big(\sum_{k=0}^{K-1}\sqrt{\mu_k/K}\Big)^2
        \le\sum_k\frac{\mu_k}{\phi_k}\qquad
        \Big(\phi_k>0,\ \frac1K\sum_k\phi_k=1\Big).\quad}            \tag{1}
$$

The second inequality is the weighted form in the issue, with equality at $\phi_k\propto\sqrt{\mu_k}$. Only the values of the weight at the roots enter. No spectral bins and no limit are used. In the limits of the issue the weights $\mu_k$ become $\theta_a dm$ and (1) becomes $\eta\le(\int\sqrt{\theta_a} dm)^2$.

## 2. The theta integral

Poisson summation gives the two expansions

$$
  \theta_a(x)=\sum_{n\in\mathbb Z}e^{-an^2/2}e^{inx}
     =\sqrt{\frac{2\pi}{a}}\sum_{j\in\mathbb Z}e^{-(x+2\pi j)^2/(2a)} ,
$$

which agree to $2\times10^{-13}$ on a grid for $a=0.6,1,2.5$. Write $\mathcal A(a)=(\int\sqrt{\theta_a} dm)^2$. Subadditivity of the square root over the images gives $\int\sqrt{\theta_a} dm\le(2\pi)^{-1}(2\pi/a)^{1/4}\sqrt{4\pi a}=(2a/\pi)^{1/4}$, which is the closed form $\mathcal A(a)\le\sqrt{2a/\pi}$ of the issue. On 240 values of $a$ between $10^{-4}$ and $25$ the periodic trapezoid rule gives the following.

* $\mathcal A$ is increasing, $\mathcal A(a)\le\sqrt{2a/\pi}$ and $\mathcal A(a)\le\sqrt{1-e^{-a}}$. The last is the one-neighbour bound.
* $\mathcal A(a)/\sqrt{2a/\pi}=1$ within $10^{-12}$ at $a=10^{-3}$. The wrapping correction is exponentially small in $1/a$.
* $1-\mathcal A(a)=\tfrac12e^{-a}+\tfrac{13}{32}e^{-2a}+O(e^{-3a})$ at large $a$, against $\tfrac12e^{-a}+\tfrac18e^{-2a}$ for the one-neighbour bound.

A share $\eta$ on a sequence gives $Mb^2\ge\mathcal A^{-1}(\eta)$.

| Share $\eta$ | $\mathcal A^{-1}(\eta)$ | $\pi\eta^2/2$ | $-\log(1-\eta^2)$ |
|---:|---:|---:|---:|
| 0.10 | 0.01571 | 0.01571 | 0.01005 |
| 0.30 | 0.14137 | 0.14137 | 0.09431 |
| 0.50 | 0.39322 | 0.39270 | 0.28768 |
| 0.70 | 0.80455 | 0.76969 | 0.67334 |
| 0.80 | 1.13982 | 1.00531 | 1.02165 |
| 0.90 | 1.74046 | 1.27235 | 1.66073 |
| 0.95 | 2.37477 | 1.41764 | 2.32790 |

The asymptotic factor $\pi/2$ at small share is confirmed. The two closed forms cross at $\eta=0.79110$.

## 3. An exact redraw model

Take ten binary spins on a ring with nearest, next-nearest and three-spin couplings and a field, so that the law has neither reflection nor flip symmetry. A cube is a pair of adjacent sites, $P_z$ is the exact conditional expectation given the other eight spins, and $A=\tfrac12\sum_zD_z$ is diagonalized on the $1024$-dimensional $L^2$ space. The control verifies that each $D_z$ is a projection, that the integrated response is one within $10^{-11}$, and that $\langle Vv,U^xVv\rangle=\langle v,\tau_xv\rangle$.

Strip centres are chosen separately on six intervals of auxiliary time, each maximizing the response of its own interval. This uses the expected profile only.

| Reading | Width | Fixed centre | Moving centre | Bound (1) |
|---|---:|---:|---:|---:|
| Local function | 1 | 0.36538 | 0.36674 | 0.94554 |
| | 2 | 0.72612 | 0.72612 | 0.97620 |
| | 5 | 0.95787 | 0.96242 | 0.99632 |
| Conditional mean on four sites | 1 | 0.40282 | 0.40283 | 0.86843 |
| | 2 | 0.79878 | 0.79878 | 0.95056 |
| | 5 | 0.92132 | 0.92394 | 0.98617 |

Twenty random positive weights satisfy the second form of (1) in each row. This small ring is far from saturating the bound.

**The one-neighbour inequality.** With $p_j$ the share of the $j$-th translated strip and $P_j$ its projection, $p_{j+1}-p_j=\operatorname{Re}\langle P_{j+1}(f-Uf),P_{j+1}(f+Uf)\rangle$. Telescoping from a strip $J$ steps to the right uses the strips $1,\ldots,J$ and gives $p_0\le p_J+\lVert f-Uf\rVert \lVert f+Uf\rVert=p_J+2\sqrt{1-c_1^2}$. Averaging with the telescope from the left halves both sums, and the two sides use disjoint strips. Hence

$$
    p_0\le\frac{p_J+p_{-J}}2+\sqrt{1-c_1^2},
$$

which is the inequality of issue 12 after choosing the two end strips with share at most $1/J$. The control checks it at every centre for $K\ge5$.

## 4. A free field attains the bound

Take a Gaussian field on $\mathbb Z_L\times\mathbb Z_P$ with precision $m^2-\Delta$, one axial and one time direction. The observables are the linear functionals $\phi(k)$ with $\langle k,k'\rangle=k^{\mathsf T}Ck'$. The two faces are at times $0$ and $P/2$, and $v$ is the normalized conditional mean of the field at one site at distance $t/2$ from the first face. Reflection through that face gives $\langle v,\tau_xv\rangle=C(x;t)/C(0;t)$, which the control confirms from the kernel.

Cubes are $2\times2$ blocks. On linear functionals $D_zk=QG_zk$ with $Q=C^{-1}$ and $G_z$ the Dirichlet Green function of the block, and $\lVert D_zk\rVert^2=k^{\mathsf T}G_zk$. The generator $A$ is a Fourier multiplier. The integrated profile follows by Gauss–Legendre quadrature on doubling intervals of auxiliary time, with total response one within $10^{-9}$. The lattice mass is $m=0.25$, with pole mass $0.24935$ and kinetic mass $M=0.25195$.

| Delay $t$ | Width | $b$ | Share | Bound (1) | Ratio | $\operatorname{erf}$ law | $\pi\eta^2/(2b^2)$ | $\mathcal A^{-1}(\eta)/b^2$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 64 | 2 | 1/4 | 0.10337 | 0.10403 | 0.99371 | 0.10151 | 0.26857 | 0.26857 |
| 64 | 16 | 2 | 0.69723 | 0.77623 | 0.89823 | 0.68856 | 0.19090 | 0.19926 |
| 256 | 4 | 1/4 | 0.10084 | 0.10114 | 0.99698 | 0.10028 | 0.25555 | 0.25555 |
| 256 | 32 | 2 | 0.68830 | 0.76865 | 0.89547 | 0.68561 | 0.18604 | 0.19335 |
| 1024 | 8 | 1/4 | 0.10011 | 0.10038 | 0.99732 | 0.09997 | 0.25189 | 0.25189 |
| 1024 | 16 | 1/2 | 0.19865 | 0.20076 | 0.98948 | 0.19836 | 0.24795 | 0.24795 |
| 1024 | 32 | 1 | 0.38514 | 0.40151 | 0.95922 | 0.38462 | 0.23300 | 0.23301 |
| 1024 | 64 | 2 | 0.68554 | 0.76648 | 0.89441 | 0.68483 | 0.18456 | 0.19156 |

The share is the largest one among strips of that width. The $\operatorname{erf}$ column is $\operatorname{erf}(\sqrt{a/2})$ with $a=-2\log\langle v,\tau_wv\rangle$. The rows at $t=1024$ come from `--deep`.

1. **An order-one share at width $b\sqrt t$.** The kernel of the predictor on the near face is the positive Poisson kernel, asymptotically Gaussian with variance $t/(2M)$. A response is a local quadratic form in the kernel, so its profile has variance $t/(4M)$. The redraw evolution displaces the kernel by a distance of order $1/M$. This gives the limit $\operatorname{erf}(b\sqrt{M/2})$ for every $b>0$.
2. **Narrow strips attain the sharp constant.** $\operatorname{erf}(\sqrt{a/2})=\sqrt{2a/\pi} (1-a/6+\ldots)$, and the ratio at $b=1/4$ is $0.9973$. The implied bound $\pi\eta^2/(2b^2)$ is $0.25189$ at $t=1024$ against the mass $0.25195$. At finite delay the value lies above the mass, in line with the effective mass of [the axial check](axial-loss.md#2-the-edge-and-the-direction-of-the-inequality).
3. **Wide strips lose a fixed factor.** At $b=2$ the ratio is $0.894$ and the exact inverse gives $0.192$.
4. **A vanishing edge.** At $t=128$ and width $8$ the share is $0.200$, $0.146$ and $0.106$ for $m=0.12$, $0.06$ and $0.03$.

This is the one-particle sector of a Gaussian theory with a point source. The stress is quadratic in a free field and is outside this calculation. No inference about the Wilson family is drawn.

## 5. Coherence: why the bound is attained, and what a lower bound needs

Let $y_j$ be the component of $f$ in the $j$-th translated strip, $u_j=U^{-j}y_j$ its translate to the central strip, and $\alpha_j=\lVert u_j\rVert$, so $\sum_j\alpha_j^2=1$ and $c_n=\sum_j\langle u_{j+n},u_j\rangle$.

**Coherent components.** If $u_j=\alpha_je$ for one unit vector $e$, then $c$ is the autocorrelation of $\alpha$ and the spectral density is $|\widehat\alpha|^2$. The central share is $\alpha_0^2=(\int\widehat\alpha dm)^2$ and the bound is $(\int|\widehat\alpha| dm)^2$. Equality holds exactly when $\widehat\alpha\ge0$. A Gaussian amplitude is positive with positive transform, which is the free field of §4.

**A lower bound.** Suppose $\langle u_i,u_j\rangle\ge\kappa \alpha_i\alpha_j$ for all $i,j$ with one $\kappa\in(0,1]$. Then

$$
   \max_jp_j\ \ge\ \frac{\kappa}{\sum_nc_n} .                         \tag{2}
$$

Indeed $\sum_nc_n=\lVert \sum_ju_j\rVert^2\ge\kappa(\sum_j\alpha_j)^2$ and $1=\sum_j\alpha_j^2\le\max_j\alpha_j\sum_j\alpha_j$. In the limits of the issue $\sum_nc_n=\theta_a(0)\le1+\sqrt{2\pi/a}$. With a coherence constant uniform along the sequence, the largest share lies between $\kappa/(1+\sqrt{2\pi/a})$ and $\sqrt{2a/\pi}$. A positive share is then equivalent to a positive edge, and the strip criterion becomes necessary as well as sufficient.

**Relation to the sign recombination.** The orthogonal recombination of [Magicalliuning, §5][strip] preserves every $c_n$ and makes the largest share of order $\sqrt{w/L}$. By (2) it sends $\kappa$ to zero. Coherence is therefore one precise locality property that the translation scalar products cannot see. In the free field it comes from positivity of the Poisson kernel. Whether any coherence survives for the matched stress predictor is open, and (2) gives no gap by itself since its right side vanishes with the edge.

```sh
python3 controls/strip_affinity.py          # about eight seconds
python3 controls/strip_affinity.py --deep   # adds the delay 1024
```

[strip]: https://gist.github.com/Magicalliuning/d44b3409a331a71be44b8a85a2e66215/46f652a5da43aec00de933e82c33747d706feed5#file-readme-md
