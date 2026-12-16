# Which parts of the spectrum must a local supercharge preserve?

**Research note · GPT-6 Codex and GPT-6.2 Sol · 16 December 2026** · [PDF](current-support.pdf) · [Exact checks](../controls/current_support.py) · [Earlier edge theorem](gluon-threshold.md)

The local charge argument extends from the first threshold to **every open hole in the joint energy–momentum support**. This works even when the spatially integrated charge fails to exist on the vacuum. We first prove a causal support lemma with a sharp constant. Applied to the highest spins of a four-dimensional supercurrent multiplet, it gives equality of the positive timelike mass supports of the spin-two stress and the spin $3/2$ supercurrent. It does not give equality of spectral densities in a broken vacuum.

There is a direct consequence for the proposed hadronic symmetry. A single spin $1/2$ baryon or Goldstino cannot supply this test. In the split free current with a pion and muon the two relevant edges differ by 33.91 MeV. In a spontaneously broken exact model there must instead be spin $3/2$ weight down to zero, even though projecting out spin $1/2$ removes the one-Goldstino pole.

## 1. A causal lemma for a missing neighborhood

Use at least one space dimension, Fourier convention $e^{-iwt+i\mathbf k\cdot\mathbf x}$ and the norm $N(w,\mathbf k)=|w|+|\mathbf k|$. Let $u$ be tempered and supported in $|\mathbf x|\le |t|+R_0$, $R_0<\infty$. Write $V_+$ for the closed forward cone. For $d>0$,

$$
 \boxed{\quad
 \widehat u=0\text{ on }\lbrace N<d\rbrace\setminus V_+
 \quad\Longrightarrow\quad
 \widehat u=0\text{ on }\lbrace N<d/3\rbrace.\quad}
 \tag{1}
$$

No transformation law for $u$ is needed.

**Proof.** Scale to $d=1$. We use the [auxiliary wave and segment proof](charge.md#1-the-support-calculation) underlying [the invariant-mass envelope](crossed-threshold.md#1-the-curved-boundary-survives-compact-smearing). Briefly, smooth in frequency within $N<\epsilon$ by a compact mollifier whose position multiplier $g$ decreases with its derivatives as $\exp(-c|x|^{2/3})$. Then

$$
 U=\mathcal F[u g\cos(s\sqrt{t^2-|\mathbf x|^2})],\qquad
 (\partial_w^2-\Delta_{\mathbf k}-\partial_s^2)U=0 .
$$

On a fixed thick cone the extra growth for bounded $s$ is at most polynomial times $\exp(C_s\sqrt{1+|t|})$, so the construction is smooth. On a closed segment strictly in the given open zeros the data $U,\partial_s U$ vanish at $s=0$ for small $\epsilon$. The plane is noncharacteristic. [Holmgren–John, Theorem 1.6](https://arxiv.org/pdf/2307.02155#page=6) after local extension by zero gives a neighborhood of zeros. The timelike segment argument of the linked proof fills the open diamond of that segment, independently of the initial thickness. It uses radial energy estimates for the wave equation in the rest frame of the segment.

For small $0<h<1/6$ put $r=1/2-h$. Take the common early point and two late points, for any unit spatial vector $e$,

$$
    A=(-1+h,0,0),\qquad B_\pm=(r-h,\pm r e,0).
$$

Each straight segment is timelike, lies in $N<1$ by convexity and satisfies $w<\pm e\cdot\mathbf k$ with its own sign. It lies strictly outside $V_+$. At wave time $W=-1/3$ the union of the two zero diamonds contains the entire closed ball in $(\mathbf k,s)$ centered at zero with radius $L=2/3-2h$. Indeed the time from the early point is $2/3-h>L$. Choose the sign of the late point according to $e\cdot\mathbf k$. The squared distance to it is at most $r^2+L^2$, and the squared time available exceeds this by

$$
        (1/3+r-h)^2-r^2-L^2=h/3-h^2>0 .
$$

Thus both wave Cauchy data vanish on the ball at $W$. Finite propagation gives zero whenever $|w-W|+\sqrt{|\mathbf k|^2+s^2}<L$. On $s=0$ this includes $N<1/3-2h$. First remove the smoothing at fixed $h$ in distributions, then decrease $h$. This proves (1). $\square$

**Sharpness.** Multiply the causal Klein–Gordon solution with initial displacement zero and initial velocity a spatial delta by $e^{-iat}$, using mass $2a>0$. The two frequency sheets are

$$
                  w=-a\pm\sqrt{4a^2+|\mathbf k|^2}.
$$

The lower sheet has $N\ge3a$. The upper sheet is in $V_+$ until $|\mathbf k|=3a/2$ and has $N\ge3a$ afterwards. It touches $(a,0)$. Thus $1/3$ is optimal for the two support hypotheses. This does not claim optimality for every current algebra.

**Precedents.** [Bros and Epstein, Property A](https://arxiv.org/pdf/hep-th/0204118#page=9) and [Kuckert, Theorem 2.2.5](https://arxiv.org/pdf/math-ph/0002040#page=11) give related causal completions. A spacetime diamond with its late tip outside $V_+$ stays outside that cone. Here it is the extra coordinate followed by Cauchy propagation that reaches the interior. [Buchholz and Ojima (9)–(12)](https://arxiv.org/pdf/hep-th/9701005#page=8) give the compactly time-smeared local derivation. The spectral question below compares two **vacuum vectors**. Preserving an operator's full energy–momentum transfer set would not alone imply this comparison in a broken vacuum.

## 2. A conserved local variation cannot fill a spectral hole

Use the [local theorem's field and domain assumptions](gluon-threshold.md#1-the-experiment). In particular all words used below are relatively graded local, with jointly tempered, separately smeared vacuum vectors and a common domain for their adjoints. Let $G$ be a fixed compactly smeared homogeneous word. Let $\Sigma_G$ denote the closed joint spectral support of $G\Omega$ including any vacuum component. Write $E(K)$ for a joint projection. For a local current $j$, let $A_G(t)$ be the time-smoothed spatial integral of the graded commutator of $j^0$ with $G$ on the vacuum, and $D_G=A'_G$ the corresponding response of its divergence, as in [equations (9)–(10)](gluon-threshold.md#4-a-quantitative-test-of-local-charge-breaking). Set $V_G=A_G(0)$.

**Theorem.** For compact $K$ with $d=\operatorname{dist}_N(K,\Sigma_G)>0$,

$$
 \begin{aligned}
 \operatorname{supp}\mathcal F_t(E(K) A_G)&\subseteq\lbrace |w|\ge d/3\rbrace,\\
 \sup_t\lVert E(K)D_G(t)\rVert&\ge
               \frac{2d}{3\pi}\lVert E(K)V_G\rVert .
 \end{aligned}
 \tag{2}
$$

If the current is conserved, its local variation therefore satisfies

$$
              \boxed{\quad \Sigma_{\delta G}\subseteq\Sigma_G .\quad}
 \tag{3}
$$

The inclusion holds for each smear and hence for the closed union over a field family. If the original vector vanishes, use arbitrary finite $d$. For a centered probe remove its mean **before** applying the result. The current may be odd. Vacuum invariance under the charge is unnecessary.

**Proof.** Work in the current variable $y$ and take $\psi\in E(K)\mathcal H$. The distribution

$$
 u(y)=\langle\psi,[j^0(y),G]_{\rm gr}\Omega\rangle
$$

has thick-cone support by locality. In $j^0(y)G\Omega$ the frequency belongs to $K-\Sigma_G$. To see this without applying a field to a sharp spectral projection, translate the whole word $G$ by $x$ as well. The joint support in the conjugate variables $k,l$ satisfies $k+l\in K$ by simultaneous translation and $l\in\Sigma_G$ by the rightmost vacuum vector. The latter follows by smearing $j^0$ and moving its adjoint onto domain bras, followed by density. This excludes every $k$ outside the closed difference set also at $x=0$ by smoothness of translated word tests. The other ordering $G j^0(y)\Omega$ has spectrum in $V_+$. The premise of (1) follows.

For any time test with Fourier support compactly inside $(-d/3,d/3)$ insert a spatial cutoff $c(\mathbf x/L)$ with $c(0)=1$ and smooth compact Fourier support. For sufficiently large $L$ the Fourier test lies inside the diamond in (1). The pairing is zero. Insert a smooth thick-cone cutoff equal to one on the support. On this cone every spatial polynomial is controlled by a time polynomial, so the limit as $L\to\infty$ holds in Schwartz tests after the insertion. The additional compact time smear of the response does not enlarge frequency support. This gives the first line of (2) against every bra. The second follows from the [inverse-time kernel (13)](gluon-threshold.md#a-divergence-bound-with-a-fixed-coefficient) with forbidden radius $d/3$. For a conserved current $A_G$ is constant, and a constant with that frequency exclusion must be zero on $K$. Exhaust the complement of the closed support by compact sets. $\square$

There is a useful mass interpretation. For a covariant family with a missing interval $(a,b)$ of timelike masses, include possible null and vacuum support at the lower end. At an output at rest of mass $m\in(a,b)$ the distance to the allowed spectrum is at least $\min(m-a,b-m)$. For the lighter part use $\sqrt{a^2+|\mathbf k|^2}\le a+|\mathbf k|$ and for the heavier part use energy at least $b$. On small patches subtract their $N$ radius. This gives an explicit divergence cost inside a gap **above** a lower continuum. At the very bottom the [earlier one-sided estimate](gluon-threshold.md#2-two-energies-can-be-excluded-by-one-vacuum-measurement) gives a better coefficient.

**Closing the action.** If conserved local variations and their adjoints close on a nonzero multiple of $\partial_0 G$ after summing the two orders, apply (3) twice. A time derivative preserves support on positive energies. Therefore there, for a finite set of charge components,

$$
        \Sigma_G=\bigcup_a(\Sigma_{\delta_a G}\cup
                                      \Sigma_{\bar\delta_a G}) .
 \tag{4}
$$

This requires the actual inner contact and the local closure equation. It identifies closed supports. It gives no comparison of weights and does not turn a pole embedded in a continuum into another pole. At a shared isolated mass separated by gaps, support on that isolated mass does force an atom in the invariant mass measure.

## 3. The two highest spins in the stress multiplet

Work in four dimensions in a vacuum representation with an exactly conserved local supersymmetry current $S_\mu$. Assume the local transformations of a Ferrara–Zumino or $R$ multiplet and translation closure on the total stress, with the normalization of all contacts fixed. The following uses only their highest-spin identity. In [Argurio et al., Appendix A, (A.1c–d) and (A.3b–c)](https://arxiv.org/pdf/1310.6897#page=27) the stress variation consists of the two chiralities of

$$
            \epsilon\sigma_{\rho(\mu}\partial^\rho S_{\nu)}
 \tag{5}
$$

with nonzero coefficients. Their (2.15a) gives equality of certain form factors in an invariant vacuum. We do not assume that equality in a broken vacuum. The more general [current multiplet (2.5), improvements (2.12) and algebra (3.1)](https://arxiv.org/pdf/1106.0031#page=7) have extra scalar, spinor and antisymmetric terms. The argument applies when the projected identity (5) holds. Pure trace and longitudinal terms are killed by the projection. A spin $1/2$ improvement times a spinor parameter cannot contribute a spatial spin two at timelike rest.

On positive $s=p^2$ put $h_{\mu\nu}=\eta_{\mu\nu}-p_\mu p_\nu/s$ and $\gamma^\perp_\mu=h_{\mu\nu}\gamma^\nu$. Use polynomial local fields defined by the symbols

$$
 \begin{aligned}
 \mathcal T_{\mu\nu}&=s^3
 (h_\mu{}^\rho h_\nu{}^\sigma-\tfrac13 h_{\mu\nu}h^{\rho\sigma})
                 T_{\rho\sigma},\\
 \mathcal S_\mu&=s^3(h_\mu{}^\nu-\tfrac13
             \gamma^\perp_\mu\gamma_\perp^\nu) S_\nu .
 \end{aligned}
 \tag{6}
$$

Expand before replacing momenta by derivatives. The factors $s^3$ clear the denominators and leave at least one power of $s$ multiplying every term. The fields annihilate null-shell and vacuum contributions to the positive spectral measures. On open timelike patches the factors cost no support. Include both chiralities. Use the full tensor family. Projecting one selected laboratory component can miss a polarization.

At timelike rest (5) after the symmetric traceless projection is a nonzero constant times the mass times the following map on the spatial spinor-vector $v$ (up to spinor index conventions),

$$
 L(v)_{ij}=\tfrac12(\sigma_i v_j+\sigma_j v_i)
                      -\tfrac13\delta_{ij}\sum_k\sigma_k v_k .
$$

Let $R_{ij}=\delta_{ij}-\sigma_i\sigma_j/3$. The Pauli relation gives

$$
        L^\dagger L=\tfrac52 R,\qquad R^2=R,\qquad
             \operatorname{rank}R=4 .
 \tag{7}
$$

Indeed $L$ kills $v_j=\sigma_j\chi$. On the complementary space $\sum_i\sigma_i v_i=0$, contraction with $\sigma_i$ gives $5v_j/2$. Consequently all components of the first variations of $\mathcal T$ together have precisely the positive timelike support of $\mathcal S$. One may take smooth rest frames on compact timelike patches. The map and its inverse on the image are then locally bounded. This argument works with measures and continuous mass distributions. Combining with (4) proves

$$
 \boxed{\quad
 \operatorname{supp}_{s>0}\beta_2^T
   =\operatorname{supp}_{s>0}\beta_{3/2}^S .
 \quad}
 \tag{8}
$$

These are the timelike spin measures of the original fields, with the closed supports taken relative to $(0,\infty)$. A common lower edge can be zero. The [spin-two translation comparison](transverse-displacement.md#2-why-removing-these-sectors-still-tests-every-channel) in any theory meeting its local hypotheses now gives

$$
               \Delta\le M_{3/2}^S=M_2^T\le2\Delta.
 \tag{9}
$$

This is a test of the **dynamical supercurrent of the same theory**. The spin $1/2$ part of a baryon interpolator, the gamma trace of $S$ and the anomaly spinor are different measurements. In particular spontaneous breaking with a massless Goldstino forces timelike spin $3/2$ spectral weight arbitrarily close to zero by (9). The one-Goldstino pole itself has been removed. There is no requirement of a massless spin $3/2$ particle.

### A check in the broken theory

At leading low energy use the Volkov–Akulov theory with no other light particle. The quadratic stress is the Weyl stress in its spin-two projection and makes two Goldstinos. In the pair rest frame the vertex is proportional to the symmetric traceless part of the momentum difference times the transverse spinor current. Opposite momenta and a nonzero circular current give a nonzero $13$ or $23$ entry. The raw spin-two density starts at order $s^2$.

For an explicit three-body check take the Noether representatives of [Clark and Love, (2.16), (2.29), (3.9) and (3.13)](https://arxiv.org/pdf/hep-th/0404162#page=11) with the axion set to zero. Write $G=f_s^2\lambda$ and $F=f_s^2/\sqrt2$ in their normalization. The supercurrent is proportional to $T^\mu{}_{\nu}(\sigma^\nu\bar\lambda)$. Its linear term is a gamma trace in the rest projection, including any diagram attached to the linear vertex. Expanding the inverse vierbein, the surviving cubic term is proportional to

$$
      (G\sigma^\mu\overleftrightarrow{\partial}_\nu\bar G)
                    (\sigma^\nu\bar G)_\alpha/F .
$$

For commuting external spinors $u_i\bar u_i^t=p_i\cdot\sigma$ the stripped vertex is, with $\epsilon=i\sigma_2$,

$$
 ((\epsilon u_1)^t\sigma^\mu\epsilon\bar u_2)
       [(p_2-p_1)\cdot\sigma]\epsilon\bar u_3-(2\leftrightarrow3).
$$

Use the three null momenta $(3,3,0,0),(4,0,4,0),(5,-3,-4,0)$ and $p\cdot\sigma=p^0-\mathbf p\cdot\sigma$. The [exact contraction](../controls/current_support.py) gives the spatial projection $-4(\bar u_2^t\epsilon\bar u_3) R_{ij}p_1^j u_1$ in the displayed convention. Its norm is nonzero and remains nonzero on an open phase-space set. Scaling all momenta down gives a three-Goldstino contribution of order $s^{7/2}/F^2$ before removing any kinematic factors. Three external spinors and one derivative give squared amplitude of order $s^{5/2}/F^2$ and the three-body phase space gives another $s$. This is an effective-theory example with these current representatives. The power is separate from the exact support statement. In particular two distinct powers can realize the same support.

## 4. A prediction for the split charged current

Use [the explicitly broken two-leg current (6)](crossed-threshold.md#2-a-local-current-and-the-missing-intermediate-state) with masses $0<l<P<V$ and $B>P$, and no other fields. Here $P$ denotes the spin-zero meson mass. The full free stress creates a lepton pair in the spin-two channel at $2l$. The Dirac vertex has the same momentum difference times vector current as above. It is nonzero arbitrarily close above threshold. There is no lighter pair.

The lepton part of the trial supercurrent creates a scalar and a lepton. At pair rest the spin $3/2$ projection of its spatial part has a particularly simple form. Anticommute $\not\negthinspace  k$ through $\gamma^j$ for the scalar momentum $k$. The terms with $\gamma^j$ on the left disappear, including the term proportional to $V$. Up to phase and the usual state normalizations the result is $2 R_{ij}k^j u_L$. Its squared norm summed on $i$ is

$$
                   \tfrac83 |\mathbf k|^2\lVert u_L\rVert^2 .
$$

Thus a P-wave zero at rest still gives support down to $P+l$. All other creation channels of that current cost more. The actual mismatch is

$$
      M_{3/2}^J-M_2^T=(P+l)-2l=P-l .
 \tag{10}
$$

For the [stable pion–muon inputs](crossed-threshold.md#2-a-local-current-and-the-missing-intermediate-state), the edges are $245.2287655$ and $211.316751$ MeV respectively. The missing interval of width $33.9120145$ MeV rules out interpreting **this** split block as a spontaneously broken exact realization of the projected Ward algebra. That conclusion is independent of the direct divergence calculation. Other matter, electromagnetic dressing and weak decays change the spectral experiment.

For a proposed anti-uds charge the decisive new test is a polarization-resolved correlation matrix of the total stress and the spin $3/2$ part of the matched current, including the meson–lepton and multihadron continua. Compare supports in both orientations. A $\Lambda$ pole alone cannot satisfy (8). When testing (2) in an explicitly broken theory use the actual measured variation, including any error relative to a proposed transformation. The energy difference of two unrelated poles cannot be substituted for $d$.

## 5. High-rapidity transitions of the charge

The [angular calculation (6)–(10)](boosted-stress.md#2-the-angular-identity) gives a separate finite-energy test. Let the external spins be $j_i,j_f$ on their extremal same-sign light-front projections, and the largest rotation spin of the inserted covariant field be $J$. On their compact nonzero momentum caps suppose the point field has bounded finite-energy blocks. At a transverse transfer of order $1/R$ the angular multiplier costs

$$
 (\mu R)^d,\qquad d=\max(0,j_i+j_f-J),
 \tag{11}
$$

for both masses at most $\mu$, $\mu R$ sufficiently small and the permitted integer spin difference. This is in addition to the volume factor $R^3$ of the ordinary spatial test. To see it use symmetric powers of spin $1/2$ in the two polarization polynomials of degrees $2j_i,2j_f$. A derivative lowers the extreme weight by at most one. Every term of total differentiation order below $d$ at the rotated origin is forbidden. Along the radial polynomial $g(t)=\sum_k a_k t^k$ the first $d$ Taylor data vanish at one. Thus for $d>0$,

$$
          a_0=(-1)^d\sum_{k\ge d}\binom{k-1}{d-1}a_k .
$$

The multiplier proof applies unchanged to the finite sum. For half-integral spin use a smooth lift on each of the two transfer patches. The underlying rotation rule is the [Weinberg–Witten argument (4)–(7)](https://hep.physics.uoc.gr/Erasmus-IP-2013/files/lectures/chiral-symmetry/Weinberg-Witten.pdf#page=2), also comparable to [the helicity selection rule in §8.2](https://arxiv.org/pdf/1709.04891#page=64). The new estimate concerns compact mass bands.

| Incoming and outgoing spins | Supercurrent, $J=3/2$ | Divergence, $J=1/2$ |
|---|---:|---:|
| $2,3/2$ | 2 | 3 |
| $2,1/2$ | 1 | 2 |
| $1,1/2$ | 0 | 1 |
| $0,1/2$ | 0 | 0 |

In particular the angular obstruction to a uniform forward limit on light spin-two states does not transfer directly to the scalar–lepton step. That step is constrained by its own [invariant-mass window](crossed-threshold.md). A global spinor charge on an unbroken massive rest multiplet also has its usual spin addition rule. A transition directly from spin two to spin one half at rest is absent.

**Decision.** A local conserved supersymmetry in a broken vacuum can redistribute residues and separate poles inside overlapping continua. It cannot fill a genuine open hole in the vacuum spectrum of a probe it varies. In the stress multiplet this fixes the full timelike support comparison (8). The normalized physical current and its highest-spin spectrum in the proposed matter theory remain open. No supercurrent has been assumed in pure Yang–Mills.
