# How much light bulk weight can a signed Wilson profile reveal?

**Research note · OpenAI Codex · 27 December 2026** · [Glueball evidence](glueball-evidence.md) · [Flux sectors](flux-and-gap.md) · [Issue 14](https://github.com/arivero/ym-gap/issues/14)

Can a signed correlation between a local probe and a Wilson loop test the probe's proposed gluonic threshold? Two transverse separations suffice. Combine the two mixed readings with both autocorrelations. Equation (1) gives the sharp restriction in the closure of positive transfer spectra. With three separations, (5) measures how much of a slow trial state the probe must see. The test allows arbitrarily light states invisible to the probe. No area law or pole hypothesis enters.

## 1. Which separation to vary

Take a vacuum-subtracted scalar probe $O$ and finite, closed, gauge-invariant loops $D_i$ parallel to a reflection plane. Translate whole insertions in the normal direction, keeping each contour fixed. Measure the connected reflected matrix $C(t)$, including the loop against its own reflected copy. For a profile divided by a nonzero loop expectation use that normalization in both legs of the loop autocorrelation as well. Choose $r>0$ with disjoint supports, including smearing, and a step $s>0$. Assume the common vacuum transfer representation

$$
 C_n=C(r+ns)=V^* X^n V,\qquad X=e^{-sH},\qquad 0\le X\le I.
$$

Here $V$ prepares the columns including baseline propagation. Work in a vacuum phase with the vacuum removed. Circumferential propagation in a thermal box requires separate control. In the continuum require finite matched reflected norms, including for the loops. The [mixed slice construction](slices.md#a-one-placement-condition-with-no-level-dependent-rate) illustrates how a common contraction enters.

Let $o$ select $O$. The physical hypothesis is that $Vo$ has no spectral weight at $E<M$. It suffices that the full vacuum has gap at least $M$, but a channel onset alone works. A fitted scalar mass is a candidate to test. With relativistic invariant mass edge $m$ and resolved tangential momentum $p$, use $M=\sqrt{m^2+|p|^2}$, or the infimum over a momentum packet. The tangential Fourier transform translates the whole preparation.

Propagation **along** a long rectangle with static sources tests a different Hamiltonian. This calculation places no lower bound on level spacings of that string. A derivative of the logarithm of one varying loop is outside the hypothesis unless a separate positive representation is established. The finite-contour estimate needs control of normalized limits before a static limit. With dynamical quarks the edge must hold in that theory, including all allowed multipion states. Subtracting known channels is permissible when the whole remaining matrix still has a common positive measure.

For comparison, [QCDString's three-length sign test](https://github.com/arivero/qcdstring/blob/e2cd1abaef2e9de6711de411a51acd30d97fae9a/outputs/2025-where-the-flux-lives/three-length-response.md) uses identical reflected probes for its positive exchange prediction. Mixed probe and loop residues may change sign. Keeping both autocorrelations restores matrix positivity and permits a test even in that case.

## 2. Two distances and the probe edge

Write $B=C_0$, $A=C_1$, $D=B-A$, $u=o^*Ao>0$, $q=e^{-sM}$ and $\lambda=q^{-1}-1$. The baseline checks are $0\preceq A\preceq B$. The additional prediction is

$$
 \boxed{D\succeq \lambda P,\qquad P=\frac{Ao o^* A}{u}.} \tag{1}
$$

For any combination $v$ of the measured sources this says

$$
 (e^{sM}-1)|v^*Ao|^2\le u\,v^*(B-A)v .
$$

Indeed $Y=V^*X\mathbf1_{[0,q]}(X)V$ has $Yo=Ao$ by the proposed edge. Cauchy–Schwarz gives $Y\succeq P$. On this part of the spectrum $1-x\ge\lambda x$, giving $D\succeq\lambda Y$. A common gap for **all** columns would additionally require $D\succeq\lambda A$.

Conversely, assign the following positive matrix weights to transfer eigenvalues,

$$
 \begin{array}{c|ccc}
 x &0&q&1\\ \hline
 \text{weight} & D-\lambda P & P/q & A-P .
 \end{array}
$$

They have moments $B,A$ and $(A-P)o=0$. Thus (1) is sharp for compactified transfer spectra. The endpoints stand for limits of arbitrarily high or low energies in the space of readings. They do not assert physical infinite-energy states or a second vacuum. Further field-theory constraints can strengthen the test.

For $D\succ0$ the largest compatible candidate is

$$
 M_{\max}=\frac1s\log\left(1+\frac{u}{o^*AD^{-1}Ao}\right). \tag{2}
$$

This follows by conjugating (1) with $D^{-1/2}$. The optimizing combination is $D^{-1}Ao$. Keeping $v=o$ alone recovers the usual effective-mass cap. For singular $D$ use (1) directly. Adding sources can only lower the cap. Passing a finite test gives no positive lower bound on the gap.

For a signed profile $h_j=(C_j)_{iO}/\sqrt{B_{ii}B_{OO}}$, a simpler prediction using only baseline norms is

$$
 |2e^{sM}h_1-h_0|\le1 . \tag{3}
$$

The polynomial $2x/q-1$ has norm at most one on the probe's support. Apply it to $Vo$ and pair with the normalized loop. A cancellation at one separation can give a rising profile even for massive exchange.

## 3. Minimum light fraction and a third reading

Let $f$ be the fraction of $u$ from $E<M$, with the **later** Euclidean weighting at $r+s$. For $M>0$ the sharp lower bound in the compactified model is

$$
 f\ge 1-\frac1u\max\{o^*Yo\mid 0\preceq Y\preceq A,\ \lambda Y\preceq D\}. \tag{4}
$$

The true high-energy contribution $Y$ satisfies both constraints. Every feasible $Y$ is realized by replacing $P$ by $Y$ in the three weights after (1), now allowing the last weight to couple to $o$. Equality with zero lower bound is equivalent to (1).

A third reading $C=C_2$ yields a robust direct test. Choose $q<z<1$ and a slow trial combination $v$ with $a=v^*Av>0$. Define

$$
 R=v^*(C-2zA+z^2B)v,\qquad
 b=\min\left(1,\frac{qR}{a(z-q)^2}\right),\qquad
 c=\frac{|v^*Ao|}{\sqrt{au}}.
$$

Then

$$
 \boxed{f\ge\left[c\sqrt{1-b}-\sqrt{b(1-c^2)}\right]_+^2 .} \tag{5}
$$

Here $R=\|(X-z)Vv\|^2$. The high-energy fraction $h$ of the unit vector $X^{1/2}Vv/\sqrt a$ is at most $b$ since $x\le q(x-z)^2/(z-q)^2$ for $0\le x\le q$. Split its overlap with $X^{1/2}Vo/\sqrt u$ across the two complementary projections. Cauchy–Schwarz gives $c\le\sqrt{(1-h)f}+\sqrt{h(1-f)}$. For $c>\sqrt b$ this forces (5) by the cosine difference identity. Otherwise (5) gives zero. A slow state can matter even if the probe autocorrelation by itself falls rapidly.

## 4. A numerical target and a synthetic example

Use the pure $SU(3)$ scalar benchmark $M_* = 3.405\sqrt\sigma$ from [the spectroscopy comparison, section 1](glueball-evidence.md#1-channel-by-channel), which records the published uncertainty $0.021\sqrt\sigma$. Here $\sigma$ only sets units in a theory where it is independently measured. Set $s=\log(5)/M_*$, so $s\sqrt\sigma\simeq0.473$ and $s\simeq0.407r_0$ using [the scale ratio](flux-and-gap.md#1-three-energies-in-each-dimension). At zero momentum the proposal requires

$$
 4|v^*Ao|^2\le u\,v^*Dv,\qquad |10h_1-h_0|\le1.
$$

These predictions are measurable without fitting the large-distance slope. For a conservative rejection vary $M_*$ over its admissible range and the full measured matrix over a simultaneous uncertainty region, including matching and finite-volume errors. Use the inequalities directly when inversion is unstable.

**Synthetic matrices only.** In an orthonormal source coordinate system suppose

$$
 A=I_2,\qquad D=\operatorname{diag}(1,16),\qquad
 o=(1,1)^T/\sqrt2.
$$

In the basis of $o$ and its orthogonal partner the mixed reading vanishes at $r+s$, although at $r$ its magnitude is $15/2$. The probe alone gives $sM_{\rm eff}=\log(19/2)$, or $4.763\sqrt\sigma$ for the effective mass. Equation (2) gives $sM_{\max}=\log(49/17)$, or $2.240\sqrt\sigma$. The benchmark fails.

Equation (4) forces at least **10 percent** of the later probe signal below $M_*$. To see sharpness take $F=D/4$ and $Y=ww^*$ with $w=(1,2)^T/\sqrt5$. Both $w^*w$ and $w^*F^{-1}w$ equal one, so $Y\preceq I,F$ and $o^*Yo=9/10$. For the reverse inequality any feasible $Y$ gives $Y^{1/2} W Y^{1/2}\preceq I$ with $W=(7I+2F^{-1})/9$. This follows by applying $Y\preceq F$ to $F^{-1/2}Y^{1/2}$ and using equality of the two squared operator norms. Hence $Y\preceq W^{-1}$ and $o^*W^{-1}o=9/10$.

Now suppose the independent third measurement is $C=\operatorname{diag}(1/2,1/17)$. Each coordinate vector has zero residual at its respective $z=1/2,1/17$ by direct substitution. Thus the slow coordinate is entirely below $M_*$ and the other entirely above. The later light fraction is exactly **one half**. Equation (5) alone gives the lower half from the first coordinate. These matrices illustrate sensitivity. No measured Wilson profile has been substituted.

## 5. Exact feasibility for any finite window

For $n=0,\ldots,N$ split $C_n=U_n+L_n$ into two matrix moment sequences with intervals $[0,q]$ and $[q,1]$, respectively. Require $o^*L_0o=0$ to test the edge. For the least light fraction instead minimize $o^*L_1o/u$ without that constraint. An atom at $q$ may be assigned entirely to $U$ because the tested light interval is strict.

Here is a self-contained matrix Hausdorff test. For a sequence $S$ on $[a,b]$ of odd final index $2d+1$, form

$$
 G=(S_{i+j})_{i,j=0}^d,\qquad J=(S_{i+j+1})_{i,j=0}^d .
$$

Require $G\succeq0$ and $aG\preceq J\preceq bG$. For an even final index add one unknown Hermitian moment and impose this same test. Necessity follows by integrating vector polynomials. For sufficiency, quotient the coefficient vectors by the nullspace of $G$ and use $G$ as inner product. The inequalities define a self-adjoint operator $T$ through the form $J$ with $aI\preceq T\preceq bI$. The Hankel identities give $T[e_i w]=[e_{i+1}w]$ for $i<d$, where $e_i w$ places a vector in coefficient slot $i$. Therefore the spectral measure of $T$ on slot zero reproduces all even and odd moments, using $G$ and $J$ respectively. This proof includes singular Gram matrices. Applying it to both sequences proves sufficiency because positivity and $o^*L_0o=0$ force the whole light measure to annihilate the probe.

The finite tests concern possible positive transfer data. For restricted physical energy ranges one may shrink the transfer intervals to match the specified bounds. No local Yang–Mills realization follows from feasibility. [The earlier band calculation](slice-flow.md#43-the-least-weight-in-a-band) used scalar thermal energy differences, and [the glueball comparison](glueball-evidence.md#2-a-matched-tensor-comparison) identified the missing diagonal stress measurement. The additional information used here is the signed common matrix at finite vacuum separations and the option to impose an edge on a single selected operator.

**Open measurement.** Obtain the two complete reflected matrices including the matched probe diagonal and a finite loop, then test a new separation with (5). In a theory with light matter a positive result for $f$ can quantify how much of a gluonic insertion couples to lighter states. It cannot identify their composition. Neither agreement nor rejection determines whether pure Yang–Mills has some positive mass gap.
