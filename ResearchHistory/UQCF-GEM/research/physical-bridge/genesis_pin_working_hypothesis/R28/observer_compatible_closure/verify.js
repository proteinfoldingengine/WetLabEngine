console.log((function run(){
let n=0; const check=(b)=>{if(!b)throw Error("assert "+(n+1));n++};
const zero=()=>Array(18).fill(0n), add=(a,b)=>a.map((v,i)=>v+b[i]), scale=(a,k)=>a.map(v=>v*k), eq=(a,b)=>a.every((v,i)=>v===b[i]);
function mul(a,b){let c=zero();for(let i=0;i<3;i++)for(let j=0;j<3;j++)for(let k=0;k<3;k++){let x=3*i+k,y=3*k+j,z=3*i+j;c[z]+=a[x]*b[y]-a[x+9]*b[y+9];c[z+9]+=a[x]*b[y+9]+a[x+9]*b[y]}return c}
const J=(a,b)=>add(mul(a,b),mul(b,a));
function proj(v){let a=zero();for(let i=0;i<3;i++)for(let j=0;j<3;j++)a[3*i+j]=BigInt(v[i]*v[j]);return a}
function D(i){let a=zero();a[4*i]=1n;return a}
function S(i,j){let a=zero();a[3*i+j]=a[3*j+i]=1n;return a}
function A(i,j){let a=zero();a[9+3*i+j]=1n;a[9+3*j+i]=-1n;return a}
function basis(rows){const b=[];for(let x of rows){let v=x.slice();for(let q of b){let p=q.findIndex(z=>z!==0n);if(v[p])v=add(scale(v,q[p]),scale(q,-v[p]));let g=0n;for(let z of v){z=z<0n?-z:z;while(z){let t=g%z;g=z;z=t}}if(g>1n)v=v.map(z=>z/g)}if(v.some(z=>z!==0n))b.push(v)}return b}
function closure(rows){let b=basis(rows);while(true){let c=basis([...b,...b.flatMap(x=>b.map(y=>J(x,y)))]);if(c.length===b.length)return c;b=c}}
const I=add(add(D(0),D(1)),D(2)),P=D(1), rays=[[1,0,0],[3,4,0],[3,-4,0],[0,4,3],[0,4,-3]].map(proj);
const real=[D(0),D(1),D(2),S(0,1),S(0,2),S(1,2)], imag=[A(0,1),A(0,2),A(1,2)];
const trace=(a)=>a[0]+a[4]+a[8], inner=(a,b)=>trace(mul(a,b));
const gen=[I,P,...rays];check(basis(gen).length===5);let b=closure(gen);check(b.length===6);check(basis([...b,...real]).length===6);check(basis([...gen,S(0,2)]).length===6);check(basis([...gen,S(0,2)]).length>basis(gen).length);
for(let a of imag){check(closure([...b,a]).length===9);check(b.every(x=>inner(x,a)===0n));check(inner(a,a)===2n)}
for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){let x=add(A(i,j),S(i,j));check(closure([...b,x]).length===9)}
const reflection=add(I,scale(P,-2n));check(eq(mul(reflection,reflection),I));check(basis([...b,...b.map(x=>mul(mul(reflection,x),reflection))]).length===6);check(!eq(mul(P,rays[1]),mul(rays[1],P)));check(basis([...b,...imag]).length===9);
function perms(a){return a.length===0?[[]]:a.flatMap((x,i)=>perms(a.filter((_,j)=>i!==j)).map(p=>[x,...p]))}
for(let p of perms(rays)){let q=closure([I,P,...p]);check(q.length===6);check(basis([...q,...real]).length===6)}
for(let x of gen){check(eq(mul(mul(I,x),I),x))}
check(inner(S(0,2),S(0,2))===2n);check(gen.every(x=>inner(x,S(0,2))===0n));
return `Observer43 exact BigInt checks: ${n}; 120 permutations; ranks linear=5, Jordan=6, each imaginary extension=9; identity survives\n`;
})().trimEnd());
