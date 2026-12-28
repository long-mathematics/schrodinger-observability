# Simultaneous tests on arbitrary time partitions and moving spatial boxes

Throughout put $\rho=|e^{it\partial_x^2}f|^2$, $\|f\|_2=1$, and

$$
w(x)=(1+x^2)^{-10},\quad w_r(x)=r^{-1}w(x/r),\quad m_r=w_r*_x\rho.
$$

## A uniform scalar estimate

For each $\epsilon>0$ and $C\ge1$ there exists $K_{\epsilon,C}$ such that on the unit time slab, for all $f$, every event $E$ and every $\lambda>0$,

$$
\int_{E\cap\{\lambda/C\le m_1\le C\lambda\}}m_1
 \le \epsilon\|f\|_2^2+K_{\epsilon,C}\int_E\rho . \tag{1}
$$

Here nonunit inputs are also allowed.

In fact $D\asymp m_1$ with constants depending only on the packet partition in [onelevel.tex](onelevel.tex). For each packet, in its moving frame a smooth unit-band cutoff times the positive or negative time multiplier has a uniformly Schwartz kernel. Convolution of $w$ with its absolute value is bounded by a constant times $w$, by moderation. Applying Cauchy–Schwarz to the forward and reverse evolutions gives $D_k\asymp w*|u_k(t)|^2$. At fixed spatial point $z$ write the projections as Fourier coefficients in $k$ of $u(t,z-h)\check\psi(h)$ periodized with period $2\pi$ in $h$, up to fixed factors and reflection. Parseval and Cauchy–Schwarz with Schwartz decay give $\sum_k|u_k(t,z)|^2\le C_M \int\langle h\rangle^{-M}\rho(t,z-h)\,dh$ for arbitrarily large $M$. Integrate against $w$. For the reverse bound use

$$
\int_{J_a}|u(t,x)|^2\,dx\le C_M\sum_k\int\langle x-a\rangle^{-M}|u_k(t,x)|^2\,dx
$$

for the unit interval centered at $a$, obtained by multiplying by a translated bandlimited Schwartz majorant and applying Plancherel. Integrate against translates of $w(a)$.

For unit compact-spectrum inputs, the proof of [onelevel.tex](onelevel.tex) works with any fixed radius in the definition of the translated integral $W$. Enlarge the interval in the local Bessel estimate and use a bandlimited kernel majorizing that interval in the last step. Truncate the convolution defining $m_1$ at a fixed radius $R$, losing at most $\int_{|x|>R}w(x)\,dx$ in total. Use comparability and a bounded number of dyadic $D$-ranges, then let $R\to\infty$. This proves the vanishing assertion for $m_1$. It passes to arbitrary unit inputs by approximating in $L^2$, since both densities change by $o(1)$ in $L^1$, and where the approximating smoothed density differs by more than half the original one the original integrated mass is $o(1)$. Enlarge the range factor to $2C$ on the remainder. The vanishing assertion gives (1) by contradiction as $K\to\infty$, since $\int m_1=\|w\|_1$ for unit input. Scale the amplitude and the selected level together for general inputs.

## Localizing in the direction of motion

Suppose the spectrum lies in $[v-H,v+H]$, $H>0$. Take any disjoint countable partition of the unit time interval up to a null set into intervals $I$ of positive lengths $\tau_I$. Put $r_I=\sqrt{\tau_I}$. In each $I$ tile the spatial coordinate $y=x-2v(t-t_I)$, $t_I$ the midpoint, by intervals $B$ of a common length $L_I\ge r_I+H\tau_I$. Let $Q_{IB}$ be the resulting moving boxes. The origins, time intervals and levels can all be chosen after the data and event. Then for fixed $C\ge1$,

$$
\int_E\rho\longrightarrow0
 \quad\Longrightarrow\quad
 \sum_{I,B}\sup_{\lambda>0}
 \int_{Q_{IB}\cap E\cap\{\lambda/C\le m_{r_I}\le C\lambda\}}m_{r_I}
 \longrightarrow0 . \tag{2}
$$

First undo the Galilean motion and scale each interval to length one. The scaled spatial coordinate is $z=y/r_I$ and the wave amplitude is multiplied by $\sqrt{r_I}$. The frequency radius is $h=Hr_I$, the box length $L=L_I/r_I\ge 1+h$, and the scaled smoothed density equals $r_I m_{r_I}$. Physical measurements are recovered by multiplying by $\tau_I$. Work for now on this scaled slab, calling its unit input $g$ at the midpoint.

First treat $L$ large. For each scaled box $B$ let $g_B$ be the projection by a smooth cutoff $\psi_0(D_z/L)$, equal to one on $[-1,1]$ in its argument and zero outside $[-2,2]$, of the restriction of $g$ to the concentric interval of length $20L$. Then $\sum_B\|g_B\|^2\le C_0$ by overlap. On the doubled boxes $2B$, the summed squared errors between the true and replacement fields tend to zero as $L\to\infty$, uniformly in time. Indeed the error is convolution of the discarded part with

$$
(L/2\pi)\int e^{iL(z\xi-tL\xi^2)}\psi_0(\xi)\,d\xi .
$$

On the relevant offsets $|z|\ge 9L$, $|t|\le1/2$, its modulus is $O_N(L^{1-N}|z|^{-N})$ by integration by parts. A single nonnegative kernel majorizing this tail applies to all boxes simultaneously. Use bounded overlap and Young's inequality, then Cauchy–Schwarz to pass to the densities in summed $L^1$.

For the smoothed densities on $B$, displacements larger than $L/2$ contribute $O(L^{-19})$ in summed $L^1$ by the tail of $w$, the norm budget and the spatial partition. For smaller displacements use the preceding density estimate on $2B$. Denote by $\delta(L)\to0$ a uniform bound on both summed errors. Apply (1) to every replacement on its own event in its own box, allowing twice the range factor. Points where the smoothed density changes by more than half its original value cost at most $2\delta(L)$ in summed original mass. Thus the scaled sum on this slab is at most

$$
2 C_0\epsilon+2K_{\epsilon,2C}\int_{E_{\rm scaled}}\rho_{\rm scaled}
      +2(1+K_{\epsilon,2C})\delta(L).
$$

Choose $L_0$ after $\epsilon$ such that the final term is at most $\epsilon$ for $L\ge L_0$.

If $L<L_0$, the scaled waves are of fixed bounded bandwidth $L_0$. Even without the range or box restriction, the smoothed integral on the scaled event is at most $\epsilon+K'_{\epsilon,L_0}\int_{E_{\rm scaled}}\rho_{\rm scaled}$. To check this, on each unit interval divide the field by the square root of $m_1$ at the center. At fixed time these normalized fields are locally bounded entire functions, by smooth bandlimited reproduction with Cauchy–Schwarz against $w$. The shifted squared integral for any fixed bounded set of shifts tends to zero uniformly if the measured integral tends to zero. For sets of small length use the uniform bound on the enlarged interval. For length bounded below take a locally uniform limit, which must be zero by analytic uniqueness. Thus on each shifted integral there is an epsilon-with-cost estimate multiplying the additive tolerance by the original center density. The sum of these center densities over the unit lattice is bounded. First cut off the tails of $w$ by unitarity, then use this estimate for the remaining shifts. This proves the assertion.

Multiply the two bounds by $\tau_I$ and sum in $I$. Take the input sequence limit first and then decrease $\epsilon$. All estimates are uniform over the partitions, proving (2).

## Consequence on the full spatial domain

For moving detectors at each time with coverage $\eta>0$ on every translated interval of length $a$, assume $r_I\ge a$. Then (2) holds even with $E$ removed from its **conclusion**. Indeed each box can be subdivided at each time into spatial intervals of lengths between $r_I$ and $2r_I$, each covered in fraction at least $\eta/2$. On each such interval $m_{r_I}$ varies by a fixed factor by moderation. If it ever meets the selected range, the whole interval belongs to that range enlarged by the same fixed factor, and its mass is bounded by a constant times the mass on the detector there. Apply (2) with this larger range factor. This works for any sequence of mesh sizes $a\to0$, as obtained by scaling the long trials. For fixed $a\le1$ the statement holds for every admissible partition as well.

Thus the supremum of a single range can be taken independently on an unbounded number of space-time boxes. This still leaves the number of significant ranges **inside** one box uncontrolled. The spatial width condition in (2) comes from the full velocity spread. Replacing it by the smoothing length $r_I$ with no velocity term would settle the moving problem directly and is unproved.
