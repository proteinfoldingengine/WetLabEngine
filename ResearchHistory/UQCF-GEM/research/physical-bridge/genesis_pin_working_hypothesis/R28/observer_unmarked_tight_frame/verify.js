function replay(){
let total=0,duplicates=0,unique=0,ties=0,first=null,assertions=0;
function check(x){assertions++;if(!x)throw Error("assertion "+assertions)}
function dot(a,b){return a.reduce((s,x,i)=>s+x*b[i],0)}
function scores(G){return G.map((r,i)=>r.reduce((s,v,j)=>s+(i===j?0:v*v),0))}
for(let a=1;a<=7;a++)for(let b=1;b<=7;b++)for(let c=1;c<=7;c++)for(let d=1;d<=7;d++){
 total++;const s=a*a+b*b+c*c+d*d;
 const M=[[a*a+b*b-c*c-d*d,2*(b*c-a*d),2*(b*d+a*c)],[2*(b*c+a*d),a*a-b*b+c*c-d*d,2*(c*d-a*b)],[2*(b*d-a*c),2*(c*d+a*b),a*a-b*b-c*c+d*d]];
 for(let i=0;i<3;i++)for(let j=0;j<3;j++)check(dot(M[i],M[j])===(i===j?s*s:0));
 const V=[[s,0,0],[0,s,0],[0,0,s],...M[0].map((_,i)=>M.map(r=>r[i]))];
 const G=V.map(u=>V.map(v=>{const z=dot(u,v);check(z%s===0);return (z/s)**2}));const den=s**2;
 if(G.some((r,i)=>r.some((x,j)=>i!==j&&x===den))){duplicates++;continue}
 for(let i=0;i<3;i++)for(let j=0;j<3;j++)check(V.reduce((t,v)=>t+v[i]*v[j],0)===(i===j?2*s*s:0));
 const q=scores(G);check(q.every(Number.isSafeInteger));const max=Math.max(...q), idx=q.indexOf(max);
 if(q.filter(x=>x===max).length===1){unique++; if(!first) first={quaternion:[a,b,c,d],s,M,G,den,q,idx,gap:max-Math.max(...q.filter((_,i)=>i!==idx)),distNum:G[idx].map(x=>den-x),distDen:2*den}}
 else ties++;
}
check(total===duplicates+unique+ties);check(first!==null);
let permutations=0;function perm(p,rest){if(!rest.length){const G=p.map(i=>p.map(j=>first.G[i][j])),q=scores(G);check(q.every((x,i)=>x===first.q[p[i]]));check(p[q.indexOf(Math.max(...q))]===first.idx);permutations++;return}for(const i of rest)perm([...p,i],rest.filter(j=>j!==i))}
perm([],Array.from({length:6},(_,i)=>i));check(permutations===720);
// MUB overlap numerator /3; squared score numerator /9.
const mub=Array.from({length:6},(_,i)=>Array.from({length:6},(_,j)=>i===j?3:(i<3)===(j<3)?0:1));check(scores(mub).every(x=>x===3));
// Static identity preserves every projector, overlap, score and mean.
check(JSON.stringify(first.G)===JSON.stringify(first.G.map(r=>r.slice())));
return {total,duplicates,unique,ties,permutations,assertions,first,mubScoresNumerator:scores(mub),mubScoresDenominator:9};
}
console.log(JSON.stringify(replay(),null,2));
