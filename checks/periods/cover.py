"""Regression tests for a twisted cover, transverse copying and grid collisions."""
import numpy as np

rng=np.random.default_rng(1129)
tau=2*np.pi
m=np.array([(i,j) for i in range(-4,5) for j in range(-4,5)])
v=np.array([1,2])
w=np.array([2,-1])
N=4
P=N*np.linalg.norm(v)
p=tau*m/N+[0.127,0.51]
x,y=p@w/np.linalg.norm(v),p@v/np.linalg.norm(v)
c=rng.normal(size=len(x))+1j*rng.normal(size=len(x))
c/=np.linalg.norm(c)
s=np.arange(59)*P/59
modes=np.exp(1j*np.outer(s,y))*c
for H in [P/13,P*1.67]:
    z=rng.uniform(-H/2,H/2,size=83)
    a=rng.uniform(0,P,size=len(z))
    grid=np.rint(y*H/tau).astype(int)
    yr=grid*tau/H
    theta=(y-yr)*H
    ids,inv=np.unique(np.stack([m@w,grid],1),axis=0,return_inverse=True)
    if H<P:assert len(ids)<len(c)
    V=np.exp(1j*(np.outer(x,a)+np.outer(yr,z)))
    exact=modes@np.exp(1j*(np.outer(x,a)+np.outer(y,z)))
    actual=np.zeros_like(exact)
    factor=np.ones_like(z,complex)
    for j in range(23):
        t=theta**j
        actual+=(modes*t)@V*factor
        factor*=1j*z/(H*(j+1))
        merged=np.zeros((len(ids),len(s)),complex)
        np.add.at(merged,inv.ravel(),(modes*t).T)
        assert np.isclose((abs(merged)**2).sum()/len(s),np.linalg.norm(c*t)**2,rtol=1e-12)
    assert np.max(abs(actual-exact))<1e-12
    # Fourier coefficient for rho(z/H)=1+cos(2 pi z/H), computed two ways.
    z0,h=np.polynomial.legendre.leggauss(160)
    k=np.arange(-21,22)
    quad=(np.exp(1j*np.outer(y*H,z0/2))*((1+np.cos(np.pi*z0))*h/2))@np.exp(-1j*np.outer(z0/2,tau*k))
    d=y[:,None]*H/tau-k
    formula=np.sinc(d)+.5*np.sinc(d-1)+.5*np.sinc(d+1)
    assert abs(quad-formula).max()<1e-12
    print('H/P',H/P,'original',len(x),'rounded',len(ids),'max reconstruction error',abs(actual-exact).max())
