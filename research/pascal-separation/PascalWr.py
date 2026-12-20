from flint import fmpz_poly as P

one = P([1])
v = P([0,1])
r = 1+v

def divide(a,b):
    q,rem = divmod(a,b)
    assert not rem and q*b == a
    return q

def du(a,B):
    return P([c*(i//B) for i,c in enumerate(a.coeffs())][B:])

def bareiss(a):
    prev = one
    for i in range(len(a)-1):
        d = a[i][i]
        assert d
        for j in range(i+1,len(a)):
            for k in range(i+1,len(a)):
                a[j][k] = divide(d*a[j][k]-a[j][i]*a[i][k],prev)
        prev = d
    return a[-1][-1]

def wr(k):
    B = 1 + k*(k-1)//2
    x = k + v**B
    p = one
    a = []
    div = one
    for j in range(k):
        b = one
        row = []
        for i in range(k):
            row.append(b*p**(k-1-i))
            b = p*du(b,B)+(r-i)*du(p,B)*b
        a.append(row)
        p *= x-j
        m = k-1-j
        div *= (x-j)**(m*(m-1))
    return divide(bareiss(a),div),B

if __name__ == '__main__':
    for k in range(2,14):
        f,B = wr(k)
        print(k,f.degree()//B,B-1,len(f.coeffs()),min(f.coeffs()),f[0],flush=True)
        if min(f.coeffs()) < 0:
            break
