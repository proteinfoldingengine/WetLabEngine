from itertools import permutations, combinations
import sympy as s
Q=s.Rational
n_cases=n_pairs=n_perm=n_controls=0
for d in (2,3,4,5,9):
    I=s.eye(d); e0=I[:,0]; e1=I[:,1]
    def A(u): return (I-u*u.T)/(d-1)
    B=A(e0)
    U=s.eye(d); U[:2,:2]=s.Matrix([[Q(3,5),-Q(4,5)],[Q(4,5),Q(3,5)]])
    J=s.eye(d); J[:2,:2]=s.Matrix([[0,-1],[1,0]])
    ops=(I,U,J)
    inputs=(e0,e1,(3*e0+4*e1)/5,(3*e0-4*e1)/5)
    assert all(o.T*o==I for o in ops)
    def contrast2(T): return s.trace((T-B)**2)
    for u in inputs:
        X=A(u)
        blocks=[(Q(1,3),o*X*o.T,B) for o in ops]
        assert sum(w*s.trace(T)*s.trace(R) for w,T,R in blocks)==1
        recovered=s.zeros(d)
        for o,(w,T,R) in zip(ops,blocks):
            assert R==B and T==A(o*u)
            assert s.trace(T)==1 and (d-1)*T*T==T and T.rank()==d-1
            r=(e0.T*o*u)[0]**2
            assert contrast2(T)==2*(1-r)/(d-1)**2
            recovered+=w*o.T*T*o
        assert recovered==X
        for p in permutations(range(3)):
            reordered=[blocks[k] for k in p]
            assert sorted(contrast2(T) for _,T,_ in reordered)==sorted(contrast2(T) for _,T,_ in blocks)
            recovered=s.zeros(d)
            for k,(w,T,R) in zip(p,reordered): recovered+=w*ops[k].T*T*ops[k]
            assert recovered==X
            n_perm+=1
        identical=[X for _ in ops]
        assert len(set(contrast2(T) for T in identical))==1
        assert [(w,T,R) for w,T,R in blocks]==blocks  # identity on already present joint state
        n_controls+=2; n_cases+=1
    strict=[contrast2(o*B*o.T) for o in ops]
    assert strict==[0,Q(32,25)/(d-1)**2,Q(2)/(d-1)**2]
    assert strict[0]<strict[1]<strict[2]
    n_controls+=1
    for u,v in combinations(inputs,2):
        H=A(u)-A(v)
        r=(u.T*v)[0]**2
        assert s.trace(H**2)==2*(1-r)/(d-1)**2
        assert H.rank()<=2 and s.trace(H)==0
        for o in ops:
            K=o*H*o.T
            assert s.trace(K**2)==s.trace(H**2) and K.rank()==H.rank()
        n_pairs+=1
print(f'exact dimension/input cases={n_cases}; input-pair checks={n_pairs}; permutation checks={n_perm}; controls={n_controls}; failures=0')
