"""Finite consistency tests. Standard library only."""
from fractions import Fraction as F
from math import sqrt, gcd
from random import Random
from collections import Counter
from itertools import product

def phase():
    n = 0
    for R in [2, 10, 32, 100, 400]:
        for m in range(-50, 51):
            a = F(m, 400)
            k = 2*R*a/(1+a*a)
            h = R*(1-a*a)/(1+a*a)
            p = 2*R*(R-h)
            assert k*k+h*h == R*R and abs(k) <= F(R,4)
            for w in (F(-2),F(-1,10),F(0),F(7,5),F(10)):
                tau = w-p
                residual = tau+tau*tau/(4*R*R)+k*k
                assert residual == (tau+p)*(1+(tau-p)/(4*R*R))
                assert residual == w*h/R+w*w/(4*R*R)
                n += 1
    print(n,"exact factorizations and cutoff symbols")

def charges():
    rng = Random(271828)
    count = 0
    for _ in range(20000):
        X,Y = rng.randrange(1,1000),rng.randrange(1,1000)
        x,y = rng.randrange(1,X+1),rng.randrange(1,Y+1)
        a = F(rng.randrange(1,201),100)
        if 2*max(x,y) > a*(X+Y): continue
        dx = x*(min(a,F(x,X))-min(a,F(x,X+Y)))
        dy = y*(min(a,F(y,Y))-min(a,F(y,X+Y)))
        assert dx+dy >= F(x*y,X+Y)
        count += 1
    print(count,"exact endpoint inequalities for the truncated potential")

def differences():
    for d in range(1,9):
        N = 2**d
        counts=Counter((k-l,k*k-l*l) for k,l in product(range(1,N+1),repeat=2))
        assert counts.pop((0,0))==N and max(counts.values())==1
        for j in range(d+1):
            s=2**j
            distinct={(k-l,k*k-l*l) for k in range(N)
                      for l in range(k//s*s,(k//s+1)*s) if k!=l}
            assert len(distinct)==N*(s-1)
    print("Distinct ordered chords through N=256 and all dyadic block sizes")

def winding():
    n=0
    for a,b in product(range(-128,129), repeat=2):
        if a==b==0: continue
        assert abs(b*b-2*a*a)>=1
        assert abs(b-sqrt(2)*a)*sqrt(a*a+b*b)/sqrt(3)>=1/3-1.e-10
        n+=1
    print(n,"lattice offsets, transverse separation constant 1/3")

def nesting():
    for s0 in [4,8]:
        m=4
        old=set()
        for s in [s0,s0**4]:
            cells=set()
            for q in range((s+2*m-1)//(2*m),s//m+1):
                for a in range(q):
                    if gcd(a,q)!=1: continue
                    i=(a*s*s)//q
                    assert i not in cells
                    cells.add(i)
            if old:
                factor=(s//s0)**2
                fresh=sum(i//factor not in old for i in cells)
                assert 0<fresh<=s*s-factor*len(old)
                print("Nested sizes",s0,s,"fresh cells",fresh,"of",s*s)
            old=cells

if __name__ == "__main__":
    phase()
    charges()
    differences()
    winding()
    nesting()
