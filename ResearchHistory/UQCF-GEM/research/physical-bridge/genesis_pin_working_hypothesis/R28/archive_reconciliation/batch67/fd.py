"""Numerical cross-check, independent of the analytical gradient formula."""
from pathlib import Path
exec(Path(__file__).with_name('state67.py').read_text().split("def capture")[0])
for b in [3.2,3.4]:
    r=np.linspace(.1,.12,300)
    x=np.column_stack([r,np.zeros(300)])
    y=np.ones(600)
    v=x/.01-.005*force(x,y[:300],y[300:],b)
    def outputs(t):
        first=step((x,v,t[:300],t[300:]),b)
        second=step(first,b)
        return np.r_[np.linalg.norm(first[0],axis=1),np.linalg.norm(second[0],axis=1)]
    def diff(h):
        return np.stack([(outputs(y+d)-outputs(y-d))/(2*h) for d in h*np.eye(600)],axis=1)
    J=diff(1e-5)
    s=np.linalg.svd(J,compute_uv=False)
    change=np.linalg.norm(J-diff(2e-5),ord='fro')
    print(b,'rank',np.linalg.matrix_rank(J),'extreme singular values',s[0],s[-1],'step sensitivity',change)
    assert change<s[-1]/100
