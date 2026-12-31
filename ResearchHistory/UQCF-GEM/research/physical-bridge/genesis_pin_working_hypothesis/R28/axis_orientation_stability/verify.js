function verify(){
 const edges=[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]],raws=[[-15,-15,-27,5,33,-15],[-27,-15,-15,-15,33,5]];
 const perms3=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
 const sign=p=>p.reduce((s,x,i)=>s*(p.slice(i+1).filter(y=>y<x).length%2?-1:1),1);
 const det=m=>perms3.reduce((s,p)=>s+sign(p)*p.reduce((a,j,i)=>a*m[i][j],1),0);
 const d2=m=>m[0][0]*m[1][1]-m[0][1]*m[1][0];
 const co=(m,i,j)=>Math.abs(d2(m.filter((_,r)=>r!==i).map(r=>r.filter((_,c)=>c!==j))));
 const face=k=>[0,1,2,3].filter(i=>i!==k);
 const check=(A,k,l)=>{const r=face(k),c=face(l),N=r.map(i=>c.map(j=>A[i][j])),E=r.map(i=>c.map(j=>i===j?5:i===l&&j===k?180:90));const base=det(N);
  let bound=0;for(let i=0;i<3;i++)for(let j=0;j<3;j++)bound+=co(N,i,j)*E[i][j];
  for(const p of perms3)for(const m of [3,5,6,7])bound+=p.reduce((a,j,i)=>a*((m>>i&1)?E[i][j]:Math.abs(N[i][j])),1);
  let mx=0;for(let m=0;m<512;m++){const M=N.map((row,i)=>row.map((v,j)=>v+((m>>(3*i+j)&1)?1:-1)*E[i][j]));mx=Math.max(mx,Math.abs(det(M)-base))}
  if(!(base&&mx<2*Math.abs(base)&&mx<=bound))throw Error("box certificate");
  return [base,mx,bound,2*Math.abs(base)];
 };
 const perm4=[];for(let a=0;a<4;a++)for(let b=0;b<4;b++)for(let c=0;c<4;c++)for(let d=0;d<4;d++)if(new Set([a,b,c,d]).size===4)perm4.push([a,b,c,d]);
 const matrices=raws.map(raw=>{const A=Array.from({length:4},(_,i)=>Array.from({length:4},(_,j)=>i===j?810:0));edges.forEach(([i,j],n)=>A[i][j]=A[j][i]=raw[n]*18);return A});
 let count=0,treeChecks=0;const results=matrices.map(A=>edges.map(([k,l])=>check(A,k,l)));
 for(const p of perm4)for(const A of matrices){const M=p.map(i=>p.map(j=>A[i][j]));let graph=Array.from({length:4},()=>[]);for(const [k,l] of edges){const [b,mx,bd,lim]=check(M,k,l);count++;if(bd<lim){graph[k].push(l);graph[l].push(k)}}let reach=new Set([0]);for(let t=0;t<4;t++)for(const k of [...reach])for(const l of graph[k])reach.add(l);if(reach.size!==4)throw Error("disconnected safe graph");treeChecks++}
 const parity=[0,1,2,3].map(k=>Math.sign(matrices.reduce((s,A)=>s*det(face(0).map(i=>face(k).map(j=>A[i][j]))),1)));
 if(JSON.stringify(parity)!=="[1,-1,1,-1]")throw Error("parity");
 for(let i=0;i<4;i++)if(new Set(parity.filter((_,k)=>k!==i)).size!==2)throw Error("role control");
 return {scale:810,edgeOrder:edges,columns:["native determinant","max corner error","cofactor bound","sign flip threshold"],results,relabeledPairChecks:count,relabeledConnectedGraphs:treeChecks,cornerEvaluations:(count+12)*512,parity,commutatorLowerBound:"323/26244",scope:"exact rational box certificate; eight-class fixed axes control; no dynamics"};
}
console.log(JSON.stringify(verify(),null,2));
