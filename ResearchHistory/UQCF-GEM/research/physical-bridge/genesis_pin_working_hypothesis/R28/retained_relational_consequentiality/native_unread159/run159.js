const P=[[[0n,0n,0n],[0n,6n,0n],[0n,0n,6n]],[[3n,-3n,0n],[-3n,3n,0n],[0n,0n,6n]],[[4n,-2n,-2n],[-2n,4n,-2n],[-2n,-2n,4n]]], I=[[1n,0n,0n],[0n,1n,0n],[0n,0n,1n]];
const D=P.map(p=>p.map((row,i)=>row.map((v,j)=>6n*I[i][j]-v)));
const mat=(a,b)=>a.map(row=>[0,1,2].map(j=>row.reduce((s,x,k)=>s+x*b[k][j],0n)));
const add=(a,b)=>a.map((row,i)=>row.map((v,j)=>v+b[i][j]));
const trace=m=>m.reduce((s,row,i)=>s+row[i],0n), abs=x=>x<0n?-x:x;
function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a;}
function f(n,d){if(d<=0n)throw Error('nonpositive den');let g=gcd(n,d);return String(n/g)+'/'+String(d/g)}
function ch(x,p){return mat(mat(p,x),p)}
function update(x,i,mode){return mode==='p'?ch(x,P[i]):mode==='n'?ch(x,D[i]):add(ch(x,P[i]),ch(x,D[i]));}
const words=['01012102020','01202010120'], modes=[['p','p'],['n','p'],['u','p'],['u','u']];const rows=[];
function evaluate(w,index,j,middle,ret){let x=I,atReturn=null;for(let k=0;k<w.length;k++){
 let i=+w[k];x=update(x,i,'p');
 if(k===index){x=update(x,j,middle);x=update(x,i,ret);atReturn=x;if(ret==='p'&&trace(ch(x,D[i]))!==0n)throw Error('escaped selected support');}
}
let total=trace(x), read=trace(mat(P[1],x)), den=3n*36n**13n;
return {x,total,read,den,atReturn,summary:{survival:f(total,den),conditional:f(read,6n*total),joint:f(read,6n*den),returnComplementWeight:f(trace(ch(atReturn,D[+w[index]])),36n*trace(atReturn))}}}
for(let index of [0,1,4,9,10]){let i=+words[0][index];if(i!==+words[1][index])throw Error('label');
 for(let j=0;j<3;j++)if(j!==i){let bins={};for(let [m,r] of modes){let [a,b]=words.map(w=>evaluate(w,index,j,m,r)); bins[m+r]=[a,b];let cd=f(a.read*b.total-b.read*a.total,6n*a.total*b.total),jd=f(a.read-b.read,6n*a.den);rows.push({index,i,j,mode:m+r,A:a.summary,B:b.summary,conditionalGap:cd,jointGap:jd});}
 for(let k=0;k<2;k++){let a=bins.pp[k],b=bins.np[k],c=bins.up[k];if(a.total+b.total!==c.total||a.read+b.read!==c.read||JSON.stringify(add(a.x,b.x),(_,v)=>typeof v==='bigint'?String(v):v)!==JSON.stringify(c.x,(_,v)=>typeof v==='bigint'?String(v):v))throw Error('sum identity');}
 }}
const focus=rows.filter(r=>r.index===4&&r.j===1);if(focus.find(r=>r.mode==='up').A.conditional!=='25737/32882'||focus.find(r=>r.mode==='up').B.conditional!=='194457/249394')throw Error('previous forecast');
function ray(w){let vec=[[0n],[0n],[1n]],den=1n;for(let i of w){vec=mat(P[+i],vec.map(r=>[r[0],0n,0n])).map(r=>[r[0]]);den*=6n}return vec.map(r=>f(r[0],den));}
let c=ray('010201202012010120'),d=ray('0102101012102012020');if(c.join(',')!==d.join(','))throw Error('decoder counterexample');
console.log(JSON.stringify({rows,focus,decoder:{C:c,D:d,commonSubnormalizedState:[f(352n*352n,1944n**2n),f(-352n*368n,1944n**2n),f(368n*368n,1944n**2n)],commonTrace:f(352n**2n+368n**2n,1944n**2n),scope:'not binary-only decoder'},signalIndices:modes.map(([m,r])=>[m+r,rows.filter(x=>x.mode===m+r&&x.conditionalGap!=='0/1').map(x=>[x.index,x.j])])},null,2));