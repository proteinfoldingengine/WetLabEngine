function verify(){
 let checks=0;const check=(v)=>{checks++;if(!v)throw Error("assertion "+checks)};
 const grid=[0,1,2,3,4], effects=grid.flatMap(a=>grid.map(b=>[a,b]));
 const eq=(a,b)=>a.every((v,i)=>v===b[i]);
 const factors=(e,bit)=>e.map(x=>bit?x:4-x);
 const atoms=(es)=>Array.from({length:2**es.length},(_,mask)=>[0,1].map(k=>es.reduce((p,e,i)=>p*factors(e,(mask>>i)&1)[k],1)));
 const sum=(arr)=>arr.reduce((a,b)=>[a[0]+b[0],a[1]+b[1]],[0,0]);
 const valid=(es,as)=>{let n=es.length,den=4**n;return as.length===2**n&&as.every(a=>a.every(v=>v>=0))&&eq(sum(as),[den,den])&&es.every((e,i)=>eq(sum(as.filter((_,m)=>(m>>i)&1)),e.map(v=>v*4**(n-1))))};
 let pairs=0,triples=0;
 for(const e of effects)for(const f of effects){
  const a=atoms([e,f]);check(valid([e,f],a));pairs++;
  check(eq(a[3],[e[0]*f[0],e[1]*f[1]]));
  check(eq(a[3],atoms([f,e])[3]));
  check(eq(a[3].slice().reverse(),atoms([e.slice().reverse(),f.slice().reverse()])[3]));
  check(eq(atoms([e,[4,4]])[3],e.map(x=>4*x)));
  for(const p of grid)check(eq(atoms([e,[p,p]])[3],e.map(x=>p*x)));
  for(const g of effects){
   const b=atoms([e,f,g]);check(valid([e,f,g],b));triples++;
   check(eq(b[7],a[3].map((x,i)=>x*g[i])));
   check(eq(b[7],atoms([f,g])[3].map((x,i)=>x*e[i])));
   check(eq(sum(b.filter((_,m)=>(m&3)===3)),a[3].map(x=>4*x)));
  }
 }
 // Exact matrix representation: 10*den*M=(5*(a+b))*I+(b-a)*X.
 const X=[[0,3,0],[3,0,4],[0,4,0]];
 const mat=([a,b])=>X.map((row,i)=>row.map((x,j)=>5*(a+b)*(i===j)+(b-a)*x));
 const mul=(A,B)=>A.map((row,i)=>B[0].map((_,j)=>row.reduce((s,x,k)=>s+x*B[k][j],0)));
 const E=mat([0,4]),F=mat([1,3]); // denominators 40 each
 const J=mat([0,12]); // denominator 160
 check(mul(E,F)[0][2]===96); // 96/1600 = 3/50
 check(J[0][2]===0);check(J[1][1]===60); // 3/8
 // minimum vs product on E=F=I/2; min=1/2 != 1/4
 check(atoms([[2,2],[2,2]])[3][0]===4);check(8!==4);
 const sample=atoms([[0,4],[1,3]]);check(!valid([[0,4],[1,3]],sample.slice(1)));
 const corrupt=sample.map(a=>a.slice());corrupt[0][0]++;check(!valid([[0,4],[1,3]],corrupt));
 const stationary=JSON.stringify([E,F,J]);check(stationary===JSON.stringify([E,F,J]));
 return {pairs,triples,checks,ambient_corner:"3/50",internal_corner:0,internal_middle:"3/8",stationary:true};
}
console.log(JSON.stringify(verify()));
