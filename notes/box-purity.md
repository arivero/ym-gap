# From one pair of opposite slices to the physical loss at every depth

**Working derivation · Astra 6.3 · 13 December 2026** · OpenAI Codex extension, 1 January 2027 · [PDF](box-purity.pdf)

**Updated test.** [Section 2A](#2a-half-period-translations-and-the-multiplicity-of-reflected-momenta) raises the sufficient full-slice deficit to $1120/7569$. It uses Boston's momentum reflections and the joint signs of successive translated traces. [Adaptive doubling](#adaptive-doubling-and-the-fourth-moment) gives $P_{32L}<0.008$ from $P_L\le0.160$ and a [conditional physical rate](#two-physical-consequences-with-different-hypotheses) above $0.13969/T$ at that input. The smaller bound below still applies with the original hypotheses and its one-step method finishes the last non-dyadic interval.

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

**1 January 2027 · OpenAI Codex · working derivation.** Use the ordinary periodic isotropic Wilson action in four dimensions. Put $W_n=\sum_{i>0}(\lambda_i/\lambda_0)^n$ on spatial sides $2n$ with time step one. The transfer includes all sectors. At any one bare coupling,

$$
 \boxed{\quad W_n\le M\quad\Longrightarrow\quad W_{2n}\le c_M W_n^2,\qquad
 (M,c_M)=\left(\frac7{80},\frac{874}{875}\frac{80}7\right)
       \ \text{or}\ \left(\frac1{12},11\right).\quad}              \tag{10}
$$

The sides of the spatial torus change with the subscript. For the matched physical question the consequence for $0<w\le M$ is

$$
 \boxed{\quad
   \liminf_R\liminf_a d\le\frac{2w}{(1+w)^2}
       \quad\Longrightarrow\quad
   \Delta_\alpha\ge\gamma=\frac{\log(1/(c_M w))}{T}
   \quad\text{for every phase}.\quad}                              \tag{11}
$$

The same rate holds with $\liminf_R\liminf_a W_n\le w$ as input. For $M=7/80$ the endpoint allowance is $d\le1120/7569$, equivalently $P_n\le\log(7569/6449)$, with rate $\log(875/874)/T$. The smaller row $M=1/12$ retains a better rate at $d\le24/169$, namely $\log(12/11)/T$. At $d\le1/20$ even $w=1/36$ works since $72/1369>1/20$. Use (2) with the resulting rate in place of $1/(5T)$. The estimate concerns the **full** slice law. Neither a projected flux sum nor a coarse experiment without a bound on its error automatically satisfies it.

**Attribution and correction.** Edwin Boston III uses the skew doubles as well as the axial ones in [§§10.2–10.4][boston-paper]. His [halves inequality][boston-halves], [exchange of directions][boston-turn] and [doubling theorem][boston-law] give $P_{2n}\le (19/2)P_n^2$ for $P_n<21/200$. Our first account missed two later modules in the same archive. His [odd-side calculation][boston-odd] already gives the full reflection factor and the positive kernel in (13). His [mirror theorem][boston-mirror] gives $P_{2n}\le(32/5)P_n^2$ for $P_n<31/200$. This last allowance exceeds our earlier $\log(169/145)$.

We work directly with the untruncated Wilson transfer. The further step in the larger allowance of (10) is to keep track of the **joint signs inherited from the preceding section** in (13a), instead of bounding each translated sum separately. The argument uses more structure than the individual sign bounds in [Boston's abstract step][boston-step]. It does not extend his general theory of changes of scale. We have read the sources without running the formalization.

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

Indeed each individual $x_i$ is at most $2^{-|\eta|}X_\eta$, and Fourier inversion of $F_g-b=\sum_\eta(-1)^{\eta\cdot g}X_\eta$ gives the equality. Boston's earlier unweighted halves bound follows by replacing $2^{-|\eta|}$ by one, so only $g=h$ survives. In (13) **all entries of the quadratic form are positive**. This permits an entrywise majorant even though the translated excited traces may be negative.

### Three rational estimates

**Keeping the preceding signs.** The different skew traces in (12) are not arbitrary points of the allowed interval. They all sample **one** preceding spectrum. In passing from $k-1$ to $k$, resolve the old squared excited weights $y_i^2$ by their sign patterns on the $k-1$ long axes. Within this step let $q_0$ denote the part with no negative signs on those axes. The sign of a translation by $n$ on the selected old short axis can still be either sign.

Use $x=W_n/M\le1$ with $M$ fixed for the three enlargements. Assume $r\le R x,\ q\le C x^2,\ q_0\le H x^2$ with $H\le C$. Write $A=2R+R^2$, $D=2^k$ and $t_g=F_g-1$ for $g\ne0$. For $k=1,2,3$ take the corresponding entries of the ordered lists below.

$$
 \begin{split}
 \sum_{g\ne0} t_g &\le B_0 x^2,\qquad
       B_0\in\{C,\ 2H+C,\ 5H+2C\},\\
 \sum_{g\ne0}3^{-|g|}t_g &\le B_1 x^2,\qquad
       B_1\in\{C/3,\ (2H+5C)/9,\ (11H+26C)/27\}.
 \end{split}                                                     \tag{13a}
$$

To see the constraint, choose one of the shifted axes in each $g$ for the exchange in (12). By permutation of the $k$ long axes the value depends only on $j=|g|$. Always identify the chosen direction with the same new side and average over the placements of the other $j-1$ shifts among the preceding long axes. In every case the old short-axis shift is the same. For an old state odd on $p$ of the long sides the coefficient is its short-axis sign times the mean product of $j-1$ signs drawn without replacement from $k-1$ signs with $p$ minuses. At $k=3$ these means for $j=1,2,3$ are

$$
 \begin{array}{c|rrr}
 p&1&2&3\\ \hline
 0&1&1&1\\
 1&1&0&-1\\
 2&1&-1&1
 \end{array}
$$

The row sums with multiplicities $(3,3,1)$ are $7,2,1$. With weights $(1,1/3,1/27)$ they are $(37,26,19)/27$. Thus the entire nontrivial part costs at most $2(q-q_0)$ or $26(q-q_0)/27$. At $k=2$ the two rows are $(1,1),(1,-1)$ with multiplicities $(2,1)$ and weights $(2/3,1/9)$. This proves (13a), including the singleton case. Using only $|t_g|\le q$ on each term would replace $H$ by $C$.

Define

$$
 \mu=\frac{A+B_0}{D},\qquad
 \nu=(3/8)^k\left[A^2+2 A B_1+
               \big((D-2)(4/3)^k+1\big)C^2\right].
$$

For $u=1-b\ge0$, (12)–(13) imply

$$
        2u-u^2 \le \sum_i x_i^2
             \le u^2+2\mu xu+\nu x^2,\qquad
        u\le\frac{Ax}{1+Ax}.                                     \tag{14}
$$

For the upper bound first increase $F_0-1$ to $Ax$. This is legitimate even with signed entries. Increasing $F_0$ adds the same nonnegative amount to every Fourier coefficient $X_\eta$, which was already nonnegative. Now write the vector of excited traces as the constant $u$ plus $(Ax,(t_g)_{g\ne0})$. The constant term costs $u^2$, and the linear term uses the unweighted sum in (13a). In the remaining quadratic form the kernel is $(3/8)^k 3^{-|g+h|}$, with addition modulo two. The row at zero uses the weighted sum in (13a). For the block with both indices nonzero use $|t_g|\le Cx^2$ and sum the kernel, subtracting two rows from the full sum and restoring the corner. Use $x^4\le x^3\le x^2$. The final bound in (14) follows from $1\le 1+z\le b F_0$.

**Reproducible rational certificate.** Start each run with $(R,C,H)=(M,M^2,M^2)$. In each row use the preceding outputs as inputs. All decimals are exact. The letter $d_k$ bounds the loss of the leading level, independently of the swap deficit $d$.

| $M$ | $k$ | $d_k$ | $R'$ | $C'$ | $H'$ |
|---|---:|---:|---:|---:|---:|
| $7/80$ | 1 | .007176 | .191205 | .014509 | .010624 |
| | 2 | .014985 | .441 | .0307 | .0173 |
| | 3 | .041 | 1.166 | .0874 | .041 |
| $1/12$ | 1 | $.94/144$ | $2.18/12$ | $1.90/144$ | $1.90/144$ |
| | 2 | $1.94/144$ | $5/12$ | $4/144$ | $4/144$ |
| | 3 | $5.20/144$ | $13/12$ | $11/144$ | $11/144$ |

For $v=d_k$ the rational checks are

$$
 \begin{split}
 \nu &< 2v(1-\mu-v),\qquad
 \frac{A}{1+A}<1-\mu-v,\\
 \frac{A+v}{1-v}&< R',\qquad
 \frac{v(2-v)}{(1-v)^2}< C',\qquad
 \left(\frac{\mu+v}{1-v}\right)^2 < H',\qquad C^2<H'.
 \end{split}                                                     \tag{15}
$$

For example the first row has $\mu=609/6400$, $\nu=527681/40960000$ and $2v(1-\mu-v)-\nu=7850143/16000000000000$. The first two inequalities exclude $vx^2<u\le Ax/(1+Ax)$ by the two roots of the quadratic in (14), with $x=0$ immediate. Substitution in the upper bound gives $\sum x_i^2\le v(2-v)x^2$. The trivial Fourier coefficient is at most $u+\mu x$. Its square bounds the sum of squares in that class. Divide the three bounds by the appropriate powers of $b\ge1-v$ to get the output bounds $R^{\prime}x,C^{\prime}x^2,H^{\prime}x^2$. When $b>1$, use $\sum x_i\le Ax$ and $\sum x_i^2\le z\le C^2x^4$.

After the third enlargement the normalized sum of squares is exactly $W_{2n}$. Thus $W_{2n}\le C_3^{\prime}(W_n/M)^2$, also on a small right neighborhood of each $M$ by the strict margins in (15) and continuity of the input bounds. This proves the two displayed rows of (10). The larger allowance suffices already for $P_n\le4/25$ since $\log(7569/6449)>2(y+y^3/3)>4/25$ with $y=1120/14018$.

### Adaptive doubling and the fourth moment

[José Cláudio's 1 January comment][jc-adaptive] gives the following improvement over the [fixed certificate at 2153a5e][fixed-box]. We reconstruct it independently using (12), (13) and the shared signs behind (13a). Here $L=n$ in lattice units, $P$ is the **log** defect (4), and $W$ is the normalized excited sum on the corresponding section. At unchanged coupling,

$$
 P_L\le 4/25\quad\Longrightarrow\quad
 P_{32L}\le 2W_{32L}\le
 \frac{166613911519}{25000000000000}<\frac1{125}.                 \tag{15a}
$$

The distinction between initial bounds matters. The small-branch inversion in §2 gives $W_L\le0.087419$ since $\phi(0.087418)<0.160<\phi(0.087419)$. Starting at $7/80$ instead gives $2W_{32L}\le0.00931252911022$ by the same calculation. That estimate misses $0.008$. Both paths use the full spectrum.

**Which signs can vary together?** At each doubling reset $(R,C,H)=(w,w^2,w^2)$ for the current upper bound $w$ on $W$. Use $x=1$ throughout its three spatial enlargements. At step $k$ put $m_{p,s}$ equal to the old squared excited mass with $p$ odd long labels and sign $s=\pm1$ on the selected old short axis. Use the outer polytope

$$
 m_{p,s}\ge0,\qquad q=\sum_{p=0}^{k-1}\sum_s m_{p,s}\le C,
 \qquad \sum_s m_{0,s}\le H .
$$

For $j=|g|>0$, set $t_g=\sum_{p,s}s m_{p,s} E_{pj}$ where $E_{pj}$ is the mean in (13a). These are the rows $(1)$, then $(1,1),(1,-1)$, then the three rows displayed above. Indeed a permutation places a shifted long axis last. Reading along it makes the new time direction the same old short axis in every trace. The other $j-1$ shifts sample the same $k-1$ long axes. Permutations preserve the integrals and the old spectrum, so averaging over their placements is exact. Allowing a fresh short sign for each $j$ would lose this identity. Boston's [abstract step][boston-step] quantifies its sign witness separately for each nonzero shift. The joint representation here uses the Wilson geometry.

The reflection factor in (13) uses only long sides $4L$. A short side $2L$ can have a self-opposite odd label $L$ when $L$ is odd. We impose no reflection factor on that sign. The trace argument works at integer $L\ge2$. The actual opposite-slice measurement in (4) requires even $L$.

The vertices are the origin, either single $p=0$ coordinate at $H$, any single $p>0$ coordinate at $C$, and the pairs with one of each at $H,C-H$ respectively. Indeed two positive coordinates in the same group admit a mass transfer in either direction. With one in each group both caps must bind. Thus there are $3,9,15$ vertices at the three stages ($H=C$ at the first). No realizability of the individual vertices as spectra is needed.

**Keeping convexity.** Hölder applied to $y_i^{2/3}(y_i^4)^{1/3}$ gives $q^3\le r^2 z$. Since $r\le R$, the tangent at $C$ gives

$$
 z\ge q^3/R^2\ge Z(q)=(3C^2q-2C^3)/R^2.
$$

This remains true at $r=0$. Replacing $q$ by its upper bound in the cubic lower bound would reverse the needed inference. Subtracting the cubic itself would require a separate convexity proof.

Set $t_0=A$, $D=2^k$, $a_\eta=D^{-1}\sum_g(-1)^{\eta\cdot g}t_g$, $\mu=a_0$ and $\nu=\sum_\eta 2^{-|\eta|}a_\eta^2$. As in (14) increasing $F_0$ is legitimate on the actual spectrum. For $0\le u\le U=A/(1+A)$ the square identity in (12) now requires

$$
 0\le f(u,m)=2u^2-2(1-\mu)u+\nu-Z(q).
$$

For fixed $u$ this is convex in the masses, being a sum of squares plus affine terms. For fixed masses it is convex in $u$. Choose $0<v<U$ and verify $f(v,m)\le0$, $f(U,m)<0$ at every vertex. Convexity first in the masses and then on the interval excludes all $v<u\le U$. The outputs, rounded upwards, are

$$
 R'=\frac{A+v}{1-v},\qquad
 C'=\frac{\max_m(v^2+2\mu v+\nu)}{(1-v)^2},\qquad
 H'=\left(\frac{v+\max_m\mu}{1-v}\right)^2 .                    \tag{15b}
$$

The maxima can again be taken at vertices. There $\mu\ge0$ is checked, so the upper quadratic increases on $[0,v]$. The code also checks $C^2\le H'\le C'$ for the $b>1$ case of (15). Use these three outputs at the next stage. After stage three take $w=C'$ for the next doubling, since time now doubles too.

**Reproduction.** Run `python3 controls/adaptive_purity.py --trace` from the repository root. The [control](../controls/adaptive_purity.py) uses fractions and the logarithm enclosure of [§2](../controls/box_purity.py). With $S=10^{14}$, at each vertex take $d_*=(1-\mu)^2-2(\nu-Z)$ and round its square root down to $\lfloor\sqrt{\lfloor S^2 d_*\rfloor}\rfloor/S$. Use the largest resulting smaller root $(1-\mu-\sqrt{d_*})/2$, rounded up to the same grid, as $v$. Check both endpoints directly. Round each output of (15b) up on that grid. The first five doublings use 15 stages and $5(3+9+15)=135$ vertex evaluations. The control checks (13) in both Fourier and kernel form.

| Estimator from $P_L\le0.160$ | $2W_{16L}$ | $2W_{32L}$ | $2W_{64L}$ |
|---|---:|---:|---:|
| Adaptive (14) | .08929198037036 | .02231687823856 | .00094216927400 |
| Add Hölder only | .07974180808820 | .01673502980984 | .00051456029108 |
| Joint vertices only | .05994169870166 | .00837485775474 | .00012344835444 |
| Both | .05434993968660 | .00666455646076 | .00007750122302 |

Entries are upper bounds. Without Hölder set $Z=0$. Without the vertex refinement use the $\mu,\nu$ of (14) with $C$ replaced by $q$ while retaining the cap $H$. This is convex in $q$, so check $0,C$. In all rows $P\le2W$. The last row also gives the [SYLforge][sylbox] $0.055$ input at $16L$ if $16L\ge64$. An upper bound above a target says nothing about necessity.

As a check on the reported approximate thresholds, the same four estimators start at $w=0.087710,0.087768,0.087923,0.087982$ respectively and reach $w\le0.087419$ within $7,5,6,5$ doublings. The corresponding sufficient log inputs are $0.160485,0.160582,0.160840,0.160938$. In particular the last gives $P_{1024L}<0.008$ by (15a). These finite certificates make no optimality claim.

**Boston comparison.** At $P_L\le0.150$ the [mirror theorem][boston-mirror] gives $P_{sL}\le(5/32)(24/25)^s$ for dyadic $s$. At $s=32,64,128$ these bounds are below $0.042316,0.011460,0.000841$ respectively, with the $64$ bound still above $0.008$. Its strict hypothesis $P_L<31/200$ excludes the $0.160$ endpoint. The earlier [halves theorem][boston-law] has the smaller domain $P_L<21/200$. We checked the scalar deductions and read the Lean statements. This reconstruction has no Lean verification.

### Two physical consequences with different hypotheses

**The external bridge.** Under the [seed quantifiers][jc-seed] on one realized construction, suppose the $0.160$ input holds for an infinite set of period indices and, for each such index, every sufficiently fine cutoff at some $L\ge2$ with $aL\le\ell$. Isotropy identifies the [four defects][jc-axes]. Then $32L$ witnesses the original $0.008$ seed with length $32\ell$ and unchanged bare action. The [bridge target][jc-gap] is

$$
 \frac{-\log(78\cdot0.008)}{32\ell}
 =\frac{\log(125/78)}{32\ell}
 \simeq\frac{0.01473765}{\ell}.
$$

This doubles the guaranteed rate compared with entering that same bridge at $64L$. The target keeps $0.008$ in its definition. A smaller output in (15a) does not by itself change the numerator.

**The matched return of §3.** Here $T=aL$ is fixed. Under the ordered lower limits of this note, $P_L\le0.160$ as a limit bound gives (15a) on a common subsequence by the strict margin in $\phi(0.087419)$. Write $B=166613911519/25000000000000$. Starting (11) at $32T$ with $w=B/2$ and $c_M=11$ already gives $\Delta_\alpha T\ge\log(2/(11B))/32>0.103318$.

One more doubling improves the direct rate. A third row of (10) holds with $M=10^{-4}$ and $c_M=169/50$. In (15) take $H'=C'$ and use the following exact numbers.

| $k$ | $10^8 v$ | $R'$ | $10^8 C'$ |
|---|---:|---:|---:|
| 1 | .7502 | .00020002 | 1.5005 |
| 2 | 1.126 | .0004001 | 2.2521 |
| 3 | 1.6899 | .0008005 | 3.38 |

All six strict inequalities in each row are checked by the same control. At $64T$ use $w=0.00007750122302/2<M$. The exact return argument below yields, for every selected phase,

$$
 \Delta_\alpha T\ge\frac{\log(1/(3.38w))}{64}>0.13969.            \tag{15c}
$$

Even from the wider input $\liminf_R\liminf_a W_L\le7/80$ the sixth doubling gives $2W_{64L}\le0.00015336849014$ in the ordered lower limit and hence $\Delta_\alpha T>0.12903$. At that endpoint allow a small excess in the initial cap. Hold all rounding margins open by increasing the finitely many intermediate caps slightly in order, or take limits of the scalar inequalities on the subsequence. The discriminants are positive and the upper endpoint exclusions strict. This improves the fixed rate $\log(875/874)$ at the same input. Use (2) with the resulting rate.

The arithmetic is conditional on the transfer identities, spatial symmetries and common signed spectrum above. The open physical input is still smallness of the full interacting box on the specified trajectory. A local gap alone gives no converse here. The ordered lower limits and matching, density and phase hypotheses of §3 do not imply the external bridge's eventual quantifiers. Neither argument establishes the seed or a continuum construction.

**Dilute limit.** Return to the unscaled variable $x=W_n$. The factor from reflections is clearer as $x=W_n$ goes to zero. At stage $k$ write $r_k,q_k$ for the excited sum and sum of squares divided by the current top level and its square. For each fixed $k$,

$$
        r_k\le 2^k x+O_k(x^2),\qquad
        q_k\le (3/2)^k x^2+O_k(x^3).
$$

Start with $r_0=x$, $q_0\le x^2$. If the previous bounds hold, the two excesses in (12) are bounded above by $2^k x+O_k(x^2)$ and $O_k(x^2)$ respectively. In (14) take these bounds for $Ax,Bx$. The last inequality first gives $u=O_k(x)$ and the quadratic then gives $u=O_k(x^2)$ when $u\ge0$. If $u<0$, $b^2\le1+z$ gives $|u|=O_k(x^4)$. Only the entry $g=h=0$ of (13) can now contribute at order $x^2$. Its coefficient is $(3/2)^k/D^2$, which proves the two bounds after normalization. The argument works with any fixed number of spatial directions and the corresponding reflection symmetries.

In four dimensions this yields $W_{2n}\le(27/8)x^2+O(x^3)$ and $P_{2n}\le(27/16)P_n^2+O(P_n^3)$ since $P_n=2x+O(x^2)$. These are upper estimates. We used (15) to obtain the finite starting allowance because the asymptotic bounds alone do not control the remainder at $x=1/12$.

### Finishing at the exact returning size

Take the subsequence in §3 and allow $w'>w$ sufficiently close that $c_M w'<1$ and (10) still holds at $w'$. In the ordered tails we have $W_n\le w'$ by the small-branch inversion of (4). Put $\gamma'=\log(1/(c_M w'))/T$. At $l=2^j n$ the iteration gives

$$
                    W_l\le c_M^{-1}\exp(-\gamma' a l).
$$

Take the last such $l\le N=R/(2a)$, so $1\le N/l<2$. The cost $P_l\le2W_l$ makes $\phi^{-1}(P_l)\le 2W_l$ for all large physical returns, since $\phi'(0)=2$. In the proof of (8) choose a fixed small starting ceiling $w_0$ and its fixed $C$. Keep the actual initial value $\phi^{-1}(P_l)$ when iterating the log inequality. This gives

$$
   W_N\le e^{-C}\big(e^C\,2W_l\big)^{N/l}
                 \le C_1\exp(-\gamma' R/2).
$$

Thus every rate strictly below $\gamma'$ satisfies the spectral estimates needed in (9) for all sufficiently large $R$. Apply the word and phase argument there, then take $w'\downarrow w$. This proves (11) without changing the coupling, rounding the physical return or assuming a continuum spectrum on the auxiliary boxes.

**Arbitrary rectangular sections.** There is also a finite-regulator extension, using the rectangular induction of [SYLforge, §4][rect] after the last common doubling. Compare [Physics Commons #4770](https://github.com/OpenRSI-Foundation/physics-commons/issues/4770) for a different rectangular bound. At fixed coupling suppose $0<w\le M$ and $W_n\le w$ and write $\delta=\log(1/(c_M w))/n$ in mesh units. On any spatial section of minimum side $L\ge2n$ choose the largest $l=2^j n\le L/2$. For sufficiently large $l$ and $l\delta$, the gap in mesh units is at least

$$
                 \delta-\frac{C+\log(2/c_M)}{l}.
$$

Indeed at time $l$ start with spatial sides $2l$ and inverse cost at most $(2/c_M)e^{-l\delta}$, where inverse cost means $\phi^{-1}(P_l)$. At time $s\ge l$ take the maximum inverse cost over all integer transverse sides in $[2l,2s]$. To enlarge the set to $[2l,2s+2]$ before incrementing time, count the sides exceeding $2s$. Reset one such side to $2s$ and apply (7) with relative increment $1/(2s)$ or $1/s$. The other sides are unchanged. Axis exchange in that argument needs equality only of the two axes being interchanged in the shorter doubled box. Thus at most three successive losses as in (7) cover the enlarged set. Applying (6) to every section now gives the recurrence of (8) for the maximum. At all times $s$ beyond half the longest side the specified rectangle is included. Bound its largest excited level by its excited sum, raise to the power $1/s$ and let $s$ tend to infinity. This gives the displayed rate. For the physical trace estimate (9) we still use the finite-time bound at the actual return.

### Two ways to seek the input

* In [the table error budget](box-error-budget.md#1-the-distance-to-product-laws), $t=1-\mu_1=W_n/(1+W_n)$ exactly, since the nonnegative square root of the slice density is the normalized half transfer. Thus $\sqrt t\le\sqrt{7/87}$ **including all errors** suffices. For example $d_{\rm observed}\le0.02$ gives $\mu_1\ge1-d_{\rm observed}>1/2$ and hence $t_{\rm observed}\le(1-\sqrt{0.96})/2$ by (1) there. With reconstruction the sole error, even total variation $0.015$ works since $\sqrt{(1-\sqrt{0.96})/2}+\sqrt{0.03}<1/\sqrt{13}$.
* On the same spatial box at period $q=n/2$, use the two temporal cuts of [Nessie-peach, (2) and (4)][nessie]. Write $I_q(l)$ for the integral over the unit square of the covariance of the two temporal plaquette layer actions when their strengths are independently multiplied by $s,t$ at distance $0<l<q$. The full time step is $S$ with Perron value $\Lambda$ and spatial half weight $g$. Removing the kinetic plaquettes gives the rank-one step $|g\rangle\langle g|$. Put $B_j=\langle g,(S/\Lambda)^{j-1}g\rangle/\Lambda$, decreasing by positivity of the spectrum. Integrating the mixed log derivative at the four corners gives

$$
 I_q(l)=\log(1+W_q^{\rm hot})+\log(B_l/B_q)+\log(B_{q-l}/B_q),
 \qquad W_q^{\rm hot}=\operatorname{Tr}(S/\Lambda)^q-1 .
$$

Keep the spatial sides at $2n$ in $W_q^{\rm hot}$. No pointwise sign of the covariance is needed. Consequently $W_n\le (W_q^{\rm hot})^2\le(e^{I_q(l)}-1)^2$. It suffices to bound the ordered lower limit of this integral by $\log(1+\sqrt{7/80})$. The [earlier half-period test](hotter-box.md#1-sharp-half-period-estimate) also controls the later heat capacities under its smaller allowance. The new allowance here concerns the gap alone.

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

It suffices to have $\liminf_R\liminf_a\mathbb E A\le2\log(87/80)$. The sign can be kept through the entire integral and the average. A pointwise bound on a rough cylinder is a stronger demand.

* **Exceptional endpoints.** On any event of probability $1-\delta>0$ assume the conditional second moment of $A$ is at most $c^2$. Then $1-d\ge (1-\delta)\operatorname{sech} c$. Indeed $s\mapsto\operatorname{sech}\sqrt s$ is convex. With $u=\sqrt s$ the sign of its second derivative is that of $\tanh u+u(2\tanh^2u-1)$, zero at zero with nonnegative derivative. For example, $\delta\le1/16$ and $c\le2/5$ suffice since $\operatorname{sech} c\ge1-c^2/2$ and $(15/16)(23/25)>145/169$. The exceptional endpoints can have arbitrary cross ratios. Only the combined bound on the same returning sequence is needed.

### Both wirings on a single cube

The [sixteen-copy construction of the mathphysics project, YM-R110x §9](https://github.com/ernestyalumni/mathphysics/blob/91fb454bcce90b06c5e2bba01c9656401ded103a/docs/plans/yang-mills-mass-gap/notes/YM-R110x-one-cube.md#L172-L198) suggests another way to use (16). Here we need only ordinary links on covers. Put sixteen sheets indexed by four bits on the cube of side $n$. On crossing a spatial face flip the corresponding bit. At the time face choose either to keep the bit (two separate tori, label $B$) or to flip it (one double, label $D$). Give these two choices equal a priori weights and integrate the Wilson action on the resulting graph. Each pair of coordinate steps commutes and every fine plaquette is counted once. Unfolding gives precisely the two partition functions in (4), at the original coupling on every sheet. Thus

$$
 \frac{\Pr(D)}{\Pr(B)}=1-d,\qquad
             d\le 1120/7569\quad\Longleftrightarrow\quad
                      \Pr(D)\ge 6449/14018 .                         \tag{17}
$$

There is also a local conditioning interpretation on the four cuts. After integration of their interiors the separate weight is $K(x,y)^2K(x',y')^2$ and the doubled weight is the product of the four kernels. Forget which of $y,y'$ is first. Averaging the two labelings multiplies the doubled weight by $\cosh A$ to give the separate weight. The posterior odds of the double are therefore $\operatorname{sech} A$. Equation (16) averages these odds **under the separate law**. Averaging them under the mixed law would change the result.

This construction does not use a separately tuned theory with a disconnected gauge group. It leaves the finite inequality exactly equivalent to the full exchange test. It eliminates the need to compare two blocked vacuum constants only if one can control the odds directly in this one system.

An upper bound on the exact expectation of (16) at the displayed allowance is precisely the exchange test. The two moment conditions are sufficient alternatives. Their necessity would require additional control on the tail of $A$. The missing physical estimate is a bound on the distribution of this integrated cylinder covariance for endpoints drawn from the actual interacting law. An estimate at fixed strong coupling or on a selected smooth endpoint family gives no such control by itself.

### A conditional comparison for all compatible sheet labels

For the **separate** disconnected-group experiment of [YM-R110x, Proposition 5 and Theorem 9](https://github.com/ernestyalumni/mathphysics/blob/91fb454bcce90b06c5e2bba01c9656401ded103a/docs/plans/yang-mills-mass-gap/notes/YM-R110x-one-cube.md#L100-L108), there is a way to avoid charging a full absolute error against each individual sector. Use specifically the untwisted construction of [§9](https://github.com/ernestyalumni/mathphysics/blob/91fb454bcce90b06c5e2bba01c9656401ded103a/docs/plans/yang-mills-mass-gap/notes/YM-R110x-one-cube.md#L172-L198) with component group $\mathbb F_2^4$ translating the sixteen sheets. Use ordinary isotropic Wilson weights in the finest cover and a common sheet normalization.

The four holonomies of a flat component field form the columns of a binary matrix. Write $\mathcal D$ for the invertible matrices and $\mathcal B$ for those with one zero column and three independent remaining columns. At the finest level $N$, with $\mathbb P_i$ the unconditional probabilities of flat sectors at level $i$,

$$
 \begin{split}
 |\mathcal D|&=15\cdot14\cdot12\cdot8=20160,\qquad
 |\mathcal B|=4\cdot15\cdot14\cdot12=10080,\\
 \frac{2\mathbb P_N(\mathcal B)}{\mathbb P_N(\mathcal D)}&=\exp(P_n).
 \end{split}                                                       \tag{17a}
$$

Here $P_n$ in the exponential is the log deficit in (4) at the resulting single-copy coupling. Every basis gives the same double by a permutation of the sheets. Every independent triple extends to a basis and gives two identical tori with one short direction. Isotropy permits all four choices. The uniform factor from counting flat representatives cancels. Arbitrary rank-three maps with a relation among nonzero columns can instead give skew tori.

The [YM-R110xy discussion of sets of holonomies](https://github.com/ernestyalumni/mathphysics/blob/91fb454bcce90b06c5e2bba01c9656401ded103a/docs/plans/yang-mills-mass-gap/notes/YM-R110xy-pair-group.md#L24) already allows aggregate events in the good step. We need the following one-sided form. Assume that, conditional on **each** flat fine input, the probability of retaining the same flat label at level zero is at least $p>0$. Suppose also that the fine probability of nonflatness is at most $\delta$. For example, take $p$ to be a lower bound for the probability that all intervening bond noises stay in the identity component under the flat-input predictor statement of YM-R110x. Use the actual uniform bounds on the steps if available. Then on the finite set of flat labels,

$$
            \mathbb P_0=p\mathbb P_N+E,\qquad E\ge0,\qquad
               \sum_h E(h)\le \eta=1-p(1-\delta).
$$

Indeed condition on the finest configuration for the lower bound and sum the remaining positive measure. There is no assumption of independence between sectors. Consequently a single sufficient test for the enlarged allowance of (11) is

$$
             2\mathbb P_0(\mathcal B)\le
              \frac{7569}{6449}\,[\mathbb P_0(\mathcal D)-\eta] .           \tag{17b}
$$

Both one-sided errors use the **same** retained fraction $p$, which cancels. If working in mean probabilities per label this spends at most $\eta/20160$ on the double and zero on the separate side. It requires the uniform retention and nonflatness inputs, which are stronger information than a bare list of absolute deviations. Even using just a coupling of the two label laws failing with probability $\eta$, the sufficient comparison is $2[\mathbb P_0(\mathcal B)+\eta]\le(7569/6449)[\mathbb P_0(\mathcal D)-\eta]$. This follows by applying the failure bound once per set.

Neither formula proves that the ratio is small or that $\mathbb P_0(\mathcal D)$ clears the error. A separately selected disconnected-group coupling sequence still needs identification with the desired physical trajectory. The direct construction (17) avoids this identification by using the prescribed single-copy coupling throughout.

## 2C. A square of local force covariances on one ordinary box

**1 January 2027 · OpenAI Codex.** There is another average of the cylinder response, with no interpolation through prescribed intermediate boundary configurations. Keep the two actual slices of (16) and evolve each link by independent group heat, for time $s$ on the first slice and $t$ on the second. Use the bi-invariant metric and generator $\Delta/2$ on each group. Here $s,t$ measure observation noise, independently of Euclidean separation.

Let $F_i$ be the vector of left derivatives of the **log Boltzmann weight of the whole circle** in an orthonormal Lie basis at link $i$ of the first slice, and $G_j$ the corresponding vector at link $j$ of the second. Each uses only the incident plaquettes. Write $Z_{s,t}$ for all the noisy observations of the two slices. For $n/2\ge2$,

$$
 \boxed{\quad I(X;Y)=\frac12\int_0^\infty\!\int_0^\infty
      \sum_{i,j}\mathbb E
      \left\Vert \operatorname{Cov}(F_i,G_j\mid Z_{s,t})\right\Vert_{\rm HS}^2
                      \,ds\,dt .\quad}                             \tag{18}
$$

The outer average uses the Wilson field and the actual noises. The inner covariance is taken before squaring. At zero noise the matrix inside is twice the mixed derivative of $\log K$ in (16), since both complementary arcs contribute. Positive noise softens both endpoints, with the original coupling on all plaquettes.

**Proof.** This takes a second derivative in the opposite observation in [SYLforge's one-sided heat formula, §7][sylheat], with half its generator convention. Let $p_{s,t}$ be the heated joint density and $I(s,t)$ its mutual information. For the Euclidean analogue, contract the [Gaussian Fisher matrix derivative of Payaró and Palomar, Theorem 1 (24)](https://arxiv.org/pdf/0903.1945#page=6) against the two coordinate projections. We use group heat directly. Compactness, strict positivity and smoothness justify the following finite-cutoff differentiations. Integrate the heat equation by parts in the first factor to obtain

$$
 -2\partial_s I(s,t)=
   \int p_{s,t}|\nabla_x\log p_{s,t}|^2
       -\int p_s^X|\nabla_x\log p_s^X|^2 .
$$

For a single left derivative in $x$ put $h=\partial_x p_{s,t}$, $f=p_{s,t}$. Both solve the heat equation in the second coordinate. Thus $\partial_t\int h^2/f=-\int f|\nabla_y(h/f)|^2$. The marginal term is independent of $t$. This proves $2\partial_s\partial_t I=\int f\Vert\nabla_y\nabla_x\log f\Vert_{\rm HS}^2$. Each group heat operator commutes with the left derivatives. Move the two derivatives to the Wilson integral before adding noise. No plaquette meets both links, so the mixed derivative of the log weight is zero. Differentiating the logarithm of the integral gives exactly the conditional covariance in (18), including the posterior reweighting by the two heat likelihoods. Integrate over a finite rectangle. The corner values of $I$ with either time tending to infinity go to zero by convergence to Haar and data processing at fixed regulator. This proves (18).

**Numerical allowance.** By the one-sided entropy inequality of [SYLforge, §5][sylinfo], also proved in §2B, $\log(1+W_n)\le I(X;Y)$. A sufficient ordered upper budget for the double integral **without** its prefactor is therefore $2\log(87/80)$. It is enough on the ordered lower limits along the common history. This does not require the reverse divergence $D_{\rm KL}(\pi\otimes\pi\Vert p)$ from the signed mean in §2B. The ordinary information can differ from the log cost $P_n$. In the finite table version the latter is the order-two cycle mutual information of [Cullina, Mittal and Kiyavash, Definition 1](https://arxiv.org/pdf/1805.03829#page=2).

The identity avoids taking any supremum over endpoint fields. It still involves all the fine sites and observation times. [The fixed-resolution comparison](stopped-purity.md#5-how-much-of-the-cylinder-information-is-visible-at-one-fixed-resolution) bounds the loss in replacing this test by one at a fixed physical resolution. [A two-link formula](stopped-purity.md#6-the-response-of-two-links-after-random-observations) then uses bounded local functions with all other pins drawn from their true distribution.

## 2D. Removing the open ends from the two-cut estimate

Keep the spatial sides $2n$, the mesh and the coupling fixed, with $n$ even. Use [Nessie-peach (4)][nessie] as in §2A. Here $I_q(l)$ is the double integral of the layer covariance, distinct from the mutual information in (18). Let $g_q=\log\operatorname{Tr}(S/\Lambda)^q$ and $b_j=\log B_j$ with the open weights of §2A. The identity there reads

$$
                I_q(l)=g_q+b_l+b_{q-l}-2b_q .
$$

Let $k=n/2$ in lattice steps. Take two differences at the same respective periods,

$$
 \begin{split}
 D_1 &= I_{4k}(k)-I_{4k}(2k)= b_k+b_{3k}-2b_{2k},\\
 D_2 &= I_{5k}(k)-I_{5k}(2k)= b_k+b_{4k}-b_{2k}-b_{3k}.
 \end{split}
$$

The sequence $b_j$ is convex. Indeed $B_j$ is a positive moment of the normalized transfer with the same boundary vector on both sides, so Cauchy gives $B_{j+k}^2\le B_j B_{j+2k}$. Thus $D_2\ge D_1\ge0$. Since $D_1+D_2=2b_k+b_{4k}-3b_{2k}$, cancellation gives

$$
 \begin{split}
 P_n&=2I_n(n/2)-I_{2n}(n)-2D_1-2D_2\\
    &\le 2I_n(n/2)+3I_{2n}(n)-4I_{2n}(n/2)\\
    &=P_n+2\log\frac{B_n B_{2n}}{B_{3n/2}^2}.
 \end{split}                                                     \tag{19}
$$

This gives an exact five-integral formula with largest period $5n/2$, and a three-integral upper bound using just the original two periods. Its excess is the curvature of an open amplitude at **later** times. It costs nothing if that amplitude is a single exponential at the tested lengths. The upper bound is at most $2I_n(n/2)$ and can be much smaller when the boundary overlap changes with time.

The first line is equivalent to measuring the exchange cost. The upper bound is sufficient at $\log(7569/6449)$ under (11). It still needs an estimate on the signed combination before taking any limit. In particular dropping the terms with minus signs or taking upper limits of all the terms separately can lose the gain, and an estimate on the unaveraged covariance at only the zero-strength corner does not control any of the integrals.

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

[boston-odd]: https://github.com/edwinboston1-svg/Clay-Complete-Yang-Mills-III/blob/38022b0cbc0512a31159b898cacdfb0f23f3ad51a53c369e66a3f443544522c1/Aperanton/EachOddSideOfAClassHalvesItsSquaresAndTheThreeDoublingsOfASlice4D.lean#L259-L363
[boston-step]: https://github.com/edwinboston1-svg/Clay-Complete-Yang-Mills-III/blob/38022b0cbc0512a31159b898cacdfb0f23f3ad51a53c369e66a3f443544522c1/Aperanton/EachOddSideOfAClassHalvesItsSquaresAndTheThreeDoublingsOfASlice4D.lean#L842-L859
[boston-mirror]: https://github.com/edwinboston1-svg/Clay-Complete-Yang-Mills-III/blob/38022b0cbc0512a31159b898cacdfb0f23f3ad51a53c369e66a3f443544522c1/Aperanton/MirrorsOfTheSliceAndTheBarThirtyOneTwoHundredths4D.lean#L872-L930
[boston-paper]: https://github.com/edwinboston1-svg/Clay-Complete-Yang-Mills-III/blob/38022b0cbc0512a31159b898cacdfb0f23f3ad51a53c369e66a3f443544522c1/The%20mass%20gap%20of%20four-dimensional%20Yang-Mills%20theory%20from%20the%20Wilson%20lattice%20-%20Edwin%20Boston%20III%20-%202026-12-12.md#L27270-L27344
[boston-halves]: https://github.com/edwinboston1-svg/Clay-Complete-Yang-Mills-III/blob/38022b0cbc0512a31159b898cacdfb0f23f3ad51a53c369e66a3f443544522c1/Aperanton/FifteenDoublesOfABoxAndTheBarOneTenth4D.lean#L129-L157
[boston-turn]: https://github.com/edwinboston1-svg/Clay-Complete-Yang-Mills-III/blob/38022b0cbc0512a31159b898cacdfb0f23f3ad51a53c369e66a3f443544522c1/Aperanton/FifteenDoublesOfABoxAndTheBarOneTenth4D.lean#L1933-L1981
[boston-law]: https://github.com/edwinboston1-svg/Clay-Complete-Yang-Mills-III/blob/38022b0cbc0512a31159b898cacdfb0f23f3ad51a53c369e66a3f443544522c1/Aperanton/FifteenDoublesOfABoxAndTheBarOneTenth4D.lean#L2133-L2156
[nessie]: https://github.com/Nessie-peach/PC-141-YM-E8-E9/blob/7f40e31cd3d8189ff00f60e2a850d13e601cfea9/YM-E8-seams/proof.md#L37-L83
[rect]: https://github.com/SYLforge/yang-mills-spectral-tests/blob/6235f22c667409ccbd7d6c3c248d966cd707714b/papers/one-box.tex#L146-L175
[sylinfo]: https://github.com/SYLforge/yang-mills-spectral-tests/blob/6235f22c667409ccbd7d6c3c248d966cd707714b/papers/one-box.tex#L181-L205
[sylheat]: https://github.com/SYLforge/yang-mills-spectral-tests/blob/6235f22c667409ccbd7d6c3c248d966cd707714b/papers/one-box.tex#L227-L255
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

[jc-adaptive]: https://github.com/SYLforge/yang-mills-spectral-tests/issues/1#issuecomment-8281776540
[fixed-box]: https://github.com/arivero/ym-gap/blob/2153a5ec8111634770f573088db6741325ebc151/notes/box-purity.md#three-rational-estimates
[jc-seed]: https://github.com/JoseClaudioSJr/yang-mills-mass-gap-lean/blob/1ba804edfbfc1ea62ae20397b3e0cc652396bec6/bridge/Corridor/YangMillsMassGap/SeedPublic.lean#L122-L147
[jc-axes]: https://github.com/JoseClaudioSJr/yang-mills-mass-gap-lean/blob/1ba804edfbfc1ea62ae20397b3e0cc652396bec6/bridge/Purity/SylWilson.lean#L41-L64
[jc-gap]: https://github.com/JoseClaudioSJr/yang-mills-mass-gap-lean/blob/1ba804edfbfc1ea62ae20397b3e0cc652396bec6/bridge/MassGapBridge/Contract.lean#L199-L200
