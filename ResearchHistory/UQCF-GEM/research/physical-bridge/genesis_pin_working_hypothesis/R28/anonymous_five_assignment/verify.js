function census(){
 const E=[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]],F=[0,1,2,3].map(k=>E.map((e,i)=>e.includes(k)?-1:i).filter(i=>i>=0));
 const z=[[[0,0],[1,1],[1,-1],[0,2]],[[0,0],[2,0],[-1,1],[1,1]]].map(g=>g.map(v=>v.map(BigInt)));
 const spec=[[[1,0],[1,0],[1,0]],[[1,0],[1,-1],[1,0]],[[1,0],[1,0],[1,0]],[[3,-4],[2,1],[13,-9]],[[1,0],[1,-1],[1,-1]],[[3,4],[13,-9],[2,1]]].map(a=>a.map(v=>v.map(BigInt)));
 const one=[1n,0n],neg=a=>a.map(x=>-x),conj=([a,b])=>[a,-b],add=([a,b],[c,d])=>[a+c,b+d],mul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c],abs=x=>x<0n?-x:x;
 function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a}
 function ray(a){let g=gcd(...a);if(!g)throw Error("zero");return a.map(x=>x/g)}
 const prod=(...a)=>ray(a.reduce(mul,one)),key=a=>a.join(","),eq=(a,b)=>key(a)===key(b);
 function perms(a){return a.length?a.flatMap((x,i)=>perms(a.filter((_,j)=>i!==j)).map(p=>[x,...p])):[[]]}
 const P=spec.map(([t,u,v])=>{let p=[t,mul(t,u),mul(t,conj(v)),mul(mul(t,u),conj(v))].map(ray);return [...new Map(perms(p).filter(q=>eq(prod(q[0],q[3]),prod(q[1],q[2]))).map(q=>[q.map(key).join(";"),q])).values()]});
 const G=[[-15,-15,-27,5,33,-15],[-27,-15,-15,-15,33,5]];
 function det(A){return perms([0,1,2,3]).reduce((s,p)=>s+(p.reduce((n,x,i)=>n+p.slice(i+1).filter(y=>x>y).length,0)%2?-1:1)*p.reduce((v,j,i)=>v*A[i][j],1),0)}
 const determinants=G.map(g=>Array.from({length:8},(_,k)=>{let a=Array.from({length:4},(_,i)=>Array.from({length:4},(_,j)=>i===j?45:0));E.forEach(([i,j],e)=>a[i][j]=a[j][i]=g[e]*(e<3?1:((k>>(e-3))&1?-1:1)));return det(a)}));
 if(determinants.some(d=>d[0]!==0||d.filter(x=>x===0).length!==1))throw Error("Gram");
 function frame(v,refl,swap){if(refl)v=conj(v);let a=[[one,v],[neg(conj(v)),one]];return swap?[a[1],a[0]]:a}
 function overlaps(a,b){return [0,1].flatMap(r=>[0,1].map(s=>add(mul(b[r][0],conj(a[s][0])),mul(b[r][1],conj(a[s][1])))))}
 function options(a,b,s){let A=z[0].map(v=>frame(v,a,0)),B=z[1].map((v,i)=>frame(v,b,(s>>i)&1));return E.map(([i,j],e)=>{let X=overlaps(A[i],A[j]),Y=overlaps(B[i],B[j]);return P[e].map(p=>p.map((q,k)=>[2*i+k%2,2*j+(k>>1),prod(q,X[k],conj(Y[k]))]))})}
 function merge(q){let c=Array.from({length:8},(_,i)=>i),p=c.map(()=>one);for(let [a,b,r] of q){let d=prod(p[a],r,conj(p[b]));if(c[a]===c[b]){if(!eq(d,one))return false;}else{let old=c[b],n=c[a];for(let i=0;i<8;i++)if(c[i]===old){c[i]=n;p[i]=prod(p[i],d)}}}return true}
 function traverse(q){let adj=Array.from({length:8},()=>[]);for(let [a,b,r] of q){adj[a].push([b,r]);adj[b].push([a,conj(r)])}let p=Array(8).fill(null);for(let i=0;i<8;i++)if(!p[i]){p[i]=one;let todo=[i];while(todo.length){let a=todo.pop();for(let [b,r] of adj[a])if(!p[b]){p[b]=prod(p[a],r);todo.push(b)}}}return q.every(([a,b,r])=>eq(prod(p[a],r),p[b]))}
 let checks=0;function accept(opts,es){let witness=null;function walk(i,q,indices){if(i===es.length){let a=merge(q),b=traverse(q);if(a!==b)throw Error("solver mismatch");checks++;if(a&&witness===null)witness=indices;return}opts[es[i]].forEach((o,j)=>walk(i+1,q.concat(o),indices.concat(j)))}walk(0,[],[]);return witness}
 const R=[];for(let a=0;a<2;a++)for(let b=0;b<2;b++)for(let s=0;s<16;s++){let opts=options(a,b,s),cache=new Map(),faces=Array.from({length:64},(_,m)=>F.map(f=>{let es=f.filter(e=>(m>>e)&1),k=es.join(",");if(!cache.has(k))cache.set(k,accept(opts,es));return cache.get(k)}));R.push({a,b,s,faces})}
 const pair=(s,i,j)=>((s>>i)^(s>>j))&1,representative=r=>`${r.a}${r.b}:${r.s}`;
 let rows=[],relabel=0;
 for(let m=0;m<64;m++){
  let four=R.filter(r=>r.faces[m].every(v=>v!==null));
  let five=[],counts=[0,0,0,0];
  for(let k=0;k<4;k++)for(let split=0;split<4;split++)if(split!==k){
   let [i,j]=[0,1,2,3].filter(v=>v!==k&&v!==split);
   for(let r of R)if(r.faces[m].every((v,h)=>h===k||v!==null)){
    for(let t of R)if(t.faces[m][k]!==null&&pair(r.s,i,j)===pair(t.s,i,j)){
     counts[k]++;five.push([k,split,representative(r),representative(t),r.faces[m],t.faces[m][k]]);
    }
   }
  }
  // Independently compare by grouping candidates on the literal signed B edge dot.
  let groupCounts=[0,0,0,0];
  for(let k=0;k<4;k++)for(let split=0;split<4;split++)if(split!==k){
   let [i,j]=[0,1,2,3].filter(v=>v!==k&&v!==split),e=E.findIndex(v=>v[0]===i&&v[1]===j);
   let signed=r=>G[1][e]*(((r.s>>i&1)===(r.s>>j&1))?1:-1);
   let bins=new Map();for(let t of R)if(t.faces[m][k]!==null)bins.set(signed(t),(bins.get(signed(t))??0)+1);
   for(let r of R)if(r.faces[m].every((v,h)=>h===k||v!==null))groupCounts[k]+=bins.get(signed(r))??0;
  }
  if(counts.some((v,i)=>v!==groupCounts[i]))throw Error("pair census mismatch");
  if(four.length&&!five.length)throw Error("four implies <=5");
  rows.push({mask:m,four:four.length,fiveCount:five.length,omittedFaceCounts:counts,minimum:four.length?4:five.length?5:6,witness:five[0]??null});
 }
 // Relabel all pair parity checks, including reversed edge order, with independent bit permutation.
 for(let p of perms([0,1,2,3]))for(let s=0;s<16;s++)for(let t=0;t<16;t++)for(let [i,j] of E){let sw=x=>p.reduce((a,v,k)=>a|((x>>k&1)<<v),0);if((pair(s,i,j)===pair(t,i,j))!==(pair(sw(s),p[i],p[j])===pair(sw(t),p[i],p[j])))throw Error("relabel");relabel++}
 const summary=[4,5,6].map(v=>rows.filter(r=>r.minimum===v).length);
 if(summary[0]!==45||rows[63].minimum!==6)throw Error("reviewed boundaries");
 for(let r of rows)for(let e=0;e<6;e++)if(!(r.mask>>e&1)&&rows[r.mask|1<<e].minimum<r.minimum)throw Error("monotonicity");
 return {determinants,placements:checks,relabel,summary,stars:[rows[25],rows[52]],rows};
}
console.log(JSON.stringify(census(),null,2));
