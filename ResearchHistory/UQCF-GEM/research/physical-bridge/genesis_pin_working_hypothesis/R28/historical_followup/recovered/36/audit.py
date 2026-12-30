from pathlib import Path
import json
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
OUT=Path(__file__).resolve().parent
I=np.eye(2,dtype=complex)
P=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]],complex)
C=np.array([np.kron(p,p) for p in P])
Q=np.array([np.kron(p,c) for p,c in zip(P,C)])
I4=np.eye(4,dtype=complex);I8=np.eye(8,dtype=complex)
S=np.array([[-1,-1,-1],[-1,1,1],[1,-1,1],[1,1,-1]])
bell=np.array([(I4+np.einsum('i,ijk->jk',s,C))/4 for s in S])
tol=1e-12
for i,B in enumerate(bell):
    assert np.linalg.norm(B@B-B)<tol and abs(np.trace(B)-1)<tol
    for j in range(i):
        assert np.linalg.norm(B@bell[j])<tol
assert np.linalg.norm(bell.sum(axis=0)-I4)<tol
def dm(v):return (I8+np.einsum('i,ijk->jk',v,Q))/8
def conditional(v,n,eta):
    z=v*n
    return ((I4+eta*np.einsum('i,ijk->jk',z,C))/4,(I4-eta*np.einsum('i,ijk->jk',z,C))/4)
def td(a,b):return np.linalg.norm(a-b,ord='nuc')/2
def classical(E,a,b):
    d=np.array([np.trace(e@(a-b)).real for e in E])
    return np.linalg.norm(d,1)/2
def local_axis(k):
    return np.array([np.kron((I+a*P[k])/2,(I+b*P[k])/2) for a in (-1,1) for b in (-1,1)])
axis=[local_axis(i) for i in range(3)]
def mixed_axes(w):
    return np.concatenate([w[i]*axis[i] for i in range(3) if w[i]>0],axis=0)
def unit(v):return v/np.linalg.norm(v)
def random_product(rng):
    u=unit(rng.normal(size=3));v=unit(rng.normal(size=3))
    A=np.einsum('i,ijk->jk',u,P);B=np.einsum('i,ijk->jk',v,P)
    return np.array([np.kron((I+a*A)/2,(I+b*B)/2) for a in (-1,1) for b in (-1,1)])
def relative_fractions(effects):
    return np.array([sum(abs(np.trace(e@p).real) for e in effects)/4 for p in C])
def pt(E):return E.reshape(2,2,2,2).transpose(0,3,2,1).reshape(4,4)
rng=np.random.default_rng(20261219)
r=.75
veq=r*unit(np.ones(3))
vsep=np.array([5/67,5/67,199/268])
assert abs(np.linalg.norm(vsep)-r)<tol and sum(abs(vsep))<1
# Explicit fully separable witness as a mixture of tensor-product eigenstates.
# (I+sgn(v_i)*sigma_i^⊗3)/8 is one quarter of the sum of the four compatible products.
sep= (1-sum(abs(vsep)))*I8/8
for i,vi in enumerate(vsep):
    py=sum(np.kron(np.kron((I+a*P[i])/2,(I+b*P[i])/2),(I+c*P[i])/2) for a in (-1,1) for b in (-1,1) for c in (-1,1) if a*b*c==np.sign(vi))/4
    sep+=abs(vi)*py
assert np.max(abs(sep-dm(vsep)))<tol
assert np.max(abs(np.linalg.eigvalsh(dm(vsep))-np.array([1/32]*4+[7/32]*4)))<tol
weights=[np.array([0,0,r]),r*unit(np.array([1.,0,1.])),veq,vsep]+[r*unit(rng.normal(size=3)) for i in range(16)]
errs={"distance_bell":0.,"distance_sep_opt":0.,"fixed_lower_ratio_violation":0.,"fixed_absolute_lower_violation":0.,"fraction_sum_violation":0.,"sep_upper_violation":0.,"probability_completeness":0.,"no_signal":0.,"conditional_separable_decomp":0.}
controls=0
for v in weights:
    nonz=np.flatnonzero(abs(v)>tol);k=len(nonz)
    w=np.zeros(3);w[nonz]=1/k
    uniform=mixed_axes(w)
    wabs=np.zeros(3);wabs[nonz]=1/abs(v[nonz]);wabs/=wabs.sum()
    weighted=mixed_axes(wabs)
    assert np.max(abs(relative_fractions(uniform)-w))<tol
    assert abs(relative_fractions(bell).sum()-3)<tol
    dirs=list(np.eye(3)[nonz])
    for _ in range(30):
        d=np.zeros(3);d[nonz]=unit(rng.normal(size=k));dirs.append(d)
    for n in dirs:
        for eta in (.25,1.):
            a,b=conditional(v,n,eta);z=v*n
            sel=eta*np.max(abs(z));joint=eta*max(np.max(abs(z)),np.sum(abs(z))/2)
            errs["distance_bell"]=max(errs["distance_bell"],abs(td(a,b)-joint),abs(classical(bell,a,b)-joint))
            chosen=axis[np.argmax(abs(z))]
            errs["distance_sep_opt"]=max(errs["distance_sep_opt"],abs(classical(chosen,a,b)-sel))
            errs["fixed_lower_ratio_violation"]=max(errs["fixed_lower_ratio_violation"],joint/k-classical(uniform,a,b),0)
            errs["fixed_absolute_lower_violation"]=max(errs["fixed_absolute_lower_violation"],eta/np.sum(1/abs(v[nonz]))-classical(weighted,a,b),0)
            errs["no_signal"]=max(errs["no_signal"],np.max(abs((a+b)/2-I4/4)))
            # Each conditional state is itself separable: sum |eta z_i| <= .75.
            for sig,target in [(1,a),(-1,b)]:
                rebuilt=(1-eta*np.sum(abs(z)))*I4/4
                for j in range(3):
                    if abs(z[j])>0:
                        # Correlated parity subspace, equal mixture of two product eigenstates.
                        rebuilt+=eta*abs(z[j])*(I4+sig*np.sign(z[j])*C[j])/4
                errs["conditional_separable_decomp"]=max(errs["conditional_separable_decomp"],np.max(abs(rebuilt-target)))
            # Arbitrary random shared mixture of independent local projective measurements; known basis labels retained.
            mix=rng.dirichlet(np.ones(3));E=np.concatenate([mix[j]*random_product(rng) for j in range(3)])
            f=relative_fractions(E)
            errs["fraction_sum_violation"]=max(errs["fraction_sum_violation"],max(0,f.sum()-1))
            errs["sep_upper_violation"]=max(errs["sep_upper_violation"],max(0,classical(E,a,b)-sel))
            errs["probability_completeness"]=max(errs["probability_completeness"],np.max(abs(E.sum(axis=0)-I4)))
            controls+=1
assert max(errs.values())<tol
# White-noise Bell POVM, necessary/sufficient separability threshold from explicit effect decomposition.
noisy=[]
for lam in np.linspace(0,1,301):
    E=lam*bell+(1-lam)*I4/4
    f=relative_fractions(E)
    assert max(abs(f-lam))<tol
    ptmin=min(np.min(np.linalg.eigvalsh(pt(e))) for e in E)
    assert abs(ptmin-(1-3*lam)/4)<tol
    if lam<=1/3+tol:
        R=[]
        for s in S:
            R.append((1-3*lam)*I4/4+lam*sum((I4+s[i]*C[i])/4 for i in range(3)))
        assert np.max(abs(E-R))<tol
    noisy.append([float(lam),float(f.sum()),float(ptmin)])
# Known direction chosen so all |z_i| equal, including fully separable global input.
nsep=unit(1/vsep);asep,bsep=conditional(vsep,nsep,1)
known_sep=classical(axis[np.argmax(abs(vsep*nsep))],asep,bsep)
known_joint=classical(bell,asep,bsep)
assert abs(known_joint/known_sep-1.5)<tol
res={"classification":"conditional exact readout restriction and sharp separable-POVM bounds; coordinator controls; independent review pending","seed":20261219,"states":len(weights),"conditioned_measurement_controls":controls,"noisy_povm_grid":len(noisy),"maximum_discrepancies":errs,"equal_axes":{"joint_axis_distance":float(veq[0]),"fixed_separable_axis_distance":float(veq[0]/3),"known_diagonal_joint":.375,"known_diagonal_separable":.25,"fixed_min_fraction":1/3},"fully_separable_global_example":{"v":vsep.tolist(),"l1":float(sum(abs(vsep))),"matched_global_spectrum":[1/32]*4+[7/32]*4,"balanced_direction":nsep.tolist(),"known_direction_joint":known_joint,"known_direction_separable":known_sep,"ratio":known_joint/known_sep},"source":"https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7878630421"}
(OUT/"results.json").write_text(json.dumps(res,indent=2)+"\n")
# Known-direction vs unknown-direction operational capacities, equal v.
t=np.linspace(0,np.arccos(1/np.sqrt(3)),401)
N=np.stack([np.cos(t),np.sin(t)/np.sqrt(2),np.sin(t)/np.sqrt(2)],axis=1)
zs=veq*N;zmax=np.max(zs,axis=1);zl1=zs.sum(axis=1)
J=np.maximum(zmax,zl1/2);L=zmax;F=zl1/3
plt.rcParams.update({"font.size":11,"font.family":"DejaVu Sans","axes.spines.top":False,"axes.spines.right":False})
fig,ax=plt.subplots(2,1,figsize=(9.5,6.8),sharex=True,layout="constrained")
fig.suptitle("A collective reader can recover distinctions\nthat even optimized local readers cannot",fontsize=17,weight="bold")
x=t/t[-1]
for vals,label,color,ls in [(J,"Joint Bell readout","#007C83","-"),(L,"Local readout, direction known","#A44A3F","--"),(F,"One fixed local readout, direction unknown","#5366A8","-.")]:
    ax[0].plot(x,vals,label=label,color=color,ls=ls,lw=2.5)
    ax[1].plot(x,vals/J,color=color,ls=ls,lw=2.5)
ax[0].legend(frameon=False,fontsize=10,loc="lower center")
ax[0].set_ylabel("Conditional trace distance")
ax[0].set_ylim(.04,.49)
ax[1].set_ylabel("Fraction of joint optimum")
ax[1].set_ylim(.22,1.08)
ax[1].axvline(np.arctan(1/np.sqrt(2))/t[-1],color="#888",ls=":",lw=1)
ax[1].fill_between(x,L/J,1,color="#007C83",alpha=.10)
ax[1].annotate("Local cap: 2/3",(1,2/3),(.64,.49),arrowprops={"arrowstyle":"->","color":"#666"})
ax[1].annotate("Fixed local worst case: 1/3",(0,1/3),(.08,.28),arrowprops={"arrowstyle":"->","color":"#666"},fontsize=10)
ax[1].set_xticks([0,1],["One Pauli direction","Equal three-direction mixture"])
ax[1].set_xlabel("Supplied source-effect direction (not evolution)")
fig.savefig(OUT/"joint-local-readout-bound.png",dpi=180)
print(json.dumps(res,indent=2))
