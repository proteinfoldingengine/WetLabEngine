function verify(){
const counts={configurations:0,projector_columns:0,triple_columns:0,defect_columns:0,attainment:0,relabel:0,recovery:0,weighted:0,negative:0};
function ok(x,m){if(!x)throw Error(m)}
for(const d of [2,3,4])for(const k of [1,2,3,4]){
const N=d**(k+1);if(N>256)continue;counts.configurations++;
const digits=n=>Array.from({length:k+1},(_,i)=>Math.floor(n/d**i)%d);
const idx=a=>a.reduce((v,x,i)=>v+x*d**i,0);
const zero=()=>Array(N).fill(0),unit=x=>{const v=zero();v[x]=1;return v};
const add=(a,b)=>a.map((x,i)=>x+b[i]),scale=(a,t)=>a.map(x=>x*t),eq=(a,b)=>a.every((x,i)=>x===b[i]),dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
function Q(i,v){const out=zero();for(let x=0;x<N;x++){const a=digits(x);if(a[0]!==a[i]||v[x]===0)continue;for(let h=0;h<d;h++){const z=a.slice();z[0]=z[i]=h;out[idx(z)]+=v[x]}}return out}
function E(i,a,b,v){const out=zero();for(let x=0;x<N;x++){const z=digits(x);if(z[i]!==b||v[x]===0)continue;z[i]=a;out[idx(z)]+=v[x]}return out}
function defect(i,v){let out=zero();for(let a=0;a<d;a++)for(let b=0;b<d;b++){const t=add(E(0,a,b,v),scale(E(i,b,a,v),-1));out=add(out,add(E(0,b,a,t),scale(E(i,a,b,t),-1)))}return out}
const vs=Array.from({length:k},(_,i)=>Q(i+1,unit(0)));
let sum=zero();for(const v of vs)sum=add(sum,v);
for(let i=1;i<=k;i++){
for(let x=0;x<N;x++){
const v=unit(x),q=Q(i,v);ok(eq(Q(i,q),scale(q,d)),"projector");counts.projector_columns++;
ok(eq(defect(i,v),add(scale(v,2*d),scale(q,-2))),"full menu identity");counts.defect_columns++;
for(let j=1;j<=k;j++)if(i!==j){ok(eq(Q(i,Q(j,q)),q),"overlap");counts.triple_columns++}
}
ok(eq(Q(i,sum),scale(vs[i-1],d+k-1)),"attaining vector");counts.attainment++;
}
ok(dot(sum,sum)===k*(d+k-1),"norm");
const qsum=vs.reduce((v,_,i)=>add(v,Q(i+1,sum)),zero());
ok(eq(qsum,scale(sum,d+k-1)),"top eigenvector");counts.attainment++;
if(k>=2){
function perm(x){const a=digits(x);[a[1],a[2]]=[a[2],a[1]];return idx(a)}
function swap(v){return v.map((_,i)=>v[perm(i)])}
ok(eq(swap(sum),sum),"spectator swap fixes state");
for(let x=0;x<N;x++){ok(eq(swap(Q(1,unit(x))),Q(2,swap(unit(x)))),"permutation covariance");counts.relabel++}
for(let x=0;x<N;x++)for(let y=0;y<N;y++){ok(perm(perm(x))===x&&perm(perm(y))===y,"inverse matrix unit indices");counts.recovery++}
ok(!eq(Q(2,vs[0]),scale(vs[0],d)),"perfect first fails second");counts.negative++;
// Diagonal-only agreement on GHZ; Q gives nonzero complete defect.
let ghz=zero();for(let a=0;a<d;a++)ghz[idx(Array(k+1).fill(a))]=1;
for(let i=1;i<=k;i++){for(let a=0;a<d;a++)ok(eq(E(0,a,a,ghz),E(i,a,a,ghz)),"diagonal control");ok(!eq(Q(i,ghz),scale(ghz,d)),"full control");counts.negative++}
ok(eq(Q(1,vs[0]),scale(vs[0],d)),"duplicate record evades bound");counts.negative++;
}
if(d===2&&k===2){const v=add(vs[0],scale(vs[1],4));ok(dot(v,v)===42,"weighted norm");ok(eq(add(scale(Q(1,v),3),scale(Q(2,v),8)),scale(v,18)),"weighted eigen");ok(dot(v,Q(1,v))===36&&dot(v,Q(2,v))===81,"weighted probabilities");counts.weighted+=3}
}
return JSON.stringify(counts)+"\nPASS exact integer projector, full-menu, attainment and adversarial controls\n"
}
process.stdout.write(verify());
