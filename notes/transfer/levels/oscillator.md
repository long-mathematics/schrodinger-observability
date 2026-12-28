# Long trials, the full oscillator period and a sharp two-copy identity

Working note. These are reductions, necessary conditions and a sharp obstruction to one method. They leave the general lower bound unproved.

## 1. An equivalent full-period test

Take the angular oscillator flow

$$
V_\theta=e^{-i\theta (D^2+X^2-1)/2},\qquad
 h_0(x)=\pi^{-1/4}e^{-x^2/2}.
$$

Here $X$ is multiplication by the coordinate and $D=-i\partial_x$. Write $d\theta_* = d\theta/(2\pi)$ on one full period. For each $0<\eta<1$ the moving-line bound for some finite time at every length is equivalent to existence of $a,c>0$ with

$$
\int_0^{2\pi}\|1_{A_\theta} V_\theta f\|_2^2d\theta_*\ge c\|f\|_2^2
$$

for every jointly measurable moving mask meeting each translated interval of length $0<\epsilon\le a$ in proportion at least $\eta$ at almost every angle (one common mesh per trial).

For the proof use the lens formula, verified by differentiating its right hand side for Schwartz data and then extending by unitarity,

$$
|V_\theta f(x)|^2=(\cos\theta)^{-1}
 \left|U(\tfrac12\tan\theta) f(x/\cos\theta)\right|^2,
 \qquad |\theta|<\pi/2.
$$

The complex prefactor in the unsquared identity has phase $\theta/2-x^2\tan\theta/2$. Given failed free trials of durations tending to infinity, arrange fractions tending to zero faster than $1/n^2$ and durations larger than $2n^3$. Dilate to $[-n,n]$, moving the initial datum to the midpoint. The new mesh tends to zero and the free observed integral is $o(1)$. The lens gives angular observed integral $o(1)$ on $|\tan\theta|\le2n$ since $d\theta/dt\le2$. Fill the excluded angles at cost $O(1/n)$ and extend by reflection in space after a half-turn, since $V_{\theta+\pi}f(x)=V_\theta f(-x)$. To maintain a fixed angular mesh, the varying transformed mesh $\epsilon_n\cos\theta$ can be handled in either of two ways. If one allows the coverage to decrease by an arbitrarily small fixed amount, test intervals of length $K\epsilon_n$ and fit full subintervals. To keep the same $\eta$, fill any shortfall to that coverage as explained below. The reverse passage restricts to $|\theta|\le\pi/4$, where the free times have length one, the Jacobians are bounded and the mesh is at most $\sqrt2\epsilon_n$. Adjust to a common mesh tending to zero and dilate back to the desired fixed length, yielding free trials with diverging durations.

Here and below a varying mesh bounded by $b_n\downarrow0$ may be made a single mesh at the same $\eta$. In lattice cells of length $l_n=\sqrt{b_n}$, full subintervals give coverage at least $\eta-b_n/l_n$. Increase coverage to $\eta+4\sqrt{l_n}$ wherever needed by adding the part of the missing set with lowest density. This costs at most $C_\eta\sqrt{l_n}$ of the total observed-plus-unobserved mass by averaging on each complement of size at least $(1-\eta)l_n/2$. Measurable quantiles with ties cut from the left suffice. Every translated interval of length $\sqrt{l_n}$ then has proportion at least $\eta$, by losing at most two boundary cells. The case $\eta=1$ is immediate.

## 2. A coherent-state necessity test

Put $d\nu(z)=dq\,dp/(2\pi)$, $T_z f(x)=e^{ip(x-q/2)}f(x-q)$, $X_\theta z=q\cos\theta+p\sin\theta$, and

$$
\mu(z)=|\langle f,T_z h_0\rangle|^2,\qquad
 I(z)=\int \frac{\mu(w)}{1+|z-w|}\,d\nu(w).
$$

For unit data $\int\mu\,d\nu=1$ by Plancherel in modulation. On any invisible oscillator sequence at uniformly bounded mesh,

$$
I(z)/\mu(z)\longrightarrow\infty\quad\text{in }\mu\,d\nu\text{-probability}.
$$

Indeed $V_\theta T_z=T_{(q\cos\theta+p\sin\theta,p\cos\theta-q\sin\theta)}V_\theta$, by differentiating the two sides, and $V_\theta h_0=h_0$. Thus the projected density of $\mu\,d\nu$ is $m_\theta=|h_0|^2*\rho_\theta$ with $\rho_\theta=|V_\theta f|^2$, by Plancherel again. Fix a window radius $a\ge1$ at least twice the largest mesh. Set

$$
M_\theta(z)=\int_{|X_\theta(w-z)|\le2a}\mu(w)\,d\nu(w).
$$

Angular averaging of the strip gives $\int M_\theta(z)d\theta_*\le C_a I(z)$. The actual mass of $\rho_\theta$ in the window $|x-X_\theta z|\le a$ is at most $C M_\theta(z)$ by the Gaussian marginal. For $I\le B\mu$, angles satisfying $M_\theta(z)\le 2C_a B\mu(z)$ occupy at least half the period. At each fixed $\theta,x$ the set of retained centers with $|x-X_\theta z|\le a$ has $\nu$-measure at most $2C_aB$, ignoring centers of zero density. In fact $M_\theta(z)$ dominates the total $\mu$-mass of this entire set.

If $I\le B\mu$ on positive limiting probability, Fubini now selects centers for which the observed mass inside the window on retained angles, divided by $\mu(z)$, tends to zero. The full, unobserved-plus-observed, window integral over all angles divided by $\mu(z)$ remains bounded. Translate back by $T_z^{-1}$ and divide by $\sqrt{\mu(z)}$. At each spatial coordinate in the fixed window the resulting wave is a Hardy function in $e^{-i\theta}$ for almost every coordinate, since its time Fourier coefficients are the Hermite series and the squared norms sum integrably. Its constant term has modulus $h_0(x)$. Jensen at the origin gives for $K>1$

$$
K^{d(x)} |h_0(x)|^2\le
  \int K^{1_E(\theta,x)} |V_\theta T_z^{-1} f(x)|^2/\mu(z)\,d\theta_*,
$$

where $E$ is the shifted observation on retained angles and $d(x)=\int 1_E(\theta,x)\,d\theta_*$. The window has fixed positive observed area by coverage. Thus $d(x)$ is bounded below on a set of fixed positive length. After integration the right hand side is bounded independently of $K$ in the sequence limit, and the left hand side diverges with $K$. This proves the claim.

The same argument works if a positive fraction of the period is observed, changing the angle threshold accordingly. This is a rotational, full-time version of the single-packet obstruction. It cannot settle observability on diffuse arrays.

## 3. A sharp positive-operator comparison

Take two independent copies of the same unit datum, use the orthogonal rotation

$$
F(X,Y)= f((X+Y)/\sqrt2) f((X-Y)/\sqrt2)
       =\sum_{j\ge0} F_{2j}(X) h_{2j}(Y).
$$

The coefficients of odd order vanish by symmetry. The two-copy oscillator commutes with this rotation by direct computation of its generator. For a bounded positive operator $P$ on the center coordinate put

$$
Z_{\theta,Y}(X)=V_\theta^*\big[(V_\theta f)((\cdot+Y)/\sqrt2)
                              (V_\theta f)((\cdot-Y)/\sqrt2)\big](X),
 \qquad G_r(x)=(\sqrt\pi r)^{-1}e^{-x^2/r^2}.
$$

Then for every $r>0$,

$$
\int \|P^{1/2} Z_{\theta,0}\|_2^2\,d\theta_*\le
 \int\!\int (G_r(Y)+G_{1/r}(Y))\|P^{1/2} Z_{\theta,Y}\|_2^2\,dY\,d\theta_* . \tag{A}
$$

This permits arbitrary positive tests after undoing the center evolution. Indeed
$Z_{\theta,Y}=\sum_j e^{-2ij\theta} F_{2j} h_{2j}(Y)$.
Angular Parseval gives the two sides as sums with common weights $\langle P F_{2j},F_{2j}\rangle$. The scalar factors are $|h_{2j}(0)|^2=\pi^{-1/2}c_j$ and $S_{2j}(r)+S_{2j}(1/r)$, where $S_n(r)=\int G_r |h_n|^2$ and $c_j=4^{-j}\binom{2j}j$. The generating function obtained from the diagonal Hermite Gaussian kernel is

$$
\sum_{n\ge0} z^n \int G_r |h_n|^2=
 \frac{(1-z)^{-1/2}(1+\alpha z)^{-1/2}}{\sqrt{\pi(1+r^2)}},
 \quad \alpha=\frac{1-r^2}{1+r^2}.
$$

For completeness, the diagonal kernel is $[\pi(1-z^2)]^{-1/2}\exp[-x^2(1-z)/(1+z)]$. It follows by integrating the product of the two Hermite generating functions $e^{2xt-t^2}$ against a standard complex Gaussian with parameters $t=\sqrt{z/2}\,w$ and $t=\sqrt{z/2}\,\bar w$, using $\mathbb E w^m\bar w^n=n!1_{m=n}$.

Define

$$
A(t)=\sqrt{1-t}\sum_{\ell=0}^{2j}c_\ell c_{2j-\ell}t^\ell,
 \qquad E(t)=\tfrac12(A(t)+A(-t)).
$$

Since replacing $r$ by $1/r$ negates $\alpha$, the generating function gives

$$
\sqrt\pi\big(S_{2j}(r)+S_{2j}(1/r)\big)=\sqrt2\,E(\alpha).
$$

Every nonconstant coefficient of $\sqrt{1-t}$ is negative. For $1\le k\le 2j$, the coefficient of $t^k$ in $A$ is nonnegative. Indeed in all the negative terms replace $c_{2j-\ell}$ by the larger $c_{2j-k}$, giving the lower bound $c_{2j-k}[t^k]\sqrt{1-t}(1-t)^{-1/2}=0$. Above degree $2j$ all coefficients are negative. By absolute convergence at the endpoints and this single sign change,

$$
E(t)\ge (1-|t|^{2j})E(0)+|t|^{2j}E(1),\qquad |t|\le1,
$$

using $|t|^0=1$. Here $E(0)=c_{2j}$ and $E(1)=c_j/\sqrt2$, the latter by extracting degree $2j$ in $(1-z^2)^{-1/2}$. Both are at least $c_j/\sqrt2$, since the ratio $c_j/c_{2j}$ increases to $\sqrt2$ by the recurrence $c_{j+1}/c_j=(2j+1)/(2j+2)$ and Stirling.

This proves (A) for finite series. Its bound at $P=1$ extends the diagonal evaluation to arbitrary data in $L^2$ by approximation. Indeed the same bounded trace proof at $Y=0$ applies to arbitrary two-copy inputs by retaining only even coefficients. Product approximants converge to the actual diagonal square also in spatial $L^1$, uniformly in time, identifying the limit.

For $P=1$, the Jacobians in (A) give

$$
\int\!\int \rho_\theta^2\,dx\,d\theta_*\le
 \int\!\int \left[(G_r*\rho_\theta)^2+(G_{1/r}*\rho_\theta)^2\right]\,dx\,d\theta_* . \tag{B}
$$

In particular for $0<r\le1$ the right hand side is at most twice the squared norm of $G_r*\rho$, by Gaussian smoothing. The stronger conclusion by Plancherel is

$$
\int\!\int |\rho_\theta-G_r*\rho_\theta|^2\,dx\,d\theta_*
 \le \int\!\int (G_{1/r}*\rho_\theta)^2\,dx\,d\theta_*.
$$

For $r=1$ the factor two is optimal even among two identical copies. Take $f=h_N$. The creation-operator transformation
$(a_1^* a_2^*)^N/N!=((a_X^*)^2-(a_Y^*)^2)^N/(2^N N!)$
on the ground state gives $\|F_{2j}\|_2^2=c_j c_{N-j}$. The numerator weights after evaluation at zero are proportional to $c_j^2 c_{N-j}$, whose sum is comparable to $N^{-1/2}\log N$ by splitting at $N/2$. Every bounded set of indices has negligible proportion. Dividing the left hand side by a single smoothed integral at $r=1$ therefore gives a ratio tending to two.

These saturating data are nevertheless visible. On $|x|\le\sqrt N/2$, write $q=\sqrt{2N+1-x^2}$, $h_N=A\sin\gamma$, $h_N'=qA\cos\gamma$. The equation $h_N''+q^2 h_N=0$ gives $|(\log A)'|\le |q'/q|$ and $|\gamma'-q|\le |q'/q|$. The values at zero above and the derivative formula $h_N'(0)=\sqrt{2N}\,h_{N-1}(0)$ give $A^2\asymp N^{-1/2}$ throughout that interval. The phase speed is comparable to $\sqrt N$. In each fixed unit subinterval the portion with $|\sin\gamma|<\delta$ has length $O(\delta+N^{-1/2})$, by counting periods. Hence every detector of fixed positive coverage at a mesh tending to zero captures a fixed positive fraction, by choosing $\delta$ small and summing the inner unit cells.

## 4. What the scalar estimate yields

With mesh $\epsilon\to0$, write $m_\theta=G_1*\rho_\theta$ and let all integrals here use $dx\,d\theta_*$. Then

$$
\int_{A^c} m^2 \le (1-\eta+C\epsilon)\int m^2.
$$

In fact the cell-mean replacement error is bounded by $\epsilon\int |\partial_x(m^2)|\le C\epsilon \int m^2$. To bound the derivative use $|G_1'|\le C G_{\sqrt2}$ and $L^2$-contraction of further Gaussian smoothing. Also $\int \rho m\ge\int m^2$ by Plancherel. Thus (B) and Cauchy give

$$
\int_A\rho\ \ge \big[1-\sqrt{2(1-\eta+C\epsilon)}\big]_+^2
 \frac{(\int m^2)^2}{\int \rho m^2}.
$$

For $\eta>1/2$ invisibility therefore forces the displayed moment ratio to go to zero. This criterion is restricted in two independent ways. The factor two is sharp, and the moment ratio can vanish by superposing widely separated components of very unequal total mass and extent. The operator comparison (A) does not allow a test varying arbitrarily with angle. Substituting multiplication by $1/m_\theta$ into (A) after the evolution would destroy angular orthogonality. This is the first unproved transition in an attempted self-normalized use.

At general reciprocal widths the same proof gives more. Write $m_r=G_r*\rho$, $E_r=\int m_r^2$, $J_r=\int\rho m_r^2$, and take $0<r\le1$. Then

$$
\int_A\rho\ \ge
 \left[1-\sqrt{(1-\eta+C\epsilon/r)(1+E_{1/r}/E_r)}\right]_+^2
 \frac{E_r^2}{J_r}.
$$

Thus for every coverage $\eta>0$, along an invisible sequence and any chosen widths with $\epsilon/r\to0$ and $\liminf E_r^2/J_r>0$, necessarily
$\liminf E_{1/r}/E_r\ge \eta/(1-\eta)$. The statement is uniform in the varying widths because only the derivative bound, proportional to $1/r$, changed in the argument.

## 5. How much angular variation the two-copy identity permits

The operator comparison has a quantitative localization at the angular scale set by the relative oscillator order. The scale is optimal, even for two identical copies.

Take an integer $N\ge1$. In the definition of $Z_{\theta,Y}$ retain only relative orders $2m$ with $m\ge N$, writing the result $Z^N_{\theta,Y}$. Let $P_\theta$ be any bounded-operator trigonometric polynomial of degree at most $K$ on the center space. Write $\langle\cdot\rangle_\theta$ for normalized angular integration. Then

$$
\begin{aligned}
 &\left|\left\langle \int G_1(Y)
 (P_\theta Z^N_{\theta,Y}, Z^N_{\theta,Y})\,dY
 -\tfrac12(P_\theta Z^N_{\theta,0}, Z^N_{\theta,0})
 \right\rangle_\theta\right| \\
 &\qquad\le C\min\{1,(1+K)^2/N\} \sup_\theta\|P_\theta\|
     \left\langle\|Z^N_{\theta,0}\|_2^2\right\rangle_\theta .\tag{C}
\end{aligned}
$$

All constants are absolute. No positivity of the angular test is required.

To prove this define $v_m(Y)=h_{2m}(Y)/h_{2m}(0)$ as vectors of $L^2(G_1\,dY)$, with Gram matrix $B$. Gaussian integration of the product of the two Hermite generating functions gives $2^{-1/2}\exp(-(s-t)^2/2)$ before coefficient extraction, and hence

$$
B_{mn}=\frac{(2m+2n)!m!n!}{\sqrt2\,2^{m+n}(m+n)!(2m)!(2n)!},
 \qquad
 \frac{B_{m,n+1}}{B_{mn}}=\frac{2m+2n+1}{4n+2}.
$$

The diagonal satisfies $B_{mm}=c_{2m}/(\sqrt2 c_m)=1/2+O((m+1)^{-1})$. Since $B_{m,m+1}/B_{mm}=1-(4m+2)^{-1}$, consecutive vectors differ in norm by $O((m+1)^{-1/2})$. Thus

$$
\|v_m-v_j\|^2\lesssim (m-j)^2/N,\qquad
 |(v_m-v_j,v_j)|\lesssim(1+(m-j)^2)/N
$$

for $m,j\ge N$. The second assertion follows by polarizing the squared distance, since the Gram matrix is real.

Put $b_m=h_{2m}(0)F_{2m}$. Partition the indices $m\ge N$ into consecutive blocks of length $K+1$. The two quadratic forms in (C) pair only equal or neighboring blocks by angular bandwidth. Within such a pair choose one index $j$ from their union and write $v_m=v_j+(v_m-v_j)$ on both blocks. The contribution using $v_j$ twice is the corresponding unsmoothed form times $B_{jj}$. A term using a difference once is bounded by the second distance estimate, angular Parseval on each block and Cauchy–Schwarz. The term with two differences is bounded by the first distance estimate in the tensor space with the center variable. Thus each error is

$$
O((1+K)^2/N)\sup_\theta\|P_\theta\|
 \left(\sum_{m\in I}\|b_m\|^2\sum_{m\in J}\|b_m\|^2\right)^{1/2}
$$

for blocks $I,J$. Sum by finite adjacency. The trivial uniform bound follows by Parseval and bounded $B_{mm}$.

For sharpness take $a=2\sqrt N$ and the normalized datum

$$
f(x)=\frac{h_0(x-a)+h_0(x+a)}{\sqrt{2(1+e^{-a^2})}}.
$$

For $m\ge N$, the two same-sign products vanish under relative truncation, and the opposite-sign products give

$$
b_m=h_{2m}(0)\,\frac{e^{-a^2/2}a^{2m}}{(1+e^{-a^2})\sqrt{(2m)!}}h_0.
$$

This follows by expanding the displaced relative ground states at $\pm\sqrt2a$ in the Hermite generating function. Let $s=\lceil\sqrt N\rceil$ and take the positive scalar operator $P_\theta=1+(-1)^s\cos(2s\theta)$. The central coefficients at $|m-2N|\le 3\sqrt N$ have norms comparable to $N^{-1/2}$, by Stirling on the Poisson probabilities with mean $4N$. Their signs alternate. The total $\sum_{m\ge N}\|b_m\|^2\asymp N^{-1/2}$, using the same lower bound and $|h_{2m}(0)|^2\lesssim N^{-1/2}$ for the upper bound. Moreover

$$
\frac{B_{m,m+s}}{B_{mm}}
 =\prod_{j=0}^{s-1}\left(1-\frac{2j+1}{4m+4j+2}\right)
 \longrightarrow e^{-1/8}
$$

uniformly for $|m-2N|\le\sqrt N$, by taking logarithms. Thus the off-diagonal terms of (C) in this central range have one sign and total modulus at least $cN^{-1/2}$. Any terms of opposite sign elsewhere cost at most $O(1/N)$ times the total squared norm since $B_{m,m+s}\le B_{mm}\le 1/2+C/N$, and the diagonal errors obey the same bound. Consequently the relative error need not vanish at angular frequencies of order $\sqrt N$. This is an obstruction to unrestricted angular localization of the asymptotic identity, and provides no counterexample to observation.
