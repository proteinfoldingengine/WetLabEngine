const pop=n=>{let s=0;while(n){n&=n-1;s++}return s};
function qs(k){return Array.from({length:(1<<k)-1},(_,i)=>i+1).filter(h=>pop(h)<=4)}
function field(root,k){return qs(k).map(h=>root.reduce((n,s)=>n+(!(s&h)?1:0),0))}
function key(f){return f.join(',')}
function reconstruct(k,n,target){const all=(1<<k)-1,ans=[];let count=0;
 function visit(start,acc){if(acc.length===n){count++;if(key(field(acc,k))===target)ans.push(acc.slice());return;}for(let s=start;s<=all;s++)visit(s,[...acc,s]);}
 visit(1,[]);return {ans,count};}
function tau(root,k){let m=k+1;for(let h=1;h<(1<<k);h++)if(pop(h)<m&&root.every(s=>s&h))m=pop(h);return m;}
function guardFromField(k,record,ctrl,S,x,floor){if(!(S&x)||pop(S)-1<floor)return false;let H=qs(k),after=record.map((v,i)=>v+((H[i]&x)&&((H[i]&S)===x)?1:0));let hit=H.map((h,i)=>after[i]===0&&ctrl.every(c=>c&h));return !hit.some((yes,i)=>yes&&pop(H[i])<=2)&&hit.some(Boolean)}
function guardBrute(k,root,ctrl,i,x,floor){let S=root[i];if(!(S&x)||pop(S)-1<floor)return false;let then=root.map((s,j)=>i===j?s&~x:s);let t=tau([...ctrl,...then],k);return t>=3&&t<=4;}
function types(root,ctrl,k,floors){let r=field(root,k),set=new Set(),br=new Set();
 for(let i=0;i<root.length;i++)for(let x=1;x<(1<<k);x<<=1){let S=root[i],f=floors[i],g=guardFromField(k,r,ctrl,S,x,f),b=guardBrute(k,root,ctrl,i,x,f);if(g!==b)throw Error('guard disagreement');if(g)set.add(S+':'+x);if(b)br.add(S+':'+x);}
 return [...set].sort();}
const a=1,b=2,c=4,d=8,e=16,ctrl=[d,e,a|b|c,a|b|c],A=[a|b,a,b],B=[a|b,a,c],out=[];
for(let [name,root] of [['A',A],['B',B]]){let r=field(root,5),rec=reconstruct(5,3,key(r));if(rec.ans.length!==1)throw Error('not unique');let legal=types(rec.ans[0],ctrl,5,[1,1,1]),actual=types(root,ctrl,5,[1,1,1]);if(key(legal)!==key(actual))throw Error('anonymous legal mismatch');out.push({name,field:r,reconstruction:rec,legal,actual,tau:tau([...ctrl,...root],5),namedR0:guardBrute(5,root,ctrl,0,a,1),namedR0Swapped:guardBrute(5,[root[1],root[0],root[2]],ctrl,0,a,1)});}
if(out[0].legal.length!==2||out[1].legal.join(',')!=='3:2')throw Error('historical result');
const x=32,base=d|e|x,roots=Array.from({length:32},(_,u)=>({u,S:base|(u<<6)}));
const even=roots.filter(v=>pop(v.u)%2===0).map(v=>v.S),odd=roots.filter(v=>pop(v.u)%2===1).map(v=>v.S);
const f0=field(even,11),f1=field(odd,11),ct=[a|b,b|c,a|c];
if(key(f0)!==key(f1)||tau([...ct,...even],11)!==3||tau([...ct,...odd],11)!==3)throw Error('parity control');
let lt0=types(even,ct,11,even.map(()=>2)),lt1=types(odd,ct,11,odd.map(()=>2));
if(!lt0.includes(base+':'+x)||lt1.includes(base+':'+x))throw Error('typing boundary');
let floorsA=types([a|b,a|c],ctrl,5,[1,2]),floorsB=types([a|b,a|c],ctrl,5,[2,1]);if(key(floorsA)===key(floorsB))throw Error('nonuniform floor control');
console.log(JSON.stringify({oldFixture:out,parity:{roots:16,queryCount:qs(11).length,fieldEqual:true,even,odd,evenTypeCount:lt0.length,oddTypeCount:lt1.length,evenOnlySpecificType:base+':'+x,nativeBand:3},nonuniformFloors:{floorsA,floorsB}},null,2));