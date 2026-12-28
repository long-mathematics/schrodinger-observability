# Audit of [cube.md](cube.md)

The deficit and summation theorem pass this audit, including unbounded finite branching. The numerical threshold $g/b\ge10^5$ is more than enough for the geometric and characteristic-function steps.

The two projected label sets are affinely independent quadruples. Their completions use fixed affine coefficients with bounded sum of absolute values. For any affine basis of cube vertices the same uniform bound follows by integer minors with determinant of modulus at least one. Thus for two cubes sharing a label assignment on an affine basis the corresponding predicted vertices are at distance $O(b)$. Different child labels would imply a separation at least $g-2a$. This proves the asserted two injections, and also shows that five copies of a single label force the whole labeling constant. No affine plane contains five vertices, since solving for one coordinate in a plane equation leaves at most four choices of the other two.

The unmatched states added on the two sides of the matching are disjoint, so the affinity is precisely $F(p)$ even if some masses vanish. The $\ell^1$ bound follows by factoring the difference of squares and using $2+2F\le4$. In the concentrated case the first event mass is exactly $4q(1-q)^3$, whereas the second is at most $4q^3(1-q)+q^4\le4q^3$. Hence the local squared Hellinger distance is at least $4q((1-q)^{3/2}-q)^2$ for $q\le1/10$. In the diffuse case averaging off-diagonal exponentials on the stated interval bounds their modulus by $g/(100|y_i-y_j|)\le1/100$. The mean of $|m|^2$ is at most $0.91<0.97^2$, which gives the desired crossing by continuity from $m(0)=1$. The expectation on the first side is $m^2\bar m$, and on the second side it is $m$. The two arguments on a matched state differ by at most $4b$, so the lower bound for the total discrepancy is $0.97(1-0.97^2)-0.004>0.053$. Comparing through the square roots proves (2) with an absolute constant. All these bounds are independent of the number of labels.

The face-reflection argument has Jacobian one, since the base point and its translate on the opposite face can be integrated independently at fixed in-face steps. Iterating duplicates each original vertex into a full cube with weight exponent $1/8$. Normalizing by $D_I^4$ gives $p_i^{1/2}$ per occurrence. For $s=1/(4\alpha)$, each resulting factor is $A^{1/(8\alpha)}p_i^{(1-s)/2}r_i^{s/2}$, giving the first bound by Hölder and the second by homogeneity degree four and the affinity estimate. For $s\le1/2$, interpolation gives $\sum p^{1-s}r^s\le(\sum\sqrt{pr})^{2s}$. The resulting deficit is at least $1-\sum\sqrt{pr}$, half the stated squared Hellinger distance. The other bound gives deficit at least $c_0(1-\max p)/4$. The displayed control of $\sum r_i(1-p_i)$ follows on summing $r_i\le2p_i+2(\sqrt{r_i}-\sqrt{p_i})^2$ away from the maximizing index. Taking a fixed fraction of the two deficits proves (1) for the full specified range. Multiplying by $D_I$ telescopes exactly, leaving at most the single-site pure integral raised to $\alpha$ times total mass. The latter integral is finite and positive for $a>0$. The binary example at $1/4$ is valid because the equal-split deficit gives geometric decay of its normalized integral, whereas the singleton contributes its full pure term. Positive arithmetic progressions with fixed large step have normalized cube integral bounded below by choosing the base and three steps as integer multiples of the step length inside fixed interior subranges and perturbing all four coordinates by $O(a)$.

## Extension of the power range

The proof also works for every fixed $1/4<\alpha<1/2$, with a constant depending on $\alpha$. Now $1/2<s<1$. Interpolating between exponents $1/2$ and one yields

$$
\left(\sum_i p_i^{1-s}r_i^s\right)^{1/s}
      \le \left(\sum_i\sqrt{p_i r_i}\right)^{2(1-s)/s}.
$$

Thus its deficit is at least $\min(1,2(1-s)/s)(1-\sum_i\sqrt{p_i r_i})$. The first bound still gives the maximizing-share deficit with factor $\alpha(1-s)=\alpha-1/4>0$. This identifies the strict endpoint of this argument.

The high-multiplicity mixed wave term remains separate. Passing the cube test alone gives no proof for that term.
