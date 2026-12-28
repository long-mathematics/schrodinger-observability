# Moving stripes at arbitrary frequencies

28 December 2026. AI-generated working proof. This removes the frequency variation and octave restrictions in the narrow-stripe application of [the first calculation](stripes.md). The general thickness problem remains open. The argument below has not had independent external review.

## Result

Write $e(x)=\exp(2\pi i x)$ and let $U(t)$ have multiplier $e(-t\xi^2)$ in the spatial characters $e(x\xi)$. For unit $f\in L^2(\mathbb R)$ put

$$
 d_f(t,r)=1-\left|\int |U(t)f(x)|^2 e(rx)\,dx\right|.
$$

For every interval $J$ of length $T$, every $R>0$ and $0<h\le1/2$,

$$
 \boxed{\displaystyle
 \left|\{t\in J:\inf_{r\ge R}d_f(t,r)\le h\}\right|
       \ \le\ C (T+R^{-2})\,h\log^2(2/h).}                            \tag{1}
$$

There is no upper bound on $r$ and no regularity assumption on the choice of $r$ in time. The factor $h$ cannot be replaced by a higher power even on a single octave, by the example in [stripes.md](stripes.md). We do not know whether the logarithmic factors are needed.

For example, fix a positive $p\le1$, positive $R,T$ and a positive integer $K$. On an arbitrary set of times of measure at least $pT$ suppose the complement of the observed region is contained, up to null sets, in

$$
 \bigcup_{j=1}^K \{x:\operatorname{dist}(r(t)x-\alpha_j(t),\mathbb Z)\le b\},
 \qquad r(t)\ge R .
$$

For $b$ sufficiently small depending only on the four fixed parameters, every unit input has a strictly positive uniform observation lower bound. The centers are arbitrary and only the observation itself needs to be jointly measurable. A single period must apply across each spatial slice. In particular this covers **arbitrary sequences of period changes** for a bounded number of sufficiently thin stripes.

The proof uses a geometric fact about simultaneous approximate integer determinants. It is useful to use entropy at two resolutions. The finest allowed distribution of one set is restricted by Fourier packing against a second set. Each sufficiently separated new resolution with many directions costs a fixed increase of mutual information unless the first set fits into very small clusters conditionally on its coarse location. The packing bounds exclude this alternative. We include the proof of the discrete entropy step. For broader background on entropy methods in additive combinatorics see [Tao](https://arxiv.org/abs/0906.4387) and [Kontoyiannis and Madiman](https://arxiv.org/abs/1206.0489).

## Directions with nearly integral determinants

Put $[x,y]=x_1y_2-x_2y_1$. Consider a compact set

$$
 \mathcal A\subset\{(r,2rt):r\ge1,\ 0\le t\le1\}
 \quad\text{with}\quad
 \operatorname{dist}([x,y],\mathbb Z)\le\epsilon
                   \quad(x,y\in\mathcal A).                          \tag{2}
$$

For a dyadic $R\ge1$ write $\mathcal A_R$ for its part in $R\le r\le2R$ and $m_R$ for the Lebesgue measure of its projection onto the parameter $t$. For $0<\epsilon\le1/100$ we claim

$$
 \sum_R m_R\ \lesssim\ \epsilon\log^2(2/\epsilon).                    \tag{3}
$$

First, $m_R\lesssim\epsilon$. In each interval of $t$ of length $1/(16R^2)$ the determinant has modulus at most $1/2$ for pairs in this octave. Thus the projected diameter there is at most $\epsilon/(2R^2)$.

The rest of the proof gives the count

$$
 \#\{R:m_R\ge m\}\ \lesssim\ \log^2(2/m) \qquad (0<m\le1).           \tag{4}
$$

Taking dyadic classes of $m_R$ and summing the convergent weighted tail proves (3). All constants in (4) are independent of $\epsilon$ in the stated range.

## The entropy available at each resolution

Assume the list in (4) is nonempty, with smallest radius $r_0$. Let $X$ be a random point of $\mathcal A_{r_0}$ whose $t$ is uniform on its projection. For instance take the smallest possible first coordinate, measurable by compactness. The Lipschitz constant of the projection on this octave is $O(1/r_0)$, so

$$
 \Pr(X\in B_s(z))\le C s/(m r_0).                                      \tag{5}
$$

Write $G_b$ for independent centered Gaussian noise in two dimensions with covariance $b^2 I$. Use $X_b=X+G_b$, an independent copy $X_b'$, and the orthogonal combinations

$$
 S_b=(X_b+X_b')/\sqrt2,\qquad D_b=(X_b-X_b')/\sqrt2 .
$$

Below $\mathsf h$ is differential entropy and $\mathsf H$ is discrete entropy in natural units. Use a fixed sufficiently small absolute constant $\gamma>0$. For **each** $R$ in the list, with $b=\gamma/R$,

$$
 \log(m r_0 b)-C\ \le\ \mathsf h(X_b)
     \ \le\ \log(r_0 b/m)+C_\gamma,\qquad
 \mathsf h(S_b),\mathsf h(D_b)\le\log(r_0 b/m)+C_\gamma.              \tag{6}
$$

The first inequality follows by bounding the smoothed density by $C/(m r_0 b)$ via (5) on successive rings of width $b$.

To see the upper bounds, each of $\mathcal A_{r_0}$ and $\mathcal A_{r_0}\pm\mathcal A_{r_0}$ has at most $C_\gamma r_0 R/m$ points separated by $b$. Indeed let $\mu$ be the uniform probability on any $N$ such points in one of the sets. Put $F(y)=\int e([x,y])d\mu(x)$. On $\mathcal A_R$ its real part is at least $\cos(4\pi\epsilon)$ by (2). The Lipschitz bound $C r_0$ therefore gives $|F|\ge1/2$ in every disk of sufficiently small absolute radius $c/r_0$ about such points. There are at least $c' m Rr_0$ disjoint such disks, by taking a maximal separated subset of $\mathcal A_R$ and projecting the enlarged covering disks onto $t$. All lie in a disk of radius $6R$. Consequently

$$
 c''mR/r_0\le\int e^{-|y|^2/R^2}|F(y)|^2dy
  =\frac{\pi R^2}{N^2}\sum_{x,x'}e^{-\pi^2 R^2|x-x'|^2}
  \le C_\gamma R^2/N .
$$

The last estimate counts $b$-separated points in rings. This proves the packing assertion. Maximal separated subsets give covers by that many balls of radius $b$. The factors $1/\sqrt2$ in the sums only decrease the radii and the resulting Gaussian noise still has covariance $b^2 I$. Condition on the covering ball of the clean variable, breaking ties in a fixed order. Each conditional entropy after adding noise is at most $2\log b+C$ by the Gaussian maximum entropy bound for a given second moment. Add the entropy of the ball index to prove (6).

Define

$$
 J(b)=\tfrac12(\mathsf h(S_b)+\mathsf h(D_b))-\mathsf h(X_b)
     =\tfrac12 I(S_b;D_b).
$$

The identity uses independence and the orthogonal map. Hence $J(b)\ge0$, and it is nonincreasing in $b$ by adding independent Gaussian noises to $S_b,D_b$ and using data processing. At all the listed resolutions (6) gives

$$
                      J(b)\le C_\gamma+\log(1/m^2).                  \tag{7}
$$

All the differential entropies used at positive widths are finite by Gaussian smoothing, bounded support before smoothing and finite second moments.

## A discrete entropy gain

Fix $\delta=1/64$. There is an absolute $d>0$ such that for independent integer variables $K,K'$ of finite entropy, if either has maximum point probability at most $1-\delta$, then

$$
 \tfrac12[\mathsf H(K+K')+\mathsf H(K-K')-
                    \mathsf H(K)-\mathsf H(K')]\ge d .               \tag{8}
$$

Without the atom condition the left side is still nonnegative since each sum or difference has entropy at least that of either summand by conditioning.

For the proof take the integer quantiles at $\delta/4$ and $1-\delta/4$, using the smallest integer whose distribution function reaches the specified value. Their difference is the width. Under the atom condition at least one width is positive. Let $K'$ have the larger width $w\ge1$, exchanging variables if needed. Two independent draws of $K'$ differ by at least $w$ with probability at least $(\delta/4)^2$. The law of $K$ has mass at least $1-\delta/2$ in an inclusive interval of width at most $w$. An interval of $w$ consecutive integers therefore carries at least $(1-\delta/2)/2$ of its mass, by covering the inclusive interval with two such intervals. Testing a half-line shows that the total variation distance between two translates of this law separated by at least $w$ is at least $(1-\delta/2)/2$.

By the triangle inequality the mean total variation distance of the law of $K+K'$ conditional on $K'$ from its unconditional law is at least $(\delta/4)^2(1-\delta/2)/4$. Pinsker's inequality and Jensen now lower bound $\mathsf H(K+K')-\mathsf H(K)=I(K+K';K')$ by a positive constant. This proves (8), since the difference has entropy at least $\mathsf H(K')$. Only a fixed constant is needed.

## A jump between separated resolutions

Take two listed resolutions $a=\gamma/R_1$ and $b=\gamma/R_2$ with $a\ge2b$. Couple by $X_a=X_b+G_{\sqrt{a^2-b^2}}$ with fresh noise, and do the same independently for the copy. For **any** $y\in\mathcal A_{R_2}$ put

$$
 K=\operatorname{round}([X_b,y]),\qquad K'=\operatorname{round}([X_b',y]).
$$

Ties are null. The integer $K\pm K'$ can be recovered from $S_b$ or $D_b$, respectively, up to a discrete error with entropy at most $e_\gamma\to0$ as $\gamma\downarrow0$, uniformly over all these choices. Indeed use $\operatorname{round}([\sqrt2 S_b,y])$ or $\operatorname{round}([\sqrt2 D_b,y])$. The rounding discrepancy is always one of $-1,0,1$. It vanishes if the two noise pairings have modulus less than $1/8$, by (2) and $2(\epsilon+1/8)<1/2$. The standard deviations are at most $5\gamma$, giving the entropy bound by Gaussian tails. All integer entropies are finite since the clean inputs are bounded and the noises are Gaussian.

Write $P=(X_a,X_a')$. Independence of the two copies is preserved conditionally on $P$ with their respective conditional laws. The entropy chain rule gives

$$
 \begin{aligned}
 J(b)-J(a)
 &=\tfrac12[\mathsf h(S_b\mid S_a)+\mathsf h(D_b\mid D_a)]
                           -\mathsf h(X_b\mid X_a)\\
 &\ge\tfrac12[\mathsf H(K+K'\mid P)+\mathsf H(K-K'\mid P)
                -\mathsf H(K\mid X_a)-\mathsf H(K'\mid X_a')]- e_\gamma .
                                                                    \tag{9}
 \end{aligned}
$$

For the equality, in each conditional entropy the same entropy of the added Gaussian cancels. For the inequality condition first on all of $P$. Insert $K+K'$ into the sum entropy, using the recovery bound for $\mathsf H(K+K'\mid S_b,P)$, and use both $K,K'$ as conditioning information in the remaining differential entropy. Repeat for the difference. Now

$$
 \mathsf h(S_b\mid P,K,K')+\mathsf h(D_b\mid P,K,K')
 \ge \mathsf h(X_b,X_b'\mid P,K,K')
 =2\mathsf h(X_b\mid X_a)-2\mathsf H(K\mid X_a).
$$

This is subadditivity, orthogonal invariance of joint entropy, and the deterministic choice of the rounded integers. The mixed conditional entropies are finite by the chain rule with finite discrete entropy. This proves (9).

Choose $\gamma$ once so small that $e_\gamma<d\delta/2$. If $J(b)-J(a)<d\delta/2$, (8)–(9) imply that, except on a set of $X_a$ probability at most $\delta$, the conditional law of $K$ has an atom of mass greater than $1-\delta$. Indeed a bad first law has the gain (8) for every second law. Thus $K$ can be predicted from $X_a$ with error probability at most $2\delta$, using the most likely conditional integer with any measurable tie rule.

Choose two points $y_1,y_2$ in $\mathcal A_{R_2}$ whose parameters $t$ differ by at least $m/2$. Then $|[y_1,y_2]|\ge mR_2^2$ while $|y_i|\le5R_2$. Predict the two integers separately. Except with probability at most $4\delta$, $X_b$ lies in the disk of radius $C/(mR_2)=C_\gamma b/m$ about the point determined by setting the two linear forms equal to their predictions. The point is a function of $X_a$. This follows by inversion of the two-by-two matrix, since each rounding error is at most $1/2$.

Let $q\le4\delta$ be the failure probability. Split the conditional entropy according to that event. On success use the disk area bound, and on failure use the second moment of $X_b-X_a$, which unconditionally is $2(a^2-b^2)$. Conditioning reduces entropy, so the latter costs at most $2\log a+\log(1/q)+C$ in the failed part before multiplying by $q$. Counting the binary decision and absorbing $q\log(1/q)$ gives

$$
 \mathsf h(X_b\mid X_a)
 \le 2\log b+2\log(1/m)+2q\log(a/b)+C_\gamma .
$$

On the other hand (6) gives

$$
 \mathsf h(X_b\mid X_a)
  =\mathsf h(X_b)+\mathsf h(G_{\sqrt{a^2-b^2}})-\mathsf h(X_a)
  \ge 2\log b+\log(a/b)-2\log(1/m)-C_\gamma.
$$

It follows that $(1-2q)\log(a/b)\le 4\log(1/m)+C_\gamma$. In particular two listed radii separated by at least $C_0\log(2/m)$ dyadic steps, with a sufficiently large absolute $C_0$, force $J(b)-J(a)\ge d\delta/2$.

Greedily keep the first radius, then the first at least this many steps later, and continue. By (7) and telescoping there are at most $C\log(2/m)$ kept radii. Each accounts for at most $1+C_0\log(2/m)$ entries of the original list. This proves (4) and completes the proof of (3).

## Returning to the wave

By translation and dilation in time with the corresponding unitary transformations of the datum, it suffices first to take $J=[0,1]$ and $R=1$. Equivalently, on $[t_0,t_0+A]$ replace $t$ by $(t-t_0)/A$ and $r$ by $\sqrt A\,r$. For general $J,R$ enlarge the interval to length $\max(T,R^{-2})$ before this change.

For fixed data, $d_f$ is continuous and tends to one as $r\to\infty$ uniformly on a compact time interval. This follows from continuity of the density into $L^1$, compactness of the time image and the Riemann–Lebesgue lemma. Thus the set of $(r,2rt)$ with $r\ge1$, $0\le t\le1$ and $d_f(t,r)\le h$ is compact and the projected event is measurable. The [two-shift inequality](stripes.md) gives (2) with $\epsilon=h/(1-h)^2$ for $h\le1/4$. Indeed $U(-t)e(rX)U(t)$ and its counterpart for $(s,v)$ commute up to $e(2rv(t-s))$. Projecting each image onto the original unit state and estimating the perpendicular terms bounds the distance of this determinant to an integer as claimed. For small $h$ use (3). For the remaining $h$ enlarge the absolute constant in (1).

Finally let $m(t)$ denote the observed fraction and take an integer $Q\ge2$. At each of the specified times there exists $1\le j\le Q^{K-1}$ for which the stripe centers after multiplication by $j$ are all within $1/Q$ modulo one of the first center so multiplied. This follows by the pigeonhole principle applied to the $K-1$ differences. Consequently

$$
 \inf_{v\ge R}d_f(t,v)
   \le 2m(t)+2\pi^2(1/Q+Q^{K-1}b)^2 .
$$

Choose $h$ small enough that the right side of (1) is below $pT/2$. Choose $Q$ large and then $b$ small to put the last term below $h/2$. The integral of $m$ is at least $hpT/8$. This proves the assertion for moving stripes.

The [finite checks](check_all_stripes.py) test the discrete entropy gain, the rounding argument, Gaussian entropy comparisons and the dyadic count. The proof needs the near-invariance of a shift of the **whole** state. An arbitrary moving detector can have a complement with no such global frequency.
