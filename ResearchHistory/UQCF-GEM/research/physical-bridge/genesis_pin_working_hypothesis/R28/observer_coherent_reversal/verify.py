from itertools import product
from collections import Counter

# Integer Gaussian entries; common denominators applied only at reporting.
I=(1,0,0,1); X=(0,1,1,0); Y=(0,-1j,1j,0); Z=(1,0,0,-1)
P=(I,X,Y,Z)
def mul(a,b):
    return tuple(sum(a[2*r+k]*b[2*k+c] for k in range(2)) for r in range(2) for c in range(2))
def adj(a): return (a[0].conjugate(),a[2].conjugate(),a[1].conjugate(),a[3].conjugate())
def tr(a): return a[0]+a[3]
# Separate Pauli coefficient convolution, using the antisymmetric product table.
def conv(a,b):
    out=[0]*4
    for i,j in product(range(4),repeat=2):
        v=a[i]*b[j]
        if i==0: out[j]+=v
        elif j==0: out[i]+=v
        elif i==j: out[0]+=v
        else: out[6-i-j]+=v*(1j if (i,j) in [(1,2),(2,3),(3,1)] else -1j)
    return tuple(out)
def check(axes,n):
    labels=list(product(axes,(1,-1)))
    Q=[tuple(I[k]+s*P[a][k] for k in range(4)) for a,s in labels]
    V=[tuple(1 if k==0 else s if k==a else 0 for k in range(4)) for a,s in labels]
    words=list(product(range(len(labels)),repeat=n))
    def word(w,source,multiply,identity):
        b=identity
        for i in w: b=multiply(source[i],b)
        return b
    B={w:word(w,Q,mul,I) for w in words}
    C={w:word(w,V,conv,(1,0,0,0)) for w in words}
    G={(w,z):tr(mul(B[w],adj(B[z]))) for w,z in product(words,repeat=2)}
    expected={(w,z):2*conv(C[w],tuple(x.conjugate() for x in C[z]))[0] for w,z in product(words,repeat=2)}
    den=2*(4*len(axes))**n
    def validate(rows):
        assert len(rows)==len(expected) and len(dict(rows))==len(rows) and dict(rows)==expected
    rows=list(G.items()); validate(rows)
    for bad in [rows[1:],rows[:-1]+rows[:1]]:
        try: validate(bad)
        except AssertionError: pass
        else: raise AssertionError('coverage control failed')
    key=next(k for k,v in G.items() if v!=0)
    bad=[(k,-v if k==key else v) for k,v in rows]
    try: validate(bad)
    except AssertionError: pass
    else: raise AssertionError('value control failed')
    assert sum(G[w,w] for w in words)==den
    assert all(G[w[::-1],z[::-1]]==v.conjugate() for (w,z),v in G.items())
    assert all(G[w,w]==G[w[::-1],w[::-1]] for w in words)
    counts=Counter('imaginary_nonzero' if v.imag else 'real' for v in G.values())
    print(f'axes={axes} slots={n} words={len(words)} entries={len(G)} denominator={den} real={counts["real"]} imaginary_nonzero={counts["imaginary_nonzero"]}')
    return G,den,labels

if __name__=='__main__':
    check((1,2,3),1)
    g,d,l=check((1,2,3),2)
    w=(l.index((3,1)),l.index((1,1))); z=(l.index((3,1)),l.index((2,1)))
    assert g[w,z]==4-4j and d==288
    assert g[w,w]==g[z,z]==8
    assert (g[w,w]+g[z,z])/2-g[w,z].imag==12
    assert (g[w,w]+g[z,z])/2+g[w,z].imag==4
    print('w=+Z,+X z=+Z,+Y: G=(1-i)/72; quadrature probabilities 1/24 vs 1/72; gap=1/36')
    check((1,3),2)
    print('coverage, duplicate, sign, normalization, reversal and independent Pauli controls passed')
