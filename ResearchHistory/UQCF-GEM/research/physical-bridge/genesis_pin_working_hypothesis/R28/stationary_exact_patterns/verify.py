from itertools import combinations
from sympy import Matrix, eye, zeros, I, Rational, diag, expand, expand_complex


def vec(A):
    return Matrix(list(A))


def closure(gens, n):
    basis = [eye(n)]
    for B in basis:
        for A in gens:
            C = (B*A).applyfunc(expand)
            if Matrix.hstack(*(vec(X) for X in basis), vec(C)).to_DM().rank() > len(basis):
                basis.append(C)
    return Matrix.hstack(*(vec(X) for X in basis))


def comm(A, B):
    return (A*B-B*A).applyfunc(expand)


def hermitian_commutant(gens, n):
    units = [zeros(n) for _ in range(n*n)]
    for k, E in enumerate(units):
        E[k//n,k%n] = 1
    equations = Matrix.vstack(*(Matrix.hstack(*(vec(comm(E,A)) for E in units)) for A in gens))
    hs = []
    for v in equations.nullspace():
        X = Matrix(n,n,list(v))
        hs += [Y for Y in (X+X.H, I*(X-X.H)) if Y != zeros(n)]
    return hs


def choose(hs, records, n):
    if not records:
        return zeros(n)
    for t in range(len(records)*(len(hs)-1)+1):
        H = sum((t**j * B for j,B in enumerate(hs)), zeros(n))
        if all(comm(H,A) != zeros(n) for A in records):
            return H
    raise AssertionError('polynomial bound failed')


def run():
    patterns = checks = rejected = cayley = recovery = relabel = 0
    for n in (2,3):
        e = [eye(n)[:,j] for j in range(n)]
        rays = e + [e[0]+e[1],e[0]-e[1],e[0]+I*e[1]]
        if n == 3:
            rays += [e[1]+e[2]]
        ps = [v*v.H/(v.H*v)[0] for v in rays]
        # Bounded family: all fixed subsets through size two, plus full set.
        subsets = [s for k in range(3) for s in combinations(range(len(ps)),k)] + [tuple(range(len(ps)))]
        for rho in (eye(n)/n, diag(*range(1,n+1))/sum(range(1,n+1)), diag(1,*([0]*(n-1)))):
            for s in subsets:
                gens = [rho]+[ps[j] for j in s]
                B = closure(gens,n)
                hs = hermitian_commutant(gens,n)
                fixed = tuple(j for j,P in enumerate(ps) if all(comm(H,P)==zeros(n) for H in hs))
                via_words = tuple(j for j,P in enumerate(ps) if Matrix.hstack(B,vec(P)).to_DM().rank()==B.cols)
                assert fixed == via_words
                checks += len(ps)
                if fixed != s:
                    rejected += 1
                H = choose(hs,[P for j,P in enumerate(ps) if j not in fixed],n)
                assert H == H.H and comm(H,rho)==zeros(n)
                assert tuple(j for j,P in enumerate(ps) if comm(H,P)==zeros(n)) == fixed
                patterns += 1
                if not s:
                    for a in (Rational(1,10),Rational(1,100)):
                        U = (eye(n)+I*a*H)*(eye(n)-I*a*H).inv()
                        U = U.applyfunc(expand_complex).applyfunc(expand)
                        assert (U.H*U-eye(n)).applyfunc(expand_complex).applyfunc(expand)==zeros(n)
                        assert (U*rho*U.H-rho).applyfunc(expand_complex).applyfunc(expand)==zeros(n)
                        assert tuple(j for j,P in enumerate(ps) if comm(U,P).applyfunc(expand_complex).applyfunc(expand)==zeros(n)) == fixed
                        cayley += 1
                if not s:
                    U = (eye(n)+I*H)*(eye(n)-I*H).inv()
                    for j in range(n):
                        for k in range(n):
                            E = e[j]*e[k].H
                            assert (U.H*(U*E*U.H)*U-E).applyfunc(expand_complex).applyfunc(expand)==zeros(n)
                            recovery += 1
                    V = eye(n)[::-1,:]
                    assert tuple(j for j,P in enumerate(ps) if comm(V*H*V.H,V*P*V.H)==zeros(n))==fixed
                    relabel += 1
                assert all(eye(n)*P*eye(n)==P for P in ps)
    print(f'patterns={patterns} closure_record_checks={checks} nonclosed_requests={rejected} cayley={cayley} matrix_units={recovery} relabelings={relabel}')


if __name__ == '__main__':
    run()
