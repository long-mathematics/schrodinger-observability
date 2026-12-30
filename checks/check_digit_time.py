"""Exact finite checks for digit-time.tex. Requires only Python 3."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations_with_replacement, product


def sidon(b):
    pairs = [x+y for x,y in combinations_with_replacement(b,2)]
    return len(set(pairs)) == len(pairs)


def et(p):
    return [1+2*p*i+i*i%p for i in range(p)]


def greedy(n):
    b=[]
    for j in range(1,n+1):
        b.append(next(v for v in range(10*j**4,10*j**4+j**3+1)
                      if sidon(b+[v])))
    return b


def test_sidons():
    for p in (3,5,7,11,17,31,61,127):
        b=et(p)
        assert sidon(b) and min(y-x for x,y in zip(b,b[1:]))>=p
    b=greedy(100)
    assert sidon(b) and all(b[j]-b[j-1]>=j+1 for j in range(1,len(b)))
    return len(b)


def test_overlap(b,B):
    # Include even products whose digits do not correspond to a
    # common quadruple. Check nearest neighbors after sorting.
    assert sidon(b)
    total=0
    digits=[]
    differences=[0]
    for i in b:
        G=B**i
        bins=sorted((h*(G+z),h) for h,z in product(differences, repeat=2))
        for (s,h),(t,k) in zip(bins,bins[1:]):
            if k!=h:
                assert (t-s)*(B-1)>=(B-5)*B**b[0]*G
        total+=len(bins)
        digits.append(G)
        differences=[x+y for x in differences for y in (-G,0,G)]
    return total


def test_fibers(b,B):
    # Build actual left and right child pairs independently.
    left=[0]
    count=0
    for i in b:
        top=B**i
        right=[k+top for k in left]
        ls,rs=defaultdict(list),defaultdict(list)
        for sites,t in [(left,ls),(right,rs)]:
            for x,y in product(sites,repeat=2):
                t[x-y].append((x,y))
        for d in ls:
            for (x,y),(z,w) in product(ls[d],rs[d]):
                assert z*z-w*w-x*x+y*y == 2*d*(z-x)
                count+=1
        left+=right
    return count


def test_collision(m,B):
    steps=[1<<i for i in range(m)]
    j=1<<m
    n=2*j
    labels=set()
    centers=set()
    for bits in product((0,1),repeat=m):
        dh={j}
        zh={n}
        for bit,s in zip(bits,steps):
            a=dh if bit else zh
            a.update([x-s for x in a])
        assert 1<=min(dh)<=max(dh)<=j<min(zh)<=max(zh)==n
        d=sum(B**k for k in dh)
        z=sum(B**k for k in zh)
        labels.add(d)
        centers.add((d+z)**2-z*z-d*d)
    assert len(centers)==1 and len(labels)==2**m
    return len(labels)


def test_moments():
    # Use the signed Fourier coefficients of the actual Riesz product.
    digits=[16**j for j in [1,2,4,8,16,32,64,128]]
    coeff={0:F(1)}
    for j,a in enumerate(digits,1):
        new=defaultdict(F)
        for k,v in coeff.items():
            new[k]+=v
            new[k+a]+=v/2
            new[k-a]+=v/2
        coeff=new
        assert coeff[0]==1
        terms=[s*d for d in digits[:j] for s in (-1,1)]
        mean=sum(coeff.get(k,0) for k in terms)/2
        second=sum(coeff.get(k+l,0) for k,l in product(terms,repeat=2))/4
        assert mean==F(j,2) and second-mean**2==F(j,4)
    return len(digits)


def test_stopping():
    # Nonuniform sampling, exhaustive replacement draws, all pairs.
    n=8
    weights=[1,4,3,5,1,2,2,7]
    total=sum(weights)
    count=0
    for M in (1,2,3,4):
        table=defaultdict(int)
        for draws in product(range(n),repeat=M):
            p=1
            for d in draws:
                p*=weights[d]
            for i,j in combinations_with_replacement(range(n),2):
                if i==j:
                    continue
                shift=(i^j).bit_length()
                if not any(d>>shift==i>>shift for d in draws):
                    table[i,j]+=p
        lhs=F()
        for i,j in combinations_with_replacement(range(n),2):
            if i==j:
                continue
            shift=(i^j).bit_length()
            mass=sum(w for k,w in enumerate(weights) if k>>shift==i>>shift)
            assert table[i,j]==(total-mass)**M
            lhs+=F(weights[i]*weights[j],total**2)*F(total-mass,total)**(2*M)
            count+=1
        assert lhs<=F(1,2*(2*M+1))
    return count


if __name__=='__main__':
    assert __debug__
    print('Greedy Sidon prefix length:',test_sidons())
    print('Product centers including relaxed labels:',test_overlap(et(7),32))
    print('Exact four-site identities:',test_fibers(et(7),32))
    print('Distinct differences in a single temporal bin:',test_collision(8,32))
    print('Riesz product moments through rank:',test_moments())
    print('Stopping probabilities and path bound:',test_stopping())
    print('These finite identities do not establish the uniform analytic estimates.')
