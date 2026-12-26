function verify(){
  const assert=(b)=>{if(!b)throw Error("assertion failed")};
  let out={trees:0,nested_preparations:0,ordered_role_checks:0,smaller_chart_edits:0,equal_chart_controls:0,quantum_families:0,ray_states:0,within_block_pairs:0,cross_block_pairs:0,positive_hidden_pairs:0,permutation_controls:0,failed_assertions:0};
  function tree(p,g){
    const n=p.length,full=(1<<n)-1, anc=(v,w)=>{while(v>=0){if(v===w)return true;v=p[v]}return false};
    const s=g.map((_,v)=>g.reduce((sum,h,w)=>sum+(anc(w,v)?h:0),0));
    const P1=(m)=>{let a=Array(n).fill(0);for(let v=0;v<n;v++){let w=v;while(!(m>>w&1))w=p[w];a[w]+=g[v]}return a};
    const W=(a,b)=>s.reduce((z,x,i)=>z+(((a^b)>>i&1)?x*x:0),0);
    const union=(a,b)=>a|b, greatest=(a,b)=>a===b?-1:((a&b)===b?0:(a&b)===a?1:-1);
    out.trees++;assert(greatest(full,full)===-1);out.equal_chart_controls++;
    for(let m=1;m<full;m+=2){
      if(p.some((q,v)=>q>=0&&(m>>v&1)&&!(m>>q&1)))continue;
      out.nested_preparations++;
      for(const [a,b] of [[full,m],[m,full]]){assert([a,b][greatest(a,b)]===full);out.ordered_role_checks++}
      for(let v=1;v<n;v++){
        if(!(m>>v&1)||p.some((q,w)=>q===v&&(m>>w&1)))continue;
        let t=m^(1<<v);
        assert(union(m,full)===union(t,full)&&P1(full).every((x,i)=>x===g[i])&&P1(t).reduce((x,y)=>x+y,0)===g.reduce((x,y)=>x+y,0)&&W(t,full)-W(m,full)===s[v]*s[v]);
        assert(greatest(full,t)===0&&greatest(t,full)===1);out.smaller_chart_edits++;
      }
    }
  }
  function trees(n,p=[-1]){if(p.length===n){tree(p,p.map((_,i)=>i+1));return;}for(let j=0;j<p.length;j++)trees(n,[...p,j])}
  for(let n=2;n<=6;n++)trees(n);tree([-1,0,1,1,3,2,4],[5,3,4,1,4,2,2]);
  function* partitions(n,min=1){if(!n){yield [];return}for(let k=min;k<=n;k++)for(const p of partitions(n-k,k))yield [k,...p]}
  for(let N=2;N<=7;N++)for(let unused=0;unused<N;unused++)for(const dims of partitions(N-unused)){
    const sizes=unused?[...dims,unused]:dims,blocks=[];for(let k=0;k<sizes.length;k++)for(let j=0;j<sizes[k];j++)blocks.push(k);
    const rays=[];let start=0;
    const vector=(entries)=>Array.from({length:N},(_,i)=>entries[i]??[0,0]);
    for(let k=0;k<dims.length;k++){
      let m=dims[k];
      for(let j=0;j<m;j++)rays.push({k,v:vector({[start+j]:[5,0]})});
      for(let j=0;j<m-1;j++)for(const complex of [false,true])rays.push({k,v:vector({[start+j]:[3,0],[start+j+1]:complex?[0,4]:[4,0]})});
      start+=m;
    }
    const dot=(a,b)=>{let x=0,y=0;for(let i=0;i<N;i++){x+=a[i][0]*b[i][0]+a[i][1]*b[i][1];y+=a[i][0]*b[i][1]-a[i][1]*b[i][0]}return x*x+y*y};
    const weight=(r)=>sizes.map((_,k)=>r.v.reduce((z,[x,y],i)=>z+(blocks[i]===k?25-x*x-y*y:0),0));
    const dist=(a,b)=>a.reduce((z,x,i)=>z+Math.abs(x-b[i]),0);
    out.quantum_families++;
    for(const r of rays){
      assert(dot(r.v,r.v)===625);const w=weight(r);assert(w.every((x,k)=>x===25*(sizes[k]-(k===r.k?1:0))));assert(w.reduce((x,y)=>x+y,0)===25*(N-1));
      for(let i=0;i<N;i++)for(let j=0;j<N;j++)if(blocks[i]!==blocks[j]){const [a,b]=r.v[i],[c,d]=r.v[j];assert(a*c+b*d===0&&b*c-a*d===0)}
      out.ray_states++;
    }
    for(let i=0;i<rays.length;i++)for(let j=i+1;j<rays.length;j++){
      const a=rays[i],b=rays[j],w=weight(a),z=weight(b),overlap=dot(a.v,b.v),l1=dist(w,z);
      assert(l1===(a.k===b.k?0:50));
      if(a.k===b.k){out.within_block_pairs++;if(overlap<625)out.positive_hidden_pairs++}else{assert(overlap===0);out.cross_block_pairs++}
      assert(dist([...w].reverse(),[...z].reverse())===l1&&dist(z,w)===l1);out.permutation_controls++;
    }
  }
  return out;
}
console.log(JSON.stringify(verify(),null,2));
