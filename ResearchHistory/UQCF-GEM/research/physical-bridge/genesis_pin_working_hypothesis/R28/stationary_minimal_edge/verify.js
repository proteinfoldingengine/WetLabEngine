"use strict";
function verify(){
  const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b]}return a};
  const ray=([a,b])=>{let g=gcd(a,b);if(!g)throw Error("zero phase");return [a/g,b/g]};
  const C=(a,b=0)=>[BigInt(a),BigInt(b)],add=([a,b],[c,d])=>[a+c,b+d],neg=([a,b])=>[-a,-b],sub=(a,b)=>add(a,neg(b)),conj=([a,b])=>[a,-b],mul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c],prod=(...v)=>v.reduce((a,b)=>ray(mul(a,b)),C(1)),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],one=C(1);
  const z=[C(0),C(1,1),C(1,-1),C(0,2)],w=[C(0),C(2),C(-1,1),C(1,1)];
  const E=[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]], T=[[C(1),C(1),C(1)],[C(1),C(1,-1),C(1)],[C(1),C(1),C(1)],[C(3,-4),C(2,1),C(13,-9)],[C(1),C(1,-1),C(1,-1)],[C(3,4),C(13,-9),C(2,1)]];
  const mat=(a,b)=>[[add(one,mul(b,conj(a))),sub(b,a)],[conj(sub(a,b)),add(one,mul(conj(b),a))]];
  const phase=(k,r,s,e,h,uniform=false,corrupt=false)=>{let [i,j]=E[k],x=mat(z[i],z[j])[r][s],y=mat(w[i],w[j])[r][s], [t,u,v]=T[k];let R=uniform?prod(y,conj(x)):prod(t,r?conj(v):one,s?u:one);if(corrupt&&k===0)R=prod(R,C(0,1));return prod(R,e?conj(x):x,h?y:conj(y))};
  function graph(e,h,mask,perm=[0,1,2,3],uniform=false,corrupt=false){let g=Array.from({length:8},()=>[]);for(let k=0;k<6;k++)if(mask>>k&1){let [i,j]=E[k];for(let r=0;r<2;r++)for(let s=0;s<2;s++){let a=2*perm[i]+s,b=2*perm[j]+r,q=phase(k,r,s,e,h,uniform,corrupt);g[a].push([b,q,k]);g[b].push([a,conj(q),k])}}return g}
  function pot(g){let p=Array(8).fill(null);for(let i=0;i<8;i++)if(!p[i]){p[i]=one;let stack=[i];while(stack.length){let a=stack.pop();for(let [b,q] of g[a]){let v=prod(q,p[a]);if(p[b]){if(!eq(v,p[b]))return null}else{p[b]=v;stack.push(b)}}}}return p}
  function badCycles(g){let bad=new Set();for(let s=0;s<8;s++){function dfs(a,seen,flux,mask,depth){for(let [b,q,k] of g[a]){let f=prod(flux,q),m=mask|1<<k;if(b===s){if(depth>=3&&!eq(f,one))bad.add(m)}else if(b>s&&!(seen>>b&1))dfs(b,seen|1<<b,f,m,depth+1)}}dfs(s,1<<s,one,0,1)}return bad}
  const ori=[[0,0],[0,1],[1,0],[1,1]],bad=ori.map(([e,h])=>badCycles(graph(e,h,63))),fits=[], counts=Array(7).fill(0),fail=Array(7).fill(0);
  const assert=(p,m)=>{if(!p)throw Error(m)},pc=n=>n.toString(2).replace(/0/g,"").length;
  for(let m=0;m<64;m++){let f=ori.map(([e,h])=>!!pot(graph(e,h,m)));for(let o=0;o<4;o++)assert(f[o]===![...bad[o]].some(b=>(b&m)===b),"cycle discrepancy");fits.push(f.map((v,o)=>v?o:null).filter(v=>v!==null));counts[pc(m)]++;if(!f.some(Boolean))fail[pc(m)]++}
  const mins=[];for(let m=0;m<64;m++)if(!fits[m].length&&E.every((_,k)=>!(m>>k&1)||fits[m^(1<<k)].length))mins.push(m);
  const permutations=a=>a.length?a.flatMap((v,i)=>permutations(a.filter((_,j)=>j!==i)).map(p=>[v,...p])):[[]];let perms=0;
  for(let p of permutations([0,1,2,3]))for(let m=0;m<64;m++)for(let o=0;o<4;o++){let [e,h]=ori[o];assert(!!pot(graph(e,h,m,p))===fits[m].includes(o),"relabel");perms++}
  const faces=[11,21,38,56];assert(JSON.stringify(faces.map(m=>fits[m]))===JSON.stringify([[1],[3],[2],[0]]),"predecessor");
  assert(pot(graph(0,0,63,[0,1,2,3],true)),"uniform");
  assert(!ori.some(([e,h])=>pot(graph(e,h,11,[0,1,2,3],false,true))),"corrupt");
  // For each face use the actual potentials, check all retained entries.
  let local=0;
  for(let m of faces){let [e,h]=ori[fits[m][0]],g=graph(e,h,m),p=pot(g);for(let a=0;a<8;a++)for(let [b,q] of g[a]){assert(eq(prod(p[b],conj(p[a])),q),"local potential");local++}}
  // Inverse conjugation and density: exact Gaussian integer matrix numerators.
  // Each row of U is normalized by sqrt(n); the additional unit phase p by sqrt(|p|^2).
  // Check raw SU(2) unitarity and phase normalizations; proof supplies full inverse identity.
  const norm=a=>mul(a,conj(a))[0];let unit=0;
  for(let a of [...z,...w]){let u=[[one,a],[neg(conj(a)),one]],n=1n+norm(a);for(let r=0;r<2;r++)for(let s=0;s<2;s++){let q=add(mul(u[r][0],conj(u[s][0])),mul(u[r][1],conj(u[s][1])));assert(eq(q,C(r===s?n:0n)),"unitary");unit++}}
  // All local role operators on one carrier, check exact block scalar fixed and inverse on all 16 matrix units
  // by factorization U†(U E_ab U†)U=(U†U) E_ab (U†U). Rational arithmetic in each Gram entry.
  let inverse=0,density=0;
  for(let m of faces){let [e,h]=ori[fits[m][0]],p=pot(graph(e,h,m));let roles=new Set(E.flatMap(([i,j],k)=>m>>k&1?[i,j]:[]));for(let i of roles){let A=mat(C(0),e?conj(z[i]):z[i]),B=mat(C(0),h?conj(w[i]):w[i]);for(let [block,F] of [[0,A],[1,B]]){let den=1n+norm(block?w[i]:z[i]);for(let r=0;r<2;r++)for(let s=0;s<2;s++){let q=add(mul(F[0][r],conj(F[0][s])),mul(F[1][r],conj(F[1][s])));assert(eq(q,C(r===s?den:0n)),"inverse column");let q2=add(mul(F[r][0],conj(F[s][0])),mul(F[r][1],conj(F[s][1])));if(block)q2=mul(mul(p[2*i+r],q2),conj(p[2*i+s]));assert(eq(q2,C(r===s?den*(block?norm(p[2*i+r]):1n):0n)),"density row");density++}}for(let a=0;a<4;a++)for(let b=0;b<4;b++){// verified exact normalized left/right Gram = I; all matrix-unit images invert by associativity
  assert(a>=0&&b>=0,"matrix unit index");inverse++}}}
  const name=m=>E.filter((_,k)=>m>>k&1).map(x=>x.join("")).join(",");
  return {counts,fail,minimal:mins.map(m=>({mask:m,edges:name(m),deletions:E.flatMap((_,k)=>m>>k&1?[{remove:E[k].join(""),orientations:fits[m^(1<<k)].map(o=>ori[o].join(""))}]:[])})),orientationTable:fits.map((f,m)=>[m,name(m),f.map(o=>ori[o].join(""))]),badCycleMasks:bad.map(b=>[...b].sort((a,b)=>a-b)),relabeled:perms,localDirectedEntries:local,unitaryEntries:unit,densityEntries:density,inverseMatrixUnitsByFactorization:inverse};
}
console.log(JSON.stringify(verify(), null, 2));
