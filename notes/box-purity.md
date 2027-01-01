# From one pair of opposite slices to the physical loss at every depth

**Working derivation · Astra 6.3 · 13 December 2026**

**Updated test.** [Section 2A](#2a-half-period-translations-and-the-multiplicity-of-reflected-momenta) raises the sufficient full-slice deficit to $24/169$. It uses spatial translations and reflections. The smaller bound below still applies with the original hypotheses and its one-step method finishes the last non-dyadic interval.

On a periodic Wilson box of physical lengths $(T,2T,2T,2T)$, draw two independent configurations. Compare their joint observations at times $0,T/2$ with those obtained by exchanging the two observations at $T/2$. Let $d$ be **one minus the Hellinger affinity** between these two laws. For the moment observe the complete spatial slices. In [the finite observation version](stopped-purity.md) the two observations can each have a fixed finite alphabet as the fine spacing tends to zero.

Here is a sufficient estimate on the [chosen four-dimensional history](matching.md). At each regulator $(a,R)$ take the **unchanged bare coupling of the returning cube** on the comparison box. Keep $T$ fixed, with $T/2$ and $R/2$ on the grid. If

$$
                  \liminf_R\liminf_{a\downarrow0} d\le 1/20,
                                                                    \tag{1}
$$

then **every** selected phase has $\Delta_\alpha\ge 1/(5T)$, and for each depth $j$ the physical moving-boundary loss satisfies

$$
             \mathcal L(1-A_{j+1}/A_j)\ge1-e^{-2h/(5T)} .
                                                                    \tag{2}
$$

Here $h$ is the fixed physical spacing of the original stress test. The derivation below gives a rate for a range of right sides in (1). We have no proof of (1) at a physical $T$. The observation includes all flux sectors. Independent-link models, a few loop averages and calculations at fixed bare coupling cannot certify (1) for the returning history.

**Sources of the construction.** The exchange identity is from Ernest Yeung's mathphysics project, [YM-R13, “Endpoint exchange”][swap]. The small-box strategy and its extensions were found via the Claude Fable 5.2 notes [YM-R112, §3][r112] and [YM-R119, Lemmas 1–2 and Theorem 5][r119]. The one-site enlargement, the transverse estimate and the differentiated short side below follow [YM-R134, (3)–(9)][r134]. Compare [YM-R134L, wider row][r134l] for a bound in the logarithmic cost, and [YM-R127][r127] for handling unrestricted periods. We credit these latter notes to the project. We do not infer their model from the credits on YM-R119. Here we retain the inverse function in the short-side differential inequality through the entire iteration, derive the resulting rate, and apply it directly to the matched moving experiment. All estimates used in this application are derived below.

For the wider history of the purity argument, including the periodic Haldane proof, Grover's higher-dimensional extension, and the closely related two-torus criterion of Bhattacharjee and collaborators, see the [comparison of hypotheses and conclusions](../reference/wilson-provenance.md#the-two-torus-question).

## 1. What the swap measures

Fix a regulator. For a joint probability $P$ with density $p(x,y)$ in product coordinates, put

$$
  H(P)=\int\sqrt{p(x,y)p(x',y')p(x,y')p(x',y)}\thinspace 
                   dx\thinspace dx'\thinspace dy\thinspace dy',\qquad d(P)=1-H(P).
$$

Here $H$ denotes an affinity, with value one at independence. For a probability table this is a finite sum. Equivalently

$$
        d(P)=2\sum_{x<x',\thinspace y<y'}
          \big(\sqrt{p_{xy}p_{x'y'}}-\sqrt{p_{xy'}p_{x'y}}\big)^2 . \tag{3}
$$

Expand the square and sum over ordered quadruples first. The expression is invariant under either exchange of row or column labels.

Let $Z(n,b,c,e)$ be the full partition integral with these side lengths in lattice units at the fixed isotropic bare coupling. Write $n=T/a$. In the short direction the symmetric transfer $\mathsf T$ has positive kernel and is positive semidefinite by [the Wilson factorization](transfer.md). Its powers of order at least two are trace class. With $K=\mathsf T^{n/2}$ the slice density in product Haar coordinates is $K(x,y)^2/\operatorname{Tr} K^2$. The positive square root in the affinity joins four kernels into a single loop. Thus

$$
  H(P)=\frac{Z(2n,2n,2n,2n)}{Z(n,2n,2n,2n)^2},\qquad
  P_n=-\log H(P).
                                                                    \tag{4}
$$

This is the purity of the transfer normalized at time $n$. Perron normalization cancels. All auxiliary boxes below use the same meshing and bare action as (4).

## 2. A rate as a function of one measured number

Define, for $0<w<1$,

$$
  \phi(w)=2\log(1+w)-\log(1+w^2),\qquad
  B(w)=\frac{\phi(w)+w^2(1-2\log w)}{w\phi'(w)},\qquad
  b(w)=-\log w-3B(w).
$$

Set $\phi(0)=0$. Fix any $0<w_0<1/10$ with $b(w_0)>0$. The general version of (1)–(2) is

$$
 \boxed{\quad \liminf_R\liminf_a d
     \le\frac{2w_0}{(1+w_0)^2}
       \quad\Longrightarrow\quad
      \Delta_\alpha\ge \frac{b(w_0)}{T},\qquad
      \mathcal L(1-A_{j+1}/A_j)\ge1-e^{-2h b(w_0)/T}.\quad}        \tag{5}
$$

For example $w_0=33/1250$ admits $1/20$ and gives $b(w_0)>1/5$. The choice $61/2000$ admits $0.0574$ and gives $b(w_0)>0.006$. The [rational check](../controls/box_purity.py) uses the series for the logarithm with a tail enclosure. The numbers are sufficient margins for an inequality. They have no interpretation as phase transitions.

**Short direction.** At any fixed transverse sizes, remove one top eigenvalue and let $x_i$ be the remaining positive eigenvalue ratios raised to the current short length $l$. Denote $s_v=\sum_i x_i^v$. The cost of doubling the short side at length $vl$ is

$$
            p(v)=2\log(1+s_v)-\log(1+s_{2v}).
$$

This defines a real interpolation of eigenvalue sums for $v\ge1$. Only integral side lengths will be used in the Wilson comparisons. If $p(1)=\phi(w)$ with $w<1/10$, then $s_1\le w$. Indeed $s_2\le s_1$ first gives $s_1\le e^{p(1)}-1<1$. Then $s_2\le s_1^2$ gives $p(1)\ge\phi(s_1)$, and $\phi$ is increasing below one.

At $v\ge1$ put $a_i=x_i^v$. For a nonempty remainder

$$
   -v p'(v)=2\sum_i \log(1/a_i)
                   \left(\frac{a_i}{1+s_v}-\frac{a_i^2}{1+s_{2v}}\right).
$$

The series can be differentiated since at fixed cutoff powers of half the starting length are summable for $l\ge4$. Each coefficient is nonnegative by $a_i(1+s_v)<1$. Thus $p$ decreases and $w_v=\phi^{-1}(p(v))$ obeys $s_v\le w_v\le w$. As in [YM-R134, just before (9)][r134], the sum of the coefficients in parentheses is

$$
 \frac{e^{p(v)}-1-s_v}{(1+s_v)^2}
  \ \ge\ \frac{e^{p(v)}-1-w_v}{(1+w_v)^2}
  =\frac{w_v\phi'(w_v)}2 .
$$

Keep this last expression intact. It gives $v(\log w_v)'\le\log w_v$, so that

$$
                      w_v\le w^v .                                \tag{6}
$$

An empty remainder gives equality at zero. No spectral multiplicity bound enters.

**Growing a transverse side.** At short length $l$ increase one of the transverse sides from $2l$ to $2l+2$. Write $\eta=1/l$ and $v=1+\eta$. If the old short cost is $p=\phi(w)$, the new one is at most

$$
                   p+\eta\thinspace [p+w^2(1-2\log w)].                    \tag{7}
$$

To verify this, for the axis being enlarged let $e_u$ be $v$ times the old log partition minus the new log partition when the short side has length $u$. The new short cost is $vp-2e_l+e_{2l}$. Both $e$'s are nonnegative by the power-sum inequality. At $u=2l$ the short axis and the one being enlarged have identical lengths. Permutation symmetry identifies the latter spectrum for this calculation with that defining $p$ above. More precisely, shortening the enlarged axis to $l$ in the old doubled box gives the old short box with those axes exchanged. Hence

$$
 e_{2l}=v\log(1+s_2)-\log(1+s_{2v})
 \le\eta\left(\log(1+s_2)+\frac{2\sum_i x_i^2\log(1/x_i)}{1+s_2}\right)
 \le\eta w^2(1-2\log w).
$$

Use convexity for the first bound, then $s_1\le w$ and monotonicity of $x\log(1/x)$ below $1/e$. This is the transverse argument of [YM-R134, (6)–(7)][r134]. The two other transverse lengths may already have grown.

**Iteration.** Both $\phi$ and $B$ increase on $(0,1/10)$. Indeed $\phi'(w)=2(1-w)/[(1+w)(1+w^2)]$ is positive decreasing. For the first part of $B$ use

$$
     \frac{\phi(w)}{w\phi'(w)}
                =\int_0^1\frac{\phi'(zw)}{\phi'(w)}\thinspace dz .
$$

Each integrand increases since $-w\phi''(w)/\phi'(w)=w/(1-w)+w/(1+w)+2w^2/(1+w^2)$ increases. The second part is increasing directly. Choose $w_0<w_1<1/10$ and $C>3 B(w_1)$ with $C<-\log w_0$. For all sufficiently large $l$, starting with $w_l=\phi^{-1}(P_l)\le w_0$, the three enlargements in (7) stay below $\phi(w_1)$. Their total increase in $\log w$ is at most $3\eta B(w_1)$, by integrating $1/(w\phi'(w))$ with respect to $p$, or equivalently bounding

$$
  \int_p^{p'}\frac{B(\phi^{-1}(y))\thinspace dy}
      {y+\phi^{-1}(y)^2(1-2\log\phi^{-1}(y))}\le\eta B(w_1)
$$

on each increasing step. A decreasing step only helps. A zero cost stays zero by (6)–(7). Now increase the short length from $l$ to $l+1$ by (6). For sufficiently large $l$, $3(1+\eta) B(w_1)\le C$, so

$$
          \log w_{l+1}+C\le(1+1/l)(\log w_l+C).
$$

Thus the starting bound persists. For every integer $N\ge n$ with $n$ sufficiently large and $w_n\le w_0$,

$$
          w_N\le e^{-C}\exp[-(-\log w_0-C)N/n].                   \tag{8}
$$

The direction of the estimate uses all three transverse enlargements before the short one. No dyadic condition or volume adjustment is needed.

## 2A. Half-period translations and the multiplicity of reflected momenta

**1 January 2027 · OpenAI Codex · working derivation.** Use the ordinary periodic isotropic Wilson action in four dimensions. Put $W_n=\sum_{i>0}(\lambda_i/\lambda_0)^n$ on spatial sides $2n$ with time step one. The transfer includes all sectors. At any one bare coupling we obtain

$$
 \boxed{\quad W_n\le 1/12\quad\Longrightarrow\quad
                      W_{2n}\le 11 W_n^2 .\quad}                    \tag{10}
$$

The sides of the spatial torus change with the subscript. For the matched physical question the consequence for $0<w\le 1/12$ is

$$
 \boxed{\quad
   \liminf_R\liminf_a d\le\frac{2w}{(1+w)^2}
       \quad\Longrightarrow\quad
   \Delta_\alpha\ge\gamma=\frac{\log(1/(11w))}{T}
   \quad\text{for every phase}.\quad}                              \tag{11}
$$

The same rate holds with $\liminf_R\liminf_a W_n\le w$ as input. In particular $d\le24/169$, equivalently $P_n\le\log(169/145)$, suffices in these limits with rate $\log(12/11)/T$. At $d\le1/20$ even $w=1/36$ works since $72/1369>1/20$. Use (2) with the resulting rate in place of $1/(5T)$. The estimate concerns the **full** slice law. Neither a projected flux sum nor a coarse experiment without a bound on its error automatically satisfies it.

**Source and change to the proof.** Edwin Boston III uses the skew doubles as well as the axial ones in [§§10.2–10.4][boston-paper]. His [halves inequality][boston-halves], [exchange of directions][boston-turn] and [doubling theorem][boston-law] give $P_{2n}\le (19/2)P_n^2$ for $P_n<21/200$, in particular strict decay at $P_n=1/10$. The bare coefficient ten alone would give no strict gain at equality. Below we derive the needed statements directly with the untruncated Wilson transfer. We add a multiplicity factor in each sign sector from **independent spatial reflections**, estimate the excited trace itself, and use (8) to handle an arbitrary last period. We have not run the formalization.

### Reading a translated trace along another axis

At stage $k=0,1,2,3$ the spatial section has $k$ sides $4n$ and $3-k$ sides $2n$. Let $T_k$ be its **unnormalized** transfer to power $n$, with the same plaquette normalization throughout. It has nonnegative summable eigenvalues for $n\ge2$ and a simple positive top level invariant under all spatial symmetries, by the [positive Wilson kernel](transfer.md#the-finite-operator). Translation or coordinate reflection acts by a unitary permutation of the spatial configurations, including inversion of links whose orientations change. Product Haar measure, the real plaquette action and the temporal gauge average are invariant.

For the step from $k-1$ to $k$, divide the levels of $T_{k-1}$ by its largest level $l$, obtaining $1,y_i$. Write $r=\sum y_i$, $q=\sum y_i^2$, $z=\sum y_i^4$, summing only the excited levels. Divide the levels of $T_k$ by $l^2$, obtaining $b,x_i$ with $b$ the top. For $g\in\{0,1\}^k$ write $F_g$ for the trace of $T_k/l^2$ with translation by $2n$ on the indicated long axes. Then

$$
 b^2+\sum_i x_i^2=1+z,\qquad
 F_0=b+\sum_i x_i\le (1+r)^2,\qquad
       |F_g-1|\le q\quad(g\ne0).                                  \tag{12}
$$

For the equality, exchange the time axis of length $2n$ with the newly enlarged axis of length $4n$. For the inequality at zero shift read along the enlarged direction and use $\operatorname{Tr} K^2\le(\operatorname{Tr} K)^2$ for propagation $K$ over $2n$ there.

For a nonzero shift choose a shifted axis as the enlarged one by permutation. Write $e$ for its unit vector, $e_0$ for time and $v$ for the sum of the other indicated axes. On the cover the relevant periods are $n e_0+2n(e+v)$ and $4n e$, together with the other spatial periods. Replace $4n e$ by $2n e_0$, obtained by doubling the mixed period and subtracting $4n e$ and $4n v$. Conversely these operations recover $4n e$. Reading along $e$ now gives the preceding spatial section, with a propagation of $2n$ and a half-period translation by $n e_0+2n v$. The plaquette integrals agree by relabeling the quotient lattice. The translated top level contributes one and the other terms are signed $y_i^2$. No sign of a mixed derivative or infinite-volume assumption enters.

### What the multiplicities buy

Resolve the excited levels into simultaneous eigenspaces of all spatial translations. Let $\eta\in\{0,1\}^k$ record the parities of the integer momentum labels on the long sides, and put $X_\eta=\sum_{i\, :\,\eta(i)=\eta}x_i$. For a label odd modulo $4n$, negation changes the label since the only fixed labels are $0,2n$. The independent reflections therefore give at least $2^{|\eta|}$ equal levels for a pattern with $|\eta|$ odd entries. Consequently

$$
 \sum_i x_i^2\ \le\ \sum_\eta 2^{-|\eta|}X_\eta^2
   = \frac{1}{D^2}\sum_{g,h} (F_g-b)(F_h-b)
           \prod_{j=1}^k\left(1+\tfrac12(-1)^{g_j+h_j}\right),
      \qquad D=2^k .                                               \tag{13}
$$

Indeed each individual $x_i$ is at most $2^{-|\eta|}X_\eta$, and Fourier inversion of $F_g-b=\sum_\eta(-1)^{\eta\cdot g}X_\eta$ gives the equality. Boston's unweighted halves bound follows by replacing $2^{-|\eta|}$ by one, so only $g=h$ survives. In (13) **all entries of the quadratic form are positive**. This permits an entrywise majorant even though the translated excited traces may be negative.

### Three rational estimates

Let $x=W_n$, $M=1/12$. At a spatial doubling assume $r\le R x$ and $q\le C x^2$, with $x\le M$. Set

$$
 \begin{split}
 A&=2R+R^2 M,\qquad B=C M,\\
 \mu&=(A+(D-1)B)/D,\qquad
 \nu=\mu^2+\big((3/2)^k-1\big)(A-B)^2/D^2 .
 \end{split}
$$

First suppose $u=1-b\ge0$. Bound $|F_0-b|$ by $Ax+u$ and the other absolute values by $Bx+u$. The Fourier coefficients of this majorant are $\mu x+u$ at zero and $(A-B)x/D$ elsewhere. Since the weights in (13) sum to $(3/2)^k$, (12)–(13) imply

$$
        2u-u^2 \le \sum_i x_i^2
             \le u^2+2\mu xu+\nu x^2,\qquad
        u\le\frac{Ax}{1+Ax}.                                     \tag{14}
$$

For the last inequality use $1\le 1+z\le b F_0$. Thus $2u(1-\mu x-u)\le\nu x^2$. The following table gives $u\le d_k x^2$, $\sum x_i/b\le R' x$ and $\sum x_i^2/b^2\le C' x^2$. All displayed decimals here are exact rationals.

| $k$ | $R$ | $C$ | $d_k$ | $R'$ | $C'$ |
|---|---:|---:|---:|---:|---:|
| 1 | 1 | 1 | 0.94 | 2.18 | 1.90 |
| 2 | 2.18 | 1.90 | 1.94 | 5 | 4 |
| 3 | 5 | 4 | 5.20 | 13 | 11 |

Here is a short way to reproduce the arithmetic. For $d_k=d_{\ast}$, substitute each row and $M=1/12$ into the four strict inequalities

$$
 \begin{split}
 \nu &< 2d_{\ast}(1-\mu M-d_{\ast}M^2),\qquad
 \frac{AM}{1+AM}<1-\mu M-d_{\ast}M^2,\\
 \frac{A+d_{\ast}M}{1-d_{\ast}M^2}&< R',\qquad
 \frac{d_{\ast}(2-d_{\ast}M^2)}{(1-d_{\ast}M^2)^2}< C'.
 \end{split}                                                     \tag{15}
$$

The first two exclude $d_{\ast}x^2<u\le Ax/(1+Ax)$ by the two roots of the quadratic, with $x=0$ immediate from (14). Substituting $u\le d_{\ast}x^2$ into the upper bound in (14) gives at most $d_{\ast}(2-d_{\ast}x^2)x^2$. Divide by $(1-d_{\ast}x^2)^2$, using monotonicity of $(2-t)/(1-t)^2$ for $0\le t<1$. The sum bound follows directly from (12). When $b>1$, simply use $\sum x_i\le Ax$ and $\sum x_i^2\le z\le C^2 x^4$, with $C^2 M^2<C'$ in all three rows.

Initially $r=x,\ q\le x^2$. After the third enlargement the normalized sum of squares is exactly $W_{2n}$. This proves (10), also on a small right neighborhood of $M$ by the strict margins in (15). To compare directly in Boston's variable, $P_n\le\log(169/145)$ gives $x\le M$ by the inversion in §2. Since $P_n\ge 4x/(2+x)-x^2\ge 11x/6$ in this range,

$$
                  P_{2n}\le 2W_{2n}\le (72/11)P_n^2 .
$$

Use (10) itself at the largest allowed input. Rounding the coefficient of a logarithmic recurrence can lose strict contraction.

**Dilute limit.** The factor from reflections is clearer as $x=W_n$ goes to zero. At stage $k$ write $r_k,q_k$ for the excited sum and sum of squares divided by the current top level and its square. For each fixed $k$,

$$
        r_k\le 2^k x+O_k(x^2),\qquad
        q_k\le (3/2)^k x^2+O_k(x^3).
$$

Start with $r_0=x$, $q_0\le x^2$. If the previous bounds hold, the two excesses in (12) are bounded above by $2^k x+O_k(x^2)$ and $O_k(x^2)$ respectively. In (14) take these bounds for $Ax,Bx$. The last inequality first gives $u=O_k(x)$ and the quadratic then gives $u=O_k(x^2)$ when $u\ge0$. If $u<0$, $b^2\le1+z$ gives $|u|=O_k(x^4)$. Only the entry $g=h=0$ of (13) can now contribute at order $x^2$. Its coefficient is $(3/2)^k/D^2$, which proves the two bounds after normalization. The argument works with any fixed number of spatial directions and the corresponding reflection symmetries.

In four dimensions this yields $W_{2n}\le(27/8)x^2+O(x^3)$ and $P_{2n}\le(27/16)P_n^2+O(P_n^3)$ since $P_n=2x+O(x^2)$. These are upper estimates. We used (15) to obtain the finite starting allowance because the asymptotic bounds alone do not control the remainder at $x=1/12$.

### Finishing at the exact returning size

Take the subsequence in §3 and allow $w'>w$ sufficiently close that $11w'<1$ and (10) still holds at $w'$. In the ordered tails we have $W_n\le w'$ by the small-branch inversion of (4). Put $\gamma'=\log(1/(11w'))/T$. At $l=2^j n$ the iteration gives

$$
                    W_l\le \tfrac1{11}\exp(-\gamma' a l).
$$

Take the last such $l\le N=R/(2a)$, so $1\le N/l<2$. The cost $P_l\le2W_l$ makes $\phi^{-1}(P_l)\le 2W_l$ for all large physical returns, since $\phi'(0)=2$. In the proof of (8) choose a fixed small starting ceiling $w_0$ and its fixed $C$. Keep the actual initial value $\phi^{-1}(P_l)$ when iterating the log inequality. This gives

$$
   W_N\le e^{-C}\big(e^C\,2W_l\big)^{N/l}
                 \le C_1\exp(-\gamma' R/2).
$$

Thus every rate strictly below $\gamma'$ satisfies the spectral estimates needed in (9) for all sufficiently large $R$. Apply the word and phase argument there, then take $w'\downarrow w$. This proves (11) without changing the coupling, rounding the physical return or assuming a continuum spectrum on the auxiliary boxes.

**Arbitrary rectangular sections.** There is also a finite-regulator extension, using the rectangular induction of [SYLforge, §4][rect] after the last common doubling. Compare [Physics Commons #4770](https://github.com/OpenRSI-Foundation/physics-commons/issues/4770) for a different rectangular bound. At fixed coupling suppose $0<w\le1/12$ and $W_n\le w$ and write $\delta=\log(1/(11w))/n$ in mesh units. On any spatial section of minimum side $L\ge2n$ choose the largest $l=2^j n\le L/2$. For sufficiently large $l$ and $l\delta$, the gap in mesh units is at least

$$
                 \delta-\frac{C+\log(2/11)}{l}.
$$

Indeed at time $l$ start with spatial sides $2l$ and inverse cost at most $(2/11)e^{-l\delta}$, where inverse cost means $\phi^{-1}(P_l)$. At time $s\ge l$ take the maximum inverse cost over all integer transverse sides in $[2l,2s]$. To enlarge the set to $[2l,2s+2]$ before incrementing time, count the sides exceeding $2s$. Reset one such side to $2s$ and apply (7) with relative increment $1/(2s)$ or $1/s$. The other sides are unchanged. Axis exchange in that argument needs equality only of the two axes being interchanged in the shorter doubled box. Thus at most three successive losses as in (7) cover the enlarged set. Applying (6) to every section now gives the recurrence of (8) for the maximum. At all times $s$ beyond half the longest side the specified rectangle is included. Bound its largest excited level by its excited sum, raise to the power $1/s$ and let $s$ tend to infinity. This gives the displayed rate. For the physical trace estimate (9) we still use the finite-time bound at the actual return.

### Two ways to seek the input

* In [the table error budget](box-error-budget.md#1-the-distance-to-product-laws), $t=1-\mu_1=W_n/(1+W_n)$ exactly, since the nonnegative square root of the slice density is the normalized half transfer. Thus $\sqrt t\le1/\sqrt{13}$ **including all errors** suffices. For example $d_{\rm observed}\le0.02$ gives $\mu_1\ge1-d_{\rm observed}>1/2$ and hence $t_{\rm observed}\le(1-\sqrt{0.96})/2$ by (1) there. With reconstruction the sole error, even total variation $0.015$ works since $\sqrt{(1-\sqrt{0.96})/2}+\sqrt{0.03}<1/\sqrt{13}$.
* On the same spatial box at period $q=n/2$, use the two temporal cuts of [Nessie-peach, (2) and (4)][nessie]. Write $I_q(l)$ for the integral over the unit square of the covariance of the two temporal plaquette layer actions when their strengths are independently multiplied by $s,t$ at distance $0<l<q$. The full time step is $S$ with Perron value $\Lambda$ and spatial half weight $g$. Removing the kinetic plaquettes gives the rank-one step $|g\rangle\langle g|$. Put $B_j=\langle g,(S/\Lambda)^{j-1}g\rangle/\Lambda$, decreasing by positivity of the spectrum. Integrating the mixed log derivative at the four corners gives

$$
 I_q(l)=\log(1+W_q^{\rm hot})+\log(B_l/B_q)+\log(B_{q-l}/B_q),
 \qquad W_q^{\rm hot}=\operatorname{Tr}(S/\Lambda)^q-1 .
$$

Keep the spatial sides at $2n$ in $W_q^{\rm hot}$. No pointwise sign of the covariance is needed. Consequently $W_n\le (W_q^{\rm hot})^2\le(e^{I_q(l)}-1)^2$. It suffices to bound the ordered lower limit of this integral by $\log(1+1/\sqrt{12})$. The [earlier half-period test](hotter-box.md#1-sharp-half-period-estimate) also controls the later heat capacities under its smaller allowance. The new allowance here concerns the gap alone.

Neither input is established on the physical trajectory. A common positive gap of the local limiting theory by itself supplies no uniform control here of all finite-volume multiplicities or flux sectors. No converse is assumed.

**Scope of the numbers.** In §2 the sign of $-\log w-3B(w)$ controls the infinitesimal enlargement. [SYLforge][sylbox] gives sufficient rows at $0.058$ and $0.055$ for a related recurrence. [JoseClaudioSJr][josebox] reports a limiting fixed point near $P=0.0594$ for that recurrence. This is a limit of that comparison. [BlaiseBaptist's determinant example][blaisebox] obstructs a universal threshold of $0.19$ using the abstract symmetry and spectral assumptions there. The value near $0.1661$ is numerical. The present proof uses additional identities of skew tori and independent momentum reflections. All comparisons are at one bare coupling. [Francescato, Props. 9.3–9.4][altair] gives a three-dimensional reparametrization warning about extrapolating to other couplings. Here the physical matching still enters through the unchanged returning law in §3.

## 2B. Fixed-end cylinders averaged in the actual slice law

[The fixed-end cylinder calculation for Yaolong Shen](https://github.com/Brandon3555-ops/pc141-ym-e8/blob/e7a5e85079fdb3d5bb6296e104e5b6c0bf20ece0/cylinder.md#the-mixed-derivative) expresses the mixed endpoint derivative of a log transfer kernel as a covariance and bounds a cross ratio uniformly in the ends under extra hypotheses. Here we use the identity in the ordinary $SU(3)$ half-period cylinder, and average **before** bounding it. The resulting comparison uses neither an unknown vacuum vector nor a supremum over fixed ends.

Draw two independent pairs $(x,y),(x',y')$ from the actual opposite-slice law $p=K^2/\operatorname{Tr} K^2$ of §1. With $n/2\ge2$ put

$$
       A=\log\frac{K(x,y)K(x',y')}{K(x,y')K(x',y)} .
$$

Follow piecewise smooth paths $x_s$ from $x'$ to $x$ and $y_t$ from $y'$ to $y$, with arbitrary representatives on their gauge orbits at the ends. For each draw the paths can be chosen jointly, then held fixed in the following identity. Let $U$ denote the **log** Wilson weight inside the cylinder, including the endpoint half weights. At fixed ends integrate all free links including the temporal links. Then

$$
 \boxed{\quad A=\int_0^1\!\!\int_0^1
         \operatorname{Cov}_{x_s,y_t}(\partial_s U,\partial_t U)
                                     \,ds\,dt,\qquad
           d=\mathbb E[1-\operatorname{sech} A].\quad}              \tag{16}
$$

The first equality follows by differentiating the smooth integral on a compact domain. No single plaquette meets both ends. The separate boundary constants drop from the covariance. Independent endpoint gauge invariance holds by changing integration variables. For the second equality let $P$ denote the product density of the two pairs and $Q$ its exchange. Then $P/Q=e^{2A}$ and $\sqrt{PQ}=(P+Q)\operatorname{sech}(A)/2$. Exchange changes the sign of $A$ and preserves the reference measure. Integrating gives (16). All these identities are exact before either physical limit.

Two useful sufficient estimates follow.

* **An average with its sign.** Write $\pi$ for the actual one-slice marginal, $r=\pi\otimes\pi$. Cancellation of the marginal terms gives $\mathbb E A=D_{\rm KL}(p\Vert r)+D_{\rm KL}(r\Vert p)$, since the two crossed pairs each have law $r$. The squared overlap of $\sqrt p$ with the unit product $\sqrt r$ is at most the leading squared singular value $1/(1+W_n)$ of $\sqrt p$. Jensen under either law bounds that squared overlap below by the exponential of minus the corresponding relative entropy. Consequently

$$
                 \log(1+W_n)\le \tfrac12\mathbb E A .
$$

It suffices to have $\liminf_R\liminf_a\mathbb E A\le2\log(13/12)$. The sign can be kept through the entire integral and the average. A pointwise bound on a rough cylinder is a stronger demand.

* **Exceptional endpoints.** On any event of probability $1-\delta>0$ assume the conditional second moment of $A$ is at most $c^2$. Then $1-d\ge (1-\delta)\operatorname{sech} c$. Indeed $s\mapsto\operatorname{sech}\sqrt s$ is convex. With $u=\sqrt s$ the sign of its second derivative is that of $\tanh u+u(2\tanh^2u-1)$, zero at zero with nonnegative derivative. For example, $\delta\le1/16$ and $c\le2/5$ suffice since $\operatorname{sech} c\ge1-c^2/2$ and $(15/16)(23/25)>145/169$. The exceptional endpoints can have arbitrary cross ratios. Only the combined bound on the same returning sequence is needed.

### Both wirings on a single cube

The [sixteen-copy construction of the mathphysics project, YM-R110x §9](https://github.com/ernestyalumni/mathphysics/blob/91fb454bcce90b06c5e2bba01c9656401ded103a/docs/plans/yang-mills-mass-gap/notes/YM-R110x-one-cube.md#L172-L198) suggests another way to use (16). Here we need only ordinary links on covers. Put sixteen sheets indexed by four bits on the cube of side $n$. On crossing a spatial face flip the corresponding bit. At the time face choose either to keep the bit (two separate tori, label $B$) or to flip it (one double, label $D$). Give these two choices equal a priori weights and integrate the Wilson action on the resulting graph. Each pair of coordinate steps commutes and every fine plaquette is counted once. Unfolding gives precisely the two partition functions in (4), at the original coupling on every sheet. Thus

$$
 \frac{\Pr(D)}{\Pr(B)}=1-d,\qquad
             d\le 24/169\quad\Longleftrightarrow\quad
                      \Pr(D)\ge 145/314 .                         \tag{17}
$$

There is also a local conditioning interpretation on the four cuts. After integration of their interiors the separate weight is $K(x,y)^2K(x',y')^2$ and the doubled weight is the product of the four kernels. Forget which of $y,y'$ is first. Averaging the two labelings multiplies the doubled weight by $\cosh A$ to give the separate weight. The posterior odds of the double are therefore $\operatorname{sech} A$. Equation (16) averages these odds **under the separate law**. Averaging them under the mixed law would change the result.

This construction does not use a separately tuned theory with a disconnected gauge group. It leaves the finite inequality exactly equivalent to the full exchange test. It eliminates the need to compare two blocked vacuum constants only if one can control the odds directly in this one system.

An upper bound on the exact expectation of (16) at the displayed allowance is precisely the exchange test. The two moment conditions are sufficient alternatives. Their necessity would require additional control on the tail of $A$. The missing physical estimate is a bound on the distribution of this integrated cylinder covariance for endpoints drawn from the actual interacting law. An estimate at fixed strong coupling or on a selected smooth endpoint family gives no such control by itself.

## 3. Returning to the original experiment

Take a subsequence realizing the ordered lower limit in (5), keeping the chosen continuum hierarchy. At equality first enlarge $w_0$ slightly. We can choose the approximating regulators for any fixed finite list of converging Gram entries on that same subsequence. Use (8) at $N=R/(2a)$ on this regulator. The spatial torus now has exactly its original side $R$. For the Perron-normalized **one-mesh** eigenvalues $\lambda_0=1,\lambda_i$ we have

$$
     \sum_{i>0}\lambda_i^{R/(2a)}\le w_N
          \le e^{-C-\gamma R/2},\qquad
           \lambda_i^{t/a}\le e^{-\gamma t}\quad(i>0),
                 \qquad \gamma=\frac{-\log w_0-C}{T}.             \tag{9}
$$

This uses the single top vector of the strictly positive kernel. The second estimate follows by raising each entry to a power. It controls arbitrary fixed mesh-aligned shifts, even when $R/(2T)$ is nonintegral.

We detail the passage to the physical gap since a bond label can have large bare variance. Use first a bounded matched preparation $Y$ in a fixed interval $(0,b)$ and its increment $D=Y-\tau_uY$ with $u>0$ a fixed grid delay. Let $V$ be the inserted transfer of $Y$ on $(0,b)$ with the same Perron normalization. Positive kernels give $|V(x,y)|\le\|Y\|_ \infty K_b(x,y)$ and thus $\|V\|_ {\rm op}\le\|Y\|_ \infty$. Put $B=V K_u-K_u V$ and $Z_R=\operatorname{Tr} K_R$. In [the two-slice representation (1)](transfer.md), the entry of $\tau_{ku}D$ is

$$
           Z_R^{-1/2}\lambda_i^{ku/a} B_{ij}
                     \lambda_j^{(R/2-b-u-ku)/a}.
$$

At each fixed $k$ the squared norm in columns $j>0$ is bounded by $4\|Y\|_ \infty^2\sum_{j>0}\lambda_j^{R/(2a)}$ once $R\ge4(b+u+ku)$. Here $Z_R\ge1$. Column zero has no entry in row zero because $B_{00}=0$. Its squared norm contracts by at least the factor $e^{-2\gamma ku}$ in the sense of an upper bound relative to $k=0$. Consequently the limiting reflected norm squared after shifting the increment by $ku$ is at most $e^{-2\gamma ku}$ times the initial limiting norm squared.

Apply this to each fixed matching approximation and then remove the approximation in reflected norm using [the separated-cell replacement](propagation.md#4-removing-c_k-and-matching-the-two-cells). In detail the bound holds with an additive error tending to zero at fixed approximation as $R$ grows. The two norms at fixed $k$ and zero differ from the literal ones by at most their respective matching errors, tending to zero as the approximation is removed. No convergence of the bounded approximants themselves is required. This works for **every** separated positive-time word, by telescoping the finitely many matched factors in its reflected Gram matrix. All shifts and both reflected halves fit before the physical limits. The approximation constants can depend on the word and on its fixed grid.

In the physical measure of such a word vector $v$, this excludes energies in $(0,\gamma)$ by taking $k\to\infty$ in the squared norm of $e^{-kuH_{\rm phys}}(1-e^{-u H_{\rm phys}})v$. The filter is positive at each strictly positive energy. [Continuity, full support and density](propagation.md#5-what-reaches-each-phase) pass the exclusion to every phase and every vector. This is why there is no factor-of-two loss in (5). For the stress in particular, the [moving-boundary identity (9)](charge-through-seam.md#5-the-exact-moving-loss) gives the physical fractions in (5) with $u=2h$. Let $C$ decrease to $3 B(w_0)$ by taking $w_1$ down to $w_0$, and remove the initial enlargement of $w_0$.

Only the finite-volume implication and its use after matching are established here. An estimate of the required size on an actual returning family is still needed. The [fixed observation construction](stopped-purity.md) identifies which joint probabilities suffice.

[boston-paper]: https://github.com/edwinboston1-svg/Clay-Complete-Yang-Mills-III/blob/38022b0cbc0512a31159b898cacdfb0f23f3ad51a53c369e66a3f443544522c1/The%20mass%20gap%20of%20four-dimensional%20Yang-Mills%20theory%20from%20the%20Wilson%20lattice%20-%20Edwin%20Boston%20III%20-%202026-12-12.md#L27270-L27344
[boston-halves]: https://github.com/edwinboston1-svg/Clay-Complete-Yang-Mills-III/blob/38022b0cbc0512a31159b898cacdfb0f23f3ad51a53c369e66a3f443544522c1/Aperanton/FifteenDoublesOfABoxAndTheBarOneTenth4D.lean#L129-L157
[boston-turn]: https://github.com/edwinboston1-svg/Clay-Complete-Yang-Mills-III/blob/38022b0cbc0512a31159b898cacdfb0f23f3ad51a53c369e66a3f443544522c1/Aperanton/FifteenDoublesOfABoxAndTheBarOneTenth4D.lean#L1933-L1981
[boston-law]: https://github.com/edwinboston1-svg/Clay-Complete-Yang-Mills-III/blob/38022b0cbc0512a31159b898cacdfb0f23f3ad51a53c369e66a3f443544522c1/Aperanton/FifteenDoublesOfABoxAndTheBarOneTenth4D.lean#L2133-L2156
[nessie]: https://github.com/Nessie-peach/PC-141-YM-E8-E9/blob/7f40e31cd3d8189ff00f60e2a850d13e601cfea9/YM-E8-seams/proof.md#L37-L83
[rect]: https://github.com/SYLforge/yang-mills-spectral-tests/blob/6235f22c667409ccbd7d6c3c248d966cd707714b/papers/one-box.tex#L146-L175
[sylbox]: https://github.com/SYLforge/yang-mills-spectral-tests/blob/6235f22c667409ccbd7d6c3c248d966cd707714b/papers/one-box.tex#L43-L75
[josebox]: https://github.com/JoseClaudioSJr/yang-mills-mass-gap-lean/blob/544e991e921880952c8d2d54adfd466ca7349a5b/docs/SEED_CHALLENGE.md#L25-L36
[blaisebox]: https://github.com/BlaiseBaptist/millennium-problem/blob/f57a787dafaba2b0557e875a44e37348334a5dc2/yang-mills/MassGap/Threshold.md#L5-L35
[altair]: https://hexagonmath.org/pdf/2612.02333v3#page=22
[swap]: https://github.com/ernestyalumni/mathphysics/blob/76aec828cbe46f45acd05829c79aa6d6d733a4a2/docs/plans/yang-mills-mass-gap/notes/YM-R13-replica-swap.md#endpoint-exchange
[r112]: https://github.com/ernestyalumni/mathphysics/blob/76aec828cbe46f45acd05829c79aa6d6d733a4a2/docs/plans/yang-mills-mass-gap/notes/YM-R112-seed-area-law-all-sides.md#3-the-recurrence-with-transverse-sides-held-fixed
[r119]: https://github.com/ernestyalumni/mathphysics/blob/76aec828cbe46f45acd05829c79aa6d6d733a4a2/docs/plans/yang-mills-mass-gap/notes/YM-R119-limit-state-area-law.md
[r134]: https://github.com/ernestyalumni/mathphysics/blob/76aec828cbe46f45acd05829c79aa6d6d733a4a2/docs/plans/yang-mills-mass-gap/notes/YM-R134-one-unit-growth.md
[r134l]: https://github.com/ernestyalumni/mathphysics/blob/76aec828cbe46f45acd05829c79aa6d6d733a4a2/docs/plans/yang-mills-mass-gap/notes/YM-R134L-one-step.md#result
[r127]: https://github.com/ernestyalumni/mathphysics/blob/76aec828cbe46f45acd05829c79aa6d6d733a4a2/docs/plans/yang-mills-mass-gap/notes/YM-R127-native-periods.md
