"""Independent checks of the saved A matrices, with no builder imports."""
import sys
if not __debug__:
    raise SystemExit("Refusing optimized Python")
import numpy as np
from pathlib import Path
from decimal import Decimal as D, getcontext
import itertools, json, argparse, hashlib
getcontext().prec=90
root=Path(__file__).resolve().parent
gvals=dict(zip(['J:g=0','J:g=1/4','J:g=1/2','J:g=3/4','J:g=1-2^-52','J:g=1'],
               [D(0),D(1)/4,D(1)/2,D(3)/4,D(1)-D(2)**(-52),D(1)]))
others=['Q','I','halfI','closure']
cases={b+'/'+f for b in ('archived','numpy','mp80','structured')
        for f in list(gvals)+([] if b=='structured' else others)}
tol=2e-12

def require(ok,reason):
    if not ok: raise ValueError(reason)

def ideal(f):
    n=2 if f=='closure' else 9
    I=np.eye(n)
    if f in gvals:
        g=gvals[f]
        M=np.zeros((9,9))
        Din=I.copy()
        Dout=I.copy()
        for i in range(3):
            jj=[3*i+j for j in range(3) if j!=i]
            M[jj,4*i]=float((g/2).sqrt())
            Din[4*i,4*i]=float((1-g).sqrt())
            for j in jj:
                for k in jj:
                    Dout[j,k]=float(((1-g).sqrt()+(1 if j==k else -1))/2)
    elif f=='Q':
        M=I.copy()
        M[[0,4,8],[0,4,8]]=0
        Din=Dout=I-M
    elif f in ('I','halfI'):
        M=I if f=='I' else I/2
        Din=Dout=I*(0 if f=='I' else float(D(3).sqrt()/2))
    else:
        M=np.array([[.5,-1/3],[0,2/3]])
        def sqrt_from_spectrum(X):
            lam,V=np.linalg.eigh(X)
            return (V*np.sqrt(lam))@V.T
        Din=sqrt_from_spectrum(I-M.T@M)
        Dout=sqrt_from_spectrum(I-M@M.T)
    J=np.zeros((2*n,2*n))
    S=np.zeros((3*n,3*n))
    for j in range(n):
        J[:n,j]=M[:,j]
        J[n:,j]=Din[:,j]
        J[:n,j+n]=Dout[:,j]
        J[n:,j+n]=-M[j]
        S[2*n+j,j]=1
        S[:n,j+n]=Din[:,j]
        S[n:2*n,j+n]=M[:,j]
        S[:n,j+2*n]=-M[j]
        S[n:2*n,j+2*n]=Dout[:,j]
    return M,J,S

def check(row):
    k=row['id']
    fam,f=k.split('/',1)
    Mi,Ui,Si=ideal(f)
    n=len(Mi)
    I=np.eye(n)
    M,U,S,Di,Do=[np.asarray(row[s],dtype=float) for s in ('M','julia','shift','D_in','D_out')]
    require(all(np.isfinite(z).all() for z in [M,U,S,Di,Do]),'nonfinite entry')
    require(np.linalg.norm(M-Mi)<2e-15,'wrong contraction')
    e={}
    def err(name,x):
        e[name]=float(np.linalg.norm(x))
    err('layoutU',U-np.block([[M,Do],[Di,-M.T]]))
    Z=np.zeros_like(I)
    err('layoutS',S-np.block([[Z,Di,-M.T],[Z,M,Do],[I,Z,Z]]))
    err('input_square',Di@Di+M.T@M-I)
    err('output_square',Do@Do+M@M.T-I)
    err('intertwining',Do@M-M@Di)
    for tag,Dx in [('in',Di),('out',Do)]:
        err(tag+'/hermitian',Dx-Dx.T)
        err(tag+'/positive',min(0.0,np.linalg.eigvalsh(Dx)[0]))
    for tag,W,center in [('julia',U,0),('shift',S,n)]:
        err(tag+'/unitarity',W.T@W-np.eye(len(W)))
        if n!=9: continue
        imp=W[:,center:center+n].reshape(-1,n,n)
        mid=center//n
        off=[i for i in range(9) if i%4!=0]
        hits=[0,4,8]
        p=float(gvals.get(f,0))
        b=1.0 if f in gvals else .75 if f=='halfI' else 0.0
        for i,h in enumerate(hits):
            err(tag+f'/repair{i}',(imp[:,off,h]**2).sum()-p)
        err(tag+'/a',(imp[:,hits,:][:,:,off]**2).sum()/6)
        err(tag+'/b',1-(imp[mid][:,off]**2).sum()/6-b)
        for x,y in itertools.product(off,repeat=2):
            check=imp[:,:,x].T@imp[:,:,y]
            check[x,y]-=1
            err(tag+f'/quiet/{x}/{y}',check)
        for i in range(3):
            mask=(np.arange(len(W))%9//3==i).astype(float)
            err(tag+f'/pointer{i}',W*(mask[:,None]-mask[None,:]))
        for perm in itertools.permutations(range(3)):
            index=[9*b0+3*perm[r]+perm[c] for b0 in range(len(W)//9) for r in range(3) for c in range(3)]
            err(tag+'/perm/'+''.join(map(str,perm)), W[np.ix_(index,index)]-W)
        if tag=='julia' and f in gvals:
            err(tag+'/reuse',((U@W[:,off])[[0,4,8,9,13,17]]**2).sum()/6-p/2)
    dev=max(float(np.linalg.norm(U-Ui)),float(np.linalg.norm(S-Si)))
    result=dict(id=k,max_gate=max(e.values()),failed={a:b for a,b in e.items() if b>tol},
                ideal_error=dev,strict=dev<=tol,original=dev<=1e-7,checks=len(e))
    require(row['passes_strict']==result['strict'],k+' strict status mismatch')
    require(row['passes_original']==result['original'],k+' operator status mismatch')
    require(row['passes_gates']==(not result['failed']),k+' algebraic gate mismatch')
    return result

def universe(rows):
    require(len(rows)==len(cases) and {r['id'] for r in rows}==cases,'bad universe')

def main(inp,out):
    raw=inp.read_bytes()
    rows=json.loads(raw)['rows']
    universe(rows)
    points=[check(r) for r in rows]
    for invalid in [rows[:-1],rows+[rows[0]], [dict(rows[0],id='sub')]+rows[1:]]:
        try:universe(invalid)
        except ValueError: pass
        else: raise AssertionError('bad universe accepted')
    try:check(dict(rows[0],M=(np.asarray(rows[0]['M'])+.01).tolist()))
    except ValueError: pass
    else:raise AssertionError('wrong matrix accepted')
    report=dict(status='INDEPENDENT_CLASSIFICATION_VERIFIED',sha256=hashlib.sha256(raw).hexdigest(),
        contract='2e2bfd2d1498325b8b0ec17c43a41fe25d26f2ef',rows=points)
    out.write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
    for p in points:
        print(p['id'],p['max_gate'],p['ideal_error'],p['strict'],list(p['failed']))
    print(report['status'],len(points))
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--input',type=Path,default=root/'regression.json')
    p.add_argument('--output',type=Path,default=root/'independent_A.json')
    args=p.parse_args()
    main(args.input,args.output)
