"use strict";
const verify = function verify(){
 const roles=[0,1,2,3], faces=roles.map(i=>roles.filter(x=>x!==i)), p3=[[0,0,0],[0,0,1],[0,1,0],[0,1,1],[0,1,2]];
 const universe=[];for(let a of p3)for(let b of p3)for(let c of p3)for(let d of p3)universe.push([a,b,c,d]);
 const pairs=[];for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)pairs.push([i,j]);
 const mask=p=>p.map((row,i)=>{let m=[];row.forEach((v,k)=>m[v]=(m[v]||0)|(1<<faces[i][k]));return m});
 const forbidden=p=>{const m=mask(p);for(let a of m[0])for(let b of m[1])for(let c of m[2])for(let d of m[3]){let s=[a,b,c,d];if(pairs.every(([i,j])=>(s[i]&s[j])!==0))return true}return false};
 const cost=p=>p.reduce((s,row)=>s+1+Math.max(...row),0);
 const refines=(p,q)=>p.every((r,i)=>[[0,1],[0,2],[1,2]].every(([a,b])=>r[a]!==r[b]||q[i][a]===q[i][b]));
 const minimal=universe.filter(p=>cost(p)===6&&!forbidden(p));const feasible=universe.filter(p=>!forbidden(p));const covered=universe.filter(p=>minimal.some(q=>refines(p,q)));
 const key=p=>p.map(r=>r.join("")).join(":"); const s=new Set(feasible.map(key));if(covered.length!==s.size||!covered.every(p=>s.has(key(p))))throw Error("coverage");
 const perms=[];function gen(a,b){if(!b.length)perms.push(a);else b.forEach((x,i)=>gen([...a,x],b.filter((_,j)=>j!==i)))}gen([],roles);
 const canon=row=>{let m=[];return row.map(x=>{if(!m.includes(x))m.push(x);return m.indexOf(x)})};
 let relabels=0;for(let p of universe)for(let pi of perms){let q=roles.map(i=>canon(faces[i].map(f=>p[pi[i]][faces[pi[i]].indexOf(pi[f])])));if(cost(p)!==cost(q)||forbidden(p)!==forbidden(q))throw Error("relabel");relabels++}
 const rows=[];for(let k=4;k<=12;k++){let a=universe.filter(p=>cost(p)===k),b=a.filter(p=>!forbidden(p)),c=a.filter(p=>minimal.some(q=>refines(p,q)));rows.push([k,a.length,b.length,c.length])}
 if(minimal.length!==16||feasible.length!==510||universe.length!==625)throw Error("totals");
 return {rows,patterns:universe.length,feasible:feasible.length,forbidden:universe.length-feasible.length,minima:minimal.map(key),relabels,feasibleKeys:[...s].sort()};
};
console.log(JSON.stringify(verify(),null,2));
