"""Alternating search. Each returned Rayleigh quotient is a numerical upper estimate only."""
import numpy as np
from scipy.linalg import eigh
from itertools import product
from pathlib import Path

def search(N, starts=10, T=.5):
    L=N*N
    m=np.array(list(product(range(-L,L+1),repeat=2)))
    gap=m[None,:,:]-m[:,None,:]
    E=(m*m).sum(1)*(2*np.pi/N)**2
    diff=E[None,:]-E[:,None]
    # Centering the time interval unitarily conjugates the matrix.
    kernel=(T/L**2)*np.sinc(T*diff/(2*np.pi))*np.prod(np.sinc(gap/L),axis=2)*np.exp(1j*np.pi*gap.sum(2)/L)
    ix=(gap[:,:,0]%L)*L+gap[:,:,1]%L
    def matrix(a):
        return kernel*(np.fft.ifft2(a)*L**2).ravel()[ix]
    def costs(v):
        z=(v.conj()[:,None]*v[None,:]*kernel).ravel()
        b=np.bincount(ix.ravel(),z.real)+1j*np.bincount(ix.ravel(),z.imag)
        c=np.fft.ifft2(b.reshape(L,L))*L**2
        assert abs(c.sum()-T)<1e-10 and c.real.min()>-1e-12
        return c.real
    def bottom(c):
        blocks=c.reshape(N,N,N,N).transpose(0,2,1,3).reshape(L,L)
        a=blocks.argsort(axis=1).argsort(axis=1)<(L+1)//2
        return a.reshape(N,N,N,N).transpose(0,2,1,3).reshape(L,L)
    rng=np.random.default_rng(7124+N)
    best=T
    for j in range(starts):
        a=bottom(rng.random((L,L)) if j else np.tile(np.arange(L),(L,1)))
        prev=T
        for step in range(30):
            M=matrix(a)
            w,v=eigh(M,subset_by_index=[0,0],overwrite_a=True)
            val=float(w[0])
            c=costs(v[:,0])
            assert abs(c[a].sum()-val)<1e-10 and val<=prev+1e-10
            if val<best:
                best=val
                witness=a.copy()
            nxt=bottom(c)
            if np.array_equal(nxt,a):break
            a,prev=nxt,val
        print(N,j,step,val,flush=True)
    # Reassemble using direct sums over pixel centers, with time in [0,T].
    indices=np.arange(-2*L,2*L+1)
    B=np.exp(2j*np.pi*indices[:,None]*(np.arange(L)+.5)/L)*np.sinc(indices[:,None]/L)/L
    C=B@witness.astype(float)@B.T
    M=C[gap[:,:,0]+2*L,gap[:,:,1]+2*L]*T*np.exp(-.5j*T*diff)*np.sinc(T*diff/(2*np.pi))
    w,v=eigh(M,subset_by_index=[0,0])
    assert abs(w[0]-best)<1e-10 and np.linalg.norm(M@v-v*w)<1e-10
    print('best',N,best,best/T,flush=True)
    np.savetxt(Path(__file__).with_name(f'mask-{N}.txt'),witness,fmt='%d',delimiter='')
if __name__=='__main__':
    for N in (2,3,4): search(N)
