"""Finite checks for radial observation and the uniform Bessel-order argument.

Run with Python 3.10+, NumPy and SciPy, without -O. These examples test
the algebra and scalings. They do not establish any uniform estimate.
"""
from math import pi
import numpy as np
from numpy.testing import assert_allclose as close
from scipy.integrate import solve_ivp
from scipy.special import jv, roots_legendre

rng = np.random.default_rng(182117)


def quadrature(n, left, right):
    x, w = roots_legendre(n)
    return left + (right-left)*(1+x)/2, (right-left)*w/2


def shell_traces():
    """Test the radial Hilbert-Schmidt bound using both integral and endpoint forms."""
    t, dt = quadrature(240, 0., 1.)
    largest, count = 0., 0
    for R, W, L in [(4., 2., .9), (23., 4., 1.3), (85., 3., 1.7)]:
        lo, hi = np.sqrt([R*R-W, R*R+W])
        rho, drho = quadrature(14, lo, hi)
        r, dr = L*t*t, 2*L*t*dt  # Remove the small-argument fractional powers.
        z = np.outer(r, rho)
        # Use the relaxed Landau inequality |J_nu(z)| <= z^(-1/3).
        bound = 9/16 * L**(4/3) * (hi**(4/3)-lo**(4/3))
        assert bound <= .75*L**(4/3)*W*lo**(-2/3) + 1e-12
        for nu in (0., .25, .5, 1., 7.25, 30., 128., 240.):
            j = jv(nu, z)
            assert np.all(z**(1/3)*abs(j) <= 1.)
            matrix = np.sqrt(z*np.outer(dr, drho))*j
            trace = np.sum(matrix**2)
            # The Lommel integral evaluates the spatial integral exactly.
            end = L*rho
            exact = (L**2/2)*(drho*rho)@(
                jv(nu, end)**2-jv(nu-1, end)*jv(nu+1, end))
            close(trace, exact, rtol=2e-10, atol=1e-14)
            top = np.linalg.eigvalsh(matrix.T@matrix)[-1]
            assert top <= trace+1e-14 and trace <= bound+1e-14
            largest = max(largest, trace/bound)
            count += 1
    print(count, "Bessel shell traces passed, largest trace/bound", round(largest, 6))


def weak_energy():
    """Test the forced energy derivative and the two weak identities across a turning point."""
    x, weight = quadrature(256, -1., 1.)
    phi = (1-x*x)**2
    dphi, ddphi = 4*x*(x*x-1), 12*x*x-4
    omega = np.array([-4.1, -2., .5, 1.7, 3.2])
    coeff = rng.normal(size=5)+1j*rng.normal(size=5)
    coeff /= np.linalg.norm(coeff)
    for h in (.22, .10, .055):
        # B is positive on the right and negative on the left.
        def B(y):
            return 1-9/(3+y)**2

        def wave(y, order):
            return np.exp(1j*np.outer(y, omega/h))@(coeff*(1j*omega/h)**order)

        def energy(y):
            return abs(h*wave(y, 1))**2 + B(y)*abs(wave(y, 0))**2

        u, du = wave(x, 0), wave(x, 1)
        force = wave(x, 2)+B(x)*u/h**2
        rhs = 18/(3+x)**3*abs(u)**2+2*h*h*(force*du.conj()).real
        step = h*1e-4
        diff = (8*(energy(x+step)-energy(x-step))
                -energy(x+2*step)+energy(x-2*step))/(12*step)
        close(diff, rhs, rtol=2e-8, atol=2e-7)
        close(weight@(dphi*energy(x)+phi*rhs), 0., atol=3e-11)
        lhs = weight@(phi*(abs(h*du)**2-B(x)*abs(u)**2))
        target = h*h*(weight@(.5*ddphi*abs(u)**2-phi*(force*u.conj()).real))
        close(lhs, target, atol=3e-11)
    print("768 energy derivatives and six integrated identities passed")


def liouville():
    """Solve the radial equation in x and check Duhamel independently in phase."""
    def B(x):
        return 1-3/(2+x)**2

    def primitive(r):
        return np.sqrt(r*r-3)-np.sqrt(3)*np.arccos(np.sqrt(3)/r)

    def phase(x):
        return primitive(2+x)-primitive(2.)

    def force(x):
        return np.exp(2j*x)+.3*x*x

    u0, du0 = .8+.2j, -.3+.1j
    w0 = B(0)**.25*u0
    ws0 = B(0)**(-.25)*du0 + .25*B(0)**(-1.25)*(6/8)*u0
    for h in (.15, .06, .025):
        def ode(x, u):
            return np.array([u[1], force(x)-B(x)*u[0]/h**2])
        sol = solve_ivp(ode, (0., 2.), [u0, du0], method="DOP853",
                        dense_output=True, rtol=2e-12, atol=2e-14)
        assert sol.success
        for end in (.3, .8, 1.4, 2.):
            x, dx = quadrature(180, 0., end)
            b, db, ddb = B(x), 6/(2+x)**3, -18/(2+x)**4
            w = b**.25*sol.sol(x)[0]
            H = b**(-.75)*force(x)+(.25*ddb/b**2-5/16*db**2/b**3)*w
            s = phase(end)
            hom = w0*np.cos(s/h)+h*ws0*np.sin(s/h)
            correction = h*(dx@(np.sin((s-phase(x))/h)*H*np.sqrt(b)))
            observed = B(end)**.25*sol.sol(end)[0]
            close(observed, hom+correction, atol=2e-10, rtol=0)
            assert abs(observed-hom) <= h*(dx@(abs(H)*np.sqrt(b)))+2e-10
    print("12 forced Liouville transforms and remainder bounds passed")

    # Two vector-valued branches, including complete destructive interference.
    n = 2**15
    x = 2*(np.arange(n)+.5)/n
    s, c = phase(x), np.sqrt(B(0))
    for h in (.15, .06, .025):
        for b in ([1., 0.], [1j, .01], [.5+.1j, .45j]):
            a, b = np.array([1., 0.]), np.array(b)
            D = np.vdot(a, a).real + np.vdot(b, b).real
            z = np.exp(1j*s[:, None]/h)
            density = np.sum(abs(z*a+z.conj()*b)**2, axis=1)/D
            theta = 2*s/h + np.angle(np.vdot(b, a))
            assert np.all(density >= 1-abs(np.cos(theta))-1e-13)
            for eps in (.03, .1, .25):
                bad = (density < 1-np.cos(eps)).mean()*2
                # Each phase strip has length <= h eps / c in x.
                strips = 2*phase(2.)/(pi*h)+2
                assert bad <= strips*(h*eps/c+2/n)
            # The least visible quarter of the grid still contains good points.
            worst = np.partition(density, n//4)[:n//4]
            assert worst.mean() >= .5*(1-np.cos(.03))
    print("27 phase sublevel tests and nine adversarial quarter-mask checks passed")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    shell_traces()
    weak_energy()
    liouville()
