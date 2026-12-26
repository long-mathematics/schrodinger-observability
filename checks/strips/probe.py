"""Time-dependent pixel detectors on the line. Midpoint training, exact integral check."""
import numpy as np
from scipy.fft import fft,ifft
from scipy.linalg import eigh
import sys
def action(V,z,H,P,N,f):
    # observation operator, evaluated at space-time midpoints for training only
    a=V*z[None,:]
    val=ifft(a,n=N*P,axis=1)*(N*P)
    c=(np.abs(val)**2).reshape(H,N,P)
    ind=np.argpartition(c,int(P*f)-1,axis=2)[:,:,:int(P*f)]
    mask=np.zeros_like(c,dtype=bool)
    np.put_along_axis(mask,ind,True,axis=2)
    mask=mask.reshape(H,-1)
    value=(abs(val)**2*mask).mean()
    g=np.mean(V.conj()*fft(mask*val,axis=1)[:,:len(z)],axis=0)/(N*P)
    return value,g,mask
def check(z,mask,N,T,m):
    H,L=mask.shape
    d=(2*np.pi*m/N)**2
    fm=ifft(mask.astype(float),axis=1)
    # Compute time integral in blocks exactly, using the interval sinc factors.
    t=T*((np.arange(H)+.5)/H-.5)
    C=np.zeros((len(m),len(m)),complex)
    for r in range(len(m)):
        j=np.arange(len(m)-r)
        gap=d[j+r]-d[j]
        s=(fm[:,r]@np.exp(-1j*t[:,None]*gap[None,:]))/H
        C[j,j+r]=s*np.sinc(gap*T/(2*np.pi*H))*np.sinc(r/L)*np.exp(1j*np.pi*r/L)
    C=C+np.triu(C,1).conj().T
    w,v=eigh(C,subset_by_index=(0,0))
    return np.vdot(z,C@z).real,w[0],v[:,0],np.linalg.norm(C@v[:,0]-w[0]*v[:,0])
def run(N,B,T):
    H=32*B**2*T
    P=8*B
    m=np.arange(-B*N,B*N+1)
    t=T*((np.arange(H)+.5)/H-.5)
    V=np.exp(1j*(np.pi*m/(N*P)-t[:,None]*(2*np.pi*m/N)**2))
    rng=np.random.default_rng(1405+N)
    shift=N//2
    def balance(z):
        r=np.bincount(m%shift,weights=abs(z)**2)
        return z/np.sqrt(shift*r[m%shift])
    for f in (.5,.25):
        best=1.
        for j in range(3):
            z=rng.normal(size=len(m))+1j*rng.normal(size=len(m))
            if j==1: z=np.exp(1j*np.pi*m**2/(N*B*3))
            if j==2:
                for part in np.array_split(np.arange(len(m)),8):
                    w=m[part]/N
                    z[part]=np.exp(1j*(4*np.pi**2*w*w*rng.uniform(-.5,.5)-2*np.pi*w*rng.uniform(-N/2,N/2)))
            z=balance(z)
            for step in range(30):
                val,g,a=action(V,z,H,P,N,f)
                if val<best :
                    best=val
                    witness=(z,a,j)
                z=balance(z-g)
        z,a,j=witness
        raw,ratio,v,res=check(z,a,N,T,m)
        assert np.all(a.reshape(H,N,P).sum(-1)==P*f)
        assert np.allclose(np.bincount(m%shift,weights=abs(z)**2),1/shift)
        assert res<1.e-10
        # Independent space/time integration via Gaussian quadrature.
        X,W=np.polynomial.legendre.leggauss(6)
        avg=0.
        for x,h in zip(X,W):
            for y,k in zip(X,W):
                c=z*np.exp(1j*(np.pi*m*x/(N*P)-y*T/(2*H)*(2*np.pi*m/N)**2))
                avg+=h*k/4*(a*abs(ifft(V*c,n=N*P,axis=1)*(N*P))**2).mean()
        assert abs(avg-raw)<1e-10
        print(N,B,T,f,j,best,raw,ratio,res,abs(avg-raw),flush=True)

if __name__=='__main__':
    for params in ((12,2,2),(24,3,4),(48,4,8)):
        run(*params)
