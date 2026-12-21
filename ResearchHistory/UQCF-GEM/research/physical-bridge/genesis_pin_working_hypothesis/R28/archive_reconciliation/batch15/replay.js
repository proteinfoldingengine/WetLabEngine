const assert=require('node:assert/strict');
const pc=x=>{let n=0;while(x){x&=x-1;n++}return n};
const masks=(n,k)=>Array.from({length:1<<n},(_,i)=>i).filter(i=>pc(i)===k);
const hit=(s,m)=>s.every(r=>r&m);
const tau=(s,n)=>{for(let k=1;k<=n;k++)if(masks(n,k).some(m=>hit(s,m)))return k;throw Error('empty')};
const star=(s,w,n)=>[w,...Array.from({length:n},(_,i)=>1<<i).filter(x=>x!==w).map(y=>w|y)].map(m=>s.filter(r=>!(r&m)).length);
const delta=(a,b)=>b.map((v,i)=>v-a[i]);
let probe={families:0,contexts:0,outcomes:0};
function family(s,n){if(s.length){probe.families++;for(let i=0;i<s.length;i++){probe.contexts++;let t=s.slice();t[i]|=8;let a=star(s,8,4),b=star(t,8,4),d=[-1,...[1,2,4].map(y=>s[i]&y?0:-1)];assert.deepEqual(delta(a,b),d);assert.deepEqual(delta(b,a),d.map(x=>-x||0));assert.deepEqual(delta(a,a),[0,0,0,0]);assert.deepEqual(delta(b,b),[0,0,0,0]);assert.equal(tau(s,4),tau(t,4));assert(t.every((v,j)=>pc(v)>=pc(s[j])));t[i]^=8;assert.deepEqual(s,t);probe.outcomes+=4;}}if(s.length<n)for(let r=1;r<8;r++)family([...s,r],n)}
family([],3);
const E=[3,6,5,24],C=[10,6,12,17],w=32,z=64;
assert.equal(tau(E,7),3);let bad=E.slice();bad[0]|=8;assert.equal(tau(bad,7),2);bad=E.slice();bad[0]|=w;bad[3]|=w;assert.equal(tau(bad,7),2);
const coreCounts=s=>[1,2,4,8,16,3,5,9,17,6,10,18,12,20,24].map(m=>s.filter(r=>!(r&m)).length);
let es=E.slice();es[3]|=z;assert.deepEqual(coreCounts(E),coreCounts(es));
let ep=E.slice(),esp=es.slice();ep[3]|=w;esp[3]|=w;assert.deepEqual(coreCounts(ep),coreCounts(esp));assert.notDeepEqual(delta(star(E,w,7),star(ep,w,7)),delta(star(es,w,7),star(esp,w,7)));
const legal=(s,n)=>s.every(r=>pc(r)>=2)&&!masks(n,2).some(m=>hit(s,m))&&masks(n,4).some(m=>hit(s,m));
function shortest(S,T,depth,n){let pairs=new Map(),paths=0;function dfs(s,left,steps){let h=s.reduce((a,r,i)=>a+pc(r^T[i]),0);if(!h){if(!left){paths++;let key=steps.slice(0,2).join(',');pairs.set(key,(pairs.get(key)||0)+1)}return}if(h>left||((left-h)&1))return;for(let i=0;i<4;i++)for(let j=0;j<6;j++){let b=1<<j,t=s.slice();t[i]^=b;if(t.reduce((a,r,i)=>a+pc(r^T[i]),0)>left-1||!legal(t,n))continue;dfs(t,left-1,[...steps,(s[i]&b?'-':'+')+'abcdew'[j]+(i+1)])}}dfs(S,depth,[]);return {paths,firstTwo:Object.fromEntries(pairs)}}
const empty6=shortest(E,C,6,6),empty8=shortest(E,C,8,6);let cs=C.slice();cs[3]|=z;const nonempty6=shortest(es,cs,6,7);
assert.equal(empty6.paths,0);assert(empty8.paths>0);assert.deepEqual(Object.keys(empty8.firstTwo),['+w4,-d4']);assert(nonempty6.paths>0);assert(Object.keys(nonempty6.firstTwo).every(k=>k.startsWith('-d4,')));
let freshHosts=E.map((_,i)=>{let t=E.slice();t[i]|=w;return legal(t,6)});assert(freshHosts.every(Boolean));
const B=16,K=32,W=64,sp1=128,sp2=256;const ps=masks(9,2);const protectedS=s=>!ps.some(m=>hit(s,m));
const pool=[1,2,4,8],injections=pool.flatMap(a=>pool.filter(b=>b!==a).map(b=>[a,b]));
function source(a,zmask,ymask){let [d,e]=pool.filter(x=>!a.includes(x));return [a[0]|B,a[0]|K,a[1]|B,a[1]|K,B|K,d|e].map((x,i)=>x|(zmask&(1<<i)?sp1:0)|(ymask&(1<<i)?sp2:0))}
let shared={canonicalSources:0,canonicalProtected:0,canonicalExchanges:0,goalCases:0,protectedGoalCases:0,goalExchanges:0,maxExchanges:0,slices:0};
function exchange(s,i,A,D,E){let t=s.slice();let ops=[[5,W],[5,D],[2*i,D],[2*i,A],[2*i+1,D],[2*i+1,A],[5,A],[5,W]];for(let q=0;q<=8;q++){if(q){let [r,b]=ops[q-1];t[r]^=b}const phi=x=>x===W?E:q>=7&&x===A?D:q>=3&&x===D?A:x;for(let r=0;r<6;r++){let m=0;for(let b=1;b<512;b<<=1)if(t[r]&b)m|=phi(b);assert.equal(m&s[r],m);assert(pc(t[r])>=pc(s[r]));assert.equal(t[r]&384,s[r]&384)}assert(protectedS(t));assert(hit(t,B|K|E));shared.slices++}assert(t.every((r,i)=>pc(r)===pc(s[i])&&!(r&W)));return t}
for(let z=0;z<64;z++)for(let y=0;y<64;y++){let s=source([1,2],z,y);shared.canonicalSources++;if(!protectedS(s))continue;shared.canonicalProtected++;for(let i=0;i<2;i++)for(let d of [4,8]){exchange(s,i,1<<i,d,d===4?8:4);shared.canonicalExchanges++}}
for(let a of injections)for(let g of injections)for(let z=0;z<64;z++){shared.goalCases++;let s=source(a,z,0);if(!protectedS(s))continue;shared.protectedGoalCases++;let cur=a.slice(),m=0;function ex(i,d){let host=pool.filter(x=>!cur.includes(x));assert(host.includes(d));s=exchange(s,i,cur[i],d,host.find(x=>x!==d));cur[i]=d;m++}for(let i=0;i<2;i++){if(cur[i]===g[i])continue;let j=cur.indexOf(g[i]);if(j!==-1)ex(j,pool.find(x=>!cur.includes(x)));ex(i,g[i])}assert.deepEqual(s,source(g,z,0));assert(m<=4);shared.goalExchanges+=m;shared.maxExchanges=Math.max(shared.maxExchanges,m)}
let coupled=source([1,2],33,0);assert.equal(tau(coupled,9),3);assert.equal(tau([coupled[0],coupled[1],coupled[4],coupled[5]],9),2);
console.log(JSON.stringify({probe,controls:{localAbsenceUnsafe:true,prematureReuseUnsafe:true,fixedCoreIndistinguishable:true,coupledIsolatedTau:2,coupledFullTau:3},host:{empty6,empty8,nonempty6,freshHosts},shared},null,2));
