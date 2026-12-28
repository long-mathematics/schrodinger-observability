# Independent audit of the continuous binary hierarchy

I checked [part2.md](part2.md) and [part2-continuous.md](part2-continuous.md) from the proof folder. I found no fatal gap in the stated theorem with a sufficiently large fixed separation constant $A$. This audit concerns that class only.

## The two estimates

* In the mixed cube argument the two same-sign sites in the fourth power are placed at opposite corners of one face. If $|k_1+k_2-k_3-k_4|\le C_1$, then the two independent edge vectors on that face can each be perturbed by at most one, with the last corner still within $C_1+3$ of its assigned site. The four differences $l_i-k_i$ lie within three of the same $h$, so the single parallel displacement between the faces works up to a further bounded error. Different label tuples need not give disjoint subsets of integration space, since they correspond to distinct summands of the nonnegative expanded product. This is sufficient.
* In the inherited correlations the cubic-left factor is tested on left-frame lines on the whole domain, and the cubic-right factor on right-frame lines on the whole domain. The proof correctly takes absolute values of the two resulting error integrals before splitting into the sets $p\ge q$ and $p<q$. Making a frame choice inside the original signed integral would have introduced a new nonsmooth weight. For $a=1/8$, the factor $B_R$ in the left derivative bound is controlled by $8a B_R$. For $a=0$ it is absent. The term $q^4(q+aB_R)Y^4$ is absorbed by the light-child damping since $q\le1/2$ in this part. The leakage after Young has size $O(|h|^{-4}(b_L/g)^4)$ up to the summable factors. Its tree cost is finite by $W_I\le C\delta^a g^a$ and the geometric growth of $g$ on each path.
* Choose the exponent of the time weight large first, then $h_0$ large enough for the absorption, then $A$ large enough for the support and cube conditions. In the polynomial extension the large powers depending on $m,n$ occur only in comparing frozen factors at separation $s=g(t-t_0)$. The Schwartz translates absorb these powers. There is no need to change the original time weight for each degree.
* The weighted mixed estimate uses $|h|\lesssim\min(b_L,b_R)$ on the overlapping correlations. Thus both child time widths in their product are $O(g)$ at the required centers, including the term from the unit uncertainty in $h$ multiplied by the relative velocity. The intervals of integration in $h$ of length one give bounded temporal Fourier overlap on each frame line after the time cutoff. For the polynomial extension the coefficient series can first be summed using Cauchy–Schwarz in the two Fourier indices with the stated summable weights. A fixed pair of indices adds only a common phase. Their frozen coefficients obey the multiplicative bounds needed for Jensen when the power is positive. For power zero it is essential to keep the original unsplit sum. The argument does this.

## The terminal event and the martingale shifts

In the logarithm argument for a heavy leaf the common lower bound on the spatial norm of every ancestor follows by integrating after a translated band-limited bump. The local polynomial upper bounds permit truncation with a single radius for all ancestors. For the random hyperplane, a disk centered where the old sum has definite modulus has both the required upper bound on a larger circle and an integrable lower logarithm at the center, uniformly in the regularization. The Gaussian sign-change argument then bounds total variation. In particular an arbitrarily small regularization does not cost its reciprocal. The actual loss $|\log\epsilon|\sum_{|d_j|>K} b_j/|d_j|$ can be divided by $|\log\epsilon|$ before sending $K$ to infinity.

For (14), if $a_j$ has bandwidth $b\lesssim |d_j|^{1/2}$, its derivative on the enlarged cell is $O(b^{3/2})$ by localized reproduction. The omitted shift in its envelope costs $O(|d_j|^{-1/4})$. The phase error costs $O(|d_j|^{1/4}|d_j|/|d_{j+1}|)=O(|d_j|^{-3/4})$. These estimates are uniform even when the first displacement past the cutoff is much larger than $K$. The core has the same bandwidth bound with the first retained displacement. If there is no such displacement, only the diffuse core remains. The bounded number of leaf terms in a fixed core follows from the integer sites and the growth along the path. For each choice of angles the shifted doubled cell contains the original cell, so integrating in the random base point yields an upper bound for its full event on the original cell, even though the shifts and the event are dependent.

The use of no exit and first exit in (14) is valid. A step of length greater than $2r$ necessarily forces an exit if none has occurred. Its length is predictable, so it can be excluded before taking that step. The logarithmic submartingale controls small terminal values after an exit. The constants in the order of limits allow an arbitrarily small fixed $r$ after taking $K$ large.

For the needed integrability, along an individual path the cross products between the previously accumulated field and the adjoining sibling have disjoint spatial frequency regions for different path steps, even after multiplication by $\chi^2$. Their summed squared norms are bounded by the path recursion

$$
\int\chi^4|u_{I}|^4
  =\int\chi^4|u_L|^4+\int\chi^4|u_R|^4
      +4\int\chi^4|u_L|^2|u_R|^2 .
$$

This identity uses the larger fixed Fourier radius from the power of $\chi$ and the assumed large gaps. All increments are nonnegative. It follows that the claimed bound for $\int_Q B_k^2$ is uniform in the entire path. To pass to (15), first replace $v_k(t,x)$ by a constant multiple of its value at the center of the cell containing $y$. The replacement is valid for $|x-y|\le1$ by spatial moderation. Average the pathwise estimates using these constant weights, whose sum is one, and apply Cauchy–Schwarz in the product of cells, time and paths weighted by $D(x_0)v_k(x_0)$. There is no factor counting paths.

### Optional shorter proof of (15)

The martingale estimate (3) in [siblings.md](siblings.md) directly bounds the square function on an arbitrary terminal event. Apply it at once on the product space of time, cells and labels with measure $D(t,x_0)v_k(t,x_0)\,dt$, also using the independent uniform point of the doubled cell and the independent angles. Omit cells missing the restricted event and paths without retained siblings. The total measure is bounded and the conditional starting point includes all choices except the angles. The terminal second moment is bounded uniformly by the shift approximation and the local Bessel estimate. Take the event that the shifted point lies in the original cell and its restricted event. Its integrated terminal square is

$$
O\!\left(\int_E |u|^2+K^{-1/2}\right).
$$

The first term follows by translation for each angle choice, cancellation of $D(t,x_0)$ against the normalization, and summation of the label weights. The estimate in [siblings.md](siblings.md) gives a modulus tending to zero for the integrated sum of squared retained steps in the successive limits $n\to\infty$, $K\to\infty$. The vector approximation gives the same for the actual sibling squares. The omitted core costs $O_K(\sqrt{\gamma_n})$ before the cutoff limit. This proves (15) with the same final weight comparison, without needing a separate product-space uniform integrability step. It does not replace the heavy-leaf argument.

## The final polynomial comparison

* For each fixed $h$, contributing splitting nodes are incomparable. With $s_A=D_A/D_{J'}$, Jensen bounds the fourth power of $\sum_A s_A^{m+1}e_A/D_A$ by $\sum_A s_A^{4m+1}|e_A/D_A|^4$. This gives the stated $S_{J',m}$ and permits bounded scalar multipliers at positive powers.
* In the reversed ancestor sum for a fixed $A$, write $u=D_A/D_L$ when $A\subseteq L$, and $p=D_L/D_I$. The next ratio is $up$. With $b=4m-2a\ge1$, the coefficient bound is $W_A(1-p)u^b\le W_A(u^b-(up)^b)$. Include right-child ancestors in this same chain. The total is at most $W_A$, regardless of depth.
* A pair stays together exactly when its first common ancestor contains none of the sampled leaves. This remains true if a higher ancestor already stopped. It gives the factor $(1-r_I)^M$ and the frozen-in-$y$ polynomial expansion. The first diagonal estimate uses half the sum over leaf paths of $D_k\sum_{I\ni k}(r_I-r_{\rm child})(1-r_I)^{2M}$. The latter inner sum is at most $\int_0^1(1-r)^{2M}dr$. For the second, $\sup r(1-r)^{2M}\lesssim M^{-1}$, as required.
* For incomparable pairs of nodes the grouping by first common ancestor is exact. The $r_L^m r_R^n$ powers are at most one and can be discarded after absolute values. On $r_I\le\beta$, the estimate uses $\sum D_I r_I^2pq\le\beta D/2$ restricted to those nodes. For the others $H_I\le C\gamma_n/\beta^2$ gives the uniform lower bound on the chosen weight in (16). All degree constants are fixed before sending the sequence index to infinity.
* In the last change back to the original event, for every restricted point $(t,y)$, the entire interval $|x-y|\le1$ is available in $\Omega_n$. Integrating the frozen variance over that interval and using Cauchy–Schwarz with the finite $D(t,x)\,dt\,dx$ measure gives the stated $O(M^{-1/2})$. The fixed-band normal-family argument and tail removals are sufficient to pass from the leaf square sum to $D$.

One minor formatting repair in [part2-continuous.md](part2-continuous.md) is the closing display after the formula for $\omega_j$ in Section 2, which currently lacks a backslash.
