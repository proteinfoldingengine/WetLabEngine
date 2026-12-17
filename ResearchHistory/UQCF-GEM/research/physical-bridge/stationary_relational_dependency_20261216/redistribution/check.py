"""Exact sparse rank certificates. Python 3.10+ standard library."""
from pathlib import Path
from hashlib import sha256
from itertools import combinations, product
import runpy
if not __debug__:
    raise RuntimeError("Enable assertions")
p=Path(__file__).resolve().parents[1]/'persistence'/'check.py'
assert sha256(p.read_bytes()).hexdigest()=='b3fbac45074c533cd9a53bda48f3809c34dcc5f7a922e990fde329dd27e3f23c'
old=runpy.run_path(str(p))
ids,L,R,rays,strings,rank=[old[k] for k in ('ids','L','R','rays','strings','lower_rank')]

def test(name,phase,prime,root,twist):
    # Stack each operator's output on the four spanning vectors.
    # No division by the weights of the four rays is needed.
    single={i:{} for i in ids}
    mixed={(i,j):{} for i in ids for j in ids if i!=j}
    for h,ray in enumerate(rays):
        for m,c in ray.items():
            occupied=[i for i in ids if (m>>i)&1]
            for i in occupied:
                extra=twist if i in R and any(t in L for t in occupied) else 0
                v=c*pow(root,phase[m]+extra,prime)%prime
                key=h,m^(1<<i)
                single[i][key]=v
                for j in occupied:
                    if i!=j:
                        mixed[i,j][key]=v
    s=list(single.values())
    t=list(mixed.values())
    r=rank(s,prime)
    assert (rank(t,prime),rank(s+t,prime))==(33,35)
    assert r==(2 if name.startswith('before') else 33)
    # Discover all pairs that can agree after adjustment by mixed terms.
    # The quotient modulo the mixed image has just the two vacuum rows.
    vacuum={i:next(v for (h,m),v in col.items() if not m) for i,col in single.items()}
    possible=[]
    for i,k in combinations(ids,2):
        diff={}
        for site,sign in [(i,1),(k,-1)]:
            for row,v in single[site].items():
                diff[row]=(diff.get(row,0)+sign*v*pow(vacuum[site],-1,prime))%prime
        if any(v and key[1]==0 for key,v in diff.items()):
            continue
        possible.append((i,k))
        for (h,m),v in diff.items():
            if v:
                assert h==3 and m.bit_count()==1
                j=m.bit_length()-1
                col=mixed[i,j]
                assert len(col)==1
                coef=-v*pow(col[h,m],-1,prime)
                assert (v+coef*col[h,m])%prime==0
    assert set(possible)==set(combinations(L,2))|set(combinations(R,2))
    print(name,'| ranks',r,33,35,'| kernel',33-r,1056-33,1089-35,
          '| genuinely mixed',1089-35-(33-r)-(1056-33),'| liftable pairs',len(possible))

for label in ['matched','weight']:
    if label=='matched':
        prime,root,twist=41,3,1
        assert pow(root,4,prime)==prime-1
        phase={m:sum((1-2*(m>>i&1))*(1-2*(m>>j&1)) for i,j in zip(L,R)) for m in strings}
    else:
        prime,root,twist=103,27,0
        assert pow(root,17,prime)==prime-1 and pow(root,2,prime)!=1
        phase={m:sum(i for i in ids if m>>i&1)**2 for m in strings}
    test('before '+label,dict.fromkeys(strings,0),prime,root,twist)
    test('after '+label,phase,prime,root,twist)

# Distinct rank family. Directly enumerate Pauli products up to 9 sites.
for n in range(3,10):
    mask=(1<<n)-1
    parity={m for m in range(1<<n) if m.bit_count()%2==0}
    source={m for m in range(1<<n) if (m&1)==(m>>1&1)}
    def change(m):
        return m^((m>>2).bit_count()%2)
    assert {change(m) for m in source}==parity
    assert all(change(change(m))==m for m in range(1<<n))
    first=min(max((x|z).bit_count(),(x|(z^mask)).bit_count())
              for x,z in product(range(1<<n),repeat=2))
    assert first==(n+1)//2
    print('parity sites',n,'first degree',first)
print('PASS')
