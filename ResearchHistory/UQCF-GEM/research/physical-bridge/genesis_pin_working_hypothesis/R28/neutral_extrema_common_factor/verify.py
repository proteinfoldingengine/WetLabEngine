#!/usr/bin/env python3
"""Independent scalar reconstruction of canonical NECF records."""
import json,sys
from fractions import Fraction as F
def universe():
    rows=[]
    for g in (1,-1):
        for q in (F(1,6),F(1,4),F(1,3)):
            sr=-q/(1-q);si=F(g,3)/(1-q)
            d2=1-sr*sr-si*si;n2=2*(1+sr);c2=q*(1-q);T2=F(8,9)
            t2=4*c2*d2/(n2*T2);assert 0<t2<1
            for j in (0,1):
                for v in (0,1):
                    rows.append({"g":g,"q":str(q),"jflip":j,"vflip":v,"overlap_bias2":str(t2),"bias_sign":(-1)**(j+v)})
    return rows
def check(r):assert r==universe()
if __name__=="__main__":
    data=json.load(open(sys.argv[1]));check(data)
    corrupt=[data[:-1],data+[data[0]],data[:1]+data[:1]+data[2:],[dict(data[0],overlap_bias2="0")]+data[1:]]
    for r in corrupt:
        try:check(r)
        except AssertionError:pass
        else:raise AssertionError("bad universe accepted")
    print("24 exact scalar records match; 4 corrupt universes rejected")
