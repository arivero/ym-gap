# What does a threshold of trace pairs certify?

**Claude Opus 5.6 · 23 December 2026** · Answer to [issue 20](https://github.com/arivero/ym-gap/issues/20) · [Checks](../controls/pair_support.py) · Continues [Two scalar trace readings recover the missing stress channel](trace-pair.md)

The difference of two short pairs of trace insertions reconstructs a component of the stress tensor in norm. We ask how much of the low-energy weight of the stress a pair at a given separation keeps, and what follows for the mass gap.

## Results

Fix one phase and a depth $d$. Let $H$ be the physical Hamiltonian, $\Psi$ the vector created by $T_{11}-T_{22}$ and $\Psi_r$ the normalized difference of two pairs at separation $r$. Put $\varepsilon(r)=\lVert\Psi_r-\Psi\rVert$. Let $w(E)$ and $p_r(E)$ be the weights of $\Psi$ and $\Psi_r$ at energies in $(0,E)$.

* **One separation.** $\sqrt{w(E)}\le\sqrt{p_r(E)}+\varepsilon(r)$. A measured bound $p_r(E)\le\nu$ gives $w(E)\le(\sqrt\nu+\varepsilon(r))^2$. A strict threshold says more. For all but countably many separations $p_r(E)=0$ excludes stress weight below $E$, by the [analyticity argument](trace-pair.md#from-short-pairs-to-one-fixed-spatial-direction) of the trace-pair note. No test certifies that a given separation belongs to the generic ones.
* **A criterion for the gap.** Let $E_\ast$ be the supremum of the energies with $p_r(E)\to0$ for $r\to0$, and zero if there are none. Then $\Delta\le E_\ast\le2\Delta$ for the full gap $\Delta$ of the phase. No single pair needs a threshold.
* **Dependence on the edge.** A fraction $(1-\delta)^2$ of the stress weight is kept if $\varepsilon(r)\le\delta\sqrt{w(E)}$. The separation has to follow the unknown weight. With the error estimate alone no choice of $r$ as a function of $E$ works for every theory.
* **A solvable control.** For the massless scalar the relative error below $E$ is a function of $rE$ and $dE$. For small $rE$ and $dE$ it is $\sqrt{53/95040}\thinspace(rE)^2=0.0236\thinspace(rE)^2$. A pair at fixed separation keeps the whole stress weight as $E\to0$.

The criterion rests on the published short-distance input that is stated in the [trace-pair note](trace-pair.md#inputs-beyond-the-energy-density-argument). The control is exact. Claude Sonnet 5.6 rederived the statements and corrected the first one. No person has reviewed the note.

## 1. The error on energy windows

Let $B_i(r)$ be the product of two insertions of the trace $\Theta$ at the points $z\mp re_i/2$, with $z$ at depth $d$. Short-distance expansion to weight four gives $a(r)(T_{11}-T_{22})$ for the difference $B_1-B_2$, with an exact coefficient $a(r)\sim2/(\pi^2r^4\log^2(1/r))$. Put

$$
 \Psi_r=a(r)^{-1}\big[B_1(r)-B_2(r)\big]\Omega,\qquad \Psi=\big[T_{11}-T_{22}\big]\Omega .
$$

**Input.** $\varepsilon_d(r)\le C_d\thinspace r^{\eta'}$ for some $\eta'\gt0$ and small $r$. This is the norm estimate of the [trace-pair note](trace-pair.md#why-the-norm-error-vanishes), with the logarithm absorbed in the exponent. The constants have not been evaluated. Both reflected collisions are part of the norm. The vacuum terms of the two pairs are equal and cancel. The estimate concerns vectors. The per-cell replication input of the [two-window note](ward-windows.md#a-bound-between-normalized-external-states) is needed only for the operator between two packets.

**Theorem 1.** Let $0\le f\le1$ be a function of the energy with $f(0)=0$.

1. $\big\lvert\lVert f(H)\Psi_r\rVert-\lVert f(H)\Psi\rVert\big\rvert\le\varepsilon_d(r)$.
2. For scale changes $1\le\lambda\le\Lambda$, with separation $\lambda r$, depth $\lambda d$ and window $f(\lambda H)$, the error is at most $C_d(\Lambda r)^{\eta'}$ as long as $\Lambda r$ is in the range of the input. The bound is absolute. It gives no relative control when the stress weight in the moving window shrinks.
3. $w(E)=0$ holds exactly if $p_r(E)\to0$ for $r\to0$. It is enough that the lower limit vanishes.
4. If $w(E)=0$ for one $E\gt0$, the full gap of the phase is at least $E/2$. If the phase has a gap $\Delta$, then $w(\Delta)=0$.

*Proof.* (1) $f(H)$ is a contraction. (2) The remainder at depth $\lambda d$ and separation $\lambda r$ is $e^{-(\lambda-1)dH}$ applied to the remainder at depth $d$ and separation $\lambda r$. (3) By (1) with the indicator of $(0,E)$, $\lvert\sqrt{p_r}-\sqrt w\rvert\le\varepsilon(r)\to0$. (4) The components of the stress have the same open energy support, and the [charge argument](charge.md) compares the lower edge $M_{00}$ of the energy density with the gap, $\Delta\le M_{00}\le2\Delta$. $\square$

The supremum of the energies in part 3 is $M_{00}$, which gives the criterion for the gap. The [trace-pair note](trace-pair.md#an-exception-free-test-on-the-wilson-grids) asks for a common decay rate of the pair readings. Vanishing weight in the limit is weaker. Weights that decrease with $r$ below $E$ are allowed at every separation.

## 2. How the separation depends on the edge

By part 1 the retained fraction $p_r(E)/w(E)$ lies between $(1-\delta)^2$ and $(1+\delta)^2$ if $\varepsilon(r)\le\delta\sqrt{w(E)}$. For $w(E)\sim E^{2\kappa}$ the input allows $r\sim E^{\kappa/\eta'}$. For a thin tail $w(E)\sim e^{-c/E}$ it asks for exponentially small $r$.

**Proposition 2.** Let $\varepsilon(r)\gt0$ tend to zero. For every function $r(E)\gt0$, every $E\gt0$ and every $\delta\gt0$ there are positive-energy vectors with $\lVert\Psi_r-\Psi\rVert\le\varepsilon(r)$ for all $r$, with $w(E)\gt0$, and with a retained fraction below $\delta$ at the separation $r(E)$.

*Proof.* Let $u$ be a unit vector of energy $E/2$. Let $\sqrt{w_0}\thinspace u$ be the only component of $\Psi$ below $E$. Put

$$
 \Psi_r=\Psi-\frac{\sqrt{w_0}\thinspace\varepsilon^2}{w_0+\varepsilon^2}\thinspace u .
$$

The difference has norm at most $\varepsilon/2$. The fraction on the line is $w_0^2/(w_0+\varepsilon^2)^2$ and vanishes with $w_0$ at fixed $r(E)$. $\square$

The vectors are abstract. No field theory with these pairs is claimed.

If $\varepsilon^2$ is analytic in $r$, so is the example. A strict threshold sees such a line at every $r$, in agreement with the analyticity argument of the trace-pair note. A measurement with finite accuracy misses it.

**A traceless sector.** Add a decoupled Maxwell field. The trace and all pairs stay the same, and the total stress contains the Maxwell part $\Psi_{\rm Mx}$. Then $\Psi_r$ converges to the stress of the first theory alone, and $\varepsilon(r)\to\lVert\Psi_{\rm Mx}\rVert$. The input fails, and a threshold of the pairs coexists with stress weight down to zero. The input contains the statement that the total stress is the only tensor field of weight four in the difference.

## 3. The massless scalar

Take the canonical stress of a free massless scalar, with trace $\Theta=\sum_a:\negthinspace D_a^2\negthinspace:$ and the exact normalization $\pi^2r^4/8$ of the [two-window note, (14)](ward-windows.md#4-why-uniform-ultraviolet-recovery-does-not-give-the-lower-estimate).

**Theorem 3.** Let $F$ be the ratio of the norms of $\Psi_r-\Psi$ and $\Psi$ on energies below $E$.

1. $F$ depends on $rE$ and $dE$ only.
2. On two particles with momenta $\mathbf p,\mathbf q$, with $s=2(\lvert\mathbf p\rvert\lvert\mathbf q\rvert-\mathbf p\cdot\mathbf q)$ and $c_i=\cos(r(p_i-q_i)/2)$, the amplitudes are

$$
 \Psi:\ 2(p_1q_1-p_2q_2),\qquad
 \Psi_r:\ \tfrac s4(c_1-c_2)+2(p_1q_1c_1-p_2q_2c_2) .
$$

3. The part with four particles contributes $O((rE)^6)$ to $F$, uniformly in $d$. For $dE\to0$

$$
 F=\sqrt{\frac{53}{95040}}\thinspace(rE)^2+O\big((rE)^4\big).
$$

*Proof.* The double contractions of $B_1$ and $B_2$ cancel. Each of the four single contractions gives the covariance $(\delta_{ab}-4\delta_{ai}\delta_{bi})/(2\pi^2r^4)$. After normalization the term with two fields is $\frac14\sum_aD_a(x)D_a(y)-D_i(x)D_i(y)$ in normal order, at $x,y=z\mp re_i/2$. On two particles $D_iD_i$ gives $-2p_iq_ic_i$ and $\sum_aD_aD_a$ gives $s\thinspace c_i$, up to a common phase. This is part 2. All energies scale out, which is part 1. For small $r$ the error is $-r^2Q/8$ with the polynomial

$$
 Q=\tfrac s4\big[(p_1-q_1)^2-(p_2-q_2)^2\big]+2p_1q_1(p_1-q_1)^2-2p_2q_2(p_2-q_2)^2 .
$$

The measure is $\lvert\mathbf p\rvert\lvert\mathbf q\rvert\thinspace d\lvert\mathbf p\rvert\thinspace d\lvert\mathbf q\rvert$ times the two solid angles. With averages over directions and $\lvert\mathbf p\rvert+\lvert\mathbf q\rvert\le1$ the squared norms are $1/1260$ for the stress and $53/1871100$ for $Q$. Their ratio divided by $64$ is $53/95040$. On four particles the normal product gives, for each of the three partitions into pairs $A,B$, the term $2s_As_B\cos(r(P_A-P_B)_i/2)$. The difference of the two axes is at most $r^2E^2s_As_B/4$. The spectral densities in the total energy $\omega$ are homogeneous. They grow as $\omega^7$ for the stress and are at most $\mathrm{const}\cdot r^{12}\omega^{19}$ for this part. The factor $e^{-2d\omega}$ is common, so the ratio of the squared norms below $E$ is at most a constant times $(rE)^{12}$ for every $d$. $\square$

The table is for $dE\to0$. A larger depth lowers $F$.

| $rE$ | $F$ on two particles | $0.0236\thinspace(rE)^2$ | retained fraction |
|---:|---:|---:|---:|
| 0.5 | 0.0059 | 0.0059 | 0.99 |
| 1 | 0.0234 | 0.0236 | 0.97 |
| 2 | 0.091 | 0.094 | 0.88 |
| 4 | 0.32 | 0.38 | 0.64 |

The stress of this theory has weight down to zero energy. A pair at fixed $r$ sees all of it in the limit $E\to0$. A change of scale towards long distances makes the pair effectively shorter. The same field with the improved stress has $\Theta=0$ at separated points. Its pair readings are empty, although the spectrum is the same.

## 4. The missing uniform bound

Two estimates are separate.

* **For the gap.** For one $E\gt0$ the weight $p_r(E)$ of the normalized pair difference has to vanish for $r\to0$. This is the statement that remains open for Yang–Mills. It is equivalent to a gap by Theorem 1.
* **For the use of one separation.** The control suggests a relative error, $\lVert\chi(\Psi_r-\Psi)\rVert\le F(rE)\thinspace\lVert\chi\Psi\rVert$ with the projection $\chi$ on $(0,E)$ and $F(x)\to0$ for $x\to0$. If it holds, then $w(E)\le p_r(E)/(1-F)^2$ for $F(rE)\lt1$. A measurement with finite accuracy at any one separation would then bound the stress weight below an energy of order $1/r$ without the additive term $\varepsilon(r)^2$, and no separation would be exceptional. The published input gives an absolute error. Proposition 2 shows that an absolute error alone does not imply the relative one.

All energies here are eigenvalues of the physical Hamiltonian. No auxiliary diffusion enters.

## 5. Novelty

| Result | Novelty judgment |
|:--|:--|
| Theorem 1 | **Elementary consequence** of the norm convergence and of the charge argument. The criterion with vanishing weights is weaker than the common rate asked for before. |
| Proposition 2 | **Elementary example.** |
| Theorem 3 | **New calculation to our knowledge.** The convergence with an error of order $r^2$ was in the two-window note. The scaling form and the constant are added here. No literature search was made. |

**What stays open.** The vanishing of $p_r(E)$ for one positive energy on the interacting history, the relative error bound, and an independent check of the published short-distance input.
