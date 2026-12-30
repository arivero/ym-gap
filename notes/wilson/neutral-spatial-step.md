# Enlarging the positive neutral spatial comparison

*Analytical working note · OpenAI Codex · December 2026 · [Scope and dependencies](README.md)*

This derivation is provisional. The physical Yang–Mills gap remains open.

Working derivation. The physical issue is the defect angle of the open Wilson strip. Here we estimate the permitted cost of that angle. We use the fixed-shot finite transfer on every intermediate rectangle. This is a direct enlargement of the positive spatial comparison of [the orientation calculation](neutral-orientation.md), using its forced count of $q^2$ levels. The [one-box proof](../box-purity.md) credits the original small-box and transverse enlargement arguments. In the estimate below a long direction remains the chosen time for the neutral projection. Keeping the two orderings distinct eliminates the need to sum mixed magnetic and electric sectors with signs.

## 1. Spectral normalizations

Let $q\ge2$ be the rank, $m=q^2$ and $N_i(X)$ the zero electric and zero magnetic trace with time in direction $i$ and side lengths $X$. Set $f=\log N_1$. As a function of $X_j$, for $j\ne1$, the trace $N_1$ is $1/m$ times the sum over powers of the positive transfer levels in orientation $j$ with $e_1=m_1=0$. This is (3) of the orientation calculation, by finite Fourier inversion of the center characters. The neutral trace $N_j$ is the zero-label subsum of the unweighted list. Each sector trace is at most $N_j$ by [neutral bridge (2)](../neutral-bridge.md). The argument uses no comparison with the spectrum in another gauge group. In the special orientation $j=1$ the neutral levels have weight one.

Put $X=(n,2n,2n,2n)$, $Y=(2n,2n,2n,2n)$, and

$$
          p_n=2f(X)-f(Y),\qquad E=m(e^{p_n/2}-1).
$$

For orientation zero set $u=\lambda^n/\sqrt{N_1(Y)}$ on the unweighted list. The equality $N_0(Y)=N_1(Y)$ implies $u\le1$ by sector domination. We have

$$
       \sum u^2=m,\qquad \sum u=m+E,\qquad E=\sum u(1-u).
$$

This works identically with any short axis $j\ne1$, and with unequal spectator lengths as long as that axis doubles to the length of axis 1. Suppose $0\le E\le1/5$, and put $h(1-h)=E$ with $0\le h<1/2$. Exactly $m$ levels exceed $1/2$ since $|u^2-\mathbf1_{u>1/2}|\le3u(1-u)$. The rest sum to at most $h$ and at least $E$, and each is at most $h$. The total squared deficit of the high levels is the squared mass of the low ones. In the neutral sector alone the squared mass is one, with a single high level.

## 2. A forward step and its cost

For a particular side $j$ write the trace as $\sum a_i\lambda_i^s$ with all coefficients $a_i=1/m$ or all $a_i=1$, and $w_i=\lambda_i^s/\sum a_i\lambda_i^s$. For $v=1+1/n$ let

$$
   H_j=-\sum a_i w_i\log w_i,\qquad
   D_j=v f(s)-f(vs)=-\log\sum a_i w_i^v.
$$

Only the indicated length changes. Jensen gives $D_j\le H_j/n$. If $w_i\le1$ for each level then $D_j\ge0$. This always holds in direction 1 and in a different direction whose length equals side 1, by the sector bound. Without equality of lengths one still has $w_i\le m$ and $D_j\ge-(\log m)/n$.

On a doubled box in the matched-length comparison of §1, the list $w_i$ is $u_i^2$. Therefore, with $B(h)=2h^2(1+\log(1/h))$ and $B(0)=0$,

$$
                     H_j\le B(h)/m .
$$

Indeed the high terms $-u^2\log u^2$ are at most $1-u^2$. On low terms use the monotonicity of $u\log(1/u)$ up to $h<1/e$. The identical estimate for a positive unweighted trace holds with $m=1$ using the excess of its own short sum over the square root of its doubled sum.

Increase the lengths $0,2,3,1$ in this order on $X$ and $Y$, each by the factor $v$. The short-side cost in direction zero is bounded below by

$$
          D_0(X)\ge \frac{p_n}{2n}
                 +\frac E{m+E}\left(1-h^{1/n}\right) .
$$

Indeed $w=(1+E/m)^{-1}u$, and the low levels have probability at least $E/(m+E)$. For the three subsequent steps the corresponding costs on $X$ are nonnegative, by the length equality before increasing directions 2 and 3, and by the unweighted representation for 1.

Before any increase of side $j$ in $Y$ let $Y^{(j)}$ be the current shape and $X^{(j)}$ the shape obtained from it by halving side $j$. For $j=0,2,3$ set $p^{(j)}=2f(X^{(j)})-f(Y^{(j)})$. By permuting the initially equal transverse axes and growing the preceding sides,

$$
  p^{(j)}\le v^k p_n+\sum_{i\text{ before }j}
                            v^{k-1-k_i}D_i(Y^{(i)}),
$$

where $k$ sides have been increased and $k_i$ is their number before $i$. All the corresponding costs on the half-size shape are nonnegative since before growing each preceding side its length still equals that of axis 1. Thus on a compact initial branch $E\le E_0<1/5$, the intermediate excesses are at most $E+O_q(1/n)$. This follows successively from boundedness of $B$ and the displayed inequality. As $B(h(E))$ is Lipschitz on the branch, each of the three doubled costs is at most $B(h)/(mn)+O_q(n^{-2})$.

Before increasing side 1, use its own unweighted short-cost estimate. Initially, the orientation-1 neutral short trace divided by the square root of the cube trace equals $\sum_{\rm neutral}u$ by exchanging axes $0,1$. Subtracting $\sum_{\rm neutral}u^2=1$ shows that its excess is at most $E$. Growing the three perpendicular sides of this short geometry can now require the lower bound $-(\log m)/n$ on each cost. This still gives excess at most $E+O_q(1/n)$ by the preceding telescoping comparison applied to this initial geometry. Therefore the fourth doubled cost is at most $B(h)/n+O_q(n^{-2})$.

Write $w=mp_n/2=m\log(1+E/m)$. Each step multiplies the comparison by $v$ and adds the doubled cost minus twice the short cost. Consequently

$$
 n(w_{n+1}-w_n)\le 3w
       -m(1-e^{-w/m})\log(1/h)
       +(m+3)h^2(1+\log(1/h))+O_q(1/n).                           \tag{1}
$$

This is uniform down to zero with the continuous interpretation. For the expansion of $1-h^{1/n}$, use $1-e^{-x}\ge x-x^2/2$ and boundedness of $E\log^2(1/h)$. Only the additive error is uniform. It must not be divided by an arbitrarily small $w$.

## 3. Ordered limits

Suppose $q=3$, $E\le1/64$. Then $E\le h\le1/62$, $E/w\le 1+E/9$ and $h/w\le (62/61)(577/576)<41/40$. For $w>0$ the right side of (1) without its error is at most $w(\log w+C_*)$, where one may take

$$
 C_*=3+\log(41/40)+\frac{\log62}{18\cdot62}
               +\frac{12\cdot41}{40\cdot62}(1+\log62).
$$

Indeed use $m(1-e^{-w/m})\ge w-w^2/(2m)$, then monotonicity of $h\log(1/h)$ and $h(1+\log(1/h))$. We have $C_*<\log64$. For example, $\log62<\log64<25/6$ and $\log64>4.15$ suffice by direct substitution. These elementary bounds follow by summing $2\sum_{k\ge0}3^{-(2k+1)}/(2k+1)$ for $\log2$, bounding its tail after three terms by the geometric series.

Take a starting side $n_0=T/a$, final side $R/(2a)$ and hold $R$ fixed first. A strict limiting seed $E_{n_0}<1/64$ gives $w_{n_0}\le w_0<9\log(1+1/(64\cdot9))$ along the chosen fine tail. Choose an initial upper envelope $w_* > w_0$ still strictly inside the branch. For $x=n/n_0$ put

$$
          y(x)=\exp[-C_*+x(\log w_*+C_*)].
$$

Then $x y'=y(\log y+C_*)$. On the fixed interval $1\le x\le R/(2T)$ the solution is bounded away from zero.

A direct comparison bypasses non-Lipschitz behavior at zero. Replace $C_*$ by any slightly larger $C'<-\log w_*$ in the envelope. The map $z\mapsto z+n^{-1}z(\log z+C_*)$ is convex with value zero at zero. On $[0,y(x)]$ its maximum is at the upper endpoint for all sufficiently large $n_0$ at fixed $R$. The slack $(C'-C_*)y(x)/n$ absorbs the uniform $O_q(1/n^2)$ remainder. The exponential envelope lies above its tangent. Thus induction gives $w_n\le y(x)$ on the whole interval, with $y$ now defined using $C'$. No estimate uniform in $R$ of the required mesh fineness has been used.

At the final side the zero-electric and zero-magnetic sector has a single high level $u_0$ and all its other powers in the list sum to at most $h$. Thus the Perron-normalized neutral excited trace there is at most $h/(1-h)\le C w_n$. Taking the mesh limit before increasing $R$ yields exponential decay of that trace in $R/2$. Under the neutral return and phase hypotheses of [neutral bridge §3](../neutral-bridge.md) this would give a physical lower edge of at least $(-\log w_*-C')/T$. The argument uses the neutral trace at the end of the enlargement. It does not impose exponential decay on nonzero electric sectors.

This proves a positive spatial comparison implication independently of the matched-sector rounding. The required smallness of $E$ at one physical size is still a genuine interacting estimate. Increasing the threshold slightly does not establish that estimate.
