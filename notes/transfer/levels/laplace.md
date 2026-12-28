# A positive packet equation and a density-normalized determinant

28 December 2026. AI-generated working proof. This note gives identities, inequalities and a sufficient condition. There is no external audit or claim of priority. The general observation problem remains open.

A Lorentzian average in momentum and an exponential average in position give a nonnegative packet intensity. For the free evolution it is one entry of a symmetric matrix with zero divergence in moving coordinates. The determinant can have either sign locally. After integration over the momentum parameter and position it controls short translations of the **modulus** of the wave. This works even with the reciprocal of the local density as a weight. The space-time boundary formula controls the unweighted integral. The reciprocal introduces an extra term, given below.

## The field

Use the Fourier convention $\widehat u(p)=\int u(y)e^{-ipy}\,dy$, the unit line wave $u=e^{it\partial_x^2}f$ and $\rho=|u|^2$. Put

$$
 K_r(x)=\frac1{2r}e^{-|x|/r},\qquad M=K_r*\rho,\qquad
 U_h=K_r*\left[u(\cdot-rh)\overline{u(\cdot+rh)}\right],\qquad r>0 .
$$

Let $b\ge 1/(2r)$, $k\in\mathbb R$ and define

$$
 F=B+iC= i b\int_0^\infty e^{(ik-b)y}U_{y/(2r)}\,dy,\qquad
 d\alpha=\frac{dk}{\pi b}.
$$

All convolutions without an indicated variable are in position. In the frame of velocity $2k$ use the commuting derivatives

$$
 X=r\partial_x,\qquad T=\frac r{2b}(\partial_t+2k\partial_x).
$$

The following formulas hold for Schwartz data, with the two first-order equations interpreted distributionally for general $L^2$ data.

$$
 \begin{gathered}
 C\ge0,\qquad \int C\,d\alpha=M,\qquad
 |F|^2+|XF|^2\le 4brMC,\\
 TC=-XB,\qquad TB=X(C-M),\qquad
 (T^2+X^2)C=X^2 M=M-\rho .                              \tag{1}
 \end{gathered}
$$

In particular the two rows of the matrix with entries $C,B,B,M-C$ in that order are divergence free for $(T,X)$.

Here are proofs. At $b_0=1/(2r)$ set $a(v)=u(t,x+v)e^{-ikv}$, $S(s)=\int_{-s}^s a(v)\,dv$. Change variables from midpoint and difference to two offsets $v<w$. The exponential weight uses $|v+w|+|v-w|=2\max(|v|,|w|)$. Thus

$$
 F=\frac{i}{4r^2}\int_{v<w}
 e^{-\max(|v|,|w|)/r}a(v)\overline{a(w)}\,dv\,dw,\qquad
 C=\frac1{8r^3}\int_0^\infty e^{-s/r}|S(s)|^2\,ds .                  \tag{2}
$$

For the second formula write the weight as the integral of $e^{-s/r}/r$ above the maximum and symmetrize. The marginal follows from Plancherel in $k$. Split the first integral into the parts where $-v$ or $w$ is largest, respectively

$$
 L=\int_0^\infty e^{-s/r}a(-s)\overline{S(s)}\,ds,\qquad
 R=\int_0^\infty e^{-s/r}S(s)\overline{a(s)}\,ds .
$$

Differentiating the midpoint kernel with the physical arguments of $u$ fixed gives $XF=i(R-L)/(4r^2)$ and $F=i(R+L)/(4r^2)$. Cauchy–Schwarz gives $|L|^2+|R|^2\le (2rM)(8r^3 C)$. For higher $b$, $F/b$ is the convolution in $k$ of its value at $b_0$ with the probability density $(b-b_0)/(\pi((b-b_0)^2+k^2))$. This proves the first line of (1) by Jensen.

For the equations, the integrand $V(y)=U_{y/(2r)}$ before the exponential satisfies $\partial_t V=-2i\partial_x\partial_y V$ by the free equation. Integration by parts using $V(0)=M$ gives $(T+iX)F=-XM$. The last assertion uses $(1-X^2)K_r=\delta_0$. The static formulas extend by Cauchy–Schwarz and approximation. In particular $|V(y)|\le \|f\|_2^2/(2r)$, with the same bound after applying $X$. Both $V$ and $XV$ converge uniformly under strong approximation of the data, which also proves the distributional assertions.

## The determinant with and without a weight

Define $a_*=4br$ and

$$
 P=\int |F|^2\,d\alpha
   =\int_0^\infty a_*e^{-a_* h}|U_h|^2\,dh,\qquad
 \mathcal D=M^2-P=\int (MC-|F|^2)\,d\alpha .                       \tag{3}
$$

The middle identity follows by Plancherel. Also $P=2\int C^2\,d\alpha$ since the Fourier transform in $k$ of $F$ is supported on one half-line. Define the defect

$$
 H_h=\tfrac12\big(M(x-rh)+M(x+rh)\big),\qquad D_h=H_h-|U_h|\ge0.
$$

It is half the minimum over constant phases of the $K_r$-average about $x$ of $|u(z-rh)-e^{i\theta}u(z+rh)|^2$ in $z$. The phase may be chosen separately for each $t,x,h$.

**Theorem.** If $a_*\ge10$ and $v$ is any nonnegative nondecreasing finite function on $(0,\infty)$, then at every time

$$
 \boxed{\displaystyle
 \int \frac{v(M)}{M}\,\mathcal D\,dx
 \ \ge\ \frac34 \int v(M)\int_0^\infty
       a_* e^{-(a_*+1)h}D_h\,dh\,dx .}                            \tag{4}
$$

In particular one can take $v=1$, $v(M)=M$ or $v(M)=\min(1,M/\lambda)$ for any $\lambda>0$. The first choice implies $\int P/M\le1$, sharp at fixed $b,r$ by dilation to broad waves. It even gives

$$
 1-\int P/M\,dx\ \ge\
 \frac38\int_0^\infty a_* e^{-(a_*+1)h}
 \big\|\,|u|(\cdot+2rh)-|u|\,\big\|_2^2\,dh .                       \tag{5}
$$

Indeed the phase minimization dominates the difference of moduli. For sharpness take any fixed unit input $g$ at the time in question and dilate to $L^{-1/2}g(x/L)$. At fixed $h$ the $L^1$ distance of $U_h$ from $M$ tends to zero by translation continuity. Hence $\int |U_h|^2/M\ge(\int |U_h|)^2$ has lower limit at least one. Use Fatou and (4).

### Proof of the theorem

The log derivative bound $|XM|\le M$ gives $e^{-h}M\le H_h\le e^h M$. All terms are integrable since $M\le 1/(2r)$ and $a_*\ge10$. For each $h$,

$$
 \frac{M^2-|U_h|^2}{M}
 \ge 2(M-H_h)-\frac{(H_h-M)^2}{M}+e^{-h}D_h .                      \tag{6}
$$

The integral of the first term against $v(M)$ is nonnegative. After changes of variable it is the integral of
$(v(M(x))-v(M(x+rh)))(M(x)-M(x+rh))$.

To control the loss, use dimensionless offsets $z$, let $K=K_1$, $K_\pm=K(z\pm h/2)$ and $u_\pm=|u(t,x+r(z\pm h/2))|$. Then

$$
 H_h-M=\tfrac12\int (K_- - K_+)(u_+^2-u_-^2)\,dz .
$$

The inequalities $|K_--K_+|\le 2\sinh(h/2)K$ and $\int K(u_+-u_-)^2\le 2D_{h/2}$ imply

$$
 \frac{(H_h-M)^2}{M}
 \le 8\sinh^2(h/2)e^{h/2} D_{h/2}
 \le 2 h^2 e^{3h/2}D_{h/2}.
$$

Here $\int K(u_++u_-)^2\le4H_{h/2}$. Average the loss in (6) in $a_* e^{-a_*h}dh$ and change variables to $s=h/2$. Relative to $a_* e^{-(a_*+1)s}D_s\,ds$ the factor is at most

$$
 16s^2e^{-(a_*-4)s}\le \frac{64}{e^2(a_*-4)^2}<\frac14 .
$$

This proves (4). The condition on the width is used in this absorption. Positivity of $C$ alone would not give (4).

In fact $\mathcal D$ need not be pointwise nonnegative. At $r=1$ first use the unnormalized profile $e^{c|x|}$ with $0<c<1/2$ at a single time and evaluate at $x=0$. For each $h>0$, the integrand of $U_h$ contains $e^{2c\max(|z|,h)}$ in place of the $e^{2c|z|}$ in $M$, so $U_h>M$. The integrals in (3) are finite by $|U_h|\le e^h M$ for $4b\ge10$. Truncate the profile to large intervals and pass by monotone convergence. The strict sign survives truncation and normalization.

## Two space-time formulas

Write $I=[t_0,t_1]$. First there is a positive identity for each individual $k$. For Schwartz input and a smooth increasing function $\psi$ on $[0,\infty)$,

$$
 \int_{I\times\mathbb R}(\rho-M)\psi(C)\,dx\,dt
   =\int_{I\times\mathbb R}\psi'(C)|XF|^2\,dx\,dt
    -\frac r{2b}\left[\int B X\psi(C)\,dx\right]_{t_0}^{t_1}.        \tag{7}
$$

Indeed the Jacobian $T(B X\psi(C))-X(B T\psi(C))$ equals
$\psi'(C)(|XF|^2-XM\,XC)$ by (1). Integrate by parts in position using $X^2M=M-\rho$. If $v\psi'(v)\le1$ for $v>0$, the absolute value of the entire boundary term is at most $2r^2$, uniformly in $b,k$ and the two times. This uses $|B XC|\le 2brMC$. For example one may take $\psi(v)=\log(v+\epsilon)$ with any $\epsilon>0$. For fixed $\epsilon$ the identity extends to $L^2$ inputs by approximation. The bounds in (1), uniform convergence of $F,XF$ and $L^1$ convergence of $M,\rho$ justify the passage, including the spatial tails. This per-frequency error bound cannot just be integrated in $k$ over the whole line.

Second, for $4br\ge10$ the determinant satisfies

$$
 0\le\int_{I\times\mathbb R}\mathcal D\,dx\,dt\le \frac{5}{4b}.       \tag{8}
$$

Set $Q=r^{-1}\int_{-\infty}^x C(t,z,k)\,dz$. Since $XQ=C$ and $TQ=-B$, one has

$$
 T(QB)+X(Q(M-C))=MC-|F|^2.
$$

Integrate first in space-time and then in $d\alpha$. The only boundary contribution is
$\frac r{2b}[\iint QB\,dx\,d\alpha]_{t_0}^{t_1}$. Since $\int Q\,d\alpha\le1/r$ and
$|B|\le bM/(b-1/(2r))\le 5M/4$ by $|U_h|\le e^h M$, this gives the upper bound. The lower bound is (4) with $v(M)=M$. These calculations can first be made for Schwartz inputs. For general data, $C$ converges in $L^1(dx\,d\alpha)$ at either time by positivity, the marginal and pointwise convergence. Use the resulting $L^1(d\alpha)$ bound on the difference of the primitives uniformly in $x$ and the $L^1(dx)$ bound on the difference of $B$ uniformly in $k$ from the defining integral. The left side converges by (3), using $\|U_h\|_1\le1$, $\|U_h\|_\infty\le1/(2r)$ and the analogous difference estimates.

For a smooth bounded weight $w(t,x)$, the corresponding expression for $\int w\mathcal D$ is

$$
 \frac r{2b}\left[\iint wQB\,dx\,d\alpha\right]_{t_0}^{t_1}
 -\iiint Q\big(B\,Tw+(M-C)Xw\big)\,dx\,dt\,d\alpha .                \tag{9}
$$

Use Schwartz data and bounded first derivatives of $w$ here. Integrations in $y$ by parts in the defining integral give $B=O(\langle k\rangle^{-1})$, $C=O(\langle k\rangle^{-2})$ with integrable spatial bounds on compact time intervals, since $V(0)$ is real. Hence the terms with $k$ in (9) are integrable. For $w=1/(M+\lambda)$, $\lambda>0$, (4) gives a nonnegative lower bound for the left side, but $Tw$ on the right includes the derivative of the **whole** density in the frame $2k$.

## What the estimate detects

Suppose $E_t$ has fraction at least $\eta$ in each interval of length $1/b$. Then at any such time

$$
 \int\mathcal D/M\,dx
 \ \ge\ \frac34 e^{-11/5}\left(\frac\eta2-\int_{E_t}\rho\,dx\right)
 \quad (4br\ge10).                                                  \tag{10}
$$

Indeed average $\int_{E_t}\rho(x+z)\,dx$ over $0\le z\le1/b$. This is at least $\eta$ and is at most twice the observed mass plus twice the average of the squared modulus differences. On $0\le h\le 1/(2br)$ the exponential weight in (5) is at least $a_* e^{-11/5}$. This proves (10). Thus on an invisible sequence at vanishing mesh, the weighted determinant stays large even at $b$ equal to the inverse mesh and any fixed $r>0$, whereas the unweighted integral is small.

In fact no uniform analogue of (8) with a right side tending to zero is possible for $1/M$. Here is a check independent of visibility. Fix $r=1$, take $b=n$, $N=n^2$, $L=n^4$, and form the normalized sum of $g_L(x)=L^{-1/2}g(x/L)$ and $e^{iNx}g_L(x)$ with equal coefficients, where $g$ is a unit Schwartz function of compact spectrum. On $|t|\le1$ the evolved sum is within $o(1)$ in $L^2$ of
$2^{-1/2}g_L(x)(1+e^{iNx-iN^2t})$, uniformly, by scaling and the displacement $2Nt=o(L)$. Put $m=|g_L|^2$. Then $M=m+o(1)$ in $L^1$ and
$U_h=m\cos(Nh)+o(1)$ in $L^1$ uniformly for $0\le h\le1$. To see this, translating the envelope by bounded offsets costs $o(1)$ in $L^2$, and convolving $e^{iNx}m$ by $K_1$ gives $o(1)$ in $L^1$ by moving the slow envelope outside the convolution and using $\widehat K_1(N)\to0$. Replacing the wave by its approximation in these bilinear expressions has uniform $o(1)$ cost as well. Since $|U_h|\le e M$ for $h\le1$, the integral of $|U_h|^2/M$ is $\cos^2(Nh)+o(1)$ there. This follows by first subtracting $M\cos(Nh)$ before taking the squared difference of the moduli. Above one the bound $e^{2h}$ costs $o(1)$ in the exponential average. Formula (3) therefore gives $\int P/M\to1/2$ uniformly on the slab. Nevertheless, for fixed $\eta>0$ and any $E_t$ of coverage $\eta$ at length $1/b$, the same sequence has a positive lower bound on its observed fraction. Replacing $m$ by its means on those cells costs $O(\|m'\|_1/b)$ in $L^1$, so $\int_{E_t}m\ge\eta-o(1)$. Replacing by period means on cells of length $2\pi/N$ gives $\int_{\{1+\cos(Nx-N^2t)<d\}}m=O(\sqrt d)+o(1)$ for $0<d<1$. Choose $d$ small in terms of $\eta$ and use the $L^2$ approximation. Thus a large weighted determinant alone does not characterize loss of observation.

The next question is how the positive tests (7) at different velocities constrain the last integral of (9) on sets where observation is small. Both (4) and (7) retain more information than (10), including the position of the frequency window in (7). No estimate here supplies a solution of [the translation problem](README.md).

[Checks](../../../checks/plane-line/check_laplace.py) test the first-order equations, the critical kernel, the Jacobian, the flux and the normalized bound.
