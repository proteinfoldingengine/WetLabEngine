"use strict";
function verify(){
 const Z=[0,0], C=(r,i=0)=>[r,i], add=(a,b)=>C(a[0]+b[0],a[1]+b[1]), mul=(a,b)=>C(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]), cj=a=>C(a[0],-a[1]), mat=(n,m,f)=>Array.from({length:n},(_,i)=>Array.from({length:m},(_,j)=>f(i,j))), mm=(a,b)=>mat(a.length,b[0].length,(i,j)=>a[i].reduce((s,x,k)=>add(s,mul(x,b[k][j])),Z)), adj=a=>mat(a[0].length,a.length,(i,j)=>cj(a[j][i])), con=a=>a.map(r=>r.map(cj)), tr=a=>a.reduce((s,r,i)=>add(s,r[i]),Z), scale=(a,k)=>a.map(r=>r.map(x=>mul(x,C(k)))), ident=n=>mat(n,n,(i,j)=>C(+(i===j))), sum=a=>a.reduce((p,q)=>mat(p.length,p[0].length,(i,j)=>add(p[i][j],q[i][j]))), dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0), det=(a,b,c)=>a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0]), eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
 const counts={};function check(k,cond){if(!cond)throw Error(k+" failed");counts[k]=(counts[k]||0)+1}
 const v=[[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]], mirror=v.map(([x,y,z])=>[x,-y,z]), rotated=v.map(([x,y,z])=>[-y,x,z]);
 const S=([x,y,z])=>[[C(1+z),C(x,-y)],[C(x,y),C(1-z)]], stack=u=>u.flatMap(S), es=u=>u.map(x=>mm(adj(S(x)),S(x))), A=es(v), B=es(mirror), R=es(rotated), N=stack(v), M=stack(mirror), P=mm(N,adj(N)), Q=mm(M,adj(M));
 for(const T of [N,M])check("isometry",eq(mm(adj(T),T),scale(ident(2),16)));
 for(const T of [P,Q]){check("projector",eq(mm(T,T),scale(T,16)));check("rank",eq(tr(T),C(32)));check("selfAdjoint",eq(T,adj(T)))}
 check("unequalFixedProjections",!eq(P,Q));check("complexConjugation",eq(con(P),Q));
 for(let i=0;i<4;i++){check("single",eq(tr(A[i]),tr(B[i])));check("singleFormula",eq(tr(A[i]),C(8)));for(let j=0;j<4;j++){let ab=tr(mm(A[i],A[j]));check("pair",eq(ab,tr(mm(B[i],B[j]))));check("pairFormula",eq(ab,C(32+8*dot(v[i],v[j]))));for(let k=0;k<4;k++){let t=tr(mm(mm(A[i],A[j]),A[k])),b=tr(mm(mm(B[i],B[j]),B[k]));check("tripleFormula",eq(t,C(128+32*(dot(v[i],v[j])+dot(v[j],v[k])+dot(v[k],v[i])),16*det(v[i],v[j],v[k]))));check("tripleConjugation",eq(cj(t),b));check("properRotation",eq(t,tr(mm(mm(R[i],R[j]),R[k]))));}}}
 check("orientationReject",!eq(tr(mm(mm(A[0],A[1]),A[2])),tr(mm(mm(B[0],B[1]),B[2]))));
 function perms(a){return a.length?a.flatMap((x,i)=>perms(a.filter((_,j)=>i!==j)).map(p=>[x,...p])):[[]]}
 for(const p of perms([0,1,2,3])){let [i,j,k]=p;check("simultaneousSectorRelabel",!eq(tr(mm(mm(A[i],A[j]),A[k])),tr(mm(mm(B[i],B[j]),B[k]))));}
 const planar=[[1,0,0],[-1,0,0],[0,0,1],[0,0,-1]];check("planarIsometry",eq(mm(adj(stack(planar)),stack(planar)),scale(ident(2),8)));check("planarMirror",eq(es(planar),es(planar.map(([x,y,z])=>[x,-y,z]))));
 const rho=mat(8,8,(i,j)=>C(i===j?1+Math.floor(i/2):0)),U=mat(8,8,(i,j)=>C(i===j?(Math.floor(i/2)%2?-1:1):0));check("stationaryDensity",eq(mm(mm(U,rho),adj(U)),rho));check("unitary",eq(mm(U,adj(U)),ident(8)));
 for(let i=0;i<8;i++)for(let j=0;j<8;j++){let E=mat(8,8,(r,c)=>C(+(r===i&&c===j)));check("matrixUnitRecovery",eq(mm(mm(adj(U),mm(mm(U,E),adj(U))),U),E));check("identityPointwise",eq(mm(mm(ident(8),E),ident(8)),E));}
 return {counts,firstTripleNumerator:tr(mm(mm(A[0],A[1]),A[2])),reflectedTripleNumerator:tr(mm(mm(B[0],B[1]),B[2])),denominator:4096,interpretation:"formal distinction only; no occurrence"};
}
const a=verify(),b=verify(); if(JSON.stringify(a)!==JSON.stringify(b)) throw Error('replay mismatch'); console.log(JSON.stringify(a,null,2));
