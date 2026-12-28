import math
from functools import lru_cache
from fractions import Fraction as F
@lru_cache(None)
def c(j):
    return F(math.comb(2*j,j),4**j)
def avg(j,r):
    # sqrt(pi)*A for one relative Hermite order, integrate (2) by t=tan(v/2)
    a=2*math.atan(r)
    I=math.pi-a
    for k in range(1,j+1):
        I=((2*k-1)*I-math.sin(a)*math.cos(a)**(2*k-1))/(2*k)
    return I/math.pi
def mehler(j,r):
    alpha=(1-r*r)/(1+r*r)
    return math.fsum(float(c(i)*c(2*j-i))*(-alpha)**i for i in range(2*j+1))/math.sqrt(1+r*r)
errors=[]
for j in range(10):
    for r in [.25,.5,.75,1.,2.,4.]:
        v=avg(j,r)
        assert abs(v+avg(j,1/r)-float(c(j)))<1.e-12
        m=512
        val=sum(mehler(j,r/math.cos((i+.5)*math.pi/(2*m))) for i in range(m))/m
        errors.append(abs(val-v))
print("60 reciprocal and secant checks. Max quadrature error %.3g"%max(errors))
assert max(errors)<3e-6
for n in range(101):
    a=F(1)
    for k in range(1,n+1): a*=F(2*k-1,2*k)
    assert a==c(n)
print("101 exact integrated derivative weights agree with the diagonal trace.")
