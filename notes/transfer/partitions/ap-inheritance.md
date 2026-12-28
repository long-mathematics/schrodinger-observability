# A dephasing inequality with arbitrarily many velocities

This is an unweighted inherited angular estimate. It uses a bounded averaging operator on a random dyadic tree of the immediate children. The constant is independent of their number. The estimate does not control the new cross terms at that parent.

Let the children have representative velocities from integer frequencies $jG$, up to a common modulation. Their bandwidths are at most $b$, with $G\ge A b$ for a sufficiently large absolute $A$. Missing labels are allowed. Let $D_j$ be the transported densities of the children as in [part2.md](../binary/part2.md), and for an angular frequency $h$ write $f_j=c_j(t,x,h)/D_j$. Set $D=\sum_jD_j$, $p_j=D_j/D$, $Y=\sum p_j f_j$, and use the time weight $\mu$ of [part2.md](../binary/part2.md). I claim there exist absolute $h_0,c>0$ such that for every $|h|\ge h_0$,

$$
\iint\mu D\left(\sum p_j |f_j|^4-|Y|^4\right)
       \ge c\iint\mu \sum D_j (1-p_j)|f_j|^4.                    \tag{A1}
$$

All assertions below concern finite arrays, with uniform constants. The proof also applies to nonconsecutive integer labels.

## The averaging operator

At a fixed point temporarily suppress $t,x,h$. Put $m_j=D_j$, $m_J=\sum_{j\in J}m_j$. For a dyadic interval tree on the labels and each split $J=L\cup R$, define

$$
(Tf)_i=\sum_{J:L\ni i}
              \frac{m_i}{m_L}\frac{m_R}{m_J}\langle f\rangle_R ,
       \qquad \langle f\rangle_R=m_R^{-1}\sum_{j\in R}m_j f_j .
$$

Here both orders of the two children are used so that $L$ is the child containing $i$. Empty terms are omitted. Along a path the coefficients are $m_i/m_L-m_i/m_J$. They sum to $1-p_i$. Thus $T1=1-p_i$. Define the bilinear form

$$
\mathcal B(u,v)=\sum_i m_i u_i(Tv)_i
      =\sum_{J,L,R}\sum_{i\in L,j\in R}
               \frac{m_i^2m_j}{m_Lm_J}u_i v_j .
$$

The total weight is $P=D(1-\sum p_i^2)$.

The operator is bounded on $L^4(m)$ by an absolute constant. Indeed Jensen with row sums at most one gives

$$
\sum_i m_i |Tf_i|^4
      \le \sum_R a_R\langle |f|\rangle_R^4,
    \qquad a_R=\frac{m_R}{m_Lm_J}\sum_{i\in L}m_i^2 .
$$

In this formula $Tf_i$ denotes $(Tf)_i$. The two coefficients $a_L+a_R$ equal the child sum minus the parent value of the potential $m_J^{-1}\sum_{i\in J}m_i^2$. Hence for any subtree $K$, $\sum_{R\subseteq K}a_R\le2m_K$, counting the possible entering edge separately. This also proves that $\sum_R a_R=P$. To verify the embedding, for each threshold take the maximal dyadic sets on which the average of $|f|$ exceeds it. Their total weighted mass bounds the sum of the corresponding $a_R$'s up to a factor two. Integrate the fourth-power distribution. The dyadic maximal operator has $L^4(m)$ norm at most $4/3$, by the level-set inequality $s m\{M f>s\}\le\int_{\{Mf>s\}}|f|dm$, integration and Hölder.

For any nonnegative function $u$ the same embedding and Hölder give

$$
\mathcal B(1,u)=\sum_R a_R\langle u\rangle_R
    \le C P^{3/4}\|u\|_{L^4(m)} .
$$

All the bounds hold for a positive subform obtained by discarding any pairs. The stated estimates for such a subform use the original total weight $P$ by positivity.

## Bounding the contact terms in a shifted grid

Use a uniform continuous shift of the entire dyadic grid modulo a power of two larger than twice the active label diameter. Join the two occupied top intervals under one additional root when necessary. At a node of size $s$ let a pair be close if $|i-j|<\alpha s$, for fixed $0<\alpha<1/10$, including the joined node whose size is twice the top size. Let $\mathcal B_{\rm close}$ retain these pairs and let its total weight be $P_{\rm close}$. Then

$$
\mathbb E P_{\rm close}\lesssim\alpha\log(2/\alpha)P.       \tag{A2}
$$

To see this, fix $i$, and define $F_i(r)=m_i/\sum_{|k-i|\le r}m_k$. At size $s$, the distance $t$ to the separating midpoint is uniform with density $2/s$ through $[0,s/2]$ for an ordinary node. For the joined root the nearest top boundary has density at most $4/s$. If a close pair from that row occurs then $t\le\alpha s$, and the child containing $i$ contains the whole ball of radius $t$, up to null boundary choices. The parent lies within radius $s$. The full row decrement there is thus at most $F_i(t)-F_i(s)$. On integrating in $t=us$ and summing over dyadic $s$ the cost is at most

$$
C\int_0^\alpha \sum_s [F_i(us)-F_i(s)]\,du
 \le C(1-p_i)\int_0^\alpha(1+\log(1/u))\,du .
$$

Use monotonicity and telescoping, since the entire drop of $F_i$ is $1-p_i$. Multiply by $m_i$ and sum.

## Disagreement and the time cancellation

Put $V=\sum_i m_i |f_i-Y|^4$ and $U=P|Y|^4$. By convexity,

$$
\sum_i m_i|f_i|^4-D|Y|^4\ge V/3,
 \qquad \sum_i m_i(1-p_i)|f_i|^4\le8(U+V).
$$

For any subform with weight $P'$, expansion about $Y$ gives

$$
\left|\mathcal B'(|f|^2 f,\bar f)-P'|Y|^4\right|
       \le \epsilon U+C_\epsilon V .                            \tag{A3}
$$

Indeed write $z_i=|f_i-Y|$ and bound $\big||f_i|^2 f_i-|Y|^2Y\big|\lesssim |Y|^2 z_i+z_i^3$. Products involving only powers of $z_i$ on the first side have sums at most $P^{1-k/4} V^{k/4}$ for $k=1,3$ by the row sums. The term involving $|Y|^3 z_j$ is at most $C|Y|^3P^{3/4}V^{1/4}$ by the embedding estimate. For the terms with both indices, $\mathcal B'(z^3,z)\lesssim V$ by the operator bound. The term $|Y|^2\mathcal B'(z,z)$ is bounded directly below. All the terms are absorbed by Young. The same estimates bound $\mathcal B'(|f|^3,|f|)$ by $C(U+V)$.

For the stated direct bound, Hölder on the pair coefficients gives

$$
\mathcal B'(z,z)
    \le \mathcal B'(z^3,z)^{1/3}\mathcal B'(1,z)^{2/3}
    \lesssim P^{1/2}V^{1/2}.
$$

Put $\mathcal B_{\rm far}=\mathcal B-\mathcal B_{\rm close}$. In a summand of $\mu\mathcal B_{\rm far}(|f|^2 f,\bar f)$, after removing the correlations the scalar multiplier is

$$
\frac{\mu}{m_i m_L m_J}.
$$

In fact $m_i^2m_j/(m_Lm_J)$ is multiplied by $m_i^{-3}m_j^{-1}$. On the frame of a representative in the node, this multiplier is moderate with polynomial growth on time scale $(sG)^{-1}$, with relative first derivative $O(sG)$. The product $|c_i|^2c_i\bar c_j$ has temporal frequency centered at $2(j-i)Gh$ with error $O(b(|h|+1)+sG)$ by the bounded support of the spatial test. For far pairs $|i-j|\ge\alpha s$, choose $A,h_0$ sufficiently large in terms of $\alpha$. The product then misses a temporal neighborhood of zero of radius $c\alpha sG|h|$. Subtract a low-pass convolution of the scalar multiplier on this frame as in [part2.md](../binary/part2.md). The resulting absolute integral is bounded by

$$
\frac{C}{\alpha|h|}\iint\mu\,\mathcal B_{\rm far}(|f|^3,|f|)
        \lesssim\frac{1}{\alpha|h|}\iint\mu(U+V).
$$

All the frame choices and the far-pair restriction have been made independently of time and space before any signed integration.

By (A2) the expected far weight is at least $3P/4$ for small fixed $\alpha$. Use (A3) with $\epsilon=1/8$ and integrate, then take expectation of the preceding time cancellation and enlarge $h_0$. This gives $\iint\mu U\lesssim\iint\mu V$, and proves (A1).
