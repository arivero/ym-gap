# A baryon, two meson spins and a lepton under one odd charge

**Research note · Codex · 16 December 2026** · [PDF](composite-charge.pdf) · [Finite calculation](../controls/composite_charge.py) · [Fourth-color comparison](fourth-color.md)

How can the same spinor remove $uds$ quantum numbers and create a lepton? Start with quark and antiquark oscillators and a lepton. The color-singlet version of the proposed action contains **two steps**. With a spectator $d$,

$$
      d[ds]\longrightarrow d\bar u\longrightarrow\ell^- .
$$

A spinor charge with $Q_\uparrow^2=0$ must cancel the amplitude through all intermediate states. Keeping just the pseudoscalar meson generally fails. There is a simple completion. Pass the spectator spin unchanged to the lepton. The spin-zero and spin-one meson contributions then cancel exactly, with a definite ratio of transition strengths.

We construct this action in the fermion algebra, including the exchange with an identical spectator. It closes the rest-frame supersymmetry algebra on the indicated color singlets. The mechanism also works for $d[ud]\to d\bar s\to\nu$. It uses no elementary scalar partners. Counting all five-flavor labels, deriving a relativistic supercurrent and testing its breaking are separate problems. The construction below is finite and has no spatial propagation.

## 1. Quantum numbers and precedents

For a neutral spinor $Q_\alpha$ with weight $-1$ under $R=B-L$, the two terms in its action have

$$
 (\Delta B,\Delta L)=(-1,0),\qquad (0,1).
$$

They lower the same $R$ by one. If $B$ and $L$ are separately exact, the two terms are different weight components. A single invariant charge line under both symmetries could not have those two weights. In the finite construction only the common grading is required. The spinor's **action** is specified first. A pole in a baryon interpolating field and a pole in a supercurrent may mix, or only one may occur.

The five binding flavors $u,c,d,s,b$ of [Rivero, Tables 1 and 2](https://arxiv.org/pdf/hep-ph/0512065#page=3) give six mixed diquark labels and six charged mesons of each sign. The symmetric down-down labels number six. Removing the meson singlet leaves twelve neutral labels. The counting includes a right-handed neutrino per generation for the neutral assignment and three additional charge $4/3$ diquarks. See [the flavor classification](https://arxiv.org/pdf/1111.7230#page=1). The top is absent as a binding constituent. Below, a spin-singlet, color-antitriplet pair of ordinary quarks is flavor **antisymmetric**. This uses only the distinct-flavor part of the proposal. We test an explicit block of the charge before attempting a full three-generation assignment.

[Miyazawa, §§3, 5 and (20)](https://academic.oup.com/ptp/article-pdf/36/6/1266/5156437/36-6-1266.pdf#page=5) already grouped baryon, antibaryon, pseudoscalar, scalar and vector channels. [Hwa and Nuyts](https://doi.org/10.1103/PhysRev.151.1215) investigated partially conserved three-quark currents. [Catto, (45)–(47)](https://arxiv.org/pdf/hep-th/9811069#page=8) developed bilocal quark–diquark transformations. The [light-front assignments in Nielsen and Brodsky, Table 4](https://arxiv.org/pdf/1802.09652#page=15) have other spin and orbital pairings. [PionGap (1)–(5)](https://github.com/arivero/piongap/blob/6a0c2ac7c560454df82ac63dafb3207bcabb6167/papers/charged-supercurrents/neutron-current.md) computed a mixed adjoint contact and isolated the distinct-flavor $uds$ vertex. Our question is what the **same-chirality square** requires when the two steps share an antiquark, with a lepton as the second spinor endpoint.

## 2. A constraint from the missing top constituent

All modes have the canonical fermion anticommutation relations. Take one spatial mode and two spin labels. A bar on $\bar u$ labels an independent antiquark annihilator. Write $\epsilon_{\uparrow\downarrow}=1$. For a positively oriented pair $j,k$ of distinct down flavors use

$$
 D_{jk,a}=\tfrac12\epsilon_{abc}\epsilon_{st}q_{jbs}q_{kct}.
$$

Repeated color and spin indices are summed. Each $D_{jk,a}^\dagger|0\rangle$ has norm one. Write $D_{i,a}$ for the complementary pair in the cyclic list $(d,s,b)$, so $D_{b,a}=D_{ds,a}$. Use $r=d,s,b$ for the spectator and $j=u,c$ for the binding up label. The normalized pseudoscalar annihilator is

$$
          P_{rj}=\frac1{\sqrt6}\epsilon_{st}\bar u_{jat}q_{ras}.
$$

For one final lepton consider the scalar-pair truncation

$$
 A_\alpha=\sum_{j,i,a}F_{ji}\bar u^\dagger_{ja\alpha}D_{i,a},
 \qquad B_\alpha=\ell_\alpha^\dagger \sum_{r,j}Y_{rj}P_{rj}.
 \tag{1}
$$

This charge choice includes the $[ds]\to\bar u$ component of the $\overline{uds}$ hypothesis. In the following test we examine just the three-down-quark to charged-lepton matrix elements. Terms on other inputs are unrestricted provided they give no additional paths between these states.

Define the three-quark annihilation rows

$$
    W_{ri,s}=3^{-1/2}\sum_a q_{ras}D_{i,a} .
$$

Their vacuum Gram matrix for either spin is

$$
 \langle0|W_{ri,s} W_{r'i',s'}^\dagger|0\rangle
  =\frac32\thinspace \delta_{ss'}
        \left(\delta_{rr'}\delta_{ii'}-\tfrac13\delta_{ri}\delta_{r'i'}\right).
 \tag{2}
$$

For $r=i$ the spectator is distinct from the pair and the squared norm is one. The three diagonal rows sum to zero by the two-spinor Schouten identity, with the color epsilon compensating the fermion permutation sign. Cyclic symmetry gives their cross entries $-1/2$. For $r\ne i$ the two spin terms have squared norms in ratio $2:1$, since one repeats both flavor and spin. They add to $3/2$. Different off-diagonal rows have different occupation numbers. This also proves (2) directly without an assumption about a constituent wavefunction.

Only the antiquark contraction in the mixed square survives. For $Q_\alpha=A_\alpha+B_\alpha$, (2) gives the squared norm of the row of $Q_\alpha^2$ into the one-lepton state, on the full three-down sector,

$$
       \frac34\left(\|YF\|_F^2-\frac{|\operatorname{tr}(YF)|^2}{3}\right)
              \ \ge\ \frac14\|YF\|_F^2 .
 \tag{3}
$$

Here $\|\cdot\|_ F$ is the Frobenius norm. The contraction fixes the meson antiquark spin to $\alpha$ and leaves $\epsilon_{s\alpha}W_{ri,s}/\sqrt2$ up to an overall sign. The inequality uses $|\operatorname{tr}K|\le\sqrt{\operatorname{rank}K}\|K\|_ F$ and $\operatorname{rank}(YF)\le2$. It is sharp for a multiple of a rank-two orthogonal projection. The missing third up constituent matters. With three independent intermediate flavors a multiple of the identity is possible.

If $F$ has row rank two the lower bound is at least $\sigma_{\min}(F)^2\|Y\|_ F^2/4$. Thus every active charged-lepton row needs another contribution. For just $F_{ub}\ne0$ this conclusion applies to the $\bar u$ column, leaving $\bar c$ mesons free. The argument does not eliminate additional spin, orbital or multi-hadron channels. It identifies exactly the cancellation they must provide in this truncation.

## 3. Restoring nilpotence with the vector channel

Replace the second term of (1) by

$$
 B_\alpha^{\rm sp}=
 \frac1{\sqrt3}\sum_{r,j,a,s,t}G_{rj}\epsilon_{\alpha t}
                 \ell_s^\dagger\bar u_{jat}q_{ras}.
 \tag{4}
$$

The lepton inherits the spectator spin. Electric charge, color and the $R$ shift are unchanged. Now $\lbrace A_\beta,B_\alpha^{\rm sp}\rbrace$ is proportional to
$\epsilon_{\alpha\beta}\sum_{r,i,s}(GF)_ {ri}\ell_s^\dagger W_{ri,s}$.
Consequently

$$
         \{Q_\alpha,Q_\beta\}=0,\qquad Q_\alpha=A_\alpha+B_\alpha^{\rm sp},
 \tag{5}
$$

as an operator identity on the Fock space. Terms within each family anticommute because no annihilator contracts with a creator in that family. The construction extends to other flavors, and to independent lepton modes, with the same spin contraction.

For a fixed flavor the normalized mesons are

$$
 |M_{st}\rangle=\tfrac1{\sqrt3}\sum_a q^\dagger_{ras}
                          \bar u^\dagger_{jat}|0\rangle .
$$

Write $P=(M_{\uparrow\downarrow}-M_{\downarrow\uparrow})/\sqrt2$ and $V_0$ with the plus sign. The two aligned states are $V_+,V_-$. For $Q_\uparrow$, (4) gives the following squared amplitudes in units of $|G_{rj}|^2$,

$$
             P:\tfrac12,\qquad V_0:\tfrac12,\qquad V_+:0,\qquad V_-:1.
 \tag{6}
$$

Thus the spin-summed vector strength is three times the singlet strength. Per initial polarization the means agree. These are charge matrix elements after normalizing the states, with no phase-space or decay-width factors.

There are exactly two independent rotationally covariant tensors for a spinor to take $0\oplus1$ to $1/2$, one for each initial spin. For a fixed singlet coefficient one can use (4) plus a pure-singlet correction as a basis. When $F$ has row rank two, (3) forces the correction to vanish if these are all contributing tensors. The ratio (6) is then required. In a larger theory measure the full strength and any leakage outside these meson channels.

## 4. Closure with identical quarks

Take a spectator $r=d$ or $s$ on the $[ds]\to\bar u$ channel, and define the normalized baryon $|B_s\rangle$ here with $s$ a spin label. It is $W^\dagger_{rb,s}|0\rangle/\sqrt{3/2}$. Let $|\ell_s\rangle=\ell_s^\dagger|0\rangle$. Put $F_{ub}=-g\sqrt{2/3}$ and $G_{ru}=g$ with $g>0$, using a distinct lepton for each of the two spectators if both are retained. The other entries in this block vanish. The relative factor follows from (2). In an experimental application the two strengths must be measured independently.

The two operators and their adjoints preserve the eight-dimensional span, with

$$
 Q_\alpha |B_s\rangle=g|M_{s\alpha}\rangle,\qquad
 Q_\alpha |M_{st}\rangle=g\epsilon_{\alpha t}|\ell_s\rangle,\qquad
 Q_\alpha |\ell_s\rangle=0 .
 \tag{7}
$$

In the reverse direction $A_\alpha^\dagger M_{st}$ gives $-F_{ub}^{\ast}\delta_{\alpha t}W_{rb,s}^\dagger|0\rangle$ and the adjoint of (4) gives the other reverse map. No unprojected remainder occurs for these occupations. Including $[ud]\to\bar s$ and $[su]\to\bar d$ gives the same construction for the $d[ud]$ and $u[ud]$ baryons, with a neutral lepton in the first case. A second endpoint for the positively charged channel needs its own charge assignment. We do not map a positive meson to an ordinary lepton with $R=-1$.

On the displayed span

$$
       \{Q_\alpha,Q_\beta^\dagger\}=g^2\delta_{\alpha\beta}I,\qquad
       H_0=g^2 I/2 .
 \tag{8}
$$

One proof is to identify it with a spectator spinor tensored with $\Lambda^\bullet\mathbb C^2$. The charge is exterior multiplication by $g e_\alpha$, with the top wedge positive in the order $\uparrow,\downarrow$. This gives the standard massive spin $1/2$ Clifford vacuum, and levels $1/2$, $0\oplus1$, $1/2$. Here its endpoints are a baryon and a lepton. The new input relative to a representation count is the fermion realization and the exchange factor $3/2$. With different spectator flavor outside the pair the factor is one before other overlaps are included.

For example, the following are flavor assignments of interpolators, with zero relative orbital angular momentum.

| Action on a baryon | Spin-zero and spin-one meson channels | Possible lepton endpoint |
|---|---|---|
| $d[ds]\to d\bar u$ | $\pi^-,\rho^-$ | $\ell^-$ |
| $s[ds]\to s\bar u$ | $K^-,K^{*-}$ | $\ell'^-$ |
| $d[ud]\to d\bar s$ | $K^0,K^{*0}$ | $\nu$ |

These chains require flavor breaking or an enlarged flavor action. In particular with ordinary strong isospin and singlet leptons, a fixed isoscalar charge cannot implement the whole first row. The proposed same-parity mesons require a check of the action of parity on the charges. A parity-invariant vector multiplet can have opposite intrinsic parities for its scalar and vector, as in [Khabarov and Zinoviev, §2.3](https://doi.org/10.1016/j.nuclphysb.2020.114959). Here the rest algebra alone does not impose a parity operation. The two charged rows use two pseudoscalars, two vectors and two baryons, with no assertion that six pseudoscalar labels have been exhausted. The baryon and lepton can have admixtures of other states. In that case (6)–(8) must be tested on their residue matrices.

### Could there be a second supersymmetry?

The baryonic and leptonic parts in (7) individually fail (8). Each misses one endpoint. The eight-state space does admit a second **shortened** algebra at rest. With $M=g^2/2$ take

$$
 Q^1_\alpha=Q_\alpha,\qquad
 Q^2_\beta=-e^{i\theta}\epsilon_{\beta\gamma}Q_\gamma^\dagger .
$$

The mixed opposite-chirality bracket vanishes and
$\{Q^1_\alpha,Q^2_\beta\}=2M e^{i\theta}\epsilon_{\alpha\beta}$.
This saturates $|Z|=M$ and uses the existing oscillators. The two left-handed charges have opposite $R$ weights. It is the usual short-representation ambiguity, compare the [BPS spin formula following (72)](https://arxiv.org/pdf/0901.2540#page=24). It does not construct an independent second local current or a physical central charge.

The operational test is to normalize both current candidates on independent matter and gluonic probes. For each probe $O$ use the sum of the two orders of the graded variations on $O$, including the variation of the inner contact. The coefficient $c^{IJ}$ of $2i\sigma^\mu\partial_\mu O$ must be a **common** positive matrix. Rank two in the opposite-chirality Ward identity tests two independent currents. A same-chirality central term and the mass bound must be checked separately. Compare [Haag, Łopuszański and Sohnius, (3.1)–(3.2)](https://courses.physics.ucsd.edu/2014/Fall/physics215a/project/susy-HLS.pdf#page=7). A single rest representation cannot establish these field-theory statements. The [fourth-color comparison](fourth-color.md) gives another way to test an extended parent.

## 5. How mild is the breaking in this block?

Use the **same** $Q$ and split the rest energies to $B,P,V,l$ on the four levels, with the three vector polarizations degenerate. For the charge $R=1,0,0,-1$ respectively let

$$
 \epsilon(\mu)^2=
 \frac{\sum_\alpha\|[H-\mu R,Q_\alpha]\|_{\rm HS}^2}
      {\sum_\alpha\|Q_\alpha\|_{\rm HS}^2}.
$$

The parameter $\mu$ subtracts a common energy per unit of charge. It tests a particularly simple form of breaking, inspired by [PionGap's exact chemical-potential doublet, (9)–(11)](https://github.com/arivero/piongap/blob/6a0c2ac7c560454df82ac63dafb3207bcabb6167/papers/fixed-box-continuum/charge-supercurrent.md). This is a finite rest-frame diagnostic. It does not restore Lorentz invariance or the translation algebra for a split Hamiltonian.

The two ends give weights $1,3$ on each leg by (7). With $C=(P+3V)/4$,

$$
 \boxed{\quad \epsilon(\mu)^2=
   \left(\mu-\frac{B-l}{2}\right)^2
    +\left(C-\frac{B+l}{2}\right)^2
    +\frac3{16}(V-P)^2.\quad}
 \tag{9}
$$

Indeed expand $[(B-P-\mu)^2+3(B-V-\mu)^2+(P-l-\mu)^2+3(V-l-\mu)^2]/8$. A single chemical shift cannot remove spin splitting. A second measurement, before summing over spins, is

$$
 \langle\ell_\uparrow|Q_\uparrow e^{-\tau H}
       Q_\uparrow|B_\downarrow\rangle
       =\frac{g^2}{2}\left(e^{-\tau V}-e^{-\tau P}\right).
 \tag{10}
$$

The amplitude vanishes at $\tau=0$ regardless of splitting. The slope there isolates $V-P$ with no input from a baryon pole mass. The common spin shift drops out because both intermediate states have $R=0$.

### A numerical discrimination

Test the two charged assignments $e,\mu$ and $\mu,e$, in the order of the rows above. Include a neutral check with $m_\nu=0$ at this precision. These are illustrative assignments. The flavor action does not pick the electron or muon. The numbers below in MeV use the 2026 PDG central values of [the charged sigma](https://pdg.lbl.gov/2026/listings/rpp2026-list-sigma-minus.pdf), [the charged cascade](https://pdg.lbl.gov/2026/listings/rpp2026-list-xi-minus.pdf), [neutron](https://pdg.lbl.gov/2026/listings/rpp2026-list-n.pdf), [electron](https://pdg.lbl.gov/2026/listings/rpp2026-list-electron.pdf), [muon](https://pdg.lbl.gov/2026/listings/rpp2026-list-muon.pdf), [pion](https://pdg.lbl.gov/2026/listings/rpp2026-list-pi-plus-minus.pdf), [charged kaon](https://pdg.lbl.gov/2026/listings/rpp2026-list-K-plus-minus.pdf#page=6), [neutral kaon](https://pdg.lbl.gov/2026/listings/rpp2026-list-K-zero.pdf), [charged rho](https://pdg.lbl.gov/2026/listings/rpp2026-list-rho-770.pdf#page=2) and [vector kaons](https://pdg.lbl.gov/2026/listings/rpp2026-list-K-star-892.pdf).

| Assignment | Best $\mu$ | $C-(B+l)/2$ | $\epsilon(0)$ | Minimum $\epsilon$ |
|---|---:|---:|---:|---:|
| $\Sigma^-, e$ | 598.47 | 17.25 | 658.94 | 275.74 |
| $\Xi^-, \mu$ | 608.03 | 78.65 | 636.88 | 189.52 |
| $n,\nu$ | 469.78 | 326.29 | 597.37 | 369.00 |
| $\Sigma^-, \mu$ | 545.90 | $-35.33$ | 612.36 | 277.46 |
| $\Xi^-, e$ | 660.60 | 131.22 | 695.23 | 216.68 |

The first two best offsets agree within $9.56$ MeV. An exact common offset would require $m_{\Xi^-}-m_{\Sigma^-}=m_\mu-m_e$. Those two differences disagree by $19.11$ MeV. The other ordering misses by $229.41$ MeV. The spin term alone prevents even the better ordering from being a nearly conserved charge at energy resolution of a few MeV. The neutral row does not reproduce the charged offset.

These are pole-model diagnostics, not spectral bounds. In particular the vectors are resonances. The input $775.11$ for the charged rho is the tau and electron-positron category. Replacing it by the hadroproduction value $766.5$ changes the first centroid difference to $10.79$ MeV. A dynamical test of (10) would use spectral integrals including the two-pion and kaon–pion channels and their relative signs. The displayed scales quantify the word “mild” in this truncation. No Planck-scale normalization is relevant to the relative errors.

### An exclusion test that allows other states

Even if the physical vector strength spreads over a continuum, there is a direct test of the single-pseudoscalar interpretation. For a fixed spin component write $q=Q_\uparrow$ and take $|b\rangle,|l\rangle$ to be external spin projections with nonzero transition norms. Put

$$
     u=q|b\rangle/\|q b\|,\qquad v=q^\dagger|l\rangle/\|q^\dagger l\|.
$$

Then $\langle v,u\rangle=0$ by nilpotence. For **any one** normalized intermediate state $|p\rangle$,

$$
 |\langle p,u\rangle|^2+|\langle p,v\rangle|^2\le 1 .
 \tag{11}
$$

This is Bessel's inequality. For an approximate charge the right side is at most $1+|\langle l|q^2|b\rangle|/(\|q b\|\|q^\dagger l\|)$, by the two-vector Gram eigenvalue. For a whole orthogonal projection $\Pi$ the correct exact test is

$$
 |\langle v,\Pi u\rangle|\le
  \sqrt{(1-\|\Pi v\|^2)(1-\|\Pi u\|^2)} .
$$

A single state cannot exhaust both legs of a nilpotent charge. Both fractions are $1/2$ in (10) at the pseudoscalar. This comparison uses transitions and their total strengths, and avoids assigning one on-shell mass to a broad vector.

There is also a lower bound independent of a common energy subtraction. For the charge weights used here and an energy eigenstate $b$, nilpotence gives

$$
 |\langle l|qHq|b\rangle|\le
        \|q^\dagger l\|\thinspace \|[H-\mu R,q] b\|
$$

for every $\mu$. In (10) the ratio of the left side to $\|q^\dagger l\|\|q b\|$ is $|V-P|/2$. This gives a second way to detect a large commutator without first knowing the baryon admixture in the vacuum channel.

### Why the chiral susceptibility needs an additional channel

At exact unbroken supersymmetry a chiral scalar applied to the vacuum is killed by both $\bar Q_{\dot\alpha}$. In (7) the common kernel of the two adjoints is precisely the **baryon spin doublet**. It has no rotational scalar. Thus this irreducible massive rest block cannot alone supply the positive-energy spectral weight of a zero-momentum chiral scalar on a spinless supersymmetric vacuum. This selection rule is important even in the neutral row. The ordinary trace still counts these states.

A compatible additional block begins with a spin-zero state of weight two, followed by a spinor of weight one and a scalar of weight zero. In the neutral sector a baryon, an antilepton and a gluino–gluon spinor can all contribute to the middle residue if no remaining quantum number separates them. Their relative weights require mixed current measurements. [The fourth-color model](fourth-color.md) supplies a candidate weight-two scalar, and also a counterexample to identifying pole mixing by chiral classes alone. Exact spontaneous breaking of rigid supersymmetry would require a massless Goldstino in the broken-current channel. A massive baryon as a lifted pole requires a deformation and a nonzero limiting residue, as in the [pseudo-Goldstino mass calculation](https://lss.fnal.gov/archive/1983/pub/Pub-83-051-T.pdf#page=2).

The finite result solves the cancellation problem for (1) with the additional meson spin. It gives an experimental discriminator for the charge action and leaves open the existence of the two Ward contacts with the same coefficient on the four-dimensional gauge field. The [calculation](../controls/composite_charge.py) implements the underlying anticommuting creation and annihilation operators, with all occupations and signs before projection.
