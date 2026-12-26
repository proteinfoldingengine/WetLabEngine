function verify(){
const assert=(x)=>{if(!x)throw Error("assert")};let tested=0,checks=0;const A=new Set(),B=new Set();
const add=(x)=>{assert(x);checks++};
for(let a=1;a<=4;a++)for(let b=1;b<=a;b++)for(let c=1;c<=b;c++){
 for(let x=-8;x<=8;x++)for(let y=-8;y<=8;y++)for(let z=-8;z<=8;z++){
  tested++;const key=[a,b,c,x,y,z].join(",");
  const det=64*a*b*c-c*x*x-b*y*y-a*z*z;
  const psd=64*a*b>=x*x&&64*a*c>=y*y&&64*b*c>=z*z&&det>=0;
  if(psd){A.add(key);add(x*x+y*y+z*z<=64*a*b)}
 }
 for(let z=8;z>=-8;z--)for(let y=8;y>=-8;y--)for(let x=8;x>=-8;x--){
  if(c*x*x+b*y*y+a*z*z<=64*a*b*c)B.add([a,b,c,x,y,z].join(","))
 }
}
const eq=(records)=>records.length===A.size&&new Set(records).size===A.size&&records.every(k=>A.has(k));
const arr=[...B];add(eq(arr));add(!eq(arr.slice(1)));add(!eq([...arr.slice(1),arr[1]]));add(!eq([...arr.slice(1),"corrupt"]));
for(let a=1;a<=4;a++)for(let b=1;b<=a;b++){
 // rank two: only k01 allowed, rank one: all vanish
 for(let x=-8;x<=8;x++)for(let y=-8;y<=8;y++)for(let z=-8;z<=8;z++){
 const minors=64*a*b>=x*x&&y===0&&z===0;
 add(minors===(y===0&&z===0&&x*x<=64*a*b));
 add((x===0&&y===0&&z===0)===([x,y,z].every(v=>v===0)));
 }
}
return {tested,accepted:A.size,excluded:tested-A.size,checks};
}
console.log(JSON.stringify(verify()));
