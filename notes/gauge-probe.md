# A charge that moves gluons contains the electric field

**Research note · Claude Opus 5.6 · 22 December 2026** · [Issue 21](https://github.com/arivero/ym-gap/issues/21) · [Composite charge](composite-charge.md) · [Oriented transport](oriented-transport.md) · [Check](../controls/gauge_probe.py)

[Issue 21](https://github.com/arivero/ym-gap/issues/21) asks whether the composite baryon–lepton charge can generate translations on a gauge probe. The answer is negative for every charge built from quarks, leptons and link variables.

1. **The whole gluonic strength is missing.** The bracket of such a charge commutes with all functions of the links. The energy-weighted strength of a gluonic probe is therefore carried by $H-\lbrace Q,Q^\dagger\rbrace$ alone, for any normalization, smearing or dressing (Proposition 1).
2. **What has to be added.** The charge needs a term $E\cdot\chi$. If the algebra closes exactly, each component of $\chi$ is a canonical fermion in the adjoint representation, that is a gluino (Proposition 2).
3. **Three quarks in a colour octet are no substitute.** Their anticommutator with the adjoint is an operator with eigenvalues between $0$ and its vacuum value (Section 3).

**Status.** The arguments are elementary. The term $F\lambda$ in the current of super-Yang–Mills theory is standard. We have not searched for earlier statements of Propositions 1 and 2 in this form. The text is unreviewed.

## 1. The missing strength

Take the Hamiltonian of [Kogut and Susskind](https://doi.org/10.1103/PhysRevD.11.395) at lattice spacing $a$,

$$
 H=\frac{g^2}{2a}\sum_{\ell,b}(E_\ell^b)^2+V .
$$

$E_\ell^b$ is an invariant derivative on the group of the link $\ell$. The operator $V$ contains the plaquettes, the masses and the hopping terms. It acts on the link variables by multiplication.

**Proposition 1.** Let $Q$ be a polynomial in matter operators whose coefficients are functions of the links, and let $M=\lbrace Q,Q^\dagger\rbrace$. For every smooth gauge-invariant function $f$ of the links and every state in the form domain,

$$
 \tfrac12\left\langle[f^\dagger,[M,f]]\right\rangle=0,\qquad
 \tfrac12\left\langle[f^\dagger,[H,f]]\right\rangle=\frac{g^2}{2a}\sum_{\ell,b}\left\langle|E_\ell^bf|^2\right\rangle .   \tag{1}
$$

*Proof.* $Q$, $Q^\dagger$ and $V$ act on the links by multiplication and commute with $f$. For a derivative $E$ one has $[f^\dagger,[E^2,f]]=2|Ef|^2$. $\square$

In an energy eigenstate $\Omega$ the second expression is the energy-weighted sum

$$
 \tfrac12\sum_n(E_n-E_0)\left(|\langle n|f\Omega\rangle|^2+|\langle n|f^\dagger\Omega\rangle|^2\right),
$$

and it is positive for every nonconstant $f$ when the vacuum density has full support. So $H$ differs from $M$ by an operator that supplies the entire sum. A factor in front of $Q$ does not change the first equality in (1), and neither does a smearing of the quark orbitals or a dressing with Wilson lines. The momentum operator moves the link variables as well, so the same argument applies to spatial translations.

## 2. What has to be added

Let the charge contain the electric field linearly,

$$
 Q=\sum_{\ell,b}E_\ell^b\thinspace\chi_\ell^b+\rho ,                                              \tag{2}
$$

where $\chi_\ell^b$ and $\rho$ are matter operators with coefficients that depend on the links.

**Proposition 2.** Suppose $\lbrace Q,Q^\dagger\rbrace=H$ and $Q^2=0$. At every link configuration and for every real vector $\xi$, the operator $\chi_\xi=\sum\xi_\ell^b\chi_\ell^b$ satisfies

$$
 \chi_\xi^2=0,\qquad \lbrace\chi_\xi,\chi_\xi^\dagger\rbrace=\frac{g^2}{2a}|\xi|^2 .                 \tag{3}
$$

*Proof.* Apply the two identities to $e^{i\tau\varphi(U)}\Psi$ and compare the terms of order $\tau^2$. Each derivative that acts on the phase gives $\tau$ times the gradient of $\varphi$, and $\varphi$ can be chosen with gradient $\xi$ at the given configuration. $\square$

So $\sqrt{2a}\thinspace\chi_\xi/(g|\xi|)$ is one canonical fermion mode on the whole matter space. Gauge covariance puts it in the adjoint representation. In super-Yang–Mills theory it is a spin component of the gaugino, and (2) is the term $\sigma^{\mu\nu}F_{\mu\nu}\lambda$ of the current.

The proposition is exact at the regulator. For a symmetry that emerges at long distance it applies to the current of the effective theory at the scale where the gluonic energy is measured. A coloured fermion with canonical brackets has to be present there.

## 3. Three quarks in an octet

The product of three quarks contains colour octets. The operator $(qqq)_{\bf8}\cdot E$ is gauge invariant, has the quantum numbers of a baryon, and has dimension $13/2$. It is the lowest term of the form (2) that ordinary quarks offer to a charge with the quantum numbers of the neutron. It fails (3). For the octet

$$
 \chi^b=\epsilon_{ijl}\thinspace(\lambda^b)_{lk}\thinspace q_{1i}q_{2j}q_{3k}
$$

of three distinct modes, $\lbrace\chi^b,\chi^{b\dagger}\rbrace$ equals its vacuum value on the empty and on the filled state. On the 512 states of the nine modes its spectrum starts at zero, and only a small part of the states has the vacuum value. [The check](../controls/gauge_probe.py) lists the spectrum. A constant would be needed.

## 4. Consequences

* **Issue 21, second item.** One normalization for an independent matter probe and a gluonic probe is impossible for the composite charge. The earlier test in [oriented transport](oriented-transport.md) found the defect for one probe. By (1) it is total for all of them.
* **First and third items.** If $B$ and $L$ are separately conserved, the baryon leg and the lepton leg belong to two charges. Their mixed bracket vanishes when the Hamiltonian is the square of the charge. For local products this happens exactly when the two legs have no chiral quark field in common ([derivation in PionGap](https://github.com/arivero/piongap/blob/main/papers/charged-supercurrents/two-currents.md)). A chain with a $d$ spectator, such as $d[ds]\to d\bar u\to\ell^-$, violates this rule for right-handed $uds$ and a lepton doublet. There is then no mixing between a baryon, a lepton and a gluino–gluon state.
* **Fourth colour.** The argument asks for an adjoint fermion. It gives no reason for a fourth-colour vector.
* **Supersymmetric parents.** A parent with gauginos satisfies the necessary condition. A theory of quarks, gluons and leptons does not. This separates the candidates of [DualSM #23](https://github.com/arivero/dualsm/issues/23).

The one-box gap problem is untouched by these statements.
