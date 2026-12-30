// Exact integer checks for recovered Q157/Q159/Q164/Q171 examples.
// Selected diagnostic reconstruction, not the original archived campaign.
const assert=(p,m)=>{if(!p)throw Error(m)};
const xPlus=[100,100,200,100],xMinus=[100,100,100,200]; // denominator 500
const fixed=(x,w)=>x[1]*w[2]===x[2]*w[1];
const guard=[[0,1,1,0],[0,1,2,0],[0,2,1,0]].map(w=>[fixed(xPlus,w),fixed(xMinus,w)]);
assert(JSON.stringify(guard)==='[[false,true],[true,false],[false,false]]','guard');
const before=[12,24].map(v=>15-v),after=[12,24].map(v=>20-v);
assert(before[0]===3&&before[1]===-9&&after[0]===8&&after[1]===-4,'p minus v /60');
assert(after.every((v,i)=>v-before[i]===5),'common shift /60');
const threshold=[before,after].map(v=>v.map(t=>Number(t>6)));assert(JSON.stringify(threshold)==='[[0,0],[1,0]]','threshold');
const fibers=[2,2],unequal=[1,2,1];assert(fibers.every(b=>b*fibers.length===4)&&!unequal.every(b=>b*unequal.length===4),'counting covariance');
function f(x,k=0){const M=x.reduce((s,v)=>s+v,0);assert(M===500,'normalized source');return [x[0]-5*(k+1),x[1]+5-2*2,x[2]+2,x[3]+2,...Array(k).fill(5)];}
const a=f(xPlus),b=f(xMinus);assert(JSON.stringify(a)==='[95,101,202,102]'&&JSON.stringify(b)==='[95,101,102,202]','Q171 outputs');
assert(fixed(xPlus,a)&&!fixed(xMinus,b),'separation');
assert(f(xPlus,19)[0]===0&&f(xPlus,20)[0]===-5&&f(xPlus,50)[0]===-155,'I-stability control');
assert(f(xPlus,1).at(-1)===5,'I commutation failure');
const output={guard,retainedContrastBeforeAfter:[12,12],retainedContrastDenominator:60,countingReset:{denominator:60,before,after,common:5,threshold},fibers,unequal,countermodel:{denominator:500,plus:a,minus:b,zeroExtendedNewLeaf:f(xPlus,1).at(-1),rootByAddedLeaves:[19,20,50].map(k=>[k,f(xPlus,k)[0]])}};
console.log(JSON.stringify(output,null,2));