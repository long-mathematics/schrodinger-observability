# The leading entropy loss between Gaussian windows

28 December 2026. AI-generated working proof. This checks the scale dependence of [the entropy comparison](window-entropy.md). It gives a lower example within a class of waves already known to satisfy the translation bound. No external audit or priority claim is implied.

Use the full oscillator period and Gaussian windows $M_s$ there. In every fixed dimension $d$,

$$
 \lim_{s\downarrow0}
 \frac{\sup_{\|f\|_2=1}D(M_1\Vert M_s)}{\log(1/s)}=d.                  \tag{1}
$$

One may restrict the supremum to finite Hermite sums. The upper bound is (1) of [the comparison](window-entropy.md) with $b=G_s$. We first prove the lower bound in one dimension.

## A Gaussian average on the period cell

Use $U_N(t,x),\ \tau=-t,\ H=H_N(\tau),\ D=\operatorname{dist}(qx-\gamma,\mathbb Z)$ from [the calculation of the refocusing tail](theta-tail.md), with the maximizing fraction $a/q$. Here $D$ without arguments denotes a distance. We use normalized period-one measure in $x$ and period two in $t$. In particular
$$
 H\ge 1/\sqrt2,\qquad qH\le N,\qquad
 \mathbb E_{t,x}(2\pi H^2 D^2)=\log N+O(1),\qquad
 \mathbb E_t\log^+ H\le C .                                         \tag{2}
$$

The logarithmic bound follows from the uniform $O(h^{-2})$ tail in (3) there. Then the mean of $-\log|U_N|^2$ and the integrable error in (2) there give the other expectation. These claims require no assumption about the distribution of the maximizing denominator.

Denote the convolution of $|U_N(t,\cdot)|^2$ with the periodization of $G_b$ by $P_b(t,x)$ for any $b>0$. For $Nb\le1$ we claim
$$
 -\log P_b(t,x)\ge
        \frac{2\pi H^2 D^2}{1+2\pi N^2 b^2} -\log^+ H-C.              \tag{3}
$$

Indeed the Gaussian decomposition used in the tail calculation gives
$|U_N|^2\le C H\exp(-2\pi H^2 D^2)$ everywhere, by taking absolute values and summing relative to the nearest term. Majorize the last Gaussian by the sum of the translates centered at $(j+\gamma)/q$. Convolving replaces the exponent coefficient $2\pi H^2$ in the $qx$ variable by $2\pi H^2/(1+2\pi H^2 q^2 b^2)$ and introduces a prefactor at most one. The coefficient is still bounded below by an absolute positive constant. The sum is bounded by a constant times its nearest term, proving (3).

At the opposite end, for any $B\ge1$,
$$
                       |P_B(t,x)-1|\le C e^{-\pi^2 B^2}.              \tag{4}
$$
Indeed the nonzero Fourier coefficients of the intensity are bounded by its mean one. Multiply by the Gaussian coefficients and sum.

## Line realization

Fix a small physical period $p>0$ and take the input proportional to $g_R(x)U_N(0,x/p)$ with $g_R=R^{-1/2}G_1(x/R)^{1/2}$. We first let $R\to\infty$ at fixed $p,N,s$. On $|\theta|\le\pi/2-\delta$, $\delta>0$, the oscillator lens relation gives the free time $\tan\theta/2$ for $e^{it\partial_x^2}$, and changing the spatial variable to $y=x/\cos\theta$ preserves the relative entropy. In the $y$ variable the two widths are $1/\cos\theta$ and $s/\cos\theta$. The periodic evolution has parameters
$$
 t=\frac{2\pi}{p^2}\tan\theta,\qquad
 B=\frac1{p\cos\theta},\qquad b=\frac{s}{p\cos\theta}.
$$

At this angle, in the same $y$ coordinate, the densities are within $o(1)$ in $L^1$ of
$$
 |g_R(y)|^2 P_B(t,y/p),\qquad |g_R(y)|^2 P_b(t,y/p).
$$
For the unaveraged free evolution this follows from the broad-envelope limit in [the refocusing example](theta-tail.md), with the fixed change of spatial period. Each Gaussian-weighted mode translates the envelope by a fixed amount at fixed time. The absolute sum converges for fixed $N$. Moving the envelope out of the convolution costs $o(1)$ by $L^1$ translation continuity after scaling and dominated convergence. Wrapping $y/p$ onto the unit circle now gives convergence in total variation to $P_B,P_b$ by periodization of the broad Gaussian. Relative entropy decreases under this wrapping and is lower semicontinuous for the resulting convergence, both immediate from the test function formula. Fatou in angle therefore gives the lower bound by the integral of $D(P_B(t,\cdot)\Vert P_b(t,\cdot))$ on this arc. Here and below use $d\theta/\pi$ on one half-period, since the other half just reflects both densities.

## Order of the limits

Take $0<\delta<\pi/4$, $0<\gamma_0<1$ and $0<\epsilon<1$. Choose $p$ so small that the error in (4) is at most $\epsilon$ for every angle retained. We may also ensure that the pushforward of $d\theta/\pi$ on the retained arc to $t$ modulo two has density at least $1-2\delta/\pi-\epsilon$ relative to normalized length. Indeed in $v=\tan\theta$ the density is $(\pi(1+v^2))^{-1}$ on $[-\cot\delta,\cot\delta]$. The wrapped density is a Riemann sum of this bounded-variation function at spacing $p^2/\pi$, uniform in the offset.

Put $N=\lfloor s^{-\gamma_0}\rfloor$. Then $Nb\to0$ uniformly on the arc as $s\downarrow0$. Since $\int P_B\log P_B\ge0$, (3)–(4) imply the lower bound
$$
 D(P_B\Vert P_b)
 \ge (1-\epsilon)(1-o(1))\int_0^1 2\pi H^2D^2\,dx
                     -\log^+H-C.
$$

For integration the wrapped density is also bounded above by a constant by the same Riemann sums. Use (2) to get a limit inferior in (1) of at least
$(1-\epsilon)(1-2\delta/\pi-\epsilon)\gamma_0$. Let $\epsilon,\delta$ tend to zero and $\gamma_0$ increase to one. The envelope limit has been used only in a lower bound for the supremum separately for each $s$.

Finally take tensor powers in $d$ coordinates. The densities factor at each fixed angle and the conditional entropies add before integration in the common angle. Approximation by unit finite Hermite sums preserves the lower bound for the supremum by lower semicontinuity, since both densities converge in $L^1$ by unitarity. This proves (1).

The logarithm comes from integrating rare refocusing events. It is insufficient to produce an event carrying positive smoothed mass and vanishing original mass. [Finite checks](../../../checks/plane-line/check_window_entropy.py) include a calculation of the Gaussian broadening used in (3).
