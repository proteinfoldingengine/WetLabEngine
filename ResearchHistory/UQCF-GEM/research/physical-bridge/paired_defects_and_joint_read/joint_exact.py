"""Independent exact verification of part B, using direct indexed rational sums."""
from __future__ import annotations

import sys
if sys.flags.optimize:
    raise SystemExit("REJECT optimized Python before scientific execution")

import argparse
from copy import deepcopy
from itertools import combinations, permutations, product
import json
from pathlib import Path
import sympy as sp

CONTRACT = "2e2bfd2d1498325b8b0ec17c43a41fe25d26f2ef"
SOURCE = "33710b92f7d89e6bdc73c31d49f0fe50c6010c38"
Q = sp.Rational
I = sp.eye(3)
A = sp.ones(3)/3
T = I-A
W = (-1+sp.I*sp.sqrt(3))/2
G = sp.diag(1,W,W.conjugate())
COORD = range(3)
PAIR = list(product(COORD,repeat=2))
INPUTS = ("mixed","absorbed","absorbed_diag","loss","pass","pooled")
KINDS = ("joint","R_dephased","C_dephased","product")
IDS = [a+"/"+b for a in INPUTS for b in KINDS] + [
    "loss/binary_shadow","loss/phase_fixed","loss/phase_carried"]

def require(value,where):
    if not value:
        raise AssertionError(where)

def simp(z):
    return sp.expand(z)

def norm(x):
    return x.applyfunc(simp) if isinstance(x,sp.MatrixBase) else simp(x)

def equal(x,y,where):
    d=norm(x-y)
    if isinstance(d,sp.MatrixBase):
        require(all(z==0 for z in d),where)
    else:
        require(d==0,where)

def out(x):
    if isinstance(x,sp.MatrixBase):
        return [[str(simp(x[i,j])) for j in range(x.cols)] for i in range(x.rows)]
    if isinstance(x,sp.Basic):
        return str(simp(x))
    if isinstance(x,dict):
        return {k:out(v) for k,v in x.items()}
    if isinstance(x,(tuple,list)):
        return [out(v) for v in x]
    return x

def diag(rho):
    return sp.diag(*(rho[j,j] for j in COORD))

def expect(effect,rho):
    return simp(sum(effect[a,b]*rho[b,a] for a,b in PAIR))

def trC(z):
    return norm(sp.Matrix(3,3,lambda r,s:sum(z[3*r+j,3*s+j] for j in COORD)))

def branch(z,effect):
    # Tr_R[(effect x I) z]. Idempotence equates this to the two-sided instrument.
    return norm(sp.Matrix(3,3,lambda j,k:
                sum(effect[s,r]*z[3*r+j,3*s+k] for r,s in PAIR)))

def joint(rho):
    # The direct matrix-unit rule uses no archived constructor.
    return sp.Matrix(9,9,lambda a,b:
                     rho[a%3,b%3]/2 if a//3!=a%3 and b//3!=b%3 else 0)

def pinched(z,register):
    index = (lambda i:i//3) if register=="R" else (lambda i:i%3)
    return sp.Matrix(9,9,lambda a,b:z[a,b] if index(a)==index(b) else 0)

def pair(x,y):
    return sp.Matrix(9,9,lambda a,b:x[a//3,b//3]*y[a%3,b%3])

def state(rho,kind):
    z=joint(rho)
    if kind=="joint":
        return z,A
    if kind in ("R_dephased","C_dephased"):
        return pinched(z,kind[0]),A
    if kind=="product":
        return pair(trC(z),branch(z,I)),A
    if kind=="binary_shadow":
        return (2*pair(A,A)+pair(T,T)/4)/3,A
    if kind in ("phase_fixed","phase_carried"):
        rotated=sp.Matrix(9,9,lambda a,b:G[a//3,a//3]*z[a,b]*G[b//3,b//3].conjugate())
        return norm(rotated),A if kind=="phase_fixed" else norm(G*A*G.H)
    raise ValueError(kind)

def branch_identity(rho,where):
    z=joint(rho)
    sigma=(rho+diag(rho))/2
    equal(branch(z,I),sigma,where+"/sigma")
    equal(branch(z,A),2*rho/3,where+"/loss")
    equal(branch(z,T),(3*diag(rho)-rho)/6,where+"/pass")
    equal(branch(z,A)+branch(z,T),sigma,where+"/nonselective")

def check_linear():
    units=[]
    for i,j in PAIR:
        name=f"unit/{i}{j}"
        u=sp.zeros(3)
        u[i,j]=1
        branch_identity(u,name)
        units.append(name)
    # On arbitrary joint input the coefficient of each pointer block after
    # both outcomes is delta_rs, hence the full nonselective partial trace.
    for r,s in PAIR:
        equal(sum(A[k,r]*A[s,k]+T[k,r]*T[s,k] for k in COORD),I[s,r],"trace coefficient")
    return units

def check_covariance():
    V=sp.Matrix(9,3,lambda i,j:sp.sqrt(2)/2 if i%3==j and i//3!=j else 0)
    equal(V.H*V,I,"isometry")
    ids=[]
    for perm in permutations(COORD):
        P=sp.zeros(3)
        for i in COORD:
            P[perm[i],i]=1
        ids.append("permutation/"+"".join(map(str,perm)))
        equal(pair(P,P)*V,V*P,"isometry equivariance")
        equal(P*A*P.T,A,"symmetric read")
        equal(P*T*P.T,T,"complementary read")
    return ids

def readings(rho,ps):
    require(rho[0,1]==rho[0,2]==0 and rho==rho.T,"lift assumptions")
    y=[expect(p,rho) for p in ps]
    return y,y[0]/4+11*y[1]/18+y[2]/2-Q(23,36)

def classical_tables(coord,table,nxt):
    # Sample a latent coordinate pair and a binary pair independently, then
    # draw a success bit conditioned on the pointer binary outcome.
    ct=[sp.S.Zero]*9
    bt=[sp.S.Zero]*4
    st=[sp.S.Zero]*4
    for i,ab,s in product(range(9),range(4),range(2)):
        a=ab//2
        t=nxt[a] if nxt[a] is not None else sp.S.Zero
        mass=coord[i]*table[ab]*(t if s==0 else 1-t)
        ct[i]+=mass
        bt[ab]+=mass
        st[2*a+s]+=mass
    for i in range(9):
        equal(ct[i],coord[i],"classical coordinate setting")
    for i in range(4):
        equal(bt[i],table[i],"classical binary setting")
    for a in range(2):
        equal(st[2*a],(table[2*a]+table[2*a+1])*(nxt[a] or 0),"classical success")
    return {"coordinates":ct,"binary":bt,"R_and_success":st}

def validate(rows):
    names=[r["id"] for r in rows]
    if sorted(names)!=sorted(IDS) or len(names)!=len(set(names)):
        raise ValueError("case identity")
    for row in rows:
        p=row["table"]
        require(len(p)==4 and sum(p)==1 and all(v>=0 for v in p),"binary probabilities")
        require(row["e"]==sum(row["coordinates"][i] for i in (0,4,8)),"coordinates")
        require(row["pR"]==p[0]+p[1] and row["pC"]==p[0]+p[2],"binary marginals")
        require(row["unconditional"]==row["weighted"],"nonselective equality")
        require(row["next"]==[None if mass==0 else success/mass
            for mass,success in zip((row["pR"],1-row["pR"]),row["success_masses"])],"conditional rate")

def main(path):
    # Rational projectors and the unconditioned normalized absorbing state.
    p0=sp.diag(0,1,1)
    p1=sp.Matrix([[1,-1,0],[-1,1,0],[0,0,2]])/2
    B=p0*T*p1*p0
    M=sp.Matrix([[3,-2],[0,4]])/6
    equal(B,sp.diag(0,M),"ordered amplitude")
    effect=B.H*B
    active=M*M.H/3
    H=sp.diag(1-sp.trace(active),active)
    equal(H,sp.Matrix([[79,0,0],[0,13,-8],[0,-8,16]])/108,"absorbing input")
    loss=A*(I/3)*A
    passed=T*(I/3)*T
    equal(sp.trace(loss),Q(1,3),"preparation loss probability")
    equal(sp.trace(passed),Q(2,3),"preparation pass probability")
    inputs={"mixed":I/3,"absorbed":H,"absorbed_diag":diag(H),"loss":3*loss,
            "pass":3*passed/2,"pooled":loss+passed}
    equal(inputs["pooled"],I/3,"pooled")
    units=check_linear()
    covariance=check_covariance()
    rows=[]
    for ident in IDS:
        inp,kind=ident.split("/")
        rho=inputs[inp]
        z,AR=state(rho,kind)
        equal(z.H,z,ident+"/hermitian")
        equal(sp.trace(z),1,ident+"/trace")
        equal(AR*AR,AR,ident+"/pointer projector")
        pointer=trC(z)
        carrier=branch(z,I)
        cs=[branch(z,AR),branch(z,I-AR)]
        equal(cs[0]+cs[1],carrier,ident+"/ignored local read")
        for R,mat in zip((AR,I-AR),cs):
            equal(branch(pair(R,I)*z*pair(R,I),I),mat,ident+"/two sided")
        masses=[simp(sp.trace(c)) for c in cs]
        table=[expect(p,c) for c in cs for p in (A,T)]
        coord=[simp(z[i,i]) for i in range(9)]
        e=sum(coord[i] for i in (0,4,8))
        success=[expect(effect,c) for c in cs]
        nxt=[v/m if m!=0 else None for v,m in zip(success,masses)]
        require(all(n is None or 0<=n<=1 for n in nxt),ident+"/next range")
        unattended=expect(effect,carrier)
        weighted=sum(m*n for m,n in zip(masses,nxt) if n is not None)
        equal(weighted,unattended,ident+"/ignored success")
        row={"id":ident,"e":e,"table":table,"next":nxt,"success_masses":success,
             "unconditional":unattended,"weighted":weighted,"coordinates":coord,
             "pR":expect(AR,pointer),"pC":expect(A,carrier),
             "R":pointer,"C":carrier,"branches":cs,"joint":z,"R_effect":AR,
             "classical":classical_tables(coord,table,nxt)}
        sigma=(rho+diag(rho))/2
        if kind=="joint":
            branch_identity(rho,ident)
            x=expect(A,rho)
            equal(e,0,ident+"/exclusion")
            require(table==[2*x/3,2*(1-x)/3,(1-x)/6,(1+x)/6],ident+"/table")
            pt=sp.Matrix(9,9,lambda i,j:z[3*(i//3)+(j%3),3*(j//3)+(i%3)])
            minors={}
            for i,j in combinations(COORD,2):
                ix=[4*i,4*j]
                minor=simp(pt.extract(ix,ix).det())
                equal(minor,-rho[i,j]*rho[j,i]/4,ident+"/PT minor")
                minors[f"{i}{j}"]=minor
            row["minors"]=minors
            row["witness"]=2*row["pR"]-3*table[0]
            if inp in ("mixed","absorbed","absorbed_diag","pooled"):
                checked=[]
                for density,v in zip([cs[i]/masses[i] for i in (0,1)]+[carrier],nxt+[unattended]):
                    y,predicted=readings(density,(p0,p1,T))
                    equal(predicted,v,ident+"/from lifted readings")
                    checked.append({"readings":y,"weight":predicted})
                row["lifted"]=checked
        elif kind in ("product","R_dephased"):
            equal(carrier,sigma,ident+"/carrier")
            for m,c in zip(masses,cs):
                equal(c,m*sigma,ident+"/independent read")
            equal(masses[0],Q(2,3) if kind=="product" else Q(1,3),ident+"/R marginal")
        elif kind=="C_dephased":
            equal(carrier,diag(rho),ident+"/C pinching")
            for m,c in zip(masses,cs):
                equal(c,m*diag(rho),ident+"/dephased conditional")
        rows.append(row)
    validate(rows)
    byid={r["id"]:r for r in rows}
    h=byid["absorbed/joint"]
    equal(h["table"][0],Q(46,243),"primary AA")
    equal(h["witness"],Q(62,81),"primary separability witness")
    require(h["next"]==[Q(533,3888),Q(389,3888)],"absorbed success")
    equal(h["unconditional"],Q(485,3888),"absorbed unconditional")
    ref=byid["loss/joint"]
    shadow=byid["loss/binary_shadow"]
    require(ref["table"]==shadow["table"]==[Q(2,3),0,0,Q(1,3)],"binary shadow table")
    for key in ("R","C"):
        equal(ref[key],shadow[key],"binary shadow marginal")
    equal(shadow["e"],Q(1,3),"binary shadow leakage")
    fixed=byid["loss/phase_fixed"]
    carried=byid["loss/phase_carried"]
    equal(fixed["table"][0],0,"relative phase")
    require(carried["table"]==ref["table"],"co-rotated table")
    for actual,want in zip(carried["branches"],ref["branches"]):
        equal(actual,want,"co-rotated branch")
    require(fixed["coordinates"]==carried["coordinates"]==ref["coordinates"],"phase coordinates")
    reject={}
    def rejects(key,fn):
        try:
            fn()
        except (ValueError,AssertionError):
            reject[key]=True
            return
        raise AssertionError("accepted mutation "+key)
    rejects("missing",lambda:validate(rows[:-1]))
    rejects("duplicate",lambda:validate(rows+[rows[-1]]))
    bad=deepcopy(rows)
    bad[0]["id"]="wrong"
    rejects("substitution",lambda:validate(bad))
    bad=deepcopy(rows)
    bad[0]["next"][0]+=Q(1,100)
    rejects("wrong rate",lambda:validate(bad))
    rejects("binary shadow full replacement",lambda:equal(shadow["e"],ref["e"],"E"))
    ph=byid["absorbed/product"]
    equal(ph["R"],h["R"],"same R")
    equal(ph["C"],h["C"],"same C")
    rejects("same marginals imply joint product",lambda:equal(ph["joint"],h["joint"],"product"))
    rejects("conditional contrast implies unattended change",
            lambda:require(h["next"][0]!=h["next"][1] and h["weighted"]!=h["unconditional"],"signalling"))
    packet={"status":"EXACT_PASS_PART_B","contract_sha":CONTRACT,"scientific_source":SOURCE,
            "method":"Direct rational indexed sums and exact radical phase. No archive or production imports.",
            "environment":{"python":sys.version.split()[0],"sympy":sp.__version__},
            "inputs":inputs,"input_branch_weights":[sp.trace(loss),sp.trace(passed)],
            "ordered_amplitude":B,"effect":effect,"canonical_ids":IDS,
            "matrix_unit_ids":units,"permutations":covariance,"rows":rows,"rejections":reject,
            "initiation":"NOT_DERIVED"}
    path.write_text(json.dumps(out(packet),indent=2)+"\n")
    print("EXACT_PASS_PART_B")
    print("27 rows, 9 instrument units, 6 simultaneous permutations, 18 principal minors")
    print("absorbed/joint",out({k:h[k] for k in ("e","table","next","weighted","unconditional","minors","witness")}))
    print("Selection probabilities 1/3 and 2/3. Binary shadow leakage 1/3. Phase control AA zero and recovered.")
    print("Classical joint simulations and nonselective identities verified. Native initiation remains unresolved.")
    print("Rejected mutations",sorted(reject))

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--output",type=Path,default=Path(__file__).with_name("joint_exact.json"))
    main(parser.parse_args().output)
