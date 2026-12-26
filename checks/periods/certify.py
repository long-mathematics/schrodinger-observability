"""Exact integer certificates for two twelve-wave patterns. No floating arithmetic."""
from fractions import Fraction as F
from collections import Counter
from math import factorial
import numpy as np
from weyl import spectrum
L=2048
B=10**14
D=10**24
p=3141592653589793238462643
def pi_check():
    def atan(q):
        x=sum(F((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(30))
        return x,x+F(1,61*q**61)
    a,b=atan(5)
    c,d=atan(239)
    assert F(p,D)<16*a-4*d<16*b-4*c<F(p+1,D)
    assert F(4**40,factorial(40))<F(1,10**22)
def approx(j,sinc=False):
    assert -L<=j<=L
    # floor each term at precision D and then round down to the B grid
    a=p*j
    b=D*L
    v=sum(((-1)**k*D*a**(2*k))//(b**(2*k)*factorial(2*k+int(sinc))) for k in range(20))
    return (v*B)//D
def certificate(plus):
    poly=spectrum('G2')
    assert len(poly)==12
    pairs=Counter()
    for (x,y),a in poly.items():
        X,Y=x-5,y-3
        assert X*X-3*X*Y+3*Y*Y==7
        for (u,v),b in poly.items():
            h,k=x-u,y-v
            if h<0 or (h==0 and k<0):h,k=-h,-k
            pairs[h,k]+=1 if plus else a*b
    assert sum(abs(c) for c in pairs.values())<=144
    t=np.array([approx(j if j<=L else j-2*L) for j in range(2*L)],dtype=np.int64)
    assert max(abs(t))<=B+2
    grid=2*np.arange(L,dtype=np.int32)+1
    cost=np.zeros((L,L),np.int64)
    for (h,k),c in pairs.items():
        if not c:continue
        w=c*approx(h,True)*approx(k,True)
        # w and z are Python integers. Round to the B grid before using int64.
        table=np.array([int(z)*w//(B*B) for z in t],np.int64)
        cost+=table[(h*grid[:,None]+k*grid[None,:])%(2*L)]
    costs=np.sort(cost.ravel())
    for n in [1,2,4,8,15]:
        m=n*L*L//16
        # Reproducible mask uses all costs below 'cut', plus the first
        # 'ties' pixels at 'cut' in row-major order.
        cut=int(costs[m-1])
        ties=m-int(np.searchsorted(costs,cut))
        raw=sum(map(int,costs[:m]))
        # product error <= 7/B; at most 144 total multiplicity and 144 roundings
        upper=F(raw+1200*m,12*B*L**2)
        lower=F(raw-1200*m,12*B*L**2)
        floor=lambda q:q.numerator*10**12//q.denominator
        print('plus' if plus else 'alternating',n,cut,ties,raw,floor(lower),floor(upper)+1,flush=True)
if __name__=='__main__':
    pi_check()
    certificate(False)
    certificate(True)
