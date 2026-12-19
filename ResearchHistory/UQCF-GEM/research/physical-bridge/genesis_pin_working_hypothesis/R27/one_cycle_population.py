"""R27. A regular family with one fixed signed cycle enters the old gap."""
from population_arc import (B, point, const, plus, times, scale, add, sub, mul,
                            cayley, minus, ii, ROOT, EDGES, LEVELS, dot, frame,
                            cm, both, bar, conj, size, square, np, isum, neg)

def evaluate(radius):
    # Floating searches proposed this center. Verification uses integer boxes.
    seed = [280919644220,92287018217871,-25042916988454,
            4786799697256,-24742994395790,100921681209016]
    centers = [n*B//10**14 for n in seed]
    values = [cayley((c-radius,c+radius)) for c in centers]
    v = [r[0] for r in values]
    d = [r[1] for r in values]
    rays = [(ROOT,ROOT),(v[0],minus(v[1])),(ii(v[2]),v[3]),(ii(v[4]),minus(v[5]))]
    links,derivatives,F,J = [],[],[],[]
    # k=2 so the scaled sector weights are 56,6,10.
    for (i,j),target in zip(EDGES[:5],LEVELS[:5]):
        x,y = both(bar(rays[i]),rays[j])
        u = plus((point(56),point(0)),plus(scale(point(6),x),scale(point(10),y)))
        D = [scale(times((j==h//2+1)-(i==h//2+1), d[h]),
                   ii(scale(point((6,10)[h%2]),(x,y)[h%2]))) for h in range(6)]
        links.append(u)
        derivatives.append(D)
        F.append(sub(add(square(u[0]),square(u[1])),point(target)))
        J.append([times(2,cm(conj(u),z)[0]) for z in D])
    a,b,c = links[0],links[3],conj(links[1])
    C = cm(cm(a,b),c)
    assert C[0][0]>0
    F.append(sub(C[1],point(1860)))
    J.append([isum([cm(cm(da,b),c)[1],cm(cm(a,db),c)[1],cm(cm(a,b),conj(dc))[1]])
              for da,db,dc in zip(derivatives[0],derivatives[3],derivatives[1])])
    return F,J,rays

def det(rays,h):
    # det(1000 S - h I). Ascertain signs on either side of the middle root.
    u,v,w,p = frame(*rays[1:])
    a,b,c = 224000-h,24000-h,40000-h
    return isum([point(a*b*c), times(2*56*6*10*1000**3,p),
                 times(-a*6*10*10**6,w),times(-b*56*10*10**6,v),
                 times(-c*56*6*10**6,u)])

def verify():
    F,J,_ = evaluate(0)
    radius = B//10**10
    _,H,rays = evaluate(radius)
    A = np.linalg.inv([[(a+b)/(2*B) for a,b in row] for row in J])
    for i,row in enumerate(A):
        coeffs = [const(int(t*B)) for t in row]
        q = sum(size(sub(point(int(i==j)),dot(coeffs,col))) for j,col in enumerate(zip(*H)))
        assert size(dot(coeffs,F))*B + q*radius < B*radius
    # At k=2 all three diagonal entries exceed 20. To locate the middle
    # root use opposite signs plus the largest eigenvalue >=224.
    assert det(rays,20021)[1]<0 and det(rays,20022)[0]>0
    print("One signed cycle, k=2, middle eigenvalue in (20.021,20.022), nonsingular.")
if __name__ == "__main__":
    verify()
