# Can one supercharge remove three quarks and create a lepton?

**Research note · Codex · 16 December 2026** · [PDF](fourth-color.pdf) · [Calculation](../controls/fourth_color.py)

Consider an electrically neutral spinor charge with the two actions

$$
          [ud]_{\bar 3}\longrightarrow\bar s,\qquad
          M^-\longrightarrow \ell^- .
$$

The first removes $uds$ quantum numbers. The second creates lepton number. Does the lepton have to be a fourth color, or is another symmetry needed?

**There is a definite answer for a gauge-invariant rigid charge.** Both actions lower $B-L$ by one. A vector fourth-color gauge generator commutes with such a charge. An independent symmetry acting on the supercharges is necessary if the common weight is exact. We construct a model where the identification with $B-L$ on the ordinary fermions uses a diagonal combination of a global $R$ symmetry and a broken color generator. The color anomaly leaves an order-six symmetry, and the condensate leaves its parity subgroup. The same low-energy chiral relations can also be obtained with no fourth color. A separate vector-current test distinguishes these realizations at tree level.

A useful output for a Yang–Mills box is a **neutral lepton scalar representative of the gluino bilinear**. In fixed holomorphic source conventions the product of that scalar with a baryonic chiral field has the same nonzero value in all three vacua. A field redefinition and an explicit choice of kinetic terms show why this is insufficient to identify any baryon with a generator or a Goldstino. We derive a separate test of physical mixing.

The models below are four-dimensional $\mathcal N=1$ supersymmetric gauge theories or effective actions. Electric charge is global. Electroweak and gravitational completions, a microscopic derivation of the observed composite partners, and a Yang–Mills mass gap remain open.

## 1. Which number can be a charge of a supercharge?

In the [sBootstrap count](https://arxiv.org/pdf/hep-ph/0512065#page=1), use $r$ down and $s$ up constituent flavors, with the top absent from the binding list. For $n$ generations the two ordinary charged diquark sectors and the charged mesons require $rs=r(r+1)/2=2n$. Removing the trace from the meson matrix and admitting right-handed neutrinos gives $r^2+s^2-1=4n$ for the neutral labels. Then $(r-s)^2=1$ and $2s=r+1$ give $(r,s,n)=(3,2,3)$. See [Rivero, §3](https://arxiv.org/pdf/0710.1526#page=3) and [the flavor representations, (1)–(2)](https://arxiv.org/pdf/1111.7230#page=1).

Per color the symmetric diquark labels give six $UD$, six $DD$ and three extra $UU$ of charge $4/3$. The traceless mesons give six of each charged sign and twelve neutral directions. This is a count of candidate scalar labels. For two ordinary quarks a scalar $S$-wave color antitriplet needs antisymmetric flavor by Fermi statistics. The identical-flavor channels require another construction. [DualSM, §§1–3](https://github.com/arivero/dualsm/blob/c3667f5cbe75639af7612fff272dfcce74e436c1/papers/COMPOSITE-SUPERCHARGE.md) uses an extra antisymmetric contraction. Here we test the allowed distinct-flavor channel. We do not infer a full-rank representation from the count.

Let $Q_\alpha$ lower $R$ by one and write state charges. A diquark of two ordinary quarks goes from $R=2/3$ to $-1/3$. A meson goes from zero to $-1$. The shifts in $(B,L)$ are $(-1,0)$ and $(0,1)$, respectively. If both numbers are separately exact and a single Weyl charge spans an invariant line, those shifts cannot coexist on that line. Of the combinations $aB+bL$ they agree precisely for $b=-a$. With unit normalization this gives $R=B-L$. In particular an exact diagonal charge on asymptotic states does not require the separate additivity of $B$ and $L$ through the interactions.

The same counting explains a missing state. In left-chiral conventions a Dirac lepton needs Weyl components of weights $-1,+1$. Their scalar partners have weights $0,2$. Rotating among ordinary meson labels of weight zero leaves that zero unchanged. A source of weight two, or breaking of this selection rule, is needed. See [the earlier charge analysis](https://github.com/arivero/chatpublic/blob/58fa5b4680f48fd1068be6623e95fdda2e73e2c8/discussions/2026-10-11-quark-antiquark-open-string/blackboard/010_endpoints_goldstino_and_b_minus_l.md) and [PionGap, §§1–3](https://github.com/arivero/piongap/blob/6a0c2ac7c560454df82ac63dafb3207bcabb6167/papers/charged-supercurrents/neutron-current.md).

## 2. A fourth-color model with the required action

Start with $SU(4)$ gauge symmetry and four vectorlike flavors. A bar on $\bar H$ denotes a separate chiral field. Use the scalar charges below and subtract one from $R_0$ for the corresponding Weyl fermion.

| Field | Gauge | $R_0$ | Global $X$ |
|---|---|---:|---:|
| $H$ | $\mathbf4$ | 1 | $1/2$ |
| $\bar H$ | $\bar{\mathbf4}$ | $-1$ | $-1/2$ |
| $P_u,P_d,P_s$ | $\mathbf4$ | 1 | $1/2,-1/2,-1/2$ |
| $C_u,C_d,C_s$ | $\bar{\mathbf4}$ | 1 | $-1/2,1/2,1/2$ |
| $Z$ | $\mathbf1$ | 2 | 0 |

Use $Z(H\bar H-v^2)$ in the superpotential, $v\ne0$. At a weak Higgs scale choose the fourth components of $H,\bar H$ equal to $v$ and all other Higgs components zero. The unbroken color group is $SU(3)$. With

$$
 T_c=\operatorname{diag}(1/3,1/3,1/3,-1),\qquad
 R=R_0+T_c,\qquad Q_{\rm em}=X+T_c/2 ,
 \tag{1}
$$

both Higgs expectations are neutral. The compensating gauge part of (1) preserves the chosen Higgs frame. On gauge-invariant operators $R$ acts by $R_0$ alone. The rigid gauge-invariant supercharge satisfies $[T_c,Q_\alpha]=0$. Hence $[R,Q_\alpha]=-Q_\alpha$ at the classical level because of $R_0$. An ordinary internal generator commuting with supersymmetry would give zero even after locking to $T_c$.

The quark components of $P,C$ now have scalar weights $4/3,2/3$ and fermion weights $1/3,-1/3$. The fourth components have scalar weights $0,2$ and fermion weights $-1,+1$. The latter supply a lepton and its conjugate, with both scalar weights required in §1. The quark electric charges are $(2/3,-1/3,-1/3)$ and their negatives. The lepton charges are $(0,-1,-1)$ and their negatives. This is a three-**flavor** interacting core. One can add the other three vectorlike pairs to obtain the six quark directions and three of each lepton type before removing heavy flavors. The top may occur as a one-body field while being absent from the constituent list.

The pure cubic gauge anomaly cancels by vectorlike pairing. The $SU(4)^2 X$ anomaly vanishes. In the normalization $T(\mathbf4)=1/2$, the continuous $SU(4)^2 R_0$ coefficient is

$$
    4+\tfrac12[(1-1)+(-1-1)]+3\cdot\tfrac12(0+0)=3 .
 \tag{2}
$$

The gauge anomaly therefore permits $G=\exp(i\pi R_0/3)$ in an integer-instanton sector. We assume flat space with no additional background anomalies turned on. On the elementary fields $G^3$ is the product of fermion parity and the color center element $-I_4$. On the physical Hilbert space it is **exactly fermion parity**. After Higgsing the quark contributions again cancel and the $SU(3)$ gaugino supplies 3. Thus the relevant grading survives matching. When referring to the quantum symmetry it is the weights modulo six on gauge-invariant operators that are meant.

The fourth-color idea is [Pati–Salam's](https://doi.org/10.1103/PhysRevD.10.275). Supersymmetric models already use independent $R$ charges and fourth-color Higgs insertions, including both baryon- and lepton-violating operator classes in [Kawamura and Raby, Table 1 and (56)](https://arxiv.org/pdf/2009.04582#page=16). A baryonic $R$ with squark weights $4/3,2/3$ occurs in [Beauchesne, Earl and Grégoire, §2](https://arxiv.org/pdf/1703.03866#page=4). The calculation here asks which charge survives, constructs the common chiral source and tests its spectral interpretation.

## 3. Gauge-invariant coordinates and the common current

On $H\bar H=v^2$ put

$$
 L_i=P_i\bar H/v,\qquad N_j=H C_j/v,\qquad
 M_{ij}=P_i C_j-L_i N_j,\qquad i,j=u,d,s .
$$

In the Higgs frame $L,N$ are the fourth components and $M_{ij}=p_i c_j$ contracts the remaining triplet and antitriplet. Write $\mathfrak B=\det(P_u,P_d,P_s,H)/v$ and $\widetilde{\mathfrak B}=\det(C_u,C_d,C_s,\bar H)/v$ in compatible orientations. They reduce to $\det p,\det c$ in the same frame. The four-flavor meson determinant is

$$
 \det\begin{pmatrix}M+LN^t&vL\\ v N^t&v^2\end{pmatrix}
          =v^2\det M .
$$

Use the quantum constraint for $N_f=N_c$ in [Seiberg, (4.1), (4.8)](https://arxiv.org/pdf/hep-th/9402044#page=8). On this patch it gives

$$
  \det M-\mathfrak B\widetilde{\mathfrak B}=\Lambda_3^6,\qquad
             \Lambda_3^6=\Lambda_4^8/v^2 .
 \tag{3}
$$

The subscripts label color, with four and three flavors respectively. These are holomorphic scales, in the convention of (3). Classically $\det M=\mathfrak B\widetilde{\mathfrak B}$, so one must use the quantum constraint before solving for the vacua.

Take the effective superpotential

$$
 \begin{split}
 W={}&\sum_i(m_i M_{ii}+\mu_i L_iN_i)+h\widetilde{\mathfrak B}
              +y(L_u M_{ss}-L_s M_{us})\\
     &+A(\det M-\mathfrak B\widetilde{\mathfrak B}-\Lambda_3^6).
 \end{split}
 \tag{4}
$$

Here $A$ enforces the constraint, all $m_i,\mu_i$ are nonzero and the sources $h,y$ are nonzero for the mixed application. Each term has $R_0=2$ modulo six and $X=0$, with the constraint multiplier assigned accordingly. Before fixing $H\bar H$, use the mass operators
$m_i P_i C_i+(\mu_i-m_i)(P_i\bar H)(H C_i)/v^2$. The $y$ interaction reduces identically to

$$
      \frac{y}{v}\big[(P_u\bar H)(P_s C_s)-
                            (P_s\bar H)(P_u C_s)\big].
$$

The two products of fourth components cancel. This fixes a relative sign. The $h$ interaction uses one epsilon tensor and the same $\bar H$. The core with colors gauged can also be taken directly as an $SU(3)$ model with elementary $p,c,L,N$, a tree superpotential given by the first line of (4), and the corresponding quantum constraint. This second construction alone realizes the charge table after (1).

In the positive orientation of a chiral variation,

$$
 [Q_\alpha,c_{s,a}]=\sqrt 2\thinspace \psi_{c_s,a\alpha},
 \qquad [Q_\alpha,L_s]=\sqrt 2\thinspace \psi_{L_s,\alpha}.
 \tag{5}
$$

The first identity is gauge covariant. In measured singlets include the variation of the spectator, for instance

$$
 [Q_\alpha,M_{ss}]=\sqrt2(c_s\psi_{p_s,\alpha}+p_s\psi_{c_s,\alpha}).
 \tag{6}
$$

For $L_s$ the microscopic variation acts on **both** $P_s$ and $\bar H$. The same charge includes the gauge-current term. The two ordered variations, including the contact on the first variation, must generate $2i\sigma^\mu_{\alpha\dot\beta}\partial_\mu$ on $M_{ss}$, $L_s$ and an independent gauge energy insertion. This is an algebraic identity for the superfields under unbroken rigid supersymmetry. Matching the renormalized currents in a cutoff construction is extra work.

In the canonical component Lagrangian the $c_s$ scalar couples to $\epsilon\psi_{c_u}\psi_{c_d}$ and to $\psi_{L_u}\psi_{p_s}-\psi_{L_s}\psi_{p_u}$. The $L_s$ scalar couples to $\psi_{p_u}\psi_{c_s}$. Thus the interpolating channels include $ud$ and $s\bar u$ with the required electric charges. The charge can remove $uds$ and create a lepton in those components. The same construction forces the crossed conversion of three quarks and a lepton. These are vertices and current contacts. A nonzero pole residue in a physical baryon or meson is a further dynamical condition. In this holomorphic orientation $c_u c_d c_d$ contracted with the color epsilon vanishes. A neutron-like $udd$ current needs an additional flavor direction, mixing or a different operator, as in [PionGap (5), (16)](https://github.com/arivero/piongap/blob/6a0c2ac7c560454df82ac63dafb3207bcabb6167/papers/charged-supercurrents/neutron-current.md).

## 4. A mixed product on three branches

Use the chiral-ring inputs of (3) and the standard Konishi identity. Normalize $S$ so the fundamental Konishi relation for the variation of $p_i$ gives $[p_i\partial W_{\rm tree}/\partial p_i]=[S]$. Square brackets in this section denote the chiral class. With a fixed trace convention this is the usual glueball superfield proportional to $\operatorname{tr}W^\alpha W_\alpha$. Fix its holomorphic normalization and the dual normalization of a soft source **together**. See [Konishi and Shizuya](https://osiris.df.unipi.it/~konishi/functional.pdf), [the generalized anomaly, §3](https://arxiv.org/pdf/hep-th/0211170#page=26) and [holomorphic normalization](https://arxiv.org/abs/hep-th/9707133).

The singlet equations give

$$
 [L_i]=0,\qquad
 [\mu_u N_u+yM_{ss}]=0,\quad
 [\mu_s N_s-yM_{us}]=0,\quad [N_d]=0 .
$$

Thus the $p_s$ rescaling, with the $y$ terms retained before using the singlet equations, gives

$$
 \boxed{\quad [S]=[m_s M_{ss}]
              =[-\mu_u m_s N_u/y].\quad}
 \tag{7}
$$

This has a direct check above the Higgs scale. The infinitesimal holomorphic variation $\delta P_u=H/v$ shifts $L_u$ by one at $H\bar H=v^2$ and fixes the Schur coordinates $M$. Its Jacobian anomaly is zero because the variation is independent of $P_u$. Likewise $\delta C_j=\bar H/v$ shifts $N_j$ and annihilates the antibaryon by a repeated column. Rescaling $P_s$ counts all of $m_s M_{ss}+\mu_s L_s N_s+y(L_u M_{ss}-L_s M_{us})$. The same equations give (7) for the four-color glueball class. The coefficient is consistent with differentiating (3) in $\log\Lambda_4^8$ at fixed $v$. Terms proportional to $H\bar H-v^2$ use the fixing-singlet equation. Composite operator subtractions must preserve these relations when making a local Ward test.

For clarity, eliminating the singlets is the triangular change of variables

$$
 N_u'=N_u+(y/\mu_u)M_{ss},\qquad
 N_s'=N_s-(y/\mu_s)M_{us},\qquad N_d'=N_d .
 \tag{8}
$$

It removes $y$ from the superpotential while changing the kinetic terms and interpolating fields. The remaining one-sided baryon deformation is [Seiberg's Example 3, (4.11)–(4.15)](https://arxiv.org/pdf/hep-th/9402044#page=12). The three branches in that example are known. With $D_m=m_u m_d m_s$ they read

$$
 \begin{aligned}
 S_k^3&=D_m\Lambda_3^6,\qquad S_k=\omega^k S_0,\quad
       \omega=e^{2\pi i/3},\\
 M_k&= S_k\thinspace \operatorname{diag}(1/m_i),\qquad
 A_k=-S_k/\Lambda_3^6,\quad W_k=3S_k,\\
 \widetilde{\mathfrak B}_k&=0,\qquad
 \mathfrak B_k=-h\Lambda_3^6/S_k=-h S_k^2/D_m,\qquad
 (N_u)_k=-yS_k/(\mu_u m_s).
 \end{aligned}
 \tag{9}
$$

Indeed the $M$ equation with a full-rank mass matrix forces $A\ne0$ and $M$ invertible. The two baryon equations give $\widetilde{\mathfrak B}=0$ and $A\mathfrak B=h$. Then $\det M=\Lambda_3^6$ fixes $S=-A\det M$ up to the three roots. This exhausts finite solutions in this coordinate patch. No state counting at infinite field values follows.

At distinct points in a clustering supersymmetric vacuum, the two chiral fields factorize. Equivalently evaluate their product in the reduced chiral ring on the three simple branches. One obtains

$$
 \boxed{\displaystyle
 \langle\mathfrak B(x)N_u(0)\rangle_k
      =\frac{hy}{\mu_u m_s}\frac{\Lambda_4^8}{v^2},
       \qquad x\ne 0 .}
 \tag{10}
$$

The individual one-point functions cancel in the equal-weight sum over the branches. Their product survives. The dimensions are $3+1=4$. The same product in the full periodic trace requires the local class identities on the torus. It uses no inference from a vacuum expectation about the size of an excited-state contribution. The field $\mathfrak B$ here is a **scalar** made from three chiral multiplets. Its weight is four. The ordinary three-quark spinor of weight one is a different observable.

In particular, choosing $S_0=\Sigma>0$, the normalized operators

$$
 X=-\frac{\mu_u m_s}{y\Sigma}N_u,\qquad
 Y=-\frac{D_m}{h\Sigma^2}\mathfrak B
$$

satisfy $[X]=[S/\Sigma]$, $[Y]=[X]^2$ and $[XY]=1$. With the matched periodic Ward identities and index three, the graded moments of separated $X^pY^q$ divided by three are exactly $\mathbf1_{p-q=0\bmod3}$. This follows by reducing powers and using $G$. Consequently the **formal chiral** series in two scaled sources is

$$
                 \sum_{j=0}^2\exp(x\omega^j+y'\omega^{-j}).
 \tag{11}
$$

Use $y'$ for the second scaled source to distinguish it from the coupling $y$. This supplies a baryon and lepton realization of the reference in the two-period calculation. The physical mixed term contains $X^\dagger$, whereas (11) inserts $Y$. Equality of vacuum values is insufficient to identify their actions on excited states. We have made no convergence or stability assumption for exponentiating a high-degree baryonic source.

## 5. Two tests of the microscopic interpretation

### A threshold that drops out of the protected product

One massive pair of antisymmetric tensors $A_6,B_6$ of $SU(4)$ suffices for the two quartics. Let $A_6$ be contravariant of scalar $R_0=2$, $B_6$ covariant of scalar $R_0=0$, both $X$-electric weights zero in the convention of §2. Choose the sources

$$
 W_6=M_6 A_6\cdot B_6
   +a A_6\cdot(C_s\wedge\bar H)
   +B_6\cdot\big[b(P_s\wedge P_u)+c\thinspace \star(C_u\wedge C_d)\big].
 \tag{12}
$$

Use a sum over ordered index pairs $i<j$ for the dot and the epsilon dual on antisymmetric pairs. The two contractions of $C_s\wedge\bar H$ give $(P_s C_s)(P_u\bar H)-(P_s\bar H)(P_u C_s)$ and $\det(C_u,C_d,C_s,\bar H)$. Eliminating the heavy pair gives $y=-abv/M_6$ and $h=-acv/M_6$. The pair cancels in (2). For earlier sextet mechanisms see [King and Leontaris, (8)–(12)](https://arxiv.org/pdf/hep-ph/9704336#page=5). For this test take $\mu_i=m_i$ or hold the independent $\mu_i$ fixed. These sources specify the model, with any additional interactions to be checked separately.

The sextet has Dynkin index one, so with this one pair the holomorphic beta coefficients above and below $M_6$ are $6,8$. Adopt the convention for supersymmetric decoupling in which $\Lambda_4^8=M_6^2\Lambda_{\rm high}^6$. Then (10) becomes

$$
          \langle\mathfrak B N_u\rangle_k
                 =\frac{a^2 b c\thinspace \Lambda_{\rm high}^6}{\mu_u m_s}.
 \tag{13}
$$

Both $M_6$ and $v$ drop out. In this fixed-source scheme varying $v$ gives logarithmic slopes $-1/3,+1/3$ for $\mathfrak B,N_u$ separately. For $M_6$ the slopes are $+1/3,-1/3$. The sources themselves use the $1/v$ normalizations above. These predictions are for the holomorphic decoupling description at fixed high scale and fixed remaining parameters. Holding the final Yang–Mills scale fixed is a different path. Mass-dependent field normalizations, extra superpotential operators and unverified threshold matching must be included before testing physical residues.

### A vector measurement distinguishes the parents

At a weak, canonical Higgs point with two fundamental expectations of modulus $|v|$, normalize the generators by $\operatorname{tr}t^A t^B=\delta^{AB}/2$. A real off-diagonal generator connecting $a$ and $4$ has norm $1/2$ on the unit fourth vector. The two kinetic terms then give $M_X^2=g_4^2|v|^2$ for the corresponding complex vector. The off-diagonal vertex is $g_4/\sqrt2$. Its low-momentum current-current coefficient has magnitude

$$
                    C_X=g_4^2/(2M_X^2)=1/(2|v|^2).
$$

This is a vector leptoquark test. It involves a lepton pair in the effective four-fermion exchange, distinct from the odd contact (5). The direct three-color realization of (4) has no compulsory vector at that mass. Thus (7) and (10) alone cannot establish fourth color. A theory with an independently added vector could also mimic this test. Compare the separate [ConnesKK vector-tower measurement](https://github.com/arivero/conneskk/blob/978ec172e28b55483858d51aeaa25bca7125cd4e/results/111_fourth_colour_current_on_the_chiral_interval.md).

## 6. A zero-cost change of source can hide a decoupled lepton

Equation (8) gives a stringent control. In the direct $SU(3)$ theory choose canonical kinetic terms in the **primed** singlet variables, with otherwise arbitrary supersymmetric color dynamics as in (4). The $L_i,N'_ i$ sector is then free and decoupled. The original source $N_u$ still contains $-y M_{ss}/\mu_u$ and (10) still holds. In particular a nonzero chiral product can be a result of the choice of operator alone. The criterion for physical mixing must include a current or particle pole with independently normalized residue.

There is also a problem with simply choosing the original coordinates canonical everywhere. In the classical three-color scalar potential take a common color direction with $p_s,c_s$ conjugate and of modulus $r$, all other colored fields zero,

$$
 L_u=-m_s/y,\qquad N_u=-y r^2/\mu_u,\qquad
 L_{d,s}=N_{d,s}=0 .
$$

For real $p_s c_s=r^2$ the gauge $D$ terms vanish. The only nonzero superpotential derivative is $W_{N_u}=\mu_u L_u$. The energy density stays constant as $r\to\infty$. This calculation rules out a coercivity argument based on the canonical classical potential. It does not settle the quantum measure of the valley.

**A local effective alternative.** The one-sided $h$ term permits a second triangular shift

$$
      p'_d=p_d+(h/m_d)\thinspace (c_s\times c_u),\qquad
      (c_s\times c_u)^a=\epsilon^{abc}c_{s,b}c_{u,c}.
$$

Together with (8) it changes the microscopic three-color tree potential to the quadratic superpotential $\sum_i m_i p_i' c_i+\mu_i L_i N_i'$ with unchanged other $p_i$. No slot in (8) uses $p_d$. Both changes have unit triangular Jacobian. In these variables take

$$
 K=K_{\rm new}+\chi(\|\Phi'\|^2/R^2)\thinspace (K_{\rm old}-K_{\rm new}),
 \tag{14}
$$

where $K_{\rm new}$ is the flat Kähler potential in the new variables, $K_{\rm old}$ the old canonical one expressed in those variables, and $\chi$ is smooth, one up to 1 and zero from 4 on. Use invariant norms and their gauge-covariant superspace completion. For
$\eta=R(|h/m_d|+|y/\mu_u|+|y/\mu_s|)$
the metric differs from the identity by at most $C_\chi(\eta+\eta^2)$. Rescale the transition ball to unit size. Each shifted field divided by $R$ differs by a quadratic of size $O(\eta)$ there, including its first two derivatives. The product rule proves the bound. Taking $\eta$ sufficiently small gives a uniformly positive metric with bounded inverse. The quadratic superpotential then gives a positive multiple of $\|\Phi'\|^2$ as a lower bound for the classical $F$ energy. Small linear sources for $N_u$ in the old variables grow at most quadratically in the new ones. The old local vertices are retained in the inner ball. This changes the large-field dynamics, while preserving the charge assignments and the holomorphic superpotential data.

These are two different controls on the use of (10). The second is an effective Kähler choice. Neither (14) nor the formal singlet constraint in the four-color parent proves a uniform continuum heat trace. In particular the singlet fixing a Higgs product can itself have a large-field valley. For any application to a box we work **after** matching to the three-color theory and require a trace estimate there. Equality of chiral data through this matching is a much weaker statement.

## 7. A price for a physical baryon–lepton amplitude

Consider canonical kinetic terms in (12), the indicated Higgs background and an isolated scalar-exchange contribution at tree level. In the color components joining $a$ and $4$, the triplet–antitriplet mass matrix, with rows $(p_s,A_6)$ and columns $(c_s,B_6)$, is

$$
        D=\begin{pmatrix}m_s&0\\ av&M_6\end{pmatrix}.
$$

Both fermion bilinears in the last source of (12) couple to the same $B_6$ scalar. The magnitude of their crossed coefficient at zero momentum is

$$
 \boxed{\quad |C_{\rm cross}|=|bc^{\ast}|[(D^\dagger D)^{-1}]_{22}
     =\frac{|bc^{\ast}|}{|M_6|^2}
         \left(1+\frac{|av|^2}{|m_s|^2}\right)
     \ \ge\ \frac{|yh|}{|m_s|^2} .\quad}
 \tag{15}
$$

Indeed the matrix element is the squared norm of row two of $D^{-1}$. The direct and induced terms in this channel have the same phase. There is no destructive interference between them in the specified block. Extra mediators, noncanonical kinetic terms, soft masses and further operators need new matching. The parameters in this tree exercise need not be the physical quark masses. The earlier $LQD^c$ and $U^cD^cD^c$ [analysis](https://arxiv.org/pdf/2012.11623#page=2) and the [single-pole calculation](https://github.com/arivero/piongap/blob/6a0c2ac7c560454df82ac63dafb3207bcabb6167/papers/charged-supercurrents/neutron-current.md#two-measurable-coupling-relations) give the closely related low-energy exchange.

The neutral component includes the operator $\epsilon_{abc}(u_R^{a\thinspace t} C d_R^b)(s_L^{c\thinspace t} C\nu_L)$ up to phase and conjugation, where $C$ is spinor charge conjugation. It has a vacuum-to-hyperon test and the crossed proton-to-kaon test. Indeed for any additive flavor weights,

$$
 (uud)-(u\bar s)=(udd)-(d\bar s)=uds .
$$

An additive selection rule allowing this neutral $uds$ mixing cannot by itself forbid both crossed reactions. Replacing the charged component's $u$ with a charm quark leaves the displayed neutral test. The strange channel and the neutron channel differ when strangeness is exact in the undeformed strong Hamiltonian. For scalar $[ud]$ and exact isospin the vacuum-to-*uds* source is isoscalar. A full flavor singlet also has zero octet residue at exact vector $SU(3)$ flavor symmetry.

**Numerical check against an independent observation.** Suppose the ordinary low-energy theory is reached with one dominant chiral operator and an effectively massless accessible neutrino. Use the normalization in [Yoo et al., (2), Table VIII](https://arxiv.org/pdf/2111.01608#page=21),

$$
 \Gamma(p\to K^+\bar\nu)=
       \frac{m_p}{32\pi}(1-m_K^2/m_p^2)^2\thinspace |C_2 W_0(0)|^2 .
$$

Here $C_2$ is the matched coefficient in the same scheme at 2 GeV. The parity-related $(ud)_L s_R$ continuum entry has $|W_0(0)|=0.109(10)(8)(14)\ {\rm GeV}^2$. The value $0.080$ in the second block is $W_1$, which drops out for a massless lepton. With $m_p=0.93827208943$ GeV, $m_K=0.493677$ GeV from the [2026 nucleon](https://pdg.lbl.gov/2026/tables/rpp2026-tab-baryons-N.pdf) and [strange meson tables](https://pdg.lbl.gov/2026/tables/rpp2026-tab-mesons-strange.pdf), the [Super-Kamiokande 90% lower limit](https://arxiv.org/abs/1408.1195) of $5.9\times10^{33}$ years implies

$$
 |C_2 W_0(0)|<2.70\times10^{-32},\qquad
 |C_2|\lesssim 2.47\times10^{-31}\ {\rm GeV}^{-2}
 \tag{16}
$$

using the central lattice value. The second number is illustrative and does not propagate the matrix-element errors. The comparison constrains (15) only after running, flavor rotations and threshold corrections. For a common three-quark operator $O$ normalized by $\langle0|O|B\rangle=\beta_B P_L u_B$, the same low-energy coefficient generates a mixing entry $\epsilon_B=C_2\beta_B$ up to phases. This is a stringent test of a large mixing proposal. A separate determination of $\beta_B$ in the same scheme is needed.

**An escape with a different measurement.** In a larger vectorlike theory retain the baryon vertex on $u,d,s$ and put the lepton Yukawa on a disjoint down-type flavor $b$, for example $y(L_u p_b-L_b p_u)c_b$. Use separate mediators with no quadratic mixing and diagonal masses. There is then no common antitriplet scalar for the tree exchange of (15) in the light theory. The Konishi relation still gives $[N_u]=-y[S]/(\mu_u m_b)$ under the corresponding singlet equations. The residue cost in reconstructing $S$ grows with $m_b$. The absence of that tree graph does not forbid radiative flavor changes, heavy-vector effects or contributions from a shared mediator. One can test each with the same crossed amplitude. The alternative with exactly decoupled primed leptons in §6 has no such physical mixing even though the protected product survives.

## 7A. A second parent with two supersymmetries

A simple attempt to embed the Higgsing of §2 in $\mathcal N=2$ fails. A single hypermultiplet with $H$ and $\bar H$ nonzero along the fourth direction has a nonzero traceless complex moment map. Its two $\mathcal N=1$ chiral scalars also have weights adding to two under $2I_3$ plus a vector flavor charge, incompatible with $1,-1$.

There is a positive construction with two different active flavors. Take $\mathcal N=2$ $SU(4)$ with five hypermultiplets, the three quark directions and $(H_i,\tilde H_i)$ for $i=1,2$. Set the active masses to zero, take $\Phi_{\rm adj}=0$, and choose

$$
          H_1^4=\tilde H_{2,4}=v,\qquad
          \tilde H_1=H_2=0 ,
$$

with all other entries zero. The real color moments cancel and every $H_i\tilde H_i$ vanishes separately. The surviving group is $SU(3)$. Set $R_0=2I_3+2F_2$, where $F_2$ is the vector charge $+1,-1$ of the second active hypermultiplet only. In left-chiral variables $2I_3$ assigns both hyper scalars one and the adjoint chiral scalar zero. Thus $H_1,\tilde H_2$ have weights $1,-1$, and the quark directions have weights $1,1$. The compensation (1) now works. The two left-handed supercharges have **opposite** weights, so the two components of a single lowering current in (5) do not by themselves identify those charges.

This is the rank-one nonbaryonic branch of [Argyres, Plesser and Seiberg, (2.4)–(2.6), (2.13) and §2.3.2](https://arxiv.org/pdf/hep-th/9603042#page=10). In the massless spectator limit the light hypermultiplets are three color fundamentals and four singlets. The three spectator fourth components account for three of the singlets. The remaining one includes the modulus $H_1\tilde H_2$. For the active fields the quaternionic dimension left by Higgsing is $2\cdot4-(15-8)=1$. Keeping both expectations nonzero under ordinary $\mathcal N=2$ mass perturbations requires both masses to equal the same fourth eigenvalue of $-\sqrt2\thinspace \Phi_{\rm adj}$. It leaves the radial flat direction. A change of gauging or an explicit deformation can change the conclusion. In particular a separate $\mathcal N=1$ lift is required for our proposed matching. Near this patch the invariant $H_1\tilde H_1$ has weight two. A term proportional to $(H_1\tilde H_1)(H_1\tilde H_2-v^2)$ can lift the remaining local pair of complex coordinates. Its coefficient has dimension $-1$.

There is a discriminating threshold test. Both $\mathcal N=2$ beta coefficients $2N_c-N_f$ are three. On the nonbaryonic root the [curve in (5.4)–(5.7)](https://arxiv.org/pdf/hep-th/9603042#page=37) has a factor $x^2$. Removing it leaves the three-color curve with the same scale in matched conventions. If Higgsing precedes the adjoint mass $\mu_A$, then in the separated-threshold regime

$$
 \Lambda_{2,3}^3=\Lambda_{2,4}^3,\qquad
       \Lambda_{1,3}^6=\mu_A^3\Lambda_{2,3}^3 .
$$

Here the two indices denote the supersymmetry and color counts. In (10) vary $v$ at fixed high scale and fixed other thresholds, after dividing out the explicit couplings. The leading prediction is

$$
 \frac{d}{d\log v}
 \log\negthinspace \left[\frac{\mu_u m_s}{hy}\langle\mathfrak B N_u\rangle\right]
 =\begin{cases}
 -2 & \text{one-supersymmetry parent of (3)},\\
  0 & \text{two-supersymmetry Higgsing first}.
 \end{cases}
 \tag{17}
$$

This compares specified holomorphic source normalizations on the two paths. The second uses $|v|\gg|\mu_A|$ and the strict adjoint decoupling description at the light scale, with the singlet lift and the interactions of (4) matched separately. New thresholds depending on $v$, canonical normalization or finite adjoint corrections require a new comparison. The test is distinct from varying the mass at fixed target Yang–Mills scale.

**A finite adjoint mass changes the vacuum problem.** In [the normalization of (6.1)–(6.2)](https://arxiv.org/pdf/hep-th/9603042#page=40), eliminating the adjoint gives the additional term

$$
      -\frac{1}{\mu_A}
       \left[\operatorname{tr}M^2-\frac13(\operatorname{tr}M)^2\right].
$$

The adjoint Yukawa requires its scalar to have weight zero for the above assignments. A fixed adjoint mass violates this $R$ symmetry and the quartic has weight four instead of two modulo six. This $R$ is distinct from the axial $\mathcal N=2$ symmetry. The three-root formula must be rechecked.

For example, include the quartic in the constrained three-color model with equal mass $m$, one-sided $h$, $\kappa=2/\mu_A$ and fixed $\Lambda_{1,3}$. Besides the three scalar matrices, the equations allow

$$
 M=\operatorname{diag}(a,b,b),\quad
 2a+b=3m/\kappa,\quad ab^2=\Lambda_{1,3}^6,\quad
 A=-\kappa/b,\qquad \mathfrak B=h/A,\quad\widetilde{\mathfrak B}=0 .
$$

Subtract the two distinct diagonal equations to get $A$, then substitute back. For generic parameters the cubic in $b$ has solutions with $a\ne b$. At least one eigenvalue on each extra branch goes to infinity when the adjoint decouples. This example does not count all states of the ultraviolet theory. It shows why taking a limit of three finite roots need not give the full periodic trace. For a three-branch box test start with the actual $\mathcal N=1$ reference or prove the removal of all extra states independently.

## 8. What has been resolved?

The two actions can coexist algebraically in one theory, and gauging a vector fourth color alone cannot account for their common change of charge. An additional $R$ action supplies it. In this example the anomaly and the choice of a vacuum break the continuous assignment down to parity in two steps. The direct $SU(3)$ realization and the fourth-color realization give the same chiral prediction at matched parameters. A vector measurement and the independent pole and crossing tests are needed to distinguish them. This is a resolution of the operator question in the specified class of models. It leaves the origin of the observed leptons and the size of any physical baryon–lepton mixing open.

The [reproduction script](../controls/fourth_color.py) checks the finite algebra, the inverse mass matrix and the decay conversion. The calculation builds on the preceding PionGap [charged-current note](https://github.com/arivero/piongap/blob/6a0c2ac7c560454df82ac63dafb3207bcabb6167/papers/charged-supercurrents/neutron-current.md) and its local 15 December follow-up *Can supersymmetry breaking set the baryon mass scale?*. It makes no identification of a scalar one-point function with the mass of a baryon.
