# Entropy comparison for spatial averages of arbitrary oscillator waves

28 December 2026. AI-generated working proof. The comparison permits arbitrary line data, and in fact any spatial dimension. The fine measurement is still averaged in space. The general thickness problem is open. No external audit or priority claim is implied.

Write $D(P\Vert Q)$ for relative entropy of probability measures, with natural logarithms. Let

$$
 V_\theta=\exp[-i\theta(-\Delta+|X|^2-d)/2],\qquad
 \rho_\theta=|V_\theta f|^2,\qquad \|f\|_{L^2(\mathbb R^d)}=1 .
$$

Use the full period with probability $d\theta_*=d\theta/(2\pi)$. For a probability density $b$ on $\mathbb R^d$ use

$$
 M_b(\theta,x)=\int b(h)\rho_\theta(x+h)\,dh,\qquad
 G_s(x)=(\pi s^2)^{-d/2}e^{-|x|^2/s^2}.
$$

Densities in space and angle below refer to $dx\,d\theta_*$. Write $M_s=M_{G_s}$ when the subscript is a positive number.

## Three comparisons

For **every** probability density $b$,

$$
 \boxed{\displaystyle
 D(M_1\Vert M_b)\le -2\log\int \sqrt{G_1(h)b(h)}\,dh .}               \tag{1}
$$

This is the order-$1/2$ Rényi divergence of the two kernel laws. The bound is finite even for averages restricted to a measurable set of positive measure, where direct comparison of the two kernel relative entropies could give infinity.

For Gaussian windows define $\omega_r(\phi)^2=r^2\cos^2\phi+r^{-2}\sin^2\phi$. For $0<s<r\le1$ set

$$
 a^2=\frac{1-r^2}{1+r^2}\frac{1+s^2}{1-s^2},\quad
 P_a(\phi)=\frac{1-a^2}{1-2a\cos\phi+a^2},\quad
 K_{r,s}=\int P_a(\phi)G_{\omega_r(\phi)}\,d\phi_* .
$$

Then
$$
 \boxed{\displaystyle
 D(M_{K_{r,s}}\Vert M_s)
       \le d\log\frac{r(1+s^2)}{s(1+r^2)} .}                           \tag{2}
$$

In particular $D(M_r\Vert M_s)\le C_d(1+\log(r/s))$ in this range. At $r=1$ the upper bound in (2) is $d\log((1+s^2)/(2s))$, and the coefficient of $\log(1/s)$ is [sharp](window-sharpness.md). Growth of the full entropy is compatible with the [translation property (V)](README.md), which concerns small likelihood tails.

Here is a version with separate likelihoods at the different shifts. Let $w(\theta,x)$ be measurable and bounded above and below by positive constants. Put

$$
 q_\theta(h)=\int w(\theta,x)\rho_\theta(x+h)\,dx .
$$

Then
$$
 \boxed{\displaystyle
 \left(\int G_1(h)\exp\!\left(-\int \log q_\theta(h)\,d\theta_*\right)dh\right)
       \exp\!\left(\iint M_1\log w\,dx\,d\theta_*\right)\le 1 .}        \tag{3}
$$

One can replace the geometric mean inside the reciprocal by the larger arithmetic mean. In that weaker form the inequality also follows by optimizing (1) in $b$. The angular form comes from allowing a boundary window depending analytically on the angle parameter.

## The window argument

For $z=(q,p)$ put $T_z v(x)=e^{ip\cdot(x-q/2)}v(x-q)$ and $d\nu(z)=dq\,dp/(2\pi)^d$. Take inner products linear in the first variable. Use

$$
 x_\theta=q\cos\theta+p\sin\theta,\qquad
 y_\theta=-q\sin\theta+p\cos\theta .
$$

The rotation law $V_\theta T_z=T_{(x_\theta,y_\theta)}V_\theta$ follows from the oscillator equation. For any fixed unit window $v$, use the scalar analytic function with boundary values

$$
 F_z^v(e^{-i\theta})=\langle V_\theta T_{-z} f,v\rangle .
$$

It is analytic in the disk by the nonnegative oscillator orders. Indeed for the real orthonormal Hermite basis $h_\alpha$, with $h_0=\sqrt{G_1}$, its coefficients at order $n$ are

$$
 \sum_{|\alpha|=n}\langle f,T_z h_\alpha\rangle
                       \langle h_\alpha,v\rangle .
$$

The sum of absolute values of all the individual products is at most one for each $z$. The density $|F_z^v(e^{-i\theta})|^2$ in $d\nu(z)$ has total integral one at each $\theta$, and its pushforward to $x_\theta$ is $M_{|v|^2}(\theta,\cdot)$. In fact after rotation the modulus is that of
$\int (V_\theta f)(x_\theta+h)\overline{v(h)}e^{-iy_\theta\cdot h}\,dh$.
Integrate first in $y_\theta$ by Plancherel. This proof also applies separately at each angle to an angle-dependent window.

Write $\mathcal N=(-\Delta+|X|^2-d)/2$ for the number operator. For $0\le a<1$, put $v'=a^{\mathcal N}v$, interpreting $0^{\mathcal N}$ as ground state projection, and let $B=\|v'\|_2^2>0$. Then $F_z^v(a e^{-i\theta})=F_z^{v'}(e^{-i\theta})$. We prove

$$
 D(M_{b_a}\Vert M_{|v|^2})\le\log(1/B),\qquad
 b_a(h)= B^{-1}\int P_a(\delta)|(V_\delta v')(h)|^2\,d\delta_* .       \tag{4}
$$

For each $z$ form the analytic nonvanishing multiplier $O_z$ with boundary modulus squared $w(\theta,x_\theta)$. Explicitly, in $|\zeta|<1$ take
$$
 O_z(\zeta)=\exp\!\left(
 \frac12\int \frac{e^{-i\phi}+\zeta}{e^{-i\phi}-\zeta}
                 \log w(\phi,x_\phi)\,d\phi_*\right).
$$

Its log modulus squared inside is the Poisson average of the boundary logarithm. Parseval gives
$$
 \iint |F_z^v(a e^{-i\theta})|^2 |O_z(a e^{-i\theta})|^2
                                      \,d\theta_*\,d\nu
       \le \iint w M_{|v|^2}\,dx\,d\theta_* .                         \tag{5}
$$

After dividing the left side of (5) by $B$ and taking the logarithm, Jensen gives a lower bound by the integral of $\log |O_z|^2$ in the normalized interior density. Use the Poisson formula for this logarithm, putting $\phi=\theta+\delta$ for the angle of the boundary test. At fixed $\theta,\delta$ the pushforward of $|F_z^{v'}(e^{-i\theta})|^2 d\nu$ by $x_\phi$ is precisely
$M_{|V_\delta v'|^2}(\phi,\cdot)$, allowing the window to have squared norm $B$. Indeed apply $V_\delta$ to **both** entries in the defining inner product, then use the marginal identity at $\phi$. This rotation explains the mixture in (4).

Thus
$$
 \iint M_{b_a}\log w
       \le \log\iint w M_{|v|^2} + \log(1/B).
$$
Taking the supremum over the bounded positive tests gives (4) by the variational formula for entropy. For example take the ratio of densities clipped between $1/N$ and $N$, assigning $N$ on any singular part. The integral against the second density tends to at most one, and the negative logarithmic part against the first is integrable by $-x\log x\le 1/e$ on $[0,1]$ relative to the second density. This proves the needed direction also at infinite entropy.

Take $a=0$ and $v=\sqrt b$ to prove (1). For (2) take $v=\sqrt{G_s}$. In one dimension the expansion coefficients in the even Hermite basis are
$$
 \langle \sqrt{G_s},h_{2j}\rangle
   =\sqrt{\frac{2s}{1+s^2}}\,
         \frac{\sqrt{(2j)!}}{2^j j!}
                 \left(\frac{s^2-1}{1+s^2}\right)^j .
$$
Odd coefficients vanish. This follows by integrating the Hermite generating function against the Gaussian. Thus the displayed choice of $a$ gives $v'=\sqrt B\sqrt{G_r}$ with $B=[s(1+r^2)/(r(1+s^2))]^d$, by tensor products. The oscillator rotation of this Gaussian has density $B G_{\omega_r(\delta)}$. This follows from the Gaussian propagator and the lens change of variables in [the oscillator notes](oscillator.md), or by taking the characteristic function of the quadrature $X\cos\delta+D\sin\delta$. This proves (2).

To compare with the single width $r$, fold the Poisson density modulo $\pi$. The resulting density relative to uniform angle on a half-period is
$$
 \big(\lambda^2\cos^2\phi+\lambda^{-2}\sin^2\phi\big)^{-1},
             \qquad \lambda^2=\frac{r^2-s^2}{1-r^2s^2}\le r^2 .
$$

In tangent coordinates this is a Cauchy law of scale $\lambda^2$. On $|\tan\phi|\le\lambda^2$, of probability $1/2$, one has $r\le\omega_r(\phi)\le\sqrt2 r$. Thus $K_{r,s}\ge c G_r$ for $c=2^{-1-d/2}$. For any mixture $P=cP_1+(1-c)P_2$,
$cD(P_1\Vert Q)\le D(P\Vert Q)+\log 2$. Indeed the difference between the weighted sum of divergences and the mixture divergence is at most the binary entropy, by domination of each weighted part by $P$. Apply this to the spatial mixture. This gives the stated bound for $M_r$.

## An angular outer factor at every spatial displacement

To prove (3), allow a measurable family of bounded scalar analytic functions $A_h(\zeta)$ with a common bound. Take
$$
 F_z(e^{-i\theta})=
     \int (V_\theta T_{-z} f)(h)\sqrt{G_1(h)} A_h(e^{-i\theta})\,dh .
$$

These functions are still analytic in the disk with their $L^2$ boundary values. To see this use a finite Hermite expansion for $T_{-z}f$ first. Its time powers are nonnegative. Approximation in spatial $L^2$ is uniform under rotation, and the factors have uniformly bounded spatial $L^2$ norm after multiplication by $\sqrt{G_1}$. In particular
$$
 F_z(0)=\langle f,T_z h_0\rangle\int G_1(h) A_h(0)\,dh .
$$
Use the multiplier $O_z$ in (5), now evaluating at zero. Jensen against the probability $|\langle f,T_z h_0\rangle|^2d\nu$ gives

$$
 \left|\int G_1 A_h(0)\,dh\right|^2
          \exp\!\left(\iint M_1\log w\right)
 \le\int G_1(h)\int q_\theta(h)|A_h(e^{-i\theta})|^2d\theta_*\,dh .     \tag{6}
$$

The right side uses the same rotated Plancherel formula, since the varying window is independent of the center $z$. All outer factors here have bounded log modulus. Their boundary values may be taken by $L^2$ limits on radii increasing to one, using Parseval and boundedness, with measurable versions on the product by Fubini. The boundary moduli follow by Poisson convergence.

Let $Q(h)=\exp\int\log q_\theta(h)d\theta_*$. Choose the outer factor with boundary modulus squared $1/(Q(h)q_\theta(h))$ and positive constant coefficient, by the same formula as for $O_z$. It satisfies $A_h(0)=1/Q(h)$ and the required uniform bound. Substitution into (6) and cancellation prove (3).

## Consequences

**Many translations of the same event.** Take $w=1+(B-1)1_E$ with $B\ge1$, and write $\alpha=\iint_E M_1$ and $p_\theta(h)=\int_{E_\theta}\rho_\theta(x+h)\,dx$. Then

$$
 \int G_1(h)
   \exp\!\left[-\int\log(1+(B-1)p_\theta(h))\,d\theta_*\right]dh
                   \le B^{-\alpha}.                                 \tag{7}
$$

For $0<\delta<1$, the Gaussian probability of shifts with
$\int p_\theta(h)d\theta_*\le\delta$ is at most $2\delta^\alpha$, by Jensen with $B=1/\delta$. For $0<\beta<1$, the probability of shifts on which $p_\theta(h)\le\delta$ during an angular fraction at least $1-\beta$ is at most $2\delta^{\alpha-\beta}$ by the same choice. Both statements allow $E$ to depend on $f$. A single shift such as zero is exceptional under this test.

**Contraction at a Gaussian window.** Let $H$ have density $G_1$, let $\Theta$ be uniform, and draw $X$ conditionally with density $\rho_\Theta$ independently of $H$. Put $Y=X-H$. For every real mean-zero $k\in L^2(G_1)$,

$$
 \mathbb E\,|\mathbb E[k(H)\mid\Theta,Y]|^2\le
                       \tfrac12\mathbb E\,|k(H)|^2 .                  \tag{8}
$$

Take bounded $k$ first and put $b=(1+\epsilon k)G_1$ in (1). The ratio $M_b/M_1$ is $1+\epsilon\mathbb E[k(H)\mid\Theta,Y]$. The coefficient of $\epsilon^2$ on the left of (1) is half the squared norm on the left of (8), while on the right of (1) it is one quarter of $\mathbb E|k(H)|^2$. This proves (8) by expansion and then by $L^2$ approximation. The constant is sharp for $f=h_0$ and $k(h)$ equal to the first Euclidean coordinate, since then the conditional mean is $-Y_1/2$.

**Choice of scale.** For an event $E$ of $M_r$ mass $\alpha>0$, (2) and the mixture comparison give
$$
             \iint_E M_s\ge
              \exp[-C_d(1+\log(r/s))/\alpha].
$$
This follows by applying the two-set entropy inequality to $E,E^c$ and bounding the binary entropy by $\log 2$. Similarly (1) bounds the measurement against any kernel supported on a set of shifts with positive Gaussian probability. Taking the conditional Gaussian on that set costs the logarithm of its inverse probability. This is related to the compact-window argument in [Moving windows and intermittent observation](../../../papers/moving-windows.tex).

The singular kernel at zero displacement is excluded in (1), and the right side of (2) diverges at $s=0$. The [refocusing examples](theta-tail.md) preclude a uniform finite divergence there. The [finite checks](../../../checks/plane-line/check_window_entropy.py) cover the identities and two calibrations.
