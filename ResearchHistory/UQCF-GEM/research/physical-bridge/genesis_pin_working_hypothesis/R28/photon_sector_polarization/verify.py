from fractions import Fraction as Q

def model(mu, nu, eta, d, r):
    mass = (1-mu+nu/2, mu-nu, nu/2)
    B = d*mass[0]+mass[2]
    gamma = eta*mass[1]/(eta*mass[1]+B)
    return gamma, (max(Q(0),(r-1+gamma)/gamma),min(Q(1),r/gamma))

def nearest(I,J):
    if I[1] < J[0]:
        return I[1],J[0]
    if J[1] < I[0]:
        return I[0],J[1]
    x=max(I[0],J[0])
    return x,x

def witness(g,r,x):
    if g==1:
        assert x==r
    else:
        nuisance=(r-g*x)/(1-g)
        assert 0<=nuisance<=1
        assert g*x+(1-g)*nuisance==r

mu = Q(".561")
nu = Q(".086")*mu**2
r,s = Q(".940"),Q(".031")
errors = 1-r+s
threshold = errors*nu/(2*(mu-nu)*(1-errors))
print("hypothetical paired central-value threshold", threshold, f"{float(threshold):.12f}")
for eta,d in ((threshold/2,Q(0)),(threshold,Q(0)),(Q(1,10),Q(0)),(Q(1,10),Q(1,50)),(Q(1,5),Q(0))):
    g,I=model(mu,nu,eta,d,r)
    w,J=model(mu,nu,eta,d,s)
    x,y=nearest(I,J)
    witness(g,r,x)
    witness(w,s,y)
    gap=abs(x-y)
    assert gap==max(Q(0),1-(1-r)/g-s/w)
    if d==0:
        assert (gap>0)==(eta>threshold)
    print("eta",eta,"vacuum cap",d,"gap",gap,f"{float(gap):.12f}")
g,I=model(Q(".4"),Q(0),Q(".7"),Q(0),r)
assert g==1 and I==(r,r)
assert Q(1,4)*r+Q(1,4)*(1-r)==Q(1,4)
assert Q(1,4)*s+Q(1,4)*(1-s)==Q(1,4)
print("identical state with preparation-specific effects, different accepted frequencies")
