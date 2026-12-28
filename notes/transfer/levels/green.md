# A regularized disk criterion for the missing translation bound

Note, December 27, 2026. This is an equivalence to the unresolved sufficient estimate (V).

Use the notation of the lens transform section in [translation.md](translation.md). Write
$\rho_\theta=|V_\theta f|^2$, $m_\theta=G*\rho_\theta$ with $G(x)=\pi^{-1/2}e^{-x^2}$. The Husimi probability density is $Q(z)=|\langle f,D_z h_0\rangle|^2/(2\pi)$ against area on the plane $z=(q,p)$. All input norms are one. For finite Hermite sums put

$$
F_z(w)=\sum_{j\ge0}\langle D_{-z}f,h_j\rangle h_j(0)w^j,\quad
 K(a)=\pi^{-1}e^{-|a|^2},\quad
 B_z(w)=\int_{\mathbb R^2} K(a)|F_{z+a}(w)|^2\,da.
$$

For $0<s\le1$ set

$$
C_f(s)=\int Q(z)\int_{|w|<1}\frac{\log(1/|w|)}{2\pi}
 \Delta_w\log\frac{B_z(w)}{|F_z(w)|^2+sB_z(w)}\,dA(w)\,dz .
$$

Then (V) is equivalent to

$$
\lim_{L\to\infty} L^{-1}\sup_{f\ \mathrm{finite\ Hermite}} C_f(e^{-L})=0. \tag{D}
$$

The degree is unrestricted at each fixed $L$.

## Boundary formulation

By the fixed spatial cutoff in [phase.md](phase.md), local (V) is equivalent to uniform transfer of vanishing measurement on arbitrary measurable sets under convolution of the density with the uniform law on $[-1,1]$ on the global unit free slab. This implies transfer under any fixed Gaussian by iteration and truncation as in [translation.md](translation.md).

This global property is equivalent to the full-angle version for $(\rho_\theta,m_\theta)$. On $|\theta|\le\pi/4$, $t=\tan(\theta)/2$ runs over the centered unit interval. The Jacobian and its inverse stay bounded. The transformed Gaussian in free coordinates is $\cos\theta\,G(x\cos\theta)$, bounded below by a fixed positive multiple of the uniform kernel and above by a fixed multiple of a wider Gaussian. Restricting oscillator transfer to this arc gives free transfer. Conversely cover a period by four such arcs and absorb the starting rotations into the initial data. It suffices to test normalized finite Hermite sums since the error in either measurement is at most twice the norm error.

Use the probability $m_\theta dx\,d\theta/(2\pi)$ denoted by $m$, write $R=\rho_\theta/m_\theta$, and define

$$
J_f(s)=\int\log\frac1{R+s}\,dm .
$$

Transfer is equivalent to uniform vanishing of $m\{R<d\}$ as $d\downarrow0$. Indeed the indicated set has original measure at most $d$, while on its complement the smoothed measure is bounded by $1/d$ times the original measure. The negative part of the logarithm integrates to at most $1+s$ since $\int R\,dm=1$. The positive part for $s=e^{-L}$ is within $\log 2$ of $\min(L,\log^+(1/R))$. Thus transfer is equivalent to $\sup_f J_f(e^{-L})=o(L)$. For necessity split at any fixed logarithmic threshold and then increase the threshold. For sufficiency use $\{R<e^{-L}\}$ at this same $L$.

## The center error costs a constant

The Hermite identities give $|F_z(0)|^2=2\sqrt\pi Q(z)$ and $|F_z(e^{-i\theta})|^2=\rho_\theta(q\cos\theta+p\sin\theta)$. The projections of $Q$ and $K$ on this coordinate are $m_\theta$ and $G$, respectively. The boundary average of the logarithm in $C_f$, integrated against $Q$, is therefore $J_f$. Green's formula gives

$$
J_f(s)=C_f(s)+\int Q(z)\log\frac{(K*Q)(z)}{Q(z)+s(K*Q)(z)}\,dz.
$$

For finite Hermite input the explicit exponential times polynomial formula makes $F_z$ entire. All fixed derivatives on the closed disk grow at most polynomially in $z$ since the real exponential factor is at most one. Hence $B_z$ is smooth and positive there. In the interior positivity follows because the displacement orbit of the nonzero evaluation vector has nonzero squared integral by Plancherel. On the circle it follows from the Gaussian convolution. The logarithms of the numerator and denominator are subharmonic as logarithms of squared Hilbert norms. Each integrated Green mass is finite by its boundary-minus-center formula. At fixed $s,f$, the absolute boundary and center logarithms are $O_{s,f}(1+|z|^2)$, since a fixed bounded interval captures positive mass uniformly over the compact angle orbit and the convolution kernels are Gaussian.

The center correction lies between $-\log(3/2+s)$ and zero. Indeed $Q(z)=(2\pi)^{-1}e^{-|z|^2/2}|P((q-ip)/\sqrt2)|^2$ for a polynomial $P$. At $z+a$ absorb the extra linear exponential in $a$ into a holomorphic factor in the translated complex coordinate. For each circle of displacements, the mean of the squared modulus of that product is at least its value at the center. Hence

$$
(K*Q)(z)\ge Q(z)\int K(a)e^{-|a|^2/2}\,da=\tfrac23 Q(z).
$$

The upper bound on the correction is Jensen's inequality against the probability $Q$. This proves (D).

## The first missing cancellation

Writing $Y=|F_z|^2/B_z$, away from zeros the Laplacian inside the disk integral is

$$
\frac{Y}{Y+s}\Delta\log B_z-
             \frac{sY}{(Y+s)^2}|\nabla\log Y|^2 .
$$

The difference extends continuously through isolated zeros. If the function is identically zero for an exceptional center, the regularized logarithm is constant there and its Laplacian is zero. Such centers have zero $Q$ mass. Taking only the first term leaves possible growth with the Hermite degree. A bound for the unregularized reverse entropy would suffice. Criterion (D) needs only sublinear growth after regularization. Its failure would disprove (V). The exceptional events of a failure would still have to be turned into thick moving slices to disprove the original problem.
