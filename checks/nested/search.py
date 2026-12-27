"""Phase and moving-mask search for finite trees on a circle.

Run OPENBLAS_NUM_THREADS=1 python3 search.py. The models are finite stress
tests with binary branching. They are not discretizations of the limit
tree or numerical tests of a universal lower bound.
"""
from itertools import product
import numpy as np

N, T = 8, 0.5
tau = 2*np.pi
rng = np.random.default_rng(271226)


def family(depth, style):
    digits = np.array(list(product((-1, 1), repeat=depth)))
    steps = np.array([2, 7, 22, 67])[:depth]
    carriers = digits @ steps
    # Translate the slow envelope on each leaf so pairs of sibling centers
    # meet at prescribed times in their parent's translating frame.
    times = T*np.array([0.13, 0.73, 0.34, 0.91])[:depth]
    if style == "focus":
        times[:] = T/2
    centers = -2*(tau/N)*((digits*steps) @ times)
    modes = (carriers[:, None] + np.arange(-1, 2)).ravel()
    shape = np.exp(-1j*(tau/N)*centers[:, None]*np.arange(-1, 2))
    shape *= [1., 2., 1.]
    shape /= np.linalg.norm(shape)
    assert np.unique(modes).size == modes.size
    return modes, shape, carriers


def least(values, denominator):
    blocks = values.reshape(len(values), N, -1)
    assert blocks.shape[-1] % denominator == 0
    m = blocks.shape[-1]//denominator
    threshold = np.partition(blocks, m-1, axis=-1)[:, :, m-1, None]
    small = blocks < threshold
    equal = blocks == threshold
    mask = small | (equal & (equal.cumsum(-1) <= (m-small.sum(-1, keepdims=True))))
    assert np.all(mask.sum(-1) == m)
    return mask.reshape(values.shape)


def optimize(k, shape, z, nt, nx, den, iterations):
    t = T*(np.arange(nt)+0.5)/nt
    phase = np.exp(-1j*np.outer(t, (k*tau/N)**2) + 1j*np.pi*k/nx)
    assert nx > 2*np.ptp(k)
    data = np.zeros((nt, nx), complex)
    best = 1., z
    for _ in range(iterations):
        c = (shape*z[:, None]).ravel()
        data[:, k] = c*phase
        wave = np.fft.ifft(data, axis=1, norm="forward")
        mask = least(abs(wave)**2, den)
        score = (abs(wave)**2 * mask).mean()
        if score < best[0]:
            best = score, z.copy()
        back = np.fft.fft(wave*mask, axis=1, norm="forward")[:, k]
        grad = (back*phase.conj()).mean(0).reshape(shape.shape)
        v = z - len(z)*(shape.conj()*grad).sum(1)
        z = v/np.maximum(abs(v), 1e-15)
    return best


def integrate(k, c, nt, nx, den):
    # Integrate every space-time rectangle analytically before selecting.
    # Sum ordered pairs by spatial difference. No sampling of a minimum.
    gaps = (k[:, None]-k).ravel()
    e = (k*tau/N)**2
    omega = (e[:, None]-e).ravel()
    coeff = np.outer(c, c.conj()).ravel()
    coeff *= np.sinc(gaps/nx)*np.exp(1j*np.pi*gaps/nx)
    coeff *= np.sinc(omega*T/(nt*tau))
    times = T*(np.arange(nt)+0.5)/nt
    assert nx > 2*np.ptp(k)
    indices = np.argsort(gaps)
    unique, offsets = np.unique(gaps[indices], return_index=True)
    total = 0
    for t in np.array_split(times, max(1, nt//128)):
        fv = np.zeros((len(t), nx), complex)
        v = np.exp(-1j*np.outer(t, omega[indices]))*coeff[indices]
        fv[:, unique] = np.add.reduceat(v, offsets, axis=1)
        values = np.fft.ifft(fv, axis=1, norm="forward")
        assert np.max(abs(values.imag)) < 1e-10 and values.real.min() > -1e-10
        assert np.max(abs(values.real.mean(1)-1)) < 1e-10
        total += values.real[least(values.real, den)].sum()
    return total/(nt*nx)


def run():
    print("# depth coverage model nt nx midpoint held refined2 refined4")
    for depth in range(1, 5):
        for den in [2, 4]:
            for style in ["stagger", "focus"]:
                k, shape, centers = family(depth, style)
                nx, nt = [(96, 96), (128, 128), (256, 384), (512, 1536)][depth-1]
                starts = [np.ones(len(shape), complex),
                          np.exp(1j*T/2*(centers*tau/N)**2),
                          np.exp(1j*tau*rng.random(len(shape)))]
                mid, z = min((optimize(k, shape, z, nt, nx, den, 16)
                              for z in starts), key=lambda a: a[0])
                c = (shape*z[:, None]).ravel()
                np.testing.assert_allclose(np.linalg.norm(c), 1.)
                a = integrate(k, c, nt, nx, den)
                b = integrate(k, c, 2*nt, 2*nx, den)
                d = integrate(k, c, 4*nt, 4*nx, den)
                assert -1e-10 < d <= b+1e-10 <= a+2e-10 <= 1/den+1e-9
                print(depth, "1/"+str(den), style, nt, nx,
                      f"{mid:.10f} {a:.10f} {b:.10f} {d:.10f}", flush=True)


if __name__ == "__main__":
    run()
