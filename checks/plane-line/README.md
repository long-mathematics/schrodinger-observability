# Verification of the plane–line reduction and the frequency estimates

Run the following from the repository root with Python 3.10 or later, assertions enabled, and NumPy installed. The tests need no network connection. The moving mask and tile calculations run two grids and take longer than the algebra checks.

~~~sh
python3 checks/plane-line/check_transfer.py
python3 checks/plane-line/check_beats.py
python3 checks/plane-line/check_tiles.py
python3 checks/plane-line/check_ray_recurrence.py
python3 checks/plane-line/check_sparse_bands.py
python3 checks/plane-line/check_selected_rays.py
python3 checks/plane-line/check_marked_bands.py
python3 checks/plane-line/check_squeeze.py
python3 checks/plane-line/check_laplace.py
python3 checks/plane-line/check_theta_line.py
python3 checks/plane-line/check_theta_sums.py
python3 checks/plane-line/check_theta_rank.py
python3 checks/plane-line/check_window_entropy.py
python3 checks/plane-line/check_magnetic.py
python3 checks/plane-line/check_landau.py
python3 checks/plane-line/check_angular_prefix.py
python3 checks/plane-line/check_projected_shells.py
python3 checks/plane-line/check_fast_clocks.py
~~~

| Script | Reference output | What it checks |
| --- | --- | --- |
| [Transfer](check_transfer.py) | [Exact results](check_transfer.out) | Circle dispersion, cutoff symbols, potential inequalities, ordered chords, lattice offsets and nested grids |
| [Repeated differences](check_beats.py) | [Two grids](check_beats.out) | Lowest quarter of intensity on each spatial cell at each time, with common phases across cells, and maxima over repeated differences |
| [Exact circle](check_tiles.py) | [Two grids](check_tiles.out) | Lowest quarter on each space-time tile versus the cost for a static transverse detector after time integration |
| [Ray recurrence](check_ray_recurrence.py) | [Tests](ray-tests.txt) | Weighted telescopes, grid probabilities and sampling clocks |
| [Sparse bands](check_sparse_bands.py) | [Tests](sparse-tests.txt) | Finite band separation, refocusing, overlap and sampling diagnostics |
| [Selected rays](check_selected_rays.py) | [Exact results](check_selected_rays.out) | Mixed tree form, unbalanced choices, ordered-interval sum and offset projection for [the ray estimate](../../notes/transfer/levels/selected-rays.md) |
| [Moving bands](check_marked_bands.py) | [Exact results](check_marked_bands.out) | Nested marks, exterior terms, charges, selection and shift counts for [the maximal test](../../notes/transfer/levels/marked-bands.md) |
| [Exponential windows](check_laplace.py) | [Results](check_laplace.out) | Critical window, packet equations, logarithmic identity, flux and weighted determinant in [the Laplace calculation](../../notes/transfer/levels/laplace.md) |
| [Gaussian packet widths](check_squeeze.py) | [Results](check_squeeze.out) | Quadratic forms, Gaussian convolution, conditional variances and scale derivatives for [the packet identity](../../notes/transfer/levels/squeeze.md) |
| [Gaussian packet sums](check_theta_line.py) | [Results](check_theta_line.out) | Transformations, lattice invariants, phase systems, zero factors and quadratures for [line waves](../../notes/transfer/levels/theta-line.md) and [the entropy obstruction](../../notes/transfer/levels/theta-tail.md) |
| [Coherent sums](check_theta_sums.py) | [Results](check_theta_sums.out) | Lattice action, polynomial differences, pivot weights and near cancellation in [the coherent extension](../../notes/transfer/levels/theta-sums.md) |
| [Fixed lattice dimension](check_theta_rank.py) | [Results](check_theta_rank.out) | Symplectic transformations, quotient volumes, Gaussian ratios and phases in [the fixed-dimensional estimate](../../notes/transfer/levels/theta-rank.md) |
| [Window entropy](check_window_entropy.py) | [Results](check_window_entropy.out) | Widths, rotations, test densities and broadening for [the entropy bounds](../../notes/transfer/levels/window-entropy.md) and [the lower examples](../../notes/transfer/levels/window-sharpness.md) |
| [Hermite windows](check_landau.py) | [Exact results](check_landau.out) | Two-copy coefficients and radial moments for [the uniform window bound](../../notes/transfer/levels/landau.md) |
| [Angular prefixes](check_angular_prefix.py) | [Results](check_angular_prefix.out) | Squeezed windows, Poisson kernels and the transition example in [the initial angular orders](../../notes/transfer/levels/angular-prefix.md) |
| [Projected shells](check_projected_shells.py) | [Results](check_projected_shells.out) | Annulus geometry, Jacobians, Hermite eigenvalues and projections for [the band estimate](../../notes/transfer/levels/projected-shells.md) |
| [Magnetic line integral](check_magnetic.py) | [Results](check_magnetic.out) | Hilbert sign, derivative, Hermite projections and Gaussian norm in [the oscillator test](../../notes/transfer/levels/magnetic.md) |
| [Fast clocks](check_fast_clocks.py) | [Exact results](check_fast_clocks.out) | Shifted grids, variance telescope and the square-step obstruction in [the clock argument](../../notes/transfer/partitions/fast-clocks.md) |

The [transfer notes](../../notes/transfer/) have six additional scripts. To compare them to their included reference outputs, use Bash with the standard Python library and the diff utility.

~~~bash
set -euo pipefail
cd notes/transfer
for f in levels/check_reciprocal binary/check branching/verify partitions/verify progressions/verify
do
    python3 "$f.py" | diff -u "$f.out" -
done
python3 progressions/verify_extension.py | diff -u progressions/extension.out -
~~~

Last-place differences in floating-point output can depend on the machine. The checks certify only the stated finite instances. In particular the minimum values from the grids have no implication about the infimum as the number of frequencies and the duration increase.

The [plane–line source archive](../../papers/plane-line.zip) includes the paper, its [audit](../../audits/plane-line-audit.pdf), the checks and build instructions. The [ray](../../papers/ray-recurrence.zip) and [sparse-band](../../papers/sparse-bands.zip) source archives include their own checks and audits. From the repository root run `(cd papers && sha256sum -c SHA256SUMS)` to check the manuscript files.
