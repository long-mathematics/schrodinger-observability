# Initial angular orders of the holomorphic detector multiplier

28 December 2026. AI-generated working proof. This treats arbitrary measurable balanced detectors and arbitrary line data through a range of angular orders that grows as the mesh decreases. The example below shows the scale at which the approximation can fail. The full observability problem remains open. No external audit or claim of priority is implied.

## Statement

Use the [oscillator notation](magnetic.md), in dimension one, with $d\theta_*=d\theta/(2\pi)$, $d\nu=dq\,dp/(2\pi)$, and
$$
 (x_\theta,y_\theta)=(q\cos\theta+p\sin\theta,-q\sin\theta+p\cos\theta),
       \qquad z=(q,p).
$$
Let $0\le g(\theta,x)\le1$ be measurable, with $g(\theta+\pi,x)=g(\theta,-x)$ and with mean $\eta$ in each lattice interval of length $\ell\le1$ at almost every angle. Take the analytic function $G_z(w)$ of $|w|<1$ with real part the Poisson extension of $g(\theta,x_\theta)$ in $w=e^{-i\theta}$ and real value at zero. Write $S_n f(z)=\langle f,T_z h_n\rangle$ for the Hermite window transforms with inner product linear in the first variable, and
$$
 F_z(w)=\sum_{n\ge0}h_n(0) S_n f(z)w^n,\quad
 h=h_0(0)=\pi^{-1/4},\quad
       h_{2j}(0)=h(-1)^j\sqrt{c_j},\qquad c_j=4^{-j}\binom{2j}{j}.
$$

The boundary trace of $F_z$ is $(V_\theta T_{-z} f)(0)$ for finite Hermite data. Only the interior series and its coefficients are needed for general unit $L^2$ data.

Let $0\le R<1$, $s^2=(1-R^2)/(1+R^2)$ and
$$
 H_s(\theta,z)=\frac{\sqrt{1-R^4}}{h^2}|F_z(R e^{-i\theta})|^2.
$$

This is a probability density in $z$ at every angle. We prove
$$
 \boxed{\displaystyle
   \iint H_s(\theta,z)\,|G_z(R e^{-i\theta})-\eta|^2\,d\nu\,d\theta_*
                  \le C (\ell/s)^{1/2},\qquad \ell\le s\le1 .}        \tag{1}
$$

This includes the harmonic conjugate, with the phase at the disk center fixed as above. In particular, if $[w^j]$ denotes coefficient extraction, for fixed real $L$ one has
$$
 \boxed{\displaystyle
 \sum_{j=0}^N\|[w^j]\,(e^{LG_z(w)}-e^{L\eta})F_z(w)\|_{L^2(d\nu)}^2
       \le C_L \sqrt N\,(\ell\sqrt N)^{1/2},
             \qquad 1\le N\le\ell^{-2}.}                              \tag{2}
$$

The same holds with $e^{LG_z}-e^{L\eta}$ replaced by $G_z-\eta$. Since the squared norm sum for $F_z$ itself is comparable to $\sqrt N$, this is a relative approximation through **every** $N=o(\ell^{-2})$, allowing coherent addition before taking the norm. This differs from estimating the coefficients of the exponential separately on a single fixed window, as in [the single-level bound](landau.md).

For the implication take $s=N^{-1/2}$ when $N\ge2$. Then $R^{2N}$ is bounded below. Use the Lipschitz bound for the exponential on $0\le\Re G_z\le1$, apply (1) and use angular Parseval. For $N=1$ all nonconstant terms have even order and the result follows at $R=0$. The size for $F_z$ follows from the isometries and $c_j\asymp(j+1)^{-1/2}$.

## Averaging squeezed windows on an angular interval

By the Gaussian expansion in [the window comparison](window-entropy.md) the density is exactly
$$
 H_s(\theta,z)=|\langle V_\theta T_{-z}f,v_s\rangle|^2,\qquad
                v_s(x)=\pi^{-1/4}s^{-1/2}e^{-x^2/(2s^2)} .
$$
This also proves normalization by the window isometry.

Let $s^2\le b\le1$. Take an arc $J$ of length between $b/2$ and $b$ with midpoint $\theta_0$. Define
$$
 z'=(x_{\theta_0}/\sqrt b,\sqrt b\,y_{\theta_0}),\qquad
 f'(x)= b^{1/4}(V_{\theta_0}f)(\sqrt b\,x),\qquad
 \Delta=s^2/b .
$$
There are nonnegative numbers $p_j$ of sum at most an absolute constant such that
$$
          \frac1{|J|}\int_J H_s(\theta,z)\,d\theta
             \le \sum_{j\ge0}p_j |S_{2j}f'(z')|^2 .                   \tag{3}
$$

We give the proof to keep the parameters uniform for very thin windows. Put
$$
 u=R^2 e^{-2i(\theta-\theta_0)},\quad
 \alpha=\frac{1-b}{1+b},\qquad
 \zeta=\frac{u-\alpha}{1-\alpha u}.
$$
Then
$$
 H_s(\theta,z)=\sqrt{1-|\zeta|^2}\,
      \left|\sum_{j\ge0}(-1)^j\sqrt{c_j}\,S_{2j}f'(z')\zeta^j\right|^2 .
                                                                         \tag{4}
$$

Indeed moving $V_{\theta-\theta_0}$ to the window contributes the factor $e^{-2ij(\theta-\theta_0)}$ in the inner product. A normalized window proportional to $e^{-A x^2/2}$, $\Re A>0$, has, up to a common phase, conjugated even coefficients $(1-|u|^2)^{1/4}(-1)^j\sqrt{c_j}\,u^j$ with $u=(\bar A-1)/(\bar A+1)$. This follows by the same Gaussian generating integral as for real windows, with normalization by $\sum c_j |u|^{2j}=(1-|u|^2)^{-1/2}$. Thus rotation gives the indicated $u$. Dilation in both entries changes $A$ to $bA$, giving $\zeta$, and transforms the displacement to $z'$ by direct substitution.

For $\theta\in J$, $|1-\alpha u|\asymp b$ since $1-\alpha\asymp b$, $1-R^2\lesssim b$ and $|\theta-\theta_0|\le b/2$. Hence
$$
              1-|\zeta|^2=\frac{(1-\alpha^2)(1-R^4)}
                                           {|1-\alpha u|^2}
                                      \asymp\Delta .
$$
Choose a small absolute $c>0$ and put $r_*=1-c\Delta$, so that $r_*-|\zeta|\asymp\Delta$ and $r_*\ge1/2$. If $\Delta$ is small, $R^2\ge1/2$ and
$$
 |\zeta(\theta)-\zeta(\theta')|\gtrsim |\theta-\theta'|/b
                \qquad(\theta,\theta'\in J)
$$
by subtracting the fractions. For each point on the outer circle of radius $r_*$ the average over $\theta\in J$ of its Poisson kernel at $\zeta(\theta)$, relative to normalized angular measure, is bounded by an absolute constant. In fact, the kernel is at most $C\Delta$ divided by the squared distance to that point. At distance below $t$ the proportion of parameters is at most $Ct$ by the chord bound. Sum on doubling distances starting at $c'\Delta$. If $\Delta$ is bounded below, use the interior gap directly.

Apply Poisson submean on this outer circle to the squared modulus of the series in (4), then Parseval. This gives (3) with $p_j=C\sqrt\Delta\,c_j r_*^{2j}$, of bounded sum by the binomial formula. In particular the estimate is valid before integration against a nonnegative weight in $z'$.

## The angular kernel

By the half-period symmetry the kernel for $G_z(R e^{-i\theta})-\eta$ applied to $g(\phi,x_\phi)-\eta$ is
$$
                 \frac{1+R^2 e^{2i(\phi-\theta)}}
                      {1-R^2 e^{2i(\phi-\theta)}} .
$$

Its absolute value is bounded by $C/(s^2+d)$ and its first angular derivative by $C/(s^2+d)^2$, with $d$ the distance of $\phi-\theta$ to $\pi\mathbb Z$. Split it by a smooth partition of unity in angle into pieces indexed by $b=s^2,2s^2,\ldots$ up to one, ending with one if necessary. Each piece $K_b$ is supported where $d\le C b$ and
$$
           |K_b|+b|K_b'|\le C/b.
$$
Such a partition follows by differencing cutoffs around zero on the circle of period $\pi$ and taking the final remainder. Let $B_b(\theta,z)$ be the integral of this kernel piece against $g(\phi,x_\phi)-\eta$ in $d\phi_*$. We claim
$$
       \iint H_s |B_b|^2\,d\nu\,d\theta_*
                       \le C(\ell/\sqrt b)^{1/2}.                      \tag{5}
$$

Partition the $\theta$ circle into arcs $J$ as in (3). On each, use its coordinates $z'$ above. With $v=\phi-\theta_0$ set
$$
 \omega^2=b\cos^2 v+b^{-1}\sin^2 v,\qquad
 (\cos\phi',\sin\phi')=(\sqrt b\cos v,b^{-1/2}\sin v)/\omega .
$$
Then $x_\phi=\omega z'\cdot n_{\phi'}$ with $n_{\phi'}=(\cos\phi',\sin\phi')$, and $d\phi'=d\phi/\omega^2$. On the support in question $\omega^2\asymp b$. Thus both $B_b$ and $b\partial_\theta B_b$, at fixed $z'$, have the form
$$
      \int \beta(\phi')\left[g'(\phi',z'\cdot n_{\phi'})-\eta\right]
                                                             d\phi'_* ,
$$
where $g'(\phi',x)=g(\phi,\omega x)$ and the weights are bounded by an absolute constant from the Jacobian. In taking the derivative only the kernel is differentiated. The new detector has mean $\eta$ on cells of length $\ell/\omega\le\ell/\sqrt b$ at that angle. The [single-level multiplier bound (1)](landau.md) allows such variable lengths with the common upper bound. Indeed its only mesh input is the local squared backprojection bound. In that proof one takes the full cells meeting the projected disk at each angle and bounds the primitive by the common upper length times the $L^2$ norm, independently on each slice.

For each $j$, the result gives
$$
 \int \left(|B_b(\theta,z)|^2+b^2|\partial_\theta B_b(\theta,z)|^2\right)
                     |S_{2j}f'(z')|^2\,d\nu(z')
                      \le C(\ell/\sqrt b)^{1/2}.
$$
Here $z'$ is fixed by the midpoint and $d\nu(z')=d\nu(z)$. Use the one-dimensional Sobolev bound for the squared supremum on $J$ by the average of the two terms in parentheses. Then (3), integrated against that supremum, proves (5) on each arc with normalized length. Summing with the arc lengths gives (5) on the full circle. The triangle inequality in $L^2(H_s\,d\nu\,d\theta_*)$ and the geometric sum of $(\ell/\sqrt b)^{1/4}$ prove (1). The summation treats the long tail of the harmonic conjugate as well as the Poisson averages.

## Where the approximation can fail

The scale $\ell^{-2}$ in the relative statement cannot be extended to every fixed multiple of $\ell^{-2}$. More precisely, there are balanced detectors of mean $1/2$, unit inputs and indices $N\asymp_L\ell^{-2}$ with $\ell\to0$ for which the sum on the left of (2) is bounded below by $c_L\sqrt N$, for each fixed $L\ne0$. We may take the inputs to be finite Hermite sums.

First integrate the real part before taking any absolute values. For $\rho_\phi=|V_\phi f|^2$, let
$$
 \omega_s(\delta)^2=s^2\cos^2\delta+s^{-2}\sin^2\delta,\qquad
 A_s(x)=\int \frac{e^{-x^2/\omega_s(\delta)^2}}
                       {\sqrt\pi\,\omega_s(\delta)^3}\,d\delta_* .
$$
Then
$$
 \iint H_s\Re G_z(R e^{-i\theta})\,d\nu\,d\theta_*
       =\iint g(\phi,x)(A_s*\rho_\phi)(x)\,dx\,d\phi_* .               \tag{6}
$$
Indeed the real part of the angular kernel is $1/\omega_s(\delta)^2$ at $\delta=\phi-\theta$. For this fixed difference apply $V_\delta$ to both entries of the inner product defining $H_s$. Its marginal on $x_\phi$ is the convolution with $|V_\delta v_s|^2$, a Gaussian of width $\omega_s(\delta)$, as in [the entropy comparison](window-entropy.md). The mixture has mass one. The part with $|\tan\delta|\le s^2$ has mass $1/2$ and widths at most $\sqrt2 s$ by the Cauchy substitution there.

Take integers $k\to\infty$, $s=1/(4k)$ and $\ell=32/k$. Use the unit normalization of
$$
                A^{-1/2} h_0(x/A)(e^{ikx}+e^{-ikx}),
                      \qquad A=k^3 .
$$
On $|\phi|\le\pi/4$ put $C_\phi(x)=\cos(2kx/\cos\phi)$. Uniformly on the arc one has $\int C_\phi \rho_\phi\,dx=1/2+o(1)$. Indeed under the lens change to free coordinates the envelopes translate by at most $k$ and evolve for a bounded time. In $L^2$ each differs from the unchanged broad envelope by $O(k/A+1/A^2)$ after removing its carrier and common scalar phase. Averaging the resulting cosine and its square against the broad Gaussian proves the claim.

Take $g=1/2-(C_\phi-\overline C_\phi)/4$ there, where the bar denotes the mean on the cell containing the argument. Use $g=1/2$ on the rest of a half-period and extend by reflection. This is balanced in $[0,1]$ and $|\overline C_\phi|\le1/(k\ell)=1/32$. The convolution multiplier of $A_s$ at the cosine frequency is at least
$$
                 \tfrac12\exp(-4 k^2 s^2)=\tfrac12 e^{-1/4}
$$
by the half of the mixture just described and positivity of the other Gaussian multipliers. Consequently (6) is at most $\eta-c$ for an absolute $c>0$ for large $k$. In particular the left side of (1) is bounded below by $c^2$. Replacing $G_z-\eta$ by $e^{LG_z}-e^{L\eta}$ retains a positive lower bound depending on $L$, since
$$
     |e^{Lz}-e^{L\eta}|\ge |e^{L\Re z}-e^{L\eta}|
                                \gtrsim_L |\Re z-\eta|
$$
for $L\ne0$ on the strip.

Finally the sum of squares of those product coefficients with weights $R^{2j}$ is therefore at least $c_L/s$. For the tail $j>M/s^2$ take $R_1^2=(1+R^2)/2$. The bounded analytic multiplier gives a total sum with weights $R_1^{2j}$ of at most $C_L/s$ by Parseval for $F_z$. Thus the tail with weights $R^{2j}$ costs at most $C_L e^{-cM}/s$. Choose $M$ fixed sufficiently large and take $N=\lceil M/s^2\rceil$. This proves the asserted lower bound. A finite Hermite approximation of the unit input for each $k$ gives the same result, using the bounded real-part test (6) and unitarity.

This example has a fixed measurement deficit and does not exhibit invisibility. The estimate controls angular orders below the scale of that deficit. It gives no uniform control of the full magnetic line integral at higher orders. [Finite checks](../../../checks/plane-line/check_angular_prefix.py) test the changes of variables and the scale example.
