# Recombining arbitrary disjoint intervals on a common event

All spatial integrals on $\mathbb T=\mathbb R/(2\pi\mathbb Z)$ use normalized Haar measure. For each trial take finitely many disjoint integer intervals $I$, trigonometric polynomials $u_I$ supported on the corresponding frequencies, and

$$
u=\sum_I u_I,\qquad \sum_I\|u_I\|_2^2=1 .
$$

For arbitrary measurable $E\subset\mathbb T$, uniformly over the intervals and the coefficients, we have the implication along sequences

$$
\sum_I\int_E |u_I|^2\to0
             \quad\Longrightarrow\quad
                    \int_E |u|\to0 .                               \tag{1}
$$

One can integrate this implication in an additional probability parameter with the intervals, events and coefficients all allowed to vary measurably, and with the normalization at each parameter. A uniform implication for single trials gives this by splitting at a small fixed measurement threshold, using $\int |u|\le1$.

Thus for the periodic free wave with distinct integer frequencies, no partition into intervals selected after looking at the time can have vanishing summed squared measurement on a **common** detector of fixed positive space-time area on full periods. This covers arbitrary deterministic coefficient lists and arbitrary intervals, including any branch-dependent choices of stopping sizes made for each time. Different partitions at different spatial points in a single period are outside this statement.

## A weighted area bound

For a finite polynomial $F$ of nonnegative frequencies let the same letter denote its analytic extension to $z=x+ir$, $r>0$. Set $\rho=P_r*1_E$ using the periodic Poisson kernel with multiplier $e^{-r|k|}$. For $L\ge1,\ \beta>0$ we have

$$
\int_0^\infty \int_{\{\rho\ge\beta\}} r |F'|^2\,dx\,dr
    \le C(1+L^2)e^{-2L\beta}
                   \left(\|F\|_2^2+e^{2L}\int_E|F|^2\right).       \tag{2}
$$

Indeed take analytic $G$ with real part $\rho$, by doubling the positive Fourier modes and keeping the constant. Put $H=F e^{LG}$. Its squared norm on each horizontal line is bounded by the parenthesis in (2), by monotonicity of the mean squared norm and dominated convergence as $r\downarrow0$. Put $V=e^{\rho^2}|H|^2$. Then

$$
\Delta V=e^{\rho^2}\left(4|H'+\rho G'H|^2+2|G'|^2|H|^2\right).
$$

In particular this controls $|H'|^2+|G'|^2|H|^2$. The mean of $V$ is convex and bounded by $e$ times the same parenthesis, hence nonincreasing. Integrating its second derivative against $r$ costs at most this bound. For example integrate against $r-r_0$ from $r_0$ to $R$, discard the nonpositive endpoint derivative contribution and let $R\to\infty,\ r_0\downarrow0$. Since $F'=e^{-LG}(H'-LG'H)$, this proves (2). For negative frequencies one uses conjugation, or equivalently the lower half-plane.

## Projection and area scales

For $I=[a,b]\cap\mathbb Z$, put $l=a-1,\ h=b+1,\ w=h-l$. Take a smooth partition of one on $[0,1]$ by $\theta(v)$ and $\theta(1-v)$ with $\theta$ supported in $(-1,2/3)$. Take smooth $\psi$ supported in $(1/2,2)$ with $\sum_{s\in 2^\mathbb Z}\psi(d/s)=1$ for $d>0$. On the left set $d=k-l$, on the right $d=h-k$. For either choice the multipliers

$$
\theta(d/w)\psi(d/s),\quad s=1,2,4,\ldots
$$

add up over sides and scales to one on $I$. They vanish off $I$ on the integers. Use only nonempty terms, which require $w>3s/4$.

Use $r=t/s$, $1\le t\le2$, with a common integration in $dt/t$ divided by $\log2$. Write $A_{I,s,t}$ for the wave obtained from $u_I$ by the multiplier $rd e^{-rd}$ on that side, including the original carrier; indices include the side implicitly. It has modulus $r|F_I'(x+ir)|$ for $F_I=e^{-ilx}u_I$ on the left and $F_I=e^{ihx}\overline{u_I}$ on the right. Let $B_{I,s,t}$ be the multiplier

$$
m_{I,s,t}(k)=\theta(d/w)\psi(d/s)(rd e^{-rd})^{-1}
$$

extended by zero where the cutoffs vanish. The sum of the pairings of $A_{I,s,t}$ with $B_{I,s,t}g$ equals $\langle u,g\rangle$ at each $t$, for real cutoffs. For the $A$'s the sum of squared norms integrated in $t$ is $O(1)$ by the area identity or Plancherel. Its restriction to $\rho(x,r)\ge\beta$ satisfies (2) with the sum of the original squared norms and observed integrals, up to an absolute constant. This follows because $[1/s,2/s]$ have disjoint interiors for successive dyadic $s$. The sum of squared norms of $B_{I,s,t}g$ at fixed $t$ is $O(\|g\|_2^2)$, by bounded overlap in the actual integer supports.

## Away from the test set

Suppose $|g|\le1$ and $g$ vanishes outside a nonempty set $F_0$. Fix $s,t$ and put $\delta(x)=\operatorname{dist}(x,F_0)$. Then for each $N$,

$$
\sum_{I,\ {\rm sides}} |B_{I,s,t}g(x)|^2
                      \le C_N(1+s\delta(x))^{-N}.                    \tag{3}
$$

Indeed for either side separately the carrier integers $\lambda_I=l$ or $h$ are $c s$-separated, since retained intervals have $w>3s/4$, $w\ge2$, hence length $w-1\ge3s/8$. After demodulation each symbol is the sampling of a smooth function of $(k-\lambda_I)/s$ of fixed compact support and uniformly bounded derivatives. Thus by Fourier inversion

$$
B_{I,s,t}g(x)=\int_{\mathbb R} e^{i\lambda_I z/s}
                                      \Phi_I(z)g(x-z/s)\,dz
$$

with a uniformly Schwartz family $\Phi_I$, since $s/w\le4/3$. This formula uses the periodic extension and follows first on individual characters. The input $g(x-z/s)\langle z\rangle^{-A}$ has squared norm at most $C_A(1+s\delta(x))^{1-2A}$ for $A>1$. The Gram entries of the remaining functions $\langle z\rangle^A\Phi_I(z)e^{i\lambda_I z/s}$ have modulus bounded by $C_A(1+|\lambda_I-\lambda_J|/s)^{-2}$ by two integrations by parts. The row and column sums are bounded by separation. This proves (3) by Bessel's inequality. In particular for $T\ge1$,

$$
\int\sum_{I,s,\ {\rm sides}}
            1_{\{s\delta(x)>T\}} |B_{I,s,t}g(x)|^2\,dx
                   \le C_N T^{-N}.                                 \tag{4}
$$

At each point with positive distance the dyadic sum starts above $T$. For zero distance it is empty.

## Finishing (1)

Take $F_0\subset E$ where the relative density of $E$ is at least $\tau>0$ on every dyadic arc containing that point, from the full period down. Then $|E\setminus F_0|\le\tau$ by summing over the disjoint first failures. Take $g=1_{F_0}u/|u|$, zero also where $u=0$. The empty set case costs only $\sqrt\tau$ in the requested integral. Otherwise if $s\delta(x)\le T$, pick a point of $F_0$ within $(T+1)/s$ and a dyadic arc containing that point of ordinary length between $1/s$ and $2/s$. On this arc the periodic Poisson kernel based at $x$, height $r=t/s$, is bounded below by $c s/(1+T)^2$, by the periodized line kernel. Thus $\rho(x,r)\ge c'\tau/(1+T)^2=\beta$. Apply Cauchy–Schwarz to the pairing with the $B$'s, integrating also in $dt/(t\log 2)$. On this near region use (2), and on the far region use (4). The complement of $F_0$ in $E$ costs at most $\sqrt{\tau}$. We obtain

$$
\int_E |u|
  \le \sqrt\tau+C_N T^{-N}
    + C(1+L)e^{-L\beta}
                     (1+e^{2L}\sum_I\int_E |u_I|^2)^{1/2}.
$$

Take the trial limit first, then $L\to\infty$, $T\to\infty$, and $\tau\downarrow0$. This proves (1). No regularity of the test set or common bound on the number of endpoints was needed.

## Periodic free evolution

Let $u(t,x)=\sum a_k e^{ikx-ik^2t}$, $\sum |a_k|^2=1$, with finitely many integer modes. The following fact from the single-level proof ([onelevel.tex](../levels/onelevel.tex)) explains why the conclusion of (1) suffices. For any sequence of these waves and events on the normalized two-torus,

$$
\int_E |u|\to0\quad\Longrightarrow\quad |E|\to0.
                                                                  \tag{5}
$$

Indeed by removing points where $|u|>1$ at a cost of $o(1)$ in area we may assume the observed square integral tends to zero. If area stays bounded below, cover the time period by finitely many slabs of length one and recenter one on which area stays bounded below. Time translation changes only coefficients by unit phases. Use the exact line input

$$
f_B(y)=B^{-1/2}g(y/B)\sum a_k e^{iky}
$$

with $g$ unit Schwartz of Fourier radius less than $1/10$ and bounded below in modulus on $[-c,c]$ for some $c>0$. This is unit norm. Take $B$ arbitrarily large after the modes at each trial. On the slab the line wave is within $o(1)$ in $L^2(dy)$ uniformly in time of $B^{-1/2}g(y/B)u(t,y)$ by bounded displacements and slow envelope evolution at each fixed finite list. Copy the periodic event to $[-cB,cB]$. Its line square measurement tends to zero. Choose the packet partition identically one on individual bump supports. Then $D\asymp B^{-1}$ on this strip by the transported density formula. Apply [onelevel.tex](../levels/onelevel.tex) over a bounded number of relevant dyadic ranges with translated average of radius $2\pi$, allowed by changing the spatial majorant as in [boxes.md](../levels/boxes.md). The smoothed integral on the event must vanish. But the model smoothed density is at least $c'/B$ there for large $B$, by the complete spatial period and the uniform lower bound on $g$ slightly beyond $[-c,c]$. The replacement changes its integral by $o(1)$, giving the contradiction.

Apply (1) integrated in time followed by (5). In particular, outside sets of times of arbitrarily small prescribed measure the infimum of the summed squared measurement over all partitions and all events of prescribed positive minimum length has a uniform positive lower bound. Otherwise select the bad times, minimizing partitions from the finite list of distinct partitions of the modes, and the lowest-value spatial fractions of the continuous squared sums, breaking ties by the coordinate. These are measurable by quantiles and Fubini. This contradicts the integrated assertion. The same proof includes convex combinations by selecting a least-cost member.

## Varying the partition from cell to cell on the line

Let $Q$ be an interval of length one on the line. Suppose $v_I\in L^2(\mathbb R)$ have frequency support in $[a-C,b+C]$ for disjoint integer intervals $I=[a,b]$, with a common fixed $C\ge1$. Write $v=\sum_I v_I$ and $M=\sum_I\|v_I\|_2^2$. Then for each $\epsilon>0$ there is $C_{\epsilon,C}$ such that, for measurable $E\subset Q$,

$$
\int_E |v|\le\epsilon\sqrt M+
                   C_{\epsilon,C}\left(\sum_I\int_E|v_I|^2\right)^{1/2}.
                                                                  \tag{6}
$$

Here integer intervals are finite and there are finitely many of them in each instance.

To prove this use $l=a-C-1,\ h=b+C+1$ and the real frequency in place of $k$. The multipliers remain a partition of unity on the respective supports since both distances are at least one. The symbols are supported in the enlarged intervals, of bounded overlap depending on $C$. At a single scale $s$ the left endpoints are separated by at least $c_C s$, and likewise the right endpoints. Indeed if $s$ is large relative to $C$ the original lengths are at least a fixed fraction of $s$, otherwise use the unit separation. Thus (3) follows by the identical real-line calculation. In (4) integrate first on the doubled cell, and off it use $\delta(x)\ge\operatorname{dist}(x,Q)$ and $s\ge1$ to get integrable decay with any desired remaining power of $T^{-1}$. In detail after summation the bound is $C_N (1+\max(T,\operatorname{dist}(x,Q)))^{-N}$, which suffices.

For (2) use the line Poisson kernel. The integral of $|H|^2$ along the real coordinate is bounded by the corresponding boundary integral. Indeed $H$ has uniformly bounded horizontal $L^2$ norms by $0\le\rho\le1$ and the same property for $F$. Its Fourier transform on the line at height $r$ solves $\partial_r\widehat H=-\xi\widehat H$ in distributions by the Cauchy–Riemann equations. Solving first on compact frequency intervals and using the bound at all heights excludes the negative frequencies. Hence the squared norm is nonincreasing, and its limit at zero equals the stated boundary integral by $L^2$ continuity of $F$ and almost everywhere convergence of $\rho$. For $V$, integration of the Laplacian over $x$ gives the second derivative of the horizontal integral in distributions. To justify the formula use smooth cutoffs tending increasingly to one with second derivative tending uniformly to zero, and test in compact subintervals of $r>0$. Positivity of $\Delta V$ and the bounded integrals justify passage to the limit. The convex integral bound then gives (2) as above.

Take $F_0$ from the dyadic subintervals of $Q$. The near test uses intervals of length $1/s$ including $Q$ at $s=1$ and the line Poisson kernel. The cost of $E\setminus F_0$ is at most $C_C\sqrt{\tau M}$ by Plancherel and bounded overlap. This proves (6) by choosing $\tau$, then $T$, then $L$.

Use now the smooth unit-packet partition of [onelevel.tex](../levels/onelevel.tex), on the unit slab $J$, with total transported density $D$. At each time and each lattice unit spatial interval $Q$, independently select a measurable partition $\mathcal P_{t,Q}$ of the occupied sites by disjoint integer intervals. Empty sites between modes may be assigned arbitrarily subject to the interval condition. Let

$$
Y(t,x)=\sum_{I\in\mathcal P_{t,Q}}|u_I(t,x)|^2
                                      \qquad(x\in Q).
$$

Every unit input with compact spectrum satisfies

$$
\int_E\sqrt D|u|\le C\epsilon+
                    C_\epsilon\left(\int_E Y\right)^{1/2}.           \tag{7}
$$

Multiply the interval fields at each time by a fixed translated bandlimited Schwartz function majorizing the cell in modulus. This enlarges all supports by a fixed constant. The sum of squared norms is controlled by $D(t,x_Q)$ at the center by the packet bound, spatial moderation and bounded overlap of the enlarged individual bands. The measured terms on $Q$ cost at most a fixed multiple of their original value. Apply (6), multiply by $\sqrt{D(t,x_Q)}$, and sum by spatial moderation and Cauchy–Schwarz using $\int_J\sum_Q D(t,x_Q)\,dt\lesssim1$. This proves (7), including for cellwise convex combinations by taking the least observed member on each cell.

Thus unrestricted (V) with translated density $W$ is equivalent to the assertion with $Y$ in place of the original measurement, uniformly over all these partitions. The trivial partition gives one implication. For the other, if $Y$ has vanishing integrated measurement on $E$, (7) gives vanishing integrated $\sqrt D |u|$ there. On $E'=E\cap\{|u|\le\sqrt D\}$ the squared measurement vanishes as well, so apply (V). On the remainder use $W\lesssim D\le\sqrt D |u|$. Compact spectrum suffices by approximation for the unrestricted statement.

The direction of (7) matters. It does not assert that invisibility of the original wave propagates to every partition. The periodic conclusion relied on the independent one-level estimate. Its exceptional times may depend on the coefficient vector, with uniform bounds on their measure and the resulting observation constant. The problem of combining all density ranges in the general line problem is still open here.

## The original thickness threshold is preserved

For the free line at unit time and lattice intervals of fixed length $\ell$, the existence of a uniform positive observation bound at a specified coverage $\eta$ is equivalent to the same assertion for the sums $Y$. Here take one partition independently on each such lattice cell, changing it freely with time. In (6) work on this fixed length by the same proof, allowing constants depending on $\ell$. On the smallest frequencies one may have to use the whole test cell in the Poisson estimate, which loses only a fixed factor. Equivalently cover each $\ell$-cell by finitely many unit intervals, extending each fixed partition to that interval and using only the portion of the event in the original cell. The overlap of these coverings is bounded in terms of $\ell$. This gives (7) for the indicated partitions.

For $0<\eta<1$, if the measured sum tends to zero on some detectors $A$, first remove from each $A_t\cap Q$ the points where $|u|>T\sqrt{D(t,x_Q)}$ for a fixed large $T$. The length removed is at most $C_\ell/T^2$ by local Bessel. On the remainder the integrated square tends to zero by (7) and moderation. Restore coverage exactly wherever there is a shortfall by taking the required length from the lowest values of $|u|^2$ in the current complement. Its measure before filling is at least $(1-\eta)\ell$ on those cells. Hence the extra integral costs at most $C_\ell/(T^2(1-\eta)\ell)$ times the total norm squared, by the average bound and disjointness. These choices are measurable using increasing quantiles, breaking ties by the spatial coordinate. Sending $T\to\infty$ contradicts any fixed positive bound at the original parameters. Conversely use the trivial partition. Here is a separate argument at full coverage.

If $\eta=1$ and the integrated $Y$ tends to zero, take translates $\chi_Q$ of a single smooth function supported in the closed cell and strictly positive in its interior. Then

$$
\int_J\sum_Q\|\chi_Q u(t)\|_2^2\,dt\to0.
$$

Indeed truncate $\widehat\chi$ smoothly at frequency $R\ge1$. For the truncated functions the enlarged interval spectra have overlap $O_\ell(R)$, so Plancherel bounds the squared norms by $C_\ell R$ times the summed squared interval norms after multiplication by the truncated functions. Restoring $\chi$ inside those norms costs $O_{\ell,N}(R^{-N})$ for every $N$, by Schwartz decay of the error with all fixed polynomial spatial weights and local Bessel summed over the partition. The same error estimate holds for the full field. The restored interval norms tend to zero by the assumption on $Y$. Let $R\to\infty$.

This forces the full wave to concentrate arbitrarily close to the lattice endpoints since each fixed inner subinterval has a positive minimum of $\chi_Q$. In particular for $h=2\pi/\ell$,

$$
\left|\int_J\int e^{ihx}|u(t,x)|^2\,dx\,dt\right|\to1.
$$

By Fourier inversion the modulus is at most

$$
\int |\widehat f(\xi)|\,|\widehat f(\xi+h)|
                   |\operatorname{sinc}(h\xi+h^2/2)|\,d\xi
$$

with unitary normalization and $\operatorname{sinc}(r)=\sin(r)/r$. By Cauchy–Schwarz, convergence to one would force the squared Fourier mass of $f$ into every neighborhood of $-h/2$, since the last factor is uniformly less than one away from that point. But then the displayed overlap tends to zero by disjointness from its translate, a contradiction.
