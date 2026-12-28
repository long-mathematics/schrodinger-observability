# A weak logarithmic estimate for Gaussian packet sums on the line

28 December 2026. AI-generated working proof. The general thickness question is open. No external audit or claim of priority is implied.

A family of line waves permits arbitrary packet widths, spacing, overlap, shifts in momentum and position, quadratic phases and Gaussian weights. It admits a uniform bound on how often a short shift moves the energy into an exceptionally dark region. At logarithmic threshold $s$ the bound is $C/s$. The [periodic example](theta-tail.md) explains why summing this estimate to obtain a uniform entropy bound would be impossible, even within this family.

## The estimate

Use cycles in this note, with $\widehat f(k)=\int f(x)e^{-2\pi ikx}dx$. Write

$$
 \Theta(z;\tau)=\sum_{n\in\mathbb Z}e^{\pi i\tau n^2+2\pi i nz},
 \qquad
 f(x)=c_0 e^{\pi i A x^2+2\pi i Bx}\Theta(Cx+D;\tau).                 \tag{1}
$$

All the coefficients may be complex, with

$$
 \begin{pmatrix}\Im A&\Im C\\ \Im C&\Im\tau\end{pmatrix}>0 .
$$

Assume the function is nonzero and choose the scalar to make its norm one. This condition gives Gaussian decay of the absolute values in the joint variables $(x,n)$ up to linear terms. For instance, translating a fixed Gaussian with complex quadratic phase in equal steps, modulating in equal steps, weighting the terms by a Gaussian in the integer index and applying a real quadratic phase in that index gives (1). There is no requirement of disjoint packets or a separation between spatial scales.

Let $u(t)=e^{it\partial_x^2/(4\pi)}f$, $\rho=|u|^2$. Let $\nu$ be any probability on $[-1,1]$ and $M=\nu*_x\rho$. Then for every interval $J$ of finite length,

$$
 \boxed{\displaystyle
 \int_{J\times\mathbb R} (M-e^s\rho)_+\,dx\,dt
      \le \int_{\{M>e^s\rho\}\cap(J\times\mathbb R)} M\,dx\,dt
      \le \frac{K(1+|J|)}{s},\qquad s\ge1 .}                         \tag{2}
$$

Here and below $K$ denotes an absolute constant which may change. The proof even permits $\nu$ to vary measurably with time. A fixed different displacement radius is handled by parabolic scaling, and the time convention in the other notes by a constant change of time.

In particular (2) proves [the translation property (V)](README.md) uniformly in this class. For a moving detector with fixed positive coverage at length two choose the uniform probability on $[-1,1]$. Its measurement against $M$ is at least the coverage times $|J|$. Integrate $M\le (M-e^s\rho)_++e^s\rho$ on the event and take $s$ sufficiently large to get a positive lower bound for the measured fraction. The first integral in (2) also has the same bound under any probability mixture of the **intensities**, by convexity.

## Evolution and alternative representations

Put
$$
 \Delta=(\Im A)(\Im\tau)-(\Im C)^2,\qquad
 L^2=1+|C|^2/\Delta .
$$

The evolving function has form (1) with quadratic data

$$
 A_t=\frac A{1+tA},\qquad C_t=\frac C{1+tA},\qquad
 \tau_t=\tau-\frac{t C^2}{1+tA},\qquad
 \Delta_t=\frac{\Delta}{|1+tA|^2}.                                \tag{3}
$$

In fact the Gaussian of linear coefficient $B+nC$ propagates by changing this coefficient to $(B+nC)/(1+tA)$ and multiplying by
$(1+tA)^{-1/2}\exp(-\pi i t(B+nC)^2/(1+tA))$, with the continuous square root. This follows by the Gaussian Fourier integral. The series propagates term by term by summability in $L^2$. The determinant in (3) follows by taking imaginary parts.

One can also change the description of the same function by any integer matrix
$\left(\begin{smallmatrix}\alpha&\beta\\ c&d\end{smallmatrix}\right)$ of determinant one. Write $Z=c\tau+d$. The transformed quadratic data are

$$
 A'=A-\frac{c C^2}{Z},\qquad C'=\frac C Z,\qquad
 \tau'=\frac{\alpha\tau+\beta}{Z},\qquad \Delta'=\frac{\Delta}{|Z|^2}. \tag{4}
$$

Only the quadratic data matter here. Linear and constant factors are allowed throughout. For $\tau\mapsto\tau+1$ one uses a half-integer shift of the theta argument, since $n^2-n$ is even. For $\tau\mapsto-1/\tau$ use Gaussian Poisson summation,

$$
 \Theta(z;\tau)=(-i\tau)^{-1/2}e^{-\pi i z^2/\tau}
                         \Theta(z/\tau;-1/\tau).
$$

This proves the formulas for the generators. Composition gives (4), since the two denominators multiply and the new coefficient of $-C^2$ is the new bottom left entry divided by the product denominator. The Euclidean algorithm gives these generators, with the sign change from the square of inversion. Direct calculation of imaginary parts gives the last identity, and the new imaginary matrix is positive definite since $\Im\tau'>0$. Both transformations preserve $L$.

Take all primitive integer rows $j=(c,d)$ up to overall sign. Choose a top row completing each to a determinant-one matrix. For each such representation apply (4) at time zero and then (3). These operations commute on the quadratic data, by substitution. Write $A_{j,t},C_{j,t},\tau_{j,t},\Delta_{j,t}$ for the result. Introduce

$$
 \begin{aligned}
 Q_j(t)&=1/\Im A_{j,t}, & Y_j(t)&=\Im\tau_{j,t},\\
 a_j&=\Delta_{j,t} Q_j(t), & E(t)&=Y_j(t)/\Delta_{j,t}.
 \end{aligned}                                                       \tag{5}
$$

The quantity $a_j$ is independent of $t$ by (3), and $E$ is independent of $j$ by (4). In particular $Y_j=a_j E/Q_j$. At each time select a row maximizing $Y_j$. The lattice of $c\tau_t+d$ has a shortest nonzero vector, automatically primitive. After this choice translate the transformed real part into $[-1/2,1/2]$. Inversion cannot increase the height further, so the transformed modulus is at least one. Consequently the selected height satisfies

$$
                         Y_j\ge\sqrt3/2 .                             \tag{6}
$$

The choices can be made measurably by a fixed enumeration. Linear coefficients need not be chosen consistently at different times.

## A time estimate for all representations at once

The nonnegative quadratics below are regarded as real symmetric forms on $(1,t)^T$. We claim

$$
 \begin{aligned}
 &\det E=L^2,\qquad \det Q_j=1,\qquad E\ge Q_j\ge E/L^2,\\
 &\big|\{t\in J:\ 1/E(t)>s\ \text{or there exists }j
           \text{ with }Y_j(t)>s,\ 1/Q_j(t)>s\}\big|
        \le K(1+|J|)/s,\qquad s\ge1 .                               \tag{7}
 \end{aligned}
$$

For the original row $(0,1)$ one has $Q(t)=|1+tA|^2/\Im A$ and

$$
 E(t)=Q(t)+\frac{(\Im(C(1+t\overline A)))^2}{\Delta\Im A}.
$$

Indeed $E-Q=(\Im C_t)^2/(\Delta_t\Im A_t)$. Taking determinants yields $1+|C|^2/\Delta$ for $E$ and one for $Q$. This also shows $E-Q_j$ has rank at most one for every $j$. In coordinates in which $E$ becomes the identity, $Q_j$ has eigenvalues $1$ and $1/L^2$, proving the first line. Completing the square gives $\int_{\mathbb R}dt/E(t)=\pi/L$. This proves the estimate for $1/E$, and also all of (7) when $L\le2$ by the lower bound for $Q_j$.

For $L>2$, put

$$
 \Lambda_j(t)=(c\tau+d)(1+tA)-tc C^2,\qquad
 l_j\cdot(1,t)=\Im(C\overline{\Lambda_j(t)}).
$$

Then $C_{j,t}=C/\Lambda_j(t)$ and $\Delta_{j,t}=\Delta/|\Lambda_j(t)|^2$. It follows that

$$
 E-Q_j=\frac{a_j}{\Delta^2}\,l_j l_j^T,\qquad
 \frac1{a_j}=\frac{\Im A\,|c\tau+d|^2-c\,\Im(C^2(c\overline\tau+d))}
                         {\Delta}.                                  \tag{8}
$$

As a quadratic form in $(c,d)$, $1/a_j$ has determinant $L^2$. To check this, use the variables $c,d+c\Re\tau$ and write $u=\Re C,v=\Im C$. Before division by $\Delta$ the coefficients on the diagonal are $(\Im\tau)(\Delta+u^2)$ and $\Im A$, and the off-diagonal entry is $-uv$. Their determinant is $\Delta(\Delta+|C|^2)$.

Choose a real determinant-one matrix $S$ with $S E S^T=L\,\mathrm{Id}$. The vectors

$$
 z_j=\frac{S l_j}{\Delta\sqrt{L^2-1}},\qquad r_j=|z_j|
$$

are the primitive vectors, up to sign, of a lattice of area one. Indeed they are a linear image of the rows. By (8), the two eigenvalues of $S Q_j S^T$ are $1/L$ in the direction of $z_j$ and $L$ in the perpendicular direction, so $r_j^2=1/(L a_j)$. The determinant computation just made gives the area statement.

Write $S^{-T}(1,t)^T=\sqrt{k(t)}\,n_\varphi$, with a continuous lift of the angle, and let $\varphi_j$ be the direction of $z_j$ modulo $\pi$. Then $k=E/L$, $d\varphi/dt=1/k$, and the direction of this affine line runs through at most a half-circle. In particular

$$
 \frac1{Q_j(t)}=\frac{L}{k(t)D_j(\varphi)},\qquad
 Y_j(t)=\frac{L}{r_j^2 D_j(\varphi)},\qquad
 D_j(\varphi)=1+(L^2-1)\sin^2(\varphi-\varphi_j).                      \tag{9}
$$

For both quantities to exceed $s$ one needs $k<B_*^2$, $r_j<B_*$ with $B_*=\sqrt{L/s}$. Split $J$ into dyadic ranges $H\le k<2H$. Each consists of at most two intervals up to endpoints, since $k$ is quadratic. On the angular image $I$ of one such interval the condition requires

$$
 \operatorname{dist}(\varphi-\varphi_j,\pi\mathbb Z)
 \le \frac{K}{\sqrt{Ls}\max(\sqrt H,r_j)} .
$$

First group all lengths through $\sqrt H$ together, then double the upper endpoint $R_*$ of the group until reaching $B_*$. In each group the allowed angular radius is at most $d_*=K'/(\sqrt{Ls}\,R_*)$ for an absolute $K'$. Distinct primitive directions of length at most $R_*$ have separation at least $1/R_*^2$ on the circle modulo $\pi$, by the nonzero integer determinant. The number meeting the enlarged interval is thus $O(1+R_*^2(|I|+d_*))$. We have $R_*\le2B_*$, so $R_*^2d_*\lesssim1/s$. Summing the lengths in the groups by two geometric series costs at most

$$
             K\left(\frac1{\sqrt{Ls H}}+\frac{|I|}s\right).
$$

Multiply by $2H$ for the time measure. The terms $\sqrt{H/(Ls)}$ sum to $O(1/s)$ over $H<B_*^2$, and $\sum H|I|\le |J|$. This proves (7), including very short vectors of a highly elongated lattice.

## Intensity and its possible zeros at one time

Use the row from (6) at a fixed time. Drop the subscripts, so $A,B,C,D,\tau$ now denote these coefficients, $Q=1/\Im A$, $Y=\Im\tau$, $a=\Delta Q$ and $E=Y/\Delta$ at this time. Let

$$
 \beta(x)=-\Im(Cx+D)/Y,\qquad b(x)=\Re(Cx+D),\qquad \alpha=\Re\tau .
$$

Complete the real square in $n$ and then in $x$. With a scalar $K_0>0$ and a real $x_0$ the intensity is

$$
 \rho(x)=K_0 e^{-2\pi(x-x_0)^2/E}
 \left|\sum_n e^{-\pi Y(n-\beta(x))^2}
                  e^{\pi i\alpha n^2+2\pi i b(x)n}\right|^2 .        \tag{10}
$$

Define $P$ by replacing the squared modulus in (10) with the sum of squared moduli. It is a sum of positive Gaussians of width parameter $Q$, since $1/E+Y(\beta')^2=1/Q$. The following distance accounts for cancellations. In the plane with coordinates $(Y\beta,b)$ use the set

$$
 \mathcal Z=\left\{(Y(j+1/2),\,m+1/2-\alpha(j+1/2)):
                       j,m\in\mathbb Z\right\}
$$

and let $\delta(x)$ denote the distance from $(Y\beta(x),b(x))$ to $\mathcal Z$, truncated above at one. Uniformly,

$$
                     \rho(x)\asymp \delta(x)^2 P(x).                 \tag{11}
$$

Here is a direct proof that also works for $Y\ge1/2$. Reindex about the nearest integer $j$ to $\beta$ and reflect if needed so that the remaining offset $d$ is in $[0,1/2]$. If $\epsilon=\pm1$ is the sign used, divide the series by its central summand. The result is $\sum_{m\in\mathbb Z} w^{m^2}z^m$ with
$w=e^{\pi i\tau}$, $z=e^{2\pi Y d+2\pi i\epsilon(b+\alpha j)}$. Thus $1\le|z|\le1/|w|$ and $|w|\le e^{-\pi/2}<1/4$. Pair indices $-m$ and $m+1$ to obtain

$$
 (1+wz)\left[1+\sum_{m\ge1}w^{m^2}z^{-m}
                         \sum_{h=0}^{2m}(-wz)^h\right].
$$

The deviation of the bracket from one is at most
$\sum_{m\ge1}(2m+1)4^{-m^2}<4/5$. The sum of squared moduli divided by the squared central modulus is between one and an absolute constant by the same decay. Finally $|1+wz|$ is comparable to one truncated against the distance to the point with first coordinate $Y(j+\epsilon/2)$ and nearest allowed second coordinate. Indeed its radial factor is $e^{-2\pi Y(1/2-d)}$ and its angular displacement from cancellation is $2\pi$ times the distance of $b+\alpha(j+\epsilon/2)$ from $1/2+\mathbb Z$. All the other first coordinates have distance at least $Y/2$ from $Y\beta$. This proves (11).

In the scaled variable $y=(x-x_0)/\sqrt Q$, the point defining $\delta$ runs on a line with speed

$$
             \zeta=|C|\sqrt Q,\qquad Y=a+(\Im C)^2 Q .                \tag{12}
$$

The set $\mathcal Z$ has separation at least $1/\sqrt2$. For $\zeta>0$ and $0<r<1/8$, in any $y$ interval of length $H$ the subset with $\delta<r$ has length at most

$$
                          K r(H+1/\zeta).                            \tag{13}
$$

In fact a segment of length $\zeta H$ meets at most $K(1+\zeta H)$ disks of radius $r$ by separation, and each accounts for at most $2r/\zeta$ in $y$.

## Good times when the speed is not small

Discard the times in (7), for the parameter $s\ge1$. The remaining times satisfy

$$
           1/E\le s,\qquad 1/Q\le s\quad\text{or}\quad Y\le s,         \tag{14}
$$

where the first inequality is always required. First assume $\zeta\ge1/10$ and put $\mu=P/\int P$, $\mu_1=\nu*\mu$. Both are probability mixtures of Gaussians proportional to $e^{-2\pi(x-z)^2/Q}$ with arbitrary centers. Equation (13), summed on unit intervals in $y$ from each center with Gaussian weights, gives

$$
                \mu\{\delta<r\}+\mu_1\{\delta<r\}\le K r .
$$

We use the density names for their probability measures as well. Choosing a small fixed $r$, (11) and the normalization now give $\rho\asymp\delta^2\mu$ and $M\le K\mu_1$.

We claim $\int\mu_1^2/\mu\le K e^{K s}$. For $1/Q\le s$ use the inequality

$$
 \int \frac{(\nu*\mu)^2}{\mu}\le e^{4\pi/Q}                          \tag{15}
$$

for any probability mixture of the stated Gaussians. For a single center and shift $h$ the integral is $e^{4\pi h^2/Q}$ by completing the square. Apply Cauchy–Schwarz in the joint mixture over centers and shifts, pairing each shifted Gaussian with its own original. For $Y\le s$ the sum $\sum_n e^{-2\pi Y(n-\beta)^2}$ lies between $e^{-\pi Y/2}$ and an absolute constant. Thus $\mu$ is comparable, within factors $K e^{K s}$ in both directions, to a single normalized Gaussian at $x_0$ with width parameter $E$. Use (15) with $E$ and $1/E\le s$. This proves the claim in either case.

Consequently $\mu_1\{\mu_1>e^{K' s}\mu\}\le K e^{-s}$ for sufficiently large absolute $K'$. The set where $\delta<e^{-s}/10$ also costs $O(e^{-s})$ in $\mu_1$. Off these two sets $M\le e^{K'' s}\rho$. This gives the desired exponential tail at each such good time.

## Good times at small speed

Now let $\zeta<1/10$. This case includes arbitrarily close cancellation of two almost identical Gaussian packets. From (12) and (6), $Y/a\le2$ and $1/Q\le 2/E\le2s$. In $y$ coordinates,

$$
 K^{-1}e^{-K y^2}\le P(x_0+\sqrt Q\,y)/P(x_0)\le K e^{-y^2/K}.        \tag{16}
$$

Indeed the envelope in (10) has exponent $-2\pi(a/Y)y^2$. The log derivative in $\beta$ of the positive Gaussian sum is $O(Y)$, since the weighted average of $|n-\beta|$ is bounded uniformly. For the latter bound divide by the nearest term, retain neighbors at distance at most one directly and sum the Gaussian tails. Along $y$ this derivative costs at most $K\zeta$ by (12). Absorb the resulting linear exponent into the Gaussian bounds.

Let $d(y)=\delta(x_0+\sqrt Q\,y)$, $D_0=d(0)+\zeta>0$. If this last quantity vanished the wave would be zero by (11). We have $d(y)\le D_0(1+|y|)$. On a subset of $[-1,1]$ of length at least one we have $d(y)\ge c D_0$ for an absolute $c>0$. If $d(0)>2\zeta$ use the Lipschitz bound. Otherwise apply (13) with $r=cD_0\le3c\zeta$. Thus (11), (16) and normalization imply for the probability density $p(y)=\sqrt Q\,\rho(x_0+\sqrt Q\,y)$ that

$$
     K^{-1} e^{-K y^2}(d(y)/D_0)^2\le p(y)\le K e^{-y^2/K}.          \tag{17}
$$

The density corresponding to $M$ is a mixture of translates of $p$ by at most $\sqrt{2s}$. It is bounded and gives mass at most $K e^{-s}$ to $|y|>B_*\sqrt s$ for a sufficiently large absolute $B_*$. In the remaining interval the set $d(y)<e^{-s}D_0/4$ has length at most $K s e^{-s}$. Indeed it is empty if $d(0)>2B_*\sqrt s\,\zeta$ by the Lipschitz estimate. In the other case $\zeta>0$ and $D_0\lesssim\sqrt s\,\zeta$, so (13) applies. On its complement (17) gives a lower bound $e^{-K s}$. This again gives $M\le e^{K' s}\rho$ except for $M$ mass $O(s e^{-s})$.

Integrate the two good-time bounds, add the discarded time from (7) using $\int M=1$, and rescale $s$ by an absolute factor. For bounded thresholds use the trivial mass bound. This proves (2).

The argument uses a single complex theta series after every transformation. It does not cover a coherent sum of unrelated such series with cancellations between them.

[Checks](../../../checks/plane-line/check_theta_line.py) test the changes of quadratic data, the lattice identities, the Gaussian propagation and the zero factorization.
