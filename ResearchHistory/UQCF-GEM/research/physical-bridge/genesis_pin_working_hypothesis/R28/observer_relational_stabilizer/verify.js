/* Observer54 deterministic exact integer verifier. Run node verify.js. */
function verify(){
 const edges=[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]];
 let checks=0;function ck(x){checks++;if(!x)throw Error("assert "+checks)}
 let types={},rows=[],minEven=6,minConnected=6,even=0,connected=0,stabilizers=0,oddWitnesses=0;
 for(let g=0;g<64;g++){
  const A=Array.from({length:4},(_,i)=>Array.from({length:4},(_,j)=>i===j?4:0));
  let n=0;edges.forEach(([i,j],k)=>{if(g>>k&1){A[i][j]=A[j][i]=1;n++}});
  for(let i=0;i<4;i++)ck(A[i][i]>A[i].reduce((s,x,j)=>s+(i===j?0:x),0));
  ck(A.reduce((s,v,i)=>s+v[i],0)===16);
  const R=A.map(v=>v.map(Boolean));for(let k=0;k<4;k++)for(let i=0;i<4;i++)for(let j=0;j<4;j++)R[i][j]=R[i][j]||(R[i][k]&&R[k][j]);
  const parent=[0,1,2,3];function root(x){while(x!==parent[x])x=parent[x];return x}
  edges.forEach(([i,j],k)=>{if(g>>k&1)parent[root(i)]=root(j)});
  for(let i=0;i<4;i++)for(let j=0;j<4;j++)ck(R[i][j]===(root(i)===root(j)));
  let groups=[];for(let i=0;i<4;i++)if(!groups.some(v=>v.includes(i)))groups.push([0,1,2,3].filter(j=>R[i][j]));
  let sizes=groups.map(v=>v.length).sort((a,b)=>b-a),type=sizes.join("+");types[type]=(types[type]||0)+1;
  let allEven=sizes.every(x=>x%2===0),actual=0,odd=0;
  if(allEven){even++;minEven=Math.min(minEven,n)}
  if(groups.length===1){connected++;minConnected=Math.min(minConnected,n)}
  // Explicit matrix-unit products along paths, represented by nonzero E_ij coefficient.
  let units=new Set([0,5,10,15]);edges.forEach(([i,j],k)=>{if(g>>k&1){units.add(4*i+j);units.add(4*j+i)}});
  let changed=true;while(changed){changed=false;for(let u of [...units])for(let v of [...units])if(u%4===Math.floor(v/4)){let w=4*Math.floor(u/4)+v%4;if(!units.has(w)){units.add(w);changed=true}}}
  ck(units.size===sizes.reduce((s,x)=>s+x*x,0));for(let i=0;i<4;i++)for(let j=0;j<4;j++)ck(units.has(4*i+j)===R[i][j]);
  for(let s=0;s<16;s++){
   const d=[0,1,2,3].map(i=>s>>i&1?-1:1);
   let ok=A.every((v,i)=>v.every((x,j)=>d[i]*x*d[j]===x)),pred=groups.every(v=>v.every(i=>d[i]===d[v[0]])),det=d.reduce((a,b)=>a*b,1);
   ck(ok===pred);
   if(ok){actual++;stabilizers++;if(det===-1){odd++;oddWitnesses++}}
   if(ok&&allEven){ck(det===1);if(groups.length===2){const ordered=groups.flat().map(i=>d[i]);ck(ordered[0]===ordered[1]&&ordered[2]===ordered[3]);ck(ordered[0]*ordered[3]===ordered[1]*ordered[2])}else ck(d.every(x=>x===d[0]))}
   rows.push({key:g*16+s,ok,det});
  }
  ck(actual===2**groups.length);ck((odd===0)===allEven);
 }
 // Independently reconstruct the full key set and expected signs using recursive edge/sign choices.
 let expected=new Map();
 function bits(n,prefix=[],out=[]){if(prefix.length===n){out.push(prefix);return out}bits(n,[...prefix,0],out);bits(n,[...prefix,1],out);return out}
 for(let graph of bits(6))for(let sign of bits(4)){
  let g=graph.reduce((s,x,i)=>s+x*2**i,0),s=sign.reduce((s,x,i)=>s+x*2**i,0);
  expected.set(g*16+s,{ok:edges.every(([i,j],k)=>!graph[k]||sign[i]===sign[j]),det:(sign.reduce((a,b)=>a+b,0)%2)?-1:1});
 }
 function validate(a){if(a.length!==expected.size)return false;let keys=new Set();for(let v of a){if(keys.has(v.key)||!expected.has(v.key))return false;keys.add(v.key);let e=expected.get(v.key);if(v.ok!==e.ok||v.det!==e.det)return false}return keys.size===expected.size}
 ck(validate(rows));ck(!validate(rows.slice(1)));ck(!validate([...rows,rows[0]]));ck(!validate([rows[1],...rows.slice(1)]));ck(!validate([{...rows[0],key:1024},...rows.slice(1)]));ck(!validate([{...rows[0],ok:!rows[0].ok},...rows.slice(1)]));ck(!validate([{...rows[0],det:-rows[0].det},...rows.slice(1)]));
 ck(minEven===2);ck(minConnected===3);
 return {graphs:64,signCases:rows.length,types,even,connected,minEven,minConnected,stabilizers,oddWitnesses,checks};
}
console.log(JSON.stringify(verify()));
