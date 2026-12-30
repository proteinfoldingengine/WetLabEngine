"""Follow-up to Batch 81. Python 3.10+. Keep check81.py alongside this file."""
from collections import Counter
from check81 import build, degrees, closure


def compare(k,t):
    V,G,H,B,_,_ = build(k,t)
    R = closure(V,B)
    assert R == closure(V,G) == closure(V,H)
    def two(E):
        deg = degrees(V,E)
        # Ordered pairs include both orientations and all nonedges.
        return Counter((deg[x],deg[y],(x,y) in E,(y,x) in E,
                        (x,y) in R,(y,x) in R) for x in V for y in V if x!=y)
    assert two(G) == two(H)
    def between(E):
        return sum((x,z) in R and (z,y) in R for x,y in E for z in V)
    p,q = between(G),between(H)
    assert p==2*t+1 and q-p==(t+1)*(k-1)
    return p,q


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    for k in range(2,11):
        for t in range(1,6):
            p,q = compare(k,t)
            if t==2:
                print('k',k,'t',t,'G',p,'H',q)
    print('45 pairs passed')
