function verify(){
 const Z=[0,0],O=[1,0],I=[0,1],J=[0,-1];
 const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],cj=a=>[a[0],-a[1]],eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],sg=(a,s)=>[s*a[0],s*a[1]],nz=a=>a[0]!==0||a[1]!==0;
 const check=(b,msg)=>{if(!b)throw Error(msg)};
 const mat=(n,m,f)=>Array.from({length:n},(_,i)=>Array.from({length:m},(_,j)=>f(i,j)));
 const eye=n=>mat(n,n,(i,j)=>i===j?O:Z);
 const adj=A=>mat(A[0].length,A.length,(i,j)=>cj(A[j][i]));
 const mm=(A,B)=>mat(A.length,B[0].length,(i,j)=>A[i].reduce((s,a,k)=>nz(a)&&nz(B[k][j])?add(s,mul(a,B[k][j])):s,Z));
 const tr=A=>A.reduce((s,a,i)=>add(s,a[i]),Z);
 const same=(A,B)=>A.every((row,i)=>row.every((a,j)=>eq(a,B[i][j])));
 const sc=(A,s)=>A.map(row=>row.map(a=>sg(a,s)));
 const product=(A,w)=>w.reduce((m,k)=>mm(m,A[k]),eye(A[0].length));
 const effects=(r,z)=>Array.from({length:2*r},(_,k)=>{let a=k>>1,b=(a+1)%r,s=k%2?-1:1;return mat(r,r,(i,j)=>i===j?O:i===a&&j===b?sg(z[a],s):i===b&&j===a?sg(cj(z[a]),s):Z)});
 // Independent evaluation: no matrix products; enumerate closed paths with stay or named edge.
 const walks=(r,z,w)=>{let sum=Z;function f(start,v,t,p){if(t===w.length){if(v===start)sum=add(sum,p);return}let k=w[t],a=k>>1,b=(a+1)%r,s=k%2?-1:1;f(start,v,t+1,p);if(v===a)f(start,b,t+1,mul(p,sg(z[a],s)));if(v===b)f(start,a,t+1,mul(p,sg(cj(z[a]),s)))}for(let v=0;v<r;v++)f(v,v,0,O);return sum};
 const lift=(r,z)=>{let rows=[],sectors=[];for(let k=0;k<2*r;k++){let a=k>>1,b=(a+1)%r,s=k%2?-1:1;rows.push(Array.from({length:r},(_,j)=>j===a?O:j===b?sg(z[a],s):Z));sectors.push(k);for(let v=0;v<r;v++)if(v!==a&&v!==b){rows.push(Array.from({length:r},(_,j)=>v===j?O:Z));sectors.push(k)}}return [rows,sectors]};
 function perms(a){if(a.length===0)return [[]];return a.flatMap((v,i)=>perms(a.filter((_,j)=>i!==j)).map(p=>[v,...p]))}
 const results=[];
 for(const r of [3,4,5]){
  let z=Array(r).fill(O),q=z.slice();z[r-1]=I;q[r-1]=J;
  let A=effects(r,z),B=effects(r,q),count=0,walkChecks=0,permChecks=0,gaugeChecks=0,recover=0,identity=0,projectionChecks=0;
  function dfs(w,M,N){if(w.length){let a=tr(M),b=tr(N);check(eq(a,b),"short mismatch");check(eq(a,walks(r,z,w))&&eq(b,walks(r,q,w)),"walk mismatch");count++;walkChecks+=2}if(w.length===r-1)return;for(let k=0;k<2*r;k++)dfs([...w,k],mm(M,A[k]),mm(N,B[k]))}
  dfs([],eye(r),eye(r));
  let w=Array.from({length:r},(_,i)=>2*i),rev=w.slice().reverse(),a=tr(product(A,w)),b=tr(product(B,w));
  check(eq(a,[r,1])&&eq(b,[r,-1]),"flux mismatch");check(eq(tr(product(A,rev)),cj(a))&&eq(tr(product(B,rev)),cj(b)),"reverse");
  check(eq(a,walks(r,z,w))&&eq(b,walks(r,q,w)),"independent flux");walkChecks+=2;
  // Substitution: remove last edge, replace with first, phase cannot survive.
  let bad=w.slice();bad[r-1]=bad[0];check(eq(tr(product(A,bad)),tr(product(B,bad))),"substitution");
  // Completeness; deletion is rejected.
  let sum=AA=>AA.reduce((s,m)=>mat(r,r,(i,j)=>add(s[i][j],m[i][j])),mat(r,r,()=>Z));
  check(same(sum(A),sc(eye(r),2*r))&&same(sum(B),sc(eye(r),2*r)),"complete");
  check(!same(sum(A.slice(1)),sc(eye(r),2*r)),"incomplete accepted");
  for(let p of perms(Array.from({length:r},(_,i)=>i))){let perm=AA=>AA.map(m=>mat(r,r,(i,j)=>m[p[i]][p[j]]));check(eq(tr(product(perm(A),w)),a)&&eq(tr(product(perm(B),w)),b),"basis permutation");permChecks++}
  for(let phases of [z,q]){
   const [L,sectors]=lift(r,phases),P=mm(L,adj(L)),n=L.length;
   check(same(mm(adj(L),L),sc(eye(r),2*r)),"isometry");check(same(mm(P,P),sc(P,2*r))&&same(adj(P),P),"projection");projectionChecks+=2;
   let EE=effects(r,phases);for(let k=0;k<2*r;k++){let block=L.filter((_,i)=>sectors[i]===k);check(same(mm(adj(block),block),EE[k]),"compression");projectionChecks++}
   let roots=[O,I,[-1,0],J];
   for(let shift=0;shift<4;shift++){
    let d=Array.from({length:r},(_,i)=>roots[(i+shift)%4]),zp=phases.map((v,i)=>mul(mul(d[i],v),cj(d[(i+1)%r]))),[K]=lift(r,zp),Q=mm(K,adj(K));
    let u=[];for(let k=0;k<2*r;k++){let i=k>>1,j=(i+1)%r;u.push(d[i]);for(let v=0;v<r;v++)if(v!==i&&v!==j)u.push(d[v])}
    check(same(Q,mat(n,n,(i,j)=>mul(mul(u[i],P[i][j]),cj(u[j])))),"lift gauge");
    check(same(mat(n,n,(i,j)=>i===j?[sectors[i]+1,0]:Z),mat(n,n,(i,j)=>i===j?mul(mul(u[i],[sectors[i]+1,0]),cj(u[j])):Z)),"rho");
    gaugeChecks++;
    for(let i=0;i<n;i++)for(let j=0;j<n;j++){let f=mul(u[i],cj(u[j]));check(eq(mul(cj(f),f),O),"recovery");recover++;check(eq(mul(O,O),O),"identity");identity++}
   }
  }
  results.push({r,carrier:2*r*(r-1),shortWords:count,independentWalkChecks:walkChecks,cycle:[a,b],permutations:permChecks,gauges:gaugeChecks,projectionChecks,matrixUnitRecovery:recover,identity,negativeControls:2});
 }
 return results;
}
const a=verify(),b=verify();if(JSON.stringify(a)!==JSON.stringify(b))throw Error('replay mismatch');console.log(JSON.stringify(a,null,2));
