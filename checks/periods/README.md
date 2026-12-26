# Growing-period experiments

[Paper](../../papers/periods.pdf) · [Audit](../../audits/periods.md) · [Search output](results.txt) · [Independent calculation](checks.txt)

The searches alternate between a detector and a unit wave. At each step the detector chooses the least intense pixels separately in every unit square. The wave then minimizes the observed fraction for that fixed detector within a finite band.

## Reproduce

Run from this directory with assertions on. Tested with Python, NumPy 2.3.5 and SciPy 1.17.0. The largest cases use 4096 by 4096 pixels. Run them one at a time to limit memory. The search writes or replaces local NPZ files. The repository includes the logs and code to regenerate those arrays. Nearly degenerate eigenvectors and ties can affect local search outcomes across platforms.

~~~sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python certify.py
python cover.py
for n in 16 64 144 256; do
  python hunt.py "$n" axial
  python hunt.py "$n" crowded
done
python recheck.py
~~~

## Interpret the files

* For each case the start line of results.txt gives period, choice of center, time, integer half-width, central integer squared radius, pixels per unit edge, number of modes and number of distinct energies. The next three lines give case, period, coverage, winning start, normalized observed fraction, maximum share on one energy, and maximum share of a residue class modulo half the period. The time interval is centered at zero.
* The independent calculation in recheck.py uses exponential antiderivatives for the pixels and Gauss–Legendre quadrature for time. It checks every saved bottom eigenpair and every cell. The lines in checks.txt give example multiplicities, then filename, fraction, and eigenvector residual. The last two lines come from cover.py, which checks transverse rounding and window coefficients on a twisted cover.
* The integer calculation in certify.py is separate from the floating-point searches. The columns in [certificate.txt](certificate.txt) give sign choice, coverage numerator over 16, last selected score, number of equal-score pixels selected at that score, total integer score, and enclosing endpoints in units of $10^{-12}$. The first four alternating rows and last positive row are used in the manuscript.

The certificate gives upper bounds for explicit patterns. The local searches do not certify optimality or a limiting trend.
