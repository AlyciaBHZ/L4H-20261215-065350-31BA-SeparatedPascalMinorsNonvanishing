"""Prove coefficient positivity at the first suitable integer shift."""
from PascalCondense import one, step, shift
from sys import argv


def run(limit, maxshift):
    if not __debug__ or not (2 <= limit and 0 <= maxshift):
        raise ValueError("Enable assertions and choose valid bounds")
    b = limit*(limit-1)+1
    p = f = one
    for k in range(1,limit):
        p, f = f, step(k,f,p,b)
        n = k+1
        assert f.degree()//b <= n*(n-1)*(n-2)//6
        assert all(not c or i%b <= n*(n-1)//2 for i,c in enumerate(f.coeffs()))
        g = f
        for h in range(maxshift+1):
            if g[0]>0 and min(g.coeffs())>=0:
                print("order",n,"shift",h,flush=True)
                break
            if h<maxshift:
                g = shift(g,b)
        else:
            raise ArithmeticError("no verified shift for order %d" % n)


if __name__ == "__main__":
    run(*map(int,argv[1:]))
