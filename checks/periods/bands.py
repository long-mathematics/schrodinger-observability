"""Fourier factors and pixel selection for hunt.py."""
import numpy as np
from scipy.fft import ifft2

def weights(m,N,P,T):
    L=N*P
    g=m[None,:,:]-m[:,None,:]
    d=(m*m).sum(1)
    K=np.prod(np.sinc(g/L),axis=2)*np.exp(1j*np.pi*g.sum(2)/L)
    K*=np.sinc((d[:,None]-d[None,:])*(2*np.pi*T/N**2))
    idx=(g[:,:,0]%L)*L+g[:,:,1]%L
    return idx,K

def cells(c,N,P,n):
    s=c.reshape(N,P,N,P).transpose(0,2,1,3).reshape(N*N,P*P)
    a=np.zeros(s.shape,bool)
    a[np.arange(N*N)[:,None],s.argpartition(n-1,axis=1)[:,:n]]=True
    return a.reshape(N,N,P,P).transpose(0,2,1,3).reshape(c.shape)
def power(v,K,idx,L):
    z=(v.conj()[:,None]*v[None,:]*K).ravel()
    b=np.bincount(idx.ravel(),weights=z.real,minlength=L**2)+1j*np.bincount(idx.ravel(),weights=z.imag,minlength=L**2)
    c=ifft2(b.reshape(L,L)).real
    assert abs(c.sum()-1)<1e-10 and c.min()>-1e-11
    return c
