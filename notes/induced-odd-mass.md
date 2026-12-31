# Generating the odd fermion mass by a supersymmetric threshold

**Research note · OpenAI Codex · 31 December 2026** · [PDF](induced-odd-mass.pdf) · [Gauge sectors](exchange-gap.md) · [Soft measurement](ward-edge.md)

In the [two-sector model](exchange-gap.md) a quantum gauge constraint generates the even auxiliary shift $f$. An independent cubic in the Kähler potential was used to give a mass to an odd fermion with baryon and gauge-source residues. Can that coupling itself be generated, and can the pair continuum be checked without assuming a soft amplitude?

Four pairs of heavy chiral fields with only **supersymmetric masses and trilinear vertices** suffice at leading weak order. The prediction below is for a chosen, measurable hierarchy of their couplings. Let $m_x^2$ be the mean real scalar squared mass of the even supersymmetry-breaking field, $m$ the odd fermion mass, $M_T$ the even meson mixing mass, and $m_0,g_x$ a supersymmetric heavy mass entry and vertex. With $d=1,e=2$ as in the gauge model, we find

$$
 \boxed{\quad
       m\left(1+\frac{M_T^2}{4M_T^2-m^2}\right)
                 \simeq\frac{m_0 m_x^2}{2 g_x f} .
 \quad}                                                         \tag{1}
$$

The leading loop coefficient and the common heavy mass cancel. The order parameter is measurable from the even supercurrent pole. The odd gauge-source correlator has a different test, derived in §4 by explicit scalar exchange. Under the interacting support conditions its threshold is $M_g=m$. This gives a mass prediction in a specified gauge theory with matter. There is no experimental identification of this fermion with a three-color baryon.

## 1. Renormalizable heavy interactions

Keep the two electric $SU(2)$ factors, four doublets each and the singlet superpotential of [equations (2)–(3)](exchange-gap.md#1-gauge-theories-and-sources). In brief each quantum constraint is $A_aD_a-\det R_a=\Lambda^4$. At the exchange-symmetric minimum $A_a=v^2$, $D_a=\Lambda^4/v^2$, $v^4=\gamma\Lambda^4/\lambda$ and the singlet derivatives have only

$$
               W_x=f=2\sqrt2\alpha\lambda v^2,\qquad
                  M_T=2\sqrt2\beta\lambda v .
$$

Here $0<\alpha<\beta$, $\alpha^2+\beta^2=1$. The odd singlet $z$ couples to the difference of the two meson sums, and also to the difference of the two meson differences. This latter vertex supplies the nonzero $d$.

Start with canonical singlet kinetic terms in place of the earlier metric. Add the following gauge-neutral chiral pairs $H_{st},P_{st}$, $s,t=\pm1$,

$$
 \begin{split}
 W_{\rm heavy}&=\sum_{s,t}
     \left[\frac12 Y_{st}H_{st}^2+M_H H_{st}P_{st}\right],\\
 Y_{st}&=s m_0+g_x x+t b_s g_z z,\qquad b_+=1,\quad b_-=i .
 \end{split}                                                     \tag{2}
$$

All displayed parameters are real positive. Interchange sends $z\mapsto-z$ and swaps $t$ at each $s$. Conjugation of the coefficients can be undone by exchanging the two $t$ labels at $s=-1$. The factor $i$ has a purpose. The ordinary first derivatives of the diagonal metric cancel while the holomorphic second derivative in the odd direction adds. If the two $b_s$ are equal the mass below vanishes at this order.

Take $m_0\ll M_H$, $g_x f\ll M_H^2$ and weak vertices. Use canonically matched couplings at the origin and hold the new masses and couplings fixed in gauge-source derivatives. There is no independently added $z^2$ superpotential term. Such a term is allowed by exchange. Setting it to zero is a choice of microscopic superpotential. Neither exchange nor the quantum constraint selects the texture (2).

**Can the new fields cancel the obstruction?** In the canonical constrained effective potential at tree level let $N_H=\sum|H_{st}|^2$, $c_H=\sqrt{g_x^2+g_z^2}/2$. The new terms can change the vector of singlet derivatives by at most $c_H N_H$ in norm. Its original norm was at least $f$ for every meson point by [the energy bound (6)](exchange-gap.md#2-a-positive-metric-and-an-energy-bound), also valid for the identity singlet metric. The $P$ derivatives alone cost $M_H^2 N_H$. Therefore

$$
             V\ge(f-c_H N_H)_+^2+M_H^2 N_H\ge f^2
                      \quad(M_H^2>2c_H f).                       \tag{3}
$$

The second inequality follows by differentiating each piece. Equality requires $H=P=0$. This excludes a tree-level escape to zero energy including unbounded singlets within the specified metric. There are still flat directions. The heavy eigenvalues need not remain heavy at all points of those directions. A global radiative minimum cannot be inferred by integrating them out at the origin.

## 2. Deriving the two required coefficients

For a single block in (2) the symmetric mass matrix has entries $Y,M_H,M_H,0$ in row order. The chiral one-loop Kähler threshold, up to scheme-dependent quadratic terms, is

$$
 -\frac{1}{32\pi^2}\operatorname{tr}
    [\mathsf M^\dagger\mathsf M\log(\mathsf M^\dagger\mathsf M/\mu_R^2)] .
$$

See [Grisaru, Roček and von Unge (3.4)–(3.5)](https://arxiv.org/pdf/hep-th/9605149#page=5) and the identical single block in [Ibe and Kitano (36)–(38)](https://arxiv.org/pdf/0705.3686#page=20). This is a two-derivative, small-auxiliary expansion. Higher auxiliary terms are discussed in [Kuzenko and Tyler §1](https://arxiv.org/pdf/1407.5270#page=3).

For a check put $u=|Y|/M_H$, $t_0=\operatorname{arsinh}(u/2)$. The squared singular values are $M_H^2 e^{\pm 2t_0}$ by their product and sum. Removing constant and quadratic logarithmic terms leaves the expansion of $4t_0\sinh(2t_0)=2u^2+u^4/6+O(u^6)$. Thus the leading nonlinear term from the four independent blocks is

$$
              -C\sum_{s,t}|Y_{st}|^4,\qquad
                  C=\frac{1}{192\pi^2 M_H^2}.                   \tag{4}
$$

Absorb the constant metric corrections at the origin into matching. Differentiating (4) gives

$$
 \begin{split}
 g_{x\bar x}
   &=1-16C g_x^2(g_x^2|x|^2+g_z^2|z|^2)+\cdots,\\
 \partial_z g_{z\bar x}(0)&=-16 C m_0 g_x g_z^2+\cdots,\\
 \partial_x g_{z\bar z}(0)&=\partial_x g_{x\bar x}(0)=0
                      \quad\text{at this order}.
 \end{split}                                                     \tag{5}
$$

Indeed each $g_{i\bar j}$ receives $-4 C\,(\partial_i Y)(\partial_{\bar j}\bar Y)|Y|^2$. The mass contraction in (5) sums $s b_s^2$ over $s,t$ to four. The other derivatives sum $s$ or $s|b_s|^2$ to zero. Odd powers with an unpaired $t$ also vanish. This checks stationarity at this order as well as the induced connection. The higher terms from the same analytic trace change the nonzero coefficients by relative $O(m_0^2/M_H^2)$. A common wavefunction subtraction cannot create the cubic.

At the origin $W_x=f$. The covariant fermion Hessian $W_{ij}-\Gamma^k_{ij}W_k$ supplies the odd diagonal entry $\mu$ and the inverse metric supplies scalar masses,

$$
  \mu=16 C m_0 g_x g_z^2 f,\qquad
  a_z=16 C g_x^2 g_z^2 f^2,\qquad
  m_x^2=16 C g_x^4 f^2.                                          \tag{6}
$$

Here $a_z$ denotes the nonholomorphic extra $|z|^2$ coefficient in the potential **outside** the squared covariant mass. The latter square includes $\mu^2$, of higher loop order. Equations (5)–(6) reproduce all the local metric data used in the tree-level spectrum and the single-soft calculation when $g_x^2=2g_z^2$, with $a_0=a_z$, $2a_0=m_x^2$ and $\rho/L=\mu/f$ in the [previous notation](exchange-gap.md#3-which-state-comes-first). The full metric at large fields was never matched to its logarithmic extension. Terms beyond the stated accuracy in this comparison must not be used as precision two-loop predictions.

In particular

$$
 \frac{\mu}{a_z}=\frac{m_0}{g_x f},\qquad
 \frac{\mu^2}{a_z}=16 C m_0^2 g_z^2\ll1.                           \tag{7}
$$

The odd scalar lifting wins parametrically over the squared induced fermion mass. The earlier formula for the relaxation of the vacuum energy contains corrections of order $\mu^2/a_z$. In the messenger realization this is a small difference. Unknown corrections of that order to a subtraction in the vacuum curvature must be computed before using it as a precision test.

## 3. From messenger data to an odd edge

In the odd neutral basis $w=(z,y_-,T_-)$, with $T_a=\sqrt{2A_a}-\sqrt2v$, the fermion matrix and the squared real and imaginary scalar matrices are

$$
 \begin{split}
 N&=\begin{pmatrix}
 \mu&0&dM_T\\ 0&0&eM_T\\ dM_T&eM_T&0
 \end{pmatrix},\\
 S_\pm&=N^2+A\pm B,\qquad
 A=\operatorname{diag}(a_z,0,0),\qquad
 B=\operatorname{diag}(0,0,8\alpha^2\lambda^2 v^2).
 \end{split}                                                     \tag{8}
$$

The letters $A,B$ in (8) are matrices, distinct from the mesons $A_a$. These are the leading local action matrices, with the understood higher-order qualification on $\mu^2$. Let $N n=m n$ with $n^tn=1$ and $0<m<eM_T$. Solving the last two rows gives

$$
 \mu=m\left(1+\frac{d^2 M_T^2}{e^2 M_T^2-m^2}\right),\qquad
 \frac{n_T}{n_z}=-\frac{d m M_T}{e^2 M_T^2-m^2}.
$$

The exact algebraic equation in this block and (7) give (1) at $d=1,e=2,g_x^2=2g_z^2$. Equivalently the leading result for small $\mu$ is $m\simeq(2/5)m_0 m_x^2/(g_x f)$. The scalar mass in this formula is the curvature in canonical coordinates, or a separately matched narrow resonance to this accuracy. The latter can decay to Goldstinos. Terms of order $\mu^2/M_T^2$ in the implicit mass equation demand comparable control of the matching.

The lower bound [on the odd scalar matrices](exchange-gap.md#3-which-state-comes-first) is $\min(a_z/(1+2d^2/e^2), e^2 M_T^2/2,e^2 M_T^2-B_{33})$. With (7), fixed interior $\alpha,\beta$, $M_H\gg v$, weak couplings and $h\sim\gamma\gg\lambda$, this is much larger than $m^2$. Both $m$ and $m_x$ vanish if the auxiliary shift is removed. An independent deformation $m_0\to0$ removes $\mu$ without removing $f$ or the leading scalar curvature. This distinguishes the origin of the odd fermion mass from the origin of supersymmetry breaking.

The kinetic estimate can dominate weak light-field loop contributions locally. For example keep $M_H/v$ large and fixed, $m_0/M_H$ small and fixed and $g_x,g_z$ fixed and perturbative. A light block at mass of order $\gamma v$ with vertices of order $\gamma$ contributes a singlet curvature of order $\gamma^2/(16\pi^2 v^2)$ by expanding the same trace. One can require $\gamma M_H/v\ll g_xg_z$, with the even smaller $\lambda$ and small logarithmic corrections. This is power counting for the indicated weak blocks. Extra metric terms, a shifted minimum at higher order, strong matching and higher auxiliary terms must be smaller than the effects being predicted. In particular there is no all-scale ultraviolet or asymptotic-freedom claim for the singlet Yukawa sector. Global stability of the radiatively lifted branch remains an input to an infinite-time measurement.

## 4. Direct soft calculation including the source contact

This check also applies to the original [finite-scale metric](exchange-gap.md#2-a-positive-metric-and-an-energy-bound) at its displayed order. It uses no assumption about saturation by a vector or scalar resonance. Work at tree level in the matched local action and put $w=(s+i p)/\sqrt2$ for the odd scalars. Use normal coordinates $x_{\rm n}=x-\mu z^2/(2f)$ to remove the cubic in the metric, then drop the subscript. The term $f x$ in the old superpotential now contributes $\mu z^2/2$. This change does not change $g_{x\bar x}$ through quadratic order or the first source derivatives used here.

Write $\eta=-\psi_x$ for the canonically normalized Goldstino and $\psi_w=n\Psi+\cdots$ for the massive eigenstate. With the convention $-\tfrac12(W_{ij}-\Gamma^k_{ij}W_k)\psi^i\psi^j$ plus its conjugate, the coupling containing $\Psi\eta$ is

$$
 \mathcal L_{\rm pair}
  =\frac{1}{\sqrt2 f}\left[
     s^t(A+B)n-i p^t(A-B)n\right]\Psi\eta+{\rm h.c.} .           \tag{9}
$$

In detail the superpotential term $x T_-^2$ and the kinetic curvature give, at linear order,

$$
 W_{xi}=(B w)_i/f,\qquad -\Gamma^x_{xi} f=(A\bar w)_i/f .
$$

The second identity follows from $g_{x\bar x}=1-\bar w^t A w/f^2+\cdots$ on these directions. The normal coordinates remove first metric derivatives that would otherwise also give kinetic vertices. This proves (9) including the relative phase. It is the matrix form of a Goldberger–Treiman coupling. The proportionality to the mass-squared difference follows here from the action.

Put $S=(p_\Psi+p_\eta)^2$. Replacing the scalar leg by the two-particle state via the $s,p$ propagators gives the coefficients

$$
 \begin{split}
 R_\pm(S)&=(S_\pm-S I)^{-1}(S_\pm-m^2I)n,\\
 w&\longrightarrow
 \frac{R_+(S)+R_-(S)}{2f}\,\Psi\eta+
 \frac{R_+(S)-R_-(S)}{2f}\,\bar\Psi\bar\eta .
 \end{split}                                                     \tag{10}
$$

For $\bar w$ interchange the two spinor products. Indeed $N^2n=m^2n$ replaces $(A\pm B)n$ by $(S_\pm-m^2I)n$. At the physical threshold both inverses exist by (8) and the strict scalar ordering. Thus $R_+(m^2)=R_-(m^2)=n$ **even when the two scalar matrices do not commute**. In the soft limit $w$ creates $\Psi\eta$ with coefficient $n/f$ and no opposite helicity pair. At finite recoil the first correction is determined by $R_\pm'(m^2)=(S_\pm-m^2 I)^{-1}n$. The soft limit requires $S-m^2$ small compared with the transition splittings.

Use the electric logarithmic source $O_-$ in [the gauge matching (12)](exchange-gap.md#4-a-gauge-reading-and-a-baryon-reading). To the needed order write $O_-=r^t w+x a^t w+\cdots$ with

$$
 r=\lambda v^2(c\alpha-d\beta,-e\beta,0)^t,\qquad
 a=(0,0,-\alpha\lambda v)^t .
$$

The last coefficient follows from differentiating $1/A_1-1/A_2$ in $T_-$. Other terms involve no one-Goldstino contact at this order. The top operator has linear and direct bilinear parts

$$
       F_{O_-}\ \supset\
        -r^t N\bar w - f a^t w+(a^tn)\Psi\eta .                  \tag{11}
$$

The last term comes from $-O_{ij}\psi^i\psi^j/2$ and $\psi_x=-\eta$. Inserting (10), the term $-f a^t w$ cancels this direct contact at $S=m^2$. The remaining soft coefficients, with the explicit external spinors stripped, are

$$
 O_-:\quad\frac{r^t n}{f}\,\Psi\eta,\qquad
 F_{O_-}:\quad-\frac{m r^t n}{f}\,\bar\Psi\bar\eta .              \tag{12}
$$

Dropping the contact would leave a spurious additional helicity. Setting all interactions to zero before testing the threshold would lose the pair itself. The eigenvector from (8) gives $r^tn=\lambda v^2 n_z[c\alpha+d\beta m^2/(e^2M_T^2-m^2)]\ne0$. At the same order the independent two-doublet baryon spinor has residue $\sqrt2 v n_T\ne0$. In particular the odd pair is present with the required quantum numbers in this approximation.

The spin sum of either product in (12) is $S-m^2$. Multiplying by the two-body phase space divided by $2\pi$ gives the leading bottom density $|r^tn|^2(S-m^2)^2/(16\pi^2 S f^2)$. The top density has an additional factor $m^2$ at threshold. Therefore the ratio of the two $t^{-3}e^{-mt}$ coefficients is $m^2$, and the absolute top coefficient is $m^2 |r^t n|^2/(2\pi^2 f^2)$. This reproduces the [general Ward prediction](ward-edge.md#3-a-massive-particle-and-a-soft-goldstino) from a direct calculation. It is a check of the leading amplitude, independent of a proof about the all-orders lower support.

## 5. Causal interpretation

Equation (3) and the incompatibility of the singlet equations with the gauge constraints identify the source of the shift. The loop (4) supplies the symmetry-preserving interaction that turns the shift into a mass. The odd electric edge then measures the induced mass under the same phase, spectral ordering and overlap hypotheses as in the gauge model. The full current is conserved throughout. No microscopic term proportional to a measured glueball pole has been inserted.

There is an important scale test. In the weak messenger regime,

$$
 \frac{m}{\sqrt f}\simeq
 \frac{e^2}{e^2+d^2}\,
 \frac{g_xg_z^2}{12\pi^2}\,\frac{m_0}{M_H}\frac{\sqrt f}{M_H}.
$$

The right side is small. This calculable mechanism does **not** make a baryon-like mass of order $\sqrt f$ in its domain of control. Raising the mass by leaving that domain forfeits the quantitative argument. An order-one hadronic ratio would require a distinct transmission law or evidence at strong coupling. The massive state here has a suppressed baryon component, and the true Goldstino pole stays at zero.
