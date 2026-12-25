function verify(){
 const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){let t=a%b;a=b;b=t}return a};
 function rank(M,n){M=M.map(x=>x.map(BigInt));let k=0;for(let c=0;c<n&&k<M.length;c++){let j=M.findIndex((r,i)=>i>=k&&r[c]!==0n);if(j<0)continue;[M[k],M[j]]=[M[j],M[k]];for(let i=k+1;i<M.length;i++){if(M[i][c]===0n)continue;let a=M[k][c],b=M[i][c];M[i]=M[i].map((v,h)=>a*v-b*M[k][h]);let g=M[i].reduce(gcd,0n);if(g>1n)M[i]=M[i].map(v=>v/g)}k++}return k}
 function rows(d,u){let p=u.findIndex(x=>x!==0);return Array.from({length:d},(_,j)=>j).filter(j=>j!==p).map(j=>{let v=Array(d).fill(0);v[j]=u[p];v[p]=-u[j];return u.flatMap(x=>v.map(y=>x*y))})}
 const require=(x)=>{if(!x)throw Error("assertion failed")};
 let out=[],deletions=0,controls=0;
 for(let d of [2,3,4,5,9]){
  let basis=Array.from({length:d},(_,i)=>Array.from({length:d},(_,j)=>+(i===j))),rays=[...basis,Array(d).fill(1)];
  let cons=R=>R.flatMap(u=>rows(d,u)),full=cons(rays),base=cons(basis);
  let n=d*d,fn=n-rank(full,n),bn=n-rank(base,n);require(fn===1&&bn===d);
  for(let j=0;j<rays.length;j++){require(n-rank(cons(rays.filter((_,i)=>i!==j)),n)===d);deletions++}
  let diag=Array.from({length:n},(_,i)=>i%(d+1)===0?1+Math.floor(i/d):0),id=Array.from({length:n},(_,i)=>+(i%(d+1)===0));
  let pass=(R,K)=>R.every(r=>r.reduce((s,v,i)=>s+v*K[i],0)===0);
  require(pass(full,id));require(pass(base,diag));require(!pass(full,diag));controls+=3;
  out.push(`d=${d}: full nullity=${fn}, basis nullity=${bn}, all ${d+1} deletions nullity=${d}`);
 }
 return out.join("\n")+`\n5 dimensions; ${deletions} deletion controls; ${controls} matrix controls; all passed.\n`;
}
console.log(verify().trimEnd());
