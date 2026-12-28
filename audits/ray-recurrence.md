# Ray recurrence and a telescoping interference bound

## Status on December 27, 2026

This is an internal adversarial review of the accompanying research draft. It has not been independently refereed. The uniform staircase question and the planar conjecture remain open. The proof uses the project's cone lemma and single-packet estimate from [Observation at changing scales of packet overlap](https://github.com/long-mathematics/schrodinger-observability/blob/34d98c65fd47f708755acab092abbc7c40835abb/papers/stairs.tex). In particular its single-packet conclusion does not require a density prediction hypothesis. The earlier result on nested scales is [here](https://github.com/long-mathematics/schrodinger-observability/blob/34d98c65fd47f708755acab092abbc7c40835abb/papers/nested.tex).

## Failure tests

| Possible failure | Check and scope |
| --- | --- |
| Summing by generations silently reintroduces the depth. | For a balanced tree of height $h$ the unweighted cost is exactly $hD/4$. The Dini necessity test follows from this example. For sufficiency the primitive is evaluated at masses relative to the same root $D$. Changing the denominator at every edge destroys this telescope. |
| The coefficient is Fourier projected outside the slab. | Only the averaged share uses the original slab. The envelopes continue along rays on the whole plane. Moving the averaging kernel onto the product divided by the node density costs at most three polynomial factors of exponent 20. The chosen kernel has these moments. The extra time bump absorbs the real-time growth of the packets. |
| The smooth maximum may accumulate an error at each generation. | At an update the old value cannot decrease. The new value is within one below the new candidate whenever that candidate is larger. This preserves comparison with the running maximum with a fixed factor. Pure time derivatives along the packet ray cost a geometric sum of positive powers of the size. Spatial derivatives go on the final convolution. |
| A node and its parent might be close, invalidating subtraction of moderate bounds. | The difference is itself a convolution of a nonnegative difference with one common kernel. The detector argument uses this property and cannot simply subtract the separate inequalities. |
| A missing probability makes the separation sum logarithmic. | One factor of the size probability cancels the Fourier overlap. The second factor comes after transferring the ray average and replacing the common ancestor by the shift-independent interval between the two indices. The resulting squared norms have a factor $1/d$ with $d$ dyadic. Using only one factor gives no summable bound. |
| Time blocks overlap across levels. | Select maximal dyadic time intervals separately for each density level on each ray. The weak maximal inequality bounds the sum of lengths by a constant times the times in an enlarged density range. The ranges overlap a bounded number of times. The constants require lower bounds on both the instantaneous share and the ray average. |
| The output selector is an arbitrary measurable subset, so Fourier multipliers could leak into it. | On scaled cells of length $1/d$, relax the input thresholds by fixed factors. Keep the retained detector itself. Analytic uniqueness is used on cells of fixed fractional coverage, with the enlarged square budget controlling the other cells. |
| The exceptional mass might be counted once per stage. | In the example the trials $E_j$ are disjoint. The periodic kernel bound is integrated on each $E_j$ before summing. The common exceptional mass in the transfer to $S_{j+1}$ is allowed a factor $m^2$. The bound $O(m^{-40})$ absorbs it. |
| Deleting near collisions biases the estimates for surviving copies. | The raw upper-tail and union-length bounds work for every subset of surviving leaves. The selection uses $N_C/T'$ as the copy probability, which cancels $1/N_C$ in the normalized tail test. No independence after deletion is required. |
| Sparse measurements might imply invisibility on the whole slab without a bandwidth condition. | Refocusing at the beginning of periods violates that implication for any prescribed divergent allowance on the squared bandwidth times the time displacement. The conclusion concerns extending those measurements. All-time observability of the example follows separately. |

## Attribution and scope of the search

The power inequality for a single binary split is a specialization of [Liu and Wang, Lemma 4.8](https://eccc.weizmann.ac.il/report/2024/157/revision/1/download/). The Shannon version appears in [Topsøe, Theorem 2](https://web.math.ku.dk/~topsoe/Ent.Bds.pdf). The tree proof includes the elementary binomial argument so that its weighting and equality cases can be checked directly. The analytic application adds ray averaging, Fourier overlap for the shifted grid, a monotone majorant, and a separate telescope for imposing its cutoff.

The comparison also considered [static thick sets on the line](https://doi.org/10.1016/j.jfa.2024.110695), [rough observation on fixed tori](https://arxiv.org/abs/2509.23965) and [upper wave envelope estimates](https://arxiv.org/abs/2511.04503v3). The required assertion is uniform over moving slice-thick sets on the line. The search did not establish precedence for the full application or a solution to the uniform question. No novelty claim rests on an absence of search results.

## Reproduction

Run `python3 check_ray_recurrence.py` with Python 3.10 or later. No external modules are needed. The included output comes from one deterministic run. Exact rational arithmetic covers the polynomial-weight telescope and grid probabilities. Power and Shannon comparisons and the detector fractions use floating point. Clock tests check the finite measure identities. The program does not attempt to generate the very large analytic arrays of Section 7.

Compile the source using `tectonic ray-recurrence.tex`. The proof is self-contained apart from the cited analytic inputs. Its main unresolved step would be to infer a positive measurement when the recurrence ratio diverges in packet mass and the short time extension argument cannot be applied.
