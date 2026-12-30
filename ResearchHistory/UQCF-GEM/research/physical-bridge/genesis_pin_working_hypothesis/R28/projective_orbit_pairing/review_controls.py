from itertools import product, permutations, combinations
# Independent cyclic polynomial implementation: coefficients of 1,w,w^2,
# canonicalized by subtracting coefficient of w^2; exact integers.
def canon(a): return (a[0]-a[2], a[1]-a[2], 0)
def mul(a,b):
    c=[0]*3
    for i,j in product(range(3),repeat=2): c[(i+j)%3]+=a[i]*b[j]
    return canon(c)
def star(a): return canon((a[0],a[2],a[1]))
def norm(a):
    c=mul(a,star(a)); assert c[1]==0
    return c[0]
pts=list(product(range(3),repeat=2))
def gram(w,p,u,v):
    a=[0]*3
    for (x,y),t in zip(w,p): a[(x*(v[0]-u[0])+y*(v[1]-u[1]))%3]+=t
    return canon(a)
for tag,w in [('P',[(0,2),(1,0),(2,0),(0,1)]),('N',[(0,0),(1,0),(2,2),(0,1)])]:
    m=[[gram(w,[1,2,4,16],u,v) for v in pts] for u in pts]
    colors=[[norm(a) for a in row] for row in m]
    assert all(0<colors[i][j]<529 for i,j in combinations(range(9),2))
    # Exhaust all permutations, not assuming coordinates.
    pairlist=list(combinations(range(9),2))
    perms=[p for p in permutations(range(9)) if all(colors[i][j]==colors[p[i]][p[j]] for i,j in pairlist)]
    tri=lambda a,b,c:mul(mul(m[a][b],m[b][c]),m[c][a])
    triples=list(combinations(range(9),3))
    unitary=[p for p in perms if all(tri(i,j,k)==tri(p[i],p[j],p[k]) for i,j,k in triples)]
    anti=[p for p in perms if all(star(tri(i,j,k))==tri(p[i],p[j],p[k]) for i,j,k in triples)]
    trans={tuple(pts.index(((x+a)%3,(y+b)%3)) for x,y in pts) for a,b in pts}
    assert set(unitary)==trans and len(perms)==18 and len(anti)==9 and not set(unitary)&set(anti)
    print(tag,'all permutations',362880,'color',len(perms),'unitary',len(unitary),'antiunitary',len(anti))
# Direct disconnected and nonspanning stabilizer checks over integer vectors.
def scale(d,v): return tuple(a*b for a,b in zip(d,v))
def ray_eq(a,b): return all(a[i]*b[j]==a[j]*b[i] for i,j in combinations(range(4),2))
for d,vs in [((1,1,-1,-1),[(1,0,0,0),(1,1,0,0),(0,0,1,0),(0,0,1,1)]),((1,1,1,-1),[(1,0,0,0),(1,1,0,0),(1,0,1,0)])]:
    assert set(d)=={1,-1} and all(ray_eq(scale(d,v),v) for v in vs)
    assert all(sum(a*a for a in scale(d,v))==sum(a*a for a in v) for v in vs)
print('disconnected and nonspanning non-scalar stabilizers checked directly')
