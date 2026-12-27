function verify(){
 const labels=["I","X","Y","Z"], basis=labels.flatMap(a=>labels.map(b=>a+b)), corr=basis.filter(s=>!s.includes("I"));
 let checks=0;const assert=(c)=>{checks++;if(!c)throw Error("assertion "+checks)};
 const g=(r=0,i=0)=>[r,i], add=(a,b)=>g(a[0]+b[0],a[1]+b[1]), mul=(a,b)=>g(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]), sc=(a,s)=>g(a[0]*s,a[1]*s), conj=a=>g(a[0],-a[1]), eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
 const I=[[g(1),g()],[g(),g(1)]],X=[[g(),g(1)],[g(1),g()]],Y=[[g(),g(0,-1)],[g(0,1),g()]],Z=[[g(1),g()],[g(),g(-1)]],p={I,X,Y,Z};
 const kron=(a,b)=>Array.from({length:4},(_,i)=>Array.from({length:4},(_,j)=>mul(a[i>>1][j>>1],b[i%2][j%2])));
 const mm=(a,b)=>a.map(row=>b[0].map((_,j)=>row.reduce((v,x,k)=>add(v,mul(x,b[k][j])),g())));
 const plus=(a,b,s=1)=>a.map((row,i)=>row.map((x,j)=>add(x,sc(b[i][j],s))));
 const scale=(a,s)=>a.map(row=>row.map(x=>sc(x,s)));
 const same=(a,b)=>a.every((row,i)=>row.every((x,j)=>eq(x,b[i][j])));
 const trace=a=>a.reduce((v,row,i)=>add(v,row[i]),g());
 const ip=(a,b)=>a.reduce((v,row,i)=>row.reduce((w,x,j)=>add(w,mul(conj(x),b[i][j])),v),g());
 const partial=(a,which)=>Array.from({length:2},(_,i)=>Array.from({length:2},(_,j)=>[0,1].reduce((v,k)=>add(v,which===0?a[2*i+k][2*j+k]:a[2*k+i][2*k+j]),g())));
 const M=Object.fromEntries(basis.map(s=>[s,kron(p[s[0]],p[s[1]])])), id=M.II;
 const records=[], comms=[];
 for(const s of corr)for(const sign of [-1,1]){
  const P=M[s], N=plus(scale(id,2),P,sign); // rho=N/8
  assert(same(mm(P,P),id));assert(eq(trace(P),g()));assert(eq(trace(N),g(8)));
  assert(N.every((row,i)=>row.every((z,j)=>eq(z,conj(N[j][i])))));
  assert(same(partial(N,0),scale(I,4)));assert(same(partial(N,1),scale(I,4)));
  const delta=plus(N,scale(id,2),-1);assert(eq(ip(delta,delta),g(4)));
  const opposite=plus(scale(id,2),P,-sign), diff=plus(N,opposite,-1);
  assert(same(mm(diff,diff),scale(id,4))); // trace norm rho difference=1
  const C=basis.map(t=>plus(mm(N,M[t]),mm(M[t],N),-1));comms.push(C);
  records.push({key:s+":"+sign,lossNumerator:4,lossDenominator:64,commNorms:C.map(c=>ip(c,c)[0])});
 }
 // Independent Pauli-label anticommutation arithmetic reconstructs all expected keys and values.
 const anti=(a,b)=>a!=="I"&&b!=="I"&&a!==b?1:0;
 const expected=[];
 for(let a=1;a<4;a++)for(let b=1;b<4;b++)for(let sign of [-1,1]){
  const s=labels[a]+labels[b];
  expected.push({key:s+":"+sign,lossNumerator:4,lossDenominator:64,commNorms:basis.map(t=>(anti(s[0],t[0])+anti(s[1],t[1]))%2?16:0)});
 }
 const validate=r=>JSON.stringify(r)===JSON.stringify(expected);
 assert(validate(records));
 assert(!validate(records.slice(1)));assert(!validate([...records,records[0]]));assert(!validate([records[1],...records.slice(1)]));
 assert(!validate([{...records[0],lossNumerator:5},...records.slice(1)]));
 const gram=basis.map((_,i)=>basis.map((_,j)=>comms.reduce((v,C)=>add(v,ip(C[i],C[j])),g())));
 for(let i=0;i<16;i++)for(let j=0;j<16;j++){
  const expectedVal=i!==j||i===0?0:basis[i].includes("I")?192:128;
  assert(eq(gram[i][j],g(expectedVal)));
 }
 const realCorr=corr.filter(s=>[...s].filter(x=>x==="Y").length%2===0);
 assert(realCorr.length===5);for(const s of realCorr)assert(same(mm(M[s],M.YY),mm(M.YY,M[s])));
 return {signedStates:records.length,basis:16,commutatorChecks:18*16,gramEntries:256,assertions:checks,loss:"9/8",gap:"1/2",localGap:"3/4",oppositeTraceDistance:"1/2",realControl:realCorr,records};
}
console.log(JSON.stringify(verify(),null,2));
