function verify(){
 const R=[0,1,2,3], F=R.map(k=>R.filter(i=>i!==k)),E=R.flatMap(i=>R.filter(j=>j>i).map(j=>[i,j]));
 function perms(a){return a.length?a.flatMap((x,i)=>perms(a.filter((_,j)=>j!==i)).map(p=>[x,...p])):[[]]}
 function parity(p){let z=1;for(let i=0;i<p.length;i++)for(let j=i+1;j<p.length;j++)if(p[i]>p[j])z=-z;return z}
 function det(A){return perms(A.map((_,i)=>i)).reduce((s,p)=>s+parity(p)*p.reduce((v,j,i)=>v*A[i][j],1),0)}
 function bareiss(A){let B=A.map(x=>x.slice()), d=1,sg=1;for(let k=0;k<B.length-1;k++){if(!B[k][k]){let j=B.findIndex((v,i)=>i>k&&v[k]);if(j<0)return 0;[B[k],B[j]]=[B[j],B[k]];sg=-sg}let pivot=B[k][k];for(let i=k+1;i<B.length;i++)for(let j=k+1;j<B.length;j++){let v=(pivot*B[i][j]-B[i][k]*B[k][j])/d;if(!Number.isInteger(v))throw Error("division");B[i][j]=v}for(let i=k+1;i<B.length;i++)B[i][k]=0;d=pivot}return sg*B.at(-1).at(-1)}
 function sub(A,f,g){return f.map(i=>g.map(j=>A[i][j]))}
 function check(v){if(!v)throw Error("assert")}
 function gram(a){let A=R.map(i=>R.map(j=>i===j?45:0));E.forEach(([i,j],k)=>A[i][j]=A[j][i]=a[k]);return A}
 const G=gram([-15,-15,-27,5,33,-15]), H=gram([-27,-15,-15,-15,33,5]);
 let n=0;
 for(const A of [G,H]){
  for(let m=1;m<16;m++){let f=R.filter(i=>m>>i&1),a=sub(A,f,f);check(det(a)===bareiss(a));check(det(a)>=0);n++}
  check(det(A)===0);check(F.every(f=>det(sub(A,f,f))>0))
 }
 const cross=[G,H].map(A=>F.map(f=>F.map(g=>{let a=sub(A,f,g);check(det(a)===bareiss(a));n++;return det(a)})));
 check(Math.min(...cross.flat(2).map(Math.abs))===25920); // 45^3*64/225
 let gauges=0;for(let m=0;m<64;m++){let e=(i,j)=>m>>E.findIndex(([x,y])=>x===Math.min(i,j)&&y===Math.max(i,j))&1;
 if(!F.every(([i,j,k])=>(e(i,j)^e(i,k)^e(j,k))===0))continue;gauges++;let s=[0,...R.slice(1).map(j=>e(0,j))];check(E.every(([i,j])=>e(i,j)===(s[i]^s[j])))}
 check(gauges===8);
 let relabel=0,pairing=0;
 for(const p of perms(R)){
  let C=[G,H].map(A=>R.map(i=>R.map(j=>A[p[i]][p[j]])));
  let X=C.map(A=>F.map(f=>F.map(g=>det(sub(A,f,g)))));
  for(let k of R)for(let l of R){check(Math.sign(X[0][k][l]*X[1][k][l])===Math.sign(cross[0][p[k]][p[l]]*cross[1][p[k]][p[l]]));relabel++}
  for(let c of [-1,1]){let s=R.map(k=>c*Math.sign(X[0][0][k]*X[1][0][k]));
   check(R.every(i=>new Set(R.filter(k=>k!==i).map(k=>s[k])).size===2));pairing++;
  }
 }
 // rational bracket for root 4*d*d +16*d = 128/225; d<1/18.
 const residual=(a,b)=>225*(4*a*a+16*a*b)-128*b*b;
 check(residual(1,29)<0&&residual(1,28)>0&&residual(1,18)>0);
 // Entry budgets for each ordered pair of distinct faces.
 let budgets=0;for(let k of R)for(let l of R)if(k!==l){let diag=0,shared=0,missing=0;for(let i of F[k])for(let j of F[l]){if(i===j)diag++;else if(F[k].includes(j)||F[l].includes(i))shared++;else missing++}check(diag===2&&shared===6&&missing===1);budgets++}
 return {determinantChecks:n,crossScaled:cross,denominator:45**3,gauges,relabel,pairing,budgets,rootBracket:["1/29","1/28"],rootApprox:2*Math.sqrt(233)/15-2};
}
console.log(JSON.stringify(verify(),null,2));
