// Exact integer diagnostic calculations for the recovered pair and delivery specimens.
// No historical campaign or Lie-theory classification is reproduced.
const assert=(p,m)=>{if(!p)throw Error(m)};
const pairPlus=[100,100,200,100], pairMinus=[100,100,100,200]; // denominator 500
const fixed=(x,f)=>x[1]*f[2]===x[2]*f[1];
const f=(a,b,c,plus)=>[500-a,a-b-c,plus?c:b,plus?b:c];
const specimens=[["psi16",400,97,202],["psi8",400,99,202],["S4",400,40,240],["S5",400,120,160]];
const guards=specimens.map(([name,a,b,c])=>{const plus=f(a,b,c,true),minus=f(a,b,c,false);const flags=[fixed(pairPlus,plus),fixed(pairMinus,minus)];assert(flags[0]===(2*a===2*b+3*c)&&flags[1]===(a===2*b+c),"scalar guard equation");return {name,abc:[a,b,c],plus,minus,flags,interiorZeroControls:[a-2*c,a-2*b-c,a-4*b]}});
assert(JSON.stringify(guards.map(x=>x.flags))==="[[true,false],[false,true],[true,false],[false,true]]","two directions");
assert(guards[0].interiorZeroControls[0]===-4&&guards[2].interiorZeroControls[0]===-80&&guards[3].interiorZeroControls[2]===-80,"closed-cone rejection");
let allowed=0,separating=0,fixedNonadd=0;for(let a=0;a<=24;a++)for(let b=0;b<=24;b++)for(let c=0;c<=24;c++){if(a<2*c||a<2*b+c||a<4*b)continue;allowed++;let p=2*a===2*b+3*c,m=a===2*b+c;if(p!==m)separating++;if((p||m)&&c!==2*b)fixedNonadd++}assert(separating===0&&fixedNonadd===0,"closed-cone grid");
const parent=[-1,0,1,1];const supports=[];for(let mask=1;mask<16;mask++){if(parent.every((p,v)=>!(mask>>v&1)||p<0||(mask>>p&1)))supports.push(mask)}assert(supports.length===5&&!supports.includes(13),"descendant-closed zeros");
const margins=[1,2,3,10,100].map(n=>[n,4*n*n,5*(n*n+1)**2]);assert(margins.every(([,num,den],i)=>i===0||num*margins[i-1][2]<margins[i-1][1]*den),"positive decreasing margin");
const result={denominator:500,guards,closedConeGrid:{tested:25**3,allowed,separating,fixedNonadd},nonzeroPrefixSupportMasks:supports,marginsNumeratorDenominator:margins,rotationWitness:{order3SquaredCosNumerator:[4,1,1],denominator:20,order4Numerator:[1,0,1,0],order4Denominator:5},fixedBinaryEffectControl:{sameDiagonalExpectations:true,expectationNumerator:"lambda0+lambda1",denominator:2}};
console.log(JSON.stringify(result,null,2));