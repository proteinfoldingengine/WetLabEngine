const P=[[[0n,0n,0n],[0n,6n,0n],[0n,0n,6n]],[[3n,-3n,0n],[-3n,3n,0n],[0n,0n,6n]],[[4n,-2n,-2n],[-2n,4n,-2n],[-2n,-2n,4n]]];
const I=Array.from({length:3},(_,i)=>Array.from({length:3},(_,j)=>i===j?1n:0n));const N=P.map(p=>p.map((r,i)=>r.map((v,j)=>6n*I[i][j]-v)));
const mat=(a,b)=>a.map(r=>[0,1,2].map(j=>r.reduce((s,x,k)=>s+x*b[k][j],0n))), add=(a,b)=>a.map((r,i)=>r.map((v,j)=>v+b[i][j]));
const equal=(a,b)=>a.every((r,i)=>r.every((v,j)=>v===b[i][j])), trace=m=>m.reduce((s,r,i)=>s+r[i],0n),abs=x=>x<0n?-x:x;
function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a;}
function f(x,y){if(!y)return null;if(y<0n){x=-x;y=-y}let g=gcd(x,y);return String(x/g)+'/'+String(y/g);}
const words=['01012102020','01202010120'],indices=[0,1,4,9,10],modes=['p','n','u'],len=words[0].length;
function unit(i,j){return I.map((r,k)=>r.map((v,l)=>k===i&&l===j?1n:0n))}
function ch(x,p){return mat(mat(p,x),p)}
function apply(w,x,k,mode){for(let j=0;j<w.length;j++){let a=+w[j];if(j!==k||mode==='p')x=ch(x,P[a]);else if(mode==='n')x=ch(x,N[a]);else x=add(ch(x,P[a]),ch(x,N[a]));}return x;}
function summary(x,d){let t=trace(x);return {weight:f(t,d),conditional:P.map(p=>f(trace(mat(p,x)),6n*t)),joint:P.map(p=>f(trace(mat(p,x)),6n*d)),state:x.map(row=>row.map(v=>f(v,d))),supportP0:trace(ch(x,N[0]))===0n,trace:t};}
const rank1=unit(2,2),rows=[],channels=[];
for(let k of indices){if(words[0][k]!==words[1][k])throw Error('not shared');
let cp={k,label:+words[0][k]}; for(let mode of modes){let diffs=0;for(let i=0;i<3;i++)for(let j=0;j<3;j++){let x=unit(i,j);let a=apply(words[0],x,k,mode),b=apply(words[1],x,k,mode);if(!equal(a,b))diffs++;
if(mode==='u'){for(let w of words)if(!equal(apply(w,x,k,'u'),add(apply(w,x,k,'p'),apply(w,x,k,'n'))))throw Error('sum control');}}
cp[mode]=diffs;}
if(cp.p!==0||cp.n!==cp.u)throw Error('full map comparison');channels.push(cp);
for(let [name,x,d0] of [['mixed',I,3n],['old_e2',rank1,1n]])for(let mode of modes){let d=d0*36n**BigInt(len), raw=words.map(w=>apply(w,x,k,mode)),[a,b]=raw.map(y=>summary(y,d));let ct=P.map(p=>f(trace(mat(p,raw[0]))*b.trace-trace(mat(p,raw[1]))*a.trace,6n*a.trace*b.trace)),jt=P.map(p=>f(trace(mat(p,raw[0]))-trace(mat(p,raw[1])),6n*d));delete a.trace;delete b.trace;rows.push({k,source:name,mode,A:a,B:b,conditionalGaps:ct,jointGaps:jt});}}
console.log(JSON.stringify({channels,rows},null,2));