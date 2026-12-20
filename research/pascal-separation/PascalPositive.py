"""Check positivity in v separately for each coefficient of u."""
from PascalCondense import one, step
from flint import fmpz_poly as Poly
from sys import argv


def check(f, n, b):
    rows = (f.degree() // b) + 1
    deg = n * (n - 1) // 2
    assert f[0] > 0 and rows == 1 + n * (n-1) * (n-2) // 6
    assert all(not c or t % b <= deg for t, c in enumerate(f.coeffs()))
    negatives = []
    power = 0
    for i in range(rows):
        a = Poly([f[i*b+j] for j in range(deg+1)])
        neg = [j for j,c in enumerate(a.coeffs()) if c < 0]
        if not neg:
            continue
        negatives.append((i,min(neg),max(neg)))
        for j in range(201):
            if min(a.coeffs()) >= 0:
                power = max(power, j)
                break
            a *= Poly([1,1])
        else:
            print("unresolved",i,neg,flush=True)
            return False
    print("certified", n, "power", power, "negative rows",len(negatives),
          negatives[:2],negatives[-2:],flush=True)
    return True


def run(limit):
    if not __debug__ or limit < 2:
        raise ValueError("Enable assertions and specify an order of at least two")
    b = limit*(limit-1)+1
    prev, f = one, one
    for k in range(1,limit):
        prev, f = f, step(k,f,prev,b)
        if not check(f, k+1, b):
            raise SystemExit("Certificate incomplete at order %d" % (k+1))


if __name__ == "__main__":
    run(int(argv[1]))
