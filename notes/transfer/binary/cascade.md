# Arbitrarily deep binary spectra with spatially varying amplitudes

Research note. The main step sums simultaneously over every binary node and every density cutoff. It establishes translation transfer for the class below. The number of levels may diverge subject to (1). No condition is imposed on relative packet masses. For one level the minimum over the empty set in (1) is infinity.

## 1. The theorem

Use the unit time slab $[0,1]$, the group $e^{it\partial_x^2}$, and any fixed $b<\infty$. Consider sequences of ranks $r\ge1$ and positive real numbers $R_1,\ldots,R_r$, with

$$
K=\min\left(R_1,\ \min_{2\le j\le r}\frac{R_j}{R_{j-1}^2}\right),
 \qquad K\to\infty,\qquad r=o(\log K).                      \tag{1}
$$

Allow a common frequency translation and suppose the remaining support of the unit input is contained in

$$
\bigcup_{\alpha\in\{0,1\}^r} [\xi_\alpha-b,\xi_\alpha+b],
                 \qquad \xi_\alpha=\sum_j R_j\alpha_j .
$$

For the wave $u=\sum u_\alpha$ on these eventually disjoint bands and arbitrary measurable events $E$, we prove

$$
\int_E |u|^2\to0\quad\Longrightarrow\quad
 \int_E\sum_\alpha |u_\alpha|^2\to0.                         \tag{2}
$$

This gives the global translation estimate (V), hence visibility at every fixed thickness and duration for this family. Neither phases nor shapes or locations of the envelopes are constrained. The example $R_{j+1}=R_j^3$ with $R_1$ growing sufficiently quickly compared with rank is included. Its span can exceed every fixed power of its minimum gap. Very low-digit quadratic terms can evolve arbitrarily slowly on a top-digit time cell.

Use normalized Haar measure on the digit torus $\mathbb T^r$, with angles of period $2\pi$. Write

$$
a_\alpha=u_\alpha(t,x),\quad D=\sum |a_\alpha|^2,\qquad
 P(z)=\sum a_\alpha e^{i\alpha\cdot z}.
$$

The main claim is

$$
\lim_{\epsilon\downarrow0}\limsup_n\int_0^1\int_\mathbb R
 D(t,x)\Pr_z(|P(z)|\le\epsilon\sqrt{D(t,x)})\,dx\,dt=0.        \tag{3}
$$

Read expressions with zero mass as zero. A Galilean transformation removes the common carrier and translates the event.

## 2. Local polynomials and a rotation rule

Use the binary tree splitting at digit $r$, then $r-1$, down to 1. At each node $v$ put

$$
D_v=\sum_{\alpha\in v}|a_\alpha|^2,\qquad
 H_v=\sum_{\alpha\in v}|a_\alpha|^4/D_v^2,\qquad
 f_v=|P_v|^2/D_v,\qquad A_v=\int f_v^2 ,
$$

where $P_v$ is the corresponding subsum. Integrals of torus functions without an indicated domain are over the torus. The two children are $L,R$ with mass proportions $p,q$, respectively. For normalized formulas at an empty node set $f_v=1,\ A_v=H_v=1$ and omit terms multiplied by zero. Then

$$
H_v=p^2 H_L+q^2 H_R,\quad A_v=p^2 A_L+q^2 A_R+4pq(1+C_v),
 \qquad C_v=\int(f_L-1)(f_R-1).                               \tag{4}
$$

The second identity follows by integrating first in the splitting angle.

At each split of digit $j$, in space-time integrals involving only that node's coefficients, we may rotate the right child's lower angles to $z_l+y_l$, $l<j$, with independent Haar $y_l$, leaving the left angles unchanged, for the expressions specified below. This rule is applied separately at each node. It does not assert joint independence at all nodes.

Translate $t$ by $s/R_j$ and $x$ by $2cs/R_j$, where $c$ is the common prefix frequency. Take $s$ with a Schwartz probability density of Fourier radius $K^{1/2}$ obtained by scaling a fixed density, so $\mathbb E|s|=O(K^{-1/2})$. Ignoring a common scalar phase, the carrier multiplier for a term with lower frequency $l=\sum_{i<j}\alpha_iR_i$ and splitting bit $d$ is

$$
e^{-is(dR_j+2dl+l^2/R_j)} .
$$

The last term in the exponent has magnitude $O(|s|/K)$ by (1). Replacing each translated envelope by its original value costs $O_b(|s|)$ times its band norm in spatial $L^2$, uniformly in $t$. This follows by Plancherel, since the carrier velocity differs from the translating velocity by $O(R_j)$ and the bandwidth is bounded. Thus the joint $\ell^2$ error has $L^2_x$ norm $O_b(|s|)$ times the node norm. The phase on the splitting bit alone drops out of every expression used. The remaining rotation of the right child is by $(-2sR_i)_{i<j}$. In any trigonometric polynomial of degree at most 16 in each rotation coordinate, averaging this rotation gives exactly the Haar average. Every nonzero combination has frequency at least $K$ for large $K$ by domination of the largest participating index.

In particular an integrand of degree two in the common amplitude scale, bounded and Lipschitz on the unit coefficient sphere by $2^{O(r)}$, changes in integrated value by $O_b(2^{O(r)}K^{-1/2})$ times the squared node norm. Indeed its homogeneous extension has difference bounded by the Lipschitz bound times the sum of the norms times their Euclidean distance. Use Cauchy–Schwarz in space. The time endpoints cost an additional $O(2^{O(r)}\mathbb E|s|/R_j)$ times the squared norm. The error even after summing all nodes tends to zero by (1). The same reasoning applies to radial dependence with a uniform Lipschitz bound on each normalized annulus after rescaling. We give details for cutoff sums in Section 5.

## 3. A nonnegative sum and two potentials

Choose a smooth nonincreasing function $F:[0,\infty)\to[0,1]$, equal to one through 1 and zero from 2 onwards. For $\lambda>0$ define $Z_v^\lambda$ by taking $f_v$ and multiplying each off-diagonal term for leaves $k,l$ by $F(D_{v(k,l)}/\lambda)$, where $v(k,l)$ is their first common ancestor. Keep all diagonal terms. Thus $\int Z_v^\lambda=1$. This polynomial is nonnegative. It is the average, for $s$ of probability density $-F'(s)$, of the separate normalized square sum obtained by stopping when $D_w\le s\lambda$ or at a leaf. Indeed the leaves are in the same stopped group with the indicated probability. Also allow $\lambda=\infty$, giving $Z_v^\infty=f_v$.

Define the fourth power sum of the nonconstant coefficients by

$$
S_v^\lambda=\sum_{h\ne0}|\widehat Z_v^\lambda(h)|^4,\qquad
 C_v^\lambda=\int (Z_L^\lambda-1)(Z_R^\lambda-1).
$$

At a split, harmonics of zero splitting frequency are those of $p Z_L^\lambda+q Z_R^\lambda$. After averaging the relative rotation the contribution of nonconstant such harmonics to $S_v^\lambda$ is at most

$$
(p^4+2p^2q^2)S_L^\lambda+(q^4+2p^2q^2)S_R^\lambda .       \tag{5}
$$

Indeed for each nonzero $h$ the two coefficients have independent relative phase, and $4p^2q^2|c_L c_R|^2\le 2p^2q^2(|c_L|^4+|c_R|^4)$.

For harmonics of splitting frequency $\pm1$ the factor is $F(D_v/\lambda)$. An upper bound after averaging is

$$
2p^2q^2\sqrt{H_L H_R}.                    \tag{6}
$$

Here are details. For a nonnegative vector $a$ supported on the lower digit cube, extended by zero to its integer lattice, put

$$
B_a(d,e)=\sum_x a(x)a(x+d)a(x+e)a(x+d+e),\qquad
 U(a)=\sum_{d,e} B_a(d,e)^2.
$$

For the moduli $a,b'$ of the two normalized child vectors, the averaged fourth powers of the Fourier coefficients of the product of the two normalized child polynomials (one conjugated) sum to at most $\sum B_a B_{b'}$. In fact at fixed difference $h$ expand the fourth power of the sum with terms of modulus $a(x)b'(x+h)$. Rotation forces the four $x$'s to form a parallelogram. Take absolute values and sum first in its base point and the shift $h$. Apply Cauchy–Schwarz.

For any mass-one vector in this normalization, $U(a)\le\sum |a(x)|^4$. This follows by expanding as a sum over affine three-dimensional cubes, with zero steps allowed. A digit varying on such a cube can vary in only one step, since its range has length at most one. A split therefore gives

$$
U_v\le p^4U_L+q^4U_R+6p^2q^2\sqrt{U_LU_R}.
$$

There are three choices of step and two orientations. The mixed cube estimate follows as for the two faces above. Induct from the single digit-free leaf, using

$$
6p^2q^2\sqrt{AB}\le(p^2-p^4)A+(q^2-q^4)B
$$

since $(1+p)(1+q)\ge9pq$ for $p+q=1$. This proves (6).

## 4. Summing all density cutoffs

Let $\int_*$ mean integration over $t,x$ on the unit slab. Write $a=1/8$ in exponents, and use weights

$$
w_v^\lambda=H_v^{-a}\min(D_v/\lambda,\lambda/D_v)^a,\quad
 \lambda\in2^{\mathbb Z}.
$$

Also use a separate unweighted case $\lambda=\infty,\ w_v^\infty=1$. The argument gives

$$
\sum_{v,\lambda<\infty}\int_*D_v w_v^\lambda pq
    (p^{1/2} S_L^\lambda+q^{1/2} S_R^\lambda)\lesssim1,\qquad
 \sum_v\int_*D_v pq(S_L^\infty+S_R^\infty)\lesssim1.           \tag{7}
$$

Here and below bounds are uniform for sufficiently large members of the sequence.

Indeed $w_L^\lambda\ge p^{3a}w_v^\lambda$ since $H_v\ge p^2H_L$, and similarly for the right child. Also

$$
p^4+2p^2q^2\le p^{3/2}(1-cq)
$$

for $c=1-4/(3\sqrt3)>0$. Divide by $p^{3/2}$ and use $p^{5/2}\le p,\ 2\sqrt p\,q\le4/(3\sqrt3)$. Apply (5)–(6) with weight $D_v w_v^\lambda$, using the rotation rule. After subtracting from the child terms the gap pays the left hand side of (7), because $1+3a<3/2$. For the unweighted version it pays the gap with power one. Summing telescopes, since the leaves have zero nonconstant part and the root term can be dropped with its favorable sign.

The sum of the source terms (6) costs at most

$$
C\sum_v\int_* D_v pq H_v^{1-a},
$$

by summing the geometric cutoff weights and using $2pq\sqrt{H_LH_R}\le H_v$. The same estimate covers the unweighted case. To bound it observe

$$
p H_L^{1-a}+q H_R^{1-a}
 \ge \max(p,q)^{2a-1} H_v^{1-a}
 \ge (1+c'pq) H_v^{1-a}.
$$

Use subadditivity of the power $1-a$ on $p^2 H_L+q^2 H_R$. Thus another telescope costs only the sum of the leaf masses.

First apply (7) at infinity. Under the same rotation,

$$
\mathbb E_y |C_v|^2
  =\sum_{h\ne0}|\widehat f_L(h)\widehat f_R(h)|^2
  \le \tfrac12(S_L^\infty+S_R^\infty).
$$

It follows that $\sum_v\int_*D_v pq C_v^2\lesssim1$. Define

$$
B_v=2\sum_{w\ \mathrm{internal},\,w\subseteq v}D_w p_w q_w C_w^2,\qquad
 M_v=3+B_v/D_v .
$$

Then $A_v\le M_v$ at every point. In (4), replacing the two child $A$'s by 3 gives $3+pq(4C_v-2)\le 3+2pq C_v^2$. The remaining terms are bounded by the child budgets divided by parent mass. This proves the assertion by induction and also gives

$$
\int (Z_v^\lambda)^2\le M_v,\qquad \int_*B_{\rm root}\lesssim1.       \tag{8}
$$

Indeed for any cut at descendants the normalized square sum is a convex mixture of their $f_w$. Their disjoint budgets sum to at most $B_v$. Use convexity again over the cutoff distribution.

For the adaptive comparison fix $0<d<1/4,\ T\ge 4$. If $p\ge q$, Hausdorff–Young in the relative rotation followed by Hölder gives

$$
\mathbb E_y |C_v^\lambda|^4\le
 \left(\sum_{h\ne0}|\widehat Z_L^\lambda(h)\widehat Z_R^\lambda(h)|^{4/3}\right)^3
 \le S_L^\lambda\left(\int (Z_R^\lambda)^2\right)^2 .           \tag{9}
$$

The heavy child supplies the fourth powers. On the region $\int(Z_R^\lambda)^2\le T$, the other factor costs $T^2$. In order to average, majorize this indicator by a smooth cutoff equal to one through $T$ and zero from $2T$ on, and use a smooth majorant of $p\ge q$ supported on $p\ge1/3$. These cutoffs are invariant under rotating the entire right child. Apply the rotation rule and (7), also with the children reversed. With $s(v)$ the child of smaller mass, this proves

$$
\sum_{v,\lambda<\infty}\int_* D_v w_v^\lambda pq
    |C_v^\lambda|^4\,1_{\{\int (Z_{s(v)}^\lambda)^2\le T\}}
 \lesssim_T 1 .                                                \tag{10}
$$

## 5. Uniformity of rotation errors

Set $N=2^r$ and consider a node coefficient vector with norm between $1/2$ and 2, or any rescaling of this annulus with $\lambda$ rescaled accordingly. Constants polynomial in $N$ are admissible. Rotations of a whole child act by translations of its normalized polynomial, leaving its moments and sums of Fourier magnitudes invariant. For (5) only powers through four of its coefficient phases occur. In (6) one expands four copies of the cross term. In (9) the correlation raised to the fourth power has rotation degree at most four per coordinate. All low and high pieces are invariant under constant phases of either child.

On the annulus $1/N\le H_v\le1$, so its negative power and first derivatives are polynomially bounded. The ratios $p,q$ and first derivatives are bounded by absolute constants. In the unnormalized polynomial $D_v Z_v^\lambda$ each term has the form

$$
a_i\overline{a_j} F(D_w/\lambda)
$$

or is a diagonal square. When differentiating the cutoff its argument is between 1 and 2, so $|a_i a_j|\le D_w$ pays for $1/\lambda$. These terms are uniformly Lipschitz, with norm-square growth under rescaling. Accordingly a normalized child polynomial has size polynomial in $N$ and local Lipschitz bound at most a polynomial divided by the child vector norm. The low harmonic terms have $p^4,q^4$ for pure fourth powers and mixed terms containing both $p,q$, the high terms have $p^2q^2$, and the correlation tests carry $pq$. These factors absorb the child norm denominators, including when differentiating the smooth cutoff on the fourth moment. The bounds extend across empty children by continuity for these weighted expressions.

On the normalized annulus the geometric weights and their Lipschitz bounds after dividing out the polynomial dependence on $N$ are at most a constant times $\min(\lambda,\lambda^{-1})^a$. The same summable estimate holds on rescaled annuli after replacing $\lambda$ by the ratio to the squared scaling parameter, uniformly in its dyadic offset. Thus one may apply the comparison of Section 2 to the summed expressions themselves. When comparing vectors with distance comparable to the larger norm use the bound by a polynomial times the sum of the squared norms. For small relative distance use the local derivative bound on a common annulus. This proves all the integrated comparisons with total error $o(1)$, with tolerance parameters held fixed.

## 6. A cutoff at the actual local density

Choose $\lambda=\lambda(t,x)$ dyadic with $dD\le\lambda<2dD$ when $D>0$, $0<d<1/4$, and abbreviate $Z=Z_{\rm root}^\lambda$. Fix a budget bound $B_{\rm root}\le K_0D$, and a diffuseness threshold $H_{\rm root}\le\tau$. We claim

$$
\lim_{\tau\downarrow0}\limsup_n
 \int_{\{B_{\rm root}\le K_0D,\ H_{\rm root}\le\tau\}} D
                        \int (Z-1)^2
 \le 4d(3+K_0).                                             \tag{11}
$$

The outer integrals here include both physical variables.

Stop the deterministic tree at $D_v\le 2\lambda$ or a leaf. Above this frontier the high term vanishes and $Z_v^\lambda=p Z_L^\lambda+q Z_R^\lambda$. Write $r_v=D_v/D$. Expanding the variance gives an upper bound

$$
\sum_{\text{frontier}}r_v^2 M_v+
                   2\sum_{\text{above}}r_v^2 pq|C_v^\lambda|.
$$

A leaf has zero variance so it may be omitted from the first sum. The remaining sum costs at most $4d(3+K_0)$ by disjointness. Above the frontier $2d\le r_v\le1$, hence

$$
H_v\le \tau/(2d)^2,\qquad
 w_v^\lambda\gtrsim_d \tau^{-a},\qquad
 M_{\rm heavy}\le3+K_0/d .
$$

The threshold $\lambda$ selected using $D$ is used only after (10) has been summed over all $\lambda$.

On terms with light-child squared norm $\int(Z_{s(v)}^\lambda)^2\le T$, (10) bounds the integrated fourth power with measure $D r_v^2 pq\,dt\,dx$ summed over the relevant nodes by $O_{T,d}(\tau^a)$. This measure has mass at most $1/2$ by subtracting the two squared child shares from the parent's squared share. Thus the first power costs $O_{T,d}(\tau^{a/4})$.

On the other terms use $|C_v^\lambda|\le\sqrt{M_{\rm heavy}M_{s(v)}}\le C_{K_0,d} M_{s(v)}/\sqrt T$. Pointwise,

$$
\sum_v r_v^2 pq M_{s(v)}\le 3/2+B_{\rm root}/D .
$$

Indeed a budget term in a light child is multiplied by the heavy sibling's share of the root, and these siblings are disjoint along any ancestor path. Send $\tau$ to zero and then $T$ to infinity. This proves (11).

## 7. Transfer over a tree at one physical point

Use the circular martingale lemma (3) of [siblings.md](siblings.md). For every $\eta>0$ there is a $C_\eta<\infty$ with

$$
\int_B S^2\le \eta\int |M_m|^2+C_\eta\int_B|M_m|^2 .
$$

Indeed normalize, apply that uniform implication below some threshold, and use the reciprocal threshold otherwise.

Fix a path in a node $v$ ending at any descendant. The terminal node and the siblings left along this path partition $v$. Remove the common prefix phase and demodulate by the chosen path bits. Reveal all angles below the terminal first, then reveal the remaining angles in increasing order. The terminal sum is the initial value. In the group first differing at digit $j$, all higher phases cancel, leaving $e^{\pm iz_j}$ times a function of lower angles. Thus the estimate applies with $M_m$ the demodulated polynomial and $S^2$ the separate square sum of this partition. Unused angles can be included in the initial information. Orthogonality gives total second moment $D_v$.

For $s\in[1,2]$, perform the threshold partition at $s\lambda$ from Section 3. Within a node above threshold follow the heavier child until a stopping node or leaf is reached, setting aside each off-path group. At the next pass repeat within all still active groups. Every such group has at most half the mass of its starting node. Thus at most $1+\lceil\log_2(1/d)\rceil$ passes suffice. At each pass use the estimate on each path with the same event, summing the additive errors using the total mass $D$. Leave finished groups alone. A fixed number of passes gives a uniform vanishing implication by iteration, independent of the number of groups at a pass. Average in $s$.

Apply this with $B=\{|P|\le\epsilon\sqrt D\}$. Uniformly when $D>0$, $\int_B Z=o_{\epsilon\downarrow0;d}(1)$.
When $H_{\rm root}>\tau$, there is a leaf of mass at least $\tau D$. Follow its path to the leaf. Its modulus is constant so the same estimate gives $\Pr(B)=o_{\epsilon\downarrow0;\tau}(1)$. The base points with $B_{\rm root}>K_0D$ cost $O(K_0^{-1})$ by (8). Elsewhere use

$$
\Pr(B)\le \int_B Z+\left(\int(Z-1)^2\right)^{1/2}.
$$

Integrate in $D\,dx\,dt$ of mass one. Take the upper limit in the sequence, then $\epsilon\downarrow0$, then $\tau\downarrow0$. By (11) the upper bound is $O(K_0^{-1})+\sqrt{4d(3+K_0)}$. Send $d\downarrow0$ and then $K_0\to\infty$. This proves (3).

## 8. The physical event and the spatial average

Let $U_j$ be independent uniform angles in $[0,2\pi)$, and put

$$
h=\sum_i U_i/R_i,\qquad z_j=U_j+\sum_{i<j} R_j U_i/R_i\pmod{2\pi}.
$$

The triangular rule gives independent uniform $z_j$. We have $|h|\lesssim1/K$, and $R_jh-z_j$ modulo the period has a representative of modulus at most $C/K$, from the indices $i>j$. For every angle choice, Plancherel on the disjoint bands gives

$$
\int_*\left|u(t,x+h)-P_{t,x}(z)\right|^2
          \lesssim_b (1+r)^2/K^2 .
$$

Indeed on a band the multiplier error is bounded by the sum of the phase errors plus $b|h|$. Also $\int_*|D(t,x+h)-D(t,x)|\lesssim_b1/K$ by demodulating each band and applying Cauchy–Schwarz. Pull the actual event back under $x\mapsto x+h$ on the enlarged space. Its integral of $|P|^2$ tends to zero. By (3), splitting at $|P|=\epsilon\sqrt D$, its integral of $D$ tends to zero. Translate back to prove (2).

For completeness set $w(x)=(1+x^2)^{-10}$ and $D'=w*D$ in space. The average $W$ of $|u|^2$ over shifts in $[-1,1]$ is at most $C D'$. Multiply by a translated Schwartz bump of fixed compact Fourier support with modulus at least one on this interval and use orthogonality. Smallness of $\int_E D$ implies that of $\int_E D'$. Tile the line at each time by unit cells centered at integers $a$. Throughout a cell $D'$ is comparable to $D'(a)$, and $\sum_a D'(a)\lesssim1$. Fix $\gamma>0$. Cells where the event has length below $\gamma$ cost $O(\gamma)$ in integrated $D'$-mass. Those where the integral of $D$ on the event exceeds $\sigma D'(a)$ cost $o(1)/\sigma$. On the remaining cells $D(a+\cdot)/D'(a)$ has bandwidth at most $2b$ and weighted $L^1(w)$ norm one. Smooth bandlimited reproduction gives a normal family on complex compact sets. Every subsequential limit as $\sigma\to0$ vanishes on a set of real length at least $\gamma$ by nonnegativity and uniform convergence, hence is identically zero. Thus the part of the defining convolution within any fixed radius $R$ is uniformly $o_{\sigma\to0}(1)D'(a)$ there. The remaining tails cost $O(R^{-19})$ after summing all centers and integrating in time. Send the sequence index to infinity, then $\sigma\downarrow0$, $R\to\infty$, and $\gamma\downarrow0$.

This is (V) for the class. If every time slice meets every lattice cell of fixed length $L$ in measure at least $\eta L$, moderation of $D'$ on such cells gives $\int_E D'\gtrsim_L\eta$, a contradiction. A fixed positive time interval is reduced to the unit interval by a shift of initial time and parabolic scaling. Each frequency is then multiplied by the same fixed positive constant, retaining (1) and changing $b$ by a fixed factor. The argument has no bound for arbitrary dense spectra.
