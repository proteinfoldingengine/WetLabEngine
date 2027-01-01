function verify(){
let counts={configurations:0, matrix_entries:0, eigenvectors:0, orthogonality:0, spectral_assignments:0, word_controls:0, recovery:0, relabel:0, partial_menu:0};
function chk(x,msg){if(!x)throw Error(msg)}
for(let d of [2,3,4])for(let m of [1,2]){
const n=d*d*m, id=(a,b,c)=>(a*d+b)*m+c, z=()=>Array(n*n).fill(0);
function unit(a,b){let v=z();v[a*n+b]=1;return v}
function embed(i,j,side,opp=false){let A=z();for(let k=0;k<d;k++)for(let c=0;c<m;c++){let r=side===0?id(i,k,c):id(k,opp?j:i,c),s=side===0?id(j,k,c):id(k,opp?i:j,c);A[r*n+s]=1}return A}
function mv(A,v){return Array.from({length:n},(_,i)=>v.reduce((t,x,j)=>t+A[i*n+j]*x,0))}
function dot(v,w){return v.reduce((t,x,i)=>t+x*w[i],0)}
function vec(terms){let v=Array(n).fill(0);for(let [a,b,c,k] of terms)v[id(a,b,c)]+=k;return v}
const perm=Array.from({length:n},(_,x)=>{let c=x%m,b=Math.floor(x/m)%d,a=Math.floor(x/(m*d));return id(b,a,c)});
const rev=Array.from({length:n},(_,x)=>{let c=x%m,b=Math.floor(x/m)%d,a=Math.floor(x/(m*d));return id(d-1-a,d-1-b,c)});
for(let opp of [false,true]){
counts.configurations++;
let K=z();
for(let i=0;i<d;i++)for(let j=0;j<d;j++){
let A=embed(i,j,0),B=embed(i,j,1,opp),D=A.map((x,k)=>x-B[k]);
for(let k=0;k<n;k++)for(let l=0;l<n;l++)for(let r=0;r<n;r++)K[k*n+l]+=D[r*n+k]*D[r*n+l];
}
let basis=[];
for(let c=0;c<m;c++){
if(opp){
basis.push({v:vec(Array.from({length:d},(_,a)=>[a,a,c,1])),e:0});
for(let k=1;k<d;k++)basis.push({v:vec([...Array.from({length:k},(_,a)=>[a,a,c,1]),[k,k,c,-k]]),e:2*d});
for(let a=0;a<d;a++)for(let b=0;b<d;b++)if(a!==b)basis.push({v:vec([[a,b,c,1]]),e:2*d});
}else{
for(let a=0;a<d;a++)basis.push({v:vec([[a,a,c,1]]),e:2*d-2});
for(let a=0;a<d;a++)for(let b=a+1;b<d;b++)for(let s of [1,-1])basis.push({v:vec([[a,b,c,1],[b,a,c,s]]),e:2*d-2*s});
}}
for(let x=0;x<n;x++)for(let y=0;y<n;y++){
let cx=x%m,cy=y%m,ax=Math.floor(x/(m*d)),bx=Math.floor(x/m)%d,ay=Math.floor(y/(m*d)),by=Math.floor(y/m)%d;
let expected=2*d*Number(x===y)-2*Number(opp?(cx===cy&&ax===bx&&ay===by):y===perm[x]);
chk(K[x*n+y]===expected,"K entries");counts.matrix_entries++;
chk(K[rev[x]*n+rev[y]]===K[x*n+y],"relabel");counts.relabel++;
}
chk(basis.length===n,"basis size");basis.sort((a,b)=>a.e-b.e);
for(let i=0;i<n;i++){
let {v,e}=basis[i];chk(dot(v,v)>0&&mv(K,v).every((x,k)=>x===e*v[k]),"eigenvector");counts.eigenvectors++;
for(let j=0;j<i;j++){chk(dot(v,basis[j].v)===0,"orthogonal");counts.orthogonality++}
}
const weights=Array.from({length:n},(_,i)=>n-i), denom=weights.reduce((a,b)=>a+b,0), low=opp?m:m*d*(d+1)/2, lowMass=weights.slice(0,low).reduce((a,b)=>a+b,0), floor=opp?2*d*(denom-lowMass):(2*d+2)*denom-4*lowMass;
for(let reverse of [false,true])for(let shift=0;shift<n;shift++){
let sum=0;for(let i=0;i<n;i++){let v=basis[i].v;let e=dot(v,mv(K,v))/dot(v,v);chk(Number.isInteger(e),"exact energy");sum+=e*weights[(reverse?n-1-i+shift:i+shift)%n]}
chk(sum>=floor,"spectral floor");if(!reverse&&shift===0)chk(sum===floor,"attainment");counts.spectral_assignments++;
}
let omega=vec(Array.from({length:d},(_,a)=>[a,a,0,1]));
for(let i=0;i<d;i++){
let a=mv(embed(i,i,0),omega),b=mv(embed(i,i,1,opp),omega);chk(a.every((x,k)=>x===b[k]),"partial diagonal agreement");counts.partial_menu++;
for(let j=0;j<d;j++)if(i!==j){
let a=mv(embed(i,j,0),omega),b=mv(embed(i,j,1,opp),omega);
chk(a.every((x,k)=>x===b[k])===opp,"orientation control");
let p=mv(embed(i,j,0),mv(embed(j,i,0),omega)),q=mv(embed(i,j,1,opp),mv(embed(j,i,1,opp),omega));
chk(dot(p.map((x,k)=>x-q[k]),p.map((x,k)=>x-q[k]))===(opp?2:0),"word order witness");counts.word_controls++;
}}
for(let i=0;i<n;i++)for(let j=0;j<n;j++){
let E=unit(i,j),F=unit(perm[i],perm[j]),G=unit(perm[perm[i]],perm[perm[j]]);
chk(G.every((x,k)=>x===E[k])&&F.reduce((s,x)=>s+x,0)===1,"inverse full matrix unit");
counts.recovery++;
}
chk(omega.every((x,k)=>x===omega[perm[k]]),"swap fixes pure global state");
chk(mv(K,omega).every((x,k)=>x===(opp?0:2*d-2)*omega[k]),"static witness");
}}
return JSON.stringify(counts)+"\nPASS exact integer stationary record agreement controls\n";
}
process.stdout.write(verify());
