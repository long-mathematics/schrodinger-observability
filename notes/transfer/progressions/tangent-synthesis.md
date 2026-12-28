# A large-height tangent Hardy test for (V)

Reduction. This is a sufficient synthesis estimate, not a proof of that estimate. The height is chosen large so the phase at the interior evaluation stays small even on a rough event. The test on the boundary consequently uses only prescribed smooth packets.

Write $J=[-1/2,1/2]$, $u(t,x)=e^{-itD_x^2}f(x)$, $W(t,x)=\frac12\int_{-1}^1 |u(t,x+z)|^2dz$, with unit $f$ of compact Fourier support. Let $E\subset J\times\mathbb R$ be measurable, $\chi=1_E$ extended by zero off the slab, and use the full continuum of $k\in\mathbb R$. Put

$$
P_R(t)=\frac{R}{\pi(R^2+t^2)},\qquad
  a_R=\sqrt{2R/\pi},\qquad f_k=e^{-R(D_x-k)^2} f,\qquad R\ge1.
$$

The real function

$$
B_k(t,x)=\frac1\pi\,\operatorname{pv}\int_\mathbb R
                     \frac{\chi(t+s,x+2ks)}{s}\,ds
$$

can equivalently be defined by the $L^2$ Hilbert transform in time at fixed $x-2kt$. The time sections in these coordinates are bounded and supported on $J$, so all these transforms exist as $L^2$ limits and are jointly measurable using regularizations. For finite-area $E$ the space-time multiplier of $B_k$ is $i\operatorname{sgn}(\tau+2k\xi)$, using the positive exponential for inverse transforms.

## A sufficient estimate

Use the operator

$$
T_R f(t,x)=a_R \int_\mathbb R
       e^{ik^2 t}\,f_k(x-2kt)\,e^{-i R^2 B_k(t,x)}\,dk .
                                                               \tag{1}
$$

For each input of compact spectrum this is well-defined in $L^2(P_R(t)\,dt\,dx)$ by the integrability of $\|f_k\|_2$ in $k$. Define

$$
C_R=\sup_{E,f} \|T_R f\|_{L^2(P_R(t)\,dt\,dx)}.
$$

The supremum uses the unit inputs and arbitrary events just described. If along any $R\to\infty$

$$
\log(2+C_R)=o(\sqrt R),                \tag{2}
$$

then the unrestricted line assertion (V) holds. Even (2) with the norm restricted to $E^c$, together with finiteness of the unrestricted $C_R$ at those $R$, suffices.

## Proof of the implication

At fixed $k,y=x-2kt$ use the lower half-plane functions

$$
U_k(t,y)=e^{-ik^2t}u(t,y+2kt),\qquad
 G_k(z,y)=\frac{i}{\pi}\int_J\frac{\chi(s,y+2ks)}{s-z}\,ds .
$$

Here $U_k$ continues by the frequencies $-(\xi-k)^2$. Its modulus is bounded by a fixed multiple of $\|\widehat f\|_1$ throughout the lower half-plane for each input. The real part of $G_k$ is the Poisson extension, between zero and one, and its boundary value is $\chi(t,y+2kt)+iB_k(t,y+2kt)$. For a justification without pointwise singular-integral convergence use the transforms of the Poisson and conjugate Poisson kernels on each ray to get $L^2$ convergence on the boundary, passing to an almost everywhere subsequence. The Poisson formula for the bounded analytic function $U_k e^{R^2G_k}$ follows by applying the mean value property on disks after mapping the half-plane above a fixed lower cutoff in height to a disk, and then taking the cutoff to zero. The one boundary point at infinity has zero harmonic measure.

At $z=-iR$ the value of $U_k$ is exactly $f_k(y)$, and

$$
\Re G_k(-iR,y)\ge\frac{4}{5\pi R}
                       \int_J\chi(t,y+2kt)\,dt,\qquad
 R^2|\Im G_k(-iR,y)|\le \frac1\pi\int_J |t|\,dt<1/4.
$$

Multiply the Poisson formula by $\overline{f_k(y)}$, integrate against $a_R\,dk\,dy$, and take real parts. The measure $a_R|f_k(y)|^2dk\,dy$ is a probability by Plancherel. The lower bound by Jensen is

$$
\frac12\exp\!\left(\frac{4R}{5\pi}
      \int_J\!\int a_R |f_k(y)|^2\chi(t,y+2kt)\,dk\,dy\,dt\right).
                                                                 \tag{3}
$$

On the right side of the Poisson formula change to $x=y+2kt$. The resulting complex pairing before taking the real part is exactly

$$
\int_{\mathbb R^2} P_R(t) u(t,x)
           (1+(e^{R^2}-1)\chi(t,x))\overline{T_R f(t,x)}\,dt\,dx .
$$

The interchange is valid by Cauchy–Schwarz in $x$, unitarity and the finite integral of $\|f_k\|_2$. Its modulus is at most

$$
C_R\left(1+e^{R^2}
                    \left(\frac1{\pi R}\int_E|u|^2\right)^{1/2}\right).
                                                                  \tag{4}
$$

The spatial marginal at every time is explicit:

$$
a_R\int |f_k(x-2kt)|^2\,dk
          =G_{R+t^2/R}*_x |u(t)|^2(x),\qquad
       G_v(x)=(2\pi v)^{-1/2}e^{-x^2/(2v)} .                        \tag{5}
$$

Indeed for frequencies $\xi,\eta$, complete the square at $k=(\xi+\eta)/2$ in the product of the two Gaussians. The integrated multiplier is

$$
e^{-it(\xi^2-\eta^2)}
        \exp\big(-\tfrac12(R+t^2/R)(\xi-\eta)^2\big).
$$

Thus the integral in (3) is at least $c R^{-1/2}\int_E W$. Combining gives

$$
\tfrac12\exp(c'\sqrt R\int_E W)
       \le C_R\left(1+e^{R^2}
                    \left(\frac1{\pi R}\int_E|u|^2\right)^{1/2}\right).
                                                                  \tag{6}
$$

Take any sequence with $\int_E|u|^2\to0$, first at fixed $R$, and only then increase $R$ through the sequence in (2). This proves transfer under (2). Splitting the pairing at $E$ gives the variant stated there. Compact-spectrum approximation passes transfer to general unit inputs since the change in each of the two measurements is at most twice the input norm error.

Without the phase in (1), the spatial multiplier is exactly

$$
e^{-it\xi^2}\sqrt{\frac{2R}{R-it}}
$$

and the norm is uniformly bounded. This follows by the identity $k^2-2k\xi=(k-\xi)^2-\xi^2$. Thus all of the missing estimate is the effect of the common-mask Hilbert phases.

## A fixed-error truncation in the frequency offsets

One can make the frequency support of each packet **strictly bounded** for the synthesis estimate, with no need for Gaussian tails to obey a hypothetical bound. Fix a real smooth cutoff $m$ with $0\le m\le1$, equal to one on $[-1,1]$ and zero off $[-2,2]$. Replace the test $\overline{f_k}$ by $\overline{v_k}$, $v_k=m(D_x-k)f_k$, in the Poisson proof. The conclusion remains valid if $C_R$ in (2) is defined with these packets. Indeed

$$
a_R\int\|f_k-v_k\|_2^2\,dk
        \le a_R\int_{|h|\ge1}e^{-2R h^2}dh\lesssim e^{-2R},
\qquad
 \sup_{k,y} |e^{R^2 G_k(-iR,y)}|\le e^{R/\pi}.
$$

The change in the real part of the interior pairing is $O(e^{-(1-1/\pi)R})$ by Cauchy–Schwarz on the probability normalization. The boundary pairing now uses precisely the truncated synthesis.

## A linear cancellation and the missing higher-order bound

For the truncated test put $V_k(t,x)=e^{ik^2t}v_k(x-2kt)$. In any finite-area test with $\chi$ of compact time support the following linearized identity holds for $|k-l|>10$, as a distributional pairing or by approximation:

$$
\int i(B_k-B_l)V_k\overline{V_l}
                     =2\int \chi V_k\overline{V_l}.                \tag{7}
$$

To check the sign, a frequency $(\tau,\xi)$ of $V_k\overline{V_l}$ has the form

$$
\xi=k-l+\alpha-\beta,\qquad
 \tau=-k^2+l^2-2k\alpha+2l\beta,\qquad
 |\alpha|,|\beta|\le2.
$$

Then $\tau+2k\xi=(k-l)^2-2(k-l)\beta>0$ and
$\tau+2l\xi=-(k-l)^2-2(k-l)\alpha<0$. The opposite frequency from the test contributes $i(-i-i)=2$. These products belong to $L^2(dt\,dx)$ by the change of variables $(x-2kt,x-2lt)$, so the pairing follows directly by Plancherel.

Inserting $P_R(t)$ into (7) introduces a uniformly bounded integrated error. The details follow.

For any temporal function $q\in L^2(\mathbb R)$, one has

$$
\int |q|\,(|B_k|+|B_l|+\chi)|V_k V_l|\,dt\,dx
       \le 3\|q\|_2\|v_k\|_2\|v_l\|_2 .
$$

For $B_k$ use $\int |B_k(t,y+2kt)|^2dt\le1$ at each base point by the Hilbert isometry, then Cauchy–Schwarz on $B_k V_k$ and $q V_l$. The other terms are identical with the appropriate frame. In particular one can truncate $\chi$ in space in (7) with an extra temporal cutoff as below and pass to the limit by dominated convergence in the weighted ray norms.

For $h=|k-l|>10$ split $P_R$ at temporal frequency $h^2/4$. The low part preserves both signs by the displayed margins. This use of support follows first for smooth low cutoffs by multiplication, then by approximation in the just-established pairing norm. The high part has $L^2$ norm at most $C R^{-1/2}e^{-R h^2/4}$ by the exact transform of $P_R$. For $h\le10$ estimate all terms with $\|P_R\|_2=O(R^{-1/2})$. Integrate the errors against $a_R^2\,dk\,dl$; convolution in $k-l$ with the resulting integrable kernel and $a_R\int\|v_k\|_2^2dk\le1$ give total $O(1)$. Hence

$$
\left|a_R^2\iint dk\,dl\int P_R(t)i(B_k-B_l)V_k\overline{V_l}\,dt\,dx\right|
    \le 2\int P_R(t)\chi\left|a_R\int V_k\,dk\right|^2\,dt\,dx+C
    \lesssim1.                                                    \tag{8}
$$

The last bound uses the uniform spatial multiplier norm of the synthesis without its Hilbert phase, also immediate for the truncated packets by integrating the scalar Gaussian.

Consequently the term of degree one in the expansion of the squared norm in (1) contributes $O(R^2)$, uniformly even for events of infinite area. The first unbounded candidate is precisely the signed remainder

$$
a_R^2\iint dk\,dl\int P_R(t)V_k\overline{V_l}
 \big[e^{-iR^2(B_k-B_l)}-1+iR^2(B_k-B_l)\big]\,dt\,dx .            \tag{9}
$$

Any upper bound $\exp(o(\sqrt R))$ uniform in the number of packets and the extent of the event would suffice. Pointwise estimation by the square of the wedge projection loses the signed summation. In particular (8) alone gives no such bound.
