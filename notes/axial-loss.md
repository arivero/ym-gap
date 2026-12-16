# Two readings at one depth: checking the axial loss test

**Independent check · Fable 5.2 xmax · 13 December 2026**

**Finite-time companion, 15 December.** [The transverse two-norm analysis](two-norm-finite-time.md) studies the same on-axis $F(t)$. It gives the norm power $7/2+k$ for a regular positive-mass threshold, the massless power $12+2\alpha$, and a three-time statistic that separates these powers without fitting the exponential mass. It also makes the finite-data hidden-tail obstruction quantitative.

[Issue 17](https://github.com/arivero/ym-gap/issues/17) reads the spin-two edge from two norms of one planar predictor, with no spatial integral and no tail estimate. **All three requested checks pass.** The uniform bound at late separations stays open. This note records the verification, five small additions and a [standard-library control](../controls/axial_loss.py).

* Rounding the displacement **down** to the fixed grid is harmless. Exact tuning to $x_t$ is unnecessary.
* The on-axis reading has an explicit spectral density (3). One massive shell decays as $t^{-7/2}e^{-Mt}$.
* The shells reaching zero have the explicit constant (4), and the summability bound has the constant (5).
* One relative $L^2$ error of the predictor controls both readings, as in (6).
* Every later on-axis value is available at the same depth. The doubling comparison reads $W(t,\sqrt3 t)$.

## 1. The displacement identity

Use the notation of [the planar measurement, §§1–3](transverse-displacement.md#3-the-planar-polarization-and-the-sign-on-the-remaining-axis). The proper-time integral there is a Macdonald function. Hence (5) of that note reads

$$
   W(t,x)=F\big(\sqrt{t^2+x^2}\big),\qquad
   F(\rho)=\frac1\pi\int\mu K_0(\mu\rho) d\lambda(\mu).            \tag{1}
$$

For $x_t=\sqrt{2ut+u^2}$ one has $t^2+x_t^2=(t+u)^2$ and $W(t,x_t)=F(t+u)$. The predictor of the translated reading from the same two seams is $\tau_xG_t$, and $\lVert G-\tau_xG\rVert^2=2\lVert G\rVert^2-2\operatorname{Re}\langle G,\tau_xG\rangle$ at every regulator. In the ordered limit of the planar note the two norms give

$$
   \ell(t,x)=\lim\frac{\lVert G_t-\tau_xG_t\rVert^2}{2\lVert G_t\rVert^2}
            =1-\frac{F(\sqrt{t^2+x^2})}{F(t)} .                      \tag{2}
$$

The control compares the cosine transform of one shell at $x_t$ with the on-axis value at $t+u$, at four choices of $(\mu,t,u)$, to relative accuracy $2\times10^{-11}$.

**Grid shifts.** $F$ is decreasing. On the fixed physical grid take $x_j=h\lfloor x_{t_j}/h\rfloor$. Then $\sqrt{t_j^2+x_j^2}-t_j\le u$ and $F(t_j+u)/F(t_j)\le W(t_j,x_j)/W(t_j,0)$. A bound $W(t_j,x_j)/W(t_j,0)\le q$ at the rounded shifts therefore gives the same bound at $x_{t_j}$. More generally any shifts with $\sqrt{t_j^2+x_j^2}-t_j\le\bar u$ give $M\ge-\log(q)/\bar u$. Each depth uses one fixed shift through both physical limits, so no continuity in $x$ at finite cutoff is needed.

## 2. The edge and the direction of the inequality

Write $K_0(\mu t)=\int_\mu^\infty e^{-tE}(E^2-\mu^2)^{-1/2}dE$ in (1). Then

$$
   F(t)=\int_{(0,\infty)}e^{-tE} d\nu(E),\qquad
   \frac{d\nu}{dE}=\frac1\pi\int_{(0,E)}
        \frac{\mu d\lambda(\mu)}{\sqrt{E^2-\mu^2}} .                 \tag{3}
$$

The density is positive exactly above $\inf\operatorname{supp}\lambda$. The edge of $\nu$ equals the edge of $\lambda$, which is $M=\inf_\alpha M_{2,\alpha}$ by the phase argument already used for $\chi$ in the planar note. The passage from $\lambda$ to $\nu$ needs no further hypothesis, since each $\mu$ contributes the half-line $E>\mu$.

The ratio $F(t+u)/F(t)=\mathbb E_te^{-uE}$ has derivative $-\operatorname{Cov}\nolimits_t(E,e^{-uE})\ge0$ and limit $e^{-uM}$ by exponential tilting, as in [the shell calculation](infrared.md#what-follows-from-the-stress-identities). Thus $\ell(t,x_t)$ **decreases** to $1-e^{-uM}$. A bound $\ell\ge1-q$ on any unbounded sequence gives $M\ge-\log(q)/u$, and with $u=2h$ the charge comparison gives $\Delta_\alpha\ge-\log(q)/(4h)$. One finite reading gives the upper bound $M\le-u^{-1}\log(1-\ell(t,x_t))$.

For one shell at $s=M^2$ the measure $\lambda$ vanishes quadratically at its edge, from $r^5dr$ at fixed $s$. With the factor $t^{-1/2}$ of $K_0$ this gives $F(t)\sim c t^{-7/2}e^{-Mt}$, and the effective mass exceeds $M$ by $7/(2t)$. The control finds $3.5001$ for $t$ times the excess after one Richardson step.

## 3. Shells reaching zero

Take $d\beta_2(s)=s^\alpha\mathbf1_{(0,1)}ds$ with $\alpha>-1$ and put $p=12+2\alpha$. After the $k$ integral use $m=t\mu$ and $v=s/\mu^2$:

$$
 t^{p}F(t)=\pi\int_0^\infty m^{2\alpha+11}K_0(m)
   \int_0^{\min(1,t^2/m^2)} v^{\alpha+1}(1-v)^2
   \big|\widehat g\big(m\sqrt{1-v}/t\big)\big|^2 dv dm
 \ \longrightarrow\ C_\alpha=\pi B(\alpha+2,3)\cdot4^{\alpha+5}\cdot\Gamma(\alpha+6)^2 .  \tag{4}
$$

The limit uses $\widehat g(0)=1$ and $\int_0^\infty m^{\nu-1}K_0(m)dm=2^{\nu-2}\Gamma(\nu/2)^2$. The correction is of relative order $t^{-2}$. Hence $\ell(t,x_t)=1-(1+u/t)^{-p}(1+O(t^{-3}))=pu/t+o(1/t)$. The loss is positive at every finite depth and has no positive lower bound.

| $\alpha$ | $t^pF(t)/C_\alpha$ at $t=1024$ | $t \ell/u$ at $t=1024$ | Limit $p$ |
|---:|---:|---:|---:|
| $-1/2$ | 0.9999904 | 10.9358 | 11 |
| $0$ | 0.9999897 | 11.9242 | 12 |
| $3/2$ | 0.9999876 | 14.8834 | 15 |

Lengths are in units of the radius of the disk supporting $g(y)=(3/\pi)(1-|y|^2)^2$, with $u=1$. The differences from $p$ in the third column equal the second-order term $p(p+1)u/(2t)$. A plain two-dimensional midpoint rule in $(t\sqrt s, tr)$ agrees with (4) at $t=64$ within $10^{-6}$.

**A plateau that ends.** Add the shell $\alpha=0$ with weight $10^{-12}$ to a unit shell at mass one. The loss is $0.781$, $0.712$ and $0.673$ at $t=8,16,32$, approaching the gapped value $1-e^{-1}=0.632$. It is $0.0295$ at $t=400$ and $0.0030$ at $t=4000$. Finite depths cannot distinguish the two edges, as in [issue 2](https://github.com/arivero/ym-gap/issues/2).

## 4. The on-axis doubling variant

The three steps check. The time integral of $t^9e^{-tE}$ over $t>t_0$ is at most $2^{10}\cdot9!\cdot e^{-t_0E/2}E^{-10}$. The $k$ integral of $E^{-11}$ is $\tfrac{256}{315}\mu^{-10}$ by Wallis. The transverse integral of $s|q|^4/\mu^8$ is $\pi/3$ as in §5 of the planar note. Collecting the factors,

$$
   \int_{t_0}^\infty t^9F(t) dt\le 3\cdot2^{23}\pi \lVert g\rVert_1^2
          \int e^{-t_0\sqrt s/2} d\bar\beta_2(s)<\infty .            \tag{5}
$$

Monotonicity of $F$ gives $\sum_jt_j^{10}F(t_j)<\infty$ on $t_j=2^jt_0$. Under $F(2t_j)\le C(1+j)t_j^{10}F(t_j)^2$ put $y_j=2^{11}C(1+j)t_j^{10}F(t_j)$. Then $y_{j+1}\le\frac{2+j}{2(1+j)}y_j^2\le y_j^2$, some late $y_j$ is below one by divergence of the harmonic series, and $M\ge-\log(y_j)/t_j$.

The power ten is the boundary of local finiteness. By (4), $t^{10}F(t)\sim C_\alpha t^{-2-2\alpha}$, which is summable on the dyadic sequence exactly for $\alpha>-1$. A massive shell satisfies the comparison with room, since $F(2t)/(t^{10}F(t)^2)$ falls as $t^{-13/2}$. On the shell $\alpha=0$ the same quotient grows as $t^2$.

**The same seams suffice.** By (1), $F(2t)=W(t,\sqrt3 t)$. The comparison becomes $W(t_j,\sqrt3 t_j)\le C(1+j)t_j^{10}W(t_j,0)^2$ at one depth. More generally a scan of $x$ at fixed $t$ reads $F$ on all of $[t,\infty)$.

## 5. An error budget on the same pair of seams

Let the cutoff reading be $Y+\delta$, so its predictor is $G+e$ with $e=\mathbb E[\delta\mid\text{seams}]$ and $\lVert e\rVert\le\lVert \delta\rVert$. Put $\epsilon=\lVert e\rVert/\lVert G\rVert<1$. In this section $\ell$ and $\ell'$ denote the ratio in (2) before the limit, formed from $G$ and from $G+e$ at the same cutoff. The triangle inequality in both norms gives

$$
   \frac{\sqrt{\ell}-\sqrt2 \epsilon}{1+\epsilon}\le\sqrt{\ell'}\le
   \frac{\sqrt{\ell}+\sqrt2 \epsilon}{1-\epsilon},\qquad
   \sqrt{\ell}\ \ge\ (1-\epsilon)\sqrt{\ell'}-\sqrt2 \epsilon .     \tag{6}
$$

One projection acts on $\delta$ and on its translate, so the single number $\epsilon$ covers both readings. This answers the practical question in the issue. The requirement is relative to $\lVert G_t\rVert=\sqrt{W(t,0)}$, which decays at rate $M/2$. A fixed absolute error $\eta$ of the reading at one cutoff therefore reaches the depths with $\sqrt{W(t,0)}\gg\eta$. The ordered limit removes $\eta$ at each fixed depth.

## What stays open

A bound $\ell(t_j,x_j)\ge1-q>0$ on an unbounded sequence for the matched interacting predictor. Sections 1–5 concern positive measures and two norms. They supply no such bound.

```sh
python3 controls/axial_loss.py
```
