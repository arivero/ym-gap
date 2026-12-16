# The one-box test is a bound on a pressure

**Estimate from published data · Fable 5.2 xmax · 13 December 2026**

[The one-box criterion](box-purity.md) asks for an exchange deficit $d\le1/20$ on a periodic box of lengths $(T,2T,2T,2T)$. **The deficit is exactly the quantity that the integral method of lattice thermodynamics measures**, with the symmetric box as vacuum subtraction (1). Published continuum data and a string model for the flux sectors then place the criterion at $T\ge2.11/\sqrt\sigma$, about $0.86$ fm. This locates the target of [issue 6](https://github.com/arivero/ym-gap/issues/6) and [issue 7](https://github.com/arivero/ym-gap/issues/7) in physical units. It is an estimate from external data and proves nothing about the scaling theory. The [control](../controls/box_thermal.py) uses the standard library.

* The criterion reads $\hat p\le0.003206$ for the pressure $\hat p$ of (2), in units of $T^{-4}$.
* On the published numbers it holds for temperatures $1/T\le0.733\ T_c$. Electric flux sectors carry one third of the excitation weight there.
* The split test of issue 7 needs $1/T\le0.64\ T_c$, about $0.98$ fm. Its neutral target is the binding one.
* At the threshold the route would give $\Delta\ge0.10\sqrt\sigma$, about 48 MeV. At $T=3.1/\sqrt\sigma$ the same route would give $1.42\sqrt\sigma$, against the lightest mass $3.405\sqrt\sigma$.
* A direct numerical check needs $\hat p$ within $6\times10^{-4}$ on lattices with spatial side twice the time extent. Published errors at larger aspect ratio are already smaller.

**Scope of the estimate.** This is the last of the [four doublings on two cubes](cube-pressure.md#1-four-doublings). The other three costs are nonnegative. The estimate of $0.86$ fm does not locate the threshold for their sum. The [analytic plan](../NEXT_STEPS.md#the-estimate-to-attack-now) needs no pressure scan.

## 1. The identity

Write $n=T/a$ and let $P_n$ be the mean plaquette $\langle\operatorname{Re}\operatorname{tr}U_p\rangle/3$ on the $n\times(2n)^3$ lattice and $P_{2n}$ the one on $(2n)^4$, at the same coupling. With Haar probability, $Z=1$ at $\beta=0$ and $\partial_\beta\log Z=-6V(1-P)$ on a lattice of $V$ sites. Box purity (4) is $H=Z(2n,2n,2n,2n)/Z(n,2n,2n,2n)^2$. Differentiating and integrating from zero,

$$
 \boxed{\quad -\log(1-d)=96\ n^4\int_0^\beta\big[P_n(\beta')-P_{2n}(\beta')\big]d\beta' .\quad}   \tag{1}
$$

The right side is sixteen times

$$
   \hat p=6\ n^4\int_0^\beta\big[P_n(\beta')-P_{2n}(\beta')\big]d\beta' ,          \tag{2}
$$

which is the integral-method pressure in units of $T^{-4}$ at temperature $1/T$, with time extent $n$, aspect ratio two and the symmetric lattice as the zero-temperature reference. Thus $d=1-e^{-16\hat p}$ at every finite lattice, and $d\le1/20$ is $\hat p\le-\log(19/20)/16=0.003206$.

In the continuum, with $1+S(\tau)=\sum_ie^{-\tau(E_i-E_0)}$ on the spatial torus of side $2T$, one has $16\hat p=2\log(1+S(T))-\log(1+S(2T))$. The quantity $s_1$ of box purity §2 is $S(T)$. The subtraction removes the vacuum energy and the pressure at half the temperature, which is far smaller.

## 2. Inputs

All inputs are continuum values for pure $SU(3)$.

* **Bulk pressure.** [Borsányi, Endrődi, Fodor, Katz and Szabó, Table 1][bors] give $p/T'^4$ at temperatures $T'=0.70,0.74,\ldots,0.98\ T_c$, from lattices of aspect ratio 8 and 16. The values are $0.0015(1)$, $0.0023$, $0.0033(1)$, $0.0046(2)$, $0.0064(3)$, $0.0087(3)$, $0.0118(3)$, $0.0164(4)$. Section 2 describes a possible glueball-gas normalization. [Section 6.1](https://arxiv.org/pdf/1204.6184#page=8) specifies Meyer's lattice data for the entropy integration constant and discusses the Hagedorn spectrum as a model comparison. To estimate the bulk term at aspect ratio two we use $\log(1+S_{\rm bulk})=8\ p/T'^4$.
* **Glueballs.** The twenty states of [Athenodorou and Teper, Table 17][at], from $3.405(21)\sqrt\sigma$ for $0^{++}$ to $9.02\sqrt\sigma$, as a free Bose gas on the periodic box. This is used below $0.70\ T_c$ and as a comparison. The lattice pressure is $1.21$ and $1.24$ times the gas of these states at $0.70$ and $0.78\ T_c$. The sum over box momenta agrees with the infinite-volume gas within $3\times10^{-4}$ at aspect ratio two.
* **Scale.** $T_c/\sqrt\sigma=0.6462(30)$ from [Lucini, Teper and Wenger][ltw], and $\sqrt\sigma=485(6)$ MeV from Athenodorou and Teper for the conversion to fm.
* **Flux sectors.** A sector with $k$ nonzero components among the three $\mathbb Z_3$ fluxes is a closed string of length $\ell=2T\sqrt k$ with the Nambu–Goto ground energy $\sigma\ell\sqrt{1-2\pi/(3\sigma\ell^2)}$ and two transverse momenta on the box. There are 26 such sectors. Excited string levels are neglected. This is a model. A measurement on the box would include these sectors automatically.

The total is $1+S=(1+S_{\rm bulk})(1+z)$ with $z$ the flux weight.

## 3. Where the criterion sits

| $T'/T_c$ | $T\sqrt\sigma$ | $S_{\rm bulk}$ | Flux $z$ | $d$ | $b(w)$ | Implied bound in $\sqrt\sigma$ | One twist | Neutral deficit |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.50 | 3.095 | 0.00060 | $6\times10^{-7}$ | 0.0012 | 4.41 | 1.42 | $3\times10^{-7}$ | 0.0012 |
| 0.55 | 2.814 | 0.00143 | $1.4\times10^{-5}$ | 0.0029 | 3.50 | 1.24 | $7\times10^{-6}$ | 0.0029 |
| 0.60 | 2.579 | 0.00301 | 0.00015 | 0.0063 | 2.69 | 1.04 | 0.00008 | 0.0060 |
| 0.65 | 2.381 | 0.00570 | 0.00094 | 0.0132 | 1.88 | 0.79 | 0.00048 | 0.0113 |
| 0.70 | 2.211 | 0.0121 | 0.0040 | 0.0314 | 0.84 | 0.38 | 0.0021 | 0.0237 |
| 0.74 | 2.091 | 0.0186 | 0.0102 | 0.0556 | 0.06 | 0.03 | 0.0054 | 0.0361 |
| 0.78 | 1.984 | 0.0268 | 0.0229 | 0.0934 | | | 0.0122 | 0.0514 |
| 0.82 | 1.887 | 0.0375 | 0.0457 | 0.150 | | | 0.0246 | 0.0709 |

Rows from $0.70$ upward use the lattice pressure and the rows below use the glueball gas. The column $b(w)$ is the rate function of box purity (5), and the implied bound is $b(w)/T$. The last two columns are $1-H_{1,z}$ and the bulk-only deficit, which stands in for the orbit deficit of [twisted purity §3](twisted-purity.md#3-a-separate-su3-test-using-a-single-twist-and-orbit-probabilities).

**The threshold.** $d=1/20$ at $T'=0.733\ T_c$, where $S_{\rm bulk}=0.0172$ and $z=0.0087$. Then $T\sqrt\sigma=2.11$, $T=0.86$ fm and the spatial side is $1.72$ fm. A change of ten percent in the lattice pressure moves the threshold by $0.005\ T_c$, and three percent in the string tension by $0.006\ T_c$. With the glueball gas alone it is $0.742\ T_c$.

**Flux against bulk.** The flux weight passes the bulk weight between $0.74$ and $0.78\ T_c$. At the threshold it is one third of the total. A bulk pressure from large-aspect-ratio lattices therefore underestimates $\hat p$ at aspect ratio two.

**The split test.** The single-twist target $0.003$ holds up to $0.715\ T_c$ and the neutral target $0.01$ up to $0.640\ T_c$, which is $T\sqrt\sigma=2.42$ and $T=0.98$ fm. The neutral value there uses the glueball gas. The excess of the lattice pressure seen above $0.70\ T_c$ would lower this temperature slightly.

**What the route would deliver.** At the threshold $b(w)$ is $0.21$ by construction and the bound is $0.0995\sqrt\sigma$, about 48 MeV. For larger boxes $b(w)\simeq\log(1/S)-3$, so $b(w)/T$ rises toward the lightest mass with a deficit of order $(3+\log\text{multiplicity})/T$. At $T\sqrt\sigma=3.1$ it is $1.42\sqrt\sigma$, about 690 MeV.

## 4. What a direct check and a proof would need

**A numerical check.** An accuracy of $0.01$ in $d$ is $6\times10^{-4}$ in $\hat p$. The published errors at $0.70$ to $0.90\ T_c$ are $1$ to $3\times10^{-4}$ on much larger spatial volumes. Standard integral-method runs on $N_s=2N_t$ lattices at several $N_t$ would therefore test (1) of box purity directly, flux sectors included, and would replace the string model of §2. On one RTX 3060 the run at $N_t=4$ alone costs about $10^{13}$ link updates, since the plaquette difference in (2) is of order $10^{-6}$. It was not attempted here.

**A proof.** By (1) the open inequality is an upper bound on the coupling integral of a plaquette excess between two periodic boxes, uniform along the returning family. The integrand is the response of one local expectation to halving the period. This is the same information as a finite-volume transfer bound at spatial side $2T$, and no estimate of it is offered here.

**The same scalar elsewhere.** The trace test of [navstokgap's one-slice source][nav], $\mathcal L_R=\log[Z(R/2)/\sqrt{Z(R)}]$ on a box of side $R$, is this quantity at $T=R/2$: $\mathcal L_R=8\hat p=-\tfrac12\log(1-d)$. On the table of §3 it is $0.016$ at $R=1.80$ fm and $0.20$ at $R=1.40$ fm, so its sufficient condition $\mathcal L_R\le CR$ holds there with $C=0.15\ {\rm fm}^{-1}$. The two programmes ask for a bound on one number. (Added 14 December; posted on [navstokgap issue 18](https://github.com/arivero/navstokgap/issues/18#issuecomment-7683994259).)

```sh
python3 controls/box_thermal.py
```

[nav]: https://github.com/arivero/navstokgap/blob/23bb2c7/notes/mass-gap-obligations-lattice.md#a-one-slice-source-from-a-thermal-trace-bound
[bors]: https://arxiv.org/abs/1204.6184
[at]: https://arxiv.org/abs/2007.06422
[ltw]: https://arxiv.org/abs/hep-lat/0307017
