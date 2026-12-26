# Finite checks for observation at changing scales

[Working paper](../../papers/stairs.pdf) · [Proof audit](../../audits/stairs.md)

Run with Python 3 and NumPy, with assertions enabled. The saved outputs are [check.txt](check.txt) and [attack.txt](attack.txt).

```sh
python check.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python attack.py
```

[check.py](check.py) tests the reciprocal inequality in the branching proof using exact fractions. It checks the positive tree expansion against the matrix of least common ancestor coefficients, the telescoping comparison budget, and the frequency shear bound for randomly shifted parabola differences. The finite algebra check uses a piecewise linear tree cutoff. The analytic proof needs a smooth cutoff.

## Searching for an escaping wave

[attack.py](attack.py) generates two small binary trees with changing directions, rounds their leaves in position and velocity and removes duplicates. Each retained pair contributes a modulated translated Gaussian. The finite arrays approximate the branching idea. They differ from the asymptotic construction in the paper, which uses many children per node, larger separation, a prescribed direction schedule and compact Fourier support.

On the unit time interval a mask gets 8, 32 or 128 equal holds. Every hold independently covers four of the 16 pixels in each unit cell inside a finite box. The mask covers everything outside the box. The simulation uses the arbitrary changing patterns on the holds, without the travel ramps of the universal staircase. These masks themselves are admissible under the lattice convention.

At each update choose the pixels of lowest integrated intensity in each cell for the current phases, then descend in the phases of the entire wave with modulus fixed. The gradient accounts for nonorthogonality via the exact full-line Gram matrix. Three starts use equal phases, a quadratic phase and random phases. Each start evaluates 21 phase vectors. Training uses 128 time samples and the spatial pixel midpoints. For the selected trial recompute the missed fraction by tensor Gauss–Legendre quadrature at orders three and five, then subtract it from one.

| Packets | 8 holds | 32 holds | 128 holds |
| ---: | ---: | ---: | ---: |
| 9 | 0.110908 | 0.105523 | 0.099089 |
| 21 | 0.078783 | 0.071732 | 0.065543 |

[attack.txt](attack.txt) gives tree depth, packet count, hold count, midpoint score, five-node quadrature fraction and absolute difference between the two quadrature rules. The largest difference was below two billionths. Agreement gives no certified error bound. More holds permit finer adaptation to the same wave, and the two trees also have different geometries. These six trial values cannot establish asymptotic decay or a positive lower bound.
