// Fresh bounded diagnostic, not the historical CI campaign.
const pc=n=>{let k=0;while(n){n&=n-1;k++}return k};
const masks=n=>Array.from({length:1<<n},(_,i)=>i);
const hit=(ss,n)=>Math.min(...masks(n).filter(h=>ss.every(s=>h&s)).map(pc));
const miss=(ss,h)=>ss.filter(s=>!(s&h)).length;
const queries=n=>masks(n).filter(h=>pc(h)>0&&pc(h)<=2);
const arrEq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
const asserts=[];const ck=(v,msg)=>{if(!v)asserts.push(msg)};
let result={};
const q=queries(3);
let outcomes={toggle:0,noop:0}, inversions=0,noopChecks=0;
for(let a=0;a<8;a++)for(let b=0;b<8;b++)for(let root=0;root<2;root++)for(let x=0;x<3;x++)for(let toggle of [false,true]){
 let pre=[a,b],post=pre.slice(),bit=1<<x;if(toggle)post[root]^=bit;
 let delta=Object.fromEntries(q.map(h=>[h,miss(post,h)-miss(pre,h)]));let changed=[1,2,4].filter(y=>delta[y]!==0);
 if(!toggle){outcomes.noop++;ck(q.every(h=>delta[h]===0),'noop');noopChecks++}
 else{outcomes.toggle++;ck(changed.length===1&&changed[0]===bit,'label');let sig=delta[bit],before=sig===1?bit:0;for(let y of [1,2,4])if(y!==bit&&delta[bit|y]===0)before|=y;
 ck(sig===(pre[root]&bit?1:-1)&&before===pre[root]&&(before^bit)===post[root],'inverse');inversions++}
}
result.atomic={records:outcomes.toggle+outcomes.noop,...outcomes,inversions,noopChecks};
let n=7,core=31,ss=z=>[3,6,5,24|z],O=z=>[ss(z).map(s=>s&core),masks(5).filter(h=>pc(h)>0&&pc(h)<=4).map(h=>miss(ss(z),h)),hit(ss(z),n),ss(z).map(s=>pc(s)>=2)];
let A=[0,32,0],B=[0,32,96];ck(arrEq(A.map(O),B.map(O)),'coarse');ck(A.map(z=>hit(ss(z),n)).every(t=>t===3)&&B.map(z=>hit(ss(z),n)).every(t=>t===3),'band');
result.coarse={equalTranscript:arrEq(A.map(O),B.map(O)),finalBits:[0,1],tau:A.map(z=>hit(ss(z),n))};
let profile=0,valid=0,rejected=0,positive=0,erased=0,peak=0,counts=[0,0],forgery=0;
const commands=[[2,16,+1],[2,1,-1],[2,2,+1],[2,16,-1],[1,16,-1]];
function checkState(s,n){return s[0]===(1<<n)-1&&s.every(x=>x>0)&&[1,4,5].every(i=>(s[i]&s[0])===s[i])&&[2,3].every(i=>(s[i]&s[1])===s[i])}
function apply(s,i,bit,dir,n){if(Boolean(s[i]&bit)===(dir===1))return null;let t=s.slice();t[i]^=bit;return checkState(t,n)?t:null}
function band(s,n){return Math.abs(hit([s[1],s[4],s[5]],n)-3)+Math.abs(hit([s[2],s[3]],n)-1)}
for(let k=0;k<=2;k++)for(let a=0;a<5**k;a++){profile++;let A=3,W=3,B=4,C=8,N=5+k;
 for(let e=0;e<k;e++){let v=Math.floor(a/5**e)%5,bit=1<<(5+e);if(v===1||v===2)A|=bit;if(v===2)W|=bit;if(v===3)B|=bit;if(v===4)C|=bit}
 for(let s0=0;s0<2;s0++){const init=[(1<<N)-1,A|(s0?16:0),1,W,B,C];
 for(let mask=0;mask<32;mask++){let s=init.slice(),ok=true,local=band(s,N);for(let j=0;j<5;j++)if(mask&(1<<j)){let t=apply(s,...commands[j],N);if(!t){ok=false;break}s=t;local=Math.max(local,band(s,N))}
 peak=Math.max(peak,local);ck(local<=1,'excursion');
 if(!ok){rejected++;continue}valid++;counts[s0]++;let m=!(s[2]&1),e=!(s[1]&16);if(m){positive++;ck(s0===1,'soundness');if(e){erased++;ck(mask===31&&s[2]===2,'erasure')}}
 }
 if(!s0){let s=apply(init,2,2,+1,N);s=apply(s,2,1,-1,N);ck(s&&s[2]===2&&s[1]===A&&band(s,N)===0,'forgery');forgery++}
 }
}
result.conversion={profiles:profile,requests:valid+rejected,valid,rejected,positive,positiveErased:erased,validBySource:counts,peak,forgery};
const start=[1,2,4],target=[2,1,4];
const legalS=s=>s.every(x=>x>0)&&hit(s,4)===3;
const endpointMoves=[[0,2],[0,1],[1,1],[1,2]];let endpointLegal=endpointMoves.filter(([i,v])=>{let s=start.slice();s[i]^=v;return legalS(s)}).length;
let path=[[0,8],[0,1],[1,1],[1,2],[0,2],[0,8]],state=start.slice(),taus=[hit(state,4)];
for(let [i,v] of path){state[i]^=v;ck(legalS(state),'bypass');taus.push(hit(state,4))}
ck(arrEq(state,target)&&endpointLegal===0,'endpoint target');
result.cycle={endpointLegal,bypassLength:path.length,tau:taus,exactTarget:arrEq(state,target)};
const V=['Pp','Pq','H','Fr','Fp','Fq1','Fq2'],edges=[['Pp','H'],['Pq','H'],['H','Fr'],['H','Fp'],['H','Fq1'],['Fq1','Fq2']];let orders=0,contig=0;
function walk(seq){if(seq.length===V.length){orders++;let x=seq.filter(v=>v!=='H'),b=x.map(v=>({Pp:'p',Fp:'p',Pq:'q',Fq1:'q',Fq2:'q',Fr:'r'})[v]);if(['p','q','r'].every(t=>b.lastIndexOf(t)-b.indexOf(t)+1===b.filter(v=>v===t).length))contig++;return}for(let v of V)if(!seq.includes(v)&&edges.every(([a,b])=>b!==v||seq.includes(a)))walk([...seq,v])}
walk([]);ck(orders>0&&contig===0,'phase');
result.phased={topologicalOrders:orders,macroContiguous:contig};
result.failures=asserts;console.log(JSON.stringify(result,null,2));if(asserts.length)throw Error('FAILED');
