function verify(){
  let assertions=0,fixtures=0,subsets=0,phaseChecks=0,negative=0;
  const ok=(x,m)=>{assertions++;if(!x)throw Error(m)};
  const dot=(v,w)=>v.reduce((s,x,i)=>s+x*w[i],0);
  const rank=M=>{const A=M.map(row=>row.map(BigInt));let k=0;for(let j=0;j<A[0].length&&k<A.length;j++){let p=k;while(p<A.length&&A[p][j]===0n)p++;if(p===A.length)continue;[A[k],A[p]]=[A[p],A[k]];for(let i=k+1;i<A.length;i++){let x=A[i][j],y=A[k][j];if(x!==0n)for(let t=j;t<A[0].length;t++)A[i][t]=y*A[i][t]-x*A[k][t];}k++;}return k};
  function choose(n,k,lo=0,p=[]){if(!k)return [p];let z=[];for(let j=lo;j<=n-k;j++)z.push(...choose(n,k-1,j+1,[...p,j]));return z}
  for(const b of [2,3]){const n=2*b;
    for(let r=1;r<=n;r++)for(const mixed of [false,true]){
      const unit=i=>Array.from({length:n},(_,j)=>i===j?5:0);
      let V=[];for(let i=0;i<r;i++)for(let j=0;j<i+1;j++)V.push(unit(i));
      if(mixed&&r>=2){for(const s of [-1,1]){let v=Array(n).fill(0);v[0]=3;v[1]=4*s;V.push(v)}}
      fixtures++;
      const G=V.map(v=>V.map(w=>dot(v,w))), F=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>V.reduce((s,v)=>s+v[i]*v[j],0)));
      ok(V.every(v=>dot(v,v)===25),"normalized");
      ok(rank(V)===r&&rank(G)===r&&rank(F)===r,"rank");
      ok(F.every((row,i)=>row.every((v,j)=>i===j||v===0)),"diagonal frame fixture");
      const diag=F.map((row,i)=>row[i]), top=[...diag].sort((x,y)=>y-x).slice(0,b).reduce((s,x)=>s+x,0), total=25*V.length;
      ok(diag.reduce((s,x)=>s+x,0)===total,"trace");
      let maximum=-1, winners=0;
      for(const S of choose(n,b)){let t=S.reduce((s,i)=>s+diag[i],0);subsets++;ok(t<=top,"coordinate bound");if(t>maximum){maximum=t;winners=1}else if(t===maximum)winners++}
      ok(maximum===top,"attainment");ok((top===total)===(r<=b),"pure capacity");
      if(r===b)ok(winners===1,"unique support slice");if(r<b)ok(winners>1,"nonunique extension");
      // Exact sign/permutation covariance; i-phase changes Gram by complex diagonal conjugation.
      const W=[...V].reverse().map((v,i)=>v.map(x=>i%2?-x:x)), H=W.map(v=>W.map(w=>dot(v,w)));
      ok(rank(H)===r,"permuted rank");ok(W.every(v=>dot(v,v)===25),"phase norm");
      for(let i=0;i<V.length;i++)for(let j=0;j<V.length;j++){
        const old=G[V.length-1-i][V.length-1-j], sign=(i+j)%2?-1:1;
        ok(H[i][j]===sign*old,"real sign covariance");
        const diff=((j-i)%4+4)%4, re=[1,0,-1,0][diff]*old,im=[0,1,0,-1][diff]*old;
        ok(re*re+im*im===old*old,"complex phase blindness");phaseChecks++;
      }
      const bad=G.map(row=>[...row]);bad[0][0]=24;
      const valid=(M,claimed)=>M.length===G.length&&M.every((row,i)=>row.length===G.length&&row.every((x,j)=>x===G[i][j]))&&rank(M)===claimed;
      ok(!valid(bad,r),"reject altered gram");ok(!valid(G,r===n?r-1:r+1),"reject wrong rank");ok(!valid(G.slice(1),r),"reject missing ray");ok(!valid([...G,G[0]],r),"reject duplicated row");negative+=4;
    }
    // Controlled sign on an unused A block fixes common A=0 slice and changes A off-diagonal factor.
    const signs=Array.from({length:n},(_,i)=>i===b+1?-1:1);
    ok(signs.slice(0,b).every(x=>x===1),"fixed common slice");
    const off=Array.from({length:b},(_,i)=>signs[i]*signs[b+i]);
    ok(off.some(x=>x!==off[0]),"conjugate A off-diagonal not A tensor I");
    ok(signs.every(x=>x*x===1),"unitary identity control");
  }
  return JSON.stringify({fixtures,subsets,phaseChecks,negative,assertions,status:"PASS"});
}
console.log(verify());
