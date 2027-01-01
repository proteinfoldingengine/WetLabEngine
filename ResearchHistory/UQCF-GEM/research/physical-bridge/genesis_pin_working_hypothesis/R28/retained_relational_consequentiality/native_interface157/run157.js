
const I=[[1n,0n,0n],[0n,1n,0n],[0n,0n,1n]],N=[[[6n,0n,0n],[0n,0n,0n],[0n,0n,0n]],[[3n,3n,0n],[3n,3n,0n],[0n,0n,0n]],[[2n,2n,2n],[2n,2n,2n],[2n,2n,2n]]],P=N.map(n=>I.map((r,i)=>r.map((v,j)=>6n*v-n[i][j]))),A="01012102020", B="01202010120";
const m=(a,b)=>a.map(r=>r.map((_,j)=>r.reduce((s,x,k)=>s+x*b[k][j],0n))),M=w=>[...w].reduce((z,c)=>m(P[+c],z),I),mv=(a,v)=>a.map(r=>r.reduce((s,x,k)=>s+x*v[k],0n)),rank=a=>{let d=a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])-a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])+a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0]);if(d!==0n)return 3;for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)for(let k=0;k<3;k++)for(let l=k+1;l<3;l++)if(a[i][k]*a[j][l]-a[i][l]*a[j][k]!==0n)return 2;return a.flat().some(x=>x!==0n)?1:0};
const normals=[[1n,0n,0n],[1n,1n,0n],[1n,1n,1n]],F=(n,d)=>m(P[0],P[2].map((r,i)=>r.map((v,j)=>d*v+n*N[2][i][j]))),e2=[0n,0n,1n];
function zero(v){return v.every(x=>x===0n)};let pre=[M(A.slice(0,9)),M(B.slice(0,9))],same=JSON.stringify(M(A.slice(0,10)),(_,v)=>typeof v==="bigint"?String(v):v)===JSON.stringify(M(B.slice(0,10)),(_,v)=>typeof v==="bigint"?String(v):v);
let records=[[0n,1n],[1n,4n],[1n,2n],[3n,4n],[1n,1n]].map(([n,d])=>{let f=F(n,d),k=[d+2n*n,d-n,d-n],roots=normals.map(v=>zero(mv(f,v))),actual=zero(mv(f,k));return {r:[n,d],rank:rank(f),ker:k,exactKernel:actual,normalKernel:roots,sharedLineImage:mv(f,e2)}});
if(pre.some(x=>rank(x)!==2)||!same||records.some(x=>!x.exactKernel||x.rank!==2||zero(x.sharedLineImage))||records.slice(1,-1).some(x=>x.normalKernel.some(Boolean)))throw Error("interface checks failed");
let result={prefix9Incoming:pre.map((x,i)=>({word:[A,B][i].slice(0,9),rank:rank(x),supportPlane:[0,1][i],exactSupport: m(P[i],x).every((r,u)=>r.every((v,j)=>v===6n*x[u][j])),amplitudeInteger:x})),identicalAfterPenultimate:same,records};
const stringify=o=>JSON.stringify(o,(_,v)=>typeof v==="bigint"?String(v):v);

if(result.prefix9Incoming.some(x=>!x.exactSupport))throw Error('support');
console.log(stringify(result));
