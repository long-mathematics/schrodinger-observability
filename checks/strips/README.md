# Testing overlapping strips

[Paper](../../papers/strips.pdf) · [Audit](../../audits/strips.md)

Run from this directory with assertions enabled. The integer tests need only Python. The search uses NumPy and SciPy, tested with 2.3.5 and 1.17.0 respectively.

~~~sh
python geometry.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python probe.py
~~~

[Geometry log](geometry.txt) checks 18 finite sumsets with integer arithmetic, including grid rounding, shell widths, both strip constraints, carrier separation, distinct translated points and repeated chords. It also checks the winding basis and dot products. The cases include very large integers, so converting the coordinates to floating point before cancellation would lose precision.

[Moving-mask log](moving.txt) gives period, bandwidth, duration, fraction covered, winning start, midpoint training score, integrated balanced fraction, minimum for the frozen mask without balance, eigenvector residual, and absolute difference between the two evaluations of the balanced fraction. The primary integration uses sinc factors. The separate calculation uses six-point Gauss–Legendre quadrature in both coordinates. Only the balanced fraction appears in the paper.

The balance constraint forces equal squared mass in each Fourier residue class modulo half the period. It rules out a single period-two class and could also exclude a genuine counterexample. The period, time and bandwidth change together. The trials do not certify a limiting value or a uniform lower bound.
