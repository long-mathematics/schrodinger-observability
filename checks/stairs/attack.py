"""Finite phase and mask attack inspired by the branching construction."""
import numpy as np
from numpy.polynomial.legendre import leggauss


def run(depth):
    rng = np.random.default_rng(318+depth)
    j = k = np.zeros(1)
    for h in range(depth):
        v = (rng.random(2*len(j))-.5)*2**(depth-h)
        j = np.repeat(j, 2)-((3*h+1) % depth + .5)/depth*v
        k = np.repeat(k, 2)+v/2
    j, k = np.unique(np.rint(np.stack([j, k], axis=1)), axis=0).T
    dx = j[:, None]-j
    dk = k-k[:, None]
    gram = np.exp(-.25*(dx**2+dk**2)+.5j*dk*(j[:, None]+j))
    assert np.linalg.eigvalsh(gram)[0] > 0
    box = int(max(max(abs(j)), max(abs(j+2*k))))+15
    P, H = 16, 128

    def matrix(a, b):
        x = ((np.arange(2*box*P)+.5+.5*a)/P-box)[None, :, None]
        t = ((np.arange(H)+.5+.5*b)/H)[:, None, None]
        w = 1+2j*t
        wave = np.exp(1j*k*x-1j*k*k*t-(x-j-2*k*t)**2/(2*w))
        return (wave/(np.pi**.25*np.sqrt(w))).reshape(-1, len(k))

    V = matrix(0, 0)
    weights = 1/(P*H)
    assert abs(V.conj().T@V*weights-gram).max() < 1e-8

    def norm(z):
        return np.vdot(z, gram@z).real

    def trial(z, n):
        a = V@z
        power = (abs(a)**2).reshape(n, H//n, 2*box, P).sum(axis=1)
        m = np.zeros_like(power, dtype=bool)
        np.put_along_axis(m, np.argpartition(power, P//4-1, axis=-1)[:, :, :P//4],
                          True, axis=-1)
        mask = np.repeat(m, H//n, axis=0)
        assert np.all(mask.sum(-1)==P//4)
        val = (abs(a[mask.ravel()])**2).sum()*weights/norm(z)
        grad = V.T @ (a.conj()*mask.ravel())*weights
        direction = ((grad-val*(gram@z).conj())*z).imag
        return val, direction, mask

    best = []
    for n in (8, 32, 128):
        score = np.inf
        for z0 in (np.ones(len(k)), np.exp(1j*k*k*.5),
                   np.exp(2j*np.pi*rng.random(len(k)))):
            z = z0.copy()
            for step in range(21):
                val, direction, mask = trial(z, n)
                if val < score:
                    score, data = val, (z.copy(), mask)
                z = z*np.exp(.22j*direction/max(abs(direction).max(), 1e-12))
        best.append((n, score, *data))

    def evaluate(order):
        # All points outside the box are observed. Subtract missed mass
        # from exact full-line mass, integrating over the box only.
        nodes, wt = leggauss(order)
        ans = np.ones(len(best))
        for a, wa in zip(nodes, wt):
            for b, wb in zip(nodes, wt):
                B = matrix(a, b)
                for i, (_, _, z, m) in enumerate(best):
                    ans[i] -= (wa*wb/4*weights/norm(z) *
                               (abs((B@z)[~m.ravel()])**2).sum())
        return ans

    v, w = evaluate(3), evaluate(5)
    assert np.max(abs(v-w)) < 1e-5
    for (n, val, _, _), r, s in zip(best, v, w):
        print(depth, len(k), n, f"{val:.8f} {s:.8f} {abs(r-s):.3g}", flush=True)


if __name__ == "__main__":
    assert __debug__
    for depth in (4, 5):
        run(depth)
