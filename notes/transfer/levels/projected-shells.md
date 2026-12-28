# Variation of the line projections of a shell

28 December 2026. AI-generated working proof. The estimates here concern projections of the intensity. The planar thickness problem remains open. There is no claim of external audit or priority.

Consider a plane wave function with Fourier support near a large circle. Integrate its intensity on parallel lines and then translate the resulting one-dimensional density. Averaged over orientations, the change in total variation has a bound involving the **width** of the shell, independent of its radius. The same argument works with a constant magnetic field. As a consequence, balanced angular masks have small compression to a whole band of Landau levels. Its dimension in the level index can tend to infinity even at a fixed radial width.

## Statement

For $z=(q,p)$ write $Jz=(-p,q)$, $D=-i\nabla$ and

$$
 \mathcal H_\sigma=(D+\sigma Jz/2)^2,\qquad
 n_\theta=(\cos\theta,\sin\theta),\quad m_\theta=Jn_\theta,
 \qquad d\theta_*=\frac{d\theta}{2\pi}.
$$

Write $\mathbb E_\theta$ for integration over a full period in this probability measure. Use Lebesgue area for the moment. Define the Radon transform and the projected density by

$$
 \mathcal R_\theta h(s)=\int_{\mathbb R}h(sn_\theta+y m_\theta)\,dy,
 \qquad P_\theta b=\mathcal R_\theta(|b|^2).
$$

**Theorem.** Suppose $R\ge W>0$, $|\sigma|\le W^2$ and

$$
 \|(\mathcal H_\sigma-R^2)b\|_2\le A RW\|b\|_2 .                     \tag{1}
$$

For $d>0$,

$$
 \boxed{\displaystyle
 \mathbb E_\theta\sup_{|h|\le d}
 \|P_\theta b(\cdot+h)-P_\theta b\|_{L^1(ds)}
 \le C(1+A)^2\min(1,(Wd)^{1/3})\|b\|_2^2 .}                       \tag{2}
$$

The supremum can be taken over a countable dense set by translation continuity. We take the domain in (1) to be the graph closure from Schwartz functions. The nonmagnetic case applies to all $L^2$ inputs supported in $R-W\le|\xi|\le R+W$ in frequency, with $A=3$ by Plancherel. Smaller radii can be included by replacing $R$ by $W$ and increasing the absolute constant.

For example, let $0\le g(\theta,s)\le1$ have average $\eta$ on every cell $[j\ell,(j+1)\ell)$ at almost every angle. With $a(z)=\mathbb E_\theta g(\theta,z\cdot n_\theta)$, we have

$$
 \left|\int(a-\eta)|b|^2\,dz\right|
       \le C(1+A)^2(\ell W)^{1/3}\|b\|_2^2 .                         \tag{3}
$$

In fact one can put the absolute value around the spatial integral at each individual angle before taking its average. Replace $P_\theta b$ by its cell means. The integrated absolute error is bounded by $\ell^{-1}\int_{-\ell}^\ell\|P_\theta b(\cdot+h)-P_\theta b\|_1\,dh$. With an extra angular multiplier $\beta\in L^2(d\theta_*)$, Cauchy–Schwarz and the trivial bound give an error at most $C(1+A)(\ell W)^{1/6}\|\beta\|_2\|b\|_2^2$.

## A local Fourier estimate

Use $\widehat F(p)=\int e^{-ip\cdot z}F(z)\,dz$ in this section, where $p$ now denotes a vector. Fix a smooth multiplier $\Pi_\lambda$ in the scalar variable $s$, with symbol $\chi(\xi/\lambda)$ for a smooth function supported on $1/2\le|\xi|\le2$. Suppose $F$ is supported in a disk of radius three. For every $R\ge1$ and $\lambda\ge1$,

$$
 \mathbb E_\theta\|\Pi_\lambda P_\theta F\|_1
 \ \lesssim\ \lambda^{-1/3} B^2,\qquad
 B^2=\int_{\mathbb R^2}(1+(|p|-R)^2)|\widehat F(p)|^2\,dp .          \tag{4}
$$

The implicit constant can depend on $\chi$. Translate the disk to the origin. Outside $|s|\le4$ the left integral costs $O_N(\lambda^{-N})\|F\|_2^2$ for each $N$ by the convolution kernel and the support before filtering. From now on we only estimate the interval $|s|\le4$. The assertion follows from the uniform $L^1$ multiplier bound for $\lambda\le 2^{12}$, so assume $\lambda>2^{12}$.

Let $G$ be the sharp truncation of $F$ in frequency to $||p|-R|\le\lambda^{1/3}$. Replacing $F$ by $G$ costs $O(\lambda^{-1/3})B^2$ even globally, by Cauchy–Schwarz on the difference of the intensities and the $L^1$ multiplier bound. We will not use a support bound for $G$ in physical space. By the Fourier slice formula, the only pairs in the scalar transform of the filtered projection are

$$
 p,\quad p'=p-\omega,\qquad
 \omega=\xi n_\theta,\qquad \lambda/2\le|\xi|\le2\lambda ,             \tag{5}
$$

with both vectors in the truncated annulus. More precisely the transform, apart from the multiplier and a fixed Fourier constant, is $\int\widehat G(p)\overline{\widehat G(p-\omega)}\,dp$. This follows by Fubini on $|G|^2$ and Plancherel on the modulated inner product. In particular the formula holds for sharp $L^2$ truncations.

### Nearly parallel pairs

There are no pairs if $R<\lambda/8$. If $R\ge\lambda/8$, both radii are between $R/2$ and $2R$. Write $p_n=p\cdot n_\theta$, $p_m=p\cdot m_\theta$ and similarly for $p'$. Subtracting the squared radii and using $p_m=p'_m$ gives

$$
 \max(|p_n|,|p'_n|)\le \lambda+4R\lambda^{-2/3}.                      \tag{6}
$$

If $R\ge\lambda^{4/3}$, both vectors necessarily belong to the strip $|p_n|\le5R\lambda^{-1/3}$. For each $\theta$ retain just that part of $\widehat G$ to form $G_\theta$. The entire filtered projection equals $\Pi_\lambda P_\theta G_\theta$ by (5). Its $L^1$ norm is at most a constant times $\|G_\theta\|_2^2$. The angular average of this squared norm is $O(\lambda^{-1/3}) B^2$, since any vector of length at least $R/2$ lies in the rotating strip for at most that fraction up to a constant.

For $\lambda/8\le R\le8\lambda$, instead split at $|p_m|=R\lambda^{-1/3}$. There are no mixed terms in (5), because the two transverse coordinates agree. The contribution within this strip has the same angular $L^1$ bound as above. In its complement,

$$
 \frac{|\det(p,p')|}{|p||p'|}
 =\frac{|\xi||p_m|}{|p||p'|}\ \gtrsim\ \lambda^{-1/3}.                \tag{7}
$$

In the remaining case $8\lambda<R<\lambda^{4/3}$, (6) gives $|p_n|\le R/4$ and hence $|p_m|\ge R/3$. All pairs satisfy (7) since $\lambda/R\ge\lambda^{-1/3}$.

### The transverse contribution

Call $I(\omega)$ the Fourier integral in (5) restricted to the pairs still to be estimated. The restriction depends only on $\omega$, as the possible opposite choices of $n_\theta$ give the same strip. Put $w(p)=1+(|p|-R)^2$. The map

$$
 p\ \longmapsto\ (|p|,|p-\omega|)
$$

has at most two preimages since two circles with distinct centers meet in at most two points. Its absolute Jacobian is the left side of (7). Therefore the integral of $1/(w(p)w(p-\omega))$ over the remaining pairs is at most $C\lambda^{1/3}$, using the integrable weight $1/(1+s^2)$ in each radius about $R$. By Cauchy–Schwarz,

$$
 |I(\omega)|^2\le C\lambda^{1/3}\int
 (w|\widehat G|^2)(p)(w|\widehat G|^2)(p-\omega)\,dp .
$$

Plancherel in the scalar coordinate and polar coordinates $\omega=\xi n_\theta$ bound the squared $L^2(ds\,d\theta_*)$ norm of this filtered contribution by

$$
 C\lambda^{-1}\int |I(\omega)|^2\,d\omega
       \le C\lambda^{-2/3} B^4.
$$

Cauchy–Schwarz on $|s|\le4$ proves (4). The compact support was used before truncating the annulus and again in the choice of the interval for this last step. An $L^2$ bound on the entire scalar line would not by itself control the desired $L^1$ norm there.

## From local to global

Scale $z$ by $W$, replacing $b$ by $W^{-1}b(\cdot/W)$, $R$ by $R/W$ and $\sigma$ by $\sigma/W^2$. It suffices to take $W=1$, $|\sigma|\le1$ and $R\ge1$, with translation bound $d$ in the new units. First use Schwartz inputs.

Take a real smooth partition $\sum_j\chi_j^2=1$ on unit lattice cells, each function supported in a disk of radius three around its center $z_j$, with bounded derivatives and overlap. For example normalize translates of a single bump positive on the centered unit square by their pointwise square sum to power $1/2$. Let $A_0(z)=\sigma Jz/2$ and

$$
 F_j(z)=e^{iA_0(z_j)\cdot z}\chi_j(z)b(z).
$$

Then $\sum_j|F_j|^2=|b|^2$, and

$$
 \sum_j\|(-\Delta-R^2)F_j\|_2^2
 \lesssim \|(\mathcal H_\sigma-R^2)b\|_2^2+
            \|(D+A_0)b\|_2^2+\|b\|_2^2 .                             \tag{8}
$$

Indeed after the phase is removed the free derivative is $D+A_0(z_j)$. Replace it by $D+A_0(z)$ plus the difference, bounded with bounded derivatives on the support. Expanding the square, the additional terms and the derivatives of $\chi_j$ require at most one covariant derivative. Sum by finite overlap. Also $\|(D+A_0)b\|_2^2=\langle\mathcal H_\sigma b,b\rangle$. Since $||p|-R|\le ||p|^2-R^2|/R$, (8) yields

$$
 \sum_j B_j^2\lesssim \|b\|_2^2+R^{-2}\|(\mathcal H_\sigma-R^2)b\|_2^2
                   \lesssim(1+A)^2\|b\|_2^2 ,
$$

where $B_j$ is from (4) for $F_j$. Thus (4) sums with this last budget, even for an arbitrarily large support. Apply the result to a smooth dyadic decomposition with a low piece of radius two and annular pieces at $\lambda=2,4,8,\ldots$. Each annular contribution to an $L^1$ translation difference costs at most $C\min(1,\lambda d)$ times its $L^1$ norm, uniformly for $|h|\le d$, by convolving with a smooth frequency cutoff equal to one on the band. Use the analogous estimate for the low piece from its kernel. Sum the geometric series to obtain (2). The averaged $L^1$ summability gives reconstruction, also seen by convergence of the low-pass truncations. The bounds with the displayed graph norm pass to the closure by $L^1$ convergence of the intensities. This proves the theorem.

## Growing bands of oscillator windows

Take $\sigma=1$ and now use $d\nu=dq\,dp/(2\pi)$, dividing the projected densities by $2\pi$ accordingly. In the notation of [the single-level estimate](landau.md), let
$S_n f(z)=\langle f,T_z h_n\rangle$, $T_z h(x)=e^{ip(x-q/2)}h(x-q)$, where $h_n$ are normalized real Hermite functions and the inner product is linear in the first entry. The ranges of $S_n$ are mutually orthogonal and their sum is the full space. In fact the map from a two-variable kernel $K(x,y)$ to
$\int e^{-ip(x-q/2)}K(x,x-q)\,dx$ is unitary by changing variables and applying Plancherel. On $f(x)h_n(y)$ it gives $S_n f$.

By differentiation $\mathcal H_1 S_n f=(2n+1)S_n f$, since $D_q-p/2$ gives $ih_n'$ under the integral and $D_p+q/2$ multiplies $h_n$ by $-(x-q)$. First take Schwartz $f$ and then approximate in $L^2$, using the eigenvalue for graph convergence. Let $\mathcal P$ project onto all the levels satisfying

$$
                 |\sqrt{2n+1}-R|\le W,\qquad 1\le W\le R .
$$

The range satisfies (1) with $A=3$. Hence in operator norm,

$$
                     \|\mathcal P(a-\eta)\mathcal P\|
                      \lesssim(\ell W)^{1/3}.                         \tag{9}
$$

In particular the bound does not involve the number of levels, which can have order $RW$. It is a compression estimate for a real multiplier, so the diagonal form estimate (3) suffices.

There is an equivalent line description. For $b=\sum S_n f_n$ in this band let $V_\theta=\exp(-i\theta(D^2+X^2-1)/2)$ on the line, with $X$ multiplication by the spatial variable. Then the normalized projection is

$$
 P_\theta b(s)=
   \int\left|\sum_n e^{in\theta} (V_\theta f_n)(x) h_n(x-s)\right|^2dx .
$$

This follows by rotation covariance of the displacements and Plancherel in the transverse coordinate. In particular for any unit $f$ and any unit $v=\sum c_n h_n$ in this band take $f_n=\overline{c_n} f$. The density

$$
 P_\theta b(s)=\int |V_\theta f(x)|^2|V_\theta v(x-s)|^2\,dx
$$

has the averaged translation bound (2), and its measurement by $g$ differs from $\eta$ by $O((\ell W)^{1/3})$. This holds for arbitrary phases in the superposition. It still uses the second intensity.

## A stronger multiplier assertion would fail

One cannot simply remove the left projection in (9). Here is an example for fixed sufficiently large $W$, with $\ell\to0$. Use $R\to\infty$ and set

$$
 b_R(q,p)=c R^{1/4}e^{iRq}\phi(q)\psi(\sqrt R p)
$$

for fixed nonzero smooth compactly supported factors and the constant $c$ making the norm one in $d\nu$. We have $\|(\mathcal H_1-R^2)b_R\|_2\le C R$. Indeed the twice differentiated carrier gives $R^2 b_R$, the remaining terms of the free Laplacian cost $O(R)$ by scaling, and the magnetic coefficients are bounded on this support. By the orthogonal decomposition above, $\|(1-\mathcal P)b_R\|_2\le C/W$ since every excluded eigenvalue differs from $R^2$ by at least $WR$.

Take $\ell=R^{-1/8}$, $d=R^{-1/4}$ and $\eta=1/2$. Where $|\cos\theta|\ge1/2$ put
$k_\theta(s)=\cos(2\pi s/(d\cos\theta))$ and elsewhere put $k_\theta=0$. Take $g$ equal to $1/2$ plus one quarter of $k_\theta$ minus one quarter of its mean on the cell of length $\ell$ containing the argument. Thus $0\le g\le1$ with the required means. The cell correction is $O(d/\ell)$. On the support of $b_R$,

$$
 a(z)-1/2=\tfrac16\cos(2\pi q/d)+O(d/\ell+R^{-1/2}/d)
$$

since the angular proportion retained is $2/3$ and $|p\tan\theta|=O(R^{-1/2})$ there. Consequently $\|(a-\eta)b_R\|_2\to1/(6\sqrt2)$ by the vanishing of the oscillatory integral against $|\phi|^2$. Choosing a sufficiently large fixed $W$ proves the claim by the triangle inequality. In contrast, on any **single** level [the earlier multiplier theorem](landau.md) controls this stronger norm.

Thus (9) allows coherent use of many levels on both sides of a linear form. It does not control arbitrary products of the potential with an input in the band, or remove the second intensity in the line formula. The unaveraged observation problem remains open.

[Finite checks](../../../checks/plane-line/check_projected_shells.py) cover the strip alternatives, the Jacobian and the Landau calculation.
