const P=[[[0n,0n,0n],[0n,6n,0n],[0n,0n,6n]],[[3n,-3n,0n],[-3n,3n,0n],[0n,0n,6n]],[[4n,-2n,-2n],[-2n,4n,-2n],[-2n,-2n,4n]]],I=[[1n,0n,0n],[0n,1n,0n],[0n,0n,1n]];
const mat=(a,b)=>a.map(row=>b[0].map((_,j)=>row.reduce((s,x,k)=>s+x*b[k][j],0n))),tp=a=>a[0].map((_,j)=>a.map(r=>r[j])),abs=x=>x<0n?-x:x,eq=(a,b)=>a.every((r,i)=>r.every((x,j)=>x===b[i][j]));function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a;}function f(n,d){let g=gcd(n,d);return String(n/g)+'/'+String(d/g)}const rat=(a,d)=>a.map(r=>r.map(x=>f(x,d)));
const N=P.map(p=>p.map((r,i)=>r.map((v,j)=>6n*I[i][j]-v)));
const words=['01012102020','01202010120'];function amp(w){let x=[[0n,0n],[1n,0n],[0n,1n]];for(let i of w.slice(0,9))x=mat(P[+i],x);return x;}
const L=words.map(amp),den=6n**18n*6n;const eff=L.map(m=>N.slice(0,2).map(q=>mat(mat(tp(m),q),m)));
let zero=[[0n,0n],[0n,0n]];if(!eq(eff[0][0],zero)||!eq(eff[1][1],zero))throw Error('exclusion');
if(!eq(eff[0][1],eff[1][0].map(r=>r.map(x=>2n*x))))throw Error('ratio');
let E=eff[1][0],s=[[4n],[3n]];if(mat(mat(tp(s),E),s)[0][0]!==0n||E[0][0]*E[1][1]-E[0][1]*E[1][0]!==0n||E[0][0]<=0n)throw Error('silent rank one');
console.log(JSON.stringify({prefix:L.map(x=>rat(x,6n**9n)),rejects:eff.map(a=>a.map(x=>rat(x,den))),rankOneAndSilent:true,haarFloors:[1,2,3,4,10].map(n=>({n,floor:f(8n**BigInt(n)-5n**BigInt(n),3n*8n**BigInt(n)),upper:f(8n**BigInt(n)+2n*5n**BigInt(n),3n*8n**BigInt(n)),ratioBound:f(8n**BigInt(n)+2n*5n**BigInt(n),8n**BigInt(n)-5n**BigInt(n))}))},null,2));