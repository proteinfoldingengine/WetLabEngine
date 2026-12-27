function verify(){
const n=12, B=[[1,0,0,1],[1,0,0,-1],[0,1,1,0],[0,1,-1,0]],W=[[0,0,0,-1],[0,0,1,0],[0,1,0,0],[-1,0,0,0]];
let checks=0, spectra=0, cases=0, zero=0, forced=0, records=[];
function ok(v){checks++;if(!v)throw Error("assertion "+checks)}
function perms(a){return a.length? a.flatMap((x,i)=>perms(a.filter((_,j)=>j!==i)).map(p=>[x,...p])):[[]]}
const ps=perms([0,1,2,3]);
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
for(let i=0;i<4;i++)for(let j=0;j<4;j++)ok(dot(B[i],B[j])===(i===j?2:0));
function mat(w){return B[0].map((_,i)=>B[0].map((_,j)=>B.reduce((s,v,k)=>s+w[k]*v[i]*v[j],0)))}
function parity(w){let M=mat(w); // M=2n rho
ok(M.reduce((s,r,i)=>s+r[i],0)===2*n);
for(let a=0;a<2;a++)for(let b=0;b<2;b++){
let l=M[2*a][2*b]+M[2*a+1][2*b+1],r=M[a][b]+M[a+2][b+2];
ok(l===(a===b?n:0));ok(r===(a===b?n:0));}
for(let k=0;k<4;k++)for(let i=0;i<4;i++)ok(dot(M[i],B[k])===2*w[k]*B[k][i]);
let x=M.reduce((s,r,i)=>s+dot(r,W[i]),0);ok(x%2===0);return x/2}
function expected(a){let r=[];for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)r.push(2*(a[i]+a[j])-n);return [...new Set(r)].sort((a,b)=>a-b)}
function equal(a,b){return JSON.stringify(a)===JSON.stringify(b)}
function validate(a){return a.length===4&&a.every(x=>Number.isInteger(x)&&x>=0)&&a.reduce((s,x)=>s+x,0)===n}
for(let a=0;a<=n;a++)for(let b=0;b<=a;b++)for(let c=0;c<=b;c++){let d=n-a-b-c;if(d<0||d>c)continue;let v=[a,b,c,d];ok(validate(v));spectra++;let seen=new Set();for(const p of ps){seen.add(parity(p.map(i=>v[i])));cases++}let s=[...seen].sort((a,b)=>a-b);ok(equal(s,expected(v)));if(s.includes(0))zero++;else forced++;records.push(JSON.stringify([v,s]))}
let universe=[];for(let a=0;a<=n;a++)for(let b=0;b<=n-a;b++)for(let c=0;c<=n-a-b;c++){let d=n-a-b-c;universe.push([a,b,c,d].sort((x,y)=>y-x).join(","))}
let independently=[...new Set(universe)].sort(),actual=records.map(x=>JSON.parse(x)[0].join(",")).sort();ok(equal(independently,actual));
function match(xs){return xs.length===records.length&&equal([...xs].sort(),[...records].sort())}
ok(match(records));ok(!match(records.slice(1)));ok(!match([...records,records[0]]));ok(!match([records[1],...records.slice(1)]));ok(!match([JSON.stringify([[12,0,0,0],[0]]),...records.slice(1)]));ok(!validate([13,0,0,-1]));
ok(equal(expected([6,6,0,0]),[-12,0,12]));ok(equal(expected([6,3,2,1]),[-6,-4,-2,2,4,6]));ok(equal(expected([3,3,3,3]),[0]));ok(equal(expected([12,0,0,0]),[-12,12]));
return {spectra,cases,zero,forced,checks};
}
console.log(JSON.stringify(verify()));
