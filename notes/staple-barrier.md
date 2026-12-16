# A sharp barrier for an SU(3) link

**Refinement of the [conditional variance calculation](local-variance.md).**
Keep its [history, observable, metric and limits](matching.md). For $q$
fixed staples, put $S=\frac13\sum_{j=1}^q W_j$, $W_j\in SU(3)$ and
$F(U)=\operatorname{Re}\operatorname{tr}(US)$. The conditional weight
is proportional to $e^{\beta F}$. Any two points in $SU(3)$ admit a
continuous path on which

$$
 F\ \ge\ \min(F_{\rm start},F_{\rm end})-q/12-\eta
 \qquad(\eta>0).
 \tag{1}
$$

The constant $q/12$ is optimal over staple lists for even $q$. The
constraint that $S$ is an average of special unitary matrices matters
for the upper bound. This is a path statement about the conditional
density, with no assertion about the probability of the worst exterior.

## The phase constraint

First take $S$ with distinct positive singular values
$a_1>a_2>a_3>0$. By complex conjugating both $S$ and $U$ if necessary
take $\phi=\arg\det S\in[0,\pi]$. Write $S=Y|S|$ and
$\delta=\pi-\phi$. Each $e^{i\phi/3}Y^{\ast}W_j$ belongs to $SU(3)$.
Multiply by the central element $e^{2\pi i/3}1$ and use the minimum
real trace $-3/2$ on $SU(3)$. This minimum follows by minimizing
$2\cos t\cos s+\cos(2t)$ over eigenangles $t+s,t-s,-2t$. Summing
the trace inequalities gives

$$
 (a_1+a_2+a_3)\cos(\delta/3)\le q/2,\qquad
 a_3\le \frac{q}{6\cos(\delta/3)} .                           \tag{2}
$$

All subsequent steps use only this bound and the determinant phase.

## Connecting maxima

At a local maximum, variations by traceless anti-Hermitian generators
give $US=H+i t1$ for Hermitian $H$ and real $t$. This matrix is normal
and commutes with $S^{\ast}S$, hence diagonal in the right singular basis,
with entries $a_j e^{i\theta_j}$ and $\sum\theta_j=\phi$ modulo $2\pi$.
Every such diagonal choice gives an allowed $U$ by right multiplication
with $S^{-1}$. The three imaginary parts agree. Consequently
$|a_1\cos\theta_1|>|a_2\cos\theta_2|$. Varying the first two angles
oppositely gives $a_1\cos\theta_1+a_2\cos\theta_2\ge0$ at the maximum,
so the principal angle $z=\theta_1$ has $|z|<\pi/2$.

At any fixed $z$ the remaining two angles maximize a nonconstant
sinusoid at a unique pair of circle values depending continuously on
$z$, since $a_2>a_3$. A local maximum already uses this pair. Follow it
as $z$ varies, giving the profile

$$
 F_{\ast}(z)=a_1\cos z+H_{\ast}(z),\qquad
 H_{\ast}(z)=|a_2+a_3 e^{i(\phi-z)}|.
$$

On $[0,\pi]$ this profile increases up to a common maximum and then
decreases, allowing a maximum at zero. Indeed on $0<z<\phi$,

$$
 F_{\ast}'(z)/\sin z=-a_1+
 \frac{a_2a_3}{H_{\ast}(z)}(\sin\phi\cot z-\cos\phi).
$$

The expression in parentheses is positive and nonincreasing and
$H_{\ast}$ increases. For $\phi<z<\pi$ the derivative is negative. This also
settles $\phi=0,\pi$ directly. Thus every local maximum with $z\ge0$
can reach the common maximum along this arc without loss.

For a maximum with $z=-T<0$, the equation $F_{\ast}'(-T)=0$ forces
$\sin(\phi+T)<0$, so $0\le\delta<T<\pi/2$. Move toward zero. Past
$-\delta$ both terms are nondecreasing. Up to that point let $s$ be
the distance travelled and $y=\sin(s/2)$, so $0\le s\le T-\delta$.
The reverse triangle inequality bounds the decrease of $H_{\ast}$ by
$2a_3 y$. The first term gains $2a_1y\sin(T-s/2)$. Since
$\delta+s/2\le T-s/2\le\pi/2$ and $s+\delta\le\pi/2$,

$$
 \sin(T-s/2)\ge\sin(\delta+s/2)
 =y+2\cos((s+\delta)/2)\sin(\delta/2)
 \ge y+\sqrt2\sin(\delta/2).
$$

Put $b=\sqrt2\sin(\delta/2)\in[0,1]$. The net loss is at most
$2a_3 y(1-b-y)\le a_3(1-b)^2/2$. As
$1-\cos(\delta/3)=2\sin^2(\delta/6)\le b^2\le b$,
$(1-b)^2\le\cos(\delta/3)$. Equation (2) gives the promised $q/12$.
From zero continue to the common maximum.

For arbitrary endpoints first reach local maxima within their open
components above their respective values minus an arbitrarily small
slack. Each component is path connected and the maximum on its compact
closure lies inside, since boundary values are at most the cutoff.
Join the two paths at the common maximum. For degenerate $S$ choose
generic matrices $S'$ with $\|S'-S\|_{\rm op}<\epsilon$. The same
trace test with the polar factor and phase of $S'$ gives (2) with
$q/2$ replaced by $q/2+3\epsilon$, because the trace error is at most
$3\epsilon$. The profiles thus have barrier at most $q/12+\epsilon/2$,
and the original and perturbed functions differ uniformly by at most
$3\epsilon$. Choosing both errors sufficiently small proves (1).

## Sharpness and consequence

Take half the staples equal to $1$ and half equal to $e^{2\pi i/3}1$.
Then $S=(q/6)e^{i\pi/3}1$. Along any path from $1$ to $e^{-2\pi i/3}1$,
the matrix $e^{i\pi/3}U$ must acquire an eigenvalue $-1$. Otherwise the
sum of its principal eigenangles would vary continuously from $\pi$
to $-\pi$ while taking only odd multiples of $\pi$ by the determinant.
At that crossing the real trace is at most one, compared with $3/2$
at each endpoint. The loss is at least $q/12$. The result concerns the
path barrier. An optimal finite-coupling Poincaré constant would require a
separate analysis.

Use (1) in the finite-cover comparison in [the variance note](local-variance.md).
The single-link exponent becomes $6/12=1/2$. For a pair delete the
common plaquette, use $5/12$ by tensorization, and restore the
plaquette at cost $3/2$. The new exponent is $23/12$.
For the matched resolvents $v_j$ at fixed $k,j$ and for the squared
norm of the projected fluctuation operator in that note, the respective
powers of $a$ before arbitrarily small slack are

$$
 2-\frac{33}{8\pi^2}=1.58205\ldots,\qquad
 2-\frac{33\cdot23}{48\pi^2}=0.39785\ldots .
$$

Thus these local errors vanish in the ordered limits. The surviving
conditional means still require a dynamical bound.
