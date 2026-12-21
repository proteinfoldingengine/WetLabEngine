console.log(JSON.stringify((function diagnostic(){
const assert=(x,m)=>{if(!x)throw Error(m)}, par=[-1,0,1,1,0,0], kids=par.map((_,i)=>par.map((p,j)=>p===i?j:-1).filter(j=>j>=0)), A=1,B=2,R=4, root=7;
const valid=s=>s[0]===root&&s.every((v,i)=>v>0&&(i===0||(v&s[par[i]])===v));
const cmd=(s,i,l)=>{let t=s.slice();t[i]^=l;return valid(t)?t:null};
const hit=(s,i)=>Math.min(...Array.from({length:7},(_,j)=>j+1).filter(k=>kids[i].every(j=>s[j]&k)).map(k=>[1,2,4].filter(l=>k&l).length));
const profile=s=>[hit(s,0),hit(s,1)];
const U=[1,2,3],V=[4],cs=[U,V],prune=[2,3,1,4];
let cases=[];
for(let source of [0,1]){
 let absent=cs[source],present=cs[1-source],start=[7,1,1,1,1,4];for(let j of present)start[j]|=B;
 let t=start.slice();for(let j of absent){t=cmd(t,j,R);assert(t&&profile(t).join()==="2,1","endpoint path")};for(let j of prune){t=cmd(t,j,A);assert(t&&profile(t).join()==="2,1","endpoint path delete")};
 let end=t.map((v,j)=>v&R?j:-1).filter(j=>j>=0);
 let blind=start.slice();for(let j of [1,2,3,4]){blind=cmd(blind,j,R);assert(blind&&profile(blind)[0]>=1,"blind add")};for(let j of prune){blind=cmd(blind,j,A);assert(blind&&profile(blind)[0]===1,"blind delete")};
 let full=start.map((v,j)=>j===0?v:v|R),early=cmd(full,4,R);assert(early,"misleading early edit admitted");let post=full.slice();for(let j of prune){post=cmd(post,j,A);assert(post,"source withdrawal")};let first=post.map((_,i)=>i>0&&cmd(post,i,R)?i:-1).filter(i=>i>=0);assert(first.join()===(source===0?"4":"2,3"),"first options");
 let seen=new Set(), stack=[post];while(stack.length){let s=stack.pop(),key=s.join();if(seen.has(key))continue;seen.add(key);let missing=s.map((v,j)=>v&R?-1:j).filter(j=>j>=0);assert(missing.every(j=>present.includes(j)),"proper output");for(let j of present){if(s[j]&R){let next=cmd(s,j,R);if(next)stack.push(next)}}}
 let sinks=[...seen].map(k=>k.split(",").map(Number)).filter(s=>present.every(j=>!(s[j]&R)||!cmd(s,j,R)));assert(sinks.length===1&&profile(sinks[0]).join()==="2,1","sink");assert(first.every(j=>cmd(cmd(post,j,R),j,R).join()===post.join()),"reverse erase");
 cases.push({source,endpointOwnSize:end.length,blindOwnSize:blind.filter(v=>v&R).length,blindProfile:profile(blind),firstDeletionVertices:first,reachablePruningViews:seen.size,sinkOwnSize:sinks[0].filter(v=>v&R).length});
}
let states=[];for(let i=1;i<=7;i++)for(let j=1;j<=7;j++)for(let k=1;k<=7;k++)for(let w=1;w<=7;w++)for(let l=1;l<=7;l++){let s=[7,i,j,k,w,l];if(valid(s))states.push(s)}
let checks=0,groups=new Map();for(let s of states){let coalition=[R], own=s.map(v=>v&R?1:0).join(), ext=[2,3,4,5].map(j=>s[j]&(A|B)?1:0).join(), key=own+":"+ext;let menu=[1,2,3,4,5].map(j=>Boolean(cmd(s,j,R))).join();if(groups.has(key))assert(groups.get(key)===menu,"quotient menu");else groups.set(key,menu);checks++}
let fiberChecks=0;for(let E=0;E<16;E++){let map=[0,1,1,0],isUnion=map.every((y,i)=>map.every((z,j)=>y!==z||((E>>i)&1)===((E>>j)&1)));let exists=false;for(let D=0;D<4;D++)if(map.every((y,i)=>((E>>i)&1)===((D>>y)&1)))exists=true;assert(isUnion===exists,"fiber event");fiberChecks++}
return {cases,quotient:{validStates:states.length,independentMenuChecks:checks,classes:groups.size},fiberChecks,scope:"new finite diagnostic, not original campaign"};
})(),null,2));
