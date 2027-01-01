const P=[[[0n,0n,0n],[0n,6n,0n],[0n,0n,6n]],[[3n,-3n,0n],[-3n,3n,0n],[0n,0n,6n]],[[4n,-2n,-2n],[-2n,4n,-2n],[-2n,-2n,4n]]];
const init=[0n,0n,1n,0n,0n,1n];const abs=x=>x<0n?-x:x;const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b]}return a;};
function mul(i,m){return P[i].flatMap(row=>[row[0]*m[0]+row[1]*m[2]+row[2]*m[4],row[0]*m[1]+row[1]*m[3]+row[2]*m[5]]);}
function canonical(m,d){let g=m.reduce(gcd,d);return [...m.map(x=>x/g),d/g].join(',');}
function winds(w){let s=0;for(let i=1;i<w.length;i++)s+=((+w[i]-+w[i-1]+3)%3===1)?1:-1;if(s%3)throw Error('not closed');return s/3;}
function calc(w){let m=init,d=1n;for(let i=1;i<w.length;i++){m=mul(+w[i],m);d*=6n;}return canonical(m,d);}
const A='01012102020',B='01202010120';if(calc(A)!==calc(B)||winds(A)!==0||winds(B)!==2)throw Error('control');
let seen=new Map(),signed=new Map(),count=Array(19).fill(0),odd=null,oddCP=null,sameDepthOpp=0,exactCross=0;const max=18;
function visit(w,last,m,d,s){
 let depth=w.length-1;
 if(last===0){
  count[depth]++;if(s%3)throw Error('wind');
  let k=canonical(m,d),v={w,wind:s/3};
  let old=seen.get(k);
  if(old){if(old.w.length!==w.length)exactCross++;if((old.wind-v.wind)%2){if(!odd)odd={old,v,key:k};if(old.w.length===w.length)sameDepthOpp++;}}
  else seen.set(k,v);
  let h=m.find(x=>x!==0n)<0n?canonical(m.map(x=>-x),d):k;
  let prev=signed.get(h);
  if(prev){if((prev.wind-v.wind)%2&&!oddCP)oddCP={old:prev,v,key:h};}else signed.set(h,v);
 }
 if(depth===max)return;
 for(let i=0;i<3;i++)if(i!==last)visit(w+i,i,mul(i,m),d*6n,s+((i-last+3)%3===1?1:-1));
}
visit('0',0,init,1n,0);
let expected=count.map((_,d)=>(2**d+2*(-1)**d)/3);if(count.some((n,i)=>n!==expected[i]))throw Error('enumeration control');
if(!odd)throw Error('expected candidate missing');
let oddA=odd.old.w,oddB=odd.v.w;
let expanded=[];for(let flag=0;flag<=1;flag++)for(let k=0;k<12;k++){
 let blocks=[...Array(k).fill(B),...Array(11-k).fill(A),flag?oddA:oddB];
 let word=blocks.reduce((x,w)=>x+w.slice(1),'0');expanded.push({flag,k,length:word.length-1,wind:((winds(word)%24)+24)%24,map:calc(word)});
}
if(new Set(expanded.map(x=>x.wind)).size!==24||new Set(expanded.map(x=>x.map)).size!==1)throw Error('24-state family');
let oddDet=133n*368n-(-352n)*(-128n);if(!oddDet)throw Error('singular');
let commonTests=0;for(let i of expanded)for(let j of expanded)if(i!==j){
 if(((j.wind-i.wind+24)%24)===0)throw Error('common closure test');commonTests++;
}
console.log(JSON.stringify({expanded:expanded.map(({map,...x})=>x),familyMap:expanded[0].map,oddDetNumerator:String(oddDet),commonTests,max,count,total:count.reduce((a,b)=>a+b),distinct:seen.size,distinctCP:signed.size,exactCross,odd,oddCP,sameDepthOpp,known:{A,B,canonical:calc(A),wind:[winds(A),winds(B)],reverse:[calc([...A].reverse().join('')),calc([...B].reverse().join(''))]}},null,2));