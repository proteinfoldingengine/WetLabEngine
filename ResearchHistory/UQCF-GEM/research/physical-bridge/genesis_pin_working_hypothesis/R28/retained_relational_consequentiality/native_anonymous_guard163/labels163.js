const pop=n=>{let s=0;while(n){n&=n-1;s++}return s};
function query(k){return Array.from({length:1<<k},(_,i)=>i).filter(x=>pop(x)<=4)}
function field(R,k){let a=new Map();for(let q of query(k))a.set(q,R.reduce((n,s)=>n+((s&q)===0?1:0),0));return a}
function tauBand(R,k){for(let z=1;z<=4;z++)for(let h=1;h<(1<<k);h++)if(pop(h)===z&&R.every(s=>s&h))return z;return 5;}
function analyze(R,C,k,f){
 const M=field(R,k), bits=Array.from({length:k},(_,i)=>1<<i),W=T=>(k-f)*M.get(T)-bits.reduce((n,y)=>n+M.get(T|y),0);
 const covers=query(k).filter(H=>H&&M.get(H)===0&&C.every(s=>s&H)),deletions=[],adds=[];let calc=0;
 for(let x of bits){let ok=false;for(let H of covers){let Rval=W(0)-W(x)-((H&x)?W(H&~x):0);let direct=R.reduce((n,s)=>n+((s&x)&&((s&~x)&H)?pop(s)-f:0),0);if(Rval!==direct)throw Error('slack identity');calc++;if(Rval>0)ok=true;}if(ok)deletions.push(x);
 let witnesses=bits.filter(y=>y!==x).map(y=>x|y).filter(H=>M.get(H)===1&&C.every(s=>s&H));let reps=[];
 for(let H of witnesses){let matched=reps.filter(J=>M.get(H|J)===1);if(matched.length>1)throw Error('nontransitive');if(!matched.length)reps.push(H);}
 let count=M.get(x)-reps.length;if(count<0)throw Error('bad count');adds.push(count);}
 let gotD=[],gotA=Array(k).fill(0);
 for(let i=0;i<R.length;i++)for(let j=0;j<k;j++){let x=bits[j],s=R[i];if(s&x){if(pop(s)<=f)continue;let next=R.slice();next[i]=s&~x;let tau=tauBand([...C,...next],k);if(tau>=3&&tau<=4&&!gotD.includes(x))gotD.push(x);}
 else{let next=R.slice();next[i]=s|x;let tau=tauBand([...C,...next],k);if(tau>=3&&tau<=4)gotA[j]++;}}
 gotD.sort((a,b)=>a-b);if(deletions.join()!=gotD.join()||adds.join()!=gotA.join())throw Error('availability mismatch '+JSON.stringify({R,C,k,f,deletions,gotD,adds,gotA}));
 return {deletions,adds,calc,tau:tauBand([...C,...R],k)};
}
const a=1,b=2,c=4,d=8,e=16,x=32,C=[d,e,a|b|c,a|b|c];
let fixed=[['A',[a|b,a,b],C,5,1],['B',[a|b,a,c],C,5,1]];
const roots=Array.from({length:32},(_,u)=>({u,S:d|e|x|u<<6})),ct=[a|b,b|c,a|c];
for(let parity=0;parity<2;parity++)fixed.push(['parity'+parity,roots.filter(v=>pop(v.u)%2===parity).map(v=>v.S),ct,11,2]);
let fixedResults=fixed.map(([name,R,C,k,f])=>({name,...analyze(R,C,k,f)}));
let seed=0x932a4b01;function next(){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return seed>>>0}
let counts={accepted:0,attempts:0,tau3:0,tau4:0,identities:0,labels:0};for(let attempt=0;attempt<30000&&counts.accepted<1800;attempt++){
 counts.attempts++;let k=5+next()%4,n=1+next()%34,f=1+next()%3,R=[],C=[];for(let i=0;i<n;i++){let s;do{s=1+next()%((1<<k)-1)}while(pop(s)<f);R.push(s)}
 if(next()%2===0){let cn=1+next()%4;for(let j=0;j<cn;j++)C.push(1+next()%((1<<k)-1));}
 let t=tauBand([...R,...C],k);if(t<3||t>4)continue;let o=analyze(R,C,k,f);counts.accepted++;counts[t===3?'tau3':'tau4']++;counts.identities+=o.calc;counts.labels+=2*k;
}
if(counts.accepted!==1800)throw Error('insufficient accepted');
if(fixedResults[0].deletions.join()!=='1,2'||fixedResults[1].deletions.join()!=='2'||fixedResults[2].deletions.join()!==fixedResults[3].deletions.join()||fixedResults[2].adds.join()!==fixedResults[3].adds.join())throw Error('known fixed');
console.log(JSON.stringify({fixedResults,counts},null,2));