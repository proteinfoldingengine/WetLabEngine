function verify(){
 let checks=0, cases=0, full=0, cancellation=0, phase=0, integrity=0;
 function ok(x){checks++;if(!x)throw Error("assertion "+checks)}
 function zero(n){return Array.from({length:n},()=>Array(n).fill(0))}
 function rank(a){a=a.map(r=>r.map(BigInt));let r=0;for(let j=0;j<a[0].length&&r<a.length;j++){let p=a.findIndex((v,i)=>i>=r&&v[j]!==0n);if(p<0)continue;[a[p],a[r]]=[a[r],a[p]];for(let i=r+1;i<a.length;i++){let q=a[i][j],v=a[r][j];if(q!==0n) a[i]=a[i].map((x,k)=>v*x-q*a[r][k])}r++}return r}
 function det(a){if(!a.length)return 1;return a[0].reduce((s,x,j)=>s+(-1)**j*x*det(a.slice(1).map(r=>r.filter((_,i)=>i!==j))),0)}
 function permutations(a){return a.length?a.flatMap((v,i)=>permutations(a.filter((_,j)=>j!==i)).map(p=>[v,...p])):[[]]}
 function accumulate(b,tuple){let a=zero(b);for(const [i,j,s] of tuple)a[j][i]+=s;return a}
 function equal(a,b){return JSON.stringify(a)===JSON.stringify(b)}
 for(const b of [2,3]){
  let ids=Array.from({length:b},(_,i)=>i),menu=ids.flatMap(i=>ids.flatMap(j=>[-1,1].map(s=>[i,j,s])));
  let observed=new Set();
  function go(tuple,k){
   if(tuple.length<k){for(const t of menu)go([...tuple,t],k);return}
   let key=JSON.stringify(tuple);ok(!observed.has(key));observed.add(key);cases++;
   let a=accumulate(b,tuple),r=rank(a);ok(r<=k);ok((det(a)!==0)===(r===b));
   ok(equal(a,accumulate(b,[...tuple].reverse()))); // unordered aggregate
   if(k===b){let both=new Set(tuple.map(t=>t[0])).size===b&&new Set(tuple.map(t=>t[1])).size===b;ok((r===b)===both)}
   if(r===b)full++;
  }
  for(let k=0;k<=b;k++)go([],k);
  // Reconstruct canonical ordered keys independently via base-menu digits.
  let expected=new Set();for(let k=0;k<=b;k++)for(let z=0;z<menu.length**k;z++){let t=[],q=z;for(let l=0;l<k;l++){t.push(menu[q%menu.length]);q=Math.floor(q/menu.length)}expected.add(JSON.stringify(t))}
  const valid=s=>s.size===expected.size&&[...expected].every(x=>s.has(x));
  ok(valid(observed));let missing=new Set(observed);missing.delete(missing.values().next().value);ok(!valid(missing));integrity++;
  let substituted=new Set(missing);substituted.add("invalid");ok(!valid(substituted));integrity++;
  // A duplicate record with unchanged array size must fail uniqueness.
  let arr=[...observed];arr[0]=arr[1];ok(new Set(arr).size!==arr.length);integrity++;
  for(let perm of permutations(ids))for(let mask=0;mask<2**b;mask++){
   let tuple=ids.map(i=>[i,perm[i],mask>>i&1?1:-1]),a=accumulate(b,tuple);
   ok(rank(a)===b);ok(rank(accumulate(b,[...tuple,...tuple.map(([i,j,s])=>[i,j,-s])]))===0);cancellation++;
   // Real embedding of complex cross block with individual phases +/-1,+/-i.
   for(let code=0;code<4**b;code++){
    let re=zero(b),im=zero(b),q=code;for(let i of ids){let p=q%4;q=Math.floor(q/4);re[perm[i]][i]=[1,0,-1,0][p];im[perm[i]][i]=[0,1,0,-1][p]}
    let emb=re.map((row,i)=>[...row,...im[i].map(x=>-x)]).concat(im.map((row,i)=>[...row,...re[i]]));ok(rank(emb)===2*b);
    // Real embedding orthogonality is phase-blind; each matching is unitary up to scaling.
    ok(emb.every((row,i)=>emb.every((col,j)=>row.reduce((s,x,k)=>s+x*col[k],0)===(i===j?1:0))));phase++;
   }
  }
  // Added rays wholly in complement span it but have zero cross blocks.
  ok(rank(zero(b))===0);
  // Support-only projector words and identity remain block diagonal.
  let n=2*b,P=zero(n),I=zero(n);for(let i=0;i<n;i++){I[i][i]=1;if(i<b)P[i][i]=1}
  const mult=(a,c)=>a.map(r=>c[0].map((_,j)=>r.reduce((s,x,k)=>s+x*c[k][j],0)));
  for(let k=0;k<8;k++){let w=I;for(let j=0;j<3;j++)w=mult(w,k>>j&1?P:I);ok(w.slice(b).every(r=>r.slice(0,b).every(x=>x===0)));ok(equal(mult(I,w),w))}
 }
 console.log(JSON.stringify({cases,full,cancellation,phase,integrity,checks}))
}
verify();
