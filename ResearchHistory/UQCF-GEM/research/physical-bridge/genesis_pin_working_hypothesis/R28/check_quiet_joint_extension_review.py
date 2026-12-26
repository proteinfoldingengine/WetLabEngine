"""Coordinator corroboration independent of the author matrix checker.
Block-vector substitution in z,x,u coordinates; no RNG."""
import sympy as s
from fractions import Fraction
from hashlib import sha256
# Active hidden coefficient in Kx times <d|n>:
a,b,c=s.symbols("a b c",complex=True)
z,x,u=s.eye(3).columnspace()
d=(x+u)/s.sqrt(2)
n=(z+x+u)/s.sqrt(3)
q=s.Matrix([a,b,c])
k=(s.eye(3)+q*q.conjugate().T)/s.sqrt(2)
assert s.simplify((z.T*k*x)[0]*(d.T*n)[0]-a*s.conjugate(b)/s.sqrt(3))==0
assert (d.T*z)[0]==0
# Route blocks on missing ray: vector amplitudes with old u, divided by 3.
weights=[s.simplify((u.T*v)[0]**2/3) for v in (x,d,u)]
assert weights==[0,s.Rational(1,6),s.Rational(1,3)]
# Positive original prior and exact focus normalizer from expectations.
Bxx=Fraction(9,14)
D=(1+3*Bxx/2)/2
assert D==Fraction(55,56)
hidden=Bxx/(12*D)
hits=[hidden*Fraction(w) for w in weights]
assert hits==[0,Fraction(1,110),Fraction(1,55)]
# Unread source: old d occupation 2 Bxx/3; z pointer weight 1/3;
# added mixed component weight 1/8, no raw hidden ray.
hidden_unread=Bxx/36
assert [hidden_unread*Fraction(w) for w in weights]==[0,Fraction(1,336),Fraction(1,168)]
# Archived quiet: pointer u block I contributes first logical weight Bxx;
# pointer x block move(n,z) contributes second logical weight (1-Bxx).
# Both have old-u intensity 1/3 and cross-pointer terms vanish for F.
# Quiet normalization includes the raw pointer coherence -1/7.
Dquiet=(1+3*Fraction(5,14))/2
arch=(Bxx+(1-Bxx))*Fraction(1,8)*Fraction(1,9)/Dquiet
assert arch==Fraction(7,522)
print("corroborated symbolic missing amplitude; exact effect eigenweights; focus, unread and archived false hit")
