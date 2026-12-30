#!/usr/bin/env python3
"""Independent rational scalar universe verifier; does not import matrix generator."""
from fractions import Fraction as F
import hashlib,json,sys
from itertools import product
def universe():
    records=[]
    for sign,q,pattern,mode in product((1,-1),(F(1,6),F(1,4),F(1,3)),("single","unequal","zero_split"),("J","V")):
        # Re s=-q/(1-q), |s|²=(q²+1/9)/(1-q)².
        d2=1-(q*q+F(1,9))/(1-q)**2
        normw2=2*(1-q/(1-q))
        c2=q*(1-q); A2=(1-q)**2*d2; T2=F(8,9)
        C2=4*c2*d2/normw2
        j2,v2=(T2,c2*c2*d2/T2) if mode=="J" else (max(A2,C2),c2*normw2/4)
        assert max(A2,C2)<T2 and c2*c2*d2/T2<c2*normw2/4
        records.append({"g":sign,"q":str(q),"pattern":pattern,"mode":mode,"outcomes":{"single":2,"unequal":3,"zero_split":6}[pattern],"joint2":str(j2),"visibility2":str(v2)})
    return records
def verify(candidate):
    expected=universe()
    assert candidate==expected
def main():
    raw=open(sys.argv[1],"rb").read(); rows=json.loads(raw);verify(rows)
    bad=[rows[:-1],rows+[rows[-1]],rows[:-1]+[rows[0]], [dict(rows[0],joint2="0")]+rows[1:]]
    for b in bad:
        try:verify(b)
        except AssertionError:pass
        else:raise AssertionError("damaged universe accepted")
    print("independent scalar universe",len(rows),"matching records; 4 corrupted universes rejected; sha256",hashlib.sha256(raw).hexdigest())
if __name__=="__main__":main()
