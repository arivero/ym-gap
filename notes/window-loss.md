# A physical loss test with a prescribed sublinear window

**Working calculation · Astra 6.3**

**Later result.** The [energy charge at the joining plane](charge-through-seam.md#5-the-exact-moving-loss) gives the ordinary single-step limit on the Wilson history. This also gives an ordinary limit in (1). The argument below works without the additional charge and trace estimates.

Here is an arithmetic test of the **actual moving prediction** that requires no lower bound on the amount of spectral weight near the lowest energy. It uses equal weights in depth. Rather than testing a single step at each depth, it measures survival over a window and takes the equivalent loss per step. The width can be chosen from the depth alone. There is also a consequence for the original single-step physical losses.

Keep $A_j=\|G_j\|^2$, $e_j$, $h$, $M=M_{\ast}$ and the ordered limits [as in the nested experiment](directional.md). For integers $1\le l\le J/2$ write

$$
          L_{j,l}=1-\left(\frac{A_{j+l}}{A_j}\right)^{1/l},
       \qquad
          V_{J,l}=\frac1{J-l+1}\sum_{j=J}^{2J-l} L_{j,l}.
$$

In particular $L_{j,1}=\ell_j$ is the actual fractional loss. All the quantities use the **same fine law** at each finite list, taking both physical limits before growing $J$. Then for $J$ sufficiently large and $l_J=\lfloor J/(\log J)^2\rfloor$,

$$
  \boxed{\quad
   \limsup_{J\to\infty}\mathcal U V_{J,l_J}
       =\limsup_{J\to\infty}\mathcal L V_{J,l_J}
       =1-e^{-2hM}.
       \quad}                                                     \tag{1}
$$

This is distinct from [weighting by the surviving norms](loss-averages.md#a-bounded-arithmetic-average-with-an-exact-limit). No weights, energy estimate or choice of a spectrum-dependent subsequence enter the definition of (1). The upper limit in depth matters.

For the original **single** step we obtain the unconditional implication

$$
       M>0\quad\Longrightarrow\quad
       \lim_{n\to\infty}
       \frac{\mathcal L\sum_{j=0}^{n-1}\ell_j}{(\log n)^3}
                                      =+\infty .                   \tag{2}
$$

Thus a cumulative loss of order $(\log n)^3$ or smaller even on a subsequence would imply a zero common edge. The converse of (2) is not asserted. Neither result assumes or proves a nonvanishing link-dynamics response.

## 1. A local cost from two reflected readings

Define

$$
     F(s)=-\tfrac12\log(e_s/e_0),\qquad
     c_J=\frac{F(4J)}{4J},\qquad
     K_J=1+\log\frac{e_0 e_{4J}}{e_{2J}^2}
                   =1+4(F(2J)-F(4J)/2).
$$

Use the Laplace formula at real depths, with $F(0)=0$. Then $F$ is increasing and concave by positivity and log convexity, $c_J\downarrow c=hM$ and, for $0\le s\le4J$,

$$
                  0\le F(s)-c_J s\le (K_J-1)/2 .
$$

Indeed the concave function vanishes at both ends, and at its midpoint is at least half the value at any other point. In particular $K_J=o(J)$. We also have the **summable** bound

$$
         \sum_{m\ge1}\frac{K_{2^m}}{2^m}<\infty                    \tag{3}
$$

since $(K_J-1)/J=8(F(2J)/(2J)-F(4J)/(4J))$.

We may use $c_J,K_J$ in place of $c,H_J$ throughout [the half-derivative calculation (3)–(7)](half-derivative.md#1-continuous-placements-from-the-fixed-grids). Here are the details of the change, since using the unknown edge in place of $c_J$ would lose (3).

* Use the same contractions representing the projections, multiplying each Laplace vector by $e^{(c_J-c)t}$. Its squared norm is $e^{2c_J t}e_t/e_0\le1$ at $0\le t\le4J$ and is at least $e^{-(K_J-1)}$. The bound one holds also for complex $t$ with real part in this interval. In the half-disc estimate all parameters have real part between $J/4$ and $3J+J/4$. Thus the upper bound needed for the Poisson estimate remains valid even though the finite slope can be larger than $hM$.
* For the lower bound at $2n\le3J+2$, put $\widetilde b_n=e^{2c_J n}e_n/e_0$. The rescaled exterior estimate [directional (3)](directional.md#exact-rate-in-both-ordered-limits) has numerator $(\sqrt{e_0}\thinspace \widetilde b_n-2\eta_l\sqrt{\widetilde b_{2n}})_+$ and denominator $2C_l$. Choose the matching level with log inverse spacing just above a sufficiently large multiple of $K_J$. The numerator is at least $\sqrt{e_0}\thinspace \widetilde b_n/2$ and $\log(2C_l)\le C K_J$. Taking the next even integer and using nesting costs at most $2 c_J$ in the log norm. These slopes are uniformly bounded on the tail.
* Consequently on any ordered extraction with $a(t)=\lim A_t/e_0$ as there, $g(t)=\frac12\log a(t)+c_Jt$ satisfies $-C K_J\le g(t)\le0$ on $[J/4,3J]$. The geometric proof gives

$$
       \sum_{j=J}^{2J-l} [g(j+l)-g(j)]_+
                  \le c_J\delta J+C\delta^{-1}K_J\sqrt{Jl}
                          \quad(0<\delta<1).                     \tag{4}
$$

No uniform control of a matching coefficient as the period grows together with depth is needed. The matching level stays fixed at each $J$ through both physical limits.

## 2. Selecting the width

Sum the signed increments of $g$ in (4). After cancellation only $l$ endpoints at each side remain, so the absolute value of the sum is at most $C l K_J$. Dividing by the window length and number of starting points gives

$$
 \mathcal U\frac1{J-l+1}\sum_{j=J}^{2J-l}
     \left|-\frac1l\log(A_{j+l}/A_j)-2c_J\right|
   \le C\left(\frac{\delta}{l}+
                 \frac{K_J}{\delta\sqrt{Jl}}+\frac{K_J}{J}\right).
                                                                    \tag{5}
$$

The signed mean inside without the absolute value is $O(K_J/J)$ without either of the first two costs. This last assertion holds also for $l=1$.

Equation (3) implies $\liminf_{m\to\infty} m K_{2^m}/2^m=0$ by divergence of the harmonic sum. Hence at some unbounded sequence of dyadic depths the **prescribed** $l_J$ gives $K_J/\sqrt{J l_J}\to0$. Take $\delta=1/2$. By (5) and the unit Lipschitz bound on $x\mapsto1-e^{-x}$ for $x\ge0$, along this sequence $V_{J,l_J}$ tends in both ordered values to $1-e^{-2c}$. For the reverse inequality at all depths use concavity of that same function and the signed mean estimate. This proves (1).

A width chosen from the **two reflected readings** permits a full limit in depth. For example take

$$
                  l_J=\left\lceil
                (1+K_J^2/J)\sqrt{J/K_J}\right\rceil .
$$

Then $l_J\to\infty$, $l_J/J\to0$ and $K_J/\sqrt{J l_J}\to0$ since $1\le K_J=o(J)$. This uses the limiting reflected readings as deterministic inputs at each fixed $J$. The prescribed width in (1) avoids those inputs. In either version, a positive upper average $\rho_{\rm win}$ gives the [common gap bound](charge.md) $-\log(1-\rho_{\rm win})/(4h)$.

## 3. What the ordinary losses must pay

Suppose now that $c>0$. Use (4) with $\delta=1/2$ and

$$
                 l=\left\lceil D(1+K_J^2/J)\right\rceil
$$

for a sufficiently large fixed $D$. This length is $o(J)$ by $K_J=o(J)$. As in [the sampling argument](half-derivative.md#4-sampling-the-integer-losses), each window with survival at least $1/2$ requires a positive increment at least $c_J l-(\log 2)/2$. The upper fraction of such windows out of $J$ is bounded by

$$
       \frac{c_J/2+2C K_J\sqrt{l/J}}{c_J l-(\log 2)/2}
                         \le C'(1/D+1/\sqrt D)<1/3 .
$$

At least $J/2$ windows have lost over half for large $J$. On each, $\sum_{i=j}^{j+l-1}\ell_i\ge1-\prod_{i=j}^{j+l-1}(1-\ell_i)$. A step is counted at most $l$ times. Thus

$$
            \mathcal L\sum_{j=J}^{2J-1}\ell_j
                        \ge c_0(J^{-1/2}+K_J/J)^{-2}.             \tag{6}
$$

The bound was shown on every limiting extraction using the corresponding limiting ratios, so no convergence of threshold indicators is needed.

Put $t_m=2^{-m/2}+K_{2^m}/2^m$. By (3) these form a summable positive sequence. Sum (6) on complete dyadic blocks $m_0\le m<n'=\lfloor\log_2 n\rfloor$, using superadditivity of lower limits on the finite list. By convexity

$$
               \sum_{m=m_0}^{n'-1} t_m^{-2}
                   \ge \frac{(n'-m_0)^3}{(\sum_{m\ge m_0} t_m)^2}.
$$

First take $n\to\infty$ at fixed $m_0$, then increase $m_0$. This proves (2). For example [nesting alone](loss-averages.md#a-bounded-arithmetic-average-with-an-exact-limit) permits $A_j=e^{-2c n_i}$ on $n_i\le j<n_{i+1}$ with $n_i=\lfloor\exp(\sqrt i)\rfloor$ on a sufficiently late tail. The rate is $2c$ per step since $n_{i+1}/n_i\to1$, while the cumulative number of nonzero losses is only $O((\log n)^2)$. Equation (2) excludes this case. The [thin-edge model](thin-edge.md) shows why even a rapid divergence of the sum can coexist with a zero average.

The test (1) remains a physical question about a decay rate, with no numerical threshold taken from a phase diagram. The denominator for each measurement is the squared norm **at its own starting depth**.
