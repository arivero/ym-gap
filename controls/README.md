# Tests that separate the questions

All paths below start at the repository root. The [technical handoff](../HANDOFF.md) sets the notation. These small calculations check formulas and expose false inferences. They provide no sample of an interacting continuum Wilson law.

## Spectral controls

```sh
make check
```

[The script](spectrum.py) checks the resolvent interval, the recurrence with an error term, the residual estimate and the conversion from lattice distance to physical rate. Two examples make the limit order observable.

* Add weight $10^{-16}$ at $x=10^{-4}$ to a unit atom at $x=1$. The eighth root of $F_8$ still reads 0.500000. The 256th root is about 0.865878. An arbitrarily small amount of surviving weight can change the limiting threshold.
* For $\nu_R=\delta_1+R^{-2}\delta_{R^{-2}}$, take $R\to\infty$ at fixed depth first. The subsequent root limit is $1/2$. Reversing the limits gives $1$. A condition on the smallest eigenvalue of each torus can discard a valid limiting estimate.

### A whole band can survive the time difference

Take a one-dimensional periodic Gaussian chain as a control with physical period $R$. Write $p=2\pi n/R$ and $x_p=m^2+4a^{-2}\sin^2(pa/2)$. In independent unit-variance Fourier coordinates take diffusion rate $x_p$ on each linear mode. Normalize the field so its covariance has weight $1/(R x_p)$ per frequency. Fix the constant mode to zero for the massless case. This is the linear Gaussian control in reference units. For the increment across $u$ the weight below $b$ is

$$
\frac1R\sum_{0<x_p<b}\frac{4\sin^2(pu/2)}{x_p}.
$$

With $u=1$ and $b=1/4$ this is zero for $m=1$. For $m=0$ the first nonzero pair contributes only about $2/R$. The entire sum converges, as $a\downarrow0$ and then $R\to\infty$, to the positive integral $\pi^{-1}\int_0^{1/2}4\sin^2(p/2)p^{-2}dp$. Every sufficiently small positive threshold retains some weight in the massless case.

| Period | Weight at $a=1/32$ | First pair only |
|---:|---:|---:|
| 32 | 0.124001 | 0.062300 |
| 128 | 0.155050 | 0.015622 |
| 512 | 0.155171 | 0.003906 |
| 2,048 | 0.157114 | 0.000977 |

This linear example tests the spectral logic. The Yang–Mills observable is a matched composite operator in a different probability space.

## Local Wilson calculation

[The Wilson check](wilson.py) uses the fundamental representation of $SU(3)$ and sets $\beta=1$ since the mixed Hessian scales linearly with it. For each temporal plaquette ordered as $U_4(x)U_i(x+\hat4)U_4(x+\hat i)^*U_i(x)^*$, only the second factor begins on the upper time slice. Differentiate it against each of the other three factors on all eight orthonormal Lie algebra directions. The derivative of an inverse link with left variation is $-U^*X$.

The operator norm of each real $8\times8$ mixed block should be at most $1/3$. Summing norms across time, a temporal link has six contributions, a spatial link four. At the identity the row maxima attain $2$ and $4/3$ respectively. This tests the counting in $J=6\beta/N$. The random noncommuting case uses reproducible unitary QR factors with determinant corrected to one. The configurations are test inputs, with no Boltzmann weighting.

With NumPy installed, run `make wilson` for the CPU calculation. To reproduce the GPU comparison on a suitable CUDA 12 installation, the tested environment used Python 3.12 and these package versions.

```sh
python3.12 -m venv .venv-gpu
.venv-gpu/bin/python -m pip install numpy==2.5.5 cupy-cuda12x==14.2.0
make gpu PYTHON=.venv-gpu/bin/python
.venv-gpu/bin/python controls/wilson.py --gpu --side 4
```

The GPU calculates all analytic blocks in complex double precision. NumPy recalculates every block on CPU. The CPU also forms independent central differences on six plaquettes including the periodic seam, using group exponentials and two step sizes for extrapolation. Singular values and row sums are computed on the host. A GPU request fails if CuPy or the device is unavailable.

| RTX 3060 run, 12 Dec 2026 | Blocks per configuration | Largest row, identity | Largest row, noncommuting | Largest finite-difference discrepancy |
|---|---:|---:|---:|---:|
| $4^4$ | 2,304 | 2 | 1.995911814 | $3.27\times10^{-11}$ |
| $8^4$ | 36,864 | 2 | 1.998006535 | $3.49\times10^{-11}$ |

Every CPU/GPU block agreed within absolute tolerance $10^{-13}$. Roundoff and QR conventions may change the last digits. The script permits sides 4, 6 and 8. This is a local derivative check. It cannot certify slow spectral weight, equilibrium sampling, continuum field matching or the mass gap.
