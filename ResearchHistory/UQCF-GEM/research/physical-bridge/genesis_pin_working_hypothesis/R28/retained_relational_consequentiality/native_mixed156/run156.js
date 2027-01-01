
const I=[[1n,0n,0n],[0n,1n,0n],[0n,0n,1n]];
const N=[[[6n,0n,0n],[0n,0n,0n],[0n,0n,0n]],[[3n,3n,0n],[3n,3n,0n],[0n,0n,0n]],[[2n,2n,2n],[2n,2n,2n],[2n,2n,2n]]];
const P=N.map(n=>I.map((r,i)=>r.map((v,j)=>6n*v-n[i][j])));const A="01012102020",B="01202010120";
function trim(a){while(a.length>1&&a.at(-1)===0n)a.pop();return a}
const add=(a,b)=>trim(Array.from({length:Math.max(a.length,b.length)},(_,i)=>(a[i]??0n)+(b[i]??0n)));
const neg=a=>a.map(v=>-v),sub=(a,b)=>add(a,neg(b));
function mul(a,b){let c=Array(a.length+b.length-1).fill(0n);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)c[i+j]+=a[i]*b[j];return trim(c)}
const mm=(a,b)=>a.map((r,i)=>r.map((_,j)=>r.reduce((z,x,k)=>add(z,mul(x,b[k][j])),[0n]))),tt=a=>a.map((r,i)=>r.map((_,j)=>a[j][i])),tr=a=>a.reduce((z,r,i)=>add(z,r[i]),[0n]),cm=a=>a.map(r=>r.map(v=>[v]));
// r=1-s, sharp chosen filter at r=0; identity at r=1.
const M=(w,j)=>[...w].reduce((m,k,i)=>mm(i===j?P[k].map((row,u)=>row.map((v,l)=>[v,N[k][u][l]])):cm(P[k]),m),cm(I));
function choose(n,k){if(k<0||k>n)return 0n;let a=1n;for(let i=1;i<=k;i++)a=a*BigInt(n-i+1)/BigInt(i);return a}
function homog(a){let n=a.length-1;return Array.from({length:n+1},(_,k)=>a.reduce((v,x,i)=>v+x*choose(n-i,k-i),0n))}
function factor(a){a=trim([...a]);if(a.length===1&&a[0]===0n)return {r:0,one:0,poly:a,homog:a,sign:0};let r=0,one=0;while(a[0]===0n){a.shift();r++}while(a.length>1&&a.reduce((z,x)=>z+x,0n)===0n){let b=[];for(let i=0;i<a.length-1;i++)b.push((b[i-1]??0n)+a[i]);a=trim(b);one++}let h=homog(a);return {r,one,poly:a,homog:h,sign:h.every(x=>x>=0n)?1:h.every(x=>x<=0n)?-1:null}}
const ev=(a,n,d)=>a.reduce((z,v,i)=>z+v*n**BigInt(i)*d**BigInt(a.length-1-i),0n);
function gcd(a,b){return b===0n?(a<0n?-a:a):gcd(b,a%b)}
function frac(a,b){if(b<0n){a=-a;b=-b}let d=gcd(a,b);if(!d)throw Error("zero fraction");return [String(a/d),String(b/d)]}
const read=(e,t,n,d)=>frac(ev(e,n,d)*d**BigInt(t.length-1),6n*ev(t,n,d)*d**BigInt(e.length-1));
const wt=(t,n,d)=>frac(ev(t,n,d),3n*6n**22n*d**BigInt(t.length-1));
let result=[];
for(let j=0;j<10;j++){let ma=M(A,j),mb=M(B,j);let ra=mm(ma,tt(ma)),rb=mm(mb,tt(mb)),ta=tr(ra),tb=tr(rb),ea=P.map(p=>tr(mm(cm(p),ra))),eb=P.map(p=>tr(mm(cm(p),rb)));let gs=ea.map((e,i)=>factor(sub(mul(e,tb),mul(eb[i],ta))));let wd=factor(sub(ta,tb));let cases=[[0n,1n],[1n,2n],[1n,1n]].map(([n,d])=>({r:frac(n,d),A:ea.map(e=>read(e,ta,n,d)),B:eb.map(e=>read(e,tb,n,d)),wA:wt(ta,n,d),wB:wt(tb,n,d)}));
let diff=ma.map((row,i)=>row.map((v,k)=>factor(sub(v,mb[i][k]))));let finalSharp=ma[0].every(a=>a.every(v=>v===0n))&&mb[0].every(a=>a.every(v=>v===0n));if(!finalSharp)throw Error("not final sharp");if(gs[0].sign!==0)throw Error("not P0 support");if(JSON.stringify(cases[0].A)!==JSON.stringify(cases[0].B)||JSON.stringify(cases[0].wA)!==JSON.stringify(cases[0].wB))throw Error("sharp collision fail");
result.push({j,labels:[A[j],B[j]],amplitudeDiff:diff,weightDiff:wd,nativeGaps:gs,cases})}
const stringify=o=>JSON.stringify(o,(_,v)=>typeof v==="bigint"?v.toString():v);

for(let j=0;j<10;j++){let x=result[j];if(j===0){if(x.amplitudeDiff.flat().some(v=>v.sign!==0)||x.weightDiff.sign!==0||x.nativeGaps.some(v=>v.sign!==0))throw Error("first occurrence control");}else{if(![1,-1].includes(x.nativeGaps[1].sign)||![1,-1].includes(x.weightDiff.sign))throw Error("nonzero all-r certificate");}}
console.log(stringify(result));
