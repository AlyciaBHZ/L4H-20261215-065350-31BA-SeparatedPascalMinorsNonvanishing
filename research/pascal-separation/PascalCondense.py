"""Condensation of normalized Pascal-power Wronskians over Z[u,v]."""
from flint import fmpz_poly as Poly
from math import comb
from sys import argv

one = Poly([1])
v = Poly([0,1])


def shift(f, b):
    # u -> u+1, keeping v intact in the packing u=v^b
    a = f.coeffs()
    out = [0]*len(a)
    for t,c in enumerate(a):
        i = t//b
        for j in range(i+1):
            out[t-j*b] += comb(i,j)*c
    return Poly(out)


def du(f, b):
    return Poly([(i//b)*c for i,c in enumerate(f.coeffs()) if i>=b])


def step(k, f, prev, b):
    # f = P_k(k+u), prev = P_(k-1)(k-1+u)
    x = (k+1)+v**b
    a = shift(f,b)
    prev1 = shift(prev,b)
    p, q = one, Poly()
    for j in range(k):
        q = q*(x-j) + (k-2*j+v)*p
        p *= x-j
    num = q*a*f + p*(a*du(f,b)-du(a,b)*f)
    result, rem = divmod(num,prev1)
    assert not rem and result*prev1 == num
    return result


def run(limit):
    b = limit*(limit-1)+1
    prev, f = one, one
    for k in range(1,limit):
        prev, f = f, step(k,f,prev,b)
        n = k+1
        m = n*(n-1)*(n-2)//6
        assert f.degree()//b <= m
        coeffs = f.coeffs()
        assert all(c==0 or t % b <= n*(n-1)//2 for t,c in enumerate(coeffs))
        print(n, f.degree()//b,len(coeffs), min(coeffs),f[0]>0,flush=True)
        if n<=6:
            from PascalWr import wr
            orig, stride = wr(n)
            assert all(orig[t//b*stride+t%b] == c for t,c in enumerate(coeffs)
                       if t%b < stride)
            assert all(f[t//stride*b+t%stride] == c for t,c in enumerate(orig.coeffs()))
        if min(coeffs)<0 or f[0]<=0:
            break


if __name__=="__main__":
    run(int(argv[1]))
