function main(){
const I=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>+(i===j)));
const diag=d=>I(d.length).map((r,i)=>r.map(x=>x*d[i]));
const tr=a=>a[0].map((_,j)=>a.map(r=>r[j]));
const mul=(a,b)=>a.map(r=>tr(b).map(c=>r.reduce((s,x,i)=>s+x*c[i],0)));
const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
const perms=a=>a.length?a.flatMap((x,i)=>perms(a.filter((_,j)=>j!==i)).map(p=>[x,...p])):[[]];
const tuples=(n,vals)=>n?tuples(n-1,vals).flatMap(p=>vals.map(v=>[...p,v])):[[]];
const signed=n=>perms([...Array(n).keys()]).flatMap(p=>tuples(n,[-1,1]).map(s=>I(n).map((_,i)=>I(n)[p[i]].map(x=>x*s[i]))));
const sameProjective=(a,b)=>eq(a,b)||eq(a,b.map(r=>r.map(x=>-x)));
let checks=0;const need=x=>{checks++;if(!x)throw Error("assertion "+checks)};
let records=[],full=0,deficient=0,phase=0;
for(const n of [2,3]){
 const us=signed(n),ds=tuples(n,[0,1,2]),L=I(n).reverse(),R=diag([-1,...Array(n-1).fill(1)]);
 for(let ui=0;ui<us.length;ui++)for(let di=0;di<ds.length;di++){
 const u=us[ui],d=ds[di],D=diag(d),x=mul(u,D),h=mul(D,D),r=d.filter(v=>v!==0).length;
 need(eq(mul(tr(u),u),I(n)));need(eq(mul(tr(x),x),h));need(eq(mul(x,tr(x)),mul(mul(u,h),tr(u))));
 const xp=mul(mul(L,x),tr(R)),up=mul(mul(L,u),tr(R)),hp=mul(mul(R,D),tr(R));
 need(eq(xp,mul(up,hp)));need(eq(mul(tr(up),up),I(n)));
 const count=us.filter(w=>eq(mul(w,D),x)).length;
 const k=n-r;let factorial=1;for(let j=1;j<=k;j++)factorial*=j;
 need(count===2**k*factorial);
 if(r===n){full++;need(count===1)}else{
 deficient++;const s=Array(n).fill(1);s[d.indexOf(0)]=-1;const w=mul(u,diag(s));need(eq(mul(w,D),x));need(!sameProjective(u,w));
 }
 const w=mul(u,R),y=mul(w,D);need(eq(mul(tr(y),y),h));need(eq(mul(y,tr(y)),mul(x,tr(x))));need(!sameProjective(u,w));phase++;
 records.push({key:[n,ui,di].join(":"),r,count});
 }
}
const expected=new Map();for(const n of [2,3]){const m=2**n*(n===2?2:6);for(let i=0;i<m;i++)for(const [j,d] of tuples(n,[0,1,2]).entries()){let k=d.filter(v=>v===0).length;expected.set([n,i,j].join(":"),[n-k,2**k*(k===3?6:k===2?2:1)])}}
const valid=rows=>{if(rows.length!==expected.size)return false;let seen=new Set();for(const row of rows){const v=expected.get(row.key);if(!v||seen.has(row.key)||row.r!==v[0]||row.count!==v[1])return false;seen.add(row.key)}return true};
need(valid(records));need(!valid(records.slice(1)));need(!valid([records[0],...records.slice(0,-1)]));need(!valid([{...records[0],count:-1},...records.slice(1)]));need(!valid([{...records[0],key:"invalid"},...records.slice(1)]));
return JSON.stringify({cases:records.length,full,deficient,phase,checks,integrityRejects:4});
}
if(typeof module!=="undefined"&&require.main===module)console.log(main());