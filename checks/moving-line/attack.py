"""Time-dependent pixel detectors on the line. Midpoint training, quadrature cross-check."""
import numpy as np
from scipy.fft import fft,ifft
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

def run(N,B,T):
    P=8*B
    H=int(32*B**2*T)
    m=np.arange(-B*N,B*N+1)
    k=2*np.pi*m/N
    t=((np.arange(H)+.5)/H-.5)*T
    V=np.exp(1j*(np.pi*m/(N*P)-t[:,None]*k**2))
    rng=np.random.default_rng(N+2401)
    for kind in ('focus','digits','blocks'):
        support=np.ones(len(k),bool)
        if kind=='focus':
            z=np.exp(-np.pi*(2*m/(B*N))**2+1j*T*k**2/7)
        if kind=='digits':
            support=((abs(m)//2)%4!=2)&((abs(m)//16)%4!=1)&((abs(m)//128)%4!=2)
            z=support*np.ones(len(k),complex)
            for j in (2,4,8,16,32,64,128):
                z*=np.exp(2j*np.pi*rng.random(j)[m%j])
        if kind=='blocks':
            z=np.zeros(len(k),complex)
            for j,part in enumerate(np.array_split(np.arange(len(k)),17)):
                z[part]=np.exp(1j*(k[part]**2*T*((j*7)%17-8)/17-k[part]*N*((j*3)%17)/17))
        def project(z):
            z=z*support
            for part in np.array_split(np.flatnonzero(support),8):
                z[part]/=np.linalg.norm(z[part])*np.sqrt(8)
            return z
        z=project(z)
        for f in (.5,.25):
            v=z.copy()
            best=1
            for step in range(25):
                val,g,a=action(V,v,H,P,N,f)
                if val<best:
                    best=val
                    win=v,a,step
                v=project(v-g)
            v,a,step=win
            assert np.all(a.reshape(H,N,P).sum(-1)==P*f)
            assert np.allclose([np.vdot(v[j],v[j]) for j in np.array_split(np.flatnonzero(support),8)],.125)
            def integral(n):
                nodes,wt=np.polynomial.legendre.leggauss(n)
                val=0.
                for x,h in zip(nodes,wt):
                    for y,w in zip(nodes,wt):
                        c=v*np.exp(1j*(np.pi*m*x/(N*P)-y*T*k**2/(2*H)))
                        val+=h*w/4*(a*abs(ifft(V*c,n=N*P,axis=1)*(N*P))**2).mean()
                return val
            r=integral(4)
            check=integral(6)
            assert abs(r-check)<1e-7
            c=np.pad(np.cumsum(a-f,axis=1),((0,0),(1,0)))[:,:-1]/P
            F=c-sum(np.roll(c,-j,axis=1)+np.roll(c,-j-1,axis=1) for j in range(P))/(2*P)
            mod=max(abs(F[d:]-F[:-d]).max(axis=1).sum()/H/np.sqrt(d*T/H) for d in (1,2,4,8,16,32,64) if d<H)
            print(N,B,T,kind,f,step,best,check,abs(r-check),mod,flush=True)

if __name__=='__main__':
    for args in ((12,2,1),(24,3,2),(48,4,4)):
        run(*args)
