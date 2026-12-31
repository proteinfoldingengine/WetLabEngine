function verify(){
 const check=(b)=>{if(!b)throw Error("assertion failed")};
 const parts=[];function gen(a){if(a.length===4){parts.push(a);return}for(let k=0;k<=Math.max(...a)+1;k++)gen([...a,k])}gen([0]);
 const moves=(support,a)=>{const s=new Set();for(let i=0;i<4;i++)if(support&(1<<i))s.add(a[i]);return s.size>1};
 const binary=(s,c)=>!!(s&c)&&!!(s&(15^c));
 let collections=0,cases=0,feasible=0,infeasible=0,partitionChecks=0,cutChecks=0,coarseningChecks=0;
 const histogram={};
 function compare(S){
  collections++; for(let t=0;t<S.length;t++)for(let A=0;A<(1<<S.length);A++){
   if(A&(1<<t))continue;cases++;
   let p=Infinity,b=Infinity;
   for(const a of parts){partitionChecks++;
    const moved=S.map(s=>moves(s,a));if(!moved[t]||moved.some((v,i)=>v&&(A&(1<<i))))continue;
    const cost=moved.filter(Boolean).length-1;p=Math.min(p,cost);
    const phase=a.find((v,i)=>S[t]&(1<<i));let c=0;for(let i=0;i<4;i++)if(a[i]===phase)c|=1<<i;
    check(binary(S[t],c));check(S.every((s,i)=>!binary(s,c)||moved[i]));coarseningChecks++;
   }
   for(let c=0;c<16;c++){cutChecks++;
    if(!binary(S[t],c)||S.some((s,i)=>(A&(1<<i))&&binary(s,c)))continue;
    b=Math.min(b,S.filter(s=>binary(s,c)).length-1);
   }
   check(p===b);if(Number.isFinite(p)){feasible++;histogram[p]=(histogram[p]??0)+1}else infeasible++;
  }
 }
 function subsets(a,start){if(a.length)compare(a);if(a.length===4)return;for(let s=start;s<16;s++)subsets([...a,s],s+1)}subsets([],1);
 // Repeated supports denote distinct rank-one rays, not duplicate projections.
 const before=cases;compare([5,3,6,6,4]);compare([3,3,7,12]);compare([3,12,1]);const weightedCases=cases-before;
 // Exact rank-one projector numerators; norms unchanged under signs.
 const v=[[1,0,1],[1,1,0],[0,1,1],[0,1,2],[0,0,1]],u=[1,1,-1],rho=[1,2,3];
 const outer=x=>x.flatMap(a=>x.map(b=>a*b));const eq=(a,b)=>a.every((x,i)=>x===b[i]);const apply=(x,s)=>x.map((v,i)=>v*s[i]);
 const moved=v.map(x=>!eq(outer(x),outer(apply(x,u))));check(eq(moved,[true,false,true,true,false]));
 // Distances squared computed as 1-(inner/norm)^2; exact integer rational output.
 const d2=v.map(x=>{let n=x.reduce((s,a)=>s+a*a,0),k=x.reduce((s,a,i)=>s+a*a*u[i],0);return [n*n-k*k,n*n]});check(eq(d2[0],[4,4])&&eq(d2[3],[16,25]));
 let matrixUnits=0,identityRecords=0,relabel=0,silent=0;
 for(let i=0;i<3;i++)for(let j=0;j<3;j++){let E=Array(9).fill(0);E[3*i+j]=1;const conj=(M,s)=>M.map((v,k)=>v*s[Math.floor(k/3)]*s[k%3]);check(eq(conj(conj(E,u),u),E));matrixUnits++;}
 check(eq(rho,rho.map((a,i)=>u[i]*a*u[i])));
 for(const x of v){check(eq(outer(x),outer(apply(x,[1,1,1]))));identityRecords++;}
 const perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
 for(const p of perms){const re=x=>p.map(i=>x[i]);check(eq(v.map(x=>!eq(outer(re(x)),outer(apply(re(x),re(u))))),moved));relabel++}
 for(const x of [[1,1,0],[0,0,1]]){check(eq(outer(x),outer(apply(x,u))));silent++}
 // Reject degenerate extension: swap e1/e2 preserves scalar density, moves singleton target.
 const singleton=[0,1,0],swap=[0,0,1];check(!eq(outer(singleton),outer(swap)));
 // Reject setwise extension: one-record collection admits no moved target under a setwise symmetry.
 check(!eq(outer(v[0]),outer(apply(v[0],u))));
 // Three phase classes can move all triangle edges; no binary cut reproduces this exact pattern.
 check([3,5,6].every(s=>moves(s,[0,1,2,2])));check(!Array.from({length:16},(_,c)=>c).some(c=>[3,5,6].every(s=>binary(s,c))));
 // Anchor feasibility direct graph connectivity against each exact minimum independently.
 let graphCases=0;for(let t=1;t<16;t++)for(let a=0;a<32768;a++){
  const groups=[1,2,4,8];for(let s=1;s<16;s++)if(a&(1<<(s-1))){let z=s;for(let i=0;i<4;i++)if(s&(1<<i))z|=groups[i];for(let i=0;i<4;i++)if(z&(1<<i))groups[i]=z}
  const graphPossible=groups.some((g,i)=>(t&(1<<i))&&!!(t&(~g)));
  const cutPossible=Array.from({length:16},(_,c)=>c).some(c=>binary(t,c)&&!Array.from({length:15},(_,i)=>i+1).some(s=>(a&(1<<(s-1)))&&binary(s,c)));
  check(graphPossible===cutPossible);graphCases++;
 }
 return {collections,cases,feasible,infeasible,partitionChecks,cutChecks,coarseningChecks,histogram,weightedCases,graphCases,matrixUnits,identityRecords,relabel,silent,moved,d2};
}
console.log(JSON.stringify(verify(),null,2));
