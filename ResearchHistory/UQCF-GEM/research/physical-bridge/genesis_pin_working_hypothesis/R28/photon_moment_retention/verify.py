"""Exact lower bounds for the source-pinned heralded photon moment example."""
from fractions import Fraction as Q

# Zenodo 4381767 Figure3_data.csv, nominal input mean 0.202.
# The decimal strings below are the plotted precision of the released row.
incoming, tagged_given_nonvacuum, _, h, h_err, mu, mu_err, g2, g2_err = map(Q, (
    ".202", ".771", ".022", ".150", ".004", ".561", ".031", ".086", ".086",
))
assert incoming == Q(101,500) and tagged_given_nonvacuum == Q(771,1000)
nu = g2 * mu**2

def moments(p):
    return (sum(n*x for n,x in p.items()), sum(n*(n-1)*x for n,x in p.items()))

def completion(k):
    pk = nu / (k*(k-1))
    p1 = mu - nu/(k-1)
    return {0: 1-p1-pk, 1: p1, k:pk}

for k in (2, 3, 100):
    p = completion(k)
    assert sum(p.values()) == 1 and min(p.values()) >= 0
    assert moments(p) == (mu, nu)
    assert p[1] >= mu-nu
assert completion(2)[1] == mu-nu < completion(3)[1] < completion(100)[1] < mu

only_mean = {0: 1-mu/2, 2: mu/2}
assert moments(only_mean) == (mu,mu) and only_mean.get(1,0) == 0
assert moments(only_mean)[1]/mu**2 > 1
assert Q(0) < h < 1
lower = mu - nu
print("rounded source row", incoming, h, mu, g2)
print("sharp conditional occupation floor", lower, f"{float(lower):.9f}")
print("sharp simultaneous-herald floor", h*lower, f"{float(h*lower):.9f}")
# Independently crossed DESCRIPTIVE error endpoints, no joint coverage claim.
m0, m1, G, H = mu-mu_err, mu+mu_err, g2+g2_err, h-h_err
assert 2*G*m1 < 1 and H > 0
L = m0 - G*m0**2
print("descriptive box floors", f"{float(L):.9f}", f"{float(H*L):.9f}")
# A count of photons in a supplied desired polarization lowers the same
# single-photon-plus-polarization event. Exhaust the small operator eigenbasis.
for n in range(9):
    for good in range(n+1):
        assert int(n==1 and good==1) >= good - n*(n-1)
