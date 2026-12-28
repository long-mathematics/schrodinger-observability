# Adversarial proof review and reproducibility notes

**Separating frequency bands on sparse observation intervals**  
Christopher D. Long · December 27, 2026 · AI-generated working draft

## Verdict

The argument establishes a restricted lower bound and two necessary conditions on the local distribution of packet energy. The time scale in Theorem 1 is sharp for its uniform family. The general moving-detector question on the line, the equivalent uniform staircase experiment, and the planar thickness problem remain open in this work.

This is an internal adversarial review. The calculations below rederive the points where an unbounded constant, an incorrect sign or an invalid use of positivity could change the conclusion. The numerical program tests discrete assertions and examples. There is no independent human referee report, formal verification or claim of priority.

## Main proof under stress

### What is uniform?

After scaling the band half-width to one, the separation is $g=G/W$, the span is $h=H/W$ and the available duration is $W^2|J|$. The proof chooses $L=\max(g^2,h)$ and $P=L/g$. Thus $L W^2 |J|\ge c$, even if the physical duration tends to zero. Partitioning into equal pieces costs at most $1+1/c$ in the local normalization. A last arbitrarily short piece with the same weight as a full one would break this estimate.

The detector lower bound uses a fixed upper bound on $W\ell$ and a fixed positive fraction of active times. The separation estimate itself allows arbitrary masks. Uniformity is over the number, energy distribution, positions and phases of the bands for fixed $C,p,c$. The lower bound can deteriorate when these parameters change.

### Why propagation reaches the block width

The phase along $x=y+2vt$, multiplied by $e^{-itv^2}$, has temporal frequency $-(\xi-v)^2$. At scaled time $s=Lt$ a displacement down by $a$ multiplies it by $\exp[-a(\xi-v)^2/L]$. This sign matters. Positive heat times would become unbounded backward heat with the opposite sign.

The moving frame stays in a fixed spatial strip on the rectangle. The denominator $(1+is)^{100}$ absorbs the polynomial growth of the local Bessel estimate on the entire time boundary. A product of a bounded number of Gaussians still has heat parameter $O(1/L)$ because the individual scales are at least a constant times $\sqrt L$. Gaussian approximation is at a fixed accuracy before the sequence limit. It is invalid to pass to an unbounded number of sharp cutoffs in the analytic estimate.

The exceptional points where the mask has low Poisson density need a separate bound. On any interval of length $a$ containing such a point the original boundary mask has length at most $2\pi da$. Summing Poisson tails bounds its exceptional subset after convolution by $O(d)$ everywhere. This step is uniform as the extension height tends to zero.

### Exact subtraction and coherence

For every block the sum of squared extracted coefficients plus the final squared residual is one. Before a nonsingleton step, the support has residual mass at most $4q$ by shortest-interval selection. Summing the squared inner products over the later rows costs at most $4q$ times that row's energy. Interchanging the two rows accounts for at most a factor two. A singleton row has zero off-diagonal entries in its outer product. Including singleton diagonals in the off-diagonal estimate would give a false bound when a block carries all the mass.

Replacing discrete multipliers by smooth ones uses the *same* shifted boundaries at every step. The event that a packet is near a boundary is independent of which filters are eventually selected in the sense that the single geometric event covers all errors. No stochastic independence of the selection rule and the grid is used.

### Fourier overlap and the order of averaging

For a pair separated by $m\ge4$, the output spatial frequency obeys $|\zeta|\ge m/4$. At a common output the allowed first centers lie in an interval of length $O(L/|\zeta|)$. The number of pairs is $O(1+P/m)$. The probability of crossing a block boundary is $\min(1,m/P)$. Their product is at most two apart from the absolute geometric constant.

Crucially, average the coefficients before taking the Fourier square. Cauchy–Schwarz with the boundary event supplies its probability even if the filter coefficients depend on the grid. The argument does not bound the expected square of the unaveraged interference by the same expression. For the grid with spacing one the pairs of distance at most six are removed first. Their total absolute contribution is $O(1/P)$ by bounded degree and the boundary probability.

### Iteration and its genuine limit

The physical mask returns unchanged at the end of each step. The packet partition is common throughout that step, even though each rectangle chooses different test filters. Otherwise the daughters would cease to be free solutions at the next step. Half-open blocks of width $g$ contain at most one center at gap $g$, including equality. When $h>g^2$ the span drops by at least a factor $g$. The polynomial span hypothesis bounds the number of compositions of the qualitative estimate. No constant independent of that number follows.

An arithmetic progression at fixed gap realizes order $1+h/g^2$ overlapping neighboring-pair boxes at a common output. A proof based on reducing this count for every such array cannot succeed. This does not refute a prospective proof based on the oscillating coefficients.

## Dense-background checks

1. **Local deletion in Theorem 6.** Disjoint unit bins give orthogonality for the norm of the full family of terminal waves. The deletion is temporary inside a rectangle. After each estimate all packets are restored. Midpoint local masses are comparable throughout the rectangle because the relative group displacement is bounded, and unit-band evolution and its inverse have uniformly decaying convolution kernels on that time piece. Restricting any feasible list to each daughter proves that the sum of the daughter minima never exceeds the original minimum.
2. **One sparse factor in Theorem 9.** The second index alone is restricted to a fixed list before shifting. At a common output $|\sigma+2a_k\zeta+\zeta^2|\lesssim L$ bounds this index to an interval of length $O(L/|\zeta|)$. The other index then has boundedly many choices by unit spacing. For $P=\kappa\sqrt L$ this gives $O_{B,\kappa}(1+P/m)$. A list selected freely after the shift could have a much larger union of possible indices. The proof only varies subsets of a fixed list.
3. **Recovering positivity.** A small signed correlation does not control either factor in isolation. Each selected block contains an anchor and misses at most a fixed multiple of $\tau p_j$ in the local weights. Replacing the full sum in these blocks by the chosen sum costs $O(\sqrt\tau)$ after division by $L$ and summation. Only then is the integrand a sum of squares.
4. **Ties and adjacent packets.** When $c_1\tau<1$, $B+1$ eligible indices in a length-$P$ interval contradict the test at the lightest, including ties. Greedy selection deletes at most $7B$ candidates per step. Top lists of anchors more than $3P$ apart form a fixed sparse list. A boundary lies within two of an anchor with probability at most $4/P$. On the other shifts a smooth packet multiplier applied to the entire block recovers the original packet. Smooth projection here avoids trying to infer individual smallness of touching sharp bands from the smallness of their sum on a cell.
5. **From cells to full energy.** The observation inequality for a bounded number of bands is applied on an enlarged interval with fixed positive observed length. Its tolerance tends to zero with the interval fixed. The integrated polynomial tails are then bounded by the integral of the weight outside the enlargement. This order of limits does not require a quantitative analytic continuation rate.
6. **Infinitely many shells.** The derivative estimate is summed on disjoint height intervals before the sequence limit. For a fixed heat difference with heights $(k+1)/d^2$ and $(k+4)/d^2$, the ratio is at most four. Adjacent dyadic shells still have disjoint height interiors. Polynomial approximation keeps the factor $y-y^4$ in the error, where $y=e^{-\xi^2/d^2}$. Without this factor a uniform scalar approximation error could accumulate over infinitely many shells. The enlarged cutoff plateaus contain all neighbors in the radius test on sufficiently high shells. The last selection is by filtered squared norm, which prevents normalization of a shell of negligible relative significance.

Theorem 9 fixes $B$ and $\kappa$ before passing to the sequence limit. It does not give a bound uniform as $B$ grows or $\kappa$ vanishes. A dense interval filled with comparable packets can retain nearly all of its local mass after the deletion of any fixed number. This case still needs a different argument.

## Refocusing and instantaneous tests

The refocusing construction uses only $N\le G$ equally spaced bands and has span at most $G^2$. For a duration $c_n/G^2$ with $c_n\to0$, take $N$ diverging slowly so $c_nN^2\to0$, then let the envelope length dominate $NG$. The spatial mask occupies half of each microscopic period. Orthogonality controls the approximation error uniformly in time without a factor $\sqrt N$. Periodization gives exactly half the energy of the separate bands at every time. The normalized sum is small during the indicated short trials. This does not give escape on any fixed positive time interval.

For the instantaneous argument the restriction on repeated differences excludes a long arithmetic progression. The Gram bound applies on subsets of a fixed unit interval. The translated sets used for enlargement are intersected back with that interval. The loss is at most the translation length, which tends to zero unless the finite-sum estimate already gives a contradiction. The modulated approximation of the slowly varying envelopes uses an interval upper estimate after Minkowski. Applying pointwise Cauchy–Schwarz in the number of carriers would lose uniformity.

## Literature and scope of priority check

The comparison used the [project at the nested-scale revision](https://github.com/long-mathematics/schrodinger-observability/tree/34d98c65fd47f708755acab092abbc7c40835abb) and the preceding ray-recurrence draft. The local Hardy argument, the positive frequency-block approach, Talbot refocusing and the earlier bounded-depth reductions are antecedents. The main items to compare here are the fixed-mask estimate at the gap time scale, its degree of uniformity, and the test with only one sparse family of indices.

- [Kovrijkine](https://doi.org/10.1090/S0002-9939-01-05926-3) supplies the spatial sampling bound for a band. His multi-interval estimate has a dependence on the number of intervals.
- [Nazarov](https://www.mathnet.ru/eng/aa397) and [Saucedo–Tikhonov](https://arxiv.org/pdf/2603.21950) are direct antecedents of the instantaneous calculation. In particular the latter credit their Theorem 2.2 to Nazarov. Their Lemma 2.1 is relevant to freezing the envelopes. Treat the instantaneous section as an adaptation of this circle of arguments.
- [Green–Kleinhenz](https://arxiv.org/abs/2604.11695) and [Long on moving windows](https://hexagonmath.org/2612.07742v1) have different geometric assumptions. The present spectral restrictions do not give observability for arbitrary data on moving measurable thick detectors.

Searches concerned moving thick observation on the line, irregular time sets, frequency gaps, lacunary spectra, observation of the parabola and spectral inequalities for unions of bands. I found no matching statement of the main uniform trial estimate or the local residual test among the sources reviewed. This comparison is bounded by indexing and the material available on December 27, 2026. It establishes no precedence.

## Reproduce the checks

With Tectonic, Python 3.10 or later and NumPy available, run the following commands from the extracted directory.

~~~sh
tectonic sparse-bands.tex
python3 check_sparse_bands.py
~~~

The reference output is in `sparse-tests.txt`. The random seed is fixed. Run Python with assertions enabled. The grid probabilities and overlap ratios use rational arithmetic. Box sweeps test finite point sets. The one-sided sweep samples output frequencies against a completely filled first list. The filter budget uses floating point and a simple taper with the same support and plateau. The analytic argument uses a smooth taper. The last table evaluates an integrated Fourier formula in the periodic limit. The column headed $c$ uses the normalized duration $G^2|J|$.

