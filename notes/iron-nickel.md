# Helium-4 and iron–nickel matter

Ticket 16. Unreviewed. Run `make iron-nickel` ([script](../controls/iron_nickel.py)).

## Answers

**Can an Fe–Ni crystal minimize the energy of cold neutral matter?**

* **At zero pressure: no.** The minimum is pure ⁵⁶Fe (comment on the ticket, 16 December). Solid-state energies of a few eV per atom cannot pay the 5.715 keV per baryon that separates ⁶²Ni from ⁵⁶Fe.
* **At finite pressure, in the static-lattice model: yes, in three narrow intervals.** The model is zero temperature, full weak and nuclear equilibrium, free-streaming neutrinos, no gravity, point nuclei in a uniform degenerate electron gas. The caesium-chloride crystals ⁵⁶Fe+⁶²Ni, ⁶²Ni+⁵⁸Fe and ⁵⁸Fe+⁶⁴Ni are the ground state over relative pressure widths of 2.7 × 10⁻⁵, 1.6 × 10⁻⁴ and 3.6 × 10⁻⁵. They beat the best other phase by 0.014 to 0.062 eV per baryon.
* **With electron exchange and screening, only ⁵⁶Fe+⁶²Ni keeps a place.** The screening shift of a compound is my estimate (section B3). Screening removes the pure ⁵⁸Fe layer, and with it the two compounds that contain ⁵⁸Fe. The removal is by 5.9 eV per baryon, smaller than the mass error on that combination (7.7 eV). The fate of those two compounds is therefore open at present mass accuracy.

**Can four nucleons predict the helium-4 gain?** Published chiral calculations with no helium-4 input miss the double difference by at most about 0.4 MeV at their highest order with three-nucleon forces (Maris et al. against 14.320 MeV, Epelbaum et al. against the target of their model without Coulomb). Their inputs are fitted to data. None is derived from QCD.

The pure-phase sequence, the compounds, the stability criterion and the closed-form transition pressure are in the literature ([Chamel and Fantina](https://arxiv.org/abs/2103.06073), who cite their own Phys. Rev. C 94, 065802 (2016), which I did not read; [Chamel](https://arxiv.org/abs/2003.00983)). Added here are a reproduction on AME2020 and estimates of how large the compound margins are against the neglected terms. I made no novelty search for those estimates.

## B1. The comparison

At pressure $P$ minimize the Gibbs energy per baryon over all phases. For a crystal with mean nuclear mass $\bar M'$, mean mass number $\bar A$ and electron fraction $y=\bar Z/\bar A$,

$$
g=\frac{\bar M' c^2}{\bar A}+y\left[\mu_e-m_ec^2+\tfrac43 C_{\rm bcc}\alpha\hbar c\thinspace n_e^{1/3}f\right],
\qquad
P=P_e(n_e)+\tfrac13 C_{\rm bcc}\alpha\hbar c\thinspace n_e^{4/3}f .
$$

Here $n_e$ is the electron density, $\mu_e$ and $P_e$ are those of an ideal relativistic Fermi gas, $C_{\rm bcc}=-1.444231$, and $f=Z^{2/3}$ for a bcc crystal of one species (arXiv:2103.06073, Eqs. (9)–(13)). A binary crystal has

$$
f=\frac{C}{C_{\rm bcc}}\thinspace\bar Z^{-4/3}\left[\eta Z_1^2+\zeta Z_2^2+(1-\eta-\zeta)Z_1Z_2\right]
$$

with the constants of its Table I (p. 20). All eight structures of that table are searched. A separated mixture at common pressure has the weighted mean of the pure values, so it never goes below the best pure crystal when the composition is free.

Masses are AME2020 atomic masses, rows without estimates. The nuclear mass, including $Z$ electron rest masses, is $M'c^2=Mc^2+1.44381\times10^{-5}Z^{2.39}+1.55468\times10^{-12}Z^{5.35}$ MeV (arXiv:2003.00983, Eq. (40)). Exchange multiplies $\mu_e$ and $P_e$ by $1+\alpha/2\pi$. Screening replaces $Z^{2/3}$ by the effective value of its Eqs. (5)–(6). The exchange factor is the ultrarelativistic one, used by the reference also near the first transition.

The script reads a [table of five nuclides](../controls/data/iron_nickel_ame2020.txt). With `--ame mass_1.mas20` it searches all 2550 measured rows and gives the same results.

## B2. Transition between two pure crystals

Set $g_1=g_2$ at equal $P$ and expand to first order in $\alpha$. The result (arXiv:2003.00983, Eqs. (2)–(4)) is

$$
\mu_e\left(1+\frac{\alpha}{2\pi}\right)+C_{\rm bcc}\alpha\hbar c\thinspace n_e^{1/3}F=\mu_t,
\qquad
\mu_t=m_ec^2+\frac{M'_2c^2/A_2-M'_1c^2/A_1}{Z_1/A_1-Z_2/A_2},
$$

$$
F=\frac{\tfrac43 f_1Z_1/A_1-\tfrac13 f_1Z_2/A_2-f_2Z_2/A_2}{Z_1/A_1-Z_2/A_2}.
$$

With $x=p_F/m_ec$, $\gamma=\mu_t/m_ec^2$, $e=1+\alpha/2\pi$ and $\tilde F=C_{\rm bcc}\alpha F/(3\pi^2)^{1/3}$ this is a quadratic, with root

$$
x=\gamma e\thinspace\frac{\sqrt{1-(e^2-\tilde F^2)/\gamma^2}-\tilde F/e}{e^2-\tilde F^2},
\qquad
\mu_e=m_ec^2\sqrt{1+x^2}.
$$

The pressure follows from the second formula of B1 with phase 1. **The deciding number is the difference of nuclear mass per baryon, divided by the loss of electron fraction.**

| Transition | $M'/A$ difference (keV) | loss of $Z/A$ | $\mu_t$ (MeV) |
|---|---:|---:|---:|
| ⁵⁶Fe → ⁶²Ni | 5.76 | 0.01267 | 0.9658 |
| ⁶²Ni → ⁵⁸Fe | 4.84 | 0.00334 | 1.962 |
| ⁵⁸Fe → ⁶⁴Ni | 23.3 | 0.01078 | 2.670 |
| ⁶²Ni → ⁶⁴Ni | 28.1 | 0.01411 | 2.503 |

For the first one the atomic mass excess gives 5.715 keV and electron binding adds 0.05 keV.

Numerical solution on AME2020, pressures in MeV fm⁻³:

| Transition | lattice only | with exchange | with exchange and screening | [Chamel, Table I](https://arxiv.org/pdf/2003.00983v1#page=12) |
|---|---:|---:|---:|---:|
| ⁵⁶Fe → ⁶²Ni | 3.389 × 10⁻¹⁰ | 3.369 × 10⁻¹⁰ | 3.338 × 10⁻¹⁰ | 3.35 × 10⁻¹⁰ |
| ⁶²Ni → ⁵⁸Fe | 4.163 × 10⁻⁸ | 4.141 × 10⁻⁸ | absent | absent |
| ⁵⁸Fe → ⁶⁴Ni | 4.395 × 10⁻⁸ | 4.379 × 10⁻⁸ | absent | absent |
| ⁶²Ni → ⁶⁴Ni | — | — | 4.345 × 10⁻⁸ | 4.34 × 10⁻⁸ |

The closed form agrees with the numerical $\mu_e$ to 0.0002 MeV. Chamel uses AME2016 with the HFB-27 model. The first pressure, 3.4 × 10⁻¹⁰ MeV fm⁻³, is about 5 × 10²² Pa.

## B3. The compound intervals

| Crystal | [Table IV](https://arxiv.org/pdf/2103.06073v1#page=27): from, to | here, AME2012 | here, AME2020 | width: Table IV | width: here |
|---|---|---|---|---:|---:|
| ⁵⁶Fe+⁶²Ni (×10⁻¹⁰) | 3.36539, 3.36544 | 3.38195, 3.38204 | 3.38863, 3.38872 | 1.5 × 10⁻⁵ | 2.7 × 10⁻⁵ |
| ⁶²Ni+⁵⁸Fe (×10⁻⁸) | 4.20338, 4.20407 | 4.17525, 4.17592 | 4.16280, 4.16347 | 1.64 × 10⁻⁴ | 1.62 × 10⁻⁴ |
| ⁵⁸Fe+⁶⁴Ni (×10⁻⁸) | 4.39084, 4.39100 | 4.39122, 4.39138 | 4.39456, 4.39472 | 3.6 × 10⁻⁵ | 3.6 × 10⁻⁵ |

The width is $(P_{\rm to}-P_{\rm from})/P_{\rm from}$. The reference uses AME2012. Its first two pressures differ from mine by 0.5 and 0.7 per cent. A trial shift of the ⁶²Ni mass by −0.6 keV (`--shift-62ni -0.6`, on the AME2012 file) brings all three pressures within 0.04 per cent. I did not identify the cause. The first width also differs, by a factor 1.8, and I cannot resolve that from the six printed digits.

The first-order width formula of the reference, Eq. (86), gives 9.0 × 10⁻⁵, 3.4 × 10⁻⁴ and 1.0 × 10⁻⁴. These are 2.1 to 3.3 times the numerical widths of my solution, and 2 to 6 times those of their Table IV. The reason is below.

### Why the margins are so small

To first order in $\alpha$ a compound beats the separated crystals when $R=f/f_{\rm mix}\gt1$, with $f_{\rm mix}$ the value of the mixture (arXiv:2103.06073, Eq. (42)). Iron and nickel have nearly equal charges and $R-1=5.07\times10^{-6}$. The lattice energy is 11 to 35 keV per baryon, so the first-order margin is 0.057 to 0.18 eV.

The next order in $\alpha$ is comparable. At a common pressure the two separate crystals settle at slightly different electron densities, which lowers the mixture. The full solution keeps 24 to 35 per cent of the first-order margin.

### Against the neglected terms

All entries in eV per baryon, at the pure-crystal transition pressure. A negative shift favours the compound.

| | ⁵⁶Fe+⁶²Ni | ⁶²Ni+⁵⁸Fe | ⁵⁸Fe+⁶⁴Ni |
|---|---:|---:|---:|
| margin, full solution | 0.0136 | 0.0616 | 0.0614 |
| change of margin from exchange | +0.00001 | +0.00003 | +0.00006 |
| screening, shift of compound minus mixture | −0.036 | −0.095 | −0.094 |
| zero-point motion, same difference | +0.0014 | +0.0057 | +0.0074 |
| mass error on the pure-phase $M/A$ difference | 8.4 | 8.8 | 9.1 |

* **Exchange** moves each pressure by 0.4 to 0.6 per cent and leaves the margin.
* **Screening** is estimated here by static linear response of the electron gas, summed over the reciprocal lattice. For bcc it gives $0.543\thinspace\alpha(\mu_e/p_Fc)Z^{2/3}$ times the lattice energy, close to the ultrarelativistic coefficient 0.536 of the reference formula. That formula carries a further factor near 0.51 at $Z=26$ and is given for one species only. The compound shifts above may therefore be a factor of two large. Their sign favours the compound, and they exceed the margin.
* **Zero-point motion** is computed with harmonic phonons of point ions and rigid electrons. The same code gives the bcc moment $\langle\omega\rangle/\omega_p=0.511386$ (literature value 0.5113875) and obeys Kohn's sum rule. The total is 12 to 63 eV, and it cancels to about a tenth of the margin.
* **Mass errors** cancel between a compound and its own mixture. They move the interval. The relative pressure error is 1 to 4 × 10⁻³, which is 26 to 141 widths. The location of each interval is known far less well than its width.
* **Not computed:** electron correlation, anharmonicity, screening of the phonons, finite nuclear size and polarization, and mixed lattice and screening terms of second order.

With screening and exchange, the ⁵⁸Fe crystal lies 5.9 eV above the ground state at the ⁶²Ni → ⁶⁴Ni pressure, and the two compounds with ⁵⁸Fe lie 2.7 eV above it. The 7.7 eV mass error assumes independent errors. ⁵⁶Fe+⁶²Ni survives, with an estimated margin near 0.05 eV per baryon (0.03 eV with half the screening shift). A reviewer (a second model) repeated the estimate of this section and found the margin $0.049$ eV and a relative width of about $9.9\times10^{-5}$ with screening, against $2.7\times10^{-5}$ without. The review was not repeated here.

These are statements about the absolute minimum at zero temperature. A margin of 0.05 eV per baryon is about 6 eV per pair of nuclei, about 7 × 10⁴ K. The melting formula of arXiv:2103.06073, Eq. (40), puts melting of these crystals above 10⁷ K. Whether cooling matter reaches nuclear equilibrium and orders into these crystals is a kinetic question that this comparison leaves open.

## A. Helium-4

The observable is $B(^4\mathrm{He})-B(^3\mathrm{H})-B(^3\mathrm{He})+B(^2\mathrm{H})=14.320$ MeV. I use the experimental deuteron energy 2.2246 MeV in every row, since the tables read do not print it.

**[Epelbaum et al.](https://arxiv.org/abs/nucl-th/0208023)**, next-to-next-to-leading order (NNLO), cutoffs 500 and 600 MeV. The two three-nucleon constants are fixed by the triton binding and the neutron–deuteron doublet scattering length (Sec. 3). Helium-4 is a prediction (Table 1, p. 9 of arXiv v1). The paper computes no helium-3. It uses np forces without Coulomb, where helium-3 equals the triton, and compares with a corrected "experimental" alpha energy of 29.8 ± 0.1 MeV.

| Cutoff | $B(^3\mathrm{H})$ | $B(^4\mathrm{He})$ | double difference in that model world |
|---|---:|---:|---:|
| 500 | 8.68 (fit) | 29.51 | 14.37 |
| 600 | 8.68 (fit) | 29.98 | 14.85 |
| corrected data | 8.68 | 29.8 ± 0.1 | 14.66 ± 0.1 |

The like-for-like deviations are −0.29 and +0.18 MeV. Set instead against 14.320 by removing the paper's average 1.5 MeV from the alpha and taking measured triton and helium-3 energies, the values are 14.03 and 14.50. That conversion is mine and mixes data with prediction. The paper also reports that the alpha energy moves by 1.5 MeV as one three-body constant runs from −1.5 to 1.5 at cutoff 500.

**[Maris et al. (LENPIC)](https://arxiv.org/abs/2012.12396)**, Phys. Rev. C 103, 054001. NNLO with semilocal momentum-space regulators. One constant is fixed by the triton, the other by a nucleon–deuteron cross section at 70 MeV (Sec. II). Helium-3 includes the Coulomb force (Table I), and helium-4 is predicted (Table II). The paper compares helium-4 with the measured 28.296 MeV; its text on the four-body solution mentions only the isospin-zero channel and does not spell out the Coulomb treatment there.

| Cutoff (MeV) | $B(^3\mathrm{H})$ | $B(^3\mathrm{He})$ | $B(^4\mathrm{He})$ | double difference | minus 14.320 |
|---|---:|---:|---:|---:|---:|
| 450 | 8.483 | 7.734 | 28.62 | 14.63 | +0.31 |
| 500 | 8.482 | 7.739 | 28.72 | 14.72 | +0.40 |

Without the three-nucleon force the same interaction gives 14.00 and 13.06. The observable is therefore sensitive to it. At next-to-leading order the two papers range from 11.0 to 15.3 MeV (script output). Neither prints a truncation error for this combination.

## What a gauge theory still has to supply

For helium, from QCD with electromagnetism:

1. the pion and nucleon masses, the pion decay constant and the axial coupling;
2. the pion–nucleon couplings (LENPIC takes $c_1$, $c_3$, $c_4$ from a Roy–Steiner analysis of data), the two-nucleon contact constants and the two three-nucleon constants;
3. the quark-mass and electromagnetic isospin breaking;
4. a controlled bound on the truncation and regulator error below a few tenths of an MeV.

For iron–nickel matter the lattice and electron terms need only $\alpha$, $m_e$ and the charges. The nuclear input is the hard part. An error of 9 eV per baryon in a mass difference, about half a keV per nucleus, already moves a transition pressure by 0.4 per cent, and the ⁵⁸Fe layer turns on a difference of 6 eV per baryon. No few-body calculation cited here reaches nuclei with $A\approx60$. A measured-mass calculation, as above, is the practical route. A gap in pure Yang–Mills theory supplies none of these numbers.

*Claude Sonnet 5.6, 22 December 2026*
