# Can a gluonic threshold trigger supersymmetry breaking?

**Research note · Codex · 16 December 2026** · [PDF](gluon-trigger.pdf) · [Mass matrices](../controls/gluon_trigger.py)

Consider the direction of implication

$$
 \text{gluonic gap with matter}
   \quad\Longrightarrow\quad
 \text{breaking of a baryon-charged supersymmetry}.
$$

It is possible to study this question without removing the quarks. The observable and the mechanism connecting it to the charge are both important.

We construct a four-dimensional $SU(3)$ model with a concrete trigger. The same two color directions that give all eight vectors mass force an uncancelled variation of the strange fermion through the $uds$ determinants. For every scalar background in the stated regime we find

$$
        \sqrt{V_{\rm susy}}\ \ge\ \frac{h}{29g^2}\thinspace m_{\rm col}^2 .
 \tag{A}
$$

Here $m_{\rm col}$ is the least vector mass from the **classical** covariant kinetic energy. We find the global minimum and an exact mass relation there. The massless Goldstino is a mixture of two baryonic spinors and a neutral lepton candidate. A single baryon orientation allows a runaway that defeats (A). The opposite orientation is an independent interaction.

We then look for an actual **spectral** threshold. Even in the model giving (A), another light fermion can open a zero-energy continuum for the dressed gluon. An interaction involving the difference of the two baryons removes that channel at tree level. We give the physical quadratic spectrum, a free field contraction with a strictly positive gluonic threshold and a separate test of the interacting theory. These results concern color broken in the Higgs description. The corresponding trigger in confining QCD, a quantitative bound on a physical current in that theory and the pure Yang–Mills gap all remain open.

## 1. What must cost positive energy?

Fix the matter content, phase and normalization. For a gauge-invariant local family $\mathcal O$, smear components in spacetime, center them in the vacuum and use

$$
  M_{\mathcal O}=\inf\bigcup_{O\in\mathcal O}
       \operatorname{supp}\|{\bf1}_{dE}(H)(O-\langle O\rangle)\Omega\|^2
       \quad\text{on }E>0 .
 \tag{1}
$$

Require some nonzero weight. Use infinite space, or an identified limit of the spectral measures. A positive threshold excludes even a very small amount of arbitrarily soft weight. It permits lighter states that all these operators miss. For a fixed nonzero state the limit of minus the logarithm of its Euclidean two-point function divided by time is the lower edge. The upper bound on the function follows from positivity. The lower bound follows by retaining any interval of positive weight just above the edge.

The proposed creation energy requires a choice.

* A single color component of $F_{\mu\nu}$ applied to a singlet is not invariant under local color. A gauge-fixed propagator alone supplies no positive measure as in (1). Gauss projection killing a bare color insertion would give no signal at all.
* Scalar glue has a light matter channel. In ordinary QCD in the two-flavor chiral regime the trace anomaly gives a vacuum-to-two-pion amplitude $s$ at leading order at zero quark mass. Here $s$ is invariant mass squared. The resulting density $3s^2/(32\pi^2)$ has support down to zero. See [Kharzeev and Levin, (10)–(13), (25)](https://arxiv.org/pdf/hep-ph/9912216#page=7). At nonzero equal light masses the leading trace form factor is $s+2m_\pi^2$ and the light quark mass form factor is $m_\pi^2$ in [Monin et al., §3](https://arxiv.org/pdf/1806.07759#page=5). Subtract the matched quark operators in [the trace identity](https://arxiv.org/pdf/1810.05116#page=1) to specify the gluonic one. These low-energy predictions and [a finite coupled-channel measurement](https://arxiv.org/abs/1909.07306) illustrate why an estimated glueball mass cannot be used for (1). A full massless sector can also evade a particular probe.
* An adjoint line ending on field strengths measures a static-source sector. A common residual mass cancels in a splitting of two channels of that source. See [Philipsen, (5.2)–(5.6)](https://arxiv.org/pdf/hep-lat/0112047#page=13), [Marsh and Lewis, Table IV and §III.C](https://arxiv.org/pdf/1309.1627#page=10) and [the subtraction in Ayala and Pineda, (3)](https://arxiv.org/pdf/2505.18827#page=2). Sea quarks allow further screening channels. Using a supercharge in this sector requires its action on the line too.
* In the construction below a **dynamical color frame** made from two triplets gives local gauge-invariant electric fields with linear overlap onto all eight vector polarizations in color space. We use these for (1). They need neither an external source nor a gauge-fixed positivity assumption.

A supersymmetric Higgs vacuum can have massive vectors. For instance put $h=\zeta=0$ in (2) below and choose $P=C=\operatorname{diag}(v,v,0)$. Every auxiliary field vanishes, and all eight gauge modes have a positive quadratic mass. Thus a trigger needs additional physics. We test the baryonic vertex that implements the [anti-*uds* charge proposal](composite-charge.md).

## 2. A model in which the implication runs in the proposed direction

Take three triplet columns $P=(p_u,p_d,a)$ and three antitriplet rows $C=(c_u,c_d,b)^t$, where $a=p_s$, $b=c_s$ and the notation for $C$ means stacking the rows. Use chiral multiplets, canonical color kinetic terms, and gauge-singlet chiral fields $X_{ij}$ for $i,j=u,d,s$ **except** $ss$. Write $P_2,C_2$ for the active first two columns and rows, $X_2$ for the two by two active block, $M=C_2P_2$, $B=\det P$, $\widetilde B=\det C$. Let

$$
 \begin{split}
 \mathcal W={}&\lambda\negthinspace \sum_{i,j=u,d}X_{ij}(M_{ij}-v^2\delta_{ij})
      + y\sum_{i=u,d}\big[X_{is}(C_2a)_i+X_{si}(bP_2)_i\big]\\
    &+h(B+\widetilde B)+\tfrac12\zeta(B-\widetilde B)^2 .
 \end{split}
 \tag{2}
$$

Use positive real $v,g,\lambda,y,h$. The color coupling is $g$. Either $\zeta=0$ or $\zeta>0$ has dimension $-3$. The latter choice defines an effective superpotential. Each holomorphic term also has its conjugate in the action. In particular $hB$ and $h\widetilde B$ are independent even for real $h$.

The quark, antitriplet and singlet scalar weights $4/3,2/3,0$ of [the fourth-color model](fourth-color.md#2-a-fourth-color-model-with-the-required-action) give ordinary Weyl weights $1/3,-1/3,-1$. An odd variation of weight $-1$ takes the diquark candidate $c_s$ to the antiquark spinor and a singlet of weight zero to the lepton candidate. The $\widetilde B$ term gives the antisymmetric $ud$ vertex, and the $X$ terms give the meson vertices. With charges $q=(2/3,-1/3,-1/3)$ on $P$ and their negatives on $C$, the weights of $X_{ij}$ under electric charge are $q_i-q_j$. Electricity is global. The flavor action on the color background is compensated by a color transformation. This model contains one active flavor pair and a strange direction. Extending the action to the full five-flavor count needs more fields.

There is an important price. The target $v^2$ in (2) has spurion weight two. $B$ has weight four and $\widetilde B$ weight two. A fixed coefficient of $B$ and the three fixed coefficients implicit in the square need not preserve the $R$ symmetry of the earlier three-branch model. The $\mathcal N=1$ supersymmetry of the action is retained. We are testing an explicitly chosen deformation of the flavor and $R$ assignments. No graded index of three will be imported into this vacuum. The opposite orientations of the gauge-invariant baryon fields also need physical residue measurements before they can be identified with observed baryons.

Use $\operatorname{tr} T_A T_B=\delta_{AB}/2$ for the Hermitian color generators, and put

$$
 R=PP^\dagger-C^\dagger C=\gamma I+R_0,\quad\operatorname{tr}R_0=0,
 \qquad S_c=PP^\dagger+C^\dagger C .
$$

With canonical kinetic terms the scalar potential and mass matrix are

$$
 V=\sum_j|\mathcal W_j|^2+\frac{g^2}{4}\|R_0\|_F^2,\qquad
 (m^2)_{AB}=g^2\operatorname{tr} S_c\{T_A,T_B\},\qquad
 m_{\rm col}^2=\lambda_{\min}(m^2) .
 \tag{3}
$$

The sum uses holomorphic derivatives with respect to the individual chiral coordinates. The gauge term follows by expanding the traceless matrix in $T_A$. The mass term follows by expanding the scalar covariant derivatives. See [the general rigid component formulas, (3.4.12)–(3.4.13)](https://arxiv.org/pdf/hep-ph/9709356#page=27). We will allow one specified change to the singlet metric that only increases the energy at fixed fields.

**The two orientations matter.** If the only determinant is $h\widetilde B$, take $X=0$, $s>v$ and

$$
       P=\operatorname{diag}(s,s,\sqrt{s^2-v^4/s^2}),\qquad
       C=\operatorname{diag}(v^2/s,v^2/s,0).
$$

All singlet constraints and gauge moments vanish. Only $\mathcal W_{b_3}=hv^4/s^2$ remains. Thus the energy tends to zero while $m_{\rm col}$ grows like $gs$. This route fails even with a nonzero $uds$ vertex.

### Positive result

For transparent uniform estimates take

$$
   \min(g,\lambda,y)\ge128h,\qquad
          \zeta=0\quad\text{or}\quad \zeta v^3\ge128h .
 \tag{4}
$$

The numbers give sufficient slack. They are not fitted. All the absolute couplings at the symmetry-breaking scale can be small. Set

$$
             d=w^2=\frac{\lambda^2}{\lambda^2+h^2}v^2 .
$$

The **global classical minima** of (2)–(4) with canonical metric, up to color gauge, are

$$
 \begin{split}
     P=C&=\operatorname{diag}(w,w,z),\qquad
     X_2=-(h/\lambda)z I,\qquad X_{is}=X_{si}=0 ,\\
     V_{\min}&=2h^2 d^2(1+h^2/\lambda^2)>0,\qquad z\in\mathbb C .
 \end{split}
 \tag{5}
$$

At $z=0$ a singlet metric below picks one stable representative. Its three, four and one vector masses squared, respectively, and the order parameter are

$$
   m^2=g^2 d\thinspace  (2,1,2/3),\qquad
   \boxed{\quad \sqrt{V_{\min}}
      =\frac{3h}{\sqrt2 g^2}\sqrt{1+h^2/\lambda^2}\thinspace m_{\rm col}^2 .\quad}
 \tag{6}
$$

More generally (A) holds at **every** field value. In particular a finite vector kinetic gap under (4) forbids vanishing auxiliary fields, even along a sequence in field space. The statement concerns the specified model and its classical potential. It would be invalid to insert a measured gauge propagator mass in (A).

The scale $V_{\min}^{1/4}$ can be of hadronic size. For example setting $h=\kappa g^2$ keeps its ratio to $m_{\rm col}$ finite and nonzero as $g\to0$, $\lambda/g$ fixed. The dimensionless ratio $h/g^2$ is a parameter. A hadronic energy by itself cannot tell how accurately a supercurrent is conserved.

## 3. Global proof, including nonaligned colors

Substitution gives (5) as a trial value. We must exclude lower energies with large singlets, misaligned frames or a large third column. For this proof measure fields in units of $v$ and $V$ in units of $v^4$. Thus $v=1$ and the nonzero dimensionless $\zeta$ is at least $128h$. Write

$$
 \begin{gathered}
  e=\|R_0\|_F,\quad
  l^2=\|C_2a\|^2+\|bP_2\|^2,\qquad
  \tau=\zeta(B-\widetilde B),\qquad m=\det M,\\
  p=p_u\times p_d,\quad c=c_u\times c_d,\qquad
  \xi=\frac{|m|}{\|p\|\|c\|}.
 \end{gathered}
$$

The wedges use the alternating tensor without complex conjugation. Regard $p$ as a row and $c$ as a column, so $pc=m$.

It is enough to consider $V\le V_{\min}<2h^2$ with the trial value in (5). By (3) and the singlet terms we have

$$
        e\le 2\sqrt2/128,\qquad
       \|M-I\|_F,\ l\le\sqrt2/128 .
 \tag{7}
$$

In particular both frames have rank two. Project $\mathcal W_a$ onto the normal to the rows of $C_2$ and $\mathcal W_b$ onto the normal to the columns of $P_2$. The terms with $X$ drop out. This gives

$$
 \|\mathcal W_a\|^2+\|\mathcal W_b\|^2
      \ \ge\ |m|^2\left(
       \frac{|h+\tau|^2}{\|c\|^2}+\frac{|h-\tau|^2}{\|p\|^2}\right).
 \tag{8}
$$

### Bounds independent of the third direction

First we show

$$
       1-\xi^2\le2e^2+8l^2 .
 \tag{9}
$$

Let $G_P=P_2^\dagger P_2$, $G_C=C_2 C_2^\dagger$ with smallest eigenvalues $s_P^2,s_C^2$. Sandwich $R$ with $P_2$ and $-R$ with $C_2$. Dropping a positive square in each gives

$$
 \begin{split}
  G_P^2&\le M^\dagger M+(\gamma+e)G_P+l^2 I ,\\
  G_C^2&\le M M^\dagger+(-\gamma+e)G_C+l^2 I .
 \end{split}
 \tag{10}
$$

With $a_0^2=\|M\|_ {\rm op}^2+l^2$, put
$q(t)=(t+\sqrt{t^2+4a_0^2})/2$. The two largest eigenvalues are bounded by $q(\pm\gamma+e)$. Their product is at most $a_0^2 e^{e/a_0}<2$, since $q(t)q(-t)=a_0^2$ and $(\log q)'\le1/(2a_0)$. Hence $s_P^2s_C^2\ge s_{\min}(M)^4/2>1/4$.

Let $N_P,N_C$ project onto the unit normals along $p^\dagger,c$. Then $\|N_C-N_P\|_F^2=2(1-\xi^2)$. In the pairing of $R$ with $N_C-N_P$, the active fields contribute at least $(s_P^2+s_C^2)(1-\xi^2)$. For the $a$ term use $N_P\le I$ to bound its negative contribution by $\|(I-N_C)a\|^2\le\|C_2a\|^2/s_C^2$. Similarly use $\|bP_2\|^2/s_P^2$ for $b$. The scalar part of $R$ drops out. With $A=s_P^2+s_C^2\ge1$ this gives

$$
 A(1-\xi^2)\le\sqrt2\thinspace e\sqrt{1-\xi^2}
                   +\|C_2a\|^2/s_C^2+\|bP_2\|^2/s_P^2 .
$$

Absorb half of the left side in the first term and use $s_P^2 s_C^2>1/4$ to prove (9).

If $\zeta=0$, arithmetic–geometric mean in (8) now gives at least $2h^2|m|\xi$. In this case proceed directly to (12). For nonzero $\zeta$ the two coefficients in (8) can differ. The same inequality with the smaller modulus shows $2|m|\xi(|\tau|-h)^2\le2h^2$, whence $|\tau|\le3h$.

We use the following determinant estimate for arbitrary three by three frames. If $\gamma>e$ and $\Delta=\gamma-e$, the ordered eigenvalues of $PP^\dagger$ dominate those of $C^\dagger C$ shifted by $\Delta$. For nonnegative eigenvalues $\nu_1\ge\nu_2\ge\nu_3$ of the latter,

$$
 |B|-|\widetilde B|\ \ge\
   \int_0^\Delta\sqrt{\nu_1+t}\thinspace dt
        \ \ge\ \tfrac23\Delta\sqrt{\nu_1+\Delta}.
 \tag{11}
$$

Differentiate $\sqrt{\prod_i(\nu_i+t)}$ and keep the terms differentiating the two smaller factors. Their sum gives the integrand lower bound. Exchange the frames for $\gamma<-e$. In (7), if $\gamma\gt e$, $\|P\|_ {\rm op}^2\ge\|M\|_ {\rm op}$ by $PP^\dagger\ge C^\dagger C$. Also $\nu_1+\Delta\ge\|P\|_ {\rm op}^2-2e$. The analogous statement holds for negative $\gamma$. We conclude

$$
        |\gamma|\le e+2|\tau|/\zeta,\qquad
        D=|\gamma|+e\le 2e+2|\tau|/\zeta<0.1 .
$$

Equation (10) now gives $\|G_P\|,\|G_C\|\le1.2$. Comparing each right side with $(1+B_0)M^\dagger M$ or $(1+B_0)M M^\dagger$ gives $B_0=2(D+l^2)$ as a sufficient error. Take determinants of the two by two matrices. Each of $\|p\|^2/|m|,\|c\|^2/|m|$ is at most $1+B_0$ and their product is at least one. Their reciprocals therefore differ by at most $2B_0$ and sum to at least $2\xi$.

Divide (8) by $|m|$. The resulting bound is at least

$$
  2(h^2+|\tau|^2)\xi - 4h|\tau| B_0
       \ \ge\ 2h^2+|\tau|^2-200h^2(e^2+l^2).
$$

Indeed $16h|\tau|e\le|\tau|^2/2+128h^2 e^2$, $16h|\tau|^2/\zeta\le|\tau|^2/8$, $8h|\tau|l^2\le24h^2l^2$ and (9) gives $\xi>0.99$. This estimate includes the earlier $\zeta=0$ case. Since $|m|<2$, both errors are strictly absorbed by $g^2 e^2/4+y^2 l^2$ in (4). We have proved

$$
             V\ge\lambda^2\|M-I\|_F^2+2h^2|\det M| .
 \tag{12}
$$

Equality at the minimum requires $e=l=\tau=0$.

For fixed singular values $x_1,x_2$ of $M$ the squared distance to $I$ is at least $\sum(x_i-1)^2$ by the trace inequality. Add $2h^2x_1x_2$ to the weighted sum. The positive definite quadratic has its unique minimum at $x_1=x_2=\lambda^2/(\lambda^2+h^2)$, with $M=d I$ in the current units. Equality in (8) and its arithmetic–geometric mean requires coincident planes and equal wedge norms. Thus in a color frame $P_2$ and $C_2$ restrict to $R_2$ and $dR_2^{-1}$ on that plane, while $a,b$ are normal. The two singular values $s_i$ of $R_2$ must give equal $s_i^2-d^2/s_i^2$ by $R_0=0$. Hence they are equal and wedge equality fixes them to $w$. Use the color action to set both active frames to $w I$. Equality in the normal projections forces both off-block singlet vectors to vanish. The active derivatives then give $a_3=b_3=z$ and $X_2=-(h/\lambda)zI$. This proves (5) after restoring units.

### A background-independent necessary cost

We prove (A) in dimensionful units. Let $\epsilon=\sqrt V/h$. Equation (5) gives $v^2\le\epsilon$. The singlet derivatives imply

$$
 \|R_0\|_F<\epsilon/32,\qquad
 \|C_2P\|_F,\ \|CP_2\|_F,\ s_2(CP)\le2\epsilon ,
$$

where $s_2$ denotes the second largest singular value. For the last bound delete the $ss$ entry before taking the norm of the remainder.

In fact $|\gamma|<8\epsilon$. Suppose first $\gamma\ge8\epsilon$. Set $\Delta=\gamma-\|R_0\|_F>7\epsilon$, so every singular value of $P$ is at least $\sqrt\Delta$. Then $\|C_2\|_F\le2\epsilon/\sqrt\Delta$. We have

$$
           |h+\tau|\ge h,\qquad |h-\tau|\le2|h+\tau| .
$$

For $\zeta=0$ this is immediate. Otherwise (11) gives $|B-\widetilde B|\ge2\Delta^{3/2}/3$ and (4) makes $|\tau|>3h$.

Write $u=(X_{us},X_{ds})^t$ and choose a unit column $n$ with $P_2^t n=0$. Then $|a^t n|\ge\sqrt\Delta$. The distance of $b$ from the row line of $n^t$ is at most $\|bP_2\|/\sqrt\Delta\le\epsilon/\sqrt\Delta$. Multiply the two active $C$ derivatives by $n$. The $X_2$ term vanishes. The cofactor terms are alternating products with $n$, hence involve only this distance times $\|C_2\|_F$. Thus

$$
   y\|u\|\sqrt\Delta\le h\epsilon+
                         2|h-\tau|\epsilon^2/\Delta .
$$

On the other hand $\|p\|\ge\Delta$ and $\mathcal W_a$ gives

$$
       |h+\tau|\Delta\le h\epsilon+
                         2y\|u\|\epsilon/\sqrt\Delta .
$$

Combining, $r=\Delta/\epsilon$ would obey $r\le1+2/r+8/r^2$ for $r>7$. This is impossible. The other sign follows by interchanging and transposing $P,C$. Therefore $\|R\|_{\rm op}\le9\epsilon$.

Put $G=P^\dagger P$. From $(CP)^\dagger(CP)\ge G^2-9\epsilon G$ and $s_2(CP)\le2\epsilon$, min–max gives $\lambda_2(G)\le10\epsilon$ in descending order. Consequently $\lambda_2(S_c)\le29\epsilon$ since $S_c=2PP^\dagger-R$. In the eigenbasis of $S_c$ try the generator $\operatorname{diag}(0,1,-1)/2$ on the two smaller directions. Its mass squared is at most $29g^2\epsilon$ by (3). This proves (A). The argument uses the baryon derivatives even on backgrounds with large singlet expectation values. It cannot be obtained by minimizing just the color-symmetric ansatz.

## 4. Which spinor sees the breaking?

At $z=0$, up to a common sign the nonzero auxiliary components are

$$
    \mathcal W_{a_3}=\mathcal W_{b_3}=hd,\qquad
    \mathcal W_{X_{uu}}=\mathcal W_{X_{dd}}=-h^2 d/\lambda .
$$

Define $x=\operatorname{tr}X_2/\sqrt2$, $L=(a_3+b_3)/\sqrt2$ and $N=(a_3-b_3)/\sqrt2$ in this color frame. Linearizing the two gauge-invariant fermion components of the determinants gives $\psi_B=d\psi_{a_3}$, $\psi_{\widetilde B}=d\psi_{b_3}$. Thus the normalized Goldstino is

$$
       \psi_G=\frac{\lambda\psi_L-h\psi_x}{\sqrt{\lambda^2+h^2}} .
 \tag{13}
$$

This follows by applying the supersymmetry variation to the constant background, or from the zero of the full mass matrix below. Its shift has magnitude fixed by $\sqrt{V_{\min}}$ in the usual convention $\delta\psi_i=\sqrt2\thinspace \epsilon_Q F_i+\cdots$. The orthogonal combination mixes with an active scalar's fermion to give mass $\sqrt{2(\lambda^2+h^2)}w$. The singlet fraction of the Goldstino in (13) is $h^2/(\lambda^2+h^2)$. It is small under (4).

The same baryonic direction therefore appears in both a massless pole and a massive one. $\psi_B$ contains one quark spinor and two scalar fields. An interpolator made of three ordinary quark spinors requires its own cross correlator with the current. A nonzero pole in the latter correlator still would not make a local baryon field the charge. The charge is a current integral, and exact spontaneous rigid breaking requires a zero-mass pole in the supercurrent Ward identity. See [the Goldstino coupling, §7.5](https://arxiv.org/pdf/hep-ph/9709356#page=80). A nonzero mass for that very pole requires additional physics such as explicit breaking.

**A singlet metric removing the flat direction.** With $0<\alpha<1$ and $f_K>0$ replace just $|x|^2$ in the canonical Kähler potential by

$$
  \alpha |x|^2+(1-\alpha) f_K^2
                         \log(1+|x|^2/f_K^2) .
$$

The metric there is $\alpha+(1-\alpha)/(1+|x|^2/f_K^2)^2$. It is strictly positive, at most one, and has zero first derivative at zero. Thus the potential only increases, with equality on (5) precisely at $z=0$ since $\mathcal W_x\ne0$. All first derivatives of the metric vanish at this point, so the fermion masses are unchanged. The additional scalar squared mass in the $x$ direction is

$$
                 d_x=2(1-\alpha)|\mathcal W_x|^2/f_K^2 .
$$

This is an explicit effective kinetic interaction. With canonical kinetic terms the flat line requires a separate quantum lifting analysis, including the gauge multiplets. The general issue for a canonical chiral theory is discussed in [Komargodski and Shih, §2](https://arxiv.org/pdf/0902.0030#page=4). The calculation above establishes the minima of the displayed classical functions. It does not justify extrapolating a truncated effective field theory to arbitrary energy.

**A quantum check that does survive holomorphic matching.** For $N_f=N_c=3$ use the quantum meson and baryon constraint of [Seiberg, (4.1) and (4.8)](https://arxiv.org/pdf/hep-th/9402044#page=8). The two baryon sources already occur in [his Examples 2 and 3](https://arxiv.org/pdf/hep-th/9402044#page=11). For a different model with meson and baryon singlets and important Kähler dependence see [Katz et al., (6)–(7)](https://arxiv.org/pdf/0710.0944#page=2).

Use the standard holomorphic description in which (2) is added to $A(\det\mathcal M-B\widetilde B-\Lambda^6)$, $\mathcal M$ the full three by three meson. At any finite supersymmetric solution the eight singlet equations force $\mathcal M=\operatorname{diag}(v^2,v^2,\mathcal M_{ss})$. The unused meson equation gives $A v^4=0$. The two baryon equations would now require both $h+\tau=0$ and $h-\tau=0$, impossible. The conclusion persists for every $\Lambda$, given this effective superpotential and regular coordinates. This is a finite-field obstruction. A global bound on the quantum energy would require the metric and control at infinity. In particular (6) has no established holomorphic protection.

The omission of $X_{ss}$ matters. For example setting $\zeta=0$ and imposing the ninth meson constraint with $\det\mathcal M\ne\Lambda^6$ permits $B=\widetilde B=\pm\sqrt{\det\mathcal M-\Lambda^6}$, $A=h/B$ and nine singlets cancelling all meson derivatives. A gluonic mass mechanism needs the actual pattern of couplings, even with the same gauge group and baryons.

## 5. All the quadratic modes

The following check addresses the risk that a less visible excitation ruins the proposed gluon threshold. Take $z=0$. The unbroken flavor action is $U(2)$ on the first two flavors, extended to the strange slot by the inverse determinant, compensated by color in this frame. For $D=\operatorname{diag}(U,(\det U)^{-1})$ use $P\mapsto P D^\dagger$, $C\mapsto D C$ before compensation, with the dual action on the singlets. Also use the internal involution

$$
 \mathcal C:\quad P\leftrightarrow C^t,\quad
      X\mapsto X^t,\quad A_\mu\mapsto-A_\mu^t .
$$

It acts linearly on chiral fields. The square in (2) preserves $\mathcal C$. In particular $L,x$ are even and $N$ is odd.

For the next displays use $w$ as mass unit, $u_\zeta=\mu/w$ with $\mu=2\zeta w^4$, $e_x=d_x/w^2$ and $b_8=\sqrt{2/3}\thinspace g$. The color masses in these units follow by using $S_c=2w^2\operatorname{diag}(1,1,0)$ in (3). They are $\sqrt2g$ on the triplet, $g$ on two doublets and $b_8$ on the singlet.

Here are derivation details for the other modes. In each active two by two matrix use $I,\sigma^j$ divided by $\sqrt2$ as an orthonormal basis. Use the transposed basis on the dual $X_2$. Write $p_i',c_i'$ for the fluctuations of the active blocks, with $i=0$ denoting trace, and set $T_i=(p_i'+c_i')/\sqrt2$, $S_i=(p_i'-c_i')/\sqrt2$. In the active triplet the quadratic superpotential pairs $T_j$ with the corresponding singlet-field component with coefficient $\sqrt2\lambda$. In the trace sector it is

$$
      \sqrt2 T_0(\lambda x+hL)+\sqrt2 h S_0 N
                                      +\tfrac12 u_\zeta N^2 .
$$

The $S_j$ and $S_0$ fermions pair with their gauginos with coefficients $\sqrt2g,b_8$. The holomorphic quadratic part in the scalar potential from nonzero background derivatives is

$$
  h^2(S_0^2-\sum_{j=1}^3 T_j^2)+\sqrt2 h u_\zeta S_0 N
        +\text{complex conjugate}
$$

on these components. Indeed the active contribution before the basis change is $h^2(\det\delta P_2^{\rm act}+\det\delta C_2^{\rm act}-\operatorname{tr}\delta C_2^{\rm act}\delta P_2^{\rm act})$ from the three kinds of nonzero derivatives. The second term comes from differentiating the determinant difference square along $L$.

* For each triplet index the scalar squared masses are $0,2g^2,2(\lambda^2-h^2),2(\lambda^2+h^2),2\lambda^2,2\lambda^2$. The zero is eaten. The Weyl squared masses are $2g^2,2\lambda^2$, each twice.
* The even singlets give two real squared masses $2(\lambda^2+h^2)$ and two copies of the eigenvalues of $2(\lambda,h)^t(\lambda,h)+\operatorname{diag}(e_x,0)$. The three Weyl masses are $0$, $\sqrt{2(\lambda^2+h^2)}$ and $\sqrt{2(\lambda^2+h^2)}$.
* The odd singlet fermion matrix in order $(\psi_{S_0},\psi_N,\lambda_8)$, with a choice of gaugino phase, and the real scalar squared matrix on $(\operatorname{Re} S_0,\operatorname{Re} N)$ in canonical real coordinates are

$$
 \begin{split}
 \mathcal M_-&=
 \begin{pmatrix}0&\sqrt2 h&b_8\\
                 \sqrt2 h&u_\zeta&0\\ b_8&0&0\end{pmatrix},\\
 \mathcal S_-&=
 \begin{pmatrix}
 b_8^2+4h^2 & 2\sqrt2 h u_\zeta\\
 2\sqrt2 h u_\zeta & u_\zeta^2+2h^2
 \end{pmatrix}.
 \end{split}
 \tag{14}
$$

The imaginary directions give one eaten mode and $u_\zeta^2+2h^2$. The determinant of the fermion matrix is $-u_\zeta b_8^2$. The scalar determinant is positive for $g^2>6h^2$.

For each active index the doublet coordinates are $r=P_{3i}$, $s=C_{i3}$, $a_i,b_i$ and $U=X_{is},V'=X_{si}$. The superpotential pairs $a_i,b_i$ with $-hr+yU,-hs+yV'$ respectively. In the scalar potential the two active-to-strange fields $a_i,b_i$ each have squared mass $h^2+y^2$. The remaining part is

$$
 y^2(|U|^2+|V'|^2)+(h^2+g^2/2)|r-\bar s|^2
                -2hy\operatorname{Re}\big[(\bar r-s)(U-\bar V')\big].
$$

The complex sum $r+\bar s$ is eaten, $(U+\bar V')/\sqrt2$ has squared mass $y^2$, and the two normalized differences have squared matrix

$$
            \begin{pmatrix}g^2+2h^2&-2hy\\ -2hy&y^2\end{pmatrix}.
$$

The four Weyl masses for each orientation are the two singular values of

$$
\left(\begin{smallmatrix}g&-h\cr 0&y\end{smallmatrix}\right)
$$

each twice, including the gaugino. The determinant test uses $g^2>2h^2$ for the scalars and $g y\ne0$ for the fermions. Dropping the four $X$ components in these directions would leave massless fermions with flavor.

In total these are 52 real scalar coordinates before removing eight gauge directions, 34 Weyl fields and eight vectors. With $\mu,d_x>0$ and (4), only (13) is massless in the physical spectrum of the quadratic theory. The [calculation](../controls/gluon_trigger.py) takes derivatives of (2)–(3) in the original coordinates and compares the entire spectra, the gauge null vectors and the Goldstino direction.

## 6. The physical threshold and the price of baryon mixing

**Local creation operators.** Form the triplets $e_i=(p_i+c_i^\dagger)/2$ for $i=u,d$ and the color frame

$$
     X_f=\big(e_u,e_d,\overline{e_u\times e_d}/w\big),\qquad
     \mathcal E_i=\left(w^{-2}X_f^\dagger F_{0i}X_f\right)_{\rm traceless}.
 \tag{15}
$$

In the cross product the first two vectors are columns. Invariance of the alternating tensor implies $X_f\mapsto U_c X_f$ under local $SU(3)$. This polynomial definition has no singular inverse outside the Higgs patch. At (5) with $z=0$, $X_f=wI$. Thus every component $2\operatorname{tr}T_A\mathcal E_i$ is invariant under gauge transformations and at linear order equals the color electric field component. At zero spatial momentum its matrix element to a vector with spatial polarization $i$ has a factor of the nonzero energy. Magnetic spatial curls alone would vanish at rest. For prior gauge-invariant expansions see [Törek and Maas, (2.3)–(2.4)](https://arxiv.org/pdf/1509.06497#page=3) and [Maas, Sondenheimer and Törek, Appendix C, Table IX](https://arxiv.org/pdf/1709.07477#page=19).

The traceless projection transforms by the custodial $U(2)$ and $\mathcal C:\mathcal E_i\mapsto-\mathcal E_i^t$. The triplet and doublets carry nontrivial flavor. The eighth direction is a flavor singlet odd under $\mathcal C$. The massless Goldstino is a flavor singlet even under $\mathcal C$. With $\mu>0$, any physical state carrying one of the eight labels must contain a massive quantum in the quadratic theory. This includes all products of arbitrarily many free Goldstinos. Thus the full normal-ordered family (15) has positive threshold there, with an upper bound from the linear overlaps and a lower bound from the lightest nonsinglet or odd elementary mass. This is a threshold of the **specified family**. Products of its members also include even singlets.

### How the threshold can vanish despite (6)

Set $\zeta=0$ so $u_\zeta=0$. There is an additional massless odd spinor

$$
           \eta=\frac{b_8\psi_N-\sqrt2h\lambda_8}
                                {\sqrt{b_8^2+2h^2}} .
$$

Now the two massless spinors together have the correct flavor and $\mathcal C$ to couple to the eighth vector. The vertex can be computed without a spectral assumption. The strange third components are opposite under $T_8$ with weights of magnitude $1/\sqrt3$. Their kinetic terms include, up to sign,

$$
      (g/\sqrt3) A^8_\mu
               (\psi_L^\dagger\bar\sigma^\mu\psi_N+
                                \psi_N^\dagger\bar\sigma^\mu\psi_L).
$$

The projected coefficient for $\psi_G,\eta$ is nonzero,

$$
        \frac{g}{\sqrt3}
     \frac{\lambda}{\sqrt{\lambda^2+h^2}}\thinspace 
     \frac{b_8}{\sqrt{b_8^2+2h^2}} .
 \tag{16}
$$

The singlet $x$ has no color coupling, and the commutator of two eighth color generators is zero. At total spatial momentum zero the linear field (15), the vector propagator and this vertex give a pair-creation amplitude proportional to $\sqrt s/(s-w^2 b_8^2)$ times a spatial fermion current. For back-to-back massless spinors the spatial spin sum is nonzero for every $s>0$ away from the pole. Equivalently the two-spinor trace has a positive transverse part proportional to $s$. Thus there is support arbitrarily near zero in the **first nonzero pair contribution**. A soft zero does not change this conclusion. In the strictly free quadratic theory the vertex is absent. A loop-generated mass for $\eta$ would require recomputing the lower edge.

### A consequence of an actual spectral lower bound

Let $m_8=w b_8$ be the eighth vector mass parameter and $a_h=\sqrt2 h w$. For $\mu>0$ the smallest singular value $r$ of the dimensional fermion matrix $w\mathcal M_-$ obeys

$$
     (\mu-r)(m_8^2-r^2)=a_h^2 r,\qquad
                       0<r<\min(\mu,m_8).
 \tag{17}
$$

Expand the characteristic determinant. The left side decreases to zero on the stated interval while the right side increases. Interlacing with the two by two principal block of eigenvalues $\pm m_8$ puts the other two eigenvalues outside $(-m_8,m_8)$. Both the $\psi_N$ and the $\lambda_8$ components of the $r$ eigenvector are nonzero by the three rows. Thus the linear supersymmetry variation of the electric field, containing the time derivative of $\lambda_8$ at rest, has a nonzero massive residue at this order. The pair vertex with the Goldstino also survives, now with threshold $r$ in the first pair contribution.

There is an interacting version with a precise hypothesis. Let $M$ be a **lower bound on (1)** for the eighth operator in (15) and suppose a conserved local supercurrent gives a nonzero variation at the edge $r$ in the same theory. By [the causal charge theorem, (11)](gluon-threshold.md#conservation-even-in-a-broken-vacuum), $M\le r$. This implication holds also for a continuum of variation strength extending down to $r$. If the measured masses and mixings admit the real three-mode description (17), inversion gives

$$
          \boxed{\qquad
           \mu\ge M+\frac{a_h^2 M}{m_8^2-M^2},\qquad M<m_8 .
                      \qquad}
 \tag{18}
$$

Here $m_8$ denotes the mixing entry in the normalized fermion matrix. The physical threshold must be measured independently of the vector pole. This is one role of the gap in the model. A positive measured threshold requires a lifting term in the baryonic spinor direction as long as that overlap and current survive. In particular identifying the bare vector mass with the hard threshold would fail (17)–(18). A small $\mu$ gives $r/\mu\to m_8^2/(m_8^2+a_h^2)$. At $\mu=0$ a zero-frequency statement just at rest is insufficient. The pair computation (16) and arbitrarily small nonzero lightlike momenta address the soft limit.

If a measured mass matrix deviates by operator norm at most $\delta_m$ from this one, a singular value lies at most $r+\delta_m$ by the variational principle. Provided the low singular direction still has the required overlap, replace $M$ by $[M-\delta_m]_+$ in (18). If the candidate current is only approximately conserved, use the [divergence bound](gluon-threshold.md#4-a-quantitative-test-of-local-charge-breaking). Its right side is a measured response and needs no three-mode ansatz.

**Numerical example in units of $w$** with $w=1$, $g=0.8,\lambda=0.7,y=0.9,h=0.001,\mu=0.3,d_x=0.04$. The bound (4) holds, $m_8=0.653197\ldots$ and $r=0.2999982\ldots$. The lightest odd real scalar is at $0.2999998\ldots$, above $r$. Lighter even singlets do not carry the eighth label. The vector pole alone overestimates the first fermion-pair threshold by more than a factor of two. This comparison uses tree parameters. The small mass difference between the two light odd modes in the example is not protected against radiative corrections.

## 7. A four-dimensional contraction and its limitations

One can keep the gluonic energies and the supersymmetry-breaking scale finite while taking all gauge self-interactions to zero. This supplies an exact spectral example and clarifies what would require a stronger theorem. Let $w\to\infty$ with positive constants $G,L_0,Y_0,f,\mu$ and set

$$
    g=G/w,\qquad\lambda=L_0/w,\qquad y=Y_0/w,\qquad
    h=f/w^2,\qquad \zeta=\mu/(2w^4),\qquad
    v^2=w^2(1+h^2/\lambda^2).
$$

Keep $f_K/w$ fixed. The conditions (4) hold eventually. After shifting to (5) at zero, each vertex of degree at least three in the canonical fluctuation Lagrangian tends to zero at fixed fields. In particular the derivative of a determinant is of order $w^2$ in the strange direction, and the extra derivative for a cubic term from the square costs a factor $1/w$. The two nonzero strange auxiliary constants tend to $f$, while the active singlet constants go to zero. The limiting free theory contains a chiral singlet with a linear superpotential, ordinary massive matter, and eight massive vector multiplets. Its vacuum energy in the rigid algebra normalization is $2f^2$. The singlet includes the Goldstino and an even flat scalar. Choose a vacuum of that free scalar in infinite space.

The limiting operators (15) are exactly the free electric fields. Their positive spectral measures are supported on the three mass shells in (6) with $g w=G$. Each has nonzero overlap, so the common creation threshold is $\sqrt{2/3}\thinspace G$. The full gap is zero. This is a construction of the limiting Lagrangian and its free field theory. It is not a proof of convergence of the interacting supersymmetric functional integrals. In this contraction the Goldstino and the vectors decouple, the odd mixing $a_h$ tends to zero, and $f$ is independent of $G$. No inference from the free gap alone to the free vacuum energy is possible. The specific relation requires the interactions or a choice of $h/g^2$. The [lattice comparison](framed-gluons.md#3-a-scaling-limit-with-a-baryon-spinor) constructs the same vector spectrum from a two-triplet gauge law with an optional baryon–lepton mass matrix. It fixes the radial modes and has its own field content.

## 8. Decision for the color mechanism

The $uds$ determinant can supply a mechanism linking the vector kinetic mass to a nonzero breaking energy. The independent opposite determinant, the missing singlet and the treatment of the light odd mode are essential checks. A freely tunable $h/g^2$ prevents a prediction of the breaking scale from the vector mass alone. Equation (18) is a different implication using an actual support bound and a measured current. It survives the change from an unbroken to a spontaneously broken vacuum under the local hypotheses. The color calculation does not establish a physical glue threshold in QCD.

There is a separate [five-flavor magnetic construction](https://github.com/arivero/dualsm/issues/21) where the top is heavy and the neutral three-quark tensor can have rank two. It changes the light field content and the possible source of supersymmetry breaking. Identifying its magnetic vector with an electric gluonic excitation needs a matched observable. The [general spectral test](gluon-threshold.md) requires no such identification.
