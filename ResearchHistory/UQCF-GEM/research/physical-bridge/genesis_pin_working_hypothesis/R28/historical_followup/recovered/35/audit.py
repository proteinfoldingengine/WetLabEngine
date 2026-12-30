import json
from pathlib import Path
import numpy as np
from itertools import product
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
OUT=Path(__file__).resolve().parent
I=np.eye(2,dtype=complex)
P=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]],complex)
kron3=lambda a,b,c:np.kron(np.kron(a,b),c)
Q=np.array([kron3(p,p,p) for p in P])
I8=np.eye(8)
I4=np.eye(4)
r=.75
for i in range(3):
    assert np.allclose(Q[i]@Q[i],I8)
    for j in range(i):
        assert np.allclose(Q[i]@Q[j]+Q[j]@Q[i],0)
def state(v):
    return (I8+np.einsum('i,ijk->jk',v,Q))/8
def permute(rho,order):
    return rho.reshape((2,)*6).transpose(tuple(order)+tuple(i+3 for i in order)).reshape(8,8)
def marginal(rho,keep):
    order=tuple(keep)+tuple(i for i in range(3) if i not in keep)
    d=2**len(keep); e=8//d
    return np.trace(permute(rho,order).reshape(d,e,d,e),axis1=1,axis2=3)
def condition(rho,src,n,eta):
    order=(src,)+tuple(i for i in range(3) if i!=src)
    R=permute(rho,order)
    V=np.einsum('i,ijk->jk',n,P)
    states=[];pr=[]
    for sign in (1,-1):
        effect=(I+sign*eta*V)/2
        selective=np.trace((np.kron(effect,I4)@R).reshape(2,4,2,4),axis1=0,axis2=2)
        p=np.trace(selective).real
        states.append(selective/p);pr.append(p)
    return states,pr
def td(a,b):
    return float(np.sum(abs(np.linalg.eigvalsh(a-b)))/2)
def joint_map(rho,src):
    order=(src,)+tuple(i for i in range(3) if i!=src)
    R=permute(rho,order)
    B=marginal(rho,order[1:])
    out=[]
    for p in P:
        X=np.trace((np.kron(p,I4)@R).reshape(2,4,2,4),axis1=0,axis2=2)
        out.append((X-np.trace(X)*B).ravel())
    return np.array(out).T
def gamma(rho,i,j):
    pair=marginal(rho,(i,j))
    a=np.array([np.trace(marginal(rho,(i,))@p).real for p in P])
    b=np.array([np.trace(marginal(rho,(j,))@p).real for p in P])
    return np.array([[np.trace(pair@np.kron(p,q)).real for q in P] for p in P])-np.outer(a,b)
def exact_td(v,n,eta):
    z=abs(v*n)
    return eta*max(max(z),sum(z)/2)
rng=np.random.default_rng(20261219)
unit=lambda x:x/np.linalg.norm(x)
cases={
    "rank1":np.array([0,0,r]),
    "rank2":r*unit(np.array([1.,0,1])),
    "rank3":r*unit(np.ones(3)),
}
for i in range(20):cases[f"random_{i}"]=r*unit(rng.normal(size=3))
target=np.array([1/32]*4+[7/32]*4)
errs=dict(spectrum=0.,pair_marginal=0.,conditional_td=0.,single_receiver_td=0.,unconditional=0.,conditional_prob=0.,rank_spectrum=0.)
count=0;examples={}
directions=np.vstack((np.eye(3),[unit(np.array([1.,1,0]))],[unit(np.ones(3))],np.array([unit(rng.normal(size=3)) for _ in range(50)])))
for name,v in cases.items():
    rho=state(v)
    errs["spectrum"]=max(errs["spectrum"],max(abs(np.linalg.eigvalsh(rho)-target)))
    for i,j in [(0,1),(1,2),(2,0)]:
        errs["pair_marginal"]=max(errs["pair_marginal"],np.max(abs(marginal(rho,(i,j))-I4/4)))
    ranks=[]
    for src in range(3):
        M=joint_map(rho,src)
        sv=np.linalg.svd(M,compute_uv=False)
        expect=sorted(abs(v)/2,reverse=True)
        errs["rank_spectrum"]=max(errs["rank_spectrum"],max(abs(sv-expect)))
        ranks.append(int(np.sum(sv>1e-10)))
        for n in directions:
            for eta in (.2,.6,1.):
                ss,ps=condition(rho,src,n,eta)
                errs["conditional_prob"]=max(errs["conditional_prob"],max(abs(np.array(ps)-.5)))
                errs["conditional_td"]=max(errs["conditional_td"],abs(td(*ss)-exact_td(v,n,eta)))
                for ix in (0,1):
                    others=[np.trace(s.reshape(2,2,2,2),axis1=1-ix,axis2=3-ix) for s in ss]
                    errs["single_receiver_td"]=max(errs["single_receiver_td"],td(*others))
                errs["unconditional"]=max(errs["unconditional"],np.max(abs(ps[0]*ss[0]+ps[1]*ss[1]-I4/4)))
                count+=1
    assert ranks==[int(np.count_nonzero(v))]*3
    if name in ("rank1","rank2","rank3"):
        ex={"v":v.tolist(),"joint_ranks_all_cuts":ranks,"axis_trace_distance_eta_1":[exact_td(v,n,1) for n in np.eye(3)]}
        ex["worst_direction_exact"]=0 if min(abs(v))==0 else 1/np.sqrt(sum(np.sort(abs(v))[:2]**-2))
        examples[name]=ex
assert max(errs.values())<1e-12
# Additional checks in the prior orientation-changing path without presuming source means vanish.
A=sum(kron3(*([p if k in (i,j) else I for k in range(3)])) for i,j in [(0,1),(1,2),(2,0)] for p in P)
E=np.eye(8)
V=np.stack([E[0],(E[1]+E[2]+E[4])/np.sqrt(3),(E[3]+E[5]+E[6])/np.sqrt(3),E[7]],axis=1)
W=np.stack([(E[1]-E[2])/np.sqrt(2),(E[1]+E[2]-2*E[4])/np.sqrt(6),(E[3]-E[5])/np.sqrt(2),(E[3]+E[5]-2*E[6])/np.sqrt(6)],axis=1)
S=V@W.T+W@V.T
path_stats=[];formula_error=0.
for theta in np.linspace(0,np.pi/2,17):
    U=np.cos(theta)*I8-1j*np.sin(theta)*S
    rho=U@((I8+A/4)/8)@U.conj().T
    for src in range(3):
        receivers=[i for i in range(3) if i!=src]
        a=np.array([np.trace(marginal(rho,(src,))@p).real for p in P])
        M=joint_map(rho,src)
        for n in directions[:10]:
            eta=.8
            ss,ps=condition(rho,src,n,eta)
            div=1-eta**2*(a@n)**2
            D=2*eta*(M@n).reshape(4,4)/div
            formula_error=max(formula_error,np.max(abs(ss[0]-ss[1]-D)))
            for ix,recv in enumerate(receivers):
                rs=[np.trace(s.reshape(2,2,2,2),axis1=1-ix,axis2=3-ix) for s in ss]
                expected=eta*np.linalg.norm(gamma(rho,src,recv).T@n)/div
                formula_error=max(formula_error,abs(td(*rs)-expected))
        if abs(theta-np.pi/4)<1e-10:
            path_stats.append({"source":src+1,"joint_singular_values":np.linalg.svd(M,compute_uv=False).tolist(),"pair_singular_values":[np.linalg.svd(gamma(rho,src,j),compute_uv=False).tolist() for j in receivers]})
assert formula_error<1e-12
# Robust sampled full joint-rank check for the previous selected parity-changing path.
theta_grid=np.linspace(0,np.pi/2,1001)
mins=np.full(3,np.inf)
for theta in theta_grid:
    U=np.cos(theta)*I8-1j*np.sin(theta)*S
    rho=U@((I8+A/4)/8)@U.conj().T
    for src in range(3):
        mins[src]=min(mins[src],np.linalg.svd(joint_map(rho,src),compute_uv=False)[-1])
# ||M'|| <= sqrt(3)*(4 sqrt(2))*||rho'||_2 <= sqrt(3)*4 sqrt(2)*2*sqrt(8)*3/32
lip=np.sqrt(3)*4*np.sqrt(2)*2*np.sqrt(8)*3/32
margin=lip*(theta_grid[1]-theta_grid[0])/2
assert np.min(mins)>margin+1e-10
res={"classification":"conditional mathematical proof and counterexample; coordinator numerical replay; independent review pending","seed":20261219,"same_global_eigenvalues":target.tolist(),"states_tested":len(cases),"conditional_controls":count,"max_abs_errors":errs,"general_conditional_formula_max_error":formula_error,"examples":examples,"prior_selected_path_midpoint":path_stats,"prior_path_joint_rank_grid":{"points":len(theta_grid),"sampled_min_singular_values":mins.tolist(),"analytic_lipschitz_bound":float(lip),"half_grid_margin":float(margin),"numerical_lower_bounds_after_margin":(mins-margin).tolist(),"scope":"floating-point samples and analytic Lipschitz margin, not interval-certified"},"source":"https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7878524818"}
(OUT/"results.json").write_text(json.dumps(res,indent=2)+"\n")
# One parameter path in the exact triple family, all identical pair marginals, full global spectrum.
phi=np.linspace(0,np.arccos(1/np.sqrt(3)),300)
v=np.array([r*np.sin(phi)/np.sqrt(2),r*np.sin(phi)/np.sqrt(2),r*np.cos(phi)])
worst=v[0]/np.sqrt(2)
plt.rcParams.update({"font.size":12,"font.family":"DejaVu Sans","axes.spines.top":False,"axes.spines.right":False})
fig,ax=plt.subplots(2,1,figsize=(9,6.5),layout="constrained",sharex=True)
x=phi/phi[-1]
fig.suptitle("Identical pair data can conceal different joint access",fontsize=18,weight="bold")
ax[0].plot(x,v[2],label="Z direction",color="#A44A3F",lw=2.5)
ax[0].plot(x,v[0],label="X, Y directions (equal)",color="#007C83",lw=2.5)
ax[0].plot(x,worst,label="Weakest joint direction",color="#5366A8",lw=2.5,ls="--")
ax[0].set_ylabel("Conditional trace distance\n(sharp source effect, η=1)")
ax[0].legend(frameon=False,loc="upper center",bbox_to_anchor=(.5,1.02),ncol=3,fontsize=9)
ax[0].set_ylim(-.03,.93)
ax[0].annotate("Joint rank 1",(0,0),(.06,.13),arrowprops={"arrowstyle":"->","color":"#555"})
ax[0].annotate("Joint rank 3",(1,worst[-1]),(.72,.10),arrowprops={"arrowstyle":"->","color":"#555"})
ax[1].plot(x,np.zeros_like(x),label="All pair covariance singular values = 0",color="#A44A3F",lw=2.5)
ax[1].plot(x,np.full_like(x,7/32),label="Global eigenvalue 7/32 (×4)",color="#5366A8",lw=2.5)
ax[1].plot(x,np.full_like(x,1/32),label="Global eigenvalue 1/32 (×4)",color="#007C83",lw=2.5)
ax[1].set_ylabel("Pair singular values /\nglobal eigenvalues")
ax[1].set_ylim(-.03,.31)
ax[1].legend(frameon=False,loc="center left",bbox_to_anchor=(.04,.56),fontsize=10)
ax[1].set_xlabel("Chosen state-family parameter (not time)")
fig.savefig(OUT/"joint-capacity-hidden-by-pairs.png",dpi=180)
print(json.dumps(res,indent=2))
