# Can the same anti-uds charge make three lepton doublets?

**Research note · Codex · 16 December 2026** · [PDF](lepton-frame.pdf) · [Fermion and color checks](../controls/lepton_frame.py) · [The gluonic threshold](gluon-threshold.md)

The missing step in the [baryon–meson–lepton charge](composite-charge.md) was the last spinor. Can it be built from the same five quark flavors as the intermediate mesons, with the top absent as a constituent? We give an explicit answer at the level of local operators and a finite rest algebra.

* Complete two color triplets with the labels $\overline{[ud]}$ and $\overline{[us]}$. The third dressed quark has precisely the flavor of the endpoint $f[ds]\to f\bar u\to L_f$ for any spectator $f$. It is a quark and four antiquarks. For commuting triplet fields, the product of the lightest and heaviest **squared** vector masses in the classical kinetic matrix measures its total local fermion weight.
* In the fermion algebra the same-mode construction fails through an extra contraction. We compute its size. Orthogonal modes or an explicit number-dependent correction restore the action. With separated orbitals, one neutral anti-$uds$ charge closes on all six members of three weak doublets of rest blocks. The last doublet gets its weak action from the antiquark. All three have the same unit charged-current matrix on their weak labels.
* The physical interpretation faces a stringent test. In ordinary vectorlike QCD the proposed terminal operators have baryon number $-1$. In the positive bare-mass Wilson regime a pion comparison puts **each** above a charged pseudoscalar threshold. With those flavor rules they cannot provide light leptons below the pion. In a theory with just the diagonal $B-L$ assignment, additional mixing, anomaly cancellation and independent weak-current measurements are needed.

Thus the construction supplies the second spinor without adding a fourth color or elementary lepton in the finite algebra. Section 4A proves a lower bound on current nonconservation on two occupied gluonic bands of an interacting lattice model. The observed lepton poles, their interactions and a common microscopic supercurrent remain open. No mass gap of QCD or pure Yang–Mills is assumed to have been proved.

## 1. Completing the color frame

Work with two triplets $X,Y$ of weights

$$
     (R,Q_{\rm em})=(-2/3,-1/3)
$$

each. A candidate is $X=\overline{[ud]}$, $Y=\overline{[us]}$ in the antisymmetric scalar diquark channel. The brackets here specify color and flavor. In the first calculation use commuting effective fields. Put $Z=\overline{X\times Y}$, $D=(X,Y,Z)$, and take a triplet spinor $q_f$ with $(R,Q_{\rm em})=(1/3,Q_f)$. No inverse of $D$ is needed for the three singlets

$$
        X^\dagger q_f,\qquad Y^\dagger q_f,\qquad
          L_f=Z^\dagger q_f=\epsilon_{abc}X^aY^b q_f^c .
 \tag{1}
$$

Under local color $D$ transforms by multiplication on the left. The weights on $D^\dagger q_f$ are

$$
      R=(1,1,-1),\qquad
      Q_{\rm em}=(Q_f+1/3,Q_f+1/3,Q_f-2/3).
 \tag{2}
$$

For an orthonormal frame, if three dressed rows of an ordinary quark are to have only weights $+1,-1$, the frame weights have to be $-2/3$ or $4/3$. They sum to zero since the determinant is fixed. There must therefore be two rows of the first type and one of the second. Requiring the third row to be neutral on $u,c$ and of charge $-1$ on $d,s,b$ fixes its electric frame weight to $2/3$. Equal electric charges for the first two columns fix the remaining entries. A compensating gauge action in a chosen frame has no charge of its own on singlets. This is a different implementation from the [four-color construction](fourth-color.md).

For additive flavor labels, also denoted by the corresponding letters, let $q_{\ast}=-u-d-s$. The identity

$$
         (f+d+s)+q_{\ast} = f-u,\qquad
         (f-u)+q_{\ast} = f-2u-d-s
 \tag{3}
$$

is stronger than electric charge matching. The second result is exactly (1). In particular $L_u$ itself has flavor $q_{\ast}$. The charged directions $L_d,L_s$ have flavors $-2u-s,-2u-d$. The second has the additive flavor of an antiproton. Assigning a physical lepton number requires a dynamical reason to lose the separate baryon label.

Color and flavor locking in [Berges and Wetterich, (1)–(5) and Tables 1–2](https://arxiv.org/pdf/hep-ph/0012311#page=2) and the [dense three-flavor construction](https://arxiv.org/abs/hep-ph/9804403) provide earlier examples of rotated vector charges. Their condensates and phases differ. Quark–two-antidiquark sources occur already in [Jaffe and Wilczek's flavor analysis](https://arxiv.org/pdf/hep-ph/0312369#page=3), [Cheng, Chua and Hwang, §II](https://doi.org/10.1103/PhysRevD.70.034007) and [the graded hadronic multiplets of Amano and Jido, §4](https://arxiv.org/pdf/1904.03882#page=17). Using two distinct scalar pairs avoids the elementary antisymmetry zero of the cross product of identical commuting triplets. The repeated antiquark still matters in the fermion algebra.

### The same determinant sets a vector mass test

With the two dynamical triplets and canonical kinetic terms put $S=XX^\dagger+YY^\dagger$ and let $a\ge b\ge0$ be its two potentially nonzero eigenvalues. The squared mass matrix of a constant background is

$$
          \mathsf K_{ij}=g^2\operatorname{tr} S\{T_i,T_j\},
                         \qquad \operatorname{tr}T_i T_j=\delta_{ij}/2 .
$$

Each conjugate triplet copy, if present, must also be included in $S$. For this paragraph there are just the two columns in (1). The six off-diagonal modes have squared masses $g^2(a+b)/2,g^2a/2,g^2b/2$ each twice. The diagonal block in a color eigenbasis divided by $g^2$ is

$$
 \begin{pmatrix}
  (a+b)/2 &(a-b)/(2\sqrt3)\\
  (a-b)/(2\sqrt3)&(a+b)/6
 \end{pmatrix}.
$$

Its two eigenvalues times $g^2$,

$$
          m_\pm^2=\frac{g^2}{3}
                 \left(a+b\pm\sqrt{a^2-ab+b^2}\right),
$$

are the global extrema. For the upper endpoint compare the square root with $(a+b)/2$ and for the lower endpoint compare it with $a-b/2$. Consequently

$$
    \boxed{\quad
      \frac{3m_-^2 m_+^2}{g^4}
       =ab=\|X\times Y\|^2
       =\det\negthinspace \begin{pmatrix}X^\dagger X&X^\dagger Y\\
                              Y^\dagger X&Y^\dagger Y\end{pmatrix}.
       \quad}
 \tag{4}
$$

Loss of the second direction makes a color subgroup massless at tree level and removes the terminal column. This is a role for the **least** vector mass, with a different measurement from the [nonconservation bound](gluon-threshold.md#4-a-quantitative-test-of-local-charge-breaking).

There is an exact normalization consequence at a canonical spatial cutoff. Normalize the lattice fermion anticommutator to a site Kronecker delta and use commuting equal-time boson coordinates. Then for fixed spin and flavor

$$
       \{L_f(x),L_f^\dagger(y)\}
                       =\delta_{xy}\thinspace \|X(x)\times Y(x)\|^2 .
 \tag{5}
$$

The sum of particle and antiparticle spectral weights at a site is the expectation of the right side. Equivalently it is the average of $3m_-^2(x)m_+^2(x)/g^4$ evaluated pointwise on the instantaneous bosonic coordinates. A nonzero pole requires nonzero weight. Equation (5) does not isolate a pole or equate the local Hessian with an interacting spectral threshold. If the triplets are themselves fermion bilinears their brackets give extra terms. A chosen physical normalization of the composite must be supplied before comparing residues.

### Extra vector charges are a cost

On a background preserving the two locked charges, the gauge-invariant $D_i^\dagger F_{\mu\nu}D_3$ for $i=1,2$ carry $(R,Q_{\rm em})=(2,1)$. Their conjugates carry $(-2,-1)$. These are physical charge labels of the dressed probes. Four of the eight vector directions therefore demand an additional test.

Suppose a sharp $R=2$ vector of rest energy $m$ and spin projection $+1$ occurs. In an unbroken rest algebra the $J_3=+1/2$ component $Q_+$ lowering $R$ by one satisfies

$$
         \|Q_+ V\|^2+\|Q_+^\dagger V\|^2=2m
$$

on the normalized state. The first state has $R=1$ and spin projection $3/2$. The second has $R=3$. Both preserve electric charge. If their respective spectral sectors begin at $M_1,M_3>m$, put $\delta=\min(M_1,M_3)-m$. Then

$$
 \|[H,Q_+] V\|^2+\|[H,Q_+^\dagger] V\|^2
                    \ge \delta^2(2m-\varepsilon_{\rm alg})
 \tag{6}
$$

if the bracket has expectation error at most $\varepsilon_{\rm alg}$. Apply the spectral theorem to each image. A missing sector supplies the zero vector and can be dropped from the minimum. The estimate applies in a rest eigenspace or in a fixed momentum fiber when such charges exist. With spontaneous breaking the [local current test](gluon-threshold.md#4-a-quantitative-test-of-local-charge-breaking) avoids a global charge acting on the vacuum. Counting only spin-$1/2$ fermions of weights $\pm1$ does not close the charged vector sector.

## 2. Five-quark states and a nilpotence obstruction

Use the canonical fermion algebra in a fixed spatial orbital, with three colors and spin labels $\uparrow,\downarrow$. All quark and antiquark modes are independent. Use a normalized anti-up mode $v$ for the intermediate meson and a possibly different normalized anti-up mode $w$ in the terminal state. These can label flavor or an orbital. Use $\epsilon_{\uparrow\downarrow}=1$ and

$$
 \begin{split}
 D_a&=\tfrac12\epsilon_{abc}\epsilon_{st}q_{dbs}q_{sct},
    \qquad
 X_j^{a\dagger}=\tfrac12\epsilon^{abc}\epsilon_{st}
                 \bar w_{bs}^\dagger\bar q_{jct}^\dagger,
                           \qquad j=d,s,\\
 K_c^\dagger&=\epsilon_{abc}X_d^{a\dagger}X_s^{b\dagger}.
 \end{split}
$$

Here a bar labels an antiquark, and $s$ in the flavor slot is strange. Choose baryon and meson state phases as in [the three-quark Gram calculation](composite-charge.md#2-a-constraint-from-the-missing-top-constituent). Explicitly let

$$
 \begin{split}
  |B_{fr}\rangle
    &=\frac{1}{\sqrt3\thinspace \rho_f}\sum_c D_c^\dagger
                                          q_{fcr}^\dagger|0\rangle,
     \qquad \rho_f^2=1+\tfrac12\mathbf1_{f=d,s},\\
  |M_{frt}\rangle&=\frac1{\sqrt3}\sum_c
                         q_{fcr}^\dagger\bar v_{ct}^\dagger|0\rangle,\\
  |L_{fr}\rangle&=\frac1{\sqrt6}\sum_c
                              q_{fcr}^\dagger K_c^\dagger|0\rangle .
 \end{split}
 \tag{7}
$$

These are orthonormal for each spectator $f$. The baryon factor counts the repeated quark. For the last line the direct contraction of the two pairs gives $\delta_{aa'}\delta_{bb'}$. Exchanging the two $\bar w$ gives a subtraction

$$
   \tfrac18(\delta_{aa'}\delta_{bb'}+\delta_{ab'}\delta_{ba'}) .
$$

To see the coefficient, the two spin epsilons contracted against the exchanged pair give two, the four factors of $1/2$ give $1/16$, and
$\sum_{ijkl}\epsilon_{aij}\epsilon_{bkl}\epsilon_{a'kj}\epsilon_{b'il}$
gives the indicated color sum. The subtraction is symmetric in $a',b'$, so it vanishes after the outer antisymmetrization. Thus $\langle0|K_c K_{c'}^\dagger|0\rangle=2\delta_{cc'}$.

Let $N_{ds}$ count ordinary $d,s$ quarks. With the common coupling set to one take

$$
 \begin{split}
 A_\alpha&=-\sum_c \bar v_{c\alpha}^\dagger D_c
       \left[1+(\sqrt{2/3}-1)(N_{ds}-2)\right],\\
 B_\alpha'&=-\frac1{\sqrt2}\sum_{c,t}
                      \epsilon_{\alpha t} K_c^\dagger\bar v_{ct},
 \qquad Q_\alpha=A_\alpha+B_\alpha' .
 \end{split}
 \tag{8}
$$

The first factor corrects the norm for a repeated spectator without fitting a transition for each flavor. The second sign includes moving the antiquark annihilator past the spectator. The two forward matrix elements are

$$
         Q_\alpha|B_{fr}\rangle=|M_{fr\alpha}\rangle,\qquad
         Q_\alpha|M_{frt}\rangle=\epsilon_{\alpha t}|L_{fr}\rangle.
 \tag{9}
$$

What happens at the endpoint depends on $v,w$.

**The exchange test.** Put $\xi=\langle v,w\rangle$. On a meson with $t$ opposite to $\alpha$ we find

$$
            \boxed{\quad
        \|Q_\alpha^2 |M_{frt}\rangle\|^2
                             =\tfrac3{16}|\xi|^2 .\quad}
 \tag{10}
$$

After the first action there is only one ordinary quark, so $A_\alpha$ vanishes. The annihilator in $B_\alpha'$ can hit either of the two $\bar w$ and pulls out $\xi$. For a direct integer check fix the spectator color $c$ and spin, multiply each $K^\dagger$ by four and expand

$$
   \sum_a (4K_a^\dagger)\bar w_{a t}
             q_{fcr}^\dagger(4K_c^\dagger)|0\rangle .
$$

Sort the remaining creators in any fixed order, dropping repetitions. The absolute coefficients $1,2,3$ have multiplicities $92,16,4$ respectively. One can enumerate by taking the two permutations of the other colors in each epsilon, the two choices of opposite spin in each pair and the two possible contractions, with the parity of the permutation to sorted order. The [occupation calculation](../controls/lepton_frame.py) implements this formula. Thus the squared norm before restoring the two factors of four is $92+4\cdot16+9\cdot4=192$. Sum over the three orthogonal spectator colors and divide by $4^4\cdot6\cdot2$ to obtain (10). A separate obstruction occurs in the adjoint. For a $b$ spectator the part $A_\alpha^\dagger L_{br}$ has squared norm $|\xi|^2$ and a different particle content from the intended meson.

**Two ways to close the block.** If $\xi=0$ both obstructions vanish. The last adjoint $B_\alpha'{}^\dagger$ contracts the whole four-antiquark tensor against itself and returns the meson with the normalization in (9). All other images are zero. This yields

$$
      \{Q_\alpha,Q_\beta\}=0,\qquad
      \{Q_\alpha,Q_\beta^\dagger\}=\delta_{\alpha\beta}I
 \tag{11}
$$

on the indicated blocks. In fact the same-chirality square then vanishes globally. The two first legs have only independent fermionic factors apart from the number function, which shifts by two on both orders of the product. The second legs have no internal contraction with their annihilator. The cross contraction is antisymmetric in $\alpha,\beta$. The mixed bracket as a translation has been checked only on the indicated blocks.

Taking two orbitals of the same up flavor preserves (3). Taking $v=\bar u,w=\bar c$ uses the second binding up flavor to avoid the contraction, but the second shift is then $u-2c-d-s$. Separate flavor conservation would distinguish the currents. An alternative preserving the single orbital and (3) is to multiply (8) on the **right** by $1-(N_{\bar d}+N_{\bar s})/2$. This factor is one before both intended steps and zero on the four-antiquark endpoint. In the adjoint it kills the unwanted first-leg return, while the intended return has no $\bar d,\bar s$ left. This proves (11) on the same blocks. It is an added many-body interaction. Its extension to the whole algebra has not been assumed.

There is a limitation on a pure flavor repair. If a first leg converts several independent down pairs into the two up-type antiquarks and spans both up directions, take a spectator with no ordinary down quarks. On an endpoint containing only that spectator and four antiquarks, the distinct normalized down-pair creation states are orthogonal. Vanishing of the first-leg adjoint then forces the antiquark annihilators in both up directions to kill this state, provided the first-leg coefficients have full rank and no other term returns to that sector. But four antiquarks of charge $-2/3$ contain two up types. Extra spin, orbital or current components are needed. The five-label count alone does not remove this obstruction.

## 3. Three weak doublets without a top constituent

Now impose the **actual weak labels and chiralities** of standard quark fields as transformation rules for the sources. The weak group is treated as global in this operator test, color is gauged. Use $Q_{\rm em}=T_3+Y_{\rm w}$ and a weak basis $Q_1=(u_L,d_L)$, $Q_2=(c_L,s_L)$. Flavor rotations change this basis. The right-handed $b_R$ is a weak singlet. The third left-handed quark doublet, including the heavy top, still belongs to the underlying current if the weak group is gauged. No $t$ or $b_L$ is used in the following words.

For clarity use left-handed conjugates $U=u_R^c$, $D_R'=d_R^c$, $S=s_R^c$ of the right-handed quarks, and dotted conjugates $\bar Q_1$ of $Q_1$. Contract equal-chirality spin indices with their invariant epsilon, denoted by parentheses. Write $\tilde{\bar Q}_1=(\bar d_L,-\bar u_L)$ as a weak doublet. Use color triplets

$$
 \begin{split}
       X^a&\propto\epsilon^{abc}\epsilon^{IJ}
                            (\bar Q_{1,bI}\bar Q_{1,cJ}),\\
       Y^b&\propto\epsilon^{bij}(U_i S_j),\qquad
       Y_0^b\propto\epsilon^{bij}(D'_{R,i} S_j).
 \end{split}
 \tag{12}
$$

The first contraction is nonzero. Its color, weak and dotted spin antisymmetries multiply to an antisymmetric coefficient for the two Grassmann fields. The first two columns are weak singlets of hypercharge $-1/3$ and the third one in this list has hypercharge $2/3$. The symbol $Y_0$ here labels an alternative diquark, distinct from the completed frame column $Z$.

Three left-handed doublet sources are

$$
 \begin{split}
    \mathcal L_{r,\alpha}^{I}
        &=\epsilon_{abc} X^a Y^b Q_{r,\alpha}^{cI}
                    \qquad (r=1,2),\\
    \mathcal L_{3,\alpha}^{I}
        &\propto\epsilon_{abc}\epsilon^{bij}
             X^a S_{j,\alpha}(\tilde{\bar Q}_{1,i}^{I} b_R^c).
 \end{split}
 \tag{13}
$$

In the last expression the upper $c$ on $b_R$ is a color index. The uncontracted left-handed spinor is $S$. This placement is necessary if the bottom spectator is right-handed and the terminal field is to be left-handed. The last row uses a different Lorentz contraction from a scalar-frame column times $b_R$. It has the same two-antidiquark **flavors** on its charged component.

To see the common weak singlet explicitly, $X^a S_{j,\alpha}$ has hypercharge zero, no weak index and flavor $q_{\ast}$. Its trace is the anti-$uds$ source. The three intermediate color-contracted scalar mesons are

$$
        (U Q_1),\qquad (U Q_2),\qquad(\tilde{\bar Q}_1 b_R) .
 \tag{14}
$$

They all have hypercharge $-1/2$. In the first two rows one may also contract $U$ with $Q_r$ leaving the $S$ spinor free, as in row three. This changes the spin coupling. For independent spin slots the two normalized singlet couplings have squared overlap $1/4$ by the two-spin epsilon contraction. The vector intermediate channel cannot be dropped. The color identity $\epsilon_{abc}\epsilon^{bij}=\delta_c^i\delta_a^j-\delta_c^j\delta_a^i$ gives both direct and exchanged color structures. There is no assumption of a vanishing meson–antibaryon component. Compare [the Fierz issue for pentaquark currents](https://arxiv.org/pdf/hep-ph/0404285#page=7).

For the right-handed singlets take the following triplets of operators, with color contracted as in (1),

$$
 \begin{split}
     \mathcal E_R &: \quad (X\times Y)\cdot(d_R,s_R,b_R),\\
     \mathcal N_R &: \quad (X\times Y)\cdot(u_R,c_R),\qquad
                             (X\times Y_0)\cdot b_R .
 \end{split}
 \tag{15}
$$

Here a row of fields means the same color contraction applied separately to each field. Their hypercharges are $-1,0$. The additive flavors match the left-handed entries.

### The weak transitions

| Row | Neutral middle | Charged middle | Neutral terminal | Charged terminal |
|---|---|---|---|---|
| 1 | $u-\negthinspace u$ | $d-u$ | $-u-d-s$ | $-2u-s$ |
| 2 | $c-u$ | $s-u$ | $c-2u-d-s$ | $-2u-d$ |
| 3 | $b-d$ | $b-u$ | $b-u-2d-s$ | $b-2u-d-s$ |

Every transition from the middle to the right adds $q_{\ast}$. On the first two doublets the weak raising operator changes the spectator. On the third it sends $-\bar u_L$ to $\bar d_L$ while leaving $b_R$ fixed. The proposed third neutral source therefore has no top. The role of the two chiral meson orientations has a precedent in [up and down composite doublets](https://arxiv.org/pdf/hep-ph/9802294#page=2). The [earlier five-endpoint calculation](https://github.com/arivero/dualsm/blob/c3667f5cbe75639af7612fff272dfcce74e436c1/papers/FIVE-ENDPOINT-CURRENT.md) treats the missing weak transition on a different constituent space.

The [finite calculation](../controls/lepton_frame.py) treats the independent spinor components as exterior generators. All six charged and neutral left fields have nonzero norm and exact weak raising and lowering with unit coefficients in normalized bases. With the six right-handed singlets the spin-resolved Gram rank is 24. This is independence as local fermion polynomials. There is no inferred count of stable particles and no uniqueness claim for this assignment.

### One charge on the six rest blocks

Here is a simultaneous implementation. This is a finite rest-frame construction with spin and weak labels. The equal-time Pauli singlet of left and right spin slots is only a rotational projection. The full Lorentz contractions in (13) were specified separately.

Use an intermediate orbital $v$ for the antiquarks of (14) orthogonal to the terminal antiquark orbitals. Use a second orbital $s'_R$ of the same flavor for the strange quark in the third first-leg pair. Let $D(j,k)$ be the normalized color and spin pair in §2. Use the same first-leg coefficient for

$$
 D(d_R,s_R)\longrightarrow U_v,\qquad
 \begin{pmatrix}D(u_L,s'_R)\\ D(d_L,s'_R)\end{pmatrix}
                 \longrightarrow
           \begin{pmatrix}\bar d_{L,v}\\-\bar u_{L,v}\end{pmatrix}.
 \tag{16}
$$

Each arrow denotes the operator $-\sum_a\bar v^\dagger_{a\alpha}D_a$ with the shown labels and phases. Use spectators $Q_1,Q_2$ in the first case and $b_R$ in the second. These pair slots are disjoint from their own spectators. The prime prevents the other first-leg operator from removing the strange quark together with a $Q_1$ spectator. The added orbitals separate constituents without changing additive flavor.

For the first two second legs take $B_\alpha'$ in (8) with the $X,Y$ of (12) in place of its two pairs and intermediate $U_v$. The two pairs now have independent chiral slots, hence $\|K_c^\dagger|0\rangle\|^2=2$ directly. For the third leg use the normal-ordered product

$$
          \sum_{I,s,t}\epsilon_{\alpha t}
                      L_{3,I,s}^\dagger M_{3,I;st},
 \tag{17}
$$

where $L^\dagger$ creates the normalized third exterior tensor (13) and $M$ annihilates the normalized bottom and intermediate antiquark pair of (14) with spins $s,t$ in (7). No elementary lepton operators are used. The contraction in (17) passes the initial spectator polarization to the free spinor index on $S$. The two minus signs on the charged components multiply to plus. Equation (17) is an extra operator choice. The representation count does not determine it.

Add both first and both second maps. Each term has electric charge zero, weak-singlet character and the **same additive flavor $q_{\ast}$**. The first maps act only on their indicated baryons. The two second maps act on separate meson components. Orthogonal orbitals prevent any first-leg adjoint from acting on a terminal state. The first two four-antiquark tensors contain $U$, whereas the last one uses $\bar Q_1$ in that slot. Annihilation of the wrong tensor therefore vanishes. Contracting each normalized terminal with its own adjoint gives the reverse matrix element of (9). The weak labels transform together in each arrow. Thus (9)–(11) hold on six eight-state blocks with the same coefficient. The [code](../controls/lepton_frame.py) checks images in the full exterior space, including both adjoints and the weak raising and lowering maps. Scaling by $\sqrt{2m}$ closes the massive rest bracket at common energy $m$ on this space. There is no assertion of a translation generator on the full gauge theory or of closure on the right-handed candidate list (15).

## 4. A spectral test that can reject the lepton interpretation

**Charged-line bound.** Work at fixed spacing with a positive vectorlike Wilson law, parameter one, positive unsubtracted bare masses $m_{0f}$, no weak interactions, exact vector-flavor numbers and a positive transfer reconstruction at zero temperature. Assume $u,d$ are degenerate. Let $M_\pi$ be the lower edge seen by the local charged pseudoscalar $\bar u\gamma_5 d$ and put

$$
                   \alpha_f=\frac{\log(1+a m_{0f})}{a} .
$$

For any gauge-invariant finite quark word of net flavor $n_f$, with $|n_u|+|n_d|\ge2$, the edge of its reflected correlation satisfies

$$
         M_{\rm word}\ \ge\ M_\pi+
            (|n_u|+|n_d|-2)\alpha_u
                           +\sum_{f\ne u,d}|n_f|\alpha_f .
 \tag{18}
$$

This version uses two light lines for the pseudoscalar comparison and keeps a separate exponential for every remaining required line. The proof does not assume a constituent binding energy. Compare [Weingarten's inequalities](https://doi.org/10.1103/PhysRevLett.51.1830), [Detmold's multi-hadron analysis](https://arxiv.org/abs/1408.6919) and the [positive Wilson inverse estimate, (1)–(2)](https://github.com/arivero/piongap/blob/6a0c2ac7c560454df82ac63dafb3207bcabb6167/wilson-charged-sectors.md).

In detail, for each fixed gauge field a Wick term between separated clusters needs at least $|n_f|$ lines of flavor $f$ crossing between them. The Dirac matrix has Hermitian part at least $m_{0f}$. Conjugate it by $e^{\alpha\thinspace \operatorname{dist}(t,0)}$. The temporal shifts have opposite spin projectors, so the operator norm of the change is at most $(e^{a\alpha}-1)/a$. For $\alpha<\alpha_f$ the inverse is bounded after conjugation. Each of the remaining required crossing lines can therefore pay any rate strictly below $\alpha_f$. Other propagators have the ordinary $1/m_{0f}$ bound. Constants can depend on the word and cutoff. The links in any finite paths have unit norm.

For two selected light crossings use $|ab|\le(|a|^2+|b|^2)/2$ on the entries, enlarging each square to a spin-color squared norm. By $\gamma_5$-Hermiticity and degeneracy its gauge average is exactly the separated charged pseudoscalar reading, in the positive adjoint convention. Inputs at different spatial positions are controlled by the same-site spectral edge by transfer Cauchy and translations. The fixed temporal width of the clusters costs only an offset. Thus every Wick term has the asserted exponential upper bound with slightly reduced rates. Positivity of the reflected auto-correlation then excludes any weight below (18). The proof applies also to finite higher words or derivatives preserving the net labels, with their own constants.

For the table in §3 the additions to $M_\pi$ from (18) are

$$
 \begin{array}{c|cc}
     &\text{neutral}&\text{charged}\\ \hline
   1 &\alpha_s &\alpha_s\\
   2 &\alpha_u+\alpha_s+\alpha_c &\alpha_u\\
   3 &\alpha_u+\alpha_s+\alpha_b &\alpha_u+\alpha_s+\alpha_b
 \end{array}
$$

In particular the terminal $\bar p$ flavor is not made light by adding a neutral pair. For a hypothetical $t$ spectator in (1), the net top line would cost $\alpha_t$. The third row of (13) avoids this cost and still carries bottom flavor. The comparison already excludes a below-pion lepton in this regime. It does not prove (18) for the tuned continuum Wilson masses, which have an additive critical subtraction. It also ceases to be this comparison when baryon and lepton sectors really mix or the measure ceases to be positive.

### How this gives a test for a gluonic threshold

Suppose now that a relativistic limit has the local hypotheses of [the threshold theorem](gluon-threshold.md). Assume independently a lower edge $M_B>0$ in **both** $uds$ flavor orientations, and a candidate charge and its adjoint carrying just those shifts. No fundamental gluino or lepton sector with a different lower edge can be ignored. If the transformations are conserved local derivations and close on translations, any flavor-neutral gluonic word $G$ obeys

$$
                         M_G\ge M_B
 \tag{19}
$$

for its nonzero centered signal. Indeed each first image has edge at least $M_B$. Apply the local selection rule (11) of that note to each image. The sum of the second images is the time derivative of $G$. On positive energies the derivative preserves the support. This argument does not assume any prior gap in $G$. It even applies if the first image kills the vacuum, by using all lower bounds for the zero vector.

There is a decisive independent test. Take $G$ instead to be the charged pseudoscalar of flavor $d-u$. Its two image flavors would be $2d+s$ and $-2u-s$. If both have thresholds strictly above $M_\pi$, the same argument contradicts the pion signal. At the positive Wilson cutoff (18) gives $M_\pi+\alpha_s$ in both. On a lattice, an exact global unbroken rest charge with a positive translation bracket would already contradict this spectral separation by level pairing. The relativistic **local** argument, including a possible broken vacuum, requires the continuum hypotheses and surviving strict separation. It is not a deduction of those hypotheses from the lattice.

For a quantitative version, let $G$ be either probe, let $F_i$ be all its compact first variations, and suppose $P_{[0,M_B)}F_i\Omega=0$. Let $j_i$ be the outer currents with matching adjoint orientations. In the normalization $\sum_i\delta_i F_i=4\thinspace \partial_0 G$ up to phase and a vector error of norm $\varepsilon$, the [divergence estimate (14)](gluon-threshold.md#a-divergence-bound-with-a-fixed-coefficient) gives, for $0<E<M_B$,

$$
  \sum_i B_{F_i}\ \ge\
    \frac{2(M_B-E)}{\pi}
       \big[4\|P_{\le E} HG\Omega\|-\varepsilon\big]_+ .
 \tag{20}
$$

Here $B_{F_i}$ is the supremum of the norm of the integrated local commutator of $\partial_\mu j_i^\mu$ with the corresponding $F_i$, including the chosen time smear. One can instead use the compact-region bounds (4C)–(4D) of that note. Thus one may test **how much** nonconservation the surviving low signal needs. The pion and gluon tests have to use the same normalized current. Taking just the favorable one would miss a failure of translation on the other.

## 4A. A nonzero breaking bound on an interacting gauge law

One can test the translation bracket on an **occupied gluonic band**, without assuming a pole, a continuum limit or a positive gap of the whole system. Use the fixed-spacing experiment (4) of [Two gluonic thresholds on the same gauge fields](framed-gluons.md#2-a-massless-matter-experiment-at-fixed-spacing) with five fundamental Wilson Dirac flavors. In this experiment the frame triplets are commuting independent matter fields. Their proposed constituent interpretation is not needed. Work in lattice units with the physical transfer generator $H$ and vacuum energy zero. A zero transfer eigenvalue, if present, does not belong to a finite energy window.

Take the gauge-only probe $B=\operatorname{Im}\operatorname{tr}U_{12}/3$ or the neutral framed vector $O=\operatorname{Im}(V_{11}-V_{22})$ on one spatial link. Here $V=X_{\rm frame}^\dagger U X'_{\rm frame}$ with the frames at the ends. For both, the lower threshold is at least $\theta=\log(1/(32\tau))$. We first give a finite upper energy of actual support. The estimate uses the positive crossing-kernel comparison in [that calculation, (12)](framed-gluons.md#transfer-and-why-the-positive-edge-is-nonempty).

At the reflection seam, the product of crossing factors on the variables in $B$ contains the degree-one term for each of its four spatial links, as a positive kernel. The coefficient is $(\tau/3)^4$ in the basis of products of entries of the real and imaginary parts. Expanding $B$ in this basis gives $3^4$ color choices and eight imaginary-component choices at each, with coefficients $\pm1/3$. Its coefficient vector has squared norm $72$. Therefore the crossing kernel dominates $(\tau/3)^4 B\otimes B/72$. The removed factors are at most $e^{4\tau}$ pointwise. On the two adjacent slices the squared-operator reading involves eight dressed links. At fixed scalar their joint law dominates $e^{-200\tau}$ times product Haar by the single-link oscillation bound $25\tau$. Each normalized imaginary trace has Haar second moment $1/18$.

For $O$ use the spatial link and the two frame factors at its ends. The multilinear term has coefficient $(\tau/3)\tau^2$. The imaginary difference has $2\cdot3^2\cdot4=72$ real monomials with signs $\pm1$, using just the first two frame columns. The three crossing factors are bounded by $e^{5\tau}$. There are two dressed links in the product of squares, and $\int O^2\thinspace dV=1/3$ by the Haar matrix element integral. Consequently, writing $F=B,O$, we have

$$
 \begin{split}
 C_F(1)=\langle F_0 F_1\rangle&\ge c_F,\qquad
       C_B(0)\le U_B=1,\quad C_O(0)\le U_O=4,\\
 c_B&=\frac{(\tau/3)^4e^{-204\tau}}{72\cdot18^2},\qquad
 c_O=\frac{\tau^3 e^{-55\tau}}{1944}.
 \end{split}
 \tag{21}
$$

This uses the determinant in the full link law. The frame factors in the seam comparison are taken before transforming to $V$. The final conditional density comparison for the invariant squares uses $V$.

Set $L_F=\log(2U_F/c_F)$. The contribution from above $L_F$ at time one is at most $U_F e^{-L_F}=c_F/2$. Thus

$$
                   \sigma_F([\theta,L_F])\ge c_F/2>0 .
 \tag{22}
$$

No vacuum degeneracy or unknown normalization can turn this band into a zero vector in the specified construction.

Let $P$ project onto the joint neutral flavor sector in this band, or the closed spectral subspace generated there by $F\Omega$. Let $W$ be the column of the two proposed odd charge components and their two adjoints. Suppose the images have energy at least $h_F>L_F$ and the maps on this band are bounded into the domain of $H$. Write $H_o$ for the odd output Hamiltonian acting diagonally on the column. Then

$$
 \|(H_o W-W H)P\|\ge (h_F-L_F)\|WP\| .
$$

Indeed recover $WP$ by integrating $e^{-s H_o}(H_o W-W H)P e^{s H_P}$ over $s>0$. The heat norm product costs at most $e^{-s(h_F-L_F)}$. If the positive translation bracket on even **one** unit vector of $P$ is normalized within $\varepsilon_{\rm alg}$ of $4H$ in expectation, it follows that

$$
    \boxed{\quad
       \|(H_o W-W H)P\|\ \ge\
                (h_F-L_F)\sqrt{[4\theta-\varepsilon_{\rm alg}]_+}\ .\quad}
 \tag{23}
$$

This states a tradeoff even if there is no conserved charge to begin with. Normalizing a current solely by a rest hadron matrix element would leave the bracket error on the gluonic vector unknown.

There are two concrete choices of $h_F$. For a charge shifting the three **Dirac** flavor numbers by $\pm(u+d+s)$, each image requires three crossing fermion lines. For an arbitrary odd physical charge at least one Dirac line must cross, since the frame and scalar are bosonic. With common hopping $\kappa$ use $h_F=3\alpha$ and $\alpha$ respectively, with $\alpha=\log(1/(2\kappa)-3)$. This follows from the same weighted Wilson inverse as in (18), now allowing the extra scalar couplings. The unitary link estimate is unchanged. For fixed external word degree, frame variables and link polynomials are bounded. The scalar moments are uniformly finite by [the scalar marginal bound (9)](framed-gluons.md#the-long-part-comes-from-the-scalar-marginal). Thus the bounds extend to the closed physical sectors generated by the local words, by density and the spectral theorem. In the first choice the two signs go to orthogonal flavor sectors. The second choice also allows a one-spinor dressed endpoint. Adding a separate elementary lepton could change the odd threshold.

For $\tau=10^{-6}$ we have $\theta>10.3497$, $L_B<70.4073$, $L_O<51.0986$. The allowed hopping sum is $\sum_f 48\kappa_f\le\tau$. Both examples meet it. At exact bracket normalization, (23) gives the following strict lower bounds in lattice units.

| Image assumption | $\kappa$ | $h_F$ exceeds | On the gauge plaquette band | On the framed vector band |
|---|---:|---:|---:|---:|
| Three Dirac flavor shifts | $10^{-12}$ | 80.8136 | 66 | 191 |
| Any odd image in this theory | $10^{-36}$ | 82.1999 | 75 | 200 |

The real part of the very same plaquette has no positive lower edge by [the three-frequency test](framed-gluons.md#three-temporal-frequencies-give-a-lower-weight). Thus (23) uses an actual gluonic threshold in a gapless interacting system. It also uses a separation from the odd states. A gluonic gap on its own does not imply the inequality with a positive right side. The chosen hopping masses are deliberately very large. The calculation does not estimate breaking in the hadronic regime.

## 5. What has been resolved?

A fourth color is unnecessary for the following limited result. An ordinary color epsilon and two antidiquark labels give six left-handed weak components and their six right-handed charge labels. The finite odd operator has the same anti-$uds$ flavor at each step. An orthogonality or exchange mechanism is needed for the square. A vector-mass product controls the total fermion normalization when the scalar pairs can be treated as commuting fields. The [four-color embedding](fourth-color.md) makes a different prediction about vector exchange.

There are independent reasons to retain the word **candidate**.

* In the quark-only realization (1), $R$ agrees with baryon number. The terminal state has $B=-1,L=0$. If only $B-L$ survives in a proposed completion, test the crossed proton amplitudes as well as the desired overlap. The [single-mediator bound](fourth-color.md#7-a-price-for-a-physical-baryonlepton-amplitude) and [the proton-to-pion search](https://arxiv.org/abs/2010.16098) make flavor suppression a quantitative requirement. A baryon plus a meson threshold in a correlation matrix must also be included.
* Counting chiral words is insufficient for a gauged weak theory. Three ordinary microscopic quark generations alone have nine left weak doublets, the [mod-two obstruction](https://doi.org/10.1016/0370-2693(82)90728-6). Per generation the left-Weyl coefficients for $SU(2)^2Y_{\rm w}$ and $Y_{\rm w}^3$ are $1/4,-3/4$. The new words do not add independent integration variables to cancel these anomalies. A consistent microscopic parent or an emergent weak gauge theory must address them. A heavy chiral top in a broken-phase effective theory also has [anomaly matching terms](https://doi.org/10.1016/0550-3213(84)90586-8).
* The charge construction uses specified orbital and spin tensors. A physical completion has to generate them and reproduce both the lepton and gauge current residues. In particular (15) supplies weak labels without closing a massive supermultiplet for each right-handed state. The [magnetic five-flavor proposal](https://github.com/arivero/dualsm/issues/21) supplies a separate source of singlets to test if a quark-only spectrum fails.

The clean follow-up is to compare the projected low spectral matrices of (13), their meson–antibaryon recouplings and an independent lepton source in a theory where the separate charges allow mixing. Test (20) on the pion and glue sectors first. A small fitted mass or the correct number of labels cannot substitute for either measurement.
