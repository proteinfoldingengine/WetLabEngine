// Batch 12 finite diagnostic; not original campaign.
const FULL=255, L=[24,224], C=[2,4], root=1;
const pc=x=>x.toString(2).replace(/0/g,'').length;
const ok=x=>(x&root)&&(!(x&L[0])||(x&C[0]))&&(!(x&L[1])||(x&C[1]));
const legal=(b,r)=>ok(b)&&ok(r)&&(b|r)===FULL;
const moves=(b,r,k)=>Array.from({length:7},(_,i)=>1<<(i+1)).filter(bit=>k===0?legal(b^bit,r):legal(b,r^bit));
const shape=r=>C.flatMap((c,i)=>r&c?[pc(r&L[i])]:[]).sort((a,b)=>a-b).join(',');
const dec=r=>['3','0,3','1,3'].includes(shape(r))?0:shape(r)==='2,2'?1:-1;
const views=Array.from({length:256},(_,i)=>i).filter(ok);
let checks={views:views.length,validPairs:0,first:[],releaseChecks:0,shapeChecks:0,shapeCollision:[],coverContractions:0,failures:[]};
const assert=(cond,msg)=>{if(!cond) checks.failures.push(msg)};
for(let s=0;s<2;s++){
 let b0=root|C[s]; assert(moves(b0,FULL,1).length===0,'initial');
 let first={s,sourceMoves:moves(b0,FULL,0).length,enabling:0};
 for(let bit of moves(b0,FULL,0)){let b=b0^bit,R=moves(b,FULL,1);assert(R.length===((bit&L[s])?1:0),'source'); if(R.length){first.enabling++;assert(R[0]===bit,'unique');let r=FULL^bit;assert(moves(b,r,1).join()===String(bit),'toggle');assert(dec(r)===s,'decode')}}
 checks.first.push(first);
 for(let b of views) for(let r of views) if(legal(b,r)){
 if(s===0)checks.validPairs++;
 // b-only release: fixed-r reachability by deletion, no b additions needed.
 let goal=b&~(C[s]|L[s]), visited=new Set([b]), queue=[b];
 for(let j=0;j<queue.length;j++)for(let bit of moves(queue[j],r,0))if((queue[j]&bit)&&(bit&(C[s]|L[s]))&&!visited.has(queue[j]^bit)){visited.add(queue[j]^bit);queue.push(queue[j]^bit)}
 assert(visited.has(goal)===((r&L[s])===L[s]),'release');checks.releaseChecks++;
 if((r&L[s])!==L[s]){assert(dec(r)===s||dec(r)===-1,'shape');checks.shapeChecks++;if(shape(r)==='1,2'&&!checks.shapeCollision.includes(s))checks.shapeCollision.push(s)}
 }
}
for(let a=1;a<8;a++)for(let b=1;b<8;b++)for(let ap=1;ap<8;ap++)if((a&ap)===ap)for(let h=1;h<8;h++){assert(Boolean((ap&h)&&(b&h))===Boolean((a&h)&&(b&h)&&(ap&h)),'cover');checks.coverContractions++}
console.log(JSON.stringify(checks,null,2));if(checks.failures.length)throw Error('diagnostic failed');
