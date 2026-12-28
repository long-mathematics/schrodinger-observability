# Large local Fourier coefficients in a moving line wave

28 December 2026. AI-generated working proof awaiting independent review. This is a spatially localized consequence of [the global count](coefficients.md). The number of significant scales has a uniform first moment on every fixed power range. This still permits growth over an unrestricted frequency interval.

## Statement

Use a unit time slab $J$ and $\rho(t,x)=|e^{it\Delta}f(x)|^2$ with $\|f\|_2=1$. Fix a smooth cutoff $0\le\chi\le1$ supported in $[-1,1]$, put $w(x)=(1+x^2)^{-10}$, and for $a\in\mathbb Z$ write

$$
 d_a(t)=\int w(x-a)\rho(t,x)dx,\qquad
 c_a(t,r)=\int\chi(x-a)e^{irx}\rho(t,x)dx.
$$

Thus $\int_J\sum_a d_a(t)dt\asymp1$. Put $E_{a,S}(\alpha)=\{t:\sup_{S\le r\le2S}|c_a(t,r)|\ge\alpha d_a(t)\}$ for dyadic $S\ge1$. For every $\alpha>0$ and every $H\ge2$,

$$
 \boxed{\displaystyle
 \int_J\sum_a d_a(t)\sum_{\sqrt H\le S\le H}1_{E_{a,S}(\alpha)}(t)\,dt
       \le C_{\alpha,\chi}.}                                         \tag{1}
$$

This is uniform over the input spectrum and the size of $H$. By covering with a bounded number of these ranges the conclusion holds between $N$ and $N^P$ for any fixed $P\ge1$, with a factor $O(1+\log P)$. From one to $N$ the bound is $O_{\alpha,\chi}(1+\log\log(3+N))$.

For fixed $\alpha,\epsilon>0$ and $N\ge2$, outside a set of $(t,a)$ of $d_a(t)dt$ mass at most $\epsilon$, the entire set

$$
        \{r\in[-N,N]: |c_a(t,r)|\ge\alpha d_a(t)\}
$$

is covered by at most $C(\log(3+N))^C$ intervals of radius one, with constants depending only on $\alpha,\epsilon,\chi$. In particular a moving local frequency can be chosen after inspecting the wave.

## Localization at the top frequency

Use the packets (4) of [cell-scales.md](cell-scales.md) with bandwidth parameter $H$. Enlarge the support of $\psi$ to $[-4,4]$, taking it positive on $(-4,4)$, real and smooth, and keep $\|\psi\|_2=1$. Then $|\widehat K(\xi)|\ge c>0$ for $|\xi|\le2$ by the autocorrelation formula. Replacing $\rho$ by $\int|u_c|^2d\mu(c)$ in the definition of $c_a(t,r)$ gives

$$
                      \widehat K(-r/H)c_a(t,r)+O_\chi(H^{-1}d_a(t)).
                                                                         \tag{2}
$$

Indeed for displacement $z$ the cutoff change is bounded by $C_\chi |z|\langle z\rangle^{20}w(x-a)$ by the mean value theorem and spatial moderation. Integrate against $K_{1/H}$. The same moderation gives

$$
 \int d\mu(c)\int w(x-a)|u_c(t,x)|^2dx\le C d_a(t).                   \tag{3}
$$

Take time slabs $I$ of length $1/H$ with centers $t_I$, extending the last one if necessary. In the Galilean coordinates $s=t-t_I$, $y=x-2cs$, write $U(s,y)$ for the carrier-removed packet, of bandwidth $4H$. Let

$$
 b=b(a,t,c)=\lfloor a-2cs\rfloor .
$$

For each integer $b$ use the wave $U_b$ with initial datum
$\psi_0(D/H)(1_{[b-50,b+51]}U(0))$, taking a smooth multiplier equal to one on $[-4,4]$, supported in $[-8,8]$. Put $M_{c,I,b}=\|U_b(0)\|_2^2$. The key estimates at the assigned $b$ are

$$
 \begin{aligned}
 M_{c,I,b}&\le C\int w(x-a)|u_c(t,x)|^2dx,\\
 \int_{|y-b|\le3}|U(s,y)-U_b(s,y)|^2dy
      &\le C_j H^{-j}\int w(x-a)|u_c(t,x)|^2dx \quad(j\ge1).
 \end{aligned}                                                        \tag{4}
$$

For clarity, in either time direction and $|s|\le1/(2H)$ the kernel of $e^{is\Delta}\psi_0(D/H)$ outside distance 20 is $O_j(H^{1-j}|y|^{-j})$ by integration by parts. The full operator is bounded in $L^2(w(y-b)dy)$ with norm independent of $H,s,b$. To see this split the input and output into unit cells. Blocks at distance at most 22 have bounded norm by unitarity and the cutoff bound. All other blocks have rapidly decreasing norm in the distance. Multiplication of the block norms by the weight ratio of square roots costs at most a fixed polynomial of degree ten. Sum the resulting convolution bound on $\ell^2$. Apply the reverse operator to $U(s)$ to bound the weighted mass at zero, which dominates $M_{c,I,b}$ up to a fixed constant. The weighted mass at $s$ is comparable to the right side of (4) by $|a-2cs-b|\le1$. The error on the second line uses only blocks at distance at least 45, so the same proof retains arbitrary negative powers of $H$. This proves (4). In addition,

$$
                  \sum_b M_{c,I,b}\lesssim\|f_c\|^2                   \tag{5}
$$

by bounded spatial overlap at the midpoint.

## Testing the packet coefficients

In (2) we may now use $U_b$ for each packet in its moving coordinates, with the appropriate translated cutoff and exponential. By Cauchy–Schwarz, (3) and (4) the added error is $O_j(H^{-j}d_a(t))$. The local coefficient of each replacement wave has modulus bounded by

$$
 C_\chi\sup_{S/2\le |v|\le 4S}
       \left|\int e^{ivy}|U_b(s,y)|^2dy\right|+
                       C_{\chi,j}S^{-j} M_{c,I,b}\qquad (S\le r\le2S).
                                                                         \tag{6}
$$

Use Fourier inversion of the cutoff and the rapid decay of its Fourier transform at offsets larger than $S/2$. Translations of the cutoff and of the oscillation only change phases.

For a fixed small $\delta>0$ let $F_{c,I,b,S}$ be the set of times in $I$ where the supremum in (6) is at least $\delta M_{c,I,b}$, using the empty set for zero mass. By (3)–(4) the integrated cost from the other times at fixed $a,t$ is at most $C_\chi\delta d_a(t)$ plus a rapidly decreasing tail. Choose $\delta$ sufficiently small in terms of $\alpha,\chi$, then $H$ sufficiently large, so that all errors including (2) cost less than $c\alpha d_a(t)/2$. Consequently

$$
 d_a(t)1_{E_{a,S}(\alpha)}(t)\le C_{\alpha,\chi}
      \int M_{c,I,b(a,t,c)}\,1_{F_{c,I,b(a,t,c),S}}(t)d\mu(c).        \tag{7}
$$

For fixed $c,I,t$ the correspondence $a\mapsto b$ is a bijection. Scale each $I$ to unit duration, multiplying the frequencies in (6) by $1/\sqrt H$. The global coefficient count, summed by (2) of [coefficients.md](coefficients.md), gives

$$
              \sum_{\sqrt H\le S\le H}|F_{c,I,b,S}|
                      \le C_{\alpha,\chi}|I| .                         \tag{8}
$$

The frequency ranges after scaling start at or above $1/2$ and have bounded overlap in dyadic octaves. Apply (8) to the fixed wave $U_b$ normalized by $\sqrt{M_{c,I,b}}$. Integrate and sum (7) using (5), $\int\|f_c\|^2d\mu(c)=1$ and $\sum_I |I|\le2$. This proves (1), since bounded $H$ costs only a bounded number of octaves.

There is also a weighted version. In (1) multiply each indicator by a measurable $0\le v_{a,S}(t)\le1$ and extend the weights by zero beyond $J$. Put

$$
 p_{c,I,b}=\sup_{\sqrt H\le S\le H}|I|^{-1}
             \int_I v_{b-\lfloor-2c(t-t_I)\rfloor,S}(t)dt .
$$

For sufficiently large $H$ the resulting left side is at most

$$
 C_{\alpha,\chi}\int\sum_{I,b} |I|M_{c,I,b}
        \ p_{c,I,b}\log^2(2/p_{c,I,b})\,d\mu(c),                       \tag{9}
$$

with value zero at $p=0$. Indeed in (8) one can replace each time measure by its minimum with $|I|p_{c,I,b}$ and multiply the bound by $p_{c,I,b}\log^2(2/p_{c,I,b})$, by the same global estimate. The inverse bijection gives the indicated index.

## Cover in ordinary frequency

Let $A(t,a)$ be the large coefficient set in $[-N,N]$ in the statement. If nonempty, $c_a(t,0)$ is positive and between $\alpha d_a$ and $C d_a$ with an absolute $C$. Use the probability density $\chi(x-a)\rho/c_a(t,0)$. All frequencies in $A$ have coefficient of modulus at least $\alpha/C$ for it. Apply the graph argument from [moving-measures.md](moving-measures.md) to any one-separated subset, joining two vertices when their difference has normalized modulus at least $(\alpha/C)^2/2$. An independent set has size at most $2(C/\alpha)^2$. Every edge distance lies in an octave counted by $E_{a,S}(\alpha^3/(2C^2))$ with $1\le S\le2N$.

Let $k$ be the number of those octaves. A clique has size at most $8^k$ by subdivision into eight pieces of equal length, losing at least the octave of its diameter in every piece. The elementary Ramsey recursion gives $R(a,b)\le\binom{a+b-2}{a-1}$, so the maximum cardinality of the separated subset is at most $C_\alpha\exp(C_\alpha k)$. Use (1) on successive square-root ranges and Markov's inequality. Except on a set of mass at most $\epsilon$ one has $k\le C_{\alpha,\chi,\epsilon}(1+\log\log(3+N))$. A maximal separated subset gives the asserted cover.

The estimate permits a large coefficient to persist at one new frequency scale in each of many widely separated ranges. It also gives no exclusion of a large total correlation built out of very small coefficients.

[Detector guide](README.md) · [Checks](../../../checks/moving-line/check_cell_scales.py)
