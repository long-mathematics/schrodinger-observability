"""Finite consistency tests for unequal.md. Python 3, assertions enabled."""
import itertools
from fractions import Fraction

B, L = 6, 100
A = 4 * L
powers = [1, 2, 4*B*L, 4*B*L+1, (4*B*L+1)**2, (4*B*L+1)**3]

def refine(widths, gaps):
    if not gaps:
        return 0
    order = sorted(gaps, reverse=True)
    cut = order[0]
    for h in order[1:]:
        if 4*B*L*h < cut:
            break
        cut = h
    cuts = [i+1 for i, h in enumerate(gaps) if h >= cut]
    blocks = list(zip([0]+cuts, cuts+[len(widths)]))
    sizes = [sum(widths[i:j])+sum(gaps[i:j-1])-(j-i-1) for i,j in blocks]
    assert L*sum(sizes) <= cut
    assert max(gaps) <= (4*B*L)**(B-2)*cut
    assert sum(sizes)+sum(h-1 for h in gaps if h >= cut)==sum(widths)+sum(gaps)-len(gaps)
    return 1+max(refine(widths[i:j], gaps[i:j-1]) for i,j in blocks)

count = 0
for n in range(2,B+1):
    for widths in ([1]*n, [1,100,27,1,1200,4][:n]):
        for v in itertools.product(powers, repeat=n-1):
            g = [A*sum(widths)*x for x in v]
            assert refine(widths, g) < n
            count += 1
print(count, "ordered gap arrays checked")

# Test (3) with rho=1/2 and a=1/10. Choose shares that are squares,
# so the exploratory parameter values and calculations remain rational.
def values(lam, weights):
    h = sum(x**3 for x in weights)
    def loss(t, H):
        return 1-t*t+Fraction(1,10)*(h-t**3*H)/(lam+h)
    return h,loss, sum(t*t*loss(t,1) for t in weights)
examples = [[Fraction(1)]]
for i in range(1,10):
    x=Fraction(i,10)
    examples.append([(1-x*x)/(1+x*x), 2*x/(1+x*x)])
count=0
for lam, group, sub, other in itertools.product([Fraction(1,k) for k in (1,10,1000)],examples[1:],examples,examples):
    t,r=group
    hs,_,ts=values(lam,sub)
    _,loss,total=values(lam,[t*x for x in sub]+[r*y for y in other])
    assert total <= Fraction(21,10)*loss(t,hs)+ts
    count+=1
print(count,"finite nested loss comparisons checked")

