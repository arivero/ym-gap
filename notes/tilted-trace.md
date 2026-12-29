# Physical Wilson box estimate and the tilted trace argument

Research handoff, 29 December 2026. **The pure four-dimensional $SU(3)$ mass gap remains open.** This note gives an inequality for the actual Wilson transfer with a spatial translation. The [subsequent proof](diagonal-pressure.md) carries out the proposed comparison of the two orientations and gives a power saving over spatial volume under a fixed reference cube bound. The last section below records the original proposal.

The [source comparison](../reference/wilson-provenance.md#where-the-diagonal-argument-comes-from) gives the earlier shifted-trace, Gaussian and reflection constructions. The calculation in (1)–(3) uses a relative entropy difference along the actual translated bridge.

## Target on the original trajectory

Use the positive Wilson law with action $\beta\sum_p(1-\operatorname{ReTr}U_p/3)$ and the same returning coupling $\beta_{a,R}$ on every comparison box at a given cutoff. Set $b=\beta/3$. For one admissible physical T, take even $n=T/a$, spatial sides $2n$, time length n or $2n$. Let P denote the transfer divided by its Perron value and $Z_n=\operatorname{Tr}P^n$. A ground state transform to a Markov operator gives identical traces. The [one-box calculation](box-purity.md) needs
$$
 \liminf_R\liminf_{a\downarrow0}\big(2\log Z_n-\log Z_{2n}\big)
 \le \log(20/19).
$$
Take the fine limit first on common matched histories. Under the separated-word and phase-support hypotheses of that calculation this implies a positive edge at least $1/(5T)$. The estimate concerns the full thermal trace, including neutral excitations.

The [one-direction proof](crossing-screening.md) and [two-direction proof](two-direction-screening.md) bound the error from integrating out link variables while retaining the winding sectors. The [sparse separator](sparse-wilson-separator.md) gives exact conditional independence from the distant exterior using four-dimensional coarse path products, exceptional local observations and a random mask. Its (2) and (8) give absolute errors tending to zero at fixed physical size. The remaining information in physical units is unbounded by those arguments. In particular a small cost per native site can be much larger than the allowed error per physical volume. The existing [fixed-time estimate](far-information.md) gives order $S^3$ for the log trace on spatial side S at an admitted fixed physical temperature.

## A finite-cutoff bound for a displaced trace

Fix the two spectator periods and the remaining spatial period. Let $U_j$ translate by j sites along that spatial period. Write $p_l(x,y)$ for the nonnegative symmetric kernel of $P^l$ relative to an invariant reference measure, and
$$
 F(t,j)=\operatorname{Tr}(P^t U_j),\qquad Z(t)=F(t,0).
$$
Use integer lengths in this section. The argument requires nonnegative kernels, a positive semidefinite transfer and a commuting translation preserving the reference measure. The ordinary Wilson transfer has these properties. For clarity write $F=F(t,j)$, $U=U_j$, choosing the sign of j so the closing endpoint is $Ux$. At $0<l<t$ put
$$
 A_l=p_l(x,y),\quad B_l=p_{t-l}(Ux,y),\quad
 H_l(x,y)=\sqrt{A_l B_l},\quad q_l=H_l^2/F,\quad
 D_l=\mathbb E_{q_l}\log(A_l/B_l).
$$
The square is pointwise and $q_l$ is a probability density in both arguments jointly. Relative entropy against $A_l^2/Z(2l)$ and $B_l^2/Z(2t-2l)$ gives
$$
 -\log[Z(2t-2l)/F]\ \le\ D_l\ \le\ \log[Z(2l)/F].                \tag{1}
$$
The log ratio weighted by $A_l B_l$ is integrable by a constant times $A_l^2+B_l^2$.

Let $d\ge1$ and $l+d<t$. For each l, symmetry of $p_d$ and the arithmetic-geometric mean give
$$
 J_l(d)=\int H_l(x,y)p_d(y,z)H_l(x,z)\,dx\,dy\,dz\le F(t+d,j).
$$
The mixed terms in the arithmetic mean integrate to the indicated longer trace by the semigroup law. Cauchy in the positive $P^d$ form gives the same upper bound when the last factor is $H_{l+d}(x,z)$. Now use the genuine bridge density
$$
 Q(x,y,z)=p_l(x,y)p_d(y,z)p_{t-l-d}(Ux,z)/F .
$$
Its $(x,y)$ and $(x,z)$ marginals are $q_l$ and $q_{l+d}$. Dividing the mixed integral by F and applying Jensen against Q yields
$$
 \log\frac{F(t+d,j)}{F(t,j)}\ \ge\ \tfrac12(D_{l+d}-D_l).        \tag{2}
$$
The gain is that the right side telescopes. Take $l_0=\lceil t/4\rceil$ and $N=\lfloor(\lfloor3t/4\rfloor-l_0)/d\rfloor\ge1$. Sum (2) at $l=l_0+id$ for $0\le i<N$. By (1) and monotonicity of the ordinary trace,
$$
 \boxed{\quad \log F(t,j)\le
 \frac{N}{N+1}\log F(t+d,j)+
 \frac{1}{N+1}\log Z(\lfloor t/2\rfloor).\quad}                    \tag{3}
$$
When the endpoints divide exactly the second weight is $2d/(t+2d)$. This transfers an upper bound at a later commensurate length to earlier integer lengths. The loss is proportional to the fractional mesh separation for small $d/t$. A direct appeal to log convexity of $J_l$ for the needed lower estimate would reverse the inequality. The two distinct bridge positions in (2) avoid that error.

## Where the bound is needed

There are two exact transfer orientations in the time and first spatial plane. The usual one uses the coordinate axes. The other uses steps $(1,1)$ and $(1,-1)$ of length $\sqrt2 a$. Use staggered layers at $t+x=k$. Reflection crosses some plaquettes in two triangular paths A and B. Split their weight with standard Gaussian measure on the 18 real matrix coordinates:
$$
 e^{-3b+b\Re\operatorname{tr}AB^\dagger}
 =\int e^{-3b+\sqrt b A\cdot z} e^{-3b+\sqrt b B\cdot z}\,d\gamma(z).
$$
A layer keeps the transverse links and these Gaussian labels. The product of a half transfer and its reflection gives the positive full diagonal step. The Gaussian factors also preserve positivity of the kernels needed in (2). Keep all scalar normalizations when exchanging orientations.

At axial periods $(s,j),(0,S)$ with $S=M j$ the same lattice has basis $(s,j),(Ms,0)$. Exchanging the axes and removing the unitary translation gives, in Perron-normalized traces with the spatial size as subscript,
$$
 \log F_{Mj}(s,j)\le \log Z_{Ms}(j)+M^{-1}\log Z_{Mj}(Ms).        \tag{4}
$$
Indeed the correction from the two Perron values is bounded by the ordinary rectangular partition on sides $Ms,Mj$, using the Perron lower bound on one transfer and the full trace on the other. The common bare coupling is essential.

In addition, when $S=N(s+j)$, subtract N copies of $(s,j)$ from $(0,S)$. The resulting vector $(-Ns,Ns)$ is purely spatial for the diagonal transfer. The short vector has diagonal time $(s+j)/2$ and spatial displacement $(s-j)/2$. This equality is for the raw partition and requires the appropriate parities. To pass between allowed slopes, (3) permits the **next larger** commensurate time to supply an upper bound. One proposed ordering is to fix a large spatial multiplicity M, choose j approximating the desired physical length in mesh units and divisible by twice all the finitely many needed N, and use $s_N=j(M/N-1)$. Near $s=j$ the fractional spacing is $O(1/M)$. First send the mesh to zero for this fixed M. The bounds used in this interpolation must hold uniformly for the rounded rectangles.

## First calculation to resume

The following is a proposed route, not a proved subvolume bound.

1. For a fixed spatial displacement j the function $f(z)=\operatorname{Tr}(P^z U_j)/Z(t/2)$ is bounded by one on $\Re z\ge t/2$ at the finite cutoff. Omit the null space in complex powers. On the half-plane cut along $[t,2t]$, the harmonic measure of the cut seen from $Kt$, $K>2$, is at least $1/(2K)$. For example put $u=z/t-1/2$ and use the barrier $\frac14\int_{1/2}^{3/2}\log|(u+y)/(u-y)|\,dy$. It vanishes on the vertical boundary and at infinity, is at most one on the cut, and has the indicated lower bound at the evaluation point. Apply the subharmonic maximum principle to $\log|f|$.
2. With $j=4t$ in native units, (4) makes the loss on the cut proportional to the ordinary hot log density if a positive residual entropy density persists. The harmonic estimate would then force at least a loss linear in the small displacement fraction $4/K$ at the large evaluation period, in either transfer orientation. Check continuum interpolation using the mesh limit at fixed spatial volume. A small additive error on $f$ is not a small error on the log density if volume is taken first.
3. At $s=j$ the axial cylinder is an unshifted diagonal cylinder. Try using the preceding linear loss for $s$ near j with diagonal displacement fraction $|s-j|/(s+j)$. The spatial-volume factor between the two descriptions at matched periods is $\sqrt2\,s/(s+j)$. If a maximal positive residual density were attained in the diagonal orientation, the axial log magnitude at this point would have to meet an upper bound dropping by a multiple of $|s/j-1|$ on both sides, after subtraction of a smooth linear term. Reverse the roles if necessary. A bounded subharmonic function cannot attain such a sharp maximum along the interior real line. Compare on upper and lower half-disks with the Poisson extension of the negative absolute value on the diameter. Near the vertex the gain in the normal direction is of order $r\log(1/r)$, against an $O(r)$ outer-boundary cost. Then use the circle mean inequality. The missing step is a **uniform implementation on the Wilson traces** with the correct volume factors and errors, including the passage from commensurate slopes by (3).
4. Work with the same bulk subtraction for both orientations at fixed bare parameters and spectator periods. A boundary-to-volume comparison can identify the infinite-plane bulk constants at a fixed cutoff. Using its cutoff-dependent surface cost directly in the physical limit would be unjustified. Track Perron corrections using aligned rectangles and the fixed-time trace estimates. The finite torus identities above do not by themselves establish a uniform physical shape law.

A reduction from $O(S^3)$ to $o(S^3)$ for the thermal log trace would be a genuine gain, but the one-box bound requires absolute smallness. If that first gain is obtained, quantify the rate and address the remaining interacting contribution. Do not assume that covariance of the vacuum sector controls the full thermal trace.
