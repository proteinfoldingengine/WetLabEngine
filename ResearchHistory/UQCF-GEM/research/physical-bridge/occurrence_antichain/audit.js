'use strict';
function audit(){
 const need=(x,m)=>{if(!x)throw Error(m)}, eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
 const pc=x=>{let n=0;for(;x;x&=x-1)n++;return n};
 const ids=(m,n)=>Array.from({length:n},(_,i)=>i).filter(i=>m&(1<<i));
 const full=k=>(1<<k)-1;
 const children=(p,v)=>p.map((x,i)=>x===v?i:-1).filter(i=>i>=0);
 const union=z=>z.reduce((a,b)=>a|b,0);
 const holder=(z,c)=>z.reduce((m,x,i)=>m|((x>>c&1)<<i),0);
 // exact reconstruction of moving_cover.maxima, with complementary supports as adapter.
 const maxima=z=>[...new Set(z)].filter(J=>J&&!z.some(K=>J!==K&&(J&~K)===0)).sort((a,b)=>a-b);
 const support=(p,z,v)=>children(p,v).map(c=>holder(z,c));
 const compress=(ss,k)=>maxima(ss.map(S=>full(k)^S));
 const record=(p,z)=>p.map((_,v)=>compress(support(p,z,v),z.length));
 const legal=(p,z,s,c)=>c>0&&!!(z[s]&(1<<c))&&!children(p,c).some(v=>z[s]&(1<<v))&&pc(holder(z,c))>1;
 const menu=(p,z,s)=>z.flatMap((_,i)=>i===s?[]:Array.from({length:p.length-1},(_,c)=>c+1).filter(c=>legal(p,z,i,c)).map(c=>[i,c]));
 const rawC=(S,k)=>Array.from({length:full(k)},(_,i)=>i+1).filter(H=>S.every(s=>s&H));
 const compC=(M,k)=>Array.from({length:full(k)},(_,i)=>i+1).filter(H=>M.every(B=>H&~B));
 const rank=(C,hasKids)=>hasKids?Math.min(...C.map(pc)):0;
 const Q=(p,z)=>p.map((_,v)=>rank(rawC(support(p,z,v),z.length),children(p,v).length));
 const queries=k=>Array.from({length:full(k)},(_,i)=>i+1).filter(H=>pc(H)<=2);
 const field=(S,k)=>queries(k).map(H=>S.filter(s=>!(s&H)).length);
 // independent formula reconstruction of October miss_event.decode for actual deletions.
 function decode(delta,k){const q=queries(k),d=Object.fromEntries(q.map((H,i)=>[H,delta[i]]));const changed=ids(full(k),k).filter(s=>d[1<<s]);need(changed.length===1,"singleton");const s=changed[0],sign=d[1<<s];need(sign===1,"deletion");let T=0;for(let j=0;j<k;j++)if(j!==s){let v=d[(1<<s)|(1<<j)];need(v===0||v===1,"pair");if(v===0)T|=1<<j;}need(T!==0&&eq(delta,q.map(H=>Number(!!(H&(1<<s))&&!(H&T)))),"exact decoder");return {s,T}}
 function event(p,z,s,c,M,C){
  need(legal(p,z,s,c),"legal");let w=z.slice();w[s]&=~(1<<c);let v=p[c],k=z.length;
  let a=field(support(p,z,v),k),b=field(support(p,w,v),k),D=b.map((x,i)=>x-a[i]),d=decode(D,k);need(d.s===s&&d.T===holder(w,c),"decoded");
  // updater sees only retained compressed record, affected parent, actual low-order delta.
  let R=M.map(x=>x.slice());R[v]=maxima([...R[v],full(k)^d.T]);
  let trueR=record(p,w);need(eq(R,trueR),"record update");
  let old=qFrom(p,M,k),nw=qFrom(p,R,k),q0=Q(p,z),q1=Q(p,w);need(eq(old,q0)&&eq(nw,q1),"profile");
  for(let t=0;t<p.length;t++){need(eq(compC(R[t],k),rawC(support(p,w,t),k)),"all covers");C.cover_queries+=full(k);}
  let trig=nw[v]>old[v];need(trig===q1[v]>q0[v],"trigger");
  return {p,z,w,s,c,v,D,T:d.T,old:M,R,q0,q1,trig,menuLoss:menu(p,z,s).filter(x=>!menu(p,w,s).some(y=>eq(x,y)))}
 }
 function qFrom(p,M,k){return M.map((x,i)=>rank(compC(x,k),children(p,i).length))}
 let counts={states:0,events:0,triggers:0,masked_triggers:0,cover_queries:0,two_step_sequences:0,two_step_strict:0,record_unchanged:0,strict_address_ambiguous_pairs:0,strict_receiver_menu_ambiguous_pairs:0,strict_menu_existence_ambiguous_pairs:0,max_record_size:0};
 let domains=[{p:[-1,0,0,0],k:3},{p:[-1,0,0,2],k:3},{p:[-1,0,0,0,2],k:3},{p:[-1,0,0,0,1,1],k:3},{p:[-1,0,0,2],k:4}];
 const witnesses={};let domainResults=[];
 function* tuples(V,k,z=[]){if(z.length===k){yield z;return}for(let v of V)yield* tuples(V,k,[...z,v])}
 for(const {p,k} of domains){
  let V=[];for(let m=1;m<=full(p.length);m+=2)if(ids(m,p.length).every(v=>v===0||m&(1<<p[v])))V.push(m);
  let C=Object.fromEntries(Object.keys(counts).map(x=>[x,0]));
  for(const z of tuples(V,k)){
   if(union(z)!==full(p.length))continue;C.states++;
   let M=record(p,z);C.max_record_size=Math.max(C.max_record_size,...M.map(x=>x.length));let es=[];
   for(let s=0;s<k;s++)for(let c=1;c<p.length;c++)if(legal(p,z,s,c)){
    let e=event(p,z,s,c,M,C);es.push(e);C.events++;
    if(e.trig){C.triggers++;if(Math.max(1,...e.q0)===Math.max(1,...e.q1))C.masked_triggers++}
    if(eq(e.old,e.R))C.record_unchanged++;
    C.max_record_size=Math.max(C.max_record_size,...e.R.map(x=>x.length));
    // Continue from the retained record; not reinitialized from intermediate table.
    // Enumerate every legal second step in a smaller subdomain to control runtime.
    if(p.length<=5&&k===3)for(let t=0;t<k;t++)for(let a=1;a<p.length;a++)if(legal(p,e.w,t,a)){
     let b=event(p,e.w,t,a,e.R,C);C.two_step_sequences++;if(b.trig)C.two_step_strict++;
    }
   }
   for(let i=0;i<es.length;i++)for(let j=i+1;j<es.length;j++){
    let a=es[i],b=es[j];if(a.trig&&b.trig&&a.v===b.v&&a.s===b.s&&eq(a.D,b.D)&&eq(a.R,b.R)&&a.c!==b.c){
     C.strict_address_ambiguous_pairs++;if(!eq(a.menuLoss,b.menuLoss)){C.strict_receiver_menu_ambiguous_pairs++;witnesses.address??=[a,b];if(!a.menuLoss.length!==!b.menuLoss.length){C.strict_menu_existence_ambiguous_pairs++;witnesses.existence??=[a,b]}}
    }
   }
  }
  for(const k of Object.keys(C))if(k==="max_record_size")counts[k]=Math.max(counts[k],C[k]);else counts[k]+=C[k];
  domainResults.push({p,k,counts:C});
 }
 // Specific common-prestate strict collision, including masked global height.
 const make=(p,z,s,c)=>event(p,z,s,c,record(p,z),{cover_queries:0});
 const p=[-1,0,0,0,2],z=[15,23],a=make(p,z,0,1),b=make(p,z,0,2);
 need(a.trig&&b.trig&&eq(a.D,b.D)&&eq(a.R,b.R)&&eq(a.menuLoss,[[1,1]])&&eq(b.menuLoss,[]),"explicit strict collision");
 // Add common root child 5, one private leaf to each view, masking global rank.
 const p2=[-1,0,0,0,2,0,5,5],z2=[15|32|64,23|32|128];
 const am=make(p2,z2,0,1),bm=make(p2,z2,0,2);
 need(am.trig&&bm.trig&&eq(am.D,bm.D)&&eq(am.R,bm.R)&&eq(am.menuLoss,[[1,1]])&&eq(bm.menuLoss,[])&&Math.max(...am.q0)===Math.max(...am.q1),"masked strict collision");
 const p3=[-1,0,0,0,1,1],fixed=[make(p3,[1,23,47],2,2),make(p3,[5,23,43],0,2)];
 need(fixed[0].trig&&!fixed[1].trig&&eq(fixed[0].w,fixed[1].w)&&eq(fixed[0].menuLoss,fixed[1].menuLoss),"fixed controls");
 // An addition may erase a necessary constraint: the deletion update is not valid in reversible grammar.
 const addControl={beforeA:[1,3],beforeB:[1,1],k:2};
 need(eq(compress(addControl.beforeA,2),compress(addControl.beforeB,2)),"addition collision before");
 addControl.afterA=[3,3];addControl.afterB=[3,1];
 need(!eq(compress(addControl.afterA,2),compress(addControl.afterB,2)),"addition collision after");
 return {counts,domainResults,explicit:{unmasked:[a,b],masked:[am,bm]},fixed,witnesses,addControl,scope:"Independent exact JS reconstruction of v16.26 leaf admission and cover trigger, October miss_event decode, and moving_cover.maxima; no original Python executed. Initialized antichain, named parent and actual low-order miss differences supplied. Record updated without indexed current state; actual event validation uses full table only in audit. No inherited live caller, physical access, or quiet pass.",native_bridge_status:"NOT_DERIVED",gemini_called:false}
}
console.log(JSON.stringify(audit(),null,2));
