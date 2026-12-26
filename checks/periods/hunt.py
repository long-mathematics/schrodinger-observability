"""Square-period search with T=sqrt(N), growing physical frequency and shrinking energy half-width."""
import numpy as np
from scipy.fft import ifft2
from scipy.linalg import eigh
from bands import weights,cells,power
import sys
def pick(N,b,kind):
    # integer central radius about N sqrt(sqrt(N)), or close to rational direction
    k=int(N*np.sqrt(np.sqrt(N)))
    y=np.arange(-k*2,k*2+1)
    if kind=='crowded':
        s=np.bincount((y[:,None]**2+y[None,:]**2).ravel())
        e=k*k+np.convolve(s,np.ones(2*b+1),'same')[k*k:k*k+2*k+1].argmax()
    else:e=k*k
    j=np.arange(-int(np.sqrt(e+b)),int(np.sqrt(e+b))+1)
    v,w=np.where(abs(j[:,None]**2+j[None,:]**2-e)<=b)
    return np.array([j[v],j[w]]).T,e

def run(N,kind):
    T=np.sqrt(N)
    eps=1/np.log2(T)
    b=int(eps*N*N/(4*np.pi**2*T))
    m,e=pick(N,b,kind)
    P=4*int(np.ceil(np.sqrt(T)))
    L=N*P
    idx,K=weights(m,N,P,T)
    rng=np.random.default_rng(24016+N)
    print('start',N,kind,T,b,e,P,len(m),np.unique((m*m).sum(1)).size,flush=True)
    for eta in (.5,.9375,.25):
        best=1.
        for start in range(3):
            v=rng.normal(size=len(m))+1j*rng.normal(size=len(m))
            if start==1:v=np.exp(-1j*np.pi*m.sum(1)/N)
            if start==2:
                v=np.sign(m[:,0]*m[:,1])+1e-2*v
            v/=np.linalg.norm(v)
            last=2
            for step in range(10):
                c=power(v,K,idx,L)
                a=cells(c,N,P,round(eta*P*P))
                M=ifft2(a).ravel()[idx]*K
                val,V=eigh(M,subset_by_index=(0,0))
                assert val[0]<last+1.e-9
                v=V[:,0]
                if last-val[0]<1.e-8: break
                last=val[0]
            if val[0]<best:best=val[0]; win=v,a,start
        v,a,start=win
        assert np.all(a.reshape(N,P,N,P).sum((1,3))==eta*P*P)
        assert abs(power(v,K,idx,L)[a].sum()-best)<1.e-10
        # diagnostic of persistence on a single exact energy and on residue classes
        mass=abs(v)**2
        share=np.bincount((m*m).sum(1)-e+b,weights=mass).max()
        r=N//2
        small=np.bincount((m[:,0]%r)*r+m[:,1]%r,weights=mass).max()
        np.savez_compressed(f'{kind}{N}_{eta}.npz',m=m,v=v,a=a,N=N,T=T,P=P,b=b,e=e,eta=eta,best=best)
        print(kind,N,eta,start,best,share,small,flush=True)
if __name__=='__main__':run(int(sys.argv[1]),sys.argv[2])
