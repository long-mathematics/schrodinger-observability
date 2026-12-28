# Repeated refocusing on a sequence of fast clocks

28 December 2026. AI-generated working proof. This rules out a family of proposed counterexamples with arbitrarily many stages and unrestricted labels in the newest frequency progression. It leaves the unrestricted moving problem open.

## Setup and conclusion

Write $\mathbb T=\mathbb R/\mathbb Z$ with probability measure, $e(s)=\exp(2\pi i s)$. At stage $j$ take a finite coefficient matrix $(a_{ki})$ of squared norm one indexed by integers and a positive integer $G$. All data may depend on the stage and the trial. The wave at this stage is

$$
 U_j(t,x)=\sum_{k,i}a_{ki} e\big((k+iG)x-(k+iG)^2t\big).
$$

Call $k$ the old frequency and $i$ the new label. The old frequencies have diameter $b$. Require

$$
 G>b,\qquad b^2/G\le C,\qquad
             \min_j G/(1+b)\longrightarrow\infty                     \tag{1}
$$

along the sequence of trials. There is no size or difference-multiplicity condition on the new labels.

The stages are linked only by their **squared coefficient weights**. Put $p_{ki}=|a_{ki}|^2$ and $q_k=\sum_i p_{ki}$, ignoring zeros. The list of $q_k$ at the next stage is the list of $p_{ki}$ at this one, allowing permutations. The initial list is any probability vector. Thus a stage splits each mass $q_k$ among the labels $i$. One may take the new frequencies $k+iG$ themselves as the old indices at the next stage. Phases can be reset. There can be arbitrarily many stages, fixed in each trial.

Let $0\le w_j(B,X)\le1$ be arbitrary measurable clock weights on $\mathbb T^2$, with $\sum_j\int w_j\le M$ for fixed $M$. In the physical integral evaluate them at $B=Gt$ and $X=Gx$ modulo one. In particular the weights may depend on $G^2t$ as well. For arbitrary events $A_j\subset\mathbb T^2$ we have

$$
 \sum_j\int_{A_j} w_j(Gt,Gx)|U_j(t,x)|^2\,dt\,dx\longrightarrow0
 \quad\Longrightarrow\quad
 \sum_j\int_{A_j} w_j(Gt,Gx)\,dt\,dx\longrightarrow0 .                \tag{2}
$$

This is a simultaneous statement even for trials whose individual clock weights all have integrals tending to zero. For example, choose time sets $C_j\subset\mathbb T$ with $\sum |C_j|\le M$. At stage $j$ one may pick *any* subset of the times $\{t:Gt\in C_j\}$, after seeing all waves. If their lengths sum to at least $\delta>0$ and the spatial measurement has coverage at least $\eta>0$ on these times, the summed cost cannot go to zero. Use $w_j(B,X)=1_{C_j}(B)$ and encode both the time selection and detector in $A_j$.

The condition controls the total lengths of the allowed clocks before postselection. It does not follow merely from having disjoint measured times. Nor does (2) replace a physical wave by different stage waves on different events. Such a replacement would require a separate error bound.

## The grid left by the fast clock

We use the uniform observation estimate on the full torus. Every unit polynomial $V(s,y)=\sum_k c_k e(ky-k^2s)$ has a lower bound depending only on $\eta$ for the integral of $|V|^2$ on any set of area at least $\eta$. See [the convex spectrum proof](../../../papers/convex-spectra.tex) or [the reduction from the single-density theorem](clocks.md). Equivalently the measure of $\{|V|^2\le d\}$ tends to zero uniformly as $d\downarrow0$.

The same small-value conclusion holds in the sequential sense on the grids

$$
 (s_r,y_l)=\big((r+B)/G,(l+X)/G\big),\qquad 0\le r,l<G,              \tag{3}
$$

with uniform counting probability and arbitrary offsets $B,X$. Here $V$ has frequency diameter $b$, (1) holds and the small threshold tends to zero. We prove this step since replacing samples by continuous times using a derivative bound alone would generally require $b^2/G\to0$.

Suppose subsets of these grids have fraction bounded below and average squared cost on the full grid restricted to them tending to zero. At time $s_r$, take the union $E_r$ of the intervals of length $1/G$ beginning at the selected $y_l$, modulo one. Let $k_0$ be the lowest frequency. Demodulate by $k_0$ before comparing the wave with its piecewise constant samples. By the fundamental theorem of calculus and Cauchy–Schwarz on each interval, the full spatial squared error is at most $(2\pi b/G)^2$. Therefore

$$
 G^{-1}\sum_r \int_{E_r} |V(s_r,y)|^2\,dy=o(1).
$$

For every $0\le h\le1/G$, evolving the demodulated polynomial for time $h$ is a smooth multiplier on the frequency scale $d=b+1$. The original evolution also translates by $2k_0 h$ and adds a phase. In scaled frequency $\zeta$ the multiplier can be taken to be $\chi(\zeta)e(-h d^2\zeta^2)$ for a fixed smooth compactly supported cutoff equal to one on $[0,1]$. The seminorms are uniformly bounded by (1).

Here are details of the uniform transfer of the small spatial measurements through this multiplier. Divide the circle into $d$ intervals of length $1/d$. At a center $y_Q$ normalize the demodulated function $v$ by the square root of

$$
 N_Q^2=\int_{\mathbb R}(1+z^2)^{-4}|v(y_Q+z/d)|^2\,dz .
$$

We have $\sum_Q N_Q^2/d\lesssim\|v\|_2^2$ by periodicity and summation of translates. In the rescaled coordinate, smooth Fourier reproduction gives a normal family of entire functions with a fixed polynomial bound on the real axis. Indeed apply a fixed Schwartz kernel with Fourier transform one on $[0,1]$ to the periodic lifts and use the normalization and Cauchy–Schwarz. The extra multipliers have uniformly Schwartz kernels. If the normalized integral on a subset of the unit interval tends to zero, then the same is true after any of the extra multipliers. For subsets of lengths tending to zero this follows from uniform boundedness. Otherwise any subsequential analytic limit vanishes on a set of positive length and is identically zero. The uniform tails then give the claim. Consequently on each cell the new squared cost is at most $\epsilon N_Q^2/d$ plus $C_\epsilon$ times the old squared cost. This follows by contradiction using the uniform normalized bound on the new cost. Sum over cells and average over rows, then decrease $\epsilon$. The translated masks $E_r+2k_0h$ for $s=s_r+h$, $0\le h<1/G$, have positive total area and vanishing continuous measurement. This contradicts full-torus observation and proves the grid assertion.

## An exact loss of squared weights

Condition on $(B,X)=(Gt,Gx)$, which has uniform law on the two-torus. The conditional distribution of $(t,x)$ is the grid (3). On that grid the physical wave is the old polynomial with coefficients

$$
 P_k(B,X)=\sum_i a_{ki}e\big(iX-(G i^2+2ki)B\big),\qquad
 H_j(B,X)=\sum_k |P_k(B,X)|^2 .
$$

In these displays $i$ inside an argument of $e$ is the integer label. At the next step the old polynomial will be normalized by $\sqrt{H_j}$. First we prove

$$
 \lim_{\delta\downarrow0}\sup_{\rm trials}
               \sum_j |\{H_j\le\delta\}|=0.                           \tag{4}
$$

This bound on the exceptional sets does not require the clock budget.

For each old index put $\nu_k=q_k^2-\sum_i p_{ki}^2$. For **every** subset $K$ of old indices,

$$
 \int_{\mathbb T^2}\left|\sum_{k\in K}(|P_k|^2-q_k)\right|^2
                 =\sum_{k\in K}\nu_k.                                \tag{5}
$$

In fact each nonconstant term has frequency pair, in $(X,B)$ order,

$$
       \left(i-l,-(i-l)\big(G(i+l)+2k\big)\right).
$$

Equality determines $i-l$ and $G(i+l)+2k$. Since $i+l$ has the parity of the known difference, this determines $k$ modulo $G$. The inequality $b<G$ then fixes $k$, hence $i+l$ and both labels. This proves (5) by Parseval. In particular repeated label differences, including those on full progressions, cause no loss.

Expanding by stages and using the mass refinement gives

$$
 \sum_{j,k}\nu_k\le1,\qquad
 \sum_{j,k:\ q_k\le s}\nu_k\le s\qquad (0<s<1).                      \tag{6}
$$

For the second inequality begin at the first node of mass at most $s$ on each history. These nodes are disjoint, with sum of squares at most $s$, and all their descendants still have mass at most $s$. Telescope within the resulting subtrees.

## Proof of (4)

Take $0<s<1$, $0<r<1/2$, $\delta<s/8$. At a stage where all $q_k\le s$, Chebyshev and (5) bound the area with $H_j\le\delta$ by $4\sum_k\nu_k$. By (6) all such stages together cost at most $4s$.

At every other stage choose one $k$ with $q_k>s$, and put $v=1-\max_i p_{ki}/q_k$. Then $\nu_k\ge q_k^2 v$, so the sum of these $v$ is at most $1/s^2$. If $v\ge r$ there are at most $1/(rs^2)$ such stages. Each costs at most the uniform small-value modulus on the full torus evaluated at $\delta/s$. Indeed the pair $(GB,X-2kB)$ has Haar law, so $P_k/\sqrt{q_k}$ has exactly the law of a unit periodic wave with frequencies $i$.

If $v<r$ separate the largest coefficient, of modulus at least $\sqrt{q_k/2}$. For $H_j\le\delta$ the remaining polynomial must have modulus at least $\sqrt{q_k/8}$. Its fourth moment is at most $2(q_k v)^2$ by the same ordered-pair calculation as (5). The exceptional area is at most $128v^2$. These stages therefore cost at most $128r/s^2$ together. Send $\delta$ to zero, then $r$ to zero and finally $s$ to zero. This proves (4).

## Conclusion

Let $h_n\downarrow0$ be an arbitrary threshold along the trials. The summed clock-weighted measure of the points where $|U_j|^2\le h_n$ tends to zero. On $H_j\le\delta$ use (4) and $w_j\le1$. Elsewhere the normalized old wave has squared modulus at most $h_n/\delta$ at the selected grid points. For fixed $\delta$ the supremum of their grid fractions over all stages and all offsets tends to zero by (3) and (1). Integrating with the clock weights costs at most $M$ times that supremum. Then let $\delta$ decrease. Choosing $h_n$ sufficiently slowly that the summed measured energy divided by $h_n$ vanishes gives (2).

The exact grid is useful here. Taking a formal limit of independent quadratic phases at each stage could lose uniformity in the number of stages or require upper bounds on the newest labels. The proof allows the size of those labels to be chosen after the step $G$.

## Why the time resolution matters

Even a growth condition $G/b^\lambda\to\infty$ for every fixed $\lambda<2$ cannot in general replace the boundedness of $b^2/G$ in (1). For an integer $N\to\infty$ take an arbitrarily large integer $a$, for example $a=N^N$, and $G=a^2$. Use old frequencies $k=am$, $1\le m\le N$, and only the label $i=0$. Thus $b=a(N-1)$, $G/(1+b)\to\infty$, and all the mass lists consist of $N$ entries $1/N$. Take $N^2$ stages $j=0,\ldots,N^2-1$ with

$$
 w_j(B,X)=1_{[j/N^2,(j+1)/N^2)}(B),\qquad
 a_{am,0}=N^{-1/2} e(m^2 j/N^2).
$$

The clocks partition time and have total budget one. On the selected clock the wave is

$$
 N^{-1/2}\sum_{m=1}^N e(m a x-m^2 h),
             \qquad 0\le h=B-j/N^2<1/N^2.
$$

Use the same spatial mask $\{a x\bmod 1\in[1/4,3/4]\}$ at every stage. Geometric sums of $e(m a x)$ are uniformly bounded there. The coefficients $e(-m^2h)$ have total variation at most $2\pi N^2h\le2\pi$, so summation by parts bounds the wave there by $C/\sqrt N$. The left side of (2) tends to zero while the unweighted observed fraction on its right is $1/2$.

This failure uses a new initial phase at each stage. It does not assemble one free wave on the whole interval. In particular it is consistent with the ordinary periodic observability theorem. The loss occurs entirely on the old grid, since $H_j=1$ identically.

[Finite checks](../../../checks/plane-line/check_fast_clocks.py) test the identities, grid disintegration and squared-weight losses. The uniform small-value statement is an analytic argument.
