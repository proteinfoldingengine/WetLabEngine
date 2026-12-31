function verify(){
 const assert=(v)=>{if(!v)throw Error("assertion failed")};
 const pop=x=>{let n=0;while(x){x&=x-1;n++}return n};
 const add=(a,b)=>((a+b)&3)+4*(((a>>2)+(b>>2))&3);
 const neg=a=>((-a)&3)+4*((-(a>>2))&3);
 const trans=Array.from({length:16},(_,t)=>Array.from({length:16},(_,x)=>add(t,x)));
 let subsets=0,translations=0,ratioChecks=0,freeChecks=0,divisibility=0,profilePairs=0,profileFree=0;
 const hist={};
 for(let m=1;m<65536;m++){
   const members=[];for(let x=0;x<16;x++)if(m>>x&1)members.push(x);
   const a=members[0],H=[];
   for(let t=0;t<16;t++){
     let image=0;for(const x of members)image|=1<<trans[t][x];
     translations++;if(image===m)H.push(t);
   }
   const cand=[];
   for(const y of members){
     const t=add(y,neg(a));let valid=true;
     for(const x of members)if(!(m>>add(x,t)&1)){valid=false;break}
     if(valid)cand.push(t);ratioChecks++;
   }
   assert(H.join(",")==cand.sort((a,b)=>a-b).join(","));
   assert(H.includes(0)&&members.length%H.length===0);divisibility++;
   for(const t of H)for(const x of members){assert(t===0||add(t,x)!==x);freeChecks++}
   hist[H.length]=(hist[H.length]||0)+1;subsets++;
 }
 const h4=m=>Array.from({length:4},(_,i)=>i).filter(t=>Array.from({length:4},(_,x)=>x).every(x=>((m>>x)&1)===((m>>((x+t)%4))&1)));
 for(let a=1;a<16;a++)for(let b=1;b<16;b++){
   const H=h4(a).filter(t=>h4(b).includes(t));
   assert(pop(a)%H.length===0&&pop(b)%H.length===0);profilePairs++;
   for(const t of H)for(const m of [a,b])for(let x=0;x<4;x++)if(m>>x&1){assert(t===0||(x+t)%4!==x);profileFree++}
 }
 const mat=(v)=>v.map(x=>v.map(y=>x*y));
 const P=mat([1,2,2]),Q=mat([1,-2,2]),R=[[1,0,0],[0,2,0],[0,0,3]],s=[1,-1,1];
 const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
 const conj=(a,s)=>a.map((row,i)=>row.map((x,j)=>x*s[i]*s[j]));
 const mul=(a,b)=>a.map(row=>b[0].map((_,j)=>row.reduce((sum,x,k)=>sum+x*b[k][j],0)));
 const tr=a=>a.reduce((z,r,i)=>z+r[i],0);
 const scale=(a,k)=>a.map(r=>r.map(x=>x*k));
 assert(eq(mul(P,P),scale(P,9))&&eq(mul(Q,Q),scale(Q,9)));assert(tr(P)===9&&tr(Q)===9);
 assert(eq(conj(P,s),Q)&&eq(conj(Q,s),P)&&eq(conj(R,s),R));
 assert(tr(mul(P,Q))===1&&tr(mul(P,P))===81);
 const E=Array.from({length:3},(_,i)=>Array.from({length:3},(_,j)=>Array.from({length:3},(_,k)=>+(i===j&&j===k))));
 const tuple=[R,P,Q,...E];let words=0,identity=0,recovery=0,permutations=0,scalarControls=0;
 const id=[1,1,1];for(const A of tuple){assert(eq(conj(A,id),A));identity++}
 function walk(a,b,n){if(!n){assert(tr(a)===tr(b));words++;return;}for(const A of tuple)walk(mul(a,A),mul(b,conj(A,s)),n-1)}
 for(let n=1;n<=4;n++)walk(E.reduce((a,b)=>a.map((r,i)=>r.map((x,j)=>x+b[i][j]))),E.reduce((a,b)=>a.map((r,i)=>r.map((x,j)=>x+b[i][j]))),n);
 for(let i=0;i<3;i++)for(let j=0;j<3;j++){let M=Array.from({length:3},(_,a)=>Array.from({length:3},(_,b)=>+(a===i&&b===j)));assert(eq(conj(conj(M,s),s),M));recovery++}
 for(const a of [0,1,2])for(const b of [0,1,2])if(a!==b){let p=[a,b,3-a-b];let perm=A=>p.map(i=>p.map(j=>A[i][j]));let sp=p.map(i=>s[i]);assert(eq(conj(perm(P),sp),perm(Q))&&eq(conj(perm(R),sp),perm(R)));permutations++}
 for(const k of [1,-1])for(const A of tuple){assert(eq(conj(A,s.map(x=>x*k)),conj(A,s)));scalarControls++}
 // Phase exponents in Z4, two full-support profiles: {0,2} has a unique swap; {0,1} does not.
 assert(eq(h4(5),[0,2]));assert(eq(h4(3),[0]));assert(eq(h4(5).filter(t=>h4(1).includes(t)),[0]));
 // Partial-support control: projection e0 is fixed by a non-scalar diagonal action.
 assert(eq(conj(E[0],s),E[0])&&!eq(conj(P,s),P));
 // Wrong candidate fails the projection exchange.
 assert(!eq(conj(P,[1,1,-1]),Q));
 return {subsets,translations,ratioChecks,freeChecks,divisibility,hist,profilePairs,profileFree,words,identity,recovery,permutations,scalarControls,adversarialControls:5};
}
console.log(JSON.stringify(verify()));
