"""Interval certificate for one contiguous Pascal determinant at all r >= 1."""
from flint import arb, arb_poly, arb_mat, ctx
from math import factorial
from sys import argv


def certify(n, gap, m):
    if not __debug__ or n < 2 or gap < 1 or m < 2:
        raise ValueError("Enable assertions and choose valid parameters")
    ctx.prec = 12*m+256
    k = n+gap-1
    z = arb(k)+arb(1)/2
    c = [arb(factorial(k))*z**i/factorial(k+i) for i in range(1-n,n)]
    nodes = [arb(i)/(m-1) for i in range(m)]
    error = arb(factorial(n))/4**m
    a = arb(1)
    for step in range(100):
        if (n-1)*(arb(2*k+1)/(2*k+2))**a < 1:
            print("certified",n,gap,m,step,a,flush=True)
            return
        values = []
        for u in nodes:
            r = a*(1+u/4)
            v = [t**r for t in c]
            d = arb_mat([[v[n-1+i-j] for j in range(n)] for i in range(n)]).det()
            assert d > error, (step,u,d,error)
            values.append(d)
        f = arb_poly.interpolate(nodes,values)
        assert f.degree() < m
        # Test (1+t)^(m-1) * (f(t/(1+t)) - error).
        x = arb_poly([0,1])
        g = arb_poly()
        w = arb_poly([1])
        for i in range(m-1,-1,-1):
            g = x*g + w*(f[i] - (error if i==0 else 0))
            w *= 1+x
        assert all(g[i]>0 for i in range(m)), (step, "inconclusive", g[0])
        print("interval",step,a,flush=True)
        a *= arb(5)/4
    raise ValueError("tail uncovered")


if __name__ == "__main__":
    certify(*map(int,argv[1:]))
