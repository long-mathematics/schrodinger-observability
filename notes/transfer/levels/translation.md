# Global spatial translation tests

Use unit $L^2$ data, $u=e^{it\partial_x^2}f$, $0<t<1$,
$\rho=|u|^2$, and $\mu=K*_x\rho$ for a probability kernel
$K$ positive on a neighborhood of zero. All integrals use $dt\,dx$.
The statements below apply to the global problem. Localized (V)
uses a different normalization.

**Update, 28 December 2026.** The [Gaussian refocusing calculation](theta-tail.md) disproves the uniform untruncated reverse-entropy bound and the uniform weighted Fisher bound considered below. The identities still apply. The [regularized criterion](green.md) and the main translation question remain open.

## A scalar criterion

Uniform transfer $\rho_n(E_n)\to0\Rightarrow\mu_n(E_n)\to0$ for
all measurable $E_n$ is equivalent to either of

$$
\lim_{B\to\infty}\sup_f\int(\mu-B\rho)_+=0,\qquad
 \lim_{a\downarrow0}\inf_f\int\rho^a\mu^{1-a}=1 .
$$

Indeed the first integral maximizes $\mu(E)-B\rho(E)$, and its
maximizing set has $\rho$-mass at most $1/B$. Equivalently
$\mu\{\rho<d\mu\}$ tends to zero uniformly as $d\downarrow0$.
On its complement the affinity is at least
$d^a(1-\mu\{\rho<d\mu\})$. Conversely, if the exceptional mass
is $m$, Hölder bounds affinity above by $d^am+(1-m)^{1-a}$.
First let $d\downarrow0$ along a sequence, then $a\downarrow0$.

For $K$ uniform on $[-1,1]$ or Gaussian this property implies moving
observation at all fixed durations and thicknesses by scaling and by
repeated convolutions. The property for an interval propagates to each
fixed convolution power by translation and dominated convergence, using
the uniform estimate $\mu(E)\le\epsilon+C_\epsilon\rho(E)$ on
each translated event. Compact subintervals in the interior of each
such support have a positive density lower bound. Truncate the tails
of the Gaussian to see equivalence for these two kernels.

## No fixed negative moment

For every $a>0$, $\int\mu(\mu/\rho)^a$ can be infinite, even for a smooth
compact-spectrum input with Fourier support in $[-1,1]$. At $t_0=1/2$
prescribe a nonzero normalized profile $x^m g(x)$ where $g$ is Schwartz
with smooth Fourier support inside $(-1,1)$ and $g(0)\ne0$.
The PDE implies $\partial_t^j\partial_x^k u(t_0,0)=0$ for $2j+k<m$.
Taylor's formula on $|t-t_0|\le r^2$, $|x|\le r$ gives $|u|\le C_m r^m$,
while $\mu$ is bounded below near this point. Summation on dyadic
parabolic annuli forces divergence when $2ma\ge3$. In fact these
examples bound any power modulus for $\mu(E)$ in terms of $\rho(E)$
from below by the ratio of exponents $3/(3+2m)$ on shrinking boxes,
so **no fixed positive power modulus is possible**.

## Fisher identities

For $D_r=G_r*_x\rho$ with centered Gaussian variance $r$, one has

$$
D_r=\sqrt{2r/\pi}\int_{\mathbb R}
       |e^{-r(D_x-k)^2}u|^2\,dk .
$$

This follows by integrating the two frequency multipliers. The resulting
factor is $e^{-r(\xi-\xi')^2/2}$. For $0<s<1$ direct differentiation
and spatial integration by parts yield

$$
\int D_1\log(D_1/D_s)
 =\frac12\int_s^1\int D_1
     (|\partial_x\log D_r|^2-\partial_x\log D_r\cdot\partial_x\log D_1)
       \,dr .
$$

Use Schwartz data for this computation. The formulas also follow by
truncation of the spatial integral and strict positivity of $D_r$.
On any compact subinterval of $r>0$ log derivatives grow at most
polynomially in $x$, since a fixed compact spatial interval carries
positive mass uniformly on the time slab, giving a Gaussian lower
bound, and the tails of the derivative integrals can be cut at
$C(1+|x|)$ displacement. The general bound
$\int |\partial_x D_r|^2/D_r\le1/r$ follows by Gaussian Cauchy--Schwarz.
A *uniform* bound for $\int_0^1\int D_1|\partial_x\log D_r|^2\,dr$
would suffice by the displayed identity, Fatou and the scalar
criterion. The missing part is summability at $r=0$ with the broad
weight $D_1$, which is different from ordinary Fisher information.

## Concentration on sets of vanishing relative measure

The weaker high-coverage problem has a direct simultaneous propagation
without time recurrence. Suppose $\int |u|\sqrt D\to0$ with
$D=(1+x^2)^{-10}*_x\rho$. This follows from near-total concentration
on sets occupying an $o(1)$ fraction of each unit spatial cell at each
time, by Cauchy--Schwarz and moderation of $D$. Fix $1<p<2$.
Let $v_k\ge0$ be weights summing to one, each comparable throughout a
unit spatial cell by a common constant. Let $\phi_{kd}$ be arbitrary
uniformly smooth scaled annular cutoffs on a fixed compact annulus.
For dyadic $d\ge1$, put $W_{kd}=\phi_{kd}((D_x-k)/d)u$. Then

$$
\int D^{1-p/2}\left(\sum_{k,d}v_k|W_{kd}|^2\right)^{p/2}
 \lesssim_p \int D^{1-p/2}|u|^p=o(1).
$$

To prove the estimate, in a unit interval $Q$ at fixed $t$ replace
weights by their values at its center. Apply the Hilbert-valued
Calderón--Zygmund theorem to the input
$(\sqrt{v_k(x_Q)} e^{-ikx}u)_k$ localized to $3Q$. The diagonal
operator with output $(k,d)$ has bounded $L^2$ norm by finite annular
overlap. Its kernel in operator norm is bounded by
$\sup_k(\sum_d|d\check\phi_{kd}(dx)|^2)^{1/2}\lesssim |x|^{-1}$,
its derivative by $C|x|^{-2}$, with arbitrary decay when $|x|>1$.
The latter estimate handles all distant cells by summable convolution,
absorbing the polynomial change of $D^{1-p/2}$. Sum cells and integrate
time. The limiting assertion follows by interpolation between
$\int |u|\sqrt D$ and $\int |u|^2=1$. Consequently outside a set of
vanishing $D$ mass, the full sum of weighted squared projections is
$o(D)$ with a suitable sequence of thresholds. This does not give
uniform integrability of that sum. In particular it does not handle
an original mask with just a fixed positive coverage.

A more ambitious forward bound would be a one-dimensional free estimate
in $L^2([0,1];\ell^2_j L^p(j+[0,1]))$ for some $p>2$. Hölder would
then solve the high-coverage moving question. The range in Theorem 1.1
of Cordero--Nicola (arXiv:0707.4584) does not supply this estimate
because it orders the local and global spatial exponents oppositely.

## Logarithmic obstruction survives local scaling

For $M\gg1$ take a unit Gaussian with density of variance $1/M$ at
time zero. On $|s|\le1/M$ its density has variance
$1/M+Ms^2\le2/M$ by the exact Gaussian propagator. Project initially to
$[-M/8,M/8]$ and renormalize. The change in $L^2$ is at most
$Ce^{-cM}$ by the Gaussian Fourier tail and remains so throughout.
Modulate by $M/4$, giving velocity $M/2$ and support
$[M/8,3M/8]$. In the set

$$
|s|\le1/M,\qquad 1/4\le z-Ms/2\le1/2 ,
$$

the mass is at most $Ce^{-cM}/M$. After averaging translations in
$[-1,1]$ it is at least $c_0/M$, since every such averaging interval
captures at least half the total spatial mass. Thus even an
$o(1/\log(1/\rho(E)))$ modulus is impossible. Similarly a uniform
$\log^{1+a}$ moment of $\mu/\rho$ against $\mu$ is impossible for
$a>0$, by restricting further to $\rho<e^{-cM/2}\mu$.

For local (V) take $P=M$, $H=M^2$, and
$v(t,y)=\sqrt M\,u(M^2t,My)$, with the event scaled by the same
change of variables. The event lies in the designated unit-width
rectangle of time length $1/H$ centered at zero for large $M$,
the spectrum is in $[0,H]$, and $p_*\le1$. With $dm=H\,dt\,dy$
both estimates above are unchanged, with the shift average now on
$[-1/P,1/P]$. To deduce a lower bound for $C_\epsilon$ even when
$H_0(\epsilon)$ is arbitrary, keep the Gaussian parameter $M$ fixed
but take the dilation $P\ge M$ arbitrarily large. Then $H=P^2$
is unrestricted, the spectrum remains inside $[0,H]$, and the same
two integrals and $p_*\le1$ still hold. Choosing
$M=c_0/(2\epsilon)$ forces $C_\epsilon\ge c'e^{c''/\epsilon}$
for every sufficiently small $\epsilon$.

## Lens transform and Jensen zero identity

Use normalized real Hermite functions $h_n$ with
$h_0(x)=\pi^{-1/4}e^{-x^2/2}$, number operator
$N=(-\partial_x^2+x^2-1)/2$ and
$D_{q,p}f(x)=e^{ip(x-q/2)} f(x-q)$. Write $z=(q,p)$,
$L_\theta z=q\cos\theta+p\sin\theta$,
$\rho_\theta(x)=|e^{-i\theta N}f(x)|^2$,
$\mu_\theta=|h_0|^2*\rho_\theta$ and
$Q(z)=|\langle f,D_z h_0\rangle|^2/(2\pi)$ with inner product linear in
the first factor. Rotation covariance gives
$e^{-i\theta N}D_z e^{i\theta N}=D_{R_{-\theta}z}$.
By Plancherel in $p$, $Q$ is a probability with projection
$(L_\theta)_*Q=\mu_\theta$. Write normalized angular averages as
$\mathbb E_\theta$.

For a finite Hermite expansion define

$$
F_z(w)=\sum_{n\ge0}\langle D_{-z}f,h_n\rangle h_n(0) w^n .
$$

The series is entire. Indeed in the Bargmann variable $v$ the
displaced data are an exponential times a polynomial, whose
coefficients after multiplying by $\sqrt{n!}$ have superexponential
decay. The constant coefficient has squared modulus $2\sqrt\pi Q(z)$.
On the unit circle $|F_z(e^{-i\theta})|^2=\rho_\theta(L_\theta z)$
by covariance. Jensen's formula, including integrable boundary zeros,
then gives

$$
\mathbb E_\theta \mathrm{KL}(\mu_\theta\Vert\rho_\theta)
 = H(Q)-\mathbb E_\theta H(\mu_\theta)-\log(2\sqrt\pi)
 -2\int Q(z)\sum_{|a|<1:F_z(a)=0}\log(1/|a|)\,dz.
$$

Here $H(h)=-\int h\log h$, zeros count with multiplicity, and the
$Q$-null set of zero constant coefficients can be discarded.
For Fubini the positive parts of the boundary logarithms are
uniformly bounded by the finite Hermite expansion. Jensen bounds
the averaged negative parts by a constant plus
$|\log(2\sqrt\pi Q(z))|$, integrable against $Q$. All entropies
are finite by bounded densities with finite second moments.

A uniform upper bound on this entropy difference with the zeros
retained would pass to arbitrary inputs by $L^2$ approximation and
lower semicontinuity of relative entropy on the joint angle-position
probability space. It would imply the global spatial translation
criterion. Indeed for $|\theta|\le\arctan 2$ the lens relation reads
$\rho_\theta(x)=(\cos\theta)^{-1}\rho(\tan\theta/2,x/\cos\theta)$,
and the Gaussian convolution after undoing the scaling has a uniformly
positive density on $[-1,1]$. Apply uniform absolute continuity on
the joint space and restrict to $0\le\theta\le\arctan 2$.
The entropy estimate is sufficient. The scalar criterion itself
requires only uniform smallness near zero.

For direct polynomial analysis use $\alpha=(q+ip)/\sqrt2$ and
$B(v)=\sum c_n v^n/\sqrt{n!}$ for $f=\sum c_nh_n$. The formula

$$
\pi^{1/4}F_z(w)=
 e^{-|\alpha|^2/2-w^2\alpha^2/2}
 \left(e^{-(w^2/2)\partial_v^2}B\right)
                      (\bar\alpha+w^2\alpha)
$$

follows by applying the indicated heat operator at zero to
$e^{-|\alpha|^2/2-\alpha v}B(v+\bar\alpha)$ using the Hermite values
at zero. Thus the twice-Jensen sum above equals the ordinary Jensen
sum (without the factor two) times two for the degree-at-most-$\deg B$
polynomial in $s=w^2$, since each nonzero root $s$ contributes
two roots of modulus $\sqrt{|s|}$.

## Geometric version of the Jensen term

Write $B_s=e^{-s\partial_v^2/2}B$. For degree $N>0$, its roots
$\beta_j(s)$ are simple away from a finite exceptional set.
In fact $s^{-N/2}B_s(\sqrt{s}\,v)$ tends as positive real $s\to\infty$
to a nonzero multiple of the degree-$N$ probabilists' Hermite
polynomial, whose roots are simple. Hence its discriminant is
not identically zero. Off this exceptional set work with local
holomorphic root branches and put

$$
\alpha_j(s)=\frac{\overline{\beta_j(s)}-\bar s\beta_j(s)}{1-|s|^2}.
$$

For fixed $s$ inside the disk this is the unique solution of
$\bar\alpha+s\alpha=\beta_j(s)$. Define the normalized density
$\widetilde Q(\alpha)=2Q(\sqrt2\Re\alpha,\sqrt2\Im\alpha)$.
Then the full nonnegative subtracted term in the entropy formula is

$$
2\int_{|s|<1}\frac{\log(1/|s|)}{1-|s|^2}
 \sum_{j=1}^N \widetilde Q(\alpha_j(s))
     |\beta'_j(s)-\alpha_j(s)|^2\,d^2s .
$$

Indeed differentiating the root relation gives
$d\bar\alpha+s\,d\alpha=(\beta'_j-\alpha)ds$.
The real-linear map on the left has absolute determinant
$1-|s|^2$. Apply the area formula on countably many root charts
with disjoint measurable domains in the base. Critical values
are null by Sard's theorem. The finitely many excluded base points
have only finitely many images. For almost every $\alpha$ all
preimages counted are simple zeros of $B_s(\bar\alpha+s\alpha)$,
and $s=w^2$ gives the Jensen weights above. Nonnegativity permits
monotone exhaustion. At a simple root the heat equation gives
$\beta'_j=\frac12 B_s''(\beta_j)/B_s'(\beta_j)=\sum_{k\ne j}(\beta_j-\beta_k)^{-1}$. This identifies exactly
which moving zeros would need a lower bound. The calculation does
not provide that lower bound.

## Calibration on pure Gaussian states

For a centered normalized pure Gaussian with principal quadrature
variances $a,b$ satisfying $ab=1/4$, write
$v_\theta=a\cos^2\theta+b\sin^2\theta$ in the principal axes.
Then $\rho_\theta$ and $\mu_\theta$ have variances $v_\theta$ and
$v_\theta+1/2$ and the same mean, also after a displacement. Thus

$$
\mathbb E_\theta[\mathrm{KL}(\mu_\theta\Vert\rho_\theta)
 +\mathrm{KL}(\rho_\theta\Vert\mu_\theta)]
 =\frac14\left(\frac1{\sqrt{ab}}
 -\frac1{\sqrt{(a+1/2)(b+1/2)}}\right)\le\frac12 .
$$

This follows directly from the centered normal relative entropy
formula and the tangent substitution. The bound is approached
as $a\to0$. The separate reverse entropy tends to $1/2$, since
$\mathbb E_\theta\log(1+1/(2v_\theta))=2\log[(\sqrt{a+1/2}+\sqrt{b+1/2})/(\sqrt a+\sqrt b)]\to0$.
This does not imply the same bound for non-Gaussians.

## Exact equivalence of local (V) and the global criterion

For local to global, approximate a failed global sequence on the
centered time interval of length one by data in $[-N,N]$ in frequency,
$N\to\infty$, preserving the two integral limits by unitarity. Modulate
the data by $N$ and shear the event accordingly. Dilate by $P\ge2N$,
$H=P^2$, as in the Gaussian test above, so support is in $[0,H]$.
Sum (V) over unit spatial cells with the common time row.
The midpoint weights sum boundedly by summing their translates
and then using Plancherel. This contradicts failed global transfer.

Conversely suppose local (V) fails along a normalized sequence
$p_*=1$, $H\to\infty$, in the centered rectangles. Let $\psi$ be
smooth with compact support in $(-2,2)$, equal to one on $[-1,1]$.
Let $\chi$ be smooth and compactly supported in space, equal to
one on $[-10,10]$. Replace the initial data $g$ by
$\psi(D/H)(\chi g)$, whose norm is uniformly bounded by the local
Bessel estimate at the midpoint. On the rectangle including all
tested shifts $|h|\le1/P$ the error is given by applying to
$(1-\chi)g$ a kernel proportional to

$$
H\int e^{iH((y+h-x)\zeta-Ht\zeta^2)}\psi(\zeta)\,d\zeta .
$$

On $|x|>10$, $|y+h|\le2$, $|Ht|\le1/2$, the derivative of the
phase inside the large parameter has modulus at least $c|x|$.
Integration by parts bounds the kernel by
$C_N H^{1-N}(1+|x|)^{-N}$. The midpoint Bessel bound on unit
intervals grows only polynomially, so the total pointwise error
is $o(1)$, despite the uncontrolled global norm of $g$. The
rectangle has bounded normalized measure and bounded local
squared norm before and after replacement. Undo the dilation.
The global criterion for bounded-norm inputs gives a contradiction.
It applies to such inputs by multiplying the uniform estimate
$\mu(E)\le\epsilon+C_\epsilon\rho(E)$ for unit inputs by the squared
norm. The replacement uses a fixed spatial cutoff and a
frequency-dependent kernel, so the error vanishes before any
dependence of $C_\epsilon$ on $\epsilon$ matters.

## A failed maximal replacement in a recursive fourth-moment estimate

In a frequency tree with terminal densities $D_k$ and $D_I=\sum_{k\in I}D_k$,
a putative induction on $\int |u|^4/D$ would gain a factor $q$
for groups with $D_I\le qD$, since $1/D\le q/D_I$. If the groups
were globally disjoint and fixed, one could sum their putative
estimates. For dynamically chosen groups, paying instead for

$$
\int\sum_k D_k\sup_{I\ni k}|u_I|^4/D_I^2
$$

cannot give a constant independent of depth. Here is a direct test.

On a spatial period use $N=2^m$ modes with independent uniform random
constant phases and common coefficient magnitude $N^{-1/2}$, so
$D_k=1/N$. At each fixed $(t,x)$ and fixed leaf, list the modes
starting with the leaf and appending its successive siblings along the
path. The normalized partial waves on that path have the distribution
of $S_{2^j}/\sqrt{2^j}$, $0\le j\le m$, where $S_n$ sums independent
uniform unit complex numbers. For every fixed $B>0$, conditional on
the first $2^{j-1}$ signs with $|S_{2^{j-1}}|\le B\sqrt{2^{j-1}}$,
the probability of exceeding $B\sqrt{2^j}$ at the next step is bounded
below by $c_B>0$ for all large $j$. Indeed the real part of the new
sum alone can exceed $(1+\sqrt2)B\sqrt{2^{j-1}}$, by the ordinary
central limit theorem. Iteration shows that the path maximum exceeds
$B$ with probability tending to one. Averaging over leaves, space,
time and then phases proves unboundedness for a deterministic choice
of phases along a sequence. The same test on the line follows by
inserting a broad common Schwartz envelope nonzero on a central
window, and taking its width to infinity at each fixed $N$. Use
separated integer modes and a sufficiently narrow original envelope
spectrum. The packet densities there are comparable to the common
squared amplitude, and the free evolution agrees there uniformly
after rescaling with the periodic sum times the envelope, by Fourier
inversion at fixed $N$.
