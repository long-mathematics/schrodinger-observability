# Moving detectors on the line

See the [working paper](../../papers/moving-line.pdf) and the [audit](../../audits/moving-line.md). The periodic trials are candidates for small observed fractions on the line by broad spatial truncation. They do not certify lower bounds.

## Certified periodic examples

[Persistent zeros and sine waves](sine.md) gives the small-coverage power for every fixed finite periodic input, and constructs moving detectors with certified upper bounds at three coverage fractions for any prescribed duration. To reproduce [the certificate](sine_certificate.txt) run with Python 3.10 or later, assertions enabled, and NumPy.

~~~sh
python3 sine_certificate.py
~~~

## Time spent in moving stripes

[The stripe calculation](stripes.md) tests how often a wave can place nearly all its energy near a single phase of some period in a prescribed octave. It gives a bound linear in the Fourier deficit, matching examples and a version controlled by the variation of the squared wavelength. The [test script](stripes.py) uses NumPy and compares against [this output](stripes.txt).

~~~sh
python3 stripes.py
~~~

[The all-frequency argument](all-stripes.md) removes the octave and variation assumptions at a cost of two logarithms. An entropy bound for plane vectors with nearly integral pairwise determinants gives a uniform lower bound when the unobserved region fits in a fixed number of sufficiently thin stripes per period. The period can change arbitrarily in time. Run [these checks](check_all_stripes.py) with NumPy and compare with [the output](check_all_stripes.out).

~~~sh
python3 check_all_stripes.py
~~~

## Moving Fourier measures

[Large coefficients](../../notes/transfer/detectors/coefficients.md) counts octaves above any fixed positive threshold. [Moving Fourier measures](../../notes/transfer/detectors/moving-measures.md) uses this to obtain an observation result for arbitrary line waves. Run [the diagnostics](check_coefficients.py) with NumPy and compare with [the output](check_coefficients.out). They test finite Weyl shifts, the entropy error budget, Gaussian moving-window identities, and steps in both directions of the sampling comparison.

~~~sh
python3 check_coefficients.py
~~~

[Cellwise frequencies](../../notes/transfer/detectors/cell-scales.md) localizes the observation comparison to independent spatial patterns. The [local coefficient count](../../notes/transfer/detectors/cell-coefficients.md) gives a double logarithmic bound in the frequency cutoff. Run [the localization checks](check_cell_scales.py) with NumPy and compare with [the output](check_cell_scales.out).

~~~sh
python3 check_cell_scales.py
~~~

## Arbitrary moving clusters

[The two-time bound](clusters.md) controls concentration on short intervals selected separately in each spatial cell, including time-dependent widths and spacings. Run [the checks](check_clusters.py) with standard Python and compare with [this output](check_clusters.out).

~~~sh
python3 check_clusters.py
~~~

## Earlier search

Run with Python 3, NumPy and SciPy, leaving assertions enabled.

```sh
python check.py
python attack.py > reproduced.txt
```

[check.py](check.py) compares the direct Fourier series and the Gaussian packet expansion at 600 parameter choices, checks both signs of time in a Gaussian example of the lens transform, and recomputes the table from [attack.txt](attack.txt). Its output is in [check.txt](check.txt).

[attack.py](attack.py) alternates between the least visible pixels in every time step and spatial unit cell, and a projected gradient step in the coefficients. The wave lives on a circle of length N over the time interval centered at zero of length T. With bN as the largest mode number, the grid uses 8b pixels per spatial unit and 32b² steps per time unit. The three starts use a truncated focus, a sparse pattern with phases at several periods, and 17 chirped blocks. Each projection balances eight consecutive groups of the active modes. This constraint deliberately probes spread-out configurations and can miss better trials.

The columns in [attack.txt](attack.txt) are

1. N, b, T
2. Start, coverage, best zero-based update index
3. Training fraction at midpoints
4. Integrated fraction using six Gauss–Legendre nodes in each variable per pixel and step
5. Absolute difference from the four-node rule
6. A sampled measure of time variation

For the last column, integrate the mask minus its coverage in space to form a periodic primitive. Subtract its forward unit average, computed by the trapezoid rule at pixel edges. For time lags of 1, 2, 4, 8, 16, 32 and 64 steps, take the maximum absolute increment over edges, sum in time and divide by the total step count and the square root of the lag in time units. Report the largest result. This uses a time average. It does not bound the continuous modulus in the paper.

Seeds are fixed. Floating-point ties and the order of partitioning may change the selected pixels between implementations. The quadrature comparison tests integration accuracy on the chosen trials. It does not control optimization error.
