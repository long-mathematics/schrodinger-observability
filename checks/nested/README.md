# Tests for nested observation

Run from the repository root with Python 3, NumPy and assertions enabled.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 checks/nested/check.py
OPENBLAS_NUM_THREADS=1 python3 checks/nested/search.py
~~~

The first command checks 1,000 daughter-density comparisons, 220 tree and charging tests, 20,000 frequency support calculations, 3,042 projection inequalities and 4,505 clock spacings. It compares the rectangle integration against direct tensor Gauss–Legendre quadrature on a separate two-level example. It also checks the grid sizes and monotonicity in [the trial log](trials.txt). The second command regenerates the log on standard output. The final digits can vary with floating point libraries and tie resolution.

## An adversary choosing phases and detector pixels

The period is 8, duration $1/2$ and the spatial cells have length one. Depth $d$ gives $2^d$ leaves with carrier indices given by all signed sums of the first $d$ entries of $(2,7,22,67)$. Each leaf uses the three adjacent Fourier modes with coefficients proportional to $(1,2,1)$ translated in space and multiplied by a common phase. The templates prescribe either a common focus or different encounter times for the different generations.

There are three initial phase choices per row, with 16 steps each. A step selects the least intense pixels in every cell at each sampled time and then changes the phases using the adjoint of masked propagation. The best midpoint state is held fixed in the final evaluation. For each new grid, integrate the intensity over each rectangle by multiplying every ordered pair by the two exact sinc factors and its midpoint phase. Choose the least expensive rectangles separately in every cell and time interval. Each resulting mask is held still on each time interval.

| Depth | Best refined half coverage | Best refined quarter coverage |
|---:|---:|---:|
| 1 | 0.203682 | 0.039894 |
| 2 | 0.209344 | 0.061875 |
| 3 | 0.178204 | 0.045496 |
| 4 | 0.166745 | 0.039285 |

The figures are observed energy divided by total time-integrated energy. The last column of the log uses four times as many intervals in **each** coordinate as the optimization grid. For the fourth depth at half coverage the common-focus trial gives about 0.19569 on the original held grid and 0.16675 on this finer grid. The midpoint score alone understates the cost on the original grid.

These are feasible trials in floating point. They give no certified lower bound. The finite binary trees have modest frequency gaps and one fixed period. They do not approximate the enormous random trees in [the theorem](../../papers/nested.pdf) or test the growing-period limit. The proof and the numerical search concern different families.

