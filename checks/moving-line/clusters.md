# Moving clusters without a common spatial period

28 December 2026. AI-generated working proof. This is a nonconcentration estimate on the line. It does not address all measurable masks.

Let $u(t)=e^{it\partial_x^2}f$, $\|f\|_2=1$. Suppose a measurable set $A$ can be covered, at almost every $t$ in an interval $J$ of length $T$, by intervals of length $h$ with at most $K$ centers per lattice interval of length $L$. Here $0<h\le L$ and the locations and numbers can change freely in time and from cell to cell. Then

$$
 \boxed{\displaystyle
 \frac1T\int_J\int_{A_t}|u|^2
 \lesssim \min\left(1,K\left(\sqrt{h/L}+h/\sqrt T\right)\right).}       \tag{1}
$$

The implied constant is absolute. In particular, if the union of $K$ intervals of length $h$ carrying the most mass is chosen separately in every cell at each time, the same estimate holds for the sum of the captured masses, averaged in time. Take the supremum over rational endpoints using slightly enlarged lengths and choose measurable near maximizers in each cell, with summable errors. The reduction allows clipping intervals to the cell and a bounded increase in the center count at boundaries. This excludes near-total concentration even when there is no common phase for the stripes in different cells. It gives no smallness when the count is comparable to or exceeds $\sqrt{L/h}$.

## Comparing two times

Write $P_B$ for restriction by multiplication with $1_B$. Allow different cluster lengths, spacings and counts at the two times. If $A,B$ have covers with parameters $(h_A,L_A,K_A)$ and $(h_B,L_B,K_B)$ respectively, and $s>0$, then

$$
 \|P_B e^{\pm is\partial_x^2}P_A\|_{2\to2}^2
 \lesssim K_AK_B
 \left(\frac{h_Ah_B}s+\frac{h_A}{L_A}+
                 \frac{h_B}{L_B}+\frac{s}{L_A L_B}\right).             \tag{2}
$$

This uses no hypotheses on endpoints beyond the cover. In particular there are no restrictions on the differences of centers or their rational approximations.

With $\widehat v(\xi)=\int v(y)e^{-iy\xi}\,dy$, the free kernel, after multiplication by quadratic phases of modulus one, gives precisely restriction of the Fourier transform to $B/(\pm 2s)$ in measure $d\xi/(2\pi)$ on output. This follows by expanding $(x-y)^2/(4s)$, or by a Gaussian regularization of the kernel and $L^2$ convergence. The output intervals now have length $b=h_B/(2s)$, with $O(K_B)$ centers per interval of length $D=L_B/(2s)$.

Split the input supported on $A$ disjointly into $v_i$ in the covering intervals. First take finitely many pieces. Use a fixed nonnegative bandlimited Schwartz function $\phi\ge1$ on $[-1,1]$ as majorant for each scaled output interval, with center $\xi_j$. One can square the modulus of a Schwartz function of compact Fourier support nonzero at zero, after a dilation and multiplication by a constant. For fixed $j$ the integral

$$
 \int\phi((\xi-\xi_j)/b)\,\widehat v_i(\xi)
                         \overline{\widehat v_{i'}(\xi)}\,d\xi
$$

vanishes if the two input centers are farther apart than $h_A+C/b$. This is the support of the convolution kernel together with the input intervals. For fixed $i$ the number of potentially nonzero terms is $O(K_A(1+1/(bL_A)))$, since $h_A\le L_A$. By Cauchy–Schwarz and the symmetric degree bound the full output integral is thus at most a constant times

$$
 K_A(1+1/(bL_A))\sum_i\int |\widehat v_i(\xi)|^2
                  \sum_j\phi((\xi-\xi_j)/b)\,\frac{d\xi}{2\pi}.         \tag{3}
$$

The inner integral for each $i$ is bounded by $C K_B b (h_A+1/D)\|v_i\|_2^2$. Indeed $|\widehat v_i|^2$ has Fourier radius at most $h_A$ in $\xi$, and hence is reproduced by convolution with a Schwartz kernel at scale $1/h_A$. The convolution of the absolute kernel with one majorant in (3) is bounded by

$$
 C b\,d^{-1}(1+|\xi-\xi_j|/d)^{-2},\qquad d=b+1/h_A .
$$

To see the bound, dominate the longer-scale factor by its supremum and integrate the shorter-scale factor, with a quadratic weight after measuring distance in units of $d$. The sum over $j$ is at most $C K_B b(1/d+1/D)$ by counting centers on consecutive intervals of length $d$. Use $1/d\le h_A$ and Plancherel. Substitution in (3), disjoint input pieces and density prove (2).

## Time averaging

On any subinterval of length $a$, let $R f(t)=P_{A_t}u(t)$. The kernel of $RR^*$ in the time variables has operator norm bounded by

$$
 C K\left(\frac h{\sqrt{|t-t'|}}+\frac{\sqrt{|t-t'|}}{L}\right)
$$

off the diagonal by (2). Hence the scalar Schur test gives
$\|R\|^2/a\lesssim K(h/\sqrt a+\sqrt a/L)$. For $T\ge hL$ use $\lceil T/(hL)\rceil$ equal pieces of length between $hL/2$ and $hL$. For shorter times use the entire interval. The trivial norm bound completes (1).

## Different widths and spacings throughout the trial

Allow measurable $0<h(t)\le L(t)$, $h\in L^2(J)$, $1/L\in L^1(J)$ with common $K$. The following test uses only dyadic subintervals of $J$, including $J$ itself. Write $\langle q\rangle_I=|I|^{-1}\int_I q$ and put

$$
 H_I=\langle h^2\rangle_I^{1/2},\qquad B_I=\langle1/L\rangle_I,\qquad
 b=\sup_I\min\left(\frac{H_I}{\sqrt{|I|}},\sqrt{|I|}\,B_I\right).
$$

Then

$$
 \frac1T\int_J\int_{A_t}|u|^2
 \lesssim K\left(\frac{H_J}{\sqrt T}+
          \langle h/L\rangle_J^{1/2}+b\right).                         \tag{4}
$$

In particular $b\le\sup_I\sqrt{H_I B_I}$. For fixed $L$ a separate choice of equal intervals gives (1) with the root mean square $H_J$ replacing $h$, without using the supremum in (4).

For the proof use (2) with the positive time kernel bounded up to an absolute factor by

$$
 K\left(\frac{\sqrt{h(t)h(t')}}{\sqrt{|t-t'|}}
       +\sqrt{h(t)/L(t)}+\sqrt{h(t')/L(t')}
       +\frac{\sqrt{|t-t'|}}{\sqrt{L(t)L(t')}}\right).
$$

On $I$ of length $a$ the first term has $L^2$ operator norm $O(K\|h\|_{L^2(I)})$ by Hölder and fractional integration of order $1/2$ from $L^{4/3}$ to $L^4$. A direct proof of the latter inequality splits convolution at radius $d$, bounding the near part by $C\sqrt d\,\mathcal M g$ by dyadic intervals and the far part by $C d^{-1/4}\|g\|_{4/3}$ by Hölder. Optimize and use the Hardy–Littlewood maximal theorem on $L^{4/3}$. The middle two terms cost $O(Ka\langle h/L\rangle_I^{1/2})$ and the last costs $O(K a^{3/2}B_I)$ by rank-one majorization. Divide by $a$ to get a local measurement bound.

If $b$ is finite, partition into the maximal dyadic intervals with $\sqrt a B_I\le b$. They cover almost everywhere by differentiation, since $b>0$. Each proper member has parent $P$ with $\sqrt{|P|} B_P>b$, hence $H_P/\sqrt{|P|}\le b$. Thus $H_I/\sqrt a\le 2b$. If the entire interval was chosen, use $H_J/\sqrt T$ directly. Averaging the local bounds proves (4) by Cauchy–Schwarz for the middle terms. For fixed $L$ one may instead take $\lceil T/(H_J L)\rceil$ equal pieces. Average their root mean squares by Cauchy–Schwarz to obtain the stated improvement. The parameter $b$ in (4) can be large if the spacing changes rapidly. The estimate does not establish uniformity under the ratio constraint alone.

[Finite checks](check_clusters.py) verify the two-scale algebra, the choice of time subdivision and overlap counts. The analytic estimates do not depend on these checks.
