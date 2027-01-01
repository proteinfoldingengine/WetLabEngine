
const I=[[1n,0n,0n],[0n,1n,0n],[0n,0n,1n]];
const N=[[[6n,0n,0n],[0n,0n,0n],[0n,0n,0n]],[[3n,3n,0n],[3n,3n,0n],[0n,0n,0n]],[[2n,2n,2n],[2n,2n,2n],[2n,2n,2n]]];
const P=N.map(n=>I.map((r,i)=>r.map((v,j)=>6n*v-n[i][j])));const A="01012102020",B="01202010120";
function trim(a){while(a.length>1&&a.at(-1)===0n)a.pop();return a}
const add=(a,b)=>trim(Array.from({length:Math.max(a.length,b.length)},(_,i)=>(a[i]??0n)+(b[i]??0n)));
const neg=a=>a.map(v=>-v),sub=(a,b)=>add(a,neg(b)),scale=(a,k)=>trim(a.map(v=>v*k));
function mul(a,b){let c=Array(a.length+b.length-1).fill(0n);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)c[i+j]+=a[i]*b[j];return trim(c)}
const mm=(a,b)=>a.map((r,i)=>r.map((_,j)=>r.reduce((z,x,k)=>add(z,mul(x,b[k][j])),[0n]))),tt=a=>a.map((r,i)=>r.map((_,j)=>a[j][i])),tr=a=>a.reduce((z,r,i)=>add(z,r[i]),[0n]),cm=a=>a.map(r=>r.map(v=>[v]));
const M=w=>[...w].reduce((m,k)=>mm(I.map((r,i)=>r.map((v,j)=>[6n*v,-N[k][i][j]])),m),cm(I));
function choose(n,k){if(k<0||k>n)return 0n;let a=1n;for(let i=1;i<=k;i++)a=a*BigInt(n-i+1)/BigInt(i);return a}
function homog(a){let n=a.length-1;return Array.from({length:n+1},(_,k)=>a.reduce((v,x,i)=>v+x*choose(n-i,k-i),0n))}
function factor(a){a=trim([...a]);if(a.length===1&&a[0]===0n)return {s:0,one:0,poly:a,homog:a};let s=0,one=0;while(a[0]===0n){a.shift();s++}while(a.length>1&&a.reduce((z,x)=>z+x,0n)===0n){let b=[];for(let i=0;i<a.length-1;i++)b.push((b[i-1]??0n)+a[i]);a=trim(b);one++}return {s,one,poly:a,homog:homog(a)}}
const evalAt=(a,n,d)=>a.reduce((z,v,i)=>z+v*n**BigInt(i)*d**BigInt(a.length-1-i),0n);
function gcd(a,b){return b===0n?(a<0n?-a:a):gcd(b,a%b)}
function frac(a,b){if(b<0n){a=-a;b=-b}let d=gcd(a,b);return [String(a/d),String(b/d)]}
const ra=mm(M(A),tt(M(A))),rb=mm(M(B),tt(M(B))),ta=tr(ra),tb=tr(rb);
const ea=P.map(p=>tr(mm(cm(p),ra))),eb=P.map(p=>tr(mm(cm(p),rb)));
const gaps=ea.map((e,i)=>sub(mul(e,tb),mul(eb[i],ta)));
const read=(e,t,n,d)=>frac(evalAt(e,n,d)*d**BigInt(t.length-1),6n*evalAt(t,n,d)*d**BigInt(e.length-1));
let result={ampDiff:M(A).map((r,i)=>r.map((v,j)=>factor(sub(v,M(B)[i][j])))),weightDiff:factor(sub(ta,tb)),nativeGaps:gaps.map(factor),half:{A:ea.map(e=>read(e,ta,1n,2n)),B:eb.map(e=>read(e,tb,1n,2n)),wA:frac(evalAt(ta,1n,2n),3n*6n**22n*2n**BigInt(ta.length-1)),wB:frac(evalAt(tb,1n,2n),3n*6n**22n*2n**BigInt(tb.length-1))},endpoints:[0n,1n].map(n=>({n,A:ea.map(e=>read(e,ta,n,1n)),B:eb.map(e=>read(e,tb,n,1n))}))};
const stringify=o=>JSON.stringify(o,(_,v)=>typeof v==="bigint"?v.toString():v);

// Exact assertions from prospectively frozen comparison.
if (!result.nativeGaps[1].homog.every(x=>x<0n)||!result.weightDiff.homog.every(x=>x>0n)) throw Error('sign certificate failed');
if (result.nativeGaps[1].s!==3||result.nativeGaps[1].one!==1||result.weightDiff.s!==4||result.weightDiff.one!==1) throw Error('factor control failed');
if (result.endpoints.some(x=>stringify(x.A)!==stringify(x.B))) throw Error('endpoint control failed');
console.log(stringify(result));
