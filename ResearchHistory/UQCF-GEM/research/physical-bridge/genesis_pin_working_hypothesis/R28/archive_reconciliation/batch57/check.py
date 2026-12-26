from fractions import Fraction as F
# Encode each Pauli by two four-bit masks, all Y = 255.
def sign(a,b):
    return (-1)**(((a>>4 & b) ^ (b>>4 & a)).bit_count())
for t in range(21):
    for l in range(21):
        gains=[20]+[l]*254+[t]
        weights=[sum(sign(e,j)*v for j,v in enumerate(gains)) for e in range(256)]
        assert sum(weights)==5120
        assert (min(weights)>=0)==(2*l<=20+t)
        if (t,l)==(0,10):
            assert weights.count(0)==127 and weights.count(20)==128 and weights[0]==2560
            for a in (F(0),F(1,2),F(1)):
                prob=(1+a/2)/2
                assert 2*prob-2*(1-prob)==a
                assert 4-a*a-(1-a*a)==3
print("441 exact sign-transform checks. At parity erasure and half gain, 129 positive weights. Added single-shot variance 3.")
