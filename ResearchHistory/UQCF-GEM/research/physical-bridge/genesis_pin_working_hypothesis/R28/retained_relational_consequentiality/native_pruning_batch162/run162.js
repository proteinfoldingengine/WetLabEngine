const pop=n=>{let c=0;for(;n;n&=n-1)c++;return c};
const supports=Array.from({length:16},(_,u)=>u),rows=[];
for(let r=1;r<=3;r++){
 const qs=supports.filter(q=>pop(q)<=r),seen=new Map(),per=Array.from({length:17},()=>({subsets:0,duplicateKeys:0}));let first=null;
 for(let mask=0;mask<65536;mask++){
  const m=pop(mask),counts=qs.map(q=>{let total=0;for(let u=0;u<16;u++)if((mask&(1<<u))&&!(u&q))total++;return total;});
  const key=counts.join(','),old=seen.get(key);per[m].subsets++;
  if(old!==undefined){per[m].duplicateKeys++;if(first===null||m<first.m)first={m,old,mask,counts};}else seen.set(key,mask);
 }
 if(first.m!==2**r)throw Error('sharp threshold');
 rows.push({r,first,per});
}
const a=1,b=2,c=4,d=8,e=16,x=32,bitU=u=>u<<6,base=supports.map(u=>d|e|x|bitU(u));
const qs=Array.from({length:1023},(_,i)=>i+1).filter(q=>pop(q)<=4);
function field(f){return qs.map(q=>f.reduce((n,s)=>n+((s&q)===0?1:0),0))}
const change=(f,mask)=>f.map((s,i)=>mask&(1<<i)?s&~x:s);
const even=supports.filter(u=>pop(u)%2===0).reduce((m,u)=>m|(1<<u),0),odd=(65535^even);
const old=field(base),A=change(base,even),B=change(base,odd),af=field(A),bf=field(B),delta=af.map((v,i)=>v-old[i]);
if(af.some((v,i)=>v!==bf[i]))throw Error('parity collision full field');
let singleton=qs.filter(q=>pop(q)===1).map(q=>[q,delta[qs.indexOf(q)]]);if(singleton.filter(y=>y[1]!==0).length!==1||singleton.find(y=>y[0]===x)[1]!==8)throw Error('count');
function tau(f){let roots=[a|b,b|c,a|c,...f],min=11;for(let h=1;h<1024;h++)if(pop(h)<min&&roots.every(r=>r&h))min=pop(h);return min}
for(let mask of [0,even,odd])if(tau(change(base,mask))!==3||change(base,mask).some(s=>pop(s)<2))throw Error('guard');
for(let target of [even,odd]){let m=0;for(let u=0;u<16;u++)if(target&(1<<u)){m|=1<<u;if(tau(change(base,m))!==3||change(base,m).some(s=>pop(s)<2))throw Error('prefix guard');}}
// Mixed-toggle no-op in original graph: delete x then re-add x on same fixed slot, no boundary change.
const mid=change(base,1),rest=mid.map((s,i)=>i===0?s|x:s);if(rest.some((s,i)=>s!==base[i])||tau(mid)!==3||tau(rest)!==3)throw Error('mixed no-op');
console.log(JSON.stringify({rows,fixture:{palette:['a','b','c','d','e','x','u1','u2','u3','u4'],degree4QueryCount:qs.length,before:base,evenTarget:A,oddTarget:B,evenSlots:supports.filter(u=>even&(1<<u)),oddSlots:supports.filter(u=>odd&(1<<u)),singleton,delta,fullAfterEqual:true,tau:3,mixedNoOp:true}},null,2));