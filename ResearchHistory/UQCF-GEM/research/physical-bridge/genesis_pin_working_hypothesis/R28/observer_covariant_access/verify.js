function verify(){
 let n=0;const ck=(x,m)=>{if(!x)throw Error(m);n++};const I=[[1,0,0],[0,1,0],[0,0,1]],P=[[1,0,0],[0,0,0],[0,0,0]],R=[[2,0,0],[0,1,0],[0,0,1]],W=[[3,-4,0],[4,3,0],[0,0,5]];
 const tr=A=>A.reduce((s,r,i)=>s+r[i],0),T=A=>A[0].map((_,i)=>A.map(r=>r[i])),M=(A,B)=>A.map(r=>T(B).map(c=>r.reduce((s,x,i)=>s+x*c[i],0))),S=(A,k)=>A.map(r=>r.map(x=>x*k)),plus=(A,B)=>A.map((r,i)=>r.map((x,j)=>x+B[i][j])),sub=(A,B)=>plus(A,S(B,-1)),eq=(A,B)=>JSON.stringify(A)===JSON.stringify(B),outer=v=>v.map(x=>v.map(y=>x*y)),C=(A,U)=>M(M(U,A),T(U)),D=(A,Q,d)=>plus(M(M(Q,A),Q),M(M(sub(S(I,d),Q),A),sub(S(I,d),Q)));
 ck(eq(sub(R,I),P),"intrinsic spectral P");ck(eq(M(P,P),P),"projector");ck(tr(P)===1,"rank");ck(eq(M(W,T(W)),S(I,25)),"unitary");ck(!eq(M([[3,-3,0],[4,3,0],[0,0,5]],T([[3,-3,0],[4,3,0],[0,0,5]])),S(I,25)),"reject bad rotation");
 const pairs=[[[1,0,0],[0,1,0],1,7],[[1,1,0],[1,-1,0],0,24]];
 for(const [v,w,old,num] of pairs){const a=outer(v),b=outer(w),k=tr(a),x=sub(a,b),y=C(x,W),q=C(P,W);
 ck(k===tr(b),"normalization");ck(tr(M(a,b))===0,"orthogonal alternatives");ck(eq(M(a,a),S(a,k)),"pure a");ck(eq(M(b,b),S(b,k)),"pure b");
 ck(eq(M(C(a,W),C(a,W)),S(C(a,W),25*k)),"rotated pure a");ck(tr(M(C(a,W),C(b,W)))===0,"global distinguishability unchanged");
 const z=D(x,P,1),z2=D(y,P,1);
 ck(z.every((r,i)=>r.every((x,j)=>i===j||x===0)),"initial diagonal");ck(z2.every((r,i)=>r.every((x,j)=>i===j||x===0)),"fixed output diagonal");
 ck(z.reduce((s,r,i)=>s+Math.abs(r[i]),0)===2*k*old,"initial restricted D");
 ck(z2.reduce((s,r,i)=>s+Math.abs(r[i]),0)===2*k*num,"fixed reference D numerator /25");
 ck(eq(D(y,q,25),S(C(z,W),625)),"co-transport dephasing covariance");
 ck(eq(D(x,P,1),D(C(x,I),P,1)),"identity");
 ck(eq(D(x,I,1),x),"full algebra");
 ck(eq(sub(C(R,W),S(I,25)),q),"derived reference co-transport");
 ck(!eq(q,S(P,25)),"reference mismatch");
 }
 const swap=[[1,0,0],[0,0,1],[0,1,0]];
 ck(eq(C(R,swap),R),"degenerate reference symmetry");
 ck(!eq(C(outer([0,1,0]),swap),outer([0,1,0])),"no selected degenerate basis line");
 ck(eq(C(P,swap),P),"unique isolated line");
 return JSON.stringify({checks:n,coordinate_pair:{global:"1 -> 1",fixed:"1 -> 7/25",transported:"1 -> 1"},phase_pair:{global:"1 -> 1",fixed:"0 -> 24/25",transported:"0 -> 0"},identity:"survives"});
}
console.log(verify());
