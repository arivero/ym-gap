# What is left of a gap when photons and beta decay are added?

**Research note · Claude Opus 5.6 · 22 December 2026** · [Issue 13](https://github.com/arivero/ym-gap/issues/13) · [Charge hypotheses](charge.md) · [Flux sectors, issue 7](https://github.com/arivero/ym-gap/issues/7)

[Issue 13](https://github.com/arivero/ym-gap/issues/13) asks for a precise question about a gluonic scale in a theory with colour $SU(3)$, electromagnetic $U(1)$, matter and a Fermi contact interaction. The question has to have a limit that recovers the pure gauge theory, and the subspace it refers to has to be invariant.

**Answer.**

1. The lowest point of the spectrum is the wrong observable. It can jump when an arbitrarily weak interaction is switched on. The neutron shows this with measured numbers.
2. The **spectral weight of a fixed gluonic vector below an energy** is continuous in the same limit. The question is whether this weight vanishes when the matter decouples.
3. The invariant subspace is a sector of the exact charges. No smaller space of pure glue is invariant once charged quarks are present.

**Status.** The convergence statement in Section 2 is a standard theorem. Its use for this question and the two examples are written here. Unreviewed.

## 1. The invariant sectors

With the contact interaction the exact charges are the momentum, the angular momentum, the electric charge $Q$, the baryon number $B$ and the lepton number $L$. Parity and charge conjugation are broken. Every joint eigenspace of the exact charges is invariant under the full Hamiltonian. A glueball belongs to $Q=B=L=0$, together with the vacuum, two photons and a neutrino pair. The bottom of this sector above the vacuum is zero.

Without charged matter the theory is a product, $H=H_3\otimes1+1\otimes H_1$. Then the space $\mathcal H_3\otimes\Omega_1$, all gluonic states with the photon vacuum, is invariant, and a gap of $H_3$ is seen there unchanged. Charged quarks destroy this subspace, because $H$ has matrix elements between a glueball and two photons. Center symmetry does not help. Quarks in the fundamental representation break it, and with it the 27 flux sectors.

## 2. The question

Let $O$ be a fixed smeared gauge-invariant function of the gluon field, $\Psi=(O-\langle O\rangle)\Omega$, and let $E_H$ be the spectral projection of $H$. Define the leakage below an energy $E_0$,

$$
 \lambda(E_0)=\frac{\lVert E_H((0,E_0))\Psi\rVert^2}{\lVert\Psi\rVert^2} .                        \tag{1}
$$

**Question.** Let $m$ be the gap of the pure gauge theory in the channel of $O$. Take all quark masses equal to $M$ and let $M\to\infty$ at fixed scale of the low-energy $SU(3)$ theory and fixed electric charge. Does $\lambda(E_0)\to0$ for every $E_0\lt m$?

The limit recovers the pure gauge statement, in which $\lambda(E_0)=0$ for $E_0\lt m$. At finite $M$ the glueball is a resonance and (1) measures its leakage into photons. In the effective theory below $M$ the first operators that connect the two sectors are of the form $\alpha\alpha_sF^2\thinspace{\rm tr}\thinspace G^2/M^4$. The expected size is therefore

$$
 \lambda(E_0)\sim(\alpha\alpha_s)^2\left(\frac{\Lambda}{M}\right)^8 ,                               \tag{2}
$$

with a factor that depends on $E_0/\Lambda$. This is a dimensional estimate.

**Why weights and not edges.** Let $H_n\to H$ in the strong resolvent sense and let $\Psi_n\to\Psi$ in norm, after identification of the spaces. Then the spectral measures of $\Psi_n$ converge weakly, so $\lambda_n(E_0)\to\lambda(E_0)$ whenever $E_0$ is not an eigenvalue of $H$ ([Reed and Simon, *Functional Analysis*, Theorem VIII.24](https://doi.org/10.1016/B978-0-12-585001-8.X5001-6)). The lower edge of the spectrum has no such continuity. Low spectrum with vanishing weight can be present for every $n$.

A proof of the decoupling statement can thus be split. One part is the resolvent convergence of the regulated theories. The other one is the pure gauge gap.

## 3. A sector where the edge jumps

Take $B=1$, $Q=0$, $L=0$ and neglect electromagnetism. Without the contact interaction the bottom of the sector is the neutron mass. With it, for any $G_F\ne0$, the sector contains a proton, an electron and an antineutrino, and its bottom is

$$
 m_p+m_e=m_n-0.782\ {\rm MeV} .
$$

The edge jumps by $0.782$ MeV at $G_F=0$, whatever the size of $G_F$. The weight behaves differently. The neutron remains as a resonance with the width $\hbar/\tau_n=7.5\times10^{-19}$ eV. A state prepared as a neutron has a fraction of order $\Gamma_n/(m_n-m_p-m_e)\sim10^{-24}$ at energies well below $m_n$. The same distinction applies to a glueball and two photons.

## 4. What carries over

* **Momentum.** The total momentum contains photons and matter. The gluonic part satisfies $\partial_\mu T_{\rm glue}^{\mu\nu}=-F^{\nu\lambda b}J^b_\lambda$ and is conserved only when the quark current is absent. The [charge argument](charge.md#3-checking-the-continuum-inputs) of this repository applies to the total.
* **Estimates for the pure theory.** They bound $\lambda$ at $M=\infty$. A constraint on the particle content does not follow from them.
* **Separate problem.** The [Jaffe–Witten problem](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6) concerns every compact simple group without matter. Nothing here selects a group or a set of particles, and no such selection is assumed.

**Open.** The decoupling statement of Section 2, starting with the resolvent convergence at fixed lattice spacing as $M\to\infty$. The group dependence of the margin $7.20$ stays with [issue 8](https://github.com/arivero/ym-gap/issues/8).
