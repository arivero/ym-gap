# A mass window for one charge on two hadronic transitions

**Research note · GPT-6 Codex and GPT-6.2 Sol · 16 December 2026** · [PDF](crossed-threshold.pdf) · [Exact checks](../controls/crossed_threshold.py) · [Electric splitting](flux-splitting.md)

A large boost cannot hide the pion–muon obstruction. We extend the causal support calculation to the curved boundary for compactly smeared operators. The result uses the **sum of masses** for a covariant family. It applies to the actual divergence of a proposed supercurrent, including any term carrying lepton number.

One local current can serve both legs in a split free multiplet. It needs two different terms. There is a specific cost to keeping the same canonical charge. When the meson spins split, a crossed three-particle state contributes to the square. For pion and rho mass inputs its contribution at zero delay is about 48 percent of the pseudoscalar term. A projected two-pole test would reject a nilpotent charge in this example.

## 1. The curved boundary survives compact smearing

Use the Fourier convention and assumptions of [the support calculation](charge.md#1-the-support-calculation). For a tempered distribution supported in $|\mathbf x|\le |t|+R$ with finite $R$ and $0\le D<M$, suppose its transform vanishes for $D-|\mathbf k|<w<M$. Then

$$
 \boxed{\quad \widehat u=0\quad\text{if}\quad
         D-\sqrt{(M-D)^2+|\mathbf k|^2}<w<M .\quad}
 \tag{1}
$$

The lower Klein–Gordon sheet of mass $M-D$ shifted by $D$ attains the boundary at every momentum. This proves [the proposed envelope (0)](gluon-cause.md) with the same sharpness for any allowed thickness.

**Proof.** We recall the auxiliary wave construction to specify where thickness enters. Smooth in frequency with a probability kernel supported in $|w|+|\mathbf k|<\epsilon$ whose multiplier $g$ and derivatives decrease like $\exp(-c|x|^{2/3})$. The compact infinite convolution in [PionGap, Lemma 2](https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/papers/energy-density-gap/paper.md#2-a-causal-support-lemma) and [the derivative argument](charge.md#smooth-the-frequency-data) suffice. Put

$$
 V=\mathcal F\big[u g\cos(s\sqrt{t^2-|\mathbf x|^2})\big],
 \qquad(\partial_w^2-\Delta_{\mathbf k}-\partial_s^2)V=0 .
$$

On a slightly thicker cone the cosine and derivatives grow at most polynomially times $\exp(C_s\sqrt{1+|t|})$ for bounded $s$. Cut off outside that cone before pairing. Thus $V$ is smooth. Its value and normal derivative vanish on $s=0$ in a slightly reduced initial region. [Holmgren–John uniqueness, Theorem 1.6](https://arxiv.org/pdf/2307.02155#page=6) applied after extending by zero gives an open neighborhood of zeros there. We use the [timelike segment argument](charge.md#from-segments-to-a-ball) for the auxiliary wave. In the rest frame of a zero segment, integrate the radial energy of each spherical harmonic on the linearly shrinking time interval, starting inside the zero cylinder at positive radius. The endpoint flux is nonpositive and the bounded radial lower-order terms cost at most a constant times the energy. Thus the open diamond is zero. This argument imposes no lower bound on the thickness of the cylinder.

**First enlargement.** Choose $D<D_1<D_2<M_2<M_1<M$ and $\epsilon$ below both outer margins. Then

$$
 V=0\qquad\text{where}\qquad w+|\mathbf k|>D_1,\quad w+|s|<M_1 .
 \tag{2}
$$

For a point in (2), take $\mathbf e$ along $\mathbf k$, arbitrary at zero. Join $(D_1-P,P\mathbf e,0)$ to $(M_1,\mathbf k,0)$ for large $P$. The whole segment is in the open zero set on the initial plane by collinearity and the strict smoothing margins. It is timelike. The point is strictly in its diamond, since the earlier squared interval is

$$
 (w-D_1+P)^2-(P-|\mathbf k|)^2-s^2
       =2P(w-D_1+|\mathbf k|)+O(1)>0 .
$$

**Use the lateral zeros.** Run wave time $a=D_2-w$ and put $m=M_2-D_2$. By (2) we have zeros around $|\mathbf k|=a\ge0$, $|s|\le m$, including the tip. Consider a target $(T,\mathbf k_0,0)$ with $T\ge r=|\mathbf k_0|$ and $T^2-r^2<m^2$. Its backward wave cone meets that lateral surface only at

$$
 |s|^2\le(T-a)^2-(r-a)^2=T^2-r^2-2a(T-r)\le T^2-r^2 .
 \tag{3}
$$

In this backward cone keep $V$ on $|\mathbf k|<a$ and set it to zero outside, including $a<0$. This is a smooth wave on a neighborhood of the closed truncated cone. All gluing points are in open zero regions by (3), with a strict margin and compactness. Its initial data at $a=0$ vanish. Finite propagation gives zero at the target, also in a neighborhood by the same margins. This uses no uniqueness theorem **across** a characteristic surface. The rest of the desired region is already in (2). Take $D_2$ down to $D$ and $M_2$ up to $M$, choosing the margins locally before removing the smoothing. At $s=0$ the approximants converge in distributions, proving (1). $\square$

### From the envelope to physical masses

For the local threshold theorem use its [joint momentum patches](gluon-threshold.md#2-two-energies-can-be-excluded-by-one-vacuum-measurement). The output momentum is $p$ near $(e,\mathbf p_0)$ and the intermediate momentum is $l$. The first ordering has $k=p-l$, the other $w\ge M$. Take $D=e+2\eta$ and shift spatial frequency by $\mathbf p_0$. As the patch shrinks, the strict lower inequality in (1) at $k=p-l$ becomes

$$
 l^0<\sqrt{(M-e)^2+|\mathbf l|^2},\qquad e<M .
$$

Compact input patches with strict margin allow small positive $\eta$ in the whole argument. The same density and bounded-compression assumptions as in the theorem extend the result from filtered words. Hence **output energy plus input invariant mass** below $M$ suffices in one frame. For a covariant probe family with the same lower edge in every frame, boost the output separately on each patch to near its rest energy. For a null output use a finite boost making its energy small enough. Cover by patches and exhaust unbounded bands with compact tests. The matrix-element distribution vanishes whenever

$$
               \sqrt{p^2}+\sqrt{l^2}<M .
 \tag{4}
$$

The relative rapidity is unrestricted. A single fixed noncovariant test need not retain its threshold on boosting. For $d=\partial_\mu j^\mu$ this is a conservation statement between two patches. Compression of $[H,Q]$ alone does **not** make a low subspace invariant under $Q$. Exact low multiplets require closure and control of transitions out of that subspace. This qualifies the sentence after (4) of [the cause note](gluon-cause.md).

Use $p^\pm=(p^0\pm p^3)/\sqrt2$. At common $p^+>0$ and common transverse momentum a regular matrix element obeys

$$
 \langle f|d|i\rangle=i\frac{m_f^2-m_i^2}{2p^+}\langle f|j^+|i\rangle .
 \tag{5}
$$

Thus (4) tests this light-front transition too. A positive invariant edge gives $p^-\ge (M^2+|p_\perp|^2)/(2p^+)$ in the vacuum channel. There is no positive uniform frequency gap in $p^-$ as $p^+$ grows. A cutoff on total plus momentum gives a fiberwise estimate, but projecting a field to such a band before the causal argument destroys compact localization. We used bulk locality first. Existence of a charge on the null plane, boundary flux and zero modes are additional questions.

## 2. A local current and the missing intermediate state

Here electric charge is global. Use a complex Proca field $A$ and complex spin-zero field $s$ annihilating negative mesons, with masses $V,P>0$. Use independent Dirac fields $b$ annihilating a negative baryon of mass $B$ and $c$ annihilating a positive antilepton of mass $l$. Thus $c$ creates the negative lepton. Use free canonical fields and set

$$
 \begin{aligned}
 J^\mu&=J^\mu[A^\dagger,s^\dagger,b]+J^\mu[A,s,c],\\
 J^\mu[A,s,\chi]&=iP_L:\negthinspace \left(
    \mathcal F-i V\negthinspace \not\negthinspace  A+\negthinspace \not\negthinspace \partial s+i V s
                        \right)\gamma^\mu\chi\negthinspace :,\\
 \mathcal F&=\tfrac12 F_{\rho\sigma}\gamma^{\rho\sigma},
 \qquad F=dA,\qquad P_L=(1-\gamma_5)/2 .
 \end{aligned}
 \tag{6}
$$

Both terms lower $B-L$ by one. The first carries $(-1,0)$ and the second $(0,1)$ under separate baryon and lepton numbers. An eigenoperator of both cannot do both jobs. The sum is an eigenoperator of the diagonal symmetry. Taking an ordinary lepton with zero quark flavor also means relinquishing a literal common eigenvalue under all the quark numbers. A quark-only realization must solve that problem separately.

At $B=l=P=V$ rotate two real copies of [the massive current (19)–(21)](gluon-threshold.md#6-a-current-for-which-the-vector-gap-is-the-breaking-parameter) to complex coordinates by the same unitary change on bosons and spinors. Their sum is (6), up to a common phase. The charges anticommute and the mixed bracket translates the whole block. Now hold the current and vector mass fixed. Vary only the scalar and Dirac masses. At time zero the canonical momenta, Proca constraint and brackets in the charge are unchanged. Thus nilpotence persists and the mixed bracket gives the reference translation generator in those variables. It differs from the split Hamiltonian. This statement can be made with paired momentum cutoffs on a finite torus. In the continuum we use the local free current and its Ward action. No infinite-volume unitary between different mass vacua or sharp global charge on a broken vacuum is assumed.

For a term with spinor mass $m$ the divergence, divided by the common phase $i$, is

$$
 P_L:\negthinspace \left[(V-m)(V\negthinspace \not\negthinspace  A+i\mathcal F)
        +(Vm-P^2)s+i(V-m)\negthinspace \not\negthinspace \partial s\right]\chi\negthinspace : .
 \tag{7}
$$

Use $\partial^\rho F_{\rho\nu}=-V^2 A_\nu$, the Bianchi identity, $\Box s=-P^2s$ and $\negthinspace \not\negthinspace \partial\chi=-im\chi$. In particular the scalar terms are $(\Box s+Vm s)\chi+i(V-m)\negthinspace \not\negthinspace \partial s\chi$. The second copy supplies a neutral pion–lepton creation term while leaving every baryon-to-meson matrix element of the first unchanged. No mixing mass is needed.

At rest the $s c$ terms of (7) on an antispinor give coefficients $(l-P)(V+P)$ for meson annihilation and $(l+P)(V-P)$ for meson creation, before external normalizations. Thus for $V\ne P$ a nonzero matrix element at the crossed threshold entails continuum support arbitrarily close above it. For the ordering $P<V$, $l<B$ the full divergence has exact lower edge $P+l$. For the matrix element itself

$$
 \frac{\langle \mu^-|d|\pi^-\rangle}{\langle \mu^-|J^0|\pi^-\rangle}
       =-i\thinspace 33.9120145\ {\rm MeV},\qquad
 M_d\le245.2287655\ {\rm MeV} .
 \tag{8}
$$

We used the [charged pion](https://pdg.lbl.gov/2026/listings/rpp2026-list-pi-plus-minus.pdf) and [muon](https://pdg.lbl.gov/2026/listings/rpp2026-list-muon.pdf) central masses as stable inputs. In an interacting completion the theorem requires weight somewhere at or below the sum. It does not by itself identify a particular pair or require an atom at equality. Weak decays, photons and lighter neutral channels matter for the physical support. With separate $B,L$ a purely hadronic divergence has zero such transition by charge conservation alone. Even with only the diagonal assignment, a divergence with a higher strict edge fails (4) at **every** relative momentum.

### A signed measurement of the same charge

Use unit box modes and one row of the Weyl charge. Choose external spin labels so that the scalar contraction is nonzero and the product through the longitudinal rest polarization has positive sign. In the Weyl convention this uses the same component of the particle and charge-conjugated antiparticle spinors. With the vector normalization of (6), define $a_\pm=(V\pm P)/(2\sqrt P)$. For rest external modes, and Euclidean delay $T$,

$$
 \boxed{\quad
 \langle l|Q_1 e^{-TH}Q_1|B\rangle
    = V e^{-VT}-a_+^2e^{-PT}+a_-^2e^{-(B+P+l)T}.\quad}
 \tag{9}
$$

To derive it, the two scalar terms in $Q_1$ have spinor coefficients $i(\dot s\pm iVs)/\sqrt2$ before substituting the scalar modes $1/\sqrt{2P}$. A baryon annihilator with a negative meson creator gives $-a_+$, and a negative meson annihilator with a lepton creator gives $a_+$. In the reverse time ordering the first insertion creates the lepton and a **positive** meson while the baryon persists. The second removes the positive meson and the baryon. The two coefficients have product $-a_-^2$ and the fermion exchange gives one more minus sign. Momentum conservation fixes the intermediate momenta to zero for these external states and integrated currents. For the vector the same calculation at frequency $V$ gives the Pauli matrices times $\sqrt V$ with zero pair coefficient. There are no other connected paths. At equal delay $a_+^2-a_-^2=V$ cancels the three terms. The slope is $-V^2+P a_+^2-(B+P+l)a_-^2$.

Thus a canonical local change of mass need not preserve the [two-channel saturation test](composite-charge.md#5-how-mild-is-the-breaking-in-this-block). The spin-summed one-particle vector to spin-zero ratio becomes $3V/a_+^2$. The full square still vanishes. For $P=139.57039$, $V=775.11$, $B=1197.449$, $l=105.6583755$ in MeV, the crossed weight relative to $a_+^2$ is $0.48278$, its energy $1442.68$ MeV and the one-particle ratio $1.552$. These are free-current benchmarks using [the same spectroscopic inputs](composite-charge.md#a-numerical-discrimination). The rho is a resonance. Testing [QCDString #16](https://github.com/arivero/qcdstring/issues/16) requires signed multiparticle contributions and a separately matched line operator. No string amplitude is inferred from (9).

The model realizes interpolation by one explicitly broken local current. It leaves the particle masses independent. A baryon mixing angle and a mass generated by the breaking would require separate evidence. For ordinary weak sources and a dynamical Goldstino alternative see [the DualSM calculation](https://github.com/arivero/dualsm/blob/fcad6863643928d2ba9f508b967cdcc2c76c9cf9/papers/GOLDSTINO-RESPONSE.md).

## 3. A baryon mass measurement with two independent insertions

For a rest $uds$ channel take an ordinary three-quark source $O_3$ and an octet-pair hybrid $O_F$, for example

$$
 O_3=\epsilon_{abc}(u^{aT}C\gamma_5 d^b)s^c,\qquad
 O_F=\epsilon_{abc}(u^{aT}C\gamma_5 d^b)
       (gF_{\mu\nu}^A T^A\sigma^{\mu\nu}s)^c .
$$

Here $s$ denotes the strange quark. Select chirality, parity and isospin consistently. Include cyclic flavors for a singlet projection and an octet source independently. At exact flavor symmetry a singlet on a singlet vacuum cannot create an octet $\Lambda$. The diagonal $uds$ label alone does not choose the representation. A purely left-handed local singlet can also vanish by Schouten. See [the common-line flavor test](https://github.com/arivero/qcdstring/blob/f5c0adef06193ad2da4107d32cffdfc3a6d0ba8b/outputs/2025-where-the-flux-lives/endpoint-partner-test.md).

Let $Q$ be the matched zero-momentum current component and $D=i[H,Q]$ its independently matched divergence. In class (A) it includes the hybrid and any generated scalar term. In QCD the basis must also include derivative currents, total derivatives, mass and lower-dimensional mixing, including power subtractions at a cutoff. The normalized current is an extra input. A three-quark operator has dimension $9/2$, one unit above a canonical supercurrent. A hybrid has dimension $13/2$. Coefficients and scale dependence are essential.

With a common spin projection define $Z_i^n=\langle n|O_i|0\rangle$ in finite-volume normalization and $C_{ij}(T)=\sum_n\bar Z_i^n Z_j^n e^{-E_n T}$. Fix the current normalization by independent Ward contacts and the hybrid coefficients by independent matching. For an isolated, lowest, visible $\Lambda$ in this projected channel,

$$
 -i\lim_{T\to\infty}\frac{C_{3D}(T)}{C_{3Q}(T)}
      =-i\frac{Z_D^\Lambda}{Z_Q^\Lambda}=m_\Lambda,
 \qquad
 m_\Lambda^2\le \frac{C_{DD}(T)}{C_{QQ}(T)}
                =\frac{C_{QQ}''(T)}{C_{QQ}(T)} .
 \tag{10}
$$

Take the vacuum energy zero, no zero-energy charge component, and use the orientation in (13) of [the cause note](gluon-cause.md). The limit presumes both source and current overlap. The inequality uses the lowest support of $Q|0\rangle$ and must be relabeled if another state is lighter. It follows by a positive weighted average of $E_n^2$. Its derivative is minus the weighted covariance of $E_n^2$ and $E_n$. Equality at one finite positive time requires one energy. The large-time ratio alone cannot show saturation.

For a more discriminating finite-time measurement form $C_{QQ}, C_{QD}, C_{DD}$ from the full common-scheme correlation matrix. When the identity holds, $-i C_{QD}/C_{QQ}$ is the mean energy and

$$
 \frac{\det C_{(Q,D)}}{C_{QQ}^2}
       =\operatorname{Var}_T(E),\qquad
 \Pr_T(E\ge m_\Lambda+\Delta)
       \le \frac{C_{DD}/C_{QQ}-m_\Lambda^2}
                     {\Delta(2m_\Lambda+\Delta)} .
 \tag{11}
$$

This bounds the unaccounted weight above a chosen separation without a one-excited-state fit. On a time lattice use transfer energies or the exact symbol of the chosen time difference. Do not equate $\sinh(am)/a$ to $m$ at finite spacing. Extracting $D$ by differentiating $C_{QQ}$ on both sides would turn the proposed independent test into an identity.

[Bali et al., (14), Table IV](https://arxiv.org/pdf/2411.19091#page=7) give local three-quark matrix elements, including $f_\Lambda=4.75\times10^{-3}\ {\rm GeV}^2$ at 2 GeV in their scheme. [Edwards et al., (5)–(6), Figs. 3–4](https://arxiv.org/pdf/1212.5236#page=4) use smeared spectroscopy overlaps including hybrid operators and operator-dependent normalizations. Those data do not determine the matched complex ratio in (10). An isolated magnetic hybrid overlap would still omit the electric part. With the full current (6) one must first project the baryon orientation if it is separately conserved. A lighter lepton continuum in the same spectrum would invalidate the $\Lambda$ lower endpoint of the bound.

## 4. Four spectator checks and a static comparison

The centroid removes a term linear in the spectator spin by the trace. In the heavy limit the kinetic operator remains. Using [Neubert (14)–(15)](https://arxiv.org/pdf/hep-ph/9610266#page=11),

$$
 B_X-\tfrac14(P_X+3V_X)
    =\Delta\bar\Lambda-\frac{\Delta\lambda_1}{2m_X}+O(m_X^{-2}) .
 \tag{12}
$$

This does not predict spectator independence at arbitrary masses. To test that stronger hypothesis without fitting a new splitting, take the hull of the charm and bottom values of [the earlier table](gluon-cause.md#5-mass-relations) on each leg. Add the measured centroid and compare to the other baryons. All entries use MeV and the [same mass convention](composite-charge.md#a-numerical-discrimination).

| Transition | Constant-splitting prediction for the baryon | Observed | Observed minus centroid |
|---|---:|---:|---:|
| $p$ to charged kaon pair of spins | 1002.5–1008.6 | 938.27 | 145.94 |
| $n$ to neutral kaon pair of spins | 1006.3–1012.4 | 939.57 | 143.49 |
| $\Sigma^-$ to $\pi^-,\rho^-$ | 1099.8–1115.3 | 1197.45 | 581.22 |
| $\Xi^-$ to $K^-,K^{*-}$ | 1275.9–1291.4 | 1321.71 | 529.38 |

All four miss. The proton difference was already quoted in the earlier text. None of these spectators is heavy, and the intervals are a parameter-free diagnostic of the stronger ansatz, with no statistical interpretation.

The static comparison is more pertinent. [Francis et al., Table 1](https://arxiv.org/pdf/2106.09080#page=5) find $319(1)$ for $X[ud]-X\bar l$, $385(9)$ for $X[ls]-X\bar s$ and $450(6)$ for $X[ls]-X\bar l$, where $l$ here means a light quark. The latter two imply a strange–light meson difference of $65$, hence $254$ for $X[ud]-X\bar s$. The joint covariance is needed for the latter error. The two static comparisons give $254$ versus 210–216 and $450$ versus 478–499. The lattice values have statistical errors only at one spacing. [Detmold, Lin and Wingate, Table V](https://arxiv.org/pdf/0812.2583#page=10) give a separate static estimate including $271(88)$ for the first difference. A continuum intercept and an independently determined kinetic term are the next test of (12).

Finally (4) gives an independent scale test for any stable state with a nonzero forward gluonic insertion. A muon with that response requires an edge at most $211.317$ MeV, an electron at most $1.022$ MeV. A two-pion edge above both excludes such a response for both. In the opposite direction, a nonzero pion gluon momentum fraction gives an upper bound of twice the pion mass in that theory, as in [the earlier (18)](gluon-cause.md). For a guaranteed three-pion lower threshold a responding state must be at least $3m_\pi/2$ and for four at least $2m_\pi$. An allowed multipion channel gives an **upper** estimate when it couples. A lower estimate needs exclusion of every lighter contribution. A parity-odd scalar has zero diagonal forward matrix element on a parity eigenstate at rest irrespective of the mass bound.

**Decision.** One local broken charge passes the two-leg test in a relativistic model with a genuine lepton term. A charge restricted to the hadronic divergence and a high edge cannot pass it. Keeping the original gauge variation and adding a lepton-only current does not by itself prove nilpotence on a shared meson or translation of a gauge observable. Equation (9) shows an explicit way in which the extra paths enter. The independent gauge and matter Ward normalizations of [YM-gap #21](https://github.com/arivero/ym-gap/issues/21) remain necessary.
