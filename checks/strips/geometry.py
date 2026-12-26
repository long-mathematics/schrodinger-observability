"""Integer checks of the complete sumsets and winding coordinates."""
from math import isqrt

def norm2(p):
    return p[0]**2+p[1]**2

def sub(p,q):
    return p[0]-q[0],p[1]-q[1]

def dot(p,q):
    return p[0]*q[0]+p[1]*q[1]

def check(s,Q):
    T=Q**2
    N=Q*s*s*T
    R2=norm2((Q**2*s,Q*s))
    v=(1,Q)
    u=(1,Q+1)
    B=[(k+l,(k+l)*Q+l) for k in range(isqrt(s)+1) for l in range(isqrt(s)+1)]
    assert len(set(B))==len(B)
    carriers=[]
    for j in range(s//4+1):
        X=N*Q**2*s+2*j*(N//Q)
        t=N**2*R2-X*X
        a=isqrt(t)
        Y=-a-int(4*t>(2*a+1)**2)
        assert abs(X*X+Y*Y-N*N*R2)*s*T<=2*N*N
        assert max(abs(dot((X,Y),d)) for d in (v,u))<=Q*s*N
        if carriers: assert Y-carriers[-1][1]>=2*N-1
        carriers.append((X,Y))
    blocks=[]
    for X,Y in carriers:
        block=[]
        for b in B:
            p=X+b[0],Y+b[1]
            assert p[0]>0 and 2*abs(p[1])<p[0]
            # error <= 6/(sqrt(s) T) in cycles squared
            assert (norm2(p)-R2*N*N)**2*s*T*T<=36*N**4
            assert max(abs(dot(p,d)) for d in (v,u))<=2*Q*s*N
            block.append(p)
        blocks.append(block)
    assert len({p for a in blocks for p in a})==len(B)*len(carriers)
    for i in range(1,len(blocks)):
        chord=sub(carriers[i],carriers[0])
        assert all(sub(p,q)==chord for p,q in zip(blocks[i],blocks[0]))
    print('s',s,'Q bits',Q.bit_length(),'carriers',len(carriers),'copies',len(B))

for s in (8,9,16,25,32,49,64,100,144):
    check(s,4*s)
    check(s,s**s)
# Winding coordinates multiplied by S=sqrt(Q^2+1).
for Q in (11,101,1009,10**30):
    S2=Q*Q+1
    assert dot((Q,1),(Q,1))==S2 and dot((Q,1),(-1,Q))==0
    assert dot((-1,0),(-1,Q))==1
    for j in range(11):
        assert dot((Q,1),(-1,Q+j))==j
        assert dot((-1,Q),(-1,Q+j))==S2+j*Q
        assert (-1)*(Q+j+1)-(-1)*(Q+j)==-1
print('Winding identities passed')
