function verify(){
 const I=[[1,0],[0,1]], X=[[0,1],[1,0]], Z=[[1,0],[0,-1]], J=[[0,-1],[1,0]];
 const kron=(a,b)=>a.flatMap(r=>b.map(s=>r.flatMap(x=>s.map(y=>x*y))));
 const T=a=>a[0].map((_,i)=>a.map(r=>r[i])), mul=(a,b)=>a.map(r=>T(b).map(c=>r.reduce((s,x,i)=>s+x*c[i],0))), scale=(a,k)=>a.map(r=>r.map(x=>x*k)), diag=d=>d.map((x,i)=>d.map((_,j)=>i===j?x:0)), tr=a=>a.reduce((s,r,i)=>s+r[i],0);
 const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b), flat=a=>a.flat(), dot=(a,b)=>flat(a).reduce((s,x,i)=>s+x*flat(b)[i],0);
 const A=[I,X,Z,J].map(p=>kron(p,I)), B=[I,X,Z,J].map(p=>kron(I,p)), W=scale(kron(J,J),-1), id=diag([1,1,1,1]);
 const bell=[[1,0,0,1],[1,0,0,-1],[0,1,1,0],[0,1,-1,0]], comp=id;
 const perm=a=>a.length===0?[[]]:a.flatMap((x,i)=>perm(a.filter((_,j)=>i!==j)).map(p=>[x,...p]));
 const inSpan=(m,span)=>eq(scale(m,4),m.map((r,i)=>r.map((_,j)=>span.reduce((s,p)=>s+dot(m,p)*p[i][j],0))));
 const preserves=(R,from,to)=>from.every(p=>inSpan(mul(mul(R,p),T(R)),to));
 let assertions=0;const check=(v,msg)=>{assertions++;if(!v)throw Error(msg)};
 let rows=[], phaseKeys=new Set(), orderedCount=0, swappedCount=0, rejectedCount=0;
 for(const kind of ["bell","computational"]) for(const p of perm([0,1,2,3])){
   const E=T(p.map(i=>(kind==="bell"?bell:comp)[i])), den=kind==="bell"?2:1;
   check(eq(mul(T(E),E),scale(id,den)),"basis");
   const Q=scale(mul(mul(E,diag([6,3,2,1])),T(E)),1/den);
   const parity=tr(mul(Q,W)); const local=[...A.slice(1),...B.slice(1)].map(P=>tr(mul(Q,P)));
   check(kind==="bell"?local.every(x=>x===0):local.some(x=>x!==0),"local");
   check(kind==="bell"?Math.abs(parity)>=2:parity===0,"parity");
   if(kind==="bell"){
      const W0=scale(mul(mul(T(E),W),E),1/den);
      check(W0.every((r,i)=>r.every((x,j)=>i===j?Math.abs(x)===1:x===0)),"parity diagonal");
      const v=W0.map((r,i)=>r[i]);phaseKeys.add(v.map(x=>x*v[0]).join(","));
   }
   for(let k=0;k<16;k++){
      const signs=[0,1,2,3].map(i=>(k>>i)&1?-1:1), odd=signs.reduce((s,x)=>s*x,1)<0;
      const R=scale(mul(mul(E,diag(signs)),T(E)),1/den);
      check(eq(mul(R,T(R)),id),"orthogonal");check(eq(mul(R,Q),mul(Q,R)),"state fixed");
      const ordered=preserves(R,A,A)&&preserves(R,B,B), swapped=preserves(R,A,B)&&preserves(R,B,A);
      check(ordered===!odd,"ordered parity");check(swapped===(odd&&kind==="bell"),"swap");
      if(ordered)orderedCount++;else if(swapped)swappedCount++;else rejectedCount++;
      if(ordered||swapped){const w=mul(mul(R,W),T(R));check(eq(w,W)||eq(w,scale(W,-1)),"W line");}
      rows.push(kind+":"+p.join("")+":"+k);
   }
 }
 check(phaseKeys.size===3,"three pairings");
 // Independent universe via nested distinct indices, not the permutation generator.
 const expected=[];for(const kind of ["bell","computational"])for(let a=0;a<4;a++)for(let b=0;b<4;b++)for(let c=0;c<4;c++)for(let d=0;d<4;d++)if(new Set([a,b,c,d]).size===4)for(let k=0;k<16;k++)expected.push(kind+":"+a+b+c+d+":"+k);
 const accept=x=>x.length===expected.length&&new Set(x).size===x.length&&x.slice().sort().join("|")===expected.slice().sort().join("|");
 check(accept(rows),"coverage");check(!accept(rows.slice(1)),"missing");check(!accept([rows[0],...rows.slice(0,-1)]),"duplicate");check(!accept(["bad",...rows.slice(1)]),"substitution");
 // Triple degenerate state: every diagonal balanced W must split the 3D eigenspace.
 const Q3=diag([6,2,2,2]);let tripleRejected=0;
 for(let a=0;a<4;a++)for(let b=a+1;b<4;b++){
   const w=[0,1,2,3].map(i=>i===a||i===b?1:-1), W0=diag(w);
   const i=[1,2,3].find(j=>w[j]===1), j=[1,2,3].find(j=>w[j]===-1);
   check(i!==undefined&&j!==undefined,"split triple");
   const v=[0,1,2,3].map(k=>k===i||k===j?1:0), R=id.map((r,k)=>r.map((x,m)=>x-v[k]*v[m]));
   check(eq(mul(R,Q3),mul(Q3,R)),"degenerate state fixed");
   const wnew=mul(mul(R,W0),T(R));check(!eq(wnew,W0)&&!eq(wnew,scale(W0,-1)),"parity line destroyed");
   tripleRejected++;
 }
 return {assertions,cases:rows.length,orderedCount,swappedCount,rejectedCount,phasePairings:phaseKeys.size,tripleRejected};
}
console.log(JSON.stringify(verify()));
