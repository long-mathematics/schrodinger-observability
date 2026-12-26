"""Independent reconstruction. No imports from optimizer, no FFT or sinc kernel."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from pathlib import Path

def check(file):
    with np.load(file) as f:
        m,v,a=[f[q] for q in ('m','v','a')]
        n,t,p,b,e,eta,best=[f[q].item() for q in ('N','T','P','b','e','eta','best')]
    L=n*p
    assert a.dtype==bool and a.shape==(L,L) and t*t==n
    assert (a.reshape(n,p,n,p).sum((1,3))==eta*p*p).all()
    assert abs(np.vdot(v,v)-1)<1.e-11 and len(set(map(tuple,m)))==len(m)
    energy=np.sum(m*m,axis=1)
    assert np.max(abs(energy-e))<=b and 4*np.pi**2*b*t/n**2 <=1/np.log2(t)
    def integrals(g):
        # Exact antiderivative in each pixel, implemented in double precision.
        d=2j*np.pi*g[:,None]
        return np.exp((d/L)*np.arange(L))*np.expm1(d/L)/np.where(g[:,None]==0,1,d)+(d==0)/L
    dx,ix=np.unique(np.subtract.outer(-m[:,0],-m[:,0]),return_inverse=True)
    dy,iy=np.unique(np.subtract.outer(-m[:,1],-m[:,1]),return_inverse=True)
    A=integrals(dx)@a
    B=integrals(dy)
    C=np.empty(len(m)**2,complex)
    for start in range(0,len(C),128):
        j=slice(start,start+128)
        C[j]=np.einsum('ij,ij->i',A[ix.ravel()[j]],B[iy.ravel()[j]])
    u,w=leggauss(12)
    phases=np.exp((-2j*np.pi**2*t/n**2)*np.outer(u,energy-e))
    gram=C.reshape(len(m),-1)*((phases.conj().T*w)@phases/2)
    err=np.linalg.norm(gram@v-v*best)
    assert err<1.e-10 and abs(np.linalg.eigvalsh(gram)[0]-best)<1.e-10
    print(file,best,err,flush=True)

# Exact examples of repeated long chords. Units of 2 pi, N=s^4, T=s^2.
for s in (4,8,16,32,64,128):
    N=s**4
    d=s
    # Multiply coordinates by 2N. This allows a half-grid twist.
    R=N*N*d*d+1
    for j in range(s//4+1):
        assert 0<= (R-2)**2+(2*N*d+2*j)**2-R*R <=4*N*N//(s*s)
        assert 4*j*j <=4*N*N//(s*s)
    print('N',N,'repetition count at least',s//4+1)
files=sorted(Path('.').glob('axial*.npz'))+sorted(Path('.').glob('crowded*.npz'))
assert len(files)==24
for f in files:check(f)
