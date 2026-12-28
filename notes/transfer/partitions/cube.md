# A cube deficit independent of the number of children

Use the cube integral from [part2.md](../binary/part2.md) with arbitrary nonnegative weights on integer sites. The frequency blocks are nested. There is **no bound on the branching number**. At every split assume the minimum gap $g$ is a sufficiently large absolute multiple of the maximum diameter of a thickened child, the latter given by the diameter of its sites plus twice the thickening radius. This imposes no upper bound on the diameter of the parent.

Write

$$
F_U(z)=\sum_{k\in U}\sqrt{D_k}\,1_{[-a,a]}(z-k),\qquad
 P_U=D_U^{-4}\int_{\mathbb R^4}
 \prod_{\epsilon\in\{0,1\}^3}F_U(z+\epsilon\cdot v)\,dz\,dv
$$

with $D_U=\sum_{k\in U} D_k$. Set $P_U=0$ at mass zero. Then for every finite tree of these blocks with individual sites as leaves,

$$
\begin{split}
  P_I &\le \sum_i p_i P_i
                 -c\sum_i p_i(1-p_i)P_i,\qquad p_i=D_i/D_I,\\
  \sum_I D_I\sum_i p_i(1-p_i)P_i &\le C(a)D_{\rm root}.
                                                               \tag{1}
 \end{split}
$$

Here $i$ ranges over the children, $I$ over all splitting nodes. Constants are uniform in the shape and depth, and $c>0$ is absolute. We can replace every $P$ in (1) by $P^\alpha$ for any fixed $\alpha>1/4$, with the positive deficit depending on $\alpha$. Thus unbounded arity need not cost any factor at this step.

## Label inequality

Let $\mathcal D$ be the labelings of eight vertices by children for which each vertex lies in the thickened sites of its child for some affine cube. With $p$ any probability law on the children,

$$
F(p)=\sum_{\gamma\in\mathcal D}
                          \prod_v p_{\gamma(v)}^{1/2}
                        \le 1-c_0(1-\max_i p_i).                    \tag{2}
$$

Choose one site $y_i$ in each child. The quadruple $000,100,010,001$ determines all other labels, since the error in each predicted position is $O(b)$, $b$ the maximum thickened diameter, and the sites $y_i$ are separated by $g$. The same is true of the complementary quadruple, by reflection. Thus the two sets of quadruples are partially matched without repetition. On this matching take two measures with weights given by the fourfold product laws on their respective sides. Add separate positions for unmatched assignments on each side with zero mass in the other measure. This gives two probability measures $\mu,\nu$ with Hellinger affinity $F(p)$. In particular

$$
\sum |\mu-\nu|\le\sqrt{8(1-F(p))},\qquad
     2(1-F(p))=\sum(\sqrt\mu-\sqrt\nu)^2 .
$$

Write $q=1-\max p$. When $0<q\le1/10$, the event of exactly one nondominant label in the first quadruple has $\mu$-mass $4q(1-q)^3$ and $\nu$-mass at most $4q^3$. Indeed five vertices in the same thickened block contain an affine basis, since no plane contains five cube vertices. Therefore all vertices would be in that same block by the fixed affine coefficient bound and large $g/b$. Hence any match must have at least three nondominant labels in the second quadruple. The reverse triangle inequality on the restricted square roots now proves (2). For $q=0$ use the affinity bound.

For $q\ge1/10$, set $m(\theta)=\sum p_i e^{i\theta y_i}$. The mean of $|m|^2$ on $[-100/g,100/g]$ is at most $\sum p_i^2+1/100\le0.91$, by integrating every off-diagonal phase. By continuity some $\theta$ there has $|m(\theta)|=0.97$. Under the first product law test the exponential at
$y_{100}+y_{010}-y_{000}$, using subscripts to denote the positions of the assigned representatives. Under the second law test the exponential at $y_{110}$. On the matching their arguments before multiplication by $\theta$ differ by at most $4b$. Comparing the two expectations gives

$$
|m|(1-|m|^2)\le\sqrt{8(1-F(p))}+400b/g .
$$

Taking $g/b\ge10^5$, increased if needed for the earlier affine bounds, gives a fixed positive lower bound on $1-F(p)$. This proves (2).

## The weighted inequality

By three applications of Cauchy–Schwarz on opposite cube faces, each mixed labeled integral is bounded by the geometric mean of the eight pure integrals with the corresponding labels. To see one reflection, integrate in the two face base points independently, fixing the two in-face steps. Apply Cauchy–Schwarz in those steps to duplicate each face. Repeat in each remaining direction. Thus

$$
P_I\le\sum_{\gamma\in\mathcal D}
                     \prod_v p_{\gamma(v)}^{1/2}P_{\gamma(v)}^{1/8}.
$$

Set $A=\sum_i p_i P_i^\alpha$, $r_i=p_iP_i^\alpha/A$ if $A>0$. By Hölder, putting $s=1/(4\alpha)\in(0,1)$,

$$
P_I^\alpha/A
             \le F(p)^{\alpha(1-s)}F(r)^{\alpha s}.
$$

The case $A=0$ is immediate. We can also apply the affinity bound one on the same matching with the law proportional to $p_i^{1-s}r_i^s$, giving

$$
P_I^\alpha/A\le
                  \left(\sum_i p_i^{1-s}r_i^s\right)^{1/s}.
$$

Indeed the sum of the eight square-root exponents is four, and $4\alpha=1/s$. For $s\le1/2$, interpolate between exponents zero and $1/2$. For $s>1/2$, interpolate between $1/2$ and one. The right side is thus at most $(\sum_i\sqrt{p_i r_i})^{\min(2,2(1-s)/s)}$. With $k$ maximizing $p_k$,

$$
\sum_i r_i(1-p_i)\le (1-p_k)+\sum_{i\ne k}r_i
  \le 3(1-p_k)+2\sum_i(\sqrt{r_i}-\sqrt{p_i})^2 .
$$

The first bound on $P_I^\alpha/A$ with (2) supplies the deficit in $1-p_k$, since $\alpha(1-s)=\alpha-1/4>0$. The second supplies at least $\min(1,2(1-s)/s)/2$ times the squared distance. This proves the first line of (1) for the asserted powers. Multiply by $D_I$, sum and use the finite single-site integral to obtain the second line.

The endpoint $\alpha=1/4$ cannot have such a uniform strict deficit. In fact if almost all of the cube mass is in a single small child then $P_I^{1/4}\ge p_i P_i^{1/4}$. For example give two children equal mass with one a singleton and the other a balanced binary spectrum of growing depth satisfying the required relative gaps. The latter's $P$ tends to zero by iterating (1) at $\alpha=1$.

## Interpretation

With the transported masses of [part2.md](../binary/part2.md) the bound holds at each point, hence also after integration. For any fixed $\epsilon>0$, the aggregate cost $\sum_I D_I \sum_i p_i(1-p_i)1_{\{P_i\ge\epsilon\}}$ is at most $C(a)\epsilon^{-1/2}D$. Parent labels can be arbitrary long arithmetic progressions.

This argument concerns the positive cube integral. A long arithmetic progression of singleton children need not satisfy $P_I\to0$. No such claim follows from (1). Replacing the bounded number of ordered pairs in the wave estimate by a constant independent of the branching number still requires a proof. A gap of size $dG$ in a progression of step $G$ and length $M$ can be much smaller than the full span. The resolution in the temporal quartet test on the parent interval then loses a factor $M/d$.
