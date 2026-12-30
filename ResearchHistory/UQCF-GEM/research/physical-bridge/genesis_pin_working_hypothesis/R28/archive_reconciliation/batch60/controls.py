from check import data,original,uncapped,np
out=[]
for name,g in data.groupby('galaxy'):
    g=g.sort_values('Rad').reset_index(drop=True)
    d=original(g.copy())
    o,b=d.Vobs.to_numpy(),d.Vbar.to_numpy()
    g.loc[0,'Vobs']=b[0]
    def gain(v):
        return np.mean((o[1:]-b[1:])**2)**.5-np.mean((o[1:]-v[1:])**2)**.5
    out.append([gain(uncapped(g).Vbridge.to_numpy())]+[gain(b+f*np.maximum(o-b,0)) for f in [.5,.65,1.]])
for label,a in zip(['baseline anchor, uncapped','half','65%','full'],np.array(out).T):
    print(label,round(a.mean(),6),sum(a>1e-8),sum(abs(a)<=1e-8),sum(a< -1e-8))
