"""Planar trigonometric products, coordinates on the unit phase torus."""
import numpy as np
from collections import defaultdict
from scipy.fft import ifft2
roots = {'square':[(1,0),(0,1)],'A2':[(1,0),(0,1),(1,1)],
         'B2':[(1,0),(0,1),(1,1),(2,1)],
         'G2':[(1,0),(0,1),(1,1),(2,1),(3,1),(3,2)]}
def spectrum(r):
    poly={(0,0):1}
    for a,b in roots[r]:
        q=defaultdict(int)
        for (x,y),c in poly.items():
            q[x,y]+=c
            q[x+a,y+b]-=c
        poly={k:c for k,c in q.items() if c}
    shift=np.sum(roots[r],axis=0)
    m=2*np.array(list(poly))-shift
    k={'square':(0,1),'A2':(-1,1),'B2':(-2,2),'G2':(-3,3)}[r]
    x,y=m.T
    E=x*x+k[0]*x*y+k[1]*y*y
    assert E.min()==E.max() and all(abs(c)==1 for c in poly.values())
    return poly
def costs(r,L):
    p=spectrum(r)
    z=np.zeros((L,L),complex)
    for (x,y),a in p.items():
        for (u,v),b in p.items():
            h,k=x-u,y-v
            z[h%L,k%L]+=a*b*np.sinc(h/L)*np.sinc(k/L)*np.exp(1j*np.pi*(h+k)/L)
    c=ifft2(z).real/len(p)
    assert abs(c.sum()-1)<1.e-11 and c.min()>-1e-16
    return c
if __name__=='__main__':
    for r in roots:
        for L in (128,512,2048):
            c=costs(r,L)
            s=np.cumsum(np.sort(c.ravel()))
            print(r,L,*[float(s[round(e*L*L)-1]) for e in (1/16,1/8,.25,.5,.9375)],flush=True)
            if r=='G2' and L==128:
                np.save('order.npy',np.argsort(c.ravel(),kind='stable'))
