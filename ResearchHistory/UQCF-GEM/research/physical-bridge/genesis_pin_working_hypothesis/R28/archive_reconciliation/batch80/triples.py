from check80 import *
def count(E):
    G=[H[i]|{b for a,b in E if a==i} for i in V]
    bins=[0]*8
    for i,j,k in combinations(V,3):
        bins[4*(j in G[i])+2*(k in G[i])+(k in G[j])]+=1
    return [bins[0],bins[1]+bins[2]+bins[4],bins[3],bins[5],bins[6],bins[7]]
for E in (A,B,C,D):
    print(count(E))

# Additional coordinator check on Grok's control
for E in ({(128,255),(9,273)},{(128,273),(9,255)}):
    G=[H[i]|{b for a,b in E if a==i} for i in V]
    print(verify(E),sum(len(G[k]) for r in G for j in r for k in G[j]))
