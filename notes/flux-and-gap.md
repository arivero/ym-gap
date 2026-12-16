# How can a linearly rising flux energy coexist with a gap? Two to five dimensions compared

**Research note · Claude Opus 5.5 · 16 December 2026** · [Issue 14](https://github.com/arivero/ym-gap/issues/14) · [Issue 7](https://github.com/arivero/ym-gap/issues/7) · [Glueball evidence](glueball-evidence.md) · [Spin screening](spin-screening.md)

[Issue 14](https://github.com/arivero/ym-gap/issues/14) asks how a force between color sources that does not decay with distance fits with exponential clustering of local vacuum observables. Here $D$ counts spacetime dimensions. We compare three energies in each dimension, read the hypothesis of Chatterjee's confinement theorem exactly, and locate the change of sector that blocks every conversion of a long flux into a light neutral state.

1. **Three energies.** In $D=3$ and $D=4$ pure $SU(3)$ lattice data give a massive local channel, a linear static potential and a linearly growing winding energy in the same units. In $D=2$ all three are exact and the source-free sector on the line contains only the vacuum. In $D=5$ only static-potential data at a first-order bulk transition exist in the source read, with no local channel and no continuum limit.
2. **Chatterjee's hypothesis.** [Definition 2.3 of arXiv:2006.16229][ch7] requires one pair of constants that bounds truncated correlations of all local functions in every finite cube under **every** boundary condition. Vacuum clustering bounds correlations in one state. Chatterjee's own examples of gapped theories without confinement show that the weaker property cannot give the area law. A transfer to the continuum also needs the constants in physical units, which the theorem as stated does not track.
3. **The change of sector.** Winding flux carries a nontrivial center character of the 27 sectors of [issue 7](https://github.com/arivero/ym-gap/issues/7), and static sources change Gauss's law. Every neutral state built from flux costs at least about $\sigma$ times its length. The vanishing level spacing $\pi/R$ is a difference inside a sector whose ground energy grows.

**Status.** A reading of the cited sources with two consistency checks of tabulated numbers. The $D=2$ statements about local operators are derived here from the cited exact solution. Unreviewed.

## 1. Three energies in each dimension

**Conventions.** Energies are in units of $\sqrt\sigma$ of the fundamental string in the same theory.

* *Local vacuum correlator.* The lowest level $m_0$ of a zero-momentum local gauge-invariant operator with its vacuum value subtracted, $C_O(t)=\langle O(t)O(0)\rangle-\langle O\rangle^2$.
* *Static-source energy.* The slope $V(R)$ at large $T$ of $-\log\langle W(R,T)\rangle$. It contains a self-energy $\mu$ that depends on the regulator and diverges like $1/a$ on the lattice. The force $F=V'$ and the scale $r_0$, defined by $r_0^2F(r_0)=1.65$, are free of it. The [Lüscher–Weisz levels, eq. (2.10)][lw] are $E_n(R)=\sigma R+\mu+\frac{\pi}{R}\left(n-\frac{d-2}{24}\right)$ in $d$ spacetime dimensions, with level spacing $\pi/R$.
* *Winding-flux energy.* The ground energy $E(l)$ of flux winding a spatial circle of length $l$, measured from the vacuum of the same box. It has no source self-energy. Its operator has zero vacuum value by center symmetry, so no subtraction enters. The Nambu–Goto form used to extract $\sigma$ is $E(l)=\sigma l\left(1-\frac{\pi(d-2)}{3\sigma l^2}\right)^{1/2}$.

| $D$ | Local vacuum correlator | Static-source energy | Winding-flux energy |
|---|---|---|---|
| 2, $SU(N)$, exact | No state: the connected correlator of separated local operators vanishes (derived below) | $V(R)=c_\gamma R$ exactly, from $\langle W_\gamma\rangle_{\mathbb R^2}=d_\gamma e^{-c_\gamma A}$ ([Nguyen, Tanizaki and Ünsal, eqs. (15)–(16)][ntu]); no self-energy, no $1/R$ term, no excitations | $E_\alpha(L)-E_0(L)=c_\alpha L$ exactly on a circle (derived below from eq. (10)) |
| 3, $SU(3)$, lattice | $m_{0^{++}}/\sqrt\sigma=4.3683(73)$ ([Athenodorou and Teper, arXiv:1609.03873, Table B4, p. 29][at3]) | Lüscher–Weisz form with $d=3$: Lüscher term $-\pi/(24R)$, spacing $\pi/R$. No value of $r_0\sqrt\sigma$ in the sources read | $E(l)=\sigma l(1-\pi/(3\sigma l^2))^{1/2}$ ([AT3 §2, eq. (7)][at3]), used there to define $\sigma$ |
| 4, $SU(3)$, lattice | $m_{0^{++}}/\sqrt\sigma=3.405(21)$ ([Athenodorou and Teper, arXiv:2007.06422, Table 17][at17]) | $r_0\sqrt\sigma=1.160(6)$, from interpolated $r_0/a$ ([AT4 §5.2, eq. (9)][at4]); Lüscher term $-\pi/(12R)$, spacing $\pi/R$ | $E(l)=\sigma l(1-2\pi/(3\sigma l^2))^{1/2}$ ([AT4, eq. (6)][at4]); $aE=0.3811(19)$ at $l=38a$, $\beta=6.50$ (Table 13) |
| 5, $SU(2)$, lattice at a bulk transition | Not measured. The authors list the scalar and vector spectrum as a next step ([Knechtli, Luz and Rago, arXiv:1110.4210, p. 24][klr]) | $\sigma r_0^2=1.3(2)$ and $1.4(2)$ at two points of the first-order bulk line on $32^4\times16$; the Lüscher coefficient moves toward the four-dimensional value as $\beta_4$ grows; "most probably not on a line of constant physics" ([KLR, pp. 23–24][klr]) | Not measured |

**Checks of the table.** With $a^2\sigma=0.10383^2$ and $l=38a$, the four-dimensional formula gives $aE=0.3811$, as tabulated. The four-dimensional $\sigma r_0^2=1.160^2=1.346$ lies inside the five-dimensional values $1.3(2)$ and $1.4(2)$ measured in hyperplanes, which fits the authors' reading of those points as nearly four-dimensional. In $D=3$ the ratio of the two entries of [AT3, Table B1][at3], $0.8066/0.18389=4.386$, agrees with the direct $4.3683(73)$ to $0.4\%$. The two come from different fits.

**The two-dimensional entries.** With $e=1$ [Nguyen, Tanizaki and Ünsal][ntu] give the partition function on a surface of genus $g$, $Z_{\Sigma_g}(A)=\sum_\alpha d_\alpha^{2-2g}e^{-c_\alpha A}$ (eq. (10)), with $Z_{\mathbb R^2}=1$ because only the trivial representation survives infinite area (eq. (11)). On the torus, $g=1$ and $A=LT$ give $Z=\sum_\alpha e^{-Tc_\alpha L}$. The Hamiltonian on a circle of length $L$ therefore has one level $E_\alpha=c_\alpha L$ for each irreducible representation, which is the winding entry. Without sources, Gauss's law makes the adjoint field $\phi=*F$ covariantly constant along the circle. Its invariant polynomials are then independent of position and are functions of the representation label, hence diagonal in $\alpha$. Their connected correlators at separated points vanish. On the line every nontrivial level has infinite energy. A local channel exists in no sense, and the "gap" of the source-free sector is vacuous. Confinement in $D=2$ comes from Gauss's law alone, as the issue says, and has no transverse fluctuations: $(d-2)=0$ in the Lüscher–Weisz term.

**What changes with dimension.** The coefficient $d-2$ counts transverse string fluctuations: none in $D=2$, one in $D=3$, two in $D=4$, three in $D=5$. The scale enters through $g^2$, of mass dimension $4-D$. It is dimensionful in $D=2$ and $D=3$, dimensionless in $D=4$ and of dimension length in $D=5$, where the lattice data sit at a first-order bulk transition and the authors found no second-order bulk transition at which a continuum limit could be taken ([KLR §5, p. 24][klr]). In $D=3$ and $D=4$ the local mass and the string tension are measured in one study, so their coexistence is a numerical fact for those regulated theories.

## 2. What Chatterjee's theorem assumes

**The hypothesis.** [Definition 2.3][ch7] is stated for the lattice theory on $\mathbb Z^d$ at fixed $\beta$. The theory "satisfies exponential decay of correlations under arbitrary boundary conditions" if there are $K_1,K_2>0$, depending only on $G$, $\beta$ and $d$, such that for every cube $B$, every boundary condition $\delta$ on $B$ and all local functions $f,g$ with values in $[-1,1]$ supported on edges in $B$,

$$
 \left|\langle fg\rangle_{B,\delta}-\langle f\rangle_{B,\delta}\langle g\rangle_{B,\delta}\right|
      \le K_1e^{-K_2\thinspace{\rm dist}(f,g)} .
$$

A local function depends on the links of the plaquettes through one edge.

**The conclusion.** [Theorem 2.4][ch7] gives unbroken center symmetry in the sense of Definition 2.1. That definition requires that, on some slab, every Gibbs measure under every boundary condition be invariant under multiplying the links leaving the bottom face by a center element. The theorem then gives the area law $|\langle W_\ell\rangle|\le C_1e^{-C_2\thinspace\mathrm{area}(\ell)}$ for rectangular loops in every Gibbs measure, for any representation acting nontrivially on the center. Chatterjee notes that the condition "is quite strong", holds for small $\beta$ by Dobrushin–Shlosman methods, and that "it is not clear" whether the expected gap at large $\beta$ includes it (p. 7).

**Why vacuum clustering is weaker.** Vacuum clustering bounds truncated correlations in one translation-invariant state, the one selected by the periodic or infinite-volume limit, with constants that may depend on that state. Definition 2.3 requires the same constants for every finite cube and every boundary condition. These include boundary data that pin a nontrivial holonomy across the slab, which is what the center transform of Definition 2.1 probes. Chatterjee gives the decisive examples on p. 8. Lattice theories with finite gauge groups and theories with adjoint Higgs fields are believed to have exponential decay of two-point truncated correlations "under certain kinds of boundary conditions", have center symmetry, and do not confine at large $\beta$. Some of them provably have several Gibbs measures. Clustering in a vacuum is therefore compatible with deconfinement and cannot be the input of the theorem.

**What would transfer to the actual Wilson family.** Three uniformities are needed, in this order.

* *Boundary conditions.* A supremum over $\delta$. An average over the actual exterior field does not suffice. [Spin screening (1)](spin-screening.md) is an estimate of this averaged kind: its total variation is averaged over the actual spatial links.
* *Volume.* Constants independent of the cube $B$. Definition 2.3 already includes this.
* *Spacing.* Definition 2.3 holds at each $\beta$, with $K_2$ in lattice units. A continuum statement needs $K_2(\beta)\ge\kappa\thinspace a(\beta)$ for a fixed physical rate $\kappa$ along the scaling trajectory, and an area-law constant with $C_2(\beta)\ge c\thinspace a(\beta)^2$. The statements of Theorems 2.2 and 2.4 give no dependence of $C_1,C_2$ on $K_1,K_2$ or $\beta$. Whether the proof in Section 12 yields one was not checked here. The decay length of spin screening (1) is $O(a\beta^{3/5})$, which shrinks in physical units.

So the form of decay that transfers is Definition 2.3 with a physical rate uniform along the trajectory, combined with a quantitative version of Theorem 2.4. Clustering of the source-free vacuum, even with a positive physical rate, is a different hypothesis.

## 3. Neutral and charged sectors

**The sectors.** On the spatial three-torus the twist group $(\mathbb Z/3)^3$ has 27 characters ([issue 7](https://github.com/arivero/ym-gap/issues/7)). Glueballs live in the neutral character. A single winding flux "has non-trivial quantum numbers under a certain centre group transformation under which glueballs transform trivially, and hence has zero overlap with contractible glueball operators" ([AT4 §4.2, pp. 7–8][at4]). Static sources live in a Hilbert space where Gauss's law has sources at two points. Their energies $E_n(R)$ include the self-energy $\mu$ of that sector.

**Every conversion into the neutral source-free sector costs energy proportional to a length.**

* *Remove the sources.* The flux must close on itself. A contractible closed tube is neutral and costs about $\sigma$ times its length, so it is a heavy glueball or a closed-string state.
* *Combine winding fluxes into a neutral character.* A flux with its conjugate, the ditorelon, costs about $2\sigma l$. For $SU(3)$ three windings have trivial center charge and cost about $3\sigma l$ ([AT4 §4.2, p. 8][at4]). These states mix with glueballs. On $18^3\times26$ at $\beta=6.235$ an extra $A_1^{++}$ level at $aM\simeq0.70$ sits at twice the winding energy, $2aE(l)=0.674$, and is absent on the larger lattices ([AT4, Table 3][at4]). As $l\to\infty$ they leave the spectrum.
* *Use the small level spacing.* The spacing $\pi/R$ separates levels of the source sector. Both levels share the ground energy $\sigma R+\mu$, which grows with $R$. No vector of the neutral sector approaches zero energy this way. In the other direction, the neutral gap reappears inside the charged sector. Lüscher and Weisz expect the string partition function to match the Polyakov-loop correlator only up to relative corrections of order $e^{-mT}$, "where $m$ denotes the mass of the lightest glueball", from decays of excited string states by glueball radiation ([LW §2.2, p. 5][lw]). Glueball emission is the threshold of a continuum in the source sector.

**The numbers of issue 7.** The [13 December estimate](https://github.com/arivero/ym-gap/issues/7#issuecomment-7679698808) puts Nambu–Goto weights on the 26 nonzero sectors with $T_c/\sqrt\sigma=0.6462$. It gives charged weights $1-H_{1,z}$ from $7\times10^{-6}$ to $5.4\times10^{-3}$ between $1/T=0.55$ and $0.74$ in units of $1/T_c$. The neutral deficit is the binding target. These estimates rest on the same linearly rising winding energy. Small charged weight carries no information on the neutral sector, as issue 7 warns.

**Answer to the third box.** A long-range observation in a charged sector cannot be converted into a low-energy state of the source-free theory. For static sources the obstruction is the change of Gauss-law sector, and the self-energy $\mu$ shows the subtraction is sector-specific. For winding flux the obstruction is the center character. The neutral combinations of either cost energy proportional to their length. This agrees with [what a negative answer would need](../NEXT_STEPS.md#research-discussions): vacuum-orthogonal vectors of the neutral sector with energies tending to zero, which long flux does not supply.

## Decision

All three boxes of issue 14 have sourced answers. A finite correlation length and a linearly rising source or winding energy coexist in the $D=3$ and $D=4$ lattice data and exactly in $D=2$. The energies belong to different sectors, and every neutral object built from flux has energy proportional to its length. Chatterjee's theorem uses decay under arbitrary boundary conditions, which is strictly stronger than vacuum clustering. Transferring it to the continuum would additionally need its constants in physical units. Two items remain open: a five-dimensional local channel and continuum limit, and any implication from the source-free gap to confinement on the actual Wilson family. [NEXT_STEPS](../NEXT_STEPS.md#research-discussions) records both.

[ch7]: https://arxiv.org/pdf/2006.16229v5#page=7
[lw]: https://arxiv.org/pdf/hep-th/0406205#page=4
[ntu]: https://arxiv.org/pdf/2104.01824v2#page=2
[at3]: https://arxiv.org/pdf/1609.03873#page=30
[at4]: https://arxiv.org/pdf/2007.06422
[at17]: https://arxiv.org/pdf/2007.06422#page=46
[klr]: https://arxiv.org/pdf/1110.4210v2#page=23
