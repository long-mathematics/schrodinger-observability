# Two integrated telescopes for hierarchically separated bands

Continuation notes. This concerns a restricted class of data, and allows arbitrary locations of the initial packet envelopes and arbitrary phases. It does not settle the full problem. All integrations in the proof are on the whole time line with a fixed rapidly decreasing weight, giving bounds on the unit time slab in particular.

## Setting and claims

Let the finitely many occupied integer sites be leaves of a binary tree of consecutive sets of sites in their natural order. The frequency support of the datum of leaf $k$ is in $[k-1,k+1]$. Write $u_k$ for its free evolution, $u_I=\sum_{k\in I}u_k$. For the split $I=L\cup R$, set $b_J=1+\operatorname{diam}(J)$, $g=\operatorname{dist}(L,R)$. Assume at every split

$$
g\ge A(b_L+b_R)^2.                                    \tag{1}
$$

The constant $A$ is sufficiently large and absolute. The labels $L,R$ may be swapped. Put

$$
D_k=(w*|u_k(0)|^2)(x-2kt),\quad w(y)=(1+y^2)^{-10},\quad
 D_I=\sum_{k\in I}D_k,\quad p=D_L/D_I,\quad q=D_R/D_I,\quad
 H_I=\sum_{k\in I}(D_k/D_I)^2 .
$$

The sum of initial squared norms is one. Let $\chi$ be a fixed real Schwartz function of Fourier support in $[-1,1]$, at least one on $[-1,1]$. Use the local correlations

$$
c_I(t,x,h)=\int \chi(y-x)|u_I(t,y)|^2 e^{-ih(y-x)}\,dy,\qquad
 S_I= D_I^{-4}\int_{|h|\ge h_0}|c_I|^4\,dh .
$$

Take $h_0$ sufficiently large and fixed. The sum over $I$ below is over the splitting nodes. With $\mu(t)=(1+t^2)^{-N}$ for a sufficiently large fixed $N$, absolute $a=1/8$, and $0<\delta\le1$, define

$$
W_I=(1+H_I/\delta)^{-a}.
$$

Then

$$
\sum_I\int\!\!\int \mu D_I W_I pq
                   (p^{2a}S_L+q^{2a}S_R)\,dx\,dt
       \lesssim\delta^a .                                         \tag{2}
$$

The same bound holds with $a=0$, including the corresponding changes to all the factors. In particular,

$$
\sum_I\int\!\!\int \mu D_I W_I pq\sqrt{S_L S_R}\,dx\,dt
       \lesssim\delta^{a/2}.                                      \tag{3}
$$

Indeed on $p\ge q$, pair (2) for $S_L$ with the unrestricted bound for $S_R$, and reverse the labels on the complement. These estimates control all the time- and space-dependent parent events $H_I\le\delta$, which include $\max_{k\in I} D_k/D_I\le\delta$. The factor favoring the heavier child in (2) matters. The analogous tail on $pqS_R$ alone for arbitrarily small $q$ may count many nontrivial, tiny two-leaf branches of a long spine.

Put

$$
Z_I=\frac{1}{D_LD_R}\int_{|h|\ge h_0} c_L\overline{c_R}\,dh .
$$

We also get

$$
\sum_I\int\!\!\int \mu D_I W_I pq |Z_I|^2\,dx\,dt
       \lesssim\delta^{a/2}.                                      \tag{4}
$$

A consequence without the tail weights is the fourth moment bound

$$
\int_{-1/2}^{1/2}\int_{\mathbb R}|u_{\rm root}|^4/D_{\rm root}
              \,dx\,dt\lesssim 1 .                                \tag{5}
$$

## Local bounds and weights

In the moving frame of a leaf, demodulating to unit band gives a convolution kernel from the initial datum with Schwartz seminorms growing polynomially in $1+|t|$. Consequently $|u_k(t,x)|^2\lesssim (1+|t|)^C D_k(t,x)$ by weighted Cauchy–Schwarz. Multiplication by a bandlimited translated Schwartz bump of modulus at least one on any given unit spatial interval and Plancherel with bounded overlap give

$$
\int_{x+[j,j+1]} |u_I(t,y)|^2\,dy
 \lesssim (1+|t|)^C(1+|j|)^{20}D_I(t,x),\qquad
 |c_I(t,x,h)|\lesssim (1+|t|)^C D_I(t,x).
$$

Choose $N$ larger than needed to absorb all these polynomial powers in subsequent integrations.

In a frame of velocity $2v$ for any site $v\in I$, displacing the time by $s/g$ changes every $D_k$ for $k\in I$ by at most a fixed power of $1+|s|$ in either direction. The same holds for all the weights used here, including $W_I$, uniformly in $\delta$. Derivatives of the kernel $w$ are bounded by constants times $w$. For a site $v\in L$, the derivative $\partial_v=\partial_t+2v\partial_x$ costs $O(b_L)$ on all $D_k$, $k\in L$, relative to their sizes, and $O(g)$ on the other packets in the node. In particular for

$$
M_I=\mu D_I^{-3} W_I,\qquad B_R=\frac{q^2 H_R}{\delta+H_I},
$$

one has

$$
|\partial_v M_I|\lesssim g(b_L/g+q+B_R) M_I .                    \tag{6}
$$

To see this, use $H_I=(\sum_{k\in I}D_k^2)/D_I^2$ and split the numerator when differentiating, with its right-child contribution divided by $D_I^2(\delta+H_I)$. All these estimates also hold with $a=0$.

## A cube potential and the new high frequency terms

At a fixed $(t,x)$, choose a sufficiently large absolute $C_0$ as specified below, and let

$$
A_J(z)=\sum_{k\in J}\sqrt{D_k}\,1_{[-C_0,C_0]}(z-k),\qquad
 P_J=D_J^{-4}\int_{\mathbb R^4}
       \prod_{\epsilon\in\{0,1\}^3}A_J(z+\epsilon\cdot h)\,dz\,dh .
$$

All integrands are nonnegative. For two functions on the opposite faces in a fixed direction, the mixed cube integral is bounded by the geometric mean of the two pure ones. In fact integrate first in $z$ and the step in that direction, then apply Cauchy–Schwarz to the two remaining steps. By (1), if $A$ is large relative to $C_0$, a cube crossing the split can vary between the groups in exactly one coordinate. A step joining distinct groups has absolute value larger than both diameters of the thickened groups, so every parallel step must join the same two groups in the same order. Thus

$$
P_I\le p^4P_L+q^4P_R+6p^2q^2\sqrt{P_LP_R}\le C H_I .              \tag{7}
$$

The second bound is inductive, starting from the same absolute constant on every leaf. Use

$$
6p^2q^2\sqrt{AB}\le(p^2-p^4)A+(q^2-q^4)B,
$$

since $(1+p)(1+q)\ge9pq$ for $p+q=1$, and $H_I=p^2H_L+q^2 H_R$.

Write $c_{RL}$ for the correlation integral defining $c_I$ with $u_R\overline{u_L}$ in place of $|u_I|^2$. We claim

$$
\int\!\!\int M_I\int_{\mathbb R}|c_{RL}|^4\,dh\,dx\,dt
 \lesssim \int\!\!\int \mu(t)(1+|t|)^C D_IW_I
                   p^2 q^2\sqrt{P_LP_R}\,dx\,dt .                  \tag{8}
$$

In this proof one only needs the separation to be a large fixed multiple of the widths. Fix $h$, take $v\in L$ and the line $x=x_0+2vt$, and divide time into intervals of length $1/g$ with centers $t_j$. Multiply $c_{RL}$ by a Schwartz function $\beta(g(t-t_j))$ of Fourier radius $g$, whose modulus is at least one on the interval. Freeze $M_I$ at the center, which costs a bounded factor. The summand from $k\in L,l\in R$ is zero unless $|l-k-h|\le3$, and on this line its time spectrum after multiplication is contained in

$$
-2h(k-v)-h^2+[-Cg,Cg].
$$

Indeed the exact time frequency for $\xi$ in the $l$-band and $\eta$ in the $k$-band equals $-2(\eta-v)(\xi-\eta)-(\xi-\eta)^2$, with $|\xi-\eta-h|\le1$. All constants here are independent of $A\ge10$. In the fourth power integral over the whole line only quadruples with $|k_1+k_2-k_3-k_4|\le C_1$ remain, since $|h|\asymp g$. This follows from Fourier support or Plancherel for the squared expression.

At the center write $d_k=D_k(t_j,x_0+2vt_j)$. By the packet bound and moderation each surviving product has absolute integral at most

$$
C g^{-1}(1+|t_j|)^C\prod_{i=1}^4\sqrt{d_{k_i}d_{l_i}} .
$$

The integration in $h$ costs a bounded length for each tuple. All these products sum to at most a constant times the mixed cube integral at that center. To verify this, order the four indices on a square so the equal-sign indices are opposite corners. In the expanded mixed cube integral place $z$ within one of $k_1$, the first two steps within one of $k_3-k_1,k_4-k_1$, and the third within one of $l_1-k_1$. The remaining vertices lie within $C_1+12$ of their prescribed centers, by the two frequency tests, so take $C_0>C_1+20$. Each tuple is a distinct summand in the expansion. Apply the mixed cube bound, unfreeze by comparability of every packet on the original interval, and integrate in $x_0$. This proves (8).

The sum of the right side of (8) is $O(\delta^a)$. By (7) and arithmetic–geometric mean it suffices to pay

$$
D_I W_I p^2q^2(H_L+H_R).
$$

For the left term use $W_I\le\delta^a(p^2H_L)^{-a}$. The potential $D_I H_I^{1-a}$ satisfies

$$
D_L H_L^{1-a}+D_R H_R^{1-a}-D_I H_I^{1-a}
 \ge D_I[(p-p^{2-2a})H_L^{1-a}+(q-q^{2-2a})H_R^{1-a}].
$$

Here $p-p^{2-2a}\gtrsim pq$. The bound follows by telescoping and integrating, since $\int D_{\rm root}(t,x)dx$ is constant. This proves the requested high quartic summability even before controlling inherited correlations.

## Dephasing inherited correlations

For $|h|\ge h_0$, expand $|c_L+c_R|^4$. The balanced terms are $|c_L|^4+|c_R|^4+4|c_Lc_R|^2$. The remaining terms are cubic times linear or products of squares with nonzero net phase in each child. In the frame of $v\in L$, the time spectrum of $c_L$ lies within $C b_L(|h|+1)$ of zero, while that of $c_R$ lies within $C(g+b_R(|h|+1))$ of $-2(v_R-v)h$ for $v_R\in R$. Indeed the two frequencies in each child have difference within one of $h$, and their sum lies within $O(b_J)$ of twice its center. With $A,h_0$ sufficiently large the time spectrum of each unbalanced product in this frame avoids the interval $[-c g|h|,cg|h|]$ for a fixed $c>0$. The same is true in the right frame.

Convolve $M_I$ on lines of the chosen frame with a Schwartz kernel of mass one and Fourier radius $cg|h|/2$. The convolved part contributes zero to the integral against the unbalanced product. For precision on unbounded lines, the packet spectra are compact finite measures, and at fixed $x_0$ the weight is integrable in time by moderation and the choice of $N$. The absolute integrability of all products over both variables follows from the local bounds. By (6), the absolute error is bounded by

$$
C |h|^{-1}(b_L/g+q+B_R) M_I .                   \tag{9}
$$

This follows by subtraction, the fundamental theorem of calculus and moderation along the line. Though dephasing was done over the full domain, both the left and right frame give useful bounds. One must not take the smaller bound by pointwise switching between the two *after* integration. Instead, for a cubic-left term use the left frame everywhere, for a cubic-right term use the right frame everywhere, and for a two-by-two term either frame suffices.

Here is the absorption in detail. Set $X=|c_L|/D_L, Y=|c_R|/D_R$. The pointwise damping of the balanced terms, in units of $\mu D_I W_I$, is bounded below by

$$
\left(p\frac{W_L}{W_I}-p^4-2p^2q^2\right)X^4
 +\left(q\frac{W_R}{W_I}-q^4-2p^2q^2\right)Y^4
 \gtrsim p^{1+2a}(q+aB_R)X^4+q^{1+2a}(p+aB_L)Y^4 .               \tag{10}
$$

In fact $W_L/W_I\ge p^{2a}(1-B_R)^{-a}\ge p^{2a}(1+aB_R)$. Also

$$
1-z^{3-2a}-2z^{1-2a}(1-z)^2
 \ge (1-z)(1+z-2\sqrt z(1-z))\gtrsim1-z
$$

for $0\le z\le1$. For $a=0$ the weight derivative does not need $B_R$ in (9).

For $p\ge q$, the two-by-two and cubic-right residuals in these units are bounded by

$$
C |h|^{-1}\left(p^2q^2 X^2Y^2 + pq^3XY^3\right),
$$

which are absorbed into any small fixed fraction of (10) by taking $h_0$ large. The cubic-left error is bounded by

$$
C |h|^{-1} q(q+a B_R+b_L/g)X^3Y .
$$

For the first two parts use

$$
q(q+aB_R)X^3Y \lesssim (q+aB_R)X^4+q^4(q+aB_R)Y^4,
$$

which works again by increasing $h_0$. For the last use Young's inequality with an arbitrarily small fixed fraction of $qX^4$, leaving at most

$$
C |h|^{-4} q(b_L/g)^4(1+|t|)^C
$$

by the local bound on $Y$. The other order of $p,q$ is symmetric, as the two cubic terms have already been treated in their respective frames before taking absolute values. After the $h$-integration these remainders cost $O(\delta^a)$ in total. Indeed $W_I\le\delta^a(\#I)^a\lesssim\delta^a g^a$ and $b_L/g,b_R/g\lesssim g^{-1/2}$. At each point the weighted sum of $D_I g^{a-2}$ over the tree is bounded by a constant times $D_{\rm root}$, since $g$ grows at least geometrically going up each branch.

By frequency separation the two cross correlations $c_{RL},c_{LR}$ have disjoint $h$-supports also disjoint from the supports of $c_L+c_R$. Integrate (10), subtract the costs just estimated and the high terms (8), and telescope

$$
\sum_I\int\!\!\int\mu
              (D_L W_L S_L+D_R W_R S_R-D_I W_I S_I).
$$

It is nonpositive because all the leaf terms vanish. This yields (2) and (3).

## Mixed high correlations and the spatial fourth moment

For (4) take the frame of $v\in L$ and any $v_R\in R$. For fixed $h$ with $c_L\overline{c_R}\ne0$, one has $|h|\lesssim\min(b_L,b_R)$. The same time spectrum bounds now show

$$
\operatorname{supp}_{\tau}(c_L\overline{c_R})
 \subset 2(v_R-v)h+[-Cg,Cg]
$$

on each line in this frame, because $b_L^2+b_R^2\lesssim g$. Localize in time on intervals of length $1/g$ with the multiplied cutoff used in (8). After that multiplication the pieces obtained by integrating in $h$ over unit intervals have bounded Fourier overlap. Plancherel, followed by Cauchy–Schwarz within each unit interval of $h$, bounds the squared norm of the integral by a constant times the integral of squared norms. Apply this on each line with the frozen weight $\mu D_I W_I pq/(D_L D_R)^2$. This weight is moderate at time scale $1/g$, so summing the squares of the translated Schwartz cutoffs times the respective frozen weights is bounded by a constant times the original weight pointwise. We obtain

$$
\int\!\!\int \mu D_I W_I pq|Z_I|^2\,dx\,dt
 \lesssim \int\!\!\int \mu D_I W_I pq\!
       \int_{|h|\ge h_0}\frac{|c_Lc_R|^2}{(D_LD_R)^2}\,dh\,dx\,dt .
$$

By Cauchy–Schwarz in $h$ the inner integral is at most $\sqrt{S_LS_R}$. Sum and use (3).

Finally put

$$
F_J(t,x)=D_J^{-2}\int \chi(y-x)^2 |u_J(t,y)|^4\,dy .
$$

The three disjoint frequency regions in the correlation expansion and Plancherel in $h$ give exactly

$$
F_I=p^2F_L+q^2F_R+4pq G_I,\qquad
 G_I=(2\pi D_LD_R)^{-1}\int_{\mathbb R} c_L\overline{c_R}\,dh .
$$

On the unit slab, $|G_I|\lesssim 1+|Z_I|$ by the local bound. The leaf terms are uniformly bounded. Iteration gives

$$
D_{\rm root} F_{\rm root}\lesssim D_{\rm root}
    +\sum_I\frac{D_I^2}{D_{\rm root}}pq |Z_I|,
$$

since $\sum_I D_I^2pq\le D_{\rm root}^2/2$. Cauchy–Schwarz and (4) with $a=0$ bound the integrated right side by a constant. For the second factor use
$\sum_I D_I^3pq/D_{\rm root}^2\le D_{\rm root}/2$.
The spatial moderation of $D_{\rm root}$ and $\chi\ge1$ on the unit interval about zero prove (5). This also excludes near-total concentration in sets with sufficiently small spatial fractions on each unit cell for this class, by Cauchy–Schwarz and moderation.

## Scope of the argument

The high correlation telescope uses the fact that every crossing cube changes groups in just one direction. Dense intervals admit cubes crossing in several directions. Even constant equal weights on a long consecutive interval have normalized cube count bounded away from zero, so (7) fails there. For the inherited terms and mixed variance the dephasing and summable leakage additionally used (1). No conclusion here bounds these quantities over arbitrary frequency arrays.
