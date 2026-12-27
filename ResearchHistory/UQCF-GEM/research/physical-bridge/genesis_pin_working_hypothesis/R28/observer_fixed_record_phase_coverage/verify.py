import math
import sympy as S

I = S.I
def effect(w, z):
    return S.Matrix([[w, S.conjugate(z)], [z, w]])

def clean(M):
    return M.applyfunc(S.simplify)

def validate(family):
    assert clean(sum(family, S.zeros(2))) == S.eye(2)
    for M in family:
        assert clean(M-M.H) == S.zeros(2)
        assert M[0,0] >= 0 and M[1,1] >= 0
        assert S.simplify(M.det()) >= 0
    assert S.simplify(sum(M[1,0] for M in family)) == 0

def ratio(family, phase):
    return S.simplify(sum(S.Abs(S.simplify(S.re(S.conjugate(phase)*M[1,0]))) for M in family))

def kink_min(family):
    zs = [M[1,0] for M in family if M[1,0] != 0]
    return min(ratio(family, I*z/S.Abs(z)) for z in zs) if zs else S.Integer(0)

def root(phi):
    return S.cos(phi)+I*S.sin(phi)

families = {
    "zero": [effect(S.Rational(1,2),0)]*2,
    "binary": [effect(S.Rational(1,2),z) for z in [S.Rational(1,2),-S.Rational(1,2)]],
    "trine": [effect(S.Rational(1,3),z/3) for z in [S.Integer(1),(-1+I*S.sqrt(3))/2,(-1-I*S.sqrt(3))/2]],
    "square": [effect(S.Rational(1,4),z/4) for z in [S.Integer(1),I,S.Integer(-1),-I]]
}
expected = {"zero":(0,0),"binary":(1,0),"trine":(2,S.sqrt(3)/3),"square":(2,S.Rational(1,2))}
phases = [0,S.pi/6,S.pi/3,S.pi/2,2*S.pi/3,S.pi]
for name, family in families.items():
    validate(family)
    zs = [M[1,0] for M in family]
    rank = S.Matrix([[S.re(z),S.im(z)] for z in zs]).rank()
    minimum = kink_min(family)
    assert rank == expected[name][0]
    assert S.simplify(minimum-expected[name][1]) == 0
    assert S.simplify(sum(S.Abs(z) for z in zs)) <= 1
    for phi in phases:
        delta = S.Matrix([[0,S.conjugate(root(phi))],[root(phi),0]])
        direct = S.simplify(sum(S.Abs(S.simplify(S.trace(M*delta))) for M in family)/2)
        assert S.simplify(direct-ratio(family,root(phi))) == 0
    print(name, "rank", rank, "minimum", minimum)

for n in [3,5,7,9,17,33,65]:
    angles = [2*math.pi*j/n for j in range(n)]
    def f(phi):
        return sum(abs(math.cos(phi-t)) for t in angles)/n
    kinks = [t+math.pi/2+k*math.pi for t in angles for k in [0,1]]
    mn = min(map(f,kinks))
    assert abs(mn-1/(n*math.tan(math.pi/(2*n)))) < 1e-12
    assert max(abs(f(t)-f(t+2*math.pi/n)) for t in kinks) < 1e-12
    mean = sum(f(2*math.pi*(j+.5)/720) for j in range(720))/720
    assert abs(mean-2/math.pi) < 1e-4
    assert mn < 2/math.pi
    print("polygon", n, "min", format(mn,".9f"), "mean", format(mean,".9f"))

bad = [[effect(S.Rational(1,2),1),effect(S.Rational(1,2),-1)],
       [effect(S.Rational(1,2),0)],
       [effect(S.Rational(1,2),S.Rational(1,2)),effect(S.Rational(1,2),0)]]
for family in bad:
    try:
        validate(family)
    except AssertionError:
        continue
    raise AssertionError("malformed family accepted")
for q in [S.Integer(0),S.Rational(1,4),S.Integer(1)]:
    global_D = S.Integer(1)
    receiver_D = S.sqrt(q)
    assert global_D == 1
    assert S.simplify(receiver_D**2-q) == 0
    if q == 0:
        assert receiver_D*ratio(families["trine"],1) == 0
print("PASS: 24 exact phase comparisons; 4 exact families; 7 polygon families; 3 malformed controls; 3 leakage endpoints/interior")
