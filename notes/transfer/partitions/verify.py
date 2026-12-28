"""Exact finite checks for cube.md on labels with arbitrary integer gaps."""
from itertools import combinations,product
from fractions import Fraction
def label_matches(sites):
    S=set(sites)
    full=[]
    for a,b,c,d in product(sites,repeat=4):
        comp=(b+c-a,b+d-a,c+d-a,b+c+d-2*a)
        if all(i in S for i in comp):
            full.append((a,b,c,d)+comp)
    assert len({p[4:] for p in full})==len(full)
    assert all(len(set(p))==1 or max(p.count(k) for k in S)<=4 for p in full)
    return full
def check(sites, patterns):
    full=label_matches(sites)
    for pat in patterns:
        z=dict(zip(sites,pat))
        w=sum(x*x for x in pat)
        q=1-Fraction(max(pat)**2,w)
        h=Fraction(sum(prod8(z,p) for p in full),w**4)
        assert h<=1-Fraction(1,10000)*q
        for b in ([1]*len(sites),list(range(1,len(sites)+1)),[12]+[1]*(len(sites)-1)):
            zz={k:z[k]*v for k,v in zip(sites,b)}
            parent=Fraction(sum(prod8(zz,p) for p in full),w**4)
            shares=[Fraction(v*v,w) for v in pat]
            child=sum(r*v**8 for r,v in zip(shares,b))
            loss=sum(r*(1-r)*v**8 for r,v in zip(shares,b))
            assert parent<=child-Fraction(1,100000)*loss
    return len(full)
def prod8(z,p):
    out=1
    for k in p:out*=z[k]
    return out
n=m=0
for size in range(2,9):
    for other in combinations(range(1,8),size-1):
        S=(0,)+other
        patches=[[1]*size,list(range(1,size+1)),[100]+[1]*(size-1),
                 [i%2 for i in range(size)],[1<<(i*2) for i in range(size)]]
        m+=check(S,patches)
        n+=len(patches)
print(m,"matching labels across 127 configurations")
print(n,"affinity tests and",3*n,"weighted cube comparisons at exponent one")

