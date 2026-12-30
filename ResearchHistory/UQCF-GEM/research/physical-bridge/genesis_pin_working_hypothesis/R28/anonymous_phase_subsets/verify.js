function verify(){
 const E=[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]],F=[0,1,2,3].map(k=>E.map((e,i)=>e.includes(k)?-1:i).filter(i=>i>=0));
 const z=[[ [0,0],[1,1],[1,-1],[0,2] ],[[0,0],[2,0],[-1,1],[1,1]]].map(g=>g.map(z=>z.map(BigInt)));
 const spec=[[[1,0],[1,0],[1,0]],[[1,0],[1,-1],[1,0]],[[1,0],[1,0],[1,0]],[[3,-4],[2,1],[13,-9]],[[1,0],[1,-1],[1,-1]],[[3,4],[13,-9],[2,1]]].map(x=>x.map(y=>y.map(BigInt)));
 const one=[1n,0n],neg=a=>a.map(x=>-x),star=([a,b])=>[a,-b],add=([a,b],[c,d])=>[a+c,b+d],mul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c],abs=x=>x<0n?-x:x;
 function gcd(a,b){a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b]}return a}
 function ray(a){let g=gcd(...a);if(!g)throw Error("zero overlap");return a.map(x=>x/g)}
 const prod=(...a)=>ray(a.reduce(mul,one)),key=a=>a.join(","),eq=(a,b)=>key(a)===key(b);
 function perms(a){if(!a.length)return [[]];return a.flatMap((x,i)=>perms(a.filter((_,j)=>i!==j)).map(p=>[x,...p]))}
 const P=spec.map(([t,u,v])=>{let p=[t,mul(t,u),mul(t,star(v)),mul(mul(t,u),star(v))].map(ray);return [...new Map(perms(p).filter(q=>eq(prod(q[0],q[3]),prod(q[1],q[2]))).map(q=>[q.map(key).join(";"),q])).values()]});
 const G=[[-15,-15,-27,5,33,-15],[-27,-15,-15,-15,33,5]];
 function det(A){return perms([0,1,2,3]).reduce((s,p)=>s+(p.reduce((n,x,i)=>n+p.slice(i+1).filter(y=>x>y).length,0)%2?-1:1)*p.reduce((v,j,i)=>v*A[i][j],1),0)}
 let determinantLists=G.map(g=>Array.from({length:8},(_,k)=>{let a=Array.from({length:4},(_,i)=>Array.from({length:4},(_,j)=>i===j?45:0));E.forEach(([i,j],e)=>a[i][j]=a[j][i]=g[e]*(e<3?1:((k>>(e-3))&1?-1:1)));return det(a)}));
 if(determinantLists.some(d=>d[0]!==0||d.filter(x=>x===0).length!==1))throw Error("Gram signs");
 function frame(v,reflection,swap){if(reflection)v=star(v);let a=[[one,v],[neg(star(v)),one]];return swap?[a[1],a[0]]:a}
 function overlaps(a,b){return [0,1].flatMap(r=>[0,1].map(s=>add(mul(b[r][0],star(a[s][0])),mul(b[r][1],star(a[s][1])))))}
 function edgeOptions(refA,refB,sw){let A=z[0].map(v=>frame(v,refA,0)),B=z[1].map((v,i)=>frame(v,refB,(sw>>i)&1));return E.map(([i,j],e)=>{let X=overlaps(A[i],A[j]),Y=overlaps(B[i],B[j]);return P[e].map(p=>p.map((q,k)=>[2*i+k%2,2*j+(k>>1),prod(q,X[k],star(Y[k]))]))})}
 // Method A: merge potential components; Method B: enumerate tree paths and check residual edges.
 function fitA(q){let c=Array.from({length:8},(_,i)=>i),p=c.map(()=>one);for(let [a,b,r] of q){let d=prod(p[a],r,star(p[b]));if(c[a]===c[b]){if(!eq(d,one))return false;}else{let old=c[b],n=c[a];for(let i=0;i<8;i++)if(c[i]===old){c[i]=n;p[i]=prod(p[i],d)}}}return true}
 function fitB(q){let adj=Array.from({length:8},()=>[]);for(let [a,b,r] of q){adj[a].push([b,r]);adj[b].push([a,star(r)])}let p=Array(8).fill(null);for(let i=0;i<8;i++)if(!p[i]){p[i]=one;let stack=[i];while(stack.length){let a=stack.pop();for(let [b,r] of adj[a])if(!p[b]){p[b]=prod(p[a],r);stack.push(b)}}}return q.every(([a,b,r])=>eq(prod(p[a],r),p[b]))}
 function accept(opts,es){let n=0;function walk(i,q){if(i===es.length){let a=fitA(q),b=fitB(q);if(a!==b)throw Error("independent solver mismatch");n++;return a}let any=false;for(let o of opts[es[i]]){if(walk(i+1,q.concat(o)))any=true}return any}return [walk(0,[]),n]}
 let counts=Array(64).fill(0),keys=Array.from({length:64},()=>[]),checks=0;
 for(let a=0;a<2;a++)for(let b=0;b<2;b++)for(let s=0;s<16;s++){let opts=edgeOptions(a,b,s);let cache=new Map();for(let m=0;m<64;m++){let ok=true;for(let face of F){let es=face.filter(e=>(m>>e)&1),k=es.join(",");if(!cache.has(k)){let [v,n]=accept(opts,es);checks+=n;cache.set(k,v)}if(!cache.get(k))ok=false}if(ok){counts[m]++;keys[m].push(`${a}${b}:${s}`)}}}
 let minimal=counts.map((n,m)=>m).filter(m=>!counts[m]&&E.every((_,e)=>!(m&(1<<e))||counts[m^(1<<e)]));
 if(counts[0]!==64||counts[63]!==0||E.some((_,i)=>counts[63^(1<<i)]!==0))throw Error("controls");
 for(let m=0;m<64;m++)for(let e=0;e<6;e++)if(!(m&(1<<e))&&keys[m|(1<<e)].some(x=>!keys[m].includes(x)))throw Error("monotonicity");
 // Actual input role relabeling: reverse each oriented row graph edge when new role order reverses,
 // and independently permute vertex indices. The two solvers are exercised on the transformed constraints.
 let relabel=0;for(let perm of perms([0,1,2,3]))for(let a=0;a<2;a++)for(let b=0;b<2;b++){
 let opts=edgeOptions(a,b,0);for(let face of F){let q=face.flatMap(e=>opts[e][0]);let r=q.map(([i,j,p])=>{let x=2*perm[i>>1]+i%2,y=2*perm[j>>1]+j%2;return x<y?[x,y,p]:[y,x,star(p)]});if(fitA(q)!==fitB(r))throw Error("relabel");relabel++}}
 return {phasePermutations:P.map(x=>x.length),determinants:determinantLists,counts,keys,minimal,minimalEdges:minimal.map(m=>E.filter((_,i)=>m&(1<<i)).map(e=>e.join(""))),passing:counts.filter(n=>n).length,checks,relabel};
}
console.log(JSON.stringify(verify(),null,2));
