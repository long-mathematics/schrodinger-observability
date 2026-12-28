# Fixed branching with comparable child spacings

This note extends the integrated estimates, stopped-sum comparison and some propagation arguments of [part2.md](../binary/part2.md), [part2-continuous.md](../binary/part2-continuous.md) and [part2-powers.md](../binary/part2-powers.md). The argument yields spatial transfer for the bounded-branching class below. All indices below are ordered by frequency.

## Hypotheses and notation

Fix $B\ge2$, $C_0\ge1$, $1<\lambda\le2$. Each splitting node has two to $B$ children. Let $g$ be the smallest gap between children, $b_s=1+\operatorname{diam}(s)$ the width of child $s$. Suppose the parent has diameter at most $C_0 g$, and

$$
g\ge A(\sum_s b_s)^\lambda
$$

with $A$ sufficiently large for the fixed parameters. Let $v_s$ be a representative site of $s$. Use $D_I,c_I,S_I$ and $\mu$ of [part2.md](../binary/part2.md), with $p_s=D_s/D_I$. Define

$$
H_I=\sum_{k\in I}(D_k/D_I)^{1+\rho},\qquad
 W_I=(1+H_I/\delta)^{-a},\qquad \nu=(1+\rho)a,
$$

where $0<\delta\le1$ and $\rho,a>0$ will be sufficiently small. Also allow $a=\nu=0$. Then

$$
H_I=\sum_s p_s^{1+\rho}H_s,\qquad
         W_s/W_I\ge p_s^\nu(1+aB_s),\quad
 B_s=\frac{\sum_{j\ne s}p_j^{1+\rho}H_j}{\delta+H_I}.
$$

The last bound follows from $W_s/W_I\ge p_s^\nu(1-B_s)^{-a}$. Differentiating in the frame of $v_s$ gives the counterpart of (6) for $M_I=\mu D_I^{-3}W_I$,

$$
|\partial_{v_s}M_I|\lesssim
                   g(b_s/g+1-p_s+aB_s)M_I .
$$

All estimates involving the fixed number of children allow constants depending on the fixed parameters. One can first fix a large threshold $h_0$ for high correlations, then take $A$ large enough that all new cross frequencies lie above it and are disjoint from the inherited frequencies.

## Cubes

Let $P_I$ be the normalized thickened cube count of [part2.md](../binary/part2.md), with a sufficiently large fixed thickening radius. A geometric cube in the supports of the thickened site functions determines a labeling of its eight vertices by the children. Include every such labeling, even when the underlying integer sites do not themselves form an exact affine cube. Let $\mathcal D$ be the set of possible labelings, including all constant ones. For a fixed labeling the mixed cube integral is at most the product of the eight pure cube integrals raised to $1/8$. This follows from the cube Cauchy–Schwarz inequality: integrate first in the base variable and one step to split opposite faces, apply Cauchy–Schwarz in the other two steps, then repeat this reflection in each of the other directions. Therefore

$$
P_I\le\sum_{\alpha\in\mathcal D}
                         \prod_{v\in\{0,1\}^3}
                             p_{\alpha(v)}^{1/2}P_{\alpha(v)}^{1/8}.
$$

The labelings have two properties for large $A$.

* The labels at $000,100,010,001$ determine the other four labels, and conversely. Each quadruple of geometric positions determines the other quadruple by a fixed affine map. The uncertainty in each source position inside its thickened child is $o_A(g)$ and different centers are separated by at least $g$.
* A nonconstant labeling has at least four labels different from any prescribed one, counting repetitions. Five vertices contain an affine basis since a plane contains at most four cube vertices (solve for a coordinate with nonzero coefficient). Positions at an affine basis all in one thickened child force every position within $O(\max b_s+1)$ of that child. This leaves no other child possible for large $A$.

For a probability vector $p$ put $F_t(p)=\sum_{\alpha\in\mathcal D}\prod_v p_{\alpha(v)}^t$. Cauchy–Schwarz across the two determining quadruples gives $F_{1/2}\le1$. Equality requires every assignment in the support of $p$ to the first quadruple to have a matching second quadruple in the same support. If that support has distinct extreme centers $u<v$, assign $000$ to $u$, and $100,010$ to $v$. The center at $110$ would have to approximate $2v-u$ within $o_A(g)$, impossible inside the support. Thus equality requires a point mass. Near a vertex, with $q=1-\max p$, the dominant term is $(1-q)^{8t}$ and the remaining sum is $O_B(q^{4t})$. By compactness and the finite number of possible labeling sets for fixed $B$, some $0<\rho<1$ gives $F_{1/2-\rho/6}\le1$ uniformly.

Inductively $P_I\lesssim H_I$. Indeed set $b'_s=p_s^{1+\rho}H_s/H_I$. Upon inserting the child bound and dividing by $H_I$ and the induction constant, the remaining sum is at most

$$
F_{1/2-\rho/6}(p)^{3/4}F_{1/2}(b')^{1/4}\le1
$$

by Hölder. The initial leaf constant is fixed. The use of the exponent $1+\rho$ in $H$ ensures enough gain in the following telescope.

For each ordered pair of distinct children, argument (8) applies to its new cross correlation $c_{s,j}$ using the gap comparable to $g$ and the same full-face cube upper bound. The integrated source is bounded by the integral of

$$
C\mu(t)(1+|t|)^{C}D_I W_I
                        \sum_{s\ne j}p_s^2p_j^2\sqrt{H_sH_j}.
$$

This also controls the fourth power of the sum of all new terms, by the bounded number of pairs. Use $W_I\le\delta^a p_s^{-\nu}H_s^{-a}$ on the term assigned to $H_s$ by arithmetic–geometric mean. Choose $0<a<\rho/(1+\rho)$. The potential drop

$$
\sum_s D_s H_s^{1-a}-D_I H_I^{1-a}
 \ge D_I\sum_s(p_s-p_s^{(1+\rho)(1-a)})H_s^{1-a}
 \gtrsim D_I\sum_s p_s(1-p_s)H_s^{1-a}
$$

pays the sources after multiplication by $\delta^a$. The case $a=0$ follows by the same computation.

## Inherited quartics

In the expansion of $|\sum_s c_s|^4$ keep as potential resonances all ordered tuples

$$
|v_i+v_j-v_k-v_l|\le g/10 .
$$

Given any three labels there is at most one choice of the fourth. The ordinary two-pair coincidences are among these tuples. For $X_i=|c_i|/D_i$, the normalized sum of their absolute bounds is at most

$$
\sum_i p_i^{1+3\beta} X_i^4
   \sum_{j,k,l:\ (i,j,k,l)\ {\rm kept}}
                       (p_j p_k p_l)^{1-\beta}.
$$

This is arithmetic–geometric mean applied to the four factors $p_i^\beta X_i$, using the symmetries interchanging the two sums and swapping within them. At $\beta=0$ the inner sum is at most $\max p$ by uniqueness of $l$. It is zero at a vertex supported at an index other than $i$. Near the vertex at $i$, it is bounded by $p_i^{3(1-\beta)}+O_B((1-p_i)^{2(1-\beta)})$, since any remaining tuple needs at least two further labels different from $i$. Compactness and finiteness of possible tuple sets give some $\beta>0,c>0$ uniform in the centers such that this sum is at most $1-c(1-p_i)$. Take $a$ small enough also that $\nu\le3\beta$ and $\nu\le1/4$. Subtracting from the weighted child sum now leaves at least

$$
c'\sum_i p_i^{1+\nu}(1-p_i+aB_i)X_i^4.               \tag{B1}
$$

For a discarded tuple, in any child frame the time spectrum misses a neighborhood of zero of radius $c''g|h|$ when $|h|\ge h_0$. This follows from the center discrepancy, the width $O(\sum b_s\,|h|+g)$, and large $A,h_0$. Convolve the weight on that frame as in [part2.md](../binary/part2.md) (9), choosing the frame of the triply repeated index if one occurs. The integrated error is bounded by the absolute integral of

$$
C |h|^{-1}(b_i/g+1-p_i+aB_i)
                 \prod_{s\ {\rm in\ tuple}}p_s X_s
$$

in units of $\mu D_I W_I$, with $i$ the chosen frame. If no index occurs three times, this is absorbed into (B1) by taking $h_0$ large. Indeed

$$
\prod_s p_s^{3-\nu}\lesssim\prod_s(1-p_s)
$$

over the four occurrences: if some $p$ exceeds $1/2$, at most two occurrences are that index and at least two are at most $1-p$. Apply arithmetic–geometric mean after factoring out the four weights in (B1). The same argument covers a triply repeated $i$ with $p_i\le1/2$. The frame was fixed on the entire integral before this pointwise split.

For triple $i$ with $p_i>1/2$ and remaining index $j$, the part containing $1-p_i+aB_i$ is bounded before the factor $C|h|^{-1}$ by

$$
(1-p_i+aB_i)(X_i^4+p_j^4 X_j^4),
$$

again absorbed into (B1). The $b_i/g$ part costs an arbitrarily small fraction of $p_j X_i^4$ plus $C |h|^{-4} p_j(b_i/g)^4(1+|t|)^C$ by Young and the local bound for $X_j$. Since $b_i/g\lesssim g^{-(1-1/\lambda)}$ and $W_I\le\delta^a(\#I)^{\rho a}$, take $\rho a<4(1-1/\lambda)$. The leakage is summable by the same geometric path calculation as in [subquadratic.md](../binary/subquadratic.md). All constants allow the bounded number of tuples.

The high source and inherited terms have disjoint $h$-supports. Telescoping gives

$$
\sum_I\iint\mu D_I W_I
               \sum_s p_s^{1+\nu}(1-p_s) S_s\lesssim\delta^a.    \tag{B2}
$$

The root term $\iint\mu D_{\rm root}W_{\rm root} S_{\rm root}$ may also be retained on the left. The unrestricted case has $a=\nu=0$.

## Mixed variances and fourth moments

For $s\ne j$ define $Z_{I,s,j}=(D_s D_j)^{-1}\int_{|h|\ge h_0} c_s\overline{c_j}\,dh$. For the polynomial version replace each correlation by $T_{s,m}$, $T_{j,n}$ with splitting terms $e_A=\sum_{i\ne l}c_{i,l}$ at each descendant $A$, as in [part2-continuous.md](../binary/part2-continuous.md). For each fixed $m,n$,

$$
\sum_I\iint\mu D_I W_I
                       \sum_{s\ne j} p_s p_j |Z_{I,s,j;m,n}|^2
                          \lesssim_{m,n}\delta^{a/2}.             \tag{B3}
$$

Here a modification of the heavy-side argument is needed if both children are small. In fact Fourier overlap as in (16) gives an integrand bounded by $C D_I W_I p_s p_j\sqrt{S_{s,m} S_{j,n}}$, or the analogous bounded-depth high-piece quantities. On $p_s\ge p_j$ use (B2) with exponent $a$ on $s$ and with zero exponent on $j$, since

$$
p_s p_j\lesssim p_s^\nu(1-p_s)(1-p_j).
$$

Indeed $1-p_s\ge p_j$, $1-p_j\ge1/2$, $p_s\le p_s^\nu$. The other order is symmetric. This proves the required Cauchy–Schwarz inequality even with both shares arbitrarily small.

For completeness the positive-power analogue of (B2) follows by the original Jensen bound: contributing splitting nodes at fixed $h$ are incomparable, and the ancestor coefficients for fixed $A\subseteq s$ are at most

$$
(1-p_s)W_A (D_A/D_s)^{4m-\nu}.
$$

These telescope along the successive parent shares since $4m-\nu\ge1$. The high-source estimate already controls each $e_A$. The low range $|h|\le g^{1-1/\lambda}$ then uses the Fourier-series freezing of (16) without change. In the high range use the bounded-depth refinement of [part2-powers.md](../binary/part2-powers.md): the bounded branching still gives only a bounded number of terminal pairs, and each such restricted pair has the full positive cube majorant at its splitting ancestor $A$. The weight comparison is

$$
D_I W_I p_s^{1+\nu}(1-p_s)D_s^{-4}
           \le W_A D_A^{-3}(D_A/D_s)^{3-\nu}
           \le W_A D_A^{-3}.
$$

This justifies (B3) on both ranges. The cutoff choice and frequency support calculations are exactly those of [subquadratic.md](../binary/subquadratic.md) with $\epsilon=\lambda-1$.

To pass to the fourth moment define $F_I=D_I^{-2}\int\chi^2|u_I|^4$. The low part of its squared Fourier norm is the norm of $\sum_s c_s$, while the individual cross terms in the new part may overlap one another. Cauchy–Schwarz over the bounded number of pairs gives on the unit slab

$$
F_I\le\sum_s p_s^2 F_s+
                     C\sum_{s\ne j}p_s p_j(1+|Z_{I,s,j}|).
$$

The coefficient on each pure child term is exactly one before multiplying by its squared share. Iteration and (B3) at $a=0$ prove the counterpart of (5), using $\sum_{I,s\ne j}D_I^2 p_s p_j\le D^2$.

## Uniform stopped comparison

For fixed $M$, sample $M$ independent leaves from the root weights $D_k/D$ at the base point $(t,x)$, where $D=D_{\rm root}(t,x)$. For a subtree $C$ start there, splitting all visited nodes containing at least one selected leaf until reaching leaves or unhit nodes. Put $X_C=\sum_{k\in C}|u_k|^2$ and $Y_{M,C}$ equal to the expected sum of squared terminal fields, evaluated at $y$. In particular

$$
Y_{M,C}-X_C=\sum_{I\subseteq C,\ {\rm split}}(1-r_I)^M
                 \sum_{s\ne j}u_s\overline{u_j},\qquad r_I=D_I/D .
$$

All fields in this formula are evaluated at $(t,y)$ and all shares at $(t,x)$. Let $\Omega$ be the set on the unit slab where $H_{\rm root}\le\gamma_n\to0$. Then

$$
\limsup_n \iint_{\Omega}D^{-1}
       \sup_C \int \chi(y-x)^2 |Y_{M,C}-X_C|^2\,dy\,dx\,dt
                         \lesssim 1/M .                         \tag{B4}
$$

Indeed in the proof of (18) the sum over diagonal squares is now bounded by $C\sum_I D_I r_I(1-r_I)^{2M}\sum_{s\ne j}p_s p_j(1+|Z_{I,s,j}|)$. The path bound follows by distributing to a leaf in child $s$ with factor $1-p_s$, without the binary factor of one half. Thus the constant part costs $O(1/M)$, and Cauchy–Schwarz with (B3) at $a=0$ gives the same for the other part. The mixed terms grouped by first common ancestor have coefficients which are products of the two polynomials in $r_s,r_j$, as in (19). For all fixed powers their total after absolute values of the grouped terms is $o(1)$, since

$$
\iint_\Omega\sum_I D_I r_I\sum_{s\ne j}p_s p_j |Z_{I,s,j;m,n}|\longrightarrow0. \tag{B5}
$$

For $r_I\le\beta$ use (B3) at $a=0$ and $\sum_I D_I r_I \sum_{s\ne j}p_s p_j\le D$. Else $H_I\le\gamma_n/\beta^{1+\rho}$, and (B3) with this $\delta$ applies. A restriction to $I\subseteq C$ only removes nonnegative terms in these majorants. Thus the supremum in (B4) is justified even if the subtree varies with the base point.

## Pair testing for macroscopic side branches

We need a stronger form of the mixed estimate for the following pairs. At $I$, let $S$ be an immediate child and $T$ any descendant of a different child $C$. Restrict to $p_S,p_C\ge c>0$ and $D_T\ge c D_C$. For any fixed real Schwartz test $\psi=\chi\phi$ with $\phi$ real bandlimited Schwartz or the constant one, write $c_J^\psi$ for the correlations with $\psi$ in place of $\chi$. For any fixed sufficiently large $H$ (larger than $h_0$ plus the Fourier radius of $\phi$), we claim

$$
\iint_{\Omega\cap\{R\le1\}} D\sup_{I,S,T}
   \left|D^{-2}\int_{|h|>H}c_S^\psi\overline{c_T^\psi}\,dh\right|^2 dx\,dt
          \longrightarrow0,                                     \tag{B6}
$$

where $R=C_1\sum_{I,s\ne j}r_I^2 p_s p_j |Z_{I,s,j}|$ is the integrably small fourth moment error from (B5), and the supremum also requires $r_I\ge c$. The absolute value of $h$ is the scalar spatial frequency. All selected ratios may depend on $(t,x)$.

First take the case $\lambda\ge2$. The following maximal estimate supplies the unweighted side of the overlap proof:

$$
\sum_I\iint\mu D_I\sum_C p_C(1-p_C)
             \sup_{T\subseteq C:\,D_T\ge cD_C} S_T\lesssim_c1 . \tag{B7}
$$

To see this write $c_T=c_C-\sum_O c_O-\sum_{A'}e_{A'}$ on high frequencies. Here $O$ runs over the off-path children between $C$ and $T$, and $A'$ over the splitting nodes on that path. The $O$'s are disjoint, while the $e_{A'}$'s have disjoint supports in $h$. Jensen with weights $D_O/D_C$ therefore bounds $S_T$ by a constant depending on $c$ times

$$
S_C+\sum_O(D_O/D_C) S_O+\sum_{A'}D_C^{-4}\int|e_{A'}|^4 .
$$

For the supremum simply include all $A'\subseteq C$ with $D_{A'}\ge cD_C$ and all their children $O$ with $1-D_O/D_{A'}\ge c$. The first term costs (B2) at zero exponent. For each fixed $A'$, the sum of $1-p_C$ over admissible ancestors $I$ is at most $1+\log(1/c)$: the child $C$ always contains $A'$, has mass at most $D_{A'}/c$, and the last upward jump can be charged one. The second term is thus paid by (B2) at zero exponent at $A'$, and the third by the high-source bound there. This proves (B7). The original cutoff $h_0$ is fixed throughout. In particular $H>h_0+\operatorname{rad}(\operatorname{supp}\widehat\phi)$ ensures that convolution at $|h|>H$ uses only original frequencies above $h_0$. The corresponding high integrals with $\psi$ are bounded by their originals up to a fixed constant by convolution with $\widehat\phi$ and Young's inequality.

For a fixed ancestor $I$, freeze a frame line and a time interval of length $1/g$ as in (4). On this interval every node share in $I$ is comparable to its center value. It suffices to retain intervals with $p_S,p_C$ bounded below at their center by a fixed positive multiple of $c$, by the same comparability. At the center choose a finite net of descendants $T$ with share at least $c'$ inside $C$, using distance $D_{T\triangle T'}/D_C$. The cardinality of a net of accuracy $\alpha>0$ is $O(\alpha^{-2})$: map each node to the interval it spans in the cumulative leaf mass order in $C$, round both endpoints, and retain one actual representative per occupied bin. Throughout the time interval each possible $T$ is covered with accuracy $O(\alpha)$. To avoid any cardinality loss from an approximation error, first consider the estimate with the supremum restricted to the representatives. The center values and choices can be taken measurably by a fixed ordering.

The overlap estimate for each chosen $T$, with the weight $\mu D_I W_I p_Sp_C/(D_S D_C)^2$, has the same proof as (4). Its right side, before summation over centers, contains the product of the normalized fourth power integrals to the power $1/2$. For the $S$ factor use (B2) with the tail weight, and for $T$ use (B7). A detail about the temporal tails of the Schwartz cutoff is necessary. At time $t$ with $2^l\le1+|g(t-t_0)|<2^{l+1}$, the retained center lower bounds on shares persist with $c'$ replaced by $c''2^{-C_1l}$. All constants in (B7), in frame moderation of the weights and in the Cauchy–Schwarz step are polynomial in the reciprocals of these bounds. Thus summing the Schwartz tails and translates is legitimate, and the total costs $O_{\alpha,c,\psi}(\delta^{a/2})$. This proves vanishing for the representatives on $\Omega$ by taking $\delta=\gamma_n/c^{1+\rho}$.

For clarity, the approximation error for arbitrary $T$ cannot be bounded by the same net count argument alone: it requires continuity in the chosen mass distance. We prove it directly on the selected cells below, after the local fourth moment bound.

For $1<\lambda<2$, on $H<|h|\le g^{1-1/\lambda}$ use exactly the preceding proof with this restricted high integral. On the remaining range use the subdivision of [part2-powers.md](../binary/part2-powers.md). The main extra point is that $T$ may cut through a final piece of the fixed-depth decomposition. A product crossing two such pieces in $c_T^\psi$ can only occur when both pieces are entirely contained in $T$, by nesting. If $T$ lies within one final piece then it contributes nothing in this range, since the diameter of each piece is $O(g^{(1-1/\lambda)/2})$. Thus the same bounded number of high pairs suffice, even under a supremum over $T$. Use (S3) of [subquadratic.md](../binary/subquadratic.md) with exponent $\nu$ in place of $2a$, and the high-source estimate with test $\psi$. The next observation keeps the thickening radius fixed even as the test bandwidth grows.

For the **fixed** test $\psi=\chi\phi$ and any pair of pieces $U,V$, the correlation equals $(2\pi)^{-1}\widehat\phi*c_{U,V}$ in $h$. Hence its fourth power integral is bounded by a constant times the original one using the original thickening. For the strict high range where only the terminal pairs occur it suffices to use this inequality over the full $h$ line. The overlap estimates themselves have constants depending on $\psi$, as allowed. For each fixed test ignore nodes of gap below any sufficiently large fixed bound until the end. They cannot occur in (B6) on $\Omega$ for large $n$, because $r_I\ge c$ and the leaf shares tend uniformly to zero there. The proof also gives (B3) with this test, $m=n=0$, restricted to sufficiently large gaps, with lower cutoff $H$ in place of $h_0$. In the fixed fourth moment tests below take $H$ large enough compared with the test radius; the large-gap threshold can be increased further without changing $H$.

Here is the continuity needed to finish (B6). On $\Omega$, normalize by $D^{1/2}$ at the base point. For every subtree $C$ one has

$$
D^{-2}\int\chi^2|u_C|^4\le C_1 r_C^2+R,\qquad
     R=C_1\sum_{I,s\ne j}r_I^2 p_s p_j |Z_{I,s,j}| .
$$

The integral of $R$ against $D$ is $o(1)$ by (B5). For nested $T'\subseteq T$ the same iterative inequality stopped at $T'$ gives

$$
D^{-2}\int\chi^2(|u_T|^4-|u_{T'}|^4)
       \le C_1(r_T^2-r_{T'}^2)+R .
$$

On the other hand, $\int\chi^2 |u_{T'}|^2\overline{u_{T'}}(u_T-u_{T'})=0$ by the large gap between $T'$ and its complement in $T$ relative to its diameter. The pointwise inequality

$$
|z+w|^4-|z|^4-4|z|^2\Re(\bar z w)\ge c_1|w|^4
$$

holds with an absolute $c_1>0$, by expanding or integrating the Hessian along the segment. Therefore

$$
D^{-2}\int\chi^2|u_T-u_{T'}|^4\lesssim r_T-r_{T'}+R .
$$

For small enough $\alpha$ every approximating pair is nested, since disjoint pieces of the required masses cannot be that close. Cauchy–Schwarz and Plancherel thus give an error $O_\phi((\alpha+R)^{1/4}(1+R)^{3/4})$ for the normalized signed integral before squaring in (B6). On the set $R\le1$ this proves (B6) by the order of limits $n\to\infty$, then $\alpha\downarrow0$. On the rest the $D$-mass and the integral of the **first** absolute power both tend to zero by the $L^1$ bound on $R$. Accordingly the precise version used below is (B6) **restricted to $R\le1$**, or convergence in $D$-measure without restriction. No integrability of $R^2$ is assumed.

## Heavy leaves

If $\int_E|u|^2\to0$, for each fixed $c>0$ one has

$$
\int_{E\cap\{\max_k D_k\ge cD\}} D\to0.           \tag{B8}
$$

To verify this use the holomorphic argument in [onelevel.tex](../levels/onelevel.tex) in the individual $k$ frame on $D_k\ge cD$, dividing by $\sqrt{D_k}$, which is constant along that ray. As there, discard points where $|u|>\epsilon_n\sqrt D$ or the local spatial maximal function exceeds $K\sqrt D$; the discarded $D$-mass is $o(1)+O(K^{-2})$. At all retained points the cone bounds are uniform after normalization by $\sqrt{D_k}$, by the Gaussian kernel and the spatial moderation of $D$. The single heat conclusion summed in the $k$-ray measures gives

$$
\sum_k\int_{E_k}|e^{-(D_x-k)^2}u|^2=o(1)
$$

for the retained sets $E_k\subseteq E\cap\{D_k\ge cD\}$. Apply the fixed-band spatial normal-family argument of [onelevel.tex](../levels/onelevel.tex) to the half-heat inputs, whose total squared norms are bounded by Plancherel and bounded overlap of the Gaussian multipliers. Divide by the remaining heat on $[-2,2]$ after demodulation, with a cutoff equal to one through $[-1,1]$. The gaps ensure that the resulting field is precisely $u_k$. Thus $\sum_k\int_{E_k}|u_k|^2=o(1)$. The same fixed-band argument with bounded spatial shifts, followed by truncation of the weight tails and $D_k\lesssim w*|u_k(t)|^2$, gives $\sum_k\int_{E_k}D_k=o(1)$. On the union $D\le D_k/c$ for an eligible leaf. Send $K$ to infinity. This proves (B8) without a logarithmic spatial argument.

## Selecting cells and taking local limits

Suppose a failure of transfer. By (B8), retain only $H_{\rm root}\le\gamma_n\to0$, with $\gamma_n$ decreasing slowly enough, keeping a positive lower bound on the retained $D$-mass. A spatial neighborhood of fixed radius has $H_{\rm root}\lesssim\gamma_n$ by moderation. One can select a sequence of times and spatial centers in this enlarged region such that, in the translated coordinate $y$ and after division by the square root of the center density, all of the following hold on a fixed small interval $Q$ about zero with $\chi\ge1$:

* The retained event has length at least $c_0>0$ on $Q$ and the integrated squared field on that event tends to zero.
* The center normalization is not entirely due to distant spatial tails. In particular $X_{\rm root}$ has a nonzero normal-family limit.
* $R\to0$, (B5) holds pointwise after dividing its integrand by $D$ for every fixed pair of powers, and the mixed suprema in (B6) tend to zero for all members of a countable test family and all fixed positive rational $c$.
* The analogue of (B5) at $m=n=0$ with any of these tests and sufficiently large fixed $H$, restricted to nodes with sufficiently large gap for that test, also tends to zero. Use the modified (B3) just established.

Here are details. Average the retained length on $Q$ against $D(t,x)\,dx\,dt$; its lower bound follows from Fubini and moderation. The normalized measurement tends to zero in this same average. The tail of $w*X_{\rm root}$ above a sufficiently large fixed distance has arbitrarily small integrated cost, while $D\lesssim w*X_{\rm root}$. Thus enforce a fixed local lower bound on the integral of $X_{\rm root}$. Every other required error tends to zero in this measure, so impose the countable list by a diagonal selection. All the $X_C$ have spatial Fourier radius two and common polynomial local bounds by normalization and moderation. Normal-family compactness yields the asserted subsequential limits. In addition (B4) holds pointwise for the selected cells in the sense that

$$
\limsup_n\sup_C
             \int\chi^2 |Y_{M,C}-X_C|^2\lesssim 1/M             \tag{B9}
$$

for each fixed $M$. This follows directly from the proof of (B4), since its diagonal constant part is pointwise and the other part tends to zero by the selected (B5).

We may use tests $\psi=\chi\phi$ with $\phi$ in a countable Schwartz-dense family of real bandlimited Schwartz functions, along with the test $\chi$ itself, and all sufficiently large integer cutoffs $H$ for each test. Pass to a local limiting law with $y$ as initial coordinate and fields for countably many chosen sequences of subtrees as other coordinates. For example take a random $y$ of density proportional to $\chi^2$, include the event indicator, and extract finite-dimensional laws diagonally using the common fourth moment bounds. Work on $Q$ with the equivalent uniform measure when convenient. Denote the limiting fields by $U_C$ and write $m_C(y)=\mathbb E(|U_C|^2\mid y)$. Conditional expectations refer to this limiting law. The leaf square sums have the ordinary deterministic limits already specified.

For each selected subtree one has

$$
m_C=\lim X_C\quad\text{on }Q.                       \tag{B10}
$$

Indeed at fixed $M$, the difference $|u_C|^2-Y_{M,C}$ pairs with any bandlimited spatial test only through splits of bounded gap. Each such cross term has coefficient $1-(1-r_I)^M\le M r_I$, with the maximum $r_I$ on the bounded-gap nodes tending to zero by diffuseness. The local absolute costs before these coefficients are $O(D_I)$ for a fixed Schwartz test, by local Bessel and Cauchy–Schwarz. The sum of these masses is bounded since a site lies in boundedly many nodes of bounded gap. This proves weak convergence of the difference to zero on bandlimited tests, and hence on compactly supported smooth tests by Schwartz approximation and the common polynomial local $L^1$ bounds. Use (B9) and then send $M\to\infty$. Uniform fourth moments give convergence of second moments against bounded tests on $Q$. The same argument identifies $m_C$ against tests multiplied by $\chi^2$ on the entire line, using the uniform polynomial local bounds and weighted fourth moments. In particular for low correlations tested by $\psi=\chi\phi$, the passage from $Y_{M,C}$ to $X_C$ against $\psi(y)e^{-ihy}$ costs $O(\|\phi\|_2/\sqrt M)$ by (B9). For $\psi=\chi$ truncate first at a fixed spatial radius by the polynomial local bounds. This avoids dividing by $\chi$ at its zeros. The function $m_C$ is the restriction of a nonnegative analytic function, and the root value is positive almost everywhere.

The needed conditional moment bounds are

$$
\mathbb E(|U_S|^2|U_T|^2\mid y)\le m_S(y)m_T(y),
 \qquad
 \mathbb E(|U_C|^4\mid y)\le C_B m_C(y)^2 .                        \tag{B11}
$$

The first involves the pairs in (B6) of positive limiting shares. For the first, use Plancherel with a fixed $\psi$. The high contribution above $H$ tends to zero by (B6). Below $H$, the correlations converge pointwise by the weak convergence to $m_S,m_T$ and the common polynomial local bounds; their moduli are uniformly bounded. Send $H$ to infinity in the limiting low part, using the square integrability of $\psi m_S,\psi m_T$ by conditional Jensen. Fatou's inequality for the laws gives the stated upper bound integrated against $\psi^2$. Equality is unnecessary. Density of the real test factors $\phi$ localizes this inequality on $Q$.

For the second, iterate the local fourth inequality with test $\psi$ only at nodes of gap above a sufficiently large fixed cutoff $G$ for this test and $H$. Increase $G$ so that all new terms at these splits lie above $H$ and have disjoint supports from inherited terms. The remaining subtrees have bounded width and contribute $o(1)$ in total since the sum of their squared shares tends to zero. Each mixed inner product above $H$ vanishes in the summed absolute sense by the selected high version of (B5). Below $H$ the inherited terms add exactly, so

$$
\sum_{\text{split }I}\ \sum_{s\ne j}
       \Re\int_{|h|\le H} c_s^\psi\overline{c_j^\psi}\,dh
            \le\int_{|h|\le H}|c_C^\psi|^2\,dh .
$$

This is subtraction of the terminal low squared norms from the initial one. Use a single upper coefficient $C_B$ on the sum of the full ordered pair inner products, which are nonnegative by their spatial representation, before making this split into high and low. Thus the limiting fourth moment against $\psi^2$ is bounded by $C_B\int\psi^2 m_C^2$ by Plancherel and Fatou. The same density argument proves (B11). The constants in these final conditional estimates do not grow with the test radius.

## Brackets on chains

Consider an arbitrary chain from $C$ down to $T$ with $r_T\ge c>0$. At each traversed split call all children outside the chain side branches, and let $\mathcal P$ be their disjoint collection. Then $\sum_{S\in\mathcal P} r_S\le1$. Pass to a subsequence so that the decreasingly sorted side shares converge. The sequences with positive limiting shares will be called the atoms of this chain. They form a countable family and can be included in the preceding local law. The sum of the corresponding $m_S$ is at most $m_C-m_T$, since every finite subsum is bounded by this difference by (B10).

In the local law, jointly with all named fields, the bracket $\sum_{S\in\mathcal P}|u_S|^2$ converges in distribution and in first moments on $Q$ to

$$
V_{C,T}=m_C-m_T+
                        \sum_{S\ {\rm atom}}(|U_S|^2-m_S).          \tag{B12}
$$

Here the absolutely integrable sum converges in $L^1$ by the total mass bound. To check this, for a given $M$ use a common choice of the sampled leaves in all the $Y_{M,J}$. On hitting $T$, one has the exact terminal identity for the random squared sums

$$
Y^{\rm random}_{M,C}-Y^{\rm random}_{M,T}
                    =\sum_{S\in\mathcal P}Y^{\rm random}_{M,S}.
$$

The remaining probability is at most $e^{-Mc}$, and its absolute contribution to the expected identity in $L^1(Q)$ is $O(e^{-Mc})$ by the local Bessel estimates for any disjoint cut. For a side subtree $S$, the expected term $Y_{M,S}$ differs from $|u_S|^2$ by at most $O(M r_S^2)$ in $L^1(Q)$, using its hit probability and the same norm bound.

To handle countably many atoms, two truncations are needed. Fix a target accuracy and retain first a finite list $F$ so that the **limiting atomic mass** outside $F$ is less than the accuracy. Choose $M$ large so the errors $O((|F|+2)/\sqrt M)$ from (B9) and the miss probability are small. Then enlarge to a finite $F'\supseteq F$ so the largest limiting share outside $F'$ times $M$ is small. The intermediate branches $F'\setminus F$ cost their total share, small by the original choice. On the rest the summed $O(Mr_S^2)$ costs are small. Replace the expectations for $C,T$ and the original finite list $F$ by their leaf square sums using (B9). This proves the required approximation in $L^1(Q)$ by $X_C-X_T+\sum_{S\in F}(|u_S|^2-X_S)$. On this finite list the law and expectations converge as asserted, proving (B12).

In particular (B11) implies

$$
\mathbb E(V_{C,T}\mid y)=m_C-m_T,\qquad
 \mathbb E\big((V_{C,T}-m_C+m_T)^2\mid y\big)
                      \le C_B\sum_{S\ {\rm atom}}m_S(y)^2.        \tag{B13}
$$

Different atoms are either siblings or an immediate side child and a descendant of a different child. These are precisely the pairs allowed in (B6). Use finite sums and then the $L^2$ Cauchy criterion from the same bound on every tail. When the chain has no atoms the bracket is deterministic conditional on $y$.

## The limiting martingale on a chain

Here is an argument dealing with real as well as complex increments. It will show that on the limiting event $U_C=0$, every bracket in (B12) must vanish. This uses correlations of the macroscopic side branches as well as anti-concentration of individual phases.

Fix a sequence of chains $C$ to $T$ with $r_T\ge c>0$. Mark each chain node $A'$ by its lost mass $t=r_C-r_{A'}$, so the mark increases inward from zero. These are order parameters, separate from physical time. Take a subsequence with compact limit set $K$ of the finite mark sets in Hausdorff distance on $[0,1]$. The gaps of $K$ correspond to single splits of positive limiting loss. The side branches of positive limiting mass at each such split are exactly the atoms above, grouped by split. Include the endpoints of every gap and the extremes of $K$ in a countable dense subset $K_0$. Choose approximating nodes simultaneously for all these marks, taking nearest marks unless an endpoint requires a specified representative. For any gap of positive limiting length take the endpoints of the single complementary interval converging to that gap. This choice may require a version of an endpoint different from the nearest mark. An endpoint shared by successive limiting gaps may also have several approximating nodes. If so, use both versions; the difference in their masses tends to zero, so the fields agree in local $L^2$ in the limit by the local Bessel bound on their difference and the brackets agree in $L^1$. Thus only one version needs to be retained. Let $M_t$ be the limiting field of the marked node for $t\in K_0$, with a common demodulation at a site of $T$. Retain also the indicator of the observed event. The intensity and moment conclusions are unchanged by this demodulation.

For $s<t$ in $K_0$, put $V(s,t)$ equal to the limiting bracket of that subchain, as in (B12); for the whole chain this is $V_{C,T}$. Denote its conditional mean by $m(s,t)=m_{A'(s)}-m_{A'(t)}$. These nonnegative quantities are additive on intervals. The deterministic means satisfy $0\le m(s,t)\le C(t-s)$ on $Q$ by the local unit-packet bound and (B10). The formulas

$$
\mathbb E[V(s,t)^2\mid y]\le C_B m(s,t)^2,\qquad
 \mathbb E[V(s,t)V(s',t')\mid y]\le m(s,t)m(s',t')                 \tag{B14}
$$

hold for disjoint subintervals in the second formula. Indeed (B12) adds the centered atomic intensities, and (B11) bounds their conditional covariances from above by zero for distinct atoms. This calculation permits several atoms at the same split.

Use the ordering of decreasing $t$ for the martingale. At each finite stage, working in the demodulation above, let $g_j$ be the gap of each split encountered from the inner node outward and $d_{ji}$ the signed displacement from the demodulating site to a representative in its $i$-th side branch. Then $1\le |d_{ji}|/g_j\le C_0$, with distinct scaled frequencies separated by at least one. The smallest $g_j$ tends to infinity since every chain node has a positive share and the root is diffuse. Use fresh independent real $Z_j$ with a fixed Schwartz probability density of Fourier support in $[-1/2,1/2]$. Put $h_{<j}=\sum_{l<j}Z_l/g_l$, $h=\sum_l Z_l/g_l$, and start with the inner field at a uniform point $y\in Q$. At step $j$ add

$$
\Delta_j=\sum_i u_{S_{ji}}^{\rm demod}(y+h_{<j})
                                      \exp(i d_{ji} Z_j/g_j).
$$

Both signs and antipodal pairs of exponents are allowed. No increment has a constant term, which is essential for anti-concentration around arbitrary centers. A constant term will be allowed only in the last separate split, where the target is zero. The superscript is the same common demodulation, so the displayed factor supplies just the newly sampled carrier phase. The variable $y$ belongs to the initial information. Each increment has conditional mean zero, conditional squared norm
$v_j=\sum_i |u_{S_{ji}}(y+h_{<j})|^2$, and $|\Delta_j|\le\sqrt B\sqrt{v_j}$. It has uniform conditional anti-concentration at scale $\sqrt{v_j}$ whenever $v_j>0$, as in [bracket.md](../binary/bracket.md). Normalize the coefficient norm to one, pass to a subsequence of frequencies, coefficients and disk centers in compact sets, and use uniform convergence on bounded intervals. A positive-measure level set in the limit would force a constant polynomial of exponentials, impossible by independence of its distinct nonzero frequencies and zero.

These martingale values at each marked node approximate its true shifted field at $y+h$ in $L^2$, with error tending to zero uniformly in the node. The conditional variance sums approximate the corresponding shifted side-square sums in $L^1$. Indeed for each step the demodulated envelope derivative costs $O(g_j^{1/\lambda})$ in local spatial $L^2$ by the reproduction argument of [subquadratic.md](../binary/subquadratic.md). The argument shift omitted in this envelope has all fixed $L^p$ norms bounded by $C_p/g_j$; the carrier error from later shifts costs $O(g_j/g_{j+1})=O(g_j^{1-\lambda})$. The core obeys the same envelope estimate with the smallest gap. All displacements have uniform polynomial moment bounds of every fixed order, so the polynomial local growth outside $2Q$ is absorbed by Hölder. Thus the summed $L^2$ errors are $O(\sum_j g_j^{-(1-1/\lambda)})=o(1)$, including the vector version, with at most $B$ terms per step. The shifted side energies have bounded integrated sum by local Bessel and the moment bounds on $h$, so Cauchy–Schwarz gives the stated $L^1$ approximation. Changing $y$ to $y+h$ preserves the limiting joint law, including the indicator evaluated at the shifted point. Indeed $h\to0$ in probability, and the endpoint discrepancy has vanishing measure. This uses bounded continuous test functions of the joint variables, with the base variable changed by $o(1)$ in probability. Uniform integrability of the squared fields follows from the fourth moment bounds on a slightly larger interval and the $L^2$ errors. For the tails $|h|$ outside that small enlargement use the polynomial local $L^2$ bound and Schwartz moments. Uniform integrability of the variance sums follows from the $L^1$ approximations in (B12) on the slightly enlarged interval.

It follows, conditional on almost every fixed $y$, that $M_t$, $t\in K_0$ in decreasing order, is a martingale, with

$$
\mathbb E[|M_s-M_t|^2\mid\mathcal F_t]
          =\mathbb E[V(s,t)\mid\mathcal F_t]\qquad (s<t),         \tag{B15}
$$

where $\mathcal F_t$ is generated by $M_v$, $v\in K_0,\ v\ge t$. In fact both assertions follow by testing the finite identities against bounded continuous functions of $y$ and finitely many previous marked values, then using the uniform integrability just established. A countable determining family and monotone classes give the conditional statements simultaneously at all marked times. The event indicator is not part of this filtration.

Two further statements pass to the same conditional laws. For any gap $(s,t)$ of $K$,

$$
\Pr(M_s=0,\ V(s,t)>0\mid y)=0 .                      \tag{B16}
$$

This follows from conditional anti-concentration for the single step by first imposing $v_j>\alpha>0$, bounding the probability of a disk of radius $\delta$, and using the open-set inequality for the weak limit before letting $\delta\downarrow0,\alpha\downarrow0$. The unconditional null event is conditionally null almost everywhere. For all marked $s<t$,

$$
\Pr(|M_s-M_t|>r,\ V(s,t)<d\mid y)
                     \le4\exp(-c_B r^2/d),\qquad r,d>0 .         \tag{B17}
$$

Indeed the real and imaginary parts of each bounded centered increment have conditional moment generating function at $a$ at most $\exp(Ba^2 v_j/2)$, by the convex secant estimate or Hoeffding's lemma. Iterate the resulting exponential supermartingale, optimize $a$, and apply both signs. The estimate is uniform conditional on the initial point. For the limit multiply by a nonnegative continuous function of $y$, use the open-set inequality, and then a countable dense list of positive $r,d$.

Fix any $y$ in the common set of full measure. From (B14), (B15) and the Lipschitz bound on the means, $M_t$ extends by $L^2$ continuity to $K$, and the additive bracket extends by $L^2$ continuity as well. The identities and (B17) extend by approximation at these endpoints, testing against finitely many earlier values for (B15). In particular a zero bracket implies zero displacement almost surely, by letting $d\downarrow0$. For $m=m(s,t)>0$, (B14) and (B17) imply

$$
\Pr(|M_s-M_t|>R\sqrt m\mid y)
       \le 4\exp(-c_B\sqrt R)+C_B R^{-3}\qquad(R\ge1) ,          \tag{B18}
$$

using $d=R^{3/2}m$. Thus the squared displacements divided by their corresponding $m$'s are uniformly integrable. All further probabilities in this argument are in the conditional law for this fixed $y$.

## Excluding a terminal zero with a positive bracket

We claim

$$
\mathbb E[1_{\{M_0=0\}}V(0,\max K)]=0 .          \tag{B19}
$$

Otherwise the continuous nondecreasing function
$t\mapsto\mathbb E[1_{\{M_0=0\}} V(0,t)]$ has a last zero $t_*<\max K$ on $K$. The event $M_0=0$ implies $M_{t_*}=0$ by (B17), so $E'=\{M_{t_*}=0\}$ has positive probability. If $K$ has an immediate successor $t$ of $t_*$, (B16) forces $V(t_*,t)=0$ on $E'$, contrary to the definition of $t_*$.

Otherwise choose $t_j\in K$ decreasing strictly to $t_*$ with $s_j=m(t_*,t_j)>0$ and $s_{j+1}\le s_j/2$. Such choices are possible by the definition of the last zero and the continuity of the means. Put $p_j=\Pr(E'\mid\mathcal F_{t_j})$. Then $p_j\to1_{E'}$ in $L^2$, since $M_{t_*}$ is the $L^2$ limit of $M_{t_j}$ and the sigma fields increase. By the conditional mean identity and Cauchy–Schwarz,

$$
p_j^2 |M_{t_j}|^2
        \le p_j(1-p_j)
           \mathbb E[|M_{t_*}-M_{t_j}|^2\mid\mathcal F_{t_j}].
$$

Indeed the conditional mean of $(1_{E'}-p_j)(M_{t_*}-M_{t_j})$ is $-p_j M_{t_j}$. Dividing by $s_j$, the last conditional second moment divided by $s_j$ has expectation one. Markov shows that $|M_{t_j}|^2/s_j\to0$ in probability on $E'$. On $E'$ this is precisely the normalized squared displacement, so (B18) gives convergence of its integral there. Use (B15) with the measurable multiplier $p_j$ to obtain

$$
\mathbb E[1_{E'} V(t_*,t_j)]/s_j\longrightarrow0 .
$$

Here one can replace $p_j$ by $1_{E'}$ on both sides with $o(1)$ error after normalization, by $L^2$ convergence, (B14), and the uniform integrability in (B18).

Now put $B_j=V(t_{j+1},t_j)/(s_j-s_{j+1})$. These variables are nonnegative with mean one, bounded second moments and pairwise nonpositive covariance by (B14). Therefore their first $N$ terms have average tending to one in $L^2$. But their expectations on $E'$ tend to zero by the preceding limit and $s_j-s_{j+1}\ge s_j/2$, a contradiction. This proves (B19). The argument is conditional on $y$, so it also proves (B19) in the joint law.

## Assembly on the selected cells

Let the observed set on $Q$ have indicator $1_{E_n}$ and use the normalized fields as before. We obtain uniform vanishing of the path squares

$$
\sup_k \int_{Q\cap E_n}
             \left(|u_k|^2+\sum_{S\ {\rm side\ branch\ to}\ k}|u_S|^2\right)
                     \longrightarrow0.                          \tag{B20}
$$

Indeed choose any sequence of paths to leaves. Fix $0<c<1$ and take $T$ to be the last node on the path with $r_T\ge c$. The root is $C$. Along any subsequence extract the preceding limiting law, including the observed indicator. If $C=T$ there is no bracket to consider. Otherwise (B19) applies, and the limiting observed event is contained in $M_0=0$ by its vanishing measured norm. Thus the integral on the event of the sum of the side squares between $C$ and $T$ tends to zero by (B12) and uniform integrability. Also $M_{\max K}=0$ there by (B17). This shows that the integral on the event of $|u_T|^2$ tends to zero as well. If the total limiting chain length is zero, these conclusions follow instead from the local Bessel estimates on the omitted mass.

For all large $n$, $T$ is a splitting node with gap tending to infinity, by diffuseness. At that single split the observed integral of the sum of its child squares tends to zero. For precision, translate a uniform point of $Q$ by $Z/g_T$ with the same Schwartz law as above and use the shifted event in $Q$. The field at the shifted point is, after common demodulation, within $o(1)$ in local $L^2$ of the sum of its child fields at the base point multiplied by the phases of the representatives. Their scaled frequencies are bounded and uniformly separated, though one is allowed to be zero. For coefficients of Euclidean norm one such a sum has uniformly small probability of a disk of radius $\epsilon$ about zero as $\epsilon\downarrow0$, by the same compactness and independence argument. The event therefore has vanishing intersection in measure with the set where the sum of child squares exceeds any fixed positive threshold. Their local fourth moments are bounded by the selected-cell estimates. Removing the shift, with vanishing endpoint and $L^2$ approximation errors as above, proves the integral assertion. In particular all siblings of the next path child are paid for. The remaining child has share below $c$. Its further side branches and final leaf have total integrated square on $Q$ at most $C c$ by local Bessel on disjoint subtrees. Let $c\downarrow0$. The subsequence argument was uniform in the initially chosen paths and proves (B20).

For fixed $M$ each terminal of the sampled rule from the root is either a selected leaf or a side branch on one of the selected paths. Thus the observed integral of $Y_{M,{\rm root}}$ tends to zero by (B20). By (B9), the limit superior of the observed integral of $X_{\rm root}$ is $O(M^{-1/2})$. Now send $M$ to infinity. This is impossible since the event has fixed positive minimum length on $Q$, while $X_{\rm root}$ has a locally uniform nonzero nonnegative analytic limit there. This contradiction establishes (11) in the stated bounded-branching class.

## Scope

The cardinality bound on the children and the comparability of their spacings enter the finite cube and resonance inequalities, the separated single-step phase law, and the temporal overlap. A fixed superlinear exponent is used to reach sufficiently narrow terminal pieces in bounded depth, and to make errors along each path summable. None of these arguments settles the unrestricted moving problem or supplies a counterexample to it.
