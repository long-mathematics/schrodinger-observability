# Exact reciprocal identity

Use [oscillator.md](oscillator.md)'s notation. For a fixed bounded positive test on the center coordinate let

$$
T_P(Y)=\int\|P^{1/2}Z_{\theta,Y}\|^2 d\theta_*,\qquad
 A_P(r)=\frac2\pi\int_0^{\pi/2}\int_{\mathbb R} G_{r\sec t}(Y) T_P(Y)\,dY\,dt .
$$

For every $r>0$,

$$
T_P(0)=A_P(r)+A_P(1/r).                 \tag{1}
$$

Angular Parseval after undoing center evolution gives weights $\langle PF_n,F_n\rangle$ with only even $n$ present. For real $-1<z<1$ the Gaussian generating series is

$$
\sum_{n\ge0} S_n(r)z^n=\frac1{\sqrt\pi(1-z)\sqrt{a^2+r^2}},
 \qquad a=\sqrt{(1+z)/(1-z)} .
$$

Averaging with $r\sec t$ replaces the inverse square root by $\frac{2}{\pi a}\arctan(a/r)$, by substitution $v=\sin t$. The series at $|z|$ justifies absolute convergence. The generating series of the two averages added together becomes

$$
\frac{2}{\pi\sqrt{\pi(1-z^2)}}\left(\arctan(a/r)+\arctan(ar)\right).
$$

Under $z\mapsto-z$, $a\mapsto1/a$. The even part is $1/\sqrt{\pi(1-z^2)}$, the generating function of the squared Hermite values at zero. Nonnegative weights and trace continuity from (A) complete the proof.

In particular this works for every displaced squeezed Gaussian rank-one test. It extends by linearity to bounded tests interpreted as quadratic forms.

For $P=1$, let $d\lambda=|\widehat{\rho_\theta}(\xi)|^2\,d\xi\,d\theta_*$ for unitary spatial Fourier transform. The scalar identity is

$$
\int d\lambda =
 \int \left[\operatorname{erfc}(r|\xi|/\sqrt2)+
 \operatorname{erfc}(|\xi|/(r\sqrt2))\right]d\lambda.
$$

Indeed averaging $e^{-b^2\sec^2 t}$ on the quarter circle gives $\operatorname{erfc}(b)$ for $b\ge0$ by differentiation and the substitution $\tan t=v$. The Gaussian squared Fourier multiplier in (B) is $e^{-r^2\xi^2/2}$. Thus (B) follows immediately.

## Positive resolution at every reciprocal scale

Differentiate the generating series for one average. The series for its negative logarithmic derivative (the operation $-r\partial_r$ on the series itself) collapses to

$$
\frac{2r}{\pi^{3/2}\,[1+r^2+(1-r^2)z]}.
$$

Consequently

$$
-r A_P'(r)=\frac{2r}{\pi^{3/2}(1+r^2)}
 \sum_{j\ge0}\left(\frac{1-r^2}{1+r^2}\right)^{2j}
                \langle P F_{2j},F_{2j}\rangle .        \tag{2}
$$

The geometric factors allow differentiation on compact subintervals of $r>0$, using summability of the weights. This is positive for every positive test on the center space and invariant under $r\mapsto1/r$. At $r=1$ only the relative ground state contributes. At $r\ll1$ the relative Hermite energies up to order $r^{-2}$ contribute. Integration in $dr/r$ over all positive $r$ recovers $T_P(0)$, by the vanishing of $A_P(r)$ at infinity and (1). The former follows directly from $G_{r\sec t}\le 1/(\sqrt\pi r)$ and finite input norm.

In the scalar case (2) implies

$$
\int|\xi|e^{-r^2\xi^2/2}d\lambda =
      r^{-2}\int|\xi|e^{-\xi^2/(2r^2)}d\lambda.
$$

These results leave open how to normalize by local density on each moving slice. A general angle-dependent operator cannot be put in place of $P$ in (1).
