const P=[[[0n,0n,0n],[0n,6n,0n],[0n,0n,6n]],[[3n,-3n,0n],[-3n,3n,0n],[0n,0n,6n]],[[4n,-2n,-2n],[-2n,4n,-2n],[-2n,-2n,4n]]],I=[[1n,0n,0n],[0n,1n,0n],[0n,0n,1n]];
const mat=(a,b)=>a.map(r=>[0,1,2].map(j=>r.reduce((s,x,k)=>s+x*b[k][j],0n))),tr=a=>a.reduce((s,r,i)=>s+r[i],0n),eq=(a,b)=>a.every((r,i)=>r.every((x,j)=>x===b[i][j])),abs=x=>x<0n?-x:x;function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a;}
function f(n,d){if(!d)return null;if(d<0n){n=-n;d=-d;}let g=gcd(n,d);return String(n/g)+'/'+String(d/g)}
const rat=(m,d)=>m.map(r=>r.map(x=>f(x,d))),q=(a,p)=>mat(mat(p,a),p);
function haar(x){let t=tr(x);return x.map((r,i)=>r.map((v,j)=>5n*v+t*I[i][j]));}
function unit(i,j){return I.map((r,k)=>r.map((v,l)=>k===i&&l===j?1n:0n))}
const words=['01012102020','01202010120'];function run(w,x,positions){let d=1n;for(let j=0;j<w.length;j++){if(positions.includes(j)){x=haar(x);d*=8n;}else{x=q(x,P[+w[j]]);d*=36n}}return {x,d};}
const sets=[[],[0],[1],[4],[9],[10],[9,10],Array.from({length:11},(_,k)=>k)],rows=[],channels=[];
for(let st of sets){let diff=0;for(let i=0;i<3;i++)for(let j=0;j<3;j++){let a=run(words[0],unit(i,j),st),b=run(words[1],unit(i,j),st);if(a.d!==b.d)throw Error('den');if(!eq(a.x,b.x))diff++;}channels.push({positions:st,differentMatrixUnits:diff});
for(let [name,input,d0] of [['mixed',I,3n],['e2',unit(2,2),1n]]){let out=words.map(w=>run(w,input,st)),d=d0*out[0].d,raw=out.map(a=>a.x),t=raw.map(tr);
let data=raw.map((v,k)=>({state:rat(v,d),weight:f(t[k],d),conditional:P.map(p=>f(tr(mat(p,v)),6n*t[k])),joint:P.map(p=>f(tr(mat(p,v)),6n*d)),P0Support:tr(mat(P[0],v))===6n*t[k]}));
let cg=P.map(p=>f(tr(mat(p,raw[0]))*t[1]-tr(mat(p,raw[1]))*t[0],6n*t[0]*t[1])),jg=P.map(p=>f(tr(mat(p,raw[0]))-tr(mat(p,raw[1])),6n*d));rows.push({positions:st,input:name,states:data,conditionalGap:cg,jointGap:jg});}}
if(channels[0].differentMatrixUnits!==0||channels[7].differentMatrixUnits!==0)throw Error('control');
if(!eq(run(words[0],I,sets[7]).x,I.map(r=>r.map(v=>v*8n**11n))))throw Error('mixed invariant');
let prefix=[];for(let [name,input,d0] of [['mixed',I,3n],['e2',unit(2,2),1n]]){let r=words.map(w=>run(w.slice(0,9),input,[])),t=r.map(a=>tr(a.x)),d=d0*r[0].d;
let entries=r.map((a,k)=>{let norm=t[k];let h=haar(a.x),o=q(h,P[0]),both=haar(h);return {prefixWeight:f(norm,d),prefixNormalized:rat(a.x,norm),normalizedPrefixThenHaarSelectedFinal:P.map(p=>f(tr(mat(p,o)),6n*tr(o))),normalizedPrefixThenHaarSelectedFinalJoint:P.map(p=>f(tr(mat(p,o)),6n*8n*36n*norm)),normalizedPrefixThenBothHaar:P.map(p=>f(tr(mat(p,both)),6n*64n*norm))}});
prefix.push({name,entries});}
let mats=words.map(w=>{let x=I;for(let i of w.slice(0,9))x=mat(P[+i],x);return x});
let rays=[];for(let v of [[0n,4n,3n],[0n,28n,3n]]){let x=v.map(z=>v.map(y=>z*y)),a=words.map(w=>run(w,x,[9,10])),t=a.map(y=>tr(y.x));let same=eq(a[0].x,a[1].x),sameNormalized=eq(a[0].x.map(r=>r.map(z=>z*t[1])),a[1].x.map(r=>r.map(z=>z*t[0])));rays.push({v:v.map(String),same,sameNormalized,outputs:a.map((y,i)=>rat(y.x,t[i]))});}
if(!rays[0].same||rays[1].sameNormalized)throw Error('silent ray control');
console.log(JSON.stringify({channels,rows,prefix,prefixAmplitudes:mats.map(x=>rat(x,6n**9n)),rays},null,2));