"""Stationary constructions, unsigned Gram check, controls and rejection tests."""
from sympy import Matrix, eye, diag, I
from census import LABELS, A, B, s, packet, combinations, product, BASE, census
from separate import weak
from independent import canonical, original_orbit


def global_signs(values):
    M=eye(4)
    for (i,j),v in zip(s.EDGES,values):
        M[i,j]=M[j,i]=-abs(v)
    results=[]
    for bits in product((1,-1),repeat=3):
        for (i,j),sign in zip(s.EDGES[3:],bits):
            M[i,j]=M[j,i]=sign*abs(M[i,j])
        results.append((M.det()*2025,bits))
    assert sorted(d for d,b in results)==[-1568,-1056,-576,-528,0,192,352,480]
    return [b for d,b in results if d==0]


def check(rows,expected,base=BASE,coverage=40):
    assert base==BASE and coverage==len(rows)==40
    assert len(set(rows))==len(rows) and sorted(rows)==expected


def reject(*args,**kw):
    try:
        check(*args,**kw)
    except AssertionError:
        return
    raise AssertionError('mutation accepted')


def ray(v,b):
    x=v[2*b:2*b+1,2*b:2*b+2]
    return s.reduce_matrix(x.H*x)


def main():
    assert global_signs(A)==[(1,1,-1)] and global_signs(B)==[(-1,1,1)]
    print('Global signs from absolute dots with negative center edges',global_signs(A),global_signs(B))
    data=set()
    for k in LABELS:
        _,c=census(k)
        _,w=weak(k)
        assert canonical(c)==canonical(original_orbit(k))
        data |= w
    r=canonical(data)
    check(r,r)
    reject(r[:-1],r)
    reject(r+[r[0]],r)
    reject([r[1]]+r[1:],r)
    reject([(4,*r[0][1:])]+r[1:],r)
    reject([(*r[0][:2],(1,-1))]+r[1:],r)
    reject(r,r,coverage=39)
    reject(r,r,base='0'*40)
    print('Seven key, coverage and provenance mutations rejected')
    faces={}
    for subset,(o,) in s.classify().items():
        f=s.make_face(subset,o)
        k,=set(LABELS)-set(f)
        faces[k]=f
    native={i:diag(*(s.normalized(s.frame(g[i])) for g in s.FRAMES)) for i in LABELS}
    s.check_stationary(native)
    J=Matrix([[0,1],[-1,0]])
    for k,face in sorted(faces.items()):
        bits=((0,0),(1,0),(1,1),(0,1))[k]
        right=diag(*(J if bit else eye(2) for bit in bits))
        out={i:s.reduce_matrix(v*right) for i,v in face.items()}
        s.check_stationary(out)
        for i,j in combinations(sorted(face),2):
            assert s.equal(s.overlap(out,i,j),s.overlap(face,i,j))
        for i,v in out.items():
            for b,bit in enumerate(bits):
                P=ray(native[i],b)
                assert s.equal(ray(v,b),eye(2)-P if bit else P)
        for i,v in face.items():
            aligned={j:s.reduce_matrix(w*v.H) for j,w in face.items()}
            assert s.equal(aligned[i],eye(4))
            s.check_stationary(aligned)
            for a,b in combinations(sorted(face),2):
                assert s.equal(s.overlap(face,a,b),s.overlap(aligned,a,b))
    print('Common axes with relative flips 0 1 0 1 and all 12 single-role alignments passed')
    for e,(i,j) in enumerate(s.EDGES):
        M=s.overlap(native,i,j)
        pairs=[]
        for r,c in s.BITS:
            pairs.append(tuple(s.simplify((z*z.conjugate()).expand()) for z in (M[r,c],M[2+r,2+c])))
        assert sorted(pairs)==sorted((a,b) for a,b,p in packet(e))
    print('One common set of four operators retains all paired magnitudes without the phase data')
    # A nontrivial relative scalar preserves the density. Identity preserves all operators too.
    for V in (eye(4),diag(1,1,I,I)):
        assert V*s.RHO*V.H==s.RHO and V.H*V==V*V.H==eye(4)
    print('Stationary identity and silent relative phase controls passed')


if __name__=='__main__':
    main()
