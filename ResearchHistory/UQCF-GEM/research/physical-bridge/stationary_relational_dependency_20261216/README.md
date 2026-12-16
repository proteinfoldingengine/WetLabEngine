# Stationary relational dependency — December 16, 2026

Status: conditional mathematical result, pending independent review. No native interaction or physical initiation is claimed.

## Premises and target

Aaron approved taking global quantum distinguishability preservation as given, consistent with closed-system unitary mechanics, and investigating whether a globally stationary structure must contain consequential relational dependencies. Use the existing three-factor model, with dimension d >= 2, from [the static compatibility benchmark](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7776161981). Factorization, the Bell relations, and choosing their maximal simultaneous fidelity remain supplied. No clock, external register, order, readout, or transformation is added in the mathematical construction.

## Exact capacity result

Let P = |Phi><Phi|_AB tensor I_C and Q = I_A tensor |Phi><Phi|_BC. Write u_k = |Phi>_AB|k>_C and v_k = |k>_A|Phi>_BC, so <u_k|v_l> = delta_kl/d. The highest eigenvalue of P+Q is 1+1/d. Define W|k> = (u_k+v_k)/sqrt(2+2/d). The columns are orthonormal. All states attaining the maximal common fidelity floor F=(d+1)/(2d) have support in the range of W. Conversely every W sigma W† attains both fidelities F, since the compressions W†PW and W†QW are F I. Thus W is an isometric coordinate representation of the stationary support, not an invoked encoding procedure. Distinguishability on that support is preserved. Every W sigma W† commutes with P+Q, including off-diagonal sigma. This is a static spectral statement, not a derivation of a Hamiltonian.

Directly tracing the matrix units gives the three unique single-factor restrictions (X is any d-by-d matrix):
- A and C: [Tr(X) I + (d+2) X]/[2(d+1)].
- B: [Tr(X) I + X^T]/(d+1).

The transpose uses the Bell-basis convention. These are the familiar symmetric approximate-cloning and conjugate-output channels; see Kay, Kaszlikowski and Ramanathan, [Optimal Cloning and Singlet Monogamy](https://doi.org/10.1103/PhysRevLett.103.050501). No additional quantum carrier is assumed: the d-dimensional coordinate labels the existing subspace. For any two orthogonal encoded pure alternatives, whole-system trace distance = 1; A and C each have distance (d+2)/[2(d+1)], B has distance 1/(d+1). In qubits this is 2/3, 1/3, 2/3. The spatial attribution of accessible distinctions is forced by the spectral support, up to the supplied labeling/reference; the causal use of the distinction is not.

## An unavoidable dependence in the shared-qubit case

A two-qubit marginal with Bell fidelity greater than 1/2 is entangled (the maximum squared overlap of a product ray with a Bell ray is 1/2, and the bound extends by convexity). Hence every three-qubit state with both AB and BC fidelity above 1/2 has both marginals entangled. This implies I(A:C|B)>0: if I=0, the equality theorem for strong subadditivity gives a direct-sum decomposition of B into tensor factors B_L^j tensor B_R^j with state a direct sum of p_j rho_{A B_L^j} tensor rho_{B_R^j C}. For dimension two, B either has a single 2x1 or 1x2 block (one pair is product), or only one-dimensional blocks (both pair marginals separable). The assumed simultaneous entanglement contradicts all such cases. This uses [Hayden, Jozsa, Petz and Winter](https://arxiv.org/abs/quant-ph/0304007). Scope: this argument is for a shared qubit; it does not prove the same implication for arbitrary d.

In particular every state in the qubit maximal-common-fidelity subspace has irreducible quantum conditional dependence between A and C given B, even when globally stationary. The uniform logical state sigma=I/d is a simple benchmark. Its AB and BC marginals are isotropic by U tensor conjugate(U) tensor U covariance, with Bell eigenvalue F and each other eigenvalue (1-F)/(d^2-1). S(B)=S(ABC)=log2(d). Hence I(A:C|B)=2[-F log2(F)-(1-F)log2((1-F)/(d^2-1))]-2log2(d). At d=2, 0.4150374992788439 bits. This is a quantum information-theoretic dependency; it is symmetric in A and C, entails no operational direction, and is not a dynamical consequence.

## Reproduction

The following JavaScript checks every matrix unit of the three restrictions for d=2..8 and orthonormality of W. It computes the uniform-state conditional information from the isotropic spectrum. The executed calculation returned maximum channel residual 2.23e-16 and maximum Gram residual 2.23e-16 over all dimensions; qubit distances as above.

```javascript
for(let d=2;d<=8;d++){
 const N=d**3, ix=(a,b,c)=>(a*d+b)*d+c;
 const W=Array.from({length:d},(_,k)=>{
  const x=Array(N).fill(0), v=1/Math.sqrt(2*(d+1));
  for(let i=0;i<d;i++){x[ix(i,i,k)]+=v;x[ix(k,i,i)]+=v;}
  return x;
 });
 const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
 const red=(left,right,keep)=>{
  const out=Array.from({length:d},()=>Array(d).fill(0));
  for(let a=0;a<d;a++)for(let b=0;b<d;b++)for(let i=0;i<d;i++)for(let j=0;j<d;j++){
   const s=keep===0?[a,i,j]:keep===1?[i,a,j]:[i,j,a];
   const t=keep===0?[b,i,j]:keep===1?[i,b,j]:[i,j,b];
   out[a][b]+=left[ix(...s)]*right[ix(...t)];
  }return out;
 };
 let err=0, gram=0;
 for(let k=0;k<d;k++)for(let l=0;l<d;l++){
  gram=Math.max(gram,Math.abs(dot(W[k],W[l])-(k===l?1:0)));
  for(let p=0;p<3;p++){
   const m=red(W[k],W[l],p);
   for(let a=0;a<d;a++)for(let b=0;b<d;b++){
    const delta=(k===l&&a===b)?1:0;
    const expected=p===1?(delta+(a===l&&b===k?1:0))/(d+1):
     (delta+(d+2)*(a===k&&b===l?1:0))/(2*(d+1));
    err=Math.max(err,Math.abs(m[a][b]-expected));
   }
  }
 }
 const F=(d+1)/(2*d), sab=-F*Math.log2(F)-(1-F)*Math.log2((1-F)/(d*d-1));
 console.log({d,gramResidual:gram,channelResidual:err,endDist:(d+2)/(2*(d+1)),centerDist:1/(d+1),cmiUniform:2*sab-2*Math.log2(d)});
 if(err>1e-12||gram>1e-12)throw new Error('restriction check failed');
}
```

## Interpretation and decisive next target

DERIVED within supplied finite model: maximal joint relational support uniquely constrains single-factor access and excludes conditional independence in the shared-qubit case. A stationary global structure thus can necessarily carry dependency. It can also remain unchanged, and exchange symmetry prevents an intrinsic assignment of which end is first. Page and Wootters' [relational evolution](https://doi.org/10.1103/PhysRevD.27.2885) shows why global stationarity itself need not rule out internal evolution, but their clock, Hamiltonian and conditioning prescription are supplied. We introduce none of these in this static control.

NOT_DERIVED: a native record generation or consumer, causal direction, intrinsic activation, a clock, dynamics, geometry or new physical law. Conservation is an accepted premise. The next question is whether the required conditional dependence itself yields an internally usable physical reference and a consequential distinction, including a matched control with the same local inputs and no imposed orientation or operation. A mathematical conditioning map alone is not evidence that a physical participant enacts it. An unchanged configuration remains an admissible control.

No novelty claim for cloning, monogamy, Markov structure or the Page–Wootters approach.