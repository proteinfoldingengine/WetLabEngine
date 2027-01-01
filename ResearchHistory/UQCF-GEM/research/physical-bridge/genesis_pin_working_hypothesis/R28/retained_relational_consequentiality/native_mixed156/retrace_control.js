
const I=[[1n,0n,0n],[0n,1n,0n],[0n,0n,1n]],P=[[[0n,0n,0n],[0n,6n,0n],[0n,0n,6n]],[[3n,-3n,0n],[-3n,3n,0n],[0n,0n,6n]],[[4n,-2n,-2n],[-2n,4n,-2n],[-2n,-2n,4n]]];
const A="01012102020",B="01202010120";
const mul=(a,b)=>a.map(r=>r.map((_,j)=>r.reduce((s,x,k)=>s+x*b[k][j],0n))), tr=a=>a.reduce((s,r,i)=>s+r[i],0n), T=a=>a.map((r,i)=>r.map((_,j)=>a[j][i])),gcd=(a,b)=>b===0n?(a<0n?-a:a):gcd(b,a%b),f=(a,b)=>{let d=gcd(a,b);return [String(a/d),String(b/d)]},M=w=>[...w].reduce((x,c)=>mul(P[+c],x),I);
const stat=w=>{let m=M(w),R=mul(m,T(m)),t=tr(R);return {weight:f(t,3n*6n**BigInt(2*w.length)),reads:P.map(p=>f(tr(mul(p,R)),6n*t)),amp:m.map(r=>r.map(v=>f(v,6n**BigInt(w.length))))}};
const wind=w=>[...w].slice(1).reduce((z,c,i)=>z+((Number(c)-Number(w[i])+3)%3===1?1:-1),0)/3;
let output=[];for(let i=0;i<A.length;i++)if(A[i]===B[i])for(let j=0;j<3;j++)if(j!==+A[i]){let a=A.slice(0,i+1)+j+A[i]+A.slice(i+1),b=B.slice(0,i+1)+j+B[i]+B.slice(i+1),aa=stat(a),bb=stat(b);let x=aa.reads[1].map(BigInt),y=bb.reads[1].map(BigInt);output.push({i,j,a,b,winds:[wind(a),wind(b)],A:aa,B:bb,gap:f(x[0]*y[1]-y[0]*x[1],x[1]*y[1])})}
let result={original:[stat(A),stat(B)],prefix9:[stat(A.slice(0,10)),stat(B.slice(0,10))],prefix4:[stat(A.slice(0,5)),stat(B.slice(0,5))],output};
if(JSON.stringify(result.prefix9[0].amp)!==JSON.stringify(result.prefix9[1].amp))throw Error("prefix not equal");if(output.filter(x=>x.gap[0]!=="0").length!==2||output.some(x=>x.i!==4&&x.gap[0]!=="0"))throw Error("read controls");

console.log(JSON.stringify(result,null,2));
