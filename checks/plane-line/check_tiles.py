"""Tile and static-mask diagnostics for exact circle waves. Requires NumPy."""
import numpy as np

def lower_quarter(x,axis=-1):
    n=x.shape[axis]
    assert n%4==0
    return np.partition(x,n//4-1,axis=axis)[..., :n//4].sum()

def costs(k,R,periods,J,a,b):
    # L = 2*pi, h = pi/R. Use angular spatial frequency k.
    # Time duration is 2*pi*periods. J samples per detector time row.
    k=np.array(k,dtype=float)
    n=len(k)
    assert np.max(abs(k))<=R/4 and n==len(np.unique(k))
    # rationalized to avoid cancellation
    p=2*k*k/(1+np.sqrt(1-(k/R)**2))
    nt=2*R*periods
    nx=J*int(4*np.ceil((np.ptp(k)+1)/4))
    ix=k.astype(int)%nx
    assert len(set(ix))==n
    h=np.pi/R
    static=np.zeros(nx)
    cost=0.
    for l in range(0,nt,32):
        t=(np.arange(l,min(nt,l+32))[:,None]+(np.arange(J)[None,:]+a)/J)*h
        buf=np.zeros((len(t),J,nx),dtype=complex)
        buf[:,:,ix]=np.exp(2j*np.pi*k*b/nx-1j*t[:,:,None]*p)/np.sqrt(n)
        rho=abs(np.fft.ifft(buf,norm='forward'))**2
        static+=rho.sum(axis=(0,1))
        cost+=lower_quarter(rho.reshape(len(t),-1))
    mass=static.sum()
    assert abs(mass/(nt*nx*J)-1)<1e-11
    # independent time integration of the static density
    x=2*np.pi*(np.arange(nx)+b)/nx
    S=nt*h
    v=np.exp(1j*np.outer(k,x))
    dp=p[:,None]-p[None,:]
    gram=np.sinc(dp*S/(2*np.pi))*np.exp(-.5j*dp*S)
    analytic=((gram@v.conj())*v).real.sum(axis=0)/n
    assert abs(analytic.mean()-1)<1e-11
    assert np.max(abs(analytic-static/(nt*J)))<0.0003
    return cost/mass, lower_quarter(analytic)/nx

if __name__=="__main__":
    tests=[("flat",np.arange(-16,16)),("two bands",np.r_[-16:-8,8:16]),
           ("nested",np.array([a+4*b+16*c-21 for a in range(3)
                                 for b in range(3) for c in range(3)]))]
    print("family        R periods    tile coarse/fine    static coarse/fine")
    for name,k in tests:
        for R,periods in [(256,1),(1024,2)]:
            c,s=costs(k,R,periods,8,.5,.5)
            d,u=costs(k,R,periods,16,np.sqrt(2)-1,np.sqrt(3)-1)
            print("%-9s %5d %5d     %.8f %.8f   %.8f %.8f"%(name,R,periods,c,d,s,u))

