# A moving ancestor chosen after seeing the mask

**Working draft.** This argument has not undergone independent review.

Use the setup, masses and notation of [combs.md](combs.md). The detector weights $0\le g_{t,x}(y)\le1$ here may be arbitrary measurable functions supported in $|y|\le1$, without coverage or Fourier conditions. Set

$$
L_I(t,x)=\int g_{t,x}(y)|u_I(t,x+y)|^2dy .
$$

All comparisons at the same point use the same weight. Fix $B,c,\delta>0$. Call a target $C$ eligible if it is a leaf, or if $H_C\ge\delta$ and $1-\max_{j\ {\rm child\ of}\ C}m_j/m_C\ge\delta$. We prove

$$
\lim_{\epsilon\downarrow0}\ \sup_{\rm arrays,\ weights}
 \sum_C\int_{J\times\mathbb R} m_C\,1_{\{C\ \mathrm{eligible},\ L_C\ge c m_C\}}
    1_{\{\exists I\supseteq C:\ m_I\le Bm_C,\ L_I\le\epsilon m_I\}}\,dt\,dx=0 .
                                                                    \tag{P}
$$

Here $I$ ranges over true tree ancestors including $C$. Both the ancestor and the target can depend on the base point. The only use of eligibility is to sum estimates on the targets via (11) of [combs.md](combs.md).

## 1. Small values at variable interior heights

Use the lower half-plane coordinate $z=s-ir$. Let $T\subset[-1,1]$, and let measurable $0<h(t)\le h_*\le1/4$ take finitely many values on $T$. For a holomorphic $F$ assume

$$
\begin{split}
 |F(t-ih(t))|&\le\epsilon\quad(t\in T),\\
 |F(s-ir)|&\le K_A\quad
 \text{if } |s-t|\le Ar,\quad h(t)/A\le r\le A,\quad t\in T.
 \end{split}                                                       \tag{1}
$$

For each fixed $\beta>0$, if $|T|\ge\beta$ then $\sup_{|s|\le1}|F(s-i)|\to0$ uniformly as $\epsilon\to0$ for fixed cone bounds. It suffices to take one large $A=A(\beta)$. There is no lower bound on the heights uniform over the trials.

By inner regularity restrict to compact subsets at each height retaining at least $\beta/2$ in total. Write $\Gamma=\{t-ih(t):t\in T\}$ for the resulting compact graph. Consider

$$
U(s-ir)=\int_T \frac1{2h(t)}
         \log\!\left(1+\frac{4r h(t)}{(s-t)^2+(r-h(t))^2}\right)dt .
$$

It is harmonic off $\Gamma$, nonnegative and bounded above by an absolute constant $C$. Indeed outside $|s-t|+|r-h(t)|<r/2$ the integrand is at most $C r/((s-t)^2+r^2)$. Inside, $h(t)\asymp r$ and the integrand is bounded by $C r^{-1}\log(1+C r^2/(s-t)^2)$, also uniformly integrable. At $s-i$, $|s|\le1$, we have $U\ge c_0\beta$ for an absolute $c_0>0$.

On the boundary of the open union of the cones in (1), $U\le C'/A$. At the top this follows from the bounded length of $T$. Else each $t$ has either $|s-t|\ge Ar$, controlled by the tail of the Poisson bound, or $h(t)\ge Ar$, where the bound $C r/((s-t)^2+A^2r^2)$ applies. Take $A$ large enough that $C'/A<c_0\beta/2$. The whole graph is interior to the union, and the points $s-i$ in question are in it. Apply the maximum principle on this bounded open union minus $\Gamma$ to $\log|F|+L U$, with $K_A\ge1$. The boundary upper limits are at most $\log K_A+LC'/A$ on the outside and $\log\epsilon+LC$ on the graph. For fixed $L$ the latter is nonpositive when $\epsilon$ is small. Thus $\sup_{|s|\le1}|F(s-i)|\le K_A e^{-Lc_0\beta/2}$ then. Let $L\to\infty$.

## 2. Ray normalization and partitions of the outside sites

Put $d_Q=1+\operatorname{diam}(Q)$ in site coordinates. Fix a target $C$, any site $k\in C$, and $d=d_C$. We first prove the following local assertion, uniformly over all such choices. Use a ray segment

$$
t=t_0+\tau/d^2,\qquad x=x_0+2k\tau/d^2,\qquad |\tau|\le1,\quad |t_0|\le2.
$$

Let $S$ be the times $\tau$ on this segment in the event in (P), omitting the eligibility condition, and selecting one witnessing ancestor $I(\tau)$ measurably. Then

$$
|S|\to0.                            \tag{2}
$$

All masses beneath $C$ are comparable along the segment, by the transported weights. Normalize by $m_C(t_0,x_0)=1$ through a common rescaling of the fields. We have $m_C\asymp1$, $m_{I(\tau)}\lesssim B$ at each $\tau\in S$. We may assume $B\ge1$.

Suppose (2) fails on a sequence with $|S|\ge\beta_0>0,\ \epsilon\to0$. By the compact-band argument, the minimum $d_{I(\tau)}$ on these events tends uniformly to infinity. In detail, if it stayed bounded, both the ancestor and target normalized waves after common modulation would have a fixed compact Fourier bound and local polynomial growth by (9) of [combs.md](combs.md). Pass to fixed finite relative supports and normal-family limits at the offending points. Since $L_C\ge c m_C$, the detector has positive weight mass there by the bounded span. The ancestor limit vanishes identically by the small observed integral. Its distinct unit bands are disjoint, forcing the target limit to vanish, a contradiction.

Demodulate all waves by the same carrier at $k$, writing at real time

$$
U_Q(\tau,y)=e^{-ik(x+y)+ik^2t}u_Q(t,x+y).
$$

Each band at frequency $\xi$ in this notation has temporal phase $\exp(-i(\xi-k)^2\tau/d^2)$, apart from a constant. Extend each $U_Q$ to complex $\tau$ by this formula. All bandwidths are finite separately in each trial.

Partition the sites outside $C$ by the successive proper ancestors $P$ of $C$, taking at $P$ the children other than the one on the path to $C$. If the path label is $i_0$, group the others by $s\le |j-i_0|<2s$, $s$ dyadic from one up. For each nonempty group write $\ell=sG_P$, and write $V_\ell$ for the field on the group. Process these groups from the inside out, in increasing scale. The scales are at least geometrically increasing by (17) of [combs.md](combs.md) and the AP separation. Each group has $\ell/2\le|\xi-k|\le3\ell$. With $A$ in the AP gap assumption sufficiently large, the first scale is at least $c_1 A d^2$, hence well beyond $2d$. Likewise the first group strictly outside any ancestor $I$ has $\ell\ge c_1 A d_I^2$. These properties follow since a parent child radius is at least half its site diameter and at least one.

Write $m_{\le\ell}$ for the sum of masses of $C$ and the groups through $\ell$, evaluated along the ray. All these sites satisfy $|j-k|\le3\ell+1$. The ratios $m_{\le\ell}/m_C$ and their reciprocals vary under a real translation $\Delta\tau$ by at most a factor $C\langle\ell\Delta\tau/d^2\rangle^{40}$. Their $p$-th derivatives are bounded in modulus by $C_p(\ell/d^2)^p$ times their respective values. These statements follow directly by differentiating and translating the polynomial weights, then using positive sums and the reciprocal rule.

## 3. One holomorphic function for all the selected ancestors

Let $I_*$ be the smallest selected ancestor on the segment. The ancestors form a chain, so this is well defined. Its $d_{I_*}$ tends to infinity, and all groups after it have $\ell\to\infty$ uniformly. If $I_*$ is the root, sums after it are empty. Choose a smooth $0\le\theta\le1$ equal to one through $B$ and zero past $2B$. For groups outside $I_*$ put

$$
\lambda_\ell(\tau)=\theta(m_{\le\ell}/m_C),\qquad
 b_\ell=K_{\ell^2/d^2}*\lambda_\ell,\qquad K_L(v)=L K(Lv).
$$

Take $K$ Schwartz with Fourier transform equal to one near zero and supported in $[-\kappa,\kappa]$, for small fixed $\kappa>0$. These are convolutions in the real ray parameter. Use the entire extension of the kernel for complex arguments. Define

$$
F(\tau,y)=U_{I_*}(\tau,y)+
                       \sum_{\ell\ {\rm outside}\ I_*}
                              b_\ell(\tau)V_\ell(\tau,y).         \tag{3}
$$

We need quantitative control at complex points. Put $L=\ell^2/d^2$, $v=Lr$, and take $\tau\in[-1,1]$, $|s-\tau|\le A' r$ with fixed aperture $A'\ge1$. The following estimates hold, allowing constants and fixed polynomial exponents to depend on the aperture:

$$
\begin{split}
 |b_\ell(\tau)-\lambda_\ell(\tau)|&\le C_N\ell^{-N},\\
 |b_\ell(s-ir)|&\le C (1+v)^C e^{\kappa v}
                    \frac{m_C(\tau)}{m_{\le\ell}(\tau)},\\
 |b_\ell(s-ir)-b_\ell(\tau)|&\le C\ell^{-1}(1+v)^C e^{\kappa v}.
\end{split}                                                       \tag{4}
$$

For the first, the $p$-th derivative of $\lambda_\ell$ costs $C_p(\ell/d^2)^p$ and the kernel has all higher moments zero. For the second, $|\lambda_\ell|\le 2B m_C/m_{\le\ell}$ and the complex kernel obeys

$$
|K(a-iv)|\le C_N(1+v)^N e^{\kappa v}\langle a\rangle^{-N}
$$

by Fourier integration by parts. Apply the ratio moderation on the real line, taking the decay order sufficiently large. For the third, convolve the first derivative of $\lambda_\ell$ and integrate on the complex segment of length $O_{A'}(r)$. We use $\ell r/d^2=v/\ell$.

For $|y|\le1$ one also has

$$
|V_\ell(s-ir,y)|\le C\sqrt{\ell}(1+v)^C e^{-c_2 v}
                              \sqrt{m_{\le\ell}(\tau)} ,           \tag{5}
$$

for an absolute $c_2>0$. Indeed apply the complex free multiplier relative to time $\tau$ on the group, cutting off smoothly to $\ell/3<|\xi-k|<4\ell$. Its kernel after demodulation is bounded by $C_N\ell(1+v)^{C_N}e^{-c_2 v}\langle\ell y\rangle^{-N}$ by scaling and Fourier integration by parts. Use (9) of [combs.md](combs.md) on unit intervals and weighted Cauchy–Schwarz. Fix $\kappa<c_2/10$. Choose $c_2$ small enough also for the same estimates with half the heat and with one scaled time derivative as used below.

For $\tau\in S$ abbreviate $I=I(\tau)$, and put

$$
h(\tau)=d^2/d_I^3 .
$$

These heights tend uniformly to zero. On the cone $|s-\tau|\le A'r,\ h(\tau)/A'\le r\le A'$, one has uniformly

$$
|F(s-ir,y)-U_I(s-ir,y)|=o(1),\qquad |y|\le1 .   \tag{6}
$$

Indeed for the added groups through $I$ the real cutoff $\lambda_\ell(\tau)=1$ by the mass bound. Equations (4)–(5) give a summable error $C_{A',B}\ell^{-1/2}$ per group, starting beyond $I_*$. For groups outside $I$, use the second estimate in (4) with (5) and $m_{\le\ell}\ge m_C$. The cost is at most $C_{A',B}\sqrt{\ell}\, e^{-c v}$, where $v\ge \ell^2/(A'd_I^3)$ and $\ell\ge c_1 A d_I^2$. This sum tends uniformly to zero. In particular enormous masses outside the current ancestor do not enter the estimate.

At height $h(\tau)$ the integrated error from the boundary prefix is small.

$$
\sup_{\tau\in S}
          \int_{-1}^1|F(\tau-i h(\tau),y)-U_I(\tau,y)|^2\,dy=o(1).
                                                                    \tag{7}
$$

Besides (6), use the spatial heat error with symbol $e^{-(\xi-k)^2/d_I^3}-1$, bounded by $C/d_I$ with the same bounds for the required site derivatives. Apply the local band Bessel estimate (9) of [combs.md](combs.md) with $m_I\lesssim B$.

## 4. Integrating the cone estimate without losing concentrated target mass

For $\tau\in S$, write
$M(\tau,y)=M_{\rm loc}|U_{I(\tau)}(\tau,\cdot)|(y)$
for the spatial centered maximal function using radii at most one. By the local maximal inequality and (9) of [combs.md](combs.md),

$$
\int_{-1}^1 M(\tau,y)^2dy\lesssim_B1 .
$$

For $|y|\le1$ and every point of the cone in (6),

$$
|F(s-ir,y)|\le C_{A',B}(1+M(\tau,y)) .                 \tag{8}
$$

Indeed the kernel for the prefix with complex time displacement from $\tau$ is bounded by $C_{A'}(d/\sqrt r)\exp(-c_{A'}d^2 y^2/r)$. Within distance one apply the maximal estimate for this radial majorant, and beyond use the unit interval estimates with $m_I\lesssim B$, since $\sqrt r/d\le\sqrt{A'}$. Use (6) to return to $F$.

Define

$$
N(y)^2=1+\int_S M(\tau,y)^2d\tau+
                         \sup_{|s|\le1}|F(s-i,y)|^2.
$$

Then

$$
\int_{-1}^1 N(y)^2dy\lesssim_B1.             \tag{9}
$$

For the last term use any $\tau\in S$ in (8) with $A'=3$ and integrate. This normalization avoids discarding a small spatial set on which the target might have large energy.

Write $q(\tau,y)=1_S(\tau)g_{t,x}(y)$ on the ray segment, zero outside. From (7) and the definition of $S$,

$$
\int q|F(\tau-ih(\tau),y)|^2d\tau dy=o(1).
$$

The height can be defined arbitrarily off $S$. We claim that

$$
\int q|F(\tau-i,y)|^2d\tau dy\to0 .              \tag{10}
$$

Fix $0<\gamma<1$ and $K_0>1$. Discard points where $q<\gamma$, where $M>K_0 N$ on $S$, or where $|F(\tau-ih(\tau),y)|>\epsilon' N(y)$ with $\epsilon'\to0$ sufficiently slowly. The cost in the left of (10) is $O_B(\gamma+K_0^{-2})+o(1)$, using (9), the maximal bound and the preceding small integral. At each fixed $y$, if the remaining $\tau$-section has length at least $\gamma$, apply (1) to $F(\cdot,y)/N(y)$ on that section, using (8). This gives $o(1)$ for the supremum of the normalized modulus at height one, uniformly in $y$ for fixed $\gamma,K_0$. On other sections use the bound one and the length bound. Integrate with (9), then let $K_0\to\infty$, $\gamma\downarrow0$. This proves (10).

## 5. Recovering the target at exactly the same points

For $\tau\in S$ define the spatial function

$$
Z(\tau,y)=U_{I_*}(\tau-i/2,y)+
        \sum_{\ell\ {\rm outside}\ I_*} b_\ell(\tau-i)V_\ell(\tau-i/2,y).
$$

Applying the spatial Fourier multiplier $e^{-\zeta^2/(2d^2)}$ to $Z$ gives $F(\tau-i,\cdot)$ exactly, since $\zeta=\xi-k$ in the demodulated coordinates. We have

$$
\int_j^{j+1}|Z(\tau,y)|^2dy\le C_B\langle j\rangle^{20}
                         \qquad (j\in\mathbb Z).                  \tag{11}
$$

The first term is a heat smoothing of $U_{I_*}(\tau,\cdot)$ at spatial scale at most one, and $m_{I_*}(\tau)\le m_{I(\tau)}(\tau)\lesssim B$. For each remaining term apply the second inequality of (4) at height one and (5) at height one half, allowing a factor $C\langle j\rangle^{10}$ on the latter right side. The product is bounded by $C\langle j\rangle^{10}\sqrt{\ell}\, e^{-c\ell^2/d^2}$ using $m_{\le\ell}\ge m_C$. The scales grow geometrically and $\ell\gtrsim d^2$, proving (11).

The field $U_C(\tau,\cdot)$ is recovered exactly from $F(\tau-i,\cdot)$ by a fixed smooth compactly supported multiplier in $\zeta/d$, namely $\rho(\zeta/d)e^{\zeta^2/d^2}$ with $\rho=1$ through radius one and zero from radius two. All other sites are outside this cutoff. We give the same-mask justification since no lower density of the sections is assumed. Partition the unit neighborhood into intervals of length $1/d$, allowing the last to extend slightly, and for a center $y_0$ normalize on its rescaled interval by the square root of

$$
R^2=\int_{\mathbb R}\langle z\rangle^{-40}
                          |Z(\tau,y_0+z/d)|^2dz.
$$

Ignore zero normalizations. By summing the translated weights and using (11), $\sum_{y_0} R^2/d\le C_B$. The normalized output $F(\tau-i,y_0+z/d)/R$ is a Gaussian smoothing of a function of weighted norm one. These outputs are a bounded normal family on compact complex sets, with uniform polynomial bounds on the real line. If their observed squared integral on the rescaled cell tends to zero for weights between zero and one, the same is true after the additional fixed smooth multiplier. For weights of mass tending to zero use boundedness. Otherwise every limiting entire function vanishes on positive measure by weak compactness of the weights, hence identically. Convolution by a Schwartz kernel then also tends to zero on the cell. By compactness, upon undoing normalization the cost for $U_C$ on the interval is bounded for every $\alpha>0$ by

$$
\alpha R^2/d+C_\alpha
                \int_{\rm interval} q(\tau,y)|F(\tau-i,y)|^2dy .
$$

Sum, integrate on $S$, and use (10). Let $\alpha\to0$. The result contradicts $L_C\ge c m_C\gtrsim c$ there and $|S|\ge\beta_0$. This proves (2).

## 6. Summation and use

For a target $C$, partition the time line into intervals of length $2/d^2$ and use the parallel rays of section 2 on each interval meeting $J$, with Lebesgue measure in the transverse coordinate $x_0$. The relevant centers satisfy $|t_0|\le2$. If eligibility holds somewhere on such a ray segment, it holds everywhere there with a fixed smaller threshold $\delta'>0$: all masses in the target are comparable, and $m_C^4 H_C$ is nondecreasing and homogeneous of degree four. For balance, compare the sums of masses except any one child. The leaf case needs no condition. By (2) and comparability, the event costs $o(1)$ times the integrated mass of this enlarged eligibility event over the segment. The error is uniform. Summing over all targets and integrating over $|t|\le3$, (11) of [combs.md](combs.md) and the leaf identity $\sum m_k=D$ give (P).

In particular, in any cell extraction made against the measure $D\,dx\,dt$, one can impose simultaneously for all fixed positive rational parameters the following consequence. For disjoint eligible targets $C$ assigned any witnessing ancestors $I(C)$ of $m_{I(C)}\le Bm_C$, if $\sum_C(m_C/m_{I(C)})L_{I(C)}/D\to0$, then $\sum_C L_C/D\to0$. Indeed take the exceptional normalized mass in (P) to be at most $1/r$ for $c=1/r$, with thresholds $\epsilon_r$ chosen to make the excluded probabilities summably small. For fixed $r$, targets without small witness cost are bounded using $L_C\le C_0m_C$ and the factor $C_0/\epsilon_r$ on the input. The rest cost at most $(1+C_0)/r$. Send $r$ to infinity after the sequence limit. Alternatively the integrated version follows directly by the same split and (P).

Thus a whole string of heavy-child moves with product of shares bounded below can be traversed at once if it ends at an eligible target. No assumption is made on the number of intermediate moves or on their individual cube values. This suffices for strings on which $H$ starts above a fixed positive threshold and grows by a factor at least $1+c(1-p)$ on each heavy-child move of share $p\ge1/2$, since $H\le1$ bounds the sum of $1-p$. The assertion by itself does not bound propagation down a string with vanishing product of shares.

[Detector guide](README.md)
