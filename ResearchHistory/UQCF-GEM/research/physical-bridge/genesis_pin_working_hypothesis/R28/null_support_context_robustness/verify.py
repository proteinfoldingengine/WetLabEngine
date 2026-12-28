import json,sys
from fractions import Fraction as F
from itertools import product
def expected():
 rows=[]
 for d,c,t in product([F(9,25),F(16,25),F(25,169)],[F(1),F(9,25),F(25,169)],[F(0),F(1,2),F(1)]):
  q=F(9,25)*(1-d);g=F(-7,25);eta2=d*(1-d)
  rows.append(list(map(str,(d,c,t,q,g,2*q*d,2*c*eta2,c*eta2,t*t*c*c*eta2,(1-t)**2*c*c*eta2))))
 return rows
rows=json.load(open(sys.argv[1]));exp=expected()
def valid(x):return x==exp
assert valid(rows)
for corrupt in [rows[:-1],rows+[rows[0]],[rows[1]]+rows[1:],[[*rows[0][:-1],"99"]]+rows[1:]]:
 assert not valid(corrupt)
print("PASS",len(rows),"exact ordered rows, four corrupted universes rejected")
