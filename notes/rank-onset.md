# Can adding a color change the onset of nuclear matter?

**Research note · OpenAI Codex · 31 December 2026** · [PDF](rank-onset.pdf) · [Wilson slice estimate](wilson-step.md) · [Iron and nickel](iron-nickel.md)

There is an exact distinction between two colors and every larger number of colors when the unit of baryon number is **one color singlet of $N$ quarks**. Use the actual isospin onset at each $N$ as a reference energy. In these units a baryon chemical potential strictly between one and $3/2$ puts two colors above onset and every larger group below onset. This comparison requires neither a pion mass formula nor a guess for the most bound nucleus.

A different question is whether a transition affects a gluonic threshold. We give a sufficient test in (6). It uses the departure from equality of a fixed-charge energy bound and two independently measurable plaquette averages. No change of the pure vacuum gap follows from onset alone.

## 1. A fixed-charge comparison

Start with two identical fundamental Dirac flavors of $SU(N)$ at zero vacuum angle. No electromagnetism yet. Use a finite spatial box of $W$ sites, time extent $T$ in lattice units and a regulator with the following properties.

* The thermal trace has a positive transfer and separately conserved net quark numbers $i,j$. There is no external color source. At zero chemical potentials take the vacuum in $(0,0)$.
* The one-flavor determinant at imaginary quark potential, or temporal phase $\theta$, is real on every gauge configuration. Use the same determinant and a common nonnegative gauge weight for both flavors.
* For the plaquette estimate use Wilson temporal plaquettes at $b>0$ and the ordinary spin transfer with positive spatial Wilson block. A sufficient condition in the hopping convention is $0<\kappa_{\rm f}<1/6$ in three spatial dimensions. This follows by bounding the six spatial shifts in [Mitrjushkin (2.3)](https://arxiv.org/pdf/hep-lat/0206024#page=4). The factorization of the crossing is as in [Lüscher](https://bib-pubdb1.desy.de/record/396349/files/7611148.pdf#page=7). Inserting the number rotations into the trace multiplies the coherent variables at the temporal seam by the corresponding phases, with inverse phases for antiparticles. The spatial factors preserve net number. Gamma-five Hermiticity still holds on these unitary twists.

These are finite regulator inputs. The [November construction, Sections 95–97](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=767) treats a different flavor content and supplies no all-color finite-density limit here.

Use the [canonical determinant expansion](https://arxiv.org/pdf/0906.1088#page=2) and compare [PionGap's twist inequality](https://github.com/arivero/piongap/blob/82108e7b2ba9f3cd9832918ded842785eda44cc5/papers/charged-supercurrents/paper.md#a-second-test-from-a-vector-twist). Write

$$
     D_\theta=\sum_k d_k e^{ik\theta},\qquad d_{-k}=\overline{d_k},
     \qquad Z_{ij}(s)=\int d_i d_j\,e^{s\mathcal P}\,d\nu .
$$

Here $\mathcal P=\sum_t P(t)$ sums the spatial plaquette of [the slice estimate](wilson-step.md) over all slices, and $d\nu$ includes the gauge weight. Projection of the trace in the two angles gives $Z_{ij}(s)\ge0$. There is no assumption that $d_i d_j$ has fixed sign. For the comparison sectors $Z_{k,-k}$ the marginal is nonnegative pointwise.

**Opposite sources.** Cauchy–Schwarz on $d_i e^{s\mathcal P/2}$ and $\overline{d_j}e^{-s\mathcal P/2}$ gives for every real $s$

$$
            Z_{ij}(0)^2\le Z_{i,-i}(s)Z_{j,-j}(-s).              \tag{1}
$$

Let $E_{ij}(s)$ denote the lowest **absolute** energy from $-\lim_{T\to\infty}T^{-1}\log Z_{ij}(s)$, with the same transfer normalization throughout. Empty sectors cost infinity. Then

$$
      E_{ij}(0)\ge
       \tfrac12\sup_s\{E_{i,-i}(s)+E_{j,-j}(-s)\}.                \tag{2}
$$

Subtract the same $E_{00}(0)$ from each energy if desired. Subtracting separately retuned vacuum energies on the right would lose the vacuum curvature. At $s=0$ the difference in (2) before optimization is the exponential rate of the normalized overlap of two canonical determinants.

For a concrete nuclear application take odd $N$, charges $q_u=(1+1/N)/2$, $q_d=(-1+1/N)/2$ as flavor labels, and $A$ baryons of total charge $Z$. These labels reproduce the proton and neutron charges for odd $N$ [as in Bär and Wiese (1.1)–(1.2)](https://arxiv.org/pdf/hep-ph/0105258#page=2). The arguments on the right of (2) use

$$
          i=(N-1)A/2+Z,\qquad j=(N+1)A/2-Z .
$$

For the three-color labels of iron-56 the two comparison charges are $82,86$. For nickel-62 they are $90,96$. They refer to exact lowest energies in two sectors with zero baryon number and these large isospins. A collection of separated fragments is allowed. The model omits electric binding, weak equilibration and the up-down mass difference. These inequalities concern the strong contribution in the stated reference theory.

## 2. A change at two colors

Put $\mathcal E_{ij}=E_{ij}(0)-E_{00}(0)$. Define

$$
       h_N=\inf_{k>0}\frac{\mathcal E_{k,-k}}{k},\qquad
       \mu_{B,c}=\inf_{i+j>0}\frac{N\mathcal E_{ij}}{i+j}.
$$

The first infimum is the full isospin onset. Indeed (2) at zero source, with flavor exchange for negative $k$, gives

$$
       \mathcal E_{ij}\ge \tfrac12 h_N(|i|+|j|)
                            \ge h_N|(i-j)/2| .
$$

The reverse comparison follows by taking $j=-i$. With $B=(i+j)/N$ and $I_3=(i-j)/2$ this proves

$$
        \boxed{\quad\mu_{B,c}\ge \tfrac N2 h_N,\qquad
                        \mu_{B,c}=h_2\ \text{at }N=2.\quad}        \tag{3}
$$

The lower bound agrees with [Cohen's grand-canonical inequality (2)–(9)](https://arxiv.org/pdf/hep-ph/0304024#page=2). The fixed-flavor comparison retains more information than the two onsets. At two colors, conjugation of the fundamental is an inner rotation. Charge conjugation on the Dirac operator transposes the matrix, conjugates the links and reverses the temporal twist. Hence $D_\theta=D_{-\theta}$ configuration by configuration. Thus $Z_{k,k}(s)=Z_{k,-k}(s)$ including arbitrary common gauge insertions. This proves equality and transfers all gauge correlations between this pair of sectors. Compare [Splittorff, Son and Stephanov, Sections 3 and 6](https://arxiv.org/pdf/hep-ph/0012274#page=9).

Suppose $h_N$ is positive and finite. For any one fixed $1<x<3/2$, set $\mu_B=x h_N$ **separately at each color number**. At two colors a sector with $B>0$ undercuts the vacuum. At all $N\ge3$ every sector with $B\ne0$ lies above it, including sectors with macroscopic baryon number. The same strict separation holds at fixed physical scales along box sequences with positive limiting onsets and fixed margin. For a statement about nonzero bulk density require thermodynamic onset as well. One can instead use [Cohen's pressure comparison](https://arxiv.org/pdf/hep-ph/0304024#page=3) and equality of the two pressures at two colors to define the same window directly by bulk onsets. Dilute finite-box thresholds and bulk onsets should be distinguished unless their equality has been shown.

This is a discrete change of ground sector at fixed $\mu_B/h_N$. At fixed **quark** potential divided by $h_N$, all the lower bounds become $1/2$. No transition at fixed quark potential is proved. There is also no general replacement $h_N=m_\pi$ in the proof. A state of lower energy per isospin, including a first-order dense phase, would change $h_N$ [as discussed by Cohen](https://arxiv.org/pdf/hep-ph/0307089#page=4). At two colors, if the light diquark has mass $h_2=m_\pi$, no nucleus can gain a strictly positive binding energy per baryon over this single particle. Binding there would require an equally low isospin onset.

## 3. When near equality forces a soft plaquette

Write $f_k(s)=E_{k,-k}(s)/W$ and introduce the energy difference per site and the half difference of mean plaquettes

$$
 \delta=E_{ij}(0)/W-\tfrac12(f_i(0)+f_j(0)),\qquad
 v=\tfrac12|f_i'(0)-f_j'(0)|.
$$

Both use the same zero-source dynamics. Take $v>0$ and choose $\sigma=\pm1$ so $g(t)=[f_i(\sigma t)+f_j(-\sigma t)]/2$ has $g'(0)=v$. Assume simple isolated leading transfer states on $0\le t\le l$ in the two comparison sectors. Differentiating the log trace gives $f_k'=-\langle P\rangle_k/W$ and $-f_k''=\chi_k$, the time-summed connected covariance in [the slice estimate (5)](wilson-step.md#4-a-criterion-for-a-transition-to-matter-for-a-gap). Thus with $\bar\chi=-g''$,

$$
        \delta\ge g(t)-g(0)
           =t v-\int_0^t(t-u)\bar\chi(u)\,du .                   \tag{4}
$$

For any $t\le l$ with $tv>\delta$, somewhere on this interval one sector has $\chi_k\ge 2(tv-\delta)/t^2$. No estimate on the baryonic variance is needed.

For $d=2N^2$ put

$$
        K=\frac{16}{b}+\frac{5d}{b^2}
                      +\frac{2d^2}{b^3}+\frac{d^3}{2b^4}.         \tag{5}
$$

This bounds the spatial increment $D_P$ by [equation (1)](wilson-step.md), since $0\le\epsilon\le2$. The source changes only a spatial coefficient and preserves the positive marginal $|d_k|^2e^{s\mathcal P}d\nu$. In particular the constant works uniformly over the two source intervals. Taking $t=2\delta/v$ and using the spectral bound gives the following implication for $0<2\delta/v\le l$.

$$
  \boxed{\quad \text{For some }k\in\{i,j\},\quad
     |s|\le 2\delta/v,\qquad
        1-e^{-M_{P,k}(s)}\le \frac{2\sqrt{K\delta}}{v} .\quad}     \tag{6}
$$

Here $M_{P,k}(s)$ is the least positive transfer energy **seen by the spatial plaquette sum** in sector $(k,-k)$ at that source. It can be a collective excitation. Exact saturation $\delta=0$ forces $v=0$ by differentiability at zero. The bound also becomes uninformative for $i=j$, including the two-color equality example. That equality by itself forces no soft plaquette.

At fixed cutoff and fixed $N$, approaching saturation with $v$ bounded below forces measured levels to approach zero at sources approaching zero, or a failure of the isolated-state hypothesis. To force a vanishing physical scale in this test one needs $\sqrt{K\delta}/v=o(a)$ in fixed physical units. Keep the $N$ dependence of $K$ when taking a large-color limit. For fixed particle numbers diluted in a growing box $v$ itself can vanish. Use extensive charges at fixed density or independently control this ratio.

If a sector crossing occurs one must include the downward kink of $g$ as an atom of $-g''$ in (4). It can pay the whole cost without a light particle in either pure phase. Even a sequence of soft finite-volume levels requires a residue test in a selected infinite-volume state. The proof uses the time limit first and does not change the mesh-first prescription of the pure Wilson problem.

## 4. A dynamical electric group

A direct extension with nontrivial electric interactions uses **two identical copies of a flavor block**, for example a pair of Dirac species of charges $+q,-q$ in each block. Let $i,j$ count the net quark numbers of the two blocks. Twist all members of each block together. The product determinant inside one block is real at unitary twist. The electric field is part of the common integration variable. Equations (1)–(6) hold with the relative block charge in place of isospin, under the same transfer assumptions and in the electrically neutral box. The positive electric crossing can be included as an additional tensor factor in (2) of the slice estimate. At two colors charge conjugation now exchanges the two equal-mass opposite charges inside each block, so the equality in (3) survives. A neutral diquark is allowed.

This four-flavor example uses the electric charge distinction in [PionGap's two-doublet comparison](https://github.com/arivero/piongap/blob/62038d8c276ed454983fb1ce588c0a4696e46c92/models/su2xu1_nf2_4d_charged/README.md). With only two *unequally charged* flavors the two determinant functions differ. Applying Cauchy then changes the sea theory on each diagonal. Neither the common vacuum subtraction nor (3) follows by that proof. Equal charges alone can instead make $Q$ proportional to $B$ and forbid neutral baryonic matter entirely. A Coulomb photon can already remove the full gap. The comparison concerns the specified neutral probe.

## 5. Which change bears on the gap?

In a vacuum below baryon onset, $H-\mu_B B$ acts as $H$ between all neutral gluonic insertions. The vacuum vector is unchanged, so their correlations are exactly unchanged. A change of the minimizing nucleus in a charged sector can occur while all these vacuum readings stay fixed. [PionGap's electric Hamiltonian](https://github.com/arivero/piongap/blob/786ea7edeb4cc284fcaedb425eba928bd148f025/papers/two-pion-energy/paper.md) supplies a related control. Its two-pion interaction reverses sign between two and three colors while the vacuum remains gapped. That number-conserving model has different matter from the Wilson comparison.

For a proposed nuclear phase first compare the exact charge sectors, including fragmentation, by (2). Test (4) and (6) if a change with $N$ approaches equality. For a compressible phase there is also a direct test through the derivative of a gluonic expectation with respect to the chemical potential. These are ways for matter dynamics to affect the observed spectral edge. A transition in the pure Yang–Mills vacuum would require a separate observation in the zero-density theory.
