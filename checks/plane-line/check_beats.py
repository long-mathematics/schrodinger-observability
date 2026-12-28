"""Numerical diagnostics only. Requires Python 3 and NumPy, no data files."""
import numpy as np

def trim(k, cells, coeff, oversample, tx, xx):
    """Unrestricted moving masks, spatial cells 2*pi, fraction 1/4.

    k/cells are the physical frequencies. Sample a full period 2*pi*cells**2.
    The returned norm is the average on the space-time period.
    """
    nt = oversample * int(max(abs(k)))**2
    nx = 4*cells*int(np.ceil(oversample * (k.max()-k.min()+1)/(4*cells)))
    total = mass = 0.
    assert len(np.unique(k%nx)) == len(k)
    for a in range(0,nt,128):
        tau = (np.arange(a,min(a+128,nt))+tx)/nt
        buf = np.zeros((len(tau),nx),complex)
        buf[:, k%nx] = coeff*np.exp(2j*np.pi*(k*xx/nx - np.outer(tau,k**2)))
        x = abs(np.fft.ifft(buf,axis=-1,norm="forward"))**2
        x = x.reshape(-1,nx//cells)
        x.partition(nx//(4*cells)-1,axis=-1)
        total += x[:,:nx//(4*cells)].sum()
        mass += x.sum()
    norm = mass/(nt*nx)
    assert abs(norm-1)<1e-11
    return total/mass

def beat(s, samples, shift):
    """Average maximum squared normalized cross beat over one period of t."""
    h = np.arange(s//2,3*s//4+1)
    acc = 0.
    for a in range(0,samples,1024):
        t = (np.arange(a,min(a+1024,samples))+shift)/samples
        delta = np.outer(t,h)
        delta -= np.rint(delta)
        v = (s-h)*np.sinc((s-h)*delta)/np.sinc(delta)/s
        acc += (v**2).max(axis=1).sum()
    return acc/samples

def main():
    nested = np.array([a+4*b+16*c-21 for a in range(3) for b in range(3) for c in range(3)])
    cases = [('flat16',1,np.arange(-8,8)), ('flat32',1,np.arange(-16,16)),
             ('flat64',1,np.arange(-32,32)),
             ('clusters',1,np.r_[-32:-16,16:32]),('nested',1,nested),
             ('period4',4,np.arange(-32,32)), ('period8',8,np.arange(-64,64))]
    print('family, cells, number of modes, coarse trim, fine trim')
    for label, cells, k in cases:
        coeff = np.ones(len(k))/np.sqrt(len(k))
        a = trim(k,cells,coeff,8,.5,.5)
        b = trim(k,cells,coeff,16,np.sqrt(2)-1,np.sqrt(3)-1)
        print('%-12s %2d %4d %.8f %.8f'%(label,cells,len(k),a,b),flush=True)
    print('s, average max^2 coarse, fine')
    for s in [8,16,32,64,128,256]:
        print('%4d %.8f %.8f'%(s,beat(s,8*s*s,.5),beat(s,16*s*s,np.sqrt(2)-1)),flush=True)
if __name__ == '__main__':
    main()
