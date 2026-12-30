'use strict';
const assert=require('node:assert/strict');
const range=n=>Array.from({length:n},(_,i)=>i);
const pc=x=>{let n=0;while(x){x&=x-1;n++}return n};
const tau=(s,n)=>{let best=Infinity;for(let m=1;m<1<<n;m++)if(s.every(x=>x&m))best=Math.min(best,pc(m));return best};
const perms=a=>a.length?a.flatMap(x=>perms(a.filter(y=>y!==x)).map(p=>[x,...p])):[[]];
const orders=(vs,edges)=>{let out=[];function go(p,left){if(!left.length){out.push(p);return}for(const v of left)if(!edges.some(([a,b])=>b===v&&left.includes(a)))go([...p,v],left.filter(x=>x!==v))}go([],vs);return out};
const edit=(s,i,x,add)=>{let y=s.slice(),v=1<<x;assert.equal(!!(s[i]&v),!add);y[i]=add?s[i]|v:s[i]&~v;return y};
let macro={spectatorCases:0,unsafeCompleteMacros:0,automaticOrders:0,automaticStates:0,overlapStates:0,phasedOrders:0,macroContiguous:0};
for(let z=0;z<4;z++){
 // bits a,b,c,f,d,e then two spectators. Two fixed anchors and s,t.
 const E=[16,32,1,14|(z<<6),4,12,3],C=[16,32,1,14|(z<<6),2,2,2],H0=16|32|1|4,H1=16|32|1|2;
 const ev=[],adds=[],dels=[],edges=[];
 for(let i=0;i<E.length;i++)for(let x=0;x<8;x++)if(!!(E[i]&(1<<x))!==!!(C[i]&(1<<x))){const n=ev.length,add=!!(C[i]&(1<<x));ev.push({i,x,add});(add?adds:dels).push(n)}
 const h=ev.length;
 for(let i=0;i<E.length;i++){
  if(!(E[i]&C[i]&H1)){const a=adds.find(k=>ev[k].i===i&&(H1&(1<<ev[k].x)));assert.notEqual(a,undefined);edges.push([a,h])}
  if(!(E[i]&C[i]&H0)){const d=dels.find(k=>ev[k].i===i&&(H0&(1<<ev[k].x)));assert.notEqual(d,undefined);edges.push([h,d])}
  for(const a of adds)for(const d of dels)if(ev[a].i===i&&ev[d].i===i)edges.push([a,d])
 }
 for(let i of [4,5,6]){let t=E.slice();t[i]=C[i];assert.equal(tau(t,8),5);macro.unsafeCompleteMacros++}
 for(const order of orders(range(h+1),edges)){let s=E,after=false;macro.automaticOrders++;for(const k of order){if(k===h){assert(s.every(x=>x&H0)&&s.every(x=>x&H1));after=true;macro.overlapStates++}else{s=edit(s,ev[k].i,ev[k].x,ev[k].add);assert.equal(tau(s,8),4);assert(s.every(x=>x&(after?H1:H0)));macro.automaticStates++}}assert.deepEqual(s,C)}
 // Original stricter phased carrier: two preparations, marker, four finishes with q deletion order.
 const os=orders(['Pp','Pq','H','Fr','Fp','Fq1','Fq2'],[['Pp','H'],['Pq','H'],['H','Fr'],['H','Fp'],['H','Fq1'],['Fq1','Fq2']]);
 macro.phasedOrders+=os.length;for(const o of os){const x=o.filter(y=>y!=='H');if(['p','q','r'].every(a=>{let p=x.flatMap((v,i)=>v.slice(1,2)===a?[i]:[]);return Math.max(...p)-Math.min(...p)+1===p.length}))macro.macroContiguous++}
 macro.spectatorCases++
}
let lower={witnessCases:0,orders:0,prefixes:0,permanentCases:0,floorCounterexample:false};
for(let a=0;a<4;a++)for(let d=0;d<4;d++){
 // pair K bits 0,1; old root E=4 -> 4|a, new root E=8|d ->8.
 if(!a||!d){lower.permanentCases++;continue}
 let e=[],edges=[];for(let x=0;x<2;x++)if(d&(1<<x)){edges.push([e.length,'H']);e.push([1,x,false])}
 for(let x=0;x<2;x++)if(a&(1<<x)){edges.push(['H',e.length]);e.push([0,x,true])}
 lower.witnessCases++;for(const o of orders([...range(e.length),'H'],edges)){lower.orders++;let s=[4,8|d];for(const k of o){if(k!=='H')s=edit(s,...e[k]);assert(s.some(x=>!(x&3)));lower.prefixes++}assert.deepEqual(s,[4|a,8])}
}
// Lower-only prescriptions can allow deletion of sole label before a compensating gain.
const le=[1,2,4],lc=[2,1,4],lev=[[0,0,false],[0,1,true],[1,1,false],[1,0,true]],ledge=[],markers=[];
for(const K of [3,5,6]){if(le.some((v,i)=>!((v|lc[i])&K)))continue;const o=le.findIndex(v=>!(v&K)),n=lc.findIndex(v=>!(v&K)),h='K'+K;markers.push(h);for(let i=0;i<lev.length;i++){let [r,x,a]=lev[i];if((1<<x)&K){if(r===n&&!a)ledge.push([i,h]);if(r===o&&a)ledge.push([h,i])}}}
const lo=orders([...range(4),...markers],ledge);assert(lo.length);assert.equal(tau(le,3),3);assert.equal(tau(lc,3),3);
lower.floorCounterexample=lo.every(o=>{const first=o.find(k=>typeof k==='number');return !lev[first][2]&&!edit(le,...lev[first])[lev[first][0]]});assert(lower.floorCounterexample);
let aux={permutations:0,bufferedEdits:0,n3Nonidentity:0,n3EndpointLegalFirst:0,n3Shortest:[],n4SwapTau:[]};
for(let n of [3,4])for(const p of perms(range(n))){let s=range(n).map(x=>1<<x),seen=new Set(),c=0,m=0,count=0;const end=p.map(x=>1<<x);
 function move(i,x,add){s=edit(s,i,x,add);assert.equal(tau(s,n+1),n);assert(s.every(Boolean));for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)assert(!(s[i]&s[j]));count++}
 for(let i=0;i<n;i++){if(seen.has(i))continue;let cyc=[],j=i;while(!seen.has(j)){cyc.push(j);seen.add(j);j=p[j]}if(cyc.length<2)continue;c++;m+=cyc.length;move(i,n,true);move(i,i,false);for(let k=cyc.length-1;k>=1;k--){let q=cyc[k];move(q,p[q],true);move(q,q,false)}move(i,p[i],true);move(i,n,false)}
 assert.deepEqual(s,end);assert.equal(count,2*m+2*c);aux.permutations++;aux.bufferedEdits+=count;
 if(n===3&&m){aux.n3Nonidentity++;const start=range(n).map(x=>1<<x);for(let i=0;i<n;i++)if(p[i]!==i){const v=edit(start,i,p[i],true);if(tau(v,n+1)>=3)aux.n3EndpointLegalFirst++;assert(!edit(start,i,i,false)[i])}
 let seen=new Set([start.join(',')]),Q=[[start,0]],k=0;while(k<Q.length){let [v,dist]=Q[k++];if(v.join(',')===end.join(',')){assert.equal(dist,count);aux.n3Shortest.push(dist);break}for(let i=0;i<n;i++)for(let x=0;x<n+1;x++){const t=edit(v,i,x,!(v[i]&(1<<x))),key=t.join(',');if(t.every(Boolean)&&tau(t,n+1)>=3&&!seen.has(key)){seen.add(key);Q.push([t,dist+1])}}}}
}
let sw=[1,2,4,8];for(const e of [[0,1,true],[0,0,false],[1,0,true],[1,1,false]]){sw=edit(sw,...e);aux.n4SwapTau.push(tau(sw,4))}assert.deepEqual(aux.n4SwapTau,[3,3,3,4]);
let hand={sources:0,protected:0,oneExchange:0,twoExchange:0,primitiveChecks:0};
for(let a of [0,3,4])for(let z=0;z<16;z++)for(let y=0;y<16;y++){let ds=[0,3,4].filter(x=>x!==a),s=[(1<<a)|2,6,(1<<a)|4,(1<<ds[0])|(1<<ds[1])].map((v,i)=>v|((z&(1<<i))?64:0)|((y&(1<<i))?128:0));hand.sources++;
 let ok=[z,y].every(v=>v===8||(!(v&8)&&pc(v)<=2));assert.equal(tau(s,8)>=3,ok);if(!ok)continue;hand.protected++;assert.equal(tau(s,8),3);
 function exchange(t,A,D){let orig=t.slice(),f=orig.map(pc);for(const e of [[3,5,true],[3,D,false],[0,D,true],[0,A,false],[2,D,true],[2,A,false],[3,A,true],[3,5,false]]){t=edit(t,...e);assert.equal(tau(t,8),3);assert(t.every((v,i)=>pc(v)>=f[i]&&(v&192)===(orig[i]&192)));hand.primitiveChecks++}let goal=orig.map((v,i)=>i===0||i===2?(v&~(1<<A))|(1<<D):i===3?(v&~(1<<D))|(1<<A):v);assert.deepEqual(t,goal);assert(t.every((v,i)=>pc(v)===f[i]&&!(v&32)));return t}
 for(let d of ds){let t=exchange(s,a,d);hand.oneExchange++;for(let e of [0,3,4].filter(x=>x!==d)){exchange(t,d,e);hand.twoExchange++}}
}
let graph={graphs:0,acyclic:0,cyclic:0};const edges=range(4).flatMap(a=>range(4).filter(b=>a!==b).map(b=>[a,b]));
for(let m=0;m<1<<edges.length;m++){let e=edges.filter((_,i)=>m&(1<<i)),o=orders(range(4),e);graph.graphs++;if(o.length){graph.acyclic++;for(const p of o){let u=range(4);for(const v of p){assert(!e.some(([a,b])=>b===v&&u.includes(a)));u=u.filter(x=>x!==v)}assert(!u.length)}}else graph.cyclic++}
assert.equal(graph.acyclic,543);assert.equal(aux.n3EndpointLegalFirst,0);assert.equal(hand.protected,192);assert.equal(hand.oneExchange,384);assert.equal(hand.twoExchange,768);assert.equal(macro.macroContiguous,0);
console.log(JSON.stringify({macro,lower,aux,hand,graph,failures:[]},null,2));
