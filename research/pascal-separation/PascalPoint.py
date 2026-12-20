"""Exact signs of Wronskians via Taylor coefficients at rational inputs."""
from flint import fmpq as Q, fmpq_mat as Mat, fmpq_poly as Poly


def wrsign(n, x, r):
    a = Poly([1])
    rows = []
    for j in range(n):
        rows.append([a[i] for i in range(n)])
        coeffs = [Q(1)]
        for i in range(1,n):
            coeffs.append(coeffs[-1]*(r-i+1)/(i*(x-j)))
        a = Poly((a*Poly(coeffs)).coeffs()[:n])
    d = Mat(rows).det()
    return (d>0)-(d<0)


if __name__ == "__main__":
    for n in [13,14,15,16,17]:
        print(n,[(k,wrsign(n,Q(n),1+Q(1,k)))
                 for k in [1,2,3,5,10,20,50,100,200,500,1000]],flush=True)
